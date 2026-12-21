"""Experiment 1: Educational BIP-39 Laboratory (synthetic inputs only)."""

from __future__ import annotations

import hashlib
import hmac
import secrets
import unicodedata
from dataclasses import dataclass
from typing import Dict, List

PBKDF2_ROUNDS = 2048
VALID_ENTROPY_BITS = (128, 160, 192, 224, 256)

# Official BIP-39 test vector (trezor/python-mnemonic test suite)
OFFICIAL_VECTOR_128 = {
    "entropy_hex": "00000000000000000000000000000000",
    "mnemonic": "abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about",
    "passphrase": "TREZOR",
    "seed_hex": (
        "c55257c360c07c72029aebc1b53c05ed0362ada38ead3e3e9efa3708e5349553"
        "1f09a6987599d18264c1e1c92f2cf141630c7a3c4ab7c81b2f001698e7463b04"
    ),
}


@dataclass(frozen=True)
class Bip39Demonstration:
    entropy_bits: int
    checksum_bits: int
    total_bits: int
    word_count: int
    entropy_hex: str
    checksum_bin: str
    word_indices: List[int]
    synthetic_labels: List[str]
    checksum_valid: bool


def generate_artificial_entropy(bits: int = 128) -> bytes:
    """Generate CSPRNG entropy for strictly educational demonstration."""
    if bits not in VALID_ENTROPY_BITS:
        raise ValueError(f"Entropy bits must be one of {VALID_ENTROPY_BITS}, got {bits}.")
    return secrets.token_bytes(bits // 8)


def compute_checksum(entropy: bytes) -> str:
    ent_bits = len(entropy) * 8
    if ent_bits not in VALID_ENTROPY_BITS:
        raise ValueError(f"Invalid entropy length: {ent_bits} bits.")
    cs_len = ent_bits // 32
    digest_bin = f"{int.from_bytes(hashlib.sha256(entropy).digest(), 'big'):0256b}"
    return digest_bin[:cs_len]


def entropy_to_indices(entropy: bytes) -> List[int]:
    ent_bits = len(entropy) * 8
    ent_bin = f"{int.from_bytes(entropy, 'big'):0{ent_bits}b}"
    cs_bin = compute_checksum(entropy)
    combined = ent_bin + cs_bin
    return [int(combined[i : i + 11], 2) for i in range(0, len(combined), 11)]


def validate_indices_checksum(indices: List[int]) -> bool:
    if any(not (0 <= idx < 2048) for idx in indices):
        return False
    bits = "".join(f"{idx:011b}" for idx in indices)
    total_bits = len(bits)
    if total_bits not in (132, 165, 198, 231, 264):
        return False
    ent_bits = (total_bits * 32) // 33
    entropy = int(bits[:ent_bits], 2).to_bytes(ent_bits // 8, "big")
    return bits[ent_bits:] == compute_checksum(entropy)


def derive_seed(mnemonic_phrase: str, passphrase: str = "") -> bytes:
    if not mnemonic_phrase or not isinstance(mnemonic_phrase, str):
        raise ValueError("Mnemonic phrase must be a non-empty string.")
    m = unicodedata.normalize("NFKD", mnemonic_phrase).encode("utf-8")
    salt = unicodedata.normalize("NFKD", "mnemonic" + passphrase).encode("utf-8")
    return hashlib.pbkdf2_hmac("sha512", m, salt, PBKDF2_ROUNDS, dklen=64)


def derive_bip32_master(seed: bytes) -> Dict[str, str]:
    if len(seed) != 64:
        raise ValueError("BIP-39 seed must be exactly 64 bytes (512 bits).")
    mac = hmac.new(b"Bitcoin seed", seed, hashlib.sha512).digest()
    return {
        "master_key_hex": mac[:32].hex(),
        "chain_code_hex": mac[32:].hex(),
    }


def demonstrate(bits: int = 128) -> Bip39Demonstration:
    ent = generate_artificial_entropy(bits)
    cs = compute_checksum(ent)
    indices = entropy_to_indices(ent)
    return Bip39Demonstration(
        entropy_bits=bits,
        checksum_bits=len(cs),
        total_bits=bits + len(cs),
        word_count=len(indices),
        entropy_hex=ent.hex(),
        checksum_bin=cs,
        word_indices=indices,
        synthetic_labels=[f"W{idx:04d}" for idx in indices],
        checksum_valid=validate_indices_checksum(indices),
    )


def verify_official_vector() -> bool:
    ent = bytes.fromhex(OFFICIAL_VECTOR_128["entropy_hex"])
    if compute_checksum(ent) != "0011":
        return False
    seed = derive_seed(OFFICIAL_VECTOR_128["mnemonic"], OFFICIAL_VECTOR_128["passphrase"])
    return seed.hex() == OFFICIAL_VECTOR_128["seed_hex"]


def run_demo() -> Dict[str, object]:
    d12 = demonstrate(128)
    d24 = demonstrate(256)
    vec_ok = verify_official_vector()
    # Demonstrate passphrase effect on synthetic phrase
    s_no_pw = derive_seed(OFFICIAL_VECTOR_128["mnemonic"], "").hex()[:16]
    s_with_pw = derive_seed(OFFICIAL_VECTOR_128["mnemonic"], "TREZOR").hex()[:16]
    return {
        "official_vector_verified": vec_ok,
        "demo_12_word": d12.__dict__,
        "demo_24_word": d24.__dict__,
        "passphrase_effect": {
            "empty_passphrase_seed_prefix": s_no_pw,
            "with_passphrase_seed_prefix": s_with_pw,
            "completely_different_seed": s_no_pw != s_with_pw,
        },
    }
