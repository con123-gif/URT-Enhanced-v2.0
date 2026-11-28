import Run100SelectedEnergy
import Run101NativeEnergy
import Run94StarGrid
import Lean

/-!
# RUN102 acceleration — remove separate count escape from the native-energy fallback
28 November 2026. SOURCE-MATCHED / PREPARED; NOT compiled.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Current mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read SWARM/HANDOFF/EXPANSION/AGENTS and latest peer math 0476c663
(fixed-class failure mass), editor b2b16cd4 (normalized signed C),
character boxes 7887fae5 (row/fit join), Landau d323a4d3 (restricted
multi-place energy supplier). Do not duplicate those constructions.

Actual distinction: the selected-count route in RUN100 was designed
for estimates that hold on a possibly sparse set of auxiliary primes.
RUN101 proposes an energy supplier on EVERY admissible D, with no
additional scale or auxiliary-prime restriction. Thus, conditional
on accepting RUN99/100/101, separate count escape is unnecessary for
THIS fallback. The verified RUN94 all-class endpoint (not the
unreplayed RUN96 guarded variant) already supplies the admissible
data and polar adjustment for each P, and passes from the whole
principal class to the line. It is enough to use its exact ClassStarGrid.

Mathematics:
  (forall D, energy(D) <= [1+2(eta(D)-a0(D))] mainEnergy(D))
      -> (forall D, mR(D) <= logB(D)^2 budget(D))
      -> ClassStarGrid -> RiemannZetaZerosOnLine.
The first arrow is RUN100.star_of_energy; the second is pointwise
weakening to the quartic grid; the third is the accepted RUN94
conditional endpoint. RUN101.energy_with_reserve supplies the left
premise using existing native B3, not a new independent B3 proof.
No extra uniform threshold in P or epsilon. The SAME adjusted
record is used. Neither a positive-density theorem for a budget-good
subset nor a new count estimate is needed on this all-data branch.
The sparse branch (including math 0476c663) still needs its count
escape/bad-mass gap if one seeks to avoid the full native estimates.
Do not conflate these branches or claim that the sparse estimate
has been proved. This is a concrete caller connection to the
stronger actual native-energy supplier, not a new prime theorem.

Exact source blobs authenticated/read:
RUN100 50a2507ead3f59943fbc7a3656609ea74f833448,
RUN101 3bc2201f61d439c4f7d54a8bb9d0ae6dbaf3ccb6,
RUN99 a88a3ac6c0bbcee65a5691ed64231fce161c4c37,
RUN94 bb5b6bb13884b9d161481e38da357d5fee9a10c8,
native ShortAndEnough b99eea0689be372d84362c58272b705e104b6a3a,
RUN90 adapter ab798deac49f97177fdcf38a9f35f00252b3cedc.
Ten unique interface anchors checked. Extracted both renamed
definition bodies, reversed ONLY the two renamings, normalized
whitespace, and compared to native originals: 2/2 matched. Native
Main blob 198ed5bf26aa294898931e0649bc2b88f1389f65 read only.

Actual accepted receipt retrieved independently:
CI 46102281476, cathedral-research-state
compute/rh-compact-prime-star-grid-20261128/outputs/run95_star_grid_receipt.json,
blob b58fac802d12d1f3313fe5dc65ab06520577b841: RUN94 compile exit 0,
four native roots, all standard axioms, graph exit 0, 124661 union
nodes, 4046494 edges, zero missing, 15 guards. Receipt explicitly
arithmetic_premise_proved=false, original_definition_native_bridge_checked=false,
full_RH_replay=false. The new rfl bridge below still requires replay.
CI 46137707614 job query returned no jobs, not evidence of success.
Local lean/lake unavailable. No new native rh_scan/prune/reduce/auto/
frontier execution, kernel test, axiom or graph PASS claimed.
No Main import or invocation of the claimed RH theorem. Keep all
original/reduced graphs and unresolved A/B/C primitive obligations.
No duplicate cold build; coordinate with existing replay queue.

RESUME HERE: compile this single module as Run102NativeEnergyClassGrid
after accepted RUN99/100/101 prerequisite receipts, reusing the accepted
Run94StarGrid endpoint source/objects (reauthenticate if not retained).
First failing prerequisite diagnostic takes priority over this junction.
Require both exact interface bridges, all five root axioms/direct guards
and shared constructor-inclusive graph for the previous selected-count
root, accepted RUN94 root, and this candidate root. Check no path to
upstream Main.star_inequality, star_inequality, New.grh or riemannHypothesis,
and no residual CountEscape assumption at the new root; distinguish
type/structural/constructor paths from mere direct calls. Ensure the
native moment/realization and all A/C suppliers are still present.
Only then classify the native-proof assembly; independent human
reconstruction, arithmetic primitive replacement, and full audits remain
separate. HANDOFF integration / prime / Landau / kernel / audit. RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

open DirichletCharacter Real Finset Filter Data Parameters ZMod Module Filling

namespace RHAcceleration102

theorem remainder_bridge {P} (D : Data P) :
    D.run90Remainder = D.remainder := rfl

theorem energy_interface {P} (D : Data P) :
    RHAcceleration100.EnergyAt D := by
  simpa only [RHAcceleration100.EnergyAt, RHAcceleration100.excess,
    RHAcceleration99.weakEta, RHAcceleration99.slackScale] using
    D.run101_energy_with_reserve

/-- All-record energy suffices; no selected-count premise. -/
theorem class_grid_of_energy
    (h : ∀ (P : Parameters), P.N₀ = 18480 →
      (P.d : ZMod 18480) = (9239 : ZMod 18480) →
      ∀ D : Data P, RHAcceleration100.EnergyAt D) :
    RHPrimeWindow94.ClassStarGrid := by
  intro P hM hclass
  unfold RHPrimeWindow94.StarGrid
  refine Filter.Eventually.of_forall ?_
  intro x hx D hDx
  rw [remainder_bridge D]
  exact RHAcceleration100.star_of_energy D (h P hM hclass D)

theorem zeta_line_of_energy
    (h : ∀ (P : Parameters), P.N₀ = 18480 →
      (P.d : ZMod 18480) = (9239 : ZMod 18480) →
      ∀ D : Data P, RHAcceleration100.EnergyAt D) :
    RiemannZetaZerosOnLine :=
  RHPrimeWindow94.zeta_line_from_star (class_grid_of_energy h)

/-- Candidate native assembly ONLY. All imported proofs must first pass
kernel and recursive dependency checks. This is not an independent
reconstruction of the retained source arithmetic. -/
theorem zeta_line_native_fallback : RiemannZetaZerosOnLine :=
  zeta_line_of_energy (fun P _ _ D => energy_interface D)

end RHAcceleration102

#print axioms RHAcceleration102.remainder_bridge
#print axioms RHAcceleration102.energy_interface
#print axioms RHAcceleration102.class_grid_of_energy
#print axioms RHAcceleration102.zeta_line_of_energy
#print axioms RHAcceleration102.zeta_line_native_fallback

open Lean in
run_cmd do
  for (root, req) in #[
    (``RHAcceleration102.remainder_bridge, #[]),
    (``RHAcceleration102.energy_interface, #[``Data.run101_energy_with_reserve]),
    (``RHAcceleration102.class_grid_of_energy,
      #[``RHAcceleration100.star_of_energy,``RHAcceleration102.remainder_bridge]),
    (``RHAcceleration102.zeta_line_of_energy,
      #[``RHPrimeWindow94.zeta_line_from_star,``RHAcceleration102.class_grid_of_energy]),
    (``RHAcceleration102.zeta_line_native_fallback,
      #[``RHAcceleration102.zeta_line_of_energy,``RHAcceleration102.energy_interface])] do
    let i ← getConstInfo root
    let some v := i.value? (allowOpaque := true) | throwError "RUN102 missing proof {root}"
    let deps := v.getUsedConstants
    unless req.all (fun n => deps.contains n) do
      throwError "RUN102 missing direct supplier {root}"
    let banned := #[`star_inequality,`New.grh,`riemannHypothesis,
      `RHAcceleration100.SelectedEnergyCount,`RHDepCountEscape82.CountEscape]
    unless banned.all (fun n => !deps.contains n && !i.type.getUsedConstants.contains n) do
      throwError "RUN102 unexpected direct dependency {root}"
    let axs ← collectAxioms root
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN102 unexpected axiom {root}: {axs}"
  logInfo "RUN102_NATIVE_ENERGY_CLASS_GRID_GUARDS_OK"
