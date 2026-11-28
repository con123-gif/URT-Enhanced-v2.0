import New.Seesaw.LiftCharacters
import Lean

/-!
# RUN119: the uniform Fourier scalar cannot replace the level-prime index budget

28 November 2026. PREPARED for native replay; no RH claim.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.

RUN118 proves the correct pointwise statement that, after `j` Fourier steps,
the scalar exponent `(j+1) * f * a` restores integrality.  The only source
consumer uses `j = ϱ+1`, hence the uniform exponent is `(ϱ+2)fa`.  The level
prime branch of `Data.allowedLoss` has scale `4mfb`.

The admissible-data identity `m=2ϱ+2`, rounded-scale inequality `xb≤a`, and
`x≥8` show that the former is *strictly larger* than the latter.  Therefore the
pointwise RUN118 theorem is not a budget-preserving adapter to RUN116's
scalar `IndexLe` tail.  The determinant/elementary-divisor aggregation may
not be retired on this route: it exploits dimension and average tableau
weight, which the uniform coordinate cap discards.

This is a source-parameter obstruction only.  It neither rejects RUN118's
local theorem nor proves that every possible scalar refinement fails.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

/-- At the native Fourier power `j = ϱ+1`, the uniform scalar exponent from
RUN118 is strictly larger than the complete level-prime allowance `4mfb`.
The common positive factor `f b` is retained, so no asymptotic shorthand is
used. -/
lemma Data.urt_uniform_scalar_exponent_gt_level_budget {P} (D : Data P) :
    4 * (D.m : ℝ) * D.f * D.b <
      ((D.ϱ : ℝ) + 2) * D.f * D.a := by
  have hm : (D.m : ℝ) = 2 * (D.ϱ : ℝ) + 2 := by
    exact_mod_cast D.m_eq_two_mul_varrho_add_two
  have hx : (8 : ℝ) ≤ D.x := D.le_of_hasLogBound
  have hf : (0 : ℝ) < D.f := HasLogBound.pos D
  have hb : (0 : ℝ) < D.b := HasLogBound.pos D
  have ha : D.x * D.b ≤ (D.a : ℝ) := by
    simpa [Data.a] using
      (D.roundUp_mem_Icc (F := D.x * D.b)).1
  have hinner : 4 * (D.m : ℝ) < ((D.ϱ : ℝ) + 2) * D.x := by
    rw [hm]
    nlinarith [show (0 : ℝ) ≤ D.ϱ by positivity]
  have hfb : (0 : ℝ) < (D.f : ℝ) * D.b := mul_pos hf hb
  calc
    4 * (D.m : ℝ) * D.f * D.b =
        (4 * (D.m : ℝ)) * ((D.f : ℝ) * D.b) := by ring
    _ < (((D.ϱ : ℝ) + 2) * D.x) * ((D.f : ℝ) * D.b) :=
      mul_lt_mul_of_pos_right hinner hfb
    _ = (((D.ϱ : ℝ) + 2) * D.f) * (D.x * D.b) := by ring
    _ ≤ (((D.ϱ : ℝ) + 2) * D.f) * D.a :=
      mul_le_mul_of_nonneg_left ha (by positivity)
    _ = ((D.ϱ : ℝ) + 2) * D.f * D.a := by ring

/-- Consequently the budget inequality needed to substitute the uniform
RUN118 scalar for the source level-prime loss is false on every admissible
datum. -/
lemma Data.urt_uniform_scalar_cap_not_budget_preserving {P} (D : Data P) :
    ¬ (((D.ϱ : ℝ) + 2) * D.f * D.a ≤
      4 * (D.m : ℝ) * D.f * D.b) :=
  not_le_of_gt D.urt_uniform_scalar_exponent_gt_level_budget

open Lean in
run_cmd do
  let first := ``Data.urt_uniform_scalar_exponent_gt_level_budget
  let second := ``Data.urt_uniform_scalar_cap_not_budget_preserving
  for n in #[first, second] do
    let .thmInfo info ← getConstInfo n | throwError "RUN119 missing {n}"
    let deps := info.value.getUsedConstants
    if n == first then
      unless deps.contains ``Data.m_eq_two_mul_varrho_add_two &&
          deps.contains ``Data.roundUp_mem_Icc do
        throwError "RUN119 lost exact admissible-data identities in {n}"
    else unless deps.contains first do
      throwError "RUN119 consequence lost the exact obstruction theorem"
    unless (← collectAxioms n).all
        (fun a => #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
      throwError "RUN119 unexpected axiom {n}"
  logInfo "RUN119_UNIFORM_SCALAR_BUDGET_OBSTRUCTION_GUARDS_OK"

#print axioms Data.urt_uniform_scalar_exponent_gt_level_budget
#print axioms Data.urt_uniform_scalar_cap_not_budget_preserving

/- RESUME HERE: after native replay, keep RUN118 as a valid local supplier but
backtrack from the uniform scalar-to-IndexLe join.  Search for a
coordinate-sensitive/aggregate replacement that retains the tableau-weight
sum (or reuse the original IndexDvd aggregation).  Do not retire the
determinant prefix without a checked replacement and terminal audit. -/
