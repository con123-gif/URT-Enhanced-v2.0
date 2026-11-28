import Mathlib

/-!
Generic algebraic kernel of RUN113's corrected-trace nonnegativity step.
There is no Hecke, label-rigidity, star, endpoint, or RH theorem here.
-/

set_option debug.skipKernelTC false
set_option Elab.async false

open Finset Module LinearMap

namespace RHMathRun113IdempotentTrace

variable {M I : Type*} [AddCommGroup M] [Module ℂ M]

/-- Exact cancellation before taking traces: commuting idempotents have an
idempotent product. -/
theorem mul_isIdempotentElem {A B : End ℂ M}
    (hA : IsIdempotentElem A) (hB : IsIdempotentElem B)
    (hAB : Commute A B) : IsIdempotentElem (A * B) := by
  change (A * B) * (A * B) = A * B
  calc
    (A * B) * (A * B) = A * (B * A) * B := by simp only [mul_assoc]
    _ = A * (A * B) * B := by rw [hAB.eq]
    _ = (A * A) * (B * B) := by simp only [mul_assoc]
    _ = A * B := by rw [hA.eq, hB.eq]

/-- The decisive equation: the trace of the product is exactly the complex
cast of the dimension of its range.  No adjoint or Hermitian premise occurs. -/
theorem trace_mul_eq_finrank_range {A B : End ℂ M}
    [Module.Finite ℂ M]
    (hA : IsIdempotentElem A) (hB : IsIdempotentElem B)
    (hAB : Commute A B) :
    trace ℂ M (A * B) =
      (Module.finrank ℂ (LinearMap.range (A * B)) : ℂ) := by
  exact (mul_isIdempotentElem hA hB hAB).isProj_range.trace

/-- Consequently every correction term has nonnegative real trace. -/
theorem trace_mul_re_nonneg {A B : End ℂ M}
    [Module.Finite ℂ M]
    (hA : IsIdempotentElem A) (hB : IsIdempotentElem B)
    (hAB : Commute A B) : 0 ≤ (trace ℂ M (A * B)).re := by
  rw [trace_mul_eq_finrank_range hA hB hAB]
  simp

/-- The termwise result survives the exact finite aggregation used by RUN113. -/
theorem trace_sum_mul_re_nonneg (F : Finset I) (A B : I → End ℂ M)
    [Module.Finite ℂ M]
    (hA : ∀ i ∈ F, IsIdempotentElem (A i))
    (hB : ∀ i ∈ F, IsIdempotentElem (B i))
    (hAB : ∀ i ∈ F, Commute (A i) (B i)) :
    0 ≤ (trace ℂ M (∑ i ∈ F, A i * B i)).re := by
  change 0 ≤ Complex.reLm (trace ℂ M (∑ i ∈ F, A i * B i))
  simp only [map_sum]
  exact sum_nonneg fun i hi ↦ trace_mul_re_nonneg (hA i hi) (hB i hi) (hAB i hi)

end RHMathRun113IdempotentTrace

#print axioms RHMathRun113IdempotentTrace.mul_isIdempotentElem
#print axioms RHMathRun113IdempotentTrace.trace_mul_eq_finrank_range
#print axioms RHMathRun113IdempotentTrace.trace_mul_re_nonneg
#print axioms RHMathRun113IdempotentTrace.trace_sum_mul_re_nonneg
