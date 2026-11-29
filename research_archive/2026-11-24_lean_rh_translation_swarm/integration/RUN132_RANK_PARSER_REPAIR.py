#!/usr/bin/env python3
"""RUN132 rank parser continuation, 29 November 2026.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Actual 46287290844 persisted status a0dc1027a99d6b2d053d7f9ea5df96dd6ac3bff2:
error rc1, 819.04s, 17:16:23 UTC. Artifact listing independently verified
15320668959 SHA256 0826e14bc5822dd354b163c9e3383d0df48fa8b597238d11fcba94ae8cdd3139.
Independent audit ad58680fb37c9d90184e05b9a7524ba3895cd946 authenticated
rank log f7b3909f3f3802a50774c3586e495b45b5d3d15128ea7cbcd651f90be78e624f:
41/42 exit zero, 40 accepted guard/axiom stages, all four rank probes
standard axioms and RUN131_RANK_STAR_GUARDS_OK printed, but error at
198:75 unexpected token 'open'; expected 'lemma'. No clean module or graph.
Direct log contents API failed 404; audit attribution retained.
Adaptive choice: preserve exact same-q rank and scalar proof; reject
second cover, new arithmetic route, or deleting guards. One byte removal
turns declaration doc comment into ordinary comment before local open.
Eight executed source/control checks on reconstructed source (six earlier
substitutions plus exact parser repair); no local Lean replay.
Runtime checks pinned old/new blobs and all original terminal roots.
Human A1-C3 OPEN; no mathematical novelty or O(N) proof discovery claim.
"""
from pathlib import Path
import RUN132_RANK_SCALAR_REPAIR as parent

HERE = Path(__file__).resolve().parent
q = parent.q
OLD = ("/-- Same original star statement, consuming the raw rank bridge and\n"
       "peer conditional hybrid arithmetic theorem. No original star invocation. -/\n"
       "open Data in\nlemma urt_run131_hybrid_star")
NEW = OLD[:2] + OLD[3:]

def configure():
    q.req(q.queue.blob(Path(parent.__file__)) == "44c53a660cefb6ffaaac27bfc86ad0b13c0d769e", "parent drift")
    parent.configure()
    matches = [i for i,s in enumerate(q.STAGES) if s["module"] == "URTRun131RankStar"]
    q.req(len(matches) == 1, "rank stage count")
    i = matches[0]
    stage = q.STAGES[i]
    src = HERE.parent / stage["path"]
    q.req(q.queue.blob(src) == "a599523c3a7d715e8d32e7987d6c246ff137065d", "authenticated failed rank source drift")
    old = src.read_text(encoding="utf-8")
    q.req(old.count(OLD) == 1 and NEW not in old, "parser anchor drift")
    new = old.replace(OLD, NEW, 1)
    q.req(len(old.encode()) - len(new.encode()) == 1 and new.replace(NEW,OLD,1) == old, "nonlocal edit")
    marker = "open Data in\nlemma urt_run131_hybrid_star"
    q.req(old.split(marker)[1] == new.split(marker)[1], "star body drift")
    q.req(old.split("open Lean in\nrun_cmd do")[1] == new.split("open Lean in\nrun_cmd do")[1], "guard drift")
    q.req(stage["guard"] == "RUN131_RANK_STAR_GUARDS_OK" and stage["probes"] == ["urt_spread_weaken","urt_spread_enclosing_rank","Data.urt_actual_nested_raw_ranks","urt_run131_hybrid_star"], "probe drift")
    dst = HERE / "_RUN132_STAGED" / "URTRun131RankParser.lean"
    dst.write_text(new, encoding="utf-8")
    q.req(q.queue.blob(dst) == "9c7b0d6596b5729eddce5f50aa6325f8e07f8994", "audited parser candidate drift")
    q.STAGES[i] = dict(stage, path=str(dst.relative_to(HERE.parent)), sha=q.queue.blob(dst))
    q.req(q.ROOTS[:2] == ["urt_native_zeta_line","run119_a2_b4_paired_relative_zeta_line"], "frozen roots changed")
    q.__file__ = str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__ == "__main__":
    main()

# RESUME HERE: inspect compute/rh-compact-run132-rank-parser-20261129/status.json;
# require clean rank exit, all four probes and guard, then actual terminal masks
# and constructor-inclusive graph comparison. Do not retire dependencies prematurely.
