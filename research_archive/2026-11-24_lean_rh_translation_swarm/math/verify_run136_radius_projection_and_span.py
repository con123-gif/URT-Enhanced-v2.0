#!/usr/bin/env python3
"""Exact finite regressions for RUN136's algebraic radius interfaces.

This is not a model of the period rings and is not a Lean replay.  It checks two
purely algebraic steps used by the source after their stated hypotheses hold:

1. if an additive/linear map L fixes 1 and commutes with multiplication by y,
   then L(y)=y (the distinguished-coordinate projection identity);
2. the final two-matrix decomposition which turns two p^(2*delta)
   approximations into the p^(4*delta) span bound.
"""

from itertools import product


def dual_mul(q, x, y):
    """Multiplication in F_q[e]/(e^2), coordinates (constant,e)."""
    a, b = x
    c, d = y
    return ((a * c) % q, (a * d + b * c) % q)


def lin_apply(q, mat, x):
    return (
        (mat[0][0] * x[0] + mat[0][1] * x[1]) % q,
        (mat[1][0] * x[0] + mat[1][1] * x[1]) % q,
    )


def projection_regression():
    checked = 0
    missing_unit_counterexamples = 0
    missing_commutation_counterexamples = 0
    for q in (2, 3, 5, 7):
        elems = list(product(range(q), repeat=2))
        mats = [((a, b), (c, d)) for a, b, c, d in product(range(q), repeat=4)]
        one = (1, 0)
        for y in elems:
            for L in mats:
                fixes_one = lin_apply(q, L, one) == one
                commutes = all(
                    lin_apply(q, L, dual_mul(q, y, x))
                    == dual_mul(q, y, lin_apply(q, L, x))
                    for x in elems
                )
                conclusion = lin_apply(q, L, y) == y
                if fixes_one and commutes:
                    checked += 1
                    assert conclusion
                elif commutes and not fixes_one and not conclusion:
                    missing_unit_counterexamples += 1
                elif fixes_one and not commutes and not conclusion:
                    missing_commutation_counterexamples += 1
    assert missing_unit_counterexamples > 0
    assert missing_commutation_counterexamples > 0
    return checked, missing_unit_counterexamples, missing_commutation_counterexamples


def mat_mul(q, A, B):
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(2)) % q for j in range(2))
        for i in range(2)
    )


def mat_vec(q, A, x):
    return tuple(sum(A[i][k] * x[k] for k in range(2)) % q for i in range(2))


def mat_sub(q, A, B):
    return tuple(tuple((A[i][j] - B[i][j]) % q for j in range(2)) for i in range(2))


def scalar_mat(q, a):
    return ((a % q, 0), (0, a % q))


def vec_add(q, x, y):
    return tuple((x[i] + y[i]) % q for i in range(2))


def final_span_regression():
    checked = 0
    exponent_checks = 0
    for p in (2, 3, 5, 7):
        for delta in range(7):
            assert p ** (4 * delta) == (p ** (2 * delta)) ** 2
            exponent_checks += 1
    # Exhaust the exact matrix identity over F_2 and F_3.  The identity is the
    # last algebraic line in pow_smul_mem_span_of_unit.
    for q in (2, 3):
        mats = [tuple(zip(v[:2], v[2:])) for v in product(range(q), repeat=4)]
        vecs = list(product(range(q), repeat=2))
        for a in range(q):
            a2I = scalar_mat(q, a * a)
            for M in mats:
                for Mp in mats:
                    correction = mat_sub(q, a2I, mat_mul(q, M, Mp))
                    for x in vecs:
                        left = tuple((a * a * z) % q for z in x)
                        right = vec_add(q, mat_vec(q, correction, x), mat_vec(q, M, mat_vec(q, Mp, x)))
                        assert left == right
                        checked += 1
    return checked, exponent_checks


if __name__ == "__main__":
    p_checked, no_unit, no_comm = projection_regression()
    s_checked, e_checked = final_span_regression()
    print(f"distinguished_projection_checks=PASS {p_checked}")
    print(f"missing_unit_counterexamples=PASS {no_unit}")
    print(f"missing_commutation_counterexamples=PASS {no_comm}")
    print(f"radius_final_span_identity_checks=PASS {s_checked}")
    print(f"radius_exponent_checks=PASS {e_checked}")
