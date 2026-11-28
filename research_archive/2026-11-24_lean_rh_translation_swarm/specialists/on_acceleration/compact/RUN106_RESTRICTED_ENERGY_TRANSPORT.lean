import Run105MomentOnly
import RHRun105RestrictedJoin
import Lean

/-!
# RUN106 — actual energy-only caller of the restricted B3/B2 moment
28 November 2026. SOURCE-MATCHED / PREPARED, no new native execution.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, EXPANSION and latest peer summaries.
RUN105 acceleration commit e9a1a9579e2b0f42a1dc02fec91be788d33a09c2
(correct full SHA, previous notification had an extra-character transcription).

Actual consumer: Filling.Fits.run101_global_energy_of_realization,
RUN105 blob 8727493c805136a2f5fc6ddc567de5519148c02d, uses native
Filling.sum_le_of_positive_type with A=empty and the exact singleton
sum identity. Landau RUN105 (9c6085d8; source blob
8f9ecdbaf93b5806528f4825535a19aea085ee01) provides an exact-type
replacement sum_le_of_positive_type_restricted_b2, via its restricted
depth fixing-set energy and accepted fused B2 energy. Landau's transport
targets Fits (rank/spread), not this energy-only root. This certificate
joins the alternative suppliers at the existing energy-only consumer,
rather than writing a new analytic endpoint. No new mathematical
premise or change to normalization, scale, admissible S, representation,
positive c, singleton sums, or conclusion is allowed.

Exact statement retained: sum_s energy_s <= (1+9/b^4) mainEnergy.
The old proof's Gram identity and arbitrary-subset equality remain
untouched. Math RUN105 ff6986ed reports a native generic singleton
finite-sum certificate (source blob e04b9e4ced5ef9aeaee9592a7d695b31ee269eff,
reported exit 0; not independently replayed in this session).
Native compact Moments ec2cb964ede0d5eeae41a077dc6dbfface9c0444
lines 226–249 and 301–339 independently read. The exact proof-value
transport below uses no duplicate elaboration of the dyad proof.

Actual connector JS source checks: 7 exact unique anchors and 14
missing/duplicated-anchor negative controls rejected. These are
source checks only. Native engine unavailable (lean/lake absent
locally). RUN109 endpoint status and two receipt paths returned 404,
no verdict inferred. Actual RUN94 terminal receipt re-read, blob
b58fac802d12d1f3313fe5dc65ab06520577b841, graph_checked=true,
arithmetic_premise_proved=false, original_definition_native_bridge_checked=false,
full_RH_replay=false. No native rh_scan/prune/reduce/auto/frontier
executed here, no new axiom or graph acceptance. No duplicate cold
build or protected workflow changes.

Explicit local source graph before:
  energy-only root -> sum_le_of_positive_type -> energy_fixingSet_le
  energy-only root -> inner_dyadSum, run101_energy_singleton_sum.
After candidate:
  energy-only replacement -> sum_le_of_positive_type_restricted_b2
    -> energy_fixingSet_le_restricted_b2
    -> b2_fused_energy_le_of_linkEnergy_le,
       exists_finite_sieveSystem_restricted_depth.
  energy-only replacement -> same inner_dyadSum, same singleton sum.
This is a direct caller delta, not an elaborated transitive graph.
All original A/B/C suppliers, graphs and axioms preserved. The
restricted-depth supplier is still pending native replay. No assertion
of global deletion, primitive proof completion or time savings.

RESUME HERE: after accepting both existing Run105MomentOnly and
RHRun105RestrictedJoin in the SAME authenticated compact cache,
compile this one-root transport as Run106RestrictedEnergyTransport,
then compare its original/new constructor-inclusive dependency masks
(including retained Gram/singleton suppliers and restricted fixing-set
energy). Require exact statement, standard axioms and no Main/RH/star
root. Backtrack to the original RUN105 energy root if transport fails.
No separate cold build. HANDOFF Landau / integration / kernel / audit.
RH reconstruction OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

open Lean

run_cmd do
  let old := ``Filling.Fits.run101_global_energy_of_realization
  let fresh := `Filling.Fits.run106_global_energy_of_realization_restricted_b2
  let a := ``Filling.sum_le_of_positive_type
  let b := ``Filling.sum_le_of_positive_type_restricted_b2
  let .thmInfo orig ← getConstInfo old | throwError "RUN106 missing original theorem"
  let ai ← getConstInfo a
  let bi ← getConstInfo b
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
  unless ai.levelParams == bi.levelParams && same do
    throwError "RUN106 replacement supplier type/universe mismatch"
  let before := orig.value.getUsedConstants
  let typeEdges := orig.type.getUsedConstants
  unless before.contains a && !before.contains b && !typeEdges.contains a do
    throwError "RUN106 expected distinct proof-only edge"
  let retained := #[``inner_dyadSum, ``Filling.run101_energy_singleton_sum]
  unless retained.all (fun n => before.contains n) do
    throwError "RUN106 missing original Gram/singleton supplier"
  let value := orig.value.replace fun e =>
    match e with
    | .const n us => if n == a then some (.const b us) else none
    | _ => none
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams, type := orig.type, value := value })
  let .thmInfo checked ← getConstInfo fresh | throwError "RUN106 missing new theorem"
  unless checked.type == orig.type && checked.levelParams == orig.levelParams do
    throwError "RUN106 changed statement"
  let expected := before.map (fun n => if n == a then b else n)
  let actual := checked.value.getUsedConstants
  unless expected.all (fun n => actual.contains n) &&
      actual.all (fun n => expected.contains n) do
    throwError "RUN106 unexpected direct graph delta"
  unless !actual.contains a && !actual.contains old && actual.contains b &&
      retained.all (fun n => actual.contains n) do
    throwError "RUN106 stale or missing supplier"
  for bad in #[`Filling.Fits.exists_translate_finrank_comap_le,
      `Filling.Fits.exists_translate_finrank_comap_le_restricted_b2,
      `Data.ramifiedColumns_fill_rows, `star_inequality,
      `New.grh, `riemannHypothesis] do
    if actual.contains bad || typeEdges.contains bad then
      throwError "RUN106 forbidden direct dependency: {bad}"
  for root in #[old, fresh] do
    unless (← collectAxioms root).all (fun n =>
        #[``propext, ``Classical.choice, ``Quot.sound].contains n) do
      throwError "RUN106 unexpected axiom {root}"
  logInfo "RUN106_RESTRICTED_ENERGY_TRANSPORT_GUARDS_OK"

#print axioms Filling.Fits.run101_global_energy_of_realization
#print axioms Filling.Fits.run106_global_energy_of_realization_restricted_b2
