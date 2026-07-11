$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$venvPython = Join-Path $root '..\..\.venv\Scripts\python.exe'
$python = if (Test-Path $venvPython) { $venvPython } else { 'python' }
& $python -m PyInstaller --noconfirm --clean --windowed --name CodexUsageHUD --paths src --icon assets\icon\pocket-codex.ico --add-data 'assets\icon;assets\icon' scripts\entrypoint.py
Compress-Archive -Path 'dist\CodexUsageHUD\*' -DestinationPath 'dist\CodexUsageHUD-portable.zip' -Force
$isccCommand = Get-Command iscc -ErrorAction SilentlyContinue
$isccCandidates = @(
    $isccCommand.Source,
    (Join-Path $env:LOCALAPPDATA 'Programs\Inno Setup 6\ISCC.exe'),
    (Join-Path ${env:ProgramFiles(x86)} 'Inno Setup 6\ISCC.exe'),
    (Join-Path $env:ProgramFiles 'Inno Setup 6\ISCC.exe')
) | Where-Object { $_ -and (Test-Path $_) } | Select-Object -First 1
if ($isccCandidates) { & $isccCandidates installer\CodexUsageHUD.iss }
$hashTargets = @('dist\CodexUsageHUD-portable.zip', 'dist\CodexUsageHUD-Setup.exe') | Where-Object { Test-Path $_ }
$hashTargets | ForEach-Object {
    $hash = Get-FileHash $_ -Algorithm SHA256
    "$($hash.Hash)  $(Split-Path $_ -Leaf)"
} | Set-Content 'dist\SHA256SUMS.txt' -Encoding utf8
