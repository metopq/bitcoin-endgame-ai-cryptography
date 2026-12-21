# 15 — Hash-Function Security & Key-Recovery Distinction

Bitcoin relies on **symmetric cryptographic hash functions** and **keyed constructions** that operate under completely different mathematical assumptions from elliptic-curve signatures.

---

## 1. Formal Hash Security Properties

For an $n$-bit hash function $H : \{0, 1\}^* \to \{0, 1\}^n$:

| Security Property | Formal Definition | Generic Classical Cost | Generic Quantum Cost |
| :--- | :--- | :---: | :---: |
| **Preimage Resistance** | Given $y$, find $x$ such that $H(x) = y$ | $O(2^n)$ | $\Theta(2^{n/2})$ sequential Grover |
| **Second-Preimage Resistance** | Given $x_1$, find $x_2 \ne x_1$ such that $H(x_2) = H(x_1)$ | $O(2^n)$ | $\Theta(2^{n/2})$ sequential Grover |
| **Collision Resistance** | Find any $x_1 \ne x_2$ such that $H(x_1) = H(x_2)$ | $O(2^{n/2})$ (Birthday bound) | $\Theta(2^{n/3})$ (BHT, requires qRAM) |

### Bitcoin Hash & KDF Primitives

| Construction | Definition | Output | Classical Coll / Pre | Primary Bitcoin Role |
| :--- | :--- | :---: | :---: | :--- |
| **SHA-256** | FIPS 180-4, 64 rounds | 256 bits | $2^{128}$ / $2^{256}$ | Tagged hashes, SegWit `P2WSH` |
| **Double SHA-256 (`HASH256`)** | $\text{SHA256}(\text{SHA256}(x))$ | 256 bits | $2^{128}$ / $2^{256}$ | Proof-of-Work, `txid`, Merkle trees, Base58Check |
| **RIPEMD-160 (`HASH160`)** | $\text{RIPEMD160}(\text{SHA256}(x))$ | 160 bits | $2^{80}$ / $2^{160}$ | `P2PKH`, `P2SH`, `P2WPKH` 20-byte digests |
| **HMAC-SHA512** | $H((K' \oplus \text{opad}) \parallel H((K' \oplus \text{ipad}) \parallel m))$ | 512 bits | PRF-secure | BIP-32 master & child key derivation |
| **PBKDF2-HMAC-SHA512** | 2,048 iterated HMAC-SHA512 XOR folds | 512 bits | Stretched KDF (~11 extra bits) | BIP-39 mnemonic → master seed |

---

## 2. Attacking a Hash Function vs. Recovering a Private Key

This distinction is frequently misunderstood in popular commentary:

1. **Inverting `HASH160` reveals a *public key* $Q$, NOT a *private key* $d$ (`[PROVEN]`):**
   - For an unspent `P2PKH` or `P2WPKH` address, breaking `RIPEMD-160(SHA-256(Q))` only gives the attacker $Q = dG$.
   - The attacker must **still solve ECDLP** on `secp256k1` to recover $d$ and forge a valid ECDSA or Schnorr signature!
2. **Breaking `SHA-256` Proof-of-Work does NOT steal anyone's coins (`[PROVEN]`):**
   - Even a hypothetical mining shortcut compromises block ordering / double-spend resistance, not private-key ownership.
3. **Why Double SHA-256 (`HASH256`) Exists:**
   - Standard Merkle–Damgård `SHA-256` is vulnerable to **length-extension attacks** (computing `H(m || pad || m2)` from `H(m)` without knowing `m`). Applying a second `SHA-256` pass closes length extension completely.

---

## 3. Empirical Avalanche Verification
In `experiments/hash_security_lab.py`, flipping a single bit in a synthetic input changes **~128 out of 256 bits** (`~50%`) of the `SHA-256` output independently across random trials—destroying the gradient smoothness required by neural-network optimization.
