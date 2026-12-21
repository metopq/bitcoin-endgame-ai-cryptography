# 02 — Complete Bitcoin Cryptographic Architecture

**Primary Verified Sources:** `bitcoin/bips`, `bitcoin/bitcoin`, `bitcoin-core/secp256k1` (`v0.7.1`), `trezor/python-mnemonic`  
**Epistemic Status:** All specifications, constants, and formulas below are `[PROVEN]` directly from primary source code and deployed BIPs.

---

## 1. Cryptographic Hash Primitives

### 1.1 SHA-256 (`src/crypto/sha256.cpp`)
- **Construction:** Merkle–Damgård iterative compression function (FIPS 180-4), 512-bit message blocks, 64 rounds, 256-bit internal state (`8 × 32-bit` words).
- **Verified Initial Vector (IV):** `0x6a09e667`, `0xbb67ae85`, `0x3c6ef372`, `0xa54ff53a`, `0x510e527f`, `0x9b05688c`, `0x1f83d9ab`, `0x5be0cd19`.
- **Bitcoin Usage:**
  - `HASH256(x) = SHA256(SHA256(x))`: Block header proof-of-work, transaction IDs (`txid`/`wtxid`), Merkle tree nodes, Base58Check checksums. Double hashing mitigates length-extension attacks.
  - `TaggedHash(tag, x) = SHA256(SHA256(tag) || SHA256(tag) || x)`: Domain separation introduced in BIP-340 (`BIP0340/aux`, `BIP0340/nonce`, `BIP0340/challenge`) and BIP-341 (`TapTweak`, `TapLeaf`, `TapBranch`).
- **Hardware Acceleration:** Bitcoin Core dispatches `USE_SSE4`, `USE_AVX2`, and `USE_SHANI` (x86/ARM) in [`src/crypto/sha256.cpp`](https://raw.githubusercontent.com/bitcoin/bitcoin/master/src/crypto/sha256.cpp).
- **Security Assumptions:** Collision resistance ($2^{128}$ classical), preimage and second-preimage resistance ($2^{256}$ classical; $\Theta(2^{128})$ sequential quantum via Grover).

### 1.2 RIPEMD-160 (`src/crypto/ripemd160.cpp`)
- **Construction:** Dual-line Merkle–Damgård compression function, 80 rounds across 5 parallel dual-line phases (`R11`–`R51` and `R12`–`R52`), 160-bit digest. Verified IV begins `0x67452301`.
- **Bitcoin Usage:** `HASH160(x) = RIPEMD160(SHA256(x))` compresses 33- or 65-byte public keys and `redeemScript`s into 20-byte digests for `P2PKH`, `P2SH`, and `P2WPKH`.
- **Security Assumptions:** Preimage resistance ($2^{160}$ classical; $\sim 2^{80}$ sequential quantum), collision resistance ($2^{80}$ classical). Note that 20-byte `P2SH` script hashes offer only 80-bit classical collision security against untrusted multi-party script construction—one reason SegWit `P2WSH` upgraded to 32-byte `SHA256(script)`.

---

## 2. Elliptic Curve Cryptography: `secp256k1` & ECDLP

Verified directly from [`bitcoin-core/secp256k1`](https://github.com/bitcoin-core/secp256k1/blob/master/README.md) (`src/group_impl.h`, `src/scalar_4x64_impl.h`, `src/scalar_impl.h`):

### 2.1 Curve Domain Parameters
Bitcoin uses the Koblitz elliptic curve **`secp256k1`** over the prime finite field $\mathbb{F}_p$:

$$E(\mathbb{F}_p): \quad y^2 \equiv x^3 + 7 \pmod{p}$$

| Parameter | Symbol | Verified Hexadecimal / Exact Value |
| :--- | :---: | :--- |
| Field Prime | $p$ | $2^{256} - 2^{32} - 977 =$ `0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F` |
| Curve Coefficients | $a, b$ | $a = 0,\; b = 7$ (`SECP256K1_B = 7`) |
| Generator $x$-coord | $G_x$ | `0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798` |
| Generator $y$-coord | $G_y$ | `0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8` |
| Group Order | $n$ | `0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141` |
| Half-Order (Low-$S$) | $\lfloor n/2 \rfloor$ | `0x7FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF5D576E7357A4501DDFE92F46681B20A0` |
| Cofactor | $h$ | $1$ (prime-order cyclic group; eliminates small-subgroup attacks) |
| GLV Endomorphism | $\lambda$ | `0x5363AD4CC05C30E0A5261C028812645A122E22EA20816678DF02967C1B23BD72` |

### 2.2 The Elliptic Curve Discrete Logarithm Problem (ECDLP)
Given a private scalar $d \in [1, n-1]$ and public point $Q = d \cdot G$, computing $Q$ from $d$ takes $O(\log n)$ point operations via double-and-add (or constant-time signed-comb tables in `libsecp256k1`), whereas recovering $d$ from $(G, Q)$ is the **ECDLP**.
- **Classical Complexity:** Best known generic algorithm is Pollard's rho, requiring $\approx \sqrt{\pi n / 2} \approx 2^{128}$ group operations.
- **GLV Endomorphism (`secp256k1` specialty):** Because $a = 0$ and $p \equiv 1 \pmod 3$, `secp256k1` admits an efficiently computable endomorphism $\phi(x, y) = (\beta x \bmod p, y) = \lambda \cdot (x, y)$, where $\lambda^3 \equiv 1 \pmod n$ and $\beta^3 \equiv 1 \pmod p$. `libsecp256k1` uses this to accelerate verification by ~30% via 2-dimensional scalar decomposition ($n = a^2 + ab + b^2$). For attackers, GLV plus point negation reduces Pollard's rho by at most a factor of $\sqrt{6} \approx 2.45$ (~1.3 bits), leaving ~126.7-bit classical security.
- **Quantum Complexity:** Broken in polynomial time by **Shor's algorithm** (`[THEORETICAL]`; see [`04_quantum_threat_assessment.md`](04_quantum_threat_assessment.md)).

### 2.3 Constant-Time Hardening in `libsecp256k1`
- Zero runtime heap allocation, zero floating-point arithmetic.
- Modular inversion via constant-time `safegcd`.
- Secret scalar multiplication (`src/ecmult_gen_impl.h`) uses a precomputed signed-comb table accessed exclusively via branch-free conditional moves (`secp256k1_ge_storage_cmov`, `secp256k1_fe_cmov`, `secp256k1_scalar_cmov`) combined with optional runtime scalar blinding (`secp256k1_ecmult_gen_blind`) to defeat timing and differential power analysis (DPA).

---

## 3. Transaction Signature Schemes

### 3.1 ECDSA (Legacy & SegWit v0)
- **Signing (`src/secp256k1.c`):** Given message digest $z = \text{HASH256}(\text{sighash})$ and private key $d$:
  1. Derive nonce $k \in [1, n-1]$ deterministically via **RFC 6979** (`nonce_function_rfc6979_impl`, default in `libsecp256k1`).
  2. Compute $R = k \cdot G = (x_R, y_R)$ and $r = x_R \bmod n$.
  3. Compute $s = k^{-1}(z + r \cdot d) \bmod n$.
  4. Enforce **Low-$S$ canonicalization** (BIP-62 / `CheckLowS` in `src/pubkey.cpp`): if $s > \lfloor n/2 \rfloor$, replace $s \leftarrow n - s$ to prevent signature malleability.
- **Verification:** Compute $u_1 = z s^{-1} \bmod n$, $u_2 = r s^{-1} \bmod n$, verify $(u_1 G + u_2 Q)_x \equiv r \pmod n$.
- **Critical Fragility:** Reusing nonce $k$ across two messages $z_1 \ne z_2$ produces identical $r$, exposing $k = (z_1 - z_2)(s_1 - s_2)^{-1} \bmod n$ and $d = r^{-1}(s_1 k - z_1) \bmod n$ instantaneously (reproduced in `experiments/secp256k1_math.py`).

### 3.2 BIP-340 Schnorr Signatures (Taproot / SegWit v1)
Defined in [`bip-0340.mediawiki`](https://raw.githubusercontent.com/bitcoin/bips/master/bip-0340.mediawiki) and implemented in `libsecp256k1/src/modules/schnorrsig/main_impl.h`:
- **Public Keys:** 32-byte **x-only** public keys $P$ with implicitly even $y$-coordinate.
- **Signing:**
  1. Negate $d$ if $P_y$ is odd.
  2. Derive deterministic+auxiliary nonce $k = \text{int}(\text{TaggedHash}(\text{"BIP0340/nonce"}, t \parallel P_x \parallel m)) \bmod n$, where $t = d \oplus \text{TaggedHash}(\text{"BIP0340/aux"}, a)$.
  3. Compute $R = kG$ (negate $k$ if $R_y$ is odd).
  4. Challenge $e = \text{int}(\text{TaggedHash}(\text{"BIP0340/challenge"}, R_x \parallel P_x \parallel m)) \bmod n$.
  5. Signature is 64 bytes: $(R_x, s)$ where $s = (k + e \cdot d) \bmod n$.
- **Verification:** Verify $sG - eP = R$ with $R_y$ even and $R_x = r$.
- **Advantages over ECDSA:** Linear signature equation enables native key aggregation (MuSig2), batch verification, fixed 64-byte size (vs. 71–73 byte DER-encoded ECDSA), and formal security proof in the Random Oracle Model without non-standard bijective conversion assumptions.

---

## 4. Key Derivation & Wallet Hierarchy (BIP-39, BIP-32, BIP-44)

```mermaid
flowchart LR
    ENT["CSPRNG Entropy<br/>128 or 256 bits"] --> CHK["SHA-256 Checksum<br/>4 or 8 bits"]
    CHK --> MN["BIP-39 Mnemonic<br/>12 or 24 words (2048-word list)"]
    MN --> PBK["PBKDF2-HMAC-SHA512<br/>2,048 rounds + NFKD Passphrase"]
    PBK --> SEED["512-bit Master Seed"]
    SEED --> HMAC["BIP-32 HMAC-SHA512<br/>key = 'Bitcoin seed'"]
    HMAC --> MK["Master Key (I_L)<br/>+ Chain Code (I_R)"]
    MK --> BIP44["BIP-44 / 49 / 84 / 86 Paths<br/>m / purpose' / 0' / account' / change / index"]
```

- **BIP-39 ([`bip-0039.mediawiki`](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki)):** Allowed entropy `ENT ∈ {128, 160, 192, 224, 256}` bits; checksum `CS = ENT / 32` bits from leading `SHA256(ENT)` bits; word count `MS = (ENT + CS) / 11 ∈ {12, 15, 18, 21, 24}`. NFKD Unicode normalization precedes 2,048 rounds of `PBKDF2-HMAC-SHA512` with salt `"mnemonic" || passphrase`.
- **BIP-32 ([`bip-0032.mediawiki`](https://github.com/bitcoin/bips/blob/master/bip-0032.mediawiki)):**
  - **Hardened derivation ($i \ge 2^{31}$):** Uses parent private key `0x00 || ser256(k_par) || ser32(i)`. Leaking a child private key + parent chain code **cannot** recover the parent private key.
  - **Non-hardened derivation ($i < 2^{31}$):** Uses parent public key `serP(K_par) || ser32(i)` to enable watch-only `xpub` wallets. **Security caveat:** leaking an `xpub` exposes all non-hardened child public keys under that branch (expanding long-exposure quantum surface), and leaking `xpub` + **any single non-hardened child private key** algebraically recovers the parent private key.
- **BIP-44 / 49 / 84 / 86:** Standardizes `m / purpose' / coin_type' / account' / change / address_index` where `purpose'` is `44'` (`P2PKH`), `49'` (`P2SH-P2WPKH`), `84'` (`P2WPKH`), and `86'` (`P2TR`).

---

## 5. Address Formats, SegWit & Taproot Evolution

| Output Type | Activated | Prefix / Encoding | Locking Script / Witness Program | Public Key Exposure Model |
| :--- | :--- | :--- | :--- | :--- |
| **P2PK** | Jan 2009 (v0.1) | None (raw script) | `<pubkey (65/33 B)> OP_CHECKSIG` | **Immediate (Long-Exposure)** |
| **P2PKH** | Jan 2009 (v0.1) | `1…` (Base58Check) | `OP_DUP OP_HASH160 <20 B> OP_EQUALVERIFY OP_CHECKSIG` | Hidden until spent (**Short-Exposure** if never reused) |
| **P2SH** | Apr 2012 (BIP-16) | `3…` (Base58Check) | `OP_HASH160 <20 B redeemScript hash> OP_EQUAL` | Hidden until spent (80-bit classical collision floor) |
| **P2WPKH** | Aug 2017 (BIP-141, block 481,824) | `bc1q…` (Bech32, 42 chars) | Witness v0 + `20 B HASH160(pubkey)` | Hidden until spent; fixes txid malleability; 75% witness discount |
| **P2WSH** | Aug 2017 (BIP-141) | `bc1q…` (Bech32, 62 chars) | Witness v0 + `32 B SHA256(witnessScript)` | Hidden until spent; 128-bit classical collision floor |
| **P2TR** | Nov 2021 (BIP-341, block 709,632) | `bc1p…` (Bech32m) | Witness v1 + `32 B x-only Q = P + H_tweak(P \|\| h)G` | **Immediate (Long-Exposure)** — raw tweaked pubkey on-chain |
| **P2MR** *(Draft)* | Proposed (BIP-360, v0.13.0) | `bc1z…` (Bech32m) | Witness v2 + `32 B Taproot Merkle root` (no key path) | **Hidden until spent** (eliminates P2TR long-exposure) |

- **SegWit (BIP-141/143):** Replaced the 1 MB block-size cap with a **4,000,000 weight-unit (WU)** limit (base bytes × 4, witness bytes × 1), eliminated third-party transaction malleability, and fixed quadratic sighash scaling (`BIP-143`).
- **Taproot (BIP-340/341/342):** Combined Schnorr signatures with Merkleized Alternative Script Trees (MAST). Unspent `P2TR` outputs commit to a tweaked x-only public key $Q = P + \text{int}(\text{TaggedHash}(\text{"TapTweak"}, P_x \parallel h)) \cdot G$. While optimal for privacy and fee efficiency classically, exposing $Q$ directly on-chain re-introduced long-exposure quantum vulnerability—even when a user only intends to spend via a script path—because a quantum adversary recovering $d_Q$ can bypass the script tree via key-path spend.
