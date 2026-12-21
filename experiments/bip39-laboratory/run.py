"""Runnable entry point: BIP-39 Entropy, Checksum, 11-Bit Indexing & Seed Derivation Laboratory."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from endgame_lab import bip39_lab


def main() -> None:
    print(json.dumps(bip39_lab.run_demo(), indent=2))


if __name__ == "__main__":
    main()
