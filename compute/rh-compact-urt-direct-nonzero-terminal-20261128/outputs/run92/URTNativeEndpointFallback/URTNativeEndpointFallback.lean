import C2SquaredStarMinimal
import New.Data.DataExist
import Statements
import Lean

/-!
# Direct retained-cache endpoint fallback (URT least-resistance)
28 November 2026. PREPARED; not native replayed. Credit Levent Alpöge,
Luke Sernau, Claude and collaborators. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679. Source New/Main.lean
198ed5bf26aa294898931e0649bc2b88f1389f65, read but NOT imported.
Existing RUN108 endpoint join queued; do NOT duplicate that job while
pending. This fallback is shorter in integration dependencies, not a
claim of a shorter mathematical proof. If RUN108 fails at the extra
adapter or alternate analytic path, replay THIS file in the retained
RUN102 cache after C2SquaredStarMinimal. The original all-moduli
right-half-plane argument is deliberately retained to minimize
elaboration changes. The earlier RUN50/RUN82 RH-only specialization
remains an editorial reduction, not a prerequisite to this fallback.

Actual JS source check: extracted three native lemma bodies and
substituted four identifiers (five occurrences total); reverse
substitution restores the extracted bodies byte-for-byte. No new
arithmetic or analytic assumptions, no Main imports, no theorem
copied from an already elaborated root. Actual star supplier
run91_squared_star_inequality had normal kernel acceptance in
46131256694; graph audit was blocked by executable permissions.
The full original upstream A/B and deep arithmetic C inputs survive.
No human reconstruction or independent RH proof claim.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open DirichletCharacter Real Finset Filter Data Parameters ZMod Module

lemma urt_native_primeError (P : Parameters) {ε : ℝ} (h : 0 < ε / 6 ∧ ε < 1 / 100) :
    ∀ᶠ x in atTop, primeError P.d P.N₀ x ≤ x ^ (8 * ε + 2⁻¹ - 1) := by
  filter_upwards [h.elim (exists_data P), tendsto_log_atTop.const_mul_atTop (r := 1e6) (by bound)
    ((isPolar_primeError PrimeSevenModEight.mod_eight (P.coprime_N₁_d
    0).coprime_mul_right).exists_window_sub_mul_le (isPolar_primeError PrimeSevenModEight.mod_eight
    P.d.coprime_one_left))] with x ⟨D, _, _, l, e, H'⟩ W
  subst x; simp only [log_exp, Set.mem_preimage, ← exp_mul] at *
  obtain := D.hasLogLower_of_le H', D.scale
  -- move `log x₁` to a point `u` of the window where `R_{N₀} - (#tops / #thick) R₁ ≤ x ^ (-10⁶)`
  obtain ⟨u, ⟨a, b⟩, w⟩ := W (towerDeg D.s / #D.thick) ⟨by bound, D.le_of_hasLogBound⟩
  let D' := {D with logX₁ := u, scale := by grw [b, l] <;> grind}
  have := D'.hasLogLower_of_le H'
  calc primeError P.d P.N₀ D.x = D'.m * D'.remainder / D'.m / D'.a / #D.thick + (primeError P.d P.N₀
      D'.x₁ - towerDeg D.s / #D.thick * primeError P.d 1 D'.x₁) := by simp [remainder_eq, tops,
      card_placeClass_eq, field, HasLogBound.pos D', ne_of_gt]
    _ ≤ D'.logB ^ 2 * D'.budget / D'.m / D'.a / #D.thick + exp
      (-(1e6 * D.logX)) := by grw [run91_squared_star_inequality, w]
    -- the first term is `f log⁵ b / (m #thick) ≤ φ(N₀) log⁶ b / √x`, and `log b = x ^ ε`
    _ ≤ _ := D'.le_of_hasLogBound (by grind)

lemma urt_native_right_half : DirichletLNonvanishingRightOfHalf := fun q _ χ ρ hρ pole zero ↦ by
  -- `51` gives `ε < 1 / 100` and `8 ε + 1 / 2 < re ρ`
  set ε := (ρ.re ⊓ 1 - 2⁻¹) / 51
  -- pass to the modulus `N₀ = 18480 q` and the class `N₀ / 2 - 1`, whose square is `1`
  have induced : entireL (χ.changeLevel (dvd_mul_left q 18480)) ρ = 0 := by
    rw [entireL]
    grind [LFunction_changeLevel, changeLevel_eq_one_iff]
  refine entireL_ne_zero_of_primeError_le (β := 8 * ε + 2⁻¹) (by grind)
    (.of_mul_eq_one (9240 * q - 1) (by grind [natCast_self (18480 * q)]) :
    IsUnit (9240 * q - 1 : ZMod (_ * q))) (fun d h ↦ ?_) ρ (by grind) _ induced
  -- each prime `d` of the class gives parameters, and `urt_native_primeError` is the bound
  -- that is asked for
  let P := mk _ d ⟨q, rfl⟩ d.2 (by
    simp [← natCast_eq_zero_iff, h]; norm_cast; simp [↓natCast_eq_zero_iff, ← mul_assoc,
      mul_dvd_mul_iff_right])
  exact ⟨⟨P.instHeegD.2, (P.coprime_N₁_d 0).coprime_mul_right⟩,
    urt_native_primeError P (by grind)⟩

lemma urt_native_reflection (h : DirichletLNonvanishingRightOfHalf) :
    RiemannZetaZerosOnLine := fun s ↦ by
  obtain _ := h 1 1 s, h 1 1 (1 - s), @Nat.or_exists_add_one, riemannZeta_zero
  simp_all
  grind [riemannZeta_def_of_ne_zero, completedRiemannZeta_one_sub, Complex.Gammaℝ_eq_zero_iff]

theorem urt_native_zeta_line : RiemannZetaZerosOnLine :=
  urt_native_reflection urt_native_right_half

open Lean in
run_cmd do
  for (n, req) in #[
    (``urt_native_primeError, #[``run91_squared_star_inequality, ``exists_data,
      ``IsPolar.exists_window_sub_mul_le, ``Data.remainder_eq]),
    (``urt_native_right_half, #[``urt_native_primeError, ``entireL_ne_zero_of_primeError_le]),
    (``urt_native_zeta_line, #[``urt_native_reflection, ``urt_native_right_half])] do
    let info ← getConstInfo n
    let some v := info.value? (allowOpaque := true) | throwError "URT_NATIVE missing proof"
    let ds := v.getUsedConstants
    unless req.all (fun k => ds.contains k) do
      throwError "URT_NATIVE missing required direct supplier {n}"
    unless (← collectAxioms n).all (fun k => #[``propext,``Classical.choice,``Quot.sound].contains k) do
      throwError "URT_NATIVE nonstandard axiom {n}"
    for bad in [`New.grh,`New.zeta_zeros_on_line,`star_inequality,`riemannHypothesis] do
      if ds.contains bad then throwError "URT_NATIVE forbidden original root {bad}"
  logInfo "URT_NATIVE_ENDPOINT_GUARDS_OK"

#print axioms urt_native_primeError
#print axioms urt_native_right_half
#print axioms urt_native_reflection
#print axioms urt_native_zeta_line

/- RESUME HERE: compile this as URTNativeEndpointFallback in authenticated
RUN102/RUN108 retained workspace. Require exact original-statement
comparison for all four declarations, standard axioms and the marker.
Use existing strict constructor-inclusive exporter at the terminal
root; require revised star, original A/B, original remainder_eq,
DataExist, polar window, Landau, and absence of Main's star, GRH/RH
and reflection roots. Do not regard source checks as kernel replay.
No duplicate queue registration in this turn. -/
