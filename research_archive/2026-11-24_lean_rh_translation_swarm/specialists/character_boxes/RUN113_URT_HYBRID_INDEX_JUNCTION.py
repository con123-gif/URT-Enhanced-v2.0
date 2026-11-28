#!/usr/bin/env python3
"""RUN113: exact block-index junction and common-family C consumer.
PREPARED, not executed. Independent of pending scalar cap RUN112.
Reuse authenticated retained C2 workspace and strict six-root graph.
"""
from pathlib import Path
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def main():
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    q.STAGES = [dict(path="integration/2026-11-28_URT_HYBRID_INDEX_JUNCTION.lean",
        module="URTHybridIndexJunction",guard="URT_HYBRID_INDEX_GUARDS_OK",
        sha="3bdaf685073ebd25d5d6459452b4a500eadccb8e",
        probes=["Data.urt_indexLe_join","Data.urt_indexLe_scalar",
                "Data.urt_indexLe_two_stage","Data.urt_star_from_index_budget"])]
    q.ROOTS = ["run91_squared_star_inequality","Data.urt_star_from_index_budget",
        "Data.exists_family_covolumeSq_le","Data.urt_indexLe_join",
        "Data.urt_indexLe_scalar","Data.urt_indexLe_two_stage"]
    q.REQUIRED = ["Data.urt_indexLe_join","Data.urt_indexLe_scalar",
                  "Data.urt_indexLe_two_stage","Data.IndexLe"]
    q.BANNED = ["Data.exists_family_covolumeSq_le","Data.enough_forms",
                "Data.short_forms","run91_squared_star_inequality",
                "Data.integral_forms_long","Data.exists_indexDvd_fourierOp_pow",
                "New.grh","riemannHypothesis"]
    q.TAIL=q.once(q.TAIL,'"EditorSquaredStarNativeEndpoint"','"URTHybridIndexJunction"')
    q.TAIL=q.once(q.TAIL,"native joined candidate retains original A/B suppliers",
        "generic common-family index junction, C consumer separately audited; no hybrid existence or RH closure")
    q.__file__=str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
