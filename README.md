<div align="center">

# BITCOIN ENDGAME
### *An Independent Research Laboratory Investigating Bitcoin Cryptographic Security Under Non-Human Intelligence, Alien Mathematics, and Fault-Tolerant Quantum Threats*

[![Verified: 61 GitHub Repos](https://img.shields.io/badge/Intelligence-61%20Live--Verified%20Repos-00C853?style=for-the-badge)](research/github-landscape.md)
[![Independent Audit: PASS](https://img.shields.io/badge/Technical%20Audit-10%2F10%20Verified-58a6ff?style=for-the-badge)](docs/independent-audit.md)
[![Python 3.10+](https://img.shields.io/badge/Python%203.10%2B-Zero%20Runtime%20Deps-3776AB?style=for-the-badge&logo=python&logoColor=white)](endgame_lab/)
[![CI: Passing](https://img.shields.io/badge/CI-Verified%20Green-3fb950?style=for-the-badge)](.github/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-black?style=for-the-badge)](LICENSE)

> **Central Research Question:** *Could increasingly advanced artificial intelligence, non-human cognitive architectures, mathematical breakthroughs, or fault-tolerant quantum computers compromise Bitcoin's cryptographic security—and how can Bitcoin defend itself?*

</div>

---

## 1. Project Introduction & Research Objectives

Bitcoin's ledger is a global thermodynamic bet that two mathematical primitives—**cryptographic hashing (`SHA-256`, `RIPEMD-160`)** and **prime-order elliptic-curve discrete logarithms (`secp256k1`)**—remain opaque even to adversaries far outside human biological cognition. This repository is a **reproducible, zero-dependency Python 3.10+ research laboratory** built to test that bet with primary-source rigor, separating `[PROVEN]` facts and `[DEMONSTRATED]` benchmarks from `[THEORETICAL]` models and `[SPECULATIVE]` claims.

### Core Research Objectives
1. Audit Bitcoin's full cryptographic stack directly against official specifications and reference source code.
2. Separate real AI breakthroughs (autonomous 0-day discovery, Lean 4 theorem proving, evolutionary algorithm search) from hype surrounding full-round primitive breaks.
3. Quantify classical vs. quantum search-space bounds for 12-word (`128-bit`) and 24-word (`256-bit`) BIP-39 phrases and `secp256k1` keys.
4. Model late-2026 fault-tolerant quantum hardware gaps against Shor's algorithm, Grover's algorithm, and NIST Post-Quantum Cryptography (`FIPS 203–206`, `IR 8547`).
5. Provide runnable, synthetic-data-only Python laboratories, computed mathematical figures, and an offline interactive security dashboard.

---

## 2. Executive Research Findings (December 2026)

| Threat Vector | Epistemic Status | Target Layer | Practical Threat Today | Realistic Horizon | Primary Defense |
| :--- | :---: | :--- | :---: | :--- | :--- |
| **Implementation / PRNG / Nonce Bugs** | `[PROVEN]` | Wallet RNG, ECDSA nonces, side channels | **CRITICAL (Active since 2010)** | Ongoing | RFC 6979, BIP-340, CSPRNG, constant-time `libsecp256k1` |
| **AI Automated Vulnerability Discovery** | `[PROVEN]` | Wallet firmware, C/C++ consensus & signing code | **HIGH (Active 2024–2026)** | Immediate | AI defensive auditing, Lean 4 formal verification, fuzzing |
| **Quantum Shor's Algorithm (ECDLP)** | `[THEORETICAL]` | `secp256k1` exposed pubkeys (`P2PK`, reused `P2PKH`, `P2TR`) | **NONE (25×–49× short in logical qubits)** | 2030s–2040s (hardware-gated) | BIP-360 (`P2MR`), NIST PQC opcodes, BIP-361 sunset |
| **AI Cryptanalysis of Core Primitives** | `[DEMONSTRATED]` *(reduced-round only)* | Full-round `SHA-256`, `secp256k1` ECDLP | **NONE** | Unknown / No known path | 64-round avalanche (`49.8%` bit flip); flat gradient landscape |
| **Quantum Grover's Algorithm (SHA-256)** | `[THEORETICAL]` | PoW mining, `HASH160` / `HASH256` preimage | **NONE** | Impractical (sequential depth) | Quadratic-only speedup ($2^{256} \to 2^{128}$ sequential ops) |
| **BIP-39 12-Word / 24-Word Brute Force** | `[PROVEN]` *(secure)* | 128-bit & 256-bit CSPRNG seeds | **NONE** | Thermodynamically infeasible | Proper CSPRNG entropy + optional BIP-39 passphrase |

---

## 3. The Alien-Mind Thesis: Non-Human Cognition & AI Threat Analysis

Classical threat models assume **human-like cryptanalysts**—bounded working memory, sequential reasoning, and manual code review. Between 2023 and December 2026, civilization built **non-human problem-solvers** that explore mathematical and software state spaces in fundamentally alien ways:

```mermaid
flowchart TB
    subgraph ALIEN["Non-Human / Alien-Mind Search Manifolds"]
        A1["Gradient & Attention Manifolds<br/>(Neural Distinguishers, SALSA)"]
        A2["Evolutionary Program Search<br/>(FunSearch, AlphaEvolve)"]
        A3["RL Formal Proof Trees<br/>(AlphaProof / Lean 4)"]
        A4["Autonomous Agentic Exploitation<br/>(Big Sleep, Mythos, Codex Security)"]
        A5["Quantum Hilbert-Space Interference<br/>(Shor QFT, Grover Amplification)"]
    end

    BTC["Bitcoin Cryptographic Stack"]
    A1 -. "Blocked by Avalanche<br/>(127.55 / 256 bit flips)" .-> BTC
    A2 -. "Constant-Factor Gains Only<br/>(Indirect: Quantum Circuit Opt.)" .-> BTC
    A3 == "Net Defensive Advantage<br/>(Machine-Checked Proofs)" ==> BTC
    A4 == "ACTIVE THREAT<br/>(5,087+ OSS Flaws in 2026)" ==> BTC
    A5 == "POLYNOMIAL BREAK ON ECDLP<br/>(<=1,450 Logical Qubits, Mar 2026 est.)" ==> BTC
```

### The Seven Archetypes of Non-Human Cryptographic Intelligence

| Archetype | Verified Systems (2019–2026) | How It Explores Cryptography | Documented Reality | Threat Level |
| :--- | :--- | :--- | :--- | :---: |
| **1. Statistical Dreamer** | Gohr (CRYPTO 2019), `deep_speck`, Meta `SALSA`/`VERDE` | Hunts faint non-uniform probability shadows across millions of ciphertext pairs. | Breaks 11-round Speck32/64 & sparse-secret LWE; **blind to full-round `SHA-256`**. | `LOW` |
| **2. Evolutionary Mutator** | DeepMind **FunSearch** (2023), **AlphaEvolve** (2025–2026) | Mutates code ASTs inside a scored evolutionary loop (found 48-mult $4\times 4$ complex matrix multiply, beating Strassen 1969). | Needs a smooth fitness signal; **indirect risk** is shrinking quantum Toffoli circuits. | `MEDIUM` |
| **3. Formalist Oracle** | DeepMind **AlphaProof** (IMO 2024: 28/42 in Lean 4) | Explores formal proof trees with zero hallucinations. | **Defensive win**: formally verifying `libsecp256k1` and PQC signing code. | `DEFENSIVE` |
| **4. Agentic Structuralist** | Anthropic **Claude Mythos Preview** (Jul 2026) | Multi-day autonomous hypothesis→code→test loops (~1B tokens). | Found lattice automorphism in withdrawn **`HAWK-256`** ($2^{64} \to 2^{38}$) & 7-rd AES-128 "Möbius Bridge"; **full-round AES/SHA-256/ML-DSA/`secp256k1` intact**. | `MEDIUM-HIGH` |
| **5. Swarm Auditor** | Google **Big Sleep**, **DARPA AIxCC**, OpenAI **Codex Security**, **Mythos** | Reads millions of lines of C/C++/Rust/firmware simultaneously. | Found `CVE-2025-6965` (SQLite 0-day), 16-yr FFmpeg flaw, 112 Firefox bugs, **5,087 OSS disclosures across 680 projects** by Nov 2026 (only 629 patched). | **`CRITICAL`** |
| **6. Physical Whisperer** | `EM-X-DL` (`arXiv:2011.06139`), Minerva, TPM-Fail | Converts subtle timing/EM leaks into lattice Hidden Number Problems (HNP). | Extracts keys in **< 20 averaged EM traces** on unhardened devices. | `HIGH (Physical)` |
| **7. Hilbert-Space Mind** | Fault-Tolerant Quantum Computer (Shor + QEC) | Uses constructive/destructive amplitude interference across $2^n$ states. | Late-2026 hardware (**48 logical qubits**) is **25×–49× short**; T-state error **1,000×–2,000×** too noisy. | **`EXISTENTIAL (2030s+)`** |

*Full analysis:* [`docs/ai-cryptanalysis.md`](docs/ai-cryptanalysis.md)

---

## 4. Bitcoin Cryptographic Architecture

- **Hash Layer:** `SHA-256` (`HASH256` = double SHA-256 for PoW, `txid`, Merkle trees; `TaggedHash` for BIP-340/341) and `RIPEMD-160` (`HASH160` = `RIPEMD160(SHA256(x))` for 20-byte `P2PKH`/`P2SH`/`P2WPKH`).
- **Elliptic Curve (`secp256k1`, `bitcoin-core/secp256k1` v0.7.1):** $y^2 \equiv x^3 + 7 \pmod{p}$ with $p = 2^{256} - 2^{32} - 977$, prime order $n$, cofactor $h = 1$, GLV endomorphism $\lambda^3 \equiv 1 \pmod n$, default **RFC 6979** nonces, constant-time signed-comb scalar multiplication, and runtime scalar blinding.
- **Signatures:** DER-encoded **ECDSA** (Low-$S$ canonicalized) and **BIP-340 Schnorr** (32-byte x-only pubkeys, 64-byte linear signatures enabling MuSig2 & batch verification).
- **Address Evolution:** `P2PK` → `P2PKH` (`1…`) → `P2SH` (`3…`) → SegWit v0 `P2WPKH`/`P2WSH` (`bc1q…`) → Taproot `P2TR` (`bc1p…`) → Draft **BIP-360 `P2MR`** (`bc1z…`).

*Full architecture & equations:* [`docs/bitcoin-cryptography.md`](docs/bitcoin-cryptography.md) | [`docs/architecture.md`](docs/architecture.md)

---

## 5. 12-Word vs. 24-Word BIP-39 Mathematics

$$\text{CS} = \frac{\text{ENT}}{32} \qquad\qquad \text{MS} = \frac{\text{ENT} + \text{CS}}{11} \qquad\qquad \text{Seed} = \text{PBKDF2-HMAC-SHA512}\big(\text{NFKD}(M),\; \text{NFKD}(\text{"mnemonic"} \parallel P),\; 2048,\; 64\big)$$

| Metric | 32-bit Broken PRNG (`Milk Sad`) | 12-Word BIP-39 | 24-Word BIP-39 |
| :--- | :---: | :---: | :---: |
| **Entropy ($\text{ENT}$)** | 32 bits | 128 bits | 256 bits |
| **SHA-256 Checksum ($\text{CS}$)** | — | 4 bits (`6.25%` pass) | 8 bits (`0.39%` pass) |
| **Encoded Bits ($\text{ENT} + \text{CS}$)** | — | 132 bits | 264 bits |
| **Valid Space ($2^{\text{ENT}}$)** | $4.29 \times 10^{9}$ | $3.40 \times 10^{38}$ | $1.16 \times 10^{77}$ |
| **Classical Exhaustion @ $10^{12}$ H/s** | **0.004 seconds** | $1.08 \times 10^{19}$ yrs | $3.67 \times 10^{57}$ yrs |
| **Quantum Grover (Sequential)** | 16 bits | 64 bits (serial PBKDF2) | **128 bits (serial PBKDF2)** |
| **Landauer Min Energy @ 2.725 K** | $10^{-47.33}$ solar-yrs | $10^{-18.43}$ solar-yrs | **$10^{+20.10}$ solar-yrs** |

*Full mathematical derivation:* [`docs/bip39-mathematics.md`](docs/bip39-mathematics.md) | [`research/mathematical-analysis.md`](research/mathematical-analysis.md)

---

## 6. Quantum Threats, Satoshi Wallet Security & Post-Quantum Migration

- **Shor's Algorithm (`secp256k1`):** March 2026 Google Quantum AI estimates (`ePrint 2026/625`) require **≤1,200–1,450 logical qubits** and **<500,000 physical qubits** at $10^{-3}$ gate error. Late-2026 demonstrated hardware (**Quantinuum Helios**: 48 logical qubits; **Google Willow**: 105 physical qubits, $10^{-4}$ cultivated T-state error; **IBM Nighthawk r3**: 520 physical qubits) remains **25×–49× short in logical qubits** and **1,000×–2,000× noisier** than Gidney's $10^{-7}$ cultivated T-state assumption.
- **Satoshi & Early `P2PK` Exposure:** Early Bitcoin v0.1 coinbase outputs locked funds directly to raw 65-byte public keys (**~1.72M BTC** in `P2PK`, including **~1.0–1.1M BTC** statistically clustered as Patoshi by Sergio Demian Lerner). Combined with reused `P2PKH` and `P2TR`, **~6.26M+ BTC (>30–34% of supply)** faces long-exposure offline quantum risk.
- **NIST PQC & Blockspace Reality:** Every NIST post-quantum signature (`FN-DSA-512` 666 B, `ML-DSA-44` 2,420 B, `SLH-DSA-128s` 7,856 B) exceeds Bitcoin Script's legacy **520-byte stack limit** (10.4×–779× larger than 64-byte Schnorr). Active soft-fork tracks include **BIP-360 (`P2MR`, `bc1z…`)**, **BIP-361** (phased legacy sunset), and **Hourglass V2** (1 BTC/block `P2PK` throttling).

*Deep dives:* [`docs/quantum-threat.md`](docs/quantum-threat.md) | [`docs/satoshi-wallet-security.md`](docs/satoshi-wallet-security.md) | [`docs/post-quantum-bitcoin.md`](docs/post-quantum-bitcoin.md)

---

## 7. Technical Diagrams & Computed Visualizations

| Classical Search-Space Exhaustion (Log-Log) | Finite-Field Curve $E(\mathbb{F}_{97}): y^2 \equiv x^3 + 7$ |
| :---: | :---: |
| ![Search-Space Exhaustion](figures/search_space_log_timescale.png) | ![Toy ECC](figures/toy_ecc_point_addition.png) |

| Grover Amplitude Amplification ($N = 256$) | NIST Post-Quantum Signature Size Bloat |
| :---: | :---: |
| ![Grover Amplification](figures/grover_amplitude_amplification.png) | ![PQC Signature Bloat](figures/pqc_signature_size_log.png) |

---

## 8. Primary Research Sources (Five Official Mandated Authorities)

Audited directly against source code and specifications (see [`research/primary-sources.md`](research/primary-sources.md)):

1. **Bitcoin BIPs** — [`https://github.com/bitcoin/bips`](https://github.com/bitcoin/bips)  
   *Audited:* `bip-0032.mediawiki`, `bip-0039.mediawiki`, `bip-0044.mediawiki`, `bip-0141.mediawiki`, `bip-0340.mediawiki`, `bip-0341.mediawiki`, `bip-0342.mediawiki`, `bip-0360.mediawiki`, `bip-0361.mediawiki`.
2. **Bitcoin Core** — [`https://github.com/bitcoin/bitcoin`](https://github.com/bitcoin/bitcoin)  
   *Audited:* `src/crypto/sha256.cpp`, `src/crypto/ripemd160.cpp`, `src/pubkey.cpp`.
3. **`libsecp256k1`** — [`https://github.com/bitcoin-core/secp256k1`](https://github.com/bitcoin-core/secp256k1) (`v0.7.1`)  
   *Audited:* `src/group_impl.h`, `src/scalar_4x64_impl.h`, `src/scalar_impl.h`, `src/secp256k1.c`, `src/ecmult_gen_impl.h`, `src/modules/schnorrsig/main_impl.h`.
4. **Trezor Python Mnemonic** — [`https://github.com/trezor/python-mnemonic`](https://github.com/trezor/python-mnemonic)  
   *Audited:* `src/mnemonic/mnemonic.py` (`PBKDF2_ROUNDS=2048`, `radix=2048`, NFKD, `Bitcoin seed`).
5. **NIST Post-Quantum Cryptography** — [`https://csrc.nist.gov/projects/post-quantum-cryptography`](https://csrc.nist.gov/projects/post-quantum-cryptography)  
   *Audited:* `FIPS 203` (`ML-KEM`), `FIPS 204` (`ML-DSA`), `FIPS 205` (`SLH-DSA`), `NIST IR 8545` (`HQC`), draft `FIPS 206` (`FN-DSA`), `NIST IR 8547` (2030/2035 deprecation).

---

## 9. Installation, Reproducibility & Research Experiments

**Zero third-party runtime dependencies** — runs directly on standard **Python 3.10+**:

```bash
git clone https://github.com/metopq/bitcoin-endgame-ai-cryptography.git
cd bitcoin-endgame-ai-cryptography

# Run one-command independent reproducibility & audit check
python3 scripts/verify_all.py

# Run all 10 educational laboratories via unified CLI
python3 -m endgame_lab.cli --experiment all

# Run individual modular laboratories
python3 experiments/bip39-laboratory/run.py
python3 experiments/entropy-visualizer/run.py
python3 experiments/weak-rng/run.py
python3 experiments/elliptic-curve-toy-model/run.py
python3 experiments/quantum-simulator/run.py
python3 experiments/ai-cryptanalysis/run.py
python3 experiments/post-quantum-comparison/run.py

# Rebuild & open the offline interactive HTML dashboard
python3 simulators/bitcoin-security-dashboard/build.py
# Open simulators/bitcoin-security-dashboard/index.html in any browser
```

---

## 10. Repository Map, Audit, Limitations & Future Roadmap

- **Independent Technical Audit (`10/10 PASS`):** [`docs/independent-audit.md`](docs/independent-audit.md)
- **Research Archive:** [`research/literature-review.md`](research/literature-review.md) | [`research/github-landscape.md`](research/github-landscape.md) | [`research/historical-vulnerabilities.md`](research/historical-vulnerabilities.md) | [`research/future-threat-model.md`](research/future-threat-model.md) | [`research/research-hypotheses.md`](research/research-hypotheses.md)
- **Source Analysis:** [`source-analysis/repository-comparison.md`](source-analysis/repository-comparison.md)
- **Limitations:** Strictly educational and defensive; uses synthetic keys/curves only (non-constant-time educational Python math must never be used to hold real funds); live `bitcoin/bitcoin/src/script/interpreter.cpp` full-file audit and finalized `FIPS 206` fixed-point benchmarks are tracked in our roadmap.
- **Future Research Roadmap:**
  1. Lean 4 formalization benchmarks for elliptic-curve scalar arithmetic.
  2. Multi-year BIP-360 / BIP-361 / Hourglass V2 fee-market & UTXO consolidation simulator.
  3. Embedded hardware-wallet side-channel evaluation for `ML-DSA` and finalized `FN-DSA`.
  4. Automated AI-assisted fuzzing harness for PSBT v2 and post-quantum script opcodes.

---

<div align="center">

**MIT License — Copyright (c) 2026 [Rashid](https://github.com/metopq) (`@metopq`)**  
*Cite via [`CITATION.cff`](CITATION.cff) • Security policy in [`SECURITY.md`](SECURITY.md)*

</div>
