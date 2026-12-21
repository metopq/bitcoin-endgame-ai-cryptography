"""Automated verification tests for the attack-surface research and experiments."""

from __future__ import annotations

import importlib.util
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ALLOWED_FEASIBILITIES = {
    "Historically demonstrated",
    "Practical under certain conditions",
    "Theoretically possible",
    "Computationally infeasible with current technology",
    "Not demonstrated",
    "Unknown",
}


def _load_attack_surface_lab():
    path = ROOT / "experiments" / "attack-surface-lab" / "run.py"
    spec = importlib.util.spec_from_file_location("attack_surface_lab_run", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


class TestAttackSurface(unittest.TestCase):
    def test_attack_surface_lab_experiments(self) -> None:
        mod = _load_attack_surface_lab()
        out = mod.run_all()
        self.assertEqual(out["toy_bruteforce_16bit"]["recovered_key_hex"], "0xa3c9")
        self.assertGreater(
            out["statistical_randomness"]["csprng"]["shannon_entropy_bits_per_byte"],
            7.5,
        )
        self.assertLess(
            out["statistical_randomness"]["weak_biased_lcg"]["shannon_entropy_bits_per_byte"],
            6.1,
        )
        self.assertTrue(out["ecdsa_nonce_reuse"]["k_recovered_matches"])
        self.assertTrue(out["ecdsa_nonce_reuse"]["d_recovered_matches"])
        self.assertTrue(out["bip32_non_hardened_leak"]["parent_recovered_from_non_hardened_child"])

    def test_attack_methods_database_counts_and_labels(self) -> None:
        db_path = ROOT / "research" / "attack_surface" / "ATTACK_METHODS_DATABASE.md"
        self.assertTrue(db_path.exists())
        lines = db_path.read_text(encoding="utf-8").splitlines()
        data_rows = [
            line for line in lines
            if line.startswith("| ") and line.split("|")[1].strip().isdigit()
        ]
        self.assertEqual(len(data_rows), 42)

        categories = set()
        feas_counts: Counter[str] = Counter()
        for row in data_rows:
            cols = [c.strip() for c in row.strip().strip("|").split("|")]
            self.assertEqual(len(cols), 8)
            categories.add(cols[1])
            feas = cols[6]
            self.assertIn(feas, ALLOWED_FEASIBILITIES)
            feas_counts[feas] += 1

        self.assertEqual(len(categories), 6)
        self.assertEqual(feas_counts["Historically demonstrated"], 23)
        self.assertEqual(feas_counts["Practical under certain conditions"], 8)
        self.assertEqual(feas_counts["Theoretically possible"], 3)
        self.assertEqual(feas_counts["Computationally infeasible with current technology"], 6)
        self.assertEqual(feas_counts["Not demonstrated"], 1)
        self.assertEqual(feas_counts["Unknown"], 1)


if __name__ == "__main__":
    unittest.main()
