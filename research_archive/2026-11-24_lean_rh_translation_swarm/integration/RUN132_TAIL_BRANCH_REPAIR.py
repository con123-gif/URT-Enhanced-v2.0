#!/usr/bin/env python3
"""RUN132 actual tail caller repair; prepared, not kernel accepted.
29 November 2026. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Receipt 46260554004 / status 80bbace5b0dde5f8ce7d28d1065dd75a7eabfd4e:
actual q margin and prime gauge passed; first tail stage failed at 123:6.
Preserve same D, q, ordered cases, theorem types, all probes and frozen roots.
"""
from pathlib import Path
import RUN132_Q_MARGIN_PRIME_CONTEXT as parent

HERE = Path(__file__).resolve().parent
q = parent.q
OLD = "      simpa [Data.urt_prime_J, Data.allowedLoss, hs, hn, Nat.cast_mul, Nat.cast_add] using hj"
NEW = "      simp only [Data.urt_prime_J, Data.allowedLoss, if_neg hs, if_pos hn]\n      simpa using hj"

def configure():
    q.req(q.queue.blob(Path(parent.__file__)) == "5f6c351af9ac8ab38807183ddc4d03b769764ab1", "parent driver drift")
    parent.configure()
    matches = [i for i,s in enumerate(q.STAGES) if s["module"] == "URTActualTailBudget"]
    q.req(len(matches) == 1, "tail stage count")
    i = matches[0]
    stage = q.STAGES[i]
    dst = HERE.parent / stage["path"]
    q.req(q.queue.blob(dst) == "85a3d5bdd64a9a5294461c5581a0abe8c6e1a190", "actual failed staged source drift")
    old = dst.read_text(encoding="utf-8")
    q.req(old.count(OLD) == 1 and NEW not in old, "tail branch drift")
    repaired = old.replace(OLD, NEW, 1)
    q.req(repaired.replace(NEW, OLD, 1) == old, "nonlocal change")
    q.req(old.split(" := by\n  classical")[0] == repaired.split(" := by\n  classical")[0], "statement changed")
    q.req(old.split("lemma Data.urt_prime_J_weighted_budget")[1] == repaired.split("lemma Data.urt_prime_J_weighted_budget")[1], "tail consumers or audit changed")
    q.req(stage["guard"] == "RUN132_TAIL_SOURCE_LOADED" and stage["probes"] == ["Data.urt_prime_J_le_x_allowedLoss","Data.urt_prime_J_weighted_budget","Data.urt_integral_selected_tail_budget"], "tail probe drift")
    dst.write_text(repaired, encoding="utf-8")
    q.STAGES[i] = dict(stage, sha=q.queue.blob(dst))
    q.req(q.ROOTS[:2] == ["urt_native_zeta_line", "run119_a2_b4_paired_relative_zeta_line"], "frozen root drift")
    q.__file__ = str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__ == "__main__":
    main()

# Actual diagnostic: tail log 24cb4dc210529968c425b54519c87fae298985fa.
# Pinned SizeEstimates 0b666c5f3cead375b65b97c6af8a25675486b473
# defines allowedLoss with exactly the same first predicate as urt_prime_J
# (RUN129 source 82e2ea8bad090bdb9b1794e6ab5a469a82ed6d8c).
# General simp with hn substitutes p=N before hs excludes the small branch.
# Under hs : p notin nonsplitPrimes, hn : p=N, rewrite the two ifs explicitly
# using if_neg hs and if_pos hn, then cast normalization against existing hj.
# No disjointness assumption, no stronger bound, no modification to small or
# other branch. Reject fresh q, global N exclusion and a repeated margin fallback.
# All actual human primitive suppliers remain OPEN; no dependency retirement.
# Executed connector source checks: {"parent":true,"source":true,"actual":true,"staging":true,"unique":true,"reverse":true,"otherBranches":true,"unchangedConsumers":true,"unchangedHeader":true,"noDuplicate":true}.
# Reproduce using pinned source and actual published failed staged blob; no Lean run locally.
# RESUME HERE: inspect compute/rh-compact-run132-tail-branch-repair-20261129/status.json
# then actual first tail/rank/terminal diagnostic or all terminal masks.
# HANDOFF manager/editor/audit. Linear graph traversal not general proof discovery.
