import Run106RestrictedEnergyTransport
import New.Filling.FillingAdmissible
import Lean

/-!
# RUN107 acceleration — stage the actual Data energy/reserve callers with the restricted moment
28 November 2026. SOURCE-MATCHED / PREPARED, not compiled.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read SWARM/HANDOFF/EXPANSION, AGENTS and latest peer results:
f61768e6 weighted prefix energy, fe487fe3 import-closure repair,
3bc8bbf3 positive pair escape, 8a592949 C1/C2 joint replay.
No duplicate of their arithmetic/graph jobs.

Actual unresolved caller after RUN106: Data.run101_global_energy still
calls the original generic root, so the selected-record/reserve and
all-class alternatives cannot consume the restricted B3/B2 supplier.
This stage reuses the EXACT two Data theorem statements and bodies
from RUN101 blob 3bc2201f61d439c4f7d54a8bb9d0ae6dbaf3ccb6, changing only the single generic
supplier identifier in the first proof. The reserve proof is byte
identical. RUN106 blob 2b8e8cf014b429c27dac4c122dc9f75e78e446c3 supplies the replacement.

Import isolation: original New.Filling.FillingTheorem (blob
801448ae9b895babd0d69dc4f7967d86eb006e76) explicitly imports Moments,
UnfoldingStages and RowDimension. None of its three own declarations
(Data.poincare, ramifiedColumns_fill_rows, finrank_rows_ne_zero) occurs
in these two Data bodies. Instead use New.Filling.FillingAdmissible
(blob b52e37db6879e90b3592d2bc5d2a78140c79c86d), which supplies the
actual D.filling.IsAdmissible instance. Its DegreeBounds import
(ce002c043a5f5e1d8f5902fe47eebd7ae03c87ba) imports BesselGeneric
(a7c7ef1df4208394af100088f6e142c6acbceac8), defining D.filling_fits.
BesselGeneric -> FillingData (0ef8b0dfe13173b16bd0a8820a4924f10124e278)
-> ColumnCoords (2339f07f71c60a73695e1d7dac257d04c5109a85)
-> PoincareSeries (737911da73203b5704ef225eec5ffe7c26cfc899)
provides petersson_poincare. FillingAdmissible itself uses
reduceFamily_liftResidue. Space.inner_formRep is in Petersson
(3eb01e1ec46df79fcb55d6d7d95944ea44078ec9). The exact visibility of all
instances and names is still a native elaboration question; the direct
import reduction is NOT a claim of transitive module exclusion.

Before (source graph):
  Data.run101_energy_with_reserve -> Data.run101_global_energy
    -> Fits.run101_global_energy_of_realization -> native moment.
After (candidate):
  same Data statements -> same realization/normalizer and reserve
    -> Fits.run106_global_energy_of_realization_restricted_b2
    -> restricted moment/fused B2, pending graph replay.
Both paths retain the SAME D, positivity of the Petersson scale,
the full realization and all scale guards; no new mathematical premise.
In particular the exact reserve inequality is unchanged:
  E <= (1+9/b^4)M <= (1+2(eta-a0))M.
No independent B3 arithmetic estimate established here. The weighted
prefix alternative of positivity RUN107 remains conditional and
is not imported or assumed.

Actual connector source tests: five unique extraction/replacement
anchors in RUN101, 10 damaged-source controls rejected, unique
RUN106 target found, single-token substitution reversible byte for
byte. No native lean/lake present in local shell. Direct endpoint
RUN109 status and both expected receipts returned 404. Workflow
46163213500 is completed failure, but actual job list identifies
rh-compact-a2-direct-cut-20261128, NOT the RUN109 endpoint. Do not
misattribute that failure or infer a result from it. No native
rh_scan/prune/reduce/auto/frontier, kernel, axiom, graph or runtime
acceptance this turn. Preserve original and reduced graphs and A/B/C
obligations. No URT advantage asserted.

RESUME HERE: after the existing shared authenticated RUN105/RUN106
stages pass, compile this file AS Run101NativeEnergy in a SEPARATE
workspace (do not import the unsplit original, which has identical
declaration names). This lets RUN102/103/104 consume the restricted
supplier without renaming their callers. Verify the two Data roots,
same statements against the archived original in separate environments,
their constructor-inclusive supplier masks, no upstream Main/RH/star
root, and standard axioms. If the narrow import is missing a required
instance, inspect that diagnostic and add only its owning module; if
the restricted proof fails, revert the single identifier and import
Run105MomentOnly instead. No duplicate cold build or protected edits.
HANDOFF integration / Landau / kernel / audit. RH reconstruction OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

open Module Classical Complex EuclideanSpace Finset Fint Fintype InnerProductSpace Matrix
  MeasureTheory IntegralPlace Real Matrix.Module

open Filling Module Submodule

lemma Data.run101_global_energy {P} (D : Data P) :
    ∑ s : D.filling.GRes, energy (D.filling.amplitudeSum .univ)
      ({s} : Set D.filling.GRes) ≤
        (1 + 9 / D.filling.b ^ 4) * D.filling.mainEnergy := by
  exact Fits.run106_global_energy_of_realization_restricted_b2
    (ρ := .comp (D.principalRep _) (.mk' _ (by tauto)))
    (fun _ _ _ ↦ Space.inner_formRep ..)
    (fun _ ↦ (D.filling_fits.petersson_poincare · · (@reduceFamily_liftResidue ..)))
    (measureReal_pos_of_isLevel (K := D.chosenLevel))

lemma Data.run101_energy_with_reserve {P} (D : Data P) :
    ∑ s : D.filling.GRes, energy (D.filling.amplitudeSum .univ)
      ({s} : Set D.filling.GRes) ≤
        (1 + 2 * ((4 * (D.b * D.x ^ 200))⁻¹ -
          (5 * (D.b ^ 4)⁻¹ + D.f * (D.N - 1 : ℝ)⁻¹))) *
            D.filling.mainEnergy := by
  have := D.hasLogLower_of_le (le_sub_iff_add_le.2 D.le_of_hasLogBound :
    D.b ^ 9 ≤ D.N - 1)
  have hsmall : 5 * (D.b ^ 4)⁻¹ + D.f * (D.N - 1 : ℝ)⁻¹ ≤
      (4 * (D.b * D.x ^ 200))⁻¹ / 2 := D.le_of_hasLogBound
  have hN : (1 : ℝ) ≤ D.N := D.le_of_hasLogBound
  have ha : 0 ≤ D.f * (D.N - 1 : ℝ)⁻¹ :=
    mul_nonneg (by positivity) (inv_nonneg.mpr (sub_nonneg.mpr hN))
  have hb : 0 ≤ (D.b ^ 4 : ℝ)⁻¹ := by positivity
  have hfactor : 9 * (D.b ^ 4)⁻¹ ≤
      2 * ((4 * (D.b * D.x ^ 200))⁻¹ -
        (5 * (D.b ^ 4)⁻¹ + D.f * (D.N - 1 : ℝ)⁻¹)) := by
    linarith only [hsmall, ha, hb]
  have hmain : 0 ≤ D.filling.mainEnergy := by
    unfold mainEnergy
    exact div_nonneg (sq_nonneg _) (mul_nonneg D.filling.besselDegree_pos.le (mass_pos ..).le)
  refine D.run101_global_energy.trans ?_
  apply mul_le_mul_of_nonneg_right _ hmain
  rw [filling.eq_1 D, div_eq_mul_inv]
  linarith only [hfactor]

#print axioms Data.run101_global_energy
#print axioms Data.run101_energy_with_reserve

open Lean in
run_cmd do
  for (root, req) in #[
    (``Data.run101_global_energy,
      #[``Filling.Fits.run106_global_energy_of_realization_restricted_b2,
        ``Data.filling_fits, ``Filling.Fits.petersson_poincare,
        ``Space.inner_formRep]),
    (``Data.run101_energy_with_reserve, #[``Data.run101_global_energy])] do
    let i ← getConstInfo root
    let some v := i.value? (allowOpaque := true) | throwError "RUN107 missing proof {root}"
    let deps := v.getUsedConstants
    unless req.all (fun n => deps.contains n) do
      throwError "RUN107 missing actual supplier {root}"
    for bad in [`Filling.Fits.run101_global_energy_of_realization,
        `Filling.Fits.exists_translate_finrank_comap_le,
        `Data.ramifiedColumns_fill_rows, `Data.finrank_rows_ne_zero,
        `Data.finrank_rows_le_mass, `star_inequality, `New.grh,
        `riemannHypothesis] do
      if deps.contains bad || i.type.getUsedConstants.contains bad then
        throwError "RUN107 forbidden direct dependency {root}: {bad}"
    unless (← collectAxioms root).all (fun n =>
        #[``propext, ``Classical.choice, ``Quot.sound].contains n) do
      throwError "RUN107 unexpected axiom {root}"
  logInfo "RUN107_RESTRICTED_DATA_ENERGY_GUARDS_OK"
