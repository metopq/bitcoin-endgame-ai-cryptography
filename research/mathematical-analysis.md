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


---

# 13 — Search-Space Mathematics & Thermodynamic Limits

**Core Distinction (`[PROVEN]`):** Always separate the **total syntactically expressible mnemonic strings** ($2048^{\text{MS}}$) from the **cryptographically valid entropy values** ($2^{\text{ENT}}$):

| Mnemonic Size | Total Word Combinations ($2048^{\text{MS}}$) | Valid Checksum Strings ($2^{\text{ENT}}$) | Ratio (Rejected by Checksum) |
| :--- | :---: | :---: | :---: |
| **12 words** | $2^{132} \approx 5.44 \times 10^{39}$ | $2^{128} \approx 3.40 \times 10^{38}$ | `15 / 16` (`93.75%` invalid) |
| **24 words** | $2^{264} \approx 2.96 \times 10^{79}$ | $2^{256} \approx 1.16 \times 10^{77}$ | `255 / 256` (`99.61%` invalid) |

An attacker **never** wastes compute testing invalid-checksum word lists; they enumerate raw entropy $E \in \{0, 1\}^{\text{ENT}}$ directly.

---

## 1. Hypothetical Classical Exhaustion Times (Exact Math)

Expected exhaustive-search time across $100\%$ of the entropy space (divide by 2 for 50% median success) at constant rate $R$ guesses/second:

$$T_{\text{years}}(b, R) = \frac{2^b}{R \cdot 365.25 \cdot 86400}$$

| Guessing Rate ($R$) | 32-bit Broken PRNG (`Milk Sad`) | 64-bit (`Grover(128)`) | 128-bit (`12-word`) | 256-bit (`24-word`) |
| :--- | :---: | :---: | :---: | :---: |
| $10^6$ / sec (1 CPU core) | **1.19 hours** | $5.85 \times 10^5$ yrs | $1.08 \times 10^{25}$ yrs | $3.67 \times 10^{63}$ yrs |
| $10^9$ / sec (1 modern GPU) | **4.29 sec** | 584.5 yrs | $1.08 \times 10^{22}$ yrs | $3.67 \times 10^{60}$ yrs |
| $10^{12}$ / sec (GPU cluster) | **0.004 sec** | 0.58 yrs | $1.08 \times 10^{19}$ yrs | $3.67 \times 10^{57}$ yrs |
| $10^{18}$ / sec (hypothetical exascale) | instantaneous | 18.4 sec | $1.08 \times 10^{13}$ yrs | $3.67 \times 10^{51}$ yrs |
| $10^{21}$ / sec (Bitcoin network scale) | instantaneous | 0.018 sec | $1.08 \times 10^{10}$ yrs | $3.67 \times 10^{48}$ yrs |

*(Universe age $\approx 1.38 \times 10^{10}$ years. Even at $10^{21}$ guesses/sec—comparable to total global SHA-256 mining hash rate, which cannot even run PBKDF2-HMAC-SHA512 at that speed—exhausting 128 bits takes nearly an entire universe lifetime, and 256 bits takes $10^{38}\times$ the age of the universe.)*

---

## 2. Logarithmic Visualization

![Classical Brute-Force Exhaustion Time Across Keyspace Sizes](../figures/search_space_log_timescale.png)

*Generated reproducibly from `experiments/search_space_calculator.py`.*

---

## 3. Thermodynamic Lower Bound (Landauer's Principle)

By Landauer's principle, erasing 1 bit of information at ambient temperature $T$ dissipates at least:

$$E_{\min} = k_B T \ln 2$$

At the cosmic microwave background temperature ($T = 2.725\,\text{K}$), $E_{\min} \approx 2.61 \times 10^{-23}\,\text{J/bit}$. Searching half of a 256-bit keyspace ($2^{255}$ irreversible bit flips) requires $\ge 1.51 \times 10^{54}\,\text{J}$—equivalent to **$\sim 1.25 \times 10^{20}$ years of the Sun's entire total luminosity** ($3.828 \times 10^{26}\,\text{W}$).

*(Computed directly in `experiments/bip39_entropy_audit.py`.)*

---

## 4. Why Entropy Quality Beats Raw Word Count
A 24-word mnemonic generated by a broken 32-bit PRNG (`CVE-2023-39910`, `std::mt19937`) still has **only 32 bits of actual search space** ($4.29 \times 10^9$ keys)—exhausted by a single GPU in **~4.3 seconds**. Mathematical keyspace size protects you **only** when the underlying entropy source is uniform and unpredictable.


---

# 14 — Elliptic-Curve Mathematics & Finite Fields (`secp256k1`)

This document derives the complete algebraic structure behind Bitcoin's public-key cryptography and validates every operation on small educational curves ($E(\mathbb{F}_{17})$ and $E(\mathbb{F}_{97})$) in [`experiments/toy_elliptic_curve.py`](../experiments/toy_elliptic_curve.py).

---

## 1. Finite Prime Fields $\mathbb{F}_p$

For a prime $p$, $\mathbb{F}_p = \{0, 1, \dots, p-1\}$ forms a finite field under addition and multiplication modulo $p$. Every nonzero element $a \in \mathbb{F}_p^*$ has a unique multiplicative inverse $a^{-1} \bmod p$, computed via the Extended Euclidean Algorithm (or Fermat's Little Theorem $a^{p-2} \bmod p$, or constant-time `safegcd` in `libsecp256k1`).

For Bitcoin's **`secp256k1`**:
$$p = 2^{256} - 2^{32} - 977$$
This special generalized Mersenne form accelerates modular reduction in hardware/software implementations.

---

## 2. Short Weierstrass Elliptic Curve Group Law

Over $\mathbb{F}_p$ ($\text{char} \ne 2, 3$), a short Weierstrass curve is defined as:

$$E(\mathbb{F}_p) = \{(x, y) \in \mathbb{F}_p^2 : y^2 \equiv x^3 + ax + b \pmod{p}\} \cup \{\mathcal{O}\}$$

with non-singularity discriminant $\Delta = -16(4a^3 + 27b^2) \not\equiv 0 \pmod{p}$. For `secp256k1`, $a = 0, b = 7$, so $\Delta = -16(27 \cdot 49) \not\equiv 0 \pmod p$.

### Identity & Negation
- Point at infinity $\mathcal{O}$ acts as the additive identity: $P + \mathcal{O} = \mathcal{O} + P = P$.
- Additive inverse: $-(x, y) = (x, (-y) \bmod p)$.

### Point Addition ($P \ne Q$, $x_1 \ne x_2$)
$$\lambda = \frac{y_2 - y_1}{x_2 - x_1} \pmod{p}$$
$$x_3 = (\lambda^2 - x_1 - x_2) \pmod{p}, \qquad y_3 = (\lambda(x_1 - x_3) - y_1) \pmod{p}$$

### Point Doubling ($P = Q$, $y_1 \ne 0$)
$$\lambda = \frac{3x_1^2 + a}{2y_1} \pmod{p}$$
$$x_3 = (\lambda^2 - 2x_1) \pmod{p}, \qquad y_3 = (\lambda(x_1 - x_3) - y_1) \pmod{p}$$

---

## 3. Scalar Multiplication & Private-Key Range

Given generator point $G \in E(\mathbb{F}_p)$ of prime order $n$ (so $n \cdot G = \mathcal{O}$, cofactor $h = |E(\mathbb{F}_p)| / n = 1$):
- **Valid private key:** $d \in [1, n - 1]$ (`0` and `n` yield $\mathcal{O}$ and are invalid).
- **Public key derivation:** $Q = d \cdot G = \underbrace{G + G + \dots + G}_{d \text{ times}}$, computed in $O(\log n)$ operations via double-and-add (or constant-time signed-comb tables in `libsecp256k1`).
- **Elliptic Curve Discrete Logarithm Problem (ECDLP):** Given $(p, a, b, G, n, Q)$, recover $d$.

---

## 4. Worked Educational Visualization: $E(\mathbb{F}_{97}): y^2 \equiv x^3 + 7 \pmod{97}$

![Educational Finite-Field Elliptic Curve mod 97](../figures/toy_ecc_point_addition.png)

Because $x^3 + 7 \pmod{97}$ wraps discretely across $\mathbb{F}_{97}$, the curve forms a symmetric cloud of points reflected across $y = p/2$ ($y$ and $97 - y$) rather than a smooth real-valued curve. That geometric scrambling is what destroys locality for gradient-based AI attacks.

Run the complete interactive small-curve verification (including group order, cyclic subgroup orbit, point addition, doubling, and toy ECDLP recovery):

```bash
python3 experiments/toy_elliptic_curve.py
```


---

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


---

# 16 — Quantum Mathematics: Shor's, Grover's & QEC Complexity

This report derives the mathematical mechanics of the two foundational quantum algorithms affecting Bitcoin and compares their asymptotic and fault-tolerant impact across every primitive.

---

## 1. Shor's Algorithm for `secp256k1` ECDLP (`[THEORETICAL]`)

Given generator $G$ and public key $Q = dG$ in a cyclic elliptic-curve group of prime order $n$, Shor's algorithm reduces ECDLP to the **Abelian Hidden Subgroup Problem** on $\mathbb{Z}_n \times \mathbb{Z}_n$:

1. Define the periodic quantum oracle:
   $$f(a, b) = a \cdot G + b \cdot Q = (a + b d) \cdot G$$
2. Prepare a uniform superposition over $(a, b) \in \mathbb{Z}_n \times \mathbb{Z}_n$ and evaluate $f$ into an output register:
   $$\frac{1}{n} \sum_{a,b=0}^{n-1} |a\rangle |b\rangle |(a + bd)G\rangle$$
3. Measuring the output register collapses the input registers onto pairs satisfying $a + bd \equiv c \pmod n$.
4. Apply the 2D **Quantum Fourier Transform ($\text{QFT}_n \otimes \text{QFT}_n$)** and measure $(x, y)$. Non-zero amplitudes concentrate exclusively on pairs where:
   $$y \equiv d \cdot x \pmod{n} \implies d \equiv y \cdot x^{-1} \pmod{n}$$
5. **Polynomial Complexity:** $O((\log n)^3)$ gates and $O(\log n)$ logical qubits—yielding an **exponential speedup** over classical Pollard's rho ($O(\sqrt{n}) \approx 2^{128}$).

*Verified March 2026 resource estimate (Babbush, Zalcman, Gidney et al., `ePrint 2026/625`):* **≤1,200–1,450 logical qubits**, **≤70M–90M Toffoli gates**, **<500,000 physical qubits** at $10^{-3}$ gate error.

---

## 2. Grover's Algorithm (Amplitude Amplification) (`[THEORETICAL]`)

For an unstructured black-box predicate $f : \{0, 1\}^b \to \{0, 1\}$ with a unique marked item ($N = 2^b$):

1. Define the geometric rotation angle:
   $$\theta = \arcsin\!\left(\frac{1}{\sqrt{N}}\right) \approx \frac{1}{\sqrt{N}}$$
2. Each Grover iteration $G = D O_f$ (oracle phase flip followed by diffusion inversion about the mean) rotates the state vector by $2\theta$ toward the marked target $|w\rangle$.
3. After $k$ iterations, measurement success probability is:
   $$P(k) = \sin^2\!\big((2k + 1)\theta\big)$$
4. Optimal iteration count maximizing $P(k) \approx 1$:
   $$k^* = \left\lfloor \frac{\pi}{4} \sqrt{N} \right\rfloor = \Theta(2^{b/2})$$

![Grover Amplitude Amplification Probability Curve](../figures/grover_amplitude_amplification.png)

*Critical Constraint:* Grover iterations are **strictly sequential**. Splitting a search across $d$ independent quantum computers yields only a $\sqrt{d}$ speedup—unlike classical mining ASICs, which scale linearly ($d\times$).

---

## 3. Quantum Error Correction (QEC) Overhead

Real physical qubits suffer decoherence and gate errors ($p_{\text{phys}} \sim 10^{-3}$). Under a distance-$d$ **surface code**, the logical error rate suppresses exponentially below threshold:
$$p_L \approx 0.1 \left(\frac{p_{\text{phys}}}{p_{\text{th}}}\right)^{(d+1)/2}$$
requiring $2d^2 - 1$ physical qubits per logical qubit (plus **magic state distillation or cultivation** factories to implement non-Clifford $T$ / Toffoli gates). Google Willow (Oct 2026, *Science*) demonstrated a $2.14 \pm 0.02$ suppression factor and $10^{-4}$ cultivated T-state error—still **1,000×–2,000× noisier** than Gidney's $10^{-7}$ cultivated attack assumption.

---

## 4. Comparative Quantum Impact Across Bitcoin Components

| Component | Algorithm | Complexity Drop | Practical Threat | Post-Quantum Status |
| :--- | :--- | :--- | :--- | :--- |
| **`secp256k1` / ECDSA / Schnorr** | Shor's Algorithm | $2^{128} \to \text{poly}(256)$ | **CRITICAL (when CRQC arrives)** | **Broken** (migrate to FIPS 204/205/206 or `SHRINCS`) |
| **Exposed Private Keys (`P2PK`/`P2TR`)** | Shor's Algorithm | Offline unbounded window | **HIGH long-exposure risk** | Protect via `BIP-360` (`P2MR`) + PQC opcode |
| **SHA-256 (Mining / Preimage)** | Grover's Algorithm | $2^{256} \to 2^{128}$ sequential | **NEGLIGIBLE** | **Safe** (128-bit PQ margin + massive QEC depth) |
| **BIP-39 12-Word Seed** | Grover's Algorithm | $2^{128} \to 2^{64}$ serial PBKDF2 | **LOW** (serial depth) | Below NIST 128-bit PQ target |
| **BIP-39 24-Word Seed** | Grover's Algorithm | $2^{256} \to 2^{128}$ serial PBKDF2 | **NONE** | **Safe** (full 128-bit PQ margin) |

![Signature Size Bloat Log Scale](../figures/pqc_signature_size_log.png)


---

# 17 — AI-Assisted Cryptanalysis & Formal Verification Deep Dive

A focused scientific assessment of whether AI accelerates six distinct cryptographic disciplines, separating **proven engineering breakthroughs** from **unproven primitive attacks**.

---

## 1. Capability Matrix Across Six Disciplines

| Discipline | Epistemic Status | Verified Scientific Experiments (2019–2026) | Impact on Bitcoin |
| :--- | :---: | :--- | :--- |
| **1. Mathematical Discovery** | `[PROVEN]` *(bounded domains)* | DeepMind **FunSearch** (*Nature* Dec 2023: cap set $n=8$ from 496→512); **AlphaEvolve** (May 2025: 48-mult $4\times 4$ complex matrix multiply, beating Strassen 1969). | Can optimize **constant factors** in circuits/lattices; zero sub-exponential ECDLP discovery. |
| **2. Automated Theorem Proving** | `[PROVEN]` | DeepMind **AlphaProof** (IMO 2024: 28/42 silver medal in Lean 4; *Nature* Nov 2025). | **Net Defensive Win:** Enables machine-checked formal verification of `libsecp256k1` and PQC code. |
| **3. Cryptographic Code Analysis** | `[PROVEN]` *(Active)* | Google **Big Sleep** (`CVE-2025-6965`, SQLite CVSS 7.2); **DARPA AIxCC** (Aug 2025: 18 real OSS bugs); OpenAI **Aardvark / Codex Security** (92% recall); Anthropic **Claude Mythos Preview** (5,087 OSS disclosures by Nov 2026). | **Highest Active Threat & Defense:** Exposes memory-safety and logic bugs in wallets, PSBT parsers, and C/C++ deps. |
| **4. Primitive Weakness Identification** | `[DEMONSTRATED]` *(weak/reduced)* | Gohr (2019, 11-rd Speck32/64); Meta **SALSA/VERDE** (sparse-secret LWE); **Claude Mythos Preview** (Jul 2026: `HAWK-256` automorphism $2^{64} \to 2^{38}$; 7-rd AES-128 "Möbius Bridge"). | **Zero breaks** of full-round `SHA-256`, full AES-128, `ML-DSA`, or `secp256k1`. |
| **5. RNG / Entropy Analysis** | `[DEMONSTRATED]` | Statistical ML tests and agentic static auditing detect non-CSPRNG calls (`std::mt19937`, `Math.random()`), truncation masks (`& 0xFF`), and nonce bias. | Strong defensive tool against `Milk Sad` (`CVE-2023-39910`) and `Randstorm`-class bugs. |
| **6. Implementation Auditing & SCA** | `[DEMONSTRATED]` | **EM-X-DL** (Danial et al., [arXiv:2011.06139](https://arxiv.org/abs/2011.06139)): cross-device deep learning EM side-channel recovery in **< 20 traces**. | Raises physical-access risk for non-constant-time hardware wallets lacking scalar blinding. |

---

## 2. Why AI Excels at Implementation Bugs but Stalls on Full-Round Math

- **Code & Proofs Are Structured Symbolic Languages:** Buffer overflows, integer truncation, unseeded PRNGs, and Lean 4 proof tactics exhibit strong compositional structure and automated binary verification signals (crashes, sanitizers, proof checkers).
- **Modern Cryptographic Primitives Are Engineered Against Local Correlation:** Full 64-round `SHA-256` and prime-order `secp256k1` explicitly destroy smooth gradient signals and local statistical biases—rendering standard neural optimization indistinguishable from random guessing.


---

# 18 — Mathematical & Academic References

All standards, peer-reviewed papers, and official repositories supporting the mathematical derivations and reproducible Python experiments in this repository.

---

## Standards & Official Specifications
- **BIP-32 (HD Wallets, 2012-02-11):** `https://github.com/bitcoin/bips/blob/master/bip-0032.mediawiki`
- **BIP-39 (Mnemonic Code, 2013-09-10):** `https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki`
- **BIP-44 (Multi-Account Hierarchy, 2014-04-24):** `https://github.com/bitcoin/bips/blob/master/bip-0044.mediawiki`
- **BIP-340 (Schnorr Signatures, 2020-01-19):** `https://raw.githubusercontent.com/bitcoin/bips/master/bip-0340.mediawiki`
- **BIP-341 (Taproot, 2020-01-19):** `https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki`
- **BIP-360 (`P2MR`, v0.13.0, Dec 2026):** `https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki`
- **BIP-361 (Post-Quantum Migration & Legacy Sunset, 2026):** `https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki`
- **`libsecp256k1` (`v0.7.1`):** `https://github.com/bitcoin-core/secp256k1`
- **`trezor/python-mnemonic`:** `https://github.com/trezor/python-mnemonic/blob/master/src/mnemonic/mnemonic.py`
- **NIST FIPS 203 / 204 / 205 (Aug 13, 2024):** `https://csrc.nist.gov/projects/post-quantum-cryptography`
- **NIST IR 8545 (`HQC`, Mar 11, 2025):** `https://csrc.nist.gov/news/2025/hqc-announced-as-a-4th-round-selection`

## Quantum Algorithms & Resource Estimates
- Roetteler, Naehrig, Svore, Lauter (ASIACRYPT 2017): `https://arxiv.org/html/1706.06752v3`
- Häner, Jaques, Naehrig, Roetteler, Soeken (PQCrypto 2020): `https://arxiv.org/html/2001.09580v1`
- Gidney & Ekerå (*Quantum* 5, 433, 2021): `https://quantum-journal.org/papers/q-2021-04-15-433/`
- Webber et al. (*AVS Quantum Sci.* 4, 013801, 2022): `https://pubs.aip.org/avs/aqs/article-abstract/4/1/013801/2835275`
- Craig Gidney (May 2025, `arXiv:2505.15917`): `https://arxiv.org/abs/2505.15917`
- Amy et al. (SAC 2016, `arXiv:1603.09383`): `https://arxiv.org/html/1603.09383`
- Aggarwal et al. (*Ledger* Vol. 3, 2018, `arXiv:1710.10377`): `https://arxiv.org/abs/1710.10377`
- Pont et al. (Oct 2024, `arXiv:2410.16965`): `https://arxiv.org/abs/2410.16965`
- Chaincode Labs (May 2025): `https://chaincode.com/bitcoin-post-quantum.pdf`
- Google Quantum AI — Willow Magic State Cultivation (Oct 15, 2026): `https://blog.google/innovation-and-ai/models-and-research/quantum-computing/magic-state-cultivation-quantum-computing/`

## AI Cryptanalysis, Theorem Proving & Auditing
- Gohr (CRYPTO 2019, Speck32/64): `https://www.researchgate.net/publication/335074340_Improving_Attacks_on_Round-Reduced_Speck3264_Using_Deep_Learning`
- Benamira et al. (EUROCRYPT 2021): `https://www.researchgate.net/publication/352423195_A_Deeper_Look_at_Machine_Learning-Based_Cryptanalysis`
- Gohr, Leander, Neumann (`ePrint 2022/1521`): `https://eprint.iacr.org/2022/1521`
- Meta AI SALSA (`arXiv:2207.04785`) & VERDE (NeurIPS 2023): `https://arxiv.org/html/2207.04785v2`
- Anthropic Claude Mythos Preview (Jul 28, 2026): `https://www.anthropic.com/research/discovering-cryptographic-weaknesses`
- DeepMind FunSearch (Dec 2023): `https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/`
- DeepMind AlphaProof (Jul 2024): `https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/`
- DeepMind AlphaEvolve (May 2025 / May 2026): `https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/`
- Danial et al. (`EM-X-DL`, Nov 2020): `https://arxiv.org/abs/2011.06139`
