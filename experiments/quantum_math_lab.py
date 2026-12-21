"""
Quantum Mathematics Simulator: Grover Amplification & Classical Period-Finding Analog.

Verifies exact Grover rotation angle theta = arcsin(1/sqrt(N)), optimal iteration
count k* = floor(pi/4 * sqrt(N)), success probability P(k) = sin^2((2k+1)theta),
and demonstrates the modular period-finding step underlying Shor's algorithm on N=15.
"""

from __future__ import annotations

import math
from typing import Tuple


def grover_probability(n_space: int, iterations: int) -> float:
    theta = math.asin(1.0 / math.sqrt(n_space))
    return math.sin((2 * iterations + 1) * theta) ** 2


def grover_optimal_iterations(n_space: int) -> Tuple[int, float]:
    theta = math.asin(1.0 / math.sqrt(n_space))
    k_opt = int(round(math.pi / (4.0 * theta) - 0.5))
    return k_opt, grover_probability(n_space, k_opt)


def find_modular_period(a: int, modulus: int) -> int:
    """Educational period r such that a^r == 1 (mod modulus) (small integers only)."""
    if math.gcd(a, modulus) != 1:
        raise ValueError("a and modulus must be coprime.")
    val = a % modulus
    r = 1
    while val != 1:
        val = (val * a) % modulus
        r += 1
    return r


def shor_factor_small_n(n: int = 15, base_a: int = 7) -> Tuple[int, int, int]:
    """Demonstrate Shor's post-processing step (GCD with a^(r/2) +/- 1) on tiny N=15."""
    r = find_modular_period(base_a, n)
    assert r % 2 == 0, "Period must be even."
    half = pow(base_a, r // 2, n)
    p = math.gcd(half - 1, n)
    q = math.gcd(half + 1, n)
    assert p * q == n
    return r, p, q


def main() -> None:
    print("=== Quantum Mathematics Simulator ===")
    for bits in (8, 12, 16):
        n_space = 1 << bits
        k_opt, prob = grover_optimal_iterations(n_space)
        print(f"  Grover N=2^{bits:<2} ({n_space:>5}): optimal k*={k_opt:>3}, success P(k*)={prob:.6f}")

    r, p, q = shor_factor_small_n(15, 7)
    print(f"  Shor analog on N=15 (a=7): period r={r}, factors=({p}, {q})")


if __name__ == "__main__":
    main()
