#!/usr/bin/env python3
"""RUN115: exact weighted aggregation for the two-stage index bypass.

Diagnostic repair after Actions run 46182713630. Reuse the authenticated RUN108 retained compact
workspace and strict multi-root graph.  This is only the scalar-budget join;
it neither repairs RUN112 nor asserts the hybrid family or RH closure.
"""
from pathlib import Path
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q


def main():
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    q.STAGES = [dict(
        path="math/2026-11-28_RUN115_TWO_STAGE_WEIGHTED_BUDGET.lean",
        module="URTMathRun115TwoStageBudget",
        guard="RUN115_TWO_STAGE_BUDGET_GUARDS_OK",
        sha="691d98ffdba8a66d3aa5dcb4f3a169169138d4c0",
        probes=[
            "RHMathRun115TwoStageBudget.weighted_cap_on",
            "RHMathRun115TwoStageBudget.weighted_cap_all",
            "RHMathRun115TwoStageBudget.two_stage_total_budget",
            "RHMathRun115TwoStageBudget.nonnegative_weight_is_necessary",
            "RHMathRun115TwoStageBudget.aggregate_two_stage_budget",
        ])]
    q.ROOTS = [
        "RHMathRun115TwoStageBudget.weighted_cap_on",
        "RHMathRun115TwoStageBudget.weighted_cap_all",
        "RHMathRun115TwoStageBudget.two_stage_total_budget",
        "RHMathRun115TwoStageBudget.nonnegative_weight_is_necessary",
        "RHMathRun115TwoStageBudget.aggregate_two_stage_budget",
    ]
    q.REQUIRED = [
        "RHMathRun115TwoStageBudget.weighted_cap_on",
        "RHMathRun115TwoStageBudget.two_stage_total_budget",
        "RHMathRun115TwoStageBudget.aggregate_two_stage_budget",
    ]
    q.BANNED = ["New.grh", "star_inequality", "riemannHypothesis"]
    q.TAIL = q.once(q.TAIL, '"EditorSquaredStarNativeEndpoint"',
                    '"URTMathRun115TwoStageBudget"')
    q.TAIL = q.once(q.TAIL,
        "native joined candidate retains original A/B suppliers",
        "weighted scalar aggregation only; RUN112 repair, hybrid existence, terminal and human RH closure remain open")
    q.__file__ = str(Path(__file__).resolve())
    q.main()


if __name__ == "__main__":
    main()
