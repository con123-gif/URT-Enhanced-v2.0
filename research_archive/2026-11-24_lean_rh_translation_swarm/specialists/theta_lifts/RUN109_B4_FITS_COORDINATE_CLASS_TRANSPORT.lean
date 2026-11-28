import New.Filling.FillingTheorem
import ThetaFillingRun108
import Lean

/-!
RUN109 — B4 proof-field propagation and independent class-count bypass.
28 November 2026. SOURCE-MATCHED / PREPARED; no native replay.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34, 579ecc1cafdb28eae7d1c97565700c571dfa7484.
RUN108 1ce90828e212b9f091f1db6a5a3d607f26d25ed9 is a candidate
prerequisite, not accepted. Stage it as ThetaFillingRun108 only after
RUN105 has a valid receipt. RUN106 status and output both returned 404
at this inspection. Run 46149589337 actually executed the older
rh-compact-a2-accepted-callers job, not the direct-cut job; do not use
its green infrastructure state as a RUN106 result. No local lean/lake.
No new queue or cold rebuild; no native scan/prune/reduce/auto/frontier.

Pinned source and direct dependencies:
New/Seesaw/BesselGeneric.lean a7c7ef1df4208394af100088f6e142c6acbceac8
New/Filling/FillingTheorem.lean 801448ae9b895babd0d69dc4f7967d86eb006e76
New/Filling/FillingAdmissible.lean b52e37db6879e90b3592d2bc5d2a78140c79c86d
New/Filling/RowDimension.lean 5f8292b806de0cc8a11c560b573efb6ec7fe7316
New/Seesaw/UnfoldingStages.lean 5e6b4189ad78c708ce8f30888678b4467672b850

Mathematical step: for the SAME D, replace the proof of trivial
automorphisms in Filling.mk, retaining every computational field
(in particular the original Bessel choices). For the resulting
definitionally equal filling records, the fits proposition is unchanged
up to conversion. The old and new proofs are interchangeable by proof
irrelevance. Consequently the SAME coordinate equivalence and Poincare
map can be transported, with no change to the chosen form:
 P_new = Fits_new.poincareMap.1 ∘ columnCoords_new = P_old
as definitional equality, subject to native verification below.
No arbitrary new choice or replacement of an analytic theorem.

A distinct bypass survives in FillingAdmissible.card_classes_filling:
card_classes_eq_classSum takes D.classAut_columnLevel_eq_bot directly,
not merely through Data.filling. Replace that proof and the level
comap equality by their RUN105/RUN108 replacements. Keep the
class-sum, relative-index, mass, lattice-stabilizer and cardinality
suppliers. This identifies an actual additional B4 caller, not a
repetition of RUN108's level-comap theorem.

Do NOT assert global old-leaf absence. The IsAdmissible instance uses
the class count, Fits and level comap; its proof and its implicit
applications in Moments must be transported separately. RowDimension
uses filling_fits, and UnfoldingStages uses it in recursive definitions.
Those paths, old/new graph/type/value edges and primitive A/B/C
obligations remain. In this certificate only actual direct occurrences
are replaced, with required explicit supplier occurrences checked.
A full-transparency equality guard on definitions ensures that no
Poincare map or coordinate equivalence is silently changed.

Actual source test (connector JS): 5 authenticated blobs,
15/15 unique anchors, 30/30 removed/duplicated controls rejected.
This checks source only, not elaborated occurrence counts, native
conversion or axioms. The script deliberately fails closed if any
expected edge or definal equality is absent. Retain original/reduced
roots separately in the subsequent constructor-inclusive graph.

RESUME HERE: authenticate RUN106's actual direct-cut receipt, then
compile RUN108 followed by THIS module in the same authenticated cache.
On acceptance, inspect the IsAdmissible instance by its actual
elaborated name and transport its type/value plus row-dimension and
spread consumers. Require exact dependency masks and standard axioms.
No B4/RH closure. HANDOFF kernel/integration/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

private def theta109Swap (e : Lean.Expr) (subs : Array (Lean.Name × Lean.Name)) : Lean.Expr :=
  e.replace fun x =>
    match x with
    | .const n us =>
      match subs.find? (fun p => p.1 == n) with
      | some p => some (.const p.2 us)
      | none => none
    | _ => none

private def theta109DefEq (a b : Lean.Expr) : Lean.Elab.Command.CommandElabM Unit := do
  let ok ← Lean.Elab.Command.liftTermElabM do
    Lean.Meta.withTransparency .all <| Lean.Meta.isDefEq a b
  unless ok do Lean.throwError "THETA109 conversion failed"

private def theta109Guard (a b : Lean.Expr) (subs : Array (Lean.Name × Lean.Name)) :
    Lean.Elab.Command.CommandElabM Unit := do
  let before := a.getUsedConstants
  let after := b.getUsedConstants
  let expected := (before.filter (fun n => !subs.any (fun p => p.1 == n))) ++
    ((subs.filter (fun p => before.contains p.1)).map (·.2))
  unless expected.all (fun n => after.contains n) &&
      after.all (fun n => expected.contains n) do
    Lean.throwError "THETA109 unexpected type/value edge change"

private def theta109Transport (old fresh : Lean.Name)
    (subs : Array (Lean.Name × Lean.Name)) (required : Array Lean.Name) :
    Lean.Elab.Command.CommandElabM Unit := do
  let info ← Lean.getConstInfo old
  let some v := info.value? (allowOpaque := true) |
    Lean.throwError "THETA109 missing value"
  let deps := info.type.getUsedConstants ++ v.getUsedConstants
  unless required.all (fun n => deps.contains n) do
    Lean.throwError m!"THETA109 expected explicit supplier absent {old}"
  for (a,b) in subs do
    unless !deps.contains b do Lean.throwError "THETA109 stale fresh edge"
    let ai ← Lean.getConstInfo a
    let bi ← Lean.getConstInfo b
    unless ai.levelParams == bi.levelParams do Lean.throwError "THETA109 supplier universes"
    theta109DefEq ai.type bi.type
    let us := ai.levelParams.map Lean.Level.param
    theta109DefEq (.const a us) (.const b us)
  let ty := theta109Swap info.type subs
  let value := theta109Swap v subs
  theta109Guard info.type ty subs
  theta109Guard v value subs
  theta109DefEq info.type ty
  unless !value.getUsedConstants.contains old &&
      !ty.getUsedConstants.contains old do
    Lean.throwError "THETA109 self/old shortcut"
  match info with
  | .thmInfo t =>
    Lean.Elab.Command.liftCoreM <| Lean.addDecl (.thmDecl {
      name := fresh, levelParams := t.levelParams, type := ty, value := value })
  | .defnInfo d =>
    unless d.safety == .safe && d.all == [old] do
      Lean.throwError "THETA109 unsupported mutual/unsafe definition"
    Lean.Elab.Command.liftCoreM <| Lean.addDecl (.defnDecl {
      name := fresh, levelParams := d.levelParams, type := ty, value := value,
      hints := d.hints, safety := d.safety })
  | _ => Lean.throwError "THETA109 unsupported declaration kind"
  let ci ← Lean.getConstInfo fresh
  unless ci.type == ty && ci.levelParams == info.levelParams do
    Lean.throwError "THETA109 changed declaration"
  let some cv := ci.value? (allowOpaque := true) |
    Lean.throwError "THETA109 missing checked value"
  unless cv == value do Lean.throwError "THETA109 changed checked value"
  let us := info.levelParams.map Lean.Level.param
  theta109DefEq (.const old us) (.const fresh us)
  let ax ← Lean.collectAxioms old
  let bx ← Lean.collectAxioms fresh
  let allowed : Array Lean.Name := #[``propext, ``Classical.choice, ``Quot.sound]
  unless ax.all (fun n => allowed.contains n) &&
      bx.all (fun n => allowed.contains n && ax.contains n) do
    Lean.throwError "THETA109 unexpected/new axiom"
  for n in #[old, fresh] do
    let i ← Lean.getConstInfo n
    let some w := i.value? (allowOpaque := true) |
      Lean.throwError "THETA109 graph value missing"
    Lean.logInfo m!"THETA109_TYPE|{n}|{(Lean.toJson (reprStr i.type)).compress}"
    for d in i.type.getUsedConstants do
      Lean.logInfo m!"THETA109_EDGE|{n}|type|{d}"
    for d in w.getUsedConstants do
      Lean.logInfo m!"THETA109_EDGE|{n}|value|{d}"
    Lean.logInfo m!"THETA109_AXIOMS|{n}|{← Lean.collectAxioms n}"
  Lean.logInfo m!"THETA109_CHECKED|{fresh}"

run_cmd do
  let fill : Lean.Name × Lean.Name := (`Data.filling, `Data.filling_run108)
  let fits : Lean.Name × Lean.Name := (`Data.filling_fits, `Data.filling_fits_run109)
  let coords : Lean.Name × Lean.Name := (`Data.columnCoords, `Data.columnCoords_run109)
  let poincare : Lean.Name × Lean.Name := (`Data.poincare, `Data.poincare_run109)
  theta109Transport fits.1 fits.2 #[fill] #[fill.1]
  theta109Transport coords.1 coords.2 #[fill, fits] #[fits.1]
  theta109Transport poincare.1 poincare.2 #[fill, fits, coords] #[fits.1, coords.1]
  let comap : Lean.Name × Lean.Name :=
    (`Data.columnLevel_zero_eq_comap, `Data.columnLevel_zero_eq_comap_run108)
  let free : Lean.Name × Lean.Name :=
    (`Data.classAut_columnLevel_eq_bot, `Data.classAut_columnLevel_eq_bot_run105)
  theta109Transport `Data.card_classes_filling `Data.card_classes_filling_run109
    #[fill, comap, free] #[fill.1, comap.1, free.1]

#print axioms Data.filling_fits
#print axioms Data.filling_fits_run109
#print axioms Data.columnCoords
#print axioms Data.columnCoords_run109
#print axioms Data.poincare
#print axioms Data.poincare_run109
#print axioms Data.card_classes_filling
#print axioms Data.card_classes_filling_run109
