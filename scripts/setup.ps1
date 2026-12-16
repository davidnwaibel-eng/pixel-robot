# Richtet Pixel ein: eigenes Python, Pakete, Modelle, Verknüpfung auf dem Desktop. Mehrfach ausführbar.
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot
$base = Join-Path $env:USERPROFILE '.null-bot'

function Invoke-Step($text, [scriptblock]$work) {
    Write-Output $text
    & $work
    if ($LASTEXITCODE) { throw "Fehlgeschlagen: $text" }
}

if (-not (Get-Command claude -ErrorAction SilentlyContinue) -and -not (Test-Path "$env:USERPROFILE\.local\bin\claude.exe")) {
    throw 'Claude Code fehlt. Pixel braucht es, um zu antworten.'
}
if (-not (Get-Command uv -ErrorAction SilentlyContinue)) { throw 'uv fehlt. Installieren mit: winget install astral-sh.uv' }
New-Item -ItemType Directory -Force $base | Out-Null

$python = "$base\venv\Scripts\python.exe"
if (-not (Test-Path $python)) {
    Invoke-Step 'Python wird eingerichtet ...' { uv python install 3.12 --install-dir "$base\python" --no-bin --quiet }
    $source = (Get-ChildItem "$base\python\cpython-3.12.*\python.exe" | Select-Object -First 1).FullName
    Invoke-Step 'Umgebung wird angelegt ...' { uv venv --python $source "$base\venv" --quiet }
}
Invoke-Step 'Pakete werden geladen ...' { uv pip install --python $python -r "$root\requirements.txt" --quiet }
Invoke-Step 'Modelle werden geladen, das dauert am längsten ...' { & $python "$root\scripts\modelle.py" }
& "$PSScriptRoot\start.ps1" -NurKopieren
Invoke-Step 'Selbsttest ...' { & $python "$base\app\Pixel.pyw" --test }

$link = (New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path ([Environment]::GetFolderPath('Desktop')) 'Pixel.lnk'))
$link.TargetPath = "$base\venv\Scripts\pythonw.exe"
$link.Arguments = "`"$base\app\Pixel.pyw`""
$link.WorkingDirectory = $base
$link.Save()
Write-Output 'Fertig'
