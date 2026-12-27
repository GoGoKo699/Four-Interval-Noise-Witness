"""Check the ordered bath moments of the shared-sign approximation."""

from itertools import product

import numpy as np

A = np.array([
    [0,          0.4 + 0.2j, -0.1 + 0.6j],
    [0.4 - 0.2j, 0.2,         0.3 - 0.4j],
    [-0.1 - 0.6j, 0.3 + 0.4j, -0.3],
])
B = (np.diag([1, 0, -1]), np.diag([0.25, -1, 0.75]))
D = len(A)
SIGNS = np.array(list(product((-1, 1), repeat=2 * D)))
TOL = 5e-12


def coefficients():
    """Index each Taylor coefficient by coupling and power of its own time."""
    quantum, classical = {}, {}
    for i, coupling in enumerate(B):
        c = coupling.astype(complex)
        for k in range(6):
            quantum[i, k] = c
            diagonal = np.diag(c).real
            columns = c - np.diag(diagonal)
            coordinates = np.vstack((columns.real, columns.imag))
            # Rows index shared sign vectors and columns index initial labels.
            classical[i, k] = diagonal + SIGNS @ coordinates
            c = 1j * (A @ c - c @ A) / (k + 1)
    return quantum, classical


def words(degree):
    """Each insertion contributes one degree plus its time power."""
    if degree == 0:
        yield ()
        return
    for k in range(degree):
        for i in range(len(B)):
            for rest in words(degree - k - 1):
                yield ((i, k),) + rest


def compare(word, quantum, classical):
    matrix = np.eye(D)
    # Keep one product per coupling to test independent signs as a control.
    factors = np.ones((len(B), len(SIGNS), D))
    for key in word:
        matrix = matrix @ quantum[key]
        factors[key[0]] *= classical[key]
    exact = np.trace(matrix) / D
    shared = factors.prod(axis=0).mean()
    # Average signs separately for each coupling, keeping the same bath label.
    independent = factors.mean(axis=1).prod(axis=0).mean()
    return np.abs([shared - exact, independent - exact])


def main():
    quantum, classical = coefficients()
    print(f"Bath dimension {D}, couplings {len(B)}, sign vectors {len(SIGNS)}")
    print("Degree   Words   Max shared error   Max independent error")
    errors = []
    for degree in range(1, 7):
        rows = [compare(word, quantum, classical) for word in words(degree)]
        if len(rows) != 2 * 3**(degree - 1):
            raise AssertionError("Incomplete word enumeration")
        shared, independent = np.max(rows, axis=0)
        print(f"{degree:>4}    {len(rows):>4}       {shared:.3e}           {independent:.3e}")
        errors.append((shared, independent))
    errors = np.array(errors)
    np.testing.assert_allclose(errors[:5, 0], 0, atol=TOL, rtol=0)
    np.testing.assert_allclose(errors[:3, 1], 0, atol=TOL, rtol=0)
    if not (errors[3, 1] > 1e-3 and errors[5, 0] > 1e-3):
        raise AssertionError("Expected mismatches at degrees four and six")
    print("Shared signs match through degree five. Independent signs fail at four.")


if __name__ == "__main__":
    main()
