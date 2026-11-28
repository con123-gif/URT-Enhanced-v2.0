import URTNonzeroTerminalTransport
import C1FiniteFitSquaredStar
import Lean

/-!
Combine two ACCEPTED routes, RUN110 (46177165622) and finite C1/C2 (46174290770).
This join is PREPARED, not replayed. Keep the original complete RH endpoint
type, all original hypotheses and the quantitative height factorisation.
No Main import or new axiom. Credit Alpöge, Sernau, Claude and collaborators.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
run_cmd do
  let stages : List (Name × Name × Name × Name) := [
    (`Data.urt_direct_nonzero_integral_forms_long, `Data.urt_finite_nonzero_C,
      `c2_exists_isFitFamily, `exists_isFitFamily_finite_fused_run92),
    (`urt_nonzero_star, `urt_finite_nonzero_star,
      `Data.urt_direct_nonzero_integral_forms_long, `Data.urt_finite_nonzero_C),
    (`urt_nonzero_primeError, `urt_finite_nonzero_primeError,
      `urt_nonzero_star, `urt_finite_nonzero_star),
    (`urt_nonzero_right_half, `urt_finite_nonzero_right_half,
      `urt_nonzero_primeError, `urt_finite_nonzero_primeError),
    (`urt_nonzero_zeta_line, `urt_finite_nonzero_zeta_line,
      `urt_nonzero_right_half, `urt_finite_nonzero_right_half)]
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
  let .thmInfo c ← getConstInfo `Data.urt_finite_nonzero_C |
    throwError "URT_JOIN missing C"
  let deps := c.value.getUsedConstants
  unless deps.contains ``Data.urt_chain_volume_ne_zero &&
    deps.contains ``Data.heightLe_volume_ratio_sq &&
    deps.contains ``Data.heightLe_volume_rows &&
    deps.contains ``exists_isFitFamily_finite_fused_run92 &&
    !deps.contains ``Data.volume_iota_eq_prod_liftVolume do
    throwError "URT_JOIN wrong C suppliers"
  logInfo "URT_FINITE_NONZERO_JOIN_OK"

#print axioms Data.urt_finite_nonzero_C
#print axioms urt_finite_nonzero_star
#print axioms urt_finite_nonzero_primeError
#print axioms urt_finite_nonzero_right_half
#print axioms urt_finite_nonzero_zeta_line
