"""Experiment 7: Synthetic Bitcoin Security Flow (keys, signatures, exposure model)."""

from __future__ import annotations

import hashlib
from typing import Dict, List

from experiments.secp256k1_math import (
    G,
    N,
    ecdsa_sign_with_nonce,
    ecdsa_verify,
    scalar_mult,
)


def compress_pubkey(pt: tuple[int, int]) -> bytes:
    x, y = pt
    prefix = b"\x02" if (y % 2 == 0) else b"\x03"
    return prefix + x.to_bytes(32, "big")


def hash160_or_sha256_label(pubkey_bytes: bytes) -> Dict[str, str]:
    sha = hashlib.sha256(pubkey_bytes).digest()
    try:
        r = hashlib.new("ripemd160", sha).digest()
        return {"hash160_hex": r.hex(), "sha256_hex": sha.hex(), "ripemd160_available": "true"}
    except ValueError:
        return {"hash160_hex": sha[:20].hex(), "sha256_hex": sha.hex(), "ripemd160_available": "fallback_sha256_20B"}


EXPOSURE_PROFILES: List[Dict[str, str]] = [
    {"script_type": "P2PK", "pubkey_visible_before_spend": "YES", "quantum_exposure": "Long-Exposure (Unbounded Offline Window)"},
    {"script_type": "P2PKH (Never Reused)", "pubkey_visible_before_spend": "NO (HASH160)", "quantum_exposure": "Short-Exposure (~10-min Mempool Window)"},
    {"script_type": "P2PKH (Reused)", "pubkey_visible_before_spend": "YES (Previously Spent)", "quantum_exposure": "Long-Exposure (Unbounded Offline Window)"},
    {"script_type": "P2WPKH (SegWit v0)", "pubkey_visible_before_spend": "NO (HASH160)", "quantum_exposure": "Short-Exposure (~10-min Mempool Window)"},
    {"script_type": "P2TR (Taproot)", "pubkey_visible_before_spend": "YES (Tweaked x-only Q)", "quantum_exposure": "Long-Exposure (Unbounded Offline Window)"},
    {"script_type": "P2MR (BIP-360 Draft)", "pubkey_visible_before_spend": "NO (Merkle Root Only)", "quantum_exposure": "Short-Exposure (Eliminates Key-Path Risk)"},
]


def run_demo() -> Dict[str, object]:
    # Strictly synthetic educational keypair (NOT a real wallet)
    synth_d = 0x0000000000000000000000000000000000000000000000000000000000ABCDEF
    synth_k = 0x0000000000000000000000000000000000000000000000000000000000123456
    assert 1 <= synth_d < N
    pub_q = scalar_mult(synth_d, G)
    assert pub_q is not None
    comp = compress_pubkey(pub_q)
    digests = hash160_or_sha256_label(comp)

    tx_payload = b"synthetic-tx:input=0000:output=synthetic-dest:amount=10000sat"
    z = int.from_bytes(hashlib.sha256(tx_payload).digest(), "big")
    sig = ecdsa_sign_with_nonce(synth_d, z, synth_k)
    valid = ecdsa_verify(pub_q, z, sig)
    tampered_z = int.from_bytes(hashlib.sha256(tx_payload + b"!").digest(), "big")
    tampered_valid = ecdsa_verify(pub_q, tampered_z, sig)

    return {
        "synthetic_private_key_bits": synth_d.bit_length(),
        "compressed_pubkey_hex": comp.hex(),
        "compressed_pubkey_bytes": len(comp),
        "address_hash_digest": digests,
        "synthetic_tx_signature_valid": valid,
        "tampered_tx_signature_rejected": not tampered_valid,
        "exposure_matrix": EXPOSURE_PROFILES,
    }
