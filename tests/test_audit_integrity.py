"""Independent structural, citation, and reproducibility integrity tests."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

from scripts.verify_all import MANDATORY_PRIMARY_URLS, REQUIRED_PATHS

ROOT = Path(__file__).resolve().parent.parent


class TestAuditIntegrity(unittest.TestCase):
    def test_canonical_repository_structure(self) -> None:
        for rel in REQUIRED_PATHS:
            self.assertTrue((ROOT / rel).exists(), f"Missing canonical path: {rel}")

    def test_five_mandatory_primary_sources_present(self) -> None:
        for doc in ("README.md", "research/primary-sources.md"):
            content = (ROOT / doc).read_text(encoding="utf-8")
            for url in MANDATORY_PRIMARY_URLS:
                self.assertIn(url, content, f"Missing {url} in {doc}")

    def test_all_seven_modular_experiment_runners(self) -> None:
        runners = sorted((ROOT / "experiments").glob("*/run.py"))
        self.assertEqual(len(runners), 7)
        for runner in runners:
            proc = subprocess.run(
                [sys.executable, str(runner)],
                capture_output=True,
                text=True,
                check=True,
            )
            parsed = json.loads(proc.stdout)
            self.assertIsInstance(parsed, dict)

    def test_citation_cff_valid(self) -> None:
        cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertIn("cff-version: 1.2.0", cff)
        self.assertIn("Rashid", cff)
        self.assertIn("bitcoin-endgame-ai-cryptography", cff)


if __name__ == "__main__":
    unittest.main()
