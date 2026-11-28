#!/usr/bin/env python3
"""Exact regressions for the tail failure mass equation.

This checks finite weighted union bounds and the rotating-failure negative
control.  It is not a prime computation and does not prove the analytic tail
estimate.
"""

from fractions import Fraction as F
from itertools import product


def mass(points, weights):
    return sum((weights[p] for p in points), F(0))


cases = 0
for n in range(1, 8):
    C = tuple(range(n))
    for mask in range(1 << n):
        B = tuple(p for p in C if (mask >> p) & 1)
        weights = {p: F(p + 1, n * (n + 1) // 2) for p in C}
        # One selected late failure per bad point; collisions are intentional.
        sel = {p: 11 + (3 * p + mask) % max(1, (n + 1) // 2) for p in B}
        scales = set(sel.values())
        fail = {(p, sel[p]) for p in B}
        rhs = sum(
            (mass((p for p in C if (p, k) in fail), weights) for k in scales),
            F(0),
        )
        assert mass(B, weights) <= rhs
        cases += 1

# Rotating failures: every point fails infinitely often, while every single
# scale sees only 1/N of the total weight.  Thus a uniform per-scale estimate
# cannot imply any positive mass of eventually-good points.
for n in (2, 3, 5, 11, 97):
    weights = {p: F(1, n) for p in range(n)}
    for k in range(4 * n):
        failing = (k % n,)
        assert mass(failing, weights) == F(1, n)
    for p in range(n):
        assert all(any((k % n) == p for k in range(K, K + n)) for K in range(3 * n))
    assert mass(range(n), weights) == 1

# A summable tail majorant gives the intended strict deficit.  Here scale k
# has mass at most 2^(-k-1), so the tail from K is at most 2^(-K).
for K in range(1, 12):
    finite_tail = sum((F(1, 2 ** (k + 1)) for k in range(K, K + 40)), F(0))
    assert finite_tail < F(1, 2**K)

print(
    "TAIL_FAILURE_MASS_OK",
    f"finite_union_cases={cases}",
    "rotating_sizes=2,3,5,11,97",
    "tail_cutoffs=11",
)
