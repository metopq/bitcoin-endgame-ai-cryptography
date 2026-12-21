"""Experiment 2: Entropy & Search-Space Visualizer (classical vs. quantum)."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, List

SECONDS_PER_YEAR = 365.25 * 86400.0
UNIVERSE_AGE_YEARS = 1.38e10
ENTROPY_LEVELS = (32, 64, 128, 256)


@dataclass(frozen=True)
class EntropyComparisonRow:
    bits: int
    log10_keyspace: float
    grover_effective_bits: int
    log10_years_1e9_hps: float
    log10_years_1e12_hps: float
    log10_years_1e18_hps: float
    log10_years_1e21_hps: float
    exceeds_universe_age_at_1e21: bool


def compare_entropy_levels(levels: tuple[int, ...] = ENTROPY_LEVELS) -> List[EntropyComparisonRow]:
    rows: List[EntropyComparisonRow] = []
    uni_log10 = math.log10(UNIVERSE_AGE_YEARS)
    for b in levels:
        if b <= 0:
            raise ValueError("Entropy bit count must be positive.")
        log10_space = b * math.log10(2.0)

        def yrs(rate: float) -> float:
            return round(log10_space - math.log10(rate) - math.log10(SECONDS_PER_YEAR), 2)

        y21 = yrs(1e21)
        rows.append(
            EntropyComparisonRow(
                bits=b,
                log10_keyspace=round(log10_space, 2),
                grover_effective_bits=b // 2,
                log10_years_1e9_hps=yrs(1e9),
                log10_years_1e12_hps=yrs(1e12),
                log10_years_1e18_hps=yrs(1e18),
                log10_years_1e21_hps=y21,
                exceeds_universe_age_at_1e21=y21 >= uni_log10,
            )
        )
    return rows


def run_demo() -> Dict[str, object]:
    rows = compare_entropy_levels()
    return {
        "universe_age_log10_years": round(math.log10(UNIVERSE_AGE_YEARS), 2),
        "comparisons": [r.__dict__ for r in rows],
    }
