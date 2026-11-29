# RUN102 — role-sensitive q-margin and actual same-q rank guards
29 November 2026. PARTIAL: actual failed receipt re-read; source assertions executed, native postcheck prepared only. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502, manager board cfc5bc886eebd65012297d4ae3a37c27c9881fee, spine 930d93b23b50dac292954de5a3c00ddc0d4d6261, latest live ledger and all five URT checkpoints consulted. Assigned kernel lane; no new proof variant or duplicate build.

## Actual receipt, next live obstruction
RUN132 q-margin continuation [46254891679](https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46254891679) persisted status 3b136baefb554ffdc8383018f30bc93210e81bbf, exit 1 at 11:14:18 UTC, 908.92 s; compiler result 464740f2ac01e066a7d7cfe53c50421b4f5603c4; staged source 7d14e45e6375d95821d0b7ca428ee0d30ac82b94; log d76941aee3da11ead1b552ec9479bc6da30b3b4a. Line 111:15 still fails HasLogLower for f logB²(a/p), with upper bound now in context; remaining 1≤loss p, failed supplier guard and sorryAx. Wrapper jobs success but persisted compute failed. All three frozen RUN109 jobs re-read success; do not touch RUN109/RUN119 or their graphs. No terminal graph on this failed run. Registry inspected: only the previous q-margin registration present at that read (blob a106c0a32f3b25368c45261876a7e04465360f7b); integration owns any further registration.

Adaptive route: upper-only retry rejected on actual receipt. Confirm the peer's three-line insertion in the existing callback, before the unique upper-bound line, restores prime/nonzero context without changing theorem header or guard:
```lean
        have hp : Nat.Prime p := (Finset.mem_filter.mp h).2.1
        letI : Fact p.Prime := ⟨hp⟩
        letI : NeZero p := ⟨hp.ne_zero⟩
```
Pinned Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e lines 53–54 require NeZero for the nat-cast lower bound; lines 68–72 require lower AND upper for reciprocal lower. JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a line 30 has the actual le_loss. SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473 lines 83–88 preserve S-first allowedLoss and weighted sum. Existing audit 9f3cd72cef3d132b050d141b68a68c9a2dc3045a establishes the factorwise human lower bound and exact fallback. Do not repeat it.

**One next caller hazard identified:** RUN130's existing J-bound proof also uses the same le_of_hasLogBound / le_loss chain, with a local Fact p.Prime but no explicit NeZero p. If the repaired margin succeeds and this precise lower-bound instance fails at the tail, the corresponding one-line local insertion immediately after its unique Fact anchor is `letI : NeZero p := ⟨hsmall.2.1.ne_zero⟩`. Reversible source insertion independently checked. Fact may already suffice through instance search; do not call this a demonstrated failure or preemptively change the accepted source. No extra global premise or new witness. Same p, q, E, integral columns, U, k, S-first priority and xB budget retained.

## Guard roles — preserve acceptance, distinguish diagnostic from mathematical error
Original ACTUAL_Q_MARGIN guard requires Data.allowedLoss directly in the VALUE. The exact theorem TYPE explicitly contains it, while the source proof uses simp [Data.allowedLoss, mul_assoc]; simplifier/elaborator may unfold a definition rather than retain its name in the proof. A theorem with the exact original type and a valid value might therefore have only a type edge to allowedLoss; not yet observed here because the actual declaration has sorryAx. Do not waive the current guard on a failed value. Proposed role-aware diagnostic, to be considered only if the native proof has no errors, unchanged complete type/universes, and standard axioms. Mandatory direct proof suppliers remain audit_native_exponent_cases, hasLogUpper_of_le_of_nonneg and le_loss. Log direct allowedLoss presence separately from the type edge; if missing, obtain actual term and independent audit approval before any guard replacement. A type-only edge cannot substitute for a required theorem value edge. Full constructor-inclusive reachability remains independently required.

## Prepared bounded postcheck, actual caller chain
Append/run in the existing authenticated environment only after respective stages compile; no alternate job. Import URTRun131RankStar if all stages present; for margin-only postcheck use URTActualQMargin and the margin group only, likewise at tail and family. Existing original guards remain required. The following is a proposed postcheck, not a native result.
```lean
import URTRun131RankStar
import Lean
set_option debug.skipKernelTC false
open Lean in
run_cmd do
  let edges : Array (Name × Name) := #[
    (``Data.audit_actual_prime_margin_from_source, ``audit_native_exponent_cases),
    (``Data.audit_actual_prime_margin_from_source, ``Data.hasLogUpper_of_le_of_nonneg),
    (``Data.audit_actual_prime_margin_from_source, ``Data.le_loss),
    (``Data.urt_prime_J_le_x_allowedLoss, ``Data.le_loss),
    (``Data.urt_prime_J_le_x_allowedLoss, ``Data.hasLogUpper_of_le_of_nonneg),
    (``Data.urt_prime_J_weighted_budget, ``Data.urt_prime_J_le_x_allowedLoss),
    (``Data.urt_prime_J_weighted_budget, ``Data.sum_allowedLoss_mul_log_le),
    (``Data.urt_integral_selected_tail_budget, ``Data.audit_actual_prime_margin_from_source),
    (``Data.urt_integral_selected_tail_budget, ``Data.urt_prime_J_weighted_budget),
    (``Data.urt_integral_selected_tail_budget, ``Data.urt_integral_selected_tail),
    (``Data.audit_tail_of_image2, ``Data.urt_integral_selected_tail_budget),
    (``Data.audit_same_q_hybrid_star, ``Data.audit_tail_of_image2),
    (``Data.audit_same_q_hybrid_star, ``Data.audit_common_q_short_only),
    (``Data.audit_same_q_hybrid_star, ``Data.audit_common_q_prefix),
    (``Data.audit_same_q_hybrid_star, ``audit_span_same_q),
    (``Data.audit_same_q_hybrid_star, ``Data.urt_hybrid_star_of_sets),
    (``Data.urt_actual_nested_raw_ranks, ``urt_spread_weaken),
    (``Data.urt_actual_nested_raw_ranks, ``urt_spread_enclosing_rank),
    (``Data.urt_actual_nested_raw_ranks, ``exists_few_translates),
    (``Data.urt_actual_nested_raw_ranks, ``Data.ramifiedColumns_fill_rows_run122),
    (``Data.urt_actual_nested_raw_ranks, ``Data.finrank_rows_ne_zero_run122),
    (``urt_run131_hybrid_star, ``Data.audit_same_q_hybrid_star),
    (``urt_run131_hybrid_star, ``Data.urt_actual_nested_raw_ranks)]
  let mut seen : Array Name := #[]
  for (caller, supplier) in edges do
    let some proof := (← getConstInfo caller).value? (allowOpaque := true) |
      throwError "RUN102 missing value {caller}"
    unless proof.getUsedConstants.contains supplier do
      throwError "RUN102 missing direct value edge {caller} -> {supplier}"
    unless seen.contains caller do
      unless (← collectAxioms caller).all (fun a ↦
        #[``propext,``Classical.choice,``Quot.sound].contains a) do
        throwError "RUN102 unexpected axiom {caller}"
      seen := seen.push caller
  let info ← getConstInfo ``Data.audit_actual_prime_margin_from_source
  unless info.type.getUsedConstants.contains ``Data.allowedLoss do
    throwError "RUN102 missing required margin type edge"
  let some proof := info.value? (allowOpaque := true) |
    throwError "RUN102 missing margin proof"
  let direct := proof.getUsedConstants.contains ``Data.allowedLoss
  logInfo m!"RUN102 allowedLoss direct-value={direct}; type-edge=true"
  logInfo "RUN102_ROLE_POSTCHECK_OK"
```
This marker is a role postcheck only, not permission to remove the earlier guard. If a source anchor is not retained in an elaborated value, inspect that actual proof term and record a scoped diagnostic rather than automatically relaxing the guard. Membership extraction `Finset.mem_filter.mp h` is source-checked; no required exact name for generated instance constructor/projection. Report actual term dependencies and axiom list, not an inferred native edge. For a graph-only audit require exact value-edge roles; mere reachability or name counts are insufficient. The 23 pairs include RUN101's 12 and 11 additional caller links; several also appear in native RUN131's own guard. These are not 23 new mathematical lemmas.

## Actual checks and reproducibility
Fetched RUN125 margin source 8920a05cf32a068522dac6d3990fa1dc9f0fd8d0; RUN130 tail 8d7c6fb0d1e938626e8ea90cc4d1d73179aeb56a; same-q family f548f859c87069975ad2a2aeb07da7ecdfe00782; RUN131 rank f212a090edb0aef061f68467c6d680295f4ea5e5; actual staged margin and receipt above. Extract each lemma body starting at first ':= by' through next lemma / open Lean / #print axioms; search exact dotted names (D. prefix for Data methods). All 23 intended supplier references + membership anchor present (24/24). Six reversible/header/guard/unique-anchor tests true (four margin, two tail). No local Lean/rh_scan/prune/reduce/auto/frontier execution. Synthetic role fixtures: 23 required pairs, 69/69 individually removed, moved to type-only, or reversed mutations rejected; 4/4 further controls rejected (missing allowedLoss type edge, allowedLoss value edge without type, sorryAx, fake axiom). Both valid role fixtures accepted (allowedLoss type with/without optional direct-value observation). Reproduce by encoding ordered pairs as JSON strings in sets V and T; require all 23 in V, allowedLoss pair in T, and only standard axioms; remove one pair from V for each mutation and move/reverse as applicable. This is fixture logic, not native verification or waiver of original guard. Actual global deletion: none. No general O(N) proof discovery claim.

Manuscript-ready delta: local Fourier/gauge accepted again, q-margin still invalid in the latest persisted run; prime/nonzero context recovered from existing S-membership is the sole selected next repair. Tail and rank conditional on exact same q and retained budget/scale/spread suppliers, not yet replayed. Preserve all deep A1–C3 gaps and previous baseline evidence.

**RESUME HERE (integration / manager / audit):** inspect the actual local prime/nonzero replay once integration registers it; apply role postcheck at first successful available stage, and use the tail local NeZero insertion only if the identical lower-bound diagnostic arises. At full terminal success reconcile all existing root masks and exact membership, structural and axiom audits. No duplicate build or retirement before acceptance. Verdict PARTIAL.
