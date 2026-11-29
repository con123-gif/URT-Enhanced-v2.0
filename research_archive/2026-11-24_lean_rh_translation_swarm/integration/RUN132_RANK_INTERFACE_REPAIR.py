#!/usr/bin/env python3
"""RUN132 same-context direct rank interface continuation, 29 November.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Actual run 46277799297 persisted status 6b06ec64e0583c07918731f81dbea81b11c69a13,
error rc1, 734.55s at 15:32:53 UTC. Same-q log blob
4c10a5e69b6370136cafe86f562e20196df5bb2f has guard and all three
standard axioms. Independent audit c4f534993cb263962b274beb92ca82030b5e9153
authenticated artifact 15316833383: 41/42 zero, 40 guarded/axiom accepted,
next first failure URTRun131RankStar, no terminal graph. Artifact-only
rank log was not accessible via contents API in this session; use
audit's exact authenticated diagnostic and source, not a guessed PASS.

Adaptive choice: retain nested and same-q proofs, move to shared raw
rank interface. Reject alternate q, second covering, upstream universe
change and old bundled enough_forms/short_forms shortcut. Actual
IsSpread is Type, not Type*. Explicit map lambda and namespace from
accepted Run122B4Enough preserve the map and native parameters.
All public Data headers, suffix, guards and masks unchanged.
14 independent JS source checks executed: pinned blob, unique/absent
replacement pairs, full reversal, suffix and three theorem headers.
Candidate native verification is outstanding, no new mathematical
premise or proof of deep spread; no general O(N) claim.
"""
from pathlib import Path
import RUN132_SAME_Q_SPAN_TRANSPORT as parent

HERE = Path(__file__).resolve().parent
q = parent.q
CHANGES = [
    ("lemma urt_spread_weaken {ι V W : Type*}", "lemma urt_spread_weaken {ι V W : Type}"),
    ("lemma urt_spread_enclosing_rank {ι V W : Type*}", "lemma urt_spread_enclosing_rank {ι V W : Type}"),
    ("open Finset Real Module Submodule LinearMap LevelPlaces.LevelForm", "open Finset Real Module Submodule LinearMap LevelPlaces.LevelForm Parameters"),
    ("    D.goodProjTranslate · ∘ₗ D.poincare ∘ₗ\n      (D.seesaw.choose.1 • D.ramifyingOp .univ)", "    fun s ↦ D.goodProjTranslate s ∘ₗ D.poincare ∘ₗ\n      (D.seesaw.choose.1 • D.ramifyingOp .univ)"),
]

def configure():
    q.req(q.queue.blob(Path(parent.__file__)) == "571a7dec3dd482e0d2bde60c65909423c8d0ed90", "parent drift")
    parent.configure()
    matches = [i for i,s in enumerate(q.STAGES) if s["module"] == "URTRun131RankStar"]
    q.req(len(matches) == 1, "rank stage count")
    i = matches[0]
    stage = q.STAGES[i]
    src = HERE.parent / stage["path"]
    q.req(q.queue.blob(src) == "f212a090edb0aef061f68467c6d680295f4ea5e5", "actual rank source drift")
    old = src.read_text(encoding="utf-8")
    new = old
    for x,y in CHANGES:
        q.req(new.count(x) == 1 and y not in new, "rank anchor drift")
        new = new.replace(x,y,1)
    back = new
    for x,y in reversed(CHANGES):
        back = back.replace(y,x,1)
    q.req(back == old, "nonlocal change")
    q.req(old.split("lemma urt_run131_hybrid_star")[1] == new.split("lemma urt_run131_hybrid_star")[1], "star/guard drift")
    for name in ("lemma Data.urt_actual_nested_raw_ranks","lemma urt_spread_enclosing_rank","lemma urt_spread_weaken"):
        h = lambda s: s.split(name)[1].split(" := by")[0]
        q.req(h(new) == h(old).replace("{ι V W : Type*}","{ι V W : Type}"), "header drift")
    q.req(stage["guard"] == "RUN131_RANK_STAR_GUARDS_OK" and stage["probes"] == ["urt_spread_weaken","urt_spread_enclosing_rank","Data.urt_actual_nested_raw_ranks","urt_run131_hybrid_star"], "rank guard drift")
    dst = HERE / "_RUN132_STAGED" / "URTRun131RankStar.lean"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(new, encoding="utf-8")
    q.req(q.queue.blob(dst) == "845b66bb5a9e9b325ae32149b7dcf473279ad0d2", "audited candidate drift")
    q.STAGES[i] = dict(stage, path=str(dst.relative_to(HERE.parent)), sha=q.queue.blob(dst))
    q.req(q.ROOTS[:2] == ["urt_native_zeta_line","run119_a2_b4_paired_relative_zeta_line"], "frozen roots changed")
    q.__file__ = str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__ == "__main__":
    main()

# RESUME HERE: inspect actual compute/rh-compact-run132-rank-interface-20261129/status.json
# and rank guard + four standard-axiom probes, then terminal masks.
# If failure repair only first diagnostic. No duplicate queue. Human A1-C3 OPEN.
