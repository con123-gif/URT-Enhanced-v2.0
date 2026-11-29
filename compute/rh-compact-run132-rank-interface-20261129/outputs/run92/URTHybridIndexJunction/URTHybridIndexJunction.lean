import Run119ConfluentA2B4PairedC
import C2SquaredStarMinimal
import Lean

/-!
# RUN116: exact diagnostic repair of the RUN113 index junction
28 November 2026. PREPARED, not native replayed.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Claude and collaborators.
The four theorem statements are unchanged from RUN113.  Only the three
observed compiler diagnostics are repaired: local-let determinant unfolding,
the exponential factor order, and qualification of `Matrix.det_smul`.
No new family existence, scalar supplier, or RH claim is introduced.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Matrix Real Submodule LinearMap Module LevelPlaces.LevelForm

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
    simp [W, A]
  have hW : (- (e l + f l)).exp ≤ ‖ιₚ W.det‖ := by
    rw [hdet]
    simpa [neg_add, exp_add, map_mul, norm_mul, mul_comm] using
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
    simpa [Matrix.det_smul, Fintype.card_fin, map_pow, norm_pow,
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

lemma Data.urt_star_from_index_budget {P} {D : Data P} {n : ℕ}
    {y : Fin n → D.rows} {δ c : ℝ}
    (i : LinearIndependent ℂ y)
    (big : (1-4/D.b^2)*D.rowDim ≤ n)
    (I : D.IndexLe y δ)
    (index : δ ≤ c * D.rowDim * D.budget)
    (short : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤
      exp (n*(D.mainHeight-D.m*D.remainder+D.logB*D.budget))) :
    D.m * D.remainder ≤ 4*(D.logB*D.budget) + 4*D.x^99 + 2*c*D.budget := by
  have d0 : (0 : ℝ) < D.rowDim := mod_cast D.finrank_rows_ne_zero_run122.pos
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
      (Data.editor128_paired_relative_C i big I short).trans_eq (by ring)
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
    let .thmInfo info ← getConstInfo n | throwError "RUN116 missing {n}"
    let deps := info.value.getUsedConstants
    for old in #[``Data.exists_family_covolumeSq_le,``Data.enough_forms,
        ``Data.short_forms,``run91_squared_star_inequality] do
      if deps.contains old then throwError "RUN116 used old family {old}"
    unless (← collectAxioms n).all
        (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "RUN116 unexpected axiom {n}"
  logInfo "RUN116_HYBRID_INDEX_REPAIR_GUARDS_OK"

#print axioms Data.urt_indexLe_join
#print axioms Data.urt_indexLe_scalar
#print axioms Data.urt_indexLe_two_stage
#print axioms Data.urt_star_from_index_budget

open Lean in
run_cmd do
  let a ← getConstInfo `Data.finrank_rows_ne_zero
  let b ← getConstInfo `Data.finrank_rows_ne_zero_run122
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "RUN132 supplier type mismatch: Data.finrank_rows_ne_zero"
  let a ← getConstInfo `Data.run90_squared_witness_integral_forms_long
  let b ← getConstInfo `Data.editor128_paired_relative_C
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "RUN132 supplier type mismatch: Data.run90_squared_witness_integral_forms_long"
  logInfo "RUN132_URTHybridIndexJunction_SUPPLIER_TYPES_OK"

open Lean in
run_cmd do
  let some v := (← getConstInfo `Data.urt_star_from_index_budget).value? (allowOpaque := true) |
    throwError "RUN132 missing proof: Data.urt_star_from_index_budget"
  let ds := v.getUsedConstants
  unless ds.contains `Data.finrank_rows_ne_zero_run122 && ds.contains `Data.editor128_paired_relative_C && !ds.contains `Data.finrank_rows_ne_zero && !ds.contains `Data.run90_squared_witness_integral_forms_long do
    throwError "RUN132 direct supplier mismatch: Data.urt_star_from_index_budget"
  logInfo "RUN132_URTHybridIndexJunction_DIRECT_GUARDS_OK"
