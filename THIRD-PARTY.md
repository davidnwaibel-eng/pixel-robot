# Fremde Bestandteile

Nichts davon liegt in diesem Projekt. Die Einrichtung lädt alles aus den Originalquellen, es gelten die Lizenzen dort.

| Teil | Wofür | Quelle | Lizenz |
|---|---|---|---|
| Supertonic 3 (Modell) | Stimme | huggingface.co/Supertone/supertonic-3 | Open RAIL-M, mit verbotenen Verwendungen (Anhang A) |
| faster-whisper-small | Spracherkennung | huggingface.co/Systran/faster-whisper-small | MIT |
| YuNet | Gesicht finden | huggingface.co/opencv/face_detection_yunet | MIT |
| SFace | Gesicht erkennen | huggingface.co/opencv/face_recognition_sface | Apache 2.0 |
| Ollama | startet die Gratis-KI | ollama.com | MIT |
| Gemma 3 (4B) | Gratis-KI | ollama.com/library/gemma3 | [Gemma-Nutzungsbedingungen](https://ai.google.dev/gemma/terms), mit verbotenen Verwendungen |
| uv | richtet Python ein | github.com/astral-sh/uv | Apache 2.0 oder MIT |
| Python-Pakete | Laufzeit | pypi.org, Liste in `requirements.txt` | je Paket |

Die Verbote aus Anhang A der Supertonic-Lizenz gelten auch für dich als Nutzer. Du findest sie nach der Einrichtung in `.null-bot\supertonic\LICENSE`.

Ollama und Gemma 3 werden nur bei der Gratis-Installation geladen. Auch die Verbote von Google für Gemma gelten für dich als Nutzer.
