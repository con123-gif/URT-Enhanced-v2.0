import New.Endgame.PrimeError
import Lean

/-!
# Integration — remove the signed Abel coefficients from the actual positive rank/index route
28 November 2026. SOURCE-MATCHED conditional human argument; scalar Lean
certificate PREPARED, not compiled. RH OPEN. Compact pin
lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, current peer list and relevant source files.
Relevant peers c71fef20 (canonical positive cost), e1726685 (selected
severity finite-block cutoff), 4715489f (independent weighted sieve),
db3cd3d4 (accepted B3 receipts, exact multi-place replay), 8a84d247
(current spine). The integration directory was searched for prior dyadic,
quartic, sparse, rank-index and cumulative filenames. This is the
positive deterministic-endpoint subroute of the earlier sparse Abel
certificate 04a1d0ee, not a duplicate of the selected-severity route.

## 1. Use the actual sign correction

Fix the SAME finite real-safe eligible block, positive normalized weights
w_i, modulus M=18480, prime parameters P_i, and native tolerances eta_i
in (0,4 epsilon/5] BEFORE the quartic scale grows. Set beta0=1/2+4epsilon,
beta=1/2+8epsilon, 0<epsilon<.01. Keep all original residue, count,
selected-record and short independent row / IndexLe / reciprocal-height
premises of audit c71fef20 and its antecedents.

At x_k=k^4, use the SAME deterministic-endpoint records and witnesses
in every expression, with log x1=(10^6 log x)^2. The audit gives
K_i/ A_i between P_i^cost/(2 A_i) and 3 P_i^cost/A_i, where
P_i^cost=L_i+I_i+r_i(L_i+U_i), A_i=m_i*a_i*#thick_i>0,
I_i=delta_i/n_i>=0, r_i=(d_i-n_i)/n_i>=0, U_i>=0 and L_i>=0.
The superscript cost distinguishes this proxy from native Parameters P_i.
It follows from the native short-form / crude magnitude / scale guards
and the same C witness; not from positivity of primeError.
Define
  R_k = sum_i w_i (I_i+r_i(L_i+U_i))/A_i >= 0,
  B_k = sum_i w_i L_i/A_i >=0,
  C_k = sum_i w_i K_i/A_i + T_k.
Then (R_k+B_k)/2 <= C_k-T_k <= 3(R_k+B_k).
The audit bounds B_k <= phi(M) x_k^(beta0-1) using m>=sqrt(x),
f=phi(M)*towerDeg, #thick>=towerDeg/logB, logB=x_k^eta_i.
Retain the deterministic-endpoint fixed-modulus absolute tail premise
|T_k|=O(k^-8), established in the prior audit conditional on those
records and fixed-modulus PNT estimate. Do not replace it by only
T_k<=0. Do not move old witnesses to a different endpoint.

## 2. Replace exact logarithmic quadrature by a simple positive sum

Native PrimeError.lean blob 63eb3d79d95ad815878e623b96f237240058c8e2:
primeError_eq_sum, lambdaClass_nonneg_and_abs_le. On a full cell
a=k^4, b=(k+1)^4, let h=b-a, u=(x-a)/h, t=b(x-a)/(xh).
Then u<=t<=1, (1-u)/16<=1-t<=1-u since b/a<=16. The actual
chord bound of 04a1d0ee for fixed weighted primeError is
 F(x)<= (1-t) C_k+t C_(k+1)+(x-a)(b-x)/(phi(M)*x^2).
For completeness, the hinge part is convex in 1/x and the chord error
of -log x is bounded by applying log y<=y-1 to y=a/x and b/x;
(1-t)a+t b-x=(x-a)(b-x)/x. The constant term is unchanged.
The normalized positive weights have sum one.

Write alpha_k=integral(1-t), gamma_k=integral(t) over [a,b].
Direct pointwise comparison before integration gives
 h/32<=alpha_k<=h/2, h/2<=gamma_k<=h, alpha_k+gamma_k=h.
No approximation to the logarithm is needed. Since
 4k^3<=h<=15k^3 and (k+1)^3<=8k^3 for k>=1,
 alpha_k>=k^3/8, gamma_k>=(k+1)^3/4.
Both upper coefficients are at most 15k^3.
For any nonnegative sequence R, any N>k0>=1, define
 Q_R(N)=sum_(k0<=k<N) [alpha_k R_k+gamma_k R_(k+1)],
 S_R(N)=sum_(k0<=k<=N) k^3 R_k.
Summing the two endpoint inequalities (endpoints occur once, interiors
twice) yields the exact uniform comparison
                     S_R(N)/8 <= Q_R(N) <= 30 S_R(N).       (D)
The partial-cell quadrature of R is nonnegative and at most the full
prefix quadrature at the next grid point. This is NOT true for signed C.
No logarithmic coefficient, Abel difference, or curvature interpolation
across large gaps is required for the positive rank/index component.

## 3. Single replacement sufficient arithmetic condition

For all sufficiently large dyadic indices j, establish
    sum_(2^j<=k<2^(j+1)) k^3
       sum_i w_i/A_(i,k) *
           [delta_(i,k)/n_(i,k)
            + (d_(i,k)-n_(i,k))/n_(i,k) * (L_(i,k)+U_(i,k))]
          <= C * 2^(4 beta0 j),                            (SHELL)
with fixed C>=0 on this fixed finite block. The underlying witnesses
at every sufficiently large quartic remain necessary, and must be
consistent when a cell endpoint is used twice. There is no requirement
of a pointwise bound on R_k. The scale sum, not a new count over primes,
is the only changed target.

Since beta0>0, geometric summation of completed dyadic shells shows
S_R(N)=O(N^(4 beta0)) for EVERY N, including arbitrary prefixes within
a shell (use R_k>=0 and the bound on its full shell). Conversely such
a prefix bound implies (SHELL) with a fixed factor 2^(4 beta0).
Thus dyadic positive-prefix checks or (SHELL) are equivalent, up to
fixed constants, to a full-grid positive quadrature bound by (D).
In particular unlike the signed sparse criterion in 04a1d0ee,
a fixed multiplicative gap in k is now permitted. This is not
inference of a signed interpolant bound from signed sparse samples.

Use the actual cell chord with C_k<=3(R_k+B_k)+T_k, integrate on
[1,X] (absorb the finite initial interval), and bound the positive
partial quadratures by their complete prefix through N=ceil(X^(1/4)).
The B part is O(X^beta0) by the prior fixed-tolerance bound; the
absolute tail part is O(1) because h<=15k^3 and |T_k|=O(k^-8).
The nonnegative chord error integrates to O(sqrt(X)) as in 04a1d0ee
(or h^3/(6 phi(M) a^2)<=15^3 k/(6 phi(M)) per full cell).
Since N^4<=16X for X>=1, (D) and (SHELL) imply
  integral_1^X F(y)dy <= O_upper(X^beta0) <= X^beta eventually.
The last inequality uses beta>beta0, absorbing a fixed coefficient.
Then the SAME RUN88 smoothed IsPolar/landau consumer, its Fubini
premise and fixed-block residue/contamination argument are still
required; this is not an unconditional RH theorem.

For necessity in the deterministic records route, if the original
signed full-grid quadrature J_N is O_upper(N^(4 beta0)), the lower
bound Q_R(N)/2-O(1)<=J_N implies (D) and (SHELL). The implication
also holds from a cofinal positive-prefix sampling with bounded
successive ratios, because R>=0. An arbitrary sparse sequence
with unbounded ratios gives no such uniform bound.
The positivity audit is essential: e.g. [100,-100,100,-100]
has zero endpoint sum but a large positive intermediate prefix.
The earlier signed Abel identity is valid algebraically, but its
proposed cancellation of canonical geometry costs is not available.
No change to the original A/B/C or selected-energy proof paths.

## 4. Verification and evidence boundary

Actual local command -v lean/lake returned no paths. Executed exact
Python Fraction checks (544 pointwise, 288 cell endpoint, 1 signed
negative control). No new Lean/CI execution or native rh_scan,
rh_prune, rh_reduce, rh_auto, rh_auto_frontier or graph deletion.
Reproducer:
from fractions import Fraction as F
from itertools import product
n=m=0
for k in range(1,33):
 a,b=k**4,(k+1)**4; h=b-a
 assert 4*k**3<=h<=15*k**3
 for j in range(17):
  u=F(j,16); x=a+u*h; t=b*(x-a)/(x*h)
  assert u<=t<=1 and (1-u)/16<=1-t<=1-u
  n+=1
for k in range(1,17):
 h=(k+1)**4-k**4
 for alpha in (F(h,32),F(h,2)):
  gamma=h-alpha
  for p,q in product((0,1,17),repeat=2):
   assert F(k**3,8)*p+F((k+1)**3,4)*q<=alpha*p+gamma*q<=15*k**3*p+15*(k+1)**3*q
   m+=1
p=[100,-100,100,-100]
assert sum(p)==0 and max(sum(p[:j]) for j in range(1,5))>0
assert (n,m)==(544,288)

Freshly retrieved actual B3 accepted receipts at immutable state
dbcaa6459b34924b10c5af7dc64efbfa2af49efa, run 46144613635:
compute/rh-compact-b3-budget-fixedlines-20261128/outputs/
run101_budget_receipt.json blob cf208f092205206b24a94885044d9bcd671cf9f6
(exit 0, 3 standard-axiom declarations, 45026 nodes, 1042574 edges,
zero missing, six guards true);
fixedlines/run101_fixedlines_receipt.json blob
23d3e5bd809305d812da6fe3ea6e986bb3acf5b8
(exit 0, original/restricted-depth statement markers, 75204 nodes,
2052429 edges, zero missing, five guards true, two standard axiom
reports). Both new_Lean_execution=true, all_requested_checks_ok=true,
full_RH_replay=false. These accept the individual budget/fixed-line
replacements only. Exact multi-place replay already queued by
db3cd3d4; do not duplicate it. RUN109 native endpoint join status,
six_root_comparison and run92 receipt returned 404; no inference
of failure or success. Preserve all source pins and original/reduced
graphs. All original root obligations remain OPEN.

RESUME HERE: use the existing audit's exact deterministic-record
positive-cost interface to instantiate the cell comparison and
dyadic (SHELL) target in the retained PrimeError workspace (reuse
04a1d0ee and c71fef20, no new cold build). Audit and replay the
actual smoothed consumer; the missing arithmetic is the nonnegative
rank-index shell bound, not signed Abel cancellation. In parallel
the already-queued native endpoint and multi-place receipts retain
their existing owners; do not launch duplicate jobs.
HANDOFF integration / audit / prime / math. RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
open Finset
open scoped BigOperators

namespace RHIntegrationPositiveDyadic

/-- Pure scalar cell bound used after the exact positive-cost transport. -/
theorem cell_bounds (k h a g p q : ℝ)
    (hk : 1 ≤ k) (hhlo : 4*k^3 ≤ h) (hhhi : h ≤ 15*k^3)
    (ha : h/32 ≤ a) (hg : h/2 ≤ g) (hs : a+g=h)
    (hp : 0 ≤ p) (hq : 0 ≤ q) :
    k^3/8*p+(k+1)^3/4*q ≤ a*p+g*q ∧
      a*p+g*q ≤ 15*k^3*p+15*(k+1)^3*q := by
  have hk0 : 0 ≤ k := by linarith
  have hk1 : 0 ≤ k+1 := by linarith
  have hcube : (k+1)^3 ≤ 8*k^3 := by
    have ht : k+1 ≤ 2*k := by linarith
    calc
      (k+1)^3 ≤ (2*k)^3 := by gcongr
      _ = 8*k^3 := by ring
  have hcube' : k^3 ≤ (k+1)^3 := by gcongr <;> linarith
  have h0 : 0 ≤ h := by nlinarith [pow_nonneg hk0 3]
  have ha0 : 0 ≤ a := by linarith
  have hg0 : 0 ≤ g := by linarith
  constructor
  · exact add_le_add
      (mul_le_mul_of_nonneg_right (by linarith) hp)
      (mul_le_mul_of_nonneg_right (by linarith) hq)
  · exact add_le_add
      (mul_le_mul_of_nonneg_right (by linarith) hp)
      (mul_le_mul_of_nonneg_right (by linarith) hq)

/-- Nonnegative prefix inclusion is the step that allows a dyadic grid;
    it must not be applied to the original signed cost sequence. -/
theorem positive_prefix_mono (r : ℕ → ℝ) (hr : ∀ k, 0 ≤ r k)
    {m n : ℕ} (hmn : m ≤ n) :
    (∑ k ∈ range m, r k) ≤ ∑ k ∈ range n, r k := by
  exact sum_le_sum_of_subset_of_nonneg (range_mono hmn)
    (fun k _ _ ↦ hr k)

end RHIntegrationPositiveDyadic

#print axioms RHIntegrationPositiveDyadic.cell_bounds
#print axioms RHIntegrationPositiveDyadic.positive_prefix_mono
