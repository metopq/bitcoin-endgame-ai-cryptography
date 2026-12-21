$ErrorActionPreference = "Stop"

Write-Host "=== Running Bitcoin Endgame Automated Test Suite ===" -ForegroundColor Cyan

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

if ((Split-Path $pyExe -Leaf) -ieq "py.exe") {
    & $pyExe -3 -m unittest discover -s tests -v
} else {
    & $pyExe -m unittest discover -s tests -v
}
$code = $LASTEXITCODE

if ($code -ne 0) {
    Write-Host "[FAIL] Automated test suite failed with exit code $code" -ForegroundColor Red
    exit $code
}

Write-Host "[PASS] All automated tests passed." -ForegroundColor Green
exit 0
