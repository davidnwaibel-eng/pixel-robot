# Kopiert die aktuelle Version an ihren festen Platz und startet Pixel.
param([switch]$NurKopieren)
$ErrorActionPreference = 'Stop'
$base = Join-Path $env:USERPROFILE '.null-bot'
$pythonw = "$base\venv\Scripts\pythonw.exe"
if (-not (Test-Path $pythonw)) { throw 'Pixel ist noch nicht eingerichtet.' }
New-Item -ItemType Directory -Force "$base\app" | Out-Null
Copy-Item "$(Split-Path $PSScriptRoot)\app\*" "$base\app"
if (-not $NurKopieren) {
    $pixel = Start-Process $pythonw "`"$base\app\Pixel.pyw`"" -WorkingDirectory $base -PassThru
    $null = $pixel.Handle  # sonst fehlt später der ExitCode
    if ($pixel.WaitForExit(10000) -and $pixel.ExitCode) {  # 0 heißt: Es lief schon einer
        & "$base\venv\Scripts\python.exe" "$base\app\Pixel.pyw"  # nochmal mit sichtbarer Fehlermeldung
        throw 'Pixel ist gleich wieder ausgegangen.'
    }
}
