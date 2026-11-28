import Mathlib

/-!
Exact scalar kernel for the conditional full-rank C route.

This file proves only the algebraic cancellation after the two signed height
bounds have supplied the full-rank C inequality.  It does not prove the
full-rank orbit-span/index premises, the native caller, the star theorem, or RH.
-/

set_option debug.skipKernelTC false
set_option Elab.async false

namespace RHMathRun114FullRank

/-- Exact cancellation for the live near-rank C interface.  This is the
rank-deficit-sensitive equation; the full-rank identity below is its `n=d`
specialization. -/
theorem near_rank_cancellation_equation
    (d n H L m R δ : ℝ) :
    d * (H - 3 * L) - (n * (H - m * R + L) + 2 * δ) =
      n * (m * R) - ((3 * d + n) * L + 2 * δ - (d - n) * H) := by
  ring

/-- The original near-rank C inequality is exactly the weighted remainder
inequality recorded in the latest live orbit-lattice budget. -/
theorem near_rank_C_iff
    {d n H L m R δ : ℝ} :
    d * (H - 3 * L) ≤ n * (H - m * R + L) + 2 * δ ↔
      n * (m * R) ≤ (3 * d + n) * L + 2 * δ - (d - n) * H := by
  constructor <;> intro h <;> linarith

/-- If `n≤d` and the retained crude supplier gives `-H≤E`, only the rank
deficit `d-n` pays that absolute-height cost. -/
theorem near_rank_remainder_bound
    {d n H L m R δ E : ℝ}
    (hnd : n ≤ d)
    (hC : d * (H - 3 * L) ≤ n * (H - m * R + L) + 2 * δ)
    (hH : -H ≤ E) :
    n * (m * R) ≤ (3 * d + n) * L + 2 * δ + (d - n) * E := by
  have hrem := near_rank_C_iff.mp hC
  have hdef : (d - n) * (-H) ≤ (d - n) * E :=
    mul_le_mul_of_nonneg_left hH (sub_nonneg.mpr hnd)
  nlinarith only [hrem, hdef]

/-- Exact scalar endpoint for the current prime-selective index budget. -/
theorem near_rank_star_of_budget
    {d n H L m R δ E S : ℝ}
    (hn : 0 < n)
    (hnd : n ≤ d)
    (hC : d * (H - 3 * L) ≤ n * (H - m * R + L) + 2 * δ)
    (hH : -H ≤ E)
    (hbudget : (3 * d + n) * L + 2 * δ + (d - n) * E ≤ n * S) :
    m * R ≤ S := by
  exact le_of_mul_le_mul_left
    ((near_rank_remainder_bound hnd hC hH).trans hbudget) hn

/-- The decisive equation: the common absolute height cancels before any
inequality manipulation or norm estimate. -/
theorem cancellation_equation
    (d H L m R δ : ℝ) :
    d * (H - 2 * L) - (d * (H - m * R + L) + 2 * δ) =
      d * (m * R - 3 * L) - 2 * δ := by
  ring

/-- The full-rank C inequality is exactly the remaining-remainder inequality.
No sign hypothesis on H, L, R, or δ is needed. -/
theorem full_rank_C_iff
    {d H L m R δ : ℝ} :
    d * (H - 2 * L) ≤ d * (H - m * R + L) + 2 * δ ↔
      d * (m * R) ≤ d * (3 * L) + 2 * δ := by
  constructor <;> intro h <;> linarith

/-- Negative control: at rank zero the C inequality is vacuous and does not
control the remainder.  This certifies that the positive-rank premise used
below cannot be silently dropped. -/
theorem zero_rank_no_remainder_control :
    ∃ H L m R δ : ℝ,
      0 * (H - 2 * L) ≤ 0 * (H - m * R + L) + 2 * δ ∧
      ¬(m * R ≤ 3 * L + 2 * δ) := by
  refine ⟨0, 0, 1, 1, 0, ?_⟩
  norm_num

/-- Once the row dimension is positive and the full-rank index cost is at most
c*d*B, the rank term divides out without an absolute-height estimate. -/
theorem full_rank_remainder_bound
    {d H L m R δ c B : ℝ}
    (hd : 0 < d)
    (hC : d * (H - 2 * L) ≤ d * (H - m * R + L) + 2 * δ)
    (hδ : δ ≤ c * d * B) :
    m * R ≤ 3 * L + 2 * c * B := by
  have hrem : d * (m * R) ≤ d * (3 * L) + 2 * δ :=
    full_rank_C_iff.mp hC
  have h : d * (m * R) ≤ d * (3 * L + 2 * c * B) := by
    nlinarith [hrem, hδ]
  exact le_of_mul_le_mul_left h hd

/-- Exact final scalar interface used by the conditional full-rank star route. -/
theorem full_rank_star_of_scale
    {d H L m R δ c B S : ℝ}
    (hd : 0 < d)
    (hC : d * (H - 2 * L) ≤ d * (H - m * R + L) + 2 * δ)
    (hδ : δ ≤ c * d * B)
    (hscale : 3 * L + 2 * c * B ≤ S) :
    m * R ≤ S :=
  (full_rank_remainder_bound hd hC hδ).trans hscale

end RHMathRun114FullRank

#print axioms RHMathRun114FullRank.cancellation_equation
#print axioms RHMathRun114FullRank.near_rank_cancellation_equation
#print axioms RHMathRun114FullRank.near_rank_C_iff
#print axioms RHMathRun114FullRank.near_rank_remainder_bound
#print axioms RHMathRun114FullRank.near_rank_star_of_budget
#print axioms RHMathRun114FullRank.full_rank_C_iff
#print axioms RHMathRun114FullRank.zero_rank_no_remainder_control
#print axioms RHMathRun114FullRank.full_rank_remainder_bound
#print axioms RHMathRun114FullRank.full_rank_star_of_scale
