import URTFiniteNonzeroTerminal
import Run113ZeroPowerA2
import Lean

/-!
RUN114 acceleration lane, 29 November 2026: PREPARED terminal transport.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Read mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 9740bf583d9b0ea854700851f76b41035b6c0d4b,
ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e and mandatory five
lightning checkpoints. Existing RUN109 baseline and accepted integration
RUN111 terminal unchanged. Actual A2 replay run 46200284377 PASS:
status b35852cf82a7a2ac54060855bcbbdcae90bbfaad, log
b4a8aa3c3e831c0aff6780122b6951c6173f4ea1, all four axioms standard,
three exact original statements, seven complete root audits, zero missing.
Mask receipt c8c728537a668ed7b4c11f3dacf3e3b99765e502,
histogram 25db40ca3539322a3dde6fbb986bd81ac4ce8546.
Independent connector JS: reconstructed all seven root counts, union
152750, all 17 named guards, and three local old/new intersections.
span_isShort: shared 80998, removed 20, added 4560;
ramified: shared 125130, removed 11, added 3178;
short_forms: shared 152710, removed 19, added 21.
Net +2 at short_forms, +155 edges; not graph compression.
Union 5737984 edges; repeated root counts 749184, not a speed benchmark.
No new native execution this turn. No claim of global deletion.

Dynamic branch choice: successful A2 replay removes the elaboration
obstruction. Recompute: (i) transport at exists_family_covolumeSq_le
and its exact star-to-endpoint callers, preserving C and B;
(ii) reopen finite interpolation route, adds formalization obligations;
(iii) optimize local graph size, not required to verify actual caller.
Choose (i); archive alternatives. Pinned LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05
uses D.short_forms, D.enough_forms. Use exact same theorem types, no new
premises or new analytic work. Merge at existing joined C star only.
Template verified in integration RUN111, blob 74625df3fb2d0f2687189c1d85448a24cdd57969.
Prepared proof-only edge replacements with fail-closed checks.
No rh_scan/prune/reduce/auto/frontier or new SCC graph traversal run here.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
run_cmd do
  let stages : List (Name × Name × Name × Name) := [
    (`Data.exists_family_covolumeSq_le, `Data.run114_a2_family,
      `Data.short_forms, `Data.run111_short_forms),
    (`urt_finite_nonzero_star, `run114_a2_star,
      `Data.exists_family_covolumeSq_le, `Data.run114_a2_family),
    (`urt_finite_nonzero_primeError, `run114_a2_primeError,
      `urt_finite_nonzero_star, `run114_a2_star),
    (`urt_finite_nonzero_right_half, `run114_a2_right_half,
      `urt_finite_nonzero_primeError, `run114_a2_primeError),
    (`urt_finite_nonzero_zeta_line, `run114_a2_zeta_line,
      `urt_finite_nonzero_right_half, `run114_a2_right_half)]
  for (old, fresh, a, b) in stages do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    let .thmInfo orig ← getConstInfo old | throwError "URT_JOIN expected theorem {old}"
    let before := orig.value.getUsedConstants
    unless same && ai.levelParams == bi.levelParams && before.contains a &&
        !before.contains b && !orig.type.getUsedConstants.contains a do
      throwError "URT_JOIN expected proof-only edge {old} {a}"
    let revised := orig.value.replace fun e =>
      match e with
      | .const n us => if n == a then some (.const b us) else none
      | _ => none
    Elab.Command.liftCoreM <| addDecl (.thmDecl {
      name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
    let .thmInfo checked ← getConstInfo fresh | throwError "URT_JOIN missing theorem {fresh}"
    let got := checked.value.getUsedConstants
    let expected := before.map fun n => if n == a then b else n
    unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
        expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) &&
        got.contains b && !got.contains a do
      throwError "URT_JOIN unexpected dependency or type delta {fresh}"
    let oa ← collectAxioms old
    let na ← collectAxioms fresh
    unless na.all (fun n => oa.contains n &&
        #[``propext,``Classical.choice,``Quot.sound].contains n) do
      throwError "URT_JOIN unexpected axiom {fresh}"
    logInfo m!"URT_JOIN_EDGE|{fresh}"
  let .thmInfo f ← getConstInfo `Data.run114_a2_family |
    throwError "A2 missing family"
  unless f.value.getUsedConstants.contains ``Data.enough_forms &&
    f.value.getUsedConstants.contains ``Data.run111_short_forms do
    throwError "A2 lost B or new A supplier"
  let .thmInfo s ← getConstInfo `run114_a2_star |
    throwError "A2 missing star"
  unless s.value.getUsedConstants.contains ``Data.urt_finite_nonzero_C &&
    s.value.getUsedConstants.contains ``Data.finrank_rows_ne_zero do
    throwError "A2 lost C or dimension supplier"
  logInfo "RUN114_A2_JOIN_GUARDS_OK"

#print axioms Data.run114_a2_family
#print axioms run114_a2_star
#print axioms run114_a2_primeError
#print axioms run114_a2_right_half
#print axioms run114_a2_zeta_line

/- RESUME HERE: replay this file in the authenticated environment importing
both accepted modules; audit baseline and candidate endpoint with full
constructor-inclusive graph, exact types and named masks (new A2 family,
new short_forms, retained B, C, quantitative heights; original short_forms
absence only if actual terminal membership establishes it). No duplicate
cold build. HANDOFF integration/kernel/theta/audit. Human RH OPEN. -/
