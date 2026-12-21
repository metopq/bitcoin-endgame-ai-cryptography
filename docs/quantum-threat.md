# 04 — Quantum Threat Assessment, NIST PQC & Bitcoin Migration

**Date:** December 2026  
**Epistemic Tags:** `[PROVEN]` | `[DEMONSTRATED]` | `[THEORETICAL]` | `[SPECULATIVE]`

---

## 1. Quantum Algorithms Against Bitcoin Primitives

### 1.1 Shor's Algorithm on `secp256k1` ECDLP (`[THEORETICAL]`)
Shor's quantum period-finding algorithm solves the Elliptic Curve Discrete Logarithm Problem over a 256-bit prime field in polynomial time $O((\log n)^3)$. Crucially, **256-bit ECC requires fewer qubits and fewer Toffoli gates than RSA-2048/3072** because elliptic-curve group arithmetic operates on 256-bit registers rather than 2,048–3,072-bit integers.

#### Evolution of Fault-Tolerant Resource Estimates (2017–2026)

| Study | Date | Target | Logical Qubits | Toffoli Gates / Runtime | Physical Qubits (Assumptions) | Source |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| **Roetteler et al.** (ASIACRYPT) | 2017 | 256-bit ECC | **2,330** ($9n + 2\lceil\log_2 n\rceil + 10$) | $1.26 \times 10^{11}$ Toffoli | N/A (logical only; 2.6× fewer qubits & 148× fewer Toffolis than RSA-3072) | [arXiv:1706.06752](https://arxiv.org/html/1706.06752v3) |
| **Häner et al.** (PQCrypto) | 2020 | 256-bit ECC | **~2,124** | Optimized depth/width (windowed arithmetic + semiclassical QFT) | N/A | [arXiv:2001.09580](https://arxiv.org/html/2001.09580v1) |
| **Gidney & Ekerå** (*Quantum* 5, 433) | Apr 2021 | RSA-2048 | ~6,189 | **8 hours** | **20 million** noisy qubits ($10^{-3}$ gate error, 1 µs cycle) | [Quantum Journal](https://quantum-journal.org/papers/q-2021-04-15-433/) |
| **Webber et al.** (*AVS Quantum Sci.*) | 2022 | Bitcoin `secp256k1` | ~2,330 | **1 day / 1 hr / 10 min** | **13M** (1 day), **317M** (1 hr), **1.9B** (10-min mempool attack) at $10^{-3}$ error | [AIP AVS Quantum Sci.](https://pubs.aip.org/avs/aqs/article-abstract/4/1/013801/2835275) |
| **Craig Gidney** (`arXiv:2505.15917`) | May 2025 | RSA-2048 | ~1,400–2,000 | **< 1 week** | **< 1 million** (~898k) noisy qubits (approximate residue arithmetic + magic state cultivation assuming $10^{-7}$ cultivated T-state error) | [arXiv:2505.15917](https://arxiv.org/abs/2505.15917) |
| **Babbush, Zalcman, Gidney et al.** (Google Quantum AI, `ePrint 2026/625` / *PRX Quantum* 7(3)) | Mar 2026 | Bitcoin `secp256k1` | **≤ 1,200–1,450** | **≤ 70M–90M Toffoli** (**minutes**) | **< 500,000 physical qubits** at $10^{-3}$ gate error | [PQByte Analysis](https://www.pqbyte.com/insights/post-quantum-risk-digital-assets/) |

### 1.2 Grover's Algorithm on `SHA-256` & `RIPEMD-160` (`[THEORETICAL]`)
Grover's unstructured search yields at most a **quadratic** speedup: $O(2^b) \to \Theta(2^{b/2})$ **sequential** oracle queries.
- **Overhead Reality (`[PROVEN]`):** Amy et al. (SAC 2016, [arXiv:1603.09383](https://arxiv.org/html/1603.09383)) proved that reversible `SHA-256` circuits plus surface-code QEC make a $2^{128}$ preimage attack up to **275 billion times** more expensive than naive query counts.
- **Mining Bounds (`[PROVEN]`):** Aggarwal et al. (*Ledger* Vol. 3, 2018, [arXiv:1710.10377](https://arxiv.org/abs/1710.10377)) showed Grover PoW mining requires **2,402 logical qubits** independent of difficulty $D$, executing $\#O = (\pi / 2^{14})\sqrt{10 D}$ sequential iterations; parallelizing across $d$ quantum processors yields only a $\sqrt{d}$ speedup. Thus `SHA-256` PoW remains resilient against quantum mining for the foreseeable future.

---

## 2. Demonstrated Quantum Hardware Reality (Late 2026)

| System | Organization | Date | Physical Qubits | Demonstrated Logical Qubits / Key Milestone | Gap to `secp256k1` CRQC | Source |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| **Willow + Magic State Cultivation** | Google Quantum AI | Oct 15, 2026 (*Science*) | **105** | Distance-7 below-threshold surface code ($2.14 \pm 0.02$ error suppression); **40×** error reduction; **99.99%** T-state fidelity ($10^{-4}$ error) | **~4,760×** physical qubit gap; **1,000×–2,000×** noisier than Gidney's $10^{-7}$ cultivated T-state assumption | [Google Blog](https://blog.google/innovation-and-ai/models-and-research/quantum-computing/magic-state-cultivation-quantum-computing/) |
| **Helios** | Quantinuum | Nov 2025 / Nov 2026 | **98** (`99.921%` 2Q) | **48 logical qubits** at `99.9995%` logical fidelity | **25×–49× short** of logical qubits required for `secp256k1` (≤1,200–2,330) | [Quantinuum](https://www.quantinuum.com/blog/introducing-helios-the-most-accurate-quantum-computer-in-the-world) |
| **Nighthawk r3** | IBM Quantum | Nov 11, 2026 | **520** | 10,000 two-qubit ops; roadmap >1,000 physical qubits in 2027 | No fault-tolerant logical-qubit Shor execution yet | [IBM Newsroom](https://newsroom.ibm.com/2026-11-11-ibm-quantum-nighthawk-demonstrates-new-levels-of-speed-and-quality,-with-plans-to-scale-beyond-1,000-qubits-in-2027) |
| **Neutral-Atom Array** | Caltech Endres Lab | Sep/Nov 2025 (*Nature* 647) | **6,100** | Record 6,100 cesium atoms in optical tweezers (coherence & scaling milestone, not fault-tolerant gate array) | Requires full QEC + fast mid-circuit readout & magic states | [Caltech News](https://www.caltech.edu/about/news/caltech-team-sets-record-with-6100-qubit-array) |
| **Majorana 2** | Microsoft | May–Jun 2026 | Undisclosed | Topological QPU claiming 1,000× reliability gain; no published logical qubit count | Unverified logical scale | [Microsoft Quantum](https://quantum.microsoft.com/en-us/vision/path-to-majorana-2) |

---

## 3. NIST Post-Quantum Cryptography Standards (`csrc.nist.gov`)

- **Finalized August 13, 2024 (`[PROVEN]`):**
  - **FIPS 203 (`ML-KEM`):** Module-Lattice Key Encapsulation ([PDF](https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.203.pdf)) — used for transport/encryption, not Bitcoin transaction signatures.
  - **FIPS 204 (`ML-DSA` / Dilithium):** Module-Lattice Digital Signature Algorithm ([PDF](https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.204.pdf)).
  - **FIPS 205 (`SLH-DSA` / SPHINCS+):** Stateless Hash-Based Digital Signature Algorithm ([PDF](https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.205.pdf)) — relies strictly on hash security (no lattice assumptions).
- **March 11, 2025:** **HQC** selected as 4th-round backup KEM via NIST IR 8545 ([NIST News](https://csrc.nist.gov/news/2025/hqc-announced-as-a-4th-round-selection)).
- **December 2026 Status of FIPS 206 (`FN-DSA` / FALCON):** Still in draft development; September 2026 proposal replaces `binary64` floating-point arithmetic with 64.64 fixed-point arithmetic to eliminate cross-platform floating-point determinism bugs ([Brandefense FIPS 206](https://brandefense.io/pqc/standards/fips-206-fn-dsa/)).
- **NIST IR 8547 (October 2026):** Officially deprecates RSA, ECDSA, and EdDSA after **2030** and disallows them after **2035** ([NIST IR 8547 overview](https://quantumsecuritydefence.com/insights/fips-204-ml-dsa/)).

### Signature & Public Key Size Bloat vs. Bitcoin

| Scheme | Security Family | Public Key (Bytes) | Signature (Bytes) | Sig Bloat vs. BIP-340 Schnorr (64 B) |
| :--- | :--- | :---: | :---: | :---: |
| **Bitcoin ECDSA** (`secp256k1`) | Elliptic Curve (Classical) | 33 | 71–73 | 1.13× |
| **Bitcoin BIP-340 Schnorr** | Elliptic Curve (Classical) | 32 | **64** | **1.0× (Baseline)** |
| **FN-DSA-512** *(FIPS 206 draft)* | NTRU Lattice | 897 | 666 | **10.4×** |
| **FN-DSA-1024** *(FIPS 206 draft)* | NTRU Lattice | 1,793 | 1,280 | **20.0×** |
| **ML-DSA-44** *(FIPS 204)* | Module Lattice | 1,312 | 2,420 | **37.8×** |
| **ML-DSA-65** *(FIPS 204)* | Module Lattice | 1,952 | 3,309 | **51.7×** |
| **ML-DSA-87** *(FIPS 204)* | Module Lattice | 2,592 | 4,627 | **72.3×** |
| **SLH-DSA-128s** *(FIPS 205)* | Stateless Hash-Based | 32 | 7,856 | **122.8×** |
| **SLH-DSA-128f** *(FIPS 205)* | Stateless Hash-Based | 32 | 17,088 | **267.0×** |
| **SLH-DSA-256f** *(FIPS 205)* | Stateless Hash-Based | 64 | 49,856 | **779.0×** |

---

## 4. Bitcoin Post-Quantum Migration Challenges & Active Proposals

1. **Blockspace & UTXO Migration Latency (`[PROVEN]`):**
   - Migrating ~164 million UTXOs to PQ outputs requires **76 days** at 100% full blocks, **152 days** at 50% capacity, and **305 days** at 25% capacity (Pont et al., Oct 2024, [arXiv:2410.16965](https://arxiv.org/abs/2410.16965)); Chaincode Labs (May 2025) estimates **76–142 days** (up to **568 days** under normal fee competition, [Chaincode PDF](https://chaincode.com/bitcoin-post-quantum.pdf)).
   - Bitcoin Script currently enforces a **520-byte stack element limit** ([Bitcoin Optech](https://bitcoinops.org/en/topics/quantum-resistance/)), which blocks every NIST PQC signature unless lifted or handled by a new witness version.
2. **BIP-360 — Pay-to-Merkle-Root (`P2MR`, `[DEMONSTRATED]` Draft v0.13.0):**
   - Merged into `bitcoin/bips` on **Feb 11, 2026** (updated Dec 4, 2026; authors Hunter Beast, Ethan Heilman, Isabel Foxen Duke; [`bip-0360.mediawiki`](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki)).
   - Introduces SegWit v2 (`bc1z…` Bech32m) committing directly to a 32-byte Taproot Merkle root **without** a key-path spend—eliminating long-exposure quantum attacks while deferring PQ signature opcodes to subsequent soft forks (e.g., PR `#2398` for `ML-DSA-65`, PR `#2407` for hash-based `SHRINCS`).
3. **BIP-361 — Post Quantum Migration & Legacy Signature Sunset (Apr 15, 2026):**
   - Authored by Jameson Lopp and five co-authors ([`bip-0361.mediawiki`](https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki); [bip361.org](https://bip361.org/)).
   - **Phase A (~3 years post-BIP-360):** Forbids creating new quantum-vulnerable outputs.
   - **Phase B (+2 years):** Freezes spending of legacy ECDSA/Schnorr outputs to prevent quantum theft of abandoned coins.
   - **Phase C (Research):** Explores optional zero-knowledge proof recovery for BIP-39 HD wallets (cannot rescue pre-HD Satoshi `P2PK` coins).
4. **Hourglass V2 (Feb 10, 2026):** Proposes throttling `P2PK` spends to **1 BTC per block** (~144 BTC/day, taking >32 years to drain ~1.72M BTC), buying time without an immediate hard freeze ([QEN202602](https://www.quantecon.ai/qen/202602)).
