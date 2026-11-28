import New.Data.Different
import Mathlib

/-!
# Scalar/source certificate for the fixed-class budget-failure equation

28 November 2026. Locally compiled with exit 0 against the pinned compact
source after building `New.Data.Different`. This checks the exact
`Parameters` constructor at `N₀=18480` and the finite complement algebra.
The fixed-modulus PNT and the native budget-failure estimate remain explicit
premises. This file does not prove either premise or RH.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Filter Real

namespace RHMathFixedClassBudgetFailure

theorem parameter_congruence_iff (d : ℕ) :
    (18480 ∣ 2 * (d + 1) ∧ ¬18480 ∣ d + 1) ↔ d % 18480 = 9239 := by
  constructor
  · rintro ⟨⟨k, hk⟩, hnot⟩
    have hhalf : d + 1 = 9240 * k := by omega
    have hkodd : k % 2 = 1 := by
      by_contra h
      have hkeven : k % 2 = 0 := by omega
      obtain ⟨j, hj⟩ := Nat.even_iff.mpr hkeven
      apply hnot
      use j
      omega
    obtain ⟨j, hj⟩ := Nat.odd_iff.mpr hkodd
    have hd : d = 18480 * j + 9239 := by omega
    simp [hd]
  · intro hmod
    have hdecomp := Nat.mod_add_div d 18480
    have hd : d = 18480 * (d / 18480) + 9239 := by omega
    constructor
    · use 2 * (d / 18480) + 1
      omega
    · rintro ⟨k, hk⟩
      omega

/-- Every prime in the principal class has the exact native source record. -/
def parametersOfPrincipalClass (d : ℕ) (hp : d.Prime)
    (hmod : d % 18480 = 9239) : Parameters where
  N₀ := 18480
  d := d
  dvd_N₀ := dvd_rfl
  d_prime := hp
  d_congr := (parameter_congruence_iff d).2 hmod

/-- Conversely, a native parameter at the RH-only modulus lies in the
principal class. -/
theorem class_of_parameters (P : Parameters) (hN : P.N₀ = 18480) :
    P.d % 18480 = 9239 := by
  apply (parameter_congruence_iff P.d).1
  simpa [hN] using P.d_congr

/-- Exact finite cancellation: good mass is class mass minus bad mass. -/
theorem good_add_bad_eq_class
    {α : Type*} [DecidableEq α] (C G : Finset α) (w : α → ℝ)
    (hGC : G ⊆ C) :
    (∑ x ∈ G, w x) + (∑ x ∈ C \ G, w x) = ∑ x ∈ C, w x := by
  have hdisj : Disjoint G (C \ G) := by
    apply Finset.disjoint_left.mpr
    intro x hxG hxDiff
    exact (Finset.mem_sdiff.mp hxDiff).2 hxG
  calc
    (∑ x ∈ G, w x) + (∑ x ∈ C \ G, w x) =
        ∑ x ∈ G ∪ (C \ G), w x := (sum_union hdisj).symm
    _ = ∑ x ∈ C, w x := by rw [Finset.union_sdiff_of_subset hGC]

theorem good_eq_class_sub_bad
    {α : Type*} [DecidableEq α] (C G : Finset α) (w : α → ℝ)
    (hGC : G ⊆ C) :
    (∑ x ∈ G, w x) = (∑ x ∈ C, w x) - (∑ x ∈ C \ G, w x) := by
  linarith [good_add_bad_eq_class C G w hGC]

/-- A strict deficit in bad mass leaves a fixed positive good mass. -/
theorem positive_good_of_class_bad_gap
    {classMass badMass goodMass L η : ℝ}
    (_hη : 0 < η)
    (hclass : L - η / 2 ≤ classMass)
    (hbad : badMass ≤ L - η)
    (hpartition : goodMass = classMass - badMass) :
    η / 2 ≤ goodMass := by
  linarith

/-- A fixed positive good mass beats the exact exponentially decaying
weighted-window threshold. The analytic decay is kept as a premise. -/
theorem eventually_beats_decay
    {good target : ℕ → ℝ} {η : ℝ}
    (hη : 0 < η)
    (hgood : ∀ᶠ k in atTop, η ≤ good k)
    (hdecay : Tendsto target atTop (nhds 0)) :
    ∀ᶠ k in atTop, target k < good k := by
  filter_upwards [hgood, (tendsto_order.1 hdecay).2 _ hη] with k hg ht
  exact ht.trans_le hg

end RHMathFixedClassBudgetFailure

#print axioms RHMathFixedClassBudgetFailure.parameter_congruence_iff
#print axioms RHMathFixedClassBudgetFailure.class_of_parameters
#print axioms RHMathFixedClassBudgetFailure.good_add_bad_eq_class
#print axioms RHMathFixedClassBudgetFailure.good_eq_class_sub_bad
#print axioms RHMathFixedClassBudgetFailure.positive_good_of_class_bad_gap
#print axioms RHMathFixedClassBudgetFailure.eventually_beats_decay
