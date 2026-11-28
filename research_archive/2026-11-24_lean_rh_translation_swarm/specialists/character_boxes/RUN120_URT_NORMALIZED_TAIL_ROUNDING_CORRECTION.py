#!/usr/bin/env python3
"""RUN120: replay the exact normalized-tail rounding correction.

RUN119 is staged unchanged first. The new leaf proves the independent
floor/ceiling slack interval and its compact level-prime specialization.
No RH theorem is imported or claimed.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SWARM = HERE.parents[1]
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

RUN119_BLOB = "82583a96d6f447e5ce7f9a1375156f1f2eaced79"
RUN120_BLOB = "2d1397a7a53efa74257190d50e44fa5068bfd5c0"

def main():
    run119 = SWARM / "math/2026-11-28_RUN119_UNIFORM_SCALAR_BUDGET_OBSTRUCTION.lean"
    run120 = SWARM / "math/2026-11-28_RUN120_NORMALIZED_TAIL_ROUNDING_CORRECTION.lean"
    q.req(q.queue.blob(run119) == RUN119_BLOB, "changed accepted RUN119")
    q.req(q.queue.blob(run120) == RUN120_BLOB, "changed RUN120 source")
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    probes = [
        "urt_floor_four_sub_ceil_three_bounds",
        "urt_normalized_tail_rounding_bounds",
        "Data.urt_level_normalized_tail_rounding_bounds",
    ]
    q.STAGES = [
        dict(
            path="math/2026-11-28_RUN119_UNIFORM_SCALAR_BUDGET_OBSTRUCTION.lean",
            module="URTUniformScalarBudgetObstruction",
            guard="RUN119_UNIFORM_SCALAR_BUDGET_OBSTRUCTION_GUARDS_OK",
            sha=RUN119_BLOB,
            probes=[
                "Data.urt_uniform_scalar_exponent_gt_level_budget",
                "Data.urt_uniform_scalar_cap_not_budget_preserving",
            ],
        ),
        dict(
            path="math/2026-11-28_RUN120_NORMALIZED_TAIL_ROUNDING_CORRECTION.lean",
            module="URTNormalizedTailRoundingCorrection",
            guard="RUN120_NORMALIZED_TAIL_ROUNDING_CORRECTION_GUARDS_OK",
            sha=RUN120_BLOB,
            probes=probes,
        ),
    ]
    q.ROOTS = probes
    q.REQUIRED = probes + [
        "Data.urt_uniform_scalar_exponent_gt_level_budget",
        "Data.roundUp_mem_Icc",
        "Data.m_eq_two_mul_varrho_add_two",
        "Int.sub_one_lt_floor",
        "Int.ceil_lt_add_one",
    ]
    q.BANNED = [
        "Data.integral_forms_long",
        "star_inequality",
        "New.grh",
        "riemannHypothesis",
    ]
    q.TAIL = q.once(q.TAIL, '"EditorSquaredStarNativeEndpoint"',
                    '"URTNormalizedTailRoundingCorrection"')
    q.TAIL = q.once(q.TAIL,
        "native joined candidate retains original A/B suppliers",
        "normalized tail rounding correction only; determinant prefix retained")
    q.__file__ = str(Path(__file__).resolve())
    q.main()

if __name__ == "__main__":
    main()
