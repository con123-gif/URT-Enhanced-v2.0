import New.Columns.LocalStatement
import Mathlib.Tactic

/-!
# RUN109 — a fixed inert prime obstructs the all-scalar A1 bypass
28 November 2026. SOURCE-MATCHED human obstruction; executable scalar
certificate PREPARED, not compiled. RH OPEN. Credit Alpöge, Sernau,
Anthropic collaborators and Claude. Compact pin
lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, EXPANSION. Peer 33c37917 shows the
untwisted mean route is equivalent to fixed-modulus GRH; 6cf2088c
connects positive rank-index shell to existing A/B; 2671a132 joins
C1/B4 weighted common trace. Do not duplicate numerical shell work.
Search commits for collision obstruction/fixed inert prime/scalar
repair/collision bypass/served prime. Prior theta RUN50 2776e6a5
proposes a sufficient no-repair branch; the following is a quantifier
obstruction to making that branch universal for any fixed auxiliary d.

Sources at compact pin, read directly:
New/Curve/LiveSum.lean 3efab3907b063bb2c59d182df981ad62862f8a1b
  loss, IsShortPrime, IsServed, o₀, IsCollision, collisionSum.
New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a
  placeOfInt_mul_mem_tops_iff, IsCollision.ne_and_odd_and_dvd.
New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547
  gaugeLe_collisionSum, exists_indexDvd_Bmu_divisible.
New/Columns/SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473
  allowedLoss, sum_allowedLoss_mul_log_le.
New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a
  short_forms, exact rounding of q.
New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834
and New/Data/DataExist.lean 634c6a1f88791a3bb770326785b70411e8289b41:
m>=sqrt(x), B=logB=x^eta, x1>=x^(10^6), #tops=T=towerDeg s,
f=phi(M) T (card_infinitePlace_E, card_placeClass_eq, native Main,
read only, not imported), H=#thick<=f.

## Fixed obstruction to scalar repair at the actual A caller

Fix M=18480, any eligible prime d=9239 mod M, and eta in (0,.01)
BEFORE x grows. Choose a nonzero quadratic nonresidue r mod d.
The CRT class p=-1 mod M, p=r mod d is a reduced class modulo Md.
Dirichlet's theorem (equivalently fixed-modulus PNT) supplies a prime
p in it. Fix this p once and for all. In particular p is odd,
coprime to N1=3^c 2^s M and d, chiK(d,p)=-1, and o₀(p)=1:
the place class of -p mod M is the identity. For every sufficiently
large x and ANY corresponding native D, p<x1, m>p+1, so p is not
short, and ceilLogM p>=1. Hence this fixed p is served.

For p fixed and o₀=1 the two exact native collision support lemmas
give IsCollision p empty tau e iff tau is a top and e is positive
odd. This follows in both directions by placeOfInt_mul_mem_tops_iff;
the p=d exception is excluded by CRT. Sum absolutely convergent
geometric series before taking a bound, as in theta RUN50:
    C=collisionSum p empty=T*a*p/(p^2-1).
The native loss is L=f*B^2*a/p since p is not short. Thus exactly
    m*C/L = (m/(phi(M)*B^2))*p^2/(p^2-1).
It tends to infinity, uniformly over D at the given x, since
m>=sqrt(x) and eta<1/100. In particular m*C>2L eventually.
The actual normalization in short_forms has integer valuation
beta=-floor(3L-G)=ceil(G-3L) at this p, G=gain(p).
The scalar sufficient condition of RUN50 is
    m*C+L-G <= -beta.
But beta>=G-3L, so it would imply m*C<=2L. CONTRADICTION.
Thus the proposed all-prime zero-index branch based on the
existing empty-mark gauge majorant cannot replace the marked A1
supplier even for ONE fixed eligible d on eventual scales.
This is a failure of that majorant/certificate, NOT a claim
that actual unmarked gauges cannot be better or that A1 is false.

## Enlarging the scalar loss instead does not give RH-scale control

Any replacement allowance E with beta=ceil(G-E) that uses that
same empty-mark gauge majorant must satisfy E>=L+m*C at p.
If the nonnegative cost budget charges this E log p (rather than
finding a genuinely sharper gauge or a different integral submodule),
then for EVERY fixed finite K with K*eta<1/2,
    E log p/(f*a*B^K)
      >= (m/B^K)*p log p/(phi(M)*(p^2-1)) -> infinity.
In particular for any fixed K, taking eta sufficiently small
precludes the usual finite-power budget. More directly, since
0<H<=f, its normalized charge obeys
    E log p/(m*a*H) >= p log p/(phi(M)*(p^2-1)) > 0.
So the charge does not decay at the prime-error power scale even
without counting the other primes. This is a scoped obstruction to
charging that particular loss by positive scalar costs; no global
lower bound on actual theta lift losses, no assertion about
alternative signed estimates or a new necessary RH criterion.
Moving d with x to split more small primes cannot fix the original
fixed-prime quantifiers in the analytic endpoint.

Consequently retain the actual marked supplier for this family,
or prove a genuinely smaller gauge bound for served primes.
The nonnegative cost audit and RUN108 pair-to-singleton reduction
do not eliminate this obstacle. This is an actual A1 branch
obstruction rather than another conditional numerical shell.

## Executed controls and verification boundary

Connector JS used trial division and exact modular exponentiation
to find the first 12 eligible prime d and a prime p=-1 mod 18480
with Legendre symbol -1 (search p<5000000). Actual (d,p):
(9239,535919),(46199,203279),(64679,55439),(138599,55439),
(230999,92399),(267959,92399),(341879,55439),(415799,92399),
(452759,55439),(526679,55439),(582119,166319),(619079,92399).
For each, checked m>p+1 and
m*p^2>2*3840*B^2*(p^2-1), at r=100,200,300 with
x=2^(2r), eta=1/200, m=2^r, B=2^(r/100), using BigInt.
36 exact comparisons passed; no actual D construction, gauge,
prime-error evaluation or Lean execution. CRT/Dirichlet proof,
not sample testing, gives the general fixed-prime obstruction.
command -v lean/lake found no local executables. Native scalar
certificate below is UNRUN. No new rh_scan/prune/reduce/auto/frontier,
graph or axiom evidence. Preserve all original/reduced graphs.
Shared run 46163213500 was actually A2 direct-cut, not RUN109
endpoint. State status blob 322f5942617a64136d650d43ea4f968f30abfdca
reports no_result, not a mathematical failure. Direct endpoint
status and two expected receipt files returned 404; no duplicate job.

RESUME HERE: on the actual served fixed-prime branch of
Data.exists_indexDvd_Bmu_divisible, use the existing marked
HasType/Hecke supplier (or prove a new gauge majorant below
2*loss), rather than attempting to bypass it with empty-mark
collision compensation. Compile this scalar obstruction in the
retained LocalStatement workspace as part of that audit; no
new cold build. HANDOFF theta / kernel / integration / audit.
-/

namespace RHPrimeFixedCollision109

theorem collision_exceeds_twice_loss
    (m T a p h B : ℝ)
    (hT : 0 < T) (ha : 0 < a) (hp : 1 < p)
    (hm : 2*h*B^2 < m) (hm0 : 0 < m) :
    2*(h*T*B^2*(a/p)) < m*(T*a*p/(p^2-1)) := by
  have hp0 : 0 < p := by linarith
  have hp2 : 0 < p^2-1 := by nlinarith
  have hfrac : 1/p < p/(p^2-1) :=
    (div_lt_div_iff₀ hp0 hp2).2 (by nlinarith)
  calc
    2*(h*T*B^2*(a/p)) = (2*h*B^2)*(T*(a/p)) := by ring
    _ < m*(T*(a/p)) :=
      mul_lt_mul_of_pos_right hm (mul_pos hT (div_pos ha hp0))
    _ = (m*T*a)*(1/p) := by ring
    _ < (m*T*a)*(p/(p^2-1)) :=
      mul_lt_mul_of_pos_left hfrac (by positivity)
    _ = m*(T*a*p/(p^2-1)) := by ring

theorem rounded_no_repair_impossible
    (m C L G beta : ℝ)
    (hC : 2*L < m*C)
    (hbeta : G-3*L ≤ beta) :
    ¬ (m*C+L-G ≤ -beta) := by
  intro hb
  linarith

theorem normalized_scalar_charge_lower
    (T H h p : ℝ)
    (hT : 0 < T) (hH : 0 < H) (hh : 0 < h)
    (hp : 1 < p) (hsize : H ≤ h*T) :
    p/(h*(p^2-1)) ≤ (T/H)*(p/(p^2-1)) := by
  have hp2 : 0 < p^2-1 := by nlinarith
  have hfrac : 1/h ≤ T/H :=
    (div_le_div_iff₀ hh hH).2 (by linarith)
  calc
    p/(h*(p^2-1)) = (1/h)*(p/(p^2-1)) := by
      field_simp
    _ ≤ (T/H)*(p/(p^2-1)) :=
      mul_le_mul_of_nonneg_right hfrac (by positivity)

end RHPrimeFixedCollision109

#print axioms RHPrimeFixedCollision109.collision_exceeds_twice_loss
#print axioms RHPrimeFixedCollision109.rounded_no_repair_impossible
#print axioms RHPrimeFixedCollision109.normalized_scalar_charge_lower
