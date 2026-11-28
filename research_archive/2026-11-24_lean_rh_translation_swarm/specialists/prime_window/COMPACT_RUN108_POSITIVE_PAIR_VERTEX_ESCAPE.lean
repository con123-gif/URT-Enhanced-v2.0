import Run101PairQuarticCost
import Lean

/-!
# RUN108 — eliminate pair packing on the positive-cost restricted route
28 November 2026. Human conditional derivation and prepared pointwise Lean
adapter; NOT a native replay or RH proof. Credit Alpöge, Sernau, Anthropic
collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS/SWARM/HANDOFF/EXPANSION and current live entries. Recent
peer d90fb8b9 fixed-cutoff CRT result retains fixed-block obstruction;
audit c71fef20 identifies canonical cost positivity; latest branch
inspection d90fb8b9. Existing direct endpoint queue 46163213500 in
progress at inspection; no duplicate job. RUN107 requires warm host and
prior artifacts; not executed here. No native rh_scan/prune/reduce/auto/
frontier or new kernel/graph/axiom evidence claimed.

Actual source interfaces:
- RUN100 blob b5dc0f6289561c097357e69a05998efdd47d751c, normalizedBudget,
  tail, primeError_le_cost; RUN101 blob d658307b7a75b64494e9105bc6175d066c4dc5b5,
  PairGridCost and pair_chord.
- acceleration RUN98 ExactCostAt blob 36b56f4a2ec3b61a913ed134f20772a26f9e3c04.
- RUN105 SharpPackingAt blob ae56ec7bf7cce8e9c8bc6d5659137c4cd7db5920.
- dependency RUN82 blob edfb195d5ef76d7a46b7cadcfa64f9f9cb7c66e9,
  entireL_ne_zero_on_count_escape (eta and beta are independent arguments).
- native PrimeError.lean 63eb3d79d95ad815878e623b96f237240058c8e2,
  ZeroFreeTwist.lean 1d873bd3fef2c4ba301ce38e0469cc1817e6aa11.
- Audit canonicalCost and native_cost_comparison in c71fef20.
  No claim that these prepared peer candidates already compile.

1. Correct previous interpretation of signed geometry. For an actual
ExactCostAt D K witness, n>0, its final inequality implies
K >= 2L + ((d-n)(L+U-H)+dE+2delta)/n = canonicalCost.
The audit proves this canonicalCost >=0 on the SAME D, y, n, delta:
independent-card <= row dimension, empty IndexLe selection implies
delta>=0, E>=0, L>=0, and 2|H|<=U by the native magnitude bounds.
Hence K>=0 for ANY such witness, not just one canonical choice.
With thickness guard the normalized budget B=K/(m a #thick)>=0.
This conclusion uses the audit's source-matched sign inputs, whose
native replacement replay remains outstanding.

2. Fix epsilon in (0,.01) and u(x)=x^(4epsilon-1/2). Define a restricted
good edge {d,e}: fixed eligible parameters P,Q (distinct primes,
common M=18480), and for EVERY sufficiently large integer k, x=k^4,
there exist SAME-record witnesses of PairGridCost P Q (epsilon/2),
with the additional guards T_D>=-u(x), T_E>=-u(x). The guards are on
the actual chosen records. On the audit's deterministic second-scale
subroute they follow eventually from the absolute fixed-modulus tail
bound |T_i|=O(x^-2), retaining logB=x^eta_i, thickness and fixed
eta_i and d,e, and logX1=(10^6 logX)^2. Do NOT transfer row witnesses
from a different endpoint, or assert the lower tail guard for the
unrestricted moving polar endpoint. No upper tail guard is needed
for the following scalar implication.

Since B_D,B_E>=0 and B_D+T_D+B_E+T_E<=2u, each individually satisfies
             primeError(d,M,x) <= B_D+T_D <= 3u,
and likewise for e. This uses a lower bound on the OTHER tail, not
an upper bound. It does not say either prime error is nonnegative.
The pointwise adapter below proves the exact conditional interface.

3. Same final analytic exponent, without a pair Landau theorem.
For fixed d choose one incident restricted-good edge once, before k
grows. Its grid gives R_d(k^4)<=3(k^4)^(4epsilon-1/2) eventually.
On a=k^4<=x<=b=(k+1)^4, k>=1, use the accepted native singleton chord
in reciprocal coordinates 1/x=(1-t)/a+t/b. Its curvature term is
    ((1-t)a+tb-x)/(x phi(M)) = t(1-t)(b-a)^2/(ab phi(M)).
Since b-a<=15k^3, b<=16a, phi(M)>=1, curvature <=225*x^(-1/2).
Both endpoint powers are <=4*x^(4epsilon-1/2), as the exponent is
negative and a>=x/16. Thus R_d(x)<=237*x^(4epsilon-1/2), and for
all sufficiently large x this is <=x^(8epsilon-1/2).
No uniform k threshold over all d is claimed. Constants are absorbed
by positive epsilon slack, with the SAME final beta=1/2+8epsilon.

4. Remove combinatorial packing altogether on this restricted route.
Let S_epsilon be the set of incident primes of all fixed restricted-good
edges (not a family that changes its goodness definition with X).
Sufficient arithmetic target, along cofinal positive epsilon<.01:
  limsup_X # {d in S_epsilon : d<=X} / X^(1-4epsilon/9) = infinity.
Apply RUN82 entireL_ne_zero_on_count_escape with eta=8epsilon/9,
beta=1/2+8epsilon (cutoff EXACT equality). Its actual hypotheses
are satisfied by step 3 and count escape. The native density bad
union is finite-character and O(X^(1-4epsilon/9)). The selected
singleton is fixed before the analytic scale grows; then reuse the
principal modulus-one induction and reflection from RUN106/RUN105.
No pair residual or packing-incidence guard required by this route.
The count exponent is unchanged, not a new zero-density theorem.
A packing witness implies this vertex-count escape for the SAME
restricted good graph: sum of loads =2 sum edge weights<=#vertices
for each finite witness. The converse is NOT a general graph fact:
a star with N leaves has N+1 vertices but fractional matching mass
at most one (load at center). Thus the count target can be weaker
than packing on that graph; no claim strictness for actual prime
edges. Since every good edge already supplies each endpoint, the
edge is merely an optional certificate for a singleton. One can
instead prove the singleton endpoint estimates directly.

5. Executed exact integer tests in connector JS: u=1..5, a,b=0..20,
t,v=-u..u; 15434 tuples satisfying a+b+t+v<=2u, all a+t,b+v<=3u;
70 with equality in at least one bound. Missing nonnegative-cost
control a=100,b=-100,t=v=0,u=1; missing lower-tail control a=100,
b=0,t=0,v=-100,u=1: both satisfy pair budget and violate singleton.
Star graph control N=1000, loads imply fractional mass<=1, versus
1001 incident vertices. These are exact scalar/graph implications,
not tests of actual prime distribution. Search for prior commit
"incident vertices" "pair" returned no match; no novelty claim.

The unrestricted signed pair route remains valid conditionally and
is NOT superseded without lower-tail guards. The restricted route
still needs actual same-record row and cost witnesses or direct
singleton estimates, and count escape. Preserve all A/B/C, original
and reduced graphs, prior proofs and axiom evidence. No closure.

RESUME HERE: at authenticated RUN101/RUN98 workspace, compile the
pointwise adapter with the audit's native_cost_comparison and prove
the exact nonnegative normalizedBudget bridge from ExactCostAt; then
use the already existing singleton endpoint and density consumer.
Do not start a competing cold build or treat the extra lower-tail
guard as proved at arbitrary polar endpoints. HANDOFF prime / audit /
integration / dependency. RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false

open DirichletCharacter Real Finset Filter Data Parameters ZMod Module Nat
namespace RHPrimeWindow108

theorem separate_positive_costs (a b t v u : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ht : -u ≤ t) (hv : -u ≤ v)
    (hs : (a+t)+(b+v) ≤ 2*u) :
    a+t ≤ 3*u ∧ b+v ≤ 3*u := by
  constructor <;> linarith

theorem singleton_bounds_of_pair_cost {P Q : Parameters}
    (D : Data P) (E : Data Q) (K J u : ℝ)
    (hd : towerDeg D.s / D.logB ≤ #D.thick)
    (he : towerDeg E.s / E.logB ≤ #E.thick)
    (hc : RHAcceleration98.ExactCostAt D K)
    (hj : RHAcceleration98.ExactCostAt E J)
    (hK : 0 ≤ RHPrimeWindow100.normalizedBudget D K)
    (hJ : 0 ≤ RHPrimeWindow100.normalizedBudget E J)
    (ht : -u ≤ RHPrimeWindow100.tail D)
    (hv : -u ≤ RHPrimeWindow100.tail E)
    (hs : (RHPrimeWindow100.normalizedBudget D K + RHPrimeWindow100.tail D) +
      (RHPrimeWindow100.normalizedBudget E J + RHPrimeWindow100.tail E) ≤ 2*u) :
    primeError P.d P.N₀ D.x ≤ 3*u ∧ primeError Q.d Q.N₀ E.x ≤ 3*u := by
  obtain ⟨h1,h2⟩ := separate_positive_costs _ _ _ _ _ hK hJ ht hv hs
  exact ⟨(RHPrimeWindow100.primeError_le_cost D K hd hc).trans h1,
    (RHPrimeWindow100.primeError_le_cost E J he hj).trans h2⟩

end RHPrimeWindow108
#print axioms RHPrimeWindow108.separate_positive_costs
#print axioms RHPrimeWindow108.singleton_bounds_of_pair_cost

open Lean in
run_cmd do
  for n in #[``RHPrimeWindow108.separate_positive_costs,
      ``RHPrimeWindow108.singleton_bounds_of_pair_cost] do
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
      throwError "RUN108 unexpected axiom {n}: {axs}"
  let i ← getConstInfo ``RHPrimeWindow108.singleton_bounds_of_pair_cost
  let some v := i.value? (allowOpaque := true) | throwError "missing RUN108 proof"
  unless v.getUsedConstants.contains ``RHPrimeWindow100.primeError_le_cost do
    throwError "missing actual cost supplier"
  logInfo "RUN108_POSITIVE_PAIR_POINTWISE_OK"
