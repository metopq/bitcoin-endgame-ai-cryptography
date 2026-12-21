"""Experiment 3: Weak RNG vs. CSPRNG Statistical & Predictability Laboratory."""

from __future__ import annotations

import math
import secrets
from collections import Counter
from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class RngAuditMetrics:
    generator_name: str
    sample_count: int
    shannon_entropy_bits_per_byte: float
    monobit_ones_ratio: float
    chi_square_uniform: float
    predictable_next_value: bool


class ToyLCG:
    """Deliberately weak Linear Congruential Generator (educational counterexample ONLY)."""

    def __init__(self, seed: int) -> None:
        self.state = seed & 0xFFFFFFFF

    def next_u32(self) -> int:
        self.state = (1664525 * self.state + 1013904223) & 0xFFFFFFFF
        return self.state

    def next_bytes(self, n: int) -> bytes:
        out = bytearray()
        while len(out) < n:
            out.extend(self.next_u32().to_bytes(4, "big"))
        return bytes(out[:n])


class TruncatedLowBytePRNG:
    """Deliberately broken generator mimicking masked LSB entropy collapse."""

    def __init__(self, seed: int = 1337) -> None:
        self.lcg = ToyLCG(seed)

    def next_bytes(self, n: int) -> bytes:
        return bytes((self.lcg.next_u32() & 0x0F) for _ in range(n))


def analyze_byte_stream(name: str, data: bytes, predictable: bool) -> RngAuditMetrics:
    if not data:
        raise ValueError("Sample data cannot be empty.")
    counts = Counter(data)
    n = len(data)
    # Shannon entropy (max = 8.0 bits/byte)
    entropy = -sum((c / n) * math.log2(c / n) for c in counts.values())
    # Monobit ones ratio (ideal ≈ 0.5)
    ones = sum(b.bit_count() for b in data)
    ones_ratio = ones / (n * 8)
    # Chi-square against uniform 256 buckets
    expected = n / 256.0
    chi2 = sum(((counts.get(i, 0) - expected) ** 2) / expected for i in range(256))
    return RngAuditMetrics(
        generator_name=name,
        sample_count=n,
        shannon_entropy_bits_per_byte=round(entropy, 4),
        monobit_ones_ratio=round(ones_ratio, 4),
        chi_square_uniform=round(chi2, 2),
        predictable_next_value=predictable,
    )


def demonstrate_lcg_determinism(seed: int = 42) -> bool:
    """Show two ToyLCG instances with identical seed produce identical output streams."""
    a = ToyLCG(seed).next_bytes(32)
    b = ToyLCG(seed).next_bytes(32)
    return a == b


def run_demo(sample_size: int = 4096) -> Dict[str, object]:
    csprng_data = secrets.token_bytes(sample_size)
    lcg_data = ToyLCG(seed=12345).next_bytes(sample_size)
    trunc_data = TruncatedLowBytePRNG(seed=12345).next_bytes(sample_size)
    results: List[RngAuditMetrics] = [
        analyze_byte_stream("OS CSPRNG (secrets.token_bytes)", csprng_data, predictable=False),
        analyze_byte_stream("Deliberately Weak Toy LCG (32-bit)", lcg_data, predictable=True),
        analyze_byte_stream("Truncated 4-bit Masked PRNG", trunc_data, predictable=True),
    ]
    return {
        "lcg_seed_replay_identical": demonstrate_lcg_determinism(42),
        "audits": [r.__dict__ for r in results],
    }
