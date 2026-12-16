---
name: setup
description: Richtet den Desktop-Roboter Pixel auf diesem Windows-PC ein. Nur verwenden, wenn der Nutzer Pixel ausdrücklich installieren, einrichten oder reparieren will.
disable-model-invocation: true
---

# Pixel einrichten

1. Prüfe, dass das Betriebssystem Windows ist. Sonst sag, dass Pixel nur unter Windows läuft, und hör auf.
2. Sag dem Nutzer vor dem Start und warte auf sein Ja:
   - Es werden etwa 1 GB Programme und Modelle geladen (von PyPI, GitHub und Hugging Face), belegt sind danach etwa 1,4 GB in `.null-bot` im Benutzerordner.
   - Pixel drückt Tasten, klickt und öffnet Programme **ohne Nachfrage**, wenn man es ihm sagt, und jeder in Hörweite des Mikrofons kann ihm etwas sagen. Esc stoppt ihn.
   - Fragen und Bildschirmfotos gehen an Claude: über das eigene Claude-Abo (zählt zum Nutzungslimit) oder einen eigenen API-Schlüssel (kostet Guthaben). Den Schlüssel gibt der Nutzer nur in Pixel selbst ein, nie hier im Chat.
3. Fehlt `uv`, nenne den Befehl `winget install astral-sh.uv` und lass ihn den Nutzer bestätigen.
4. Starte im Hintergrund, es dauert einige Minuten:

   `powershell -NoProfile -ExecutionPolicy Bypass -File "${CLAUDE_PLUGIN_ROOT}/scripts/setup.ps1"`

5. Endet es mit `Fertig`, sag, dass auf dem Desktop jetzt „Pixel“ liegt und ein Doppelklick ihn startet. Sonst zeig die Fehlermeldung. Ein zweiter Lauf macht dort weiter, wo der erste aufgehört hat.
