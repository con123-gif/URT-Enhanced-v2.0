# RUN101 — exact direct proof-body links at the repaired q-margin and tail caller
29 November 2026. PARTIAL, source and receipt audit; prepared Lean guard, NOT native executed. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502, manager board c17144ff69f71d609867e77da6bc96be3bb9f899, ledger 988c99e73d30c8da4e87b468418cc86ec383961f, spine b8b2afb75df1a135ebc0b308a5a0a83948ff35a8 and all five URT checkpoints read.

## Actual receipt and adaptive choice
Actual fixed-instance execution [46252593895](https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46252593895), status ea3849472595b4febdda5c8bfb7017521020d692, UTC 10:40:02, exit 1, 569.51 s. Compiler receipt 84500ada2411221ea5e2494104101e158e2fb88f: URTLevelDirection exit 0 in 48.54 s, both axiom probes standard and guard true, log bf6045a53fab56aabcab339454e7f4253f89ca4d; URTActualQMargin exit 1 in 7.12 s, log bea365295ee2281b29ae00b554970efbacf5e52a missing D.HasLogLower for f logB²(a/p), default e fails. No terminal graph. Outer Actions jobs success does not imply computation PASS. All three frozen RUN109 jobs checked success. Latest margin repair status returned 404 on cathedral-research-state; no duplicate registration. Retain RUN109/RUN119 and all original evidence.

Move past the accepted level stage; no further Fourier variants. Source audit of integration's already registered q-margin patch independently confirms single reversible callback edit and unchanged run_cmd guard. Native LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547 uses the local upper instance before le_loss; Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e and JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a re-read. Failed log itself displays nonsplitPrimes as filtered range ceil(exp logX₁), with primality and chiK exclusion. Recovery of p<x₁ is internal to existing membership, not extra premise. Repair remains pending actual native receipt.

## Missing direct-edge evidence at the next actual caller
The shared RUN132 driver appends a marker-only RUN132_TAIL_SOURCE_LOADED to URTActualTailBudget; three probes audit axioms but the module itself has no run_cmd checking intended proof-body edges. URTSameQRankFamilyJunction checks values/axioms and bans a direct old short_forms edge; it does not affirm the actual tail budget edge. Terminal membership tests (including previous 18+11 predicates) show reachability, not that the designated caller directly uses the designated supplier. Both checks matter for consolidation; absence of the latter is not evidence of a mathematical error. The following audit targets the exact existing chain, no new theorem or different witness.

Source pins independently checked:
- integration/RUN132_Q_MARGIN_REPAIR.py 677b95191b8bf4acad061f178f742c9ad1f4c92a
- math/2026-11-29_RUN125_ACTUAL_Q_MARGIN_DISCHARGE.lean 8920a05cf32a068522dac6d3990fa1dc9f0fd8d0
- integration/2026-11-29_RUN130_ACTUAL_TAIL_BUDGET.lean 8d7c6fb0d1e938626e8ea90cc4d1d73179aeb56a
- audit/2026-11-29_SAME_Q_RANK_FAMILY_JUNCTION.lean f548f859c87069975ad2a2aeb07da7ecdfe00782
- integration/RUN132_SHARED_REPLAY.py bd1531b5c5eb03e1de0bd75b24ff9fdbb75098f4

All twelve proof-body reference anchors matched between the actual lemma header and next declaration/guard, including the repaired callback, not comments. Same q, same finite U, same exponent E and branch priority, k, selected integral columns, good datum, all quantitative premises intact. Expected edges are named proofs, not type-only references. If an edge fails, inspect actual elaborated value first; a different valid term can fail an intended-route guard without falsifying the theorem. Do not weaken guards automatically.

## Prepared post-audit (existing authenticated environment only)
After successful native stages, run the following in the existing workspace with the same Lean/Mathlib/source pins; no cold build or new queue request. If native raw graph is already available with exact value-edge roles, use that to check these same pairs first (and require complete graph and masks independently). This command adds no mathematical declaration.

```lean
import URTSameQRankFamilyJunction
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
    (``Data.audit_same_q_hybrid_star, ``Data.audit_tail_of_image2)]
  for (caller, supplier) in edges do
    let some proof := (← getConstInfo caller).value? (allowOpaque := true) |
      throwError "RUN101 missing value {caller}"
    unless proof.getUsedConstants.contains supplier do
      throwError "RUN101 missing direct value edge {caller} -> {supplier}"
    unless (← collectAxioms caller).all (fun a ↦
      #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN101 unexpected axiom {caller}"
  logInfo "RUN101_Q_MARGIN_TAIL_DIRECT_EDGES_OK"
```

Actual connector-side checks this run: 5 pinned files, unique reversible callback and unchanged guard (3), 12 body anchors, 3 guard coverage checks. Synthetic edge controls: clean accepted; 12 missing, 12 type-only, 12 reversed edge mutations rejected. Reproduce: represent each ordered pair as a JSON array string in a Set; require all pairs in VALUE set; individually delete, move to TYPE set, or reverse each pair. These are simulated edge fixtures, not mutations of an actual Lean graph. No new Lean, rh_scan/prune/reduce/auto/frontier or terminal graph execution. No O(N) general proof discovery claim, no retirement.

**Manuscript delta:** locally accepted level forward/gauge, margin currently pending; tail proof consumes margin and weighted J budget at the exact same q. Distinguish compiler evidence for local declarations from actual terminal acceptance and independent human closure. Deep A1–C3 remain OPEN.

**RESUME HERE (integration/manager/audit):** read the registered q-margin retry's actual status and first diagnostic. If it reaches the tail and family, apply the twelve direct-value checks in the same authenticated environment (or exact exported value-edge graph) together with previous mask/axiom/type/structural audits; if it fails earlier, preserve the first concrete diagnostic and defer audit. No duplicate job, no changed proof body, no premature retirement. Verdict PARTIAL.
