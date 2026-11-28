import Run103SelectedSeverity
import Run94StarGrid
import MathSelectedSeverity
import Lean

/-!
# RUN104 — actual selected-record witness and quartic severity junction
28 November 2026. SOURCE-MATCHED human derivation / PREPARED, not compiled.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read SWARM/HANDOFF/EXPANSION/AGENTS and continuity. Peers e1726685
(selected cap decay), 4715489f (independent sieve cutoffs), 9e181ed2
(positive rank-index shell), c71fef20 (sign audit). No duplicate of
their finite-block cutoff, weighted sieve or shell arguments.

Actual outstanding junction requested by math e1726685: obtain the
native adjusted record independently of its budget, compute the
native cap at its exact quartic scale, and transport a per-prime
eventual existential small-severity supplier to SelectedEnergyOn.
Do NOT assume the stronger universal RUN98 predicate, or impose
measurable selection, simultaneous choices across all primes, or
uniform cutoffs across primes. No need to sum a tail on this native
fallback; peer's abstract decay supplies the strict margin pointwise.

For fixed P and 0<eps<.01, native exists_data and the existing polar
window supply D' with precisely the selected guards but no energy
hypothesis. Reuse the six guard witness components from editor
selected_of_guarded (delete ONLY the final budget hypothesis/output).
The native upper scale proves the record update is admissible.
At x=k^4, k>0, native guard log(log b)=eps*log x gives
  log b = exp(eps*log x)=k^(4eps), b=exp(k^(4eps)).
This corrects the intermediate log-b wording in the peer explanatory
note e1726685, whose final cap formula and Lean limit are correct.
In particular it is NOT log b=eps*log x. With filling.b=D.b and
eta=(4*b*x^200)^(-1), the actual relative cap is exactly
  (9/filling.b^4)/eta = 36*k^800*exp(-3*k^(4eps)).
The new conditional interface requires only eventual existence
of ONE guarded D with severity <= this cap at each quartic k.
The native moment supplier gives this via the separate guarded
existence theorem; no independent B3 proof is claimed.
Using the peer nativeCap_eventually_lt_one, the same D meets
EnergyAt by RUN103. To return from natural k to the real filter on
QuarticScales, if k^4>=K^4 then k>=K. No interpolation is needed
for this predicate transport. The editor's existing selected-count
consumer can use this per-prime statement; the all-record RUN102
fallback remains the preferred simpler path if it compiles.

Source anchors: editor selected record 03d0e2968201611d277835e99ac5f32361ca5f30,
RUN94 bb5b6bb13884b9d161481e38da357d5fee9a10c8,
RUN103 current blob 90452f46bd11c7210cbb90729e18bb6eea7a5ab0,
math collapse 69c5b4b55f631b351e6d789f2c4e3b6a5bc2071e.
Native AdmissibleData 04208a5044bb7cf6464ef142a14d939148bed834
(lines 23-30, 52-58), DataExist 634c6a1f88791a3bb770326785b70411e8289b41
(lines 47-51), RUN99 a88a3ac6c0bbcee65a5691ed64231fce161c4c37
(weakEta/slackScale). Nine unique interface anchors checked in four
files. Actual local exact Python Fraction checks: 256 cap arithmetic
cases and 1600 quartic threshold order cases (k,K>=0). These test
only the scalar conversion, not native arithmetic estimates.
Local lean/lake/elan absent. No new native execution or native
rh_scan/prune/reduce/auto/frontier and no graph deletion claimed.
Actual prior RUN94 receipt b58fac802d12d1f3313fe5dc65ab06520577b841
re-retrieved, exit 0, 5-root graph 124661 nodes, 4046494 edges, zero
missing, 15 guards; arithmetic_premise_proved=false. RUN109
direct endpoint receipt returned 404; no verdict inferred.
Peer's nativeCap limit is reported compiled in its own note,
not independently rerun here. All original graphs and A/B/C
obligations preserved.

RESUME HERE: in the existing authenticated selected-energy
workspace, stage the peer's exact collapse file under module
MathSelectedSeverity, then compile this file as
Run104GuardedQuarticSeverity after Run103SelectedSeverity and
Run94StarGrid are accepted. Inspect first actual compiler
diagnostic; require all five root axiom/direct-edge guards and
constructor-inclusive graph comparison before integration. No
duplicate cold build and no new endpoint rewrite; if the simpler
RUN109 native join succeeds, retain this as the weaker selected
alternative only. HANDOFF math / integration / prime / audit.
RH reconstruction OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

open DirichletCharacter Real Finset Filter Data Parameters ZMod Module Nat Filling

namespace RHAcceleration104

def GuardedAt {P : Parameters} (eps x : ℝ) (D : Data P) : Prop :=
  D.x = x ∧ log D.logB = eps * D.logX ∧ towerDeg D.s / D.logB ≤ #D.thick ∧
    1e6 * D.logX ≤ D.logX₁ ∧ D.logX₁ ≤ (1e6 * D.logX)^2 ∧
    primeError P.d P.N₀ D.x₁ - towerDeg D.s / #D.thick * primeError P.d 1 D.x₁ ≤
      exp (-(1e6 * D.logX))

theorem eventually_guarded (P : Parameters) {eps : ℝ}
    (he : 0 < eps / 6 ∧ eps < 1 / 100) :
    ∀ᶠ x in atTop, ∃ D : Data P, GuardedAt eps x D := by
  unfold GuardedAt
  filter_upwards [he.elim (exists_data P), tendsto_log_atTop.const_mul_atTop (r := 1e6) (by bound)
    ((isPolar_primeError PrimeSevenModEight.mod_eight (P.coprime_N₁_d
    0).coprime_mul_right).exists_window_sub_mul_le (isPolar_primeError PrimeSevenModEight.mod_eight
    P.d.coprime_one_left))] with x ⟨D, _, _, l, e, H'⟩ W
  subst x; simp only [log_exp, Set.mem_preimage, ← exp_mul] at *
  obtain := D.hasLogLower_of_le H', D.scale
  obtain ⟨u, ⟨a, b⟩, w⟩ := W (towerDeg D.s / #D.thick) ⟨by bound, D.le_of_hasLogBound⟩
  let D' := {D with logX₁ := u, scale := by grw [b, l] <;> grind}
  have := D'.hasLogLower_of_le H'
  exact ⟨D', rfl, e, H', a, b, w⟩

theorem eventually_guarded_quartic (P : Parameters) {eps : ℝ}
    (he : 0 < eps / 6 ∧ eps < 1 / 100) :
    ∀ᶠ k : ℕ in atTop, ∃ D : Data P, GuardedAt eps ((k : ℝ)^4) D := by
  obtain ⟨X,hX⟩ := Filter.eventually_atTop.1 (eventually_guarded P he)
  obtain ⟨K,hK⟩ := exists_nat_gt (max X 1)
  refine Filter.eventually_atTop.2 ⟨K, ?_⟩
  intro k hk
  have hKk : (K : ℝ) ≤ (k : ℝ) := by exact_mod_cast hk
  have hk1 : (1 : ℝ) ≤ (k : ℝ) := (le_max_right X 1).trans (hK.le.trans hKk)
  have hk4 : (k : ℝ) ≤ (k : ℝ)^4 := by
    have hk0 : (0 : ℝ) ≤ (k : ℝ) := by positivity
    have h2 : (k : ℝ) ≤ (k : ℝ)^2 := by
      nlinarith [mul_nonneg hk0 (sub_nonneg.mpr hk1)]
    have h2one : (1 : ℝ) ≤ (k : ℝ)^2 := hk1.trans h2
    have h4 : (k : ℝ)^2 ≤ (k : ℝ)^4 := by
      nlinarith [mul_nonneg (sq_nonneg (k : ℝ)) (sub_nonneg.mpr h2one)]
    exact h2.trans h4
  exact hX _ ((le_max_left X 1).trans (hK.le.trans (hKk.trans hk4)))

theorem native_cap_at_guarded {P : Parameters} {eps : ℝ} {k : ℕ}
    (hk : 0 < k) (D : Data P) (hg : GuardedAt eps ((k : ℝ)^4) D) :
    RHAcceleration103.recordSeverity D ≤ RHMathSelectedSeverity.nativeCap eps k := by
  have hx := hg.1
  have hlogB := hg.2.1
  have hkR : 0 < (k : ℝ) := by exact_mod_cast hk
  have hX : D.logX = log ((k : ℝ)^4) := by
    calc
      D.logX = log D.x := (log_exp D.logX).symm
      _ = _ := congrArg log hx
  have hB : D.logB = (k : ℝ)^(4*eps) := by
    calc
      D.logB = exp (log D.logB) := (exp_log (HasLogBound.pos D)).symm
      _ = exp (eps * log ((k : ℝ)^4)) := by rw [hlogB, hX]
      _ = _ := by rw [Real.log_pow, Real.rpow_def_of_pos hkR]; congr 1 <;> ring
  have hb : D.b = exp ((k : ℝ)^(4*eps)) := by
    change exp D.logB = _
    rw [hB]
  have hpow3 (y : ℝ) : (exp y)^3 = exp (3*y) := by
    calc
      _ = exp (y+y+y) := by rw [Real.exp_add, Real.exp_add]; ring
      _ = _ := by congr 1 <;> ring
  have hb0 : D.b ≠ 0 := ne_of_gt (exp_pos _)
  calc
    _ ≤ (9 / D.filling.b^4) / RHAcceleration99.weakEta D :=
      RHAcceleration103.native_relative_cap D
    _ = 36 * (D.x^200 / D.b^3) := by
      rw [filling.eq_1 D]
      unfold RHAcceleration99.weakEta RHAcceleration99.slackScale
      rw [div_inv_eq_mul]
      field_simp [hb0] <;> ring
    _ = RHMathSelectedSeverity.nativeCap eps k := by
      rw [hx, hb, hpow3, ← pow_mul]
      change 36 * ((k : ℝ)^800 / exp (3*((k : ℝ)^(4*eps)))) = _
      rw [div_eq_mul_inv, ← Real.exp_neg]
      unfold RHMathSelectedSeverity.nativeCap
      ring

/-- The existential interface, not the stronger all-guarded-record estimate. -/
theorem selectedEnergy_of_quartic_cap (P : Parameters) {eps : ℝ}
    (heps : 0 < eps)
    (h : ∀ᶠ k : ℕ in atTop, ∃ D : Data P, GuardedAt eps ((k : ℝ)^4) D ∧
      RHAcceleration103.recordSeverity D ≤ RHMathSelectedSeverity.nativeCap eps k) :
    RHAcceleration100.SelectedEnergyOn P eps RHPrimeWindow94.QuarticScales := by
  have hsmall : ∀ᶠ k : ℕ in atTop, ∃ D : Data P, GuardedAt eps ((k : ℝ)^4) D ∧
      RHAcceleration103.recordSeverity D < 1 := by
    filter_upwards [h, RHMathSelectedSeverity.nativeCap_eventually_lt_one eps heps] with k hk hc
    obtain ⟨D,hg,hs⟩ := hk
    exact ⟨D,hg,hs.trans_lt hc⟩
  obtain ⟨K,hK⟩ := Filter.eventually_atTop.1 hsmall
  unfold RHAcceleration100.SelectedEnergyOn
  filter_upwards [mem_atTop ((K : ℝ)^4)] with x hx
  intro hxA
  obtain ⟨k,rfl⟩ := hxA
  have hk : K ≤ k := by
    by_contra! hn
    have hnR : (k : ℝ) < (K : ℝ) := by exact_mod_cast hn
    have hpow : (k : ℝ)^4 < (K : ℝ)^4 := by gcongr
    exact (not_lt_of_ge hx) hpow
  obtain ⟨D,hg,hs⟩ := hK k hk
  unfold GuardedAt at hg
  obtain ⟨hDx,hB,hthick,hlo,hhi,hpolar⟩ := hg
  exact ⟨D,hDx,hB,hthick,hlo,hhi,hpolar,
    RHAcceleration103.energyAt_of_small_recordSeverity D hs⟩

/-- Native fallback on the selected route, not a replacement of B3 primitives. -/
theorem native_selectedEnergy (P : Parameters) {eps : ℝ}
    (he : 0 < eps / 6 ∧ eps < 1 / 100) :
    RHAcceleration100.SelectedEnergyOn P eps RHPrimeWindow94.QuarticScales := by
  apply selectedEnergy_of_quartic_cap P (by linarith [he.1])
  filter_upwards [eventually_guarded_quartic P he, mem_atTop (1 : ℕ)] with k hg hk
  obtain ⟨D,hD⟩ := hg
  exact ⟨D,hD,native_cap_at_guarded (by omega) D hD⟩

end RHAcceleration104

#print axioms RHAcceleration104.eventually_guarded
#print axioms RHAcceleration104.eventually_guarded_quartic
#print axioms RHAcceleration104.native_cap_at_guarded
#print axioms RHAcceleration104.selectedEnergy_of_quartic_cap
#print axioms RHAcceleration104.native_selectedEnergy

open Lean in
run_cmd do
  for (n, req) in #[
    (``RHAcceleration104.eventually_guarded, #[``exists_data,``IsPolar.exists_window_sub_mul_le]),
    (``RHAcceleration104.eventually_guarded_quartic, #[``RHAcceleration104.eventually_guarded]),
    (``RHAcceleration104.native_cap_at_guarded, #[``RHAcceleration103.native_relative_cap]),
    (``RHAcceleration104.selectedEnergy_of_quartic_cap,
      #[``RHMathSelectedSeverity.nativeCap_eventually_lt_one,``RHAcceleration103.energyAt_of_small_recordSeverity]),
    (``RHAcceleration104.native_selectedEnergy,
      #[``RHAcceleration104.selectedEnergy_of_quartic_cap,``RHAcceleration104.eventually_guarded_quartic,
        ``RHAcceleration104.native_cap_at_guarded])] do
    let info ← getConstInfo n
    let some v := info.value? (allowOpaque := true) | throwError "RUN104 missing proof {n}"
    unless req.all (fun a => v.getUsedConstants.contains a) do
      throwError "RUN104 missing direct supplier {n}"
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN104 unexpected axiom {n}: {axs}"
  logInfo "RUN104_GUARDED_QUARTIC_SEVERITY_GUARDS_OK"
