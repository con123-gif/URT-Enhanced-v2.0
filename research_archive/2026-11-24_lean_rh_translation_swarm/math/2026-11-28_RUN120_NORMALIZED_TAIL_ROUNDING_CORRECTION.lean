import URTUniformScalarBudgetObstruction
import Lean

/-!
# RUN120: exact floor/ceiling correction for the normalized scalar tail

28 November 2026. PREPARED for native replay; no RH claim.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.

The peer normalized-tail audit keeps the same `q` normalization, but its
displayed level-prime identity erased two independent roundings:
`e_N = floor (4M)` and the sufficient gauge exponent `ceil (3M)`.
It also reused the non-compact equality `a=xb`; compact `a` is
`roundUp (xb)`.

For `s(M) = floor(4M) - ceil(3M)` the exact interval is
`M - 2 < s(M) <= M`. Consequently `J-s(M)` lies in
`[J-M, J-M+2)`. RUN119 supplies `4M<J` at the actual compact level
prime, so this tail is positive and the outer `max(0,...)` is inactive.

This preserves the hybrid route while correcting its exact recovery:
the available slack is `s(M)`, not literally `M`. No determinant prefix
or source theorem is retired.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

/-- Independent floor/ceiling roundings lose fewer than two units. -/
lemma urt_floor_four_sub_ceil_three_bounds (M : ℝ) :
    M - 2 <
        (((⌊4 * M⌋ : ℤ) : ℝ) - ((⌈3 * M⌉ : ℤ) : ℝ)) ∧
      (((⌊4 * M⌋ : ℤ) : ℝ) - ((⌈3 * M⌉ : ℤ) : ℝ)) ≤ M := by
  have hflo : 4 * M - 1 < ((⌊4 * M⌋ : ℤ) : ℝ) :=
    Int.sub_one_lt_floor _
  have hfhi : ((⌊4 * M⌋ : ℤ) : ℝ) ≤ 4 * M :=
    Int.floor_le _
  have hclo : 3 * M ≤ ((⌈3 * M⌉ : ℤ) : ℝ) :=
    Int.le_ceil _
  have hchi : ((⌈3 * M⌉ : ℤ) : ℝ) < 3 * M + 1 :=
    Int.ceil_lt_add_one _
  constructor <;> linarith

/-- Exact normalized-tail interval after both native roundings. -/
lemma urt_normalized_tail_rounding_bounds (M J : ℝ)
    (hM : 0 < M) (hJ : 4 * M < J) :
    let s := (((⌊4 * M⌋ : ℤ) : ℝ) - ((⌈3 * M⌉ : ℤ) : ℝ))
    0 < J - s ∧ J - M ≤ J - s ∧ J - s < J - M + 2 := by
  dsimp
  have hs := urt_floor_four_sub_ceil_three_bounds M
  constructor
  · linarith [hs.2]
  constructor <;> linarith [hs.1, hs.2]

/-- Source-faithful specialization at the compact level prime.
`M=mfb` is real and `J=(varrho+2)fa`. RUN119 proves `4M<J` using
`xb<=a`, with no exact `a=xb` identity. -/
lemma Data.urt_level_normalized_tail_rounding_bounds {P} (D : Data P) :
    let M : ℝ := (D.m : ℝ) * D.f * D.b
    let J : ℝ := ((D.ϱ : ℝ) + 2) * D.f * D.a
    let s : ℝ := (((⌊4 * M⌋ : ℤ) : ℝ) - ((⌈3 * M⌉ : ℤ) : ℝ))
    0 < J - s ∧ J - M ≤ J - s ∧ J - s < J - M + 2 := by
  dsimp
  apply urt_normalized_tail_rounding_bounds
  · have hm_eq : (D.m : ℝ) = 2 * (D.ϱ : ℝ) + 2 := by
      exact_mod_cast D.m_eq_two_mul_varrho_add_two
    have hm : (0 : ℝ) < D.m := by
      rw [hm_eq]
      positivity
    have hf : (0 : ℝ) < D.f := HasLogBound.pos D
    have hb : (0 : ℝ) < D.b := HasLogBound.pos D
    exact mul_pos (mul_pos hm hf) hb
  · simpa [mul_assoc] using D.urt_uniform_scalar_exponent_gt_level_budget

open Lean in
run_cmd do
  let generic := ``urt_floor_four_sub_ceil_three_bounds
  let tail := ``urt_normalized_tail_rounding_bounds
  let native := ``Data.urt_level_normalized_tail_rounding_bounds
  for n in #[generic, tail, native] do
    let .thmInfo info ← getConstInfo n | throwError "RUN120 missing {n}"
    let deps := info.value.getUsedConstants
    if n == generic then
      unless deps.contains ``Int.sub_one_lt_floor &&
          deps.contains ``Int.ceil_lt_add_one do
        throwError "RUN120 lost exact independent rounding bounds"
    else if n == tail then
      unless deps.contains generic do
        throwError "RUN120 tail lost rounding interval"
    else
      unless deps.contains tail &&
          deps.contains ``Data.urt_uniform_scalar_exponent_gt_level_budget do
        throwError "RUN120 native specialization lost RUN119 obstruction"
    unless (← collectAxioms n).all
        (fun a => #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
      throwError "RUN120 unexpected axiom {n}"
  logInfo "RUN120_NORMALIZED_TAIL_ROUNDING_CORRECTION_GUARDS_OK"

#print axioms urt_floor_four_sub_ceil_three_bounds
#print axioms urt_normalized_tail_rounding_bounds
#print axioms Data.urt_level_normalized_tail_rounding_bounds

/- RESUME HERE: after native replay, replace the peer audit exact
`j_N=J-M` by `J-M <= j_N < J-M+2`, with
`j_N=J-(floor(4M)-ceil(3M))`. Recompute the weighted tail budget with
this sub-two-unit remainder and compact `a<=xb+N1`. Do not rescan the
rejected full-lattice scalar route or retire the determinant prefix. -/
