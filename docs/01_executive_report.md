# 01 — Executive Research Report: Bitcoin Cryptographic Security Under AI, Mathematical & Quantum Threats

**Date:** December 2026  
**Scope:** Stage 1 Global Research & Cryptographic Intelligence  
**Epistemic Tags:** `[PROVEN]` | `[DEMONSTRATED]` | `[THEORETICAL]` | `[SPECULATIVE]`

---

## 1. Central Thesis

Bitcoin's cryptographic foundation rests on two distinct classes of hard mathematical problems: **hash functions** (`SHA-256`, `RIPEMD-160`) and **prime-order elliptic-curve discrete logarithms** (`secp256k1` supporting ECDSA and BIP-340 Schnorr). Across all verified scientific literature, standards bodies, and primary codebases audited through December 2026:

1. **Implementation bugs—not broken math—have caused 100% of historical Bitcoin cryptographic losses** `[PROVEN]`. Weak PRNGs (Android `SecureRandom` CVE-2013-7372, Libbitcoin Explorer "Milk Sad" CVE-2023-39910, Trust Wallet CVE-2023-31290, Randstorm), nonce reuse (Blockchain.info 2014), human brainwallets (Brainflayer 2015), and constant-time side-channel leaks (Minerva, TPM-Fail CVE-2019-11090) dominate real-world risk.
2. **Frontier AI poses an immediate threat to cryptographic *implementations*, not to full-round primitives** `[PROVEN]` / `[DEMONSTRATED]`. Autonomous vulnerability agents (Google Big Sleep, OpenAI Aardvark/Codex Security, Anthropic Claude Opus 4.6 / Mythos Preview, DARPA AIxCC) already find real 0-days in production C/C++ libraries at scale, whereas AI-assisted cryptanalysis has only achieved reduced-round or non-standard parameter improvements (e.g., 11-round Speck32/64, 7-round AES-128, sparse-secret LWE, and the withdrawn HAWK-256 candidate).
3. **Fault-tolerant quantum computing is the only known mathematical threat capable of breaking Bitcoin's signature layer in polynomial time** `[THEORETICAL]`. March 2026 resource estimates from Google Quantum AI reduce `secp256k1` ECDLP to **≤1,200–1,450 logical qubits** and **<500,000 physical qubits** at $10^{-3}$ gate error—yet the strongest demonstrated hardware in late 2026 (Quantinuum Helios at **48 logical qubits**, Google Willow at **105 physical qubits**, IBM Nighthawk r3 at **520 physical qubits**) remains **25×–49× short in logical qubits** and **~1,000×–2,000× short in T-state error rate** for magic-state-cultivated attacks.
4. **Migration latency, not sudden cryptographic collapse, is Bitcoin's decisive strategic risk** `[PROVEN]`. Because post-quantum signatures are **10× to 779× larger** than 64-byte Schnorr signatures and ~164 million UTXOs must be migrated across a 4M-weight-unit block limit, moving the UTXO set requires **76–305+ days of blockspace** plus multi-year consensus coordination (BIP-360 `P2MR` + PQ signature opcode + BIP-361 legacy sunset).

---

## 2. Direct Answers to the Eight Central Research Questions

### Q1. Could AI discover weaknesses in Bitcoin cryptography?
- **Core primitives (`SHA-256`, `secp256k1`):** **No known path today** `[PROVEN ABSENCE]`. Neural networks rely on smooth gradient landscapes, whereas cryptographic avalanche destroys local input-output correlation. Even Anthropic's July 2026 Claude Mythos Preview—spending ~$100K in compute to discover a lattice automorphism in the withdrawn HAWK-256 candidate and a "Möbius Bridge" speedup on 7-of-10-round AES-128—achieved zero breaks against full-round AES-128, SHA-256, or `secp256k1` ([Anthropic Research, Jul 28, 2026](https://www.anthropic.com/research/discovering-cryptographic-weaknesses)).
- **Implementations & wallets:** **Yes—already happening** `[PROVEN]`. AI vulnerability agents have discovered thousands of real open-source memory-safety and logic flaws (e.g., Big Sleep's `CVE-2025-6965` in SQLite; Claude Opus 4.6 / Mythos findings in OpenSSL, wolfSSL, and FFmpeg). Bitcoin wallet firmware, PSBT parsers, and signing libraries are high-value targets.

### Q2. Could AI-assisted mathematics threaten `secp256k1`?
- **Status:** `[SPECULATIVE]` for full ECDLP breaks; `[PROVEN]` for algorithmic optimization.
- DeepMind's **AlphaProof** (IMO 2024 silver medal, 28/42 in Lean), **FunSearch** (*Nature* 2023), and **AlphaEvolve** (May 2025 / May 2026, discovering a 48-multiplication $4\times 4$ complex matrix algorithm) demonstrate genuine mathematical discovery within formalizable or cheaply scorable search spaces. However, no sub-exponential classical algorithm for prime-field ECDLP is known; `secp256k1`'s prime order $n$ and GLV endomorphism ($\lambda^3 \equiv 1 \pmod n$) yield only a tiny constant-factor ($\approx \sqrt{2}$ to $\sqrt{6}$) speedup to Pollard's rho, leaving classical security near $\sim 2^{128}$ operations.

### Q3. Could future computational systems compromise private-key security?
- **Classical hardware:** `[PROVEN]` infeasible against properly generated 256-bit keys. Exhaustive search over $2^{256}$ keys violates thermodynamic Landauer energy bounds by dozens of orders of magnitude.
- **Fault-tolerant quantum computers (CRQCs):** `[THEORETICAL]` **Yes, for exposed public keys.** Shor's algorithm solves ECDLP in polynomial time once a public key $Q = dG$ is visible on-chain or in the mempool.
- **Faulty key generation:** `[PROVEN]` **Yes, today.** Any PRNG truncation (e.g., 32-bit Mersenne Twister in `CVE-2023-39910` and `CVE-2023-31290`) collapses keyspace from $2^{128}$–$2^{256}$ down to $2^{32} \approx 4.29 \times 10^9$, which a consumer GPU searches in seconds.

### Q4. Could quantum computers threaten Satoshi Nakamoto's early wallets?
- **Status:** `[THEORETICAL]` (long-term high risk) based on `[PROVEN]` on-chain public-key exposure.
- Early Bitcoin v0.1 coinbase rewards used **Pay-to-Public-Key (`P2PK`)**, embedding raw 65-byte uncompressed `secp256k1` public keys directly on-chain. Mark Erhardt's UTXO analysis (via Chaincode Labs, May 2025) identifies **~1.72M BTC** in P2PK outputs, including the **~1.0–1.1M BTC** statistically attributed to the "Patoshi" miner (Sergio Demian Lerner, 2013). Because these public keys are permanently visible, a CRQC could attack them offline over days or weeks (**long-exposure attack**) without rushing against the 10-minute block window.

### Q5. How secure are 12-word and 24-word recovery phrases?
- **Status:** `[PROVEN]` cryptographically secure when generated by a vetted CSPRNG.
- Per [`bip-0039.mediawiki`](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki) and [`trezor/python-mnemonic`](https://github.com/trezor/python-mnemonic/blob/master/src/mnemonic/mnemonic.py):
  - **12-word mnemonic:** **128 bits** of entropy + 4-bit SHA-256 checksum ($3.40 \times 10^{38}$ combinations).
  - **24-word mnemonic:** **256 bits** of entropy + 8-bit SHA-256 checksum ($1.16 \times 10^{77}$ combinations).
  - Both undergo **2,048 rounds of PBKDF2-HMAC-SHA512** to derive a 512-bit master seed. Even against a hypothetical Grover quantum search, 128-bit entropy has $\sim 2^{64}$ sequential quantum PBKDF2 evaluations (each requiring 2,048 serial HMAC-SHA512 iterations), and 256-bit entropy retains **128-bit post-quantum security** (`~2^{128}` sequential Grover steps).

### Q6. Could future discoveries weaken SHA-256?
- **Classical:** `[PROVEN]` full 64-round SHA-256 has no practical collision, preimage, or second-preimage attack after 25 years of scrutiny.
- **Quantum (Grover):** `[THEORETICAL]` quadratic speedup reduces preimage complexity from $2^{256}$ to $\Theta(2^{128})$ **sequential** oracle calls. Amy et al. (SAC 2016) showed reversible SHA-256 circuits with surface-code error correction inflate practical attack cost by up to **275 billion times** over naive query counts; Aggarwal et al. (*Ledger* 2018) proved Grover mining requires 2,402 logical qubits with only $\sqrt{d}$ parallelization speedup across $d$ QPUs.

### Q7. What would happen if Bitcoin's cryptographic assumptions became unsafe?
- **If `secp256k1` ECDLP fell without migration:**
  - **Phase 1 (Long-exposure drain):** ~6.26M+ BTC (>30–34% of supply) with exposed public keys (`P2PK`, reused `P2PKH`, `P2TR`) could be forged and spent by any CRQC holder, triggering severe market shock.
  - **Phase 2 (Short-exposure mempool hijacking):** If a CRQC solves ECDLP within ~10 minutes (requiring far higher speed/qubit counts, e.g., Webber et al.'s 1.9B physical qubits or future cultivated variants), attackers could front-run any unconfirmed `P2PKH`/`P2WPKH` spend in the mempool via Replace-by-Fee (RBF).
- **If `SHA-256` weakened:** Mining centralization and header forgery risks would require a hard-fork PoW algorithm transition; however, `SHA-256` is dramatically more resilient than `secp256k1`.

### Q8. How could Bitcoin defend itself?
1. **Immediate wallet hygiene (`[PROVEN]`):** Never reuse addresses; prefer unspent SegWit v0 (`P2WPKH`/`P2WSH`) over `P2TR` for long-term cold storage if prioritizing long-exposure quantum resilience; use RFC 6979 / BIP-340 deterministic nonces and audited open-source hardware wallets.
2. **Soft-fork structural hardening (`BIP-360`, `[DEMONSTRATED]` Draft):** Pay-to-Merkle-Root (`P2MR`, SegWit v2 `bc1z…`, merged into `bitcoin/bips` Feb 2026) removes Taproot's quantum-vulnerable key-path spend to eliminate long-exposure risk while preserving Tapscript trees.
3. **Post-quantum signature opcodes (`[THEORETICAL]` / In Development):** Deploying NIST-standardized `ML-DSA` (FIPS 204), `SLH-DSA` (FIPS 205), draft `FN-DSA` (FIPS 206), or Bitcoin-native hash-based proposals like `SHRINCS` (PR `#2407`) alongside witness-weight/stack-limit adjustments (lifting the 520-byte script stack element cap).
4. **Coordinated sunset & rate-limiting (`BIP-361` & `Hourglass V2`):** Phased disallowance of new vulnerable outputs, eventual freeze of legacy ECDSA/Schnorr spends (`BIP-361`), or P2PK spend throttling (`Hourglass V2`: 1 BTC/block).

---

## 3. Master Threat Matrix

| Layer | Primitive / Component | Classical Security | Quantum Security | AI Threat Status | Primary Migration Action |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Proof-of-Work & Merkle | `SHA-256` (`HASH256`) | $2^{128}$ coll / $2^{256}$ pre | $2^{128}$ seq. Grover | `[PROVEN ABSENCE]` | None urgent |
| Address Hashing | `RIPEMD-160` (`HASH160`) | $2^{80}$ coll / $2^{160}$ pre | $2^{80}$ seq. Grover | `[PROVEN ABSENCE]` | Migrate to 256-bit hashes (`P2WSH`/`P2MR`) |
| Legacy Signatures | ECDSA (`secp256k1`) | $\sim 2^{128}$ Pollard rho | **Broken (Shor)** | Implementation/SCA only | Replace with PQC opcode + BIP-361 |
| Taproot Signatures | BIP-340 Schnorr (`secp256k1`) | $\sim 2^{128}$ Pollard rho | **Broken (Shor)** | Implementation/SCA only | BIP-360 `P2MR` + PQC opcode |
| Seed & HD Derivation | BIP-39 + BIP-32 (`HMAC-SHA512`) | $2^{128}$ / $2^{256}$ | $2^{64}$ / $2^{128}$ seq. | `[PROVEN ABSENCE]` | Prefer 24-word (256-bit) + hardened paths |
| Wallet Software / HW | C/C++/JS/Firmware | Implementation-bound | N/A | **`[PROVEN]` Active 0-Days** | AI defensive audits, reproducible builds, anti-exfil |
