#!/usr/bin/env python3
"""RUN121: replay normalized-tail pointwise and weighted domination.

Stages accepted RUN115, RUN119 and RUN120 unchanged, then proves that the
native M>=1 makes the rounded slack nonnegative and composes the resulting
pointwise cap with RUN115.  No RH theorem is imported or claimed.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SWARM = HERE.parents[1]
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

RUN115_BLOB = "691d98ffdba8a66d3aa5dcb4f3a169169138d4c0"
RUN119_BLOB = "82583a96d6f447e5ce7f9a1375156f1f2eaced79"
RUN120_BLOB = "72d9f8ef9b53c15e6c2d6bad09079e47791a6c37"
RUN121_BLOB = "b2ad8e0a1765658599b0697c8dbd2906172d9a93"


def main():
    sources = {
        "run115": SWARM / "math/2026-11-28_RUN115_TWO_STAGE_WEIGHTED_BUDGET.lean",
        "run119": SWARM / "math/2026-11-28_RUN119_UNIFORM_SCALAR_BUDGET_OBSTRUCTION.lean",
        "run120": SWARM / "math/2026-11-28_RUN120_NORMALIZED_TAIL_ROUNDING_CORRECTION.lean",
        "run121": SWARM / "math/2026-11-28_RUN121_NORMALIZED_TAIL_WEIGHTED_DOMINATION.lean",
    }
    for key, blob in [("run115", RUN115_BLOB), ("run119", RUN119_BLOB),
                      ("run120", RUN120_BLOB), ("run121", RUN121_BLOB)]:
        q.req(q.queue.blob(sources[key]) == blob, f"changed {key}")
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    roots = [
        "urt_floor_four_sub_ceil_three_nonneg",
        "urt_normalized_tail_le_unnormalized",
        "Data.urt_level_normalized_tail_le_unnormalized",
        "urt_normalized_weighted_cap_on",
    ]
    q.STAGES = [
        dict(
            path="math/2026-11-28_RUN115_TWO_STAGE_WEIGHTED_BUDGET.lean",
            module="URTMathRun115TwoStageBudget",
            guard="RUN115_TWO_STAGE_BUDGET_GUARDS_OK",
            sha=RUN115_BLOB,
            probes=[
                "RHMathRun115TwoStageBudget.weighted_cap_on",
                "RHMathRun115TwoStageBudget.aggregate_two_stage_budget",
            ],
        ),
        dict(
            path="math/2026-11-28_RUN119_UNIFORM_SCALAR_BUDGET_OBSTRUCTION.lean",
            module="URTUniformScalarBudgetObstruction",
            guard="RUN119_UNIFORM_SCALAR_BUDGET_OBSTRUCTION_GUARDS_OK",
            sha=RUN119_BLOB,
            probes=["Data.urt_uniform_scalar_exponent_gt_level_budget"],
        ),
        dict(
            path="math/2026-11-28_RUN120_NORMALIZED_TAIL_ROUNDING_CORRECTION.lean",
            module="URTNormalizedTailRoundingCorrection",
            guard="RUN120_NORMALIZED_TAIL_ROUNDING_CORRECTION_GUARDS_OK",
            sha=RUN120_BLOB,
            probes=[
                "urt_normalized_tail_rounding_bounds",
                "Data.urt_level_normalized_tail_rounding_bounds",
            ],
        ),
        dict(
            path="math/2026-11-28_RUN121_NORMALIZED_TAIL_WEIGHTED_DOMINATION.lean",
            module="URTNormalizedTailWeightedDomination",
            guard="RUN121_NORMALIZED_TAIL_WEIGHTED_DOMINATION_GUARDS_OK",
            sha=RUN121_BLOB,
            probes=roots,
        ),
    ]
    q.ROOTS = roots
    # RUN108's REQUIRED guard is evaluated in the final (aggregate) root.
    # Data-specific dependencies are instead checked in the Lean body guard
    # and the separately audited compact-data root.
    q.REQUIRED = [
        "urt_floor_four_sub_ceil_three_nonneg",
        "urt_normalized_tail_le_unnormalized",
        "urt_normalized_weighted_cap_on",
        "urt_normalized_tail_rounding_bounds",
        "RHMathRun115TwoStageBudget.weighted_cap_on",
        "Int.ceil_lt_add_one",
        "Int.le_floor",
    ]
    q.BANNED = [
        "Data.integral_forms_long",
        "star_inequality",
        "New.grh",
        "riemannHypothesis",
    ]
    q.TAIL = q.once(q.TAIL, '"EditorSquaredStarNativeEndpoint"',
                    '"URTNormalizedTailWeightedDomination"')
    q.TAIL = q.once(q.TAIL,
        "native joined candidate retains original A/B suppliers",
        "normalized weighted domination only; SAME-q transport, nested family, determinant prefix, terminal and human closure remain open")
    q.__file__ = str(Path(__file__).resolve())
    q.main()


if __name__ == "__main__":
    main()
