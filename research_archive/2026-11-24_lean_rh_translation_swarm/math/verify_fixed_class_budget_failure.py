#!/usr/bin/env python3
"""Finite regression for the fixed-class budget-failure reduction.

This checks constants, congruence directions, finite partitions, and Abel
summation identities.  It does not prove PNT, the bad-mass gap, or RH.
"""

from fractions import Fraction
from itertools import combinations
from math import isclose, log


M = 18480
A = 9239


def require(condition, message):
    if not condition:
        raise AssertionError(message)


# Exact factorization and totient.
n = M
phi = M
factors = []
for p in (2, 3, 5, 7, 11):
    if n % p == 0:
        factors.append(p)
        phi = phi // p * (p - 1)
        while n % p == 0:
            n //= p
require(n == 1 and factors == [2, 3, 5, 7, 11], "factorization")
require(phi == 3840, "totient")


# Exhaust all residues: the two native congruence fields are exactly class A.
residue_checks = 0
for d in range(M):
    native = (2 * (d + 1)) % M == 0 and (d + 1) % M != 0
    principal = d == A
    require(native == principal, (d, native, principal))
    residue_checks += 1


def prime_sieve(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, int(limit**0.5) + 1):
        if sieve[p]:
            sieve[p * p : limit + 1 : p] = b"\x00" * (((limit - p * p) // p) + 1)
    return [p for p in range(2, limit + 1) if sieve[p]]


primes = prime_sieve(2**23)
class_primes = [p for p in primes if p % M == A]
require(len(class_primes) == 133, len(class_primes))
for p in class_primes:
    require((2 * (p + 1)) % M == 0, (p, "first source field"))
    require((p + 1) % M != 0, (p, "second source field"))


# Exact class = good disjoint-union bad identity for all subsets of 18 points
# with nontrivial rational weights.
partition_points = class_primes[:18]
weights = {p: Fraction(i + 1, p) for i, p in enumerate(partition_points)}
class_mass = sum(weights.values(), Fraction())
partition_checks = 0
for mask in range(1 << len(partition_points)):
    good = {p for i, p in enumerate(partition_points) if mask & (1 << i)}
    bad = set(partition_points) - good
    good_mass = sum((weights[p] for p in good), Fraction())
    bad_mass = sum((weights[p] for p in bad), Fraction())
    require(good_mass + bad_mass == class_mass, mask)
    require(good_mass == class_mass - bad_mass, mask)
    partition_checks += 1


# Abel summation identity for actual class primes on dyadic windows.  The
# integral of the step function theta is evaluated exactly interval by
# interval in floating arithmetic; this checks endpoints and signs only.
partial_checks = 0
prime_set = set(class_primes)
for k in range(1, 24):
    X = 2**k
    selected = [p for p in class_primes if X < p <= 2 * X]
    lhs = sum(log(p) / p for p in selected)
    theta_X = sum(log(p) for p in class_primes if p <= X)
    theta_2X = sum(log(p) for p in class_primes if p <= 2 * X)
    breakpoints = [X] + selected + [2 * X]
    integral = 0.0
    theta = theta_X
    for left, right in zip(breakpoints, breakpoints[1:]):
        integral += theta * (1 / left - 1 / right)
        if right in prime_set and right <= 2 * X:
            theta += log(right)
    rhs = theta_2X / (2 * X) - theta_X / X + integral
    require(isclose(lhs, rhs, rel_tol=2e-12, abs_tol=2e-12), (k, lhs, rhs))
    partial_checks += 1


print(
    "FIXED_CLASS_BUDGET_FAILURE_OK",
    f"residues={residue_checks}",
    f"class_primes={len(class_primes)}",
    f"partitions={partition_checks}",
    f"partial_summation={partial_checks}",
    f"phi={phi}",
)
