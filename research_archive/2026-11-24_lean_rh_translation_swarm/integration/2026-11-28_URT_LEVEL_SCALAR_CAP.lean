import New.Seesaw.LiftCharacters
import Lean

/-!
# Scalar level-prime correction without class representatives or determinants
28 November 2026. PREPARED, not compiled.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Claude and collaborators.
Original LiftCharacters.lean db457ba5fb4c37feeb4c22c6b3f47fa9e5a8eb45.
ClassReps.lean ae1cca5dba16666224c91ff6a90eaaec2e1e5b33.
The scalar tail of the two-stage proof needs only this pointwise gauge
comparison. No class representative, weak approximation, determinant
index or integral orbit-rank lemma is needed for that scalar comparison.
The original prefix determinant estimate remains necessary.
-/
set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Fintype Gf IsSplitLevel Matrix NeZero Valued WithZero Equiv

variable {P} (D : Data P) [PadicPlace D.N]
  [l : IsSplitLevel D.nonInducedPlaces D.N]

/-- Individual tableau degree is bounded by the total number of boxes. -/
lemma Data.urt_tableau_weight_sum_le (i : WeylIndex (D.X 0) D.κ)
    (a : D.X 0) : (∑ τ : D.Φ, tableauWeight i τ a) ≤ D.f * D.a := by
  classical
  calc
    _ ≤ ∑ τ : D.Φ, D.a := sum_le_sum fun τ _ ↦ by
      calc
        tableauWeight i τ a ≤ ∑ j : D.X 0, tableauWeight i τ j :=
          single_le_sum (fun _ _ ↦ Nat.zero_le _) (mem_univ a)
        _ = ∑ h ∈ range (Fintype.card (D.X 0)), h * D.κ τ h := by
          simpa [rankAt] using sum_tableauWeight i τ
        _ ≤ D.a := D.sum_height_mul_kappa_le τ
    _ = _ := by simp

/-- An inverse diagonal shift is paid once by a scalar, pointwise.
This is the exact gauge comparison needed for the level-prime tail. -/
lemma Data.urt_scalar_diag_gauge (b : Finset (FinPlace D.E))
    (g : Gf D.E (D.X 0)) (ξ : WeylIndex (D.X 0) D.κ → ℂ)
    (h : weylGauge D.κ (D.lastEntry 0)
      (g * (l.embedGL (diagN (D.InitIndex 0) b))⁻¹) ξ ≤ 1) :
    weylGauge D.κ (D.lastEntry 0) g ((D.N : ℂ) ^ (D.f * D.a) • ξ) ≤ 1 := by
  classical
  let A := fun τ : D.Φ ↦
    GeneralLinearGroup.map (adeleExtension (weightEmbedding ιₚ τ))
      (l.embedGL (diagN (D.InitIndex 0) b)).1
  let B := fun τ : D.Φ ↦
    GeneralLinearGroup.map (adeleExtension (weightEmbedding ιₚ τ)) g⁻¹.1
  let z := weylRep D.κ (D.lastEntry 0) B *ᵥ (ιₚ ∘ ξ)
  let w := fun i : WeylIndex (D.X 0) D.κ ↦
    ∑ τ : D.Φ, if star (inducedPlace τ) ∈ b then tableauWeight i τ (.inr ()) else 0
  have hw i : w i ≤ D.f * D.a := (sum_le_sum fun τ _ ↦
    by split_ifs <;> simp).trans (D.urt_tableau_weight_sum_le i (.inr ()))
  have hA : weylRep D.κ (D.lastEntry 0) A =
      diagonal (fun i ↦ (D.N : ℂ_[D.N]) ^ w i) := by
    simp [A, w, D.adeleExtension_map_diagN, weylRep, lastEntry,
      schur_diagonal, diagonal_apply, prod_pow_eq_pow_sum, apply_ite, Units.val_mk0]
  have hpoint : weylGauge D.κ (D.lastEntry 0)
      (g * (l.embedGL (diagN (D.InitIndex 0) b))⁻¹) ξ =
      ‖weylRep D.κ (D.lastEntry 0) A *ᵥ z‖ := by
    simp [weylGauge, A, B, z, ← Pi.mul_def, ← mulVec_mulVec]
  rw [hpoint, hA] at h
  have hz : ∀ i, ‖(D.N : ℂ_[D.N]) ^ w i * z i‖ ≤ 1 := by
    intro i
    exact (by simpa [mulVec_diagonal] using
      (norm_apply_le_norm (diagonal (fun i ↦ (D.N : ℂ_[D.N]) ^ w i) *ᵥ z) i)).trans h
  have hcoord : ∀ i, ‖(D.N : ℂ_[D.N]) ^ (D.f * D.a) * z i‖ ≤ 1 := by
    intro i
    rw [← Nat.sub_add_cancel (hw i), pow_add, mul_assoc, norm_mul]
    exact mul_le_one₀ (by simp [norm_pow, norm_p_lt_one.le, pow_le_one₀])
      (norm_nonneg _) (hz i)
  simpa [weylGauge, z, B, ← mulVec_smul, Function.comp_def,
    pi_norm_le_iff_of_nonneg, Pi.smul_apply] using hcoord

/-- A scalar repairs the shift on the entire source module. -/
lemma Data.urt_scalar_diag_integral (b : Finset (FinPlace D.E))
    {φ : D.Stage 0}
    (hφ : φ ∈ integralFormsAt D.Column
      (D.diagPointN 0 * (l.embedGL (diagN (D.InitIndex 0) b))⁻¹)) :
    (D.N : ℂ) ^ (D.f * D.a) • φ ∈ integralFormsAt D.Column (D.diagPointN 0) := by
  refine ⟨D.Column.smul_mem _ hφ.1, fun g ↦ ?_⟩
  simpa [mul_assoc] using D.urt_scalar_diag_gauge b (g * D.diagPointN 0)
    (φ.1 g) (by simpa [mul_assoc] using hφ.2 g)

/-- The Fourier step is the identical integrality move of the native
determinant proof, but used as a pointwise membership lemma. -/
lemma Data.urt_fourier_integral_move {φ : D.Stage 0}
    (H : φ ∈ integralFormsAt D.Column (D.diagPointN 0)) :
    fourierOp (D.nonInducedRep 0) φ ∈ integralFormsAt D.Column
      (D.diagPointN 0 * (l.embedGL (diagN (D.InitIndex 0) D.nonInducedPlaces))⁻¹) := by
  refine ⟨D.fourierOp_mem_column H.1, ?_⟩
  intro
  conv in fourierOp .. => unfold fourierOp
  simp; apply weylGauge_sum_le; simp; intros
  erw [weylGauge_smul, P.norm_map_psi₀,
    ← weylGauge_mul _ (mem_integralAbove_of_inclGL_eq (l.atPlaces_embedGL _).symm)]
  simpa [conjEmbedGL, ← mul_assoc] using! H.2 (_ / D.diagPointN 0)

/-- Uniform scalar bound, with no determinant sum over class coordinates. -/
lemma Data.urt_fourier_scalar_cap {φ : D.Stage 0}
    (hφ : φ ∈ integralFormsAt D.Column 1) (j : ℕ) :
    (D.N : ℂ) ^ ((j + 1) * D.f * D.a) •
      (fourierOp (D.nonInducedRep 0) ^ j) φ ∈
        integralFormsAt D.Column (D.diagPointN 0) := by
  induction j with
  | zero =>
    simpa [pow_zero, one_mul, mul_assoc] using
      D.urt_scalar_diag_integral D.piPlaces (φ := φ) (by simpa using hφ)
  | succ j ih =>
    have h := D.urt_scalar_diag_integral D.nonInducedPlaces
      (D.urt_fourier_integral_move ih)
    simpa [Nat.succ_eq_add_one, add_mul, mul_add, pow_add, pow_succ',
      smul_smul, map_smul, mul_assoc, mul_left_comm, mul_comm] using h

open Lean in
run_cmd do
  for n in #[``Data.urt_tableau_weight_sum_le, ``Data.urt_scalar_diag_gauge,
      ``Data.urt_scalar_diag_integral, ``Data.urt_fourier_integral_move,
      ``Data.urt_fourier_scalar_cap] do
    let info ← getConstInfo n
    let some v := info.value? (allowOpaque := true) |
      throwError "URT_SCALAR missing proof {n}"
    if v.getUsedConstants.contains ``Data.exists_indexDvd_fourierOp_pow then
      throwError "URT_SCALAR used the old determinant bound {n}"
    unless (← collectAxioms n).all
      (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "URT_SCALAR nonstandard axiom {n}"
  logInfo "URT_SCALAR_LEVEL_GUARDS_OK"

#print axioms Data.urt_tableau_weight_sum_le
#print axioms Data.urt_scalar_diag_gauge
#print axioms Data.urt_scalar_diag_integral
#print axioms Data.urt_fourier_integral_move
#print axioms Data.urt_fourier_scalar_cap
