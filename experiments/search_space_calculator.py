"""
Search-Space & Exhaustion-Time Calculator.

Computes exact log10 years required to exhaust 32-bit, 64-bit, 128-bit,
and 256-bit entropy spaces across classical guessing rates from 10^6 to 10^21 H/s,
and compares valid entropy space (2^ENT) against total mnemonic word strings (2048^MS).
"""

from __future__ import annotations

import math
from typing import Dict, List

SECONDS_PER_YEAR: float = 365.25 * 86400.0
UNIVERSE_AGE_YEARS: float = 1.38e10
GUESS_RATES: List[float] = [1e6, 1e9, 1e12, 1e18, 1e21]
ENTROPY_BITS: List[int] = [32, 64, 128, 256]


def log10_exhaustion_years(bits: int, guesses_per_sec: float) -> float:
    """Return log10(years) to search 100% of a 2^bits space at constant rate."""
    return bits * math.log10(2.0) - math.log10(guesses_per_sec) - math.log10(SECONDS_PER_YEAR)


def valid_vs_total_mnemonic_space(ent_bits: int) -> Dict[str, float]:
    """Compare valid entropy combinations (2^ENT) vs total word strings (2^(ENT+CS))."""
    cs_bits = ent_bits // 32
    total_bits = ent_bits + cs_bits
    return {
        "ent_bits": float(ent_bits),
        "cs_bits": float(cs_bits),
        "total_bits": float(total_bits),
        "log10_valid": round(ent_bits * math.log10(2.0), 2),
        "log10_total": round(total_bits * math.log10(2.0), 2),
        "invalid_fraction": round(1.0 - (2.0 ** (-cs_bits)), 6),
    }


def main() -> None:
    print("=== Search-Space Exhaustion Time (log10 years; Universe age ≈ 10.14) ===")
    header = "Rate (H/s) | " + " | ".join(f"{b:>3}-bit" for b in ENTROPY_BITS)
    print(header)
    print("-" * len(header))
    for rate in GUESS_RATES:
        vals = " | ".join(f"{log10_exhaustion_years(b, rate):>7.2f}" for b in ENTROPY_BITS)
        print(f"{rate:>10.0e} | {vals}")

    print("\n=== Valid Checksum Space vs. Total Dictionary Permutations ===")
    for ent in (128, 256):
        s = valid_vs_total_mnemonic_space(ent)
        print(
            f"  ENT={int(s['ent_bits'])}: valid≈10^{s['log10_valid']} vs "
            f"total≈10^{s['log10_total']} ({s['invalid_fraction']:.4%} rejected by checksum)"
        )


if __name__ == "__main__":
    main()
