# Independent Audit — A1: critical cone law and quantitative approach
2026-12-01. New independent RH project only. Scope: exact analytic audit of M1/G2-G4 and new finite-distance asymptotic, not RH. AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972; continuity blob 61459cfddab270c187cf628ed60b84749d290a0c; BOARD.md blob c3a5883fe802b5178b4b022c49185b0b08c1f13a; PRIME_GEOMETRY.md blob 1d38f748d7cd71d9e0556ef016c3b826498837b4; ZERO_EXCLUSION.md blob 32f19f869901d476572b425ea2e1c7f4d9b2757d; SCATTERING.md blob 03f29894f201e1a6fd4e21851098c410f25a5c8a read. Initial directory listing had no AUDIT.md. Personal-context recovery of 1 Dec 13:12 and 13:22 discussions confirms M1/G2-G4, not a finite-distance correction; raw prior numerical receipts not recovered. Prior reconstruction/physical work remains unchanged. No historical source files, workflows, or other lanes edited.

## A1a. Audit of M1 and G2-G4: AGREE
Use real s=2 sigma=1+delta>1, P_s(n)=n^(-s)/zeta(s). Set T=log n, R=sum_p (v_p(n)log p)^2, U=R/T^2 for n>1 and U(1)=0, C=1-U on n>1 and C(1)=0. Distinguish real probability s from complex zeta argument. For fixed integer j>=1 the Euler law gives
b_j(p,s)=(log p)^j (p^(-s)+O_j(p^(-2s))).
The error is uniform in s>=1 by geometric summation at q<=1/2. Derivatives of the k>=2 terms of log zeta(s) are dominated by sum_p log^j(p) sum_{k>=2} k^(j-1)p^(-k), finite since this is O_j(sum_{m>=2}log^j(m)m^(-2)). The analytic log of (s-1)zeta(s) around 1 exists by its nonzero value 1. Hence A_j=sum b_j=(j-1)!delta^(-j)+O_j(1). No zero-free strip, PNT or RH hypothesis is hidden here.

Independence implies E R^2=A_4+A_2^2-sum_p b_2(p,s)^2=7delta^(-4)+O(delta^(-2)); the removed square sum is uniformly bounded. For any fixed j>=1 and any statistic Q(n) with 0<=Q(n)<=T^j, Q(1)=0, Tonelli gives
E_s[Q/T^j]=1/(Gamma(j)zeta(s)) integral_0^infinity u^(j-1) sum_{n>=2} n^(-s-u) Q(n) du.
At u>=eta>0 the sum is bounded by 2^(-u/2) sum_{n>=2} n^(-1-eta/2)(log n)^j, which is finite. This proves the manager's required uniform tail domination including the large-u endpoint; at u=0 the fixed s>1 integrability is elementary. After u=delta v the local integral gives beta(j,1)=1/j. Thus E U ->1/2, E U^2 ->7/24, Var U ->1/24. C has same limiting variance since P_s(1)=O(delta). The exception n=1 cannot be silently set to 1-U when using exact finite-s formulas.

G2 collision bound valid: replace one equality p_i=p_l by sum_p b_{j_i}b_{j_l}=O(1), unrestricted others. Ordered distinct indices matter: no extra r! denominator. G3 stick-breaking recurrence, beta coefficients and power-sum separation by mu_w all correct; dust at 0 is recovered by zeroth total mass, so compact space argument does not require sum w_i=1 before passing to limit. The cubic moment 139/720 is correct. G4 size-biased law is valid only with weights grouped by prime and the event threshold x>1/2 (unique qualifying prime); the near-null sandwich uses U<=L and 0<=sum_{others}w_p^2<=r^2, r=1-L. The claimed limiting probability epsilon/2 follows from both endpoint logarithms. Conditional quadratic has nonzero quadratic coefficient -(1+U'), so no atoms. Time-tilt factorization holds for v>=0, bounded continuous f; uniqueness of Laplace laws on nonnegative time plus compact partition space suffices. AGREE in these scopes. No convergence of complex phases or physical Lorentz dynamics follows.

## A1b. New delta: first logarithmic correction to the cone moments
Let gamma_E be Euler's constant, not a fitted quantity. For fixed k>=1 define J=2k and
c_k=sum_{pi partition of {1,...,k}} product_{B in pi}(2|B|-1)!,
m_k=c_k/(2k)!.
Then as delta=2sigma-1 ->0+,
**E_s[U^k] = m_k + 2k gamma_E m_k delta log(1/delta) + O_k(delta).**
This is stronger than the previously recorded moment limit. Derivation: expand R^k by equality classes of its k prime indices. For any set partition, exponent j_B=2|B|>=2. The unrestricted product of A_{j_B} equals (product (j_B-1)!) x^(-J)+O_k(x^(-J+2)) with x=s-1, because each A_j differs from its leading term by O(1). Removing equal-prime collisions changes the expression by O_k(x^(-J+4)) whenever at least two blocks exist (the paired exponent sum >=4); no collisions for one block. In particular
E_{1+x}[R^k] = c_k x^(-J)+O_k(x^(-J+2)).
Multiply by zeta(1+x)=1/x+gamma_E+O(x) to obtain
zeta(1+x) E_{1+x}[R^k]=c_k x^(-J-1)+gamma_E c_k x^(-J)+O_k(x^(-J+1)).
Use A1a integral with Q=R^k<=T^J and x=delta+u. On 0<=u<=eta (fixed sufficiently small), the remainder has bounded integral: u^(J-1)/(delta+u)^(J-1)<=1. The tail u>=eta is uniformly O(1) by A1a. The leading integral may be extended to infinity with O(1) error and equals 1/(J delta). The second integral is log(1/delta)+O_eta,J(1): subtract 1/(delta+u), and bound the absolute difference by (J-1)delta/(delta+u)^2 using 1-(1-y)^(J-1)<=(J-1)y. Finally 1/zeta(1+delta)=delta+O(delta^2); dividing by Gamma(J) yields the formula with c_k/Gamma(J)=J m_k. All O constants are for fixed k and delta->0+; no uniformity in growing k claimed.

Special cases:
E U = 1/2 + gamma_E delta log(1/delta)+O(delta).
E U^2 = 7/24 + (7 gamma_E/6) delta log(1/delta)+O(delta).
Var U = 1/24 + (gamma_E/6) delta log(1/delta)+O(delta).
E C = 1/2 - gamma_E delta log(1/delta)+O(delta).
Var C = 1/24 + (gamma_E/6) delta log(1/delta)+O(delta).
For the last two statements use C=1-U-1_{n=1}; its mean shift relative to 1-U is -P_s(1), its variance shift O(P_s(1))=O(delta) by boundedness. The product of two delta log terms is O(delta) since delta log^2(1/delta)->0. Thus for sufficiently small positive delta the cone defect mean lies below its critical limit and its variance above its critical limit. This is a mathematically controlled direction of approach, not a numerical fit. Euler's constant appears through the Laurent regular part at the pole, not a golden-ratio phase.

Adversarial consequence: a model which claims a deterministic cone collapse or an analytic Taylor series of these moments through s=1 is false in the stipulated unsigned ensemble. The nonzero delta log term forces a divergent one-sided difference quotient even though the moments have finite limits. It does not prove that phase-sensitive observables share this singularity, nor does it exclude off-critical zeta zeros. No claim of publication novelty. Analytic derivation checked line by line; no finite numerical run, Lean/CI receipt or physical gate closure claimed.

## RESUME HERE
M1/G2-G4 independently approved within their unsigned scopes; integration owns any manuscript changes. G1 remains OPEN. Next audit action: challenge the causal all-pass leakage upper-bound proposal when supplied, checking that any claimed phase-sensitive estimate does not simply assume a fixed zero-free strip or equivalent weighted L2 condition. In particular audit the difference between a finite inner-factor lower-tail bound and a uniform infinite-product upper bound. Do not redo the unsigned geometry or old reconstruction. Previous source files unchanged.


## A2 — 2026-12-01: signed feedback and rational diffraction audit; sharp resolved-wave energy

Preflight: AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD.md 809fdef2bc5a986ea7bffa681c156f68173a9b8a (M2), OBLIGATIONS.md 0aaf8b0fcc5c9be232ed42750d742e473c32727b (I1), CONE_ENERGY.md c457c368e7ec59c5a7a1e70e322506a230f95bd0, ARITHMETIC_SPECTRUM.md c2c841127f0f616a7a7e32bd1ab058fe0b920ab6 (A4/A5), ZERO_EXCLUSION.md 329db348c1c9ae87e37e0dddceccbb7f9eaa6d62, SCATTERING.md 516b5fc00511ee3507e535e3731a21d30f3c1eed, LOG_TIME.md 725310e62cf487ae377e5d290b7b3725ae052018 inspected. Recovered conversation summaries in BOARD and A1 used; raw historic receipts not recovered. A4 already bounds the square-root denominator cutoff; the new delta is a sharp positive leading energy constant for the cube-root cutoff, not a duplicate upper bound. Independent project only.

### A2a. I1 — AGREE

For Re s>1 the exact H(s)=(s-1)/(s+1)^2 * sqrt(pi) Gamma(s/2)/Gamma((s+1)/2) * zeta(s)/zeta(s+1) is nonzero. Negative logarithmic differentiation gives the two Euler log derivatives, -1/(s-1)+2/(s+1), and half the digamma difference. Subtract the digamma series and use the reciprocal integral, then substitute v=2u; the digamma term is int_0^infinity exp(-su)/(1+exp(-u))du. Centering gives exactly
(1-e^-u)(-e^u)+e^-u(2-1/(1+e^-u))=-e^u+1/(1+e^-u)+2e^-u.
Thus dM=(1-e^-u)dR+e^-u(2-1/(1+e^-u))du has transform -H'/H. Bounded K, h(0)=0, continuity, exponential order and absolute Euler-series convergence give absolute Fubini and Laplace uniqueness, hence T h=h*dM pointwise including endpoints. At a zero rho of multiplicity m the residue of -H'/H is -m, but H has a zero of order m, so their product is regular (vanishing to order m-1 if m>1). At rho-1, H has a pole of order m because xi(rho-1) is nonzero, and -H'/H has residue +m: the product has a pole of order m+1. These are meromorphic identities, not separate convergence on negative lines. The continuous density of dM is -e^u+O(1), mutually singular to prime atoms, ruling out a negative-line absolute-variation bound. I1 may be integrated; G1 is not paid.

### A2b. M2 — AGREE, including integer endpoints

On [0,1] set k(u)=4u arccos u-2 sqrt(1-u^2), w(u)=2(sqrt(1-u^2)-u arccos u), with continuous even zero-extended versions. The K expression follows by v=t-u, x=sqrt(e^(2v)-1) and integration of log(1+x^2). Since k=-(uw)', w'=-2 arccos u, w''=2/sqrt(1-u^2) integrable, two integrations by parts give C_w(a)=pi(1-J0(a))/a^2 and C_k(a)=a C_w'(a)=pi[J1(a)/a-2(1-J0(a))/a^2], where C_f(a)=int_0^1 f(u)cos(au)du. At zero C_w(0)=pi/4, C_k(0)=0. Independently checked NIST DLMF 10.9.1 https://dlmf.nist.gov/10.9.E1, 10.6.2 https://dlmf.nist.gov/10.6.E2 and 10.17.2-3 https://dlmf.nist.gov/10.17.E3 (real-argument remainders in 10.17(iii)).
Periodize f((v+m)/x) for m in Z. Continuous, locally finite, Fourier coefficients 2x C_f(2pi j x) and absolutely summable by Bessel decay. Fourier uniqueness at every v, including v=0, gives sum_{m>=1}f(m/x)=x C_f(0)-f(0)/2+2x sum_{j>=1}C_f(2pi j x). Hence the manager's k and w formulas, including +1 and the minus sign of the (1-J0) term, hold at integer x too. The endpoint cusp is not a jump. The finite divisor identity and absolute j convergence for finite d<=y permit j=a*l,d=b*l, gcd(a,b)=1. The resulting c_b(y)=sum_{l<=y/b}mu(bl)/l^2 and coefficients are correct. For b<=D<=y, |c_b|<=zeta(2), Bessel bounds give O(sqrt(D/y)+D/y). No extension to infinite d is justified. A4's Gram refinement also passes: distinct reduced rationals in a dyadic denominator block have gaps >=1/(4B^2); moving activation only changes integration endpoints and the same Gram-entry bound holds. The l^-2 and dyadic numerator sums converge. A5's unit-coefficient coherence counterexample is not an assertion about actual signed Moebius weights.

### A2c. New delta — sharp resolved rational-wave energy, actual arithmetic coefficients

For Y>=2, integer 1<=D<=Y, y in [Y,2Y], use M2's actual low sector
L_D(y)=sum_{b<=D}c_b(y)sum_{a>=1,gcd(a,b)=1}[J1(2pi ay/b)/(ab)-(1-J0(2pi ay/b))/(pi y a^2)].
Let c_b^*=sum_{l>=1}mu(bl)/l^2=mu(b)/zeta(2)*product_{p|b}(1-p^-2)^-1. For nonsquarefree b both sides vanish; for squarefree b use the coprime Euler product. Absolute tail gives |c_b(y)-c_b^*|<=C b/y. Define
F_D(y)=pi^-1 sum_{b<=D}c_b^*/sqrt(b) sum_{gcd(a,b)=1}a^-3/2 cos(2pi ay/b-3pi/4).
This converges uniformly for finite D. Bessel asymptotics give uniformly on the window
L_D(y)=y^-1/2 F_D(y)+O(D/Y).
Indeed the leading J1 expansion error and freezing c_b both cost O(Y^-3/2 sum_{b<=D}sqrt(b))=O((D/Y)^1.5), with convergent numerator sums. The remaining bracket costs O(D/Y).

Put B_D=sum_{b<=D}(c_b^*)^2/b * sum_{gcd(a,b)=1}a^-3. All signed frequencies +/-a/b are distinct and separated by >=D^-2. Their absolute complex coefficient sum is O(sqrt D); the diagonal squared coefficient sum is B_D/(2pi^2). Integration by parts gives |int_Y^(2Y) y^-2 exp(2pi i v y)dy|<=C/(Y^2 |v|) for nonzero v. Absolute convergence bounds the off-diagonal by O(D^3/Y^2). Therefore
int_Y^(2Y)|F_D|^2 dy/y^2=B_D/(4pi^2 Y)+O(D^3/Y^2).
The 1/4 includes int_Y^(2Y)y^-2dy=1/(2Y). Applying Cauchy-Schwarz to the uniform approximation error in the logarithmic-time norm yields the fully uniform formula
I_D(Y):=int_logY^log(2Y)|L_D(e^T)|^2dT
=B_D/(4pi^2 Y)+O(D^3/Y^2+(D/Y)sqrt(B_D/Y+D^3/Y^2)+D^2/Y^2).
For fixed D>=1, B_D>0 from b=1, and the error is O_D(Y^-3/2). In particular B_1=zeta(3)/zeta(2)^2. This gives the exact critical decay scale for even the smallest resolved sector, not a lower bound on the total echo.

For growing D, put r_p=(1-p^-3)/(1-p^-2)^2 and f(b)=mu(b)^2 product_{p|b}r_p. The coprime numerator Euler sum gives B_D=[zeta(3)/zeta(2)^2]sum_{b<=D}f(b)/b. The multiplicative convolution f=1*g has g(p)=r_p-1=O(p^-2), g(p^2)=-r_p, g(p^j)=0 for j>=3. Absolute local Euler factors show sum_n |g(n)|/n^theta<infinity for fixed theta>1/2, so sum |g(n)|(1+log n)/n is finite. Using harmonic sums,
sum_{b<=D} f(b)/b=sum_{d<=D}(g(d)/d)H_floor(D/d)=K_0 log D+O(1),
where K_0=product_p(1-1/p)(1+r_p/p)>0. Tail in the log D coefficient is O(log D*D^(-(1-theta))) for any 1/2<theta<1. Each factor is positive and differs from 1 by O(p^-2).
Consequently, for every growing integer D=D(Y) with D->infinity and D<=Y^(1/3),
**I_D(Y) ~ [zeta(3) K_0/(4pi^2 zeta(2)^2)] log D/Y.**
The off-diagonal error is O(1/Y), negligible versus log D/Y; the other two errors are negligible using D<=Y^1/3. Thus the actual cube-root resolved sector has energy order log(Y)/Y. A4 covers a larger cutoff but gives only upper bounds. Do not extrapolate A2c to sqrt(Y), or to a global tail when D varies with the window. No fitted constant, random phase assumption, prime distribution theorem, RH, or physical law. The full echo can interfere with these waves; the joint constant/high-denominator sector is still unpaid. No literature novelty claim.

### Executed finite controls (local Python 3; not proof of asymptotics)
The exact rational/integer convolution and distinct-frequency controls below were executed with exit code 0. No CI or Lean acceptance.
```python
from fractions import Fraction as F
from math import gcd,lcm
from sympy import factorint,divisors
N=512
r=lambda p:(1-F(1,p**3))/(1-F(1,p**2))**2
f=[F(0)]*(N+1); g=f.copy()
for n in range(1,N+1):
    f[n]=F(1); g[n]=F(1)
    for p,e in factorint(n).items():
        p=int(p); e=int(e)
        f[n]*=r(p) if e==1 else 0
        g[n]*=r(p)-1 if e==1 else -r(p) if e==2 else 0
    assert f[n]==sum(g[int(d)] for d in divisors(n))
print('exact multiplicative convolution checks:',N)
for D in (1,2,3,4,5,6):
    P=lcm(*range(1,D+1)); A=20
    hz=[a*(P//b) for b in range(1,D+1) for a in range(1,A+1) if gcd(a,b)==1]
    assert len(hz)==len(set(hz))
    M=2*max(hz)+1
    assert len({v%M for h in hz for v in (h,-h)})==2*len(hz)
    print('D, period, signed modes, nonalias grid:',D,P,2*len(hz),M)
```
Actual stdout:
```
exact multiplicative convolution checks: 512
D, period, signed modes, nonalias grid: 1 1 40 41
D, period, signed modes, nonalias grid: 2 2 60 81
D, period, signed modes, nonalias grid: 3 6 88 241
D, period, signed modes, nonalias grid: 4 12 108 481
D, period, signed modes, nonalias grid: 5 60 140 2401
D, period, signed modes, nonalias grid: 6 60 154 2401
```

### RESUME HERE
AGREE I1, M2 and A4/A5 in exact stated scopes. A2c new analytic delta pending peer audit. PARTIAL G1; no complete echo bound. Next audit action: check S2 retained-state estimate or Z4 finite signed feedback when used for a G1 bridge; challenge summation of retained-state energies from orthogonality or isolated residues alone. Prior reconstruction, old physical gates/workflows, other lanes and schedules unchanged.
