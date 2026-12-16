---
name: start
description: Startet den Desktop-Roboter Pixel. Nur verwenden, wenn der Nutzer Pixel ausdrücklich starten will.
disable-model-invocation: true
---

# Pixel starten

Führe aus:

`powershell -NoProfile -ExecutionPolicy Bypass -File "${CLAUDE_PLUGIN_ROOT}/scripts/start.ps1"`

Meldet es, dass Pixel nicht eingerichtet ist, verweise auf `/pixel-robot:setup`. Läuft Pixel schon, erscheint kein zweiter.
