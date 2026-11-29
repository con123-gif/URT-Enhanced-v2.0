#!/usr/bin/env python3
"""Finite dual-number regression for RUN134's two cancellations.

This checks only the commutative algebra pattern used after the period-ring
suppliers have produced their hypotheses.  It is not a model of BPlus and is
not evidence for the analytic or p-adic suppliers themselves.
"""

from itertools import product


PRIMES = (3, 5, 7)


def add(x, y, q):
    return ((x[0] + y[0]) % q, (x[1] + y[1]) % q)


def sub(x, y, q):
    return ((x[0] - y[0]) % q, (x[1] - y[1]) % q)


def mul(x, y, q):
    # F_q[e]/(e^2)
    return (x[0] * y[0] % q, (x[0] * y[1] + x[1] * y[0]) % q)


def scale(a, x, q):
    return (a * x[0] % q, a * x[1] % q)


def act(lam, x, q):
    # Ring automorphism fixing constants and sending e to lam*e.
    return (x[0], lam * x[1] % q)


def inv(x, q):
    assert x[0] % q != 0
    a_inv = pow(x[0], -1, q)
    return (a_inv, -x[1] * a_inv * a_inv % q)


def theta(x):
    return x[0]


def main():
    clearing_checks = 0
    quotient_checks = 0
    for q in PRIMES:
        E = (0, 1)
        for P, lam, y0, y1, v0, v1 in product(
            range(1, q), range(1, q), range(q), range(q), range(q), range(q)
        ):
            # P*Y = S + E*V, the exact chart-approximation shape.
            Y = (y0, y1)
            V = (v0, v1)
            S = sub(scale(P, Y, q), mul(E, V, q), q)
            lhs = sub(act(lam, scale(P, Y, q), q), scale(P, Y, q), q)
            rhs = add(
                sub(act(lam, S, q), S, q),
                sub(act(lam, mul(E, V, q), q), mul(E, V, q), q),
                q,
            )
            assert lhs == rhs
            assert theta(sub(act(lam, S, q), S, q)) == 0
            assert theta(sub(act(lam, mul(E, V, q), q), mul(E, V, q), q)) == 0
            assert theta(lhs) == 0
            # P is nonzero, so theta(P*(tY-Y))=0 cancels to theta(tY-Y)=0.
            D = sub(act(lam, Y, q), Y, q)
            assert theta(D) == 0
            clearing_checks += 1

            # If D=Z*B and theta(Z)!=0, then theta(D)=0 forces theta(B)=0.
            # Choose a representative nonzero-theta Z deterministically.
            Z = ((1 + y0 + v0) % (q - 1) + 1, (y1 + v1) % q)
            B = mul(inv(Z, q), D, q)
            assert mul(Z, B, q) == D
            assert theta(Z) != 0
            assert theta(D) == theta(Z) * theta(B) % q
            assert theta(B) == 0
            quotient_checks += 1

    print(f"dual_number_clearing_checks=PASS {clearing_checks}")
    print(f"nonzero_theta_quotient_checks=PASS {quotient_checks}")


if __name__ == "__main__":
    main()
