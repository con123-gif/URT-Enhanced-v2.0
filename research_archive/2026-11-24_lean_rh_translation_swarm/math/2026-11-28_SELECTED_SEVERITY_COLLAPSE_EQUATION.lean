import New.Data.Different
import Lean

/-!
# Mathematics lane — selected severity collapses the tail obstruction

28 November 2026. Compact source pin
`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0,
Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.

Acceleration RUN103 (`c480abc959b1ec0c80567fec0d5f6c7340aaab79`)
isolates a nonnegative selected-record severity. Failure has severity at
least one, while the retained native moment estimate gives the scalar cap

  `36 * k^800 * exp (-3 * k^(4*eps))`.

This file proves that cap tends to zero for every `eps>0`, and proves the
finite-block quantifier bridge: pointwise eventual caps yield one common
cutoff after which no prime in the block fails. Thus the rotating-failure
counterexample from the preceding tail equation is impossible on this
selected-record route. The file does not prove the native severity bound or
selected-record existence; those are exact retained premises.
-/

set_option debug.skipKernelTC false
set_option Elab.async false

open Filter Real Finset

namespace RHMathSelectedSeverity

noncomputable def nativeCap (eps : ℝ) (k : ℕ) : ℝ :=
  36 * ((k : ℝ)^800 * exp (-3 * (k : ℝ)^(4*eps)))

theorem rpow_reparameterization (eps : ℝ) (heps : 0 < eps) (k : ℕ) :
    (((k : ℝ) ^ (4*eps)) ^ (200/eps)) = (k : ℝ)^800 := by
  rw [← Real.rpow_mul (by positivity)]
  have h : (4*eps)*(200/eps) = (800 : ℝ) := by
    field_simp [heps.ne']
    ring
  rw [h]
  exact Real.rpow_natCast (k : ℝ) 800

theorem nativeCap_tendsto_zero (eps : ℝ) (heps : 0 < eps) :
    Tendsto (nativeCap eps) atTop (nhds 0) := by
  have hpow : 0 < 4*eps := by positivity
  have hy : Tendsto (fun k : ℕ => (k : ℝ) ^ (4*eps)) atTop atTop :=
    (tendsto_rpow_atTop hpow).comp tendsto_natCast_atTop_atTop
  have hbase : Tendsto (fun y : ℝ => y ^ (200/eps) * exp (-3*y))
      atTop (nhds 0) := by
    simpa only [neg_mul] using
      tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero (200/eps) 3 (by norm_num)
  have hz := hbase.comp hy
  have hc : Tendsto (fun k : ℕ =>
      36 * ((((k : ℝ) ^ (4*eps)) ^ (200/eps)) *
        exp (-3*((k : ℝ) ^ (4*eps))))) atTop (nhds 0) :=
    by simpa only [Function.comp_apply, mul_zero] using hz.const_mul (36 : ℝ)
  change Tendsto (fun k : ℕ =>
    36 * ((k : ℝ)^800 * exp (-3 * (k : ℝ)^(4*eps)))) atTop (nhds 0)
  simpa only [rpow_reparameterization eps heps] using hc

theorem nativeCap_eventually_lt_one (eps : ℝ) (heps : 0 < eps) :
    ∀ᶠ k : ℕ in atTop, nativeCap eps k < 1 :=
  (nativeCap_tendsto_zero eps heps).eventually_lt_const zero_lt_one

theorem finite_common_cutoff {ι : Type*} [DecidableEq ι]
    (C : Finset ι) (P : ι → ℕ → Prop)
    (h : ∀ p ∈ C, ∀ᶠ k : ℕ in atTop, P p k) :
    ∀ᶠ k : ℕ in atTop, ∀ p ∈ C, P p k := by
  classical
  induction C using Finset.induction_on with
  | empty => simp
  | @insert p C hp ih =>
      have hp' := h p (Finset.mem_insert_self p C)
      have hC := ih (fun q hq => h q (Finset.mem_insert_of_mem hq))
      filter_upwards [hp', hC] with k hpk hCk
      intro q hq
      rcases Finset.mem_insert.mp hq with rfl | hq
      · exact hpk
      · exact hCk q hq

/-- Exact finite-block consequence of the RUN103 interface. -/
theorem eventually_no_selected_failure {ι : Type*} [DecidableEq ι]
    (C : Finset ι) (eps : ι → ℝ) (severity : ι → ℕ → ℝ)
    (fail : ι → ℕ → Prop)
    (heps : ∀ p ∈ C, 0 < eps p)
    (hbound : ∀ p ∈ C, ∀ᶠ k : ℕ in atTop,
      severity p k ≤ nativeCap (eps p) k)
    (hsep : ∀ p ∈ C, ∀ k, fail p k → 1 ≤ severity p k) :
    ∀ᶠ k : ℕ in atTop, ∀ p ∈ C, ¬ fail p k := by
  apply finite_common_cutoff C (fun p k => ¬ fail p k)
  intro p hp
  filter_upwards [hbound p hp, nativeCap_eventually_lt_one (eps p) (heps p hp)]
    with k hsk hcap
  intro hfail
  exact (not_le_of_gt (hsk.trans_lt hcap)) (hsep p hp k hfail)

theorem eventual_failure_mass_zero {ι : Type*} [DecidableEq ι]
    (C : Finset ι) (w : ι → ℝ) (fail : ι → ℕ → Prop)
    [DecidablePred fun z : ι × ℕ => fail z.1 z.2]
    (h : ∀ᶠ k : ℕ in atTop, ∀ p ∈ C, ¬ fail p k) :
    ∀ᶠ k : ℕ in atTop,
      (∑ p ∈ C, if fail p k then w p else 0) = 0 := by
  filter_upwards [h] with k hk
  apply Finset.sum_eq_zero
  intro p hp
  simp [hk p hp]

end RHMathSelectedSeverity

#print axioms RHMathSelectedSeverity.rpow_reparameterization
#print axioms RHMathSelectedSeverity.nativeCap_tendsto_zero
#print axioms RHMathSelectedSeverity.nativeCap_eventually_lt_one
#print axioms RHMathSelectedSeverity.finite_common_cutoff
#print axioms RHMathSelectedSeverity.eventually_no_selected_failure
#print axioms RHMathSelectedSeverity.eventual_failure_mass_zero

open Lean in
run_cmd do
  for n in #[``RHMathSelectedSeverity.rpow_reparameterization,
      ``RHMathSelectedSeverity.nativeCap_tendsto_zero,
      ``RHMathSelectedSeverity.nativeCap_eventually_lt_one,
      ``RHMathSelectedSeverity.finite_common_cutoff,
      ``RHMathSelectedSeverity.eventually_no_selected_failure,
      ``RHMathSelectedSeverity.eventual_failure_mass_zero] do
    let axs ← collectAxioms n
    unless axs.all (fun a =>
        #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
      throwError "SELECTED_SEVERITY_COLLAPSE unexpected axiom {n}: {axs}"
  logInfo "SELECTED_SEVERITY_COLLAPSE_AXIOMS_OK"

