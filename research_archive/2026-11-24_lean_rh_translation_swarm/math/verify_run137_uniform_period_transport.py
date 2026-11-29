#!/usr/bin/env python3
"""Finite exact checks for RUN137's matrix transport.

This checks only the displayed algebraic identities after the period-ring
hypotheses are supplied.  It is not a period-ring model or a Lean replay.
"""

from itertools import product


def inv_mod(a, q):
    return pow(a, -1, q)


def mm(A, B, q):
    n = len(A)
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(n)) % q for j in range(n)) for i in range(n))


def smul(a, A, q):
    return tuple(tuple(a * x % q for x in row) for row in A)


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def det2(A, q):
    return (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % q


def inv2(A, q):
    d = det2(A, q)
    if d == 0:
        return None
    u = inv_mod(d, q)
    return ((A[1][1] * u % q, -A[0][1] * u % q), (-A[1][0] * u % q, A[0][0] * u % q))


def matrices2(q):
    return [((a, b), (c, d)) for a, b, c, d in product(range(q), repeat=4)]


def transport_and_orientation_checks():
    transport = 0
    orientation = 0
    for q in (2, 3):
        mats = matrices2(q)
        units = [(V, inv2(V, q)) for V in mats if inv2(V, q) is not None]
        # q_matrix = A C V implies q_matrix V^-1 = A C.
        for A in mats:
            for C in mats:
                for V, Vi in units:
                    qmat = mm(mm(A, C, q), V, q)
                    assert mm(qmat, Vi, q) == mm(A, C, q)
                    transport += 1
        # If QL=tau^h I, then (E^h Q V^-1)(V L)=(E tau)^h I.
        for Q, Qi in units:
            for V, Vi in units:
                for E, tau, h in product(range(1, q), range(1, q), range(4)):
                    tauh = pow(tau, h, q)
                    L = smul(tauh, Qi, q)
                    U = mm(smul(pow(E, h, q), Q, q), Vi, q)
                    Up = mm(V, L, q)
                    assert mm(U, Up, q) == smul(pow(E * tau, h, q), eye(2), q)
                    orientation += 1
    return transport, orientation


# F_9 = F_3[i]/(i^2+1), represented by a+b*i.  Conjugation is a-b*i.
def f9_add(x, y):
    return ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3)


def f9_mul(x, y):
    return ((x[0] * y[0] + 2 * x[1] * y[1]) % 3, (x[0] * y[1] + x[1] * y[0]) % 3)


def f9_neg(x):
    return (-x[0] % 3, -x[1] % 3)


def f9_conj(x):
    return (x[0], -x[1] % 3)


def f9_mm(A, B):
    return tuple(
        tuple(f9_add(f9_mul(A[i][0], B[0][j]), f9_mul(A[i][1], B[1][j])) for j in range(2))
        for i in range(2)
    )


def f9_map(A, f):
    return tuple(tuple(f(x) for x in row) for row in A)


def f9_det(A):
    return f9_add(f9_mul(A[0][0], A[1][1]), f9_neg(f9_mul(A[0][1], A[1][0])))


def semilinear_invariance_checks():
    els = list(product(range(3), repeat=2))
    zero = (0, 0)
    one = (1, 0)
    minus_one = (2, 0)
    R = ((one, zero), (zero, minus_one))
    mats = [((a, b), (c, d)) for a, b, c, d in product(els, repeat=4)]
    invariant_U = [U for U in mats if f9_det(U) != zero and f9_mm(R, f9_map(U, f9_conj)) == U]
    fixed_C = [C for C in mats if f9_map(C, f9_conj) == C]
    checked = 0
    for U in invariant_U:
        for C in fixed_C:
            for m in (lambda x: x, f9_conj):
                left = f9_mm(R, f9_map(f9_mm(f9_map(U, m), C), f9_conj))
                right = f9_mm(f9_map(U, m), C)
                assert left == right
                checked += 1
    # Demonstrate that fixedness of C is a real premise, not cosmetic.
    nonfixed_failures = 0
    for U in invariant_U[:8]:
        for C in mats:
            if f9_map(C, f9_conj) != C:
                left = f9_mm(R, f9_map(f9_mm(U, C), f9_conj))
                right = f9_mm(U, C)
                if left != right:
                    nonfixed_failures += 1
    assert nonfixed_failures > 0
    return checked, len(invariant_U), len(fixed_C), nonfixed_failures


if __name__ == "__main__":
    t, o = transport_and_orientation_checks()
    s, u, c, bad = semilinear_invariance_checks()
    print(f"radius_b0_transport_checks=PASS {t}")
    print(f"UUprime_orientation_checks=PASS {o}")
    print(f"semilinear_invariance_checks=PASS {s}")
    print(f"invariant_period_matrices=PASS {u}")
    print(f"fixed_C_matrices=PASS {c}")
    print(f"nonfixed_C_counterexamples=PASS {bad}")
