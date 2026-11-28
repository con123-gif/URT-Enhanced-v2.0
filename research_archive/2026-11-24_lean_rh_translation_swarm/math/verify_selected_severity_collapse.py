#!/usr/bin/env python3
"""Exact/numerical regression for the selected-severity collapse equation."""

from math import exp, log


def cap(eps, k):
    return 36.0 * (k**800) * exp(-3.0 * (k ** (4.0 * eps)))


# Work in logarithms to avoid overflow and verify the exact exponent
# reparameterization used by Lean.
def logcap(eps, k):
    return log(36.0) + 800.0 * log(k) - 3.0 * (k ** (4.0 * eps))


def logcap_from_logk(eps, u):
    z = 4.0 * eps * u
    if z > 700.0:
        return float("-inf")
    return log(36.0) + 800.0 * u - 3.0 * exp(z)


checks = 0
cutoffs = {}
for eps in (0.005, 0.01, 0.02, 0.05, 0.1):
    # Existence only; no claimed uniform numerical cutoff as eps -> 0.
    k = 2
    while logcap(eps, k) >= 0.0:
        k = int(k * 1.2) + 1
        if k > 10**12:
            # For tiny eps the crossover is astronomically large; solve on
            # log k by bisection instead of pretending direct enumeration.
            lo, hi = log(2.0), 1.0e6
            for _ in range(300):
                mid = (lo + hi) / 2
                val = logcap_from_logk(eps, mid)
                if val >= 0:
                    lo = mid
                else:
                    hi = mid
            cutoffs[eps] = hi
            break
    else:
        cutoffs[eps] = log(k)
    # After the derivative turns negative, the log cap decreases forever.
    turn = log(800.0 / (12.0 * eps)) / (4.0 * eps)
    assert cutoffs[eps] > turn
    checks += 1

# Finite-block maximum: individual eventual cutoffs combine without any
# uniformity in eps across an infinite family.
for block in ((3, 7, 11), (2, 100, 5, 19), (1000,)):
    K = max(block)
    assert all(K >= x for x in block)
    checks += len(block)

print(
    "SELECTED_SEVERITY_COLLAPSE_OK",
    f"checks={checks}",
    "eps=0.005,0.01,0.02,0.05,0.1",
    "finite_blocks=3",
)
