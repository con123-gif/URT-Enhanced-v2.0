#!/usr/bin/env python3
"""Finite/source audit for RUN148.  This is not a universal proof or Lean replay."""

from __future__ import annotations

import argparse
import hashlib
import math
from fractions import Fraction
from pathlib import Path


EXPECTED = {
    "src/Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean":
        "e1413c22afaa68717a901a61d5e42045d2b149c75d97a61c904038b27a3cb3a4",
    "src/Lib/General/NumberTheory/ZeroSymmetry.lean":
        "d7bacd5f82387d50694a9b34eba97b444cc89cf7c394acb8c2c92add3fb65fb7",
    "lakefile.toml":
        "f36c58efd8ff5e936868990c4ce23598d84dd3c2acf0cd1c64423fcd888c6010",
}


def bernoulli_numbers(limit: int) -> list[Fraction]:
    vals = [Fraction(1)]
    for n in range(1, limit + 1):
        total = sum(Fraction(math.comb(n + 1, k)) * vals[k] for k in range(n))
        vals.append(-total / Fraction(n + 1))
    return vals


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source-root", type=Path, required=True)
    args = ap.parse_args()
    root = args.source_root

    for rel, expected in EXPECTED.items():
        got = sha256(root / rel)
        assert got == expected, (rel, got, expected)

    stick = (root / "src/Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean").read_text()
    zero = (root / "src/Lib/General/NumberTheory/ZeroSymmetry.lean").read_text()
    lake = (root / "lakefile.toml").read_text()
    for anchor in (
        "lemma smul_bernoulli_mem_lifts",
        "bernoulli_eq_sub_sum",
        "lemma LFunction_neg_nat_eq_zero_iff",
        "LFunction_ne_zero_of_one_le_re",
        "sum_characters_eq",
        "χ a⁻¹",
    ):
        assert anchor in stick, anchor
    for anchor in (
        "lemma prod_euler_factor_ne_zero",
        "lemma exists_isPrimitive_changeLevel_eq",
        "lemma LFunction_one_sub_eq_zero",
        "LFunction_changeLevel",
    ):
        assert anchor in zero, anchor
    assert 'rev = "56a005855ea17e0b0958f73ec801ae140b0a1679"' in lake

    max_n = 18
    bs = bernoulli_numbers(max_n)
    recurrence_checks = 0
    quotient_checks = 0
    coefficient_checks = 0
    for n in range(max_n + 1):
        # Evaluation of the polynomial recurrence at X=0 has a leading
        # contribution only for n=0.  The scalar recurrence below starts at 1.
        if n > 0:
            lhs = Fraction(n + 1) * bs[n]
            rhs = -sum(Fraction(math.comb(n + 1, k)) * bs[k] for k in range(n))
            assert lhs == rhs
            recurrence_checks += 1
        for modulus in range(1, 13):
            for k in range(n):
                assert math.factorial(n) % math.factorial(k + 1) == 0
                q = (math.factorial(n) // math.factorial(k + 1))
                q *= modulus ** (n - k) * math.comb(n + 1, k)
                left = Fraction(math.factorial(n) * modulus**n * math.comb(n + 1, k)) * bs[k]
                right = Fraction(q * math.factorial(k + 1) * modulus**k) * bs[k]
                assert left == right
                quotient_checks += 1
            for i in range(n + 1):
                coeff = Fraction(math.factorial(n + 1) * math.comb(n, i) * modulus**i) * bs[i]
                assert coeff.denominator == 1, (n, modulus, i, coeff)
                coefficient_checks += 1

    parity_checks = 0
    for e in range(1, 41):
        for chi_even in (False, True):
            # Gamma_R(z)=0 exactly at z=-2m.  Odd characters use z=s+1.
            z = -e if chi_even else 1 - e
            gamma_zero = z <= 0 and z % 2 == 0
            chi_minus_one = 1 if chi_even else -1
            assert gamma_zero == (chi_minus_one == (-1) ** e)
            parity_checks += 1

    # Exact symbolic orthogonality on cyclic groups: each term is represented
    # by its exponent modulo q, avoiding floating-point roots of unity.
    orthogonality_checks = 0
    for q in range(1, 65):
        for delta in range(q):
            exponents = [(character * delta) % q for character in range(q)]
            if delta == 0:
                assert exponents == [0] * q
            else:
                counts = [exponents.count(r) for r in range(q)]
                period = q // math.gcd(q, delta)
                assert sum(counts) == q
                assert all(counts[r] == (math.gcd(q, delta) if r % math.gcd(q, delta) == 0 else 0)
                           for r in range(q))
                assert period > 1  # the corresponding geometric sum is zero
            orthogonality_checks += 1

    print("RUN148 finite/source audit PASS")
    print(f"source_hashes={len(EXPECTED)} anchors=10 mathlib_pin=1")
    print(f"bernoulli_recurrence={recurrence_checks} quotient={quotient_checks} "
          f"scaled_coefficients={coefficient_checks}")
    print(f"gamma_parity={parity_checks} cyclic_orthogonality={orthogonality_checks}")
    print("scope=finite regression plus source identity; not Lean and not an RH proof")


if __name__ == "__main__":
    main()
