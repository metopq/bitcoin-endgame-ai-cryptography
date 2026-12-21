"""Runnable entry point: Pure-Python Quantum Statevector, Grover & Shor Analog Simulator."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from endgame_lab import quantum_sim


def main() -> None:
    print(json.dumps(quantum_sim.run_demo(), indent=2))


if __name__ == "__main__":
    main()
