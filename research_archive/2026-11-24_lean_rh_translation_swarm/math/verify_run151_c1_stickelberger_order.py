#!/usr/bin/env python3
"""Source/finite audit for RUN151; not a Lean, Jacobi, detector, or RH proof."""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
from pathlib import Path


EXPECTED = {
    "src/Lib/Cyclotomic/Stickelberger/GaussSums.lean":
        "f321b895e1f5191734ce154f2bd19c288f6be2590520a462f4f2723a02935270",
    "src/Lib/ClassField/Places/LocalBasics.lean":
        "f6a4af9ac3392b7722c584906310bb8f4863178c2235cc03f097044a2c9a1b69",
    "src/Lib/ClassField/Places/DecompositionLocal.lean":
        "338ea2cc1f24b32f133607153b438901f3d79ca335768d05b43982a13eaa4801",
    "src/Lib/ClassField/Places/CyclotomicCharacter.lean":
        "0a4c46b37868d88898c88e00beeec6fbe57958009ab7c77c1d26650270141193",
    "src/Lib/Adelic/Adeles/CoprimeValuation.lean":
        "a76a861eb0cfe6607c6c7fc7e4ca2643c237f93a0a8ee4ed41213075d966f82c",
}

ANCHORS = {
    "src/Lib/Cyclotomic/Stickelberger/GaussSums.lean": (
        "lemma smul_gaussSum",
        "lemma residue_eq_one_of_pow_prime_eq_one",
        "lemma stickelberger",
        "(hψ : ψ.IsPrimitive)",
        "(w : χ.IsPrimitive) (cp : p.Coprime r)",
        "exists_isPlaceOver_prime hB, smul_gaussSum g hg",
        "let S := AddMonoidHom.mk'",
        "hv.ordRat_int_of_inertia_fixed",
        "cycCharMod_of_mem_inertiaGroup",
        "cp.valuation_eq_one hB",
        "hv.ordRat_nonneg_iff",
        "hv.ordRat_eq_zero_iff",
        "gaussSum_one_right",
        "gaussSum_one_left",
        "gaussSum_mul_gaussSum_eq_card",
        "have L t : (S t).fracRep",
        "w.zmod_char_eq_one_iff",
        "stickelberger hB G",
    ),
    "src/Lib/ClassField/Places/LocalBasics.lean": (
        "lemma exists_isPlaceOver_prime",
        "ordRat ℚ B (.ofNeZero q NeZero.out) = 1",
    ),
    "src/Lib/ClassField/Places/DecompositionLocal.lean": (
        "lemma ordRat_nonneg_iff",
        "lemma ordRat_int_of_inertia_fixed",
    ),
    "src/Lib/ClassField/Places/CyclotomicCharacter.lean": (
        "lemma cycCharMod_of_mem_inertiaGroup",
    ),
    "src/Lib/Adelic/Adeles/CoprimeValuation.lean": (
        "lemma Nat.Coprime.valuation_eq_one",
        "p.Coprime q",
    ),
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def frac_rep(x: Fraction) -> Fraction:
    return x - (x.numerator // x.denominator)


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

    gauss = texts["src/Lib/Cyclotomic/Stickelberger/GaussSums.lean"]
    start = gauss.index("lemma stickelberger")
    stop = gauss.index("lemma exists_jacobi_family", start)
    body = gauss[start:stop]
    for used in (
        "ordRat_int_of_inertia_fixed",
        "ordRat_nonneg_iff",
        "ordRat_eq_zero_iff",
        "gaussSum_one_right",
        "gaussSum_one_left",
        "gaussSum_mul_gaussSum_eq_card",
    ):
        assert used in body
    for not_used in ("sum_floorDiff", "isOfFinOrder_of_norm_eq_one", "principalUnits"):
        assert not_used not in body

    # The consumer uses injectivity to obtain range membership, then the
    # fractional representative to compute the Jacobi order.
    consumer = gauss[gauss.index("lemma exists_jacobi_family"):]
    downstream = (
        "stickelberger hB G",
        "S.range",
        "hS.extend_apply",
        "← L",
    )
    for anchor in downstream:
        assert anchor in consumer, anchor

    inertia_cancellation = 0
    # Formal version of (6): for an additive K(t)=k*t, all K terms cancel
    # in the multiplicative defect.  g is deliberately arbitrary.
    for modulus in range(1, 31):
        for codomain in range(2, 22):
            for k in range(codomain):
                for a in range(modulus):
                    for b in range(modulus):
                        c = (a + b) % modulus
                        ga = (7 * a * a + 3 * a + 11) % codomain
                        gb = (7 * b * b + 3 * b + 11) % codomain
                        gc = (7 * c * c + 3 * c + 11) % codomain
                        lhs = ((k * c + gc) - (k * a + ga) - (k * b + gb)) % codomain
                        rhs = (gc - ga - gb) % codomain
                        # K is a hom on Z/modulus only when k*modulus=0.
                        if (k * modulus) % codomain == 0:
                            assert lhs == rhs
                            inertia_cancellation += 1

    interval_checks = 0
    # Once 0 <= v < 1, the Q/Z fractional representative of [v] is v.
    # The inverse-character inequality is exactly u=1-v>0.
    for denominator in range(1, 81):
        for numerator in range(denominator):
            v = Fraction(numerator, denominator)
            u = 1 - v
            assert v >= 0 and u > 0 and v < 1
            assert frac_rep(v) == v
            interval_checks += 1

    cyclic_injectivity = 0
    # Primitive cyclic character model: multiplication by a unit permutes
    # Z/r and has trivial kernel.  Its fractional representative detects t.
    for r in range(1, 101):
        for scale in range(1, r + 1):
            # Euclid without importing a second arithmetic implementation.
            x, y = scale, r
            while y:
                x, y = y, x % y
            if x != 1:
                continue
            seen = set()
            for t in range(r):
                s = Fraction((scale * t) % r, r)
                assert (s == 0) == (t == 0)
                seen.add(s)
                cyclic_injectivity += 1
            assert len(seen) == r

    # Negative control 1: if inertia changes the argument, an arbitrary g
    # need not leave the defect fixed.
    r, u, a, b = 5, 2, 1, 1
    g = lambda t: (t * t) % 17
    defect = lambda x, y: (g((x + y) % r) - g(x) - g(y)) % 17
    assert defect(a, b) != defect((u * a) % r, (u * b) % r)

    # Negative control 2: a nonprimitive character has nonzero kernel, so
    # zero order cannot force t=0.
    r, scale, t = 6, 2, 3
    assert t != 0 and (scale * t) % r == 0

    # Negative control 3: nonnegativity of the inverse order is insufficient;
    # strict positivity is what excludes the endpoint v=1.
    v, inverse_order = Fraction(1), Fraction(0)
    assert v >= 0 and inverse_order >= 0 and v + inverse_order == 1
    assert not v < 1

    print("RUN151 source/finite audit PASS")
    print(f"source_hashes={len(EXPECTED)} anchors={anchor_count}")
    print(f"inertia_cancellation={inertia_cancellation} interval_checks={interval_checks}")
    print(f"cyclic_injectivity={cyclic_injectivity} downstream_anchors={len(downstream)}")
    print("negative_controls=3")
    print("scope=human weak-Stickelberger derivation; not Lean, full Jacobi, detector, or RH proof")


if __name__ == "__main__":
    main()
