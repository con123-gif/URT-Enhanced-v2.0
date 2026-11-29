#!/usr/bin/env python3
"""RUN132 manager continuation after authenticated 46275673409.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Artifact 15316122455 SHA256 26e08b371d3e166131ee1a719052cbe8dc59eede14606154422099ea5215dd1b.
Status 5e275153a894f41c422ab458423916b8a8a37817 error rc1, 924.84s.
Compiler JSON 284916e4144bf9a4b8d7740c629f21acbf0c0c9e6ce2f44cdf64fa5c5e6f6e60.
41 phases, 40 zero exit, 39 guard/axiom accepted; nested now accepted.
Same-q log 6b09ccddac7072319ec8dd6a8f33d0607b6f87a45c63e6e06ef9c628ae8c2801:
line 111:4 local Y versus unfolded span/image2 membership. Explicitly
change target to the same let-bound Y before cancellation; keep original
nonzero q, all types, exact generators, consumers, guards and masks.
Actual ZIP byte tests: unique reversible edit, unchanged header/callers,
source git blob f548f859c87069975ad2a2aeb07da7ecdfe00782 ->
4b533c4686ef5ef103be721893bffc3edbc06679. No local Lean run.
"""
from pathlib import Path
import RUN132_NESTED_BINDER_REPAIR as parent

HERE = Path(__file__).resolve().parent
q = parent.q
OLD = "    simpa [LinearMap.smul_apply, smul_smul, hq] using K"
NEW = "    change A s v ∈ Y\n" + OLD

def configure():
    q.req(q.queue.blob(Path(parent.__file__)) == "0a4677eff968cc63493c51d5bd6b673c6b553b14", "parent drift")
    parent.configure()
    matches = [i for i,s in enumerate(q.STAGES) if s["module"] == "URTSameQRankFamilyJunction"]
    q.req(len(matches) == 1, "same-q stage count")
    i = matches[0]
    stage = q.STAGES[i]
    src = HERE.parent / stage["path"]
    q.req(q.queue.blob(src) == "f548f859c87069975ad2a2aeb07da7ecdfe00782", "failed source drift")
    old = src.read_text(encoding="utf-8")
    q.req(old.count(OLD) == 1 and NEW not in old, "span anchor drift")
    new = old.replace(OLD, NEW, 1)
    q.req(new.replace(NEW, OLD, 1) == old, "nonlocal change")
    q.req(old.split(" := by\n  let Y")[0] == new.split(" := by\n  let Y")[0], "header drift")
    q.req(old.split("lemma Data.audit_tail_of_image2")[1] == new.split("lemma Data.audit_tail_of_image2")[1], "consumer/guard drift")
    q.req(stage["guard"] == "SAME_Q_FAMILY_GUARDS_OK" and stage["probes"] == ["audit_span_same_q","Data.audit_tail_of_image2","Data.audit_same_q_hybrid_star"], "probe drift")
    dst = HERE / "_RUN132_STAGED" / "URTSameQRankFamilyJunction.lean"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(new, encoding="utf-8")
    q.req(q.queue.blob(dst) == "4b533c4686ef5ef103be721893bffc3edbc06679", "candidate drift")
    q.STAGES[i] = dict(stage, path=str(dst.relative_to(HERE.parent)), sha=q.queue.blob(dst))
    q.req(q.ROOTS[:2] == ["urt_native_zeta_line","run119_a2_b4_paired_relative_zeta_line"], "frozen roots changed")
    q.__file__ = str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__ == "__main__":
    main()

# RESUME HERE: inspect actual status and artifact for same-q span stage,
# then remaining rank and terminal masks. No duplicate. Human gaps OPEN.
