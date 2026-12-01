/-
  RH_Run13RepulsionCompanion.lean — grok_swarm/native_family_existence/12_repulsion_deuring_heilbronn
  Upstream: leanprover-community/riemann-hypothesis @ 40e56bab026552e089d7afcfeff08d2defb9c005.
  Files (under src/Development/AbelianVarietyTheory/):
    Proofs/GlobalInterpolation/Repulsion.lean                (blob e82fde607f6e52841aaeffc7cbf37c42e5385564)
    Proofs/GlobalInterpolation/RepulsionStatement.lean       (blob d7ea06d97332431160210392b2296fe7b2034e48)
    Proofs/GlobalInterpolation/SumIccThreeQuartersPowLe.lean (Turán power-sum input)
    Proofs/GlobalInterpolation/IteratedDerivLogDerivDirichletLViaNearbyZeros.lean (LogDerivHigher.main, statement only)
    Proofs/GlobalInterpolation/WeightedFejerPositivityStatement.lean (Fejér input, statement only)
  Every statement below is copied from the upstream source (binders, hypotheses and conclusion unchanged)
  and closed only by the upstream constant. No sorry/admit, no new axioms, no added hypotheses.
-/
import Development.AbelianVarietyTheory.Proofs.GlobalInterpolation.RepulsionStatement

open Complex DirichletCharacter ArithmeticFunction MeasureTheory Filter Topology GlobalTheory.Lin
open scoped Classical

namespace Run13
open GlobalTheory.Lin.Repulsion

/-! ## Repulsion.lean:10 one_le_ord -/
example {q : ℕ} [NeZero q] (χ : DirichletCharacter ℂ q) {w : ℂ} (hw : w ≠ 1)
    (h0 : LFunction χ w = 0) : 1 ≤ ord χ w :=
  one_le_ord χ hw h0

/-! ## Repulsion.lean:34 norm_pow_sub_le -/
example {a b : ℂ} (ha : ‖a‖ ≤ 1) (hb : ‖b‖ ≤ 1) (j : ℕ) :
    ‖a ^ j - b ^ j‖ ≤ j * ‖a - b‖ :=
  norm_pow_sub_le ha hb j

/-! ## Repulsion.lean:49 pole_pair -/
example {β t : ℝ} (hβ : β < 1) (j : ℕ) :
    ‖1 / ((2 : ℂ) + t * I - 1) ^ j - (1 / ((2 : ℂ) + t * I - β)) ^ j‖ ≤ j * (1 - β) :=
  pole_pair hβ j

/-! ## Repulsion.lean:70 pole_far -/
example {β t : ℝ} (hβ : β < 1) (hβ' : 1 / 2 ≤ β) (h : ¬ ‖(β : ℂ) - (2 + t * I)‖ ≤ 3) (j : ℕ) :
    ‖1 / ((2 : ℂ) + t * I - 1) ^ j‖ ≤ 1 / 2 ^ j :=
  pole_far hβ hβ' h j

/-! ## Repulsion.lean:80 summable_der -/
example (c : ℕ → ℂ) (hc : ∀ n, ‖c n‖ ≤ 1) (k : ℕ) (t : ℝ) :
    Summable fun n : ℕ => ((Λ n : ℝ) : ℂ) * c n * ((Real.log n : ℂ) ^ k / (k.factorial : ℂ)) *
      (n : ℂ) ^ (-((2 : ℂ) + t * I)) :=
  summable_der c hc k t

/-! ## Repulsion.lean:107 der_pos (Deuring–Heilbronn positivity) -/
example {q : ℕ} [NeZero q] (χ₁ χ : DirichletCharacter ℂ q) (h : χ₁ ^ 2 = 1) (k : ℕ) (t : ℝ) :
    0 ≤ (derSeries (fun n : ℕ => (1 : DirichletCharacter ℂ q) (n : ZMod q)) k (2 + (0 : ℝ) * I) +
      derSeries (fun n : ℕ => χ₁ (n : ZMod q)) k (2 + (0 : ℝ) * I) +
      derSeries (fun n : ℕ => χ (n : ZMod q)) k (2 + t * I) +
      derSeries (fun n : ℕ => (χ * χ₁) (n : ZMod q)) k (2 + t * I)).re :=
  der_pos χ₁ χ h k t

/-! ## Repulsion.lean:163 powSum (definition, unfolded by rfl) -/
example (W : Multiset ℂ) (t : ℝ) (j : ℕ) :
    powSum W t j = (W.map fun w => (1 / ((2 : ℂ) + t * I - w)) ^ j).sum := rfl

/-! ## Repulsion.lean:166 exists_list -/
example : ∃ C : ℝ, 0 < C ∧ ∀ (q : ℕ) [NeZero q] (χ : DirichletCharacter ℂ q) (t L : ℝ),
    Real.log (q * (|t| + 2)) ≤ L → ∃ W : Multiset ℂ,
      (∀ w : ℂ, ‖w - (2 + t * I)‖ ≤ 3 → w ≠ 1 → LFunction χ w = 0 → W.count w = ord χ w) ∧
      (W.card : ℝ) ≤ C * L ∧ ∀ k : ℕ,
        (derSeries (fun n : ℕ => χ (n : ZMod q)) k (2 + t * I)).re + (powSum W t (k + 1)).re ≤
          (if χ = 1 then 1 / ((2 : ℂ) + t * I - 1) ^ (k + 1) else 0).re + 2 * C * L / 2 ^ (k + 1) :=
  exists_list

/-! ## Repulsion.lean:204 exists_erase -/
example {β : ℝ} (hβ : β < 1) (hβ' : 1 / 2 ≤ β) (W : Multiset ℂ) (t : ℝ)
    (h : ‖(β : ℂ) - (2 + t * I)‖ ≤ 3 → (β : ℂ) ∈ W) : ∃ W' : Multiset ℂ, W'.card ≤ W.card ∧
      (∀ w ∈ W, w ≠ β ∨ 2 ≤ W.count w → w ∈ W') ∧ ∀ j : ℕ,
        (powSum W' t j).re + (1 / ((2 : ℂ) + t * I - 1) ^ j).re ≤
          (powSum W t j).re + j * (1 - β) + 1 / 2 ^ j :=
  exists_erase hβ hβ' W t h

/-! ## Repulsion.lean:232 power_step -/
example : ∃ C : ℝ, 0 < C ∧ ∀ (M : Multiset ℂ) (z : ℂ) (L δ x : ℝ), z ∈ M → 1 ≤ L → 0 < δ →
    0 ≤ x → x ≤ 1 / 2 → 1 / (1 + x) ≤ ‖z‖ → (M.card : ℝ) ≤ L →
    (∀ j : ℕ, 1 ≤ j → (M.map fun y => y ^ j).sum.re ≤ 2 * j * δ + L / 2 ^ j) →
    Real.log (1 / (C * L * δ)) / (C * L) ≤ x :=
  power_step

/-! ## Repulsion.lean:246 repulsion (main target) -/
example : ∃ c : ℝ, 0 < c ∧ ∀ (q : ℕ) [NeZero q] (χ₁ χ : DirichletCharacter ℂ q) (β L : ℝ) (ρ : ℂ), χ₁ ≠ 1 → χ₁ ^ 2 = 1 → β < 1 → 1 / 2 ≤ β → LFunction χ₁ β = 0 → LFunction χ ρ = 0 → 1 / 2 ≤ ρ.re → ρ.re < 1 → (χ ≠ χ₁ ∨ ρ ≠ β ∨ 2 ≤ ord χ₁ β) → Real.log (q * (|ρ.im| + 2)) ≤ L → c * Real.log (c / ((1 - β) * L)) / L ≤ 1 - ρ.re :=
  repulsion

/-! ## RepulsionStatement.lean:8 public wrapper -/
example : ∃ c : ℝ, 0 < c ∧ ∀ (q : ℕ) [NeZero q] (χ₁ χ : DirichletCharacter ℂ q) (β L : ℝ) (ρ : ℂ), χ₁ ≠ 1 → χ₁ ^ 2 = 1 → β < 1 → 1 / 2 ≤ β → LFunction χ₁ β = 0 → LFunction χ ρ = 0 → 1 / 2 ≤ ρ.re → ρ.re < 1 → (χ ≠ χ₁ ∨ ρ ≠ β ∨ 2 ≤ ord χ₁ β) → Real.log (q * (|ρ.im| + 2)) ≤ L → c * Real.log (c / ((1 - β) * L)) / L ≤ 1 - ρ.re :=
  GlobalTheory.T.one_sub_re_ge_of_exceptional_zero_repulsion

/-! ## SumIccThreeQuartersPowLe.lean:7 -/
example (J : ℕ) :
    ∑ j ∈ Finset.Icc 1 J, (3 / 4 : ℝ) ^ j ≤ 3 - 3 * (3 / 4 : ℝ) ^ J :=
  GlobalTheory.sum_Icc_three_quarters_pow_le J

/-! ## SumIccThreeQuartersPowLe.lean:16 powerSum_weighted_ineq -/
example {ι : Type} (S : Finset ι) (z : ι → ℂ) (b : ι → ℕ) (i₀ : ι)
    (L δ x : ℝ) (hi : i₀ ∈ S) (hb : 1 ≤ b i₀) (hL : 1 ≤ L) (hδ : 0 < δ) (hx0 : 0 ≤ x)
    (hx : x ≤ 1 / 2) (hz : 1 / (1 + x) ≤ ‖z i₀‖) (hS : (∑ i ∈ S, (b i : ℝ)) ≤ L)
    (hp : ∀ j : ℕ, 1 ≤ j → (∑ i ∈ S, (b i : ℂ) * z i ^ j).re ≤ 2 * j * δ + L / 2 ^ j) (J : ℕ) :
    (J : ℝ) / 4 - 7 * L ≤ 4 * (J : ℝ) ^ 2 * δ * (1 + x) ^ J :=
  GlobalTheory.powerSum_weighted_ineq S z b i₀ L δ x hi hb hL hδ hx0 hx hz hS hp J

/-! ## SumIccThreeQuartersPowLe.lean:129 powerSum_repulsion (constant 2080 recorded at l.131) -/
example :
    ∃ C : ℝ, 0 < C ∧ ∀ (ι : Type) (S : Finset ι) (z : ι → ℂ) (b : ι → ℕ) (i₀ : ι) (L δ x : ℝ), i₀ ∈ S → 1 ≤ b i₀ → 1 ≤ L → 0 < δ → 0 ≤ x → x ≤ 1 / 2 → 1 / (1 + x) ≤ ‖z i₀‖ → (∑ i ∈ S, (b i : ℝ)) ≤ L → (∀ j : ℕ, 1 ≤ j → (∑ i ∈ S, (b i : ℂ) * z i ^ j).re ≤ 2 * j * δ + L / 2 ^ j) → Real.log (1 / (C * L * δ)) / (C * L) ≤ x :=
  GlobalTheory.powerSum_repulsion

/-! ## Remaining input 1 (statement only): IteratedDerivLogDerivDirichletLViaNearbyZeros.lean:222 -/
example : ∃ C : ℝ, 0 < C ∧ ∀ (q : ℕ) [NeZero q] (χ : DirichletCharacter ℂ q) (σ t : ℝ) (k : ℕ), 1 < σ → σ ≤ 2 → (zerosDisc χ (2 + t * I) 3).Finite ∧ (∑ᶠ w ∈ zerosDisc χ (2 + t * I) 3, (ord χ w : ℝ)) ≤ C * Real.log (q * (|t| + 2)) ∧ ‖derSeries (fun n : ℕ => χ (n : ZMod q)) k (σ + t * I) - (if χ = 1 then 1 / ((σ : ℂ) + t * I - 1) ^ (k + 1) else 0) + ∑ᶠ w ∈ zerosDisc χ (2 + t * I) 3, (ord χ w : ℂ) / ((σ : ℂ) + t * I - w) ^ (k + 1)‖ ≤ C * Real.log (q * (|t| + 2)) / σ ^ k :=
  GlobalTheory.LogDerivHigher.main

/-! ## Remaining input 2 (statement only): WeightedFejerPositivityStatement.lean:6 -/
example : ∀ (J : ℕ) (θ : ℝ), (∀ w : ℂ, ‖w‖ ≤ 1 → -1 ≤ ∑ j ∈ Finset.Icc 1 J, (1 - (j : ℝ) / (J + 1)) * (1 + Real.cos (j * θ)) * (w ^ j).re) ∧ (J : ℝ) / 4 - 3 / 4 ≤ ∑ j ∈ Finset.Icc 1 J, (1 - (j : ℝ) / (J + 1)) * (1 + Real.cos (j * θ)) * (Complex.exp (θ * I) ^ j).re :=
  GlobalTheory.T.neg_one_le_sum_fejer_cos_re_pow_and_lower_bound

end Run13

#print axioms GlobalTheory.Lin.Repulsion.repulsion
#print axioms GlobalTheory.T.one_sub_re_ge_of_exceptional_zero_repulsion
#print axioms GlobalTheory.Lin.Repulsion.one_le_ord
#print axioms GlobalTheory.Lin.Repulsion.der_pos
#print axioms GlobalTheory.Lin.Repulsion.exists_list
#print axioms GlobalTheory.Lin.Repulsion.exists_erase
#print axioms GlobalTheory.Lin.Repulsion.power_step
#print axioms GlobalTheory.powerSum_repulsion
#print axioms GlobalTheory.powerSum_weighted_ineq
#print axioms GlobalTheory.LogDerivHigher.main
#print axioms GlobalTheory.T.neg_one_le_sum_fejer_cos_re_pow_and_lower_bound
