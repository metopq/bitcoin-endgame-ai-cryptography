"""Runnable entry point: Classical vs. Quantum Search-Space & Entropy Visualizer."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from endgame_lab import entropy_visualizer


def main() -> None:
    print(json.dumps(entropy_visualizer.run_demo(), indent=2))


if __name__ == "__main__":
    main()
