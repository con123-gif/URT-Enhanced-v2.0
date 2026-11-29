#!/usr/bin/env python3
"""RUN104 — add the omitted nested-stage value-edge junction to RUN103.
29 November 2026. PARTIAL: source/receipt checks executed; native postcheck
prepared, not executed here. Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502, manager board
5c0a3d04df12b6f5857909f1339edf286ffc2c9c, live spine
ead77c2dbae121333d6444723f8d08784284ded1, ledger
5a734696e4e4bc3398509fe3d594f92a2b6141f7, five URT checkpoints read.

Actual 46265323836 persisted status 9ef907f1ecb2b997ca14275d37ce5ee9495096e8,
rc1, 894.62s at 13:17:51 UTC; all outer jobs success is not terminal PASS.
Independently fetched actual URTActualTailBudget.log
288352845f231c0bbb3a27d06115bffc4e9e8282 and staged source
170cec6d178df28ea8c64ecae02c5794b8e3ab88: warnings only; all three
tail axiom probes exactly propext, Classical.choice, Quot.sound. Manifest
lists tail .olean SHA256 96a9cdf35e1e456ebb85548d8d46e962b4d0ac13ee1a809b3bc840f6e17cf69e.
Peer authenticated artifact 15311857975 reports tail exit 0 in 11.94s,
nested exit 1 in 12.94s, subtype composition, injectivity and Type 0 mismatch,
nested probes sorryAx. Artifact listing confirmed; nested log state path
404, so those nested diagnostic details rely on integration's authenticated
receipt, not an independent binary read here. Frozen RUN109 46167991747 and
RUN119 46232195227 each all three actual jobs success reread.

Adaptive branch selection: stop tail rewrites; reject restricting public
universe, choosing arbitrary linear combinations (shortness not preserved),
or choosing another q. Reuse integration's sole registered universe repair
1735ed6be6dcb5b737065122fa7f02ef38ae69f9; next persisted status 404 at
intake, no claimed PASS. Independent reversible patch check against
d0efb13078a11f5c35c8b628ef73f6fbde023416: 10/10 checks (unique old,
reverse, header, consumers, Type*, quotient proof token, no Type 0 helper
call, same witness return, prior RUN103 lacks nested stage, actual same-q
caller). Six exact source body anchors present, including the existing
same-q caller in f548f859c87069975ad2a2aeb07da7ecdfe00782.
19/19 synthetic role mutations rejected: each of six pairs deleted,
type-only, reversed; one sorryAx control; valid fixture accepted.
Reproduce fixture using sets of ordered caller/supplier pairs, require all
six in V (not T) and axioms subset of the three standard ones. This is
not an elaborated-value audit. Actual mathematical cuts zero.

Manuscript delta: with Y subset Z, W=span Z, choose independent y from Y.
In W/span(y), select an independent spanning family from the image of
the actual Z generators and lift each selected quotient vector to one
original member of Z, not an arbitrary linear combination. Independence
of y plus these lifts follows by applying the quotient to a vanishing
combination, then using independence of y. Rank-nullity gives n+k=dim W.
Thus k*x<=d follows from n>=(1-1/x)d, dim W<=d, x>0; same normalized
generators and prefix/tail index hypotheses retained. This is the
existing nested proof, not a new variant or a proof of its quantitative
rank inputs. All primitive A1–C3 human suppliers remain open.

Usage, in existing authenticated shared environment only:
  python3 RUN104_SPRINT_NESTED_ROLE_POSTCHECK.py nested --out /tmp/RUN104Nested.lean
  lake env lean /tmp/RUN104Nested.lean
Use tail via RUN103 (or this wrapper), nested ONLY after nested stage
compiles and its original guard passes, family/rank after their stages.
'all' checks the joined environment, once. This extends RUN103 without
modifying it, uses same renderer/axiom checks, preserves its 32 anchors,
all previous 18 terminal masks and frozen constructor-inclusive audits.
Missing direct edge is a diagnostic, not proof failure or guard waiver.
No local Lean or rh_scan/prune/reduce/auto/frontier execution, no
general O(N) proof discovery claim; one source/value scan per caller.

RESUME HERE (integration/manager/audit): inspect
compute/rh-compact-run132-nested-universe-repair-20261129/status.json and
actual nested log. If accepted execute nested postcheck in the existing
workspace, then the family/rank roles and unchanged terminal masks.
No duplicate queue, no retirement without successful terminal audit.
"""
import RUN103_SPRINT_STAGE_ROLE_POSTCHECK as previous

previous.GROUPS["nested"] = [
    ["urt_nested_short_basis", ["exists_fun_fin_finrank_span_eq"], []],
    ["Data.urt_hybrid_family_of_sets",
     ["urt_nested_short_basis", "Data.urt_indexLe_join"], []],
    ["Data.urt_hybrid_star_of_sets",
     ["Data.urt_hybrid_family_of_sets", "Data.urt_star_from_index_budget"], []],
]
previous.MODULES["nested"] = "URTNestedHybridFamily"

if __name__ == "__main__":
    previous.main()
