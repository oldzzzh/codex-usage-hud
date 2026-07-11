$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$venvPython = Join-Path $root '..\..\.venv\Scripts\python.exe'
$python = if (Test-Path $venvPython) { $venvPython } else { 'python' }
& $python -m PyInstaller --noconfirm --clean --windowed --name CodexUsageHUD --paths src --icon assets\icon\pocket-codex.ico --add-data 'assets\icon;assets\icon' scripts\entrypoint.py
Compress-Archive -Path 'dist\CodexUsageHUD\*' -DestinationPath 'dist\CodexUsageHUD-portable.zip' -Force
Get-FileHash 'dist\CodexUsageHUD-portable.zip' -Algorithm SHA256 | ForEach-Object { "$($_.Hash)  CodexUsageHUD-portable.zip" } | Set-Content 'dist\SHA256SUMS.txt' -Encoding utf8
if (Get-Command iscc -ErrorAction SilentlyContinue) { & iscc installer\CodexUsageHUD.iss }
