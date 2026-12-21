# Windows 10/11 PowerShell Verification & Execution Guide

**Repository:** `https://github.com/metopq/bitcoin-endgame-ai-cryptography`  
**Maintainer:** Rashid (`@metopq`)

All core cryptographic laboratories and automated tests use **Python 3.10+ standard library only** (zero required third-party runtime dependencies). All `.ps1` scripts in this repository use strict ASCII encoding for full compatibility with Windows PowerShell 5.1 and PowerShell 7+.

---

## 1. Prerequisite: Install Real Python 3.10+ on Windows

Windows 10/11 includes a placeholder Microsoft Store alias at `...\Microsoft\WindowsApps\python.exe` that prints *"Python was not found"* if Python is not actually installed. If you have not installed Python yet, run:

```powershell
winget install -e --id Python.Python.3.12
```

Close and reopen PowerShell after installation, then verify:

```powershell
py -3 --version
```

*(Optional: disable the Microsoft Store stubs under **Settings -> Apps -> Advanced app settings -> App execution aliases** by toggling off `python.exe` and `python3.exe`.)*

---

## 2. Clone and Run Full Verification

```powershell
git clone https://github.com/metopq/bitcoin-endgame-ai-cryptography.git
cd bitcoin-endgame-ai-cryptography
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

.\setup.ps1
.\VERIFY_ALL.ps1
.\run_all.ps1
```

---

## 3. Individual Script Reference

| Script | Purpose | Expected Exit Code |
| --- | --- | --- |
| `.\setup.ps1` | Detects real Python 3.10+ (skipping `WindowsApps` stub), creates `.venv`, and installs optional `requirements.txt` packages. | `0` on success, `1` if Python 3.10+ is missing |
| `.\VERIFY_ALL.ps1` | Runs Python version check, root `verify_all.py`, full `unittest` suite, and unified 10-lab CLI smoke run. | `0` on full pass, `1` on any failure |
| `.\run_tests.ps1` | Executes `python -m unittest discover -s tests -v`. | `0` when all tests pass |
| `.\run_all.ps1` | Executes all 10 educational labs, rebuilds `simulators\bitcoin-security-dashboard\index.html`, and runs `verify_all.py`. | `0` on success |
| `.\push-update.ps1` | Stages all changes and pushes to `https://github.com/metopq/bitcoin-endgame-ai-cryptography`. | `0` on successful push |

---

## 4. Direct Python Commands (Without `.ps1` Wrappers)

```powershell
.\.venv\Scripts\python.exe verify_all.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m endgame_lab.cli --experiment all
```
