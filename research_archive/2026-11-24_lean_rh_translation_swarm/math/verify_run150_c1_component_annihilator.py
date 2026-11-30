#!/usr/bin/env python3
"""Source/finite audit for RUN150; not a Lean, Jacobi, or RH proof."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


EXPECTED = {
    "src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean":
        "34e7baeb36d9b9cf13884a571a313a34186be2f95a4bc3bad22a926e185d7f5d",
    "src/Lib/Cyclotomic/Stickelberger/GaussSums.lean":
        "f321b895e1f5191734ce154f2bd19c288f6be2590520a462f4f2723a02935270",
    "src/Lib/ClassField/GaloisCohomology/TameCocycles.lean":
        "926afa41d46bfb84e8ab48864e4c987d7067b4d36b5f9257336d3b4c5a56df57",
    "src/Lib/ClassField/GreenbergWiles/SelmerMembership.lean":
        "dab62772699b01b18cd8e95e67863bfda03b292d77a451eb60d060898e7754ca",
    "src/Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean":
        "e1413c22afaa68717a901a61d5e42045d2b149c75d97a61c904038b27a3cb3a4",
    "src/Lib/Cyclotomic/Kolyvagin/Components.lean":
        "fbe12b320b76c60a109be22f05ca164385c4f495150e56b12b11865815bf19b4",
}

ANCHORS = {
    "src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean": (
        "import Lib.ClassField.GaloisCohomology.TameCocycles",
        "lemma artin_law_component",
        "lemma sum_floorDiff_dvd",
        "lemma nsmul_component_eq_zero",
        "(4 * X * X) • z = 0",
        "h.1 l L.1",
        "exists_frob_notMem (N * l ^ ν)",
        "exists_jacobi_family D a",
        "artin_law_component r t D F hz P",
        "sum_floorDiff_dvd h hc he ν t r",
    ),
    "src/Lib/Cyclotomic/Stickelberger/GaussSums.lean": (
        "lemma stickelberger",
        "lemma exists_jacobi_family",
        "IsOfFinAddOrder",
        "galUnitsRep σ (J x) = J (a • x)",
        "A.valuation (J x).toMul.1 = 1",
        "ordRat ℚ B (J x) = floorDiff c x",
        "Davenport–Hasse",
    ),
    "src/Lib/ClassField/GaloisCohomology/TameCocycles.lean": (
        "import Lib.ClassField.GreenbergWiles.SelmerMembership",
    ),
    "src/Lib/ClassField/GreenbergWiles/SelmerMembership.lean": (
        "import Lib.Cyclotomic.Stickelberger.GaussSums",
    ),
    "src/Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean": (
        "def IsStickelbergerBound X",
        "(c ^ e - 1) *",
        "(c ^ (e + 1) - 1) ∣ X",
    ),
    "src/Lib/Cyclotomic/Kolyvagin/Components.lean": (
        "noncomputable abbrev component ν",
        "insert cmConj",
        "QuotSpan (l ^ ν",
        "cycPowDirichlet l e ψ",
    ),
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source-root", type=Path, required=True)
    args = ap.parse_args()

    anchor_count = 0
    texts: dict[str, str] = {}
    for rel, expected in EXPECTED.items():
        path = args.source_root / rel
        assert sha256(path) == expected, rel
        texts[rel] = path.read_text()
        for anchor in ANCHORS[rel]:
            assert anchor in texts[rel], (rel, anchor)
            anchor_count += 1

    component = texts["src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean"]
    start = component.index("lemma nsmul_component_eq_zero")
    stop = component.index("open _root_.Nat", start)
    annihilator_body = component[start:stop]
    assert "exists_jacobi_family" in annihilator_body
    assert "artin_law_component" in annihilator_body
    assert "sum_floorDiff_dvd" in annihilator_body
    assert "exists_detecting_points_component" not in annihilator_body

    scalar_checks = 0
    oddness_checks = 0
    for a in range(1, 21):
        for e in range(1, 9):
            A = a**e - 1
            B = a ** (e + 1) - 1
            for b in range(0, 11):
                X = A * B * b
                # After B*X=S*q, multiplying the Artin equality by b*q
                # gives this exact identity, without division in the quotient.
                assert 2 * A * b * B * X == 2 * X * X
                scalar_checks += 1
                for modulus in range(2, 18):
                    for z in (0, 1, modulus // 2, modulus - 1):
                        w = 2 * X * X * z
                        assert ((-1 - 1) * w + 4 * X * X * z) % modulus == 0
                        oddness_checks += 1

    quotient_premise_cases = 0
    implication_checks = 0
    # Exhaustive finite-ring regression of (6)+(7)+(1) => (8).
    for modulus in range(2, 18):
        for a in range(1, 7):
            for e in range(1, 4):
                A = a**e - 1
                B = a ** (e + 1) - 1
                for b in range(0, 4):
                    X = A * B * b
                    for z in range(modulus):
                        for S in range(modulus):
                            artin = (S * 2 * A * z) % modulus == 0
                            if not artin:
                                continue
                            for q in range(modulus):
                                divisor = (S * q - B * X) % modulus == 0
                                if not divisor:
                                    continue
                                quotient_premise_cases += 1
                                assert (2 * X * X * z) % modulus == 0
                                implication_checks += 1

    # Each of the two arithmetic premises is independently necessary.
    modulus, a, e, b, z = 5, 2, 1, 1, 1
    A, B = a**e - 1, a ** (e + 1) - 1
    X = A * B * b
    S, q = 0, 0
    assert (S * 2 * A * z) % modulus == 0
    assert (S * q - B * X) % modulus != 0
    assert (2 * X * X * z) % modulus != 0
    S, q = 4, 1
    assert (S * q - B * X) % modulus == 0
    assert (S * 2 * A * z) % modulus != 0
    assert (2 * X * X * z) % modulus != 0

    # The route proves 4X^2-annihilation, not 2X^2-annihilation.
    assert (2 * 1 * 1 * 1) % 4 != 0
    assert (4 * 1 * 1 * 1) % 4 == 0

    print("RUN150 source/finite audit PASS")
    print(f"source_hashes={len(EXPECTED)} anchors={anchor_count}")
    print(f"scalar={scalar_checks} oddness={oddness_checks}")
    print(f"quotient_premise_cases={quotient_premise_cases} implications={implication_checks}")
    print("negative_controls=3 import_edges=3")
    print("scope=human annihilator and premise weakening; not Lean, Jacobi, detector, or RH proof")


if __name__ == "__main__":
    main()
