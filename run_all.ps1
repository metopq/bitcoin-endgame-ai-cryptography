$ErrorActionPreference = "Stop"

Write-Host "=== Running All Bitcoin Endgame Educational Laboratories ===" -ForegroundColor Cyan

function Get-PythonExe {
    if (Test-Path ".\.venv\Scripts\python.exe") {
        return (Resolve-Path ".\.venv\Scripts\python.exe").Path
    }
    foreach ($name in @("py", "python", "python3")) {
        $cmds = Get-Command $name -All -ErrorAction SilentlyContinue
        foreach ($c in $cmds) {
            if ($c.Source -and ($c.Source -notlike "*\Microsoft\WindowsApps\*")) {
                return $c.Source
            }
        }
    }
    return $null
}

$pyExe = Get-PythonExe
if (-not $pyExe) {
    Write-Host "[FAIL] Python 3.10+ not found. Run winget install -e --id Python.Python.3.12 then .\setup.ps1" -ForegroundColor Red
    exit 1
}

function Invoke-Py {
    param([string[]]$PyArgs)
    if ((Split-Path $pyExe -Leaf) -ieq "py.exe") {
        & $pyExe -3 @PyArgs | Out-Host
    } else {
        & $pyExe @PyArgs | Out-Host
    }
    return $LASTEXITCODE
}

Write-Host ""
Write-Host "[1/3] Running unified CLI across all 10 educational laboratories..." -ForegroundColor Cyan
$rc = Invoke-Py @("-m", "endgame_lab.cli", "--experiment", "all")
if ($rc -ne 0) {
    Write-Host "[FAIL] Unified CLI failed with exit code $rc" -ForegroundColor Red
    exit $rc
}

Write-Host ""
Write-Host "[2/3] Rebuilding standalone Bitcoin Security Dashboard..." -ForegroundColor Cyan
$rc = Invoke-Py @("simulators\bitcoin-security-dashboard\build.py")
if ($rc -ne 0) {
    Write-Host "[FAIL] Dashboard build failed with exit code $rc" -ForegroundColor Red
    exit $rc
}

Write-Host ""
Write-Host "[3/3] Running automated repository verification..." -ForegroundColor Cyan
$rc = Invoke-Py @("verify_all.py")
if ($rc -ne 0) {
    Write-Host "[FAIL] Repository verification failed with exit code $rc" -ForegroundColor Red
    exit $rc
}

Write-Host ""
Write-Host "[PASS] All laboratories, dashboard build, and verification checks completed." -ForegroundColor Green
exit 0
