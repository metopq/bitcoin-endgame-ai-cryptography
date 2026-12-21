"""Unit and integration tests covering all 10 educational laboratories in endgame_lab."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

from endgame_lab import (
    ai_cryptanalysis_lab,
    bip39_lab,
    btc_security_flow,
    ecc_lab,
    entropy_visualizer,
    future_threat_dashboard,
    pqc_comparison,
    quantum_sim,
    vuln_database,
    weak_rng_lab,
)


class TestEndgameLabUnit(unittest.TestCase):
    def test_bip39_lab_official_and_validation(self) -> None:
        self.assertTrue(bip39_lab.verify_official_vector())
        d12 = bip39_lab.demonstrate(128)
        d24 = bip39_lab.demonstrate(256)
        self.assertEqual(d12.word_count, 12)
        self.assertEqual(d24.word_count, 24)
        self.assertTrue(d12.checksum_valid and d24.checksum_valid)
        with self.assertRaises(ValueError):
            bip39_lab.generate_artificial_entropy(100)

    def test_entropy_visualizer(self) -> None:
        rows = entropy_visualizer.compare_entropy_levels()
        self.assertEqual([r.bits for r in rows], [32, 64, 128, 256])
        self.assertFalse(rows[0].exceeds_universe_age_at_1e21)
        self.assertTrue(rows[-1].exceeds_universe_age_at_1e21)

    def test_weak_rng_lab(self) -> None:
        res = weak_rng_lab.run_demo(sample_size=2048)
        self.assertTrue(res["lcg_seed_replay_identical"])
        audits = res["audits"]
        self.assertGreater(audits[0]["shannon_entropy_bits_per_byte"], 7.8)
        self.assertLess(audits[2]["shannon_entropy_bits_per_byte"], 4.2)

    def test_ecc_lab(self) -> None:
        demo = ecc_lab.run_demo()
        self.assertTrue(demo["F_17"]["order_times_G_is_infinity"])
        self.assertTrue(demo["F_97"]["order_times_G_is_infinity"])
        with self.assertRaises(ValueError):
            ecc_lab.FiniteFieldCurve(p=3, a=0, b=7)

    def test_quantum_sim(self) -> None:
        bell = quantum_sim.simulate_bell_state()
        self.assertAlmostEqual(bell["00"], 0.5, places=4)
        self.assertAlmostEqual(bell["11"], 0.5, places=4)
        grover = quantum_sim.simulate_grover_3qubit(target_index=5)
        self.assertGreater(grover["target_probability"], 0.94)
        self.assertAlmostEqual(grover["normalization_sum"], 1.0, places=6)
        shor = quantum_sim.shor_period_demo(15, 7)
        self.assertEqual({shor["factor_p"], shor["factor_q"]}, {3, 5})

    def test_ai_cryptanalysis_lab(self) -> None:
        demo = ai_cryptanalysis_lab.run_demo()
        self.assertEqual(demo["toy_xor_attack"]["recovered_key_hex"], "0x5a")
        self.assertEqual(demo["toy_xor_attack"]["recovered_text"], "bitcoin endgame synthetic xor demo message")
        wall = demo["full_sha256_avalanche_wall"]
        self.assertLess(wall["bias_from_random_pct"], 5.0)
        rule_ids = {f["rule_id"] for f in demo["defensive_static_audit_findings"]}
        self.assertIn("PRNG-001", rule_ids)
        self.assertIn("PRNG-002", rule_ids)
        self.assertIn("NONCE-001", rule_ids)

    def test_btc_security_flow(self) -> None:
        demo = btc_security_flow.run_demo()
        self.assertEqual(demo["compressed_pubkey_bytes"], 33)
        self.assertTrue(demo["synthetic_tx_signature_valid"])
        self.assertTrue(demo["tampered_tx_signature_rejected"])

    def test_pqc_comparison(self) -> None:
        demo = pqc_comparison.run_demo()
        self.assertEqual(demo["script_stack_limit_bytes"], 520)
        self.assertGreaterEqual(demo["pqc_schemes_exceeding_520b"], 8)

    def test_vuln_database_search(self) -> None:
        all_v = vuln_database.load_database()
        self.assertEqual(len(all_v), 11)
        milk = vuln_database.search_vulnerabilities("milk sad")
        self.assertEqual(len(milk), 1)
        self.assertEqual(milk[0]["cve"], "CVE-2023-39910")


class TestEndgameLabIntegration(unittest.TestCase):
    def test_dashboard_generation_and_cli_json(self) -> None:
        path = future_threat_dashboard.generate_dashboard_html()
        self.assertTrue(Path(path).exists())
        content = Path(path).read_text(encoding="utf-8")
        self.assertIn("BITCOIN ENDGAME", content)
        self.assertIn("CVE-2023-39910", content)

        proc = subprocess.run(
            [sys.executable, "-m", "endgame_lab.cli", "--experiment", "all", "--json"],
            capture_output=True,
            text=True,
            check=True,
        )
        parsed = json.loads(proc.stdout)
        self.assertEqual(len(parsed), 10)
        self.assertTrue(parsed["bip39"]["official_vector_verified"])


if __name__ == "__main__":
    unittest.main()
