$ErrorActionPreference = "Stop"

Write-Host "=== Setting up Bitcoin Endgame Research Environment ===" -ForegroundColor Cyan

function Find-RealPython {
    $candidates = @()
    if (Test-Path ".\.venv\Scripts\python.exe") {
        $candidates += (Resolve-Path ".\.venv\Scripts\python.exe").Path
    }
    foreach ($name in @("py", "python", "python3")) {
        $cmds = Get-Command $name -All -ErrorAction SilentlyContinue
        foreach ($c in $cmds) {
            if ($c.Source -and ($c.Source -notlike "*\Microsoft\WindowsApps\*")) {
                $candidates += $c.Source
            }
        }
    }
    foreach ($exe in ($candidates | Select-Object -Unique)) {
        try {
            $args = if ((Split-Path $exe -Leaf) -ieq "py.exe") { @("-3", "-c", "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')") } else { @("-c", "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')") }
            $ver = & $exe @args 2>$null
            if ($LASTEXITCODE -eq 0 -and $ver -match '^\d+\.\d+$') {
                $parts = $ver.Split('.')
                if ([int]$parts[0] -gt 3 -or ([int]$parts[0] -eq 3 -and [int]$parts[1] -ge 10)) {
                    return @{ Exe = $exe; IsPyLauncher = ((Split-Path $exe -Leaf) -ieq "py.exe"); Version = $ver }
                }
            }
        } catch {
            continue
        }
    }
    return $null
}

$pyInfo = Find-RealPython
if (-not $pyInfo) {
    Write-Host "[FAIL] No real Python 3.10+ interpreter found (WindowsApps Store alias skipped)." -ForegroundColor Red
    Write-Host "Install Python 3.12 on Windows with:" -ForegroundColor Yellow
    Write-Host "  winget install -e --id Python.Python.3.12" -ForegroundColor White
    Write-Host "Then reopen PowerShell and re-run .\setup.ps1" -ForegroundColor Yellow
    exit 1
}

Write-Host "[INFO] Detected Python $($pyInfo.Version) ($($pyInfo.Exe))" -ForegroundColor Gray

if (-not (Test-Path ".venv\Scripts\python.exe")) {
    Write-Host "[INFO] Creating virtual environment in .venv..." -ForegroundColor Cyan
    if ($pyInfo.IsPyLauncher) {
        & $pyInfo.Exe -3 -m venv .venv
    } else {
        & $pyInfo.Exe -m venv .venv
    }
    if ($LASTEXITCODE -ne 0 -or -not (Test-Path ".venv\Scripts\python.exe")) {
        Write-Host "[FAIL] Virtual environment creation failed." -ForegroundColor Red
        exit 1
    }
}

$venvPython = (Resolve-Path ".venv\Scripts\python.exe").Path
& $venvPython -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) {
    Write-Warning "pip upgrade exited with code $LASTEXITCODE; continuing."
}

Write-Host "[INFO] Core laboratories use Python standard library only (zero required runtime dependencies)." -ForegroundColor Green
if (Test-Path "requirements.txt") {
    Write-Host "[INFO] Installing optional plotting/dev dependencies from requirements.txt..." -ForegroundColor Cyan
    & $venvPython -m pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        Write-Warning "Optional dependency installation exited with code $LASTEXITCODE; core stdlib laboratories remain runnable."
    }
}

Write-Host "[PASS] Environment setup complete." -ForegroundColor Green
exit 0
