import URTNormalizedTailRoundingCorrection
import URTMathRun115TwoStageBudget
import Lean

/-!
# RUN121: normalized rounded tail is dominated by the accepted weighted cap

28 November 2026. Prepared for native replay; no RH claim.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.

RUN120 proves the exact interval for the rounded slack
`s(M)=floor(4M)-ceil(3M)`.  The compact source has the stronger native
premise `1 <= M=mfb`.  Under this premise `s(M)` is nonnegative, hence
the normalized exponent `J-s(M)` is pointwise at most the already budgeted
unnormalized exponent `J`.  Composing this domination with accepted RUN115
shows that both independent roundings introduce no extra weighted tax.

This closes only the scalar-budget rounding junction.  The SAME-q local
integrality transport, nested family, prefix rank, and terminal audit remain
open.  The determinant prefix is retained.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open scoped BigOperators

/-- Once `M >= 1`, the independently rounded slack is nonnegative. -/
lemma urt_floor_four_sub_ceil_three_nonneg (M : ℝ) (hM : 1 ≤ M) :
    0 ≤ (((⌊4 * M⌋ : ℤ) : ℝ) - ((⌈3 * M⌉ : ℤ) : ℝ)) := by
  have hInt : (⌈3 * M⌉ : ℤ) ≤ ⌊4 * M⌋ := by
    apply Int.le_floor.mpr
    have hceil := Int.ceil_lt_add_one (3 * M)
    linarith
  exact sub_nonneg.mpr (by exact_mod_cast hInt)

/-- RUN120's exact interval together with pointwise domination by `J`. -/
lemma urt_normalized_tail_le_unnormalized (M J : ℝ)
    (hM : 1 ≤ M) (hJ : 4 * M < J) :
    let s := (((⌊4 * M⌋ : ℤ) : ℝ) - ((⌈3 * M⌉ : ℤ) : ℝ))
    (0 < J - s ∧ J - M ≤ J - s ∧ J - s < J - M + 2) ∧
      J - s ≤ J := by
  dsimp
  constructor
  · exact urt_normalized_tail_rounding_bounds M J (by linarith) hJ
  · have hs := urt_floor_four_sub_ceil_three_nonneg M hM
    linarith

/-- Source-faithful compact specialization.  `M>=1` is the native
`le_of_hasLogBound` premise; RUN119 supplies `4M<J`. -/
lemma Data.urt_level_normalized_tail_le_unnormalized {P} (D : Data P) :
    let M : ℝ := (D.m : ℝ) * D.f * D.b
    let J : ℝ := ((D.ϱ : ℝ) + 2) * D.f * D.a
    let s : ℝ := (((⌊4 * M⌋ : ℤ) : ℝ) - ((⌈3 * M⌉ : ℤ) : ℝ))
    (0 < J - s ∧ J - M ≤ J - s ∧ J - s < J - M + 2) ∧
      J - s ≤ J := by
  dsimp
  apply urt_normalized_tail_le_unnormalized
  · exact D.le_of_hasLogBound
  · simpa [mul_assoc] using D.urt_uniform_scalar_exponent_gt_level_budget

/-- No rounding tax in the weighted aggregate: the normalized exponent is
first dominated by `J`, then RUN115 applies the existing pointwise cap. -/
theorem urt_normalized_weighted_cap_on
    {ι : Type*} (U : Finset ι) (M J K w : ι → ℝ) (x B : ℝ)
    (hx : 0 ≤ x)
    (hw : ∀ i ∈ U, 0 ≤ w i)
    (hM : ∀ i ∈ U, 1 ≤ M i)
    (hJ : ∀ i ∈ U, 4 * M i < J i)
    (hcap : ∀ i ∈ U, J i ≤ x * K i)
    (hbudget : ∑ i ∈ U, K i * w i ≤ B) :
    ∑ i ∈ U,
        (J i - (((⌊4 * M i⌋ : ℤ) : ℝ) - ((⌈3 * M i⌉ : ℤ) : ℝ))) * w i
      ≤ x * B := by
  apply RHMathRun115TwoStageBudget.weighted_cap_on U K
    (fun i => J i - (((⌊4 * M i⌋ : ℤ) : ℝ) - ((⌈3 * M i⌉ : ℤ) : ℝ)))
    w x B hx hw
  · intro i hi
    exact (urt_normalized_tail_le_unnormalized (M i) (J i)
      (hM i hi) (hJ i hi)).2.trans (hcap i hi)
  · exact hbudget

open Lean in
run_cmd do
  let nonneg := ``urt_floor_four_sub_ceil_three_nonneg
  let pointwise := ``urt_normalized_tail_le_unnormalized
  let native := ``Data.urt_level_normalized_tail_le_unnormalized
  let aggregate := ``urt_normalized_weighted_cap_on
  for n in #[nonneg, pointwise, native, aggregate] do
    let .thmInfo info ← getConstInfo n | throwError "RUN121 missing {n}"
    let deps := info.value.getUsedConstants
    if n == nonneg then
      unless deps.contains ``Int.ceil_lt_add_one && deps.contains ``Int.le_floor do
        throwError "RUN121 nonnegative slack lost exact rounding bridge"
    else if n == pointwise then
      unless deps.contains ``urt_normalized_tail_rounding_bounds &&
          deps.contains nonneg do
        throwError "RUN121 pointwise cap lost RUN120 interval or nonnegativity"
    else if n == native then
      unless deps.contains pointwise && deps.contains ``Data.le_of_hasLogBound &&
          deps.contains ``Data.urt_uniform_scalar_exponent_gt_level_budget do
        throwError "RUN121 compact cap lost source premises"
    else
      unless deps.contains pointwise &&
          deps.contains ``RHMathRun115TwoStageBudget.weighted_cap_on do
        throwError "RUN121 aggregate lost pointwise domination or RUN115"
    unless (← collectAxioms n).all
        (fun a => #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
      throwError "RUN121 unexpected axiom {n}"
  logInfo "RUN121_NORMALIZED_TAIL_WEIGHTED_DOMINATION_GUARDS_OK"

#print axioms urt_floor_four_sub_ceil_three_nonneg
#print axioms urt_normalized_tail_le_unnormalized
#print axioms Data.urt_level_normalized_tail_le_unnormalized
#print axioms urt_normalized_weighted_cap_on

/- RESUME HERE: after native replay, instantiate the pointwise cap inside
the SAME-q local integrality transport from
2026-11-28_COMMON_Q_NORMALIZATION_TRANSPORT.lean.  Do not re-optimize RUN115,
reopen the rejected uniform full-lattice route, or retire the determinant
prefix before the actual nested-family caller and terminal audit pass. -/
