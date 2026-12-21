"""Repository-wide verification runner for bitcoin-endgame-ai-cryptography.

Automatically discovers and compiles every Python file, validates structured
configuration and data files, checks required documentation and internal
Markdown links, executes all modular experiments, rebuilds the standalone
security dashboard, and runs the full automated test suite.

Note on scope: automated verification validates syntax, imports, deterministic
cryptographic math, test suites, file presence, and internal links. Scientific
accuracy, documentation prose quality, and security threat models still require
periodic human peer review.
"""

from __future__ import annotations

import json
import py_compile
import re
import subprocess
import sys
try:
    import tomllib
except ModuleNotFoundError:
    tomllib = None
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "CITATION.cff",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CHANGELOG.md",
    "requirements.txt",
    "pyproject.toml",
    "verify_all.py",
    "setup.ps1",
    "run_tests.ps1",
    "run_all.ps1",
    "VERIFY_ALL.ps1",
    "docs/architecture.md",
    "docs/bitcoin-cryptography.md",
    "docs/bip39-mathematics.md",
    "docs/ai-cryptanalysis.md",
    "docs/quantum-threat.md",
    "docs/satoshi-wallet-security.md",
    "docs/post-quantum-bitcoin.md",
    "docs/independent-audit.md",
    "research/literature-review.md",
    "research/github-landscape.md",
    "research/mathematical-analysis.md",
    "research/historical-vulnerabilities.md",
    "research/future-threat-model.md",
    "research/research-hypotheses.md",
    "research/primary-sources.md",
    "source-analysis/repository-comparison.md",
    "experiments/bip39-laboratory/run.py",
    "experiments/entropy-visualizer/run.py",
    "experiments/weak-rng/run.py",
    "experiments/elliptic-curve-toy-model/run.py",
    "experiments/quantum-simulator/run.py",
    "experiments/ai-cryptanalysis/run.py",
    "experiments/post-quantum-comparison/run.py",
    "experiments/attack-surface-lab/run.py",
    "simulators/bitcoin-security-dashboard/build.py",
    "simulators/bitcoin-security-dashboard/index.html",
    "data/research-references/verified_repositories.json",
    "data/vulnerability-database/historical_vulnerabilities.json",
    "reports/COMPLETE_FILE_AUDIT.md",
    "reports/FINAL_VERIFICATION_REPORT.md",
    "experiments/attack-surface-lab/run.py",
    "research/attack_surface/ATTACK_SURFACE_CONCLUSION.md",
    "research/attack_surface/ATTACK_METHODS_DATABASE.md",
    "research/attack_surface/06-mathematical-security-comparison.md",
    "research/attack_surface/05-historical-wallet-vulnerabilities.md",
    "research/attack_surface/04-ai-assisted-cryptanalysis.md",
    "research/attack_surface/03-bitcoin-cryptographic-attacks.md",
    "research/attack_surface/02-bip39-seed-phrase-compromise-methods.md",
    "research/attack_surface/01-private-key-compromise-methods.md",
    "reports/EXECUTION_RESULTS.md",
    "POWERSHELL_GUIDE.md",
    "reports/FINAL_RESEARCH_FINDINGS.md",
    "research/FINAL_CONCLUSION.md",
    "FINAL_SUMMARY.md",
]

MANDATORY_PRIMARY_URLS = [
    "https://github.com/bitcoin/bips",
    "https://github.com/bitcoin/bitcoin",
    "https://github.com/bitcoin-core/secp256k1",
    "https://github.com/trezor/python-mnemonic",
    "https://csrc.nist.gov/projects/post-quantum-cryptography",
]

EXPERIMENT_SCRIPTS = [
    "experiments/bip39-laboratory/run.py",
    "experiments/entropy-visualizer/run.py",
    "experiments/weak-rng/run.py",
    "experiments/elliptic-curve-toy-model/run.py",
    "experiments/quantum-simulator/run.py",
    "experiments/ai-cryptanalysis/run.py",
    "experiments/post-quantum-comparison/run.py",
    "experiments/attack-surface-lab/run.py",
]

MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)")


def discover_python_files() -> list[Path]:
    """Return all repository Python files excluding caches and virtualenvs."""
    excluded = {".git", ".venv", "venv", "__pycache__", ".pytest_cache"}
    return sorted(
        p
        for p in ROOT.rglob("*.py")
        if not any(part in excluded for part in p.parts)
    )


def check_required_files() -> list[str]:
    missing = [rel for rel in REQUIRED_FILES if not (ROOT / rel).exists()]
    return [f"Missing required file: {m}" for m in missing]


def compile_all_python(py_files: list[Path]) -> list[str]:
    errors: list[str] = []
    for path in py_files:
        try:
            py_compile.compile(str(path), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"Compile error in {path.relative_to(ROOT)}: {exc}")
    return errors



def check_ps1_ascii() -> list[str]:
    """Ensure all PowerShell scripts are pure ASCII for Windows PowerShell 5.1 safety."""
    errors: list[str] = []
    for ps1 in sorted(ROOT.rglob("*.ps1")):
        if ".git" in ps1.parts or ".venv" in ps1.parts:
            continue
        try:
            ps1.read_text(encoding="utf-8").encode("ascii")
        except UnicodeEncodeError as exc:
            errors.append(f"Non-ASCII character in {ps1.relative_to(ROOT)}: {exc}")
    return errors

def check_structured_files() -> list[str]:
    errors: list[str] = []
    for json_path in sorted(ROOT.rglob("*.json")):
        if ".git" in json_path.parts or ".venv" in json_path.parts:
            continue
        try:
            json.loads(json_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {json_path.relative_to(ROOT)}: {exc}")

    pyproject = ROOT / "pyproject.toml"
    try:
        if tomllib is not None:
            tomllib.loads(pyproject.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"Invalid TOML in pyproject.toml: {exc}")

    return errors


def check_markdown_links_and_sources() -> list[str]:
    errors: list[str] = []
    excluded = {".git", ".venv", "venv"}
    for md_path in sorted(ROOT.rglob("*.md")):
        if any(part in excluded for part in md_path.parts):
            continue
        text = md_path.read_text(encoding="utf-8")
        for target in MD_LINK_RE.findall(text):
            target = target.strip()
            if (
                not target
                or target.startswith(("http://", "https://", "mailto:", "#"))
            ):
                continue
            resolved = (md_path.parent / target).resolve()
            if not resolved.exists():
                errors.append(
                    f"Broken Markdown link in {md_path.relative_to(ROOT)}: {target}"
                )

    for rel in ("README.md", "research/primary-sources.md"):
        content = (ROOT / rel).read_text(encoding="utf-8")
        for url in MANDATORY_PRIMARY_URLS:
            if url not in content:
                errors.append(f"Missing mandatory primary URL in {rel}: {url}")

    return errors


def run_experiments_and_dashboard() -> list[str]:
    errors: list[str] = []
    for rel in EXPERIMENT_SCRIPTS + ["simulators/bitcoin-security-dashboard/build.py"]:
        proc = subprocess.run(
            [sys.executable, str(ROOT / rel)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            errors.append(
                f"Execution failed ({proc.returncode}) for {rel}: "
                f"{(proc.stderr or proc.stdout).strip()[:300]}"
            )
    return errors


def run_unit_tests() -> tuple[int, int, int, list[str]]:
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=str(ROOT / "tests"), pattern="test_*.py")
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    errors: list[str] = []
    for test, tb in result.failures + result.errors:
        errors.append(f"Test failure: {test} -> {tb.splitlines()[-1]}")
    passed = result.testsRun - len(result.failures) - len(result.errors)
    return result.testsRun, passed, len(result.failures) + len(result.errors), errors


def main() -> int:
    print("=" * 72)
    print("BITCOIN ENDGAME — AUTOMATED REPOSITORY VERIFICATION")
    print("=" * 72)
    print(f"Python: {sys.version.split()[0]}  |  Root: {ROOT}")

    all_errors: list[str] = []

    py_files = discover_python_files()
    print(f"\n[1/5] Compiling {len(py_files)} Python files...")
    compile_errors = compile_all_python(py_files)
    all_errors.extend(compile_errors)
    print(f"      -> {'PASS' if not compile_errors else 'FAIL'} ({len(py_files)} checked, {len(compile_errors)} errors)")

    print("\n[2/5] Checking required files, JSON, and TOML...")
    struct_errors = check_required_files() + check_structured_files() + check_ps1_ascii()
    all_errors.extend(struct_errors)
    print(f"      -> {'PASS' if not struct_errors else 'FAIL'} ({len(struct_errors)} issues)")

    print("\n[3/5] Checking internal Markdown links and mandatory primary sources...")
    md_errors = check_markdown_links_and_sources()
    all_errors.extend(md_errors)
    print(f"      -> {'PASS' if not md_errors else 'FAIL'} ({len(md_errors)} issues)")

    print("\n[4/5] Running modular experiments and rebuilding security dashboard...")
    exp_errors = run_experiments_and_dashboard()
    all_errors.extend(exp_errors)
    print(f"      -> {'PASS' if not exp_errors else 'FAIL'} ({len(EXPERIMENT_SCRIPTS) + 1} scripts run)")

    print("\n[5/5] Running automated cryptographic & integrity test suite...")
    total_tests, passed_tests, failed_tests, test_errors = run_unit_tests()
    all_errors.extend(test_errors)

    print("\n" + "=" * 72)
    print("VERIFICATION SUMMARY")
    print("=" * 72)
    print(f"Python files compiled : {len(py_files)}")
    print(f"Unit/Math/Audit tests : {passed_tests}/{total_tests} passed ({failed_tests} failed)")
    print(f"Total automated errors: {len(all_errors)}")
    print(
        "Manual review note    : Documentation prose, scientific claims, and security\n"
        "                        threat models require human review beyond automated checks."
    )

    if all_errors:
        print("\nFAILURES DETECTED:")
        for err in all_errors:
            print(f"  - {err}")
        return 1

    print("\nOVERALL AUTOMATED STATUS: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
