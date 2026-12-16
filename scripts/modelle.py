"""Lädt die Modelle in festen Versionen von Hugging Face; was schon da ist, wird nur geprüft."""
import hashlib
import sys
from pathlib import Path

from huggingface_hub import hf_hub_download, snapshot_download

HOME = Path.home() / ".null-bot"
FACES = (  # Ziel, Quelle, Version, Datei, SHA-256
    ("yunet.onnx", "opencv/face_detection_yunet", "3cc26e7f1014a5ee5d74a42acee58bafc9d0a310",
     "face_detection_yunet_2023mar.onnx", "8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4"),
    ("sface.onnx", "opencv/face_recognition_sface", "3d7082438a6e4551e840c9b2bb60b71e8da4b524",
     "face_recognition_sface_2021dec.onnx", "0ba9fbfa01b5270c96627c4ef784da859931e02f04419c829e83484087c34e79"))


def good(path, digest):
    return path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == digest


snapshot_download("Systran/faster-whisper-small", revision="536b0662742c02347bc0e980a01041f333bce120",
                  local_dir=HOME / "whisper", allow_patterns=["*.json", "*.txt", "model.bin"])
snapshot_download("Supertone/supertonic-3", revision="3cadd1ee6394adea1bd021217a0e650ede09a323",
                  local_dir=HOME / "supertonic", allow_patterns=["config.json", "LICENSE", "onnx/*", "voice_styles/*"])
for name, repo, revision, file, digest in FACES:
    target = HOME / name
    if not good(target, digest):
        Path(hf_hub_download(repo, file, revision=revision, local_dir=HOME / "laden")).replace(target)
    if not good(target, digest):
        sys.exit(f"{name} ist beschädigt. Bitte die Einrichtung nochmal starten.")
