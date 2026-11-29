#!/usr/bin/env python3
"""RUN132 scalar rank continuation, 29 November 2026.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Actual run 46281867550 persisted status 025024a5c3a6bd39f0055fc94f488ddc5a389043:
error rc1, 878.65s, 16:19:11 UTC. Artifact listing confirms 15318609156
digest 621a526219988f1cbdfc80418ae79178c849428504117335264184164cd1c6e3.
Independent audit e96ae3b091fadb015df8dd69016d9e0f56d25442 supplies
actual diagnostic 192:8 not a positivity goal, 216:48 unknown HasLogBound.pos;
41/42 zero, 40 guard/axiom accepted, two public rank/star probes sorryAx.
Two spread helpers standard axioms; no rank object or terminal acceptance.
Adaptive choice: reuse actual enclosing rank and same q, not a new cover.
For d>=0 and b>0, coefficient gap 2d/b^2>=0. Use native row positivity.
Local open Data reproduces pinned New/Main.lean namespace (198ed5bf26aa294898931e0649bc2b88f1389f65).
No new hypotheses. Retain all guards, probes, root masks, RUN109/RUN119.
16 executed connector source/control checks; no new Lean execution.
Human A1-C3 OPEN; no O(N) general discovery claim.
"""
from pathlib import Path
import RUN132_RANK_INTERFACE_REPAIR as parent

HERE = Path(__file__).resolve().parent
q = parent.q
CHANGES = [
    [
        "        gcongr\n        rw [← one_div]\n        ring_nf\n        positivity",
        "        have hi : 0 ≤ (D.b^2)⁻¹ := by positivity\n        have hd0 : (0 : ℝ) < D.rowDim := by\n          exact_mod_cast D.finrank_rows_ne_zero_run122.pos\n        apply mul_le_mul_of_nonneg_right _ hd0.le\n        rw [div_eq_mul_inv]\n        linarith"
    ],
    [
        "lemma urt_run131_hybrid_star {P} {D : Data P} :",
        "open Data in\nlemma urt_run131_hybrid_star {P} {D : Data P} :"
    ]
]

def configure():
    q.req(q.queue.blob(Path(parent.__file__)) == "58dcf53a4bcf947329fc0c15cda200f1aadb6152", "parent drift")
    parent.configure()
    matches = [i for i,s in enumerate(q.STAGES) if s["module"] == "URTRun131RankStar"]
    q.req(len(matches) == 1, "rank stage count")
    i = matches[0]
    stage = q.STAGES[i]
    src = HERE.parent / stage["path"]
    q.req(q.queue.blob(src) == "845b66bb5a9e9b325ae32149b7dcf473279ad0d2", "receipt rank source drift")
    old = src.read_text(encoding="utf-8")
    new = old
    for x,y in CHANGES:
        q.req(new.count(x) == 1 and y not in new, "rank scalar anchor drift")
        new = new.replace(x,y,1)
    back = new
    for x,y in reversed(CHANGES):
        back = back.replace(y,x,1)
    q.req(back == old, "nonlocal change")
    c = CHANGES[1][0]
    q.req(old.split(c)[1] == new.split(c)[1], "star statement/body drift")
    q.req(old.split("open Lean in\nrun_cmd do")[1] == new.split("open Lean in\nrun_cmd do")[1], "guard drift")
    for name in ("lemma Data.urt_actual_nested_raw_ranks","lemma urt_spread_enclosing_rank","lemma urt_spread_weaken"):
        h = lambda s: s.split(name)[1].split(":= by")[0]
        q.req(h(new) == h(old), "header drift")
    q.req(stage["guard"] == "RUN131_RANK_STAR_GUARDS_OK" and stage["probes"] == ["urt_spread_weaken","urt_spread_enclosing_rank","Data.urt_actual_nested_raw_ranks","urt_run131_hybrid_star"], "rank guard drift")
    dst = HERE / "_RUN132_STAGED" / "URTRun131RankScalar.lean"
    dst.write_text(new, encoding="utf-8")
    q.req(q.queue.blob(dst) == "a599523c3a7d715e8d32e7987d6c246ff137065d", "audited scalar candidate drift")
    q.STAGES[i] = dict(stage, path=str(dst.relative_to(HERE.parent)), sha=q.queue.blob(dst))
    q.req(q.ROOTS[:2] == ["urt_native_zeta_line","run119_a2_b4_paired_relative_zeta_line"], "frozen roots changed")
    q.__file__ = str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__ == "__main__":
    main()

# RESUME HERE: inspect compute/rh-compact-run132-rank-scalar-20261129/status.json
# and actual rank guard + four standard-axiom probes, then terminal masks.
# Repair only first actual failure. No duplicate queue. Human A1-C3 OPEN.
