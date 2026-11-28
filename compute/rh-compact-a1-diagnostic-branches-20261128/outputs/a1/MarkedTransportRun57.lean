import Lean
import New.Columns.LocalStatement
import A1Run84ExactContext
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

set_option pp.fullNames true

private def a1Run57SameType (a b : Lean.ConstantInfo) :
    Lean.Elab.Command.CommandElabM Unit := do
  unless a.levelParams == b.levelParams do
    Lean.throwError "RUN57 universe parameter mismatch"
  let same ← Lean.Elab.Command.liftTermElabM do
    Lean.Meta.isDefEq a.type b.type
  unless same do
    Lean.throwError "RUN57 supplier statement differs"

private def a1Run57Audit (old fresh : Lean.Name) :
    Lean.Elab.Command.CommandElabM Unit := do
  let allowed : Array Lean.Name := #[``propext, ``Classical.choice, ``Quot.sound]
  let oa ← Lean.collectAxioms old
  let na ← Lean.collectAxioms fresh
  unless oa.all (fun x => allowed.contains x) &&
      na.all (fun x => allowed.contains x && oa.contains x) do
    Lean.throwError "RUN57 new or unexpected axiom"
  let oi ← Lean.getConstInfo old
  let ni ← Lean.getConstInfo fresh
  let some ov := oi.value? (allowOpaque := true) |
    Lean.throwError "RUN57 original proof missing"
  let some nv := ni.value? (allowOpaque := true) |
    Lean.throwError "RUN57 new proof missing"
  Lean.logInfo m!"A1_ROLE|{old}|type|{oi.type.getUsedConstants.map Lean.Name.toString}"
  Lean.logInfo m!"A1_ROLE|{fresh}|type|{ni.type.getUsedConstants.map Lean.Name.toString}"
  Lean.logInfo m!"A1_ROLE|{old}|value|{ov.getUsedConstants.map Lean.Name.toString}"
  Lean.logInfo m!"A1_ROLE|{fresh}|value|{nv.getUsedConstants.map Lean.Name.toString}"
  Lean.logInfo m!"A1_AXIOMS|{old}|{oa.map Lean.Name.toString}"
  Lean.logInfo m!"A1_AXIOMS|{fresh}|{na.map Lean.Name.toString}"

run_cmd do
  let a ← Lean.getConstInfo ``Columns.hasType_markOperator
  let b ← Lean.getConstInfo ``Columns.hasType_markOperator_run55
  a1Run57SameType a b
  let some v := b.value? (allowOpaque := true) |
    Lean.throwError "RUN57 changed leaf proof missing"
  let deps := v.getUsedConstants
  if deps.contains ``Columns.hasType_markOperator then
    Lean.throwError "RUN57 changed leaf calls old leaf"
  unless deps.contains ``kernelRun54_local_double_integral do
    Lean.throwError "RUN57 changed leaf does not use new approximation"
  a1Run57Audit ``Columns.hasType_markOperator ``Columns.hasType_markOperator_run55
  Lean.logInfo "A1_RUN57_LEAF_CHECKED"

private def a1Run57Retarget (original fresh oldSupplier newSupplier : Lean.Name) :
    Lean.Elab.Command.CommandElabM Unit := do
  let .thmInfo info ← Lean.getConstInfo original |
    Lean.throwError "RUN57 original not a theorem"
  a1Run57SameType (← Lean.getConstInfo oldSupplier) (← Lean.getConstInfo newSupplier)
  let oldEdges := info.value.getUsedConstants
  unless oldEdges.contains oldSupplier && !oldEdges.contains newSupplier do
    Lean.throwError "RUN57 expected original supplier absent or new already present"
  let proof := info.value.replace fun e =>
    match e with
    | .const n levels =>
      if n == oldSupplier then some (.const newSupplier levels) else none
    | _ => none
  -- Normal checked insertion, with exactly original statement/universes.
  Lean.Elab.Command.liftCoreM <| Lean.addDecl (.thmDecl {
    name := fresh
    levelParams := info.levelParams
    type := info.type
    value := proof
  })
  let .thmInfo checked ← Lean.getConstInfo fresh |
    Lean.throwError "RUN57 checked declaration missing"
  unless checked.type == info.type && checked.levelParams == info.levelParams do
    Lean.throwError "RUN57 original type or universes changed"
  let expected := (oldEdges.filter (· != oldSupplier)).push newSupplier
  let got := checked.value.getUsedConstants
  unless expected.all (fun x => got.contains x) && got.all (fun x => expected.contains x) do
    Lean.throwError "RUN57 unexpected direct value edge change"
  if got.contains original || got.contains oldSupplier then
    Lean.throwError "RUN57 original caller/supplier retained in direct value"
  a1Run57Audit original fresh
  Lean.logInfo m!"A1_RUN57_TRANSPORT_CHECKED|{fresh}"

run_cmd do
  a1Run57Retarget ``Data.IsMarked.hasType_markOperator
    `Data.IsMarked.hasType_markOperator_run57
    ``Columns.hasType_markOperator ``Columns.hasType_markOperator_run55
  a1Run57Retarget ``Data.IsMarked.hasType_prod_markOperator_pow
    `Data.IsMarked.hasType_prod_markOperator_pow_run57
    ``Data.IsMarked.hasType_markOperator `Data.IsMarked.hasType_markOperator_run57
  a1Run57Retarget ``Data.exists_indexDvd_Bmu_divisible
    `Data.exists_indexDvd_Bmu_divisible_run57
    ``Data.IsMarked.hasType_prod_markOperator_pow `Data.IsMarked.hasType_prod_markOperator_pow_run57

#print axioms Columns.hasType_markOperator_run55
#print axioms Data.IsMarked.hasType_markOperator_run57
#print axioms Data.IsMarked.hasType_prod_markOperator_pow_run57
#print axioms Data.exists_indexDvd_Bmu_divisible_run57
