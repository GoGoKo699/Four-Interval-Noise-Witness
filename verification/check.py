"""Deterministic numerical checks for the four-interval common-cause test."""

from math import factorial

import numpy as np
import scipy
from scipy.linalg import block_diag, expm, schur

SEED = 20261227
ATOL = 5e-12
I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1.0, -1.0])
PAULIS = (I, X, Y, Z)
RX = expm(-1j * np.pi * X / 4)


def adj(a):
    return a.conj().swapaxes(-1, -2)


def conjugate(u, a):
    return u @ a @ adj(u)


def check(quantity, expected=0, tol=ATOL):
    np.testing.assert_allclose(quantity, expected, atol=tol, rtol=0, equal_nan=False)


def isometry(rng, rows, cols):
    a = rng.normal(size=(rows, cols)) + 1j * rng.normal(size=(rows, cols))
    q, r = np.linalg.qr(a)
    return q * (r.diagonal() / np.abs(r.diagonal()))


def hermitian(rng, n):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    h = a + adj(a)
    return h / np.linalg.norm(h, 2)


def observable(rng, s):
    h = hermitian(rng, s)
    h -= np.trace(h) * np.eye(s) / s
    return h / np.linalg.norm(h, 2)


def design(s):
    if s == 2:
        return PAULIS
    phase = np.diag(np.exp(2j * np.pi * np.arange(s) / s))
    return [np.roll(np.linalg.matrix_power(phase, k), j, axis=0)
            for j in range(s) for k in range(s)]


def direct(h, t, m, q):
    """Simulate every setting and both physical inputs independently."""
    s, d = len(m), len(h) // len(m)
    eye = np.eye(d)
    free = expm(-1j * t * h)
    readout = np.kron(m, eye)
    central = design(s)
    total = 0j
    for sign in (1, -1):
        initial = np.kron((np.eye(s) + sign * m) / s, eye / d)
        for pulse in central:
            state = conjugate(free, initial)
            for gate in (q, pulse, adj(q)):
                state = conjugate(np.kron(gate, eye), state)
                state = conjugate(free, state)
            total += sign * np.trace(state @ readout)
    contrast = total / (2 * len(central))
    check(contrast.imag)
    return contrast.real


def bath_part(a, s):
    d = len(a) // s
    return np.trace(a.reshape(s, d, s, d), axis1=0, axis2=2) / s


def transfer(h, t, m, q):
    s, d = len(m), len(h) // len(m)
    u = expm(-1j * t * h)
    half = u @ np.kron(q, np.eye(d)) @ u
    return bath_part(conjugate(half, np.kron(m, np.eye(d))), s)


def projected(h, t, m, q):
    f = transfer(h, t, m, q)
    g = transfer(h, -t, m, q)
    return np.vdot(g, f).real / len(f)


def coefficient(h, m, q, k):
    """Taylor coefficient of the transfer via nested commutators."""
    s, d = len(m), len(h) // len(m)
    gate = np.kron(q, np.eye(d))
    term = np.kron(m, np.eye(d))
    total = np.zeros_like(h, dtype=complex)

    def generator(a):
        return -1j * (h @ a - a @ h)

    for j in range(k + 1):
        other = conjugate(gate, term)
        for _ in range(k - j):
            other = generator(other)
        total += other / (factorial(j) * factorial(k - j))
        term = generator(term)
    return bath_part(total, s)


def test_closed_form(rng):
    cases = [(1, np.sqrt(2), np.pi / (3 * np.sqrt(3))),
             (0, 0, 1), (1, 0, 0.8), (0, 1, 0.8), (1, 1, 0)]
    cases.extend(rng.uniform(-2, 2, (48, 3)))
    errors = []
    for a, b, t in cases:
        h = a * np.kron(I, X) + b * np.kron(Z, Z)
        r = np.hypot(a, b)
        # np.sinc(x) = sin(pi*x)/(pi*x), including x = 0 by continuity.
        theory = -64 * a**2 * b**4 * np.cos(r*t)**2 * (t*np.sinc(r*t/np.pi))**6
        measured = direct(h, t, X, RX)
        check(direct(h, t, X, I))
        errors.append(abs(measured - theory))
        if len(errors) == 1:
            check(measured, -1)
            print(f"Peak contrast                {measured:+.12f}")
    check(max(errors))
    print(f"Closed form, {len(cases)} cases        max error {max(errors):.2e}")


def test_classical(rng):
    """Four fixed channels for each trajectory, including nonunital channels."""
    worst = 0.0
    for s in (2, 3, 4):
        for _ in range(4):
            m, q = observable(rng, s), isometry(rng, s, s)
            channels = [isometry(rng, 3*s, s).reshape(3, s, s) for _ in range(4)]
            central = design(s)
            contrast = 0j
            for sign in (1, -1):
                for pulse in central:
                    state = (np.eye(s) + sign * m) / s
                    for kraus, u in zip(channels, (q, pulse, adj(q), np.eye(s))):
                        state = conjugate(kraus, state).sum(axis=0)
                        state = conjugate(u, state)
                    contrast += sign * np.trace(m @ state)
            worst = max(worst, abs(contrast / (2 * len(central))))
    check(worst)
    print(f"Classical CPTP trajectories  max |W|   {worst:.2e}")


def test_controlled(rng):
    worst = 0.0
    for s, d in ((2, 3), (3, 4), (4, 2)):
        v = isometry(rng, d, d)
        h = sum(np.kron(hermitian(rng, s), np.outer(col, col.conj()))
                for col in v.T)
        for t in (0.17, 0.76, 2.4):
            m, q = observable(rng, s), isometry(rng, s, s)
            worst = max(worst, abs(direct(h, t, m, q)),
                        np.linalg.norm(transfer(h, t, m, q)))
    check(worst)
    print(f"Bath-controlled Hamiltonians max error {worst:.2e}")


def phase_law(windows):
    """Construct positive (weight, z1, z2, z3) atoms for three intervals."""
    d = len(windows[0][0])
    prefix = np.eye(d)
    relative = []
    for v, u in windows:
        relative.append(adj(prefix) @ adj(v) @ u @ prefix)
        prefix = v @ prefix
    w1, w2, w3 = relative
    t1, p = schur(w1, output="complex")
    t3, r = schur(w3, output="complex")
    overlap = adj(r) @ p
    rotated = adj(r) @ w2 @ p
    atoms = []
    for k, z3 in enumerate(t3.diagonal()):
        for i, z1 in enumerate(t1.diagonal()):
            x, y = overlap[k, i], rotated[k, i]
            mass = (abs(x)**2 + abs(y)**2) / (2*d)
            if mass == 0:
                continue
            mean = x.conjugate() * y / (d * mass)
            # Two equally weighted unit phases with arithmetic mean 'mean'.
            angle = np.arccos(np.clip(abs(mean), 0, 1))
            for sign in (-1, 1):
                z2 = np.exp(1j * (np.angle(mean) + sign * angle))
                atoms.append((mass/2, z1, z2, z3))
    atoms = np.array(atoms)
    if np.any(atoms[:, 0].real < 0):
        raise AssertionError("Negative atom weight")
    check(atoms[:, 0].sum(), 1)
    check(np.abs(atoms[:, 1:]), 1)
    return atoms[:, 0].real, [np.array([np.diag([1, z]) for z in column])
                              for column in atoms[:, 1:].T]


def test_three_windows(rng):
    # These ten conjugations span the real linear space of qubit unitary channels.
    pulses = [*PAULIS, *((I - 1j*p)/np.sqrt(2) for p in (X, Y, Z)),
              *((p + r)/np.sqrt(2) for p, r in ((X, Y), (X, Z), (Y, Z)))]
    channels = np.array([np.kron(u.conj(), u).ravel() for u in pulses])
    check(np.linalg.matrix_rank(channels), 10)
    worst = 0.0
    for d in (2, 3, 5):
        windows = [(isometry(rng, d, d), isometry(rng, d, d)) for _ in range(3)]
        weights, (a, b, c) = phase_law(windows)
        f, g, h = [block_diag(v, u) for v, u in windows]
        initial = np.array([np.kron(p, np.eye(d)/d) for p in PAULIS])
        for q in pulses:
            for r in pulses:
                joint = h @ np.kron(r, np.eye(d)) @ g @ np.kron(q, np.eye(d)) @ f
                output = conjugate(joint, initial).reshape(4, 2, d, 2, d)
                exact = np.trace(output, axis1=2, axis2=4)
                paths = c @ r @ b @ q @ a
                states = conjugate(paths[:, None], np.array(PAULIS))
                model = np.einsum("j,jpab->pab", weights, states)
                worst = max(worst, np.max(np.abs(exact - model)))
    check(worst)
    print(f"Three-window phase mixtures  max error {worst:.2e}")


def test_dimension(rng):
    worst = 0.0
    print("System  Bath  Order of F     Leading W coefficient     Relative error at t=0.004")
    for s, d in ((2, 2), (3, 2), (4, 3)):
        for k in (2, 3):
            # The k=3 interaction has a single bath coefficient.
            h = hermitian(rng, s*d) if k == 2 else (
                np.kron(np.eye(s), hermitian(rng, d)) +
                np.kron(hermitian(rng, s), hermitian(rng, d)))
            m, q = observable(rng, s), isometry(rng, s, s)
            for t in (0.27, 1.31):
                worst = max(worst, abs(direct(h, t, m, q) - projected(h, t, m, q)))
            for j in range(k):
                check(coefficient(h, m, q, j))
            fk = coefficient(h, m, q, k)
            leading = (-1)**k * np.vdot(fk, fk).real / d
            if abs(leading) < 1e-12:
                raise AssertionError("Degenerate Taylor coefficient in test data")
            ratios = np.array([projected(h, t, m, q) / (leading * t**(2*k))
                               for t in (0.008, 0.004)])
            check(ratios[1], 1, tol=0.01)
            check((4*ratios[1] - ratios[0]) / 3, 1, tol=2e-5)
            print(f"{s:>4}   {d:>4}   {k:>6}             {leading:+.7e}              "
                  f"{abs(ratios[1] - 1):.2e}")
    check(worst)
    print(f"Projection identity          max error {worst:.2e}")


def main():
    print(f"NumPy {np.__version__}   SciPy {scipy.__version__}   Seed {SEED}")
    rng = np.random.default_rng(SEED)
    test_closed_form(rng)
    test_classical(rng)
    test_controlled(rng)
    test_three_windows(rng)
    test_dimension(rng)
    print("All numerical checks passed.")


if __name__ == "__main__":
    main()
