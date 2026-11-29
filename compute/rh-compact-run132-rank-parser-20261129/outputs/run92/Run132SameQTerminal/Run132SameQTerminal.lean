import URTRun131RankStar
import Run119ConfluentA2B4PairedC
open Lean

set_option debug.skipKernelTC false
set_option maxHeartbeats 0

private def run132Transport (old fresh src dst : Name) :
    Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old
    | throwError "RUN132 original is not a theorem"
  let a ← getConstInfo src
  let b ← getConstInfo dst
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "RUN132 supplier type mismatch"
  let cs := orig.value.getUsedConstants
  unless cs.contains src && !cs.contains dst &&
      !orig.type.getUsedConstants.contains src do
    throwError "RUN132 expected proof-only edge missing"
  let v := orig.value.replace fun e =>
    match e with
    | .const n us => if n == src then some (.const dst us) else none
    | _ => none
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams, type := orig.type, value := v })
  let .thmInfo checked ← getConstInfo fresh
    | throwError "RUN132 missing transported theorem"
  let nc := checked.value.getUsedConstants
  unless checked.type == orig.type && checked.value == v &&
      nc.contains dst && !nc.contains src do
    throwError "RUN132 transport receipt mismatch"
  logInfo m!"RUN132_TRANSPORT_OK {fresh}"

run_cmd do
  run132Transport `run119_a2_b4_paired_relative_primeError
    `run132_same_q_primeError `run119_a2_b4_paired_relative_star `urt_run131_hybrid_star
  run132Transport `run119_a2_b4_paired_relative_right_half
    `run132_same_q_right_half `run119_a2_b4_paired_relative_primeError `run132_same_q_primeError
  run132Transport `run119_a2_b4_paired_relative_zeta_line
    `run132_same_q_zeta_line `run119_a2_b4_paired_relative_right_half `run132_same_q_right_half
  logInfo "RUN132_SAME_Q_TERMINAL_GUARDS_OK"

#print axioms run132_same_q_primeError
#print axioms run132_same_q_right_half
#print axioms run132_same_q_zeta_line
