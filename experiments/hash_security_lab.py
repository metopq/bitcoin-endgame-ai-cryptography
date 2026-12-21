"""
Hash-Function Security & Avalanche Property Laboratory.

Measures single-bit flip Hamming distance (avalanche effect) on SHA-256
and double SHA-256 (HASH256), verifies HMAC-SHA512 & PBKDF2-HMAC-SHA512,
and demonstrates birthday-paradox collision bounds vs. preimage resistance.
"""

from __future__ import annotations

import hashlib
import hmac
import math
import time


def hamming_distance_bytes(a: bytes, b: bytes) -> int:
    return sum((x ^ y).bit_count() for x, y in zip(a, b))


def double_sha256(data: bytes) -> bytes:
    return hashlib.sha256(hashlib.sha256(data).digest()).digest()


def measure_sha256_avalanche(trials: int = 256) -> float:
    """Flip 1 bit across synthetic messages and measure mean output bit flips (ideal ≈ 128/256)."""
    total_flips = 0
    for i in range(trials):
        msg = f"bitcoin-endgame-avalanche-test-{i:04d}".encode("utf-8")
        flipped = bytearray(msg)
        flipped[i % len(flipped)] ^= 1 << (i % 8)
        d1 = hashlib.sha256(msg).digest()
        d2 = hashlib.sha256(bytes(flipped)).digest()
        total_flips += hamming_distance_bytes(d1, d2)
    return total_flips / trials


def birthday_collision_log2(output_bits: int) -> float:
    """Approximate 50% collision work: ~2^(n/2)."""
    return output_bits / 2.0 + math.log2(math.sqrt(math.pi / 2.0))


def main() -> None:
    print("=== Hash-Function Security & Avalanche Laboratory ===")
    mean_flips = measure_sha256_avalanche(256)
    print(f"  SHA-256 1-bit flip mean Hamming distance: {mean_flips:.2f} / 256 bits ({mean_flips/256:.2%})")

    d_hash = double_sha256(b"synthetic-block-header")
    assert len(d_hash) == 32
    mac = hmac.new(b"Bitcoin seed", b"synthetic-seed", hashlib.sha512).digest()
    assert len(mac) == 64

    t0 = time.perf_counter()
    pbkdf = hashlib.pbkdf2_hmac("sha512", b"synthetic mnemonic", b"mnemonic", 2048, dklen=64)
    dt_ms = (time.perf_counter() - t0) * 1000.0
    assert len(pbkdf) == 64
    print(f"  PBKDF2-HMAC-SHA512 (2,048 rounds) single evaluation: {dt_ms:.2f} ms")
    print(f"  RIPEMD-160 (HASH160) collision bound ≈ 2^{birthday_collision_log2(160):.1f}")
    print(f"  SHA-256 collision bound ≈ 2^{birthday_collision_log2(256):.1f}")


if __name__ == "__main__":
    main()
