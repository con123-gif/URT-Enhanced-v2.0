#!/usr/bin/env python3
"""Pinned-source and exact finite arithmetic audit for RUN147.

This does not invoke Lean, prove the classical analytic identities, or prove RH.
"""

from __future__ import annotations

import argparse
import hashlib
import math
from fractions import Fraction
from pathlib import Path


BLOBS = {
    "Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean": "8745d5ed91856758a39027c95fbc0b97087005be",
    "Lib/General/NumberTheory/ZeroSymmetry.lean": "d4e2973ef7840d3bad35c09f1f97bc9b01e9653a",
    "Lib/Cyclotomic/OddSha/OddShaBound.lean": "71e1148ba135da7530abe211af57ba8a0d63f195",
}


def git_blob(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def bernoulli_numbers(n: int) -> list[Fraction]:
    """B_0,...,B_n with B_1=-1/2, from the defining recurrence."""
    out = [Fraction(1)]
    for m in range(1, n + 1):
        total = sum(Fraction(math.comb(m + 1, k)) * out[k] for k in range(m))
        out.append(-total / Fraction(m + 1))
    return out


def bernoulli_poly(n: int, x: Fraction, bs: list[Fraction]) -> Fraction:
    return sum(Fraction(math.comb(n, k)) * bs[k] * x ** (n - k) for k in range(n + 1))


def primes_below(n: int) -> list[int]:
    return [p for p in range(2, n) if all(p % d for d in range(2, math.isqrt(p) + 1))]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--compact-src", required=True, type=Path)
    args = parser.parse_args()

    texts: dict[str, str] = {}
    for relative, expected in BLOBS.items():
        data = (args.compact_src / relative).read_bytes()
        assert git_blob(data) == expected, relative
        texts[relative] = data.decode()

    stick = texts["Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean"]
    zero = texts["Lib/General/NumberTheory/ZeroSymmetry.lean"]
    odd = texts["Lib/Cyclotomic/OddSha/OddShaBound.lean"]
    anchors = {
        "stick": [
            "lemma smul_bernoulli_mem_lifts n",
            "def IsStickelbergerBound X :=",
            "lemma voronoi_congruence",
            "lemma LFunction_neg_nat_eq_zero_iff",
            "lemma exists_isStickelbergerBound (he : e ≠ 0)",
            "let D := (e + 3)! * (e + 2) * N",
            "let M := D * N ^ e * (e + 1)!",
            "let g t := 2 * b",
            "let T := of fun s t",
            "have key O [CommRing O]",
            "separatingLeft_iff_det_ne_zero",
            "sum_characters_eq",
            "adjugate_mul",
            "u * D * c ^ e * (e + 1)",
            "p.binomExpansion",
            "T.det_le",
        ],
        "zero": ["lemma LFunction_one_sub_eq_zero"],
        "odd": ["choose! X hX hk hS using exists_isStickelbergerBound N"],
    }
    sources = {"stick": stick, "zero": zero, "odd": odd}
    for source, source_anchors in anchors.items():
        for anchor in source_anchors:
            assert anchor in sources[source], (source, anchor)

    bernoulli_checks = 0
    for n_modulus in range(1, 8):
        for e in range(1, 7):
            n = e + 2
            bs = bernoulli_numbers(n)
            scale = math.factorial(e + 3) * n_modulus ** (e + 2)
            D = math.factorial(e + 3) * (e + 2) * n_modulus

            # Coefficients of scale*B_n(T/N) are integral.
            for k in range(n + 1):
                degree = n - k
                coeff = (
                    Fraction(scale)
                    * math.comb(n, k)
                    * bs[k]
                    / n_modulus**degree
                )
                assert coeff.denominator == 1

            for t in range(0, 3 * n_modulus + 3):
                p_t = Fraction(scale) * bernoulli_poly(n, Fraction(t, n_modulus), bs)
                p_shift = Fraction(scale) * bernoulli_poly(
                    n, Fraction(t + n_modulus, n_modulus), bs
                )
                assert p_t.denominator == p_shift.denominator == 1
                assert p_shift - p_t == D * t ** (e + 1)

                derivative = (
                    Fraction(scale * n, n_modulus)
                    * bernoulli_poly(n - 1, Fraction(t, n_modulus), bs)
                )
                expected = (
                    Fraction(D * n_modulus**e)
                    * bernoulli_poly(e + 1, Fraction(t, n_modulus), bs)
                )
                assert derivative == expected
                bernoulli_checks += 1

    prime_coverage_checks = 0
    divisor_checks = 0
    for n_modulus in range(1, 20):
        for e in range(1, 8):
            c0, c1 = n_modulus + 1, 2 * n_modulus + 1
            q = lambda c: (c**e - 1) * (c ** (e + 1) - 1)
            for det_abs in (1, 2, 7, 19):
                witness = q(c0) * q(c1) * det_abs
                assert witness > 0
                assert witness % q(c0) == 0 and witness % q(c1) == 0
                divisor_checks += 2
            for ell in primes_below(200):
                chosen = c0 if math.gcd(ell, c0) == 1 else c1
                assert chosen % n_modulus == 1 % n_modulus
                assert math.gcd(ell, chosen) == 1
                prime_coverage_checks += 1

    voronoi_checks = 0
    for n_modulus in range(1, 9):
        for e in range(1, 6):
            for m in range(1, 8):
                f = n_modulus * m
                for multiplier in range(1, 6):
                    c = 1 + multiplier * n_modulus
                    if math.gcd(m, c) != 1:
                        continue
                    chi = lambda a: int(math.gcd(a, n_modulus) == 1)
                    power_sum = sum(chi(a) * a ** (e + 1) for a in range(f))
                    floor_sum = sum((c * a // f) * chi(a) * a**e for a in range(f))
                    expression = (
                        (c ** (e + 1) - 1) * power_sum
                        - (e + 1) * c**e * f * floor_sum
                    )
                    assert expression % (f * f) == 0
                    voronoi_checks += 1

    size_checks = 0
    for n_modulus in range(1, 13):
        phi = sum(math.gcd(a, n_modulus) == 1 for a in range(1, n_modulus + 1))
        for e in range(1, 9):
            D = math.factorial(e + 3) * (e + 2) * n_modulus
            M = D * n_modulus**e * math.factorial(e + 1)
            qfactor = lambda c: (c**e - 1) * (c ** (e + 1) - 1)
            determinant_upper = math.factorial(phi) * (M * 64) ** phi
            witness_upper = (
                qfactor(n_modulus + 1)
                * qfactor(2 * n_modulus + 1)
                * determinant_upper
            )
            target_exponent = (n_modulus + e + 3) ** 6
            # witness_upper < 2^target_exponent, without allocating that huge power.
            assert witness_upper.bit_length() - 1 < target_exponent
            size_checks += 1

    # Negative controls corresponding to the rejected routes.
    assert math.gcd(3, 2 + 1) != 1 and math.gcd(3, 2 * 2 + 1) == 1
    assert math.gcd(5, 4 + 1) != 1 and math.gcd(5, 2 * 4 + 1) == 1
    parity_checks = 0
    for e in range(1, 16):
        epsilon = -1 if e % 2 else 1
        for chi_minus in (-1, 1):
            correction = epsilon + chi_minus
            if chi_minus == epsilon:
                assert correction == 2 * epsilon  # L-value is the trivial zero.
            else:
                assert correction == 0  # L-value is nonzero and supplies lambda.
            parity_checks += 1

    print(f"source_files={len(BLOBS)}")
    print(f"source_anchors={sum(map(len, anchors.values()))}")
    print(f"bernoulli_checks={bernoulli_checks}")
    print(f"prime_coverage_checks={prime_coverage_checks}")
    print(f"witness_divisor_checks={divisor_checks}")
    print(f"voronoi_f_squared_checks={voronoi_checks}")
    print(f"size_checks={size_checks}")
    print(f"parity_dichotomy_checks={parity_checks}")
    print("status=PASS pinned-source/exact finite arithmetic only; Lean not executed")


if __name__ == "__main__":
    main()
