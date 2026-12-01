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
