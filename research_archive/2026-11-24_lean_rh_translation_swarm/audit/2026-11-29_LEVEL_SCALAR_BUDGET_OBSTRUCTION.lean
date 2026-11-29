import URTActualPrimeGauge
import Lean

/-!
# AUDIT — the scalar tail cannot use the original per-column budget
29 November 2026. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Human derivation, source-matched Lean candidate PREPARED, not compiled.
Stage URTActualPrimeGauge is the intended module for integration RUN129
845efeca042ea8b272023a136eeecd9a708fb910. No duplicate cold build.

Mission/spine/obligations blobs c894234c49cf82dac100631755fe71fc01127a7b,
7cf933971cff3eb7d48a6923e7741ccce16db415, 20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a;
all five lightning checkpoints, SWARM, AGENTS, HANDOFF and newest peer commits consulted.
Baseline RUN109 46167991747 actual receipt d37774def985d483a16867f2a034044b61da829c:
207825 declarations, 8747620 edges, standard three axioms, zero missing.
RUN128 actual status bd2666f4c765dc61d3d5a0eae578a4546f97dd9d, 46221067371,
exit 0, 709.28s. Independently fetched all 13 audit JSONs, checked both
collectors' node counts, empty unresolved/unexpected/unsafe lists, standard
axiom counts and both sorry flags; all 13 passed. All 37 comparison guards
true (e2ce0b2d03cf7ff63e46feacc8ac5bf5db7510d3). Canonical root 149280
nodes, 5487016 edges, no missing. Marked supplier mask 199 includes
prefix (bit 6), excludes short-only (bit 5) and conditional canonical root
(bit 12). It is NOT a terminal retirement; the prefix is still a premise.

## Dynamic recomputation at actual RUN129 consumer
Math RUN125 9cc493de59b1951c05fe5af5d928f172ca35760c has supplied the
pointwise q margin (prepared). Its next action is the finite-set J budget.
The native sum_allowedLoss_mul_log_le alone cannot provide sum J log p <=
D.budget: the level prime by itself costs strictly more than twice that.
Do NOT confuse the generic B parameter of urt_integral_selected_tail with
the original native budget. RUN129 itself is conditional and correct on
this distinction. Earlier integration 59fae0d3 already derived the
sufficient enlarged cap x*budget; reuse it rather than attempt B=budget.

Exact source anchors:
* New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834
  lines 29,52-58,101,143: scale, a, budget=fa(logB)^3.
* New/Seesaw/IndexTypes.lean 10e0416c5d653fedde38fcd6bf895a2127a3e1a0
  lines 160-162: m logB <= log N; 252: rho=m/2-1.
* New/Columns/MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8
  line 61: actual native instance proves 2 logB <= m.
* New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48
  line 122 uses m=2(rho+1).
* New/Columns/SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473:
  S-first nonsplitPrimes and allowedLoss, native total bound.
* New/Curve/LiveSum.lean 3efab3907b063bb2c59d182df981ad62862f8a1b:
  jetCeil=ceil(2mfa/p), loss=fa(logB)^2/p times short-prime multiplier.

Let L=logB>0 and f,a>0. The native scale gives logX1<L<=log N
(using m>=1), so N>x1, hence N not in nonsplitPrimes. This is an actual
source disjointness result for the level prime, not a change in the
general S-first interface. At N, J=(rho+2)fa=(m/2+1)fa. Consequently

 J_N log N >= fa (m/2+1)m L >= fa (L+1) 2L^2 > 2fa L^3 = 2 budget.

The singleton U={N} disproves any proposed uniform cap <=budget for
this fixed-power certificate. This is a lower bound on the CHOSEN scalar
certificate cost, not on the true optimal matrix index or the actual
local arithmetic denominator. Do not infer that a better gauge or matrix
cannot attain the native budget. The conclusion is independent of q-margin.

Backtrack from B=budget; retain B_tail=x*budget and the previously
derived pointwise cap J<=x*allowedLoss (59fae0d3, section 1).
Use the nested rank deficit k<=d/x from the same full/prefix spans:
k B_tail <= d budget. Therefore the actual hybrid aggregate bound
delta <= d budget [5 log(1+4x)+1] is unaffected by the obstruction.
The new contribution is the necessary lower-bound/quantifier audit
and a candidate certificate that prevents an invalid budget instantiation,
not another proof of the already recorded coarse cap. The native
nested-family construction and pointwise upper-cap replay remain needed.
No mathematical supplier retired; keep original and reduced graphs.

## Actual execution
13/13 receipt files and 37/37 guards checked as above, marked mask 199
checked against bit positions. Exact integer model 2640 checks and one
negative control for dropping m>=2L, zero unexpected failures.
Reproduce the arithmetic regression in JS:
let n=0;
for(let L=1n;L<=20n;L++)for(let m=2n*L;m<=2n*L+20n;m+=2n)
for(let F of [1n,3n])for(let a of [1n,7n])for(let z of [0n,1n,5n]){
 let r=m/2n-1n, logN=m*L+z, B=F*a*L**3n, J=(r+2n)*F*a;
 if(!(J*logN>2n*B))throw Error("level bound");n++;
}
if(n!==2640)throw Error("count");
// missing m guard: L=10,m=2,r=0,f=a=1,logN=20 gives 40<2000.
These are exact integer models, not native arithmetic evaluations.
No local Lean replay or native rh_scan/prune/reduce/auto/frontier executed.
No claim of general O(N) proof discovery.

RESUME HERE / HANDOFF math and integration: stage this audit after
URTActualPrimeGauge, discharge the upper budget with B_tail=x*budget
using the EXISTING 59fae0d3 pointwise cap; instantiate the actual tail at
that value, not D.budget. Check the complete native caller and terminal
graph after the same nested-family rank bound. Preserve RUN109/RUN128.
Verdict AGREE on conditional RUN128 receipt; DISAGREE with an original
budget scalar instantiation; PARTIAL on human assembly.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Nat ArithmeticFunction Finset Real Module Submodule Kernel Parameters

lemma audit_level_scalar_cost_gt_two_budget {f a L m r ell : ℝ}
    (hf : 0 < f) (ha : 0 < a) (hL : 0 < L)
    (hm : 2*L ≤ m) (hr : m = 2*(r+1)) (hN : m*L ≤ ell) :
    2*(f*a*L^3) < (r+2)*f*a*ell := by
  have hrL : L+1 ≤ r+2 := by linarith
  have hrpos : 0 < r+2 := by linarith
  have h1 : 2*L^2 < (r+2)*m := by
    calc
      2*L^2 < (L+1)*(2*L) := by nlinarith
      _ ≤ (r+2)*m := mul_le_mul hrL hm (by positivity) hrpos.le
  calc
    2*(f*a*L^3) = f*a*(2*L^2*L) := by ring
    _ < f*a*((r+2)*m*L) :=
      mul_lt_mul_of_pos_left (mul_lt_mul_of_pos_right h1 hL) (mul_pos hf ha)
    _ = ((r+2)*f*a)*(m*L) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hN (by positivity)

lemma Data.audit_level_not_nonsplit {P} (D : Data P) :
    D.N ∉ D.nonsplitPrimes := by
  have hL : 0 < D.logB := HasLogBound.pos D
  have hm : (1 : ℝ) ≤ D.m := D.le_of_hasLogBound
  have hL1 : D.logX₁ < D.logB := by linarith [D.scale.2.2.2.1]
  have hN : D.logB ≤ Real.log D.N := le_trans
    (by nlinarith [mul_nonneg (sub_nonneg.mpr hm) hL.le]) D.log_N_mem_Icc.1
  have hx : D.x₁ < (D.N : ℝ) := by
    calc
      D.x₁ = Real.exp D.logX₁ := rfl
      _ < Real.exp (Real.log D.N) := Real.exp_lt_exp.mpr (hL1.trans_le hN)
      _ = _ := Real.exp_log (by exact_mod_cast D.N_prime.pos)
  intro hs
  have h : (D.N : ℝ) < D.x₁ ∧ chiK P.d D.N ≠ 1 := by
    simpa [Data.nonsplitPrimes, Nat.lt_ceil, D.N_prime] using hs
  exact (not_lt_of_ge hx.le) h.1

lemma Data.audit_actual_level_cost_gt_two_budget {P} (D : Data P) :
    2*D.budget < (D.urt_prime_J D.N : ℝ)*Real.log D.N := by
  have hm : D.logB*2 ≤ (D.m : ℝ) := D.le_of_hasLogBound
  have hr : (D.m : ℝ) = 2*((D.ϱ : ℝ)+1) := by
    exact_mod_cast D.m_eq_two_mul_varrho_add_two
  have hf : (0 : ℝ) < D.f := HasLogBound.pos D
  have ha : (0 : ℝ) < D.a := HasLogBound.pos D
  have hL : 0 < D.logB := HasLogBound.pos D
  simpa [Data.urt_prime_J, D.audit_level_not_nonsplit, Nat.cast_mul,
    Nat.cast_add, Data.budget, mul_assoc] using
    (audit_level_scalar_cost_gt_two_budget hf ha hL
      (by linarith : 2*D.logB ≤ (D.m : ℝ)) hr D.log_N_mem_Icc.1)

lemma Data.audit_original_scalar_budget_impossible {P} (D : Data P)
    (h : ∀ U : Finset ℕ, ∑ p ∈ U, (D.urt_prime_J p : ℝ)*Real.log p ≤ D.budget) :
    False := by
  have hB : 0 ≤ D.budget := by
    have hL : 0 < D.logB := HasLogBound.pos D
    positivity
  have hN := h {D.N}
  simp only [Finset.sum_singleton] at hN
  linarith [D.audit_actual_level_cost_gt_two_budget]

open Lean in
run_cmd do
  for n in #[``audit_level_scalar_cost_gt_two_budget,
      ``Data.audit_level_not_nonsplit,
      ``Data.audit_actual_level_cost_gt_two_budget,
      ``Data.audit_original_scalar_budget_impossible] do
    let some v := (← getConstInfo n).value? (allowOpaque := true) |
      throwError "LEVEL_BUDGET missing proof {n}"
    if v.getUsedConstants.contains ``Data.short_forms then
      throwError "LEVEL_BUDGET unexpected original short_forms"
    unless (← collectAxioms n).all (fun a ↦
      #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "LEVEL_BUDGET unexpected axiom {n}"
  logInfo "LEVEL_BUDGET_OBSTRUCTION_GUARDS_OK"

#print axioms Data.audit_actual_level_cost_gt_two_budget
#print axioms Data.audit_original_scalar_budget_impossible
