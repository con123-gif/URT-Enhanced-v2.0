import New.Endgame.PrimeError
import Lean

/-!
# Integration — one signed full-prefix Abel equation on a sparse quartic grid
28 November 2026. SOURCE-MATCHED conditional human derivation; Lean scalar
certificate PREPARED, NOT replayed. RH OPEN.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
SWARM, AGENTS, HANDOFF, state/log/protocol and continuity inspected.
Latest peer checkpoints 62c41c7c (tail failure mass), 61678a49 (cumulative
signed quartic cost), 9ad4f3ff (RUN88 primitive chord and smoothed IsPolar),
d433cf27 (fixed pair), ba03414f (C/star kernel receipt), 5dbd8f85 (convex
repair), db200953 (cutoff averaging), aa3258c3 (multiplace replay),
803fdfab (A2), e1b6d0ea (C1), ac14a091 (A1) inspected by commit title/path;
relevant mathematical bodies read. Searches for RH sparse quartic,
cumulative grid, primitive cumulative returned no commit matches. No
claim of literature novelty.

1. Fix the same real-safe eligible prime block B and its positive
normalized log(p)/p weights, with exactly the count, contamination,
fixed-modulus and real-residue guards of audit 17fd8c26 / RUN88
(9ad4f3ff). Fix epsilon in (0,.01), beta0=1/2+4epsilon,
beta=1/2+8epsilon. The block, P_i, and weights never change with k.
Let F(x)=sum_i w_i primeError(P_i.d,M,x), M=18480, phi=totient(M).
Let H(x)=integral_1^x F(y)dy. For each integer k>=k0>=1 select the
same-record row witnesses of audit a94c86d6 (blob 78b423b0c5a71f817c3a3ac97f9b1e644bb4f897),
keeping all native Data, thickness, rank, index, covolume and
reciprocal-height premises. Put x_k=k^4 and C_k equal to that audit's
canonical normalized signed block cost, including every tail:
  C_k=sum_i w_i [ (2L_i+((d_i-n_i)(L_i+U_i-H_i)
                       +d_i E_i+2delta_i)/n_i)/A_i + T_i ].
All A_i>0 and n_i>0, all definitions as in that audit. Its actual
block_from_cost supplies F(x_k)<=C_k; we do NOT assume a pointwise
upper target on C_k. The row witnesses may vary by k, but choose C_k
once for both adjacent cells. No ratio of averaged denominators.

2. New exact Abel integration. From the native finite hinge identity
New/Endgame/PrimeError.lean (blob 63eb3d79d95ad815878e623b96f237240058c8e2),
primeError_eq_sum and lambdaClass_nonneg_and_abs_le, the prior fixed-block
chord holds for a=x_k<=x<=b=x_(k+1), t=b(x-a)/(x(b-a)):
  F(x) <= (1-t)C_k+t C_(k+1)+(x-a)(b-x)/(phi*x^2).
The integral weights on a FULL cell are
  ell_k = (a*b/(b-a))*log(b/a),
  integral(1-t)=ell_k-a, integral(t)=b-ell_k.
They are nonnegative (0<=t<=1); their sum is b-a. Hence exactly
  (ell_k-a)C_k+(b-ell_k)C_(k+1)
   = b C_(k+1)-a C_k - ell_k(C_(k+1)-C_k).
Sum before taking any norm: all intermediate x_k*C_k terms cancel.
Define
  J_N = x_N C_N - x_(k0) C_(k0)
        - sum_(k0<=k<N) ell_k(C_(k+1)-C_k).
This is precisely the FULL-grid Q(x_N) of audit 61678a49, not a
numerical approximation. Keep signed differences and exact log
coefficients. By the audit's chord-error integral (or b-a<=15 k^3,
x>=k^4 and sqrt(x)<=(k+1)^2<=4k^2), for every N>=k0,
  H(x_N) <= H(x_(k0)) + J_N + 450 sqrt(x_N)/phi.
No pointwise estimate on C_k or separately good primes is needed.

3. Strictly weaker grid requirement than the full partial-prefix
criterion of 61678a49. That audit correctly rejects inferring a bound
on Q(x) between grid points from its full-grid values alone. We do
NOT infer such a bound. Instead use RUN88's independent native
primitive curvature: H(x)+x log(x)/phi is convex for x>=1. This follows
from the finite hinge formula by integration on each compact
interval: the derivative of the integrated hinge is the continuous
nondecreasing (1/n-1/x)_+, and the remaining terms after adding
x log(x)/phi are affine. It is the TRUE H, not the signed quadrature
interpolant Q, that has this convexity.

More generally, if a<=x<=b, u=(x-a)/(b-a), then
  H(x) <= (1-u)H(a)+u H(b)+(b-a)^2/(8a phi).
Indeed g(z)=z log z has g''<=1/a on [a,b]; g(z)-z^2/(2a) concave
gives the error <=u(1-u)(b-a)^2/(2a phi). This holds for signed H.

NEW SINGLE SUFFICIENT ARITHMETIC TARGET (fixed B as above):
  J_(N_j) <= C0 (N_j^4)^beta0
for all sufficiently large j in an unbounded strictly increasing
integer sequence N_j with N_(j+1)-N_j <= D N_j^(8epsilon), C0>=0,D>0
fixed for this block. The same-record witness existence at every
intermediate quartic is still required to define J; the numerical
bound is needed ONLY at the sparse checkpoints. No partial-cell
inequality, per-prime eventual-goodness, summability of failure mass,
or new norm is required on this fixed-block route.

Proof: the full-cell estimate gives H(a)<=C1 a^beta0 on checkpoints,
absorbing the initial constant and sqrt(a) since beta0>1/2.
For k=N_j, l=N_(j+1), a=k^4,b=l^4, the gap is <=D k^(8eps)
<=D k (k>=1, 8eps<1). Then
  b-a <= 4 l^3(l-k) <= 4D(1+D)^3 k^(3+8eps)
       = D' a^((1+beta0)/2).
Also b<= (1+D)^4 a. Thus every x between successive checkpoints
satisfies H(x)<= [C1 (1+D)^(4beta0)+D'^2/(8phi)] x^beta0.
Absorb this fixed positive coefficient in x^(beta-beta0) for large x.
Hence H(x)<=x^beta eventually, with coefficient ONE. RUN88's
smoothed IsPolar consumer (still requires its Fubini native proof)
applies to G(v)=exp(-v)H(exp v), meromorphic witness Phi(s)/s,
residue r(s)/s. The real sign is unchanged for s>beta>0 and
division by rho is nonzero on Re rho>beta. Native IsPolar.landau
(blob 6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9) then forces the
same residue vanishing. The fixed-block contamination contradiction
and all-tolerance reflection from the prior audit remain as before.
This is a human sufficient reduction, not native smoothing replay
or a proof of the displayed J estimate. Do not mix it with the
singleton-eventual criterion of 62c41c7c, which still needs its own
tail-failure proof if used instead.

4. Sharp guards / failed alternatives.
- Partial Q(X) excursions may be arbitrarily positive even when full
  cells have negative mean; retain the negative control of 61678a49.
  We bypass it using H's curvature, not by dropping a required premise
  from the audit's original Q(X) statement.
- Arbitrarily distant checkpoints without spacing are insufficient
  by this convexity argument. For g(z)=z log z, on [a,2a] take
  H(z)=linear_interpolant(g)(z)-g(z), a semiconvex model with zero
  endpoints. At the midpoint H>=a/16 by g''>=1/(2a), too large
  for O(a^beta0), beta0<1. This is a model control, not primeError.
- Fixed B, same weights, common M, positive denominator inside the
  sum, all row witnesses, exact log coefficients and all original
  residue guards retained. No assumption of RH and no Main import.

5. Actual verification and receipts.
Local command -v lean/lake empty, no fresh Lean/CI execution. Previous
factorized bottom module remains PREPARED; its native verification
needs the shared retained FiniteSystem workspace. Registered convex
diagnostic repair receipt and C2 six-root repair receipt returned 404,
no acceptance or failure inferred. Independently fetched actual C2
receipt compute/rh-compact-c2-path-repair-20261128/outputs/run92/
run92_squared_star_results.json on cathedral-research-state, blob
2abb3bb8dd82f435a03f05a8e58fa8ffb62d4831, run 46131256694:
C2SquaredStarMinimal compiler exit 0 in 24.33s, six standard-axiom
reports, guard_observed=true; all_requested_checks_ok=false and
full_RH_replay=false. Graph execution still incomplete. Retain its
normal-kernel scope only. No new native scan/prune/reduce/auto/frontier
execution or transitive graph deletion. Existing original/reduced
graphs and all A/B/C obligations preserved.

Executed local Python exact Fraction regression: 4900 cell identities,
9837 signed Abel prefixes, 150 exact integer sparse-gap controls,
one negative partial-prefix control. Reproducer:
from fractions import Fraction as F
from itertools import product
for k in range(1,21):
 a,b=k**4,(k+1)**4
 for t in [F(0),F(1,7),F(1,2),F(6,7),F(1)]:
  L=a+t*(b-a)
  for c,d in product(range(-3,4),repeat=2):
   assert (L-a)*c+(b-L)*d==b*d-a*c-L*(d-c)
for n in range(1,8):
 x=[(j+1)**4 for j in range(n+1)]
 L=[F(x[j]+x[j+1],2) for j in range(n)]
 for C in product([-2,0,3],repeat=n+1):
  Q=sum((L[j]-x[j])*C[j]+(x[j+1]-L[j])*C[j+1] for j in range(n))
  assert Q==x[-1]*C[-1]-x[0]*C[0]-sum(L[j]*(C[j+1]-C[j]) for j in range(n))
for m in range(1,51):
 k=m**25
 for gap in [1,m,3*m]:
  b=(k+gap)**4;a=k**4
  assert gap<=3*m
  assert b-a<=4*4**3*3*k**3*m
  assert (b-a)**2<=(4*4**3*3)**2*k**6*m**2
assert F(4,1)/F(7,6)-3>0
These are checks of exact scalar identities (ell arbitrary in the cell),
not tests of the prime distribution, the asymptotic J budget, or Lean.

RESUME HERE: stage the existing RUN88 smoothed IsPolar proof and
this full-prefix certificate in the authenticated analytic workspace;
first verify the true primitive convexity and full-cell integration
from primeError_eq_sum, then the Abel prefix / sparse checkpoint
consumer below. Do not duplicate the existing C2 or convex repair
jobs. Keep the arithmetic J estimate explicitly OPEN. HANDOFF
integration/dependency/audit/prime/math.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Finset
namespace RHIntegrationSparseAbel

theorem full_cell (a b ell c d : ℝ) :
    (ell-a)*c+(b-ell)*d = b*d-a*c-ell*(d-c) := by ring

/-- Translate k0 to zero in the sequence; all signs are retained. -/
theorem abel_prefix (x ell C : ℕ → ℝ) (N : ℕ) :
    (∑ k ∈ Finset.range N, ((ell k-x k)*C k+
      (x (k+1)-ell k)*C (k+1))) =
      x N*C N-x 0*C 0-
      (∑ k ∈ Finset.range N, ell k*(C (k+1)-C k)) := by
  induction N with
  | zero => simp
  | succ N ih =>
    simp only [Finset.sum_range_succ, ih, Nat.succ_eq_add_one]
    ring

/-- Telescoping integrated cell upper bounds. E is a cumulative
error majorant; no bound on individual signed costs is assumed. -/
theorem prefix_upper (H Q E : ℕ → ℝ) (c : ℝ)
    (h0 : H 0 ≤ c+Q 0+E 0)
    (hstep : ∀ k, H (k+1)-H k ≤ Q (k+1)-Q k+(E (k+1)-E k)) :
    ∀ k, H k ≤ c+Q k+E k := by
  intro k
  induction k with
  | zero => exact h0
  | succ k ih =>
    have hs := hstep k
    change H (k+1) ≤ c+Q (k+1)+E (k+1)
    linarith

/-- Primitive chord transport with both endpoints bounded by a common
scale-dependent U. The actual semiconvex H supplies hch. -/
theorem sparse_chord (t Ha Hb Hx U V : ℝ)
    (ht : 0 ≤ t) (ht1 : t ≤ 1)
    (ha : Ha ≤ U) (hb : Hb ≤ U)
    (hch : Hx ≤ (1-t)*Ha+t*Hb+V) : Hx ≤ U+V := by
  have h1 := mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr ht1)
  have h2 := mul_le_mul_of_nonneg_left hb ht
  linarith

end RHIntegrationSparseAbel

#print axioms RHIntegrationSparseAbel.full_cell
#print axioms RHIntegrationSparseAbel.abel_prefix
#print axioms RHIntegrationSparseAbel.prefix_upper
#print axioms RHIntegrationSparseAbel.sparse_chord

open Lean in
run_cmd do
  for n in #[``RHIntegrationSparseAbel.full_cell,
      ``RHIntegrationSparseAbel.abel_prefix,
      ``RHIntegrationSparseAbel.prefix_upper,
      ``RHIntegrationSparseAbel.sparse_chord] do
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "Sparse Abel unexpected axiom {n}: {axs}"
  logInfo "SPARSE_ABEL_SCALAR_GUARDS_OK"
