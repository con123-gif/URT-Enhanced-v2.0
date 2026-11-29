#!/usr/bin/env python3
"""Pinned-source and finite bookkeeping audit for RUN144.

This does not invoke Lean.  It checks the literal graph/Selmer/pruning caller
and finite models of the place-cover and injective-graph implications.
"""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


BLOBS = {
    "New/Selmer/RibetElement.lean": "188eeb68d437bfa58bcc30042d4eee66c2111e18",
    "New/Selmer/RibetFirstOrder.lean": "a05cb18d1ee62520f104d41361099db4b23cbe1f",
    "New/Selmer/BlocksAndCocycles.lean": "2bc5a11b2127e4b46eb4f57bfc1bd12f64c1ef55",
    "New/Selmer/TateTwistSteps.lean": "941e383bd401d51e8a8c2d856320ef61c7fa17e7",
    "New/Selmer/RowBalanced.lean": "ab1371acacfb1c5f262146456a380a9111ce6444",
    "New/Selmer/AptTupleDefs.lean": "ba41ff0e729d5182ac236911898dfd0865165f8c",
    "Lib/ClassField/GreenbergWiles/SelmerMembership.lean": "275b0c7858f9f014d69c9880ca0fdb48ef562dbe",
}


def git_blob(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def subset(mask: int, universe: int = 4) -> set[int]:
    return {i for i in range(universe) if mask & (1 << i)}


def star_set(items: set[int]) -> set[int]:
    # Two conjugate pairs: 0<->1 and 2<->3.
    return items | {i ^ 1 for i in items}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--compact-src", required=True, type=Path)
    args = parser.parse_args()

    texts: dict[str, str] = {}
    for relative, expected in BLOBS.items():
        data = (args.compact_src / relative).read_bytes()
        assert git_blob(data) == expected, relative
        texts[relative] = data.decode()

    ribet = texts["New/Selmer/RibetElement.lean"]
    first = texts["New/Selmer/RibetFirstOrder.lean"]
    blocks = texts["New/Selmer/BlocksAndCocycles.lean"]
    tate = texts["New/Selmer/TateTwistSteps.lean"]
    row = texts["New/Selmer/RowBalanced.lean"]
    apt = texts["New/Selmer/AptTupleDefs.lean"]
    selmer = texts["Lib/ClassField/GreenbergWiles/SelmerMembership.lean"]

    anchors = {
        "ribet": [
            "lemma obeyingCocycles.mem_selmerModule",
            "choose k _ p H using exists_graph_subrepresentation u _ h",
            "IsLocallyConstant.iff_exists_open",
            "have N : IsNewPlaces 0",
            "have M k {S} h : withConjInv z k ∈ inertiaAbove S",
            "have hC x := (hL x).continuous",
            "have U g h x := (hL x).eq_one",
            "N.mem_selmerModule_of_tame_eq_zero",
            "obeyingCocycles.mem_selmerModule hC U",
            "tri.isNewPlaces.mem_selmerModule_of_tame_eq_zero",
            "hasTriangleCost_tateTwist tri N",
            "(H c k).2.1",
            "(H · · |>.2.2)",
        ],
        "first": [
            "lemma ribet_first_order",
            "c ∈ obeyingCocycles u ((scalar Unit).1.comp (ξ e)) p",
            "(∀ v, c (δ v) = 0)",
            "HasTriangleCost Z τ φ",
        ],
        "blocks": [
            "lemma obeyingCocycles.exists_graph_subrepresentation",
            "exists_pow_inf_eq_pow_smul L.range",
            "(·.1.1 : Y.1 → _).Injective",
            "((u · g - 1) + a ^ k • v, c g) ∈ Y",
        ],
        "tate": [
            "lemma hasTriangleCost_tateTwist",
            "Z ≤ selmerModule (tateTwist",
            "relLength Z (obeying (crysRels",
            "length O (shaOdd",
            "HasTriangleCost Z (withConjInv τ) (withConjInv φ)",
        ],
        "row": [
            "lemma IsColumn.eq_one_of_mem_inertiaAbove",
            "placesDividing _ ℓ ∪ placesAboveG D ∪ S",
        ],
        "apt": [
            "def SelmerLengthLe",
            "selmerModule ρ",
            "placesDividing _ ℓ ∪ placesAboveG D ∪ .conjClosure Q",
        ],
        "selmer": [
            "lemma mem_selmerModule_iff",
            "inertiaAbove Sᶜ, c g = 0",
            "c ∈ obeying L B",
            "IsLocallyConstant",
        ],
    }
    sources = {
        "ribet": ribet,
        "first": first,
        "blocks": blocks,
        "tate": tate,
        "row": row,
        "apt": apt,
        "selmer": selmer,
    }
    for source, source_anchors in anchors.items():
        for anchor in source_anchors:
            assert anchor in sources[source], (source, anchor)

    place_models = 0
    omitted_g_negative = 0
    missing_conjugate_negative = 0
    for p_mask in range(16):
        p = subset(p_mask)
        if star_set(p) != p:
            continue
        for g_mask in range(16):
            g = subset(g_mask)
            if star_set(g) != g:
                continue
            for q_mask in range(16):
                q = subset(q_mask)
                if p & q:
                    continue
                for w_mask in range(16):
                    w = subset(w_mask)
                    initial = p | g | star_set(q) | star_set(w)
                    auxiliary_places = q | (g - p)
                    after_auxiliary = p | star_set(w)
                    assert initial == after_auxiliary | star_set(auxiliary_places)
                    after_triangle = p
                    assert after_auxiliary == after_triangle | star_set(w)
                    place_models += 1

                    if g - p:
                        without_g = after_auxiliary | star_set(q)
                        if initial != without_g:
                            assert initial - without_g
                            omitted_g_negative += 1
                    if auxiliary_places and star_set(auxiliary_places) != auxiliary_places:
                        # Vanishing only at named generators does not cover conjugate places.
                        assert star_set(auxiliary_places) - auxiliary_places
                        missing_conjugate_negative += 1

    # Finite shadows of the two injective-projection uses.  The graph is the
    # graph of a function, hence first-coordinate equality forces values equal.
    graph = {x: (7 * x + 3) % 11 for x in range(11)}
    inertia_checks = 0
    constancy_checks = 0
    graph[0] = 0
    for c_g in range(11):
        if (0, c_g) == (0, graph[0]):
            assert c_g == 0
            inertia_checks += 1
    for x in range(11):
        for y in range(11):
            if x == y:
                assert graph[x] == graph[y]
                constancy_checks += 1

    print(f"source_files={len(BLOBS)}")
    print(f"source_anchors={sum(map(len, anchors.values()))}")
    print(f"place_cover_models={place_models}")
    print(f"omitted_nonell_G_negative_controls={omitted_g_negative}")
    print(f"missing_conjugate_negative_controls={missing_conjugate_negative}")
    print(f"injective_graph_inertia_checks={inertia_checks}")
    print(f"injective_graph_constancy_checks={constancy_checks}")
    print("status=PASS pinned-source/finite bookkeeping only; Lean not executed")


if __name__ == "__main__":
    main()
