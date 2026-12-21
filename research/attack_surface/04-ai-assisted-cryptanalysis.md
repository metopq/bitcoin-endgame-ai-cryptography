# AI-Assisted Cryptanalysis — Real Capabilities vs. Mathematical Limits

**Repository:** `metopq/bitcoin-endgame-ai-cryptography`  
**Maintainer:** Rashid (`@metopq`)

A central goal of this project is separating **what AI genuinely accelerates in security engineering** from **what AI cannot do against sound cryptography**.

---

## 1. The Core Boundary: Vulnerability Discovery vs. Key Recovery

- **What AI *Cannot* Do:** Train a neural network, transformer, or RL agent to invert `SHA-256`, solve 256-bit `secp256k1` ECDLP, or predict a CSPRNG-generated 12-/24-word BIP39 seed phrase. Properly implemented cryptographic primitives enforce near-ideal avalanche diffusion (`~50%` bit-flip per single input bit change, verified in `tests/test_crypto_suite.py`), leaving **zero gradient or statistical signal** for machine learning to exploit.
- **What AI *Can* Do:** Accelerate auditing of human-written wallet code, detect subtle PRNG or side-channel flaws, optimize password/brainwallet guessing against human-chosen secrets, and assist researchers in designing or optimizing classical/quantum algorithms.

---

## 2. Nine AI Contribution Areas Evaluated

| AI Capability | Mechanism | Realistic Impact on Bitcoin Security | Current Feasibility |
| --- | --- | --- | --- |
| **1. Cryptographic Implementation Auditing** | LLMs + static-analysis agents scan C/C++/Rust/JS wallet codebases for missing range checks, non-constant-time branches, or unsafe API usage. | **High (Defensive & Offensive).** Finds real bugs faster, improving audits of open-source wallets. | **Practical under certain conditions** |
| **2. Automated Vulnerability Discovery & Fuzzing** | AI-guided fuzzers synthesize edge-case scripts, PSBT payloads, and malformed transactions to trigger crashes or memory leaks. | **High.** Already used in modern software security testing; targets implementation bugs, not `secp256k1` math. | **Practical under certain conditions** |
| **3. Weak Randomness Detection** | ML classifiers and statistical ensembles flag non-uniform bit distributions or PRNG state bias in newly generated keys/nonces. | **Medium–High.** Effective at catching broken PRNGs (e.g., 32-bit LCG/`MT19937`) before deployment or in compromised software. | **Practical under certain conditions** |
| **4. Statistical Analysis of Nonces & Signatures** | Automated scanning of public blockchain signatures for subtle nonce bias, repeated `r` values, or structured weak keys. | **High against broken wallets.** Only works when wallets already leak bias; zero effect on RFC 6979 / BIP340 wallets. | **Historically demonstrated** (classical scanners; AI extends pattern triage) |
| **5. Side-Channel Analysis (Deep Learning SCA)** | Convolutional/MLP neural networks trained on power/EM traces classify secret bits with fewer traces than classical template attacks and tolerate trace misalignment. | **High against physical devices without countermeasures.** Requires physical capture of the hardware signer and trace acquisition. | **Historically demonstrated** (in academic hardware SCA labs) |
| **6. Pattern Recognition on Weakened Ciphers / Human Passphrases** | Language models generate ranked human brainwallet and BIP39 passphrase candidates; neural distinguishers attack reduced-round toy ciphers (e.g., Speck/Simon). | **Practical on human passphrases & toy ciphers; zero effect on CSPRNG keys.** Verified in `endgame_lab/ai_cryptanalysis_lab.py`. | **Practical under certain conditions** |
| **7. Automated Code Analysis & Formal Verification Assistance** | AI assists in writing formal proof scripts (Coq/Lean/SMT) or checking constant-time invariants across cryptographic libraries. | **Net positive for defenders.** Lowers cost of formally verifying critical wallet and consensus code. | **Practical under certain conditions** |
| **8. Cryptographic Research & Conjecture Exploration** | Automated search for differential trails, S-box properties, or lattice reduction heuristics. | **Exploratory.** Helpful as a research assistant; has not broken any deployed Bitcoin primitive. | **Theoretically possible** |
| **9. Optimization of Existing Attacks** | ML-assisted quantum error-correction decoding (e.g., neural surface-code decoders) and lattice-reduction parameter tuning. | **Incremental.** May reduce future quantum error-correction overhead modestly, but does not change exponential classical hardness. | **Theoretically possible** |

---

## 3. Experimental Grounding

Our deterministic laboratory (`endgame_lab/ai_cryptanalysis_lab.py` and `experiments/attack-surface-lab/run.py`) confirms both sides of this boundary using synthetic data:
- On deliberately weakened toy generators (low-bit LCG / biased modular outputs), statistical and ML pattern detectors recover structure with high accuracy.
- On full `SHA-256` digests and OS-CSPRNG keys, bit-prediction accuracy remains indistinguishable from random guessing (`~50%`).
