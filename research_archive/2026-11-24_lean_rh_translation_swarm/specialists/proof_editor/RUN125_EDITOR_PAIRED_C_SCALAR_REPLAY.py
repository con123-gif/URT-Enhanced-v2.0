#!/usr/bin/env python3
"""Editor paired C caller replay, 29 November 2026 — actual scalar-tower diagnostic repair.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.

Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e, five mandatory lightning
checkpoints, AGENTS and relevant swarm instructions reviewed. Actual jobs
46167991747 and 46180107827 retrieved: all completed success; preserve
both terminal graphs. Original C still uses actual signed volume heights.
Native LongForms blob 9eff36cf003ac398fbd24361e80e95a03d0b0e05 read;
both original statement and actual common-completion caller matched.

Dynamic route: first consider propagating the paired candidate into star.
Backtrack: none of its four dependent modules has a native receipt, so
terminal transport would introduce unresolved compilation premises. Keep
the original C and RUN111 live. Next select shared-cache local replay,
reusing the existing RUN108 runner rather than a new build. The uniform
and paired candidates merge only at the complete original C type;
the signed, fit-specific and local-limit modules are staged once.
Do not require intermediate control-only uniform lemmas in the final
root (RUN121 peer graph guard error demonstrates why). Report old names
as observed masks rather than requiring unsupported global absence.
Compare both old/new pairs in a single membership pass including numeric
names. If any compile/axiom/type/graph guard fails, use first diagnostic
and do not attempt terminal join. No claim of proof-search O(N).


RUN125 actual diagnostic and dynamic backtrack (29 Nov).
State compute/rh-compact-editor-paired-c-20261128/status.json blob
d90d87aa44221f90ed4d64b0f3b7767f8cb8c2fe: ERROR, run 46205198786,
2026-11-29T00:15:32Z, returncode 1. Actual stage log blob
1614503d43c2d7420741d6f99bd9c345da7831ff: line 155 mismatch
between embValRing smul and coerced complex smul after simp, and
downstream sorryAx guard at line 213. Generic editor_one_determinant_eventual
printed only propext, Classical.choice, Quot.sound; this is a local
axiom probe in a failed module, not an accepted module. Stages 2-4 and
four-root audit not reached. RUN109 jobs independently fetched: success.
Original source ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a,
LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05; exact pinned
Mathlib Algebra/Algebra/Tower.lean 84cf205796e2ee308e57b7066b1eec3d7a3d2827
contains IsScalarTower.algebraMap_smul:
  algebraMap R A r • x = r • x
under the scalar-tower instances. Mathematical correction: each
entry u_ik acting on the SAME row y_k through the restricted module
equals the image of u_ik acting through the complex module. Sum, then
apply the same Theta; integrality is unchanged. No change to the
determinant bound, budget, chosen twists or quantifier scopes.
Instead of guessing a new C budget, backtrack from terminal join and
repair the single shared coercion bridge; this is a common ancestor of
both uniform and paired paths. Recompute: remaining resistance is
native elaboration of the scalar-tower instance, then unchanged stage
2-4 compilation and constructor-inclusive graph; actual signed budget
on native arithmetic data still OPEN. Do not claim any root removed.
Rejected routes: merely repeating simp (actual error), bypassing the
bridge or relaxing the sorryAx guard (invalid), rerunning unchanged
stage (duplicate). Peer c6bacccd B4 and 564977af same-q gauge are distinct;
no duplicate computation. The first stage repair is a new immutable
file, only one proof-body substitution; exact reverse and three
damaged/duplicate/already-patched negative controls actually checked
with JS. Runner substitutions change only first-stage filename/pin
and documentary text; all graph and axiom guards retained.
RESUME HERE: inspect compute/rh-compact-editor-paired-c-scalar-20261129/status.json
and outputs/run92/EditorSignedEventualDeterminant.log on state branch;
if successful inspect all four stages and six_root_comparison.json,
then transport accepted C bridge to RUN111 terminal. If failed, repair
first observed error. No Lean replay claimed for this repair yet.

Historical RUN124 connector preflight: 24 checks of pinned stage blobs, imports,
exact guard and axiom print strings, RUN108 blob, and five unique TAIL
anchors passed. No native Lean execution or new axiom result this run.
Peer RUN123 B4 enough transport and RUN121 normalized weighted domination
are separate; no duplicate job in registry at preflight. No protected
workflow edits. Original A1-C3 human obligations remain OPEN.
RESUME HERE: inspect compute/rh-compact-editor-paired-c-20261128/status.json
and outputs/run92/six_root_comparison.json on cathedral-research-state.
On successful local replay, integrate the exact original-statement bridge
into accepted RUN111 star and audit complete terminal closure; on failure
repair first actual diagnostic. HANDOFF integration / audit / character boxes.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def main():
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc","changed RUN108")
    q.STAGES = [
    {
        "path": "specialists/proof_editor/2026-11-29_SIGNED_EVENTUAL_SCALAR_TOWER_REPAIR.lean",
        "module": "EditorSignedEventualDeterminant",
        "guard": "EDITOR_EVENTUAL_GUARDS_OK",
        "sha": "2bf9e951a8928ac747c5386b84a803b89f368548",
        "probes": [
            "editor_one_determinant_eventual",
            "Data.editor_eventual_integral_forms_long_original_bridge"
        ]
    },
    {
        "path": "specialists/proof_editor/2026-11-28_JOINT_FIT_PAIRED_DETERMINANT.lean",
        "module": "EditorJointFitPairedDeterminant",
        "guard": "EDITOR_FIT_GUARDS_OK",
        "sha": "c582c7406d98842955623a172fca9e739d02151b",
        "probes": [
            "Data.editor_fit_integral_forms_long_original_bridge"
        ]
    },
    {
        "path": "specialists/proof_editor/2026-11-28_PAIRED_DETERMINANT_LOCAL_LIMIT.lean",
        "module": "EditorPairedDeterminantLocalLimit",
        "guard": "EDITOR_PAIRED_LOCAL_LIMIT_GUARDS_OK",
        "sha": "0d23bd53f015d4c25a41b0beb9f669420b313de0",
        "probes": [
            "editor_one_determinant_paired_eventual",
            "editor_one_determinant_paired_uniform_eventual"
        ]
    },
    {
        "path": "specialists/proof_editor/2026-11-28_PAIRED_FIT_LONGFORMS_CALLER.lean",
        "module": "EditorPairedFitLongFormsCaller",
        "guard": "EDITOR_PAIRED_CALLER_GUARDS_OK",
        "sha": "2f21a43f9ae1f07b5fd0a311be5d0225722c50fc",
        "probes": [
            "Data.editor_paired_fit_integral_forms_long_original_bridge"
        ]
    }
]
    q.ROOTS = ["Data.heightLe_volume_rows","Data.integral_forms_long",
               "Data.editor_paired_fit_heightLe_volume_rows",
               "Data.editor_paired_fit_integral_forms_long_original_bridge"]
    q.REQUIRED = ["Data.editor_paired_fit_heightLe_volume_rows",
                  "Data.editor_paired_fit_integral_forms_long",
                  "Data.editor_pairedFitDetIndex_of_fit",
                  "Data.editor_fitDetIndex_of_eventual",
                  "Data.editor_eventual_detIndex_of_index",
                  "editor_one_determinant_paired_eventual",
                  "editor_le_one_of_forall_gt",
                  "Data.crude_rows","Data.heightLe_volume_ratio_sq",
                  "Data.volume_iota_eq_prod_liftVolume","exists_isFitFamily"]
    q.BANNED = ["New.grh","riemannHypothesis"]
    q.TAIL = q.once(q.TAIL,"\"EditorSquaredStarNativeEndpoint\"",
      "\"EditorPairedFitLongFormsCaller\"")
    q.TAIL = q.once(q.TAIL,"wanted=set(roots+REQUIRED+BANNED)",
      "wanted=set(roots+REQUIRED+BANNED+[\"one_determinant\",\"Data.heightLe_volume_rows\",\"Data.integral_forms_long\",\"editor_one_determinant_eventual\",\"Data.editor_fit_heightLe_volume_rows\",\"Data.volume_iota_eq_prod_liftVolume\"])\n        paired=[dict(shared=0,old_only=0,new_only=0) for _ in range(2)]")
    q.TAIL = q.once(q.TAIL,"row=json.loads(line)",
      "row=json.loads(line)\n                m=row[\"root_mask\"]\n                for i,c in enumerate(paired):\n                    a,b=bool(m&(1<<i)),bool(m&(1<<(i+2)))\n                    if a and b: c[\"shared\"]+=1\n                    elif a: c[\"old_only\"]+=1\n                    elif b: c[\"new_only\"]+=1")
    q.TAIL = q.once(q.TAIL,"native.dump(out/\"six_root_comparison.json\",{\"checks\":checks,\"masks\":masks,",
      "for n in BANNED:\n            checks[n+\":absent_all_roots\"]=masks[n]==0\n        pairs={roots[i]:dict(paired[i],replacement=roots[i+2],net=paired[i][\"new_only\"]-paired[i][\"old_only\"]) for i in range(2)}\n        native.dump(out/\"six_root_comparison.json\",{\"checks\":checks,\"masks\":masks,\"paired_counts\":pairs,")
    q.TAIL = q.once(q.TAIL,"native joined candidate retains original A/B suppliers",
      "local C caller replay only; signed height and quantitative volume factorisation retained")
    q.__file__ = str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
