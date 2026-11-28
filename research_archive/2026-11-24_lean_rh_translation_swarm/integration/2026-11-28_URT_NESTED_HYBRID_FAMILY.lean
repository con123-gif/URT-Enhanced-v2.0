import URTHybridIndexJunction
import Lean

/-!
# Common-family existence with a short prefix and scalar tail
28 November 2026. PREPARED, not compiled. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Claude and collaborators.
The inputs below separate actual rank selection, original normalized
shortness, and the scalar-tail supplier. No modular rank gate.
Do not treat this conditional consumer as a proved native family.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Real Submodule LinearMap Module LevelPlaces.LevelForm

/-- Extract a basis from a smaller spanning set and extend it inside the
span of a larger set, rather than inside the whole ambient space. -/
lemma urt_nested_short_basis {V : Type*} [AddCommGroup V] [Module ℂ V]
    [Module.Finite ℂ V] {Y Z : Set V} (inc : Y ⊆ Z) :
    ∃ n k : ℕ, ∃ (y : Fin n → V) (z : Fin k → V),
      (∀ i, y i ∈ Y) ∧ (∀ i, z i ∈ Z) ∧
      LinearIndependent ℂ (Sum.elim y z) ∧
      finrank ℂ (span ℂ Y) = n ∧ finrank ℂ (span ℂ Z) = n+k := by
  classical
  obtain ⟨y, hy, -, iy⟩ := exists_fun_fin_finrank_span_eq ℂ Y
  let W := span ℂ Z
  let U : Set W := Subtype.val ⁻¹' Z
  let y' : Fin (finrank ℂ (span ℂ Y)) → W :=
    fun i ↦ ⟨y i, subset_span (inc (hy i))⟩
  have iy' : LinearIndependent ℂ y' := .of_comp W.subtype (by simpa [y'] using iy)
  have image : W.subtype '' U = Z := by
    ext v
    constructor
    · rintro ⟨w, hw, rfl⟩
      exact hw
    · intro hv
      exact ⟨⟨v, subset_span hv⟩, hv, rfl⟩
  have sp : span ℂ U = ⊤ := by
    apply Submodule.map_injective_of_injective W.subtype.injective
    rw [Submodule.map_span, image, Submodule.map_top, Submodule.range_subtype]
  obtain ⟨k, z', hz', iz', dim⟩ := exists_extend_basis_of_span_eq_top iy' sp
  let z : Fin k → V := W.subtype ∘ z'
  have iz : LinearIndependent ℂ (Sum.elim y z) := by
    have H := iz'.map_injOn W.subtype W.subtype.injective.injOn
    convert H using 1
    ext j
    cases j <;> rfl
  exact ⟨_, k, y, z, hy, fun i ↦ hz' i, iz, rfl, dim⟩

/-- Exact family existence from common short generators. The prefix is
charged once; the tail is charged per independent vector. -/
lemma Data.urt_hybrid_family_of_sets {P} (D : Data P)
    (Y Z : Set D.rows) (inc : Y ⊆ Z) {c : ℝ}
    (prefixRank : (1-1/D.x)*D.rowDim ≤ finrank ℂ (span ℂ Y))
    (totalRank : (1-4/D.b^2)*D.rowDim ≤ finrank ℂ (span ℂ Z))
    (size : ∀ z ∈ Z, ∀ σ, (D.Θ 1 z).normSqAt σ ≤
      exp (D.mainHeight-D.m*D.remainder+D.logB*D.budget))
    (prefixIndex : ∀ n (y : Fin n → D.rows), (∀ i, y i ∈ Y) →
      D.IndexLe y (c*D.rowDim*D.budget))
    (tailIndex : ∀ k (z : Fin k → D.rows), (∀ i, z i ∈ Z) →
      D.IndexLe z (k*(D.x*D.budget))) :
    ∃ n, ∃ y : Fin n → D.rows, LinearIndependent ℂ y ∧
      (1-4/D.b^2)*D.rowDim ≤ n ∧
      (∃ δ ≤ (c+1)*D.rowDim*D.budget, D.IndexLe y δ) ∧
      ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤
        exp (n*(D.mainHeight-D.m*D.remainder+D.logB*D.budget)) := by
  classical
  obtain ⟨n,k,y,z,hy,hz,i,dy,dz⟩ := urt_nested_short_basis inc
  let E : Fin n ⊕ Fin k ≃ Fin (n+k) := finSumFinEquiv
  let w := Sum.elim y z ∘ E.symm
  have wi : LinearIndependent ℂ w := i.comp E.symm E.symm.injective
  have hs j : w j ∈ Z := by
    rcases h : E.symm j with a | a
    · simpa [w,h] using inc (hy a)
    · simpa [w,h] using hz a
  have dn : (finrank ℂ (span ℂ Z) : ℝ) ≤ D.rowDim := by
    exact_mod_cast Submodule.finrank_le (span ℂ Z)
  have dy' : (finrank ℂ (span ℂ Y) : ℝ) = n := by exact_mod_cast dy
  have dz' : (finrank ℂ (span ℂ Z) : ℝ) = n+k := by exact_mod_cast dz
  have hx : 0 < D.x := HasLogBound.pos D
  have hk : (k : ℝ)*D.x ≤ D.rowDim := by
    have h : (k : ℝ) ≤ D.rowDim / D.x := by
      rw [dy'] at prefixRank
      linarith [dn, dz', show (1-1/D.x)*D.rowDim =
        D.rowDim-D.rowDim/D.x by ring]
    exact (le_div_iff₀ hx).1 h
  have I := Data.urt_indexLe_join (prefixIndex n y hy) (tailIndex k z hz)
  have cost : c*D.rowDim*D.budget + k*(D.x*D.budget) ≤
      (c+1)*D.rowDim*D.budget := by
    have H := mul_le_mul_of_nonneg_right hk
      (HasLogBound.pos D : 0 < D.budget).le
    nlinarith only [H]
  refine ⟨n+k,w,wi,?_,⟨_,cost,I⟩,fun σ ↦ covolumeSq_le ?_⟩
  · simpa [dz] using totalRank
  · intro j
    exact size (w j) (hs j) σ

/-- Exact existing scalar star consumer after the nested-family step.
This uses the sharpened index budget, not a new height theorem. -/
lemma Data.urt_hybrid_star_of_sets {P} (D : Data P)
    (Y Z : Set D.rows) (inc : Y ⊆ Z) {c : ℝ}
    (prefixRank : (1-1/D.x)*D.rowDim ≤ finrank ℂ (span ℂ Y))
    (totalRank : (1-4/D.b^2)*D.rowDim ≤ finrank ℂ (span ℂ Z))
    (size : ∀ z ∈ Z, ∀ σ, (D.Θ 1 z).normSqAt σ ≤
      exp (D.mainHeight-D.m*D.remainder+D.logB*D.budget))
    (prefixIndex : ∀ n (y : Fin n → D.rows), (∀ i, y i ∈ Y) →
      D.IndexLe y (c*D.rowDim*D.budget))
    (tailIndex : ∀ k (z : Fin k → D.rows), (∀ i, z i ∈ Z) →
      D.IndexLe z (k*(D.x*D.budget))) :
    D.m*D.remainder ≤ 4*(D.logB*D.budget)+4*D.x^99+2*(c+1)*D.budget := by
  obtain ⟨n,y,i,big,⟨δ,index,I⟩,short⟩ :=
    D.urt_hybrid_family_of_sets Y Z inc prefixRank totalRank size prefixIndex tailIndex
  exact Data.urt_star_from_index_budget i big I index short

open Lean in
run_cmd do
  for n in #[``urt_nested_short_basis,``Data.urt_hybrid_family_of_sets,
      ``Data.urt_hybrid_star_of_sets] do
    let .thmInfo info ← getConstInfo n | throwError "URT_FAMILY missing {n}"
    for old in #[``Data.exists_family_covolumeSq_le,``Data.enough_forms,
        ``Data.short_forms,``run91_squared_star_inequality] do
      if info.value.getUsedConstants.contains old then
        throwError "URT_FAMILY unexpected old family {old}"
    unless (← collectAxioms n).all
      (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
      throwError "URT_FAMILY unexpected axiom {n}"
  logInfo "URT_HYBRID_FAMILY_GUARDS_OK"

#print axioms urt_nested_short_basis
#print axioms Data.urt_hybrid_family_of_sets
#print axioms Data.urt_hybrid_star_of_sets
