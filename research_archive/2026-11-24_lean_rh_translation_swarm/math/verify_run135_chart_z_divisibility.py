#!/usr/bin/env python3
"""Finite dual-number regression for RUN135.

The test checks the exact algebra after the period-ring/chart suppliers have
produced p^m*y = w + z*x, g(w)=w and g(z)=z*u.  It does not model BPlus,
the topological-basis construction, or the untilt theorem.
"""

from itertools import product


PRIMES = (3, 5, 7)
DEPTHS = range(5)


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
    # An automorphism fixing constants and sending z=e to lam*e.
    return (x[0], lam * x[1] % q)


def inv(a, q):
    return pow(a, q - 2, q)


def main():
    decomposition_checks = 0
    divisibility_checks = 0
    for q in PRIMES:
        z = (0, 1)
        for p, k, lam, y0, y1, x1 in product(
            range(1, q), DEPTHS, range(1, q), range(q), range(q), range(q)
        ):
            pk = pow(p, k, q)
            y = (y0, y1)
            # Split pk*y into a fixed constant w plus z*x.
            w = (pk * y0 % q, 0)
            x = (pk * y1 % q, x1)
            dec = add(w, mul(z, x, q), q)
            assert dec == scale(pk, y, q)
            assert act(lam, w, q) == w
            decomposition_checks += 1

            # g(z)=z*u, with u=lam.  Expand the difference through dec.
            u = (lam, 0)
            assert act(lam, z, q) == mul(z, u, q)
            acted_dec = add(act(lam, w, q), mul(act(lam, z, q), act(lam, x, q), q), q)
            lhs = sub(acted_dec, dec, q)
            quotient = sub(mul(u, act(lam, x, q), q), x, q)
            assert lhs == mul(z, quotient, q)

            # pk is a unit, so cancel it from pk*(g(y)-y).
            gy_sub_y = sub(act(lam, y, q), y, q)
            assert lhs == scale(pk, gy_sub_y, q)
            recovered = scale(inv(pk, q), lhs, q)
            assert recovered == gy_sub_y
            # Divisibility by z in the dual-number ring is zero constant term.
            assert recovered[0] == 0
            divisibility_checks += 1

    print(f"eventual_chart_decomposition_checks=PASS {decomposition_checks}")
    print(f"z_divisibility_and_unit_cancellation_checks=PASS {divisibility_checks}")


if __name__ == "__main__":
    main()
