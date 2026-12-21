"""
Quantum Resource Gap & Bitcoin Post-Quantum UTXO Migration Simulator.

Zero-dependency Python 3.10+ quantitative model grounded in verified 2017-2026 primary sources:
- Shor secp256k1 logical/physical qubit gap vs. late-2026 hardware (Helios, Willow, Nighthawk r3)
- NIST PQC signature bloat (FIPS 204 ML-DSA, FIPS 205 SLH-DSA, draft FIPS 206 FN-DSA)
  relative to Bitcoin's 4,000,000 weight-unit (WU) block limit and 10-minute target interval
- UTXO migration latency calculator across 25% / 50% / 100% blockspace allocation
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

BLOCK_MAX_WEIGHT_UNITS: int = 4_000_000
BLOCKS_PER_DAY: int = 144
DEFAULT_UTXO_COUNT: int = 164_000_000  # Pont et al. (Oct 2024) / Chaincode Labs (May 2025)
BASE_TX_NON_WITNESS_BYTES: int = 100   # Approximate 1-in-1-out non-witness overhead


@dataclass(frozen=True)
class SignatureScheme:
    name: str
    family: str
    pubkey_bytes: int
    sig_bytes: int


@dataclass(frozen=True)
class SchemeThroughputReport:
    name: str
    sig_bloat_vs_schnorr: float
    tx_weight_units: int
    max_txs_per_block: int
    max_tps: float
    migration_days_100pct: float
    migration_days_50pct: float
    migration_days_25pct: float


SCHEMES: List[SignatureScheme] = [
    SignatureScheme("BIP-340 Schnorr (Baseline)", "ECC", 32, 64),
    SignatureScheme("ECDSA (Compressed DER)", "ECC", 33, 72),
    SignatureScheme("FN-DSA-512 (FIPS 206 Draft)", "NTRU Lattice", 897, 666),
    SignatureScheme("FN-DSA-1024 (FIPS 206 Draft)", "NTRU Lattice", 1793, 1280),
    SignatureScheme("ML-DSA-44 (FIPS 204)", "Module Lattice", 1312, 2420),
    SignatureScheme("ML-DSA-65 (FIPS 204)", "Module Lattice", 1952, 3309),
    SignatureScheme("ML-DSA-87 (FIPS 204)", "Module Lattice", 2592, 4627),
    SignatureScheme("SLH-DSA-128s (FIPS 205)", "Hash-Based", 32, 7856),
    SignatureScheme("SLH-DSA-128f (FIPS 205)", "Hash-Based", 32, 17088),
    SignatureScheme("SLH-DSA-256f (FIPS 205)", "Hash-Based", 64, 49856),
]


def evaluate_scheme(
    scheme: SignatureScheme,
    utxo_count: int = DEFAULT_UTXO_COUNT,
    inputs_per_migration_tx: int = 1,
) -> SchemeThroughputReport:
    """Compute witness-discounted weight units, TPS ceiling, and UTXO migration days."""
    # SegWit weight = 4 * base_bytes + 1 * witness_bytes
    witness_bytes = inputs_per_migration_tx * (scheme.pubkey_bytes + scheme.sig_bytes + 4)
    tx_wu = 4 * BASE_TX_NON_WITNESS_BYTES + witness_bytes
    max_txs_block = BLOCK_MAX_WEIGHT_UNITS // tx_wu
    max_tps = max_txs_block / 600.0

    utxos_per_block = max_txs_block * inputs_per_migration_tx
    days_100 = utxo_count / (utxos_per_block * BLOCKS_PER_DAY)

    return SchemeThroughputReport(
        name=scheme.name,
        sig_bloat_vs_schnorr=round(scheme.sig_bytes / 64.0, 2),
        tx_weight_units=tx_wu,
        max_txs_per_block=max_txs_block,
        max_tps=round(max_tps, 2),
        migration_days_100pct=round(days_100, 1),
        migration_days_50pct=round(days_100 * 2.0, 1),
        migration_days_25pct=round(days_100 * 4.0, 1),
    )


def compute_quantum_hardware_gaps() -> Dict[str, float]:
    """Compare late-2026 demonstrated hardware against Babbush et al. (Mar 2026) & Roetteler (2017)."""
    helios_logical = 48.0       # Quantinuum Helios (Nov 2025 / Nov 2026)
    willow_physical = 105.0     # Google Willow (Oct 2026)
    willow_t_err = 1e-4         # 99.99% cultivated T-state fidelity
    gidney_t_err = 1e-7         # Assumed cultivated T-state error in Gidney 2025/2026

    return {
        "logical_gap_vs_babbush2026_low": round(1200.0 / helios_logical, 2),
        "logical_gap_vs_roetteler2017": round(2330.0 / helios_logical, 2),
        "physical_gap_willow_vs_500k": round(500_000.0 / willow_physical, 1),
        "t_state_error_gap_factor": round(willow_t_err / gidney_t_err, 1),
    }


def main() -> None:
    print("=== Quantum Hardware Gap (Late 2026 vs. secp256k1 Shor Thresholds) ===")
    gaps = compute_quantum_hardware_gaps()
    for k, v in gaps.items():
        print(f"  {k}: {v}x")

    print("\n=== NIST PQC Signature Bloat & Bitcoin 4M-WU Block Throughput (1-in-1-out) ===")
    header = (
        f"{'Scheme':<30} | {'Bloat':>6} | {'Tx WU':>6} | {'Tx/Blk':>6} | "
        f"{'Max TPS':>7} | {'100% Days':>9} | {'50% Days':>8} | {'25% Days':>8}"
    )
    print(header)
    print("-" * len(header))
    for scheme in SCHEMES:
        r = evaluate_scheme(scheme)
        print(
            f"{r.name:<30} | {r.sig_bloat_vs_schnorr:>5.1f}x | {r.tx_weight_units:>6} | "
            f"{r.max_txs_per_block:>6} | {r.max_tps:>7.2f} | {r.migration_days_100pct:>9.1f} | "
            f"{r.migration_days_50pct:>8.1f} | {r.migration_days_25pct:>8.1f}"
        )


if __name__ == "__main__":
    main()
