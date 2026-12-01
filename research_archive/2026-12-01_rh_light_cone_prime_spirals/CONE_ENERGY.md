# Cone energy — C1 exact circular-segment echo and signed interference
2026-12-01. Independent RH light-cone / logarithmic time / prime spiral project. Status: analytical derivation, independent audit pending; G1 OPEN. Eight numerical kernel controls, two signed Gram controls and eight finite discrepancy controls executed in the local sandbox; not Lean, CI or proof of an asymptotic. No old project files, physical gates or protected workflows changed.

Preflight: AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity protocol, BOARD.md blob c3a5883fe802b5178b4b022c49185b0b08c1f13a, ZERO_EXCLUSION.md blob 32f19f869901d476572b425ea2e1c7f4d9b2757d, SCATTERING.md blob 03f29894f201e1a6fd4e21851098c410f25a5c8a, SPIRAL_INTERACTIONS.md blob 10545d3a3e4e5332518d8ab3dd07d376ea281efc and CRITICAL_THRESHOLD.md blob 1cc0107c9f6a207cd0be67e93e97d7edba4a49c2 read. Owned file absent at intake. Recovered dated conversation summaries 30 Nov 17:56–18:30 and 1 Dec 06:23–07:00: finite all-pass delays, candidate H/K/h, cusp-based lower tail claim, all-pass counterexample. Raw receipts and full transcripts unavailable; no prior explicit circular-segment formula or finite echo Gram calculation recovered. No claim of literature novelty. Use peer Z1–Z2 for the exact transform and L2 boundary norm, not RH or a standalone Mertens bound.

## C1a. Exact elementary kernel; signed arithmetic geometry

Write a_n=totient(n)/n, y=e^T, and use K(t)=0 for t<=0. For t>0 the supplied convolution is
K(t)=2 int_0^t (1-2u)e^(-u)/sqrt(1-e^(-2(t-u))) du.
First set v=t-u, then x=sqrt(e^(2v)-1), so dx=e^v dv/sqrt(1-e^(-2v)). Integration of log(1+x²) gives x log(1+x²)-2x+2 arctan x. Evaluating endpoints yields
K(t)=2e^(-t)[2 arctan sqrt(e^(2t)-1)-sqrt(e^(2t)-1)].
Equivalently for 0<u<=1 set
k(u)=4u arccos u-2 sqrt(1-u²),
w(u)=2[sqrt(1-u²)-u arccos u]=2 int_u^1 arccos v dv.
Set k(0)=-2, w(0)=2, extend both by 0 above 1. Then K(t)=k(e^(-t)), k=-(u w)' on (0,1), w'=-2 arccos u, w>=0. The positive geometric weight is an integral of the circular angle; it is not a physical cone metric. Its derivative is a signed echo. The exact primitive is
int_0^u k(v)dv=-u w(u).
Thus int_0^1 k=0 and int_0^1 w=pi/4 (integration by parts or the elementary circular integrals). The continuum main term cancels exactly, not by fitting. The endpoint at t=0 is continuous and K(t)~2 sqrt(2t); as t→infty K(t)→-2.

k has exactly one interior sign change. In the x variable its sign is that of f(x)=2 arctan x-x, with f(0)=0, derivative (1-x²)/(1+x²), and f(x)→-infty. The positive root x0>1 is unique, and sqrt(3)<x0<sqrt(15) because f(sqrt(3))=2pi/3-sqrt(3)>0 and f(sqrt(15))<pi-sqrt(15)<0. Thus r=(1+x0²)^(-1/2) is in (1/4,1/2), k<0 on (0,r) and k>0 on (r,1). Let P(y)=sum_{n<=y} a_n max(k(n/y),0), N(y)=sum a_n max(-k(n/y),0). Then h(T)=P(y)-N(y). Since sum_{n<=y} a_n = y/zeta(2)+O(log(2+y)) by a_n=sum_{d|n}mu(d)/d, floor summation and absolute tail of sum mu(d)/d², the rescaled measures y^(-1) sum_{n<=y} a_n delta_(n/y) converge weakly on [0,1] to Lebesgue/ zeta(2) (interval masses converge; approximate continuous test functions by step functions). Consequently
P(y)/y -> r w(r)/zeta(2),  N(y)/y -> r w(r)/zeta(2).
Both constants are strictly positive and equal; r w(r)=r sqrt(1-r²) by k(r)=0. Both opposing arithmetic amplitudes are individually of order e^T, even though h belongs to L². This quantifies the destructive cancellation required; the unsigned sum cannot be used as an RH-scale upper bound. No bound for their fine difference follows from their asymptotic equality.

## C1b. Finite signed Gram kernel and explicit sign counterexamples

For 0<=A<B<infty, let I={1,...,floor(e^B)} and
G_nm(A,B)=int_A^B K(t-log n)K(t-log m)dt.
Exactly, int_A^B |h|² = sum_{n∈I}a_n² G_nn + 2 sum_{n<m in I}a_n a_m G_nm.
All sums are finite; G is positive semidefinite by the integral of a real square, not entrywise nonnegative. On (log 4,log 8), K(t-log 1)<0 while K(t-log 4)>0 by the sign test above, hence G_1,4(log4,log8)<0. On (log8,log16), K(t) and K(t-log2) are strictly negative, hence G_1,2(log8,log16)>0. Both signs occur for actual arithmetic indices and positive a_n. The negative-entry example is not just an artificial signed coefficient vector. One cannot drop negative cross terms to obtain a useful sharp bound or assume all cross terms suppress the diagonal. Nor can one take B=infty entrywise: for each fixed n,m the product tends to 4 and its integral diverges. The finite-window sum must be formed BEFORE the upper limit B→infty. This is the precise domain obstruction to a naive positive Gram tail argument.

## C1c. New exact positive-weight discrepancy and local energy identity

Set J(T)=sum_{n<=e^T} a_n w(ne^(-T)), with J=0 on negative T. It is nonnegative, locally C¹ because w(1)=w'(1)=0, and
h(T)=J'(T)-J(T),  e^(-T)J(T)→c=pi/(4 zeta(2))=3/(2pi)
by the same weak convergence. Also H(1)=c by the peer exact transform (xi(1)=1/2, xi(2)=pi/6). No pole at 1 is used. Let q(T)=J(T)-c e^T for all real T. Integrating (e^(-T)J)'=e^(-T)h and using the limit gives the exact future average
q(T)=-int_0^infty e^(-v)h(T+v)dv.
The zero-extended h belongs to L²(R), ||h||²=1/2 by peer Z2. Hence q∈L²(R) by Young, q'=q+h∈L²(R), and q(T)→0 as T→infty because
|q(T)|² <= (1/2) int_T^infty |h(u)|² du <= 1/4 (T>=0).
In particular the smoothed arithmetic count J(log y) differs from 3y/(2pi) by at most 1/2 for EVERY y>=1, unconditionally. Moreover, using h=q'-q, exact integration by parts on [T,B] followed by B→infty gives
E(T)=q(T)² + int_T^infty [q'(u)²+q(u)²]du.    (CE)
This is a genuinely nonnegative local energy identity with explicit arithmetic q, not an assumed cancellation. It converts the original interference estimate into a circular-segment quadrature discrepancy and its logarithmic derivative. It does not itself give the requested exponential upper bound. It uses no fitted scale, golden ratio, physical dynamics or assumption of RH.

Check total norm independently in the transform domain: with Fourier convention exp(-itT), the future average multiplier is -1/(1-it), so |Q(it)|²=(1+t²)^(-2). Thus ||q||²=||q'||²=1/4 on R (elementary integrals). For T<0, q=-c e^T, so both positive-time norms equal 1/4-c²/2, consistent with CE at T=0 and q(0)=-c. This also distinguishes the exact derivative energy from an unsigned cone norm.

## C1d. Discrepancy cannot have an eventual fixed sign (analytic obstruction)

The arithmetic q above is negative at the finite sampled y below. Nevertheless an eventual one-sign theorem is impossible. For Re s>1 (and by L² for Re s>0), integration by parts in h=q'-q gives
Q_+(s)=int_0^infty e^(-sT)q(T)dT=(H(s)-H(1))/(s-1).
The point s=1 is removable; by Z1 every nontrivial zero rho gives a genuine pole at s=rho-1, while Q_+ is analytic at every real s>-1 (eta shows zeta has no real zeros in (0,1), xi has no real zeros there; xi functional equation and Euler product cover the remaining real arguments). Classical existence of nontrivial zeros supplies at least one such nonreal pole with real part>-1. If q were eventually of either fixed sign, take g=+q or -q on [T0,infty) so g>=0. Its Laplace transform differs from +/-Q_+ by an entire compact-support integral. Its abscissa of absolute convergence sigma_c is <=0 by L² and >=Re(rho)-1>-1 by the genuine pole (a holomorphic integral further left would contradict the meromorphic identity). A nonnegative Laplace density must have a singularity at the real abscissa: if it were analytic near sigma_c, choose a real c0>sigma_c sufficiently close that a Taylor disk extends left of sigma_c. At c0 the coefficients of the expansion in c0-s are the nonnegative integrals int T^j exp(-c0 T)g(T)dT/j! (choose T0>=0). For real r>c0-sigma_c inside that disk, monotone convergence sums them to int exp(-(c0-r)T)g(T)dT, finite, contradicting the abscissa. Here the transform is analytic at the real sigma_c by the explicit formula, contradiction. Thus q takes positive and negative values arbitrarily late. This is not evidence of off-line zeros; ordinary critical-line zeros already force this obstruction. Positivity of w or eventual convergence of J/y is insufficient to fix the sign of the arithmetic discrepancy.

## Executed sandbox controls (Python 3, NumPy, SciPy)
Run the following stand-alone script; no network, random parameters or RH assumption. Quadrature/floating-point controls are not exact proof of asymptotics.
```python
import numpy as np
from scipy.integrate import quad
from math import *
N=10000
phi=np.arange(N+1,dtype=np.int64)
for p in range(2,N+1):
    if phi[p]==p: phi[p::p]-=phi[p::p]//p
def k(t):
    x=exp(-t)
    return 4*x*acos(x)-2*sqrt(max(0,1-x*x))
for t in [.01,.1,.3,.7,1,2,5,10]:
    val=quad(lambda z:4*(1-2*(t-z*z))*exp(-(t-z*z))*z/sqrt(-expm1(-2*z*z)) if z else 2*sqrt(2)*(1-2*t)*exp(-t),0,sqrt(t),epsabs=1e-12)[0]
    assert abs(val-k(t))<1e-10
for n,m,A,B,sgn in [(1,4,log(4),log(8),-1),(1,2,log(8),log(16),1)]:
    g=quad(lambda t:k(t-log(n))*k(t-log(m)),A,B,epsabs=1e-10)[0]
    assert g*sgn>0
    print(n,m,g)
for y in [1,2,3,10,20,100,1000,10000]:
    n=np.arange(1,y+1);x=n/y;a=phi[1:y+1]/n
    w=2*(np.sqrt(1-x*x)-x*np.arccos(x))
    q=np.dot(a,w)-3*y/(2*pi)
    assert abs(q)<=.5+1e-10
    print(y,format(q,'.12g'))
```
Actual output: 8 kernel quadrature checks passed tolerance 1e-10. Gram entries (1,4) -0.4465307259197006 and (1,2) +0.9930034519422652. q values at y=1,2,3,10,20,100,1000,10000 respectively -0.477464829276, -0.270076402179, -0.182772470769, -0.0493925778576, -0.0273154593492, -0.00493190689703, -0.000660681331738, -0.000166034237736. All 8 controls met the bound; their negative signs cannot persist eventually by C1d. No test of infinite tail or CI claimed.

## RESUME HERE
Single next question: obtain an upper bound on the two terms in CE, using the actual arithmetic circular-segment quadrature and signed derivative, rather than absolute bounds on P,N or an eventual-sign argument (now ruled out). In particular test whether a local derivative estimate from the exact endpoint cusp plus signed arithmetic cell discrepancies can be uniform on exponentially increasing y, with no assumption on zero location. The target remains E(T)=O_epsilon(exp(-(1-epsilon)T)); no independent estimate at that rate is established. Keep the finite Gram domain and peer S1 leakage inequality; do not repeat their proof. Manager owns BOARD.md; no changes to peer or historic files. Sources: peer Z1–Z2 and S1–S2 at blob anchors above, classical Fourier Plancherel and elementary eta/Euler-product facts. This is not a physical gauge law or RH closure.


## C2 — 2026-12-01: unconditional mesoscopic smoothing of the joint high-divisor and constant echo sector

Status: analytic derivation, independent audit pending; G1 OPEN. Fresh preflight AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M2 809fdef2bc5a986ea7bffa681c156f68173a9b8a, prior C1 c457c368e7ec59c5a7a1e70e322506a230f95bd0, AUDIT A2 9c2f3265e4ea52f10527e51c93a0b10ebc7dbe19, ARITHMETIC_SPECTRUM A4/A5 c2c841127f0f616a7a7e32bd1ab058fe0b920ab6, ZERO_EXCLUSION Z4 329db348c1c9ae87e37e0dddceccbb7f9eaa6d62, SCATTERING S2 516b5fc00511ee3507e535e3731a21d30f3c1eed, OBLIGATIONS I1 0aaf8b0fcc5c9be232ed42750d742e473c32727b read. M2 and A4 accepted in scope by A2; A2c's resolved energy is not a total echo bound. Z4 and S2 offer other paid localization remainders; this delta instead treats translations in the radius variable y=exp(T), not Fourier time or resonance heights. Earlier recovered conversations are represented in BOARD/C1, raw historical receipts remain unavailable. No physical interpretation, old project change, or claim of literature novelty.

### C2a. Keep the constant sector inside a continuous receiver

Set S(x)=sum_(m<=x) k(m/x) for x>0, with S(x)=0 for x<1, k as in C1. For Y>=16 let 4<=D<=Y be an integer. On y>=Y the divisor identity and M2 yield the exact split
  h(log y)=L'_D(y)+R_D(y),
  L'_D(y)=sum_(d<=D) mu(d)/d [S(y/d)-1],
  R_D(y)=sum_(d<=D) mu(d)/d + sum_(D<d<=y) mu(d)/d S(y/d).       (C2.1)
Do not separate the summands of R_D for decay purposes. It contains the full nonoscillatory sector and high ORIGINAL divisor wave sector, not exactly M2's high reduced-denominator sector. The difference between these two choices is already paid: expand L'_D by M2 and reduce j/d=a/b, so its c_b is the frozen sum over l<=D/b, bounded absolutely by zeta(2). The A4 dyadic Gram proof applies verbatim with fixed coefficients rather than moving activations, giving
  ||L'_D||_Y <= C [log(2D)/sqrt(Y) + D sqrt(log(2D))/Y + D/Y + (D/Y)^(3/2)],
  ||f||_Y^2=Y^-1 int_Y^(2Y) |f(y)|^2 dy.
Thus for D=floor(sqrt Y), both L'_D and M2's L_D have squared norm O(log^2 Y/Y), and their difference does too. No limit in d or discarded constants. C2.1 is useful because S(1)=0, so the high receiver is continuous at EVERY activation y=d (including those with d>D).

### C2b. Cusp derivative bound and exact-scale translation estimate

For x>=1 noninteger, put theta=x-floor(x) in (0,1). Differentiating the finite sum gives
  S'(x)=x^-1 sum_(m<=x) g(m/x),
  g(u)=-u k'(u)=-4u arccos(u)+2u^2/sqrt(1-u^2).
Since k(1)=0 and int_0^1 k=0, integration by parts gives int_0^1 g=0. The first component of g has bounded variation on [0,1], so its sum minus x times its integral is O(1): compare each mesh cell with its right endpoint and bound the last partial cell. The second component v(u)=2u^2/sqrt(1-u^2) is increasing. Writing M=floor x, comparison with right and left rectangle sums on the complete cells bounds the error by v(M/x)+x int_(M/x)^1 v(u)du. These are at most C sqrt(x/theta) and C sqrt(x theta), respectively. Hence
  |S'(x)| <= C x^(-1/2) (1+theta^(-1/2)).                         (C2.2)
S is locally absolutely continuous across integer x: each k(m/x) enters continuously with an integrable square-root derivative, including x=1, and there are only finitely many terms locally. S'=0 for x<1. Thus the derivative bound can be integrated without delta terms. This is the cancellation of the continuum BEFORE bounding the derivative.

For 0<r<=D/2 and D<d<=3Y put delta=r/d<=1/2. On the part of the x interval x=y/d through x+delta where S' is active, x>=Y/d and x>=1, so x^(-1/2)<=sqrt(d/Y). Let P(v)=1+{v}^(-1/2), extended 1-periodically (values at integers immaterial). Then
  |S((y+r)/d)-S(y/d)| <= C sqrt(d/Y) int_(y/d)^(y/d+delta) P(v)dv.
The squared integral of this last periodic primitive over one period is <= C delta^2 log(2/delta): on the arcs within delta of an integer the primitive is O(sqrt(delta)) and total length O(delta); elsewhere it is bounded by C delta (1+distance^(-1/2)), whose square integrates to C delta^2 log(2/delta). An interval of length Y/d covers at most Y/d+2 periods, and d<=3Y, so averaging in y gives
  ||S((y+r)/d)-S(y/d)||_Y <= C r/sqrt(Y d) sqrt(log(2d/r)).
Terms with d>3Y vanish on both windows. Multiply by 1/d, apply Minkowski to the actual finite signed sum (constant exactly cancels in the difference), and use sum_(d>D) d^(-3/2)<=C D^(-1/2). This proves the unconditional translation bound
  ||R_D(.+r)-R_D||_Y <= C r sqrt(log(6Y/r))/sqrt(Y D).             (C2.3)
No assumption about Moebius correlation, zero-free strips, or independence of rational phases. This pays the local fluctuation of the JOINT sector, not its absolute level.

### C2c. Replace pointwise cancellation by a mesoscopic averaged receiver

Set D=floor(sqrt Y), L=sqrt(D) (so L<=D/2) and A_Y R_D(y)=L^-1 int_0^L R_D(y+r)dr. By Minkowski, C2.3 and monotonicity of r sqrt(log(6Y/r)) on (0,L],
  ||R_D-A_Y R_D||_Y^2 <= C log(2Y)/Y.                            (C2.4)
Together with the already paid L'_D bound,
  ||h(log .)-A_Y R_D||_Y^2 <= C log^2(2Y)/Y.                     (C2.5)
Thus on each [Y,2Y] the total echo is approximated, at the desired critical energy scale up to logarithms, by an explicit average of its joint high-divisor and constant sector over a radius interval of length comparable to Y^(1/4). The signed receiver still has its actual arithmetic coefficients. The averaged level, not the fine cusp fluctuations, is the outstanding estimate. The logarithmic-time measure dy/y and dy/Y are equivalent with factors 1 and 1/2. A uniform bound ||A_Y R_D||_Y^2=O_eps(Y^(-1+eps)) for all sufficiently large Y would pay the root by dyadic summation (0<eps<1); none is proved. In particular C2.3 cannot bound a slowly varying coherent component or even a constant function, whose increments vanish. This is why smoothing or cusp regularity alone is insufficient.

The signed average can be written without numerical quadrature if weighted by y^-2: let q(log v)=J(log v)-cv from C1. Then int_y^(y+L) h(log v)dv/v^2 = q(log(y+L))/(y+L)-q(log y)/y, from h=q'-q in logarithmic time. C1's uniform |q|<=1/2 gives only O(1/Y) for this weighted integral, corresponding to O(Y/L) for the normalized mean, not the required decay. It is invalid to infer the needed mesoscopic increment bound on q from its boundedness. No new equivalent criterion is promoted as closure.

### Executed finite controls (JavaScript, local runtime, deterministic; not proof of asymptotics)

The following code was actually run for Y in [256,1024,4096,16384], D=floor(sqrt Y), integer L=floor(sqrt D), 257-point grid offset by 1/8 to avoid sampling solely integers. It checks the original totient sum against C2.1 and reports shift RMS; grid energy is numerical, not a certified integral. No CI or native compilation claimed.

```js
for(const Y of [256,1024,4096,16384]){
 const D=Math.floor(Math.sqrt(Y)),L=Math.floor(Math.sqrt(D)),N=2*Y+L;
 const mu=new Int8Array(N+1);mu.fill(1);mu[0]=0;const prime=new Uint8Array(N+1);
 const phi=Float64Array.from({length:N+1},(_,i)=>i);
 for(let p=2;p<=N;p++)if(!prime[p]){for(let n=p;n<=N;n+=p){prime[n]=1;mu[n]*=-1;phi[n]-=phi[n]/p}for(let n=p*p;n<=N;n+=p*p)mu[n]=0;}
 const k=u=>4*u*Math.acos(u)-2*Math.sqrt(Math.max(0,1-u*u));
 const S=x=>{let s=0;for(let m=1;m<=x;m++)s+=k(m/x);return s};
 let M=0;for(let d=1;d<=D;d++)M+=mu[d]/d;
 const r=y=>{let s=M;for(let d=D+1;d<=y;d++)if(mu[d])s+=mu[d]/d*S(y/d);return s};
 let err=0,energy=0,delta=0;
 const ngrid=256;
 for(let i=0;i<=ngrid;i++){const y=Y+(Y*i)/ngrid+0.125;const rr=r(y);let h=0,low=0;for(let n=1;n<=y;n++)h+=phi[n]/n*k(n/y);for(let d=1;d<=D;d++)if(mu[d])low+=mu[d]/d*(S(y/d)-1);err=Math.max(err,Math.abs(h-low-rr));const w=(i===0||i===ngrid)?0.5:1;energy+=w*rr*rr;const z=r(y+L)-rr;delta+=w*z*z;}
 if(err>1e-8)throw Error("identity");
 console.log(Y,D,L,err,Math.sqrt(energy/ngrid),Math.sqrt(delta/ngrid),Math.sqrt(delta/ngrid)*Math.sqrt(Y*D)/(L*Math.sqrt(Math.log(6*Y/L))));
}
```

Actual rows (Y,D,L,max identity error,RMS R,shift RMS,normalized shift):
  256 16 4 3.819945661870383e-13 0.011589623737155944 0.009218270177203015 0.060462692562632564
  1024 32 5 3.988668770271708e-12 0.007686632957708847 0.0036591313183694505 0.04966864769978086
  4096 64 8 2.5002507442889454e-11 0.0034151522008973017 0.001511478213463999 0.0341367222758577
  16384 128 11 1.8291262948721965e-10 0.0019525779986942753 0.0005287456219797515 0.023077984862926084

All four decomposition checks met tolerance 1e-8. No asymptotic inference from the observed ratios, no fitted constant.

## RESUME HERE (C2)
G1 remains OPEN. The fine-scale cusp sector has an unconditional critical-scale smoothing error in the actual signed echo; compare C2.5 with the manager's resolved-denominator bound and the auditor's A2c. Next single action: expand the averaged receiver A_Y R_D using exact signed cell integrals of S, retaining the constant term, and attempt a uniform bound on the resulting quadratic form (or exhibit the precise coherent block that survives the averaging). Request independent review of C2.2–C2.5. No separate Mertens route, no changes to manager or integration files, no physical gates or old workflow edits.
