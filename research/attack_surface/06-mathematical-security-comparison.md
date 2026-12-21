# Mathematical Security Comparison Across the Bitcoin Wallet Stack

**Repository:** `metopq/bitcoin-endgame-ai-cryptography`  
**Maintainer:** Rashid (`@metopq`)

A Bitcoin wallet's effective security is determined by the **weakest link in its cryptographic and operational chain**, not solely by whether a user picks a 12-word or 24-word recovery phrase.

---

## 1. Component-by-Component Cryptographic Comparison

| Component | Role in Wallet Stack | Mathematical Security (Classical) | Quantum Scaling (Theoretical) | Key Operational / Structural Nuance |
| --- | --- | --- | --- | --- |
| **128-bit BIP39 Entropy (12 words)** | Root secret randomness (`ENT = 128`). | $2^{128}$ (`128` bits) | $2^{64}$ serial Grover oracle calls | Matches `secp256k1`'s ~128-bit classical security ceiling; lower transcription error rate than 24 words. |
| **256-bit BIP39 Entropy (24 words)** | Root secret randomness (`ENT = 256`). | $2^{256}$ (`256` bits) | $2^{128}$ serial Grover oracle calls | Stronger margin against Grover's quadratic speedup and multi-target attacks, but does **not** raise `secp256k1`'s ~128-bit classical ECDLP ceiling. |
| **BIP39 Checksum (`CS = ENT / 32`)** | Typo detection (`4` bits for 12 words; `8` bits for 24 words). | `0` bits of secret entropy | `0` bits of secret entropy | Derived deterministically from `SHA-256(ENT)`. Rejects `15/16` (12-word) or `255/256` (24-word) invalid word combinations. |
| **`PBKDF2-HMAC-SHA512`** | Stretches NFKD mnemonic + `"mnemonic" + passphrase` (`2,048` iterations) into a 512-bit seed. | Adds ~11 bits (`log2(2048)`) of stretching cost | Still relies on `HMAC-SHA512` | Not memory-hard; strong when mnemonic is unknown, but weak optional passphrases are GPU-crackable if the 12/24 words leak. |
| **BIP32 HD Derivation** | Derives master `(m, c)` via `HMAC-SHA512("Bitcoin seed", seed)` and hierarchical child keys. | `256`-bit chain code + `256`-bit key material | Hash-based (`HMAC-SHA512`) | **Critical rule:** leaking a *non-hardened* child private key + parent `xpub` algebraically recovers the parent private key. Hardened derivation (`i >= 2^31`) prevents this. |
| **`secp256k1` (ECDSA & BIP340 Schnorr)** | Signs transactions; proves ownership of $Q = d \cdot G$. | $\approx 2^{125.8}$ (Pollard's rho + GLV) | Polynomial $O(n^3)$ via Shor's algorithm | Requires unbiased/deterministic nonces (`RFC 6979` / `BIP340`). A single nonce reuse collapses security to $0$ bits. |
| **`SHA-256` / `HASH160`** | Proof-of-Work, TXIDs, Merkle trees, and address hashing (`RIPEMD-160(SHA-256(pk))`). | `256`-bit preimage / `128`-bit collision (`SHA-256`); `160`-bit preimage / `80`-bit collision (`HASH160`) | $2^{128}$ (`SHA-256` preimage); $2^{80}$ (`HASH160` preimage) | Conceals raw `secp256k1` public keys until an output is spent (`P2PKH`, `P2WPKH`). |

---

## 2. Why Word Count Alone Does Not Define Wallet Security

1. **The `secp256k1` Bottleneck:** Upgrading from 12 words (`128` bits) to 24 words (`256` bits) does not protect an exposed public key against a future Shor attack on `secp256k1`, nor does it raise classical ECDLP hardness above `~125.8` bits.
2. **Entropy Source Dominates Word Count:** A 24-word phrase generated from a broken 32-bit PRNG (`2^32` states, like `Milk Sad`) is vastly weaker than a 12-word phrase generated from a genuine hardware TRNG/OS CSPRNG (`2^128` states).
3. **Derivation & Nonce Discipline:** Even a 256-bit TRNG seed loses funds instantly if the wallet reuses an ECDSA nonce `k`, leaks a non-hardened child key alongside an `xpub`, or stores the mnemonic in plaintext on a malware-infected host.
4. **Operational Layer:** In practice, phishing, malware, cloud backup leaks, and physical theft bypass the entire mathematical stack regardless of whether `ENT` is 128 or 256 bits.
