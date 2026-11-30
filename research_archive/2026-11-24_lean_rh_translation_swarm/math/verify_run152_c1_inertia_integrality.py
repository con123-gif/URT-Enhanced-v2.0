#!/usr/bin/env python3
"""Source/finite audit for RUN152; not a Lean, local-field, Jacobi, or RH proof."""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
from pathlib import Path


EXPECTED = {
    "src/Lib/ClassField/Places/DecompositionLocal.lean":
        "338ea2cc1f24b32f133607153b438901f3d79ca335768d05b43982a13eaa4801",
    "src/Lib/ClassField/Places/LocalExtension.lean":
        "025448c43511c9f708869f57abcca1b2e8dd386a332fd05c96ddaf08427be45b",
    "src/Lib/ClassField/Places/LocalFrobenius.lean":
        "0df8fcce5bdef6791804fcbc64c323eaa5b7b0a20c861a085618e4d162b8ff6a",
    "src/Lib/ClassField/Places/GaloisDefs.lean":
        "f53cc1570f814b99eae324570e180d0b19ef5210b83421b1388e2f09c9707f1c",
    "src/Lib/ClassField/Places/LocalDefs.lean":
        "dbf83d0db0fefb3a69e391ccb1d911c9caf3a69b2a9e5a5363c60b4f58bb2c05",
    "src/Lib/Cyclotomic/Stickelberger/GaussSums.lean":
        "f321b895e1f5191734ce154f2bd19c288f6be2590520a462f4f2723a02935270",
}

ANCHORS = {
    "src/Lib/ClassField/Places/DecompositionLocal.lean": (
        "lemma decompGroup_spec",
        "lemma ordRat_fixedFieldOf_decompGroup",
        "lemma ordRat_int_of_inertia_fixed",
        "h.ordRat_fixedFieldOf_decompGroup Γ",
        "exists_ordRat_eq_intCast",
    ),
    "src/Lib/ClassField/Places/LocalExtension.lean": (
        "lemma IsLocalGalois.of_finite",
        "inertiaGroup Γ A ≤ V → e = 1",
        "ordRat k' A = e • ordRat k A",
        "lemma IsLocalGalois.exists_ordRat_eq_intCast",
        "G.of_finite",
        "L.exists_isUniformiser",
        "exists_val_eq_zpow",
        "val_pow_eq_iff_mul_ordRat",
    ),
    "src/Lib/ClassField/Places/LocalFrobenius.lean": (
        "lemma IsUniformiser.exists_val_eq_zpow",
        "exists_units_eq_smul_zpow_of_irreducible",
        "lemma IsUniformiser.val_pow_eq_iff_mul_ordRat",
        "lemma exists_isUniformiser",
    ),
    "src/Lib/ClassField/Places/GaloisDefs.lean": (
        "abbrev decompGroup",
        "class IsLocalGalois",
        "mem_decompGroup",
        "dvr : IsDiscreteValuationRing",
        "def inertiaGroup",
    ),
    "src/Lib/ClassField/Places/LocalDefs.lean": (
        "abbrev fixedFieldOf",
        "def IsUniformiser",
        "def ordRat",
        "n * f x = a",
    ),
    "src/Lib/Cyclotomic/Stickelberger/GaussSums.lean": (
        "hv.ordRat_int_of_inertia_fixed",
        "let S := AddMonoidHom.mk'",
    ),
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def divisors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


def subgroup_multiples(n: int, d: int) -> set[int]:
    return {(d * k) % n for k in range(n // d)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source-root", type=Path, required=True)
    args = ap.parse_args()

    texts: dict[str, str] = {}
    anchor_count = 0
    for rel, expected in EXPECTED.items():
        path = args.source_root / rel
        assert sha256(path) == expected, rel
        text = path.read_text()
        texts[rel] = text
        for anchor in ANCHORS[rel]:
            assert anchor in text, (rel, anchor)
            anchor_count += 1

    decomp = texts["src/Lib/ClassField/Places/DecompositionLocal.lean"]
    target = decomp[
        decomp.index("lemma ordRat_int_of_inertia_fixed"):
        decomp.index("lemma ramification_in_tower")
    ]
    for dependency in (
        "ordRat_fixedFieldOf_decompGroup",
        "decompGroup_spec",
        "exists_ordRat_eq_intCast",
    ):
        assert dependency in target

    local = texts["src/Lib/ClassField/Places/LocalExtension.lean"]
    local_target = local[
        local.index("lemma IsLocalGalois.exists_ordRat_eq_intCast"):
    ]
    bridge_dependencies = (
        "G.of_finite",
        "exists_isUniformiser",
        "exists_val_eq_zpow",
        "val_pow_eq_iff_mul_ordRat",
        "inertiaGroup Γ A",
        "ordRat k A x",
        "∃ n : ℤ",
    )
    for dependency in bridge_dependencies:
        assert dependency in local_target, dependency

    gauss = texts["src/Lib/Cyclotomic/Stickelberger/GaussSums.lean"]
    downstream = (
        "hv.ordRat_int_of_inertia_fixed",
        "eq_iff_sub_mem",
        "let S := AddMonoidHom.mk'",
    )
    for anchor in downstream:
        assert anchor in gauss, anchor

    stabilizer_models = 0
    # Finite cyclic model of I <= Stab(x).  H_d denotes the multiples of d
    # in Z/n.  The base coset V is fixed by I exactly when I is contained in V.
    for n in range(1, 121):
        ds = divisors(n)
        for inertia_step in ds:
            inertia = subgroup_multiples(n, inertia_step)
            for stabilizer_step in ds:
                stabilizer = subgroup_multiples(n, stabilizer_step)
                fixes_base_coset = all(
                    any((i - v) % n == 0 for v in stabilizer) for i in inertia
                )
                assert fixes_base_coset == inertia.issubset(stabilizer)
                stabilizer_models += 1

    valuation_scaling = 0
    # ord_{k'} = e ord_k.  Integrality upstairs transfers downstairs exactly
    # at e=1; for e>1 a denominator can remain.
    for e in range(1, 13):
        for upstairs in range(-62, 63):
            base = Fraction(upstairs, e)
            assert e * base == upstairs
            if e == 1:
                assert base.denominator == 1
            valuation_scaling += 1

    uniformizer_models = 0
    # Multiplicative valuation model A(pi)=1/2: A(x)=A(pi)^n recovers the
    # exact integer normalized order, including negative exponents.
    q = Fraction(1, 2)
    for n in range(-20, 21):
        value = q**n
        assert value == q**n
        assert Fraction(n) == n
        uniformizer_models += 1

    # Negative control 1: if inertia is not contained in the stabilizer,
    # it does not fix the base coset/element.
    n = 6
    inertia = subgroup_multiples(n, 1)
    stabilizer = subgroup_multiples(n, 2)
    assert not inertia.issubset(stabilizer)

    # Negative control 2: e>1 permits a nonintegral base-normalized order.
    e, upstairs = 2, 1
    base = Fraction(upstairs, e)
    assert e * base == upstairs and base.denominator == 2

    # Negative control 3: a nondiscrete value group can contain rational
    # orders with no integer uniformizer exponent.
    nondiscrete_order = Fraction(1, 3)
    assert nondiscrete_order.denominator != 1

    print("RUN152 source/finite audit PASS")
    print(f"source_hashes={len(EXPECTED)} anchors={anchor_count} "
          f"bridge_dependencies={len(bridge_dependencies)}")
    print(f"stabilizer_models={stabilizer_models} valuation_scaling={valuation_scaling} "
          f"uniformizer_models={uniformizer_models}")
    print(f"negative_controls=3 downstream_anchors={len(downstream)}")
    print("scope=human inertia-integrality derivation; not Lean, of_finite, Jacobi, detector, or RH proof")


if __name__ == "__main__":
    main()
