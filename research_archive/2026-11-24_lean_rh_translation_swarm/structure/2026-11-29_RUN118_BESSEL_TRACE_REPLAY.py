#!/usr/bin/env python3
"""RUN118 — authenticated local pointwise Bessel trace replay.
29 November 2026. PREPARED/QUEUED, not native verification.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e, all five lightning checkpoints
and lane rules consulted. Actions baseline 46167991747: pick/run/record
success read back. Preserve accepted RUN109 and RUN111 terminal baselines.
RUN117 immutable source b9bcb35a470c9582f6dcea8bd53ec0f3fc5a2266.
Moments.lean ec2cb964ede0d5eeae41a077dc6dbfface9c0444 lines 38–100.
AmplitudeSums.lean 832e25af346bbbbdabdbec205b0e7f833170e0a1 line 201:
Filling.amplitudeSum_besselS_one. TopFloor.lean
9762970967aef90b3a4e025b7f2891d892c70111 lines 124,387,417:
IntegralPlace.IsStdLevel.floorZeroForm_le_main_term.

Dynamic search: start with original RUN117 replay, alternative direct
full finite-bound replacement or local support extraction. Registry has
no RUN117 replay. Full replacement still has the finite norm and native
split-pair quotient obligations, so do not require them for the support
lemma. Recompute after confirming the floor and amplitude supplier
qualified names from their defining namespaces: use a two-root audit
with the original trace and new pointwise identity as separate roots,
not an exact-type comparison (they deliberately have different types).
The original root is a positive control for the floor guard, not a
prohibited dependency across BOTH roots. A false or missing guard must
fail the check; do not infer retirement from a direct proof-term check.
Propagate shared membership in one union pass rather than separate
graph rescans. Existing authenticated RUN108 runner reused; no cold build
or new proof-search speed claim. Old/new differences are diagnostic
only, because this is not an original-statement replacement.
Rejected: claiming the whole weighted trace theorem from the pointwise
identity; requiring centrality in the pointwise lemma; banning the floor
supplier globally despite existing callers; treating queued replay as
completed. No mathematical premises changed.

RESUME HERE: read compute/rh-compact-urt-bessel-trace-20261129/status.json
and outputs/run92/ (including six_root_comparison.json, the RUN117
compiler log and root graph) on cathedral-research-state. If actual
failure, repair first concrete diagnostic; otherwise connect the checked
pointwise lemma to the finite central-average original-statement caller
with the separate finite norm supplier. HANDOFF integration/audit.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "specialists" / "character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def main():
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    q.STAGES = [dict(
        path="structure/2026-11-28_RUN117_ONE_LEVEL_BESSEL_TRACE.lean",
        module="URTOneLevelBesselTrace",
        guard="URT_ONE_LEVEL_TRACE_GUARDS_OK",
        sha="b9bcb35a470c9582f6dcea8bd53ec0f3fc5a2266",
        probes=["Filling.urt_one_level_bessel_trace"])]
    old="Filling.re_trace_besselS_le"
    new="Filling.urt_one_level_bessel_trace"
    floor="IntegralPlace.IsStdLevel.floorZeroForm_le_main_term"
    amp="Filling.amplitudeSum_besselS_one"
    q.ROOTS=[old,new]
    q.REQUIRED=[amp]
    q.BANNED=[old,floor,"New.grh","riemannHypothesis"]
    q.TAIL=q.once(q.TAIL,'"EditorSquaredStarNativeEndpoint"','"URTOneLevelBesselTrace"')
    q.TAIL=q.once(q.TAIL,'wanted=set(roots+REQUIRED+BANNED)',
        'wanted=set(roots+REQUIRED+BANNED)\n        pair=dict(shared=0,old_only=0,new_only=0)')
    q.TAIL=q.once(q.TAIL,'row=json.loads(line)',
        'row=json.loads(line)\n                m=row["root_mask"]\n                if m&3==3: pair["shared"]+=1\n                elif m&1: pair["old_only"]+=1\n                elif m&2: pair["new_only"]+=1')
    q.TAIL=q.once(q.TAIL,'native.dump(out/"six_root_comparison.json",{"checks":checks,"masks":masks,',
        'checks["floor_positive_control"]=bool(masks[BANNED[1]]&1)\n        checks["amplitude_old_positive_control"]=bool(masks[REQUIRED[0]]&1)\n        for n in BANNED[2:]: checks[n+":absent_both"]=masks[n]==0\n        native.dump(out/"six_root_comparison.json",{"checks":checks,"masks":masks,"paired_counts":pair,')
    q.TAIL=q.once(q.TAIL,"native joined candidate retains original A/B suppliers",
        "local pointwise support identity only; different statement; finite norm, original trace replacement and terminal closure open")
    q.__file__=str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
