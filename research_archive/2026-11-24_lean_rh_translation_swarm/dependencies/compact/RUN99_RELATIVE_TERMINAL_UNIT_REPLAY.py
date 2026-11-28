#!/usr/bin/env python3
"""RUN99 relative C replay; 28 November 2026. PREPARED, not replayed.
Pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Claude and collaborators.

RUN98 actual CI 46195576630: status blob cc2de311a4a3724736fba6db92b39f49e9b3f74f,
results d6c69eef307279eca6666f82d9129b9b534715cc. Dep94 returncode 0
(23.17 s), direct guards and both axiom probes passed; checked object
SHA256 9b0cd295d9a43ed2abc42ccb4e888cf08868afb1a6705ccd5c09538246940a2e.
Dep95 returncode 1 (5.93 s), log 7565f346544141186f8ed42ec1e069cfc74df355.
dep95_ratio_cancel reports standard axioms; actual height has sorryAx
from two elaboration failures, no accepted module. No terminal graph.
No duplicate scalar regression. The native baseline 46167991747
was read again as completed success; RUN111 accepted in live spine.

Dynamic resistance update: the cast repair worked. Reuse Dep94's exact
checked source and do NOT pursue another split-volume proof. Dep95 line
157 leaves levelNorm of the identity unnormalized: unfold the exact
Data.Twist.levelNorm and apply twist_one_spec, i.e. empty product = 1.
Line 172 expands the conductor into prime-place product before hunit
can apply. Backtrack from indiscriminate simp; isolate norm of mapped
conductor inverse square and prove it equals one before simplifying
the remaining lift and kappa factors. Reuse SAME o, theta, i, l and d.
Two bounded tactics for this unit subgoal share identical context:
simp only with ring-hom/norm power laws, then native-style simp with
-Nat.cast_prod (TriangleLevelExponent.lean e1b3a17423c1f003c1d5311ef484638973750ac4).
No new mathematical assumptions: if |i(N)|=1 then
|i(((N^l)^d)^(-1)^2)|=1 for every integer l and natural d, including 0.
Do not remove the fit coprimality guard, or infer that norm of N is one
at arbitrary embeddings. No need to expand integer exponent witnesses
or use the older absolute CostsSquares package. No global deletion yet.
Two reversible source anchors and two missing-anchor controls executed
in connector JS. No fresh Lean run or rh_scan/prune executed locally.
Read mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, obligations
ff05be6e277abc5f9b955c52e1577d8712f0a86e, five URT notes, peer commits,
AGENTS, continuity, SWARM and handoff. Peers' A2, B3 and scalar jobs
remain independent. Preserve all original graphs and human A1-C3 gaps.
RESUME HERE: inspect compute/rh-compact-relative-terminal-unit-repair-20261128/status.json and Dep95 log;
on actual success inspect Dep96 and six-root audit, otherwise repair
the first real failing goal. HANDOFF integration/kernel/audit.
"""
from pathlib import Path
import RUN97_RELATIVE_TERMINAL_REPLAY as old

HERE = Path(__file__).resolve().parent
def main():
    q=old.q
    q.req(q.queue.blob(Path(old.__file__))=="0f20d68cbbf1ed65cdb38c67064a7b8273797c70","changed RUN97")
    old.configure()
    patches={
      "Dep94DirectRelativeChainHeight": ("RUN98_DEP94_CAST_REPAIR.lean","ea604c61e16877a481949cc1605b48e770b1cced"),
      "Dep95RelativeHeightLocalUnit": ("RUN99_DEP95_UNIT_REPAIR.lean","cfc2dad2f9f41f893978b17cd0ee98986d67ff54"),
    }
    seen=set()
    for stage in q.STAGES:
        if stage["module"] not in patches:
            continue
        dst,sha=patches[stage["module"]]
        q.req(q.queue.blob(HERE/dst)==sha,"repair source changed")
        stage.update(path="dependencies/compact/"+dst,sha=sha)
        seen.add(stage["module"])
    q.req(seen==set(patches),"missing repaired stage")
    q.__file__=str(Path(__file__).resolve())
    q.main()
if __name__=="__main__":
    main()
