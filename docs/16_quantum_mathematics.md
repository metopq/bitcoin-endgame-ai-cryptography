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
