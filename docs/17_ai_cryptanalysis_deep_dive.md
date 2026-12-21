# 17 — AI-Assisted Cryptanalysis & Formal Verification Deep Dive

A focused scientific assessment of whether AI accelerates six distinct cryptographic disciplines, separating **proven engineering breakthroughs** from **unproven primitive attacks**.

---

## 1. Capability Matrix Across Six Disciplines

| Discipline | Epistemic Status | Verified Scientific Experiments (2019–2026) | Impact on Bitcoin |
| :--- | :---: | :--- | :--- |
| **1. Mathematical Discovery** | `[PROVEN]` *(bounded domains)* | DeepMind **FunSearch** (*Nature* Dec 2023: cap set $n=8$ from 496→512); **AlphaEvolve** (May 2025: 48-mult $4\times 4$ complex matrix multiply, beating Strassen 1969). | Can optimize **constant factors** in circuits/lattices; zero sub-exponential ECDLP discovery. |
| **2. Automated Theorem Proving** | `[PROVEN]` | DeepMind **AlphaProof** (IMO 2024: 28/42 silver medal in Lean 4; *Nature* Nov 2025). | **Net Defensive Win:** Enables machine-checked formal verification of `libsecp256k1` and PQC code. |
| **3. Cryptographic Code Analysis** | `[PROVEN]` *(Active)* | Google **Big Sleep** (`CVE-2025-6965`, SQLite CVSS 7.2); **DARPA AIxCC** (Aug 2025: 18 real OSS bugs); OpenAI **Aardvark / Codex Security** (92% recall); Anthropic **Claude Mythos Preview** (5,087 OSS disclosures by Nov 2026). | **Highest Active Threat & Defense:** Exposes memory-safety and logic bugs in wallets, PSBT parsers, and C/C++ deps. |
| **4. Primitive Weakness Identification** | `[DEMONSTRATED]` *(weak/reduced)* | Gohr (2019, 11-rd Speck32/64); Meta **SALSA/VERDE** (sparse-secret LWE); **Claude Mythos Preview** (Jul 2026: `HAWK-256` automorphism $2^{64} \to 2^{38}$; 7-rd AES-128 "Möbius Bridge"). | **Zero breaks** of full-round `SHA-256`, full AES-128, `ML-DSA`, or `secp256k1`. |
| **5. RNG / Entropy Analysis** | `[DEMONSTRATED]` | Statistical ML tests and agentic static auditing detect non-CSPRNG calls (`std::mt19937`, `Math.random()`), truncation masks (`& 0xFF`), and nonce bias. | Strong defensive tool against `Milk Sad` (`CVE-2023-39910`) and `Randstorm`-class bugs. |
| **6. Implementation Auditing & SCA** | `[DEMONSTRATED]` | **EM-X-DL** (Danial et al., [arXiv:2011.06139](https://arxiv.org/abs/2011.06139)): cross-device deep learning EM side-channel recovery in **< 20 traces**. | Raises physical-access risk for non-constant-time hardware wallets lacking scalar blinding. |

---

## 2. Why AI Excels at Implementation Bugs but Stalls on Full-Round Math

- **Code & Proofs Are Structured Symbolic Languages:** Buffer overflows, integer truncation, unseeded PRNGs, and Lean 4 proof tactics exhibit strong compositional structure and automated binary verification signals (crashes, sanitizers, proof checkers).
- **Modern Cryptographic Primitives Are Engineered Against Local Correlation:** Full 64-round `SHA-256` and prime-order `secp256k1` explicitly destroy smooth gradient signals and local statistical biases—rendering standard neural optimization indistinguishable from random guessing.
