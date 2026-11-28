#!/usr/bin/env python3
"""RUN116: replay the exact RUN113 junction after three compiler repairs.

Preserve the failed RUN113 receipt and source.  Reuse the authenticated
retained C2 workspace and the same six-root graph/audit.  This runner does
not import RUN112, add a scalar supplier, or claim RH closure.
"""
from pathlib import Path
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q


def main():
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    q.STAGES = [dict(
        path="math/2026-11-28_RUN116_HYBRID_INDEX_DIAGNOSTIC_REPAIR.lean",
        module="URTHybridIndexDiagnosticRepair",
        guard="RUN116_HYBRID_INDEX_REPAIR_GUARDS_OK",
        sha="c6ca847357c5bb9db54507afaa646ea1910213b7",
        probes=["Data.urt_indexLe_join", "Data.urt_indexLe_scalar",
                "Data.urt_indexLe_two_stage", "Data.urt_star_from_index_budget"])]
    q.ROOTS = ["run91_squared_star_inequality", "Data.urt_star_from_index_budget",
        "Data.exists_family_covolumeSq_le", "Data.urt_indexLe_join",
        "Data.urt_indexLe_scalar", "Data.urt_indexLe_two_stage"]
    q.REQUIRED = ["Data.urt_indexLe_join", "Data.urt_indexLe_scalar",
                  "Data.urt_indexLe_two_stage", "Data.IndexLe"]
    q.BANNED = ["Data.exists_family_covolumeSq_le", "Data.enough_forms",
                "Data.short_forms", "run91_squared_star_inequality",
                "Data.integral_forms_long", "Data.exists_indexDvd_fourierOp_pow",
                "New.grh", "riemannHypothesis"]
    q.TAIL = q.once(q.TAIL, '"EditorSquaredStarNativeEndpoint"',
                    '"URTHybridIndexDiagnosticRepair"')
    q.TAIL = q.once(q.TAIL,
        "native joined candidate retains original A/B suppliers",
        "RUN116 exact RUN113 diagnostic repair; C consumer separately audited; no hybrid existence or RH closure")
    q.__file__ = str(Path(__file__).resolve())
    q.main()


if __name__ == "__main__":
    main()
