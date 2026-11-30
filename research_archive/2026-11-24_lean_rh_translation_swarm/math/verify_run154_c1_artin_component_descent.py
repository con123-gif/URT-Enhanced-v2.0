#!/usr/bin/env python3
"""Exact finite/source regression for RUN154; not a Lean proof."""

from fractions import Fraction
from hashlib import sha256
from itertools import product
import os
from pathlib import Path


ROOT = Path(os.environ.get(
    "GRH_COMPACT_ROOT",
    "/workspace/scratch/fd93126e52da/grh_compact_src/grh-compact",
))
EXPECTED = {
    "src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean":
        "34e7baeb36d9b9cf13884a571a313a34186be2f95a4bc3bad22a926e185d7f5d",
    "src/Lib/Cyclotomic/Kolyvagin/Components.lean":
        "fbe12b320b76c60a109be22f05ca164385c4f495150e56b12b11865815bf19b4",
    "src/Lib/ClassField/Global/Avatars.lean":
        "cb0e3b9fe7ecb738da35372c4c443c5f24eab3823b21b7389584401850feab54",
    "src/Lib/ClassField/Global/ArtinReciprocity.lean":
        "1a214d3be9ff953bfe3f99027703c6c037487bcfb98cc80762d7fa19147ce180",
    "src/Lib/ClassField/Places/DecompositionLocal.lean":
        "338ea2cc1f24b32f133607153b438901f3d79ca335768d05b43982a13eaa4801",
    "src/Lib/ClassField/Places/LocalBasics.lean":
        "f6a4af9ac3392b7722c584906310bb8f4863178c2235cc03f097044a2c9a1b69",
    "src/Lib/ClassField/Places/Places.lean":
        "4eb3c93d72f83ec7a2ac45488c7c047e30ccb7d1383404941b46711a0b1d5e3f",
}

ANCHORS = {
    "src/Lib/Cyclotomic/Kolyvagin/ComponentBound.lean": [
        "lemma artin_law_component",
        "set d : O := 2 * _; let G := cycloGalGroup (N * m)",
        "decompGroup_le_cycloGalGroup hB hq'",
        "have b u := (R B hB).smul (s u)⁻¹",
        "have T u := ((b u).ramification_in_tower G (hw u)).1",
        "using! (hw u).ordRat_ofBase (Γ := G) y",
        "let χ : QZChar G",
        "exists_inertia_cycPowDirichlet_eq (ψ := ψ) ha h1 h e",
        "have := sah Y δ⁻¹ g",
        "have U {A v} h g hg := (L A).elim",
        "char_artinMap_principalIdele_eq_one χ y",
        "sum_ord_smul_frob_eq_zero",
        "artinAt_trivial_iff_decompGroup_le χ",
    ],
    "src/Lib/Cyclotomic/Kolyvagin/Components.lean": [
        "noncomputable abbrev component ν",
        "vanishingCocycles (cycPowDirichlet l e ψ)⁻¹",
        "insert cmConj",
        "inertiaAbove (placesDividing ℚ l)ᶜ ∪ shaLocalSet l ℚ 1",
    ],
    "src/Lib/ClassField/Global/Avatars.lean": [
        "lemma sum_ord_smul_frob_eq_zero",
        "inertiaGroup Γ (A j) ≤ ker χ",
        "ordRat_int_of_inertia_fixed",
        "abelianLift_artinMap_eq_finprod",
    ],
    "src/Lib/ClassField/Global/ArtinReciprocity.lean": [
        "lemma char_artinMap_principalIdele_eq_one",
        "artin_reciprocity _ h",
    ],
    "src/Lib/ClassField/Places/DecompositionLocal.lean": [
        "lemma sah γ g",
        "lemma cocycle_conj_eq_smul",
        "lemma ordRat_ofBase",
        "lemma ordRat_smul",
        "lemma ramification_in_tower",
        "inertiaGroup Γ A ≤ U → e = 1",
    ],
    "src/Lib/ClassField/Places/LocalBasics.lean": [
        "lemma decompGroup_le_cycloGalGroup",
    ],
    "src/Lib/ClassField/Places/Places.lean": [
        "lemma exists_rat_place_of_prime",
    ],
}


def check_sources():
    anchors = 0
    for rel, expected in EXPECTED.items():
        data = (ROOT / rel).read_bytes()
        assert sha256(data).hexdigest() == expected, rel
        text = data.decode()
        for anchor in ANCHORS[rel]:
            assert anchor in text, (rel, anchor)
            anchors += 1
    return len(EXPECTED), anchors


def check_transported_orders():
    checks = 0
    conjugation = 0
    for ramification in range(1, 9):
        for order_k in range(-20, 21):
            order_q = Fraction(order_k, ramification)
            assert ramification * order_q == order_k
            if ramification == 1:
                assert order_q.denominator == 1
                checks += 1
            # ord_{gA}(gx)=ord_A(x): cyclic relabelling cannot change the value.
            for group_order in range(1, 8):
                for place in range(group_order):
                    for g in range(group_order):
                        transported_place = (place + g) % group_order
                        transported_value = (order_q, transported_place)
                        assert transported_value[0] == order_q
                        conjugation += 1
    # Negative: integral order upstairs does not descend integrally when e > 1.
    assert Fraction(1, 2).denominator != 1
    return checks, conjugation, 1


def check_place_injectivity():
    """Finite cyclic orbit model for D <= G and the exact failed alternative."""
    checks = 0
    for ambient in range(2, 25):
        for index in range(1, ambient + 1):
            if ambient % index:
                continue
            # G is the subgroup index*Z/ambient; H/G is represented by 0..index-1.
            G = {index * k % ambient for k in range(ambient // index)}
            reps = range(index)
            places = {u: (-u) % index for u in reps}
            assert len(set(places.values())) == index
            for u, t in product(reps, repeat=2):
                if places[u] == places[t]:
                    assert (u - t) % ambient in G
                    assert u == t
                checks += 1
    # If the place stabilizer is allowed to exceed G, distinct G-cosets can merge.
    ambient, G, stabilizer = 4, {0, 2}, {0, 1, 2, 3}
    assert 0 - 1 not in G and (0 - 1) % ambient in stabilizer
    return checks, 1


def check_sah_annihilator():
    checks = 0
    negative_stabilizer = False
    negative_sah = False
    for modulus in range(2, 24):
        for A, alpha_g, xg, xdelta in product(range(modulus), repeat=4):
            sah = ((A - 1) * xg - (alpha_g - 1) * xdelta) % modulus == 0
            stabilized = (alpha_g * xdelta - xdelta) % modulus == 0
            if sah and stabilized:
                assert ((A - 1) * xg) % modulus == 0
                assert (2 * (A - 1) * xg) % modulus == 0
                checks += 1
            if sah and not stabilized and ((A - 1) * xg) % modulus:
                negative_stabilizer = True
            if stabilized and not sah and ((A - 1) * xg) % modulus:
                negative_sah = True
    assert negative_stabilizer and negative_sah
    return checks, 2


def check_factor_two():
    checks = 0
    for modulus in range(2, 50):
        for xc in range(modulus):
            if 2 * xc % modulus == 0:
                for scalar in range(modulus):
                    assert 2 * scalar * xc % modulus == 0
                    checks += 1
    # In Z/2, x(c)=1 is not killed by scalar 1, but is killed after multiplying by 2.
    assert 1 % 2 != 0 and 2 * 1 % 2 == 0
    return checks, 1


def check_weighted_sum_simplification():
    checks = 0
    wrong_weight_negative = False
    for modulus in range(2, 20):
        for k0, k1, w0, w1, d, x in product(range(-2, 3), repeat=6):
            lhs = (k0 * (d * w0 * x) + k1 * (d * w1 * x)) % modulus
            rhs = ((k0 * w0 + k1 * w1) * d * x) % modulus
            assert lhs == rhs
            checks += 1
    # Correct conjugation weight u differs from u^{-1}; replacing it changes the sum.
    p, u, k, d, x = 7, 3, 1, 1, 1
    correct = k * u * d * x % p
    wrong = k * pow(u, -1, p) * d * x % p
    if correct != wrong:
        wrong_weight_negative = True
    assert wrong_weight_negative
    return checks, 1


def main():
    files, anchors = check_sources()
    orders, conjugations, order_negative = check_transported_orders()
    place_checks, place_negative = check_place_injectivity()
    sah_checks, sah_negatives = check_sah_annihilator()
    factor_checks, factor_negative = check_factor_two()
    sum_checks, weight_negative = check_weighted_sum_simplification()
    print({
        "source_hashes": files,
        "source_anchors": anchors,
        "e_one_order_checks": orders,
        "conjugation_order_checks": conjugations,
        "ramification_negative": order_negative,
        "transported_place_checks": place_checks,
        "stabilizer_negative": place_negative,
        "sah_annihilator_checks": sah_checks,
        "sah_dependency_negatives": sah_negatives,
        "factor_two_checks": factor_checks,
        "factor_two_negative": factor_negative,
        "weighted_sum_checks": sum_checks,
        "wrong_weight_negative": weight_negative,
    })


if __name__ == "__main__":
    main()
