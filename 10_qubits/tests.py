import numpy as np
from main import Qubit, hadamard, measure, pauli_x, pauli_z

TOLERANCE = 0.05


def test_qubit_initialization():
    q = Qubit([3, 4])
    # La norma de [3, 4] es 5, así que val debe ser [0.6, 0.8]
    assert np.allclose(q.val, np.array([0.6, 0.8]))


def test_pauli_x():
    # X |0> = |1>
    q_one = pauli_x(Qubit.ZERO)
    assert np.allclose(q_one.val, Qubit.ONE.val)


def test_pauli_z():
    # Z |1> = - |1>
    q_z = pauli_z(Qubit.ONE)
    assert np.allclose(q_z.val, -Qubit.ONE.val)


def test_hadamard():
    # H |0> = [1/sqrt(2), 1/sqrt(2)]
    q_h = hadamard(Qubit.ZERO)
    expected = (1 / np.sqrt(2)) * np.array([1, 1])
    assert np.allclose(q_h.val, expected)

    # H H |0> = |0>
    q_h = hadamard(hadamard(Qubit.ZERO))
    assert np.allclose(q_h.val, Qubit.ZERO.val)


def test_measure():
    # Cubit |0>
    p0, p1 = measure(Qubit.ZERO)
    assert np.isclose(p0, 1.0, atol=TOLERANCE)
    assert np.isclose(p1, 0.0, atol=TOLERANCE)

    # Cubit |1>
    p0, p1 = measure(Qubit.ONE)
    assert np.isclose(p0, 0.0, atol=TOLERANCE)
    assert np.isclose(p1, 1.0, atol=TOLERANCE)


if __name__ == "__main__":
    test_qubit_initialization()
    test_pauli_x()
    test_pauli_z()
    test_hadamard()
    test_measure()
    print("¡Todos los tests de 10_qubits pasaron exitosamente!")
