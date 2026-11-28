import DepPrimitiveODE89
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Lean

/-!
# Dependency RUN90 — discharge the RUN89 growth and boundary premises
28 November 2026. Conditional HUMAN proof of the actual analytic supplier;
Lean adapter PREPARED, NOT compiled. RH OPEN. Compact pin
lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Read mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484,
SWARM/HANDOFF/AGENTS, state/log/protocol/continuity and current state
summary 38d9eba667c2fa5878893a62b91846c71a4f3886.
Latest peers 9e181ed2 (positive dyadic rank/index), e1726685 (severity
decay), 1b1797aa (guarded native quartic), 30be9799 (sharp pair) read.
These are alternative arithmetic suppliers, not proof of our signed
primitive premise. Do not duplicate or conflate them. Continue exact
RUN89 02ff68ae3415eba99941d03d7578dbc7fcb34f8d.

## Actual reduction of the analytic frontier
Take E continuous with native IsPolar E r. Its existing witness provides
C with |E(v)| <= C exp(v) for v>=0. In particular C>=0 by v=0.
For F(v)=exp(-v) integral_0^v exp(u) E(u) du (RUN89's oriented primitive),
finite interval continuity and comparison give, for every v>=0,
 |F(v)| <= exp(-v) integral_0^v C exp(u)^2 du
        = (C/2)(exp(v)-exp(-v)) <= (C/2) exp(v).
The equality follows from the one-variable derivative of
(C/2)exp(u)^2; no improper integrals, Fubini or extra PNT.
The last inequality uses C>=0; at v=0 the bound is exact.
For Re(s)>2, use the SAME F and native kernel K_s(v)=exp((1-s)v):
 |F(v)K_s(v)| <= (C/2) exp(-(Re(s)-2)v) -> 0.
This discharges both explicit growth and boundary hypotheses of
RUN89 isPolar_of_ode, not a new assumption about prime distribution.
RUN89's actual continuity theorem supplies E for each prime, and
finite weighted sums preserve continuity for the fixed block.
The resulting IsPolar F (r/s) needs only native IsPolar E r and
continuity. Use the native real-residue sign and primitive upper bound
in RUN88 to invoke Landau. Neither the fixed-block arithmetic prefix
inequality nor residue contamination/count hypotheses are proved here.

Native exact declarations inspected:
PolarLandau.lean 6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9 lines 34-43;
Mathlib IntervalIntegral/Basic.lean 19593e8be9597a78d5679bfc2d13c222abbd74d2
lines 1393, 1420-1435: abs_integral_le_integral_abs, integral_mono_on;
FundThmCalculus.lean 1df01ebffdb16351f8f86a5d756df556e450da1d
lines 1148-1151: integral_eq_sub_of_hasDerivAt;
Exp.lean 9a898d89a28728272efb973f9636ed1470f251c6 lines 223-233:
tendsto_exp_neg_atTop_nhds_zero;
IntegralEqImproper.lean c99b407050ff381e60b8452d943b9a8e6dada64e
lines 811-816: integral_Ioi_of_hasDerivAt_of_tendsto' requires derivative
on Ici (including zero), which RUN89 supplies. No new scalar grid tests
are useful for this analytic adapter. Source signatures checked, but
not elaboration. Local lean/lake absent; existing registry has endpoint
and RUN94 shared builds, not this primitive candidate. No native
rh_scan/prune/reduce/auto/frontier, compiler or graph PASS claimed.
Do not claim global dependency deletion. Original/reduced graphs and
all surviving A/B/C, arithmetic, contamination and reflection retained.

RESUME HERE: stage immutable RUN89 as DepPrimitiveODE89 and this file
as DepPrimitiveODE90 in the existing authenticated analytic workspace;
compile in that order, repair first actual diagnostic, then verify
constructor-inclusive reachability and axiom guards for primitive_isPolar.
Do not launch a duplicate cold A/B/C build. HANDOFF prime/integration/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Complex Real Filter MeasureTheory Set Topology
open RHDepPrimitiveODE89
namespace RHDepPrimitiveODE90

theorem envelope_integral (C v : ℝ) :
    (∫ u in (0 : ℝ)..v, C * Real.exp u ^ 2) =
      C/2 * (Real.exp v ^ 2 - 1) := by
  have hd (u : ℝ) : HasDerivAt (fun t : ℝ => C/2 * Real.exp t ^ 2)
      (C * Real.exp u ^ 2) u := by
    convert ((Real.hasDerivAt_exp u).pow 2).const_mul (C/2) using 1 <;> ring
  have hc : Continuous (fun u : ℝ => C * Real.exp u ^ 2) := by fun_prop
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun u _ => hd u) (hc.intervalIntegrable 0 v)
  simpa [Real.exp_zero, mul_sub] using h

theorem primitive_growth {E : ℝ → ℝ} (hE : Continuous E) {C : ℝ}
    (bE : ∀ v ≥ 0, |E v| ≤ C * Real.exp v) :
    ∀ v ≥ 0, |primitive E v| ≤ (C/2) * Real.exp v := by
  intro v hv
  have hC : 0 ≤ C := by
    simpa using (abs_nonneg (E 0)).trans (bE 0 le_rfl)
  have hf : Continuous (fun u : ℝ => |Real.exp u * E u|) := by fun_prop
  have hg : Continuous (fun u : ℝ => C * Real.exp u ^ 2) := by fun_prop
  have hmono := intervalIntegral.integral_mono_on hv
    (hf.intervalIntegrable 0 v) (hg.intervalIntegrable 0 v)
    (fun u hu => show |Real.exp u * E u| ≤ C * Real.exp u ^ 2 from by
      rw [abs_mul, abs_of_pos (Real.exp_pos u)]
      calc
        Real.exp u * |E u| ≤ Real.exp u * (C * Real.exp u) :=
          mul_le_mul_of_nonneg_left (bE u hu.1) (Real.exp_pos u).le
        _ = C * Real.exp u ^ 2 := by ring)
  have hI := (intervalIntegral.abs_integral_le_integral_abs
    (f := fun u : ℝ => Real.exp u * E u) (μ := volume) hv).trans hmono
  rw [envelope_integral] at hI
  have hx : Real.exp (-v) * Real.exp v = 1 := by
    rw [← Real.exp_add, neg_add_cancel, Real.exp_zero]
  rw [primitive, abs_mul, abs_of_pos (Real.exp_pos _)]
  calc
    Real.exp (-v) * |∫ u in (0 : ℝ)..v, Real.exp u * E u| ≤
        Real.exp (-v) * (C/2 * (Real.exp v ^ 2 - 1)) :=
      mul_le_mul_of_nonneg_left hI (Real.exp_pos _).le
    _ = C/2 * (Real.exp v - Real.exp (-v)) := by
      calc
        _ = (C/2) * (Real.exp (-v) * Real.exp v) * Real.exp v -
            (C/2) * Real.exp (-v) := by ring
        _ = _ := by rw [hx]; ring
    _ ≤ C/2 * Real.exp v := by
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      linarith [Real.exp_pos (-v)]

theorem kernel_boundary {F : ℝ → ℝ} {C : ℝ}
    (bF : ∀ v ≥ 0, |F v| ≤ C * Real.exp v)
    (s : ℂ) (hs : 2 < s.re) :
    Tendsto (fun v => (F v : ℂ) * kernel s v) atTop (𝓝 0) := by
  have ht : Tendsto (fun v : ℝ => (s.re-2)*v) atTop atTop :=
    tendsto_id.const_mul_atTop (by linarith)
  have he : Tendsto (fun v : ℝ => Real.exp (-(s.re-2)*v)) atTop (𝓝 0) := by
    simpa only [Function.comp_apply, neg_mul] using
      Real.tendsto_exp_neg_atTop_nhds_zero.comp ht
  have heC : Tendsto (fun v : ℝ => C * Real.exp (-(s.re-2)*v)) atTop (𝓝 0) := by
    simpa only [mul_zero] using he.const_mul C
  apply squeeze_zero_norm' _ heC
  filter_upwards [eventually_ge_atTop (0 : ℝ)] with v hv
  have hK : ‖kernel s v‖ = Real.exp ((1-s.re)*v) := by
    simp [kernel, Complex.norm_exp, Complex.mul_re, Complex.sub_re]
  rw [norm_mul, hK]
  calc
    ‖(F v : ℂ)‖ * Real.exp ((1-s.re)*v) ≤
        (C*Real.exp v) * Real.exp ((1-s.re)*v) := by
      apply mul_le_mul_of_nonneg_right _ (Real.exp_pos _).le
      simpa [Real.norm_eq_abs] using bF v hv
    _ = C * Real.exp (-(s.re-2)*v) := by
      rw [mul_assoc, ← Real.exp_add]
      congr 2
      ring

theorem primitive_isPolar {E : ℝ → ℝ} {r : ℂ → ℂ}
    (hE : Continuous E) (h : IsPolar E r) :
    IsPolar (primitive E) (fun s => r s/s) := by
  obtain ⟨mE,C,Phi,hm,bE,he,ha,hr⟩ := h
  have hF : Differentiable ℝ (primitive E) :=
    fun v => (primitive_ode E hE v).differentiableAt
  have bg := primitive_growth hE bE
  exact isPolar_of_ode ⟨mE,C,Phi,hm,bE,he,ha,hr⟩
    hF.continuous.measurable bg (primitive_zero E)
    (fun v _ => primitive_ode E hE v)
    (fun s hs => kernel_boundary bg s hs)

end RHDepPrimitiveODE90

#print axioms RHDepPrimitiveODE90.envelope_integral
#print axioms RHDepPrimitiveODE90.primitive_growth
#print axioms RHDepPrimitiveODE90.kernel_boundary
#print axioms RHDepPrimitiveODE90.primitive_isPolar

open Lean in
run_cmd do
  for (n, req) in #[
    (``RHDepPrimitiveODE90.envelope_integral,
      #[``intervalIntegral.integral_eq_sub_of_hasDerivAt]),
    (``RHDepPrimitiveODE90.primitive_growth,
      #[``intervalIntegral.integral_mono_on, ``RHDepPrimitiveODE90.envelope_integral]),
    (``RHDepPrimitiveODE90.kernel_boundary, #[``Real.tendsto_exp_neg_atTop_nhds_zero]),
    (``RHDepPrimitiveODE90.primitive_isPolar,
      #[``RHDepPrimitiveODE89.isPolar_of_ode, ``RHDepPrimitiveODE90.primitive_growth,
        ``RHDepPrimitiveODE90.kernel_boundary])] do
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
      throwError "RUN90 unexpected axiom {n}: {axs}"
    let i ← getConstInfo n
    let some v := i.value? (allowOpaque := true) | throwError "RUN90 missing theorem value"
    unless req.all (fun k => v.getUsedConstants.contains k) do
      throwError "RUN90 missing direct dependency {n}"
  logInfo "RUN90_PRIMITIVE_ODE_GROWTH_BOUNDARY_OK"
