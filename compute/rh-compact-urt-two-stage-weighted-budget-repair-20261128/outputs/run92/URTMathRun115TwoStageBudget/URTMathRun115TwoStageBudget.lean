import Mathlib

/-!
RUN115: weighted scalar-cap aggregation for the two-stage index bypass.

This file proves only the exact ordered-ring bookkeeping shared by the queued
local scalar-cap and block-index certificates.  It does not import or assert RH.
-/

namespace RHMathRun115TwoStageBudget

open scoped BigOperators

/-- Pointwise caps `J i ≤ x * K i` aggregate against nonnegative weights. -/
theorem weighted_cap_on
    {ι : Type*} (U : Finset ι) (K J w : ι → ℝ) (x B : ℝ)
    (hx : 0 ≤ x)
    (hw : ∀ i ∈ U, 0 ≤ w i)
    (hcap : ∀ i ∈ U, J i ≤ x * K i)
    (hbudget : ∑ i ∈ U, K i * w i ≤ B) :
    ∑ i ∈ U, J i * w i ≤ x * B := by
  calc
    ∑ i ∈ U, J i * w i ≤ ∑ i ∈ U, (x * K i) * w i := by
      exact Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hcap i hi) (hw i hi)
    _ = x * ∑ i ∈ U, K i * w i := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i hi
      ring
    _ ≤ x * B := mul_le_mul_of_nonneg_left hbudget hx

/-- All-finite-set form matching the finite-set premise of `Data.IndexLe`. -/
theorem weighted_cap_all
    {ι : Type*} (K J w : ι → ℝ) (x B : ℝ)
    (hx : 0 ≤ x)
    (hw : ∀ i, 0 ≤ w i)
    (hcap : ∀ i, J i ≤ x * K i)
    (hbudget : ∀ U : Finset ι, ∑ i ∈ U, K i * w i ≤ B) :
    ∀ U : Finset ι, ∑ i ∈ U, J i * w i ≤ x * B := by
  intro U
  exact weighted_cap_on U K J w x B hx
    (fun i _ => hw i) (fun i _ => hcap i) (hbudget U)

/-- If `k*x ≤ d`, a `k`-row scalar tail costs at most one additional
`d*B` block beyond a prefix cost `c*d*B`. -/
theorem two_stage_total_budget
    (prefixCost tailCost totalCost k x d c B : ℝ)
    (hB : 0 ≤ B)
    (hkx : k * x ≤ d)
    (hprefix : prefixCost ≤ c * d * B)
    (htail : tailCost ≤ k * (x * B))
    (hjoin : totalCost ≤ prefixCost + tailCost) :
    totalCost ≤ (c + 1) * d * B := by
  have htail' : tailCost ≤ d * B := by
    calc
      tailCost ≤ k * (x * B) := htail
      _ = (k * x) * B := by ring
      _ ≤ d * B := mul_le_mul_of_nonneg_right hkx hB
  calc
    totalCost ≤ prefixCost + tailCost := hjoin
    _ ≤ c * d * B + d * B := add_le_add hprefix htail'
    _ = (c + 1) * d * B := by ring

/-- Combined bridge: the primewise scalar cap feeds the two-stage index budget. -/
theorem aggregate_two_stage_budget
    {ι : Type*} (U : Finset ι) (K J w : ι → ℝ)
    (x B prefixCost tailCost totalCost k d c : ℝ)
    (hx : 0 ≤ x)
    (hB : 0 ≤ B)
    (hw : ∀ i ∈ U, 0 ≤ w i)
    (hcap : ∀ i ∈ U, J i ≤ x * K i)
    (hbudget : ∑ i ∈ U, K i * w i ≤ B)
    (hk : 0 ≤ k)
    (hkx : k * x ≤ d)
    (hprefix : prefixCost ≤ c * d * B)
    (htail_from_sum : tailCost ≤ k * (∑ i ∈ U, J i * w i))
    (hjoin : totalCost ≤ prefixCost + tailCost) :
    totalCost ≤ (c + 1) * d * B := by
  have hsum : ∑ i ∈ U, J i * w i ≤ x * B :=
    weighted_cap_on U K J w x B hx hw hcap hbudget
  have htail : tailCost ≤ k * (x * B) :=
    le_trans htail_from_sum (mul_le_mul_of_nonneg_left hsum hk)
  exact two_stage_total_budget prefixCost tailCost totalCost k x d c B
    hB hkx hprefix htail hjoin

/-- A negative weight destroys the weighted monotonicity premise. -/
theorem nonnegative_weight_is_necessary :
    let K : Unit → ℝ := fun _ => 1
    let J : Unit → ℝ := fun _ => 0
    let w : Unit → ℝ := fun _ => -1
    let U : Finset Unit := {()}
    (∀ i ∈ U, J i ≤ (1 : ℝ) * K i) ∧
      ¬ (∑ i ∈ U, J i * w i ≤ (1 : ℝ) * ∑ i ∈ U, K i * w i) := by
  norm_num

open Lean in
run_cmd do
  let decls := #[
    ``weighted_cap_on,
    ``weighted_cap_all,
    ``two_stage_total_budget,
    ``aggregate_two_stage_budget,
    ``nonnegative_weight_is_necessary]
  for d in decls do
    let .thmInfo _ ← getConstInfo d | throwError "RUN115 missing theorem {d}"
    unless (← collectAxioms d).all
        (fun a => #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
      throwError "RUN115 unexpected axiom {d}"
  let .thmInfo aggregateInfo ← getConstInfo ``aggregate_two_stage_budget |
    throwError "RUN115 missing aggregate theorem"
  let used := aggregateInfo.value.getUsedConstants
  if !used.contains ``weighted_cap_on then
    throwError "RUN115 aggregate did not retain weighted_cap_on"
  if !used.contains ``two_stage_total_budget then
    throwError "RUN115 aggregate did not retain two_stage_total_budget"
  logInfo "RUN115_TWO_STAGE_BUDGET_GUARDS_OK"

#print axioms weighted_cap_on
#print axioms weighted_cap_all
#print axioms two_stage_total_budget
#print axioms aggregate_two_stage_budget
#print axioms nonnegative_weight_is_necessary

end RHMathRun115TwoStageBudget
