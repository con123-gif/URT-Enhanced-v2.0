import New.Filling.FillingData
import ThetaCallerRun105
import Lean

/-!
RUN108 — B4 definition-level freeness path, 28 November 2026.
SOURCE-MATCHED / PREPARED, not native verified. Credit Alpöge, Sernau,
Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@
72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read latest mission/spine/ledger 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34, 579ecc1cafdb28eae7d1c97565700c571dfa7484;
AGENTS, SWARM, HANDOFF, EXPANSION and current peer results. RUN107
8fad6a64a187fd56da035280d4224f0a876d6098 retained Data.filling as a
distinct old-freeness path. RUN106 state receipt and status both returned
404 at this inspection, so no use of unaccepted caller objects as evidence
and no duplicate replay registration. RUN103 failure remains separate.
Local lean/lake not found. No native scan/prune/reduce/auto/frontier.

Actual B4 source, relative to grh-compact/src:
New/Filling/FillingData.lean 0ef8b0dfe13173b16bd0a8820a4924f10124e278
New/Filling/Setup.lean 622e7ebe5c04b7ae87652e460762da7fb2e40727
New/Filling/FillingTheorem.lean 801448ae9b895babd0d69dc4f7967d86eb006e76
New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a
Lean Declaration.lean v4.35.0 blob 43edc78d6a25067039338116c4ea093a9060b1ca
confirms DefinitionVal fields and default singleton mutual block.

FillingData lines 127–140 construct a record with a proof field
aut_columnLevel (Setup lines 22–26). Replace only its same-proposition
proof of trivial class automorphisms, not any computational field.
For the fixed native D and all unchanged constructor arguments a,
Filling.mk a h_old ... is definitionally equal to Filling.mk a h_new ...
by proof irrelevance: both h prove the same proposition. Thus the SAME
Bessel systems (including their original choice), level primes, finite
places, frames, size guards and local data are retained. No second
choice of Bessel system, rank premise, or new assumption is introduced.
The precise source edit is replacing D.classAut_columnLevel_eq_bot
with D.classAut_columnLevel_eq_bot_run105 in the Filling.mk application.
No global absence follows: other declarations/types can still refer to
old Data.filling. In particular filling_fits and poincareMap survive as
separate paths at FillingTheorem lines 14, 22–45 and the actual spread
consumer at ShortAndEnough line 177.

This is not a same-statement theorem-only transport: a definition appears
in both the type and the value of Data.columnLevel_zero_eq_comap.
Rewrite both expressions for the new caller and check definal equality.
Supply a separate original-statement bridge for compatibility; its old
type necessarily reintroduces the old definition and is NOT a reduced
graph root for absence purposes. The native rank-only RUN94 and A
RUN107 are separate, not repeated. Existing RUN105 leaf replacement
must be accepted before executing this certificate.

Actual connector JS audit: 4 exact upstream blobs, 6/6 unique source
anchors, 12/12 removed/duplicated controls rejected, 1/1 exact reversible
Filling.mk source edit. No native compilation or new axiom/graph pass.
The code below is a fail-closed candidate; preserve original/new/bridge
types and graph roles, all outstanding A1-A3/B1-B4/C/D/E/V obligations.

RESUME HERE: inspect the actual RUN106 receipt first. After its acceptance,
authenticate ThetaCallerRun105.olean and run this module with the cached
original FillingData. Require the definition, changed-type caller and
separate bridge guards, standard axioms, constructor-inclusive old/new
graphs and report original filling reachability separately for the bridge.
Then transport the accepted definition through the actual filling_fits
and B4 spread suppliers, not merely the terminal theorem. No new queue
job, no Main import, no A2/B4/RH closure. HANDOFF kernel/integration/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

private def theta108Swap (e : Lean.Expr) (a b : Lean.Name) : Lean.Expr :=
  e.replace fun x =>
    match x with
    | .const n us => if n == a then some (.const b us) else none
    | _ => none

private def theta108DefEq (a b : Lean.Expr) : Lean.Elab.Command.CommandElabM Unit := do
  let yes ← Lean.Elab.Command.liftTermElabM do
    Lean.Meta.withTransparency .all <| Lean.Meta.isDefEq a b
  unless yes do Lean.throwError "THETA108 not definitionally equal"

private def theta108EdgeGuard (before after : Lean.Expr) (a b : Lean.Name) :
    Lean.Elab.Command.CommandElabM Unit := do
  let x := before.getUsedConstants
  let y := after.getUsedConstants
  unless x.contains a && !x.contains b && !y.contains a && y.contains b do
    Lean.throwError "THETA108 required direct edge not replaced"
  let expected := (x.filter (· != a)).push b
  unless expected.all (fun n => y.contains n) && y.all (fun n => expected.contains n) do
    Lean.throwError "THETA108 unexpected direct edge change"

private def theta108Audit (a b : Lean.Name) : Lean.Elab.Command.CommandElabM Unit := do
  let x ← Lean.getConstInfo a
  let y ← Lean.getConstInfo b
  unless x.levelParams == y.levelParams do Lean.throwError "THETA108 universe mismatch"
  theta108DefEq x.type y.type
  let ax ← Lean.collectAxioms a
  let bx ← Lean.collectAxioms b
  let allowed : Array Lean.Name := #[``propext, ``Classical.choice, ``Quot.sound]
  unless ax.all (fun n => allowed.contains n) &&
      bx.all (fun n => allowed.contains n && ax.contains n) do
    Lean.throwError "THETA108 new or unexpected axiom"
  for n in #[a,b] do
    let info ← Lean.getConstInfo n
    let some v := info.value? (allowOpaque := true) |
      Lean.throwError "THETA108 missing declaration value"
    Lean.logInfo m!"THETA108_TYPE|{n}|{(Lean.toJson (reprStr info.type)).compress}"
    for d in info.type.getUsedConstants do
      Lean.logInfo m!"THETA108_EDGE|{n}|type|{d}"
    for d in v.getUsedConstants do
      Lean.logInfo m!"THETA108_EDGE|{n}|value|{d}"
    Lean.logInfo m!"THETA108_AXIOMS|{n}|{← Lean.collectAxioms n}"

run_cmd do
  let a := ``Data.filling
  let b := `Data.filling_run108
  let old := ``Data.classAut_columnLevel_eq_bot
  let new := ``Data.classAut_columnLevel_eq_bot_run105
  theta108Audit old new
  let .defnInfo info ← Lean.getConstInfo a |
    Lean.throwError "THETA108 expected definition"
  unless info.safety == .safe && info.all == [a] do
    Lean.throwError "THETA108 unexpected mutual/unsafe definition"
  let value := theta108Swap info.value old new
  theta108EdgeGuard info.value value old new
  unless !info.type.getUsedConstants.contains old && !value.getUsedConstants.contains a do
    Lean.throwError "THETA108 original dependency retained in definition"
  Lean.Elab.Command.liftCoreM <| Lean.addDecl (.defnDecl {
    name := b, levelParams := info.levelParams, type := info.type,
    value := value, hints := info.hints, safety := info.safety })
  let .defnInfo checked ← Lean.getConstInfo b |
    Lean.throwError "THETA108 checked definition missing"
  unless checked.type == info.type && checked.value == value do
    Lean.throwError "THETA108 definition altered"
  theta108Audit a b
  let us := info.levelParams.map Lean.Level.param
  theta108DefEq (.const a us) (.const b us)
  Lean.logInfo "THETA108_DEFINITION_CHECKED"

run_cmd do
  let old := ``Data.columnLevel_zero_eq_comap
  let fresh := `Data.columnLevel_zero_eq_comap_run108
  let a := ``Data.filling
  let b := `Data.filling_run108
  let .thmInfo info ← Lean.getConstInfo old |
    Lean.throwError "THETA108 expected caller theorem"
  let ty := theta108Swap info.type a b
  let value := theta108Swap info.value a b
  theta108EdgeGuard info.type ty a b
  theta108EdgeGuard info.value value a b
  theta108DefEq info.type ty
  unless !value.getUsedConstants.contains old do
    Lean.throwError "THETA108 original caller shortcut"
  Lean.Elab.Command.liftCoreM <| Lean.addDecl (.thmDecl {
    name := fresh, levelParams := info.levelParams, type := ty, value := value })
  theta108Audit old fresh
  Lean.logInfo "THETA108_CHANGED_TYPE_CALLER_CHECKED"

run_cmd do
  let old := ``Data.columnLevel_zero_eq_comap
  let fresh := `Data.columnLevel_zero_eq_comap_run108
  let bridge := `Data.columnLevel_zero_eq_comap_run108_original
  let info ← Lean.getConstInfo old
  let us := info.levelParams.map Lean.Level.param
  Lean.Elab.Command.liftCoreM <| Lean.addDecl (.thmDecl {
    name := bridge, levelParams := info.levelParams, type := info.type,
    value := .const fresh us })
  let ci ← Lean.getConstInfo bridge
  unless ci.type == info.type do Lean.throwError "THETA108 bridge statement changed"
  theta108Audit old bridge
  Lean.logInfo "THETA108_ORIGINAL_STATEMENT_BRIDGE_CHECKED"

#print axioms Data.filling
#print axioms Data.filling_run108
#print axioms Data.columnLevel_zero_eq_comap
#print axioms Data.columnLevel_zero_eq_comap_run108
#print axioms Data.columnLevel_zero_eq_comap_run108_original
