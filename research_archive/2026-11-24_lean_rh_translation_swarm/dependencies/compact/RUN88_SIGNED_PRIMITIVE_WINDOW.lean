import New.Endgame.PrimeError
import Lean

/-!
# Dependency RUN88 — signed primitive prime-window criterion (28 Nov 2026)
RESULT: conditional human proof of a new analytic transport; scalar Lean
adapter PREPARED, not compiled. RH OPEN. Credit Levent Alpöge, Luke Sernau,
Anthropic collaborators and Claude. Compact source lsernau/grh-lean at
72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679. No old-pin results imported.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, continuity, state/log/protocol read. Native source
PrimeError.lean 63eb3d79d95ad815878e623b96f237240058c8e2 and PolarLandau.lean
6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9 read at compact pin.
Own RUN85 45f43a9e3282ff15407cd66e77483a4e9efc9be0, RUN87 cd51ee6f7e6ae9f131bc30c617effddb5b3b5c35,
peer fixed-class mass 0476c663dccc7ffbe2c2a6fd4494ab58b1cf5d20,
weighted canonical cost a94c86d6d198c262de5001300eb45780434f8c2f,
pair residue 797c1647450b4c3c67001fac59ed3682a5938e71,
audit weighted contamination 17fd8c2630c6d84798812e62d0fca99bb08f8d93 read.
Search integrated prime error, primitive primeError, Laplace smoothing,
Cesaro Landau and smoothed prime error returned no duplicate. Old-pin
RUN13 positive-part kernel window is a distinct argument and not imported.
No claim of historical novelty.

## 1. Exact reduction: allow cancellation over scale, not just across primes

Fix epsilon in (0,.01), beta0=1/2+4epsilon, beta=1/2+8epsilon.
Use the SAME fixed finite eligible real-safe block B, M=18480, positive
normalized weights w(d)=(log d/d)/sum_B(log p/p), as peer audit 17fd8c26.
Keep its count |B| >= X^(1-2epsilon/9) in arbitrarily distant dyadic
windows, and its real-zero avoidance condition at beta. Neither B nor
weights can vary with the prime-error variable x. Set
  R(x)=sum_B w(d) primeError(d,M,x),
  E(v)=R(exp v), H(x)=integral_1^x R(t) dt.
The audit's finite weighted IsPolar supplier is retained:
  IsPolar E r, r(s)=(U(s)-sum_B w(d) T_d(s))/(phi(M)*s*(1-s)).
All fixed-modulus PNT tail, count and multiplicity/density guards retained.
In particular r(real s) has nonnegative real part for s>beta, and the
audit proves r(rho) is nonzero at a hypothetical fixed base zero rho
with Re rho>beta for sufficiently distant eligible B. No zero avoidance
for a moving family, no implication from a mean to singleton-goodness.

Define F(v)=exp(-v)*H(exp v) for v>=0, zero for v<0.
The new sufficient arithmetic premise is the SIGNED PRIMITIVE bound
  H(k^4) <= (k^4)^beta0 for every sufficiently large integer k.    (P)
No individual prime endpoint bound, and no pointwise bound on R,
is stipulated. The positive part is NOT taken before integrating.
This relaxes the requested arithmetic object, not a claim of strict
separation on actual primeError or of a proved arithmetic estimate.

## 2. Same quartic grid works: exact semiconvex primitive

Let lambda(n)=sum_B w(d) lambdaClass(d,M,n)>=0, phi=phi(M)>0 and
kappa=sum_B w(d) Re logDerivMean(d,M,1). Source primeError_eq_sum, with
one common integer cutoff >=x, gives
  H(x) = sum_{n<=x} lambda(n) [(x-n)/n-log(x/n)]
         -(x log x-x+1)/phi -(x-1) kappa.                         (1)
Here x>=1, n>=1. This follows by integrating each continuous hinge
(1/n-1/t)_+ from t=1 to x. Each hinge primitive is convex in x
because its derivative is (1/n-1/x)_+, nondecreasing on x>0.
Consequently H(x)+(x log x)/phi is convex on x>=1, by finite
summation on each bounded interval and addition of an affine function.
No derivative at prime-power discontinuities is assumed.

For a=k^4<=x<=b=(k+1)^4, k>=1, t=(x-a)/(b-a), convexity yields
  H(x) <= (1-t)H(a)+t H(b)
       + [(1-t)a log a+t b log b-x log x]/phi.
Since g''(u)=1/u<=1/a for g(u)=u log u on [a,b],
g(u)-u^2/(2a) is concave there. Thus the bracket is at most
t(1-t)(b-a)^2/(2a) <= (b-a)^2/(8a).
Since b-a<=15 k^3, b<=16a, the correction is <=225 sqrt(x)/(8phi).
(P) therefore gives H(x)<=16^beta0 x^beta0+225 sqrt(x)/(8phi)
for all sufficiently large real x. Absorb the fixed constants using
beta-beta0=4epsilon>0: H(x)<=x^beta eventually, with coefficient ONE
as required by the native Landau lemma. This uses no prime distribution
estimate other than the retained premises. The primitive still works at
the quartic spacing, not a finer grid.

## 3. Smoothed IsPolar supplier and native Landau

If Phi is the meromorphic witness for E, then Phi(s)/s is a witness
for F. F is measurable (indeed continuous on v>=0), and from
|E(v)|<=C exp(v) we obtain |F(v)|<=C exp(v)/2 for v>=0.
For Re s>2, absolutely convergent Fubini gives
  integral_0^infty F(v) exp((1-s)v) dv
   = integral_0^infty exp(-s v) integral_0^v exp(u) E(u) du dv
   = (1/s) integral_0^infty E(u) exp((1-s)u) du = Phi(s)/s.
Absolute convergence follows from exp(-Re(s)*v) times C(exp(2v)-1)/2.
Phi/s is meromorphic; the factor 1/s is analytic on Re s>=1, so the
native analytic-at-1 field for (s-1)Phi is preserved. At any Re rho>0,
multiply the original punctured-limit field by the continuous 1/s
at rho. The residue is exactly r(rho)/rho. Thus IsPolar F (r/s).
For real s>beta>0 the sign is preserved: Re(r(s)/s)=Re(r(s))/s>=0.
The new grid conclusion gives F(v)<=exp((beta-1)v) eventually.
Apply actual IsPolar.landau to F. It forces r(rho)/rho=0 at every
Re rho>beta; rho!=0 implies r(rho)=0. The old audit's strict residue
numerator contradicts a base zero exactly as before. Retain its
all-tolerance quantifier and the existing principal-character
induction and reflection. No import of New.Main. This is the complete
human argument for the new analytic transport; a native Fubini/convexity
certificate for the actual IsPolar witness remains missing.

## 4. Constant-free, prime-only, two-part lower bound

Apply RUN85 exact difference R(t)-R(y)=log(y/t)/phi-W(t,y),
where W(t,y)=integral_t^y A(u)/u^2 du and A(u)=sum_{n<=u}lambda(n).
For y>=x>=1, integrate t from 1 to x. Tonelli for the nonnegative
finite-cutoff arithmetic weight (or elementary interchange of finite
sums and integrals) gives exactly
  H(x)=(x-1)R(y)+L(x,y)-J(x,y),
  L(x,y)=((x-1)log y-x log x+x-1)/phi,
  J(x,y)=integral_1^x (u-1)A(u)/u^2 du
          +(x-1)*integral_x^y A(u)/u^2 du.                        (2)
The lower part in J is essential; omitting it changes the kernel.
The normalization constant has canceled without assuming its value.
For finite fixed B the retained fixed-P PNT tail gives R(y)->0.
Consequently it is enough that for every sufficiently large x=k^4
there are arbitrarily large y>=x for which
  J_primes(x,y) >= L(x,y)-x^beta0.                               (W)
Here A_primes sums only over primes (n=p), with the exact lambda(p)
and class retained. Since J_full>=J_primes, (2) gives
H(x)<=x^beta0+(x-1)R(y); x is held FIXED while y tends to infinity,
so (P) follows. No uniform tail in B or moving x/y limit is used.
This is a constant-free signed scale-integrated prime lower bound;
it can be directly evaluated using finite prime sums. Explicit kernel
for each n<=y:
  j_n=(x-1)(1/n-1/y) - 1_{n<=x}[(x-n)/n-log(x/n)].
For n>y, j_n=0. For n<=x this simplifies to
1-1/n-(x-1)/y+log(x/n), with log(1)=0. For x<n<=y retain
(x-1)(1/n-1/y).

The prime-power omission can also be absorbed in the usual all-tolerance
comparison: RUN85's A_powers(t)<=2 sqrt(t)(log t)^2/log 2 implies
W_powers(t,y)=O(t^(-1/2)log^2(2t)) uniformly y>=t>=1. Integrating over
t in [1,x] gives J_powers=O(sqrt(x)log^2(2x)), negligible compared to
x^beta0. Thus the preceding stronger pointwise endpoint at half tolerance,
if available for the SAME block, implies the new prime-only inequality
at large x after making (x-1)R(y) small for that fixed x; this is a
conditional comparison, not a theorem giving the required blocks.

## 5. Scope and executed evidence

No claim that (W) holds. No native Lean executable (command -v lean/lake
empty). RUN102 status path on state branch returned 404; actual RUN99
status blob 294e96059d7723a0ca2162d790ff0d7aeb5dea6b confirms peer compiler
ERROR exit 1 at 09:36:01Z in 46129085575. Do not confuse earlier accepted
Run94 with the failed combined peer batch. No new CI PASS, native
rh_scan/prune/reduce/auto/frontier, graph or axiom report claimed.

Executed locally in Python Fraction, all assertions succeeded.
Exact symbolic kernel coefficients (rational part and coefficient of
log(x/n), with log(1)=0), quadratic comparison chord, and grid bound:
python code to reproduce:
from fractions import Fraction as F
cases=0
for x in range(1,41):
 for y in range(x,81):
  for n in range(1,y+2):
   direct=((x-1)*(F(1,n)-F(1,y)) if n<=y else F(0),0)
   if n<=x: direct=(direct[0]-F(x-n,n),1)
   if n==x: direct=(direct[0],0)
   if n<x: split=(F(1,x)-F(1,n)+(x-1)*(F(1,x)-F(1,y)),1)
   elif n<=y: split=((x-1)*(F(1,n)-F(1,y)),0)
   else: split=(F(0),0)
   assert direct==split
   cases+=1
chord=0
for a in range(1,41):
 for b in range(a,81):
  for j in range(17):
   t=F(j,16); x=(1-t)*a+t*b
   gap=((1-t)*a*a+t*b*b-x*x)/F(2*a)
   assert gap==t*(1-t)*(b-a)**2/F(2*a)
   assert 0<=gap<=F((b-a)**2,8*a)
   chord+=1
for k in range(1,10001):
 a=k**4;b=(k+1)**4
 assert (b-a)<=15*k**3 and b<=16*a
 assert F((b-a)**2,8*a)<=F(225*k*k,8)
x=4;y=8;n=2
assert F(n-1,n)-F(x-1,y)==F(1,8) # plus log 2
assert (x-1)*(F(1,x)-F(1,y))==F(3,8) # wrong if lower part deleted

Observed 121360 symbolic cases, 41140 exact chord cases, 10000 grid
cases; zero failures. Negative control: correct j_2=1/8+log 2,
upper-only contribution=3/8; they differ since log 2>1/2.
These are scalar kernel checks, not tests of the asymptotic inequality.

Original graphs RUN82/RUN85/RUN87 and all A/B/C obligations retained.
New source-level conditional graph:
fixed real-safe block + (W) + fixed-P tail -> primitive grid (P)
-> semiconvex chord -> smoothed IsPolar (Phi/s) -> native landau
-> audit residue contradiction -> existing reflection.
No global deletion or claim of strict improvement on actual data.

RESUME HERE: in the accepted compact Run88Endpoint analytic workspace,
formalize and replay the actual IsPolar smoothing supplier (Fubini,
measurable/growth/meromorphic and punctured-limit fields), then check
the direct native landau adapter below and its constructor-inclusive
dependency graph. This is the single next executable analytic task;
do not rebuild cold A/B/C, duplicate RUN102 repair, or assert (W).
HANDOFF prime / audit / integration. RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Complex Real Filter
namespace RHDepSignedPrimitive88

/-- Anchor cancellation, once the exact integral identity has been supplied. -/
theorem primitive_le_of_anchor (H U : ℝ)
    (h : ∀ η : ℝ, 0 < η → ∃ T L J : ℝ,
      H = T + L - J ∧ L-U ≤ J ∧ T ≤ η) : H ≤ U := by
  by_contra hn
  have hp : 0 < (H-U)/2 := by linarith
  obtain ⟨T,L,J,he,hJ,hT⟩ := h ((H-U)/2) hp
  linarith

/-- Exact quadratic comparison term used by the primitive chord. -/
theorem chord_quadratic (a b t : ℝ) :
    (1-t)*a^2+t*b^2-((1-t)*a+t*b)^2 = t*(1-t)*(b-a)^2 := by ring

theorem quartic_gap (k : ℝ) (hk : 1 ≤ k) :
    (k+1)^4-k^4 ≤ 15*k^3 := by
  have hk0 : 0 ≤ k := by linarith
  have h1 : 0 ≤ k-1 := sub_nonneg.mpr hk
  have h2 : k ≤ k^2 := by nlinarith [mul_nonneg h1 hk0]
  have h3 : k^2 ≤ k^3 := by nlinarith [mul_nonneg h1 (sq_nonneg k)]
  have h4 : 1 ≤ k^3 := hk.trans (h2.trans h3)
  nlinarith only [h2,h3,h4]

/-- Actual native Landau consumer. The smoothed IsPolar and real residue
sign are explicit premises; this adapter does NOT prove the smoothing
supplier or the arithmetic grid. -/
theorem landau_smoothed_consumer {F : ℝ → ℝ} {r : ℂ → ℂ} {β : ℝ}
    (h : IsPolar F (fun s => r s / s)) (hβ : 0 < β)
    (hr : ∀ x : ℝ, β < x → 0 ≤ (r (x : ℂ) / (x : ℂ)).re)
    (hw : ∀ᶠ v in atTop, F v ≤ Real.exp ((β-1)*v))
    {ρ : ℂ} (hρ : β < ρ.re) : r ρ = 0 := by
  have hzero : ρ ≠ 0 := by
    intro he
    rw [he, Complex.zero_re] at hρ
    linarith
  have hz := h.landau hβ hr hw hρ
  by_contra hne
  exact (div_ne_zero hne hzero) hz

end RHDepSignedPrimitive88

#print axioms RHDepSignedPrimitive88.primitive_le_of_anchor
#print axioms RHDepSignedPrimitive88.chord_quadratic
#print axioms RHDepSignedPrimitive88.quartic_gap
#print axioms RHDepSignedPrimitive88.landau_smoothed_consumer

open Lean in
run_cmd do
  for n in #[``RHDepSignedPrimitive88.primitive_le_of_anchor,
      ``RHDepSignedPrimitive88.chord_quadratic,
      ``RHDepSignedPrimitive88.quartic_gap,
      ``RHDepSignedPrimitive88.landau_smoothed_consumer] do
    let axs ← collectAxioms n
    unless axs.all (fun a => #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
      throwError "RUN88 unexpected axiom {n}: {axs}"
  let i ← getConstInfo ``RHDepSignedPrimitive88.landau_smoothed_consumer
  let some v := i.value? (allowOpaque := true) | throwError "missing native consumer value"
  unless v.getUsedConstants.contains ``IsPolar.landau do
    throwError "RUN88 missing native IsPolar.landau"
  logInfo "RUN88_SIGNED_PRIMITIVE_SCALAR_AND_CONSUMER_OK"
