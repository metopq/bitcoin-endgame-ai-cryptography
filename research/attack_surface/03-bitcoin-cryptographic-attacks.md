# Bitcoin Cryptographic Attacks — Practical, Theoretical & Infeasible Classifications

**Repository:** `metopq/bitcoin-endgame-ai-cryptography`  
**Maintainer:** Rashid (`@metopq`)

This document evaluates attacks directly against Bitcoin's underlying cryptographic primitives (`SHA-256`, `RIPEMD-160`, `ECDSA`, `BIP340 Schnorr`, `secp256k1`) and future post-quantum transitions, separating proven practical methods from theoretical or infeasible ones.

---

## 1. Hash Function Attacks (`SHA-256` & `RIPEMD-160`)

| Attack Vector | Best Known Academic Result | Security Target in Bitcoin | Current Classification |
| --- | --- | --- | --- |
| **SHA-256 Cryptanalysis (Reduced-Round)** | Practical collisions up to ~31/64 rounds; theoretical pseudo-collisions/free-start up to ~38–46 rounds. Full 64-round `SHA-256` remains unbroken. | Block headers, Merkle trees, TXIDs, BIP39 checksums. | **Computationally infeasible with current technology** (full 64 rounds). |
| **SHA-256 Collision Attack** | Generic birthday bound $2^{128}$ evaluations. No practical full-round attack. | Merkle tree / TXID uniqueness (`HASH256`). | **Computationally infeasible with current technology.** |
| **SHA-256 Preimage Attack** | Generic bound $2^{256}$ evaluations (quantum Grover: $2^{128}$ sequential oracle calls). | Proof-of-Work, script hash locks (`OP_SHA256`). | **Computationally infeasible with current technology.** |
| **SHA-256 Second-Preimage Attack** | Generic bound $2^{256}$ evaluations. | Immutability of confirmed blocks and transactions. | **Computationally infeasible with current technology.** |
| **HASH160 (`RIPEMD-160(SHA-256(pk))`) Collision** | Generic birthday bound $2^{80}$ evaluations (for colliding *two attacker-chosen* keys; targeting a specific existing address requires a $2^{160}$ preimage). | `P2PKH` / `P2WPKH` address binding. | **Theoretically possible** for self-chosen multi-party P2SH collisions ($2^{80}$, mitigated by `P2WSH` 256-bit `SHA-256`); **Computationally infeasible** for preimage theft ($2^{160}$). |

---

## 2. Elliptic-Curve & Signature Attacks (`secp256k1`, ECDSA, Schnorr)

| Attack Vector | Mathematical Principle | Current Classification |
| --- | --- | --- |
| **`secp256k1` Discrete Logarithm (Pollard's Rho + GLV)** | Generic square-root ECDLP search accelerated by negation map ($\sqrt{2}$) and GLV endomorphism ($\sqrt{3}$), yielding $\approx 2^{125.8}$ group operations. | **Computationally infeasible with current technology.** |
| **ECDSA Nonce Reuse / Biased Nonce (HNP)** | Algebraic linear elimination (exact reuse) or LLL/BKZ lattice reduction (biased `k`) recovers private scalar $d$. | **Historically demonstrated** (implementation bug, not a flaw in `secp256k1`). |
| **ECDSA Signature Malleability (Low-S)** | If $(r, s)$ is valid, $(r, n - s)$ is also valid; alters TXID without knowing $d$. | **Historically demonstrated** (mitigated by BIP62/BIP146 low-S rules and SegWit `BIP141`). |
| **Small-Subgroup / Invalid-Curve Attacks** | Sending off-curve points in ECDH leaks $d \bmod q_i$ over small factors. | **Practical under certain conditions** (only in custom ECDH code missing on-curve validation; not applicable to standard Bitcoin tx verification). |
| **MOV / Frey-Ruck / Smart's Anomalous Curve Attacks** | Pairing reduction to finite-field DLP or $p$-adic lift if curve order equals field prime ($n = p$). | **Not applicable / Not demonstrated** (`secp256k1` has $n \ne p$, cofactor $h = 1$, and huge embedding degree). |

---

## 3. Quantum & Post-Quantum Considerations

- **Quantum Shor's Algorithm (`secp256k1` ECDLP):** Polynomial-time $O(n^3)$ private-key recovery from any exposed public key (`P2PK`, reused `P2PKH`/`P2WPKH`, Taproot `P2TR` key-path, or unconfirmed mempool spend). **Classification:** **Theoretically possible** — requires fault-tolerant hardware (~2,330 logical qubits, millions of physical qubits) that does not exist today.
- **Quantum Grover's Algorithm (`SHA-256` / BIP39 Search):** Quadratic speedup $O(2^k) \to O(2^{k/2})$. Reduces 256-bit preimage to $2^{128}$ sequential oracle queries (remains infeasible) and 128-bit entropy to $2^{64}$ serial oracle queries (still severely constrained by serial circuit depth and error correction). **Classification:** **Theoretically possible** (non-catastrophic for 256-bit primitives).
- **Post-Quantum Cryptography (NIST `FIPS 203/204/205`, draft `FIPS 206`):** Lattice (`ML-DSA`, `FN-DSA`) and hash-based (`SLH-DSA`) signatures resist Shor's algorithm, but introduce `10x`–`120x` larger signatures than `64 B` Schnorr and require long-term cryptanalytic vetting.
- **Future Cryptanalytic Vulnerabilities:** Unforeseen algebraic breakthroughs against elliptic curves or new lattice-based PQ schemes remain **Unknown** — motivating conservative hash-based options (`SLH-DSA`, `BIP360`-style commit-reveal designs) as defense-in-depth.
