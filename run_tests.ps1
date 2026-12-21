$ErrorActionPreference = "Stop"

Write-Host "=== Running Bitcoin Endgame Automated Test Suite ===" -ForegroundColor Cyan

$pyExe = if (Test-Path ".\.venv\Scripts\python.exe") { ".\.venv\Scripts\python.exe" } else { "python" }

& $pyExe -m unittest discover -s tests -v
$code = $LASTEXITCODE

if ($code -ne 0) {
    Write-Host "[FAIL] Automated test suite failed with exit code $code" -ForegroundColor Red
    exit $code
}

Write-Host "[PASS] All automated tests passed." -ForegroundColor Green
exit 0
