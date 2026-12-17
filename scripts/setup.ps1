# Richtet Pixel ein: eigenes Python, Pakete, Modelle, Verknüpfung auf dem Desktop. Mehrfach ausführbar.
param([switch]$Gratis)  # ohne Claude: eine kostenlose KI läuft auf dem eigenen PC
$ErrorActionPreference = 'Stop'
$modell = 'gemma3:4b'
$root = Split-Path $PSScriptRoot
$base = Join-Path $env:USERPROFILE '.null-bot'

function Invoke-Step($text, [scriptblock]$work) {
    Write-Output $text
    & $work
    if ($LASTEXITCODE) { throw "Fehlgeschlagen: $text" }
}

function Install-Program($name, $id) {
    if (-not (Get-Command $name -ErrorAction SilentlyContinue)) {
        if (-not (Get-Command winget -ErrorAction SilentlyContinue)) { throw "winget fehlt. Installiere im Microsoft Store den App-Installer." }
        Invoke-Step "$name wird installiert ..." { winget install --id $id --exact --source winget }
        $env:Path = "$([Environment]::GetEnvironmentVariable('Path', 'Machine'));$([Environment]::GetEnvironmentVariable('Path', 'User'))"
    }
}

if ($Gratis) {
    $ram = (Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory / 1GB
    if ($ram -lt 7) { throw 'Die Gratis-KI braucht mindestens 8 GB Arbeitsspeicher.' }
    Install-Program uv astral-sh.uv
    Install-Program ollama Ollama.Ollama
} elseif (-not (Get-Command claude -ErrorAction SilentlyContinue) -and -not (Test-Path "$env:USERPROFILE\.local\bin\claude.exe")) {
    throw 'Claude Code fehlt. Ganz ohne Claude geht es mit "Gratis installieren.cmd".'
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

if ($Gratis) {
    if (-not (Get-Process ollama -ErrorAction SilentlyContinue)) {
        Start-Process ollama serve -WindowStyle Hidden
        Start-Sleep 5
    }
    Invoke-Step 'Die Gratis-KI wird geladen, etwa 3,3 GB ...' { ollama pull $modell }
    [IO.File]::WriteAllText("$base\gratis", $modell)
}

$link = (New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path ([Environment]::GetFolderPath('Desktop')) 'Pixel.lnk'))
$link.TargetPath = "$base\venv\Scripts\pythonw.exe"
$link.Arguments = "`"$base\app\Pixel.pyw`""
$link.WorkingDirectory = $base
$link.Save()
Write-Output 'Fertig'
