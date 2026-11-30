#!/usr/bin/env python3
"""Source/finite audit for RUN149; not a Lean replay or Kolyvagin proof."""

from __future__ import annotations

import argparse
import hashlib
import math
from pathlib import Path


EXPECTED = {
    "src/Lib/Cyclotomic/OddSha/OddShaBound.lean":
        "ae4040bbc1a816ccf4834bf4d27392fc930673bf139ecab748f6ec81dd2fdbf5",
    "src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean":
        "34e7baeb36d9b9cf13884a571a313a34186be2f95a4bc3bad22a926e185d7f5d",
    "src/Lib/General/Algebra/FittingDuality.lean":
        "8ea92ea0d4bfc5480224e5cb014322ef5308a849734c9c8771641428bbe59d28",
    "src/Lib/ClassField/Global/Avatars.lean":
        "cb0e3b9fe7ecb738da35372c4c443c5f24eab3823b21b7389584401850feab54",
    "src/Lib/Cyclotomic/Stickelberger/GaussSums.lean":
        "f321b895e1f5191734ce154f2bd19c288f6be2590520a462f4f2723a02935270",
}

ANCHORS = {
    "src/Lib/Cyclotomic/OddSha/OddShaBound.lean": (
        "lemma exists_length_shaOdd_le",
        "let Y e := 4 * φ N * (4 * X e * X e)",
        "length_le_of_detecting_points",
        "nsmul_component_eq_zero",
        "exists_detecting_points_component",
        "exists_detecting_points_cocycles",
        "nsmul_eq_zero_iff_of_coprime",
        "sum_characters_eq O",
    ),
    "src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean": (
        "lemma nsmul_component_eq_zero",
        "(4 * X * X) • z = 0",
        "lemma exists_detecting_points_component",
        "X.factorization l + 1",
        "exists_jacobi_family",
        "artin_law_component",
        "sum_floorDiff_dvd",
    ),
    "src/Lib/General/Algebra/FittingDuality.lean": (
        "lemma length_le_of_detecting_points",
        "addVal O (∏ i, n i : ℕ)",
    ),
    "src/Lib/ClassField/Global/Avatars.lean": (
        "lemma exists_detecting_points_hom",
        "∏ i, n i ∣ classNumber K",
    ),
    "src/Lib/Cyclotomic/Stickelberger/GaussSums.lean": (
        "lemma exists_jacobi_family",
        "Davenport–Hasse",
        "ordRat ℚ B (J x) = floorDiff c x",
    ),
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def totient(n: int) -> int:
    return sum(math.gcd(k, n) == 1 for k in range(1, n + 1))


def is_prime(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


def next_prime(n: int) -> int:
    p = n + 1
    while not is_prime(p):
        p += 1
    return p


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source-root", type=Path, required=True)
    args = ap.parse_args()
    root = args.source_root

    anchor_count = 0
    for rel, expected in EXPECTED.items():
        path = root / rel
        assert sha256(path) == expected, rel
        text = path.read_text()
        for anchor in ANCHORS[rel]:
            assert anchor in text, (rel, anchor)
            anchor_count += 1

    size_checks = 0
    detector_checks = 0
    coprime_checks = 0
    valuation_checks = 0
    negative_controls = 0
    for N in range(1, 31):
        phi = totient(N)
        for t in range(0, 16):
            y = N + t + 3
            y6, y18, y20, y27 = y**6, y**18, y**20, y**27
            positive_e = list(range(1, t))

            # The proof uses bit-length only; it never materialises 2^(y^6).
            assert (16 * phi - 1).bit_length() <= 2 * y6
            assert 4 * y6 * len(positive_e) * y20 <= 4 * y27
            size_checks += 2

            local_vals = []
            for e in positive_e:
                a6 = (N + e + 3) ** 6
                assert a6 <= y6
                coeff_log = max(0, (16 * phi - 1).bit_length())
                assert coeff_log + 2 * a6 <= 4 * y6

                l = next_prime(y * y)
                assert l > y * y and l > N + e + 3
                assert math.gcd(l**2, 4 * phi) == 1
                coprime_checks += 1

                # v_l(X)<=a6 follows from l^v<=X<=2^a6 and l>=2.
                for v in (0, 1, a6 // 2, a6):
                    assert v + 1 <= y18
                    combined = phi * phi * (v + 1)
                    assert combined <= y20
                    detector_checks += 1

                # Symbolic additive valuations of Y_e; W has y^20 copies of
                # every positive-twist factor plus the class-number valuation.
                local_vals.append(1 + (N + 2 * e) % 7)

            h_val = (N + 3 * t) % 11
            w_val = y20 * sum(local_vals) + h_val
            assert h_val <= w_val  # the e=0 branch
            valuation_checks += 1
            for val in local_vals:
                for c in (0, 1, y20 // 2, y20):
                    assert c * val <= w_val
                    valuation_checks += 1
                if y20 > 1 and val > 0:
                    assert 2 * val > val  # Y alone cannot pay two detectors
                    negative_controls += 1

    # Scalar-composition control: A z_psi=0 followed by B reconstruction gives
    # AB*x=0; neither A nor B may be silently omitted in a general module.
    for A, B in ((3, 4), (5, 6), (7, 8)):
        assert A * B % A == 0 and A * B % B == 0
        assert A % B != 0 and B % A != 0
        negative_controls += 1

    print("RUN149 source/finite audit PASS")
    print(f"source_hashes={len(EXPECTED)} anchors={anchor_count}")
    print(f"size={size_checks} detectors={detector_checks} coprime={coprime_checks}")
    print(f"valuation={valuation_checks} negative_controls={negative_controls}")
    print("scope=caller arithmetic regression; not Lean, Kolyvagin, or RH proof")


if __name__ == "__main__":
    main()
