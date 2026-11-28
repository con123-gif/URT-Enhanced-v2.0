import New.Filling.FiniteSystem
import Lean

/-!
# Integration — actual B3 product and finite-system bottom factor interfaces
28 November 2026. SOURCE-MATCHED conditional derivation; native Lean PREPARED,
NOT replayed. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Read current ONE_EQUATION_MISSION, LIVE_PROOF_SPINE, LIVE_OBLIGATIONS,
SWARM_PROTOCOL, AGENTS, HANDOFF_QUEUE; latest peer results 0476c663,
b9c36e09, b2b16cd4. Prior integration 6cb0935a gives exact Haar ratio
and weighted prefix identity. RUN102 positivity already supplies the
weighted global caller: do not rederive it.

Exact source: New/Filling/FixedLines.lean blob
a9305a4f1db1dc1cc9861ce3abe53a8a6331fdc9, lines 86–143;
New/Filling/FiniteSystem.lean blob 1c169e04852f767f1d1a0140448d902c16dd04e7,
lines 235–293. Both bodies below are actual source transports, not mock
SieveSystem predicates.

For fixed global T and the original local partition, write A_i=F0(Z_i),
B_i=M(K_i), D_i=F0(K_i), E_i=M(Z_i). The local hypothesis is
  A_i B_i C_i <= D_i E_i.
The SAME subgroup must have the original reduction containment and this
budget. The global H Z identity in FixedLines gives, for common Haar
factor t, the inequality after multiplying the local bounds:
  F0(Q Z) M(K) (prod C_i) <= F0(K) M(Q Z).
Both sides have the identical nonnegative factor |t.toReal|^2 t^2.
This is exact algebra before any estimate. No local shell bound is
invoked in the new global theorem body. The local supplier is quantified
over compatible local systems, not an assumption of one particular
choice; a narrower existential-choice version remains a possible
further weakening. No claim of equivalence to the prior average guard.

For a fixed global Z with that cross-multiplied inequality and a finite
positive real factor c, the native FiniteSystem bottom step uses only
that inequality to replace the original b^(6k j) by c. All other
SieveSystem fields, frequency estimate, integral convergence, phase,
top normalization and group mass hypotheses are unchanged. The bottom
is (1+b^-6)/c. Reduction containment is separate from this helper,
and the original-statement bridge retains it on the SAME Z.

To apply to the previous average, for each direction choose a strictly
positive upper bound r_i >= R_i and use C_i=ofReal(1/r_i); complement
C_none=1. Then c=prod_i(1/r_i), so the new bottom is
(1+b^-6) prod r_i. A zero local ratio requires a positive majorant
and possibly a limit argument, NOT division by zero. The native
arithmetic proof of the averaged local budgets remains open; neither
existence of an arbitrary subgroup nor positivity gives this bound.
The product factors must use the actual common local data and cofinal
cutoffs. No ratio of separately averaged numerator/denominator.
The old uniform shell supplier is used ONLY in the original-statement
bridge for the bottom theorem (and may remain elsewhere transitively).
The global candidate retains the local-budget supplier, so no global
shell deletion or RH closure is claimed.

Actual checks executed via connector source generation: 17 exact
unique/reversible source-anchor, bridge-header and stale-name checks.
No native Lean/lake in local PATH. Existing registered convex job
status.json and outputs/convex_receipt.json both returned 404 this run;
no verdict and no duplicate job. No new rh_scan/prune/reduce/auto/frontier
execution, dependency graph or axiom receipt. The run_cmd checks below
are PREPARED and require actual kernel execution. Preserve original
source graphs and all peer receipts; B3/B4/C and arithmetic budgets open.

RESUME HERE: in the retained authenticated compact workspace compile
this module against existing FiniteSystem.olean, run the original-
statement/axiom checks, then export original/replacement constructor-
inclusive graphs and test whether the normalized bottom and local
product helpers avoid the old sharp supplier transitively. Use the
existing shared replay queue, not a duplicate cold build. HANDOFF:
integration / positivity / Landau / audit. RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Pi Subgroup Classical ENNReal Finset Fintype Matrix MeasureTheory IntegralPlace

namespace Filling
variable {E 𝔰} [Field E] [CMType E] {S : Filling E 𝔰} [S.IsAdmissible] {T T₀ :
  Finset (FinPlace E)} [fT : T.StarStable] [P : IntegralPlace (LocProd T)] {F} [h :
  S.IsFillingLevel T F] (Sg : Finset (S.chosenPlaces 0))

lemma IsFillingLevel.exists_intermediateGroup_lines_of_local_factors [WeilData E]
    d [hT : Fact (↑S.gIdele⁻¹ ∈ integralOff T)]
    (C : Option Sg → ℝ≥0∞)
    (hlocal : ∀ {T₁ : Finset (FinPlace E)} [T₁.StarStable]
      {P₁ : IntegralPlace (LocProd T₁)} {F₁}
      (h₁ : S.IsFillingLevel T₁ F₁) (o : Option Sg),
      (∀ w ∈ o, ∀ j, j ∈ T₁ ↔ j ∈ T ∧ (j = w ∨ star j = w)) →
      ∃ Z : F₁.IntermediateGroup,
        (∀ k, S.reduction k ∈ S.fixingSet Sg d → S.toPlaces T₁ k ∈ Z.1) ∧
        let K := unitaryLevel R 1 _
        F₁.floorZeroForm Z * F₁.groupMeasure K * C o ≤
          F₁.floorZeroForm K * F₁.groupMeasure Z) :
  ∃ Z : F.IntermediateGroup,
  (∀ k, S.reduction k ∈ S.fixingSet Sg d → S.toPlaces T k ∈ Z.1) ∧ let K := unitaryLevel R 1 _
  F.floorZeroForm Z * F.groupMeasure K * (∏ i, C i) ≤
    F.floorZeroForm K * F.groupMeasure Z := by
  choose f hf using show ∀ w, ∃ o, ∀ s : Sg, o = some s ↔ w = s.1.1 ∨ star w = s by
    simp [Option.exists]; grind [star_notMem_chosenPlaces]
  let T' i := {w ∈ T | f w = i}; have _ i : (T' i).StarStable :=
    ⟨by simp +contextual [T', fT.1, hf, or_comm, @Option.ext_iff _ _ i]⟩
  let e i : LocProd T →+* LocProd (T' i) := .pi fun w ↦ evalRingHom _ (⟨w, by grind⟩ : T)
  have A {p : T → Prop} : (∀ w, p w) ↔ ∀ i (w : T' i), p ⟨w, by grind⟩ := by aesop
  choose P' F' h' using (S.exists_isFillingLevel <| T' ·)
  choose Z b c using fun i ↦ hlocal (h' i) i (by aesop)
  let φ := MonoidHom.pi fun i ↦ U.map (e i) (by tauto) (S.map_splitGram_latMiddle _)
  have ψ x : S.charOnPlaces T x = ∏ i, S.charOnPlaces _ (e i x) := by
    with_unfolding_all refine
      (congrArg S.selfDualChar ?_).trans (map_sum S.selfDualChar.toAddMonoidHom ..)
    ext1 w; erw [map_sum (evalAt w)]; show dite .. = ∑ i, dite ..; split <;> simp [T', e, *]
  have su : (⇑φ).Surjective := fun y ↦ by
    let M := of fun a b (w : T) ↦ (y (f w)).1.1 a b ⟨w, by simp [T']⟩
    have k i : M.map (e i) = (y i).1.1 := by ext a b ⟨w, k⟩; cases (mem_filter.1 k).2; rfl
    refine ⟨U.of IsHermUnit.isUnit M (funext₃ fun a b ↦ A.2 fun i w ↦ ?_), by ext : 3; apply k⟩
    simpa [← k, ← S.map_splitGram_latMiddle (e i),
      ← map_conjTranspose_mul_mul (e i) (by tauto)] using! congr($((y i).2) a b w)
  have em := (continuous_pi (f := φ) fun i ↦ by
    simpa [φ] using! U.continuous_map (continuous_precomp' _)).measurableEmbedding
    fun x y k ↦ by ext : 3; exact funext (A.2 fun i w ↦ congr(($k i).1.1 _ _ w))
  let Q Z := (Subgroup.pi .univ Z).comap φ
  have K u : unitaryLevel R u _ = Q fun i ↦ unitaryLevel R (u.map (e i)) _ := by
    ext; simp [Q, unitaryLevel, Subgroup.mem_pi, mem_intGL, IsIntMatrix, mem_O_locProd, ↓A,
      Units.smul_def, forall_and, ite_apply, -coe_units_inv, -Sum.forall, ↓@forall_comm (Option _)]
    rfl
  have B x : x ∈ besselU ↔ ∀ i, φ x i ∈ besselU := by simp [mem_besselU, φ, U.map,
          funext_iff, ↓A, e, ite_apply, @forall_comm (Option _), -Sum.forall]
  have w a x : phase a x = ∏ i, phase (a.map (e i)) (φ x i) := by
    by_contra! n; obtain ⟨u, hu, k⟩ := (n.ne_or_ne 0).elim exists_besselU_of_phase_ne_zero
      fun k ↦ by simpa [*, Q, Subgroup.mem_pi, forall_and, ↓skolem, su.exists] using!
      (exists_besselU_of_phase_ne_zero <| prod_ne_zero_iff.1 k · (by simp))
    simp [phase_eq hu k, h.psi_eq, (h' _).psi_eq, ψ, simpleRootSum, φ,
      U.map, -Units.val_inv_eq_inv_val, ↓fun i ↦
      phase_eq (y := φ x i) ((B u).1 hu i) (by simpa using! (K _).le k i ⟨⟩)] at n
  have _ i := (h' i).isHaarMeasure_groupMeasure.sigmaFinite
  obtain ⟨t, ht⟩ := exists_eq_smul_haar (.pi (F' · |>.groupMeasure)) ⟨su.forall.2 fun g ↦
    ((em.2.measurePreserving
    F.groupMeasure).of_semiconj (measurePreserving_mul_right _ g) (map_mul _ · g) (by fun_prop)).2⟩
  have H Z : F.floorZeroForm (Q Z) = ‖t.toReal‖ₑ ^ 2 * t * ∏ i, (F' i).floorZeroForm (Z i) ∧
      F.groupMeasure (Q Z) = t * ∏ i, (F' i).groupMeasure (Z i) := by
    simp [Q, ← em.map_apply, ht, coe_pi, Level.floorZeroForm, enorm, -prod_option]
    rw [← lintegral_pi_prod _ (by fun_prop), mul_assoc, ← smul_eq_mul t, ← lintegral_smul_measure,
      ← ht, em.lintegral_map, ← lintegral_const_mul' _ _ (by simp)]
    norm_cast
    simp_rw [prod_pow, ← mul_pow, ← nnnorm_prod, ← nnnorm_smul, ← integral_fintype_prod_eq_prod,
      ← integral_smul_measure, ← Measure.restrict_pi_pi, ← Measure.restrict_smul, ← ht]
    simp [em.setIntegral_map, w, g_eq]; rfl
  use ⟨Q (Z ·), ?_⟩ <;> simp only [K, map_one, H, mul_mul_mul_comm _ _ t, ← prod_mul_distrib]
  use fun k j i _ ↦ b i k j, by grw [← prod_le_prod' fun i _ ↦ c i]; simp [mul_assoc]
  constructor <;> intro _ k i <;> cases (Z i).2 <;> simp only [Level.congGroup, g_eq] at * <;> tauto

end Filling

open Complex ENNReal Filter Finset Matrix MeasureTheory NNReal OpenAddSubgroup IntegralPlace
  Topology IsStdLevel ComplexOrder Level

lemma Filling.IsFillingLevel.sieveSystem_of_bottom_factor {E 𝔰} [Field E] [CMType E] [WeilData E] {S :
  Filling E 𝔰} [S.IsAdmissible] {T : Finset _} [T.StarStable] {P : IntegralPlace (LocProd T)} {F}
  (hF : S.IsFillingLevel T F) [Fact (↑S.gIdele⁻¹ ∈ integralOff T)]
  (Z : F.IntermediateGroup) (c : ℝ) (hc : 0 < c)
  (hk : let K := unitaryLevel R 1 _
    F.floorZeroForm Z * F.groupMeasure K * ENNReal.ofReal c ≤
      F.floorZeroForm K * F.groupMeasure Z) :
  ∀ L : OpenAddSubgroup (LocProd T),
  IsCompact L.carrier → SieveSystem unitOrOne (ratToPlaces T S.g⁻¹ * ·⁻¹.1) 𝔰.ϱ (fun j p q ↦ (if j ≤
  𝔰.ϱ then F.floorForm j p q Z.besselVector 1 else F.topKernel L Z p q / volume.real L.carrier) /
  Z.massRatio.toReal) (S.charOnPlaces T) ((1 + S.b⁻¹ ^ 6) / c) (finHeadWeight
  (𝔰.n ^ 6)) (S.frequencyGain T) := by
  obtain ⟨n, _, _, Γ, C⟩ := S.pow_chain, S.k_le_f, S.one_le_b, hF.gauge, isCut_besselVector Z
  have N {x : ℂ} {D} d h : ‖x / Z.massRatio.toReal‖ ≤ _ :=
    (toReal_mono d (@ENNReal.div_le_of_le_mul' ‖x‖ₑ Z.massRatio D h)).trans' (by simp)
  have Er {j p q ξ ω} hj (k : IsUnit ξ) H : ‖F.floorForm j p q _ ω / _‖ ≤ S.frequencyGain T ξ * _ :=
    .trans' (by
    simp (disch := positivity) [-Nat.cast_mul, md_g, frequencyGain, finHeadWeight, -map_prod]
    gcongr _ * ?_ * _
    grw [g_le_b_pow, (by linarith [S.thousand_le_b] : 2 ≤ S.b), pow_add _ 6 3, mul_assoc, pow_mul',
      ← pow_mul, ← pow_mul, ← pow_succ']
    gcongr; grw [Shape.n, ← S.ϱ_le]; omega) (N (by simp [denomIndex_ne_zero, mul_eq_top,
    div_eq_top]) (IsStdLevel.enorm_floorForm_le (ξ := k.unit) Z _ hj (by omega) n.1 H))
  refine hF.psi_eq ▸ fun L hl ↦ ⟨by simp, fun j p q ξ a ↦ ?_, by
    simp [div_eq_inv_mul, ← mul_assoc]
    exact fun a t e ↦ .smul (α := ℂ) ⟨.ext (by simp [topKernel, ← integral_conj, e]),
      fun x ↦ by simpa [x.sum_fintype, mul_right_comm] using!
      (lintegral_energy_le_topKernel Z _ L.2 (Matrix.posSemidef_vecMulVec_star_self
      x) e).1⟩ (by positivity), by simpa [div_div] using! (continuous_topKernel ..).div_const _,
    fun p q ↦ (N ofReal_ne_top ?_).trans_eq (toReal_ofReal (by positivity)), fun j p q a ↦
    (ite_eq_left a ▸ Er a · (.inr ⟨j, rfl, rfl, hF.g_eq ▸ (mul_sub ..).symm⟩))⟩
  split_ifs with b <;> [simp_rw [div_eq_inv_mul] at *; simp_rw [← mul_div_assoc, integral_div]]
  exact (Γ.integral_floorForm_succ C ⟨j, b⟩ _ ξ (hF.lintegral_formMajorant_ne_top Z 0 a
    (by omega))).rec fun i s ↦ s.symm ▸ ⟨i, (by simp [·, Pi.one_def]), (Er a · (.inl rfl))⟩
  -- the top floor is the integral of the top kernel, up to the mean of ψ over L
  obtain ⟨rfl, ⟨i, e⟩, o⟩ := a.eq_of_not_lt' b, hF.1.floorForm_top_eq_integral Z p q ξ,
    L.2.measurableSet
  have ⟨I, s⟩ := integral_skew_product (volume.map_sub_left_eq_self <|
    (S.latMiddle _).frameGram ·⁻¹.1 𝔰.top 𝔰.top) (i.mul_prod (((by fun_prop : ContinuousOn
    (P.ψ <| -ξ * ·) L).integrableOn_compact hl).integrable_indicator o)) (by fun_prop [frameGram])
  refine (fun k ↦ ⟨((I.congr k).div_const _).div_const _, .symm ⟨fun u ↦ ?_, ?_⟩⟩)
    (P.ae_isUnit.mono fun | _, ⟨t, rfl⟩ => ?_)
  any_goals simp_rw [← integral_congr_ae k, s, integral_const_mul, integral_mul_const, ← e]
  grw [div_right_comm, mul_div_right_comm, norm_div, norm_mul, norm_integral_le_integral_norm,
    Er a u (by left; rfl)]
  iterate 2 simp +contextual [norm_indicator_eq_indicator_norm, o, Pi.one_def, finHeadWeight,
    Measure.real, toReal_eq_zero_iff, hl.measure_ne_top, L.2.measure_ne_zero _ ⟨0, L.zero_mem⟩]
  erw [topKernel, ← integral_indicator (o.preimage (by fun_prop [frameGram]))]
  simp [← integral_const_mul, Set.indicator, mul_sub, mul_right_comm _ _ (P.ψ _),
    ← P.ψ.map_add_eq_mul, correlation, Level.headDensity, prod_range, ne_of_lt]
  grw [ite_eq_left zero_le, ofReal_div_of_pos hc, IntermediateGroup.massRatio,
    ← ENNReal.mul_div_mul_comm, ENNReal.le_div_iff_mul_le (by simp; left; bound),
    ← ENNReal.mul_le_mul_iff_left (P.unitaryLevel_open_compact.1.measure_ne_zero _ ?_)
    (hF.groupMeasure_ne_top le_rfl), ← mul_assoc, Level.enorm_floorForm_le, Level.headDensity,
    prod_range_zero, one_mul, lintegral_mul_const_le, (?_ : lintegral .. ≤ F.floorZeroForm
    Z), mul_right_comm, ← hk.ge, floorZeroForm_le_main_term ⟨_,
    P.unitaryLevel_le_unitaryLevel_one, le_rfl⟩ 0 (by omega), sdiff_le, SemilocalField.volume_O,
    ← hF.box_eq.2.1, add_le_add_left hF.groupMeasure_boxSet_le, ← pow_six_le]
  any_goals simp [ENNReal.ofReal_add, pow_succ, add_assoc, ← mul_add, inv_two_add_inv_two, -inv_pow,
    mul_eq_top]
  ring; rfl
  simp [Level.floorZeroForm, enorm_integral_phase_eq_upperPairing, formModulus, descConv.eq_1,
    weylRatio, ← formIntegrandOne_eq Γ C, formIntegrandOne, ← sq, mul_pow]

lemma Filling.IsFillingLevel.exists_finite_sieveSystem_factor_bridge {E 𝔰} [Field E] [CMType E] [WeilData E] {S :
  Filling E 𝔰} [S.IsAdmissible] {T : Finset _} [T.StarStable] {P : IntegralPlace (LocProd T)} {F}
  (hF : S.IsFillingLevel T F) Sg d [Fact (↑S.gIdele⁻¹ ∈ integralOff T)] : ∃ Z, (∀
  k, S.reduction k ∈ S.fixingSet Sg d → S.toPlaces T k ∈ Z.1) ∧ ∀ L : OpenAddSubgroup (LocProd T),
  IsCompact L.carrier → SieveSystem unitOrOne (ratToPlaces T S.g⁻¹ * ·⁻¹.1) 𝔰.ϱ (fun j p q ↦ (if j ≤
  𝔰.ϱ then F.floorForm j p q Z.besselVector 1 else F.topKernel L Z p q / volume.real L.carrier) /
  Z.massRatio.toReal) (S.charOnPlaces T) ((1 + S.b⁻¹ ^ 6) / (S.b ^ (6 * 𝔰.k)) ^ #Sg) (finHeadWeight
  (𝔰.n ^ 6)) (S.frequencyGain T) := by
  obtain ⟨Z, hm, hk⟩ := hF.exists_intermediateGroup_lines Sg d
  have hb : 0 < S.b := by linarith [S.thousand_le_b]
  refine ⟨Z, hm, hF.sieveSystem_of_bottom_factor Z
    ((S.b ^ (6 * 𝔰.k)) ^ #Sg) (pow_pos (pow_pos hb _) _) ?_⟩
  simpa only [ENNReal.ofReal_pow (pow_nonneg hb.le (6 * 𝔰.k))] using hk

open Lean in
run_cmd do
  let roots := #[``Filling.IsFillingLevel.exists_intermediateGroup_lines_of_local_factors,
    ``Filling.IsFillingLevel.sieveSystem_of_bottom_factor,
    ``Filling.IsFillingLevel.exists_finite_sieveSystem_factor_bridge]
  let orig ← getConstInfo ``Filling.IsFillingLevel.exists_finite_sieveSystem
  let replacement ← getConstInfo roots[2]!
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq orig.type replacement.type
  unless same && orig.levelParams == replacement.levelParams do
    throwError "B3_FACTOR changed original full finite-system statement"
  for n in roots do
    let axs ← collectAxioms n
    unless axs.all (fun x => #[``propext, ``Classical.choice, ``Quot.sound].contains x) do
      throwError "B3_FACTOR unexpected axiom {n}"
  for n in roots.toList.take 2 do
    let .thmInfo i ← getConstInfo n | throwError "missing factor theorem"
    for old in #[``Filling.IsFillingLevel.exists_intermediateGroup_one_prime,
      ``Filling.IsFillingLevel.exists_intermediateGroup_lines,
      ``Filling.IsFillingLevel.exists_finite_sieveSystem] do
      if i.value.getUsedConstants.contains old then
        throwError "B3_FACTOR stale direct supplier {old} in {n}"
  logInfo "B3_FACTOR_DIRECT_CHECK_OK"

#print axioms Filling.IsFillingLevel.exists_intermediateGroup_lines_of_local_factors
#print axioms Filling.IsFillingLevel.sieveSystem_of_bottom_factor
#print axioms Filling.IsFillingLevel.exists_finite_sieveSystem_factor_bridge
