"""Schaut für Pixel in die Kamera und meldet jede Sekunde, ob er sichtbar sein soll.

Erscheinen lässt ihn nur das eingelernte Gesicht. Danach bleibt er, solange noch jemand da ist:
auch ein weggedrehter Kopf oder kleine Bewegungen zählen.

Läuft in der Umgebung unter ~/.null-bot, komplett offline. Bilder werden weder gespeichert
noch verschickt; auf der Platte liegt nur gesicht.npy mit Zahlencodes.
Start mit "lernen" lernt das Gesicht neu ein. Endet die Eingabe, endet auch das Programm.
"""
import json
import os
import sys
import threading
import time
from pathlib import Path

import cv2
import numpy as np

HOME = Path.home() / ".null-bot"
FACE = HOME / "gesicht.npy"
SAME = 0.42      # Ähnlichkeit, ab der es dieselbe Person ist (Empfehlung von SFace: 0.363)
STRANGER = 0.25  # darunter ist es sicher jemand anderes, dazwischen zählt es als "jemand ist da"
EMPTY_SECONDS = 20     # so lange weder Gesicht noch Bewegung: Platz ist leer
STRANGER_SECONDS = 10  # so lange nur ein fremdes Gesicht
SAMPLES = 15
LEARN_SECONDS = 40


def emit(**message):
    print(json.dumps(message), flush=True)


def watch_stdin():
    sys.stdin.read()
    os._exit(0)  # Pixel ist beendet


def open_camera():
    """Nimmt die erste Farbkamera; Infrarotkameras liefern nur Graustufen."""
    fallback = None
    for index in range(4):
        camera = cv2.VideoCapture(index, cv2.CAP_DSHOW)
        frame = None
        for _ in range(12):  # die ersten Bilder sind oft schwarz
            ok, image = camera.read()
            if ok:
                frame = image
        if frame is not None:
            if np.abs(frame[..., 0].astype(int) - frame[..., 2]).mean() > 2:
                if fallback:
                    fallback.release()
                return camera
            if fallback is None:
                fallback = camera
                continue
        camera.release()
    return fallback


class Eyes:
    def __init__(self):
        self.detector = cv2.FaceDetectorYN.create(str(HOME / "yunet.onnx"), "", (320, 320), 0.8)
        self.recognizer = cv2.FaceRecognizerSF.create(str(HOME / "sface.onnx"), "")
        self.camera = None

    def frame(self, seconds):
        """Liest laufend mit, damit das Bild am Ende der Zeitspanne aktuell ist."""
        end, ok = time.monotonic() + seconds, False
        while time.monotonic() < end:
            if not self.camera:
                self.camera = open_camera()
            ok = bool(self.camera) and self.camera.grab()  # grab() holt das Bild nur ab, das spart Rechenzeit
            if not ok:
                if self.camera:
                    self.camera.release()
                self.camera = None
                time.sleep(0.5)
        ok, image = self.camera.retrieve() if ok else (False, None)
        return image if ok else None

    def codes(self, image):
        """Ein normierter Zahlencode pro ausreichend großem Gesicht."""
        self.detector.setInputSize((image.shape[1], image.shape[0]))
        _, faces = self.detector.detect(image)
        result = []
        for face in faces if faces is not None else []:
            if face[2] >= 50:
                code = self.recognizer.feature(self.recognizer.alignCrop(image, face)).flatten()
                result.append(code / np.linalg.norm(code))
        return result


def likeness(known, codes):
    """Ähnlichkeit des ähnlichsten Gesichts im Bild, gemittelt über drei eingelernte Ansichten."""
    return max((np.sort(known @ code)[-3:].mean() for code in codes), default=None)


class Presence:
    """Entscheidet, ob Pixel da sein soll."""

    def __init__(self, now):
        self.here, self.last_sign, self.last_not_stranger, self.before = True, now, now, None

    def moving(self, image):
        small = cv2.GaussianBlur(cv2.resize(cv2.cvtColor(image, cv2.COLOR_BGR2GRAY), (160, 120),
                                            interpolation=cv2.INTER_AREA), (5, 5), 0).astype(np.int16)
        before, self.before = self.before, small
        if before is None:
            return True
        change = small - before
        change -= int(np.median(change))  # die Kamera regelt die Helligkeit nach, das ist keine Bewegung
        return bool((np.abs(change) > 8).mean() > 0.003)

    def update(self, like, moving, now):
        if like is not None and like >= SAME:
            self.here, self.last_sign, self.last_not_stranger = True, now, now
            return self.here
        if like is None or like >= STRANGER:
            self.last_not_stranger = now
        if like is not None or moving:
            self.last_sign = now
        if now - self.last_sign > EMPTY_SECONDS or now - self.last_not_stranger > STRANGER_SECONDS:
            self.here = False  # zurück kommt er nur durch das eingelernte Gesicht
        return self.here


def learn(eyes):
    samples, end = [], time.monotonic() + LEARN_SECONDS
    while len(samples) < SAMPLES:
        if time.monotonic() > end:
            return None
        image = eyes.frame(0.4)
        codes = eyes.codes(image) if image is not None else []
        if len(codes) == 1:  # bei mehreren Gesichtern ist nicht klar, wer gemeint ist
            if samples and np.mean(samples, axis=0) @ codes[0] < SAME:
                samples = []  # jemand anderes: von vorn
            samples.append(codes[0])
    return np.array(samples, np.float32)


def main():
    threading.Thread(target=watch_stdin, daemon=True).start()
    cv2.setNumThreads(2)  # läuft dauernd nebenher, soll nichts ausbremsen
    eyes = Eyes()
    if "lernen" in sys.argv:
        known = learn(eyes)
        if known is None:
            emit(error="Ich konnte dein Gesicht nicht gut genug sehen. Setz dich allein und mit "
                       "Licht von vorn vor die Kamera und versuch es nochmal.")
            return
        np.save(FACE, known)
        emit(learned=True)
    known = np.load(FACE)
    blind_since = time.monotonic()
    presence = Presence(blind_since)
    while True:
        image = eyes.frame(1)
        if image is not None:
            blind_since = time.monotonic()
            like = likeness(known, eyes.codes(image))
            emit(here=presence.update(like, presence.moving(image), blind_since))
        elif time.monotonic() - blind_since > 20:
            emit(error="Ich bekomme kein Kamerabild. Vielleicht benutzt sie gerade ein anderes Programm.")
            return


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        emit(error=str(error))
        sys.exit(1)
