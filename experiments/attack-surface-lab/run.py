"""Educational Attack-Surface Laboratory (Strictly Synthetic Data).

Demonstrates:
1. Toy brute-force search on a deliberately tiny 16-bit keyspace (65,536 keys).
2. Statistical randomness testing (Shannon entropy, monobit balance, chi-square)
   comparing CSPRNG bytes against a deliberately weak/biased LCG.
3. Algebraic private-key recovery from synthetic ECDSA nonce reuse (k1 == k2).
4. Synthetic BIP32 non-hardened parent-key recovery math (why hardened paths matter).
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import time
from collections import Counter

SECP256K1_N = (
    0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
)


def toy_bruteforce_16bit(target_key: int = 0xA3C9) -> dict:
    """Brute-force a deliberately tiny 16-bit synthetic key via SHA-256."""
    if not (0 <= target_key < 65536):
        raise ValueError("target_key must be in [0, 65535]")
    target_digest = hashlib.sha256(target_key.to_bytes(2, "big")).digest()
    t0 = time.perf_counter()
    found = None
    attempts = 0
    for candidate in range(65536):
        attempts += 1
        if hashlib.sha256(candidate.to_bytes(2, "big")).digest() == target_digest:
            found = candidate
            break
    elapsed = time.perf_counter() - t0
    return {
        "keyspace_bits": 16,
        "keyspace_size": 65536,
        "target_key_hex": f"0x{target_key:04x}",
        "recovered_key_hex": f"0x{found:04x}" if found is not None else None,
        "attempts": attempts,
        "elapsed_seconds": round(elapsed, 6),
        "extrapolated_128bit_log10_years_at_1e18_hps": round(
            math.log10((2**127) / (1e18 * 31557600)), 2
        ),
    }


def _shannon_entropy(data: bytes) -> float:
    counts = Counter(data)
    n = len(data)
    return -sum((c / n) * math.log2(c / n) for c in counts.values())


def _monobit_ones_ratio(data: bytes) -> float:
    ones = sum(bin(b).count("1") for b in data)
    return ones / (len(data) * 8)


def _byte_chi_square(data: bytes) -> float:
    expected = len(data) / 256.0
    counts = Counter(data)
    return sum(((counts.get(i, 0) - expected) ** 2) / expected for i in range(256))


def statistical_randomness_comparison(sample_bytes: int = 4096) -> dict:
    """Compare OS CSPRNG bytes against a deliberately biased low-bit LCG."""
    secure_sample = os.urandom(sample_bytes)

    # Deliberately weak 16-bit LCG masked to low 6 bits (only 64 possible byte values)
    state = 1337
    weak_list = []
    for _ in range(sample_bytes):
        state = (1103515245 * state + 12345) & 0xFFFF
        weak_list.append((state >> 4) & 0x3F)
    weak_sample = bytes(weak_list)

    return {
        "sample_bytes": sample_bytes,
        "csprng": {
            "shannon_entropy_bits_per_byte": round(_shannon_entropy(secure_sample), 4),
            "monobit_ones_ratio": round(_monobit_ones_ratio(secure_sample), 4),
            "chi_square_255df": round(_byte_chi_square(secure_sample), 2),
        },
        "weak_biased_lcg": {
            "shannon_entropy_bits_per_byte": round(_shannon_entropy(weak_sample), 4),
            "monobit_ones_ratio": round(_monobit_ones_ratio(weak_sample), 4),
            "chi_square_255df": round(_byte_chi_square(weak_sample), 2),
        },
    }


def synthetic_ecdsa_nonce_reuse_demo() -> dict:
    """Recover a synthetic private scalar d from two signatures sharing nonce k."""
    d_true = 0x123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF
    k_reused = 0x0FEDCBA9876543210FEDCBA9876543210FEDCBA9876543210FEDCBA987654321
    r_synth = int.from_bytes(hashlib.sha256(b"synthetic-r-point").digest(), "big") % SECP256K1_N
    z1 = int.from_bytes(hashlib.sha256(b"synthetic-message-1").digest(), "big")
    z2 = int.from_bytes(hashlib.sha256(b"synthetic-message-2").digest(), "big")

    k_inv = pow(k_reused, -1, SECP256K1_N)
    s1 = (k_inv * (z1 + r_synth * d_true)) % SECP256K1_N
    s2 = (k_inv * (z2 + r_synth * d_true)) % SECP256K1_N

    k_recovered = ((z1 - z2) * pow((s1 - s2) % SECP256K1_N, -1, SECP256K1_N)) % SECP256K1_N
    d_recovered = ((s1 * k_recovered - z1) * pow(r_synth, -1, SECP256K1_N)) % SECP256K1_N

    return {
        "k_recovered_matches": k_recovered == k_reused,
        "d_recovered_matches": d_recovered == d_true,
    }


def synthetic_bip32_non_hardened_leak_demo() -> dict:
    """Demonstrate why leaking a non-hardened child private key + tweak recovers parent scalar."""
    parent_priv = 0x2468ACE02468ACE02468ACE02468ACE02468ACE02468ACE02468ACE02468ACE0
    il_tweak = int.from_bytes(hashlib.sha256(b"synthetic-bip32-il-tweak").digest(), "big") % SECP256K1_N
    child_priv = (parent_priv + il_tweak) % SECP256K1_N
    recovered_parent = (child_priv - il_tweak) % SECP256K1_N
    return {
        "parent_recovered_from_non_hardened_child": recovered_parent == parent_priv,
    }


def run_all() -> dict:
    return {
        "toy_bruteforce_16bit": toy_bruteforce_16bit(),
        "statistical_randomness": statistical_randomness_comparison(),
        "ecdsa_nonce_reuse": synthetic_ecdsa_nonce_reuse_demo(),
        "bip32_non_hardened_leak": synthetic_bip32_non_hardened_leak_demo(),
    }


if __name__ == "__main__":
    print(json.dumps(run_all(), indent=2))
