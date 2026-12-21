"""
BIP-39 Entropy, PBKDF2-HMAC-SHA512 Derivation & Landauer Brute-Force Audit.

Zero-dependency Python 3.10+ verification against bitcoin/bips (bip-0039)
and trezor/python-mnemonic (src/mnemonic/mnemonic.py):
- Exact checksum bit-length calculation (4 bits for 128-bit, 8 bits for 256-bit)
- PBKDF2-HMAC-SHA512 (2,048 rounds) + NFKD Unicode normalization
- BIP-32 HMAC-SHA512("Bitcoin seed", seed) master secret/chain-code split
- Thermodynamic Landauer lower-bound energy comparison:
  32-bit Milk Sad (CVE-2023-39910) vs 128-bit (12-word) vs 256-bit (24-word)
"""

from __future__ import annotations

import hashlib
import hmac
import math
import unicodedata
from dataclasses import dataclass

PBKDF2_ROUNDS: int = 2048
BOLTZMANN_K: float = 1.380649e-23  # J/K
COSMIC_TEMP_K: float = 2.725       # Cosmic microwave background lower bound
SOLAR_LUMINOSITY_W: float = 3.828e26
SECONDS_PER_YEAR: float = 365.25 * 86400.0


@dataclass(frozen=True)
class EntropyAuditResult:
    label: str
    entropy_bits: int
    checksum_bits: int
    word_count: int
    log10_keyspace: float
    grover_seq_bits: int
    min_energy_joules_log10: float
    solar_years_log10: float


def compute_bip39_checksum_bits(entropy: bytes) -> str:
    """Compute BIP-39 SHA-256 checksum bitstring of length ENT / 32."""
    ent_bits = len(entropy) * 8
    if ent_bits not in (128, 160, 192, 224, 256):
        raise ValueError(f"Unsupported BIP-39 entropy size: {ent_bits} bits")
    cs_len = ent_bits // 32
    digest = hashlib.sha256(entropy).digest()
    bitstring = f"{int.from_bytes(digest, 'big'):0256b}"
    return bitstring[:cs_len]


def mnemonic_to_seed(mnemonic_phrase: str, passphrase: str = "") -> bytes:
    """Exact BIP-39 PBKDF2-HMAC-SHA512 derivation with NFKD normalization."""
    m_bytes = unicodedata.normalize("NFKD", mnemonic_phrase).encode("utf-8")
    s_bytes = unicodedata.normalize("NFKD", "mnemonic" + passphrase).encode("utf-8")
    return hashlib.pbkdf2_hmac("sha512", m_bytes, s_bytes, PBKDF2_ROUNDS, dklen=64)


def bip32_master_from_seed(seed: bytes) -> tuple[bytes, bytes]:
    """Derive BIP-32 (master_private_key, master_chain_code) via HMAC-SHA512."""
    digest = hmac.new(b"Bitcoin seed", seed, hashlib.sha512).digest()
    return digest[:32], digest[32:]


def landauer_audit(label: str, entropy_bits: int) -> EntropyAuditResult:
    """
    Compute thermodynamic Landauer minimum energy to flip 1 bit per key
    across half the keyspace (2^(entropy_bits - 1)) at CMB temperature (2.725 K).
    """
    cs_bits = entropy_bits // 32 if entropy_bits in (128, 160, 192, 224, 256) else 0
    word_count = (entropy_bits + cs_bits) // 11 if cs_bits else 0
    log10_space = entropy_bits * math.log10(2.0)

    e_per_flip = BOLTZMANN_K * COSMIC_TEMP_K * math.log(2.0)
    log10_ops = (entropy_bits - 1) * math.log10(2.0)
    log10_joules = log10_ops + math.log10(e_per_flip)
    log10_solar_years = log10_joules - math.log10(SOLAR_LUMINOSITY_W * SECONDS_PER_YEAR)

    return EntropyAuditResult(
        label=label,
        entropy_bits=entropy_bits,
        checksum_bits=cs_bits,
        word_count=word_count,
        log10_keyspace=round(log10_space, 2),
        grover_seq_bits=entropy_bits // 2,
        min_energy_joules_log10=round(log10_joules, 2),
        solar_years_log10=round(log10_solar_years, 2),
    )


def main() -> None:
    print("=== BIP-39 Entropy & Landauer Thermodynamic Audit ===")
    # Official Trezor/BIP-39 all-zero 128-bit test vector ("abandon ... about")
    zero_ent_128 = bytes(16)
    cs = compute_bip39_checksum_bits(zero_ent_128)
    assert cs == "0011", f"Expected checksum '0011', got {cs}"
    test_mnemonic = "abandon " * 11 + "about"
    seed = mnemonic_to_seed(test_mnemonic, passphrase="TREZOR")
    expected_seed_hex = (
        "c55257c360c07c72029aebc1b53c05ed0362ada38ead3e3e9efa3708e5349553"
        "1f09a6987599d18264c1e1c92f2cf141630c7a3c4ab7c81b2f001698e7463b04"
    )
    assert seed.hex() == expected_seed_hex, "Official BIP-39 test vector mismatch"
    master_k, master_c = bip32_master_from_seed(seed)
    assert len(master_k) == 32 and len(master_c) == 32
    print("[PASS] Official BIP-39 test vector (PBKDF2-HMAC-SHA512 2048 rounds) & BIP-32 master key verified.")

    profiles = [
        landauer_audit("Milk Sad / Trust Wallet (CVE-2023-39910)", 32),
        landauer_audit("BIP-39 12-word (128-bit CSPRNG)", 128),
        landauer_audit("BIP-39 24-word (256-bit CSPRNG)", 256),
    ]
    print("\nEntropy Class                                | Bits | log10(Keys) | Grover Bits | log10(Solar-Years @ 2.725K)")
    print("-" * 104)
    for r in profiles:
        print(
            f"{r.label:<44} | {r.entropy_bits:>4} | {r.log10_keyspace:>11.2f} | "
            f"{r.grover_seq_bits:>11} | {r.solar_years_log10:>27.2f}"
        )


if __name__ == "__main__":
    main()
