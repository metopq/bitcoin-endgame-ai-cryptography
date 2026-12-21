"""
Experiment 5: Pure-Python Educational Quantum Statevector Simulator.

Implements qubits, Hadamard/X/Z/CNOT gates, superposition, Bell-state entanglement,
exact 3-qubit Grover statevector simulation, and Shor modular period-finding analog (N=15).
Explicitly compares toy simulation scale (3 qubits) against Bitcoin secp256k1 (~1,200-1,450 logical qubits).
"""

from __future__ import annotations

import cmath
import math
from typing import Dict, List, Tuple

StateVec = List[complex]
INV_SQRT2 = 1.0 / math.sqrt(2.0)


def init_zero_state(num_qubits: int) -> StateVec:
    if not (1 <= num_qubits <= 6):
        raise ValueError("Educational statevector simulator supports 1..6 qubits.")
    vec = [0j] * (1 << num_qubits)
    vec[0] = 1.0 + 0j
    return vec


def apply_single_qubit_gate(
    state: StateVec, target: int, num_qubits: int, gate: Tuple[Tuple[complex, complex], Tuple[complex, complex]]
) -> StateVec:
    out = state[:]
    stride = 1 << target
    for i in range(0, len(state), stride * 2):
        for j in range(stride):
            idx0 = i + j
            idx1 = idx0 + stride
            a0, a1 = state[idx0], state[idx1]
            out[idx0] = gate[0][0] * a0 + gate[0][1] * a1
            out[idx1] = gate[1][0] * a0 + gate[1][1] * a1
    return out


def hadamard(state: StateVec, target: int, num_qubits: int) -> StateVec:
    H = ((INV_SQRT2, INV_SQRT2), (INV_SQRT2, -INV_SQRT2))
    return apply_single_qubit_gate(state, target, num_qubits, H)


def pauli_x(state: StateVec, target: int, num_qubits: int) -> StateVec:
    X = ((0, 1), (1, 0))
    return apply_single_qubit_gate(state, target, num_qubits, X)


def pauli_z(state: StateVec, target: int, num_qubits: int) -> StateVec:
    Z = ((1, 0), (0, -1))
    return apply_single_qubit_gate(state, target, num_qubits, Z)


def cnot(state: StateVec, control: int, target: int) -> StateVec:
    out = state[:]
    c_mask = 1 << control
    t_mask = 1 << target
    for idx in range(len(state)):
        if (idx & c_mask) and not (idx & t_mask):
            partner = idx ^ t_mask
            out[idx], out[partner] = state[partner], state[idx]
    return out


def probabilities(state: StateVec) -> List[float]:
    return [abs(amp) ** 2 for amp in state]


def simulate_bell_state() -> Dict[str, float]:
    """Create |Phi+> = (|00> + |11>) / sqrt(2)."""
    s = init_zero_state(2)
    s = hadamard(s, 0, 2)
    s = cnot(s, 0, 1)
    probs = probabilities(s)
    return {f"{i:02b}": round(p, 6) for i, p in enumerate(probs)}


def simulate_grover_3qubit(target_index: int = 5) -> Dict[str, object]:
    """Exact 3-qubit Grover statevector simulation (N=8, optimal iterations k*=2)."""
    if not (0 <= target_index < 8):
        raise ValueError("target_index must be in 0..7.")
    n_qubits = 3
    dim = 1 << n_qubits
    s = init_zero_state(n_qubits)
    for q in range(n_qubits):
        s = hadamard(s, q, n_qubits)

    for _ in range(2):
        # Phase oracle: flip sign of target state
        s[target_index] = -s[target_index]
        # Diffusion operator: 2|mean> - |s>
        mean = sum(s) / dim
        s = [2.0 * mean - amp for amp in s]

    probs = probabilities(s)
    return {
        "n_qubits": n_qubits,
        "target_state": f"{target_index:03b}",
        "target_probability": round(probs[target_index], 6),
        "all_probabilities": {f"{i:03b}": round(p, 6) for i, p in enumerate(probs)},
        "normalization_sum": round(sum(probs), 8),
        "note": "Toy 3-qubit simulation vs. ~1,200-1,450 logical qubits estimated for secp256k1 (Mar 2026).",
    }


def shor_period_demo(n: int = 15, a: int = 7) -> Dict[str, int]:
    """Demonstrate Shor's modular period-finding & GCD post-processing on N=15."""
    val = a % n
    r = 1
    while val != 1:
        val = (val * a) % n
        r += 1
    half = pow(a, r // 2, n)
    p = math.gcd(half - 1, n)
    q = math.gcd(half + 1, n)
    return {"N": n, "base_a": a, "period_r": r, "factor_p": p, "factor_q": q}


def run_demo() -> Dict[str, object]:
    # Superposition single qubit check
    sup = probabilities(hadamard(init_zero_state(1), 0, 1))
    return {
        "superposition_1q": {"0": round(sup[0], 6), "1": round(sup[1], 6)},
        "bell_entanglement_phi_plus": simulate_bell_state(),
        "grover_3qubit": simulate_grover_3qubit(target_index=5),
        "shor_small_n_analog": shor_period_demo(15, 7),
        "scale_note": "Educational 1-3 qubit simulator; Bitcoin secp256k1 needs ~1,200-1,450+ fault-tolerant logical qubits.",
    }
