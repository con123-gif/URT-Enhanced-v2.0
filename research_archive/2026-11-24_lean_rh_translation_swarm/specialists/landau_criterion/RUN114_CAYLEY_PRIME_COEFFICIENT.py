#!/usr/bin/env python3
"""
RUN114 Landau: a single finite prime-coefficient inequality, using a Cayley disk.
28 Nov 2026. Human conditional alternative, exact rational regression executed,
native replay and independent audit pending. No new RH proof or deep retirement.
Credit Alpöge, Sernau, Claude and collaborators for original compact proof.
Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Preflight: latest mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e; read five URT checkpoints
99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c; AGENTS, SWARM, HANDOFF,
EXPANSION excerpts and continuity. Latest peer head c4bfac9a61986e1401367bc7b8b598a96fb8b5c1:
dependency split/local units, acceleration A2 repair, kernel jet replay, editor
LongForms, math rounded tails, positivity B4; distinct from this E1 candidate.
Baseline run 46167991747 all three jobs success; actual immutable terminal receipt
a8b088f03046dd180861e4427697af3b38b1697a re-read: graph exit 0,
207825 terminal nodes, zero missing, joined_candidate_kernel_and_graph_checked=true.
Retain RUN111 joined peer terminal and all original/reduced graphs.
Source re-read: New/Endgame/PrimeError.lean 63eb3d79d95ad815878e623b96f237240058c8e2
(lambdaClass, isPolar_primeError); New/Endgame/OneSidedCriterion.lean
93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3; Lib/Analytic/Landau/PolarLandau.lean
6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9 (LSeriesHasSum_mul_vonMangoldt,
tendsto_sub_mul_logDeriv_entireL); Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean
1d873bd3fef2c4ba301ce38e0469cc1817e6aa11 (zero_density_quadTwist).
RUN113 pooled source blob 40b682e904c87565866b59f5b5e88a7749256070.
Commit searches Pringsheim, Laguerre, Cayley prime returned no matches;
not exhaustive, no novelty claim.

1. Adaptive path.
Start with RUN113 fixed S_D and joint Legendre weight. Applying separate
PNT estimates loses the necessary power savings; averaging over increasing D
changes the quantified context and is rejected (RUN112). Keep signed
aggregate, try real Taylor derivatives instead of positive-part integrals.
A single ordinary Taylor disk centered at 3 misses arbitrarily high zeros.
Changing center repeatedly requires extra arithmetic estimates. Recompute:
map the whole half-plane to ONE disk and use coefficient positivity.
Direct prime Dirichlet series eliminates lambdaSum normalization, finite
difference, gamma tail and RUN109 cofinal-window transport entirely in
this alternative; prime powers are holomorphic in the half-plane already.
No need for complex-frequency tests. Cannot use cofinal k alone (conjugate
pole model below); retain all sufficiently large k. New producer not proved,
no claimed strict logical superiority over RUN113. Both candidates coexist.

2. Exact residue supplier, independent of RUN109.
Fix beta in (1/2,1), M=18480, a=9239, and S=S_D as in RUN113, fixed finite
nonempty pool of eligible primes d<=D, d=a mod M, whose twists for every
character modulo M have no REAL zero at s>=beta. Let
 w(n)=1_{n=1 mod M} Lambda(n)*(1-|S|^{-1} sum_{d in S}(n/d)).
For primes p this is log(p) times the same factor; 0<=w(n)<=2 Lambda(n).
Let
 H(s)=1/[phi(M)(s-1)] - sum_{p prime} w(p)*p^{-s}, Re s>1.
Character orthogonality and native LSeriesHasSum_mul_vonMangoldt give
 H(s) = 1/phi(M) * sum_xi [logDeriv entireL(xi)(s)
             - |S|^{-1} sum_d logDeriv entireL(quadTwist xi d)(s)]
             + sum_{p,j>=2} w(p^j)*p^{-js}.
Indeed the principal base contributes 1/(s-1) before subtraction;
all twists are nonprincipal by quadTwist_ne_one. The prime-power
series is locally absolutely convergent in Re s>1/2: for u>1/2,
sum_{j>=2} p^{-ju} <= p^{-2u}/(1-2^{-u}), and sum_n log n n^{-2u}
converges. Thus H meromorphic in Re s>beta with at most simple poles,
residue R(rho)=[sum_xi ord_rho entireL(xi) -
 |S|^{-1} sum_{d,xi} ord_rho entireL(quadTwist xi d)]/phi(M).
There is no pole at 1 (native entireL_ne_zero) and every real pole
in the half-plane has strictly positive real residue. No need to
estimate the prime powers quantitatively or bound the normalization.

For a hypothesized zeta zero rho, beta<Re rho<1, the principal base
order >=1 by the same native change-level argument as RUN113.
Use RUN113 multiplicity estimate (Jensen disk about 2+i Im rho,
radius 7/4): each d<=D has total twisted order O_{M,rho}(log D).
Native density with eta=(beta-1/2)/9 and height |Im rho| says
O_{M,rho}(D^q) twists d can contribute, q=1-(beta-1/2)/18<1.
Also only O_M(D^q) d removed by the real-zero filter. Fixed-modulus
PNT gives |S_D|~D/(phi(M)log D). So aggregate twist order/|S_D|=
O(D^(q-1)log(D)^2)=o(1); for all sufficiently large D, R(rho)>0.
The constants depend on FIXED rho; no uniform height claim.

3. One disk, one-sided real coefficients (human proof).
Set a0=3-beta and s(z)=beta+a0(1-z)/(1+z), mapping |z|<1 bijectively
to Re s>beta, s(0)=3. Write H(s(z))=sum c_k z^k near zero,
c_k real since H is real on real s>1. The following is equivalent to
absence of poles in this half-plane for this fixed S:
 for every epsilon>0, c_k <= exp(epsilon*k) for all sufficiently large k.
Forward implication: if holomorphic on disk, Cauchy at any radius r<1
bounds |c_k|<=C_r r^{-k}; take r>exp(-epsilon).
Reverse: if there is a pole, radius of Taylor convergence R<1
is distance to nearest nonremovable pole; discrete poles, none at 0.
Choose R<r<1 and epsilon with exp(epsilon)<1/r. Enlarge finite C>=0
to ensure c_k<=C*r^{-k} for all k, including finitely many exceptions.
B(z)=C/(1-z/r)-H(s(z)) has nonnegative Taylor coefficients and radius R.
Pringsheim argument in full: if B analytic at positive R, take x<R
sufficiently close to R that the Taylor series at x converges at some
y>R in that analytic neighborhood. At x all derivatives are nonnegative
by the original convergent series. Expanding Taylor at x, interchanging
nonnegative sums gives sum b_n sum_{j=0}^n binom(n,j)x^{n-j}(y-x)^j
=sum b_n y^n finite, contradiction to radius R. Hence positive R
is a singularity. Meromorphicity implies it is a pole of H(s(z)).
As z increases to R from below, s(z) decreases to real s(R)>beta,
and a positive real residue forces H(s(z)) -> +infinity.
Then B(z)->-infinity since r>R, contradicting B(z)>=0 for 0<=z<R.
Therefore no poles. No Landau moment localization, cofinal window,
or complex-frequency estimates required in this alternative.
This is a direct conventional analytic argument, not a new complexity theorem.

4. Finite prime equation.
Write K_0(X)=1 and for k>=1
 K_k(X)=sum_{j=1}^k (-1)^(k-j) binom(k-1,j-1)*X^j/j!.
Then exp(X z/(1+z))=sum K_k(X) z^k; also
 (k+1)K_{k+1}=(X-2k)K_k-(k-1)K_{k-1}, K_1=X,
by (1+z)^2 d/dz exp(...) = X exp(...).
Since p^{-s(z)}=p^{-3} exp(2(3-beta)log(p) z/(1+z)),
the kth coefficient, k>=1, is exactly
 c_k=((2-beta)^k+(2-beta)^(k-1))/(2 phi(M))
      - sum_p w(p)*p^{-3} K_k(2(3-beta)log p).
Termwise Cauchy is justified on |z|<=1/4:
 Re s(z)>=beta+(3-beta)*3/5>2. Thus absolute normal convergence
and |p^{-3}K_k|<=4^k*p^{-2}. Truncate at P=8^k for k>=1:
 |tail|<=2*4^k sum_{n>P} log(n)/n^2
        <=2*4^k*(log(P)+1)/P=2^(1-k)*(k log 8+1).
Consequently the following SINGLE finite inequality is sufficient:
 sum_{p<=8^k} w(p)*p^{-3} K_k(2(3-beta)log p)
 >= ((2-beta)^k+(2-beta)^(k-1))/(2 phi(M)) - exp(epsilon*k).
Quantifiers: for beta in a family decreasing to 1/2, for arbitrarily
large D with S_D nonempty, for every epsilon>0 for all sufficiently
large integer k. D fixed BEFORE epsilon,k. Error from cutoff absorbed
by epsilon slack in either direction. This is equivalent to the
pole-free property for fixed beta,S. Hence choosing D large for
a hypothetical rho gives contradiction; functional equation reflection
finishes RH. No Main/RH import. Proving the finite inequality is OPEN.
It requires cancellation between exponentially sized terms; finite
floating point samples or PNT alone are not proof. Computational
cost of prime enumeration up to 8^k is not linear in k. Recurrence
O(k) arithmetic per prime excludes coefficient bit growth and enumeration.
Do not confuse this criterion with a proved arithmetic estimate.

5. Actual checks and native boundary.
Local exact Fraction regression (below) executed: kernel=7750,
inverse=7750, baseline=2772, negative_controls=3. Original standalone
script SHA256 ce143725e84a5663ad886d70518b1f2663740d0e2a87569a23f7f501d42ccfd8.
Tests compare recurrence with direct coefficients, exact inverse product,
rational baseline, omitted denominator and pole-sign/subsequence controls.
No actual prime inequality proved or numerically asserted.
command -v lean/lake returned empty; no native replay, rh_scan, rh_prune,
rh_reduce, rh_auto, rh_auto_frontier, or new graph. The accompanying
Lean source string is a PREPARED small finite positivity helper only
(use python file --lean to extract); no claim it compiles or proves
Pringsheim. Source and graphs preserved, no protected edits.

RESUME HERE: prove the finite prime inequality in section 4 for fixed
S_D by a joint bound for the signed kernel sum, preserving all-k
quantifier; first audit coefficient/residue derivation with prime and
audit lanes. If no arithmetic bound, retain RUN113 alternate and
report that obstruction rather than retire it. HANDOFF prime/audit/integration.
"""
from fractions import Fraction as F
from math import comb, factorial

def kernel(x,k):
    if k==0: return F(1)
    return sum(((-1)**(k-j)*comb(k-1,j-1)*x**j/factorial(j) for j in range(1,k+1)),F(0))

def recurrence(x,N):
    a=[F(1),x]
    for k in range(1,N): a.append(((x-2*k)*a[k]-(k-1)*a[k-1])/(k+1))
    return a[:N+1]

def conv(a,b,N):
    return [sum((a[j]*b[k-j] for j in range(k+1)),F(0)) for k in range(N+1)]

def main():
    cases=0; identity=0
    for q in range(1,11):
        for n in range(0,31):
            x=F(n,q); a=recurrence(x,24)
            for k,v in enumerate(a):
                assert v==kernel(x,k);cases+=1
            assert conv(a,recurrence(-x,24),24)==[F(1)]+[F(0)]*24;identity+=25
    baseline=0
    for q in range(2,25):
        for n in range(q//2+1,q):
            b=F(n,q); r=2-b
            c=[F(1,2)]+[(r**k+r**(k-1))/2 for k in range(1,21)]
            assert conv(c,[F(2),-2*r]+[F(0)]*19,20)==[F(1),F(1)]+[F(0)]*19
            baseline+=21
    R=F(1,2)
    assert all(R**(-k)>1 for k in range(1,12))
    assert all(-R**(-k)<=0 for k in range(1,12))
    pair=[(2*R**(-k)*[1,0,-1,0][k%4]) for k in range(24)]
    assert all(pair[k]<=0 for k in range(2,24,4)) and all(pair[k]>1 for k in range(4,24,4))
    assert kernel(F(2),2)!=F(2)**2/2
    print(f'kernel={cases} inverse={identity} baseline={baseline} negative_controls=3')

LEAN = r"""
import New.Endgame.OneSidedCriterion
import Lean
set_option debug.skipKernelTC false
set_option Elab.async false
open Finset
namespace RHLandau114
theorem nonnegative_majorant_partial (c : ℕ → ℝ) (C q x : ℝ)
    (N : ℕ) (hx : 0 ≤ x) (h : ∀ k, c k ≤ C * q ^ k) :
    0 ≤ ∑ k ∈ Finset.range N, (C * q ^ k - c k) * x ^ k := by
  apply Finset.sum_nonneg
  intro k hk
  exact mul_nonneg (sub_nonneg.mpr (h k)) (pow_nonneg hx k)
end RHLandau114
#print axioms RHLandau114.nonnegative_majorant_partial
open Lean in
run_cmd do
  let axs ← collectAxioms ``RHLandau114.nonnegative_majorant_partial
  unless axs.all (fun a => #[``propext,``Classical.choice,``Quot.sound].contains a) do
    throwError "RUN114 unexpected axiom"
  logInfo "RUN114_FINITE_POSITIVITY_GUARD_OK"
"""
if __name__=='__main__':
    import sys
    if '--lean' in sys.argv: print(LEAN)
    else: main()
