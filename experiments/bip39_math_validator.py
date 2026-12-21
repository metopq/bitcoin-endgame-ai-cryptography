"""
BIP-39 Complete Mathematical Formula Validator.

Verifies CS = ENT / 32, MS = (ENT + CS) / 11, 11-bit word indexing,
checksum rejection rates, NFKD normalization, and PBKDF2-HMAC-SHA512
seed derivation using strictly synthetic test vectors.
"""

from __future__ import annotations

import hashlib
import unicodedata
from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Bip39SpecRow:
    ent_bits: int
    cs_bits: int
    total_bits: int
    word_count: int
    valid_entropy_power_of_2: int
    total_word_strings_power_of_2: int
    checksum_pass_prob: float


def validate_bip39_spec_table() -> List[Bip39SpecRow]:
    rows: List[Bip39SpecRow] = []
    for ent in (128, 160, 192, 224, 256):
        cs = ent // 32
        total = ent + cs
        assert total % 11 == 0, f"Total bits {total} must be divisible by 11"
        ms = total // 11
        assert ms == (3 * ent) // 32
        rows.append(
            Bip39SpecRow(
                ent_bits=ent,
                cs_bits=cs,
                total_bits=total,
                word_count=ms,
                valid_entropy_power_of_2=ent,
                total_word_strings_power_of_2=total,
                checksum_pass_prob=1.0 / (2 ** cs),
            )
        )
    return rows


def entropy_to_11bit_indices(entropy: bytes) -> List[int]:
    """Pack raw entropy bytes + SHA-256 checksum into 11-bit BIP-39 word indices."""
    ent_bits = len(entropy) * 8
    if ent_bits not in (128, 160, 192, 224, 256):
        raise ValueError(f"Unsupported entropy length: {ent_bits} bits")
    cs_bits = ent_bits // 32
    ent_bin = f"{int.from_bytes(entropy, 'big'):0{ent_bits}b}"
    digest_bin = f"{int.from_bytes(hashlib.sha256(entropy).digest(), 'big'):0256b}"
    combined = ent_bin + digest_bin[:cs_bits]
    assert len(combined) == ent_bits + cs_bits
    return [int(combined[i : i + 11], 2) for i in range(0, len(combined), 11)]


def indices_to_entropy(indices: List[int]) -> bytes:
    """Invert 11-bit BIP-39 indices back to raw entropy after verifying SHA-256 checksum."""
    bits = "".join(f"{idx:011b}" for idx in indices)
    total_bits = len(bits)
    if total_bits not in (132, 165, 198, 231, 264):
        raise ValueError(f"Invalid encoded bit length: {total_bits}")
    ent_bits = (total_bits * 32) // 33
    cs_bits = ent_bits // 32
    ent_bin, cs_bin = bits[:ent_bits], bits[ent_bits:]
    entropy = int(ent_bin, 2).to_bytes(ent_bits // 8, "big")
    expected_cs = f"{int.from_bytes(hashlib.sha256(entropy).digest(), 'big'):0256b}"[:cs_bits]
    if cs_bin != expected_cs:
        raise ValueError("BIP-39 SHA-256 checksum verification failed.")
    return entropy


def verify_nfkd_invariance(mnemonic: str, passphrase: str) -> bool:
    """Confirm NFC and NFKD inputs normalize identically under BIP-39 rules."""
    m_nfc = unicodedata.normalize("NFC", mnemonic)
    m_nfkd = unicodedata.normalize("NFKD", mnemonic)
    s1 = hashlib.pbkdf2_hmac(
        "sha512",
        unicodedata.normalize("NFKD", m_nfc).encode("utf-8"),
        unicodedata.normalize("NFKD", "mnemonic" + passphrase).encode("utf-8"),
        2048,
        dklen=64,
    )
    s2 = hashlib.pbkdf2_hmac(
        "sha512",
        m_nfkd.encode("utf-8"),
        unicodedata.normalize("NFKD", "mnemonic" + passphrase).encode("utf-8"),
        2048,
        dklen=64,
    )
    return s1 == s2


def main() -> None:
    print("=== BIP-39 Mathematical Specification Validator ===")
    print("ENT | CS | Total | Words | Valid Space | Total Strings | Checksum Pass Prob")
    print("-" * 76)
    for r in validate_bip39_spec_table():
        print(
            f"{r.ent_bits:>3} | {r.cs_bits:>2} | {r.total_bits:>5} | {r.word_count:>5} | "
            f"2^{r.valid_entropy_power_of_2:<9} | 2^{r.total_word_strings_power_of_2:<11} | "
            f"{r.checksum_pass_prob:.4%}"
        )

    # Synthetic 128-bit and 256-bit round-trip validation
    for label, synth in [("12-word (128-bit)", bytes(16)), ("24-word (256-bit)", bytes(range(32)))]:
        idxs = entropy_to_11bit_indices(synth)
        recovered = indices_to_entropy(idxs)
        assert recovered == synth
        print(f"[PASS] {label} round-trip packing/unpacking ({len(idxs)} indices) verified.")

    assert verify_nfkd_invariance("caf\u00e9", "r\u00e9sum\u00e9")
    print("[PASS] UTF-8 NFKD normalization invariance verified.")


if __name__ == "__main__":
    main()
