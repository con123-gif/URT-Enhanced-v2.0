#!/usr/bin/env python3
"""Source and finite-algebra regression for RUN142.

This does not run Lean and does not prove the Fitting-ideal inclusions.  It checks
the pinned caller text and the exact coefficient/valuation bookkeeping after
those inclusions.
"""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


RIBET_BLOB = "a05cb18d1ee62520f104d41361099db4b23cbe1f"
FITTING_BLOB = "50c522f409cc0214163df1d26b77aede4aa8100a"


def git_blob(data: bytes) -> str:
    header = f"blob {len(data)}\0".encode()
    return hashlib.sha1(header + data).hexdigest()


def valuation(n: int, p: int) -> int:
    assert n != 0
    out = 0
    while n % p == 0:
        out += 1
        n //= p
    return out


def shift(poly: dict[tuple[int, ...], int], monomial: tuple[int, ...], scale: int):
    return {
        tuple(a + b for a, b in zip(exp, monomial)): scale * coeff
        for exp, coeff in poly.items()
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--compact-src", type=Path, required=True)
    args = parser.parse_args()

    ribet_path = args.compact_src / "New/Selmer/RibetFirstOrder.lean"
    fitting_path = args.compact_src / "Lib/General/Algebra/FittingDuality.lean"
    ribet_bytes = ribet_path.read_bytes()
    fitting_bytes = fitting_path.read_bytes()
    assert git_blob(ribet_bytes) == RIBET_BLOB
    assert git_blob(fitting_bytes) == FITTING_BLOB
    ribet = ribet_bytes.decode()
    fitting = fitting_bytes.decode()

    anchors = [
        "have ⟨e, K, l, v₁, hL, D₁⟩ := exists_cost_le_relLength z hp hN (.pi L ⊥)",
        "have ⟨T, t, hv, D₂⟩ := triangle (C • X ·)",
        "mem_of_forall_form_eq_zero hp",
        "have l' := le_sup_of_le_left",
        "exists_cost_le_relLength z hp (l' <| l <| hN ·) (torsionBy O _ C)",
        "sub_mem (@hC (C • z g)",
        "M.smul_of_tower_mem C",
        "⟨(e * C ^ #I) • d₄",
        "grw [v₄, v₁, add_add_add_comm, h₃ _ (Z l')",
        "D₁ _ (D₂ _ D₄)",
        "simpa [prod_smul, mul_smul]",
    ]
    for anchor in anchors:
        assert anchor in ribet, anchor
    assert "lemma fittingIdeal.sup_smul_top_le" in fitting
    assert "lemma fittingIdeal.triangle" in fitting

    coefficient_models = 0
    augmentation_terms = 0
    transfer_checks = 0
    missing_i_negative = 0
    missing_s_negative = 0

    for p in (2, 3, 5):
        for card_i in range(5):
            for card_s in range(5):
                variables = max(card_i, 1)
                x_i = tuple(1 if j < card_i else 0 for j in range(variables))
                zero = (0,) * variables
                # Six deterministic nonconstant augmentation terms per model.
                q_support = []
                for j in range(6):
                    exp = [0] * variables
                    exp[j % variables] = 2 + j // variables
                    q_support.append(tuple(exp))

                for e_exp in range(4):
                    for f_exp in range(4):
                        for c_exp in range(4):
                            e = p**e_exp
                            f = p**f_exp
                            c = p**c_exp
                            q = {exp: (idx + 1) * p for idx, exp in enumerate(q_support)}
                            d4 = dict(q)
                            d4[zero] = f * c**card_s

                            # q has zero constant coefficient, so augmentation preserves it.
                            assert q.get(zero, 0) == 0
                            assert d4[zero] == f * c**card_s
                            augmentation_terms += len(q)

                            g = {exp: e * c**card_i * coeff for exp, coeff in d4.items()}
                            left = shift(d4, x_i, e * c**card_i)
                            right = shift(g, x_i, 1)
                            assert left == right
                            transfer_checks += 1

                            actual = valuation(g[zero], p)
                            expected = e_exp + f_exp + (card_i + card_s) * c_exp
                            assert actual == expected
                            coefficient_models += 1

                            if c_exp and card_i:
                                assert actual > e_exp + f_exp + card_s * c_exp
                                missing_i_negative += 1
                            if c_exp and card_s:
                                assert actual > e_exp + f_exp + card_i * c_exp
                                missing_s_negative += 1

    print(f"source_anchors={len(anchors)}")
    print(f"coefficient_models={coefficient_models}")
    print(f"augmentation_terms={augmentation_terms}")
    print(f"triangle_transfer_checks={transfer_checks}")
    print(f"missing_I_cost_negative_controls={missing_i_negative}")
    print(f"missing_s_cost_negative_controls={missing_s_negative}")
    print("status=PASS source/algebra model only; Lean not executed")


if __name__ == "__main__":
    main()
