"""Rebuild the offline Bitcoin Security & Future Threat HTML Dashboard."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from endgame_lab.future_threat_dashboard import generate_dashboard_html


def main() -> None:
    out = generate_dashboard_html()
    print(f"[OK] Built offline dashboard -> {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
