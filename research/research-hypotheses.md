# 08 — Structured Research Questions (35 Open Scientific Questions)

This research agenda defines **35 formal questions** organized across five domains to guide future research modules of the `bitcoin-endgame-ai-cryptography` program.

---

## Domain A: Core Bitcoin Cryptography & Number Theory (RQ-01 – RQ-07)
- **RQ-01:** Does the Koblitz structure ($a=0$, GLV endomorphism $\lambda^3 \equiv 1 \pmod n$) of `secp256k1` admit any algebraic reduction beyond the known $\sqrt{6}$ Pollard's rho constant factor?
- **RQ-02:** What is the sharpest classical and quantum collision bound on `HASH160` (`RIPEMD-160(SHA-256(x))`) when used in multi-party `P2SH` and `P2WPKH` scripts?
- **RQ-03:** Can formal verification in Lean 4 cover the complete constant-time signed-comb scalar multiplication and `safegcd` inversion routines of `libsecp256k1`?
- **RQ-04:** Under what transaction-graph conditions does leaking a single BIP-32 `xpub` materially expand an institution's long-exposure quantum attack surface?
- **RQ-05:** How does BIP-340 Schnorr batch verification behave under adversarial invalid-signature injection when combined with future hybrid classical/post-quantum witness scripts?
- **RQ-06:** Does `PBKDF2-HMAC-SHA512` at 2,048 iterations remain sufficient for BIP-39 passphrases against 2026–2035 ASIC/GPU cracking clusters, or should future standards mandate memory-hard KDFs (Argon2id)?
- **RQ-07:** What is the exact minimum nonce-bias threshold (in leaked leading zero bits) at which lattice HNP solvers recover a `secp256k1` key from fewer than 100 signatures?

## Domain B: Artificial Intelligence & Automated Cryptanalysis (RQ-08 – RQ-14)
- **RQ-08:** Why do neural distinguishers plateau at reduced-round lightweight ciphers (e.g., 11-round Speck32/64, 22-round SIMECK64/128), and can neuro-symbolic architectures overcome the flat-gradient avalanche barrier?
- **RQ-09:** Could agentic algebraic-search loops similar to Anthropic's Claude Mythos Preview (which found a lattice automorphism in `HAWK-256`) identify structural weaknesses in other NIST Round-3/4 post-quantum candidates or Bitcoin Tapscript constructions?
- **RQ-10:** Can evolutionary program-synthesis systems (`AlphaEvolve`-class) discover lower-Toffoli-count reversible quantum circuits for `secp256k1` modular arithmetic, indirectly accelerating Shor's algorithm?
- **RQ-11:** What is the empirical recall and false-positive rate of frontier AI code-auditing agents (Big Sleep, Codex Security, Claude Mythos) on real Bitcoin wallet C++, Rust, and embedded firmware repositories?
- **RQ-12:** How many power or electromagnetic traces are required for cross-device deep-learning side-channel attacks (`EM-X-DL`-class) to extract keys from open-source hardware wallets implementing `libsecp256k1` scalar blinding?
- **RQ-13:** Can AI-assisted fuzzing discover consensus-splitting edge cases in Bitcoin Core's `src/script/interpreter.cpp` before new post-quantum opcodes are activated?
- **RQ-14:** How can automated patch-generation agents close the maintainer triage bottleneck evidenced by 5,087 disclosed vs. 629 patched OSS vulnerabilities in 2026?

## Domain C: Quantum Computing & Fault-Tolerant Resource Bounds (RQ-15 – RQ-21)
- **RQ-15:** What physical error rate and code distance are required for **magic state cultivation** (demonstrated at $10^{-4}$ on Google Willow in Oct 2026) to reach Gidney's $10^{-7}$ T-state error assumption?
- **RQ-16:** Can space-time trade-offs in Babbush et al. (Mar 2026) and Häner et al. (2020) push `secp256k1` ECDLP below 1,000 logical qubits without making runtime exceed practical decoherence windows?
- **RQ-17:** How do neutral-atom architectures (Caltech's 6,100-atom array) and trapped-ion systems (Quantinuum Helios's 48 logical qubits) compare on wall-clock `secp256k1` Shor execution time when accounting for slower gate speeds vs. all-to-all connectivity?
- **RQ-18:** What is the realistic physical-qubit multiplier separating a **24-hour long-exposure attack** (targeting `P2PK`/`P2TR`) from a **10-minute short-exposure mempool attack** (targeting `P2WPKH`) under 2026 surface-code and qLDPC error-correction codes?
- **RQ-19:** Under realistic surface-code QEC overhead (Amy et al. 2016; Aggarwal et al. 2018), at what exact quantum clock speed would Grover PoW mining achieve parity with classical SHA-256 ASICs?
- **RQ-20:** Could quantum LDPC (qLDPC) codes reduce the physical-to-logical qubit ratio for `secp256k1` Shor circuits by an order of magnitude before 2035?
- **RQ-21:** Does a 12-word (128-bit) BIP-39 mnemonic provide adequate post-quantum security against Grover search ($2^{64}$ serial PBKDF2-HMAC-SHA512 evaluations), or should institutional custody mandate 24-word (256-bit) seeds immediately?

## Domain D: Post-Quantum Bitcoin Protocol Migration & Governance (RQ-22 – RQ-28)
- **RQ-22:** How does deploying `ML-DSA-44` (2,420 B), `ML-DSA-65` (3,309 B), `FN-DSA-512` (666 B), or `SLH-DSA-128s` (7,856 B) impact Bitcoin's effective transactions-per-second (TPS) under the 4,000,000 weight-unit block limit?
- **RQ-23:** What witness discount factor or block-weight adjustment preserves decentralization (node bandwidth & IBD time) while enabling viable post-quantum throughput?
- **RQ-24:** Can hash-based semi-stateful schemes (`SHRINCS`, BIP PR `#2407`) safely operate in stateless or multi-device hardware wallets without catastrophic state-reuse failures?
- **RQ-25:** How much time does **BIP-360 (`P2MR`)** buy the Bitcoin ecosystem if activated prior to selecting a finalized post-quantum signature opcode?
- **RQ-26:** Under realistic fee-market competition (25%–50% blockspace allocation), how many months are needed to migrate ~164 million active UTXOs without pricing out small UTXO holders?
- **RQ-27:** What game-theoretic and monetary-supply consequences follow from **BIP-361 Phase B** (freezing ~1.72M+ dormant P2PK coins) versus **Hourglass V2** (1 BTC/block P2PK throttling) versus taking no action?
- **RQ-28:** Can zero-knowledge proof-of-seed-knowledge schemes (BIP-361 Phase C) securely rescue unmigrated BIP-39 HD wallets after a legacy freeze without enabling quantum forgery?

## Domain E: Satoshi Wallets, Historical Failures & Operational Custody (RQ-29 – RQ-35)
- **RQ-29:** What exact fraction of the ~6.26M+ BTC with exposed public keys resides in actively managed institutional/exchange reused addresses vs. likely lost pre-2011 `P2PK` outputs?
- **RQ-30:** Could an adversary silently test a nascent CRQC against low-profile dormant P2PK outputs rather than Patoshi coins to avoid triggering emergency consensus action?
- **RQ-31:** How can wallets enforce cryptographically verifiable **fail-closed entropy generation** across browsers, mobile OSes, and air-gapped devices to prevent another `Randstorm` or `Milk Sad`?
- **RQ-32:** What lightweight protocol-level anti-exfiltration checks (defending against `Dark Skippy`-class covert nonce channels) can be standardized across PSBT v2 hardware-wallet signers?
- **RQ-33:** How should multi-signature custody policies evolve to combine classical `secp256k1` keys with post-quantum `ML-DSA`/`SLH-DSA` keys during the 2027–2035 hybrid transition window?
- **RQ-34:** What on-chain telemetry indicators would provide the earliest statistically reliable warning of an active quantum adversary sweeping dormant `P2PK` keys?
- **RQ-35:** Given NIST IR 8547's 2030 deprecation and 2035 disallowance of ECDSA, what is the latest safe year for Bitcoin Core to lock in a post-quantum signature soft fork?
