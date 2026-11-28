import URTDirectChainNonzero
import URTNativeEndpointFallback
import Lean

/-!
Native exact-body transport from RUN109 to the isolated direct injectivity C
junction. PREPARED, not compiled. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Claude and collaborators. No new premise, no Main import.
Retain full volume factorisation via the quantitative reciprocal height;
only the redundant invocation at C's final nonvanishing junction is removed.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
run_cmd do
  let stages : List (Name × Name × Name × Name) := [
    (`run91_squared_star_inequality, `urt_nonzero_star,
      `Data.run90_squared_witness_integral_forms_long,
      `Data.urt_direct_nonzero_integral_forms_long),
    (`urt_native_primeError, `urt_nonzero_primeError,
      `run91_squared_star_inequality, `urt_nonzero_star),
    (`urt_native_right_half, `urt_nonzero_right_half,
      `urt_native_primeError, `urt_nonzero_primeError),
    (`urt_native_zeta_line, `urt_nonzero_zeta_line,
      `urt_native_right_half, `urt_nonzero_right_half)]
  for (old, fresh, oldSupplier, newSupplier) in stages do
    let a ← getConstInfo oldSupplier
    let b ← getConstInfo newSupplier
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
    unless same && a.levelParams == b.levelParams do
      throwError "URT_NONZERO_JOIN supplier type mismatch {oldSupplier} {newSupplier}"
    let info ← getConstInfo old
    let some value := info.value? (allowOpaque := true) |
      throwError "URT_NONZERO_JOIN missing body {old}"
    unless value.getUsedConstants.contains oldSupplier do
      throwError "URT_NONZERO_JOIN missing old edge {old} {oldSupplier}"
    let revised := value.replace fun e =>
      match e with
      | .const n us => if n == oldSupplier then some (.const newSupplier us) else none
      | _ => none
    unless revised.getUsedConstants.contains newSupplier &&
      !revised.getUsedConstants.contains oldSupplier do
      throwError "URT_NONZERO_JOIN edge guard failed {fresh}"
    Elab.Command.liftCoreM <| Lean.addDecl (.thmDecl {
      name := fresh, levelParams := info.levelParams, type := info.type,
      value := revised })
    unless (← collectAxioms fresh).all
      (fun n => #[``propext,``Classical.choice,``Quot.sound].contains n) do
      throwError "URT_NONZERO_JOIN unexpected axiom {fresh}"
    let newInfo ← getConstInfo fresh
    let eq ← Elab.Command.liftTermElabM do Meta.isDefEq info.type newInfo.type
    unless eq && info.levelParams == newInfo.levelParams do
      throwError "URT_NONZERO_JOIN endpoint type changed {fresh}"
  logInfo "URT_NONZERO_JOIN_GUARDS_OK"

#print axioms urt_nonzero_star
#print axioms urt_nonzero_primeError
#print axioms urt_nonzero_right_half
#print axioms urt_nonzero_zeta_line
