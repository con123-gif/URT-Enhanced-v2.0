import Mathlib

/-!
Generic kernel certificate for the exact finite-sum identity used by
`Filling.run101_energy_singleton_sum`.  The model reproduces the order of
the native `energy` sums without importing the unbuilt compact Moments tree.
-/

set_option debug.skipKernelTC false
set_option Elab.async false

open Finset Classical

namespace RHMathRun105Singleton

variable {G C V : Type*} [Fintype G] [Fintype C]
  [NormedAddCommGroup V]

noncomputable def modelEnergy
    (A : C → G → C → V) (nu : ℝ) (Omega : Set G) : ℝ :=
  ∑ c : C, ∑ c' : C, ∑ s with s ∈ Omega,
    ‖A c s c'‖ ^ 2 / nu ^ 2

/-- Exact decomposition into singleton supports for every set `Omega`.
No positivity, admissibility, or nonzero-denominator hypothesis is used. -/
theorem singleton_energy_sum
    (A : C → G → C → V) (nu : ℝ) (Omega : Set G) :
    (∑ s with s ∈ Omega, modelEnergy A nu ({s} : Set G)) =
      modelEnergy A nu Omega := by
  classical
  have hsingle (s : G) :
      modelEnergy A nu ({s} : Set G) =
        ∑ c : C, ∑ c' : C, ‖A c s c'‖ ^ 2 / nu ^ 2 := by
    simp [modelEnergy, sum_filter]
  simp only [hsingle]
  unfold modelEnergy
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro c hc
  rw [Finset.sum_comm]

/-- The empty-support boundary case is included in the same identity. -/
theorem singleton_energy_empty
    (A : C → G → C → V) (nu : ℝ) :
    (∑ s with s ∈ (∅ : Set G), modelEnergy A nu ({s} : Set G)) = 0 := by
  simp

/-- There is exactly one `nu^-2` normalization, not a second factor from
the outer singleton sum. -/
example :
    modelEnergy (fun (_ : Fin 1) (_ : Fin 1) (_ : Fin 1) ↦ (1 : ℝ))
      2 (Set.univ : Set (Fin 1)) = 1 / 4 := by
  norm_num [modelEnergy]

end RHMathRun105Singleton

#print axioms RHMathRun105Singleton.singleton_energy_sum
#print axioms RHMathRun105Singleton.singleton_energy_empty
