$ErrorActionPreference = "Stop"

Write-Host "=== Setting up Bitcoin Endgame Research Environment ===" -ForegroundColor Cyan

$pythonCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $pythonCmd) {
    $pythonCmd = Get-Command py -ErrorAction SilentlyContinue
}
if (-not $pythonCmd) {
    Write-Error "Python 3.10+ was not found in PATH. Install Python 3.10 or newer first."
    exit 1
}

$pyExe = $pythonCmd.Source
$versionOut = & $pyExe -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"
Write-Host "[INFO] Detected Python $versionOut ($pyExe)" -ForegroundColor Gray

if (-not (Test-Path ".venv")) {
    Write-Host "[INFO] Creating virtual environment in .venv..." -ForegroundColor Cyan
    & $pyExe -m venv .venv
}

$venvPython = Join-Path (Resolve-Path ".venv") "Scripts\python.exe"
if (-not (Test-Path $venvPython)) {
    Write-Error "Virtual environment Python not found at $venvPython"
    exit 1
}

& $venvPython -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) {
    Write-Error "pip upgrade failed with exit code $LASTEXITCODE"
    exit $LASTEXITCODE
}

Write-Host "[INFO] Core laboratories use Python standard library only (zero required runtime dependencies)." -ForegroundColor Green
if (Test-Path "requirements.txt") {
    Write-Host "[INFO] Installing optional plotting/dev dependencies from requirements.txt..." -ForegroundColor Cyan
    & $venvPython -m pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        Write-Warning "Optional dependency installation exited with code $LASTEXITCODE; core stdlib laboratories remain runnable."
    }
}

Write-Host "[PASS] Environment setup complete. Activate with: .\.venv\Scripts\Activate.ps1" -ForegroundColor Green
exit 0
