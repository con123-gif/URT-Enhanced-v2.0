#!/usr/bin/env python3
"""Pinned-source and finite arithmetic audit for RUN145.

This does not invoke Lean or prove the block, Selmer, or odd-Sha estimates.
It checks their exact caller aggregation and multiplicities.
"""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


BLOBS = {
    "New/Selmer/RibetElement.lean": "188eeb68d437bfa58bcc30042d4eee66c2111e18",
    "New/Selmer/DeterminantBound.lean": "686d1d98ab6ce7bb70ff4f087d2a10cbae8b85df",
    "New/Selmer/TateTwistSteps.lean": "941e383bd401d51e8a8c2d856320ef61c7fa17e7",
    "New/Selmer/AptTupleDefs.lean": "ba41ff0e729d5182ac236911898dfd0865165f8c",
    "Lib/Cyclotomic/OddSha/OddShaBound.lean": "71e1148ba135da7530abe211af57ba8a0d63f195",
    "New/Selmer/RibetFirstOrder.lean": "a05cb18d1ee62520f104d41361099db4b23cbe1f",
    "New/Data/Magnitudes.lean": "306fe7e22378322422d11b1f8415fcdac75ffd6e",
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
    determinant = texts["New/Selmer/DeterminantBound.lean"]
    tate = texts["New/Selmer/TateTwistSteps.lean"]
    apt = texts["New/Selmer/AptTupleDefs.lean"]
    odd = texts["Lib/Cyclotomic/OddSha/OddShaBound.lean"]
    first = texts["New/Selmer/RibetFirstOrder.lean"]
    magnitudes = texts["New/Data/Magnitudes.lean"]

    anchors = {
        "ribet": [
            "lemma sum_blockLoss_le",
            "∑ i, O.normLength (blockLoss",
            "≤ 4 * card r * D.f * loss D ℓ",
            "relLength_add_length_inf _ (obeying",
            "relLength_mono (fun _ ↦ (·.1.1))",
            "length_mono (T := _ ⊓ _)",
            "hasTriangleCost_tateTwist tri N",
            "relLength_mono (H · · |>.1) le_rfl",
            "odd ℓ _ ⟨ζ, inferInstance⟩ e",
            "e.2.trans_le hJ.t_le",
            "l _ u' (·.elim m₀",
            "grw [hS, hJ.rank_mem.2",
        ],
        "determinant": [
            "abbrev blockLoss",
            "relLength",
            "(obeyingCocycles w u (ℓ ^ M))",
            "(obeying (crysRels u) _)",
        ],
        "tate": [
            "lemma hasTriangleCost_tateTwist",
            "relLength Z (obeying (crysRels",
            "length O (shaOdd",
            "HasTriangleCost Z (withConjInv τ) (withConjInv φ)",
        ],
        "apt": [
            "def SelmerLengthLe",
            "O.normLength (Module.length O",
            "≤ 10 * D.f * Fintype.card n * crudeUnit ℓ D + crudeUnit ℓ D",
        ],
        "odd": [
            "lemma exists_length_shaOdd_le",
            "∀ l [_L : ThePrime l] O",
            "∀ e < t, ∀ n",
            "Module.length O (shaOdd l E O e n) ≤ addVal O X",
        ],
        "first": [
            "lemma ribet_first_order",
            "b₀ + (∑ e, b e",
        ],
        "magnitudes": [
            "lemma k_add_t_add_one_le_h₂",
        ],
    }
    sources = {
        "ribet": ribet,
        "determinant": determinant,
        "tate": tate,
        "apt": apt,
        "odd": odd,
        "first": first,
        "magnitudes": magnitudes,
    }
    for source, source_anchors in anchors.items():
        for anchor in source_anchors:
            assert anchor in sources[source], (source, anchor)

    aggregation_models = 0
    odd_multiplicity_negative = 0
    omitted_row_block_negative = 0
    duplicated_selmer_cost_controls = 0
    final_absorption_checks = 0

    for t in range(7):
        for seed in range(64):
            b0 = (3 * seed + 1) % 11
            blocks = [(seed * (e + 2) + e * e + 1) % 13 for e in range(t)]
            selmer = (5 * seed + 2) % 17
            odd_cost = (7 * seed + 3) % 19

            lhs = (b0 + selmer) + sum(block + odd_cost for block in blocks)
            rhs = b0 + sum(blocks) + selmer + t * odd_cost
            assert lhs == rhs
            aggregation_models += 1

            if t > 1 and odd_cost > 0:
                assert b0 + sum(blocks) + selmer + odd_cost < rhs
                odd_multiplicity_negative += 1
            if b0 > 0:
                assert sum(blocks) + selmer + t * odd_cost < rhs
                omitted_row_block_negative += 1
            if t > 0 and selmer > 0:
                duplicated = b0 + sum(block + selmer + odd_cost for block in blocks) + selmer
                assert duplicated > rhs
                duplicated_selmer_cost_controls += 1

            # Coarse final absorption used by rowBudget: t < h2, rank >= 1.
            h2 = max(t + 1, 2)
            rank = 1 + seed % 5
            assert t * odd_cost <= rank * h2**27 * odd_cost
            final_absorption_checks += 1

    print(f"source_files={len(BLOBS)}")
    print(f"source_anchors={sum(map(len, anchors.values()))}")
    print(f"aggregation_models={aggregation_models}")
    print(f"odd_multiplicity_negative_controls={odd_multiplicity_negative}")
    print(f"omitted_row_block_negative_controls={omitted_row_block_negative}")
    print(f"duplicated_selmer_cost_controls={duplicated_selmer_cost_controls}")
    print(f"final_absorption_checks={final_absorption_checks}")
    print("status=PASS pinned-source/finite aggregation only; Lean not executed")


if __name__ == "__main__":
    main()
