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
