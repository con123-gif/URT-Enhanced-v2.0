/-
  RH_Run14SumRpowZerosCompanion.lean — grok_swarm/native_family_existence/13_sum_rpow_zeros_le
  Upstream: leanprover-community/riemann-hypothesis @ 40e56bab026552e089d7afcfeff08d2defb9c005.
  Files (under src/Development/AbelianVarietyTheory/):
    Proofs/GlobalInterpolation/SumRpowZerosLe.lean                        (blob bb5e819086d72cc4fa0227913c59a44e9dcd3c90)
    Proofs/GlobalInterpolation/SumRpowZerosLeStatement.lean               (re-export T.exists_sum_characters_finsum_zeros_rpow_re_sub_one_le)
    Proofs/GlobalInterpolation/LogFreeZeroDensityDirichletOneModulus.lean (LogFree.zero_density, statement only)
    Proofs/GlobalInterpolation/IteratedDerivLogDerivDirichletLViaNearbyZeros.lean (LogDerivHigher.main, statement only)
    Definitions/GlobalTwisting/ZerosDisc.lean                             (zerosBox, ord, zerosDisc, derSeries)
  Every statement below is copied from the upstream source (binders, hypotheses and conclusion unchanged)
  and closed only by the upstream constant. No sorry/admit, no new axioms, no added hypotheses.
-/
import Development.AbelianVarietyTheory.Proofs.GlobalInterpolation.SumRpowZerosLeStatement

open Complex DirichletCharacter ArithmeticFunction MeasureTheory Filter Topology GlobalTheory.Lin
open scoped Classical

namespace Run14
open GlobalTheory.Lin.ZeroSum

/-! ## Definitions used (ZerosDisc.lean:10,13,16), checked by `rfl` -/
example {q : ℕ} [NeZero q] (χ : DirichletCharacter ℂ q) (σ T : ℝ) :
    zerosBox χ σ T = {ρ | σ ≤ ρ.re ∧ ρ.re < 1 ∧ |ρ.im| ≤ T ∧ DirichletCharacter.LFunction χ ρ = 0} := rfl
example {q : ℕ} [NeZero q] (χ : DirichletCharacter ℂ q) (ρ : ℂ) :
    ord χ ρ = analyticOrderNatAt (DirichletCharacter.LFunction χ) ρ := rfl
example {q : ℕ} [NeZero q] (χ : DirichletCharacter ℂ q) (c : ℂ) (R : ℝ) :
    zerosDisc χ c R = {w | ‖w - c‖ ≤ R ∧ (χ ≠ 1 ∨ w ≠ 1) ∧ DirichletCharacter.LFunction χ w = 0} := rfl

/-! ## SumRpowZerosLe.lean:10 mem_disc -/
example {q : ℕ} [NeZero q] (χ : DirichletCharacter ℂ q) {T : ℝ} {ρ : ℂ}
    (h : ρ ∈ zerosBox χ (1 / 2) T) :
    ⌊ρ.im⌋ ∈ Finset.Icc (-⌈T⌉) ⌈T⌉ ∧ ρ ∈ zerosDisc χ (2 + ((⌊ρ.im⌋ : ℝ) : ℂ) * I) 3 :=
  mem_disc χ h

/-! ## SumRpowZerosLe.lean:34 total_count -/
example : ∃ C : ℝ, 0 < C ∧ ∀ (q : ℕ) [NeZero q] (χ : DirichletCharacter ℂ q) (T : ℝ),
    2 ≤ T → ∃ h : (zerosBox χ (1 / 2) T).Finite,
      ∑ ρ ∈ h.toFinset, (ord χ ρ : ℝ) ≤ C * (q * T ^ 2) :=
  total_count

/-! ## SumRpowZerosLe.lean:87 layers (dyadic-in-exponent layer decomposition) -/
example {ι : Type*} (s : Finset ι) (w δ : ι → ℝ) (hw : ∀ i, 0 ≤ w i) {L η e : ℝ}
    (hL : 0 < L) (J : ℕ) (hJ : L * e < J) (hη : 0 ≤ η) :
    ∑ i ∈ s with η ≤ δ i, w i * Real.exp (-(L * δ i)) ≤
      ∑ j ∈ Finset.range J, Real.exp (-(L * η) - j) *
        (∑ i ∈ s with δ i ≤ min (η + (j + 1) / L) e, w i) + Real.exp (-(L * e)) * ∑ i ∈ s, w i :=
  layers s w δ hw hL J hJ hη

/-! ## SumRpowZerosLe.lean:124 sum_rpow_zeros_le (THE OBLIGATION) -/
example : ∃ A C η₀ : ℝ, 0 < A ∧ 0 < C ∧ 0 < η₀ ∧ ∀ (q : ℕ) [NeZero q] (T u η : ℝ), 2 ≤ T →
    ((q : ℝ) * T) ^ A ≤ u → 0 ≤ η → ∑ χ : DirichletCharacter ℂ q,
      (∑ᶠ ρ ∈ zerosBox χ (1 / 2) T ∩ {ρ | ρ.re ≤ 1 - η}, (ord χ ρ : ℝ) * u ^ (ρ.re - 1)) ≤
        C * (u ^ (-η / 2) + u ^ (-η₀)) :=
  sum_rpow_zeros_le

/-! ## SumRpowZerosLeStatement.lean:8 re-export -/
example : ∃ A C η₀ : ℝ, 0 < A ∧ 0 < C ∧ 0 < η₀ ∧ ∀ (q : ℕ) [NeZero q] (T u η : ℝ), 2 ≤ T →
    ((q : ℝ) * T) ^ A ≤ u → 0 ≤ η → ∑ χ : DirichletCharacter ℂ q,
      (∑ᶠ ρ ∈ zerosBox χ (1 / 2) T ∩ {ρ | ρ.re ≤ 1 - η}, (ord χ ρ : ℝ) * u ^ (ρ.re - 1)) ≤
        C * (u ^ (-η / 2) + u ^ (-η₀)) :=
  GlobalTheory.T.exists_sum_characters_finsum_zeros_rpow_re_sub_one_le

/-- The re-export and the Lin constant have the same type (definitional check). -/
example : @GlobalTheory.T.exists_sum_characters_finsum_zeros_rpow_re_sub_one_le =
    @GlobalTheory.Lin.ZeroSum.sum_rpow_zeros_le := rfl

/-! ## Inputs (statements only): LogFreeZeroDensityDirichletOneModulus.lean:322 and re-export -/
example : ∃ A C η : ℝ, 0 < A ∧ 0 < C ∧ 0 < η ∧ ∀ (q : ℕ) [NeZero q] (T σ : ℝ), 2 ≤ T → 1 - η ≤ σ →
    σ ≤ 1 → ∑ χ : DirichletCharacter ℂ q, (∑ᶠ ρ ∈ zerosBox χ σ T, (ord χ ρ : ℝ)) ≤
      C * ((q : ℝ) * T) ^ (A * (1 - σ)) :=
  GlobalTheory.Lin.LogFree.zero_density
example : ∃ A C η : ℝ, 0 < A ∧ 0 < C ∧ 0 < η ∧ ∀ (q : ℕ) [NeZero q] (T σ : ℝ), 2 ≤ T → 1 - η ≤ σ →
    σ ≤ 1 → ∑ χ : DirichletCharacter ℂ q, (∑ᶠ ρ ∈ zerosBox χ σ T, (ord χ ρ : ℝ)) ≤
      C * ((q : ℝ) * T) ^ (A * (1 - σ)) :=
  GlobalTheory.T.logFree_zeroDensity_dirichlet_one_modulus

/-! ## Input (statement only): IteratedDerivLogDerivDirichletLViaNearbyZeros.lean:222 -/
example : ∃ C : ℝ, 0 < C ∧ ∀ (q : ℕ) [NeZero q] (χ : DirichletCharacter ℂ q) (σ t : ℝ) (k : ℕ), 1 < σ →
    σ ≤ 2 → (zerosDisc χ (2 + t * I) 3).Finite ∧
      (∑ᶠ w ∈ zerosDisc χ (2 + t * I) 3, (ord χ w : ℝ)) ≤ C * Real.log (q * (|t| + 2)) ∧
      ‖derSeries (fun n : ℕ => χ (n : ZMod q)) k (σ + t * I) -
          (if χ = 1 then 1 / ((σ : ℂ) + t * I - 1) ^ (k + 1) else 0) +
          ∑ᶠ w ∈ zerosDisc χ (2 + t * I) 3, (ord χ w : ℂ) / ((σ : ℂ) + t * I - w) ^ (k + 1)‖ ≤
        C * Real.log (q * (|t| + 2)) / σ ^ k :=
  GlobalTheory.LogDerivHigher.main

end Run14

#print axioms GlobalTheory.Lin.ZeroSum.sum_rpow_zeros_le
#print axioms GlobalTheory.T.exists_sum_characters_finsum_zeros_rpow_re_sub_one_le
#print axioms GlobalTheory.Lin.ZeroSum.mem_disc
#print axioms GlobalTheory.Lin.ZeroSum.total_count
#print axioms GlobalTheory.Lin.ZeroSum.layers
#print axioms GlobalTheory.Lin.LogFree.zero_density
#print axioms GlobalTheory.LogDerivHigher.main
