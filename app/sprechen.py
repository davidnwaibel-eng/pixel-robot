"""Liest für Pixel vor, was über die Eingabe kommt: erste Zeile die Stimme (z. B. M1), dann Text, bis sie endet.

Läuft in der Umgebung unter ~/.null-bot, komplett offline (Supertonic 3). Der erste Satz erklingt,
während die nächsten noch berechnet werden. Geladen wird vor dem Lesen, damit Pixel es auf Vorrat
starten kann. Wird das Programm beendet, ist sofort Ruhe.
"""
import json
import queue
import re
import sys
import threading
from pathlib import Path

RATE = 44100
STEPS = 5    # mehr klingt kaum besser, dauert aber länger
THREADS = 4  # gemessen doppelt so schnell wie mit allen Kernen


def emit(**message):
    print(json.dumps(message), flush=True)


def sentences(text):
    """Trennt nur nach ganzen Wörtern, damit "16. Dezember" und "z. B." zusammenbleiben."""
    text = re.sub(r"[*`#_\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]", "", text)  # Formatierung und Emojis
    parts = re.split(r"(?<=[^\W\d_]{3}[.!?…])\s+|\n+", text)
    return [" ".join(p.split()) for p in parts if re.search(r"\w", p)]


def language(text):
    """"na" lässt das Modell die Sprache selbst erkennen."""
    german = r"\b(der|das|und|ist|ich|du|nicht|ein|eine|mit|auf|dir|dich|es|heißt|bin|hier|im|etwa|sind|von|zu|für|ja|nein|klar)\b|[äöüß]"
    return "de" if re.search(german, text.lower()) else "na"


def main():
    import sounddevice
    from supertonic import TTS
    tts = TTS(model_dir=Path.home() / ".null-bot/supertonic", auto_download=False, intra_op_num_threads=THREADS)
    voice = sys.stdin.readline().strip()
    if not voice:  # Pixel wurde beendet, bevor es etwas zu sagen gab
        return
    style, ready = tts.get_voice_style(voice), queue.Queue()

    def work():
        try:
            lang = "na"
            for line in sys.stdin:  # weitere Sätze können kommen, während schon gesprochen wird
                if lang != "de":
                    lang = language(line)
                for part in sentences(line):
                    ready.put(tts.synthesize(part, voice_style=style, lang=lang, total_steps=STEPS)[0].reshape(-1, 1))
            ready.put(None)
        except Exception as error:
            ready.put(error)
    threading.Thread(target=work, daemon=True).start()
    with sounddevice.OutputStream(samplerate=RATE, channels=1, dtype="float32") as speaker:
        started = False
        while (sound := ready.get()) is not None:
            if isinstance(sound, Exception):
                raise sound
            if not started:
                emit(start=True)
                started = True
            speaker.write(sound.astype("float32"))
    emit(done=True)


if __name__ == "__main__":
    assert sentences("Am 16. Dezember, z. B. so. Dann **geht** es! 🙂\nGut") == \
        ["Am 16. Dezember, z. B. so. Dann geht es!", "Gut"]
    main()
