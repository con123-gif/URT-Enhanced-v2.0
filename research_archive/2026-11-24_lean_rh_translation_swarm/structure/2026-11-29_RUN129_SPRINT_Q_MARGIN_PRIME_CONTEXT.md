# RUN129 URT — actual q-margin lower-log context, reversible caller repair
29 November 2026. Source-matched caller repair, not compiled. Manager board cfc5bc886eebd65012297d4ae3a37c27c9881fee; current mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Read mission, board, live spine/ledger, relevant compact manuscript, handoff, repository rules and five mandatory lightning checkpoints. This is the manager-assigned actual A1 tail bottleneck; no separate variant, no queue or protected edits.

## Receipt and actual context
[46254891679](https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46254891679): persisted compute/rh-compact-run132-q-margin-repair-20261129/status.json blob 3b136baefb554ffdc8383018f30bc93210e81bbf, exit 1, UTC 11:14:18. Results 464740f2ac01e066a7d7cfe53c50421b4f5603c4: first failure URTActualQMargin, both terminal and human flags false. Level direction returns 0; retain its accepted result. Log d76941aee3da11ead1b552ec9479bc6da30b3b4a: line 111 missing D.HasLogLower (↑D.f * D.logB ^ 2 * (↑D.a / ↑p)) ?m.151, followed by 1 ≤ loss(p) unsolved, failed guard and sorryAx. Not accepted. The recovered hsmall and upper logarithmic bound are present in the context. RUN109 46167991747 actual three jobs reconfirmed successful; preserve RUN109 and RUN119. No new terminal graph.

Native source anchors:
- New/Columns/SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473 lines 23–25, 83–84: membership contains primality, range and nonsplit; allowedLoss S-first.
- New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547 lines 36, 292–299: ambient Fact p.Prime and PadicPlace p, same native upper bound then lower-loss proof.
- New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a line 30: D.le_loss p requires no prime/place argument.
- New/Data/Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e: hasLogBound_natCast requires NeZero A; inverse lower instance requires both upper and lower; division/mul/pow composition and le_of_hasLogBound; native bounds for f, a, logB.
- New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834 lines 25–30, 52–58, 100–101: original scale assumptions and definitions.

## Selected minimal reversible edit (handoff to integration)
In integration/RUN132_Q_MARGIN_REPAIR.py blob 677b95191b8bf4acad061f178f742c9ad1f4c92a (or continuation wrapper operating on its staged result), modify only the existing NEW callback for Data.audit_actual_prime_margin_from_source. Existing base math/2026-11-29_RUN125_ACTUAL_Q_MARGIN_DISCHARGE.lean blob 8920a05cf32a068522dac6d3990fa1dc9f0fd8d0; actual staged source blob 7d14e45e6375d95821d0b7ca428ee0d30ac82b94. Do not modify the pinned driver itself if continuation validates its hash; stage from it using a reversible edit. Replace the unique final two lines of the callback:

```lean
        have := D.hasLogUpper_of_le_of_nonneg hsmall.le
        exact (D.le_of_hasLogBound (F := 1)).trans (D.le_loss p))
```

with

```lean
        have hp : Nat.Prime p := (Finset.mem_filter.mp h).2.1
        letI : Fact p.Prime := ⟨hp⟩
        letI : NeZero p := ⟨hp.ne_zero⟩
        have := D.hasLogUpper_of_le_of_nonneg hsmall.le
        exact (D.le_of_hasLogBound (F := 1)).trans (D.le_loss p))
```

The NeZero instance is the specific missing supplier; Fact records the native context, is derived rather than imposed, and can be retained for instance search. No PadicPlace is needed by the scalar le_loss theorem. Keep all statement/guard/axiom text, hsmall, second branch, exact q, and existing stage order. In particular do not add a primality assumption for arbitrary p outside the nonsplit callback. The repair preserves every quantifier.

## Human delta / alternative only if elaboration still fails
Write X=logX, Y=logX₁, L=logB. On S, p is prime, hence 1≤p<x₁=exp Y. Thus the upper-log bound on p is Y, and its lower-log bound is 0. The native reciprocal instance gives exp(-Y)≤1/p. The native lower-log instances give f≥exp(11X), a≥exp(L+X), logB≥exp(log L)=L>0. Multiplication yields
    f L²(a/p) ≥ exp(12X + L + 2 log L - Y) ≥ 1.
Indeed c≥64 and the native scale give log L>0, X>0, Y>0, L≥10^6 Y. Therefore the exponent is strictly positive. By the exact le_loss, loss(p)≥1. This is the human mathematical content of the repaired callback; no new quantitative assumption. In the event the inferred instance still fails, explicitly install the lower bound D.HasLogLower (p : ℝ) 0 using primality and exp_zero, then assemble the above typed reciprocal/product bound rather than repeat an untyped search. Do not execute a second variant before checking the selected patch's receipt. The already-accepted abstract margin lemma gives C≤floor(allowedLoss−gain) on S, and off S the original level/other branches remain unchanged. Preserve source-first overlap. If the compiler succeeds but the direct supplier guard fails, inspect the actual value and exact unfolding; no guard relaxation on a failed declaration.

## Executed source and receipt checks
Connector-side exact assertions, 22/22 true: pinStaged, pinBase, pinDriver, pinMagnitudes, pinLocal, pinSize, pinJet, pinAdmissible, uniqueAnchor, reverse, header, guard, otherBranch, membership, nativeContext, natLower, reciprocal, loss, scale, failed, diagnostic, priority. Reproduction: retrieve the pinned blobs above and the persisted staged source and driver; assert unique two-line anchor in both, replace once and reverse byte-for-byte (UTF-8 content equality); compare prefix before ' := by\n  classical', suffix after 'open Lean in\nrun_cmd do', and unchanged second branch; assert source snippets and receipt flags/diagnostic. No new Lean execution, no rh_scan/prune/reduce/auto/frontier execution and no new graph. These checks validate source transport, not elaboration.

Adaptive choice: accepted level removed only from active obstruction queue; membership/range reconstruction succeeded in previous replay, but upper-only route failed. Add exact nonzero premise from same h (minimal repair) before explicit analytic lower-bound construction. Reject global prime hypothesis, expensive heartbeat increase, or duplicating replay. After new receipt recompute resistance at first surviving failure; no supplier retired until terminal constructor-inclusive audit. No general O(N) discovery claim.

RESUME HERE (integration): apply this unique reversible three-line insertion in the existing shared q-margin continuation, verify no newer equivalent registration, and inspect the first actual diagnostic/terminal masks. Editor may insert the above human lower-log argument at the existing A1 margin paragraph while retaining native replay OPEN. All A1–C3 human primitive gaps remain open.
