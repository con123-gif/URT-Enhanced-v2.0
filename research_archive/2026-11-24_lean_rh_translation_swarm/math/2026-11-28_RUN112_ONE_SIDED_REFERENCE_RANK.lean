import Mathlib

/-!
Generic algebraic kernel of `Data.support_to_reference_run112` and its
finite-label aggregation.  This deliberately contains no Hecke, rigidity,
trace-transfer, star, or RH theorem.
-/

set_option debug.skipKernelTC false
set_option Elab.async false

open Finset Submodule

namespace RHMathRun112ReferenceRank

variable {V J Q : Type*} [AddCommGroup V] [Module ℂ V]

/-- One-sided rank comparison with the reference is enough to transfer
vanishing support.  Equality of ranks is not used. -/
theorem support_to_reference
    [FiniteDimensional ℂ V]
    (ref : J) (E : J → Q → Submodule ℂ V)
    (hRank : ∀ j, j ≠ ref → ∀ q,
      Module.finrank ℂ (E j q) ≤ Module.finrank ℂ (E ref q))
    (j : J) (q : Q) (href : E ref q = ⊥) : E j q = ⊥ := by
  by_cases hj : j = ref
  · simpa [hj] using href
  · have h := hRank j hj q
    rw [href, finrank_bot] at h
    rw [← finrank_eq_zero]
    omega

/-- The same pointwise premise aggregates over every finite set of occurring
labels.  This is the exact finite-sum step needed before a total-rank caller. -/
theorem sum_finrank_le_reference
    (ref : J) (E : J → Q → Submodule ℂ V)
    (hRank : ∀ j, j ≠ ref → ∀ q,
      Module.finrank ℂ (E j q) ≤ Module.finrank ℂ (E ref q))
    (j : J) (F : Finset Q) :
    ∑ q ∈ F, Module.finrank ℂ (E j q) ≤
      ∑ q ∈ F, Module.finrank ℂ (E ref q) := by
  by_cases hj : j = ref
  · subst j
    exact le_rfl
  · exact sum_le_sum fun q _ ↦ hRank j hj q

/-- Vanishing of every reference support in a finite label set transfers to
every source support in that same set. -/
theorem finite_support_to_reference
    [FiniteDimensional ℂ V]
    (ref : J) (E : J → Q → Submodule ℂ V)
    (hRank : ∀ j, j ≠ ref → ∀ q,
      Module.finrank ℂ (E j q) ≤ Module.finrank ℂ (E ref q))
    (j : J) (F : Finset Q) (href : ∀ q ∈ F, E ref q = ⊥) :
    ∀ q ∈ F, E j q = ⊥ := by
  intro q hq
  exact support_to_reference ref E hRank j q (href q hq)

/-- The one-sided premise is strictly weaker than equality: this concrete
one-dimensional example satisfies `finrank bot ≤ finrank top`, but not the
reverse equality. -/
example :
    Module.finrank ℂ (⊥ : Submodule ℂ (Fin 1 → ℂ)) ≤
        Module.finrank ℂ (⊤ : Submodule ℂ (Fin 1 → ℂ)) ∧
      Module.finrank ℂ (⊥ : Submodule ℂ (Fin 1 → ℂ)) ≠
        Module.finrank ℂ (⊤ : Submodule ℂ (Fin 1 → ℂ)) := by
  simp

end RHMathRun112ReferenceRank

#print axioms RHMathRun112ReferenceRank.support_to_reference
#print axioms RHMathRun112ReferenceRank.sum_finrank_le_reference
#print axioms RHMathRun112ReferenceRank.finite_support_to_reference
