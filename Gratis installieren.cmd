@echo off
chcp 65001 >nul
title Pixel gratis installieren
if not exist "%~dp0scripts\setup.ps1" (
  echo Die anderen Dateien fehlen. Entpack zuerst die ganze ZIP-Datei:
  echo Rechtsklick auf die ZIP-Datei, "Alle extrahieren". Starte diese Datei dann im neuen Ordner.
  pause
  exit /b 1
)
echo Pixel mit einer kostenlosen KI, ohne Claude und ohne Konto.
echo.
echo  - Es werden etwa 5 bis 6 GB geladen: die Programme uv und Ollama, Python, Stimme, Gehör und die KI Gemma 3.
echo  - Pixel drückt Tasten und öffnet Programme OHNE Nachfrage, wenn man es ihm sagt. Esc stoppt ihn.
echo  - Mit der Installation gelten die Lizenzen in THIRD-PARTY.md.
echo.
choice /c JN /m "Installieren"
if errorlevel 2 exit /b
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\setup.ps1" -Gratis
if not "%errorlevel%"=="0" (
  echo.
  echo Das hat nicht geklappt. Die Meldung oben sagt warum. Ein zweiter Versuch macht dort weiter.
) else (
  powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\start.ps1"
  if errorlevel 1 (
    echo.
    echo Pixel ist installiert, startet aber nicht. Die Meldung oben sagt warum.
  ) else (
    echo.
    echo Pixel läuft. Später startest du ihn mit dem Symbol auf dem Desktop.
  )
)
pause
