import C2SquaredStarMinimal
import Lean

/-!
# Two-stage index junction at the actual C consumer
28 November 2026. PREPARED, not native replayed.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Claude and collaborators.
IndexLe from ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a.
Original C and basis assembly from LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05.
Accepted squared star RUN91 source 1bd5f9339e7a588439173ccb8be396f208cfb120.
This generic index join does NOT assume the pending RUN112 level scalar cap.
The scalar supplier is an explicit premise; no new RH claim.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Matrix Real Submodule LinearMap Module LevelPlaces.LevelForm

/-- Two arbitrary row families with finite index bounds can be concatenated.
Local block diagonal matrices preserve the one common global row family. -/
lemma Data.urt_indexLe_join {P} {D : Data P} {n k : ℕ}
    {y : Fin n → D.rows} {z : Fin k → D.rows} {a b : ℝ}
    (hy : D.IndexLe y a) (hz : D.IndexLe z b) :
    D.IndexLe (Sum.elim y z ∘ (finSumFinEquiv : Fin n ⊕ Fin k ≃ Fin (n+k)).symm)
      (a+b) := by
  classical
  obtain ⟨e, he, H⟩ := hy
  obtain ⟨f, hf, K⟩ := hz
  refine ⟨fun l ↦ e l + f l, fun U ↦ by
    rw [sum_add_distrib]
    exact add_le_add (he U) (hf U), ?_⟩
  intro l _ ι ϑ hc
  obtain ⟨u, hu, uI⟩ := H l ι ϑ hc
  obtain ⟨v, hv, vI⟩ := K l ι ϑ hc
  let E : Fin n ⊕ Fin k ≃ Fin (n+k) := finSumFinEquiv
  let A : Matrix (Fin n ⊕ Fin k) (Fin n ⊕ Fin k) embValRing :=
    Matrix.fromBlocks u 0 0 v
  let W : Matrix (Fin (n+k)) (Fin (n+k)) embValRing :=
    A.submatrix E.symm E.symm
  have hdet : W.det = u.det * v.det := by
    rw [W, det_submatrix_equiv_self]
    simp [A, det_fromBlocks_zero₂₁]
  have hW : (- (e l + f l)).exp ≤ ‖ιₚ W.det‖ := by
    rw [hdet]
    simpa [neg_add, exp_add, map_mul, norm_mul] using
      mul_le_mul hu hv (Real.exp_nonneg _) (norm_nonneg _)
  refine ⟨W, hW, fun i ↦ ?_⟩
  have hsum (j : Fin n ⊕ Fin k) :
      D.Θ ϑ (∑ t : Fin n ⊕ Fin k, A j t • Sum.elim y z t) ∈ integralForms ι := by
    cases j with
    | inl j => simpa [A, Fintype.sum_sum_type] using uI j
    | inr j => simpa [A, Fintype.sum_sum_type] using vI j
  have eq : (∑ j : Fin (n+k),
      W i j • ((Sum.elim y z ∘ E.symm) j)) =
      ∑ j : Fin n ⊕ Fin k, A (E.symm i) j • Sum.elim y z j := by
    simpa [W, Function.comp_apply] using
      E.symm.sum_comp (fun j : Fin n ⊕ Fin k ↦
        A (E.symm i) j • Sum.elim y z j)
  change D.Θ ϑ (∑ j, W i j • ((Sum.elim y z ∘ E.symm) j)) ∈ integralForms ι
  rw [eq]
  exact hsum (E.symm i)

/-- A scalar paying a common per-vector logarithmic budget yields the
corresponding index bound, using a scalar diagonal matrix. -/
lemma Data.urt_indexLe_scalar {P} {D : Data P} {k : ℕ}
    {z : Fin k → D.rows} {e : ℕ → ℝ} {B : ℝ}
    (he : ∀ U : Finset ℕ, ∑ l ∈ U, e l ≤ B)
    (H : ∀ l [Fact l.Prime] (ι : PadicPlace l) ϑ,
      l.Coprime ϑ.levelNorm → ∃ c : embValRing,
      (-e l).exp ≤ ‖ιₚ c‖ ∧
      ∀ j, D.Θ ϑ (c • z j) ∈ integralForms ι) :
    D.IndexLe z (k * B) := by
  refine ⟨fun l ↦ k * e l, fun U ↦ by
    rw [← mul_sum]
    exact mul_le_mul_of_nonneg_left (he U) (by positivity), ?_⟩
  intro l _ ι ϑ hc
  obtain ⟨c, h, hI⟩ := H l ι ϑ hc
  refine ⟨c • (1 : Matrix (Fin k) (Fin k) embValRing), ?_, ?_⟩
  · have hpow := pow_le_pow_left₀ (Real.exp_nonneg _) h k
    simpa [det_smul, Fintype.card_fin, map_pow, norm_pow,
      ← Real.exp_nat_mul, mul_neg] using hpow
  · intro j
    simpa [Matrix.one_apply, ite_smul] using hI j

lemma Data.urt_indexLe_two_stage {P} {D : Data P} {n k : ℕ}
    {y : Fin n → D.rows} {z : Fin k → D.rows} {a B : ℝ}
    {e : ℕ → ℝ} (hy : D.IndexLe y a)
    (he : ∀ U : Finset ℕ, ∑ l ∈ U, e l ≤ B)
    (H : ∀ l [Fact l.Prime] (ι : PadicPlace l) ϑ,
      l.Coprime ϑ.levelNorm → ∃ c : embValRing,
      (-e l).exp ≤ ‖ιₚ c‖ ∧
      ∀ j, D.Θ ϑ (c • z j) ∈ integralForms ι) :
    D.IndexLe (Sum.elim y z ∘ (finSumFinEquiv : Fin n ⊕ Fin k ≃ Fin (n+k)).symm)
      (a+k*B) :=
  Data.urt_indexLe_join hy (Data.urt_indexLe_scalar he H)

/-- Keep the exact verified C interface, but allow a variable coefficient
in the common-family index bound. Cancel at d, not n, using the native
crude bound on h=H-S+L; this is sharper than the earlier half-rank estimate. -/
lemma Data.urt_star_from_index_budget {P} {D : Data P} {n : ℕ}
    {y : Fin n → D.rows} {δ c : ℝ}
    (i : LinearIndependent ℂ y)
    (big : (1-4/D.b^2)*D.rowDim ≤ n)
    (I : D.IndexLe y δ)
    (index : δ ≤ c * D.rowDim * D.budget)
    (short : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤
      exp (n*(D.mainHeight-D.m*D.remainder+D.logB*D.budget))) :
    D.m * D.remainder ≤ 4*(D.logB*D.budget) + 4*D.x^99 + 2*c*D.budget := by
  have d0 : (0 : ℝ) < D.rowDim := mod_cast D.finrank_rows_ne_zero.pos
  set d := (D.rowDim : ℝ)
  set L := D.logB * D.budget
  set h := D.mainHeight - D.m * D.remainder + L with def_h
  have crude : -h ≤ D.b ^ 2 * D.x ^ 99 := by
    grw [def_h, ← abs_mainHeight_add_remainder_le, ← neg_le_abs, ← le_abs_self,
      ← (HasLogBound.pos D : 0 < L)]
    simp
  have both : d * (D.mainHeight - 3 * L) ≤
      d * (D.mainHeight - D.m * D.remainder + L + 4 * D.x ^ 99 +
        2*c*D.budget) := calc
    _ ≤ d*h + (d-n)* -h + 2*δ :=
      (Data.run90_squared_witness_integral_forms_long i big I short).trans_eq (by ring)
    _ ≤ d*h + 4/D.b^2*d*(D.b^2*D.x^99) + 2*(c*d*D.budget) := by
      grw [crude, index, show d-n ≤ 4/D.b^2*d by linarith]
      exact sub_nonneg.2 (mod_cast Fintype.card_fin n ▸ i.fintype_card_le_finrank :
        (n : ℝ) ≤ D.rowDim)
    _ = _ := by rw [def_h]; field [exp_ne_zero]
  linarith [le_of_mul_le_mul_left both d0]

open Lean in
run_cmd do
  for n in #[``Data.urt_indexLe_join,``Data.urt_indexLe_scalar,
      ``Data.urt_indexLe_two_stage,``Data.urt_star_from_index_budget] do
    let .thmInfo info ← getConstInfo n | throwError "URT_HYBRID missing {n}"
    let deps := info.value.getUsedConstants
    for old in #[``Data.exists_family_covolumeSq_le,``Data.enough_forms,
        ``Data.short_forms,``run91_squared_star_inequality] do
      if deps.contains old then throwError "URT_HYBRID used old family {old}"
    unless (← collectAxioms n).all
        (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "URT_HYBRID unexpected axiom {n}"
  logInfo "URT_HYBRID_INDEX_GUARDS_OK"

#print axioms Data.urt_indexLe_join
#print axioms Data.urt_indexLe_scalar
#print axioms Data.urt_indexLe_two_stage
#print axioms Data.urt_star_from_index_budget
