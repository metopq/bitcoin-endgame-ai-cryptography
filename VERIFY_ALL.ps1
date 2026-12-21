$ErrorActionPreference = "Stop"

Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host "BITCOIN ENDGAME — WINDOWS COMPLETE VERIFICATION RUNNER" -ForegroundColor Cyan
Write-Host "========================================================================" -ForegroundColor Cyan

$pyExe = if (Test-Path ".\.venv\Scripts\python.exe") { ".\.venv\Scripts\python.exe" } else { "python" }
$failures = 0

function Invoke-Step {
    param(
        [string]$Label,
        [scriptblock]$Action
    )
    Write-Host "`n--- $Label ---" -ForegroundColor Cyan
    try {
        & $Action
        if ($LASTEXITCODE -ne 0) {
            Write-Host "[FAIL] $Label (exit code $LASTEXITCODE)" -ForegroundColor Red
            $script:failures++
        } else {
            Write-Host "[PASS] $Label" -ForegroundColor Green
        }
    } catch {
        Write-Host "[FAIL] $Label : $_" -ForegroundColor Red
        $script:failures++
    }
}

Invoke-Step "Python Environment Check" {
    & $pyExe --version
}

Invoke-Step "Repository Automated Verification (verify_all.py)" {
    & $pyExe verify_all.py
}

Invoke-Step "Automated Cryptographic & Audit Test Suite" {
    & $pyExe -m unittest discover -s tests -v
}

Invoke-Step "Unified 10-Lab CLI Smoke Run" {
    & $pyExe -m endgame_lab.cli --experiment all | Out-Null
}

Write-Host "`n========================================================================" -ForegroundColor Cyan
Write-Host "WINDOWS VERIFICATION SUMMARY" -ForegroundColor Cyan
Write-Host "========================================================================" -ForegroundColor Cyan
if ($failures -gt 0) {
    Write-Host "OVERALL STATUS: FAIL ($failures step(s) failed)" -ForegroundColor Red
    exit 1
}

Write-Host "OVERALL STATUS: PASS (all automated Windows checks succeeded)" -ForegroundColor Green
Write-Host "NOTE: Scientific accuracy, documentation quality, and threat models still require manual peer review." -ForegroundColor Yellow
exit 0
