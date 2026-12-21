# 12 — 12-Word vs. 24-Word Recovery Phrase Comparison

A rigorous mathematical and operational comparison of the two dominant BIP-39 mnemonic lengths.

---

## 1. Complete Side-by-Side Matrix

| Property | 12-Word Mnemonic | 24-Word Mnemonic | Mathematical Ratio / Impact |
| :--- | :---: | :---: | :--- |
| **Entropy ($\text{ENT}$)** | 128 bits | 256 bits | 2× bit length |
| **Checksum ($\text{CS} = \text{ENT}/32$)** | 4 bits | 8 bits | 16× lower random typo false-pass rate |
| **Encoded Bit Length ($\text{ENT} + \text{CS}$)** | 132 bits | 264 bits | 2× bit length |
| **Valid Entropy Values** | $2^{128} \approx 3.40 \times 10^{38}$ | $2^{256} \approx 1.16 \times 10^{77}$ | $2^{128}\times$ larger space |
| **Total Word Strings ($2048^{\text{MS}}$)** | $2^{132} \approx 5.44 \times 10^{39}$ | $2^{264} \approx 2.96 \times 10^{79}$ | Includes invalid-checksum strings |
| **Valid Checksum Rate ($2^{-\text{CS}}$)** | $1/16$ (`6.25%`) | $1/256$ (`0.39%`) | Error detection only (0 extra secret bits) |
| **PBKDF2 Output Seed** | 512 bits | 512 bits | Identical BIP-32 input length |
| **Target `secp256k1` Key Security** | ~128-bit (curve-limited) | ~128-bit (curve-limited) | **Bottlenecked by `secp256k1` Pollard's rho classically** |
| **Classical Brute-Force (at $10^{12}$ / sec)** | $1.08 \times 10^{19}$ yrs | $3.67 \times 10^{57}$ yrs | Both exceed Universe age ($1.38 \times 10^{10}$ yrs) |
| **Quantum Grover Preimage (Sequential)** | $\sim 2^{64}$ PBKDF2 calls | $\sim 2^{128}$ PBKDF2 calls | **24-word retains full 128-bit PQ margin** |
| **Multi-Target Attack (1 billion users)** | $128 - 30 = 98$ bits | $256 - 30 = 226$ bits | 24-word immune to birthday/multi-target thinning |

---

## 2. The Subtle Classical vs. Post-Quantum Trade-Off

1. **Classically, 12-word and 24-word phrases hit the same `secp256k1` ceiling (`[PROVEN]`):** Because Bitcoin's elliptic-curve private keys live in a prime-order group of size $n \approx 2^{256}$, Pollard's rho attacks a single exposed `secp256k1` public key in $\sim 2^{128}$ operations—matching the 128-bit entropy of a 12-word phrase.
2. **Under Quantum Grover Search, 24-word pulls decisively ahead (`[THEORETICAL]`):**
   - A 12-word phrase drops from 128 bits to **64 bits of sequential Grover complexity** ($2^{64}$ serial evaluations of 2,048-round `PBKDF2-HMAC-SHA512`). While still hugely expensive today due to serial gate depth and QEC overhead, 64 bits does not meet NIST's post-quantum 128-bit target.
   - A 24-word phrase drops from 256 bits to **128 bits of sequential Grover complexity**—remaining permanently outside foreseeable physical attack bounds.
3. **Human Backup & Operational Risk:** A 24-word backup doubles physical transcription errors, steel-plate stamping effort, and loss probability if partially damaged. When using 12 words, adding a high-entropy optional BIP-39 passphrase closes much of the multi-target gap without doubling the base word backup.
