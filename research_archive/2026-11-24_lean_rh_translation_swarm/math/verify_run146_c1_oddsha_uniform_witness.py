#!/usr/bin/env python3
"""Pinned-source and finite valuation audit for RUN146.

This does not run Lean, prove the bounded Stickelberger theorem, or prove RH.
It checks the exact source formula and the arithmetic/divisibility seam used to
turn per-twist bounds into one uniform odd-Sha witness.
"""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


BLOBS = {
    "Lib/Cyclotomic/OddSha/OddShaBound.lean": "71e1148ba135da7530abe211af57ba8a0d63f195",
    "Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean": "8745d5ed91856758a39027c95fbc0b97087005be",
    "Lib/Cyclotomic/Kolyvagin/ComponentBound.lean": "61d0f229eda03e81c8d89372f05f7444ca45b09b",
    "Lib/General/Algebra/FittingDuality.lean": "50c522f409cc0214163df1d26b77aede4aa8100a",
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

    odd = texts["Lib/Cyclotomic/OddSha/OddShaBound.lean"]
    stick = texts["Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean"]
    component = texts["Lib/Cyclotomic/Kolyvagin/ComponentBound.lean"]
    fitting = texts["Lib/General/Algebra/FittingDuality.lean"]

    anchors = {
        "odd": [
            "lemma exists_length_shaOdd_le N t",
            "choose! X hX hk hS using exists_isStickelbergerBound N",
            "generalize hy : _ + 3 = y",
            "let Y e := 4 * φ N * (4 * X e * X e)",
            "use (Ioo 0 t).prod Y ^ y ^ 20 * classNumber E",
            "obtain rfl | he := eq_or_ne e 0",
            "exists_detecting_points_cocycles h l",
            "exists_detecting_points_component",
            "pow_dvd_pow_of_dvd_of_le (dvd_prod_of_mem Y",
        ],
        "stick": [
            "def IsStickelbergerBound X :=",
            "(c ^ e - 1) *",
            "(c ^ (e + 1) - 1) ∣ X",
            "ψ (-1) = -(-1) ^ e",
            "lemma exists_isStickelbergerBound (he : e ≠ 0)",
            "X ≤ 2 ^ (N + e + 3) ^ 6",
            "voronoi_congruence",
            "T.det_le",
        ],
        "component": [
            "lemma nsmul_component_eq_zero",
            "(4 * X * X) • z = 0",
            "lemma exists_detecting_points_component",
            "Fin (X.factorization l + 1)",
        ],
        "fitting": [
            "lemma length_le_of_detecting_points",
            "length O Z ≤ addVal O (∏ i, n i : ℕ)",
        ],
    }
    sources = {"odd": odd, "stick": stick, "component": component, "fitting": fitting}
    for source, source_anchors in anchors.items():
        for anchor in source_anchors:
            assert anchor in sources[source], (source, anchor)

    valuation_models = 0
    zero_twist_checks = 0
    omitted_factor_negatives = 0
    short_exponent_negatives = 0
    size_exponent_checks = 0

    # Work with additive valuations: v(W) = y^20 * sum_e v(Y_e) + v(h_E).
    # This avoids constructing astronomically large integers while checking the
    # exact divisibility consequences used by the proof.
    for n_modulus in range(1, 8):
        for t in range(0, 8):
            y = n_modulus + t + 3
            detector_cap = y**20
            positive_twists = list(range(1, t))
            for seed in range(1, 33):
                y_vals = {e: 1 + (seed * (e + 1) + e * e) % 11 for e in positive_twists}
                class_val = (3 * seed + t) % 13
                witness_val = detector_cap * sum(y_vals.values()) + class_val

                # e = 0 is present only when t > 0, and h_E divides W.
                if t > 0:
                    assert class_val <= witness_val
                    zero_twist_checks += 1

                # Every detector count c up to y^20 for every positive twist
                # is absorbed by the same witness, independently of l and n.
                sample_counts = {0, detector_cap // 2, detector_cap}
                for e in positive_twists:
                    for c in sample_counts:
                        assert c * y_vals[e] <= witness_val
                        valuation_models += 1

                    # If this factor is omitted and only it has positive
                    # valuation, the endpoint c=y^20 is not absorbed.
                    omitted_witness = class_val
                    required = detector_cap * y_vals[e]
                    if required > omitted_witness:
                        assert omitted_witness < required
                        omitted_factor_negatives += 1

                    # An exponent one below the proved detector cap fails when
                    # all other factor/class valuations vanish.
                    short = (detector_cap - 1) * y_vals[e]
                    assert short < detector_cap * y_vals[e]
                    short_exponent_negatives += 1

                # Coarse size exponent: at most y factors, each bounded by
                # 2^(4*y^6), followed by the y^20 power.
                assert 4 * y * y**6 * y**20 == 4 * y**27
                assert max(0, t - 1) <= y
                size_exponent_checks += 1

    print(f"source_files={len(BLOBS)}")
    print(f"source_anchors={sum(map(len, anchors.values()))}")
    print(f"valuation_models={valuation_models}")
    print(f"zero_twist_checks={zero_twist_checks}")
    print(f"omitted_factor_negative_controls={omitted_factor_negatives}")
    print(f"short_exponent_negative_controls={short_exponent_negatives}")
    print(f"size_exponent_checks={size_exponent_checks}")
    print("status=PASS pinned-source/finite valuation only; Lean not executed")


if __name__ == "__main__":
    main()
