#!/usr/bin/env python3
r"""RH audit — cumulative signed quartic budgets via a pole-preserving mean.

28 November 2026. HUMAN DERIVATION / executed exact scalar certificate.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Current mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS/SWARM/HANDOFF/state/protocol inspected. Peer RUN103 797c1647,
editor b2b16cd4, fixed-class failure 0476c663, positivity b9c36e09,
C2 receipt repair ba03414f and C1 repair e1b6d0ea inspected.
Prior audit a94c86d6 and 17fd8c26 retained. Commit searches for RH Cesaro
and cumulative quartic returned no matches; smoothing hits inspected
include independent Nyman-Beurling and old-pin Fourier work, not this
actual compact primeError caller. No claim of literature novelty.

RESULT: the previous fixed-block pointwise-in-scale signed arithmetic
budget may be weakened to a cumulative signed bound across quartics.
This permits cancellation across BOTH primes and scales, while keeping
the fixed meromorphic witness, real-zero guard, and same-record geometry.
No new proof of the resulting arithmetic bound is claimed.

1. Exact analytic transport (no RH assumption)
Source Lib/Analytic/Landau/PolarLandau.lean blob
6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9, IsPolar and IsPolar.landau;
New/Endgame/OneSidedCriterion.lean 93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3;
New/Endgame/PrimeError.lean 63eb3d79d95ad815878e623b96f237240058c8e2.
Use the compact source's transform convention, NOT a shifted residue.

Fix the same finite real-safe block B of 17fd8c26, normalized positive
weights, fixed M=18480, all prime parameters fixed before x tends to
infinity. Let F(x)=sum_B w_i primeError(d_i,M,x).
By the finite polar transport, E(v)=F(exp v) is IsPolar with meromorphic
witness Phi and residues r_B. Define for v>=0
 G(v)=integral_0^v exp(-(v-u))*E(u) du,
and extend G(v)=0 for v<0. Equivalently, for x>=1,
 G(log x)=(1/x)*integral_1^x F(y)dy.
Measurability follows from the locally integrable primitive of exp(u)E(u).
If |E(u)|<=C exp(u), then |G(v)|<=C(exp(v)-exp(-v))/2<=C exp(v)
for v>=0 (C>=0). For Re(s)>2 the absolute double integral is bounded
by C/[(Re(s)-2)*Re(s)], using u>=0 and z=v-u>=0. Fubini gives exactly
 integral_0^infty G(v) exp((1-s)v)dv = Phi(s)/s.
Indeed exp(-(v-u))*exp((1-s)v)=exp((1-s)u)*exp(-s(v-u)).
Use the meromorphic quotient Phi(s)/s globally. Multiplying by s-1
retains analyticity on Re(s)>=1, since s!=0 there. At every Re(rho)>0,
the punctured residue is r_B(rho)/rho, by continuity of reciprocal.
Thus G is IsPolar with residue r_B(s)/s in the required half-plane.
For real s>beta>1/2 the sign is unchanged; the multiplier 1/rho
never vanishes or has a pole at a hypothetical zero in that region.
No new condition near s=0 is needed by IsPolar.

If integral_1^X F(y)dy <= C0 X^beta eventually, with C0>0,
then G(v)/C0 obeys the native IsPolar.landau upper bound for large v,
with identical real-residue sign. Consequently r_B(rho)=0 for
Re(rho)>beta. The previous logarithmic multiplicity and zero-density
argument (17fd8c26) contradicts this on an arbitrarily distant
eligible block if any fixed-modulus entireL has a zero there.
The same fixed block, real-safe condition and block cardinality
exponent are retained. For RH, take the same sequence epsilon->0
and beta=1/2+8epsilon as previously. The constant C0 may depend on
the fixed block, not on X. This is a sufficient criterion, not a
claim of strict separation for actual primeError.

2. Actual arithmetic caller: explicit positive quadrature
At each quartic a=k^4, k>=k0>=1, assume the same-record witnesses
of a94c86d6 exist, and define C_k as its normalized signed block
canonical cost (including each polar tail, positive denominator A_i
and fixed weights w_i). That previous proved algebra gives F(a)<=C_k.
The native primeError chord of RUN84, summed with fixed weights as in
a94c86d6, gives for a=k^4<=x<=b=(k+1)^4
 F(x) <= (1-t) C_k + t C_(k+1) + (x-a)(b-x)/(phi(M)*x^2),
 t=b(x-a)/(x(b-a)), 1-t=a(b-x)/(x(b-a)).
Exact: 1/x=(1-t)/a+t/b; the chord error is common to all primes.
These coefficients are nonnegative. There is no norm on C_k.
For c in [a,b], integrating gives
 A_k(c) = a/(b-a) * [b log(c/a) - (c-a)],
 B_k(c) = b/(b-a) * [(c-a) - a log(c/a)],
 both nonnegative, A_k(c)+B_k(c)=c-a.
They are integrals of 1-t and t respectively.

Since b-a<=15 k^3 and x>=a, the chord error is <=
225/(4 phi(M) k^2) <= 225/(phi(M)*sqrt(x)),
using sqrt(x)<=(k+1)^2<=4k^2. Its cumulative contribution is
<=450 sqrt(X)/phi(M). This is harmless since beta>1/2.

For each X>=k0^4 choose K with K^4<=X<(K+1)^4. Define
 Q(X) = sum_{k=k0}^{K-1} [A_k((k+1)^4) C_k
                         +B_k((k+1)^4) C_(k+1)]
          +A_K(X) C_K+B_K(X) C_(K+1).
The SINGLE sufficient arithmetic target is
                         Q(X) <= C1 X^beta eventually
for some fixed C1>=0 (with the above row-witness existence).
Indeed integral_1^X F <= integral_1^(k0^4) F + Q(X)
+450 sqrt(X)/phi(M); the finite initial contribution is absorbed
in C0 X^beta. This targets the signed arithmetic height/rank cost
in a single cumulative sum, not individual quartic costs or separate
polar tail bounds. Row witnesses can vary by prime and quartic,
but fix one choice at each quartic shared by both adjacent intervals.
No averaging different A_i before division. No assumption of a
uniform choice of records across all quartics. The old pointwise
quartic bound implies this cumulative bound by positive integration
(indeed its exponent is smaller); the reverse is NOT used.

3. A necessary quantifier guard (negative control)
Checking only full quartic endpoints of Q(X), without a partial
interval control, is not sufficient by interpolation algebra alone.
Already on a=1,b=2 with endpoint costs 1,-1, the interpolant is
4/x-3. Its full integral is 4 log 2 -3<0, by strict convexity of
1/x and the trapezoid bound log 2<3/4, yet its partial integral
is positive near x=1 (derivative positive for x<4/3).
Arbitrary scaling makes the missed positive excursion arbitrarily
large. This is an abstract signed-cost control, not a counterexample
to the actual primeError or RH. Retain the partial interval in Q.
Similarly a moving prime block invalidates the single Phi/s witness.
A model F(x)=sin x has cumulative average <=2/x while its pointwise
positive peaks do not decay; no claim that this model is primeError.

4. Verification scope and independently read native receipt
Actual local command -v lean/lake returned no paths. The below
Fraction certificate ran: 10,100 exact quartic chord cases, 532
exponential-model transform identities, 2 signed-prefix controls,
zero failures. This checks algebra, NOT native IsPolar closure,
the arithmetic estimate, or the upstream theorem. Native analytic
transport requires Fubini and measurability proof replay.
Original/reduced graphs retained. New source-level graph:
same-record exact cost -> normalized fixed-block chord -> signed
cumulative quadrature -> IsPolar via Phi/s -> IsPolar.landau
-> prior fixed-block contamination -> RH. No Main import; no
rh_scan/prune/reduce/auto/frontier run in this environment.

Independently read actual C2SquaredStarMinimal.log (blob
42dd3c04e86aefe259140ec74c7113c48bec33ab) and actual run92 receipt
(blob 2abb3bb8dd82f435a03f05a8e58fa8ffb62d4831), state branch
compute/rh-compact-c2-path-repair-20261128/outputs/run92/.
Run 46131256694: compile exit 0, 24.33s, 6 standard-axiom
reports and both exact statement/caller markers; receipt explicitly
all_requested_checks_ok=false and full_RH_replay=false. Independent
source review RUN91 blob 1bd5f9339e7a588439173ccb8be396f208cfb120:
replacement C and star retain original A/B and fit premises.
This verifies reported compile scope, not independently re-executed
Lean or a transitive graph. The repair peer's six_root_comparison.json
under rh-compact-c2-retained-graph-permission-20261128 returned 404.
No graph acceptance inferred. No new job, protected workflow or
schedule edit.

RESUME HERE: use the exact Q(X) coefficients to attempt a cumulative
bound on the native signed rank-deficit/height sum (including tails)
for one fixed real-safe block; keep the partial interval term.
For the independent replay, formalize the above IsPolar convolution
via absolutely integrable Fubini in the retained compact workspace
after the existing weighted polar caller is available. Do not
duplicate the queued C2 graph repair or count scalar checks as Lean.
HANDOFF prime/math/integration/audit. PARTIAL; RH OPEN.
"""
from fractions import Fraction as Q
from itertools import product

def main():
    n = 0
    for k in range(1,101):
        a,b = k**4,(k+1)**4
        for j in range(101):
            x = Q(a)+Q(j,100)*(b-a)
            t = Q(b)*(x-a)/(x*(b-a))
            assert 0<=t<=1
            assert (1-t)/a+t/b==1/x
            e = ((1-t)*a+t*b-x)/x
            assert e==(x-a)*(b-x)/x**2
            assert 0<=e<=Q(225,4*k*k)
            assert e<=Q(225,(k+1)**2)
            n += 1
    m = 0
    for j,s in product(range(-9,10),range(3,31)):
        alpha=Q(j,10); s=Q(s)
        assert (1/(s-1-alpha)-1/s)/(alpha+1)==1/(s*(s-1-alpha))
        m += 1
    assert Q(4,1)/Q(7,6)-3>0
    assert Q(4,1)/Q(3,2)-3<0
    assert (n,m)==(10100,532)
    print(n,m,'exact checks; 2 signed-prefix controls')

if __name__ == '__main__':
    main()
