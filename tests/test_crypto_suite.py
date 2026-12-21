"""Comprehensive automated verification suite for bitcoin-endgame-ai-cryptography."""

from __future__ import annotations

import hashlib
import unittest

from experiments.bip39_entropy_audit import (
    bip32_master_from_seed,
    compute_bip39_checksum_bits,
    landauer_audit,
    mnemonic_to_seed,
)
from experiments.bip39_math_validator import (
    entropy_to_11bit_indices,
    indices_to_entropy,
    validate_bip39_spec_table,
    verify_nfkd_invariance,
)
from experiments.hash_security_lab import (
    double_sha256,
    measure_sha256_avalanche,
)
from experiments.quantum_math_lab import (
    grover_optimal_iterations,
    shor_factor_small_n,
)
from experiments.quantum_migration_model import (
    SCHEMES,
    compute_quantum_hardware_gaps,
    evaluate_scheme,
)
from experiments.search_space_calculator import (
    log10_exhaustion_years,
    valid_vs_total_mnemonic_space,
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
from experiments.toy_elliptic_curve import ToyCurve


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


class TestBip39AndSearchSpace(unittest.TestCase):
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

    def test_bip39_spec_table_and_roundtrip(self) -> None:
        rows = validate_bip39_spec_table()
        self.assertEqual([r.word_count for r in rows], [12, 15, 18, 21, 24])
        for ent in (bytes(16), bytes(range(32))):
            idxs = entropy_to_11bit_indices(ent)
            self.assertEqual(indices_to_entropy(idxs), ent)
        self.assertTrue(verify_nfkd_invariance("caf\u00e9", "r\u00e9sum\u00e9"))

    def test_landauer_and_exhaustion_ordering(self) -> None:
        r32 = landauer_audit("32-bit", 32)
        r128 = landauer_audit("128-bit", 128)
        r256 = landauer_audit("256-bit", 256)
        self.assertLess(r32.solar_years_log10, 0.0)
        self.assertGreater(r256.solar_years_log10, 20.0)
        self.assertGreater(log10_exhaustion_years(256, 1e12), 50.0)
        sp = valid_vs_total_mnemonic_space(256)
        self.assertEqual(sp["cs_bits"], 8.0)


class TestToyCurveHashAndQuantum(unittest.TestCase):
    def test_toy_ecc_group_law_and_dlog(self) -> None:
        curve = ToyCurve(p=97, a=0, b=7)
        pts = curve.enumerate_points()
        g = next(pt for pt in pts if pt is not None)
        order = curve.point_order(g)
        self.assertIsNone(curve.mul(order, g))
        pub = curve.mul(11 % order, g)
        self.assertEqual(curve.toy_dlog_bruteforce(g, pub), 11 % order)

    def test_sha256_avalanche_near_half(self) -> None:
        mean_flips = measure_sha256_avalanche(128)
        self.assertGreater(mean_flips, 115.0)
        self.assertLess(mean_flips, 141.0)
        self.assertEqual(len(double_sha256(b"test")), 32)

    def test_grover_and_shor_small_n(self) -> None:
        k_opt, prob = grover_optimal_iterations(256)
        self.assertEqual(k_opt, 12)
        self.assertGreater(prob, 0.99)
        r, p, q = shor_factor_small_n(15, 7)
        self.assertEqual(r, 4)
        self.assertEqual({p, q}, {3, 5})

    def test_pqc_migration_and_gaps(self) -> None:
        gaps = compute_quantum_hardware_gaps()
        self.assertGreaterEqual(gaps["logical_gap_vs_babbush2026_low"], 25.0)
        reports = {s.name: evaluate_scheme(s) for s in SCHEMES}
        self.assertGreater(
            reports["SLH-DSA-128s (FIPS 205)"].migration_days_100pct,
            reports["ML-DSA-44 (FIPS 204)"].migration_days_100pct,
        )



class TestRepositoryIntelligence(unittest.TestCase):
    def test_verified_github_landscape_50plus(self) -> None:
        from experiments.repo_intelligence_audit import load_verified_repos, summarize_landscape
        repos = load_verified_repos()
        summary = summarize_landscape(repos)
        self.assertGreaterEqual(summary["total_repos"], 50)
        self.assertEqual(summary["unique_urls"], summary["total_repos"])
        self.assertGreater(summary["total_stars"], 100000)
        for r in repos:
            self.assertTrue(r["url"].startswith("https://github.com/"))


if __name__ == "__main__":
    unittest.main()
