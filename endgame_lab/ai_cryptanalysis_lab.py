"""
Experiment 6: AI & Automated Cryptanalysis Research Framework.

Analyzes deliberately weakened toy cryptographic primitives (Caesar shift,
single-byte XOR, 1-round toy ARX) vs. full-round SHA-256 avalanche baseline,
and performs defensive static pattern auditing on synthetic code snippets
to flag weak PRNGs and hardcoded nonces (no real wallet targeting).
"""

from __future__ import annotations

import hashlib
import math
import re
from collections import Counter
from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class AuditFinding:
    rule_id: str
    severity: str
    description: str
    matched_pattern: str


STATIC_RULES = [
    ("PRNG-001", "CRITICAL", "Non-cryptographic Mersenne Twister PRNG detected.", r"\bmt19937\b"),
    ("PRNG-002", "CRITICAL", "Non-cryptographic JS Math.random() detected.", r"Math\.random\s*\("),
    ("PRNG-003", "HIGH", "Python stdlib random module used instead of secrets.", r"\brandom\.(randint|randrange|getrandbits|choice)\s*\("),
    ("NONCE-001", "CRITICAL", "Potential hardcoded constant ECDSA nonce k.", r"\bnonce_k\s*=\s*(?:0x[0-9a-fA-F]+|\d+)"),
    ("MASK-001", "HIGH", "Suspicious low-byte entropy truncation mask.", r"&\s*0x(?:00)?0000ff\b"),
]


def shannon_entropy_bytes(data: bytes) -> float:
    if not data:
        return 0.0
    counts = Counter(data)
    n = len(data)
    return -sum((c / n) * math.log2(c / n) for c in counts.values())


def score_english_plaintext(text: str) -> float:
    """Simple frequency heuristic used by automated distinguishers on toy ciphers."""
    freq_order = " etaoinshrdlcumwfgypbvkjxqz"
    score = 0.0
    for ch in text.lower():
        if ch in freq_order:
            score += (len(freq_order) - freq_order.index(ch))
    return score


def analyze_toy_caesar(ciphertext: str) -> Dict[str, object]:
    """Automated hypothesis search over all 26 shifts of a toy Caesar cipher."""
    best_shift = 0
    best_text = ciphertext
    best_score = -1.0
    for shift in range(26):
        cand = []
        for ch in ciphertext:
            if "a" <= ch <= "z":
                cand.append(chr((ord(ch) - ord("a") - shift) % 26 + ord("a")))
            elif "A" <= ch <= "Z":
                cand.append(chr((ord(ch) - ord("A") - shift) % 26 + ord("A")))
            else:
                cand.append(ch)
        s = "".join(cand)
        sc = score_english_plaintext(s)
        if sc > best_score:
            best_score = sc
            best_shift = shift
            best_text = s
    return {"recovered_shift": best_shift, "recovered_text": best_text, "score": round(best_score, 1)}


def analyze_toy_single_byte_xor(ciphertext: bytes) -> Dict[str, object]:
    """Automated distinguisher recovering the key byte of a toy single-byte XOR cipher."""
    best_key = 0
    best_text = ""
    best_score = -1.0
    for key in range(256):
        pt = bytes(b ^ key for b in ciphertext)
        try:
            decoded = pt.decode("ascii")
        except UnicodeDecodeError:
            continue
        sc = score_english_plaintext(decoded)
        if sc > best_score:
            best_score = sc
            best_key = key
            best_text = decoded
    return {"recovered_key_hex": f"0x{best_key:02x}", "recovered_text": best_text, "score": round(best_score, 1)}


def sha256_avalanche_wall(trials: int = 128) -> Dict[str, float]:
    """Quantify why neural/statistical distinguishers fail on full 64-round SHA-256."""
    flips = []
    for i in range(trials):
        msg = f"synthetic-avalanche-input-{i:04d}".encode("utf-8")
        alt = bytearray(msg)
        alt[i % len(alt)] ^= 1 << (i % 8)
        h1 = hashlib.sha256(msg).digest()
        h2 = hashlib.sha256(bytes(alt)).digest()
        flips.append(sum((a ^ b).bit_count() for a, b in zip(h1, h2)))
    mean_bits = sum(flips) / len(flips)
    return {
        "mean_bit_flips": round(mean_bits, 2),
        "expected_ideal": 128.0,
        "bias_from_random_pct": round(abs(mean_bits - 128.0) / 256.0 * 100.0, 3),
    }


def static_code_audit(source_snippet: str) -> List[AuditFinding]:
    """Defensive static scanner flagging weak RNG / nonce patterns in supplied code."""
    findings: List[AuditFinding] = []
    for rule_id, severity, desc, pattern in STATIC_RULES:
        m = re.search(pattern, source_snippet)
        if m:
            findings.append(AuditFinding(rule_id, severity, desc, m.group(0)))
    return findings


def run_demo() -> Dict[str, object]:
    # 1. Toy Caesar cipher
    sample_caesar = "Ebiil tfpbtbt qeb pbzobq fp zljmobppba"
    caesar_res = analyze_toy_caesar(sample_caesar)

    # 2. Toy single-byte XOR
    toy_plain = b"bitcoin endgame synthetic xor demo message"
    toy_ct = bytes(b ^ 0x5A for b in toy_plain)
    xor_res = analyze_toy_single_byte_xor(toy_ct)

    # 3. Full SHA-256 wall
    sha_wall = sha256_avalanche_wall(128)

    # 4. Static defensive code audit on synthetic vulnerable snippet
    vuln_snippet = (
        "rng = std::mt19937(seed) & 0x000000ff;\n"
        "const x = Math.random();\n"
        "nonce_k = 0xDEADBEEF;\n"
    )
    audit_findings = [f.__dict__ for f in static_code_audit(vuln_snippet)]

    return {
        "toy_caesar_attack": caesar_res,
        "toy_xor_attack": xor_res,
        "full_sha256_avalanche_wall": sha_wall,
        "defensive_static_audit_findings": audit_findings,
    }
