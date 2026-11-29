import ThetaSpreadRun115
import Run122B4Enough
import Lean

/-!
Theta RUN120 — 29 November 2026. ACCEPTED five-root spread/positivity;
PREPARED joint theta mass and peer B3/B4 caller, not yet compiled.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission c894234c, spine 7cf93397, ledger ff05be6e and five URT
checkpoints 99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c read.
Baseline run 46167991747 actual completed success.

Actual RUN119 native receipt run 46216219432, status blob 6539efe2,
wall 581.5s, exit 0; inner 4299e27bc50946f72449dbdfa4ba492410d975f5, kernel/graph/prune true,
terminal_audit/full_RH_replay false. Spread compiler log d97faa6a:
THETA115_SPREAD_GUARDS_OK, five standard axiom reports, no sorryAx.
Union 1a4ab9ff85918bdf4be758df3867b67e356e5404: 194438 nodes, 7623475 edges, zero missing.
Five counts independently reconciled from seven mask buckets:
194394, 144918, 194419, 194397, 194422. Old spread vs new wrapper: 194381 shared,
13 removed, 38 added (net +25). Positivity:
194381 shared, 16 removed, 41 added.
Conditional spread 144918 nodes; wrapper 194419, original 194394.
The conditional premise is not free: rank equality restores old trace.
Old classAut theorem and classAut_eq_bot both mask 31; old rank
equality and trace mask 29. No global mathematics deleted.
Native scan/prune log 12c070fe: all five roots NO_BINDER_REDUCTION,
bounded scans only; union separate complete check. Original graph kept.

Dynamic choice after acceptance: plain enough_forms replay would
duplicate positivity peer RUN122 and ignore its accepted B3 supplier.
Instead substitute that peer's checked Fits theorem in our already
checked CONDITIONAL spread (same hMass on SAME D), then propagate
through our mass wrapper and positivity into peer's enough_forms.
Peer RUN125 status 2c313fcd and guard log ebf906f6 read, accepted
B4 star; peer RUN126 A2/B4/relative C and Landau RUN118 raw fused
join prepared separately; do not duplicate these or cold build.
Trace-rank bypass remains peer-owned and is still required to obtain
the large potential conditional graph savings. New join is proof-only
transport, not an independent proof of trace or packing.
Exact sources theta 0f14c349335f1747515655e2272d62f20d51a44c, peer B4 f405ecd223c68f680e681875490f37a58c1ad299,
transport helper adapted from 33d5275cdf302b991f81df751e6b3df68448356e.
Eight unique source anchors and sixteen missing/duplicated controls
executed in connector JS; mask arithmetic checked against each root.
No new native Lean or rh_auto run in this session. No general O(N)
proof discovery claim. All previous receipts and source pins retained.

RESUME HERE: compile this exact module as ThetaRun120JoinedEnough in
a shared authenticated cache containing BOTH ThetaSpreadRun115 and
Run122B4Enough (if incompatible objects, recompile only pinned
replacement sources); check four exact proof-body transports below
and standard axioms, export old/new enough and spread/positivity
membership, then use the joined enough and positivity as inputs to
the peer RUN126 actual terminal. Do not separately replay old mass
graph or the accepted B4 star. HANDOFF integration/positivity/Landau.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
private def theta120Transport (old fresh : Name) (pairs : Array (Name × Name)) :
    Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old | throwError "THETA120 expected theorem {old}"
  let before := orig.value.getUsedConstants
  for (a,b) in pairs do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    unless same && ai.levelParams == bi.levelParams &&
        before.contains a && !before.contains b &&
        !orig.type.getUsedConstants.contains a do
      throwError "THETA120 expected exact proof-only edge {old} {a}"
  let revised := orig.value.replace fun e =>
    match e with
    | .const n us =>
      match pairs.find? (fun p => p.1 == n) with
      | some p => some (.const p.2 us)
      | none => none
    | _ => none
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
  let .thmInfo checked ← getConstInfo fresh | throwError "THETA120 missing checked theorem"
  let expected := before.map fun n =>
    match pairs.find? (fun p => p.1 == n) with
    | some p => p.2
    | none => n
  let got := checked.value.getUsedConstants
  unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
      expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) &&
      pairs.all (fun p => !got.contains p.1 && got.contains p.2) do
    throwError "THETA120 unexpected dependency or statement delta {fresh}"
  let oa ← collectAxioms old
  let na ← collectAxioms fresh
  unless na.all (fun n => oa.contains n &&
      #[``propext,``Classical.choice,``Quot.sound].contains n) do
    throwError "THETA120 unexpected axiom {fresh}"
  logInfo m!"THETA120_EDGE|{fresh}"


open Lean in
run_cmd do
  theta120Transport ``Data.ramifiedColumns_fill_rows_of_mass_run115
    `Data.theta120_conditional_spread
    #[(``Filling.Fits.exists_translate_finrank_comap_le,
        ``Filling.Fits.exists_translate_finrank_comap_le_run110)]
  theta120Transport ``Data.ramifiedColumns_fill_rows_run115
    `Data.theta120_spread
    #[(``Data.ramifiedColumns_fill_rows_of_mass_run115,
        `Data.theta120_conditional_spread)]
  theta120Transport ``Data.finrank_rows_ne_zero_run115
    `Data.theta120_row_positive
    #[(``Data.ramifiedColumns_fill_rows_run115, `Data.theta120_spread)]
  theta120Transport ``Data.enough_forms_run122 `Data.theta120_enough_forms
    #[(``Data.ramifiedColumns_fill_rows_run122, `Data.theta120_spread),
      (``Data.finrank_rows_ne_zero_run122, `Data.theta120_row_positive)]
  let .thmInfo info ← getConstInfo `Data.theta120_spread |
    throwError "THETA120 missing spread"
  unless info.value.getUsedConstants.contains ``Data.theta_mass_native_bridge_run113 do
    throwError "THETA120 lost accepted mass bridge"
  logInfo "THETA120_JOINED_ENOUGH_GUARDS_OK"

#print axioms Data.theta120_conditional_spread
#print axioms Data.theta120_spread
#print axioms Data.theta120_row_positive
#print axioms Data.theta120_enough_forms
