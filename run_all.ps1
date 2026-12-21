$ErrorActionPreference = "Stop"

Write-Host "=== Running All Bitcoin Endgame Educational Laboratories ===" -ForegroundColor Cyan

$pyExe = if (Test-Path ".\.venv\Scripts\python.exe") { ".\.venv\Scripts\python.exe" } else { "python" }

Write-Host "`n[1/3] Running unified CLI across all 10 educational laboratories..." -ForegroundColor Cyan
& $pyExe -m endgame_lab.cli --experiment all
if ($LASTEXITCODE -ne 0) {
    Write-Host "[FAIL] Unified CLI failed with exit code $LASTEXITCODE" -ForegroundColor Red
    exit $LASTEXITCODE
}

Write-Host "`n[2/3] Rebuilding standalone Bitcoin Security Dashboard..." -ForegroundColor Cyan
& $pyExe simulators\bitcoin-security-dashboard\build.py
if ($LASTEXITCODE -ne 0) {
    Write-Host "[FAIL] Dashboard build failed with exit code $LASTEXITCODE" -ForegroundColor Red
    exit $LASTEXITCODE
}

Write-Host "`n[3/3] Running automated repository verification..." -ForegroundColor Cyan
& $pyExe verify_all.py
if ($LASTEXITCODE -ne 0) {
    Write-Host "[FAIL] Repository verification failed with exit code $LASTEXITCODE" -ForegroundColor Red
    exit $LASTEXITCODE
}

Write-Host "`n[PASS] All laboratories, dashboard build, and verification checks completed." -ForegroundColor Green
exit 0
