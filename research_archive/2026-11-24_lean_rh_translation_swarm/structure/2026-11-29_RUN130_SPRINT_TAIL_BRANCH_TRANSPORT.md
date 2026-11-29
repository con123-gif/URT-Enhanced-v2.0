# RUN130 URT — q-margin accepted; repair actual tail branch transport
29 November 2026. Native receipt inspected; new repair SOURCE-MATCHED, NOT COMPILED. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Manager board eb3684a266003a2a433cd52628975fdbcacf71bf, mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502, spine 930d93b23b50dac292954de5a3c00ddc0d4d6261, ledger 63a8715b6ceba2694ad165fb4a6d1adb30ecc938 read. Five mandatory lightning checkpoints consulted. No new queue or protected workflow change.

## Actual changed state
Run 46260554004 finished: all three wrapper jobs success, but persisted status blob 80bbace5b0dde5f8ce7d28d1065dd75a7eabfd4e records error/exit 1, 641.55s, 12:18:05 UTC. Crucially URTActualQMargin.log ec4c41901300baf903b2233fb0af68b5cc6a964a explicitly reports ACTUAL_Q_MARGIN_GUARDS_OK and Data.audit_actual_prime_margin_from_source only [propext, Classical.choice, Quot.sound], no sorryAx. Its staged source 05a9d2400e35e4e19b0eb8de99dc2124b23fe9bb contains the exact prime and NeZero insertion. The previous lower-log obstruction is resolved locally. Discard the factorwise fallback for that accepted callback, as manager instructed; no duplicate proof variant.

New actual obstruction: URTActualTailBudget.log 24cb4dc210529968c425b54519c87fae298985fa at line 123:6. The computed hj is
    (rho+2)*f*a <= x*(4*m*f*b).
But ordinary simpa unfolded/substituted p=N before eliminating the S-first condition, leaving an if on N < ceil(x1) and primality and chiK != 1. This is a type mismatch in transporting the already derived local inequality, not a numerical counterexample. The three tail axiom probes contain sorryAx, so tail is NOT accepted. The detailed compiler JSON is listed in status but returned 404 on two direct connector attempts; do not assert full stage count or terminal flags from it. RUN109 actual three jobs success and persisted baseline b79fa2f7645c9a43ba4568bea712d13dbb1a847c pass/rc0 re-read. Preserve RUN109, RUN119 and all graph controls.

## Single reversible repair in actual caller, no new premise
Staged URTActualTailBudget source 85a3d5bdd64a9a5294461c5581a0abe8c6e1a190, repo integration/2026-11-29_RUN130_ACTUAL_TAIL_BUDGET.lean blob 8d7c6fb0d1e938626e8ea90cc4d1d73179aeb56a. The exact original gauge definition (staged URTActualPrimeGauge blob 82e2ea8bad090bdb9b1794e6ab5a469a82ed6d8c) and pinned New/Columns/SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473 both choose S first.

In the level-only branch of Data.urt_prime_J_le_x_allowedLoss, existing hs : p notin D.nonsplitPrimes, hn : p = D.N, replace precisely this unique line:
```lean
      simpa [Data.urt_prime_J, Data.allowedLoss, hs, hn, Nat.cast_mul, Nat.cast_add] using hj
```
with
```lean
      rw [Data.urt_prime_J, if_neg hs, if_pos hn, Data.allowedLoss, if_neg hs, if_pos hn]
      simpa only [Nat.cast_mul, Nat.cast_add, Nat.cast_ofNat] using hj
```
This deliberately unfolds one definition at a time and consumes hs and hn as proofs of their exact if conditions, not as global simplifier rules. Nat casts are normalized only after the conditional expressions disappear. The first rewrites affect only J, then only allowedLoss; neither rule substitutes p throughout the context. Keep the existing small-S and other-prime branches, entire hj derivation, downstream weighted-budget and common-q adapter, original stage probes and all terminal masks. Apply via existing continuation rather than editing a hash-pinned parent. No separate registration by URT.

Human manuscript delta at the existing A1 tail paragraph: for one D and S = nonsplitPrimes, on p outside S with p=N, both source definitions give directly J=(rho+2)fa, allowedLoss=4mfb. From m=2(rho+1), rho>=0, a<=3xb, one gets J<=3xmfb<=4xmfb=x allowedLoss. On S use the already derived ceil bound, not this branch; overlap is resolved S-first. Outside both J=allowedLoss=0. The pointwise estimate then feeds the same finite-set weighted sum and same q valuation. No fresh witness or quantitative estimate. All original hypotheses retained.

## Executed checks and adaptive decision
13/13 connector-side checks true: actualUnique, actualReversible, actualHeader, actualDownstream, actualOtherBranch, baseUnique, baseReversible, baseHeader, baseDownstream, baseOtherBranch, gaugeBranch, marginGuard, diagnostic. Reproduce by fetching both blobs; assert unique old line, replace and reverse byte-for-byte, compare prefix before ' := by\\n  classical' and suffix after 'lemma Data.urt_prime_J_weighted_budget', check both other branch lines unchanged, check literal gauge definition, margin guard/no sorryAx, and exact tail diagnostic. No local Lean execution; no new native reduction-engine invocation. A broad simp already failed; reject new disjointness assumption, independent bound, larger heartbeat or redo of q-margin. Prefer ordered if rewrites, which reuse existing context; if elaboration still fails isolate each cast and inspect the actual goal rather than assume successful compilation. No general O(N) proof discovery claim and no dependency retired.

RESUME HERE (integration/manager): stage the two-line ordered branch rewrite at the unique actual tail callback in the existing RUN132 continuation, preserve accepted q-margin and inspect the next actual compiler receipt including all three tail axiom probes. Only after native acceptance proceed to rank/terminal and constructor-inclusive root audit. Human A1–C3 remain open.
