"""Experiment 8: Classical vs. Post-Quantum Signature Comparison Engine."""

from __future__ import annotations

from typing import Dict, List

from experiments.quantum_migration_model import SCHEMES, evaluate_scheme

STACK_ELEMENT_LIMIT_BYTES = 520

ASSUMPTIONS: Dict[str, str] = {
    "ECC": "ECDLP on secp256k1 (broken by Shor's algorithm)",
    "NTRU Lattice": "NTRU / Module-SIS lattice hardness (NIST quantum-resistant candidate)",
    "Module Lattice": "Module-LWE / Module-SIS (NIST FIPS 204 standard)",
    "Hash-Based": "Hash preimage & collision resistance only (NIST FIPS 205 standard)",
}


def build_comparison_rows() -> List[Dict[str, object]]:
    rows: List[Dict[str, object]] = []
    for s in SCHEMES:
        rep = evaluate_scheme(s)
        rows.append(
            {
                "name": s.name,
                "family": s.family,
                "security_assumption": ASSUMPTIONS[s.family],
                "pubkey_bytes": s.pubkey_bytes,
                "sig_bytes": s.sig_bytes,
                "sig_bloat_vs_schnorr": rep.sig_bloat_vs_schnorr,
                "exceeds_520b_script_limit": s.sig_bytes > STACK_ELEMENT_LIMIT_BYTES,
                "max_txs_per_block": rep.max_txs_per_block,
                "max_tps": rep.max_tps,
                "migration_days_100pct": rep.migration_days_100pct,
                "migration_days_50pct": rep.migration_days_50pct,
            }
        )
    return rows


def run_demo() -> Dict[str, object]:
    rows = build_comparison_rows()
    return {
        "script_stack_limit_bytes": STACK_ELEMENT_LIMIT_BYTES,
        "total_schemes_compared": len(rows),
        "pqc_schemes_exceeding_520b": sum(
            1 for r in rows if r["family"] != "ECC" and r["exceeds_520b_script_limit"]
        ),
        "schemes": rows,
    }
