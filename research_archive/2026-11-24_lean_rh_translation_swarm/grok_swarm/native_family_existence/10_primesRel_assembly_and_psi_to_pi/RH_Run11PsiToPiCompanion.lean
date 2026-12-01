/-
  RH_Run11PsiToPiCompanion.lean — grok_swarm/native_family_existence/11_primesRel_assembly_and_psi_to_pi
  Upstream: leanprover-community/riemann-hypothesis @ 40e56bab026552e089d7afcfeff08d2defb9c005 (Mathlib 0df444a).
  Every statement below is copied from the upstream source (binders, hypotheses and conclusion unchanged)
  and closed only by the upstream constant. No sorry/admit, no new axioms, no added hypotheses.
  Elaborated against the 486 pinned-source modules compiled into /workspace/nfe_lean_out (see VALIDATION_LOG).
-/
import Development.AbelianVarietyTheory.Proofs.GlobalInterpolation.PrimesInProgressionsRelativeErrorStatement

open Complex DirichletCharacter ArithmeticFunction GlobalTheory.Lin GlobalTheory.Lin.PsiToPi
open Formalism.HermitianLattices.GL2PrimeSums (Li Emain)
open scoped Classical  -- as in the upstream files (decidability of the filter predicates)

/-! ## 1. The target predicate, unfolded (ZerosDisc.lean:35) -/
example : GlobalTheory.Lin.PrimesRel ↔
  ∃ c₁ c₂ c₃ CA cS : ℝ, 0 < c₁ ∧ c₁ ≤ 1 / 8 ∧ 0 < c₂ ∧ 0 < c₃ ∧ 0 < CA ∧ 0 < cS ∧ ∀ (M : ℕ) [NeZero M], 3 ≤ M →
    (∀ (χ χ' : DirichletCharacter ℂ M) (β β' : ℝ), IsExc c₁ χ β → IsExc c₁ χ' β' → χ = χ' ∧ β = β') ∧
    (∀ (χ : DirichletCharacter ℂ M) (β : ℝ), IsExc c₁ χ β → cS / ((M : ℝ) ^ 2 * Real.log M) ≤ 1 - β) ∧
    ∀ (b : ℕ) (θ : ℤ) (β : ℝ), Nat.Coprime b M → ExcData c₁ M b θ β →
      ∀ X : ℝ, (M : ℝ) ^ c₂ ≤ X →
        |(M.totient : ℝ) * (((Finset.Icc 1 ⌊X⌋₊).filter (fun p => p.Prime ∧ p ≡ b [MOD M])).card : ℝ) - Emain θ β X| ≤
          CA * (Real.exp (-c₃ * Real.log X / Real.log M) + Real.exp (-Real.sqrt (c₃ * Real.log X))) * Emain θ β X :=
  Iff.rfl

example : GlobalTheory.Lin.PrimesRel := GlobalTheory.Lin.primesRel_holds

/-! ## 2. Sign lemma used in the assembly (PrimesInProgressionsRelativeError.lean:11) -/
example {M : ℕ} [NeZero M] (χ : DirichletCharacter ℂ M) (h : χ ^ 2 = 1) (b : ℕ)
    (hb : Nat.Coprime b M) (θ : ℤ) (hθ : χ (b : ZMod M) = (θ : ℂ)) : θ = 1 ∨ θ = -1 :=
  GlobalTheory.Lin.sign_of_sq_eq_one χ h b hb θ hθ

/-! ## 3. T-3: psi-relative-error ⇒ pi-relative-error (PrimeCountRelativeErrorOfPsiRelativeError.lean:309) -/
example : ∀ c₂ c₃ C cS : ℝ, 0 < c₂ → 0 < c₃ → 0 < C → 0 < cS → ∃ c₂' c₃' C' : ℝ, 0 < c₂' ∧ 0 < c₃' ∧ 0 < C' ∧
    ∀ (B φ β : ℝ) (θ : ℤ) (P : ℕ → Prop), 3 ≤ B → 1 ≤ φ → φ ≤ B →
    (θ = 0 ∨ ((θ = 1 ∨ θ = -1) ∧ 7 / 8 ≤ β ∧ cS / B ^ 3 ≤ 1 - β)) →
    (∀ u : ℝ, B ^ c₂ ≤ u → |φ * (∑ n ∈ (Finset.Icc 1 ⌊u⌋₊).filter P, Λ n) - (u - θ * (u ^ β / β))| ≤
        C * (Real.exp (-c₃ * Real.log u / Real.log B) + Real.exp (-Real.sqrt (c₃ * Real.log u))) * (u - θ * (u ^ β / β))) →
    ∀ X : ℝ, B ^ c₂' ≤ X →
      |φ * (((Finset.Icc 1 ⌊X⌋₊).filter (fun p => p.Prime ∧ P p)).card : ℝ) - Emain θ β X| ≤
        C' * (Real.exp (-c₃' * Real.log X / Real.log B) + Real.exp (-Real.sqrt (c₃' * Real.log X))) * Emain θ β X :=
  GlobalTheory.Lin.pi_rel_of_psi_rel

/-! ## 4. The shared mechanism lemmas of T-3, exact upstream statements -/
-- partial summation of the prime-log weights against 1/log (l.95)
example (P : ℕ → Prop) {Y X : ℝ} (hY : 1 < Y) (hYX : Y ≤ X) :
    cnt P X - cnt P Y = (∑ k ∈ Finset.Icc 0 ⌊X⌋₊, wt P k) / Real.log X - (∑ k ∈ Finset.Icc 0 ⌊Y⌋₊, wt P k) / Real.log Y +
      ∫ t in Y..X, 1 / (t * Real.log t ^ 2) * ∑ k ∈ Finset.Icc 0 ⌊t⌋₊, wt P k :=
  abel P hY hYX
-- the same partial summation applied to the main term (l.73)
example (θ : ℤ) {β Y X : ℝ} (hβ : 0 < β) (hY : 1 < Y) (hYX : Y ≤ X) :
    ∫ t in Y..X, 1 / (t * Real.log t ^ 2) * mainPsi θ β t =
      (Emain θ β X - mainPsi θ β X / Real.log X) - (Emain θ β Y - mainPsi θ β Y / Real.log Y) :=
  integral_main θ hβ hY hYX
-- relative error transfers through the positive kernel (l.116)
example (P : ℕ → Prop) (θ : ℤ) {β φ ρ Y X : ℝ} (hβ : 0 < β) (hY : 1 < Y) (hYX : Y ≤ X)
    (h : ∀ u ∈ Set.Icc Y X, |φ * (∑ k ∈ Finset.Icc 0 ⌊u⌋₊, wt P k) - mainPsi θ β u| ≤ ρ * mainPsi θ β u) :
    |φ * (cnt P X - cnt P Y) - (Emain θ β X - Emain θ β Y)| ≤
      ρ * (Emain θ β X - Emain θ β Y + 2 * (mainPsi θ β Y / Real.log Y)) :=
  core P θ hβ hY hYX h
-- psi vs theta (prime powers) (l.147)
example (P : ℕ → Prop) {u : ℝ} (hu : 1 ≤ u) :
    |(∑ n ∈ (Finset.Icc 1 ⌊u⌋₊).filter P, Λ n) - ∑ k ∈ Finset.Icc 0 ⌊u⌋₊, wt P k| ≤ 2 * √u * Real.log u :=
  psi_sub_wt P hu
-- main term is ≍ u, including the Siegel-zero subtraction (l.158)
example {θ : ℤ} {β δ u : ℝ} (hθ : θ = 0 ∨ θ = 1 ∨ θ = -1) (hβ : 7 / 8 ≤ β) (hδ : 0 < δ) (hδβ : δ ≤ 1 - β)
    (hu : 1 ≤ u) (hl : 4 ≤ Real.log u) : δ * u ≤ mainPsi θ β u ∧ mainPsi θ β u ≤ 3 * u :=
  main_bounds hθ hβ hδ hδβ hu hl
-- one dyadic-in-the-exponent step [s^8, s^16] (l.215)
example (P : ℕ → Prop) {θ : ℤ} {β δ φ B ρ s : ℝ} (hθ : θ = 0 ∨ θ = 1 ∨ θ = -1) (hβ : 7 / 8 ≤ β) (hδ : 0 < δ)
    (hδβ : δ ≤ 1 - β) (hB : 3 ≤ B) (hφ : 0 ≤ φ) (hφB : φ ≤ B) (hρ : 0 ≤ ρ) (hs : 64 * B ≤ δ * s)
    (h : ∀ u ∈ Set.Icc (s ^ 8) (s ^ 16),
      |φ * (∑ n ∈ (Finset.Icc 1 ⌊u⌋₊).filter P, Λ n) - mainPsi θ β u| ≤ ρ * mainPsi θ β u) :
    0 ≤ Emain θ β (s ^ 16) ∧
      |φ * cnt P (s ^ 16) - Emain θ β (s ^ 16)| ≤ (3 * ρ + 4 / s) * Emain θ β (s ^ 16) :=
  step P hθ hβ hδ hδβ hB hφ hφB hρ hs h

/-! ## 5. Negative controls: the mechanism lemmas do NOT go through with a dropped hypothesis -/
-- main_bounds without the lower-size hypothesis `4 ≤ log u` cannot be closed by the upstream lemma
set_option linter.unusedVariables false in
example {θ : ℤ} {β δ u : ℝ} (hθ : θ = 0 ∨ θ = 1 ∨ θ = -1) (hβ : 7 / 8 ≤ β) (hδ : 0 < δ) (hδβ : δ ≤ 1 - β)
    (hu : 1 ≤ u) : True := by
  fail_if_success exact (main_bounds hθ hβ hδ hδβ hu : δ * u ≤ mainPsi θ β u ∧ mainPsi θ β u ≤ 3 * u)
  trivial
-- and it is genuinely false there: θ = 1, β = 7/8, u = 1 gives mainPsi = 1 - 8/7 < 0 < δ·u
example : mainPsi 1 (7 / 8) 1 < 0 := by
  unfold mainPsi; norm_num

/-! ## 6. Axiom audit (actually executed; output recorded in VALIDATION_LOG) -/
#print axioms GlobalTheory.Lin.primesRel_holds
#print axioms GlobalTheory.Lin.sign_of_sq_eq_one
#print axioms GlobalTheory.Lin.pi_rel_of_psi_rel
#print axioms GlobalTheory.T.primeCount_relative_error_of_psi_relative_error
#print axioms GlobalTheory.T.exceptionalDirichletZero_unique_zeroFreeRegion
#print axioms GlobalTheory.Lin.PsiToPi.step
#print axioms GlobalTheory.Lin.PsiToPi.core
#print axioms GlobalTheory.Lin.PsiToPi.abel
#print axioms GlobalTheory.Lin.PsiToPi.main_bounds
#print axioms GlobalTheory.Lin.PsiToPi.psi_sub_wt
