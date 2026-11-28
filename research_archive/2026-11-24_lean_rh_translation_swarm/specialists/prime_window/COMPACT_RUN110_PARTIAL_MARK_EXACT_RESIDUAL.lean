import New.Columns.LocalStatement
import Mathlib.Tactic

/-!
# RUN110 — exact residual collision budget, minimum partial marks
28 November 2026. Human source-matched derivation; native candidate
PREPARED, not compiled. Credit Alpöge, Sernau, Claude and collaborators.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission c894234c49cf82dac100631755fe71fc01127a7b; ledger
e517e448ae42f472c3aded1033299db1d18fba82. Read all five mandatory
URT checkpoints, SWARM/HANDOFF/EXPANSION, AGENTS and current spine.
Latest peer c96f2d18 (Selmer order gate), 2cd2c0a2 (coefficient-only
Selmer selection), b4ff7264 (kernel inference) are distinct lanes.
Commit searches "partial mark", "collision", "marked index" returned
no partial-mark commit, existing full/empty branches and marked index.
Prior prime RUN109 90f88525 is the fixed-prime empty-mark obstruction.

Retain native baseline run 46167991747. Retrieved actual terminal
audit at state commit 8cf590a71ded71a5ebd00fbdea29d6fa45c39427,
audit-5.json blob d37774def985d483a16867f2a034044b61da829c:
207825 nodes, 8747620 edges, zero missing, standard three axioms,
no sorryAx/unsafe/partial nodes. Kernel receipt
a8b088f03046dd180861e4427697af3b38b1697a has actual exit 0 for
urt_native_zeta_line and standard axioms, human_assembly_verified=false
and full_RH_replay=false. No change to that baseline or original graphs.

## Source interfaces (actual compact files, retrieved)
New/Curve/LiveSum.lean 3efab3907b063bb2c59d182df981ad62862f8a1b:
35–65 IsShortPrime, loss, ceilLogM, o₀, IsServed, IsCollision, collisionSum.
New/Exchange/CrudeModularData.lean 2be49b2690280e070d21691f8a569fc81e113b2b:
72–98 inducedPlace, IsMarked, IsFullMark, evenPlaces, markExponent.
New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a:
34–35 placeOfInt_mul_mem_tops_iff; 51–68 conjugate transport, full mark
existence, same-or-conjugate iff; 121–154 collision support and old
zero-residual theorem; 168–207 le_jetExponent; 208–222 sum_lowColumns_le.
New/Columns/MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8:
IsMarked.hasType_markOperator, orbit parametrization t, hS, isEven_succ.
New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547:
gaugeLe_markOperator_pow, hasType_prod_markOperator_pow,
gaugeLe_Bmu_of_isMarked (full), gaugeLe_collisionSum (empty),
gaugeLe_pow_jetCeil_smul, exists_indexDvd_Bmu_divisible.
New/Columns/SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473:
allowedLoss, sum_allowedLoss_mul_log_le.

## Branch 1: exact residual before norms
Fix native D and served p<x₁, o=D.o₀ p positive odd, T=#tops,
a=D.a, m=D.m, B=D.logB, f=D.f, L=D.loss p, G=D.gain p.
For any IsMarked Λ, let U count tops τ with BOTH inducedPlace τ
and its conjugate outside Λ. Put E=evenPlaces Λ.
At a positive exponent e, IsCollision p E τ e implies e odd,
o|e, and τ a top. Conversely for any top τ and positive odd e
with o|e, placeOfInt_mul_mem_tops_iff ensures the destination
is a top, and inducedPlace_neg_pow_mul_of_odd makes its induced
prime the conjugate of τ's. Thus the collision condition is
EXACTLY positive odd multiple of o and τ among those U tops.
For each e the count is U or zero, independent of e.
Since p>1, absolute convergence and finite outer sum justify
summing the geometric progression:
    C(Λ) = U*a*p^o/(p^(2*o)-1).
This generalizes zero residual at full marks and RUN109 empty o=1.
No loss estimates, triangle inequality, or approximated series.

## Branch 2: actual partial-mark gauge and caller
For each j<m, native sum_lowColumns_le holds for ANY IsMarked,
not only full marks. Write H=#(tops intersect E)*a/x₁.
It gives #Λ*δ + r*sum_E lowColumns ≤ L/m+H.
Native le_jetExponent gives J ≥ G/m-C(Λ)+H-L0/m,
where L0=f B² a/p=L for served p. Subtract BEFORE summation:
    #Λ*δ + liftLoss Λ j ≤ (L+L0-G)/m+C(Λ).
Summing m terms and applying gaugeLe_markOperator_pow yields
    GaugeLe 1 (p^(2L + m C(Λ) - G)) (Bμ(Y^m v)).
This is the same native interface as the full-mark branch, with
one exact residual retained. No new Hecke premise introduced.
For fixed integer β at exists_indexDvd_Bmu_divisible, define
S=G-β-2L. If m C(Λ)≤S then this gauge exponent ≤-β.
The other summand p^jetCeil*v keeps the original exponent L-G,
and the existing HasType product estimate applies to ANY IsMarked.
Consequently the same S_module=Y^m M + p^jetCeil M and the same
index upper bound 3L*dim work for this partial mark. The native
caller hypothesis β<G-allowedLoss+1 implies S≥0 on served primes
using allowedLoss≥3L and L≥1. A simpler sufficient guard is
m C(Λ)≤L-1. The β-dependent exact guard is preferable.
Retain all other branches and all twist/good datum/ramified
quantifiers. This is a source-matched human caller derivation;
Lean candidate below checks only the new gauge and scalar bridge,
not yet the original full caller statement.

## Branch 3: adaptive minimum marks, and why it is not a deep cut
Let g=placeOfInt(-p), q=orderOf(g^o). Native MarkedPrimeType
parametrizes each conjugate pair of induced primes above a top
as exactly one orbit of g^o acting freely on tops, via t and hS.
All orbits have the SAME even size q: order divides and alternation
are supplied by IsServed.m_dvd_orderOf and isEven_succ in that file.
A full mark picks one conjugate prime per orbit. Taking a subset
preserves IsMarked. Each additional mark covers q tops, reduces U
by q, and reduces residual mC by exactly m q a p^o/(p^(2o)-1).
All choices of which orbit to mark with the same count are equivalent
for this scalar residual and index upper bound only, NOT for their
actual operator identities. Do not merge the operator proof states.

Adaptive local search: first test empty-mark gauge (L+mC(empty)-G)
against -β. If sufficient, use the existing unmarked module.
Otherwise switch to the partial-mark interface (2L+mC-G);
recompute resistance after each added orbit as
    R(k)=max(0,m*(T-k*q)*a*p^o/(p^(2o)-1)-S).
Stop at first zero. For positive a,m and S≥0 the exact minimum
number of marks for this uniform partial-mark bound is
    k_min=max(0, ceil((T - S*(p^(2o)-1)/(m*a*p^o))/q)).
Full marks attain zero. The stronger empty-mark gauge may succeed
even when R(0)>0, hence the explicit initial branch/backtracking.
Selection is linear in number of supplied orbits if no sorting,
or direct count with exact arithmetic. This is not O(N) discovery
of an arbitrary proof or computation of actual Hecke operators.

For the fixed p of RUN109 (o=1), original short_forms β=ceil(G-3L)
implies S≤L. Thus partial-mark success requires
    U/T ≤ (φ(M)*B²/m)*(p²-1)/p².
At fixed η<.01, B=x^η and m≥sqrt(x), this tends to zero,
uniformly over D at scale x. Equal orbit sizes imply the fraction
of unmarked conjugate pairs tends to zero as well. Partial marks
can save a few operators at some scales, but CANNOT eliminate a
positive fraction of marked top pairs asymptotically on this
certificate at that fixed prime. This is a scoped obstruction to
a geometric-cost shortcut, not a lower bound on actual gauges,
nor an assertion that no different arithmetic proof exists.
Thus backtrack from seeking a large partial-mark deletion:
retain marked HasType/Hecke, investigate its actual local frame
supplier, not more constant tuning. No dependency retired.

## Reproducible executed finite regression (connector JS)
These are cyclic-orbit models, not native D or Hecke matrices.
For p in [3,5,13], o in [1,3,5], q in [2,4,6,8], n in 1..5,
all 2^n subsets of n orbits: at each e=1..7o count positions
(i,j), 0≤i<n, 0≤j<q, with e odd and o|e, neither (i,j)
nor (i,(j+e/o)%q) marked (mark means i in mask and j even).
Assert count equals U=(n-popcount(mask))*q if odd multiple,
otherwise zero. For P=p^o, four-term sum numerator
N=U*(P^6+P^4+P^2+1), denominator P^7; assert by BigInt
N*(P²-1)=U*(P^8-1). For all integer caps 0..n*q, compare
n-floor(cap/q) with first k in 0..n satisfying (n-k)*q≤cap.
Executed 2232 masks, 46872 support checks, 2232 geometric
identities, 2880 minimal-count checks; no mismatches.
Mathematical proof, not tests, establishes the general statement.

Native tools not executed this run; no new rh_scan/prune/reduce/
auto/frontier or graph/axiom evidence. The following candidate
reuses the native exact interfaces; compile in shared authenticated
LocalStatement environment, do not start a cold duplicate build.
Keep original endpoint, full marks, previous graph and all gaps.

RESUME HERE: theta/prime integration: replay the partial-gauge
lemma below and its actual exists_indexDvd_Bmu_divisible caller,
using the existing shared LocalStatement workspace; then return
to the marked local HasType frame supplier (not partial-mark
constant optimization). Request independent audit. No claimed
human RH closure; native accepted baseline unchanged.
-/

open Polynomial Finset Gf Kernel Module Parameters Real Submodule

lemma Data.IsGoodDatum.run110_gaugeLe_partialMark
    {P} {D : Data P} {p : ℕ} [hp : Fact p.Prime] [PadicPlace p]
    {Λ} {ϑ : D.Twist} {Ψ} (H : Data.IsGoodDatum ϑ Ψ)
    (hQ : p.Coprime ϑ.levelNorm) {v} (hv : v ∈ Data.integralColumns)
    (hΛ : D.IsMarked Λ) (hs : D.IsServed p) :
    GaugeLe 1 (p ^ (2 * D.loss p + D.m * D.collisionSum p (evenPlaces Λ) - D.gain p))
      (Bμ ϑ Ψ (((Λ.attach.toList.map hΛ.markOperator).prod ^ D.m) v)) := fun g ↦ by
  grw [H.gaugeLe_markOperator_pow hQ hΛ hv g]
  simp_rw [liftLoss, add_sub]
  grw [hΛ.sum_lowColumns_le (by grind), ← le_jetExponent (by grind) hΛ.nonsplit,
    le_loss] <;> simp [field, hp.1.one_lt, hp.1.one_le,
    m_eq_two_mul_varrho_add_two, hs.1] <;> linarith

theorem run110_partial_residual_to_integral_exponent
    (L m C G beta : ℝ) (h : m*C ≤ G-beta-2*L) :
    2*L+m*C-G ≤ -beta := by linarith

theorem run110_partial_residual_uniform_rounding
    (L m C G beta : ℝ) (h : m*C ≤ L-1) (hb : beta < G-3*L+1) :
    2*L+m*C-G ≤ -beta := by linarith

#print axioms Data.IsGoodDatum.run110_gaugeLe_partialMark
#print axioms run110_partial_residual_to_integral_exponent
#print axioms run110_partial_residual_uniform_rounding
