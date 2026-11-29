import Run122B4Enough
import RHRun102System
import active_b2_fused
import Lean

/-!
RUN118 Landau — 29 November 2026. PREPARED joint restricted B3/raw B3/B2/B4
proof-only transport; NOT compiled. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission c894234c49cf82dac100631755fe71fc01127a7b, live spine
7cf933971cff3eb7d48a6923e7741ccce16db415, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e; five URT checkpoints,
AGENTS, SWARM, HANDOFF and expansion inspected. Prior RUN117 retained.
Peer commits 8dfd9239 (accepted B4 star and pending A2/relative-C join),
a45975de (finite mean diagnostics), 9f3ff0eb (rank column) distinct.
Baseline actual terminal audit d37774def985d483a16867f2a034044b61da829c:
207825 nodes, 8747620 edges, zero missing and three standard axioms.

Dynamic path: RUN117 finite-height-only obstruction remains; do not
restate prime coefficient criteria. RUN105 six-caller restricted join is
prepared but not replayed. New peer RUN121 raw-to-Fits and RUN123 B4
acceptance reduce the cost of proceeding through that actual factored
raw route. Rather than duplicate original monolithic fixing proof or
rebuild the B4 star, merge the SAME raw cut link-energy, restricted sieve
and fused energy conversion, including both complement and trace paths.
After raw+conversion join, propagate the changes into positivity and
Fits, then both spread-dependent row positivity and enough_forms.
The peer RUN126 A2/B4/relative star remains separate; this module
supplies an exact alternative at its two B4 inputs. No new choice of
D, masks, Haar, local weights, side, positive type, or row family.
Original numeric budgets and all statement binders stay unchanged.
No new arithmetic bound. This is a candidate proof transport, not
a global dependency deletion or proof of the underlying packing.

Accepted inputs (actual receipts):
B3 46170603848 status 519fe87c2336508380d1e4ffd56729c2b669a855,
outputs/multiplace/run103_multiplace_receipt.json: compile 0, 14.65s,
graph 0, 76.08s, six roots, 120317 nodes, 3994306 edges, missing 0,
16 guards; RHRun102System object 5c606796e067c8484c2bc7fa138cf790146108ba0376d6018c60eddd457dcdb6.
Artifact 15275367223 ZIP SHA256 3ea47575473f6cc404009f3e73a3ae152aab964ae4aa941654532b1c8f7e030b.
B2 fusion receipt source 46f4fe6655495d3d6a49ff2199f827fef30e7020;
accepted graph artifact 15215757161 ZIP SHA256
8350144373cce974cdc389f18c257fa800c00ff65a5517c00d477b9bca6669fc.
B4 star run 46213521256 artifact 15290743598 ZIP SHA256
be3d08877d728b514ac5f528ca4c30449c5c4546667b6f3dabf769e38632c565.
Artifact metadata fetched, not downloaded in this run. Distinct build
object hashes must not be equated. Use one authenticated compatible
environment; if object import fails, rebuild just the exact replacement
from source in shared cache. Do not launch another cold source build.
Exact source blobs: {"raw":"4521409ef311110e88a12c7b879601cb7e0254fb","moment":"ec2cb964ede0d5eeae41a077dc6dbfface9c0444","b4":"f405ecd223c68f680e681875490f37a58c1ad299","b2":"46f4fe6655495d3d6a49ff2199f827fef30e7020","b3":"6f0486deeb74109c944648e4d9d68ffe73dc48f2","helper":"8f9ecdbaf93b5806528f4825535a19aea085ee01"}.

Actual connector JS checks: 14 source anchor presence tests,
14 mutated anchor controls, two target names, topological fresh
reference checks; 14 omitted-substitution controls expose the
old target in the EXPLICIT proposed source subgraph. The three required
leaves (fused, restricted, direct chart) reachable from proposed enough
root in that small model. This is not a Lean proof-value or constructor
closure audit. The helper below is reused from RUN105 with identifier
and marker changes. Native type/universe, exact direct value delta,
retained edges and standard axiom checks are mandatory. No local Lean,
rh_prune/scan/reduce/auto/frontier execution or O(N) discovery claim.

RESUME HERE: stage this one module as Run118Joined in the existing
shared B4 workspace with authenticated RHRun102System and active_b2_fused
imports. Require ten RUN118_JOIN markers and twenty original/new axiom
reports; export paired twenty-root constructor-inclusive graph, checking
the three new leaves, original mass and row premises, and all indirect
old paths, especially real Bessel/old sieve and old energy. Only then
give new enough and row positivity to the existing RUN126 combined
terminal (do not replace peer's A2 or C). No global retirement before
terminal audit. HANDOFF integration/positivity/audit. Human RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true
open Lean

private def run118Join (old fresh : Name) (pairs : Array (Name × Name))
    (retained : Array Name) : Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old | throwError "RUN118 expected theorem"
  let before := orig.value.getUsedConstants
  let typeEdges := orig.type.getUsedConstants
  for (a,b) in pairs do
    let ai ← getConstInfo a
    let bi ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
    unless ai.levelParams == bi.levelParams && same do
      throwError "RUN118 supplier type/universe mismatch: {a} -> {b}"
    unless before.contains a && !before.contains b && !typeEdges.contains a do
      throwError "RUN118 missing distinct proof-only edge: {old} -> {a}"
  unless retained.all (fun n => before.contains n) do
    throwError "RUN118 missing retained direct supplier: {old}"
  let target (n : Name) : Name :=
    match pairs.find? (fun p => p.1 == n) with
    | some p => p.2
    | none => n
  let value := orig.value.replace fun e =>
    match e with
    | .const n us =>
      if target n == n then none else some (.const (target n) us)
    | _ => none
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams, type := orig.type, value := value })
  let .thmInfo checked ← getConstInfo fresh | throwError "RUN118 missing theorem"
  unless checked.type == orig.type && checked.levelParams == orig.levelParams do
    throwError "RUN118 changed statement"
  let expected := before.map target
  let actual := checked.value.getUsedConstants
  unless expected.all (fun n => actual.contains n) && actual.all (fun n => expected.contains n) do
    throwError "RUN118 direct graph delta mismatch"
  unless !actual.contains old && retained.all (fun n => actual.contains n) &&
      pairs.all (fun p => !actual.contains p.1 && actual.contains p.2) do
    throwError "RUN118 stale or missing supplier"
  let axs ← collectAxioms fresh
  unless axs.all (fun n => #[``propext, ``Classical.choice, ``Quot.sound].contains n) do
    throwError "RUN118 nonstandard axiom"
  logInfo m!"RUN118_JOIN|{fresh}"


run_cmd do
  run118Join ``Filling.raw_linkEnergy_fixingSet_run110 `Filling.raw_linkEnergy_fixingSet_run118joined
    #[( ``Filling.IsFillingLevel.exists_finite_sieveSystem, ``Filling.IsFillingLevel.exists_finite_sieveSystem_restricted_depth)] #[]
  run118Join ``Filling.energy_fixingSet_le_run110 `Filling.energy_fixingSet_le_run118joined
    #[( ``Filling.raw_linkEnergy_fixingSet_run110, ``Filling.raw_linkEnergy_fixingSet_run118joined),
      ( ``Filling.energy_le_of_linkEnergy_le, ``Filling.b2_fused_energy_le_of_linkEnergy_le)] #[]
  run118Join ``Filling.energy_compl_besselS_le `Filling.energy_compl_besselS_le_run118joined
    #[( ``Filling.energy_le_of_linkEnergy_le, ``Filling.b2_fused_energy_le_of_linkEnergy_le)] #[]
  run118Join ``Filling.sum_norm_amplitudeSum_le `Filling.sum_norm_amplitudeSum_le_run118joined
    #[( ``Filling.energy_compl_besselS_le, ``Filling.energy_compl_besselS_le_run118joined)] #[]
  run118Join ``Filling.re_trace_besselS_le `Filling.re_trace_besselS_le_run118joined
    #[( ``IntegralPlace.IsStdLevel.floorZeroForm_le_main_term, ``IntegralPlace.IsStdLevel.floorZeroForm_le_main_term_via_directChart)] #[]
  run118Join ``Filling.sum_le_of_positive_type_run110 `Filling.sum_le_of_positive_type_run118joined
    #[( ``Filling.energy_fixingSet_le_run110, ``Filling.energy_fixingSet_le_run118joined)] #[]
  run118Join ``Filling.Fits.exists_translate_finrank_comap_le_run110 `Filling.Fits.exists_translate_finrank_comap_le_run118joined
    #[( ``Filling.sum_le_of_positive_type_run110, ``Filling.sum_le_of_positive_type_run118joined),
      ( ``Filling.sum_norm_amplitudeSum_le, ``Filling.sum_norm_amplitudeSum_le_run118joined),
      ( ``Filling.re_trace_besselS_le, ``Filling.re_trace_besselS_le_run118joined)] #[]
  run118Join ``Data.ramifiedColumns_fill_rows_run122 `Data.ramifiedColumns_fill_rows_run118joined
    #[( ``Filling.Fits.exists_translate_finrank_comap_le_run110, ``Filling.Fits.exists_translate_finrank_comap_le_run118joined)] #[]
  run118Join ``Data.finrank_rows_ne_zero_run122 `Data.finrank_rows_ne_zero_run118joined
    #[( ``Data.ramifiedColumns_fill_rows_run122, ``Data.ramifiedColumns_fill_rows_run118joined)] #[]
  run118Join ``Data.enough_forms_run122 `Data.enough_forms_run118joined
    #[( ``Data.ramifiedColumns_fill_rows_run122, ``Data.ramifiedColumns_fill_rows_run118joined),
      ( ``Data.finrank_rows_ne_zero_run122, ``Data.finrank_rows_ne_zero_run118joined)] #[]

#print axioms Filling.raw_linkEnergy_fixingSet_run110
#print axioms Filling.raw_linkEnergy_fixingSet_run118joined
#print axioms Filling.energy_fixingSet_le_run110
#print axioms Filling.energy_fixingSet_le_run118joined
#print axioms Filling.energy_compl_besselS_le
#print axioms Filling.energy_compl_besselS_le_run118joined
#print axioms Filling.sum_norm_amplitudeSum_le
#print axioms Filling.sum_norm_amplitudeSum_le_run118joined
#print axioms Filling.re_trace_besselS_le
#print axioms Filling.re_trace_besselS_le_run118joined
#print axioms Filling.sum_le_of_positive_type_run110
#print axioms Filling.sum_le_of_positive_type_run118joined
#print axioms Filling.Fits.exists_translate_finrank_comap_le_run110
#print axioms Filling.Fits.exists_translate_finrank_comap_le_run118joined
#print axioms Data.ramifiedColumns_fill_rows_run122
#print axioms Data.ramifiedColumns_fill_rows_run118joined
#print axioms Data.finrank_rows_ne_zero_run122
#print axioms Data.finrank_rows_ne_zero_run118joined
#print axioms Data.enough_forms_run122
#print axioms Data.enough_forms_run118joined
