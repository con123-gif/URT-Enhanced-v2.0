import New.Columns.ChainValuation
import ThetaLeafRun92
import Lean

/-!
RUN105 — direct rank-premise erasure at the four A/B freeness consumers.
28 November 2026. PREPARED / SOURCE-MATCHED; not native replay.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Read current mission/spine/ledger 3adc76221a978016e3505cdf3e36ad688354d7d7 /
1c4608f2190154fd4bc4b38fc77db10ec5e60e64 / 579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, EXPANSION and latest peer results read.
Accepted leaf receipt 492e6c7c2590f849ba59eae6f11517b646d72f44 re-read:
native_verified=true, graph_audited=true, prune_executed=true,
caller_replacements_checked=false, full_RH_replay=false.
RUN103 workflow 46137707614 completed/cancelled, both run103.json and
status.json absent (404). No new compiler diagnostic; do not report
caller acceptance or launch another cold rebuild. RUN93 timeout retained.

RUN102/RUN103 use the original-statement adapter at all four direct
leaf applications. That adapter is checked, but the elaborated caller
still supplies the rank proof, so syntactic transitive dependencies
from those arguments can persist even when the proof is unused.
Apply RUN104's direct C argument deletion to A/B as well:
old(P,D,n,inst,K,hK,hn,g) -> new(P,D,n,inst,K,hK,g).
The result is identical at the application, including when the final
g is not yet applied. Keep the original caller theorem statements,
and the entire GL order bound on hn at card_classAut_dvd_chosenGroupOrder.
The other three dropped argument proofs are specifically:
  columnLevel: by grind [card_X]
  finrank_ker: by grind [card_X, n]
  exists_chain: by grind [card_X, D.n_mono h.le]
No claim that these facts disappear in other parts of the same proof.
The three remaining downstream transports use the same original types.
This candidate does not need the RUN104 LongForms import or the failed
RUN93 short-only proof. It is an alternative to RUN102 (not an extra
prerequisite), with fresh run105 names. The strengthened freeness
supplier is kernel-verified, not these callers.

Source preflight performed against 3 exact blobs:
ChosenPlaceLevels d6b4c62956e3ca1259fd69dd8c882a6fe021e7c3,
ColumnDefs 104b875374798b99448625fe6ce062ea6bfbfe65,
ChainValuation 19e853dfa8c645bfcdf3b3e21183f9b432620ef7.
4 unique reversible source substitutions, 12/12 absent/duplicated/
already-replaced controls rejected, separate GL order supplier retained.
The audit and same-type transport body are reused from RUN102 blob
c25427b67f11a43fcb427294ea3911f6310a4ac6 with renamed markers.
Character-boxes RUN101 join (f5f18867d3a2625ac09f8710d26a86fe19939055)
already handles RUN104 on the normalized C path, so do not duplicate it.
Local lean/lake absent, git DNS failure; no new native scan/prune/reduce/
auto/frontier, axiom report or recursive graph executed. Preserve all
prior old/new graph data and pending obligations.

RESUME HERE: using RUN103 authenticated cache/leaf intake, stage THIS
file as ThetaCallerRun105 instead of ThetaCallerRun102; update the
runner's exact hash, root-roster parser (theta105Cut or theta105Transport),
marker guards and watched strengthened leaf (ThetaRun82.chosenLevel_free,
not the adapter). Require seven markers, exact original types, standard
axioms, 14-root strict constructor-inclusive graph and bounded native
scan/prune. Record old-leaf/adapter/strengthened-leaf masks and compare
removed direct names with transitive reachability; retain all surviving
rank premises. No A2, B4, C or RH closure. HANDOFF kernel/integration/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

private def theta105SameType (a b : Lean.ConstantInfo) :
    Lean.Elab.Command.CommandElabM Unit := do
  unless a.levelParams == b.levelParams do
    Lean.throwError "THETA105 universe mismatch"
  let same ← Lean.Elab.Command.liftTermElabM do
    Lean.Meta.isDefEq a.type b.type
  unless same do
    Lean.throwError "THETA105 supplier type mismatch"

private def theta105Audit (old fresh : Lean.Name) :
    Lean.Elab.Command.CommandElabM Unit := do
  theta105SameType (← Lean.getConstInfo old) (← Lean.getConstInfo fresh)
  let allowed : Array Lean.Name := #[``propext, ``Classical.choice, ``Quot.sound]
  let oa ← Lean.collectAxioms old
  let na ← Lean.collectAxioms fresh
  unless oa.all (fun x => allowed.contains x) &&
      na.all (fun x => allowed.contains x && oa.contains x) do
    Lean.throwError "THETA105 unexpected/new axiom"
  for n in #[old, fresh] do
    let info ← Lean.getConstInfo n
    let some val := info.value? (allowOpaque := true) |
      Lean.throwError "THETA105 missing proof value"
    Lean.logInfo m!"THETA105_TYPE|{n}|{(Lean.toJson (reprStr info.type)).compress}"
    Lean.logInfo m!"THETA105_LEVEL|{n}|{(Lean.toJson (reprStr info.levelParams)).compress}"
    for dep in info.type.getUsedConstants do
      Lean.logInfo m!"THETA105_EDGE|{n}|type|{dep}"
    for dep in val.getUsedConstants do
      Lean.logInfo m!"THETA105_EDGE|{n}|value|{dep}"
    Lean.logInfo m!"THETA105_AXIOMS|{n}|{← Lean.collectAxioms n}"

private def theta105Transport (old fresh : Lean.Name)
    (subs : Array (Lean.Name × Lean.Name)) :
    Lean.Elab.Command.CommandElabM Unit := do
  let .thmInfo info ← Lean.getConstInfo old |
    Lean.throwError "THETA105 original not a theorem"
  let before := info.value.getUsedConstants
  for (a,b) in subs do
    theta105SameType (← Lean.getConstInfo a) (← Lean.getConstInfo b)
    unless before.contains a && !before.contains b do
      Lean.throwError m!"THETA105 expected edge absent or already changed: {old} {a}"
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
    Lean.throwError "THETA105 checked theorem missing"
  unless checked.type == info.type && checked.levelParams == info.levelParams do
    Lean.throwError "THETA105 changed exact caller type"
  let expected := (before.filter (fun n => !subs.any (fun s => s.1 == n))) ++
    subs.map (·.2)
  let after := checked.value.getUsedConstants
  unless expected.all (fun x => after.contains x) &&
      after.all (fun x => expected.contains x) do
    Lean.throwError "THETA105 changed unexpected value edge"
  unless !after.contains old && subs.all (fun s => !after.contains s.1) do
    Lean.throwError "THETA105 old caller or supplier remains"
  theta105Audit old fresh
  Lean.logInfo m!"THETA105_CHECKED|{fresh}"

private def theta105Cut (caller fresh : Lean.Name)
    (subs : Array (Lean.Name × Lean.Name)) : Lean.Elab.Command.CommandElabM Unit := do
  let old := ``Data.classAut_eq_bot_of_le_chosenLevel
  let new := ``ThetaRun82.chosenLevel_free
  let .thmInfo orig ← Lean.getConstInfo caller |
    Lean.throwError "THETA105 expected theorem"
  let before := orig.value.getUsedConstants
  let ty := orig.type.getUsedConstants
  unless before.contains old && !before.contains new && !ty.contains old do
    Lean.throwError "THETA105 expected direct proof-only leaf"
  for (a,b) in subs do
    theta105SameType (← Lean.getConstInfo a) (← Lean.getConstInfo b)
    unless before.contains a && !before.contains b && !ty.contains a do
      Lean.throwError "THETA105 invalid additional supplier"
  let revised := orig.value.replace fun e =>
    match e.getAppFn with
    | .const n us =>
      if n == old && e.getAppArgs.size >= 7 then
        let args := e.getAppArgs
        some (Lean.mkAppN (.const new us) (args.extract 0 6 ++ args.extract 7 args.size))
      else
        match e with
        | .const k vs =>
          match subs.find? (fun p => p.1 == k) with
          | some p => some (.const p.2 vs)
          | none => none
        | _ => none
    | _ => none
  let after := revised.getUsedConstants
  unless !after.contains old && after.contains new &&
      !after.contains ``ThetaRun82.chosenLevel_free_original &&
      !after.contains caller &&
      subs.all (fun p => !after.contains p.1 && after.contains p.2) &&
      after.all (fun n => n == new || before.contains n || subs.any (fun p => p.2 == n)) do
    Lean.throwError "THETA105 partial application, stale edge or unexpected dependency"
  -- The cardinality constraint remains in the finite GL order calculation.
  if caller == ``Data.card_classAut_dvd_chosenGroupOrder then
    unless before.contains ``Data.card_GL_dvd_chosenGroupOrder &&
        after.contains ``Data.card_GL_dvd_chosenGroupOrder do
      Lean.throwError "THETA105 lost actual GL cardinality supplier"
  Lean.Elab.Command.liftCoreM <| Lean.addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
  theta105Audit caller fresh
  for dep in before do
    unless after.contains dep do
      Lean.logInfo m!"THETA105_REMOVED_DIRECT|{caller}|{dep}"
  Lean.logInfo m!"THETA105_CHECKED|{fresh}"

run_cmd do
  let old := ``Data.classAut_eq_bot_of_le_chosenLevel
  let new := ``ThetaRun82.chosenLevel_free
  let oi ← Lean.getConstInfo old
  let ni ← Lean.getConstInfo new
  unless oi.levelParams == ni.levelParams && oi.levelParams.isEmpty do
    Lean.throwError "THETA105 unexpected leaf universes"
  let telescopeOK ← Lean.Elab.Command.liftTermElabM do
    Lean.Meta.forallTelescope oi.type fun xs result => do
      if xs.size != 8 then return false
      let args := xs.extract 0 6 ++ xs.extract 7 8
      let actual ← Lean.Meta.inferType (Lean.mkAppN (.const new []) args)
      Lean.Meta.isDefEq result actual
  unless telescopeOK do Lean.throwError "THETA105 leaf telescope mismatch"
  theta105Audit old ``ThetaRun82.chosenLevel_free_original
  Lean.logInfo "THETA105_LEAF_CHECKED"

run_cmd do
  theta105Cut ``Data.card_classAut_dvd_chosenGroupOrder `Data.card_classAut_dvd_chosenGroupOrder_run105 #[]
  theta105Cut ``Data.classAut_columnLevel_eq_bot `Data.classAut_columnLevel_eq_bot_run105 #[]
  theta105Cut ``Data.finrank_ker_one_sub_centralGen_le `Data.finrank_ker_one_sub_centralGen_le_run105
    #[(``Data.classAut_columnLevel_eq_bot, `Data.classAut_columnLevel_eq_bot_run105)]
  theta105Cut ``Data.exists_chain_eq_sum `Data.exists_chain_eq_sum_run105 #[]
  theta105Transport ``Data.ramifyingOp_finrank_comap_and_short `Data.ramifyingOp_finrank_comap_and_short_run105
    #[(``Data.finrank_ker_one_sub_centralGen_le, `Data.finrank_ker_one_sub_centralGen_le_run105)]
  theta105Transport ``Data.span_short_ramifiedColumns `Data.span_short_ramifiedColumns_run105
    #[(``Data.ramifyingOp_finrank_comap_and_short, `Data.ramifyingOp_finrank_comap_and_short_run105),
      (``Data.classAut_columnLevel_eq_bot, `Data.classAut_columnLevel_eq_bot_run105)]
  theta105Transport ``Data.IsGoodDatum.gaugeLe_chain `Data.IsGoodDatum.gaugeLe_chain_run105
    #[(``Data.exists_chain_eq_sum, `Data.exists_chain_eq_sum_run105)]

#print axioms Data.classAut_eq_bot_of_le_chosenLevel
#print axioms ThetaRun82.chosenLevel_free_original
#print axioms Data.card_classAut_dvd_chosenGroupOrder
#print axioms Data.card_classAut_dvd_chosenGroupOrder_run105
#print axioms Data.classAut_columnLevel_eq_bot
#print axioms Data.classAut_columnLevel_eq_bot_run105
#print axioms Data.finrank_ker_one_sub_centralGen_le
#print axioms Data.finrank_ker_one_sub_centralGen_le_run105
#print axioms Data.exists_chain_eq_sum
#print axioms Data.exists_chain_eq_sum_run105
#print axioms Data.ramifyingOp_finrank_comap_and_short
#print axioms Data.ramifyingOp_finrank_comap_and_short_run105
#print axioms Data.span_short_ramifiedColumns
#print axioms Data.span_short_ramifiedColumns_run105
#print axioms Data.IsGoodDatum.gaugeLe_chain
#print axioms Data.IsGoodDatum.gaugeLe_chain_run105
