#!/usr/bin/env python3
"""RUN132 same q-margin continuation; source-level repair only until native receipt.
29 November 2026. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Actual failure 46254891679: missing lower log instance after upper-only repair.
Peer 8eac6a79bbdda77938f52ed3814ba685a3b57e4a, audit 8d74add934e6596d4c0352688af601572e2927d2.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
"""
from pathlib import Path
import RUN132_Q_MARGIN_REPAIR as parent

HERE = Path(__file__).resolve().parent
q = parent.q
ANCHOR = "        have := D.hasLogUpper_of_le_of_nonneg hsmall.le\n"
INSERT = "        have hp : Nat.Prime p := (Finset.mem_filter.mp h).2.1\n        letI : Fact p.Prime := ⟨hp⟩\n        letI : NeZero p := ⟨hp.ne_zero⟩\n"

def configure():
    q.req(q.queue.blob(Path(parent.__file__)) == "677b95191b8bf4acad061f178f742c9ad1f4c92a", "parent driver drift")
    parent.configure()
    matches = [i for i,s in enumerate(q.STAGES) if s["module"] == "URTActualQMargin"]
    q.req(len(matches) == 1, "margin stage count")
    i = matches[0]
    stage = q.STAGES[i]
    dst = HERE.parent / stage["path"]
    q.req(q.queue.blob(dst) == "7d14e45e6375d95821d0b7ca428ee0d30ac82b94", "failed staged source drift")
    old = dst.read_text(encoding="utf-8")
    q.req(old.count(ANCHOR) == 1 and INSERT not in old, "anchor drift")
    repaired = old.replace(ANCHOR, INSERT + ANCHOR, 1)
    q.req(repaired.replace(INSERT, "", 1) == old, "nonlocal change")
    q.req(old.split(" := by\n  classical")[0] == repaired.split(" := by\n  classical")[0], "statement changed")
    q.req(old.split("open Lean in\nrun_cmd do")[1] == repaired.split("open Lean in\nrun_cmd do")[1], "audit changed")
    q.req(stage["guard"] == "ACTUAL_Q_MARGIN_GUARDS_OK" and stage["probes"] == ["Data.audit_actual_prime_margin_from_source"], "margin probe drift")
    dst.write_text(repaired, encoding="utf-8")
    q.STAGES[i] = dict(stage, sha=q.queue.blob(dst))
    q.req(q.ROOTS[:2] == ["urt_native_zeta_line", "run119_a2_b4_paired_relative_zeta_line"], "frozen root drift")
    q.__file__ = str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__ == "__main__":
    main()

# RESUME HERE: inspect compute/rh-compact-run132-q-margin-prime-context-20261129/status.json and first
# URTActualQMargin diagnostic; only if successful follow existing tail/rank and
# terminal graph checks. If lower instance still fails use audited typed fallback.
# No duplicate registration, no retirement, no independent human proof claim.

# # RUN132 integration — prime/nonzero context at the existing q margin
# 29 November 2026. PREPARED, not native accepted. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
# 
# Actual run 46254891679, status 3b136baefb554ffdc8383018f30bc93210e81bbf, exit 1 at 11:14:18 UTC; compiler blob 464740f2ac01e066a7d7cfe53c50421b4f5603c4, first failure URTActualQMargin. Log d76941aee3da11ead1b552ec9479bc6da30b3b4a: missing lower logarithmic bound on f logB²(a/p); invalid value, guard failure and sorryAx. Existing level result unchanged; RUN109 actual three jobs reconfirmed. Both full_RH_replay and human_assembly_verified false.
# 
# Manager board cfc5bc886eebd65012297d4ae3a37c27c9881fee, peer 8eac6a79bbdda77938f52ed3814ba685a3b57e4a and independent audit 8d74add934e6596d4c0352688af601572e2927d2 select the same reversible insertion. Pinned SizeEstimates 0b666c5f3cead375b65b97c6af8a25675486b473 establishes prime membership, Magnitudes 306fe7e22378322422d11b1f8415fcdac75ffd6e requires NeZero for nat cast log bound, JetExponentBound bedef08c7c1707f74e9afce0c8008b88ba37dc8a gives D.le_loss. Install local Fact and NeZero from h only, not a global primality premise. Human factorwise proof already in current spine. Same q, original statement, S-first case order, probes, guards, all frozen graph controls and 18 additional predicates retained.
# 
# Executed connector checks {"driverPin":true,"basePin":true,"stagedPin":true,"unique":true,"reverse":true,"header":true,"audit":true,"secondBranch":true,"receipt":true,"duplicate":true}. Reproduce by fetching exact blobs, checking unique anchor and reversibility, unchanged header and guard tail, second callback, failed receipt and absence of equivalent registration. No local Lean or native reduction engines run. Adaptive choice: upper-only failed, local nonzero least new obligation; defer explicitly typed lower-bound fallback until actual failure, reject heartbeat increase and new global premise. No O(N) proof-discovery claim, no retirement.
# 
# RESUME HERE: inspect the single registered continuation compute/rh-compact-run132-q-margin-prime-context-20261129/status.json and first URTActualQMargin diagnostic. If successful follow tail/rank and terminal mask audit; if not use the exact audited fallback. All A1–C3 human primitive obligations remain OPEN. HANDOFF manager/editor/audit.
# 