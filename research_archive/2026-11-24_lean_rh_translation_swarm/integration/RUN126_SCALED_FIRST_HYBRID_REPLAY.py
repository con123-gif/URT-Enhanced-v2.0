#!/usr/bin/env python3
"""Integration RUN126: actual RUN125 binder diagnostic and audit scaled-first hybrid, 29 Nov 2026.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
24 connector preflight checks of pinned stage inputs, guard/axiom strings,
and RUN108 tail anchors completed. No local Lean replay. The accepted
RUN116 repair is staged under the original module name required by audit
RUN122, with the repaired source bytes pinned, not the rejected RUN113.
The common-q witness and row consumer are separate roots: a conditional
consumer need not depend on the existential proof that supplies its q.
Do not require unrelated rounding or control roots in the final mask.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"specialists"/"character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def main():
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc","changed RUN108")
    q.STAGES = [
  {
    "path": "math/2026-11-28_RUN116_HYBRID_INDEX_DIAGNOSTIC_REPAIR.lean",
    "module": "URTHybridIndexJunction",
    "guard": "RUN116_HYBRID_INDEX_REPAIR_GUARDS_OK",
    "sha": "c6ca847357c5bb9db54507afaa646ea1910213b7",
    "probes": [
      "Data.urt_indexLe_join",
      "Data.urt_indexLe_scalar"
    ]
  },
  {
    "path": "integration/2026-11-29_COMMON_Q_BINDER_REPAIR.lean",
    "module": "URTCommonQNormalizationTransport",
    "guard": "COMMON_Q_TRANSPORT_GUARDS_OK",
    "sha": "46e8f1e9cb7d4db9a101b698690c79c1f5bd7e77",
    "probes": [
      "Data.urt_short_forms_common_q",
      "Data.urt_short_forms_original_bridge",
      "Data.urt_scaled_projectedPoincare_integral"
    ]
  },
  {
    "path": "audit/2026-11-28_RUN122_FIXED_POWER_TAIL_INDEX.lean",
    "module": "URTFixedPowerTailIndex",
    "guard": "FIXED_POWER_TAIL_GUARDS_OK",
    "sha": "0d0029de07c27f54c18a6dbc9f4be726b77935c1",
    "probes": [
      "urt_fixed_level_margin",
      "urt_fixed_collision_margin",
      "Data.urt_indexLe_fixed_power_tail"
    ]
  },
  {
    "path": "integration/2026-11-29_SCALED_FIRST_HYBRID.lean",
    "module": "URTCommonQFixedTailHybrid",
    "guard": "SCALED_FIRST_GUARDS_OK",
    "sha": "ff1f856466175e312f2b419962789cc945f21895",
    "probes": [
      "Data.audit_scaled_first_q_row",
      "Data.audit_scaled_first_q_tail",
      "Data.urt_indexLe_scaled_first_hybrid"
    ]
  }
]
    q.ROOTS = ["Data.short_forms","Data.urt_short_forms_common_q",
        "Data.urt_short_forms_original_bridge","Data.urt_scaled_projectedPoincare_integral",
        "Data.urt_indexLe_fixed_power_tail","Data.urt_indexLe_scaled_first_hybrid"]
    q.REQUIRED = ["Data.urt_indexLe_scaled_first_hybrid","Data.audit_scaled_first_q_tail",
        "Data.audit_scaled_first_q_row","Data.urt_scaled_projectedPoincare_integral",
        "Data.urt_indexLe_fixed_power_tail","Data.urt_indexLe_scalar","Data.urt_indexLe_join"]
    q.BANNED = ["New.grh","riemannHypothesis","Data.short_forms"]
    q.TAIL = q.once(q.TAIL,'"EditorSquaredStarNativeEndpoint"','"URTCommonQFixedTailHybrid"')
    q.TAIL = q.once(q.TAIL,'wanted=set(roots+REQUIRED+BANNED)',
        'wanted=set(roots+REQUIRED+BANNED)\n        paired=dict(shared=0,old_only=0,new_only=0)')
    q.TAIL = q.once(q.TAIL,'row=json.loads(line)',
        'row=json.loads(line)\n                m=row["root_mask"]\n                a,b=bool(m&1),bool(m&4)\n                if a and b: paired["shared"]+=1\n                elif a: paired["old_only"]+=1\n                elif b: paired["new_only"]+=1')
    q.TAIL = q.once(q.TAIL,'native.dump(out/"six_root_comparison.json",{"checks":checks,"masks":masks,',
        'checks["common_q_in_bridge"]=bool(masks[roots[1]]&4)\n        checks["old_short_absent_bridge"]=not bool(masks[roots[0]]&4)\n        for n in BANNED[:2]: checks[n+":absent_all"]=masks[n]==0\n        native.dump(out/"six_root_comparison.json",{"checks":checks,"masks":masks,"paired_short_forms":paired,')
    q.TAIL = q.once(q.TAIL,"native joined candidate retains original A/B suppliers",
        "common-q and conditional fixed-power row-to-index transport; actual prime gauge margins, nested rank and human proof open")
    q.__file__ = str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
