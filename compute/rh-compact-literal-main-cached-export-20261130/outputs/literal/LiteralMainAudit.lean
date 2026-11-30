import Main
import Lean
open Lean in
run_cmd do
  let a ← getConstInfo ``riemannHypothesis
  let b ← getConstInfo ``New.grh
  unless a.levelParams.isEmpty && b.levelParams.isEmpty do
    throwError "unexpected universe parameters"
  let sameA ← Elab.Command.liftTermElabM do
    Meta.isDefEq a.type (mkConst ``RiemannHypothesis)
  let sameB ← Elab.Command.liftTermElabM do
    Meta.isDefEq b.type (mkConst ``DirichletLNonvanishingRightOfHalf)
  unless sameA && sameB do throwError "original statement mismatch"
  let some v := a.value? (allowOpaque := true) | throwError "no RH body"
  let ds := v.getUsedConstants
  unless ds.contains ``New.grh && ds.contains ``New.zeta_zeros_on_line do
    throwError "original proof edge mismatch"
  logInfo "LITERAL_MAIN_TYPES_AND_EDGES_OK"
#print axioms riemannHypothesis
#print axioms New.grh
