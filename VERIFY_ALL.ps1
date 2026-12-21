$ErrorActionPreference = "Stop"

Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host "BITCOIN ENDGAME - WINDOWS COMPLETE VERIFICATION RUNNER" -ForegroundColor Cyan
Write-Host "========================================================================" -ForegroundColor Cyan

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
    Write-Host "[FAIL] No real Python 3.10+ interpreter found (WindowsApps Store alias skipped)." -ForegroundColor Red
    Write-Host "Install Python 3.12 with: winget install -e --id Python.Python.3.12" -ForegroundColor Yellow
    exit 1
}

$isPyLauncher = ((Split-Path $pyExe -Leaf) -ieq "py.exe")
$failures = 0

function Invoke-Step {
    param(
        [string]$Label,
        [string[]]$PyArgs
    )
    Write-Host ""
    Write-Host "--- $Label ---" -ForegroundColor Cyan
    if ($isPyLauncher) {
        & $pyExe -3 @PyArgs
    } else {
        & $pyExe @PyArgs
    }
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[FAIL] $Label (exit code $LASTEXITCODE)" -ForegroundColor Red
        $script:failures++
    } else {
        Write-Host "[PASS] $Label" -ForegroundColor Green
    }
}

Invoke-Step -Label "Python Environment Check" -PyArgs @("--version")
Invoke-Step -Label "Repository Automated Verification (verify_all.py)" -PyArgs @("verify_all.py")
Invoke-Step -Label "Automated Cryptographic and Audit Test Suite" -PyArgs @("-m", "unittest", "discover", "-s", "tests", "-v")
Invoke-Step -Label "Unified 10-Lab CLI Smoke Run" -PyArgs @("-m", "endgame_lab.cli", "--experiment", "all")

Write-Host ""
Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host "WINDOWS VERIFICATION SUMMARY" -ForegroundColor Cyan
Write-Host "========================================================================" -ForegroundColor Cyan

if ($failures -gt 0) {
    Write-Host "OVERALL STATUS: FAIL ($failures step(s) failed)" -ForegroundColor Red
    exit 1
}

Write-Host "OVERALL STATUS: PASS (all automated Windows checks succeeded)" -ForegroundColor Green
Write-Host "NOTE: Scientific accuracy, documentation quality, and threat models still require manual peer review." -ForegroundColor Yellow
exit 0
