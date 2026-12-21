<div align="center">

# BITCOIN ENDGAME
### *Can Non-Human Intelligence, Alien Mathematics, or Fault-Tolerant Quantum Minds Break Satoshi's Cryptography?*

[![Research: Primary-Source Verified](https://img.shields.io/badge/Verified-61%20Live%20GitHub%20Repos-00C853?style=for-the-badge)](docs/19_global_github_landscape.md)
[![Reports: 20 Monographs](https://img.shields.io/badge/Monographs-20%20Deep%20Reports-58a6ff?style=for-the-badge)](docs/)
[![Python 3.10+](https://img.shields.io/badge/Python%203.10%2B-Zero%20Dependencies-3776AB?style=for-the-badge&logo=python&logoColor=white)](experiments/)
[![CI: Passing](https://img.shields.io/badge/CI-Verified%20Green-3fb950?style=for-the-badge)](.github/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-black?style=for-the-badge)](LICENSE)

> **Central Research Thesis:** *Bitcoin's ledger is not merely software—it is a global thermodynamic bet that certain mathematical problems remain opaque even to minds fundamentally alien to human biology. This repository rigorously tests that bet against frontier artificial intelligence, non-human cognitive architectures, automated theorem proving, fault-tolerant quantum computers, and 17 years of real-world implementation failures.*

</div>

---

## Executive Verdict (December 2026)

| Threat Vector | Epistemic Status | Target Primitive / Layer | Practical Threat Today | Realistic Horizon | Primary Defense |
| :--- | :---: | :--- | :---: | :--- | :--- |
| **Implementation / PRNG / Nonce Bugs** | `[PROVEN]` | Wallet RNG, ECDSA nonces, side channels | **CRITICAL (Active since 2010)** | Ongoing | RFC 6979, BIP-340, CSPRNG, constant-time `libsecp256k1` |
| **AI Automated Vulnerability Discovery** | `[PROVEN]` | Wallet firmware, C/C++ consensus & signing code | **HIGH (Active 2024–2026)** | Immediate | AI defensive auditing, formal verification, fuzzing |
| **Quantum Shor's Algorithm (ECDLP)** | `[THEORETICAL]` | `secp256k1` exposed pubkeys (`P2PK`, reused `P2PKH`, `P2TR`) | **NONE (25×–49× short in logical qubits)** | 2030s–2040s (hardware-gated) | BIP-360 (`P2MR`), NIST PQC signatures, BIP-361 sunset |
| **AI Cryptanalysis of Core Primitives** | `[DEMONSTRATED]` *(reduced-round only)* | Full-round SHA-256, `secp256k1` ECDLP | **NONE** | Unknown / No known path | Margin of 64 SHA-256 rounds; chaotic avalanche landscape |
| **Quantum Grover's Algorithm (SHA-256)** | `[THEORETICAL]` | PoW mining, `HASH160` / `HASH256` preimage | **NONE** | Impractical (sequential depth) | Quadratic-only speedup ($2^{256} \to 2^{128}$ sequential ops) |
| **BIP-39 12-Word / 24-Word Brute Force** | `[PROVEN]` *(secure)* | 128-bit & 256-bit CSPRNG seeds | **NONE** | Thermodynamically infeasible | Proper CSPRNG entropy + optional BIP-39 passphrase |

**The Short Reality:** Across 17 years of public adversarial scrutiny and 2024–2026 frontier AI milestones (**AlphaProof**, **AlphaEvolve**, **Claude Mythos Preview**, **OpenAI Codex Security**, **Google Big Sleep**), **zero** AI or mathematical attacks have weakened full-round `SHA-256` or `secp256k1` ECDLP. Yet **100% of real-world Bitcoin cryptographic thefts** arose from **implementation, PRNG, nonce, or side-channel failures**—precisely the terrain where autonomous AI vulnerability agents now hunt at superhuman speed. Meanwhile, **fault-tolerant quantum computing** remains the sole known mathematical paradigm capable of breaking Bitcoin's elliptic-curve signatures in polynomial time, placing roughly **6.26M+ BTC (>30–34% of supply)**—including **~1.72M BTC in dormant early `P2PK` outputs**—under long-term exposure.

---

## I. The Alien-Mind Thesis: Non-Human Cognition & Cryptographic Manifolds

Every classical textbook evaluates Bitcoin's security against **human-like mathematicians**—bounded working memory, sequential symbolic reasoning, biological fatigue, and a handful of decades to study a single curve (`secp256k1`). That assumption is obsolete.

Between 2023 and December 2026, human civilization built **non-human problem-solvers** that explore high-dimensional state spaces in ways no biological brain can intuitively visualize. Studying Bitcoin's endgame requires understanding **how an alien mind sees cryptography**:

```mermaid
flowchart TB
    subgraph HUMAN["Human Cognitive Manifold"]
        H1["Sequential Symbolic Intuition"]
        H2["Low-Dimensional Geometry"]
        H3["Manual Code Review (100s LOC/day)"]
    end

    subgraph ALIEN["Non-Human / Alien-Mind Search Spaces"]
        A1["Gradient & Attention Manifolds<br/>(Neural Distinguishers, SALSA)"]
        A2["Evolutionary Program Search<br/>(FunSearch, AlphaEvolve)"]
        A3["RL Formal Proof Trees<br/>(AlphaProof / Lean 4)"]
        A4["Autonomous Agentic Exploitation<br/>(Big Sleep, Mythos, Codex Security)"]
        A5["Quantum Hilbert-Space Interference<br/>(Shor QFT, Grover Amplification)"]
    end

    BTC["Bitcoin Cryptographic Stack"]
    A1 -. "Blocked by Avalanche<br/>(127.55 / 256 bit flips)" .-> BTC
    A2 -. "Constant-Factor Speedups Only<br/>(No sub-exp ECDLP)" .-> BTC
    A3 == "Net Defensive Advantage<br/>(Verified C/Rust/Lean Proofs)" ==> BTC
    A4 == "ACTIVE THREAT<br/>(5,087+ OSS Flaws Found in 2026)" ==> BTC
    A5 == "POLYNOMIAL BREAK ON ECDLP<br/>(<=1,450 Logical Qubits, Mar 2026 est.)" ==> BTC
```

### The Seven Archetypes of Non-Human Cryptographic Intelligence

| Archetype | Representative System (2023–2026) | How It "Sees" Bitcoin Cryptography | Current Boundary | Strategic Threat Level |
| :--- | :--- | :--- | :--- | :---: |
| **1. The Statistical Dreamer** | Gohr (2019), `deep_speck`, Meta `SALSA`/`VERDE` | Searches for faint non-uniform probability shadows across millions of input-output pairs in latent space. | Shatters reduced-round ARX (`11-rd Speck32/64`) and sparse-secret LWE; **blind to full-round `SHA-256` avalanche**. | `LOW` |
| **2. The Evolutionary Mutator** | DeepMind **FunSearch** (2023), **AlphaEvolve** (2025–2026) | Mutates code ASTs inside a population loop guided by an exact evaluator—rediscovering algorithms humans missed for 56 years (48-mult $4\times 4$ complex matrix multiply). | Needs a cheap, smooth fitness score. **Dangerous indirectly**: could discover lower-Toffoli quantum circuits for `secp256k1`. | `MEDIUM` |
| **3. The Formalist Oracle** | DeepMind **AlphaProof** (IMO 2024 / *Nature* 2025), **Lean 4** | Explores gigantic formal tactic trees with zero hallucinations—every node is machine-checked by a mathematical kernel. | Brilliant at **verifying** `libsecp256k1` and proving bounds; not yet inventing sub-exponential number theory. | `DEFENSIVE WIN` |
| **4. The Agentic Structuralist** | Anthropic **Claude Mythos Preview** (Jul 2026) | Runs multi-day autonomous hypothesis→code→test loops (~1B output tokens), discovering hidden algebraic symmetries. | Found a nontrivial lattice automorphism in withdrawn **`HAWK-256`** ($2^{64} \to 2^{38}$) & **"Möbius Bridge"** on 7-rd AES-128; **full-round AES, SHA-256, `ML-DSA`, and `secp256k1` intact**. | `MEDIUM-HIGH` |
| **5. The Swarm Auditor** | Google **Big Sleep**, **DARPA AIxCC**, OpenAI **Codex Security**, **Mythos** | Reads millions of lines of C/C++/Rust/firmware simultaneously, simulating heap layouts, sanitizer crashes, and edge-case state machines. | Found `CVE-2025-6965` (SQLite 0-day), 16-yr FFmpeg bug, 112 Firefox bugs, **5,087 OSS disclosures across 680 projects** by Nov 2026 (only 629 patched). | **`CRITICAL`** |
| **6. The Physical Whisperer** | `EM-X-DL` (Danial et al., 2020), Minerva, TPM-Fail | Listens to microscopic power/EM fluctuations and timing jitter, turning 1-bit leaks into lattice Hidden Number Problems (HNP). | Extracts keys in **< 20 averaged EM traces** on unhardened devices; forces constant-time discipline even on CC EAL 4+ silicon. | `HIGH (Physical)` |
| **7. The Hilbert-Space Mind** | Fault-Tolerant Quantum Computer (Shor + QEC) | Exploits constructive and destructive wave interference across $2^{n}$ superposed amplitudes to collapse period-finding into polynomial time. | **25×–49× short** in logical qubits today (Quantinuum Helios: 48 vs. ≤1,200–2,330); Google Willow T-state error ($10^{-4}$) is **1,000×–2,000× noisier** than Gidney's $10^{-7}$ assumption. | **`EXISTENTIAL (2030s–2040s)`** |

### Why Human Intuition Fails—and Why Math Still Holds

A striking paradox emerges when studying non-human cognition against cryptography:

1. **Non-human minds shatter *accidental* complexity, not *engineered* pseudorandomness.**
   - Human software is full of accidental flaws: unseeded Apache Harmony buffers (`CVE-2013-7372`), `std::mt19937` truncated with `& 0xFF` (`CVE-2023-39910`, `CVE-2023-31290`), silent `Math.random()` fallbacks (**Randstorm**), and variable-time scalar multiplication (**TPM-Fail** `CVE-2019-11090`). To an AI swarm auditor, those flaws light up like beacons.
   - By contrast, 64-round `SHA-256` and prime-order `secp256k1` were engineered to flatten every conceivable correlation surface. In our reproducible test (`experiments/hash_security_lab.py`), flipping a single input bit flips **127.55 / 256 output bits (`49.82%`)** on average. For a gradient-based alien mind, that terrain is pure featureless fog.
2. **The Asymmetric Intelligence Trap (Triage Collapse):**
   - When Anthropic's public vulnerability dashboard tracked **5,087 disclosed OSS flaws vs. 629 patched** in late 2026, it exposed Bitcoin's true near-term vulnerability: **non-human minds can discover software flaws faster than human maintainers can patch and ship firmware updates.**
3. **The Hidden Convergence Vector (AI × Quantum):**
   - The single most under-studied scenario is **not** AI breaking `secp256k1` directly—it is **`AlphaEvolve`-class evolutionary agents compiling radically smaller reversible quantum circuits**, shaving millions of Toffoli gates off Shor's algorithm and pulling fault-tolerant attacks forward by years.

---

## II. Visual Mathematical Dashboard

All four charts below are **computed directly from verified mathematical equations** using the reproducible scripts in `experiments/`—zero decorative stock art.

| Classical Brute-Force Exhaustion (Log-Log Scale) | Finite-Field Elliptic Curve $E(\mathbb{F}_{97}): y^2 \equiv x^3 + 7$ |
| :---: | :---: |
| ![Search-Space Exhaustion Times](figures/search_space_log_timescale.png) | ![Toy Elliptic Curve](figures/toy_ecc_point_addition.png) |
| *Even at $10^{21}$ guesses/sec, 256-bit space requires $\sim 3.67 \times 10^{48}$ years—whereas 32-bit broken PRNGs (`Milk Sad`) collapse in **milliseconds**.* | *Discrete modular wrapping scatters points symmetrically across $y = p/2$, destroying smooth geometric locality.* |

| Grover Amplitude Amplification ($N = 256$) | NIST Post-Quantum Signature Size Bloat (Log Scale) |
| :---: | :---: |
| ![Grover Amplitude Amplification](figures/grover_amplitude_amplification.png) | ![PQC Signature Bloat](figures/pqc_signature_size_log.png) |
| *Success probability peaks sharply at $k^* = \lfloor \frac{\pi}{4}\sqrt{N} \rfloor = 12$ ($P = 0.999947$), strictly sequential.* | *Every NIST PQC signature exceeds Bitcoin Script's legacy **520-byte stack limit** (10.4× to 779× larger than 64-byte Schnorr).* |

---

## III. Complete Cryptographic Architecture & Equations

### 1. `secp256k1` Elliptic Curve (`bitcoin-core/secp256k1` v0.7.1)
$$E(\mathbb{F}_p): \quad y^2 \equiv x^3 + 7 \pmod{p}, \qquad p = 2^{256} - 2^{32} - 977$$
- **Cofactor:** $h = 1$ (prime-order cyclic group of order $n$).
- **GLV Endomorphism:** $\phi(x, y) = (\beta x \bmod p, y) = \lambda \cdot (x, y)$ where $\lambda^3 \equiv 1 \pmod n$, giving ~30% faster verification and reducing Pollard's rho by at most $\sqrt{6}$ (~1.3 bits).
- **Constant-Time Hardening:** Zero heap allocations, zero floats, `safegcd` inversion, branch-free signed-comb tables (`ecmult_gen_impl.h`), runtime scalar blinding, and default **RFC 6979** deterministic nonces.

### 2. BIP-39 Entropy, Checksum & Key Stretching (`trezor/python-mnemonic`)
$$\text{CS} = \frac{\text{ENT}}{32} \qquad \text{MS} = \frac{\text{ENT} + \text{CS}}{11} \qquad \text{Seed} = \text{PBKDF2-HMAC-SHA512}\big(\text{NFKD}(M),\; \text{NFKD}(\text{"mnemonic"} \parallel P),\; 2048,\; 64\big)$$

| Phrase | Entropy ($\text{ENT}$) | Checksum ($\text{CS}$) | Encoded Bits | Valid Space | Total Strings | Grover Security | Landauer Energy @ 2.725 K |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Broken PRNG** (`Milk Sad`) | 32 bits | — | — | $2^{32}$ | — | 16 bits | $10^{-47.33}$ solar-years |
| **12-Word Mnemonic** | 128 bits | 4 bits | 132 bits | $2^{128}$ | $2^{132}$ | 64 bits (serial) | $10^{-18.43}$ solar-years |
| **24-Word Mnemonic** | 256 bits | 8 bits | 264 bits | $2^{256}$ | $2^{264}$ | **128 bits (serial)** | **$10^{+20.10}$ solar-years** |

### 3. Quantum Attack Mechanics: Shor vs. Grover

| Primitive | Attack Algorithm | Complexity Shift | Late-2026 Hardware Gap | Verdict |
| :--- | :--- | :--- | :--- | :---: |
| **`secp256k1` / ECDSA / Schnorr** | **Shor's Algorithm** (`QFT` + Abelian HSP) | $2^{128} \to O((\log n)^3)$ | **25×–49× short** (Helios: 48 logical vs ≤1,200–2,330); Willow T-state error **1,000×–2,000×** too noisy | **CRITICAL LONG-TERM** |
| **`SHA-256` (`HASH256`)** | **Grover's Algorithm** (Amplitude Amplification) | $2^{256} \to \Theta(2^{128})$ seq. | +275B× QEC overhead (Amy et al. 2016); $\sqrt{d}$ parallel scaling only | **SAFE** |
| **`RIPEMD-160` (`HASH160`)** | **Grover's Algorithm** | $2^{160} \to \Theta(2^{80})$ seq. | Inverting hash exposes $Q$, **not** private key $d$ | **MIGRATE TO 256-BIT** |

### 4. Bitcoin Post-Quantum Migration Bottlenecks
- **Exposed Supply:** ~1.72M BTC in dormant early `P2PK` (~1.0–1.1M BTC Patoshi cluster), **~6.26M+ BTC (~30% of supply)** as of Jan 2025, **>34%** cited in BIP-361 (Mar 2026). *(Non-additive snapshot estimates.)*
- **Blockspace Reality (1-in-1-out, 4M WU blocks, 164M UTXOs):**
  - Baseline `BIP-340 Schnorr`: **142.4 days** at 100% full blocks (`13.33 TPS`).
  - `FN-DSA-512` *(draft FIPS 206, 666 B)*: **560.2 days** at 100% (`3.39 TPS`).
  - `ML-DSA-44` *(FIPS 204, 2,420 B)*: **1,177.8 days** at 100% (`1.61 TPS`).
  - `SLH-DSA-128s` *(FIPS 205, 7,856 B)*: **2,362.8 days** at 100% (`0.80 TPS`).
- **Active Protocol Responses:** **BIP-360 (`P2MR`, SegWit v2 `bc1z…`)** eliminates Taproot key-path long-exposure risk; **BIP-361** outlines phased deprecation of legacy ECDSA/Schnorr spends; **Hourglass V2** proposes throttling `P2PK` spends to 1 BTC/block (~144 BTC/day).

---

## IV. Global Open-Source Intelligence (61 Live-Verified Repositories)

Audited directly via GitHub's REST API on **December 21, 2026**—zero invented repositories, zero fabricated star counts. Full sortable dataset: [`docs/19_global_github_landscape.md`](docs/19_global_github_landscape.md) & [`data/verified_repositories.json`](data/verified_repositories.json).

| Ecosystem Domain | Verified Repos | Key Flagship Projects |
| :--- | :---: | :--- |
| **Mandatory Primary Sources** | **4** | `bitcoin/bitcoin` (92.5k★), `bitcoin/bips` (11.2k★), `bitcoin-core/secp256k1` (2.5k★), `trezor/python-mnemonic` (959★) |
| **Bitcoin Core & Protocol** | **9** | `rust-bitcoin`, `btcsuite/btcd`, `spesmilo/electrum`, `lnd`, `Core Lightning`, `bitcoinjs-lib`, `HWI` |
| **BIP-32 / 39 / 44 & Key Derivation** | **4** | `bitcoinjs/bip39`, `iancoleman/bip39`, `meherett/python-hdwallet`, `emmansun/gmsm` |
| **`secp256k1` / ECDSA / Schnorr** | **7** | `rust-secp256k1`, `noble-secp256k1`, `noble-curves`, `secp256k1-zkp`, `python-ecdsa`, `dcrd` |
| **Wallet Security & Hardware** | **8** | `trezor-firmware`, `Coldcard/firmware`, `LedgerHQ/app-bitcoin-new`, `sparrow`, `specter-desktop`, `BlueWallet` |
| **Quantum Computing & Shor/Grover** | **7** | `Qiskit/qiskit`, `quantumlib/Cirq`, `PennyLane`, `Qualtran`, `ProjectQ`, `microsoft/qsharp` |
| **Post-Quantum Cryptography** | **8** | `open-quantum-safe/liboqs`, `PQClean`, `cloudflare/circl`, `dilithium`, `kyber`, `sphincsplus`, `pqcrypto` |
| **AI & Neural Cryptanalysis** | **4** | `facebookresearch/SALSA`, `agohr/deep_speck`, `speck32_simon32`, `adversarial-neural-crypt` |
| **Automated Theorem Proving** | **6** | `leanprover/lean4`, `mathlib4`, `Z3Prover/z3`, `coq/coq`, `hacl-star`, `vale` |
| **Crypto Primitives & Auditing** | **4** | `openssl/openssl`, `pyca/cryptography`, `jedisct1/libsodium`, `pycryptodome` |
| **Non-GitHub Standards Portal** | **1** | [`csrc.nist.gov/projects/post-quantum-cryptography`](https://csrc.nist.gov/projects/post-quantum-cryptography) (`FIPS 203/204/205`, `IR 8545/8547`) |

---

## V. Historical Failure Post-Mortem (11 Documented Compromises)

| Incident | Date | CVE | Root Cause | Impact |
| :--- | :--- | :--- | :--- | :--- |
| **Sony PS3** | Dec 2010 | — | Constant ECDSA nonce `k` | Master signing key recovered |
| **Android Java `SecureRandom`** | Aug 2013 | `CVE-2013-7372` | Unseeded `SHA1PRNG` offset bug → nonce reuse | ~55.82 BTC stolen |
| **Blockchain.info RNG** | Dec 2014 | — | Faulty JS deploy → repeated nonces | White-hat rescued ~255–800+ BTC; ~106 BTC lost |
| **Brainwallets (`Brainflayer`)** | Aug 2015 | — | Low-entropy passphrases hashed via SHA-256 | 250 BTC demo recovery; systemic drain |
| **OpenSSL Explicit Curves** | Sep 2019 | `CVE-2019-1547` | Non-constant-time ECDSA fallback | Remote timing key recovery |
| **Minerva** | 2019 | Multi-vendor | Nonce bit-length timing → HNP/LLL lattice | Key recovered in 10k–25k sigs |
| **TPM-Fail** | Nov 2019 | `CVE-2019-11090` | Non-constant-time TPM 2.0 scalar mult | Intel fTPM: ~1,300 sigs (<2 min) |
| **Trust Wallet Extension** | Apr 2023 | `CVE-2023-31290` | `std::mt19937` masked to 8 LSB → $2^{32}$ seeds | ~$170,000 USD stolen (reimbursed) |
| **Libbitcoin "Milk Sad"** | Aug 2023 | `CVE-2023-39910` | `std::mt19937` 32-bit clock seed (`bx seed`) | >2,600 BTC wallets; >$900K USD stolen |
| **Randstorm (BitcoinJS)** | Nov 2023 | — | Silent fallback to `Math.random()` (`MWC1616`) | 2011–2015 web-wallet exposure |
| **Dark Skippy** | Aug 2024 | — | Malicious HW firmware leaks seed via 2 Schnorr nonces | Requires compromised firmware |

---

## VI. Complete Research Monograph Index (`docs/`)

| # | Document | Primary Focus |
| :-: | :--- | :--- |
| 01 | [`docs/01_executive_report.md`](docs/01_executive_report.md) | Executive verdict & direct answers to all 8 central research questions |
| 02 | [`docs/02_bitcoin_cryptographic_architecture.md`](docs/02_bitcoin_cryptographic_architecture.md) | SHA-256, RIPEMD-160, ECDSA, BIP-340 Schnorr, `secp256k1`, BIP-32/39/44, SegWit, Taproot |
| 03 | [`docs/03_ai_threat_assessment.md`](docs/03_ai_threat_assessment.md) | Neural cryptanalysis, AlphaProof/AlphaEvolve, Claude Mythos, Big Sleep, Codex Security |
| 04 | [`docs/04_quantum_threat_assessment.md`](docs/04_quantum_threat_assessment.md) | Shor/Grover 2017–2026 estimates, Willow/Helios/Nighthawk, NIST PQC, BIP-360/361 |
| 05 | [`docs/05_satoshi_wallet_security.md`](docs/05_satoshi_wallet_security.md) | Early `P2PK` coinbase architecture, Patoshi pattern, exposed supply & governance |
| 06 | [`docs/06_historical_vulnerability_analysis.md`](docs/06_historical_vulnerability_analysis.md) | Complete root-cause analysis of 11 historical compromises (2010–2024) |
| 07 | [`docs/07_primary_source_database.md`](docs/07_primary_source_database.md) | Direct source-code & specification audit of all 5 mandatory official sources |
| 08 | [`docs/08_research_questions.md`](docs/08_research_questions.md) | 35 formal open research questions across 5 cryptographic domains |
| 09 | [`docs/09_research_gap_analysis.md`](docs/09_research_gap_analysis.md) | Known unknowns, verification boundaries, and future research tracks |
| 10 | [`docs/10_bibliography.md`](docs/10_bibliography.md) | Master bibliography with direct primary URLs and publication dates |
| 11 | [`docs/11_bip39_mathematics.md`](docs/11_bip39_mathematics.md) | Complete BIP-39 formulas (`CS=ENT/32`, `MS=(ENT+CS)/11`), NFKD, PBKDF2-HMAC-SHA512 |
| 12 | [`docs/12_mnemonic_12_vs_24_comparison.md`](docs/12_mnemonic_12_vs_24_comparison.md) | 12-word vs. 24-word classical, multi-target, and post-quantum comparison |
| 13 | [`docs/13_search_space_mathematics.md`](docs/13_search_space_mathematics.md) | $2^{128}$ vs. $2^{256}$ vs. valid-checksum counts, guessing rates & Landauer bounds |
| 14 | [`docs/14_elliptic_curve_mathematics.md`](docs/14_elliptic_curve_mathematics.md) | Finite fields, short Weierstrass group law, point addition/doubling, toy curves |
| 15 | [`docs/15_hash_function_security.md`](docs/15_hash_function_security.md) | SHA-256, `HASH256`, `RIPEMD-160`, HMAC, PBKDF2, hash vs. private-key recovery |
| 16 | [`docs/16_quantum_mathematics.md`](docs/16_quantum_mathematics.md) | Shor's QFT/HSP, Grover rotation angle & optimal $k^*$, surface-code QEC |
| 17 | [`docs/17_ai_cryptanalysis_deep_dive.md`](docs/17_ai_cryptanalysis_deep_dive.md) | Six-discipline AI cryptanalysis, formal proving, RNG & implementation auditing |
| 18 | [`docs/18_mathematical_references.md`](docs/18_mathematical_references.md) | Mathematical, academic, and standards reference index |
| 19 | [`docs/19_global_github_landscape.md`](docs/19_global_github_landscape.md) | Full live-verified catalog of 61 cryptographic GitHub repositories |
| 20 | [`docs/20_repository_comparison_and_architecture.md`](docs/20_repository_comparison_and_architecture.md) | Source-code comparison matrix, missing capabilities & Python architecture spec |

---

## VII. Reproducible Python Laboratories (Zero Dependencies)

Every script runs on standard **Python 3.10+** with **zero third-party runtime dependencies** and strictly **synthetic educational test data**:

```bash
python3 experiments/secp256k1_math.py          # Curve constants, GLV & synthetic nonce-reuse recovery
python3 experiments/bip39_entropy_audit.py     # Official BIP-39 vector & Landauer bounds
python3 experiments/bip39_math_validator.py    # CS/MS formulas, 11-bit packing & NFKD invariance
python3 experiments/search_space_calculator.py # Exhaustion times & checksum-space ratio
python3 experiments/toy_elliptic_curve.py      # Small prime-field curves (p=17, 97) & toy ECDLP
python3 experiments/hash_security_lab.py       # SHA-256 avalanche, HASH256, HMAC, PBKDF2 & birthday bound
python3 experiments/quantum_math_lab.py        # Grover probability curve & Shor analog (N=15)
python3 experiments/quantum_migration_model.py # 2026 quantum gaps & NIST PQC 4M-WU migration days
python3 experiments/repo_intelligence_audit.py # Live audit of 61 verified GitHub repositories
python3 -m unittest discover -s tests -v       # Full automated verification suite
```

---

## VIII. Ethical & Security Policy

This repository is strictly a **defensive, analytical, and educational cryptographic research project**. It contains **no** wallet scanners, live private-key search tools, or targeting logic for real Bitcoin addresses or early coinbase outputs.

---

## Epistemic Classification Legend

- **`[PROVEN]`** — Mathematically established theorem, deployed consensus specification, or verified real-world CVE.
- **`[DEMONSTRATED]`** — Empirically executed on reduced-round ciphers, weakened parameters, or PoC targets.
- **`[THEORETICAL]`** — Valid mathematical or quantum attack model whose resources remain infeasible today.
- **`[SPECULATIVE]`** — Unverified extrapolation lacking a concrete reduction or experimental path.

---

<div align="center">

**MIT License — Copyright (c) 2026 [Rashid](https://github.com/metopq) (`@metopq`)**  
*If this research helped you understand Bitcoin's long-term security, consider starring the repository.*

</div>
