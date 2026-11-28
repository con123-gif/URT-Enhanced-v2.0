import Run100SelectedEnergy
import Run101NativeEnergy
import Lean

/-!
# RUN103 acceleration — nonnegative severity at the actual selected-energy caller
28 November 2026. SOURCE-MATCHED human derivation; executable Lean candidate
PREPARED, NOT compiled. RH reconstruction remains OPEN.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read SWARM/HANDOFF/EXPANSION/AGENTS; latest peer math 62c41c7c,
integration 04a1d0ee, editor 582741f9, character boxes ba03414f,
positivity 5dbd8f85. Do not duplicate their tail union, Abel, star join,
graph-permission or convex diagnostic work.

Actual remaining interface: math 62c41c7c requests a nonnegative severity
with uniform separation for the count-escape tail. Its universal guarded
RUN98 predicate cannot be controlled by a single arbitrarily good D.
Use the EXISTENTIAL selected-record route of RUN100 and EditorSelectedRecord
instead. Do not claim that it proves the stronger universal RUN98 predicate.

For one native admissible D write E=total singleton energy,
M=mainEnergy>=0, eta=weakEta>0, zeta=excess>=eta. Define
  s(D) = max(0,(E-M)/(eta*M))       if M>0,
         1 if M=0 and E>0, else 0.
The M=0 branch is mandatory: Lean real division is totalized at zero.
Then s>=0 and s<1 implies E<=(1+eta)M<=(1+zeta)M.
By RUN100.star_of_energy this gives the original star on the SAME D.
Therefore failure of EnergyAt (or of the original star) implies s>=1.
No lower bound on signed arithmetic cost or extra margin assumption.
If E<=(1+kappa)M, kappa>=0, then s<=kappa/eta including M=0.

At a fixed finite eligible prime block C_X, choose for each p one native
P, fixed eps_p,K=5,C=1 with 6 eps_p<=analytic epsilon/2 and eps_p>0.
For each sufficiently large quartic scale x=k^4 choose ONE adjusted
record D(p,k) satisfying the exact RUN100.SelectedEnergyOn scale, thickness
and polar guards, independently of the energy test. This existence is the
native D1+polar adjustment used by the endpoint; take a common cutoff
over this FINITE block. If the existential selected-energy predicate
fails at k, the chosen guarded D(p,k) cannot satisfy EnergyAt. Hence
  sum_(p failing at k) log(p)/p <= sum_(p in C_X) log(p)/p*s(D(p,k)).
The finite weighted Markov step is certified below. Use math 62c41c7c
bad_mass_le_tail on this selected predicate (not universal RUN98).
It bounds the mass of primes failing at arbitrarily late k. The original
RUN100.selected_of_energy and selected-count endpoint then apply to the
complement, with all parameters fixed before x. In particular sufficient:
  sum_(k>=K0) sum_(p in C_X) log(p)/p*s(D(p,k))
       <= W(C_X) - gap_X
for arbitrarily distant blocks, where gap_X is positive and its dyadic
normalization escapes as in b8d892fa. A fixed positive gap also suffices.
Use the ACTUAL class mass W(C_X), not its PNT limit when gap_X shrinks.
The weighted tail supplier remains unproved independently.

The retained native moment theorem gives kappa=9/b^4 by RUN101.
Its consequence on each chosen record is
  s(D) <= 36*x^200/b^3
        = 36*k^800*exp(-3*k^(4 eps_p)).
For fixed eps_p>0 this is eventually <=k^-2 since
3 k^(4 eps_p) - 802 log k - log 36 -> +infinity. Finite block permits
a common cutoff and sum_p weights is finite. Thus this native fallback
would discharge the entire nonnegative tail condition, but relies on
the full retained native moment estimate and is not an independent B3
proof. RUN102 all-data fallback is even more direct if its premises
compile; this new result is for the potentially weaker averaged route.
Do not duplicate the accepted squared-star fallback editor 582741f9.

Exact source blobs: RUN100 50a2507ead3f59943fbc7a3656609ea74f833448, RUN101 3bc2201f61d439c4f7d54a8bb9d0ae6dbaf3ccb6,
tail 22e7d62be88e9fa9a37637f4d7552950bd49af94, RUN98 b1572949fc9032a7b5de11f8ee8c451bc2a70bb6. Eight unique source anchors checked.
Executed exact integer/rational cross-multiplication controls in connector:
15210 separation/sign cases (including 1170 zero-main cases);
244920 relative-cap cases; one totalized-zero denominator negative control.
These are scalar tests only, not native arithmetic or prime tests.
Actual CI 46131256694 receipt 2abb3bb8dd82f435a03f05a8e58fa8ffb62d4831
C2SquaredStarMinimal returncode 0 (24.33s), six standard axiom reports,
guard true, aggregate ERROR at graph execution permission. Graph repair
already owned by character boxes; no duplicate cold build. Actual
46129085575 status 294e96059d7723a0ca2162d790ff0d7aeb5dea6b ERROR
peer compile failed, despite workflow success; prime repair owned by peers.
Graph-permission and convex repair status files returned 404 on inspection.
Local lean/lake/elan absent. No new native rh_scan/prune/reduce/auto/frontier
execution, kernel acceptance or graph PASS claimed. Keep every original
and reduced graph and unresolved arithmetic primitive.

RESUME HERE: after Run100SelectedEnergy and Run101NativeEnergy compile
against the authenticated shared compact environment, compile this file
as Run103SelectedSeverity and audit the actual Data failure/relative-cap
roots and their callers (including the zero-main branch). Then instantiate
the peer finite tail union at the existential selected predicate, using
a common finite-block cutoff and the actual selected witnesses; the
outstanding independent supplier is the summable weighted severity bound.
Do not re-run accepted C2/analytic jobs or substitute the universal
RUN98 predicate. HANDOFF math / positivity / integration / prime / audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
set_option pp.fullNames true

open Real Finset Filter Data Parameters Filling

namespace RHAcceleration103

noncomputable def severity (E M eta : ℝ) : ℝ :=
  if 0 < M then max 0 ((E-M)/(eta*M)) else if E ≤ 0 then 0 else 1

theorem severity_nonneg (E M eta : ℝ) : 0 ≤ severity E M eta := by
  unfold severity
  split
  · exact le_max_left _ _
  · split <;> norm_num

theorem energy_le_of_small_severity {E M eta : ℝ} (hM : 0 ≤ M)
    (heta : 0 < eta) (h : severity E M eta < 1) :
    E ≤ (1+eta)*M := by
  unfold severity at h
  split at h
  next hp =>
    have hr : (E-M)/(eta*M) < 1 := (le_max_right _ _).trans_lt h
    have hm := (div_lt_iff₀ (mul_pos heta hp)).mp hr
    nlinarith only [hm]
  next hp =>
    have hm0 : M = 0 := le_antisymm (le_of_not_gt hp) hM
    rw [hm0, mul_zero]
    by_contra! he
    simp [not_le.mpr he] at h

theorem severity_le_relative {E M eta kappa : ℝ} (hM : 0 ≤ M)
    (heta : 0 < eta) (hk : 0 ≤ kappa) (hE : E ≤ (1+kappa)*M) :
    severity E M eta ≤ kappa/eta := by
  unfold severity
  split
  next hp =>
    apply max_le (div_nonneg hk heta.le)
    apply (div_le_iff₀ (mul_pos heta hp)).2
    calc
      E-M ≤ kappa*M := by nlinarith only [hE]
      _ = (kappa/eta)*(eta*M) := by field_simp [heta.ne'] <;> ring
  next hp =>
    have hm0 : M = 0 := le_antisymm (le_of_not_gt hp) hM
    have he : E ≤ 0 := by simpa [hm0] using hE
    simpa [he] using (div_nonneg hk heta.le)

noncomputable def totalEnergy {P} (D : Data P) : ℝ :=
  ∑ s : D.filling.GRes, energy (D.filling.amplitudeSum .univ)
    ({s} : Set D.filling.GRes)

noncomputable def recordSeverity {P} (D : Data P) : ℝ :=
  severity (totalEnergy D) D.filling.mainEnergy (RHAcceleration99.weakEta D)

theorem mainEnergy_nonneg {P} (D : Data P) : 0 ≤ D.filling.mainEnergy := by
  unfold mainEnergy
  exact div_nonneg (sq_nonneg _) (mul_nonneg D.filling.besselDegree_pos.le (mass_pos ..).le)

theorem eta_pos {P} (D : Data P) : 0 < RHAcceleration99.weakEta D := by
  unfold RHAcceleration99.weakEta RHAcceleration99.slackScale
  positivity

theorem energyAt_of_small_recordSeverity {P} (D : Data P)
    (h : recordSeverity D < 1) : RHAcceleration100.EnergyAt D := by
  have hM := mainEnergy_nonneg D
  have hb := energy_le_of_small_severity hM (eta_pos D) h
  change totalEnergy D ≤ (1+RHAcceleration100.excess D)*D.filling.mainEnergy
  exact hb.trans (mul_le_mul_of_nonneg_right
    (add_le_add_left (RHAcceleration100.reserve_nonneg D) 1) hM)

theorem star_of_small_recordSeverity {P} (D : Data P)
    (h : recordSeverity D < 1) :
    D.m * D.remainder ≤ D.logB^2 * D.budget :=
  RHAcceleration100.star_of_energy D (energyAt_of_small_recordSeverity D h)

theorem failure_severity_ge_one {P} (D : Data P)
    (h : ¬ RHAcceleration100.EnergyAt D) : 1 ≤ recordSeverity D :=
  le_of_not_gt fun hs => h (energyAt_of_small_recordSeverity D hs)

theorem native_relative_cap {P} (D : Data P) :
    recordSeverity D ≤ (9 / D.filling.b^4) / RHAcceleration99.weakEta D := by
  apply severity_le_relative (mainEnergy_nonneg D) (eta_pos D) (by positivity)
  exact D.run101_global_energy

/-- Pointwise weighted Markov. Use the peer's finite-tail union separately. -/
theorem bad_mass_le_severity {ι : Type*} (C : Finset ι)
    (w s : ι → ℝ) (fail : ι → Prop) [DecidablePred fail]
    (hw : ∀ p ∈ C, 0 ≤ w p) (hs : ∀ p ∈ C, 0 ≤ s p)
    (hsep : ∀ p ∈ C, fail p → 1 ≤ s p) :
    (∑ p ∈ C, if fail p then w p else 0) ≤ ∑ p ∈ C, w p*s p := by
  apply Finset.sum_le_sum
  intro p hp
  by_cases h : fail p
  · simpa [h] using mul_le_mul_of_nonneg_left (hsep p hp h) (hw p hp)
  · simp only [if_neg h]
    exact mul_nonneg (hw p hp) (hs p hp)

end RHAcceleration103

#print axioms RHAcceleration103.severity_nonneg
#print axioms RHAcceleration103.energy_le_of_small_severity
#print axioms RHAcceleration103.severity_le_relative
#print axioms RHAcceleration103.energyAt_of_small_recordSeverity
#print axioms RHAcceleration103.star_of_small_recordSeverity
#print axioms RHAcceleration103.failure_severity_ge_one
#print axioms RHAcceleration103.native_relative_cap
#print axioms RHAcceleration103.bad_mass_le_severity

open Lean in
run_cmd do
  for (n, req) in #[
    (``RHAcceleration103.severity_nonneg, #[]),
    (``RHAcceleration103.energy_le_of_small_severity, #[]),
    (``RHAcceleration103.severity_le_relative, #[]),
    (``RHAcceleration103.energyAt_of_small_recordSeverity,
      #[``RHAcceleration100.reserve_nonneg,``RHAcceleration103.energy_le_of_small_severity]),
    (``RHAcceleration103.star_of_small_recordSeverity,
      #[``RHAcceleration100.star_of_energy,``RHAcceleration103.energyAt_of_small_recordSeverity]),
    (``RHAcceleration103.failure_severity_ge_one,
      #[``RHAcceleration103.energyAt_of_small_recordSeverity]),
    (``RHAcceleration103.native_relative_cap,
      #[``Data.run101_global_energy,``RHAcceleration103.severity_le_relative]),
    (``RHAcceleration103.bad_mass_le_severity, #[])] do
    let i ← getConstInfo n
    let some v := i.value? (allowOpaque := true) | throwError "RUN103 missing proof {n}"
    unless req.all (fun a => v.getUsedConstants.contains a) do
      throwError "RUN103 missing direct supplier {n}"
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN103 unexpected axiom {n}: {axs}"
  logInfo "RUN103_SELECTED_SEVERITY_GUARDS_OK"
