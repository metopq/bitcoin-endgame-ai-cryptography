"""Experiment 9: Searchable Historical Cryptographic Vulnerability Database."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "vulnerability-database" / "historical_vulnerabilities.json"


def load_database(path: Path = DB_PATH) -> List[Dict[str, Any]]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def search_vulnerabilities(query: str, path: Path = DB_PATH) -> List[Dict[str, Any]]:
    """Case-insensitive full-text search across name, CVE, category, technology, and root cause."""
    q = query.strip().lower()
    entries = load_database(path)
    if not q:
        return entries
    hits = []
    for e in entries:
        blob = " ".join(
            str(e.get(k) or "")
            for k in ("id", "name", "date", "cve", "technology", "category", "root_cause", "math_explanation")
        ).lower()
        if q in blob:
            hits.append(e)
    return hits


def run_demo() -> Dict[str, object]:
    entries = load_database()
    with_cve = [e for e in entries if e.get("cve")]
    rng_hits = search_vulnerabilities("prng")
    return {
        "total_incidents": len(entries),
        "incidents_with_cve": len(with_cve),
        "prng_related_hits": [e["name"] for e in rng_hits],
        "categories": sorted({e["category"] for e in entries}),
    }
