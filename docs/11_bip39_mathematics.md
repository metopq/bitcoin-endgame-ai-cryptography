# 11 — Advanced BIP-39 Mathematics

**Official Specification:** [`bitcoin/bips/bip-0039.mediawiki`](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki)  
**Reference Implementation Verified:** [`trezor/python-mnemonic/src/mnemonic/mnemonic.py`](https://github.com/trezor/python-mnemonic/blob/master/src/mnemonic/mnemonic.py)  
**Epistemic Status:** `[PROVEN]` specification mathematics verified against official test vectors.

---

## 1. Fundamental Algebraic Formulas

BIP-39 maps a uniformly random entropy bitstring $E \in \{0, 1\}^{\text{ENT}}$ to a human-transcribable sequence of words from a fixed dictionary of size $W = 2048 = 2^{11}$:

$$\text{CS} = \frac{\text{ENT}}{32} \qquad\qquad \text{MS} = \frac{\text{ENT} + \text{CS}}{11}$$

| Parameter | Allowed Values | Formula Verification |
| :--- | :--- | :--- |
| Entropy Length ($\text{ENT}$) | $\{128, 160, 192, 224, 256\}$ bits | Multiples of 32 bits (`bytes_len ∈ {16, 20, 24, 28, 32}`) |
| Checksum Length ($\text{CS}$) | $\{4, 5, 6, 7, 8\}$ bits | Leading $\text{ENT}/32$ bits of $\text{SHA-256}(E)$ |
| Total Encoded Bits ($\text{ENT} + \text{CS}$) | $\{132, 165, 198, 231, 264\}$ bits | $\text{ENT} \cdot \frac{33}{32}$; always divisible by $11$ |
| Mnemonic Word Count ($\text{MS}$) | $\{12, 15, 18, 21, 24\}$ words | $\text{MS} = \frac{\text{ENT} \cdot 33}{32 \cdot 11} = \frac{3 \cdot \text{ENT}}{32}$ |

### Verified 12-Word & 24-Word Configurations
- **12-word phrase:** $\text{ENT} = 128$ bits, $\text{CS} = 128/32 = 4$ bits, $\text{ENT} + \text{CS} = 132$ bits, $\text{MS} = 132/11 = 12$ words.
- **24-word phrase:** $\text{ENT} = 256$ bits, $\text{CS} = 256/32 = 8$ bits, $\text{ENT} + \text{CS} = 264$ bits, $\text{MS} = 264/11 = 24$ words.

---

## 2. Step-by-Step Mathematical Pipeline

### Step 1: Entropy Generation
Draw $E$ from a cryptographically secure pseudorandom number generator (CSPRNG):
$$E \xleftarrow{\$} \{0, 1\}^{\text{ENT}}$$
Every historical BIP-39 compromise (e.g., `CVE-2023-39910` Milk Sad, `CVE-2023-31290` Trust Wallet) violated this uniformity assumption by collapsing the effective entropy distribution into a $2^{32}$ subset.

### Step 2: SHA-256 Checksum Computation
Compute the 256-bit digest $H = \text{SHA-256}(E)$ and extract its most-significant $\text{CS}$ bits:
$$C = \text{MSB}_{\text{CS}}\!\big(\text{SHA-256}(E)\big) \in \{0, 1\}^{\text{CS}}$$
Form the concatenated binary vector:
$$B = E \parallel C \in \{0, 1\}^{\text{ENT} + \text{CS}}$$

### Step 3: Eleven-Bit Word Indexing & 2048-Word Dictionary
Partition $B$ into $\text{MS}$ disjoint 11-bit chunks:
$$B = b_0 \parallel b_1 \parallel \dots \parallel b_{\text{MS}-1}, \qquad b_i \in \{0, 1\}^{11}$$
Interpret each 11-bit block as an unsigned big-endian integer index:
$$\text{idx}_i = \sum_{j=0}^{10} b_{i,j} \cdot 2^{10 - j} \in \{0, 1, \dots, 2047\}$$
Map $\text{idx}_i$ to word $w_i = D[\text{idx}_i]$ in the standardized English (or localized) 2,048-word dictionary $D$. The English wordlist is designed so the **first four characters uniquely identify every word**, minimizing transcription ambiguity.

### Step 4: Unicode Normalization (NFKD)
Before key stretching, both the space-joined mnemonic string $M$ and optional user passphrase $P$ undergo **UTF-8 NFKD** (Normalization Form Compatibility Decomposition):
$$\tilde{M} = \text{NFKD}(w_0 \parallel \text{" "} \parallel w_1 \parallel \dots \parallel w_{\text{MS}-1})$$
$$\tilde{S} = \text{NFKD}(\text{"mnemonic"} \parallel P)$$
NFKD ensures identical byte representations across operating systems and non-ASCII scripts (e.g., composed vs. decomposed accents or full-width ideographic spaces).

### Step 5: Seed Derivation via PBKDF2-HMAC-SHA512
Stretch $(\tilde{M}, \tilde{S})$ through **2,048 iterations** of `PBKDF2-HMAC-SHA512` to produce a 512-bit (64-byte) master binary seed:
$$\text{Seed} = \text{PBKDF2-HMAC-SHA512}\big(\text{password}=\tilde{M},\; \text{salt}=\tilde{S},\; c=2048,\; \text{dkLen}=64\big)$$

Crucially, **any passphrase $P$**—even an arbitrary string or typo—produces a valid, completely unrelated 512-bit seed because BIP-39 applies the checksum **only** to the mnemonic words $E$, never to the optional passphrase.

### Step 6: Wallet Derivation (BIP-32 & BIP-44)
Feed the 512-bit $\text{Seed}$ into BIP-32 master key generation:
$$I = \text{HMAC-SHA512}\big(\text{key}=\text{"Bitcoin seed"},\; \text{data}=\text{Seed}\big) = I_L \parallel I_R$$
- $k_m = \text{parse256}(I_L) \bmod n$ is the 256-bit master private key (invalid if $k_m = 0$ or $k_m \ge n$).
- $c_m = I_R$ is the 256-bit master chain code.
- Hierarchical child keys follow `m / purpose' / coin_type' / account' / change / address_index` (BIP-44: `44'`, BIP-49: `49'`, BIP-84: `84'`, BIP-86: `86'`).

---

## 3. Checksum Verification Security Property
A random permutation of 12 valid English dictionary words passes the 4-bit checksum with probability $2^{-4} = 1/16 = 6.25\%$. A random permutation of 24 words passes the 8-bit checksum with probability $2^{-8} = 1/256 \approx 0.3906\%$. **The checksum provides error detection, NOT cryptographic security**—it does not add extra entropy against an attacker who enumerates $E$ directly and computes $\text{SHA-256}(E)$.
