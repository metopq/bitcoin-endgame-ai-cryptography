"""Runnable entry point: Small Prime Finite-Field Elliptic-Curve Laboratory."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from endgame_lab import ecc_lab


def main() -> None:
    print(json.dumps(ecc_lab.run_demo(), indent=2))


if __name__ == "__main__":
    main()
