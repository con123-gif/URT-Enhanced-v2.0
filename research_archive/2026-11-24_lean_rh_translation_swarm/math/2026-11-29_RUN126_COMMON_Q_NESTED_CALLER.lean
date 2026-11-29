import URTCommonQShortnessPrefixSplit
import URTRUN130ActualTailBudget
import URTNestedHybridFamily
import Lean

/-!
# MATH RUN126 — exact same-q caller for the nested hybrid family

29 November 2026. Compact source pin
lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Levent Alpöge, Lucas Sernau, Claude/Anthropic collaborators and
Cornelius Lytollis (@con123-gif), assisted by ChatGPT/Codex (GPT-6 base;
the serving variant is not exposed).

Fresh inputs: mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 7cf933971cff3eb7d48a6923e7741ccce16db415,
obligations 20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a, and all five mandatory
lightning checkpoints. Verified native endpoint 46167991747 is preserved.

## Dynamic least-resistance deduction

RUN125's source margin has already propagated into integration RUN130:
`urt_integral_selected_tail_budget` supplies the honest enlarged tail cost
`k*(x*budget)`. Audit a55e1e28 rules out the tempting smaller level-prime
budget. Therefore do not rescan exponent or scalar-cap branches. The first
unclaimed junction is to feed the *same* rational q and the *same* normalized
short set S into the marked prefix, actual tail, and nested-basis consumer.

For T a finite set of translations, write

  R(T,S) = { q P_s(phi) | s in T, phi in S }.

If t is contained in u then R(t,S) is contained in R(u,S). Membership in
R(t,S) transports to the existing marked prefix because S is a subset of
the integral ramified columns. Membership in R(u,S) is destructed once into
the very same s, phi and q, so RUN130 applies without a second normalization.
The abstract nested-basis theorem then chooses a basis of the prefix span and
extends it inside the total span. Its exact algebra gives k*x <= rowDim.

The prefix coefficient is not guessed: c=(#t*columnDim)/rowDim, so
c*rowDim*budget is definitionally the existing marked-prefix charge, using
the explicit positive-row-dimension premise. The only mathematical premises
left are the two displayed rank bounds. No rank hypothesis is weakened or
silently discharged, and no old terminal is retired.

Executed exact integer regression (not Lean): for 1<=d<=80, 1<=x<=20,
n0<=n<=d and n0>=(1-1/x)d, all 26,922,000 tested choices of B and prefix
cost satisfy (n-n0)*x<=d and P+(n-n0)*x*B<=P+d*B. A negative control found
1,302,470 states with the prefix-rank premise dropped and k*x>d.

This file is PREPARED, NOT KERNEL REPLAYED: no local `lean` or `lake` binary
was available. The three import names are staging aliases for the exact
archived files COMMON_Q_SHORTNESS_PREFIX_SPLIT, RUN130_ACTUAL_TAIL_BUDGET,
and URT_NESTED_HYBRID_FAMILY. Do not report PASS until an authenticated
replay checks diagnostics, dependency guards and axioms.

RESUME HERE: stage the three pinned inputs plus this file in one authenticated
workspace and replay the selected theorem. On success, the single next
mathematical action is to prove the two rank hypotheses for these exact
nested sets R(t,S) subset R(u,S); do not revisit the now-composed q/exponent/
tail-budget branches and do not claim RH closure.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset Real Submodule Module LevelPlaces.LevelForm

/-- The exact family conclusion, with the marked prefix charged once and the
RUN130 scalar tail charged only for the extending vectors. -/
def Data.URTCommonQNestedResult {P} (D : Data P) (t : Finset D.G) : Prop :=
  ∃ n, ∃ y : Fin n → D.rows, LinearIndependent ℂ y ∧
    (1-4/D.b^2)*D.rowDim ≤ n ∧
    (∃ δ ≤
      (((((#t * finrank ℂ D.Column : ℕ) : ℝ) / D.rowDim) + 1) *
        D.rowDim * D.budget), D.IndexLe y δ) ∧
    ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤
      exp (n*(D.mainHeight-D.m*D.remainder+D.logB*D.budget))

/-- Exact adapter from one common-q witness and two nested rank bounds to the
existing hybrid family. No second q, second short set, or independent tail
family is selected. -/
lemma Data.urt_common_q_nested_family_of_witness {P} (D : Data P)
    (q : ℚ)
    (v : ∀ l [Fact l.Prime],
      ‖(q : ℂ_[l])‖ = ‖(l : ℂ_[l])‖ ^
        (⌊D.allowedLoss l - ite (l ∈ D.nonsplitPrimes) (D.gain l) 0⌋ : ℤ))
    (S : Set D.ramifiedColumns) (hS : S ⊆ D.integralRamified)
    (hsize : ∀ φ ∈ S, ∀ s σ,
      (D.Θ 1 (((q : ℂ) • D.projectedPoincare s) φ)).normSqAt σ ≤
        exp (D.mainHeight-D.m*D.remainder+D.logB*D.budget))
    (t u : Finset D.G) (htu : t ⊆ u)
    (hrow : (0 : ℝ) < D.rowDim)
    (prefixRank : (1-1/D.x)*D.rowDim ≤ finrank ℂ (span ℂ
      (Set.image2 (fun s φ ↦ ((q : ℂ) • D.projectedPoincare s) φ) t S)))
    (totalRank : (1-4/D.b^2)*D.rowDim ≤ finrank ℂ (span ℂ
      (Set.image2 (fun s φ ↦ ((q : ℂ) • D.projectedPoincare s) φ) u S))) :
    D.URTCommonQNestedResult t := by
  classical
  let B := fun s φ ↦ ((q : ℂ) • D.projectedPoincare s) φ
  let Y : Set D.rows := Set.image2 B t S
  let Z : Set D.rows := Set.image2 B u S
  let c : ℝ := ((#t * finrank ℂ D.Column : ℕ) : ℝ) / D.rowDim
  have inc : Y ⊆ Z := by
    rintro z ⟨s, hs, φ, hφ, rfl⟩
    exact ⟨s, htu hs, φ, hφ, rfl⟩
  have size : ∀ z ∈ Z, ∀ σ, (D.Θ 1 z).normSqAt σ ≤
      exp (D.mainHeight-D.m*D.remainder+D.logB*D.budget) := by
    rintro z ⟨s, hs, φ, hφ, rfl⟩ σ
    exact hsize φ hφ s σ
  have prefixIndex : ∀ n (y : Fin n → D.rows), (∀ i, y i ∈ Y) →
      D.IndexLe y (c*D.rowDim*D.budget) := by
    intro n y hy
    have hy' : ∀ i, y i ∈ Set.image2 B t D.integralRamified := by
      intro i
      rcases hy i with ⟨s, hs, φ, hφ, heq⟩
      exact ⟨s, hs, φ, hS hφ, heq⟩
    have hp := D.audit_common_q_prefix q v t n y (by simpa [B] using hy')
    have hc : c*D.rowDim*D.budget =
        #t * finrank ℂ D.Column * D.budget := by
      dsimp [c]
      rw [div_mul_cancel₀ _ (ne_of_gt hrow)]
    rw [hc]
    exact hp
  have tailIndex : ∀ k (z : Fin k → D.rows), (∀ i, z i ∈ Z) →
      D.IndexLe z (k*(D.x*D.budget)) := by
    intro k z hz
    have hrep : ∀ i, ∃ s ∈ u, ∃ φ ∈ S, B s φ = z i := by
      intro i
      simpa [Z] using hz i
    choose s hs φ hφ heq using hrep
    exact D.urt_integral_selected_tail_budget q s φ
      (fun i ↦ hS (hφ i)) (fun i ↦ (heq i).symm) v
  have H := D.urt_hybrid_family_of_sets Y Z inc
    (by simpa [Y, B] using prefixRank)
    (by simpa [Z, B] using totalRank) size prefixIndex tailIndex
  simpa [Data.URTCommonQNestedResult, c] using H

/-- Select q once from the normalized source theorem and expose precisely the
two remaining rank obligations for the same S and nested translation sets. -/
lemma Data.urt_common_q_nested_selected {P} (D : Data P)
    (t u : Finset D.G) (htu : t ⊆ u) (hrow : (0 : ℝ) < D.rowDim) :
    ∃ q : ℚ, 0 < q ∧ ∃ v : ∀ l [Fact l.Prime],
      ‖(q : ℂ_[l])‖ = ‖(l : ℂ_[l])‖ ^
        (⌊D.allowedLoss l - ite (l ∈ D.nonsplitPrimes) (D.gain l) 0⌋ : ℤ),
      ∃ S : Set D.ramifiedColumns, S ⊆ D.integralRamified ∧ span ℂ S = ⊤ ∧
        (∀ φ ∈ S, ∀ s σ,
          (D.Θ 1 (((q : ℂ) • D.projectedPoincare s) φ)).normSqAt σ ≤
            exp (D.mainHeight-D.m*D.remainder+D.logB*D.budget)) ∧
        ((1-1/D.x)*D.rowDim ≤ finrank ℂ (span ℂ
          (Set.image2 (fun s φ ↦ ((q : ℂ) • D.projectedPoincare s) φ) t S) →
         (1-4/D.b^2)*D.rowDim ≤ finrank ℂ (span ℂ
          (Set.image2 (fun s φ ↦ ((q : ℂ) • D.projectedPoincare s) φ) u S) →
         D.URTCommonQNestedResult t) := by
  obtain ⟨q, q0, v, B, rfl, S, hS, hspan, hsize⟩ :=
    D.audit_common_q_short_only
  refine ⟨q, q0, v, S, hS, hspan, hsize, ?_⟩
  intro prefixRank totalRank
  exact D.urt_common_q_nested_family_of_witness q v S hS hsize
    t u htu hrow prefixRank totalRank

open Lean in
run_cmd do
  for n in #[``Data.urt_common_q_nested_family_of_witness,
      ``Data.urt_common_q_nested_selected] do
    let some body := (← getConstInfo n).value? (allowOpaque := true) |
      throwError "COMMON_Q_NESTED missing proof {n}"
    if body.getUsedConstants.contains ``Data.short_forms ||
        body.getUsedConstants.contains ``Data.urt_short_forms_common_q then
      throwError "COMMON_Q_NESTED old bundled witness shortcut {n}"
    unless (← collectAxioms n).all (fun a ↦
        #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
      throwError "COMMON_Q_NESTED unexpected axiom {n}"
  let w := ((← getConstInfo
    ``Data.urt_common_q_nested_family_of_witness).value?
      (allowOpaque := true)).get!
  let s := ((← getConstInfo ``Data.urt_common_q_nested_selected).value?
      (allowOpaque := true)).get!
  unless w.getUsedConstants.contains ``Data.audit_common_q_prefix &&
      w.getUsedConstants.contains ``Data.urt_integral_selected_tail_budget &&
      w.getUsedConstants.contains ``Data.urt_hybrid_family_of_sets &&
      s.getUsedConstants.contains ``Data.audit_common_q_short_only &&
      s.getUsedConstants.contains
        ``Data.urt_common_q_nested_family_of_witness do
    throwError "COMMON_Q_NESTED dependency guard"
  logInfo "COMMON_Q_NESTED_GUARDS_OK"

#print axioms Data.urt_common_q_nested_family_of_witness
#print axioms Data.urt_common_q_nested_selected
