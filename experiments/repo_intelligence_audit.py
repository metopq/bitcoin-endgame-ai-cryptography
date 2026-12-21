"""
Global GitHub Repository Intelligence Auditor.

Loads data/verified_repositories.json (61 live-verified repositories) and computes
exact domain coverage, maintenance activity, license distribution, and star totals.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "research-references" / "verified_repositories.json"


def load_verified_repos(path: Path = DATA_PATH) -> List[Dict[str, Any]]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def summarize_landscape(repos: List[Dict[str, Any]]) -> Dict[str, Any]:
    by_cat: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    licenses: Counter[str] = Counter()
    languages: Counter[str] = Counter()
    active_2026 = 0
    archived = 0

    for r in repos:
        by_cat[r["category"]].append(r)
        licenses[r["license"]] += 1
        languages[r["language"]] += 1
        if r.get("archived"):
            archived += 1
        elif r.get("pushed_at", "") >= "2026-01-01":
            active_2026 += 1

    return {
        "total_repos": len(repos),
        "unique_urls": len({r["url"] for r in repos}),
        "total_stars": sum(r["stars"] for r in repos),
        "active_2026": active_2026,
        "archived": archived,
        "domains": {cat: len(items) for cat, items in by_cat.items()},
        "top_languages": languages.most_common(6),
        "top_licenses": licenses.most_common(6),
    }


def main() -> None:
    repos = load_verified_repos()
    summary = summarize_landscape(repos)
    print("=== Global GitHub Repository Intelligence Audit ===")
    print(f"  Total verified repos : {summary['total_repos']}")
    print(f"  Unique GitHub URLs   : {summary['unique_urls']}")
    print(f"  Combined stars       : {summary['total_stars']:,}")
    print(f"  Active in 2026       : {summary['active_2026']} / {summary['total_repos']}")
    print(f"  Archived             : {summary['archived']}")
    print("\n  Domains:")
    for domain, count in summary["domains"].items():
        print(f"    - {domain:<40} {count:>2} repos")
    print("\n  Top Languages:", ", ".join(f"{k} ({v})" for k, v in summary["top_languages"]))
    print("  Top Licenses :", ", ".join(f"{k} ({v})" for k, v in summary["top_licenses"]))


if __name__ == "__main__":
    main()
