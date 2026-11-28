import New.Data.Different
import Lean

/-!
# Mathematics lane — tail failure mass equation

28 November 2026.  Compact source pin
`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`, Lean 4.35.0,
Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.

This file isolates the quantifier bridge needed after the fixed-class
budget-failure reduction.  A prime is bad for the complete RUN98 predicate
only when it has failures arbitrarily far out in the quartic scale.  A bound
at each individual scale does not control that limsup set.  The finite
weighted union equation below shows the exact sufficient replacement: the
tail sum of nonnegative scale-failure masses must have a strict deficit.

The theorem is deliberately independent of the analytic definition of the
per-scale failure predicate.  It may be instantiated only after a native
supplier produces that predicate and a nonnegative failure majorant.  The
signed canonical cost of audit `a94c86d6d` is not such a majorant without an
additional one-sided separation/floor argument.
-/

set_option debug.skipKernelTC false
set_option Elab.async false

open Finset

namespace RHMathTailFailureMass

noncomputable def failureMass {ι : Type*} [DecidableEq ι]
    (C : Finset ι) (w : ι → ℝ) (fail : ι → ℕ → Prop)
    [DecidablePred fun z : ι × ℕ => fail z.1 z.2] (k : ℕ) : ℝ :=
  ∑ p ∈ C, if fail p k then w p else 0

/-- A finite weighted union bound with the scale chosen separately for each
bad prime.  Repeated chosen scales are counted only once on the right. -/
theorem bad_mass_le_selected_failures {ι : Type*} [DecidableEq ι]
    (C B : Finset ι) (w : ι → ℝ) (fail : ι → ℕ → Prop)
    [DecidablePred fun z : ι × ℕ => fail z.1 z.2]
    (sel : ι → ℕ) (hBC : B ⊆ C)
    (hw : ∀ p ∈ C, 0 ≤ w p)
    (hsel : ∀ p ∈ B, fail p (sel p)) :
    (∑ p ∈ B, w p) ≤
      ∑ k ∈ B.image sel, failureMass C w fail k := by
  classical
  let T := B.image sel
  have hone : ∀ p ∈ B, w p ≤
      ∑ k ∈ T, (if fail p k then w p else 0) := by
    intro p hp
    have hpC : p ∈ C := hBC hp
    have hmem : sel p ∈ T := Finset.mem_image.mpr ⟨p, hp, rfl⟩
    have hnonneg : ∀ k ∈ T, 0 ≤ (if fail p k then w p else 0) := by
      intro k hk
      split <;> simp_all [hw p hpC]
    calc
      w p = (if fail p (sel p) then w p else 0) := by simp [hsel p hp]
      _ ≤ ∑ k ∈ T, (if fail p k then w p else 0) :=
        Finset.single_le_sum hnonneg hmem
  calc
    (∑ p ∈ B, w p) ≤
        ∑ p ∈ B, ∑ k ∈ T, (if fail p k then w p else 0) :=
      Finset.sum_le_sum fun p hp => hone p hp
    _ ≤ ∑ p ∈ C, ∑ k ∈ T, (if fail p k then w p else 0) := by
      apply Finset.sum_le_sum_of_subset_of_nonneg hBC
      intro p hpC hpB
      exact Finset.sum_nonneg fun k hk => by
        split <;> simp_all [hw p hpC]
    _ = ∑ k ∈ T, failureMass C w fail k := by
      unfold failureMass
      exact Finset.sum_comm

/-- If every complete-bad prime fails again beyond every cutoff and every
finite collection of scale-failure masses beyond `K` is bounded by `T`, then
the whole complete-bad mass is bounded by `T`.  This is the finite-prime
form of the weighted first Borel--Cantelli/union estimate and needs no
measure-theoretic completion. -/
theorem bad_mass_le_tail {ι : Type*} [DecidableEq ι]
    (C B : Finset ι) (w : ι → ℝ) (fail : ι → ℕ → Prop)
    [DecidablePred fun z : ι × ℕ => fail z.1 z.2]
    (K : ℕ) (T : ℝ) (hBC : B ⊆ C)
    (hw : ∀ p ∈ C, 0 ≤ w p)
    (hrec : ∀ p ∈ B, ∃ k, K ≤ k ∧ fail p k)
    (htail : ∀ s : Finset ℕ, (∀ k ∈ s, K ≤ k) →
      (∑ k ∈ s, failureMass C w fail k) ≤ T) :
    (∑ p ∈ B, w p) ≤ T := by
  classical
  let sel : ι → ℕ := fun p =>
    if hp : p ∈ B then Classical.choose (hrec p hp) else K
  have hsel : ∀ p ∈ B, fail p (sel p) := by
    intro p hp
    simp only [sel, dite_eq_left hp]
    exact (Classical.choose_spec (hrec p hp)).2
  have hselK : ∀ p ∈ B, K ≤ sel p := by
    intro p hp
    simp only [sel, dite_eq_left hp]
    exact (Classical.choose_spec (hrec p hp)).1
  have himage : ∀ k ∈ B.image sel, K ≤ k := by
    intro k hk
    obtain ⟨p, hp, rfl⟩ := Finset.mem_image.mp hk
    exact hselK p hp
  exact (bad_mass_le_selected_failures C B w fail sel hBC hw hsel).trans
    (htail (B.image sel) himage)

/-- The exact final gap conversion used with the class mass. -/
theorem good_mass_of_tail_gap (classMass badMass T η : ℝ)
    (hbad : badMass ≤ T) (hgap : T ≤ classMass - η) :
    η ≤ classMass - badMass := by
  linarith

end RHMathTailFailureMass

#print axioms RHMathTailFailureMass.bad_mass_le_selected_failures
#print axioms RHMathTailFailureMass.bad_mass_le_tail
#print axioms RHMathTailFailureMass.good_mass_of_tail_gap

open Lean in
run_cmd do
  for n in #[``RHMathTailFailureMass.bad_mass_le_selected_failures,
      ``RHMathTailFailureMass.bad_mass_le_tail,
      ``RHMathTailFailureMass.good_mass_of_tail_gap] do
    let axs ← collectAxioms n
    unless axs.all (fun a =>
        #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
      throwError "TAIL_FAILURE_MASS unexpected axiom {n}: {axs}"
  logInfo "TAIL_FAILURE_MASS_AXIOMS_OK"
