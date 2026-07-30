from math import sqrt

import numpy as np

HALF_SQRT_2 = 1 / sqrt(2)


class Qubit:
    """Representa un cubit como un vector de estado de 2 elementos."""

    def __init__(self, val: np.ndarray):
        val = np.array(val, dtype=complex)
        norm = np.linalg.norm(val)
        if norm > 0:
            self.val = val / norm
        else:
            self.val = val


# Cubits notables
Qubit.ONE = Qubit([0.0, 1.0])
Qubit.ZERO = Qubit([1.0, 0.0])


def hadamard(q: Qubit) -> Qubit:
    """Emula la compuerta de Hadamard (H)"""
    HAMMARD = HALF_SQRT_2 * np.array([[1, 1], [1, -1]], dtype=complex)
    return Qubit(HAMMARD @ q.val)


def pauli_x(q: Qubit) -> Qubit:
    """Emula la compuerta Pauli-X (NOT cuántico)"""
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    return Qubit(X @ q.val)


def pauli_z(q: Qubit) -> Qubit:
    """Emula la compuerta Pauli-Z (cambio de fase)"""
    Z = np.array([[1, 0], [0, -1]], dtype=complex)
    return Qubit(Z @ q.val)


def measure(q: Qubit, samples=1000) -> tuple[float, float]:
    """
    Mide un qubit representado por un vector de estado de 2 elementos complejos.
    Retorna las probabilidades de las mediciones [P_0, P_1].
    """

    probabilities = np.abs(q.val) ** 2
    sum = 0
    for _ in range(samples):
        sum += np.random.choice([0, 1], p=probabilities)
    one = sum / samples

    return 1 - one, one
