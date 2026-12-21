"""Unified CLI for running all 10 educational Bitcoin Endgame cryptographic experiments."""

from __future__ import annotations

import argparse
import json
from typing import Callable, Dict

from endgame_lab import (
    ai_cryptanalysis_lab,
    bip39_lab,
    btc_security_flow,
    ecc_lab,
    entropy_visualizer,
    future_threat_dashboard,
    pqc_comparison,
    quantum_sim,
    vuln_database,
    weak_rng_lab,
)

EXPERIMENTS: Dict[str, Callable[[], Dict[str, object]]] = {
    "bip39": bip39_lab.run_demo,
    "entropy": entropy_visualizer.run_demo,
    "weak-rng": weak_rng_lab.run_demo,
    "ecc": ecc_lab.run_demo,
    "quantum": quantum_sim.run_demo,
    "ai-crypt": ai_cryptanalysis_lab.run_demo,
    "btc-flow": btc_security_flow.run_demo,
    "pqc": pqc_comparison.run_demo,
    "vulns": vuln_database.run_demo,
    "dashboard": future_threat_dashboard.run_demo,
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Bitcoin Endgame Educational Cryptographic Laboratory")
    parser.add_argument(
        "--experiment",
        choices=list(EXPERIMENTS.keys()) + ["all"],
        default="all",
        help="Experiment to run (default: all)",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    selected = list(EXPERIMENTS.keys()) if args.experiment == "all" else [args.experiment]
    output = {name: EXPERIMENTS[name]() for name in selected}

    if args.json:
        print(json.dumps(output, indent=2))
    else:
        for name, res in output.items():
            print(f"\n=== [{name.upper()}] ===")
            print(json.dumps(res, indent=2)[:800])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
