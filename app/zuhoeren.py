"""Hört für Pixel zu: Mikrofon -> Sprachpausen finden -> Whisper -> eine JSON-Zeile pro Satz.

Läuft in der Umgebung unter ~/.null-bot, komplett offline. Es wird nichts gespeichert.
Eingabe: "stumm" oder "hoeren" pro Zeile; endet die Eingabe, endet auch das Programm.
Test ohne Mikrofon: python zuhoeren.py aufnahme.wav
"""
import json
import os
import queue
import sys
import threading
import time
import wave
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel
from faster_whisper.vad import VadOptions, get_speech_timestamps

RATE = 16000
PAUSE = 0.9      # so lange Stille beendet einen Satz
EARLY = 0.3      # ab hier wird schon erkannt; spricht jemand weiter, wird es verworfen
LONGEST = 25     # Sekunden, danach wird auch ohne Pause erkannt
VAD = VadOptions(min_speech_duration_ms=250, min_silence_duration_ms=300, speech_pad_ms=100)

chunks = queue.Queue()
muted = False


def emit(**message):
    print(json.dumps(message), flush=True)


def commands():
    global muted
    for line in sys.stdin:
        muted = line.strip() == "stumm"
    os._exit(0)  # Pixel ist beendet


def from_file(path):
    with wave.open(path) as f:
        audio = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768
        rate = f.getframerate()
    audio = np.interp(np.arange(0, len(audio), rate / RATE), np.arange(len(audio)), audio).astype(np.float32)
    audio = np.concatenate([audio, np.zeros(RATE * 5, np.float32)])
    for i in range(0, len(audio), 4800):
        chunks.put(audio[i:i + 4800])
        time.sleep(4800 / RATE)  # so schnell wie beim echten Sprechen
    chunks.put(None)


def main():
    model = WhisperModel(str(Path.home() / ".null-bot/whisper"), device="cpu", compute_type="int8")
    if len(sys.argv) > 1:
        threading.Thread(target=from_file, args=sys.argv[1:], daemon=True).start()
    else:
        import sounddevice
        threading.Thread(target=commands, daemon=True).start()
        stream = sounddevice.InputStream(
            samplerate=RATE, channels=1, dtype="float32", blocksize=4800,
            callback=lambda data, *_: chunks.put(None if muted else data[:, 0].copy()))
        stream.start()
    emit(ready=True)
    sound, guess = np.zeros(0, np.float32), None  # guess: (Ende der Sprache, erkannter Text)
    while True:
        # Alles Wartende auf einmal: so zählt auch, was während des Erkennens gesagt wurde
        new = [chunks.get()]
        while not chunks.empty():
            new.append(chunks.get())
        for chunk in new:
            if chunk is None:  # stumm: auch den angefangenen Satz verwerfen
                sound, guess = sound[:0], None
                if len(sys.argv) > 1:
                    return
            else:
                sound = np.concatenate([sound, chunk])
        speech = get_speech_timestamps(sound, VAD) if len(sound) else []
        if not speech:
            sound, guess = sound[-RATE // 2:], None
            continue
        start, end = speech[0]["start"], speech[-1]["end"]
        silence, full = len(sound) - end, len(sound) >= LONGEST * RATE
        if silence < EARLY * RATE and not full:
            continue
        if not guess or abs(guess[0] - end) > 0.2 * RATE:
            segments, _ = model.transcribe(sound[start:end], language="de", beam_size=2,
                                           condition_on_previous_text=False)
            # Whisper erfindet bei Geräuschen gern Sätze; die sind an schlechten Werten zu erkennen
            guess = end, " ".join(s.text.strip() for s in segments if s.no_speech_prob < 0.6 and s.avg_logprob > -1)
            if not full:
                continue  # erst prüfen, ob inzwischen weitergesprochen wurde
        if silence < PAUSE * RATE and not full:
            continue
        text, sound, guess = guess[1], sound[:0], None
        if text and not muted:
            emit(text=text)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        emit(error=str(error))
        sys.exit(1)
