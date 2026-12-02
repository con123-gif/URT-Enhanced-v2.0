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


## C3 — 2026-12-01: exact signed radius-cell energy, rigorously compressed high-divisor receiver, and scalar obstruction

Status: analytic candidate, independent audit pending; G1 OPEN. Preflight AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M3 c55a1461494105c544e0d5850dfa3a6c0ef0eae2, C2 25fb19da05c2f663ab73dde13131d3d24ea7bcf9, AUDIT A3 8e07b34d40dd984a8df160e6c61a469cacec464a (agrees C2.2–5 and M3), OBLIGATIONS I2 586eeadae509eb834f3b5cdd0c851b4d07623205, ARITHMETIC_SPECTRUM A6 64794fac39ec1462a057574ee3236548d1cb1aa2, ZERO_EXCLUSION Z5 21605160506b3c2f79127156afb83c2dac757f1f, SPIRAL_COMPUTATION SC2 212473e87b13ef8ddd4c8c639e1398794c6f1c8b read. Recovered earlier conversation context as summarized in C1 and BOARD, no new raw historic receipts. M3 already pays fixed-radius increments; this run treats the actual joint LEVEL, using exact finite cell means, pays near ORIGINAL-divisor covariance bands (distinct from A6 reduced-frequency determinant bands), and quantifies compression of the high-divisor coordinate. No change to peer files, old translation, physical gates or workflows. No literature novelty claim.

### C3.1 Exact signed cell mean: no quadrature and no separated constant bound

Let Y>=16 real, D=floor(sqrt Y), L=sqrt D, N=floor(2Y), J=ceil(Y/L), ell=Y/J, v_j=Y+j ell (0<=j<=J). Use the probability measure dnu=2Y dv/v² on [Y,2Y]; its density relative to dv/Y is between 1/2 and 2, so it measures the same critical energy up to constants. Cell probabilities w_j=2Y(1/v_j-1/v_(j+1)), j=0,...,J-1. Define projection P onto functions constant on each cell, taking the weighted mean on that cell. The symbol w_j is unrelated to the kernel w(u) in C1.

The primitive of the signed S kernel in the appropriate measure is elementary. Set B_d(v)=v^(-1) sum_(m<=v/d) w(md/v), where w(u)=2[sqrt(1-u²)-u arccos u], extended by zero for u>=1. The identity k=-(u w)' and w(1)=0 imply
 B'_d(v)=S(v/d)/v².
There are no activation boundary terms, and the identity is valid by local absolute continuity (in fact B_d is C¹). Thus define the finite real matrix
 F_(j,d)=[B_d(v_(j+1))-B_d(v_j)]/[1/v_j-1/v_(j+1)], D<d<=N.       (C3.1)
The exact projected receiver is r_j=M_D+sum_(D<d<=N) z_d F_(j,d), with z_d=mu(d)/d and M_D=sum_(d<=D)mu(d)/d. No constant is discarded, and no infinite Gram kernel has been exchanged with a limit.

By the variance identity for the unweighted cell means and C2.3,
 ||R_D-P R_D||_nu² <= (2/ell) int_0^ell ||R_D(.+r)-R_D||_Y² dr
 <= C L² log(6Y/L)/(YD) <= C log(2Y)/Y.
Indeed each unordered pair of points in one cell contributes once, with r their difference, the integral is dominated by the full shift window, and the weighted projection minimizes weighted error. C2a's paid low sector then gives
 ||h(log .)-P R_D||_nu <= C log(2Y)/sqrt(Y).                      (C3.2)
This is a disjoint-cell exact implementation of the paid C2 smoothing, not a new bound on the level. In particular, the difference between this projection and C2's sliding average is also paid by the triangle inequality.

### C3.2 Exact signed quadratic form; all near original-divisor bands paid

Define m_d=sum_j w_j F_(j,d), f_(j,d)=F_(j,d)-m_d, C_Y=M_D+sum_d z_d m_d, and G_(d,e)=sum_j w_j f_(j,d)f_(j,e). Exactly,
 ||P R_D||_nu²=C_Y²+sum_d z_d² G_(d,d)+2 sum_(d<e) z_d z_e G_(d,e).       (C3.3)
The scalar term is the JOINT level, not the standalone M_D. The cross terms are genuinely signed even though G is positive semidefinite. C3.3 is a finite quadratic form of rank <=J-1 in the centered sector.

The audited M2 wave formula and ordinary Bessel bounds give |S(v/d)-1|<=C sqrt(d/Y) uniformly for Y<=v<=2Y, including inactive d>v (then S=0 and d/Y>1). Orthogonal projection and removal of the weighted constant contract the norm, so G_(d,d)<=C d/Y, |G_(d,e)|<=C sqrt(de)/Y. Hence the entire original-divisor diagonal is O(log(2Y)/Y), and, for any integer K>=1,
 sum_(D<d<e<=N, e-d<=K) |z_d z_e G_(d,e)| <= C K log(2Y)/Y.      (C3.4)
For the last step use 1/sqrt(de)<=(1/d+1/e)/2 and count at most K neighbors of each index in each orientation. This covers every harmonic and includes the actual averaging and activation endpoints, unlike A6's reduced determinant bound. All fixed or polylog-width original-divisor bands thus cost only the required epsilon-scale energy even without signed cancellation. It does NOT pay the growing separation bands or the scalar term C_Y.

### C3.3 Provable compression in the divisor coordinate at the target error scale

Partition consecutive integers d=D+1,...,N into blocks starting at b and of length H(b)=max(1,floor(b^(3/2)/(8Y))), clipped at N. No fitted constants: 8 is merely a convenient slack in the inequality below. Define signed block weight Z_b=sum_(d in block b) mu(d)/d. Replace the full high-divisor receiver by
 R^c_D(v)=M_D+sum_blocks Z_b S(v/b).
For d in a nonsingleton block, d>=b and d-b<=H(b); hence uniformly on the radius interval,
 0<=v/b-v/d<=delta=2Y H(b)/b²<=1/(4 sqrt b).
Along the interval from v/d to v/b, wherever S' is nonzero, the audited C2.2 bound gives |S'|<=C sqrt(d/Y) P_0(x), with P_0(x)=1+{x}^(-1/2). Its periodic primitive satisfies int_0^1 [int_x^(x+delta) P_0]^2 dx<=C delta² log(2/delta), as in C2. Since the interval of x=v/d values has length Y/d>=1/2, period averaging costs at most an absolute factor. Thus
 ||S(./b)-S(./d)||_nu <= C sqrt(d/Y) delta sqrt(log(2/delta)) <= C sqrt(log(2Y)/Y).
Here d/b<=2, and delta sqrt(log(2/delta)) is increasing on (0,1/2]; use its upper bound at 1/(4sqrt b). Singletons contribute exactly zero. Summing with |mu(d)|/d<=1/d, without replacing or assuming the sign of any Z_b, proves
 ||R_D-R^c_D||_nu <= C log^(3/2)(2Y)/sqrt(Y).                      (C3.5)
Projection contracts, so C3.2 and C3.5 yield
 ||h(log .)-P R^c_D||_nu² <= C log³(2Y)/Y.
This pays the intra-block variation uniformly at the required epsilon-scale; it does not assume cancellation inside a block. The number of columns is O(Y^(2/3)), versus O(Y) in C3.1: below b=(16Y)^(2/3) there are O(Y^(2/3)) starts, and on a dyadic shell [B,2B] above that threshold the length is >=B^(3/2)/(16Y), giving O(1+Y/sqrt B) starts. Sum geometrically over shells. The largest blocks near the macroscopic divisor scale contain order sqrt Y integers. Cell values now use exact C3.1 only at representative b and signed weights Z_b; the joint constant is still included. The error estimate is an asymptotic proof, not a fit or a claim that this lower-dimensional matrix has small operator norm.

### C3.4 A precise obstruction: the retained scalar is already zero-sensitive

The weighted mean of the exact full echo is, by C1c and the same primitive,
 2Y int_Y^(2Y) h(log v) dv/v² = q(log(2Y))-2q(log Y).
Since the low sector has norm O(log(2Y)/sqrt Y), the left side differs from C_Y by at most that quantity. In particular, controlling only the centered Gram (or its diagonal and every nonzero rational frequency) cannot by itself pay the scalar. In fact an upper bound |C_Y|=O_eps(Y^(-1/2+eps)) for all sufficiently large real Y and every 0<eps<1/2 already contains the zero-exclusion difficulty. To see this, put Q(y)=q(log y). The identity gives 2Q(y)=Q(2y)+O_eps(y^(-1/2+eps)). Iterate forward in y, using the unconditional boundedness |q|<=1/2 and geometric summation of 2^(-j)(2^j y)^(-1/2+eps). Then Q(y)=O_eps(y^(-1/2+eps)). Consequently the Laplace transform of q on positive T extends holomorphically to Re s>-1/2 by absolute convergence on compact subregions. C1d's exact formula Q_+(s)=(H(s)-H(1))/(s-1) and Z1's uncanceled denominator poles at s=rho-1 forbid every nontrivial rho with Re rho>1/2. The functional equation gives the symmetric exclusion. Conversely RH and the peer Z2 tail implication plus C1c's |q(T)|²<=E(T)/2 give the claimed C_Y bound (adjust epsilon). This is a diagnostic of the actual scalar in C3.3, NOT a payment of it and not a separate standalone Mertens program. In particular, an assumed mean-zero condition on the high receiver is already a hidden RH-scale assumption. The result is compatible with nonzero critical-scale fluctuations, I2/A3 and M3.

### Executed finite controls (local Python, NumPy/SciPy; no CI)

The exact cell primitive was compared with adaptive quadrature including activation endpoints (6/6, abs tolerance 1e-8). The actual signed matrix and compressed receiver were then evaluated without quadrature, for all cells at Y=256,1024 and 257 evenly selected cells at Y=4096,16384. Selected weights renormalized, so large-Y rows are samples, not a certified full integral. Columns Y,D,total cells,sampled cells,original columns,compressed columns,mean-square,scalar-square,centered diagonal,centered signed off-diagonal,compression RMS:
 256 16 64 64 496 328 0.00013986758822017714 4.661813482061448e-06 0.0003899377050056981 -0.00025473193026758205 0.00036915510700525874
 1024 32 182 182 2016 936 5.936774382638399e-05 2.7818569486341408e-09 0.00011984969335362478 -6.0484731384189214e-05 0.00012817487252916456
 4096 64 512 257 8128 2569 1.1887822586965777e-05 1.5873299788276454e-07 3.498462237299557e-05 -2.3255532783912562e-05 4.1100931080634206e-05
 16384 128 1449 257 32640 6887 3.941640127407422e-06 9.320216260868305e-10 9.953105459154099e-06 -6.012397353372761e-06 1.2647964190625701e-05
Actual exit 0. All four scalar/centered energy identities checked at absolute tolerance 1e-12. Negative centered off-diagonal terms are the actual signed arithmetic cross terms (not random phase controls). No uniform sign assertion or extrapolation.
Reproduce with OPENBLAS_NUM_THREADS=1 python cone_cells.py, using the following exact executed script:
```python
import numpy as np
from math import ceil,isqrt
from scipy.integrate import quad
N=32768
mu=np.ones(N+1,dtype=np.int64); mu[0]=0
phi=np.arange(N+1,dtype=np.int64)
for p in range(2,N+1):
 if phi[p]==p:
  phi[p::p]-=phi[p::p]//p;mu[p::p]*=-1
  if p*p<=N:mu[p*p::p*p]=0

def k(u):return 4*u*np.arccos(u)-2*np.sqrt(np.maximum(0,1-u*u))
def w(u):return 2*(np.sqrt(np.maximum(0,1-u*u))-u*np.arccos(u))
def S(v,d):
 x=np.arange(1,int(v/d)+1)*d/v
 return k(x).sum()
def P(v,d):
 x=np.arange(1,int(v/d)+1)*d/v
 return w(x).sum()/v
for a,b,d in [(16,19,3),(16,19,18),(20.125,25.75,5),(20,21,31),(64,72,9),(100,104,1)]:
 z=(P(b,d)-P(a,d))/(1/a-1/b)
 pts=[j*d for j in range(int(a/d)+1,int(b/d)+1) if a<j*d<b]
 q=quad(lambda y:S(y,d)/y**2,a,b,points=pts,epsabs=1e-13)[0]/(1/a-1/b)
 assert abs(z-q)<1e-8,(a,b,d,z,q)
print('weighted primitive quadratures 6/6')
for Y in [256,1024,4096,16384]:
 D=isqrt(Y);L=np.sqrt(D);J=ceil(Y/L);v=np.linspace(Y,2*Y,J+1);weights=2*Y*(1/v[:-1]-1/v[1:]);diff=1/v[:-1]-1/v[1:]
 idx=np.unique(np.linspace(0,J-1,min(J,257),dtype=int));a=v[idx];b=v[idx+1];ww=weights[idx];ww/=ww.sum();delta=diff[idx]
 n=np.arange(D+1,2*Y+1);r=mu[n]/n;const=np.sum(mu[1:D+1]/np.arange(1,D+1));mat=np.zeros((len(idx),len(n)))
 for j,d in enumerate(n):
  m=np.arange(1,2*Y//d+1)[None,:]*d
  ua=np.minimum(1,m/a[:,None]);ub=np.minimum(1,m/b[:,None]);mat[:,j]=(w(ub).sum(axis=1)/b-w(ua).sum(axis=1)/a)/delta
 exact=const+mat@r;block=np.zeros_like(exact);i=0;blocks=0
 while i<len(n):
  d=int(n[i]);h=max(1,int(d**1.5/(8*Y)));end=min(len(n),i+h)
  block+=mat[:,i]*np.sum(r[i:end]);i=end;blocks+=1
 block+=const
 mean=ww@exact;center=mat-ww@mat;diag=np.dot(ww,np.sum((center*r)**2,axis=1));var=ww@((center@r)**2);energy=ww@(exact**2)
 assert abs(energy-mean**2-var)<1e-12
 err=np.sqrt(ww@((exact-block)**2))
 print(Y,D,J,len(idx),len(n),blocks,energy,mean**2,diag,var-diag,err)
```

## RESUME HERE (C3)
G1 OPEN. Request independent audit of C3.2–5, especially weighted projection, variable-divisor block compression and the scalar zero-sensitivity implication. The next single action is to bound the actual retained scalar C_Y through the exact joint cell primitive (or find a rigorous signed cancellation between its macroscopic block weights), not to repeat the increment law or bound M_D in isolation. C3.4 identifies why proving only the centered bands is insufficient. The finite experiments show the actual centered signed cross term is substantial, but do not prove its sign or magnitude universally. No new native or CI receipt, no RH proof, no physical claim, no other lane changes.


## C4 — 2026-12-01: joint zero/slow weight, endpoint cancellation and actual two-sign macroscopic obstruction

Status: analytic candidate, independent audit pending; G1 OPEN. Preflight AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, C3 fb05b4e2bf1a708e63acf1ed274fb46477503c39 (commit b4bb9e75ba79563a19b0ab47beef0bfa041b8ca6), BOARD M4 21330a0797eaa60a80e82b2f2c7fee6f99485819, AUDIT A3 8e07b34d40dd984a8df160e6c61a469cacec464a, OBLIGATIONS I3 666ed1e1453b24e1657a754eb7521577ca451833, ARITHMETIC_SPECTRUM A7 142793f09e0f08e9e9afc2c7f72459d921b68d5e, SCATTERING S4 3a5a51403038d9373eb9641bb8c655cf588db374 read. A7 already supplies a global algebraic null floor receiver for both zero terms; do not duplicate. Raw historic conversations not newly recovered; C1 and BOARD used. No RH, arbitrary sign model, physical premise or literature novelty claim.

### C4.1 Joint original-divisor weight from C3 primitive

Write omega(u) for M4's smooth probability density on [0,log 2], distinct from C1's circular segment w_0(t)=2[sqrt(1-t²)-t arccos t], extended by zero for t>=1. Put r=d/Y and
 F(r)=int_0^(log 2) omega(u) sum_(m>=1) k(m r exp(-u)) du.
The sum is finite for fixed r>0. C3.1 and k=-(t w_0)' give exactly
 F(r)=-int_0^(log 2) [omega'(u)+omega(u)] sum_(m>=1) w_0(m r exp(-u)) du. (C4.1)
Indeed d/du w_0(m r exp(-u))-w_0(m r exp(-u))=k(m r exp(-u)); each summand C¹ including activation, and omega flat at endpoints. Thus U(Y)=sum_(d<=2Y) mu(d)F(d/Y)/d. By M2's original divisor Bessel formula and M4's A,B,W,
 F(r)=1-(zeta(2)/pi)r W(-1)+sum_(j>=1)[A(j/r)/j+r B(j/r)/(pi j²)]. (C4.2)
The averaged series converges absolutely. For 0<r<=2 the j/r>=R part is O(exp(-c sqrt R)) uniformly by M4: split exponential in half and use j/r>=j/2 to sum against 1/j and 2/j². Regroup j/d=a/b only after forming the joint weight; the cutoff reproduces M4's U_R. For r>=2 F(r)=0 exactly by geometric support, so the full wave sum cancels the affine zero term identically even at the endpoint. Extra columns from extending the frozen horizon above 2Y vanish jointly, not in either sector alone.

### C4.2 Growing outer divisor block paid

For 1<r<2 only m=1 active:
 F(r)=int_(log r)^(log 2) omega(u) k(r exp(-u)) du.
Put delta=2-r, 0<delta<=1/4. Flatness and M4's Gevrey bound imply |omega(log 2-t)|<=C exp(-c/t): Taylor remainder of order m is bounded by A^(m+1)(m!)²t^m/m! <= A(Atm)^m, and choose m=floor(1/(2At)) for small t. On the integration interval t<=log(2/r)<=C delta, the elementary kernel is O(sqrt(delta)), interval length O(delta), and k>=0 since r exp(-u)>1/2 (above C1's unique sign change). Hence
 0<=F(r)<=C delta^(3/2) exp(-c/delta).
For B_delta={d:(2-delta)Y<d<=2Y}, sum |mu(d)|/d<=C(delta+1/Y), giving
 |sum_(d in B_delta) mu(d)F(d/Y)/d| <= C(delta+1/Y)delta^(3/2)exp(-c/delta). (C4.3)
For the truncated M4 sum add O((delta+1/Y)exp(-c sqrt R)) from C4.2. Select the original d block before regrouping into b,l. Choose delta=(log Y)^(-2), R=(log Y)^4. The outer block has order Y/log²Y integer columns, and its JOINT contribution is O_M(Y^-M) for every fixed M. This also applies to A7's V=F-G, since G is supported on [0,2r0], r0=3/pi, once delta<2-2r0. This is cancellation of the actual affine zero term and waves before absolute values, not a bound on a separated constant or on a fixed fraction of the interior. Estimates using M4's Gevrey/Bessel rejection pending independent audit of that prerequisite.

### C4.3 Actual signed interior obstruction after A7 null subtraction

On J=[23/12,987/500] subset (6/pi,2), V=F>0. Inclusion follows from pi>72/23. Strict positivity: M4's convolution law has full support [0,log 2]. For any interior open interval take finitely many uniform factors whose remaining total length is smaller than the interval length, and a subinterval where all possible tail translations remain inside the given interval. The finite sum has positive probability there. Thus omega has positive mass in (log r,log 2), where k>0 by C1. Continuity and compactness give m_J=min_J F>0, independent of Y.

Take actual integers t in [Y/24,21Y/500] odd, squarefree and coprime to 23*47. Interval length L=Y/3000. There are >=cY such t for all sufficiently large Y: start with L/2-O(1) odd integers, exclude multiples of 23 and 47 at cost <=L/(2*23)+L/(2*47)+O(1), and odd square divisors m², m>=3 odd, at cost <=(L/2)sum_(m>=3)m^-2+O(sqrt Y). The resulting coefficient is strictly positive since sum_(m>=3)m^-2<1/2 by integral comparison. For each surviving t, both d1=46t and d2=47t are squarefree, d_i/Y in J, and
 mu(46t)=mu(t), mu(47t)=-mu(t). (C4.4)
Families are injective and disjoint (even versus odd). Each pair contributes one positive and one negative term of magnitude >=m_J/(2Y) to the actual A7 residual. If P_J and N_J are respectively the sum of positive terms and absolute values of negative terms over d/Y in J, then
 min(P_J,N_J)>=c m_J/2>0 (C4.5)
for all sufficiently large Y. Both are O(1) by boundedness of V and sum 1/d on J. No fabricated sign vector or asymptotic extrapolation. The combined pair contributes exactly mu(t)/t [F(46t/Y)/46-F(47t/Y)/47]. This is an obstruction to absolute majorization even AFTER exact null subtraction and endpoint cancellation. It is NOT a lower bound on the signed difference or on U(Y); no assertion of a sign for the net shell contribution.

### Actual local exact controls (Python 3; exit 0; no CI)

The following executed deterministic sieve and independent trial factorization check the sign pairing, not the asymptotic count or Gevrey estimate.
```python
N=1000000
mu=[1]*(N+1); prime=bytearray(N+1)
for p in range(2,N+1):
 if not prime[p]:
  for n in range(p,N+1,p): prime[n]=1;mu[n]*=-1
  for n in range(p*p,N+1,p*p):mu[n]=0
def mob(n):
 s=1;p=2
 while p*p<=n:
  if n%p==0:
   n//=p;s=-s
   if n%p==0:return 0
  p+=1
 return -s if n>1 else s
for Y in [10**4,10**5,10**6,10**7]:
 a=(Y+23)//24;b=21*Y//500
 ts=[t for t in range(a,b+1) if t%2 and t%23 and t%47 and mu[t]]
 for t in ts[:100]:
  assert mob(46*t)==mu[t] and mob(47*t)==-mu[t]
 print(Y,len(ts),min(100,len(ts)))
```
Actual output (Y, eligible t, checked pairs):
```
10000 2 2
100000 13 13
1000000 128 100
10000000 1257 100
```
215 pairs checked; 430 exact sign identities. No certified numerical value of m_J, nor RH-scale signed cancellation claimed.

## RESUME HERE (C4)
G1 OPEN. C4.1–2 supply original-divisor joint weight and growing outer-block cancellation; C4.5 proves opposing real arithmetic masses survive A7's exact null reference. Single next action: exploit the actual paired difference weight F(46t/Y)/46-F(47t/Y)/47 (or a justified partition of further coprime multiplier classes) to pay a signed interior contribution rather than bound either sign or revisit the paid outer block. Request independent audit of C4 and M4/A7 prerequisites. Only CONE_ENERGY.md updated; no old research, manager file, protected workflow, physical gate or schedule changes. No new native/CI receipt or RH proof.


## C5 — 2026-12-01: the 46/47 signed pair is an invertible delay filter; localized pair retains low-height poles

Status: analytic derivation, independent audit pending, G1 OPEN. Read AGENTS, continuity, C4 (blob 56437d7b52c4df9be6f2c6df3cda4321a658d347), BOARD M5 (41975ae864700f5be8a52911d28f8192afbbc001), A7/A8 (7a23aaa109ad885d45e85da83ca59b4a6df15b84), I4 (8c0c5643de728703fae133331daff68475b7fde1), audit A5 (d4a483ac6aed3f5b6c99b9a89555f22adcd019a7). Checked current URT_SPIRALS, MANUSCRIPT, EXPOSITION for the proposed pair-inverse overlap; no such matching treatment found. Use audited A7 fixed compact smooth V, flat at zero; no need for new Gevrey estimates. Historical raw discussions not newly recovered; supplied equations and C1–4 retained. No claim of literature novelty.

### C5.1 Exact pairing and reconstruction, with weighted stability

For all real T define f(T)=sum_(n>=1) mu(n)V(n exp(-T))/n and g(T) by the identical sum restricted to gcd(n,Q)=1, Q=2*23*47=2162. Both vanish for T< -log 2, and sums are finite at each T by support. A7 gives U(exp T)=f(T)+W(-1)/(r exp T) for exp T>=2, r=3/pi. Let S_l v(T)=v(T-l). Unique squarefree factorization of n into the part dividing Q and the coprime part gives
 f = D g,    D=product_(p|Q)(I-p^-1 S_(log p)).
The actual entire 46/47 paired sector (with t coprime to Q; nonsquarefree t contribute zero) is
 P(T)= sum_(gcd(t,Q)=1) mu(t)/t [V(46t exp(-T))/46 - V(47t exp(-T))/47]
     = (46^-1 S_(log 46) - 47^-1 S_(log 47))g(T).
These are two disjoint squarefree divisor classes, not independent sign variables. With delta=log(47/46)>0 and c=46/47=exp(-delta), put B(T)=46 P(T+log 46). Then B=(I-c S_delta)g. The exact inverse is
 g(T)=sum_(j>=0) c^j B(T-j delta),   f=D sum_(j>=0)c^j B(T-j delta).       (C5.1)
Indeed telescope the geometric series of shift operators; the terminal g(T-(J+1)delta) is zero once J is large at each fixed T by the causal support. The reconstruction uses the entire pair, NOT only the shell of C4.3. It proves that this local multiplier pairing cannot by itself reduce the asymptotic spectral obstruction: the signed output still determines the original residual through a stable causal filter.

For 0<=alpha<1 use the weighted norm ||v||_alpha=||exp(alpha T)v(T)||_(L²(R)). Shift norm is exp(alpha l). Both D and its inverse (product of one-prime Neumann series, same causal argument) are bounded: ||D||<=prod_(p|Q)(1+p^(alpha-1)) and ||D^-1||<=prod_(p|Q)(1-p^(alpha-1))^-1. Also ||(I-cS_delta)^-1||<=1/(1-exp(-(1-alpha)delta)). In particular
 ||f||_alpha <= [46^(1-alpha) prod_(p|Q)(1+p^(alpha-1))/(1-exp(-(1-alpha)delta))] ||P||_alpha.
The converse bound follows from the formula for P and D^-1, with factor (46^(alpha-1)+47^(alpha-1)) prod_(p|Q)(1-p^(alpha-1))^-1. These implications hold whenever the norm on the right is finite: the pointwise finite reconstruction agrees a.e. with the weighted L² series by convergence in norm and local stabilization. The same proof applies to weighted essential supremum. Finite initial time is harmless (locally bounded functions, bounded-below support). Thus even the critical weighted norm alpha<1/2 cannot be paid for this complete paired sector by a generic stability estimate unless the actual full signed cancellation has been paid. No claim that this identifies a fresh independent root or solves RH.

Initially for Re s>0 the bilateral Laplace transforms converge absolutely, since V is compact and flat at zero and sum n^(-1-Re s) converges. Substituting x=n exp(-T) gives L[f](s)=Vhat(s)/zeta(1+s), Vhat(s)=int V(x)x^(s-1)dx. Then
 L[P](s)= [(46^(-1-s)-47^(-1-s))/prod_(p|Q)(1-p^(-1-s))] L[f](s).     (C5.2)
The displayed multiplier is holomorphic and nonzero throughout Re s>-1: all denominator factors and 1-exp(-(1+s)delta) have modulus-separated second terms strictly inside the unit disk, and the exponential prefactor never vanishes. Hence every shifted nontrivial-zero pole of the A7 full residual survives with its full multiplicity in P. This is a specific failure of the 46/47 complete pairing strategy to eliminate modes, not a new criterion offered as a proof. At any zero rho, the leading Laurent coefficient is multiplied by the explicit nonzero factor at s=rho-1. No assumption that off-line zeros exist.

### C5.2 Actual narrow paired shell has positive difference weight and retains a provable band of poles

Now restrict exactly to C4.3: a=1/24, b=21/500, t exp(-T) in [a,b]. Let J(x)=V(46x)/46 - V(47x)/47 on [a,b], and zero outside. For both arguments r0=46x,47x we have 23/12<=r0<=987/500, lying strictly inside (6/pi,2). In this range the floor reference is absent and only m=1 is active. The function k(v)/v has derivative
 (k(v)/v)' = (2/v²-4)/sqrt(1-v²),
strictly negative for 1/sqrt(2)<v<1; k(1)=0 and inactive extension is zero. Consequently F(r0)/r0 is strictly decreasing for r0 in that range: for each u in [0,log 2] the integrand k(r0 exp(-u))/r0 is nonincreasing (since every active v>=23/24>1/sqrt(2)); on u>log r0_max it is strictly decreasing for two distinct radii. M4's smoothing law has positive mass there by full support. Thus J(x)=x[F(46x)/(46x)-F(47x)/(47x)]>0 throughout [a,b]. In particular its positive continuous interior weight has a positive minimum on the closed interval. This is an exact signed paired difference, not a norm bound or claim that the pair has equal weights.

Let P_J(T)=sum_(gcd(t,Q)=1) mu(t) J(t exp(-T))/t. Absolute transform for Re s>0 follows as before, now with an integrable compact test supported away from zero. The entire numerator Jhat(s)=int_a^b J(x)x^(s-1)dx satisfies
 Jhat(s) != 0 whenever |Im s| log(b/a)<pi.
Proof: for s=sigma+i tau, rotate by exp(-i tau (log a+log b)/2). The real part of the resulting integrand is J(x)x^(sigma-1) cos(tau log(x/sqrt(ab))), which is strictly positive in the specified band. Therefore
 L[P_J](s)= Jhat(s)/(zeta(1+s) prod_(p|Q)(1-p^(-1-s))).       (C5.3)
Every shifted zeta-zero pole of height |gamma|<pi/log(126/125) survives in this EXACT narrow shell, with multiplicity, since the finite Euler factors do not vanish for Re rho>0. This band includes |gamma|<=392, by log(126/125)<1/125 and pi>3.14. No claim on zero counts or locations in the band, and no claim outside it (Jhat may vanish). A local endpoint discontinuity of J is harmless for Lebesgue transforms and the absolute convergence calculation. If an off-line zero in this band existed, no RH-scale upper bound on this actual shell alone could hold: such a bound would make its transform holomorphic at the pole by absolute convergence (for an L² tail bound use Cauchy–Schwarz on unit intervals). Thus C4's concrete pair cannot be paid by a geometric near-equality estimate, even before summing over other classes. Unlike M5.1, this obstruction is for the full coprime squarefree t ensemble with its actual signs, not a prime-only subfamily or absolute masses. The paired difference has a smaller fixed weight but not an additional decay exponent. No inference of an off-line zero or impossibility of collective cancellation.

### Executed exact rational coefficient reconstruction (local Python 3, exit 0)

Test C5.1 independently of any approximation to V by formal atoms at positive rational dilations. Each atom n with coefficient mu(n)/n represents V(n exp(-T)). Truncation at rational argument N is exact since all forward dilations >=1. This checks the rational delay lattice and cancellation, not an asymptotic energy estimate.

```python
from fractions import Fraction as Q
from math import gcd, isqrt
from collections import defaultdict
N=512
mu=[1]*(N+1);mu[0]=0
for p in range(2,N+1):
 if all(p%d for d in range(2,isqrt(p)+1)):
  for n in range(p,N+1,p):mu[n]*=-1
  for n in range(p*p,N+1,p*p):mu[n]=0
q=Q(47,46); c=1/q; total=0
for N in (16,32,64,128,256,512):
 restricted={Q(n):Q(mu[n],n) for n in range(1,N+1) if gcd(n,2162)==1 and mu[n]}
 def shift(A,a,w):
  return {n*a:v*w for n,v in A.items() if n*a<=N}
 def add(A,B):
  D=defaultdict(Q,A)
  for n,v in B.items():D[n]+=v
  return {n:v for n,v in D.items() if v}
 pair=add(restricted,shift(restricted,q,-c));acc={};a=Q(1);w=Q(1);steps=0
 while a<=N:
  acc=add(acc,shift(pair,a,w));a*=q;w*=c;steps+=1
 assert acc==restricted
 for p in (2,23,47):acc=add(acc,shift(acc,Q(p),Q(-1,p)))
 direct={Q(n):Q(mu[n],n) for n in range(1,N+1) if mu[n]}
 assert acc==direct
 total+=len(direct)
 print(N,steps,len(restricted),len(direct))
print('total full exact coefficient entries',total)
```
Actual stdout:
```
16 129 7 11
32 162 12 20
64 194 24 39
128 226 48 78
256 258 97 157
512 291 195 314
total full exact coefficient entries 619
```
Six exact complete dictionary comparisons at each reconstruction stage (12 total), 619 nonzero full integer coefficient entries and no surviving spurious rational atoms. No CI/native run claimed.

## RESUME HERE (C5)
G1 OPEN. Exact C5.1 identifies why the fixed 46/47 complete signed pairing cannot pay the full residual by delay-filter stability alone; C5.3 gives concrete shell pole survival in an explicit height band. Request independent audit. Next single action: examine the complementary six Q-divisor classes JOINTLY with the paired class, rather than seeking a smaller weight for a fixed pair, and test a genuinely Y-dependent coprime multiplier grouping against the surviving poles. No new root, no claim of a proof of RH, no physical inference. Only CONE_ENERGY.md appended; old research, other lane files, gates, protected workflows and schedules unchanged.


## PCE1 — 2026-12-01: conservative wave branching, gauge flux and a non-arithmetic half exponent

**Manager handoff: physics-first user correction supersedes G1 as this lane's active objective.** Previous C1–C5 remain unchanged. Read AGENTS (8db0201da965541e0487d6dd1271e010bdaa0972), continuity (61459cfddab270c187cf628ed60b84749d290a0c), BOARD M6 (c190ec7e47a7d2b5481922c7a2851c461ff27630), PRIME_GEOMETRY (1d216da3366d2051f9326801a07f2d64eebb0ab2), CRITICAL_THRESHOLD (f4838eda0321d728847e75c886a9c533cbb932be), SPIRAL_COMPUTATION (9d39dc6c727aaee6d0ddad103630034e71eac868) and own C5. The latest accessible board still concerns earlier RH-proof mathematics; user explicitly overrides it. No prior actual oscillator-network result found in these inspected sections; full historical transcripts not re-retrieved. No Cathedral gate or operator used. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite model identities only; experimental physical identification and emergence of actual prime/zeta statistics OPEN. No literature novelty claim.

### Physical model and controls
A finite lossless network of coupled complex oscillator modes obeys i da/dt = (omega0 I+A)a, with Hermitian hopping matrix A, real frequencies in inverse seconds, and amplitudes in sqrt(action). This is an independent standard coupled-mode Hamiltonian, not an arithmetic echo simulation. Energy H=a* (omega0 I+A)a and action N=a*a are conserved. Choose units J=1 inverse second, omega0=8 inverse seconds, sufficient to ensure positive energy by maximum absolute row sum (all tested matrices have row sum <4J). For a root excitation of unit action H=omega0. The uniform carrier is removed in the simulation (common phase only). Local directed action current into site j from k is 2 Im(conj(a_j) A_jk a_k); antisymmetry and d|a_j|^2/dt equal the signed current sum. This yields physical continuity independent of arithmetic.

Build a depth-7 binary tree (255 nodes), hopping J/sqrt(2). At each shell l, M_l=2^l and the root-visible symmetric shell amplitude b_l=sqrt(M_l) a_l solves a nearest-neighbor path with hopping J: the factor sqrt(2) is the count of offspring in the normalized shell matrix element. It is an exact invariant subspace. Consequently root-visible frequencies relative to carrier are 2J cos(k pi/(L+2)), k=1..L+1, with no primes or zeta used. For each shell define P_l=sum |a_j|²; per-site RMS is sqrt(P_l/M_l). If T_l=log M_l then RMS/sqrt(P_l)=exp(-T_l/2) whenever P_l>0, an exact dilution identity. Importantly this T_l is a dimensionless log multiplicity, NOT physical time t. There is no predicted decay law for P_l itself. In the infinite-shell limit the corresponding uniform radial path has a bounded frequency band, not a zeta-zero spectrum.

Controls: (i) arbitrary shell counts ternary, Fibonacci and quadratic/power-law, with complete bipartite equal hopping J/sqrt(M_l M_(l+1)), deliberately normalized so radial matrix is the same path. This is a comparison construction, not evidence that nature chooses those couplings. (ii) random tree gauge phases A_jk -> exp(i(chi_j-chi_k)) A_jk, pure gauge, no loop flux, root and shell probabilities identical. (iii) independently randomized edge magnitudes uniform 0.5–1.5 times base. (iv) add sibling links of magnitude J/2 to binary tree, producing triangles. All tree edges real; sibling phase theta changes actual gauge-invariant triangle flux, with exactly the same graph, magnitudes, shell counts and positive Hamiltonian. Compare theta=0, pi/2, pi.

Flux effect is not a consequence of density. In particular the root spectral moment <0|A^3|0> is (J^3/2)cos(theta) from the two oriented root triangles paths (one triangle, two orientations); no closed 3-step walk exists on the bare tree. Thus the root local spectral measure differs with flux even though shell multiplicity and the kinematic half exponent are identical. The root autocorrelation is the Fourier transform of this measure. The common action identity fixes RMS but does not fix signed coherence or spectrum. This supplies a concrete negative control against identifying RH from the exponent alone; it is not a falsification of the broad RH-as-physical-law hypothesis or a new fundamental law.

### Local execution, reproduced in Python 3 / NumPy / SciPy; exit 0
Model parameters were chosen before examining results; no zeta values or primes used in construction, no fit to empirical constants. A deterministic pseudorandom seed fixes controls. Time range 0..14/J, 281 evenly spaced samples. The equal-phase detector bright fraction is sum_t,l>=1 |sum_j in shell a_j|²/M_l divided by sum_t,l>=1 P_l. It depends on detector phase reference: its change under pure-gauge coordinate change without transforming detector is NOT physical decoherence. Root probabilities, shell probabilities and spectral moments are gauge invariant. An experimental detector must be calibrated to the link phase convention.

```python
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(1201)
L=7; times=np.linspace(0,14,281); J=1.; w0=8.
def tree(flux=None, disorder=False, gauge=False):
 n=2**(L+1)-1; row=[]; col=[]; val=[]
 def edge(a,b,z):
  row.extend([a,b]);col.extend([b,a]);val.extend([z,np.conj(z)])
 chi=rng.uniform(-np.pi,np.pi,n) if gauge else np.zeros(n)
 for i in range(1,n):
  p=(i-1)//2; w=J/np.sqrt(2)*(rng.uniform(.5,1.5) if disorder else 1)
  edge(p,i,w*np.exp(1j*(chi[p]-chi[i])))
 if flux is not None:
  for i in range(1,n,2): edge(i,i+1,.5*np.exp(1j*flux))
 return coo_matrix((val,(row,col)),shape=(n,n),dtype=complex).tocsr()
def run(A):
 x=np.zeros(A.shape[0],complex);x[0]=1
 Z=expm_multiply(-1j*A,x,start=0,stop=14,num=len(times),traceA=0)
 AZ=(A@Z.T).T
 norm=np.sum(abs(Z)**2,axis=1); en=w0*norm+np.real(np.sum(Z.conj()*AZ,axis=1))
 P=np.column_stack([np.sum(abs(Z[:,2**l-1:2**(l+1)-1])**2,axis=1) for l in range(L+1)])
 C=np.column_stack([abs(np.sum(Z[:,2**l-1:2**(l+1)-1],axis=1))**2/2**l for l in range(L+1)])
 ev,U=eigh(A.toarray()); weights=abs(U[0])**2
 m2=np.dot(weights,ev**2);m4=np.dot(weights,ev**4)
 cf=C[:,1:].sum()/P[:,1:].sum()
 dP=2*np.real(np.sum(Z[:,1:3].conj()*(-1j*AZ[:,1:3]),axis=1))
 a=Z[:,1:3]
 inward=2*np.imag(np.sum(a.conj()*(A[1:3,:1]@Z[:,:1].T).T,axis=1))
 outward=2*np.imag(np.sum(a.conj()*(A[1:3,3:7]@Z[:,3:7].T).T,axis=1))
 cont=np.max(abs(dP-inward-outward))
 assert np.max(abs(norm-1))<1e-10 and np.max(abs(en-w0))<1e-9 and cont<1e-10
 return P,(np.max(abs(norm-1)),np.max(abs(en-w0)),cont,cf,m2,m4,np.mean(P[:,0]))
base=None
for name,args in [('tree',{}),('tree_gauge',{'gauge':True}),('tree_random',{'disorder':True}),('triangle_0',{'flux':0}),('triangle_pi2',{'flux':np.pi/2}),('triangle_pi',{'flux':np.pi})]:
 P,res=run(tree(**args))
 if base is None:base=P
 if name=='tree_gauge':assert np.max(abs(P-base))<1e-10
 print(name,' '.join(f'{x:.10g}' for x in (*res,np.max(abs(P-base)))))
Ar=np.diag(np.ones(L),1)+np.diag(np.ones(L),-1)
x=np.zeros(L+1);x[0]=1
Z=expm_multiply(-1j*Ar,x,start=0,stop=14,num=len(times),traceA=0)
P=abs(Z)**2
assert np.max(abs(P-base))<1e-10
fib=[1,2]
for _ in range(L-1):fib.append(sum(fib[-2:]))
for label,counts in [('binary',2**np.arange(L+1)),('ternary',3**np.arange(L+1)),('fibonacci',np.array(fib)),('quadratic',(1+np.arange(L+1))**2)]:
 shell=P.mean(axis=0); rms=np.sqrt(shell/counts); normalized=rms/np.sqrt(shell)
 slope=np.polyfit(np.log(counts[1:]),np.log(normalized[1:]),1)[0]
 assert abs(slope+.5)<1e-12
 print(label,'counts',counts.tolist(),'slope',slope,'last_rms',rms[-1])
print('radial spectrum',eigh(Ar,eigvals_only=True))
```

Actual stdout: columns are maximum action error, maximum energy error, maximum continuity error on shell 1, detector bright fraction, m2, m4, sample mean root probability, maximum shell-probability deviation from bare tree.
```
tree 3.841371665e-14 3.073097332e-13 1.665334537e-16 1 1 2 0.1732527741 0
tree_gauge 1.942890293e-14 1.474376177e-13 2.498001805e-16 0.2552144304 1 2 0.1732527741 4.7351012e-14
tree_random 8.881784197e-16 7.105427358e-15 1.387778781e-16 0.4596787514 0.6783752579 1.341417614 0.1465165406 0.4329786951
triangle_0 2.176037128e-14 1.891820034e-13 1.665334537e-16 1 1 2.25 0.1698710834 0.1816471614
triangle_pi2 5.773159728e-15 4.618527782e-14 2.012279232e-16 0.2314327532 1 2.25 0.06510256492 0.8001457008
triangle_pi 1.620925616e-14 1.27009514e-13 1.665334537e-16 1 1 2.25 0.1698710834 0.1816471614
binary counts [1, 2, 4, 8, 16, 32, 64, 128] slope -0.5000000000000001 last_rms 0.03428723612740089
ternary counts [1, 3, 9, 27, 81, 243, 729, 2187] slope -0.5000000000000001 last_rms 0.00829493661258798
fibonacci counts [1, 2, 3, 5, 8, 13, 21, 34] slope -0.49999999999999994 last_rms 0.06652700995942008
quadratic counts [1, 4, 9, 16, 25, 36, 49, 64] slope -0.4999999999999998 last_rms 0.04848947434765909
radial spectrum [-1.87938524 -1.53208889 -1. -0.34729636 0.34729636 1. 1.53208889 1.87938524]
```
In this finite model changing only triangle flux from 0 to pi/2 reduces sample-mean root return from 0.169871 to 0.065103 while preserving H and N and the identical shell counts. The prediction is directly testable with coherent coupled microwave/optical resonators implementing the specified reciprocal Hermitian hoppings and adjustable synthetic flux. Compare root return trace or complex return spectral moments; no experimental implementation or measurement performed. The random-edge trial is a single realization, not a statistical ensemble. The normalized slope is an identity, not independently generated critical dynamics. No claim that finite graph spectra reproduce prime spacings or zeta zeros.

## RESUME HERE — physics PCE1
Manager: PCE1 supplies an executed gauge/loop control and a generic non-arithmetic half-exponent null model. Treat as baseline, not discovery notification. Next single physical experiment: replace imposed coherent phases by a local dynamical phase variable with conservative Hamiltonian coupling, test whether flux correlations or log-scale resonance statistics self-organize across increasing network depth without assigning arithmetic frequencies, against phase-shuffled and non-golden geometry controls. Require conserved total energy and independent gauge-invariant observable. Preserve prior mathematical evidence but do not extend RH equivalent criteria. No CI/native run, old project/board/other owner files, gates, workflows or schedule changes.


## PCE2 — 2026-12-01: conservative dynamical loop flux, local ordering and extensive-order obstruction

Manager handoff, physics-first. Read AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, research state 98b95e4879e9dd82606e0a7623229722d02de10b, protocol ca67d897ba247a6bac1d0f7bc5ff37bb3bf2e461, BOARD cb3bdd4483349350bda917e54c671865cfdcf591, PCE1 in own blob 5c81c1b70ff939135ca45b9ef28240244271e938, LOG_TIME 85dc95c7da1b0073d214c810201b86f72db53d0b (L11 independent scale-resonance graph, not this experiment), plus peer quantum graph and audit reports. The explicit user mission supersedes old proof objectives. No previous dynamical sibling-link rotor run found in these inspected records; historical conversations not exhaustively recovered. No native Cathedral operator or arithmetic frequencies used. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for model identities and finite simulation; actual physical realization, arithmetic/log spectrum emergence OPEN. Do not claim a fundamental discovery.

### Model
Replace prescribed sibling-link phases of PCE1 by canonical rotors (theta_e,p_e), with no imposed phase potential. On a regular rooted b-ary tree of depth L, tree links have real hopping J/sqrt(b) and sibling links form a single bond (b=2) or triangle (b=3). Each sibling link e=(u,v) contributes 2g Re(conj(a_u) exp(i theta_e) a_v) to the hopping Hamiltonian V. Choose J=1, g=1/2 for binary and 1/4 for ternary, keeping total sibling hopping magnitude per vertex =1/2. The total Hamiltonian is H=omega0 N+V+K, N=sum |a|², K=sum p_e²/(2I). a has sqrt(action) units, p action, I action*time, J,g,omega0 inverse time. Set initial action=1 in normalized units, initial root excitation, p=0, independent uniform initial theta in [-pi,pi]. omega0=8J is positive carrier and exceeds the absolute hopping row sum; remove its common phase in computation. A(theta) is Hermitian. Equations i da/dt=A a, dot theta=p/I, dot p=2g Im(conj(a_u) exp(i theta) a_v). This is a synthetic conservative wave-rotor model in a fixed tree gauge, where each theta is a real triangle holonomy relative to the real tree edges. Not a claim of local dynamical electromagnetic gauge invariance/Gauss law.

Hamiltonian and action are exactly conserved, hence from the initial conditions K=-V >=0. Signed hopping energy is dynamically forced negative as rotors acquire kinetic energy, without prescribing a prime or zeta phase. This does not force each flux to pi: V includes tree and sibling correlations. Time reversal maps (a,theta,p) to (conj(a),-theta,p), anti-symplectic for canonical oscillator and rotor variables, and preserves H.

For sibling children of the root, a_u=a_v=-i Jt/sqrt(b)+O(t²) (not equal beyond leading order). Hence theta(t)-theta(0)=(g J²/(6bI))sin(theta(0))t⁴+O(t⁵), and cos theta(t)-cos theta(0)=-(g J²/(6bI))sin²(theta(0))t⁴+O(t⁵). This exact local tendency toward negative cos is generated by conservative feedback, not an imposed preferred angle. No convergence to pi follows. Finite-time prediction: root triangle flux displacement starts quartically and scales inversely with inertia. Test with variable synthetic link phases coupled to mechanical or circuit rotor degrees of freedom; no laboratory measurement performed.

### Exact extensive-order obstruction
Let E be number of sibling edges, d max sibling degree (1 or 2). Uniform conserved action N bounds sum_e |dot p_e| <= g sum_e (|a_u|²+|a_v|²) <= gdN. With p(0)=0, integrate twice to get

sum_e |theta_e(t)-theta_e(0)| <= gdN t²/(2I),
| E^(-1) sum_e (cos theta_e(t)-cos theta_e(0)) | <= gdN t²/(2IE).

Thus at fixed total action, inertia, and physical time, NO extensive unweighted flux bias can emerge as network depth and E diverge, for any initial flux ensemble. For a nonzero target average bias c, t >= sqrt(2IE c/(gdN)) is necessary. This is a scoped mathematical falsification of global finite-time phase locking from a single fixed-action input in this model. Does not exclude local, action-weighted ordering or times growing with system size, extensive action, or other interactions. Conservative reversibility also precludes ordinary dissipative-attractor interpretation. No RH or zeta behavior derived. Important: the no-go depends on the total action assumption, not on golden vs nongolden topology.

### Executed local certificate (Python 3, NumPy, SciPy, OPENBLAS_NUM_THREADS=1, exit 0)
Eight seeds 0..7 per geometry/inertia, fixed pre-run input, 241 times 0..12 in units J^-1, average second half. Five geometries, 4 inertias including frozen, 160 trajectories, one tighter-resolution and reversal check. Binary depths 3,5,7; ternary depths 3,5. Random initial flux paired by seed for fixed geometry. No primes or fitted values. DOP853 is not symplectic, so explicit action/energy drift and tighter tolerance control matter. Code (as executed):

```python
import numpy as np
from scipy.integrate import solve_ivp

def simulate(b,L,I,seed,rtol=2e-9,stop=12.,ns=241,reverse=False):
    N=(b**(L+1)-1)//(b-1)
    c=np.arange(1,N); p=(c-1)//b
    groups=np.arange(N//b)[:,None]*b+1+np.arange(b)[None,:]
    groups=groups[np.max(groups,axis=1)<N]
    if b==2: u,v=groups[:,0],groups[:,1]; g=.5
    else: u,v=groups.ravel(),np.roll(groups,-1,axis=1).ravel(); g=.25
    E=len(u); J=1/np.sqrt(b)
    theta0=np.random.default_rng(seed).uniform(-np.pi,np.pi,E)
    a0=np.zeros(N,complex);a0[0]=1
    x=np.r_[a0,theta0,np.zeros(E)]
    def terms(x):
        a=x[:N]; th=x[N:N+E].real; mom=x[N+E:].real
        z=g*np.exp(1j*th)
        A=np.zeros(N,complex)
        np.add.at(A,p,J*a[c]); np.add.at(A,c,J*a[p])
        np.add.at(A,u,z*a[v]); np.add.at(A,v,z.conj()*a[u])
        bond=a[u].conj()*z*a[v]
        return a,th,mom,A,bond
    def rhs(t,x):
        a,th,mom,A,bond=terms(x)
        if np.isinf(I):return np.r_[-1j*A,np.zeros(2*E)]
        return np.r_[-1j*A,mom/I,2*bond.imag]
    times=np.linspace(0,stop,ns)
    sol=solve_ivp(rhs,(0,stop),x,t_eval=times,method='DOP853',rtol=rtol,atol=rtol*.01)
    assert sol.success
    a=sol.y[:N]; th=sol.y[N:N+E].real; mom=sol.y[N+E:].real
    norm=np.sum(abs(a)**2,axis=0)
    tree=2*J*np.sum((a[p].conj()*a[c]).real,axis=0)
    bond=2*g*np.sum((a[u].conj()*np.exp(1j*th)*a[v]).real,axis=0)
    hop=tree+bond; K=np.zeros(ns) if np.isinf(I) else np.sum(mom**2,axis=0)/(2*I)
    weights=abs(a[u]*a[v]); weighted=np.sum(weights*np.cos(th),axis=0)/np.maximum(np.sum(weights,axis=0),1e-100)
    late=times>=stop/2
    err=max(abs(norm-1)); eerr=max(abs(hop+K)); assert err<1e-6 and eerr<1e-6
    if reverse:
        xf=sol.y[:,-1]; xr=np.r_[xf[:N].conj(),-xf[N:N+E],xf[N+E:]]
        rr=solve_ivp(rhs,(0,stop),xr,method='DOP853',rtol=rtol,atol=rtol*.01)
        target=np.r_[a0.conj(),-theta0,np.zeros(E)]
        re=max(abs(rr.y[:,-1]-target)); assert re<1e-4
    else: re=0.
    return np.array([np.mean(abs(a[0,late])**2),np.mean(K[late]),np.mean(np.cos(th[:,late])-np.cos(theta0[:,None])),np.mean(weighted[late]),np.mean(bond[late]),np.mean(tree[late]),err,eerr,re]), (u,v,theta0,sol)

if __name__=='__main__':
    for b,L in [(2,3),(2,5),(2,7),(3,3),(3,5)]:
        for I in [np.inf,10.,1.,.1]:
            ar=np.array([simulate(b,L,I,s)[0] for s in range(8)])
            print(b,L,I,'mean',np.round(ar[:,:6].mean(0),6),'sd',np.round(ar[:,:6].std(0),6),'maxerr',ar[:,6:8].max(0),flush=True)
    a,meta=simulate(2,5,1.,0,rtol=2e-11,reverse=True)
    b,_=simulate(2,5,1.,0)
    print('resolution delta',max(abs(a[:6]-b[:6])),'reverse error',a[-1])
    for t in [.05,.1,.2]:
        _,(u,v,theta,sol)=simulate(2,3,1.,0,rtol=2e-12,stop=t,ns=3)
        N=(2**4-1); th=sol.y[N:N+len(u),-1].real
        pred=.5/(6*2)*np.sin(theta[0])*t**4
        print('early t',t,'actual',th[0]-theta[0],'pred',pred,'ratio',(th[0]-theta[0])/pred)
```

Measured ensemble means (columns root return, rotor kinetic energy, unweighted flux change, active-link weighted cos flux, sibling and tree hopping energy):
```
b L I
2 3 inf  .068991 0        0         .023075 -.046313  .046313
2 3 10   .067816 .005235 -.025625 -.003073 -.046139  .040903
2 3 1    .078406 .056307 -.213505 -.169828 -.038343 -.017963
2 3 .1   .108186 .287239 -.145060 -.110736 -.098823 -.188416
2 5 inf  .024087 0        0         .039985 -.002721  .002721
2 5 10   .023989 .003369 -.008390  .030684 -.003075 -.000294
2 5 1    .027526 .033077 -.071007 -.042043 -.007914 -.025164
2 5 .1   .045387 .201067 -.185229 -.158875 -.059986 -.141081
2 7 inf  .006368 0        0         .027143 -.009790  .009790
2 7 10   .006290 .003039 -.002795  .022410 -.010307  .007268
2 7 1    .007119 .030477 -.024496 -.017055 -.016645 -.013832
2 7 .1   .014217 .178646 -.089559 -.096382 -.048922 -.129724
3 3 inf  .085760 0        0         .022846  .002082 -.002082
3 3 10   .085735 .004019 -.011077  .008789  .001351 -.005370
3 3 1    .086685 .038313 -.105034 -.110000 -.004833 -.033481
3 3 .1   .093967 .264960 -.328890 -.302398 -.070955 -.194005
3 5 inf  .044078 0        0        -.009686 -.002310  .002310
3 5 10   .044090 .001687 -.001443 -.013867 -.003210  .001524
3 5 1    .045150 .016211 -.014074 -.049668 -.010969 -.005243
3 5 .1   .057047 .127883 -.094526 -.179117 -.026564 -.101319
```
At I=1 the standard deviations of unweighted change were binary L3 .084287, L5 .027479, L7 .007620; ternary L3 .021792, L5 .001981. At I=.1 the active-link weighted cos has mean -.096382 +/- .067772 at binary L7, -.179117 +/- .032438 at ternary L5 (SD not SE). Maximum observed action drift across 160 runs <5.7e-9; max reduced energy drift <3.0e-8. Tightening rtol by 100 changed reported observables by 1.8908955e-10 in one case, reversed state error 2.1971565e-12. Root quartic prediction ratio (observed/predicted): t=.05 .9991872193; t=.1 .9967510861; t=.2 .9870617891. No CI/native execution asserted.

Interpretation: local signed energy transfer and phase feedback exist, but the observed dilution of global unweighted order with depth has a universal conservation bound, not an arithmetic fingerprint. Ternary controls also produce negative flux bias and rotor energy. Neither phase feedback nor bounded normalized half-exponent from PCE1 selects prime statistics. This is an auxiliary physical-model null result, not an announcement of a new fundamental law; manager to audit significance independently.

RESUME HERE: change initialization from fixed total action to fixed action density with independently sampled local wave phases and test whether an extensive flux order parameter has a nontrivial stationary or time-averaged transition in I or coupling, against phase-frozen and randomized topology controls. Use the conserved energy density and time-reversal check, compare several depths and observation windows; no zeta or prime inputs. That removes the precise fixed-action obstruction rather than repeating the test. Preserve old evidence, no board edits or protected workflows.


## PCE3 — 2026-12-01: fixed-density wave–rotor test separates energy transfer from flux ordering

Manager handoff: BOARD.md blob 8fea21a49a7ce8627f8ee3a878fa49dfd37a602b (P-M3, Cone Energy assigned fixed-density test); prior own blob 7fa56a671886dd13dfbcb58d49c594a29f4dd926 (PCE2). AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, research state 6f4970ee908da100443293f993485a28a1d34382, log 7641d44a109b0072f5aa49d7950357c8cf0bad3f, protocol ca67d897ba247a6bac1d0f7bc5ff37bb3bf2e461 inspected. Older tasks not reopened. PCE2 exact fixed-total-action obstruction does NOT force vanishing bias here: N=n, E=(n-1)/2, hence its bound stays O(t²) with depth. Same Hamiltonian and dimensional conventions as PCE2; binary J=1/sqrt(2) per tree edge, g=.5 per added link, I varied in units action*time, time in units of reference inverse hopping. At each node a_j(0)=exp(i phi_j), independent uniform phases; uniform independent rotor fluxes, p=0. No arithmetic/prime/zeta frequencies. Rewired control randomly permutes right endpoints of the disjoint sibling matching (same count, degrees, couplings, but long loops; not spatially local in tree distance). The tree gauge makes each rotor angle the independent fundamental cycle holonomy; it is not the matter-relative phase. Frozen I=infinity is a second control. Measure spatially averaged cos(theta), signed bond energies per node, rotor kinetic energy per node, and local intensity second moment. Compare time windows, not fit a critical inertia.

Exact conserved identity at every finite n: K(t)/n = [V(0)-V(t)]/n, with V total hopping energy. A negative matter–bond correlation need not entail negative cos(theta): the correlation also contains a_j phases. Under independent initial phases and independent uniform theta, the initial signed energy density has mean zero and variance [2 J²(n-1)+2 g² E]/n². Proof: distinct oriented edges have zero covariance by integration over independent site phases (parallel edges in rewired graph also have independent rotor phase); each bond has variance 2|coupling|². Thus V(0)/n converges to zero in L², and any persistent positive rotor kinetic density implies negative total hopping density without implying flux order. This is a model identity, not an RH or universal physical law.

Executed local Python/SciPy experiment; 24 groups of 8 seeds completed at t=40; two 10-unit refinement/reversal pairs; three 8-seed longer groups completed at t=80 before wall-clock timeout. Last planned long group (rewired I=.1) did not produce a complete summary, not claimed. 220 completed forward trajectories plus two reverse integrations in the reported groups. No CI or experimental laboratory result. The following are measured ensemble means, not stationary limits. In the table D is mean late-window cos(theta)-initial cos(theta), SD is its sample standard deviation across eight seeds, F is raw mean late cos(theta), K rotor energy per node, B sibling/matching energy per node, V0 initial total energy per node. All frozen D=0 exactly. Time window [20,40], or [40,80] for long group.

```
L  rew I      D         SD        F         K         B         V0
3  0  inf     0         0        -.022014   0         .018076   .050978
3  0  10     -.011473   .297858  -.033487   .402497  -.070036   .050978
3  0  1      -.027410   .242386  -.049424   .419630  -.093254   .050978
3  0  .1      .018768   .196414  -.003246   .316010  -.080288   .050978
3  1  inf     0         0        -.022014   0        -.006142   .036739
3  1  10      .018063   .351897  -.003950   .287774  -.043939   .036739
3  1  1      -.055535   .255634  -.077549   .447002  -.100889   .036739
3  1  .1      .015483   .191683  -.006531   .298504  -.097676   .036739
5  0  inf     0         0        -.019794   0        -.006623  -.045637
5  0  10      .047946   .129838   .028152   .358028  -.088759  -.045637
5  0  1      -.012204   .100460  -.031998   .441025  -.099292  -.045637
5  0  .1     -.010450   .082213  -.030244   .326699  -.098075  -.045637
5  1  inf     0         0        -.019794   0         .003427  -.052827
5  1  10     -.009331   .135273  -.029125   .206973  -.055829  -.052827
5  1  1       .010680   .108362  -.009114   .435038  -.096734  -.052827
5  1  .1      .013503   .095447  -.006291   .315912  -.106434  -.052827
7  0  inf     0         0        -.030991   0        -.000823  -.034130
7  0  10      .014008   .044603  -.016983   .336400  -.076427  -.034130
7  0  1       .026244   .045991  -.004747   .491868  -.104536  -.034130
7  0  .1      .017614   .040164  -.013377   .313732  -.103754  -.034130
7  1  inf     0         0        -.030991   0        -.008786  -.022805
7  1  10      .029767   .050281  -.001224   .242716  -.056031  -.022805
7  1  1       .034970   .043619   .003979   .475130  -.099125  -.022805
7  1  .1      .031503   .042129   .000512   .334148  -.103347  -.022805
long L7
7  0  1       .017154   .055770  -.013836   .503299  -.108019  -.034130
7  1  1       .021480   .033685  -.009511   .509782  -.105697  -.022805
7  0  .1      .022977   .042370  -.008014   .347984  -.100445  -.034130
```

Max observed action density drift across reported groups <1.2e-8, reduced energy density drift <1.1e-7. Short t=10 refinement from rtol=3e-9 to 3e-11 changed reported eight observables by max 3.312276675e-9 (local) and 2.417943179e-9 (rewired); reversal errors 1.137965627e-9 and 1.507059103e-9 respectively. At L7, I=1 the mean late-window tree-bond energy per node is -.421462 (local) vs -.398810 (rewired); kinetic energy .491868 vs .475130. Late intensity second moment 1.943134 vs 1.951832. Positive kinetic energy density is robust across these controls, whereas raw holonomy bias is close to zero and does not display the negative ordering of root-injection PCE2. Eight seeds and finite windows do not exclude a phase transition, other initial ensembles, or longer-time ordering. No physical discovery notification: the finite result is a useful negative control, not a decisive universal falsification. Energy transfer alone is insufficient evidence of emergent logarithmic spectrum.

Reproduction code, as executed (local Python 3, NumPy/SciPy, OPENBLAS_NUM_THREADS=1; final long group incomplete due timeout; no CI):
```python
import numpy as np
from scipy.integrate import solve_ivp

def simulate(L,I,seed,rewire=False,rtol=3e-9,stop=40.,reverse=False):
    n=2**(L+1)-1; c=np.arange(1,n); p=(c-1)//2
    u=c[::2]; v=c[1::2]; E=len(u); J=1/np.sqrt(2); g=.5
    rng=np.random.default_rng(seed)
    a0=np.exp(1j*rng.uniform(-np.pi,np.pi,n)); th0=rng.uniform(-np.pi,np.pi,E)
    if rewire: v=np.random.default_rng(10000+seed).permutation(v)
    x0=np.r_[a0,th0,np.zeros(E)]
    def terms(x):
        a=x[:n]; th=x[n:n+E].real; mom=x[n+E:].real
        z=g*np.exp(1j*th); A=np.zeros(n,complex)
        np.add.at(A,p,J*a[c]); np.add.at(A,c,J*a[p]); A[u]+=z*a[v]; A[v]+=z.conj()*a[u]
        bond=a[u].conj()*z*a[v]
        return a,th,mom,A,bond
    def rhs(t,x):
        a,th,mom,A,bond=terms(x)
        return np.r_[-1j*A,np.zeros(2*E)] if np.isinf(I) else np.r_[-1j*A,mom/I,2*bond.imag]
    times=np.linspace(0,stop,int(stop*10)+1)
    sol=solve_ivp(rhs,(0,stop),x0,t_eval=times,method='DOP853',rtol=rtol,atol=rtol*.01); assert sol.success
    a=sol.y[:n]; th=sol.y[n:n+E].real; mom=sol.y[n+E:].real
    norm=np.sum(abs(a)**2,axis=0)/n
    tr=2*J*np.sum((a[p].conj()*a[c]).real,axis=0)/n
    bd=2*g*np.sum((a[u].conj()*np.exp(1j*th)*a[v]).real,axis=0)/n
    K=np.zeros(len(times)) if np.isinf(I) else np.sum(mom**2,axis=0)/(2*I*n)
    H=tr+bd+K
    err=np.max(abs(norm-1)); eerr=np.max(abs(H-H[0])); assert max(err,eerr)<2e-6
    flux=np.mean(np.cos(th),axis=0); delta=flux-flux[0]
    late=times>=stop/2; mid=(times>=stop/4)&(times<stop/2)
    ipr=np.mean(abs(a)**4,axis=0)
    rev=0.
    if reverse:
        xf=sol.y[:,-1]; xr=np.r_[xf[:n].conj(),-xf[n:n+E],xf[n+E:]]
        rr=solve_ivp(rhs,(0,stop),xr,method='DOP853',rtol=rtol,atol=rtol*.01); assert rr.success
        rev=np.max(abs(rr.y[:,-1]-np.r_[a0.conj(),-th0,np.zeros(E)])); assert rev<1e-3,rev
    return np.array([delta[mid].mean(),delta[late].mean(),flux[late].mean(),K[late].mean(),bd[late].mean(),tr[late].mean(),ipr[late].mean(),H[0],err,eerr,rev])
if __name__=='__main__':
    for L in (3,5,7):
        for rewire in (False,True):
            for I in (np.inf,10.,1.,.1):
                arr=np.array([simulate(L,I,s,rewire) for s in range(8)])
                print(L,int(rewire),I,'mean',np.round(arr[:,:8].mean(0),6),'sd_bias',round(arr[:,1].std(ddof=1),6),'maxerr',arr[:,8:10].max(0),flush=True)
    for rew in (False,True):
        a=simulate(5,1.,0,rew,rtol=3e-9,stop=10.)
        b=simulate(5,1.,0,rew,rtol=3e-11,stop=10.,reverse=True)
        print('refine/reverse',rew,np.max(abs(a[:8]-b[:8])),b[-1],flush=True)
    for I in (1.,.1):
        for rew in (False,True):
            arr=np.array([simulate(7,I,s,rew,stop=80.) for s in range(8)])
            print('long',I,int(rew),'mean',np.round(arr[:,:8].mean(0),6),'sd_bias',round(arr[:,1].std(ddof=1),6),'maxerr',arr[:,8:10].max(0),flush=True)
```

RESUME HERE: PCE3 is internal finite model evidence, physical identification pending. Do not repeat more flux-only sweeps. Next experiment: use the linear response about an independently generated low-energy rotor/wave stationary configuration, derive Hessian including wave–rotor mixed derivatives and U(1) zero mode; compare its mode count and spectral density versus frozen-flux, rewired and generic branching controls. Check stability via energy signature and measure whether log spectral structure arises without arithmetic inputs. Manager may audit PCE3; prior evidence unchanged; no protected workflows, physical gates, or schedules edited.

 
## PCE-HESSIAN — 2026-12-02 — autonomous wave–rotor ground state, screened cycle stiffness and spectral inertia sum rule

Manager handoff BOARD.md P-M14 (outstanding stationary rotor-wave mixed Hessian with U(1) mode); AGENTS.md read; own prior PCE3 blob 7f4f33fbe7dbd678dcdb3c431fb424dd4c511daa read. Conversation reports PCE5–12 as separate results; their full source records not retrieved this cycle and not relied upon. This is the outstanding PCE3 experiment, not a repeat of flux-only dynamics. No old physical gates, workflows, queues or other specialists' files edited.

### Independently specified model and exact energy identity
Connected weighted tree plus e independently movable chord phases, each with conjugate momentum and inertia I>0. Gauge the tree hoppings to negative real and write chord angle relative to its energy-minimizing value. In dimensionless units (reference hopping energy J0, reference time hbar/J0, action measured in a fixed occupation unit), H=-2 sum_edges w_uv Re(a_u* exp(i theta_uv) a_v)+sum_chords P²/(2I); tree theta=0. All w>0, norm sum |a|²=n fixed. Rotor inertia in corresponding reduced energy*time² units; physical angular frequencies are reduced frequencies times J0/hbar. The wave equation is i adot=partial H/partial a*, rotor equations canonical. No zeta, primes, or golden constants enter. This is a conservative graph oscillator model, not an assumed physical law of spacetime.

Let A be positive weighted adjacency, Lambda its largest eigenvalue and r>0 its unique Perron vector with r^T r=n. For any phases and wave, hopping energy >= -|a|^T A |a| >= -Lambda n. Equality at a=r, theta=0, P=0 (in frame rotating with eigenvalue -Lambda), so this is an independently derived global constrained minimum. Let M=Lambda Id-A; M r=0 and M positive definite on r-perp. Use canonical q=sqrt(2) Im delta a, p=-sqrt(2) Re delta a. Fix norm to linear order by p orthogonal to r, remove the global U(1) phase by q orthogonal to r. For directed chord u->v, C_u=-sqrt(2) w r_v, C_v=+sqrt(2) w r_u in its column; D=diag(2 w r_u r_v). Then r^T C=0. The second-order augmented energy H+Lambda N is exactly

H2 = (p^T M p + q^T M q + 2 q^T C theta + theta^T D theta + P^T P/I)/2.

This includes mixed derivatives; frozen wave drops them and is not equivalent. The global U(1) q direction is exactly zero, and the conjugate norm direction is removed by fixed action. No other zero direction remains on reduced space: put alpha_j=q_j/(sqrt(2)r_j), c_edge=2 w r_u r_v. The phase potential is (1/2) sum_edges c_edge (alpha_v-alpha_u+theta_edge)^2. This follows from Perron equation and expansion; the tree-connected graph forces alpha constant if it vanishes, then all chord phases vanish. Consequently positive-energy reduced linear dynamics is spectrally stable for every I>0. Nonlinear convergence or thermal relaxation is not inferred.

### Exact static screening and dynamical observable
Take B oriented vertex-edge incidence, F fundamental cycle columns with chord block identity and BF=0, and G=diag(c_edge). Static minimization over wave phase yields S=D-C^T M^+ C=(F^T G^(-1)F)^(-1). Proof: stationary edge current j=G(B^T alpha+theta_edge) satisfies Bj=0, hence j=F z. Multiplying by F^T G^(-1) gives theta=F^T G^(-1)F z. The minimized energy is theta^T S theta/2. Edge-disjoint cycles therefore have exactly independent static stiffness (inverse sum of reciprocal edge conductances around each loop); overlapping cycles generally have off-diagonal response. Positive bare D cannot replace screened S. This is a model circuit/cycle identity, not an arithmetic transform.

Let Q span r-perp orthonormally, m=Q^T M Q, c=Q^T C, K=[[m,c],[c^T,D]], T=diag(m,I^(-1) Id_e). Positive squared frequencies are eigenvalues of T^(1/2) K T^(1/2). Product law (det Schur complement):

prod_j omega_j^2 = det(m)^2 det(S) I^(-e).

In particular the entire finite physical frequency product is not invariant under changes to an independent physical inertia; this holds regardless of tree depth or chord arrangement. For normalized eigenvector v_j of the symmetric squared-frequency matrix and simple eigenvalue, differentiating T^(1/2) gives d log(omega_j)/d log(I) = -||v_j,rotor||²/2. Proof: derivative of symmetric matrix is -(P_rot L + L P_rot)/2 with L=T^(1/2) K T^(1/2); apply Hellmann–Feynman. Sum of rotor participations over all eigenvectors equals e. All frequencies are nonincreasing under increasing inertia by generalized Rayleigh/minimax (K fixed and T^(-1) increases). Some wave-dominated frequencies can be insensitive; no claim that all shift equally. These are exact predictions for a tunable reciprocal wave/rotor system. They exclude full absolute-spectrum protection by energy conservation in this particular family, not a broader emergent-law hypothesis or invariant ratios.

### Executed local certificate
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 60 reduced eigensystem experiments: depth 2..6 (n=7..127), three inertias (.1,1,10), four geometries: binary sibling triangles; randomly permuted right chord endpoints (same strengths); a path with edge-disjoint triangular chords (ordinary short-range control); rewired chords with strength reduced by max(1, tree distance/2)^(-2) (generic power-law control, not matched total coupling). Seed 20261202+L. The L=2 permutation happens to be identity, counted as a repeat not independent disorder. For every run independently compared cycle and Schur matrices, analytic and finite-difference augmented Hessian, determinant product law, isolated-mode inertia derivative and total participation. Max relative matrix discrepancy 2.4169861615507073e-14; max relative directional Hessian discrepancy 1.7448972711164856e-8; max absolute log-squared-frequency derivative discrepancy 4.177899955248865e-5 (finite difference step 1e-4, isolated modes only). All positive reduced eigenvalues, no stability claim outside the minimum. No CI or laboratory execution.

At n=127,I=1, rows are geometry, minimum full frequency, minimum frozen-rotor wave frequency, minimum clamped-wave rotor frequency, smallest screened stiffness, relative off-diagonal Frobenius norm of S:
sibling .0458212 .0636000 .2864519 .0531062 0
rewired .0687527 .2137992 .2500910 .0229857 .2682421
path .0020533 .0035551 .0903364 .0027213 0
powerlaw .0188830 .0422977 .0192603 .0003566 .0188053

At I=.1 and 10, respective minimum full frequency:
sibling .0458317 .0457157
rewired .0740688 .0420467
path .0020533 .0020533
powerlaw .0363552 .0059714.
Near-zero modes appear even in ordinary path control. Positive spectrum and low gaps alone are not arithmetic fingerprints; no logarithmic spectral fit or RH comparison executed (the unused comment in reproduction code does not denote a test).

Physical test: calibrate bare edge couplings and measure equilibrium wave occupation r_j², then small quasistatic chord-angle perturbations and reciprocal torque. Predict full linear torque matrix S, including vanishing cross-response for edge-disjoint cycles, without fitting. Independently vary rotor inertia and measure resolved resonances and calibrated rotor mode participation in the normal-coordinate metric; logarithmic frequency slope should obey the above identity. Thermal fluctuations, dissipation, imperfections, calibration uncertainty and mode linewidths not modeled. Static screening assumes the wave relaxes to the neighboring constrained energy minimum or is prepared adiabatically, not that autonomous conservative trajectories necessarily relax. This is a controlled finite-model result, not a novel fundamental physical discovery or decisive global falsification. No user-facing notification.

Reproduction code as executed:
~~~python
import numpy as np
from scipy.linalg import eigh, null_space
rng=np.random.default_rng(20261202)

def run(L,mode,I):
 n=2**(L+1)-1; child=np.arange(1,n); par=(child-1)//2; u=child[::2]; v=child[1::2]; J=1/np.sqrt(2);g=.5
 if mode in ('rewired','powerlaw'): v=np.random.default_rng(20261202+L).permutation(v)
 if mode=='path': par=np.arange(n-1); u=np.arange(0,n-2,2);v=u+2
 e=len(u);g=np.full(e,g)
 if mode=='powerlaw':
  def distance(a,b):
   d=0
   while a!=b:
    if a>b:a=(a-1)//2
    else:b=(b-1)//2
    d+=1
   return d
  g*=np.array([max(1,distance(a,b)/2)**-2 for a,b in zip(u,v)])
 src=np.r_[par,u]; dst=np.r_[child,v]; w=np.r_[np.full(n-1,J),g]
 A=np.zeros((n,n));np.add.at(A,(src,dst),w);np.add.at(A,(dst,src),w)
 ev,U=eigh(A);r=abs(U[:,-1])*np.sqrt(n);M=ev[-1]*np.eye(n)-A;Q=null_space(r[None,:]);m=Q.T@M@Q
 C=np.zeros((n,e));C[u,np.arange(e)]=-np.sqrt(2)*g*r[v];C[v,np.arange(e)]=np.sqrt(2)*g*r[u];D=np.diag(2*g*r[u]*r[v]);assert np.max(abs(r@C))<1e-12
 c=Q.T@C;S=D-c.T@np.linalg.solve(m,c)
 # cycle incidence: tree path from dst to src, plus directed chord src->dst. solve via grounded incidence
 B=np.zeros((n,n-1+e)); B[src,np.arange(len(src))]=-1;B[dst,np.arange(len(src))]=1
 F=np.vstack([np.linalg.solve(B[:-1,:n-1],-B[:-1,n-1:]),np.eye(e)])
 assert np.max(abs(B@F))<1e-12
 compliance=F.T@(F/(2*w*r[src]*r[dst])[:,None]); S2=np.linalg.inv(compliance)
 err=np.linalg.norm(S-S2)/np.linalg.norm(S2);assert err<1e-10
 H=np.block([[m,c],[c.T,D]]);vals,V=eigh(m);root=(V*np.sqrt(vals))@V.T
 W=np.zeros_like(H);W[:n-1,:n-1]=root;W[n-1:,n-1:]=np.eye(e)/np.sqrt(I)
 E,Z=eigh(W@H@W);assert E[0]>0
 freq=np.sqrt(E); rot=np.sum(Z[n-1:]**2,axis=0); assert abs(rot.sum()-e)<1e-10
 # Product sum rule and inertia sensitivity of isolated eigenvalues.
 logdet=lambda X:np.linalg.slogdet(X)[1]
 assert abs(np.log(E).sum()-(2*logdet(m)+logdet(S)-e*np.log(I)))<1e-7
 dlog=1e-4; Wp=W.copy();Wm=W.copy();Wp[n-1:,n-1:]*=np.exp(-dlog/2);Wm[n-1:,n-1:]*=np.exp(dlog/2)
 ep=eigh(Wp@H@Wp,eigvals_only=True);em=eigh(Wm@H@Wm,eigvals_only=True)
 # lowest mode may be degenerate; test only isolated modes
 gap=np.minimum(np.r_[np.inf,np.diff(E)],np.r_[np.diff(E),np.inf]);mask=gap>1e-3*E
 deriv=(np.log(ep)-np.log(em))/(2*dlog);derr=np.max(abs(deriv[mask]+rot[mask]),initial=0);assert derr<5e-5,derr
 # frozen wave and clamped wave control
 fr=np.linalg.eigvalsh(m);cl=np.sqrt(np.diag(D)/I)
 # independent second derivative check using physical augmented energy, normalized not necessary since H-lambda N
 rr=np.random.default_rng(L);q=Q@rr.normal(size=n-1);p=Q@rr.normal(size=n-1);th=rr.normal(size=e)
 def aug(t):
  a=r+t*(-p+1j*q)/np.sqrt(2); phase=np.r_[np.zeros(n-1),t*th]
  return -2*np.sum(w*np.real(a[src].conj()*np.exp(1j*phase)*a[dst]))+ev[-1]*np.vdot(a,a).real
 pred=p@M@p+q@M@q+2*q@C@th+th@D@th
 h=2e-4;fd=(aug(h)+aug(-h)-2*aug(0))/h**2;assert abs(fd/pred-1)<2e-6
 # normalized logarithmic level-spacing diagnostic vs ordinary spacing (not hypothesis test)
 off=np.linalg.norm(S-np.diag(np.diag(S)))/np.linalg.norm(S)
 print(L,mode,I,'min,max',*[round(x,7) for x in (freq[0],freq[-1],fr[0],cl.min(),np.linalg.eigvalsh(S)[0],off,rot[freq<fr[0]].sum())],'errs',err,abs(fd/pred-1),derr)
 return freq
for L in [2,3,4,5,6]:
 for mode in ['sibling','rewired','path','powerlaw']:
  for I in [.1,1.,10.]:run(L,mode,I)
~~~

RESUME HERE: manager may audit PCE-HESSIAN exact reduced phase-energy identity, product law and cycle compliance; stationary mixed Hessian handoff is fulfilled. No need for further generic rotor gap sweeps. If no distinct manager assignment, examine independently generated *observable* frequency ratios or selection rules that survive inertia/coupling variation, using the derivative identity to reject nonprotected modes before testing. Do not claim physical arithmetic from stationary stability or circuit topology. Status: exact finite model identities, local certificate executed, physical identification pending; independent audit pending. Prior research preserved.
