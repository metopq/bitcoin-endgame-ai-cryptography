"""Automated verification suite for Bitcoin Endgame Stage 1 experiments."""

from __future__ import annotations

import hashlib
import unittest

from experiments.bip39_entropy_audit import (
    bip32_master_from_seed,
    compute_bip39_checksum_bits,
    landauer_audit,
    mnemonic_to_seed,
)
from experiments.quantum_migration_model import (
    SCHEMES,
    compute_quantum_hardware_gaps,
    evaluate_scheme,
)
from experiments.secp256k1_math import (
    G,
    GLV_BETA,
    GLV_LAMBDA,
    GX,
    GY,
    N,
    N_HALF,
    P,
    ecdsa_sign_with_nonce,
    ecdsa_verify,
    is_on_curve,
    recover_privkey_from_reused_nonce,
    scalar_mult,
    tagged_hash,
)


class TestSecp256k1Math(unittest.TestCase):
    def test_curve_constants_and_order(self) -> None:
        self.assertEqual(P, (1 << 256) - (1 << 32) - 977)
        self.assertTrue(is_on_curve(G))
        self.assertIsNone(scalar_mult(N, G))
        self.assertEqual(N // 2, N_HALF)

    def test_glv_endomorphism(self) -> None:
        self.assertEqual(pow(GLV_LAMBDA, 3, N), 1)
        self.assertEqual(pow(GLV_BETA, 3, P), 1)
        self.assertEqual(scalar_mult(GLV_LAMBDA, G), ((GLV_BETA * GX) % P, GY))

    def test_synthetic_ecdsa_nonce_reuse_recovery(self) -> None:
        priv = 0x1E99423A4ED27608A15A2616A2B0E9E52CED330AC530EDCC32C8FFC6A526AEDD
        nonce = 0x123456789ABCDEF123456789ABCDEF
        pub = scalar_mult(priv, G)
        z1 = int.from_bytes(hashlib.sha256(b"msg-alpha").digest(), "big")
        z2 = int.from_bytes(hashlib.sha256(b"msg-beta").digest(), "big")
        sig1 = ecdsa_sign_with_nonce(priv, z1, nonce)
        sig2 = ecdsa_sign_with_nonce(priv, z2, nonce)
        self.assertTrue(ecdsa_verify(pub, z1, sig1))
        self.assertTrue(ecdsa_verify(pub, z2, sig2))
        rec_k, rec_d = recover_privkey_from_reused_nonce(z1, sig1, z2, sig2)
        self.assertEqual(rec_k, nonce)
        self.assertEqual(rec_d, priv)

    def test_bip340_tagged_hash_domain_separation(self) -> None:
        h1 = tagged_hash("BIP0340/challenge", b"data")
        h2 = tagged_hash("BIP0340/nonce", b"data")
        self.assertEqual(len(h1), 32)
        self.assertNotEqual(h1, h2)


class TestBip39EntropyAudit(unittest.TestCase):
    def test_official_bip39_zero_vector(self) -> None:
        self.assertEqual(compute_bip39_checksum_bits(bytes(16)), "0011")
        seed = mnemonic_to_seed("abandon " * 11 + "about", passphrase="TREZOR")
        expected = (
            "c55257c360c07c72029aebc1b53c05ed0362ada38ead3e3e9efa3708e5349553"
            "1f09a6987599d18264c1e1c92f2cf141630c7a3c4ab7c81b2f001698e7463b04"
        )
        self.assertEqual(seed.hex(), expected)
        k, c = bip32_master_from_seed(seed)
        self.assertEqual(len(k), 32)
        self.assertEqual(len(c), 32)

    def test_landauer_ordering(self) -> None:
        r32 = landauer_audit("32-bit", 32)
        r128 = landauer_audit("128-bit", 128)
        r256 = landauer_audit("256-bit", 256)
        self.assertEqual(r128.word_count, 12)
        self.assertEqual(r256.word_count, 24)
        self.assertLess(r32.solar_years_log10, 0.0)
        self.assertGreater(r256.solar_years_log10, 20.0)


class TestQuantumMigrationModel(unittest.TestCase):
    def test_hardware_gaps_positive(self) -> None:
        gaps = compute_quantum_hardware_gaps()
        self.assertGreaterEqual(gaps["logical_gap_vs_babbush2026_low"], 25.0)
        self.assertGreaterEqual(gaps["t_state_error_gap_factor"], 1000.0)

    def test_pqc_bloat_and_migration_monotonicity(self) -> None:
        reports = {s.name: evaluate_scheme(s) for s in SCHEMES}
        schnorr = reports["BIP-340 Schnorr (Baseline)"]
        ml_dsa_44 = reports["ML-DSA-44 (FIPS 204)"]
        slh_128s = reports["SLH-DSA-128s (FIPS 205)"]
        self.assertEqual(schnorr.sig_bloat_vs_schnorr, 1.0)
        self.assertAlmostEqual(ml_dsa_44.sig_bloat_vs_schnorr, 37.81, places=1)
        self.assertGreater(slh_128s.migration_days_100pct, ml_dsa_44.migration_days_100pct)
        self.assertGreater(ml_dsa_44.migration_days_100pct, schnorr.migration_days_100pct)


if __name__ == "__main__":
    unittest.main()
