import New.Endgame.LongForms
import ThetaCallerRun105
import Lean

/-!
RUN107 — compiler failure localization and staged actual A/joint witness transport.
28 November 2026. SOURCE-MATCHED / PREPARED, not native verified.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Latest mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34, 579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, EXPANSION and continuity read.

ACTUAL failed RUN103 receipt a748dc60a2576889adb1ad38ef4aa43e61a90202,
status 7fd8cdb79e602ad4bf996f0ff038250b28da963d, run 46149589337.
All cache and accepted-leaf intake stages exit 0; caller exit 1,
106.09 s aggregate. Compiler log blob 7adcd6b22476e6eb869acf418e8b9c0882e473f5:
19 error(lean.unknownIdentifier), seven distinct fresh run84 names,
one THETA84_LEAF_CHECKED, zero THETA84_CHECKED markers. No downstream
proof/graph acceptance. Cause: double-backtick resolved constant name
quotation for not-yet-created declarations, including same run_cmd block.
RUN105 already uses single-backtick raw Names for these fresh targets;
RUN106 is the existing distinct replay. Its result was absent (404)
at this inspection. Do not duplicate it or reinterpret RUN103 as math failure.

RUN85 generator (blob 041fd30be0458a8d34da98ee67cbcfb3754dc179) has the
same latent quotation defect in its nine actual A/joint transports.
This file ports that exact dependency spec onto the direct-cut RUN105
suppliers, with each addition a separate command, single-backtick names
for all newly added declarations, and double-backtick only original
existing constants. It imports the RUN105 object only after acceptance;
does not recompile leaf or seven callers. Helper is RUN105's same-type,
exact proof-value substitution, kernel addDecl and axiom/type guard
(blob c3200b1a60a3251888e416477558f845b2f7fc2d), renamed for this module.
Keep the whole original theorem type and universe parameters, same D,
normalization, finite row basis, all local/archimedean bounds. In particular
the marked, jet, collision and ordinary index branches remain distinct;
all three short_forms inputs are transported. enough_forms is unchanged,
and Data.filling (a definition, not theorem) retains an independent
classAut_columnLevel_eq_bot path. No global absence claim.

Executed JS source audit: four exact pinned source blobs (in order
New/Columns/LocalStatement, New/Endgame/ShortAndEnough,
New/Endgame/LongForms, New/Filling/FillingData):
9d5bd0d698b0db2850cbd306d8d400d7e99a3547,
b99eea0689be372d84362c58272b705e104b6a3a,
9eff36cf003ac398fbd24361e80e95a03d0b0e05,
0ef8b0dfe13173b16bd0a8820a4924f10124e278.
14/14 source dependency anchors, 14/14 removed-edge controls rejected,
nine topologically ordered commands, no double-backtick fresh targets,
enough_forms and filling boundary checked. These are static checks only.
No new native scan/prune/reduce/auto/frontier, compiler/axiom/graph result.
Preserve original/reduced graphs, RUN103 failure, RUN106 pending state,
and all A1-A3/B/C/D/E/V obligations. No Main import or new queue job.

RESUME HERE: read actual RUN106 receipt and graph; if accepted authenticate
ThetaCallerRun105.olean, then compile this module with cached original
LongForms and check nine THETA107_CHECKED markers, 18 exact original/new
root types, standard axioms and strict constructor-inclusive graph.
If RUN106 failed, repair first actual compiler diagnostic before using
this dependent module. Retain enough_forms and Data.filling paths and
report surviving old freeness paths. HANDOFF kernel/integration/audit.
RH remains OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

private def theta107SameType (a b : Lean.ConstantInfo) :
    Lean.Elab.Command.CommandElabM Unit := do
  unless a.levelParams == b.levelParams do
    Lean.throwError "THETA107 universe mismatch"
  let same ← Lean.Elab.Command.liftTermElabM do
    Lean.Meta.isDefEq a.type b.type
  unless same do
    Lean.throwError "THETA107 supplier type mismatch"

private def theta107Audit (old fresh : Lean.Name) :
    Lean.Elab.Command.CommandElabM Unit := do
  theta107SameType (← Lean.getConstInfo old) (← Lean.getConstInfo fresh)
  let allowed : Array Lean.Name := #[``propext, ``Classical.choice, ``Quot.sound]
  let oa ← Lean.collectAxioms old
  let na ← Lean.collectAxioms fresh
  unless oa.all (fun x => allowed.contains x) &&
      na.all (fun x => allowed.contains x && oa.contains x) do
    Lean.throwError "THETA107 unexpected/new axiom"
  for n in #[old, fresh] do
    let info ← Lean.getConstInfo n
    let some val := info.value? (allowOpaque := true) |
      Lean.throwError "THETA107 missing proof value"
    Lean.logInfo m!"THETA107_TYPE|{n}|{(Lean.toJson (reprStr info.type)).compress}"
    Lean.logInfo m!"THETA107_LEVEL|{n}|{(Lean.toJson (reprStr info.levelParams)).compress}"
    for dep in info.type.getUsedConstants do
      Lean.logInfo m!"THETA107_EDGE|{n}|type|{dep}"
    for dep in val.getUsedConstants do
      Lean.logInfo m!"THETA107_EDGE|{n}|value|{dep}"
    Lean.logInfo m!"THETA107_AXIOMS|{n}|{← Lean.collectAxioms n}"

private def theta107Transport (old fresh : Lean.Name)
    (subs : Array (Lean.Name × Lean.Name)) :
    Lean.Elab.Command.CommandElabM Unit := do
  let .thmInfo info ← Lean.getConstInfo old |
    Lean.throwError "THETA107 original not a theorem"
  let before := info.value.getUsedConstants
  for (a,b) in subs do
    theta107SameType (← Lean.getConstInfo a) (← Lean.getConstInfo b)
    unless before.contains a && !before.contains b do
      Lean.throwError m!"THETA107 expected edge absent or already changed: {old} {a}"
  let proof := info.value.replace fun e =>
    match e with
    | .const n us =>
      match subs.find? (fun pair => pair.1 == n) with
      | some pair => some (.const pair.2 us)
      | none => none
    | _ => none
  Lean.Elab.Command.liftCoreM <| Lean.addDecl (.thmDecl {
    name := fresh
    levelParams := info.levelParams
    type := info.type
    value := proof
  })
  let .thmInfo checked ← Lean.getConstInfo fresh |
    Lean.throwError "THETA107 checked theorem missing"
  unless checked.type == info.type && checked.levelParams == info.levelParams do
    Lean.throwError "THETA107 changed exact caller type"
  let expected := (before.filter (fun n => !subs.any (fun s => s.1 == n))) ++
    subs.map (·.2)
  let after := checked.value.getUsedConstants
  unless expected.all (fun x => after.contains x) &&
      after.all (fun x => expected.contains x) do
    Lean.throwError "THETA107 changed unexpected value edge"
  unless !after.contains old && subs.all (fun s => !after.contains s.1) do
    Lean.throwError "THETA107 old caller or supplier remains"
  theta107Audit old fresh
  Lean.logInfo m!"THETA107_CHECKED|{fresh}"


run_cmd do
  theta107Transport ``Data.IsGoodDatum.gaugeLe_markOperator_pow `Data.IsGoodDatum.gaugeLe_markOperator_pow_run107
    #[(``Data.IsGoodDatum.gaugeLe_chain, `Data.IsGoodDatum.gaugeLe_chain_run105)]

run_cmd do
  theta107Transport ``Data.weylNormSq_Bmu_le `Data.weylNormSq_Bmu_le_run107
    #[(``Data.exists_chain_eq_sum, `Data.exists_chain_eq_sum_run105)]

run_cmd do
  theta107Transport ``Data.IsGoodDatum.gaugeLe_one `Data.IsGoodDatum.gaugeLe_one_run107
    #[(``Data.IsGoodDatum.gaugeLe_chain, `Data.IsGoodDatum.gaugeLe_chain_run105)]

run_cmd do
  theta107Transport ``Data.IsGoodDatum.gaugeLe_Bmu_of_isMarked `Data.IsGoodDatum.gaugeLe_Bmu_of_isMarked_run107
    #[(``Data.IsGoodDatum.gaugeLe_markOperator_pow, `Data.IsGoodDatum.gaugeLe_markOperator_pow_run107)]

run_cmd do
  theta107Transport ``Data.IsGoodDatum.gaugeLe_collisionSum `Data.IsGoodDatum.gaugeLe_collisionSum_run107
    #[(``Data.IsGoodDatum.gaugeLe_markOperator_pow, `Data.IsGoodDatum.gaugeLe_markOperator_pow_run107)]

run_cmd do
  theta107Transport ``Data.IsGoodDatum.gaugeLe_pow_jetCeil_smul `Data.IsGoodDatum.gaugeLe_pow_jetCeil_smul_run107
    #[(``Data.IsGoodDatum.gaugeLe_collisionSum, `Data.IsGoodDatum.gaugeLe_collisionSum_run107)]

run_cmd do
  theta107Transport ``Data.exists_indexDvd_Bmu_divisible `Data.exists_indexDvd_Bmu_divisible_run107
    #[(``Data.IsGoodDatum.gaugeLe_Bmu_of_isMarked, `Data.IsGoodDatum.gaugeLe_Bmu_of_isMarked_run107), (``Data.IsGoodDatum.gaugeLe_pow_jetCeil_smul, `Data.IsGoodDatum.gaugeLe_pow_jetCeil_smul_run107), (``Data.IsGoodDatum.gaugeLe_collisionSum, `Data.IsGoodDatum.gaugeLe_collisionSum_run107), (``Data.IsGoodDatum.gaugeLe_one, `Data.IsGoodDatum.gaugeLe_one_run107)]

run_cmd do
  theta107Transport ``Data.short_forms `Data.short_forms_run107
    #[(``Data.span_short_ramifiedColumns, `Data.span_short_ramifiedColumns_run105), (``Data.weylNormSq_Bmu_le, `Data.weylNormSq_Bmu_le_run107), (``Data.exists_indexDvd_Bmu_divisible, `Data.exists_indexDvd_Bmu_divisible_run107)]

run_cmd do
  theta107Transport ``Data.exists_family_covolumeSq_le `Data.exists_family_covolumeSq_le_run107
    #[(``Data.short_forms, `Data.short_forms_run107)]

#print axioms Data.IsGoodDatum.gaugeLe_markOperator_pow
#print axioms Data.IsGoodDatum.gaugeLe_markOperator_pow_run107
#print axioms Data.weylNormSq_Bmu_le
#print axioms Data.weylNormSq_Bmu_le_run107
#print axioms Data.IsGoodDatum.gaugeLe_one
#print axioms Data.IsGoodDatum.gaugeLe_one_run107
#print axioms Data.IsGoodDatum.gaugeLe_Bmu_of_isMarked
#print axioms Data.IsGoodDatum.gaugeLe_Bmu_of_isMarked_run107
#print axioms Data.IsGoodDatum.gaugeLe_collisionSum
#print axioms Data.IsGoodDatum.gaugeLe_collisionSum_run107
#print axioms Data.IsGoodDatum.gaugeLe_pow_jetCeil_smul
#print axioms Data.IsGoodDatum.gaugeLe_pow_jetCeil_smul_run107
#print axioms Data.exists_indexDvd_Bmu_divisible
#print axioms Data.exists_indexDvd_Bmu_divisible_run107
#print axioms Data.short_forms
#print axioms Data.short_forms_run107
#print axioms Data.exists_family_covolumeSq_le
#print axioms Data.exists_family_covolumeSq_le_run107
