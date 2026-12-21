# 20 — Source-Code Analysis, Competitive Matrix & Unified Architecture Specification

This report synthesizes our live audit of **61 verified GitHub repositories** (`research/github-landscape.md`, `data/research-references/verified_repositories.json`) and specifies the Python technical architecture for **`bitcoin-endgame-ai-cryptography`**.

---

## 1. Source-Code Implementation Analysis (Key Repositories)

| Repository | Core Files / Modules | Core Algorithms & Security Choices | Implementation Trade-Offs & Limitations |
| :--- | :--- | :--- | :--- |
| **[`bitcoin/bitcoin`](https://github.com/bitcoin/bitcoin)** | `src/crypto/sha256.cpp`, `src/crypto/ripemd160.cpp`, `src/pubkey.cpp` | Hardware-dispatched `CSHA256` (`SSE4`/`AVX2`/`SHANI`), dual-line `CRIPEMD160`, `CPubKey::CheckLowS`, `XOnlyPubKey` Taproot tweaking. | Consensus-critical C++ optimized for full-node validation—not structured as an interactive cryptographic research or simulation harness. |
| **[`bitcoin-core/secp256k1`](https://github.com/bitcoin-core/secp256k1)** | `src/group_impl.h`, `src/scalar_4x64_impl.h`, `src/ecmult_gen_impl.h`, `src/modules/schnorrsig/main_impl.h` | Zero heap allocation, zero floats, `safegcd` modular inversion, GLV endomorphism, RFC 6979 default nonces, branch-free signed-comb tables, scalar blinding. | Gold standard for production constant-time signing, but exposes low-level C APIs with no educational toy-curve or quantum-gap visualization layers. |
| **[`trezor/python-mnemonic`](https://github.com/trezor/python-mnemonic)** | `src/mnemonic/mnemonic.py` | `secrets.token_bytes(strength // 8)`, `PBKDF2_ROUNDS = 2048`, `radix = 2048`, NFKD normalization, `hmac("Bitcoin seed", seed, sha512)`. | Clean reference BIP-39 module; minor docstring mismatch says "bytes" where code expects "bits". Lacks entropy-loss / Landauer comparison tools. |
| **[`rust-bitcoin/rust-secp256k1`](https://github.com/rust-bitcoin/rust-secp256k1)** | Safe Rust FFI bindings over `libsecp256k1` | Memory-safe wrapper preserving constant-time C guarantees for `no_std` and production wallets. | Inherits classical `secp256k1` scope only; no post-quantum signature integration. |
| **[`paulmillr/noble-secp256k1`](https://github.com/paulmillr/noble-secp256k1)** | Zero-dependency audited TypeScript | Pure JS/TS `BigInt` curve math, RFC 6979, BIP-340 Schnorr, strict input validation. | Subject to JS engine timing variations compared to native C `libsecp256k1`. |
| **[`open-quantum-safe/liboqs`](https://github.com/open-quantum-safe/liboqs)** | C library + `liboqs-python` bindings | Reference implementations of `ML-KEM`, `ML-DSA`, `SLH-DSA`, `FN-DSA`, and `HQC`. | General-purpose PQC library; explicitly notes not all algorithms are side-channel hardened for production embedded signing; no Bitcoin witness-weight simulator. |
| **[`quantumlib/Qualtran`](https://github.com/quantumlib/Qualtran)** | Python fault-tolerant quantum algorithm abstractions | Resource estimation (T/Toffoli counts, logical qubits, surface-code footprints). | General quantum algorithms; does not ship turnkey Bitcoin UTXO exposure or BIP-360/361 migration models. |
| **[`facebookresearch/SALSA`](https://github.com/facebookresearch/SALSA)** | PyTorch transformer training pipelines | Trains sequence models on LWE noisy inner products ($b = a\cdot s + e \bmod q$). | Demonstrates sparse/small-secret LWE attacks only; requires GPU compute and does not test `secp256k1` or `SHA-256` avalanche baselines. |
| **[`agohr/deep_speck`](https://github.com/agohr/deep_speck)** | Python/Keras residual networks for Speck32/64 | Neural differential distinguishers exploiting ciphertext-pair statistics on reduced-round ARX ciphers. | Demonstrates reduced-round lightweight ciphers only; isolated research code without Bitcoin context. |
| **[`leanprover/lean4`](https://github.com/leanprover/lean4)** | Lean 4 theorem prover + `mathlib4` | Dependent type theory enabling machine-checked mathematical proofs (used by AlphaProof). | Steep formalization curve; limited direct coverage of Bitcoin Core's full C++ cryptographic stack. |

---

## 2. Competitive Ecosystem Matrix

| Capability | Bitcoin Core / `libsecp256k1` | Wallet Suites (Electrum / Sparrow / Trezor) | PQC Suites (`liboqs` / `PQClean`) | Quantum Suites (`Qiskit` / `Qualtran`) | AI Cryptanalysis (`SALSA` / `deep_speck`) | **`bitcoin-endgame-ai-cryptography`** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Production Classical Signing | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ *(Research only)* |
| BIP-39 Math & Landauer Audit | ❌ | Partial | ❌ | ❌ | ❌ | ✅ |
| Toy Finite-Field ECC Lab | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ |
| Neural vs. Avalanche Benchmarks | ❌ | ❌ | ❌ | ❌ | Partial | ✅ *(Unified target)* |
| Shor/Grover Resource Gap Models | ❌ | ❌ | ❌ | ✅ | ❌ | ✅ |
| NIST PQC Witness & UTXO Sim | ❌ | ❌ | Size only | ❌ | ❌ | ✅ |
| Documented Historical CVE DB | ❌ | Partial | ❌ | ❌ | ❌ | ✅ |
| Zero-Dependency Python 3.10+ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ |

---

## 3. Original Research Opportunities (Missing Across Existing Repos)

1. **Unified Bitcoin + AI + Quantum Threat Synthesis:** Existing repositories specialize narrowly (either Bitcoin implementation, PQC primitives, quantum circuits, or isolated neural distinguishers). Almost no open-source Python repo ties live-verified primary specs, historical CVEs, Grover/Shor hardware gaps, and BIP-360/361 migration latency together in one reproducible suite.
2. **Epistemic-Tagged Vulnerability Knowledge Base:** Separating `[PROVEN]`, `[DEMONSTRATED]`, `[THEORETICAL]`, and `[SPECULATIVE]` prevents hype in both AI and quantum discourse.
3. **Interactive BIP-39 & Toy-Curve Pedagogical Labs:** Zero-dependency Python scripts with automated tests allow students and auditors to verify every equation without installing heavyweight frameworks.
4. **Defensive Entropy & Nonce-Bias Verification:** Lightweight static/dynamic checks catching non-CSPRNG calls (`mt19937`, `Math.random()`), truncation masks, and reused ECDSA nonces on synthetic inputs.

*(Note: This analysis does not claim uniqueness over every private academic codebase; it reflects findings across the 61 public repositories verified on December 21, 2026.)*

---

## 4. Recommended Python Technology Stack

| Layer | Recommended Core (Zero-Dep Default) | Optional Heavyweight Extension |
| :--- | :--- | :--- |
| **Core Cryptography Math** | Python 3.10+ stdlib (`hashlib`, `hmac`, `secrets`, `unicodedata`, `math`) | `coincurve` / `cryptography` (cross-check only) |
| **Data & Verification** | `dataclasses`, `json`, `unittest` | `pytest`, `hypothesis` (property-based fuzzing) |
| **Visualization** | Pre-computed static charts (`figures/*.png` via `matplotlib`) | `numpy`, `scipy`, `plotly` |
| **Post-Quantum Prototyping** | Analytical byte-size & weight-unit models | `liboqs-python` (optional isolated sandbox) |
| **Quantum Simulation** | Analytical Grover/Shor equations & toy modular arithmetic | `qiskit`, `qualtran`, `cirq` |
| **AI / Neural Benchmarks** | Classical statistical baseline testers | `torch` (optional GPU extra for toy reduced-round ARX) |
| **CI & Quality** | GitHub Actions (`ubuntu-latest`, Python 3.10–3.12) | `ruff`, `mypy` |

---

## 5. Proposed Architecture for `bitcoin-endgame-ai-cryptography`

```text
bitcoin-endgame-ai-cryptography/
├── README.md                              # Flagship research monograph & navigation hub
├── LICENSE                                # MIT (Rashid)
├── pyproject.toml                         # Package metadata (zero required runtime deps)
├── .github/workflows/ci.yml               # Multi-version Python 3.10–3.12 CI
├── data/
│   └── verified_repositories.json         # 61 live-verified GitHub repositories
├── figures/
│   ├── search_space_log_timescale.png     # Log-log brute-force exhaustion bounds
│   ├── toy_ecc_point_addition.png         # E(F_97): y^2 = x^3 + 7 (mod 97)
│   ├── grover_amplitude_amplification.png # Grover P(k) = sin^2((2k+1)theta)
│   └── pqc_signature_size_log.png         # Classical vs NIST PQC signature sizes
├── docs/                                  # 20 primary-source research reports (01–20)
├── experiments/                           # Zero-dependency reproducible Python labs
│   ├── secp256k1_math.py                  # Curve constants, GLV & synthetic nonce-reuse PoC
│   ├── bip39_entropy_audit.py             # Official BIP-39 vector & Landauer bounds
│   ├── bip39_math_validator.py            # CS/MS formulas, 11-bit packing & NFKD
│   ├── search_space_calculator.py         # Exhaustion-time tables & checksum ratios
│   ├── toy_elliptic_curve.py              # Small prime-field curves (p=17, 97) & toy ECDLP
│   ├── hash_security_lab.py               # SHA-256 avalanche, HASH256, HMAC, PBKDF2
│   ├── quantum_math_lab.py                # Grover & Shor modular period-finding analog
│   ├── quantum_migration_model.py         # 2026 quantum hardware gaps & 4M-WU migration days
│   └── repo_intelligence_audit.py         # Live dataset audit over 61 verified repos
└── tests/
    └── test_crypto_suite.py               # Full automated unit-test suite
```

### Next Engineering Specification (Defensive Verification Package)
1. **Refactor core math into an importable `endgame_crypto` CLI/library** with typed JSON/Markdown report outputs.
2. **Add a synthetic defensive PRNG & nonce-bias scanner** (strictly auditing developer-supplied code snippets and synthetic signature logs for `mt19937`, `Math.random()`, repeated `r` values, and leading-zero-bit skew).
3. **Add a BIP-360/361 + Hourglass V2 multi-year fee-market simulator** modeling 25%/50%/75% blockspace migration under `FN-DSA-512`, `ML-DSA-44/65`, and `SLH-DSA-128s`.
4. **Maintain strict defensive ethics:** zero live wallet scanners, zero real-address targeting, zero fabricated benchmarks.
