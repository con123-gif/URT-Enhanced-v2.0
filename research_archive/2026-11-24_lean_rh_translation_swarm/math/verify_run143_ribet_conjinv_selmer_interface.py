#!/usr/bin/env python3
"""Pinned-source and scalar-correction audit for RUN143.

This is not a Lean run.  It checks the literal caller/definition text and a
finite integer model of the conjugate-inverse cyclotomic correction.
"""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


BLOBS = {
    "New/Selmer/RibetElement.lean": "188eeb68d437bfa58bcc30042d4eee66c2111e18",
    "New/Selmer/Corepresentable.lean": "3e401695d96b8ea826d60dadf0174d366f85d37c",
    "New/Selmer/BlocksAndCocycles.lean": "2bc5a11b2127e4b46eb4f57bfc1bd12f64c1ef55",
    "New/Selmer/AptTupleDefs.lean": "ba41ff0e729d5182ac236911898dfd0865165f8c",
}


def git_blob(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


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
    core = texts["New/Selmer/Corepresentable.lean"]
    blocks = texts["New/Selmer/BlocksAndCocycles.lean"]
    apt = texts["New/Selmer/AptTupleDefs.lean"]

    anchors = {
        "ribet": [
            "lemma obeyingCocycles.mem_selmerModule",
            "Continuous (u x)",
            "choose k _ p H using exists_graph_subrepresentation u _ h",
            "IsLocallyConstant.iff_exists_open",
            "lemma isTraceIdeal_withConjInv",
            "(hu x).trace_conj",
            "choose d hd using (hw.cycInv_withConjInv O (j, false)).2",
            "sub_mem ((k (conjGal g)⁻¹).2 j)",
            "𝒥.smul_of_tower_mem",
            "have N : IsNewPlaces 0",
            "isTraceIdeal_withConjInv tri.isNewPlaces",
            "obeyingCocycles.mem_selmerModule hC U",
            "N.mem_selmerModule_of_tame_eq_zero",
            "tri.isNewPlaces.mem_selmerModule_of_tame_eq_zero",
        ],
        "core": [
            "def IsNewPlaces",
            "noncomputable abbrev withConjInv",
            "lemma IsNewPlaces.cycInv_withConjInv",
            "lemma IsNewPlaces.mem_selmerModule_of_tame_eq_zero",
            "c (withConjInv τ k) =",
            "inertiaAbove Sᶜ",
        ],
        "blocks": [
            "def obeyingCocycles",
            "lemma obeyingCocycles.exists_graph_subrepresentation",
            "(·.1.1 : Y.1 → _).Injective",
            "((u · g - 1) + a ^ k • v, c g) ∈ Y",
        ],
        "apt": [
            "structure IsConjSelfDual",
            "continuous : Continuous R",
            "trace_conj g",
        ],
    }
    sources = {"ribet": ribet, "core": core, "blocks": blocks, "apt": apt}
    for source, source_anchors in anchors.items():
        for anchor in source_anchors:
            assert anchor in sources[source], (source, anchor)

    models = 0
    terms = 0
    missing_congruence_controls = 0
    for prime in (2, 3, 5, 7):
        for nu in range(4):
            modulus = prime**nu
            # All representatives c = 1 mod p in a symmetric bounded range.
            for q in range(-3, 4):
                c = 1 + modulus * q
                for t in range(5):
                    for degree in range(6):
                        coefficients = [(-1) ** i * (i + 2) for i in range(degree + 1)]
                        traces = [3 * i - 4 for i in range(degree + 1)]
                        corrected = 0
                        base = 0
                        correction = 0
                        for i, (a_i, trace_i) in enumerate(zip(coefficients, traces)):
                            exponent = max(t - 1, 0) * i
                            delta = c**exponent - 1
                            assert delta % modulus == 0
                            d_i = delta // modulus
                            corrected += a_i * c**exponent * trace_i
                            base += a_i * trace_i
                            correction += modulus * a_i * d_i * trace_i
                            terms += 1
                        assert corrected == base + correction
                        models += 1

            # A deliberately noncongruent c cannot supply integral d(1).
            bad_c = 2
            if (bad_c - 1) % modulus != 0:
                assert (bad_c - 1) % modulus
                missing_congruence_controls += 1

    anchor_count = sum(map(len, anchors.values()))
    print(f"source_files={len(BLOBS)}")
    print(f"source_anchors={anchor_count}")
    print(f"scalar_correction_models={models}")
    print(f"scalar_correction_terms={terms}")
    print(f"missing_congruence_negative_controls={missing_congruence_controls}")
    print("status=PASS pinned-source/scalar model only; Lean not executed")


if __name__ == "__main__":
    main()
