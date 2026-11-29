import New.Endgame.LongForms
import Run92Transport
import Lean

/-!
RUN94, 29 November 2026. SOURCE-MATCHED, PREPARED, not native replay.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine 7cf933971cff3eb7d48a6923e7741ccce16db415,
ledger 20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a and five URT checkpoints read.
RUN93 actual run 46219057507; status 6dcc5594ce7624c2dfb3a02d9ed04e71d6c3c860;
receipt 45a86126bda74b213b17d1a95fe249cea0800274; compiler db508a70a5223ce28d82ddc4dd10778cb2bff9fe.
Six complete original statement and direct/axiom guards pass. Two-root union
131803 nodes, 4480137 edges, zero missing; independently reconciled
2/2 membership counts (131753 and 131762) and axiom/structural audits.
41 old-only, 50 new-only, 131712 shared, net +9. All six old caller
names absent from new index closure. Both bounded scans 2000, pending
577, no binder reduction. Fourier, marked type and simultaneous approximation
remain. No global deletion. Original graphs and baseline 46167991747 retained.

Dynamic choice: stop repeating binder prune after actual no-drop.
Propagate the accepted index to the exact A and A/B family junction.
The A2 peer 6b941c4562f5514e78594c4b1f49a0a684c95892 prepared this
route for a different, unverified A2 supplier; use its caller discovery
without duplicating its A2 proof. Do not combine independent q, B, S or
row witnesses. Two exact original source slices, single supplier and
name substitutions, reversible 2/2, eight malformed anchors rejected.
Sources ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a, LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05.
No new hypotheses, no use of Main or claimed RH theorem. No general
O(N) discovery claim. Native type/axiom/direct guards below, paired
graph pending. RESUME HERE: run RUN94_A1_FAMILY_REPLAY.py using shared
authenticated extended workspace; inspect actual compiler receipts then
paired root memberships; only after successful audit propagate family
to common star on the SAME witness. Handoff integration/theta/audit.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 4000000
set_option autoImplicit false
set_option relaxedAutoImplicit false
set_option maxSynthPendingDepth 3
set_option pp.unicode.fun true

section
open Finset Module Parameters Real Stirling Submodule LevelPlaces.LevelForm
variable {P} (D : Data P)

lemma Data.kernelRun94_short_forms : ∃ q > (0 : ℚ), ∃ B, B = (q : ℂ) • D.projectedPoincare ∧ (∃ S ⊆
  D.integralRamified, span ℂ S = ⊤ ∧ ∀ φ ∈ S, ∀ s σ, (D.Θ 1 (B s φ)).normSqAt σ ≤ exp (D.mainHeight
  - D.m * D.remainder + D.logB * D.budget)) ∧ ∀ (t : Finset D.G) n (y : Fin n → _), (∀ i, y i ∈
  Set.image2 (B ·) t D.integralRamified) → D.IndexLe y (#t * finrank ℂ D.Column * D.budget) := by
  -- `q` divides out the gains, less the allowed losses
  obtain ⟨q, q0, e, v⟩ := exists_rat_log_eq_and_padic_norm_eq (D.nonsplitPrimes ∪ {D.N})
    (fun l ↦ ⌊D.allowedLoss l - ite (l ∈ D.nonsplitPrimes)
    (D.gain l) 0⌋) (by grind [N_prime]) (by grind [allowedLoss, Int.floor_zero])
  choose Ψ G S using D.seesaw.choose_spec
  refine ⟨q, q0, _, rfl, ⟨_, fun φ k l _ _ ↦ ⟨φ.1.2, k.1 l⟩, D.span_short_ramifiedColumns,
    fun φ k s σ ↦ (map_smul (D.projectedPoincare s) .. ▸ normSqAt_goodProjTranslate_le
    (S .. ▸ weylNormSq_Bmu_le (B := 2 * log q + D.budget)
    (G 1) (by simpa [two_mul, exp_add, exp_log, q0, sq] using k.2 σ ·) ·)).trans (by
    grw [e, heightPerRow_le, Int.floor_le]
    simp [sub_mul, -mem_filter, -union_singleton]
    grw [sum_allowedLoss_mul_log_le]; ring; simpa using D.le_of_hasLogBound)⟩, fun t n y h ↦
    ⟨fun l ↦ #t * finrank ℂ D.Column * (_ * log l),
    fun U ↦ by grw [← mul_sum, sum_allowedLoss_mul_log_le], fun l _ ι ϑ c ↦
    (kernelRun91_exists_indexDvd_Bmu_divisible (Int.ceil_lt_add_one _)).elim fun n a ↦ a.2.elim fun _ b ↦
    (IndexDvd.sup (N' := (integralForms ι).comap ((D.Θ ϑ).restrictScalars embValRing)) (f :=
    ((q : ℂ) • D.projectedPoincare · |>.restrictScalars embValRing)) (fun s ↦ b.1.comap
    (D.ramifiedColumns.subtype.restrictScalars _) le_rfl fun φ _ h ↦ congr($((D.Θ ϑ).map_smul ..) ∈
    integralForms ι).mpr (goodProjTranslate_mem_integralForms ι (fun g ↦ by
    erw [weylGauge_smul, congr($(S ..).1 g)]
    simpa [v, weylGauge_smul, ← Int.floor_neg] using (b.2 _ _ (G ϑ) c _ h φ.2).2 g) s)) t _ y
    fun k ↦ subset_span (.inl (Set.image2_subset_left (by exact fun _ ↦ (· l)) (h k)))).imp
    fun u ⟨k, h⟩ ↦ ⟨?_, h⟩⟩⟩
  · apply (Valuation.valuationSubring.integers _).le_of_dvd at k
    simp [norm_p_eq_inv, ← NNReal.coe_le_coe] at k
    grw [← k, ← le_log_iff_exp_le] <;> simp [NeZero.pos]
    linarith [mul_le_mul_of_nonneg_right a.1 (mul_nonneg (#t).cast_nonneg (log_natCast_nonneg l))]
end

section
open Finset LinearMap Real Submodule LevelPlaces.LevelForm
variable {P}

lemma Data.kernelRun94_exists_family_covolumeSq_le (D : Data P) : ∃ n, ∃ y : Fin n → _, LinearIndependent ℂ y ∧
    (1 - 4 / D.b ^ 2) * D.rowDim ≤ n ∧
  (∃ δ ≤ 5 * D.rowDim * log (1 + D.b ^ 2) * D.budget, D.IndexLe y δ) ∧ ∀ σ,
  covolumeSq (D.Θ 1 ∘ y) σ ≤ exp (n * (D.mainHeight - D.m * D.remainder + D.logB * D.budget)) := by
  obtain ⟨⟨q, q0, B, hB, ⟨S, hS, sp, size⟩, index⟩, -, -, t, ht, big⟩ :=
    D.kernelRun94_short_forms, D.enough_forms
  -- the family: a basis among the translates
  let Y := Set.image2 (B ·) t S
  obtain ⟨y, hy, -, i⟩ := exists_fun_fin_finrank_span_eq ℂ Y
  rw [(by simp [Y, ← Set.iUnion_image_left, span_iUnion₂, sp]
          simp [hB, range_smul, q0.ne'] : iSup _ = span ℂ Y)] at big
  -- index and length
  exact ⟨_, y, i, big, ⟨_, mul_le_mul_of_nonneg_right ht (HasLogBound.pos D).le, index t _ y
    (Set.image2_subset_left hS <| hy ·)⟩, fun σ ↦ covolumeSq_le
    (have ⟨s, _, φ, h, e⟩ := hy ·; by simpa [e] using size φ h s σ)⟩
end

open Lean in
run_cmd do
  for (a,b,required,forbidden) in #[(``Data.short_forms,``Data.kernelRun94_short_forms,#[``Data.kernelRun91_exists_indexDvd_Bmu_divisible],#[``Data.exists_indexDvd_Bmu_divisible]),(``Data.exists_family_covolumeSq_le,``Data.kernelRun94_exists_family_covolumeSq_le,#[``Data.kernelRun94_short_forms,``Data.enough_forms],#[``Data.short_forms])] do
    let old ← getConstInfo a
    let new ← getConstInfo b
    let same ← Elab.Command.liftTermElabM do Meta.isDefEq old.type new.type
    unless same && old.levelParams == new.levelParams do
      throwError "RUN94 original statement mismatch {a}"
    let some v := new.value? (allowOpaque := true) | throwError "RUN94 missing proof {b}"
    let ds := v.getUsedConstants
    unless required.all ds.contains && forbidden.all (fun n => !ds.contains n) do
      throwError "RUN94 direct dependency guard failed {b}"
    let axs ← collectAxioms b
    unless axs.all (fun n => #[``propext,``Classical.choice,``Quot.sound].contains n) do
      throwError "RUN94 unexpected axiom {b}"
  logInfo "RUN94_TWO_STATEMENTS_DIRECT_AXIOM_GUARDS_OK"
#print axioms Data.kernelRun94_short_forms
#print axioms Data.kernelRun94_exists_family_covolumeSq_le
