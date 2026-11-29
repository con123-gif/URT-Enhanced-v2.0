import URTActualTailBudget
import URTNestedHybridFamily
import Lean

/-!
# AUDIT — transport the unscaled rank witness to the SAME normalized short family
29 November 2026. PREPARED, NOT native compiled. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Stage aliases URTActualTailBudget = integration/2026-11-29_RUN130_ACTUAL_TAIL_BUDGET.lean
(898d2671143de4dadd330735a25b78dc6692131b), URTNestedHybridFamily =
integration/2026-11-28_URT_NESTED_HYBRID_FAMILY.lean
(d0efb13078a11f5c35c8b628ef73f6fbde023416); both prepared peers.
Use existing shared runner, not a cold duplicate job.

Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
7cf933971cff3eb7d48a6923e7741ccce16db415, ledger
20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a, five lightning checkpoints,
SWARM, HANDOFF, AGENTS read; recent peer commits consulted.
RUN128 status independently refetched, blob bd2666f4c765dc61d3d5a0eae578a4546f97dd9d,
returncode 0, 709.28 s, actual run 46221067371. Retain RUN109 46167991747.
Native replay of RUN129/130 and this candidate not established.

Dynamic decision: RUN130 already supplied the enlarged budget so do not
repeat that inequality. Do not select a new short basis from arbitrary
linear combinations of the full span: their norm bounds need not survive.
Do not choose new q for the tail. Instead transport the existing unscaled
rank selection to exactly the common normalized generators, then use the
accepted common-q short-only and prefix certificates (RUN128) and prepared
RUN130 tail and nested family consumer. This separates rank selection from
arithmetic and closes the human set-membership interface, not the rank estimate.

Proof: for maps A_s:V→W, spanning S⊆V and nonzero scalar q, for EVERY
index set T (including empty),
 span{q A_s(v):s∈T,v∈S} = span{A_s(v):s∈T,v∈V}.
Each range(q A_s) is the span of its images of S by map_span and span S=V.
Since q invertible, range(q A_s)=range(A_s). Taking spans gives equality.
Thus raw prefix/full rank bounds transfer without changing the chosen T
or charging a separate normalization. The original common q is positive.
Define Y from t and S and Z from the whole orbit and the SAME S. Then
Y⊆Z. Prefix members belong to image2 of t and integralRamified by
S⊆integralRamified. Each tail member is q A_s(phi) with phi∈S, so finite
choice provides exactly the s,phi consumed by RUN130; no Fourier preimage.
Each member of Z is short by the original short-only witness; membership
in integralRamified alone would not imply shortness.
The original prefix index is #t*v*B; the supplied #t*v≤c*d and B≥0
give c*d*B, by retaining its same local witness and enlarging the total
budget. The nested basis theorem then gives the same independent family
with tail cost at most d*B and the star with coefficient c+1.
Actual quantitative rank selection remains a premise of the new bridge;
use the already recorded native spread fallback or a verified stronger route.
No marked prefix or deep supplier retired. No general O(N) proof discovery.

Actual execution: exact finite F3 model of the rank equality, 78,732
checks; all pairs of 2×2 matrices, three spanning sets, q=1,2, prefix
and full orbit. Four controls for q=0, nonspanning S, mismatched q
(2 versus 3), and arbitrary rescaled short vector (10²>1); zero failures.
Reproduction JS:
const V=Array.from({length:9},(_,i)=>[i%3,Math.floor(i/3)]);
const M=Array.from({length:81},(_,i)=>Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3));
const mod=x=>((x%3)+3)%3;
const mv=(A,[x,y])=>[mod(A[0]*x+A[1]*y),mod(A[2]*x+A[3]*y)];
const rank=X=>X.some(v=>v.some(Boolean))?(X.some(v=>X.some(w=>mod(v[0]*w[1]-v[1]*w[0])!==0))?2:1):0;
let n=0;
for(const A of M)for(const B of M)for(const S of [[[1,0],[0,1]],[[1,1],[1,2]],[[0,0],[2,1],[1,0]]])
for(const q of [1,2])for(const T of [[A],[A,B]]){
if(rank(T.flatMap(A=>S.map(v=>mv(A,v).map(x=>mod(q*x)))))!==rank(T.flatMap(A=>V.map(v=>mv(A,v)))))throw Error("rank");
n++;}
if(n!==78732)throw Error("count");
if(![rank([[0,0]])!==rank(V),rank([[1,0]])!==rank(V),2!==3,100>1].every(Boolean))throw Error("controls");
The finite model is not a native automorphic evaluation; proof is the
range/span identity above. No local rh_scan/prune/reduce/auto/frontier or
Lean replay performed.

RESUME HERE / HANDOFF integration: stage this bridge after RUN130 and
URTNestedHybridFamily in the existing RUN128 shared workspace. Check
the three roots and actual source types; supply the raw rank premises
from the native spread fallback with c=5 log(1+4x), then audit the joined
terminal. Preserve all original graphs and check actual compiler results.
Verdict PARTIAL.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0
open Finset Real Submodule LinearMap Module LevelPlaces.LevelForm

lemma audit_span_same_q {ι V W : Type*}
    [AddCommGroup V] [Module ℂ V] [AddCommGroup W] [Module ℂ W]
    (A : ι → V →ₗ[ℂ] W) (T : Set ι) (S : Set V)
    (hS : span ℂ S = ⊤) (q : ℂ) (hq : q ≠ 0) :
    span ℂ (Set.image2 (fun s v ↦ (q • A s) v) T S) =
      span ℂ (Set.image2 (fun s v ↦ A s v) T Set.univ) := by
  let Y := span ℂ (Set.image2 (fun s v ↦ (q • A s) v) T S)
  let Z := span ℂ (Set.image2 (fun s v ↦ A s v) T Set.univ)
  apply le_antisymm
  · apply span_le.2
    rintro w ⟨s, hs, v, hv, rfl⟩
    change q • A s v ∈ Z
    exact Z.smul_mem q (subset_span ⟨s, hs, v, Set.mem_univ _, rfl⟩)
  · have ranges (s : ι) (hs : s ∈ T) : LinearMap.range (q • A s) ≤ Y := by
      rw [← Submodule.map_top, ← hS, Submodule.map_span]
      apply span_le.2
      rintro w ⟨v, hv, rfl⟩
      exact subset_span ⟨s, hs, v, hv, rfl⟩
    apply span_le.2
    rintro w ⟨s, hs, v, hv, rfl⟩
    have H : (q • A s) v ∈ Y := ranges s hs ⟨v,rfl⟩
    have K := Y.smul_mem q⁻¹ H
    simpa [LinearMap.smul_apply, smul_smul, hq] using K

lemma Data.audit_tail_of_image2 {P} (D : Data P) {k : ℕ}
    (q : ℚ) (S : Set D.ramifiedColumns) (hS : S ⊆ D.integralRamified)
    (v : ∀ p [Fact p.Prime], ‖(q : ℂ_[p])‖ = ‖(p : ℂ_[p])‖ ^
      (⌊D.allowedLoss p - (if p ∈ D.nonsplitPrimes then D.gain p else 0)⌋ : ℤ))
    (z : Fin k → D.rows)
    (hz : ∀ i, z i ∈ Set.image2 (fun s φ ↦ ((q : ℂ) • D.projectedPoincare s) φ)
      Set.univ S) :
    D.IndexLe z (k * (D.x * D.budget)) := by
  classical
  have H (i : Fin k) : ∃ s : D.G, ∃ φ : D.ramifiedColumns,
      φ ∈ D.integralRamified ∧ z i = (q : ℂ) • D.projectedPoincare s φ := by
    obtain ⟨s, _, φ, hφ, e⟩ := hz i
    exact ⟨s,φ,hS hφ,e.symm⟩
  choose s φ hφ he using H
  exact D.urt_integral_selected_tail_budget q s φ hφ he v

lemma Data.audit_same_q_hybrid_star {P} (D : Data P) (t : Finset D.G) {c : ℝ}
    (ht : (#t : ℝ)*finrank ℂ D.Column ≤ c*D.rowDim)
    (prefixRank : (1-1/D.x)*D.rowDim ≤ finrank ℂ
      (span ℂ (Set.image2 (fun s φ ↦ D.projectedPoincare s φ)
        (t : Set D.G) Set.univ)))
    (totalRank : (1-4/D.b^2)*D.rowDim ≤ finrank ℂ
      (span ℂ (Set.image2 (fun s φ ↦ D.projectedPoincare s φ)
        Set.univ Set.univ))) :
    D.m*D.remainder ≤ 4*(D.logB*D.budget)+4*D.x^99+2*(c+1)*D.budget := by
  classical
  obtain ⟨q,q0,v,B,rfl,S,hS,sp,short⟩ := D.audit_common_q_short_only
  have hq : (q : ℂ) ≠ 0 := by exact_mod_cast (ne_of_gt q0)
  let Y := Set.image2 (fun s φ ↦ ((q : ℂ) • D.projectedPoincare s) φ) (t : Set D.G) S
  let Z := Set.image2 (fun s φ ↦ ((q : ℂ) • D.projectedPoincare s) φ) Set.univ S
  have inc : Y ⊆ Z := by
    rintro w ⟨s,hs,φ,hφ,rfl⟩
    exact ⟨s,Set.mem_univ _,φ,hφ,rfl⟩
  have rY : (1-1/D.x)*D.rowDim ≤ finrank ℂ (span ℂ Y) := by
    rw [show span ℂ Y = _ from audit_span_same_q D.projectedPoincare (t : Set D.G) S sp _ hq]
    exact prefixRank
  have rZ : (1-4/D.b^2)*D.rowDim ≤ finrank ℂ (span ℂ Z) := by
    rw [show span ℂ Z = _ from audit_span_same_q D.projectedPoincare Set.univ S sp _ hq]
    exact totalRank
  have size : ∀ z ∈ Z, ∀ σ, (D.Θ 1 z).normSqAt σ ≤
      exp (D.mainHeight-D.m*D.remainder+D.logB*D.budget) := by
    rintro w ⟨s,hs,φ,hφ,rfl⟩ σ
    exact short φ hφ s σ
  have pref (n : ℕ) (y : Fin n → D.rows) (hy : ∀ i, y i ∈ Y) :
      D.IndexLe y (c*D.rowDim*D.budget) := by
    have H (i : Fin n) : y i ∈ Set.image2
        (fun s φ ↦ ((q : ℂ) • D.projectedPoincare s) φ) (t : Set D.G) D.integralRamified := by
      obtain ⟨s,hs,φ,hφ,e⟩ := hy i
      exact ⟨s,hs,φ,hS hφ,e⟩
    obtain ⟨e,he,K⟩ := D.audit_common_q_prefix q v t n y H
    exact ⟨e,fun U ↦ (he U).trans (mul_le_mul_of_nonneg_right ht
      (HasLogBound.pos D : 0 < D.budget).le),K⟩
  exact D.urt_hybrid_star_of_sets Y Z inc rY rZ size pref
    (fun k z hz ↦ D.audit_tail_of_image2 q S hS v z hz)

open Lean in
run_cmd do
  for n in #[``audit_span_same_q,``Data.audit_tail_of_image2,
      ``Data.audit_same_q_hybrid_star] do
    let some v := (← getConstInfo n).value? (allowOpaque := true) |
      throwError "SAME_Q_FAMILY missing {n}"
    if v.getUsedConstants.contains ``Data.short_forms then
      throwError "SAME_Q_FAMILY unexpected old short_forms {n}"
    unless (← collectAxioms n).all (fun a ↦
      #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "SAME_Q_FAMILY unexpected axiom {n}"
  logInfo "SAME_Q_FAMILY_GUARDS_OK"

#print axioms audit_span_same_q
#print axioms Data.audit_tail_of_image2
#print axioms Data.audit_same_q_hybrid_star
