import New.Endgame.PrimeError
import Lean

/-!
# RUN93 — exact strength of RUN92's untwisted mean target
28 November 2026. Dependency lane 12. RESULT: source-linked human
implication and conditional converse, not an RH proof; Lean consumer
PREPARED, not executed. Credit Alpöge, Sernau, Anthropic collaborators
and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
SWARM, AGENTS, HANDOFF, continuity, state/log/protocol start sections
read. Latest peer commits inspected: 2671a132 (C1/B4 common trace),
8a3c2093 (A1 marked caller), 3c071d55 (restricted energy), 2561b00d
(B4 total rank). No duplicate commit found for untwisted mean/kernel/Landau
searches; no claim of historical novelty.

Actual sources at compact pin:
New/Endgame/PrimeError.lean 63eb3d79d95ad815878e623b96f237240058c8e2
  lambdaClass, primeError_eq_sum, isPolar_primeError;
Lib/Analytic/Landau/PolarLandau.lean 6b80c9062a74ecadcd9c51f9459cb3c71ac2ded9
  LSeriesHasSum_mul_vonMangoldt, entireL_ne_zero,
  tendsto_sub_mul_logDeriv_entireL, IsPolar.landau;
New/Endgame/OneSidedCriterion.lean 93f9a2f5e8cde2438a3cbf030ba823c9613d0ba3;
New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a
  Data.remainder_eq, Data.short_forms, Data.enough_forms.
RUN88 blob 5b6f3b12f54d2c12d9de8d90b2a41b639c5aadbc (kernel and chord),
RUN92 commit d90fb8b9a95b55437daa0bc79ba7a5c42be59e1d (CRT moments).
Do not import New.Main or a claimed RH theorem.

## 1. The actual mean comparison, with all quantifiers

Fix M=18480, h=phi(M)=3840, and let
 A(t)=sum_{n<=t, n=1 mod M} Lambda(n),
 A_pi(t)=sum_{p<=t, p=1 mod M} log p.
For B=A or A_pi set
 R_B(t)=-integral_t^infinity (B(u)-u/h)/u^2 du,
 H_B(x)=integral_1^x R_B(t)dt.
These are UNTWiSTED functions, not native primeError(d,M).
The classical fixed-modulus PNT error O_M(u exp(-c sqrt(log u)))
for A, together with the elementary prime-power bound, gives absolute
convergence, R_B(t)->0, continuity and boundedness on [1,infinity).
Only fixed-modulus PNT is needed here (Siegel-Walfisz, fixed M);
no GRH used for this implication.

For finite y>=x>=1 define the exact RUN92 mean
 J0(x,y)=integral_1^x (u-1) A_pi(u)/u^2 du
          +(x-1) integral_x^y A_pi(u)/u^2 du,
 L(x,y)=((x-1)log y-x log x+x-1)/h.
The earlier finite kernel equals J0, by finite sum/integral exchange.
By the definition of R_B, R_B'(t)=(B(t)-t/h)/t^2 almost everywhere.
The RUN88 anchor identity therefore holds for the prime-only mean:
 H_Api(x)=(x-1)R_Api(y)+L(x,y)-J0(x,y).
As y tends to infinity with x FIXED, the left side is the limit of
L-J0. There is no unknown normalization constant.

Consider the proposed all-tolerance mean estimate (U):
 for every 0<eps<.01, all sufficiently large quartic x=k^4,
 there are arbitrarily large y>=x such that
 J0(x,y)>=L(x,y)-x^(1/2+4eps).
The cutoff can depend on eps and k. This is precisely the missing
mean input of RUN92, at its requested exponent; allowing a fixed
multiplicative constant or halving eps has no effect on the
all-tolerance conclusion. It does not assert the original twisted W.

Since A>=A_pi, R_A<=R_Api, H_A<=H_Api. Holding x fixed and taking the
cofinal y limit gives H_A(x)<=x^(1/2+4eps) at every sufficiently large
quartic x. The same RUN88 semiconvexity argument applies:
 H_A(x)+x log(x)/h is convex,
 because its derivative is R_A(x)+(log x+1)/h, with a.e. derivative
 A(x)/x^2>=0. For a=k^4<=x<=b=(k+1)^4, the chord correction is
 <=(b-a)^2/(8ha)<=225 sqrt(x)/(8h). Consequently
 H_A(x)<=16^(1/2+4eps) x^(1/2+4eps)+225 sqrt(x)/(8h).
Absorb the constants into the positive eps margin, obtaining
 H_A(x)<=x^beta eventually, beta=1/2+8eps.

## 2. The mean itself already detects EVERY base zero

For Re s>1 let D(s)=sum_{n=1 mod M} Lambda(n)n^(-s).
By character orthogonality at the identity class and the exact
LSeriesHasSum_mul_vonMangoldt identity, writing
 G(s)=sum_{chi mod M} logDeriv(entireL chi)(s), we have
 D(s)=(1/(s-1)-G(s))/h.
The pole correction must be retained: there is precisely one principal
character, and entireL removes its pole. Set
 Q(s)=D(s)/s-1/(h(s-1))=-(1+G(s))/(h s).
The second equality cancels the apparent pole BEFORE taking bounds.
Let kappa=integral_1^infinity (A(t)-t/h)/t^2 dt.
Partial summation gives Q(s)=integral_1^infinity
 (A(t)-t/h)t^(-s-1)dt for Re s>1, and the fixed PNT tail justifies
 kappa=Q(1) by dominated convergence along the real axis.
R_A(1)=-kappa. Integration by parts gives
 Phi(s)=integral_1^infinity R_A(t)t^(-s)dt
       =(Q(s)-Q(1))/(s-1).
Boundary at infinity vanishes for Re s>1 since R_A is bounded.
Now F(v)=exp(-v)H_A(exp v) for v>=0, extended by zero for v<0.
Its Laplace witness in the native IsPolar normalization is
 Psi(s)=Phi(s)/s
       =(Q(s)-Q(1))/(s(s-1)).
Indeed substitute t=exp(v) and integrate H_A(t)t^(-s-1) by
parts, using H_A(1)=0, H_A(t)=O(t). This is also RUN89's smoothing.
All integrals absolutely converge for Re s>1, hence on Re s>2
as required by IsPolar. F is continuous and bounded on v>=0.

The witness is meromorphic (finite sum of logarithmic derivatives).
At s=1, Q analytic by entireL_ne_zero, hence Psi has a removable
singularity there. There are no poles on Re s>=1. At any rho with
0<Re rho<1 put U(rho)=sum_chi analyticOrderNatAt(entireL chi) rho.
By the native logarithmic-derivative residue theorem,
 RESIDUE = U(rho)/(h*rho^2*(1-rho)).
All summands in U are nonnegative integers; shared zeros ADD.
This has the correct sign: at any real r in (0,1) it is >=0;
at real r>=1 the residue is zero, including r=1. The complex
denominator is nonzero in 0<Re rho<1. Thus a zero of ANY base
character gives a nonzero residue. There is no twist subtraction and
no need for a real-zero avoidance premise in this UNTWiSTED argument.

The above verifies the human IsPolar fields, with the punctured limit
at 1 equal to zero. Define residue at s=1 to be zero (Lean division
is total, so the displayed expression is zero there as well).
From (U), F(v)<=exp((beta-1)*v) eventually. Apply the native
IsPolar.landau. For Re rho>beta it forces U(rho)=0 (rho>=1 already
handled by entireL_ne_zero).
Choose eps small enough for each putative Re rho>1/2. Therefore (U)
implies right-half nonvanishing of EVERY Dirichlet entireL mod M,
not just zeta. For primitive conductors dividing M the extra
imprimitive Euler factors cannot vanish in Re s>0; reflection of
the primitive completed functions gives GRH for those conductors.
In particular the principal character yields RH by the already
source-matched principal-character induction and reflection.

## 3. Converse and scoped obstruction

Conversely, assume GRH for those fixed-modulus characters solely for
the purpose of identifying the logical strength of (U). The standard
explicit formula bound (Montgomery--Vaughan, Multiplicative Number
Theory I, Theorem 13.7, eq. 13.20) and character orthogonality give
 A_pi(t)=t/h+O_M(sqrt(t) log^2(2t)).
Reference: https://ndl.ethernet.edu.et/bitstream/123456789/23715/1/Hugh%20L.%20Montgomery.pdf
(theorem statement checked in search output; no new proof of it).
Integrate the error divided by t^2: R_Api(t)=O_M(t^(-1/2)log^2(2t)).
Integrate once more: H_Api(x)=O_M(sqrt(x)log^2(2x)).
For every eps>0 and sufficiently large x, this is <=x^(1/2+4eps)/2
in absolute value. For each such FIXED x choose all sufficiently
large y with |(x-1)R_Api(y)|<=x^(1/2+4eps)/2. The exact anchor
identity proves (U). This is a conditional converse, not an
unconditional estimate and not an invocation of GRH in the proof
of the forward direction.

Thus RUN92's mean route, if pursued by proving (U), is equivalent
to fixed-modulus GRH, a stronger family target than RH alone.
The finite CRT variance does not discharge it, regardless of the
number of tested sign patterns. This is a precise reason to stop
treating mean control as a simpler independent arithmetic supplier.
It does NOT prove that direct biased twist selection is impossible
or that the original star path cannot be shortened. In particular
the fixed-block quantifier gap in RUN92 remains separate.
Do not mark any A/B/C or full-RH obligation closed.

## 4. Verification and continuation

Local Python/SymPy exact algebra check executed (no numerical zero
finding, no Lean/lake on PATH); reproducible commands:
    import sympy as S
    s,r,k,m=S.symbols('s r k m', nonzero=True)
    Q=(1/(s-1)-k)/(m*s)-1/(m*(s-1))
    assert S.cancel(Q+(1+k)/(m*s))==0
    n=S.symbols('n', positive=True)
    F=-n/(m*s**2*(s-1)*(s-r))
    assert S.simplify(S.limit((s-r)*F,s,r)-n/(m*r**2*(1-r)))==0
    from fractions import Fraction as f
    checks=0
    for den in range(2,41):
      for num in range(1,den):
        r=f(num,den)
        for n in (0,1,2,7,11):
          for m in (1,8,3840):
            z=f(n,m)/(r*r*(1-r))
            assert z>=0 and (z==0)==(n==0)
            checks+=1
    assert checks==11700
Observed two exact symbolic identities and 11700 real residue cases.
These verify scalar algebra only, not the analytic theorem or (U).
No new native rh_scan/prune/reduce/auto/frontier or graph audit
executed. The following consumer is prepared for the warm analytic
workspace; its IsPolar and real residue-sign supplier premises are
explicit. Do not queue a redundant native job just for this rejected
mean route. Preserve original and reduced graphs.

Shared RUN109 expected receipts run92_squared_star_results.json
and six_root_comparison.json under compute/rh-compact-urt-native-endpoint-join-20261128/outputs/run92/
both returned 404 at inspection. Latest orchestrator summary blob
e368bc25ba15fb73a5fd263494d99b6e29ecebf6, run 46166352032, is a
physical orchestrator verdict, not a Lean verification of this file.
Native endpoint remains conditional and root arithmetic remains open.

RESUME HERE: return to actual native arithmetic supplier
Data.remainder_eq -> Data.integral_forms_long -> star on the SAME D.
Use the shared RUN109 graph when available to isolate the earliest
unreplaced arithmetic supplier in that chain, with its exact caller
premises; do not repeat the untwisted mean route or duplicate peer
A1/B4 work. HANDOFF prime / audit / integration. RH OPEN.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Complex Filter
namespace RHDepUntwistedMean93

/-- Exact native Landau consumer for a supplied untwisted residue witness.
The analytic construction of the witness and eventual bound are premises;
this is not a proof of the proposed mean estimate. -/
theorem untwisted_zero_order
    (m : ℕ) (ord : ℂ → ℕ) (hm : m ≠ 0)
    {F : ℝ → ℝ} {β : ℝ} (hβ : 0 < β)
    (hp : IsPolar F (fun s => (ord s : ℂ) / ((m : ℂ)*s^2*(1-s))))
    (hr : ∀ x : ℝ, β < x →
      0 ≤ ((ord (x : ℂ) : ℂ) / ((m : ℂ)*(x : ℂ)^2*(1-(x : ℂ)))).re)
    (hw : ∀ᶠ v in atTop, F v ≤ Real.exp ((β-1)*v))
    {ρ : ℂ} (hρ : β < ρ.re) (hρ1 : ρ ≠ 1) :
    ord ρ = 0 := by
  have hρ0 : ρ ≠ 0 := by
    intro he
    rw [he, Complex.zero_re] at hρ
    linarith
  have hm' : (m : ℂ) ≠ 0 := by exact_mod_cast hm
  have hden : (m : ℂ)*ρ^2*(1-ρ) ≠ 0 :=
    mul_ne_zero (mul_ne_zero hm' (pow_ne_zero _ hρ0))
      (sub_ne_zero.mpr (Ne.symm hρ1))
  have hz := hp.landau hβ hr hw hρ
  by_contra hn
  have hn' : (ord ρ : ℂ) ≠ 0 := by exact_mod_cast hn
  exact (div_ne_zero hn' hden) hz

end RHDepUntwistedMean93

#print axioms RHDepUntwistedMean93.untwisted_zero_order

open Lean in
run_cmd do
  let n := ``RHDepUntwistedMean93.untwisted_zero_order
  let axs ← collectAxioms n
  unless axs.all (fun a => #[``propext, ``Classical.choice, ``Quot.sound].contains a) do
    throwError "RUN93 unexpected axioms {axs}"
  let i ← getConstInfo n
  let some v := i.value? (allowOpaque := true) | throwError "missing native consumer value"
  unless v.getUsedConstants.contains ``IsPolar.landau do
    throwError "RUN93 missing native IsPolar.landau"
  logInfo "RUN93_UNTWISTED_CONSUMER_ONLY_OK"
