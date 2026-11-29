#!/usr/bin/env python3
"""RUN120 acceleration: nine-root confluence replay, PREPARED, not executed.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Latest mission/spine/ledger and all five URT checkpoints read.
Native baseline 46167991747 retained.
Actual run 46226576105 completed 29 Nov 05:14:56 UTC, PASS 1181.71s.
Seven-root receipts: union e9581f8c0de0e89a19b7f95d521507a008362ca1,
delta 8ddb7ea642149ae9a9fb7cc222583f8bf3f7271b, audit-6
112e7238894afc7376f59534c8dc0c7a67bc92cd, guards
f8acf92cea0971e755b5122e74722cf4184d20c2. Executed connector JS
reconciliation of all seven histogram root counts, five pair differences,
63 true guards, four deliberately corrupted receipts rejected.
Terminal 207906 nodes, 8758341 edges, zero missing, bodyMissing, unresolved,
nonstandard axioms, sorry or unsafe. Baseline difference 47 removed,
128 added, net +81. This is summary reconciliation, not raw graph traversal.
Old B4 rank remains via comparison forms: peer 77d1a648 handles it.
Peer kernel cf70350e handles A1/A2; do not duplicate either.
Editor paired C receipt 46222971575 (guards blob ccadff66dc13c89963defbeda9d6b1391e63bc77),
terminal 207868. Recompute resistance after B4 PASS: one exact confluence
candidate (RUN119), four proof-expression merges; no new arithmetic,
no repeated derivations or independent duplicate build. Append only the
five editor stages not in B4 parent, then one common module.
Preserve both parents and seven earlier roots, audit nine roots. Observe
old first height and deep B paths rather than assume they disappear.
No new Lean execution in this run; no general O(N) discovery claim.
"""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
import RUN118_B4_GRAPH_VISIBILITY_REPLAY as b4
q=b4.q

def main():
    q.req(q.queue.blob(Path(b4.__file__))=="1a3acff63298262e61f2a6a7f480692c325ed010","changed B4 driver")
    q.req(q.queue.blob(HERE.parents[2]/"specialists/proof_editor/RUN128_EDITOR_PAIRED_RELATIVE_REPLAY.py")=="5405a5d04be1588714192e0c96653e10a658e70a","changed editor stage source")
    b4.configure()
    q.STAGES += [
        dict(path="specialists/proof_editor/2026-11-29_SIGNED_EVENTUAL_SCALAR_TOWER_REPAIR.lean",
             module="EditorSignedEventualDeterminant",guard="EDITOR_EVENTUAL_GUARDS_OK",
             sha="2bf9e951a8928ac747c5386b84a803b89f368548",
             probes=["editor_one_determinant_eventual","Data.editor_eventual_integral_forms_long_original_bridge"]),
        dict(path="specialists/proof_editor/2026-11-28_JOINT_FIT_PAIRED_DETERMINANT.lean",
             module="EditorJointFitPairedDeterminant",guard="EDITOR_FIT_GUARDS_OK",
             sha="c582c7406d98842955623a172fca9e739d02151b",
             probes=["Data.editor_fit_integral_forms_long_original_bridge"]),
        dict(path="specialists/proof_editor/2026-11-29_PAIRED_C_ENTRY_DET_REPAIR.lean",
             module="EditorPairedDeterminantLocalLimit",guard="EDITOR_PAIRED_LOCAL_LIMIT_GUARDS_OK",
             sha="4699ac5ddbfc7bd7ba1c6a5b4e8e19075d72b24e",
             probes=["editor_one_determinant_paired_eventual","editor_one_determinant_paired_uniform_eventual"]),
        dict(path="specialists/proof_editor/2026-11-29_PAIRED_C_CALLER_ALIAS_REPAIR.lean",
             module="EditorPairedFitLongFormsCaller",guard="EDITOR_PAIRED_CALLER_GUARDS_OK",
             sha="fd3d545283ab85e01f9e74dbb7d5473808f87b1e",
             probes=["Data.editor_paired_fit_integral_forms_long_original_bridge"]),
        dict(path="specialists/proof_editor/RUN128_PAIRED_RELATIVE_TERMINAL.lean",
             module="Editor128PairedRelativeTerminal",guard="EDITOR128_PAIRED_RELATIVE_GUARDS_OK",
             sha="405d3368b1fe7be586615a0213f93f5d65351f34",
             probes=["Data.editor_paired_first_height_bridge","Data.editor128_paired_relative_C",
                     "editor128_paired_relative_star","editor128_paired_relative_primeError",
                     "editor128_paired_relative_right_half","editor128_paired_relative_zeta_line"])
    ]

    final="run119_a2_b4_paired_relative_zeta_line"
    transports=[ "run119_a2_b4_paired_relative_"+s for s in ("star","primeError","right_half","zeta_line")]
    q.STAGES.append(dict(path="specialists/on_acceleration/compact/RUN119_CONFLUENT_A2_B4_PAIRED_C.lean",
        module="Run119ConfluentA2B4PairedC", guard="RUN119_BOTH_ROUTES_CONFLUENT_ALL_NINE_ROOTS_VISIBLE",
        sha="5299c281047529c102906b5db42687943214a31d", probes=transports))
    q.req(len({s["module"] for s in q.STAGES})==len(q.STAGES),"duplicate stage")
    q.ROOTS=list(q.ROOTS)+["editor128_paired_relative_zeta_line",final]
    q.req(len(q.ROOTS)==9 and len(set(q.ROOTS))==9,"wrong roots")
    retired=["Data.heightLe_volume_rows","Data.dep96_relative_C"]+[
        "run126_a2_b4_relative_"+s for s in ("star","primeError","right_half","zeta_line")]
    q.REQUIRED=[n for n in q.REQUIRED if n not in retired]+[
        "Data.editor_paired_first_height_bridge","Data.editor_paired_fit_heightLe_volume_rows",
        "Data.editor_pairedFitDetIndex_of_fit","Data.editor_fitDetIndex_of_eventual",
        "Data.editor_eventual_detIndex_of_index","editor_one_determinant_paired_eventual",
        "editor_le_one_of_forall_gt","Data.crude_rows","Data.editor128_paired_relative_C"]+transports
    q.BANNED+=["run126_a2_b4_relative_zeta_line","editor128_paired_relative_zeta_line"]
    q.TAIL=q.once(q.TAIL,'"Run118B4AuditUmbrella",roots,rawgraph',
                  '"Run119ConfluentA2B4PairedC",roots,rawgraph')
    q.TAIL=q.once(q.TAIL,'        masks={n:0 for n in wanted}',
                  '        wanted.update('+repr(retired)+')\n        masks={n:0 for n in wanted}')
    q.TAIL=q.once(q.TAIL,'pairs=[(0,6),(1,6),(2,6),(3,6),(4,6)]',
                  'pairs=[(0,8),(1,8),(2,8),(3,8),(4,8),(6,8),(7,8)]')
    q.TAIL=q.once(q.TAIL,'counts[:6]==[207825,207835,207845,207837,207847,206956]',
                  'counts[:8]==[207825,207835,207845,207837,207847,206956,207906,207868]')
    q.TAIL=q.once(q.TAIL,'expected_edges=[8747620,8749037,8750169,8749267,8750399,8695277]',
                  'expected_edges=[8747620,8749037,8750169,8749267,8750399,8695277,8758341,8751301]')
    q.TAIL=q.once(q.TAIL,'native.dump(out/"a2_b4_relative_delta.json",',
                  'native.dump(out/"confluent_delta.json",')
    q.__file__=str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()

# RESUME HERE: inspect actual run of rh-compact-confluent-a2-b4-paired-c-20261129,
# Run119ConfluentA2B4PairedC.log and nine-root audit/delta. Repair first actual
# compiler/guard obstruction, or reconcile all nine parent masks. HANDOFF
# editor/positivity/kernel/dependency/integration. Human A1-C3 OPEN.
