#!/usr/bin/env python3
"""Source and line-accounting audit for the selected RUN140 Fitting route.

This does not compile Lean.  It verifies that the selected prepared candidate
keeps the original strict-drop/uniformizer structure, removes Noetherian
induction, exposes the complete original conclusion, and has exactly two live
RibetFirstOrder call sites.
"""

from __future__ import annotations

import argparse
from pathlib import Path


def lean_code_lines(text: str) -> int:
    """Count nonblank Lean lines after nested block/line comment removal."""
    depth = 0
    count = 0
    for line in text.splitlines():
        out: list[str] = []
        i = 0
        in_string = False
        while i < len(line):
            pair = line[i : i + 2]
            if depth:
                if pair == "/-":
                    depth += 1
                    i += 2
                elif pair == "-/":
                    depth -= 1
                    i += 2
                else:
                    i += 1
            elif not in_string and pair == "/-":
                depth += 1
                i += 2
            elif not in_string and pair == "--":
                break
            else:
                ch = line[i]
                if ch == '"' and (i == 0 or line[i - 1] != "\\"):
                    in_string = not in_string
                out.append(ch)
                i += 1
        if "".join(out).strip():
            count += 1
    return count


def require(text: str, needles: tuple[str, ...], label: str) -> None:
    for needle in needles:
        assert needle in text, f"{label}: missing {needle}"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--compact-src", type=Path, required=True)
    args = parser.parse_args()

    math = args.repo / "research_archive/2026-11-24_lean_rh_translation_swarm/math"
    candidate_path = math / "2026-11-29_DIRECT_FITTING_FINITE_BUDGET.lean"
    bridge_path = math / "2026-11-29_DIRECT_FITTING_COST_NATIVE_BRIDGE.lean"
    flag_path = math / "2026-11-29_DIRECT_FITTING_ANNIHILATOR_FLAG.md"
    scalar_path = math / "2026-11-29_RUN139_C1_SCALAR_TORSION_DUALITY.md"
    source_path = args.compact_src / "Lib/General/Algebra/FittingDuality.lean"
    caller_path = args.compact_src / "New/Selmer/RibetFirstOrder.lean"

    candidate = candidate_path.read_text(encoding="utf-8")
    bridge = bridge_path.read_text(encoding="utf-8")
    flag = flag_path.read_text(encoding="utf-8")
    scalar = scalar_path.read_text(encoding="utf-8")
    source = source_path.read_text(encoding="utf-8")
    caller = caller_path.read_text(encoding="utf-8")

    require(candidate, (
        "lemma cost_finite",
        "lemma cost_bounded",
        "lemma exists_cost_le_relLength",
        "Order.height_add_one_le",
        "mem_of_forall_form_eq_zero",
        "WfDvdMonoid.induction_on_irreducible",
        "fittingIdeal.mul_mem_of_smul_mem",
        "#print axioms cost_finite",
        "#print axioms cost_bounded",
        "#print axioms exists_cost_le_relLength",
    ), "finite candidate")
    assert "IsNoetherian.induction" not in candidate
    assert "smithNormal" not in candidate
    assert "torsionBy_eq_span_singleton" not in candidate

    require(source, (
        "lemma mem_of_forall_form_eq_zero",
        "lemma fittingIdeal.exists_cost_le_relLength",
        "Order.height_add_one_le",
        "IsNoetherian.induction",
        "WfDvdMonoid.induction_on_irreducible",
    ), "compact source")
    require(flag, ("reversed chain", "STRICT", "pE<=L"), "flag route")
    require(scalar, ("torsionBy_eq_span_singleton", "Smith-coordinate"), "scalar route")
    require(bridge, ("cost_of_finite_generators", "cost_of_extracted_lattice"), "conditional bridge")

    live_calls = caller.count("exists_cost_le_relLength z hp")
    assert live_calls == 2, live_calls

    print(f"selected_physical_lines={len(candidate.splitlines())}")
    print(f"selected_nonblank_lines={sum(bool(x.strip()) for x in candidate.splitlines())}")
    print(f"selected_code_lines={lean_code_lines(candidate)}")
    print(f"conditional_bridge_code_lines={lean_code_lines(bridge)}")
    print(f"fitting_duality_file_code_lines={lean_code_lines(source)}")
    print(f"actual_ribet_calls={live_calls}")
    print("route=finite-budget strict-drop; alternatives retained as fallback evidence")
    print("status=PASS source/accounting audit only; Lean not executed")


if __name__ == "__main__":
    main()
