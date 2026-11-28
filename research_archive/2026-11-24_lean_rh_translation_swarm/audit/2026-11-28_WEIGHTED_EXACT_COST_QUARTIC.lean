import Run101PairQuarticCost
import Lean

/-!
# Audit — eliminate individual signed budget witnesses at the weighted block caller
28 November 2026. SOURCE-MATCHED HUMAN DERIVATION / PREPARED Lean, not replayed.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS/SWARM/HANDOFF and relevant state/protocol inspected. Latest head
21074036870d8529aedd4fb593898e971b7b7edf; peer prime RUN103 797c1647,
RUN100 b5dc0f6289561c097357e69a05998efdd47d751c, RUN101
d658307b7a75b64494e9105bc6175d066c4dc5b5, acceleration RUN98
36b56f4a2ec3b61a913ed134f20772a26f9e3c04. Previous audit 17fd8c26
fixed-block contamination is retained. This is not a new count relaxation:
connect that actual caller to the reciprocal-height/rank budget, removing
all independently chosen per-prime numerical cost witnesses.

## 1. Exact cancellation at the native selected-record interface
For each fixed parameter P_i with common N0=M=18480, at a given quartic
x=k^4 choose its OWN Data D_i with x common and thickness guard
towerDeg D_i.s / D_i.logB <= #D_i.thick. Choose n_i>0 independent rows
y_i, IndexLe y_i delta_i, and all-conjugate squared covolume upper bound
exp(n_i*(H_i - m_i*remainder_i + L_i)) as in ExactCostAt.
All dimensions and row witnesses may vary with k and i.
Use d_i=rowDim, H_i=mainHeight, L_i=logB*budget,
E_i=m_i^2*t_i*x_i^999, U_i=x1_i^2*b_i^2+x_i^99+4E_i,
A_i=m_i*a_i*#thick_i>0. Note d_i here is a row dimension,
NOT the auxiliary prime P_i.d. The native exact C supplier gives
 d_i(H_i-L_i-E_i) <= n_i(H_i-S_i+L_i)+2delta_i+(d_i-n_i)U_i
where S_i=m_i*remainder_i. Rearranging, WITHOUT a norm:
 S_i <= K_i^* := 2L_i+[(d_i-n_i)(L_i+U_i-H_i)+d_i E_i+2delta_i]/n_i.
This is exactly the least numerical K satisfying the last inequality of
ExactCostAt for those SAME witnesses; no optimization across different
records is implicit. Positivity n_i is needed. No sign on H_i, S_i,
or the signed rank-deficit term is assumed.
Use RUN98 remainder_bridge and RUN100 primeError_le_cost:
 R_i(x) <= K_i^*/A_i + T_i,
 T_i=R_{P_i.d,M}(x1_i)-towerDeg D_i.s/#D_i.thick*R_{P_i.d,1}(x1_i).
In particular the two independently selected numerical budgets in RUN101
are unnecessary, and the general fixed block does not require them either.

## 2. One actual signed aggregate condition, only on quartic scales
Fix the eligible block B before k varies; fix all P_i, one per prime,
and fixed normalized weights w_i=(log p_i/p_i)/sum_B(log p/p)>0.
For each sufficiently large k, require the above same-record row witnesses
and the single estimate
    sum_{i in B} w_i [2L_i/A_i
      + ((d_i-n_i)(L_i+U_i-H_i)+d_i E_i+2delta_i)/(n_i A_i) + T_i]
      <= (k^4)^(4epsilon-1/2).
This suffices; no separate per-prime budget inequality or polar tail bound.
Use exact normalized coefficients BEFORE aggregating and no absolute
values on the signed terms. Different A_i cannot be dropped. The native
reciprocal lower bound and row hypotheses are NOT supplied by averaging.
Equivalently insert the canonical K_i above into the finite weighted
sum of RUN100 inequalities. This is an actual source-level supplier
junction, not a proof of existence of those rows or of the displayed sum.

## 3. Quartic -> all real for the SAME fixed weighted block
Native PrimeError.lean blob 63eb3d79d95ad815878e623b96f237240058c8e2,
lambdaClass_nonneg_and_abs_le, primeError_eq_sum, give the chord:
R_i(x) <= (1-t)R_i(a)+tR_i(b)+c,
1/x=(1-t)/a+t/b, c=((1-t)a+tb-x)/(x*phi(M)), 0<=t<=1.
Because M is common, c is the SAME for every i. Multiply by fixed
w_i>=0 and sum, using sum w_i=1. Thus F=sum w_i R_i has the identical
chord, not |B| times its error. Apply the actual RUN87 quartic_cover
(as used by RUN101) with epsilon in (0,0.01) and the stipulated
grid exponent 4epsilon-1/2, giving F(x)<=x^(8epsilon-1/2)
eventually. Use previous audit 17fd8c26 real-safe block and its
logarithmic multiplicity/density argument at beta=1/2+8epsilon.
The normalized aggregate on quartics is therefore a sufficient
arithmetic target for RH, with all retained quantifiers. This does not
prove the sum or claim that it is easier than the old A/B/C route.
The weights and P_i may depend on the initially selected block and
epsilon, not on k. The row witnesses may depend on k.
Do not use a common normalization across data, or change weights
between adjacent endpoints. The latter invalidates both interpolation
and the fixed meromorphic witness.

## 4. Verification actually executed
Local Python Fraction regression, no Lean executable (command -v lean/lake
both empty). 5670 exact canonical-cost cancellations and 50625 exact
weighted scalar cases, zero failures, 47430 cases with an individual
strictly exceeding the weighted mean. Two negative controls:
raw cost 2 + (-2)=0 but normalized 2/1-2/2=1>0;
two affine chord functions with endpoints (0,4),(4,0) both midpoint 2,
changing weights to select zero at each endpoint gives invalid 2<=0.
Reproduce:
```python
from fractions import Fraction as F
from itertools import product
for d,n,H,L,E,U,de in product(range(1,5),range(1,5),range(-3,4),range(3),range(3),range(3),range(3)):
 if n>d: continue
 A=(d-n)*(L+U-H)+d*E+2*de
 K=2*L+F(A,n)
 assert n*(K-2*L)==A
 S=H+L+F(2*de+(d-n)*U-d*(H-L-E),n)
 assert S==K
for w1,w2,A1,A2 in product(range(1,4),repeat=4):
 for K1,K2,T1,T2 in product(range(-2,3),repeat=4):
  w=F(w1,w1+w2); v=1-w
  s1=F(K1,A1)+T1; s2=F(K2,A2)+T2
  U=w*s1+v*s2
  assert w*(s1-1)+v*s2<=U
assert F(2,1)+F(-2,2)>0
assert 2>F(0+0,2)
```
These are scalar checks only. RUN99 actual state status
294e96059d7723a0ca2162d790ff0d7aeb5dea6b reports ERROR in peer compilation
(run 46129085575, 09:36:01 UTC); registered RUN102 repair status still 404.
No fresh native kernel, graph, rh_scan/prune/reduce/auto/frontier execution.
Preserve prior old/new graph files and all axioms/unresolved obligations;
new graph is source-level only: same-record C rows -> exact canonical
cost -> fixed block normalized mean -> common chord -> quartic_cover
-> fixed real-safe weighted residue/Landau -> RH. No Main import.
No new cold build or workflow/schedule change.

RESUME HERE: after accepted RUN98SelectedReciprocalSupplier,
RUN100PairExactCost and RUN101PairQuarticCost objects exist, compile this
module in their authenticated workspace and audit its three roots,
including the weighted chord. Then use the same fixed-block arithmetic
target to estimate the SIGNED rank-deficit/height sum; do not reintroduce
individual K_i or claim that the scalar checks prove that estimate.
HANDOFF prime/math/integration/dependency. PARTIAL; RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open DirichletCharacter Real Finset Filter Data Parameters ZMod Module Nat
open LinearMap Submodule LevelPlaces.LevelForm

namespace RHAuditWeightedCost

noncomputable def canonicalCost {P : Parameters} (D : Data P) (n : ℕ) (δ : ℝ) : ℝ :=
  2*(D.logB*D.budget) +
  (((D.rowDim : ℝ)-(n : ℝ)) *
    (D.logB*D.budget +
      (D.x₁^2*D.b^2+D.x^99+4*((D.m : ℝ)^2*D.t*D.x^999)) -
      D.mainHeight) +
    D.rowDim*((D.m : ℝ)^2*D.t*D.x^999)+2*δ)/(n : ℝ)

theorem canonical_exactCost {P : Parameters} (D : Data P) (n : ℕ)
    (y : Fin n → D.rows) (δ : ℝ) (hn : 0 < n)
    (hi : LinearIndependent ℂ y) (hI : D.IndexLe y δ)
    (hV : ∀ σ, covolumeSq (D.Θ 1 ∘ y) σ ≤ exp
      (n*(D.mainHeight-D.m*D.remainder+D.logB*D.budget))) :
    RHAcceleration98.ExactCostAt D (canonicalCost D n δ) := by
  refine ⟨n,y,δ,hn,hi,hI,hV,?_⟩
  have hnr : (n : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hn)
  unfold canonicalCost
  apply le_of_eq
  field_simp [hnr] <;> ring

noncomputable def blockMean {ι : Type*} (B : Finset ι)
    (P : ι → Parameters) (w : ι → ℝ) (x : ℝ) : ℝ :=
  ∑ i ∈ B, w i * primeError (P i).d (P i).N₀ x

theorem block_from_cost {ι : Type*} (B : Finset ι)
    (P : ι → Parameters) (D : ∀ i, Data (P i))
    (w : ι → ℝ) (n : ι → ℕ) (δ : ι → ℝ) (x U : ℝ)
    (hw : ∀ i ∈ B, 0 ≤ w i)
    (hx : ∀ i ∈ B, (D i).x = x)
    (ht : ∀ i ∈ B, towerDeg (D i).s / (D i).logB ≤ #(D i).thick)
    (hc : ∀ i ∈ B, RHAcceleration98.ExactCostAt (D i)
      (canonicalCost (D i) (n i) (δ i)))
    (hs : (∑ i ∈ B, w i *
      (RHPrimeWindow100.normalizedBudget (D i) (canonicalCost (D i) (n i) (δ i)) +
        RHPrimeWindow100.tail (D i))) ≤ U) :
    blockMean B P w x ≤ U := by
  unfold blockMean
  apply le_trans _ hs
  apply Finset.sum_le_sum
  intro i hi
  have h := RHPrimeWindow100.primeError_le_cost (D i)
    (canonicalCost (D i) (n i) (δ i)) (ht i hi) (hc i hi)
  rw [hx i hi] at h
  exact mul_le_mul_of_nonneg_left h (hw i hi)

theorem block_chord {ι : Type*} (B : Finset ι)
    (P : ι → Parameters) (w : ι → ℝ) (M A : ℕ)
    (a b x t : ℝ) (hw : ∀ i ∈ B, 0 ≤ w i)
    (hnorm : ∑ i ∈ B, w i = 1) (hM : ∀ i ∈ B, (P i).N₀ = M)
    (ha : 0 < a) (hb : 0 < b) (hx0 : 0 < x)
    (hA : a ≤ A) (hB : b ≤ A) (hX : x ≤ A)
    (ht : 0 ≤ t) (ht1 : t ≤ 1) (hx : 1/x = (1-t)/a+t/b) :
    blockMean B P w x ≤ (1-t)*blockMean B P w a +
      t*blockMean B P w b + ((1-t)*a+t*b-x)/x/(Nat.totient M : ℝ) := by
  let c := ((1-t)*a+t*b-x)/x/(Nat.totient M : ℝ)
  unfold blockMean
  calc
    _ ≤ ∑ i ∈ B, w i * ((1-t)*primeError (P i).d (P i).N₀ a +
        t*primeError (P i).d (P i).N₀ b+c) := by
      apply Finset.sum_le_sum
      intro i hi
      have h := RHPrimeWindow84.primeError_chord (P i).d (P i).N₀ A
        a b x t ha hb hx0 hA hB hX ht ht1 hx
      have hcor : ((1-t)*a+t*b-x)/x/(Nat.totient (P i).N₀ : ℝ) = c := by
        simp [c,hM i hi]
      rw [hcor] at h
      exact mul_le_mul_of_nonneg_left h (hw i hi)
    _ = ∑ i ∈ B, ((1-t)*(w i*primeError (P i).d (P i).N₀ a) +
        t*(w i*primeError (P i).d (P i).N₀ b)+c*w i) := by
      apply Finset.sum_congr rfl
      intro i hi
      ring
    _ = _ := by
      simp only [Finset.sum_add_distrib, ← Finset.mul_sum, hnorm, mul_one, c]

end RHAuditWeightedCost

#print axioms RHAuditWeightedCost.canonical_exactCost
#print axioms RHAuditWeightedCost.block_from_cost
#print axioms RHAuditWeightedCost.block_chord

open Lean in
run_cmd do
  for (n, req) in #[
    (``RHAuditWeightedCost.canonical_exactCost, #[]),
    (``RHAuditWeightedCost.block_from_cost, #[``RHPrimeWindow100.primeError_le_cost]),
    (``RHAuditWeightedCost.block_chord, #[``RHPrimeWindow84.primeError_chord])] do
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "weighted cost unexpected axiom {n}: {axs}"
    let i ← getConstInfo n
    let some v := i.value? (allowOpaque := true) | throwError "missing value {n}"
    unless req.all (fun a => v.getUsedConstants.contains a) do
      throwError "weighted cost missing direct supplier {n}"
  logInfo "WEIGHTED_EXACT_COST_GUARDS_OK"
