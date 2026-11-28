import Mathlib

/-!
Independent scalar/quantifier certificate for the all-record native-energy
collapse.  This file does not import the compact RH development and therefore
does not certify its unresolved arithmetic suppliers.
-/

set_option debug.skipKernelTC false
set_option Elab.async false

namespace RHMathAllRecordEnergy

/-- The reserve inequality used in `Data.run101_energy_with_reserve`.
Here `u = b⁻⁴`, `v = f/(N-1)`, and `eta = weakEta`. -/
theorem reserve_dominates_moment {u v eta : ℝ}
    (hu : 0 ≤ u) (hv : 0 ≤ v)
    (hsmall : 5 * u + v ≤ eta / 2) :
    9 * u ≤ 2 * (eta - (5 * u + v)) := by
  linarith

/-- Monotonicity converts the retained moment coefficient into the larger
RUN100 reserve without changing the record or the main energy. -/
theorem energy_mono {E M kappa zeta : ℝ}
    (hM : 0 ≤ M) (hk : kappa ≤ zeta)
    (hE : E ≤ (1 + kappa) * M) :
    E ≤ (1 + zeta) * M := by
  have hcoeff : 1 + kappa ≤ 1 + zeta := by linarith
  exact hE.trans (mul_le_mul_of_nonneg_right hcoeff hM)

/-- Exact cancellation must be performed before any norm or estimate. -/
theorem cancel_budget {f a B m H : ℝ}
    (ha : a ≠ 0) (hm : m ≠ 0) (hH : H ≠ 0) :
    B ^ 2 * (f * a * B ^ 3) / m / a / H =
      f * B ^ 5 / (m * H) := by
  field_simp [ha, hm, hH]

/-- Abstract exact quantifier bridge used by the compact RUN102 candidate:
an energy estimate for every record, on the same record, removes every
selection/count premise from this branch. -/
theorem all_record_collapse {Record : Type*} {Goal : Prop}
    (Energy Star : Record → Prop)
    (nativeEnergy : ∀ D, Energy D)
    (energyToStar : ∀ D, Energy D → Star D)
    (endpoint : (∀ D, Star D) → Goal) : Goal := by
  exact endpoint fun D => energyToStar D (nativeEnergy D)

/-- A merely selected record cannot justify the all-record bridge. -/
theorem selected_record_negative_control :
    (∃ d : Bool, d = true) ∧ ¬ (∀ d : Bool, d = true) := by
  constructor
  · exact ⟨true, rfl⟩
  · intro h
    simpa using h false

end RHMathAllRecordEnergy

#print axioms RHMathAllRecordEnergy.reserve_dominates_moment
#print axioms RHMathAllRecordEnergy.energy_mono
#print axioms RHMathAllRecordEnergy.cancel_budget
#print axioms RHMathAllRecordEnergy.all_record_collapse
#print axioms RHMathAllRecordEnergy.selected_record_negative_control
