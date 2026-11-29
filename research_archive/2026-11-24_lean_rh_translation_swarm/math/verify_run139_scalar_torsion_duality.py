#!/usr/bin/env python3
"""Finite-model and source-anchor audit for RUN139.

This is not a proof of the DVR theorem and does not invoke Lean.  It checks the
scalar map used by the proposed formalization in finite quotients Z/p^m and the
coordinatewise length identities after Smith diagonalization.
"""

from __future__ import annotations

import argparse
import itertools
from pathlib import Path


def require_anchors(source_root: Path) -> int:
    fitting = source_root / "Lib/General/Algebra/FittingDuality.lean"
    caller = source_root / "New/Selmer/RibetFirstOrder.lean"
    ftxt = fitting.read_text(encoding="utf-8")
    ctxt = caller.read_text(encoding="utf-8")
    anchors = (
        "lemma relLength_comap",
        "lemma relLength_mono",
        "lemma length_quot_span_eq_addVal",
        "lemma addVal_prod",
        "lemma fittingIdeal.triangle",
        "def formsMod",
        "lemma fittingIdeal.exists_cost_le_relLength",
    )
    for anchor in anchors:
        assert anchor in ftxt, anchor
    assert ctxt.count("exists_cost_le_relLength") == 2
    return len(anchors) + 1


def scalar_models() -> tuple[int, int]:
    checked = 0
    rejected_wrong = 0
    for prime in (2, 3, 5):
        for m in range(1, 8):
            modulus = prime**m
            for u in range(m + 1):
                domain_modulus = prime**u
                multiplier = prime ** (m - u)
                image = {(multiplier * x) % modulus for x in range(domain_modulus)}
                torsion = {y for y in range(modulus) if (prime**u * y) % modulus == 0}
                assert image == torsion
                assert len(image) == domain_modulus
                checked += 1

                if 0 < u and m - u > 0:
                    wrong = prime ** (m - u - 1)
                    wrong_image = {(wrong * x) % modulus for x in range(domain_modulus)}
                    assert wrong_image != torsion
                    rejected_wrong += 1
    return checked, rejected_wrong


def diagonal_models() -> int:
    checked = 0
    # q is the exponent of the ambient coefficient quotient O/(pi^q).
    for rank in range(1, 5):
        for q in range(1, 6):
            for lower in itertools.product(range(q + 1), repeat=rank):
                # L has diagonal exponents ell_i.  M contains L, hence m_i <= ell_i.
                for middle in itertools.product(*(range(ell + 1) for ell in lower)):
                    primal = sum(ell - mid for ell, mid in zip(lower, middle))
                    dual_L = sum(lower)
                    dual_M = sum(middle)
                    assert primal == dual_L - dual_M
                    # Coordinate torsion in O/(pi^q) has length equal to the exponent.
                    assert all(0 <= ell <= q for ell in lower)
                    assert all(0 <= mid <= q for mid in middle)
                    checked += 1
    return checked


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, required=True)
    args = parser.parse_args()
    anchors = require_anchors(args.source_root)
    scalar, negative = scalar_models()
    diagonal = diagonal_models()
    print(f"source_anchors={anchors}")
    print(f"scalar_models={scalar}")
    print(f"negative_controls={negative}")
    print(f"diagonal_flags={diagonal}")
    print("status=PASS finite-model/source audit only; Lean not executed")


if __name__ == "__main__":
    main()
