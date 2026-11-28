import New.Endgame.PrimeError
import Mathlib.MeasureTheory.Integral.IntegralEqImproper
import Lean

/-!
# Dependency RUN89 — ordinary differential equation replaces double Fubini
28 November 2026. Complete conditional HUMAN analytic transport, Lean
candidate PREPARED, NOT compiled. RH reconstruction remains OPEN.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, continuity, state/log/protocol and latest
summary (12bb34b224f033b625bdaed558caf55e7851ed48). Peer 61678a49,
04a1d0ee, 582741f9, c480abc9 and aa3258c3 read. The first two explicitly
retain RUN88 smoothing as unreplayed. No duplication of their sparse
Abel or arithmetic severity work. This file addresses that missing
analytic supplier via a simpler native one-dimensional FTC route.

## Exact caller and proof

Source New/Endgame/PrimeError.lean 63eb3d79d95ad815878e623b96f237240058c8e2,
Lib/Analytic/Landau/PolarLandau.lean 6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9.
Use the SAME fixed finite eligible block, weights, M, real-residue sign,
and IsPolar E r supplier of RUN88 (5b6f3b12f54d2c12d9de8d90b2a41b639c5aadbc)
and 17fd8c26. No new arithmetic assumption or moving block.
E(v) = sum_d w_d primeError(d,M,exp v) is continuous on ALL R:
at any v0 choose integer A>exp(v0); on a neighbourhood exp(v)<A,
the exact native primeError_eq_sum expresses each summand by a finite
sum of continuous positive-part hinges, log(exp v), and a constant.
The floor discontinuities therefore do not require differentiation.
Finite weighted sums preserve continuity. This establishes the added
continuity needed below on the actual source function, not general
measurable IsPolar functions.

Let F(v)=exp(-v) integral_0^v exp(u) E(u) du using the oriented
interval integral on all R. For v>=0 this is exactly the RUN88
exp(-v) H(exp v) by the change of variables t=exp u. On negative v
we deliberately use this smooth extension rather than zero: IsPolar
requires only measurability there, and the Landau transform and upper
bound are unaffected. The FTC gives the decisive equation

                      F'(v)+F(v)=E(v),   F(0)=0.                (ODE)

No double integral or Fubini is needed. From |E(v)|<=C exp(v) for v>=0
(native IsPolar), C>=0 by v=0. Direct one-dimensional integration gives
|F(v)|<=C (exp(v)-exp(-v))/2 <= C exp(v). Thus native
integrableOn_laplace_of_abs_le applies to E AND F in Re(s)>2.

For fixed complex s let K_s(v)=exp((1-s)v). On v>=0, exact
differentiation and cancellation BEFORE taking any norms gives

       (F(v)K_s(v))' = E(v)K_s(v) - s F(v)K_s(v).               (D)

Both terms on RHS are integrable on (0,infinity) by the native lemma.
F(0)K_s(0)=0; |F(v)K_s(v)|<=C exp((2-Re(s))v)->0 as v->infinity.
Integrate (D) on (0,infinity) using the existing mathlib theorem
MeasureTheory.integral_Ioi_of_hasDerivAt_of_tendsto' (source
Mathlib/MeasureTheory/Integral/IntegralEqImproper.lean
c99b407050ff381e60b8452d943b9a8e6dada64e):
  integral derivative = limit - initial value = 0.
Thus s * integral F K_s = integral E K_s = Phi(s).
Re(s)>2 implies s!=0; divide ONCE to obtain Phi(s)/s.
This proves exactly the RUN88 smoothing transform, with no exchange of
integrals. If the initial value were c!=0 the numerator would instead
be Phi(s)+c; retain the zero anchor even if a different primitive is used.

All other IsPolar fields follow directly: F continuous hence measurable,
growth as above; Phi/s meromorphic globally, (s-1)Phi/s analytic near
Re(s)>=1, since s!=0 there; at Re(rho)>0 the punctured residue limit
is r(rho)/rho by continuity of division at nonzero rho. The real
residue sign is preserved for real s>beta>0. With the SAME arithmetic
premise and primitive interpolation from RUN88 or peer 04a1d0ee,
apply native IsPolar.landau to F, then cancel the nonzero denominator
rho. No claim the arithmetic prefix bound holds. The all-tolerance
block existence, contamination, original A/B/C and reflection remain.

## Exact native candidate and frontier
Mathlib FTC signature read at pinned blob
1df01ebffdb16351f8f86a5d756df556e450da1d; improper integral signature
at c99b407050ff381e60b8452d943b9a8e6dada64e. Candidate below splits the
actual continuous source, primitive ODE, transform, and IsPolar fields.
The growth and boundary limits are EXPLICIT premises of the native
adapter, with their complete elementary human proof above. They have
not yet been discharged in Lean. Do not call this a completed native
IsPolar supplier or silently remove them. Using a continuous extension
avoids an unnecessary piecewise measurability/FTC obligation at zero.
No claim of a strict reduction in kernel graph size until measured.

Actual receipt independently read: state branch
compute/rh-compact-prime-star-grid-20261128/outputs/run95_star_grid_receipt.json
b58fac802d12d1f3313fe5dc65ab06520577b841: new_module_checked and
graph_checked true, 124661 nodes, 4046494 edges, zero missing, four
new standard-axiom reports; arithmetic_premise_proved=false,
original_definition_native_bridge_checked=false, full_RH_replay=false.
C2 run 46131256694 receipt 2abb3bb8dd82f435a03f05a8e58fa8ffb62d4831:
C2SquaredStarMinimal compiler exit 0, 6 standard axiom reports, guard
true, aggregate all_requested_checks_ok=false; full_RH_replay=false.
These are prior peer receipts, not fresh execution here.
Local command -v lean/lake empty. No new native scan/prune/reduce/auto/
frontier or graph PASS. No protected workflow, queue or schedule edit.
Existing original/reduced graphs retained; new source-level edge:
actual continuous finite prime sum -> ODE -> native one-dimensional
improper FTC + native integrability -> Phi/s -> IsPolar.landau.
No Main import.

Exact integer regression executed in connector, for a=-30..1, s=3..80:
E(v)=exp(a v); nonresonant F=(exp(a v)-exp(-v))/(a+1).
For a!= -1 the transform numerator s-(s-1-a) equals a+1;
cross multiply against 1/(s*(s-1-a)). 2418 exact checks, no failures.
9984 nonzero-anchor negative controls c in {-3,-1,1,3}: transform
numerator on common denominator s*(s-1-a) becomes 1+c*(s-1-a),
never 1. Resonant a=-1 handled analytically: F=v exp(-v), transform
1/s^2, not counted as a computational check. These are algebraic model
regressions only, not native proof or prime distribution tests.

RESUME HERE: compile THIS candidate as DepPrimitiveODE89 in the
authenticated Run88Endpoint analytic workspace, repair the first
actual diagnostic, then discharge the explicit F-growth and boundary
premises from the continuous oriented integral using one-dimensional
FTC and exponential decay. Require all direct dependency and standard
axiom guards before integrating with RUN88 and sparse-prefix caller.
Do not launch a duplicate cold A/B/C build. HANDOFF prime / audit /
integration. RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
open Complex Real Filter MeasureTheory Set Topology

namespace RHDepPrimitiveODE89

noncomputable def primitive (E : ℝ → ℝ) (v : ℝ) : ℝ :=
  Real.exp (-v) * (∫ u in (0 : ℝ)..v, Real.exp u * E u)

noncomputable def kernel (s : ℂ) (v : ℝ) : ℂ :=
  Complex.exp ((1-s)*(v : ℂ))

/-- Local finite-sum form avoids differentiating the floor. -/
theorem primeError_exp_continuous (d M : ℕ) [Fact d.Prime] [NeZero M] :
    Continuous (fun v : ℝ => primeError d M (Real.exp v)) := by
  rw [continuous_iff_continuousAt]
  intro v
  obtain ⟨A, hA⟩ := exists_nat_gt (Real.exp v)
  let g : ℝ → ℝ := fun w =>
    (∑ n ∈ Finset.Icc 1 A, lambdaClass d M n *
       ((A : ℝ)/n-(A : ℝ)/Real.exp w)⁺ / A) -
    Real.log (Real.exp w) / Nat.totient M - (logDerivMean d M 1).re
  have hg : ContinuousAt g v := by
    unfold g
    fun_prop (disch := positivity)
  have hnear : ∀ᶠ w in 𝓝 v, Real.exp w < (A : ℝ) :=
    Real.continuous_exp.continuousAt.eventually (gt_mem_nhds hA)
  apply hg.congr
  filter_upwards [hnear] with w hw
  exact (primeError_eq_sum (d := d) (M := M) A (Real.exp_pos w) hw.le).symm

theorem primitive_zero (E : ℝ → ℝ) : primitive E 0 = 0 := by
  simp [primitive]

theorem primitive_ode (E : ℝ → ℝ) (hE : Continuous E) (v : ℝ) :
    HasDerivAt (primitive E) (E v - primitive E v) v := by
  have hc : Continuous (fun u : ℝ => Real.exp u * E u) :=
    Real.continuous_exp.mul hE
  have hI := intervalIntegral.integral_hasDerivAt_right
    (hc.intervalIntegrable 0 v) hc.stronglyMeasurable.stronglyMeasurableAtFilter
    hc.continuousAt
  have hX := (Real.hasDerivAt_exp (-v)).comp v (hasDerivAt_id' v).neg
  convert hX.mul hI using 1
  simp only [primitive, Function.comp_apply]
  rw [← mul_assoc, ← Real.exp_add]
  ring_nf
  simp

theorem weighted_derivative {E F : ℝ → ℝ} {v : ℝ}
    (h : HasDerivAt F (E v-F v) v) (s : ℂ) :
    HasDerivAt (fun u => (F u : ℂ)*kernel s u)
      ((E v : ℂ)*kernel s v-s*((F v : ℂ)*kernel s v)) v := by
  have hk : HasDerivAt (kernel s) (kernel s v*(1-s)) v := by
    simpa [kernel] using ((hasDerivAt_id' v).ofReal_comp.const_mul (1-s)).cexp
  convert h.ofReal_comp.mul hk using 1 <;> push_cast <;> ring

/-- The boundary and growth hypotheses are explicit, not unproved axioms.
The human derivation above supplies them for the oriented primitive. -/
theorem transform_of_ode {E F : ℝ → ℝ} (mE : Measurable E) (mF : Measurable F)
    {CE CF : ℝ} (bE : ∀ v ≥ 0, |E v| ≤ CE*Real.exp v)
    (bF : ∀ v ≥ 0, |F v| ≤ CF*Real.exp v)
    (h0 : F 0 = 0) (hd : ∀ v ≥ 0, HasDerivAt F (E v-F v) v)
    (s : ℂ) (hs : 2 < s.re)
    (hlim : Tendsto (fun v => (F v : ℂ)*kernel s v) atTop (𝓝 0)) :
    (∫ v in Ioi (0 : ℝ), (F v : ℂ)*kernel s v) =
      (∫ v in Ioi (0 : ℝ), (E v : ℂ)*kernel s v)/s := by
  have iE : IntegrableOn (fun v => (E v : ℂ)*kernel s v) (Ioi 0) := by
    simpa [kernel] using integrableOn_laplace_of_abs_le mE bE hs
  have iF : IntegrableOn (fun v => (F v : ℂ)*kernel s v) (Ioi 0) := by
    simpa [kernel] using integrableOn_laplace_of_abs_le mF bF hs
  have iD : IntegrableOn (fun v => (E v : ℂ)*kernel s v-s*((F v : ℂ)*kernel s v)) (Ioi 0) :=
    iE.sub (iF.const_mul s)
  have he := integral_Ioi_of_hasDerivAt_of_tendsto'
    (fun v hv => weighted_derivative (hd v hv) s) iD hlim
  rw [integral_sub iE (iF.const_mul s), integral_const_mul] at he
  simp only [h0, ofReal_zero, zero_mul, sub_zero] at he
  have hs0 : s ≠ 0 := by
    intro hz
    simp [hz] at hs
  apply (eq_div_iff hs0).2
  linear_combination -he

theorem isPolar_of_ode {E F : ℝ → ℝ} {r : ℂ → ℂ}
    (h : IsPolar E r) (mF : Measurable F)
    {CF : ℝ} (bF : ∀ v ≥ 0, |F v| ≤ CF*Real.exp v)
    (h0 : F 0 = 0) (hd : ∀ v ≥ 0, HasDerivAt F (E v-F v) v)
    (hlim : ∀ s : ℂ, 2 < s.re →
      Tendsto (fun v => (F v : ℂ)*kernel s v) atTop (𝓝 0)) :
    IsPolar F (fun s => r s/s) := by
  obtain ⟨mE, CE, Phi, hm, bE, he, ha, hr⟩ := h
  refine ⟨mF, CF, fun s => Phi s/s, ?_, bF, ?_, ?_, ?_⟩
  · intro s
    exact (hm s).div (by fun_prop)
  · intro s hs
    rw [he s hs]
    exact (transform_of_ode mE mF bE bF h0 hd s hs (hlim s hs)).symm
  · intro s hs
    have hs0 : s ≠ 0 := by
      intro hz
      simp [hz] at hs
    convert (ha s hs).div (analyticAt_id) hs0 using 1
    funext z
    ring
  · intro rho hρ
    have hρ0 : rho ≠ 0 := by
      intro hz
      simp [hz] at hρ
    have hi : Tendsto (fun z : ℂ => z) (𝓝[≠] rho) (𝓝 rho) :=
      tendsto_inf_left continuousAt_id
    convert (hr rho hρ).div hi hρ0 using 1
    funext z
    ring

theorem residue_vanishes {F : ℝ → ℝ} {r : ℂ → ℂ} {β : ℝ}
    (h : IsPolar F (fun s => r s/s)) (hβ : 0 < β)
    (hsign : ∀ x : ℝ, β < x → 0 ≤ (r (x : ℂ)/(x : ℂ)).re)
    (hw : ∀ᶠ v in atTop, F v ≤ Real.exp ((β-1)*v))
    {ρ : ℂ} (hρ : β < ρ.re) : r ρ = 0 := by
  have hρ0 : ρ ≠ 0 := by
    intro hz
    simp [hz] at hρ
    linarith
  have hz := h.landau hβ hsign hw hρ
  by_contra hn
  exact (div_ne_zero hn hρ0) hz

end RHDepPrimitiveODE89

#print axioms RHDepPrimitiveODE89.primeError_exp_continuous
#print axioms RHDepPrimitiveODE89.primitive_ode
#print axioms RHDepPrimitiveODE89.transform_of_ode
#print axioms RHDepPrimitiveODE89.isPolar_of_ode
#print axioms RHDepPrimitiveODE89.residue_vanishes

open Lean in
run_cmd do
  for (n, req) in #[
    (``RHDepPrimitiveODE89.primeError_exp_continuous, #[``primeError_eq_sum]),
    (``RHDepPrimitiveODE89.primitive_ode, #[``intervalIntegral.integral_hasDerivAt_right]),
    (``RHDepPrimitiveODE89.transform_of_ode,
      #[``integrableOn_laplace_of_abs_le, ``MeasureTheory.integral_Ioi_of_hasDerivAt_of_tendsto']),
    (``RHDepPrimitiveODE89.isPolar_of_ode, #[``RHDepPrimitiveODE89.transform_of_ode]),
    (``RHDepPrimitiveODE89.residue_vanishes, #[``IsPolar.landau])] do
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
      throwError "RUN89 unexpected axiom {n}: {axs}"
    let i ← getConstInfo n
    let some v := i.value? (allowOpaque := true) | throwError "RUN89 missing theorem value"
    unless req.all (fun k => v.getUsedConstants.contains k) do
      throwError "RUN89 missing direct dependency {n}"
  logInfo "RUN89_PRIMITIVE_ODE_POLAR_CONDITIONAL_OK"
