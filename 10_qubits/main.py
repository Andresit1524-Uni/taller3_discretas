from math import sqrt

import numpy as np

HALF_SQRT_2 = 1 / sqrt(2)


class Qubit:
    """Representa un cubit"""

    ZERO = np.array([1, 0])
    ONE = np.array([0, 1])

    val: np.ndarray[complex]

    def __init__(self, val: np.ndarray):
        self.val = np.linalg.norm(val)


def hadamard(q: Qubit) -> Qubit:
    """Emula la compuerta de Hadamard (H)"""
    HAMMARD = HALF_SQRT_2 * np.array([[1, 1], [1, -1]])
    return HAMMARD @ q


def pauli_x(q: Qubit) -> Qubit:
    """Emula la compuerta Pauli-X (NOT cuántico)"""
    X = np.array([[0, 1], [1, 0]])
    return X @ q


def pauli_z(q: Qubit) -> Qubit:
    """Emula la compuerta Pauli-Z (cambio de fase)"""
    Z = np.array([[1, 0], [0, -1]])
    return Z @ q


def measure(q: Qubit) -> Qubit:
    """
    Mide un qubit representado por un vector de estado de 2 elementos complejos.
    Retorna el vector colapsado.
    """

    probabilidades = np.abs(q) ** 2
    resultado = np.random.choice([0, 1], p=probabilidades)
    colapsed = Qubit.ZERO if resultado == 0 else Qubit.ONE

    return colapsed
