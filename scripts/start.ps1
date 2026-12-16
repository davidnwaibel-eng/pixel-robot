# Kopiert die aktuelle Version an ihren festen Platz und startet Pixel.
param([switch]$NurKopieren)
$ErrorActionPreference = 'Stop'
$base = Join-Path $env:USERPROFILE '.null-bot'
$pythonw = "$base\venv\Scripts\pythonw.exe"
if (-not (Test-Path $pythonw)) { throw 'Pixel ist noch nicht eingerichtet.' }
New-Item -ItemType Directory -Force "$base\app" | Out-Null
Copy-Item "$(Split-Path $PSScriptRoot)\app\*" "$base\app"
if (-not $NurKopieren) { Start-Process $pythonw "`"$base\app\Pixel.pyw`"" -WorkingDirectory $base }
