# 09 — Research Gap Analysis & Multi-Stage Roadmap

**Purpose:** Rigorously distinguish what is **verified** in December 2026 from what remains **unverified, missing from public literature, or blocked by engineering bottlenecks**—and map each gap to future research modules.

---

## 1. Scientific & Cryptographic Gaps in 2026 Literature

| Gap ID | Domain | Description of the Gap | Why It Matters for Bitcoin |
| :--- | :--- | :--- | :--- |
| **GAP-01** | **AI + Quantum Circuit Synthesis** | No peer-reviewed study has yet benchmarked `AlphaEvolve`-class evolutionary agents on minimizing Toffoli count/depth for `secp256k1` elliptic-curve point addition circuits. | AI may accelerate quantum attacks indirectly via circuit compilation rather than classical cryptanalysis. |
| **GAP-02** | **Magic State Cultivation Scaling** | Google Willow (Oct 2026) achieved $10^{-4}$ T-state error, leaving a **1,000×–2,000× fidelity gap** to Gidney's $10^{-7}$ assumption. No hardware experiment has demonstrated cultivation at distance $\ge 15$ or with qLDPC codes. | Determines whether CRQC arrival is a 2030s or 2040s+ event. |
| **GAP-03** | **Finalized FIPS 206 (`FN-DSA`) Spec** | `FN-DSA` (FALCON) remains unfinalized as of Dec 2026 while migrating from `binary64` floating-point to 64.64 fixed-point arithmetic. | `FN-DSA-512` (666 B sig) is 3.6× smaller than `ML-DSA-44`, making its finalization critical for Bitcoin blockspace planning. |
| **GAP-04** | **Deterministic PQC Hardware Signing** | Few empirical side-channel benchmarks exist for `ML-DSA` and `FN-DSA` running on constrained Bitcoin hardware-wallet microcontrollers (e.g., STM32 / secure elements) against ML-assisted SCA. | Prevents trading quantum resistance for physical-access side-channel vulnerability. |
| **GAP-05** | **AI Auditing on Wallet Ecosystem** | While frontier AI agents audited SQLite, OpenSSL, and Firefox in 2025–2026, no public standardized benchmark evaluates AI vulnerability discovery across Bitcoin wallet firmware, PSBT parsers, and Lightning nodes. | Wallet implementation bugs remain Bitcoin's #1 real-world loss vector. |
| **GAP-06** | **Live UTXO Exposure Attribution** | Public exposed-supply figures (1.72M BTC P2PK, 6.26M BTC Jan 2025, >34% Mar 2026) use incompatible snapshot dates and do not separate active exchange reuse from permanently lost keys. | Essential for calibrating BIP-361 vs. Hourglass V2 migration timelines. |

---

## 2. initial Primary-Source Verification Boundaries (Transparent Disclosure)

To maintain strict scientific integrity, the following specific items could not be retrieved in full during initial's automated audit and are queued for local verification in follow-on analysis:
1. **`bitcoin/bitcoin/src/script/interpreter.cpp`:** Truncated at 49,152 bytes during remote raw fetch; full opcode-execution and 520-byte stack-limit audit will be executed against a local shallow clone in follow-on analysis.
2. **Exact primary Randstorm BTC-at-risk total:** Confirmed affected wallet families (2011–2015 BitcoinJS `Math.random()` fallback) via Kaspersky (Nov 2023), while exact aggregate USD/BTC exposure from Unciphered's private report remains unverified from a primary PDF.
3. **Full per-vendor CVE enumeration for Minerva (2019):** Core attack mechanics (bit-length timing → HNP/LLL lattice recovery in 10k–25k sigs) verified directly from `minerva.crocs.fi.muni.cz`; vendor-by-vendor CVE catalog omitted to avoid unverified assertions.

---

## 3. Roadmap for future research modules

- **follow-on analysis — Neural vs. Classical Cryptanalysis Benchmark:** Reproducible Python harness testing neural distinguishers against reduced-round toy ARX/Feistel ciphers vs. full-round `SHA-256` avalanche baselines.
- **Track A — Post-Quantum Bitcoin Throughput & Witness Simulator:** Exact block-weight, fee-market, and UTXO migration-day simulator comparing `ECDSA`, `BIP-340`, `FN-DSA`, `ML-DSA`, `SLH-DSA`, and `SHRINCS`.
- **Track B — Wallet Implementation & Entropy Audit Toolkit:** Static/dynamic test suite for CSPRNG entropy quality, RFC 6979 / BIP-340 nonce determinism, and `Dark Skippy`-style covert channel detection.
- **Track C — Governance & Migration Stress-Testing Framework:** Quantitative game-theoretic modeling of BIP-360, BIP-361, and Hourglass V2 under varying CRQC arrival curves.
