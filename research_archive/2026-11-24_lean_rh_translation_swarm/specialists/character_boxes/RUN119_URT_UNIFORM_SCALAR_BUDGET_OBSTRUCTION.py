#!/usr/bin/env python3
"""RUN119: replay the exact uniform-scalar budget obstruction.

This is a dynamic-search backtrack certificate: RUN118 remains a valid
pointwise theorem, but its native exponent is too large for the level-prime
allowedLoss budget.  No RH theorem is imported or claimed.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SWARM = HERE.parents[1]
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

SOURCE_BLOB = "6c864ef9fb80a810baa77b0206fbcf08ec03343a"

def main():
    source = SWARM / "math/2026-11-28_RUN119_UNIFORM_SCALAR_BUDGET_OBSTRUCTION.lean"
    q.req(q.queue.blob(source) == SOURCE_BLOB, "changed RUN119 source")
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    probes = [
        "Data.urt_uniform_scalar_exponent_gt_level_budget",
        "Data.urt_uniform_scalar_cap_not_budget_preserving",
    ]
    q.STAGES = [dict(
        path="math/2026-11-28_RUN119_UNIFORM_SCALAR_BUDGET_OBSTRUCTION.lean",
        module="URTUniformScalarBudgetObstruction",
        guard="RUN119_UNIFORM_SCALAR_BUDGET_OBSTRUCTION_GUARDS_OK",
        sha=SOURCE_BLOB,
        probes=probes,
    )]
    q.ROOTS = probes
    q.REQUIRED = probes + [
        "Data.m_eq_two_mul_varrho_add_two",
        "Data.cast_a",
    ]
    q.BANNED = [
        "Data.integral_forms_long",
        "star_inequality",
        "New.grh",
        "riemannHypothesis",
    ]
    q.TAIL = q.once(q.TAIL, '"EditorSquaredStarNativeEndpoint"',
                    '"URTUniformScalarBudgetObstruction"')
    q.TAIL = q.once(q.TAIL,
        "native joined candidate retains original A/B suppliers",
        "uniform scalar budget obstruction only; RUN118 remains valid locally")
    q.__file__ = str(Path(__file__).resolve())
    q.main()

if __name__ == "__main__":
    main()
