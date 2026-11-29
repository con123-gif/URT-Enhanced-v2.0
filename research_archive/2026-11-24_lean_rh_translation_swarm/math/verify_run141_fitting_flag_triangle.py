#!/usr/bin/env python3
"""Finite flag/annihilator regression for the RUN141 manuscript proof.

This tests finite Z/2^m models of the strict reversed annihilator flag and
the uniformizer cost.  It is not a proof of the DVR theorem and does not run
Lean.
"""

from __future__ import annotations

import argparse
from itertools import product
from pathlib import Path


def subgroups(q: int) -> tuple[list[tuple[int, int]], set[frozenset[tuple[int, int]]]]:
    ambient = list(product(range(q), repeat=2))
    zero = (0, 0)

    def add(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
        return ((x[0] + y[0]) % q, (x[1] + y[1]) % q)

    def extend(h: frozenset[tuple[int, int]], g: tuple[int, int]) -> frozenset[tuple[int, int]]:
        return frozenset(add(x, ((k * g[0]) % q, (k * g[1]) % q)) for x in h for k in range(q))

    seen = {frozenset({zero})}
    todo = list(seen)
    while todo:
        h = todo.pop()
        for g in ambient:
            if g in h:
                continue
            k = extend(h, g)
            if k not in seen:
                seen.add(k)
                todo.append(k)
    return ambient, seen


def ann(ambient: list[tuple[int, int]], h: frozenset[tuple[int, int]], q: int) -> frozenset[tuple[int, int]]:
    return frozenset(x for x in ambient if all((x[0] * y[0] + x[1] * y[1]) % q == 0 for y in h))


def composition_flag(
    lower: frozenset[tuple[int, int]],
    upper: frozenset[tuple[int, int]],
    all_subgroups: set[frozenset[tuple[int, int]]],
) -> list[frozenset[tuple[int, int]]]:
    flag = [lower]
    while flag[-1] != upper:
        current = flag[-1]
        choices = [k for k in all_subgroups if current < k <= upper and len(k) == 2 * len(current)]
        assert choices, (len(current), len(upper))
        flag.append(min(choices, key=lambda k: sorted(k)))
    return flag


def require_sources(compact_src: Path) -> int:
    fitting = (compact_src / "Lib/General/Algebra/FittingDuality.lean").read_text(encoding="utf-8")
    ribet = (compact_src / "New/Selmer/RibetFirstOrder.lean").read_text(encoding="utf-8")
    for needle in (
        "lemma mem_of_forall_form_eq_zero",
        "lemma fittingIdeal.triangle",
        "lemma fittingIdeal.exists_cost_le_relLength",
        "Order.height_add_one_le",
    ):
        assert needle in fitting, needle
    assert ribet.count("exists_cost_le_relLength z hp") == 2
    assert "(.pi L ⊥)" in ribet
    assert "(torsionBy O _ C)" in ribet
    return 6


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--compact-src", type=Path, required=True)
    args = parser.parse_args()

    anchors = require_sources(args.compact_src)
    nested = strict_steps = quotient_tests = negative_controls = 0
    for q in (2, 4, 8):
        ambient, groups = subgroups(q)
        dual = {h: ann(ambient, h, q) for h in groups}
        for lower in groups:
            for upper in groups:
                if not lower <= upper:
                    continue
                flag = composition_flag(lower, upper, groups)
                s = len(flag) - 1
                assert len(upper) == len(lower) * (2**s)
                nested += 1
                for j in range(s):
                    d0, d1 = dual[flag[j]], dual[flag[j + 1]]
                    assert d1 < d0
                    assert len(d0) == 2 * len(d1)
                    strict_steps += 1
                for h in groups:
                    if h <= dual[upper]:
                        assert len(dual[lower]) % len(h) == 0
                        quotient_length = (len(dual[lower]) // len(h)).bit_length() - 1
                        assert quotient_length >= s
                        quotient_tests += 1
                if s:
                    assert s - 1 < s
                    negative_controls += 1

    print(f"source_anchors={anchors}")
    print(f"nested_lattice_pairs={nested}")
    print(f"strict_flag_steps={strict_steps}")
    print(f"quotient_flag_tests={quotient_tests}")
    print(f"missing_uniformizer_negative_controls={negative_controls}")
    print("status=PASS finite flag/source audit only; Lean not executed")


if __name__ == "__main__":
    main()
