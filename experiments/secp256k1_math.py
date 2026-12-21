"""
secp256k1 Mathematical Verification & Synthetic ECDSA Nonce-Reuse PoC.

Zero-dependency Python 3.10+ reference verification against bitcoin-core/secp256k1:
- Curve parameters p, n, G, half-order N_H, and cofactor h=1
- GLV endomorphism identity: lambda * P == (beta * x mod p, y)
- BIP-340 tagged hash helper
- Educational algebraic ECDSA nonce-reuse private-key recovery using a synthetic test key

ETHICAL NOTICE: Strictly educational verification on synthetic test keys.
"""

from __future__ import annotations

import hashlib
from typing import Optional, Tuple

Point = Optional[Tuple[int, int]]

# Verified constants from bitcoin-core/secp256k1 (src/group_impl.h, src/scalar_4x64_impl.h)
P: int = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N: int = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
N_HALF: int = 0x7FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF5D576E7357A4501DDFE92F46681B20A0
A: int = 0
B: int = 7

GX: int = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
GY: int = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
G: Point = (GX, GY)

# GLV endomorphism cube roots of unity (lambda^3 == 1 mod N, beta^3 == 1 mod P)
GLV_LAMBDA: int = 0x5363AD4CC05C30E0A5261C028812645A122E22EA20816678DF02967C1B23BD72
GLV_BETA: int = 0x7AE96A2B657C07106E64479EAC3434E99CF0497512F58995C1396C28719501EE


def is_on_curve(point: Point) -> bool:
    """Return True if point is on y^2 = x^3 + 7 (mod P) or is the point at infinity."""
    if point is None:
        return True
    x, y = point
    return (y * y - (x * x * x + B)) % P == 0


def point_add(p1: Point, p2: Point) -> Point:
    """Elliptic-curve point addition over secp256k1."""
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if p1 == p2:
        slope = (3 * x1 * x1) * pow(2 * y1, -1, P) % P
    else:
        slope = (y2 - y1) * pow(x2 - x1, -1, P) % P
    x3 = (slope * slope - x1 - x2) % P
    y3 = (slope * (x1 - x3) - y1) % P
    return (x3, y3)


def scalar_mult(k: int, point: Point = G) -> Point:
    """Double-and-add scalar multiplication (educational; non-constant-time)."""
    if k % N == 0 or point is None:
        return None
    if k < 0:
        x, y = point
        return scalar_mult(-k, (x, (-y) % P))
    result: Point = None
    addend: Point = point
    while k:
        if k & 1:
            result = point_add(result, addend)
        addend = point_add(addend, addend)
        k >>= 1
    return result


def tagged_hash(tag: str, msg: bytes) -> bytes:
    """BIP-340 domain-separated tagged SHA-256 hash."""
    tag_digest = hashlib.sha256(tag.encode("utf-8")).digest()
    return hashlib.sha256(tag_digest + tag_digest + msg).digest()


def ecdsa_sign_with_nonce(privkey: int, msg_hash: int, nonce_k: int) -> Tuple[int, int]:
    """Sign a 256-bit message hash with an explicit nonce k (educational PoC only)."""
    r_point = scalar_mult(nonce_k, G)
    assert r_point is not None
    r = r_point[0] % N
    assert r != 0
    s = (pow(nonce_k, -1, N) * (msg_hash + r * privkey)) % N
    assert s != 0
    return (r, s)


def ecdsa_verify(pubkey: Point, msg_hash: int, sig: Tuple[int, int]) -> bool:
    """Verify an ECDSA signature (r, s) against pubkey Q."""
    r, s = sig
    if not (1 <= r < N and 1 <= s < N):
        return False
    w = pow(s, -1, N)
    u1 = (msg_hash * w) % N
    u2 = (r * w) % N
    pt = point_add(scalar_mult(u1, G), scalar_mult(u2, pubkey))
    return pt is not None and (pt[0] % N) == r


def recover_privkey_from_reused_nonce(
    z1: int, sig1: Tuple[int, int], z2: int, sig2: Tuple[int, int]
) -> Tuple[int, int]:
    """
    Algebraically recover (nonce_k, privkey_d) when two ECDSA signatures reuse k.
    Demonstrates the exact root cause of Sony PS3 (2010), Android CVE-2013-7372,
    and Blockchain.info (2014).
    """
    r1, s1 = sig1
    r2, s2 = sig2
    if r1 != r2:
        raise ValueError("Signatures do not share the same r value (nonce not reused).")
    k = ((z1 - z2) * pow(s1 - s2, -1, N)) % N
    d = ((s1 * k - z1) * pow(r1, -1, N)) % N
    return k, d


def main() -> None:
    print("=== secp256k1 & ECDSA Nonce-Reuse Mathematical Audit ===")
    assert is_on_curve(G), "Generator G must lie on secp256k1"
    assert scalar_mult(N, G) is None, "N * G must equal point at infinity (prime order)"
    assert N // 2 == N_HALF, "Low-S threshold must equal floor(N/2)"

    # Verify GLV endomorphism: lambda * G == (beta * Gx mod P, Gy)
    lhs = scalar_mult(GLV_LAMBDA, G)
    rhs = ((GLV_BETA * GX) % P, GY)
    assert lhs == rhs, "GLV endomorphism identity failed"
    print("[PASS] Generator G, prime order N, Low-S half-order, and GLV endomorphism verified.")

    # Synthetic educational test key & reused nonce
    synthetic_d = 0x1E99423A4ED27608A15A2616A2B0E9E52CED330AC530EDCC32C8FFC6A526AEDD
    synthetic_k = 0x00000000000000000000000000000000000000000000000000000000DEADBEEF
    pub_q = scalar_mult(synthetic_d, G)

    z1 = int.from_bytes(hashlib.sha256(b"synthetic-tx-1").digest(), "big")
    z2 = int.from_bytes(hashlib.sha256(b"synthetic-tx-2").digest(), "big")
    sig1 = ecdsa_sign_with_nonce(synthetic_d, z1, synthetic_k)
    sig2 = ecdsa_sign_with_nonce(synthetic_d, z2, synthetic_k)

    assert ecdsa_verify(pub_q, z1, sig1) and ecdsa_verify(pub_q, z2, sig2)
    rec_k, rec_d = recover_privkey_from_reused_nonce(z1, sig1, z2, sig2)
    assert rec_k == synthetic_k and rec_d == synthetic_d
    print("[PASS] Synthetic ECDSA nonce-reuse key recovery verified (100% exact match).")


if __name__ == "__main__":
    main()
