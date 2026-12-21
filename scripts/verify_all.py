"""One-command reproducibility and independent technical audit runner."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

REQUIRED_PATHS = [
    "README.md",
    "LICENSE",
    "CITATION.cff",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CHANGELOG.md",
    "requirements.txt",
    "pyproject.toml",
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
    "simulators/bitcoin-security-dashboard/build.py",
    "simulators/bitcoin-security-dashboard/index.html",
    "data/research-references/verified_repositories.json",
    "data/vulnerability-database/historical_vulnerabilities.json",
]

MANDATORY_PRIMARY_URLS = [
    "https://github.com/bitcoin/bips",
    "https://github.com/bitcoin/bitcoin",
    "https://github.com/bitcoin-core/secp256k1",
    "https://github.com/trezor/python-mnemonic",
    "https://csrc.nist.gov/projects/post-quantum-cryptography",
]


def main() -> int:
    print("=== BITCOIN ENDGAME — Independent Reproducibility & Technical Audit ===")

    # 1. Verify required architecture
    missing = [p for p in REQUIRED_PATHS if not (ROOT / p).exists()]
    if missing:
        print(f"[FAIL] Missing required paths: {missing}")
        return 1
    print(f"[PASS] All {len(REQUIRED_PATHS)} canonical repository paths exist.")

    # 2. Verify all 5 mandatory primary sources in README and research/primary-sources.md
    for doc in ("README.md", "research/primary-sources.md"):
        txt = (ROOT / doc).read_text(encoding="utf-8")
        for url in MANDATORY_PRIMARY_URLS:
            if url not in txt:
                print(f"[FAIL] Missing mandatory URL {url} in {doc}")
                return 1
    print("[PASS] All 5 mandatory official primary-source URLs verified in README & primary-sources.md.")

    # 3. Run all 7 experiment runners
    exp_runners = sorted((ROOT / "experiments").glob("*/run.py"))
    for runner in exp_runners:
        res = subprocess.run([sys.executable, str(runner)], capture_output=True, text=True, check=True)
        json.loads(res.stdout)
    print(f"[PASS] All {len(exp_runners)} modular experiment runners returned valid JSON.")

    # 4. Rebuild dashboard
    subprocess.run(
        [sys.executable, str(ROOT / "simulators/bitcoin-security-dashboard/build.py")],
        check=True,
    )
    print("[PASS] Offline interactive dashboard rebuilt cleanly.")

    # 5. Run full unittest suite
    subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"], cwd=ROOT, check=True)
    print("[PASS] Full automated unit, integration, and audit test suite passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
