"""
Experiment 10: Evidence-Based Future Threat Dashboard Generator.

Builds a self-contained, offline interactive HTML dashboard (dashboard/index.html)
integrating Entropy Explorer, Bitcoin Exposure Flow, PQC Comparison Matrix,
Searchable Historical Vulnerability Database, and Future Threat Scenarios.
Zero external CDN or network dependencies.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict

from endgame_lab.btc_security_flow import EXPOSURE_PROFILES
from endgame_lab.entropy_visualizer import compare_entropy_levels
from endgame_lab.pqc_comparison import build_comparison_rows
from endgame_lab.vuln_database import load_database

OUTPUT_HTML = Path(__file__).resolve().parent.parent / "simulators" / "bitcoin-security-dashboard" / "index.html"

THREAT_SCENARIOS = [
    {
        "vector": "Wallet Implementation / PRNG / Nonce Bugs",
        "status": "PROVEN",
        "severity": "CRITICAL",
        "horizon": "Active Today (2010–2026+)",
        "summary": "100% of historical Bitcoin cryptographic losses came from weak PRNGs, nonce reuse, brainwallets, or side channels.",
    },
    {
        "vector": "AI Automated Vulnerability Discovery",
        "status": "PROVEN",
        "severity": "HIGH",
        "horizon": "Immediate (2024–2026+)",
        "summary": "Autonomous agents (Big Sleep, Codex Security, Claude Mythos) find real 0-days faster than maintainers patch firmware.",
    },
    {
        "vector": "AI Cryptanalysis of Full-Round Primitives",
        "status": "DEMONSTRATED (reduced-round only)",
        "severity": "LOW",
        "horizon": "Unknown / No Known Path",
        "summary": "Zero attacks break full 64-round SHA-256 or secp256k1 ECDLP; avalanche flattens gradient landscapes.",
    },
    {
        "vector": "Quantum Shor's Algorithm (ECDLP)",
        "status": "THEORETICAL",
        "severity": "EXISTENTIAL (Long-Term)",
        "horizon": "2030s–2040s (Hardware-Gated)",
        "summary": "Late-2026 hardware (48 logical qubits) is 25x–49x short of <=1,200–2,330 logical qubits; 6.26M+ BTC exposed long-term.",
    },
    {
        "vector": "Quantum Grover's Algorithm (SHA-256)",
        "status": "THEORETICAL",
        "severity": "NEGLIGIBLE",
        "horizon": "Impractical (Sequential Depth)",
        "summary": "Quadratic-only speedup (2^256 -> 2^128 sequential ops) with massive QEC overhead.",
    },
]


def generate_dashboard_html(out_path: Path = OUTPUT_HTML) -> Path:
    payload = {
        "entropy": [r.__dict__ for r in compare_entropy_levels()],
        "exposure": EXPOSURE_PROFILES,
        "pqc": build_comparison_rows(),
        "vulns": load_database(),
        "scenarios": THREAT_SCENARIOS,
    }
    data_json = json.dumps(payload)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bitcoin Endgame — Interactive Cryptographic Research Dashboard</title>
<style>
  :root {{
    --bg: #0d1117; --card: #161b22; --border: #30363d; --text: #e6edf3;
    --muted: #8b949e; --blue: #58a6ff; --green: #3fb950; --amber: #d29922; --red: #f85149; --purple: #bc8cff;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: var(--bg); color: var(--text); line-height: 1.5; }}
  header {{ padding: 24px 28px; border-bottom: 1px solid var(--border); background: #010409; }}
  h1 {{ margin: 0 0 6px; font-size: 1.65rem; }}
  .sub {{ color: var(--muted); font-size: 0.95rem; margin: 0; }}
  main {{ max-width: 1180px; margin: 0 auto; padding: 20px 24px 48px; }}
  nav {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 20px; }}
  nav button {{ background: var(--card); color: var(--text); border: 1px solid var(--border); padding: 8px 14px; border-radius: 6px; cursor: pointer; font-weight: 600; }}
  nav button.active {{ background: var(--blue); color: #010409; border-color: var(--blue); }}
  section {{ display: none; }}
  section.active {{ display: block; }}
  .card {{ background: var(--card); border: 1px solid var(--border); border-radius: 8px; padding: 16px; margin-bottom: 16px; overflow-x: auto; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 0.9rem; }}
  th, td {{ padding: 10px 10px; border-bottom: 1px solid var(--border); text-align: left; vertical-align: top; }}
  th {{ color: var(--muted); font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.04em; }}
  .badge {{ display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 0.75rem; font-weight: 700; }}
  .b-red {{ background: rgba(248,81,73,0.18); color: var(--red); }}
  .b-amber {{ background: rgba(210,153,34,0.18); color: var(--amber); }}
  .b-green {{ background: rgba(63,185,80,0.18); color: var(--green); }}
  .b-blue {{ background: rgba(88,166,255,0.18); color: var(--blue); }}
  input[type=search], select {{ background: #0d1117; color: var(--text); border: 1px solid var(--border); border-radius: 6px; padding: 8px 12px; width: 100%; max-width: 420px; margin-bottom: 12px; }}
  .bar-wrap {{ background: #0d1117; border-radius: 4px; height: 14px; overflow: hidden; min-width: 140px; }}
  .bar {{ height: 100%; background: linear-gradient(90deg, var(--blue), var(--purple)); }}
  a {{ color: var(--blue); text-decoration: none; }}
  footer {{ text-align: center; color: var(--muted); font-size: 0.82rem; margin-top: 24px; }}
</style>
</head>
<body>
<header>
  <h1>BITCOIN ENDGAME — Cryptographic Research Dashboard</h1>
  <p class="sub">Offline interactive laboratory: Entropy &bull; Key Exposure &bull; NIST PQC &bull; Historical Failures &bull; Future Threat Scenarios</p>
</header>
<main>
  <nav id="tabs">
    <button class="active" data-tab="threats">Future Threat Scenarios</button>
    <button data-tab="entropy">Entropy Explorer</button>
    <button data-tab="pqc">Post-Quantum Matrix</button>
    <button data-tab="exposure">Address Exposure</button>
    <button data-tab="vulns">Vulnerability DB</button>
  </nav>

  <section id="threats" class="active"><div class="card"><table id="tbl-threats"></table></div></section>
  <section id="entropy"><div class="card"><table id="tbl-entropy"></table></div></section>
  <section id="pqc"><div class="card"><table id="tbl-pqc"></table></div></section>
  <section id="exposure"><div class="card"><table id="tbl-exposure"></table></div></section>
  <section id="vulns">
    <div class="card">
      <input type="search" id="vuln-search" placeholder="Search CVEs, PRNG, nonce, Milk Sad, Randstorm, TPM...">
      <table id="tbl-vulns"></table>
    </div>
  </section>

  <footer>MIT License &bull; Copyright &copy; 2026 Rashid (@metopq) &bull; Strictly educational &amp; synthetic data only</footer>
</main>
<script>
const DATA = {data_json};

document.querySelectorAll('#tabs button').forEach(btn => {{
  btn.addEventListener('click', () => {{
    document.querySelectorAll('#tabs button').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('section').forEach(s => s.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById(btn.dataset.tab).classList.add('active');
  }});
}});

function badgeClass(sev) {{
  if (/CRITICAL|EXISTENTIAL/.test(sev)) return 'b-red';
  if (/HIGH/.test(sev)) return 'b-amber';
  if (/LOW|NEGLIGIBLE/.test(sev)) return 'b-green';
  return 'b-blue';
}}

document.getElementById('tbl-threats').innerHTML =
  '<thead><tr><th>Threat Vector</th><th>Status</th><th>Severity</th><th>Horizon</th><th>Evidence Summary</th></tr></thead><tbody>' +
  DATA.scenarios.map(s => `<tr><td><strong>${{s.vector}}</strong></td><td><span class="badge b-blue">${{s.status}}</span></td><td><span class="badge ${{badgeClass(s.severity)}}">${{s.severity}}</span></td><td>${{s.horizon}}</td><td>${{s.summary}}</td></tr>`).join('') +
  '</tbody>';

document.getElementById('tbl-entropy').innerHTML =
  '<thead><tr><th>Bits</th><th>log10(Space)</th><th>Grover Bits</th><th>log10 yrs @ 1e9</th><th>log10 yrs @ 1e12</th><th>log10 yrs @ 1e21</th><th>Relative Scale</th></tr></thead><tbody>' +
  DATA.entropy.map(r => `<tr><td><strong>${{r.bits}}-bit</strong></td><td>${{r.log10_keyspace}}</td><td>${{r.grover_effective_bits}}</td><td>${{r.log10_years_1e9_hps}}</td><td>${{r.log10_years_1e12_hps}}</td><td>${{r.log10_years_1e21_hps}}</td><td><div class="bar-wrap"><div class="bar" style="width:${{Math.min(100, (r.bits/256)*100)}}%"></div></div></td></tr>`).join('') +
  '</tbody>';

document.getElementById('tbl-pqc').innerHTML =
  '<thead><tr><th>Scheme</th><th>Family</th><th>PK (B)</th><th>Sig (B)</th><th>Bloat</th><th>&gt;520B Cap?</th><th>Max TPS</th><th>100% Migration (Days)</th></tr></thead><tbody>' +
  DATA.pqc.map(p => `<tr><td><strong>${{p.name}}</strong></td><td>${{p.family}}</td><td>${{p.pubkey_bytes.toLocaleString()}}</td><td>${{p.sig_bytes.toLocaleString()}}</td><td>${{p.sig_bloat_vs_schnorr}}x</td><td><span class="badge ${{p.exceeds_520b_script_limit ? 'b-red' : 'b-green'}}">${{p.exceeds_520b_script_limit ? 'YES' : 'NO'}}</span></td><td>${{p.max_tps}}</td><td>${{p.migration_days_100pct.toLocaleString()}}</td></tr>`).join('') +
  '</tbody>';

document.getElementById('tbl-exposure').innerHTML =
  '<thead><tr><th>Output Script Type</th><th>Pubkey Visible Before Spend?</th><th>Quantum Attack Window</th></tr></thead><tbody>' +
  DATA.exposure.map(e => `<tr><td><strong>${{e.script_type}}</strong></td><td>${{e.pubkey_visible_before_spend}}</td><td>${{e.quantum_exposure}}</td></tr>`).join('') +
  '</tbody>';

function renderVulns(filterText) {{
  const q = (filterText || '').trim().toLowerCase();
  const rows = DATA.vulns.filter(v => !q || JSON.stringify(v).toLowerCase().includes(q));
  document.getElementById('tbl-vulns').innerHTML =
    '<thead><tr><th>Date</th><th>Incident</th><th>CVE</th><th>Category</th><th>Root Cause</th><th>Source</th></tr></thead><tbody>' +
    rows.map(v => `<tr><td>${{v.date}}</td><td><strong>${{v.name}}</strong></td><td><code>${{v.cve || '—'}}</code></td><td><span class="badge b-amber">${{v.category}}</span></td><td>${{v.root_cause}}</td><td><a href="${{v.source_url}}" target="_blank" rel="noopener">Link</a></td></tr>`).join('') +
    '</tbody>';
}}
renderVulns('');
document.getElementById('vuln-search').addEventListener('input', e => renderVulns(e.target.value));
</script>
</body>
</html>
"""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")
    return out_path


def run_demo() -> Dict[str, object]:
    p = generate_dashboard_html()
    return {"dashboard_path": str(p.name), "bytes": p.stat().st_size, "scenarios": len(THREAT_SCENARIOS)}
