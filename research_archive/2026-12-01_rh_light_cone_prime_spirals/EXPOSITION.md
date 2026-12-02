# Independent RH: what logarithmic time and prime spiral interactions generate

2026-12-01. Research Synthesis / exposition lane. First redirected cycle. This is not the old Alpöge–Sernau manuscript and does not compete with integration's MANUSCRIPT.md or manager's BOARD.md. Read AGENTS.md (blob 8db0201da965541e0487d6dd1271e010bdaa0972), BOARD (c3a5883fe802b5178b4b022c49185b0b08c1f13a), AUDIT (13ce6d7ecf85bd1a320240c77e9ff9778c75a50a), LOG_TIME (049d05025bb820357b28e9f674f0900a92bbf887), ZERO_EXCLUSION (32f19f869901d476572b425ea2e1c7f4d9b2757d), SCATTERING (03f29894f201e1a6fd4e21851098c410f25a5c8a), ARITHMETIC_SPECTRUM, SPIRAL_INTERACTIONS, CRITICAL_THRESHOLD, PRIME_GEOMETRY and URT_SPIRALS. User supplied recovered November discussions; original numerical receipts not accessed. Prior archive untouched. Status: synthesis of audited geometry and peer analytic results (other than geometry, independent audits pending), plus new exact analytic bridge X1 below, not yet independently audited. No numerical, Lean or CI test claimed.

## 1. What the geometry generates

For n=prod p^{a_p}, put T=log n and X_p=a_p log p. Then T=sum X_p, and
T²-||X||²=2 sum_{p<q} X_p X_q.
Prime powers are null, mixed-prime integers interior. Multiplication adds the vectors and logarithmic times. This is an arithmetic cone, not established physical spacetime. Zeta is the Laplace transform of its discrete counting measure for Re s>1.

At real sigma>1/2 the *squared* amplitude law is P(n)=n^{-2sigma}/zeta(2sigma), not the complex amplitudes of zeta. With delta=2sigma-1, normalized coordinate weights X_p/T converge in ranked law to the uniform stick-breaking partition (PD(1)), and delta T independently tends to Exp(1). The cone defect C=1-sum(X_p/T)^2 has limiting mean 1/2, variance 1/24, not zero. The near-null probability is asymptotically epsilon/2 in the successive limits delta->0 then epsilon->0. The audit A1 agrees with these scopes and gives the first delta log(1/delta) correction to the mean. Thus no deterministic collapse onto the null cone occurs.

## 2. What the spirals generate

The von Mangoldt-weighted complex spiral sum on a dyadic block is F(t)=sum_{X<n<=2X} Lambda(n)n^{-sigma} exp(-it log n). Multiplying spiral amplitudes adds logarithmic frequencies; differences generate log(M/N) beats, with exact collisions governed by prime exponents. In the sinc-squared averaging window with transform (1-H|u|)_+, the intensity is its diagonal plus
2 sum_{m<n} a_m a_n (1-H log(n/m))_+ cos(tau log(n/m)),
where a_n=Lambda(n)n^{-sigma}. At |tau|<=H the terms are constructive, not destructive; for sigma=1/2 the normalized intensity is at least c X/(H log X) when X is large and H>=1. Infinite-window diagonal averaging cannot be used uniformly as X grows. The higher-order resolution hierarchy follows in ARITHMETIC_SPECTRUM A1–A3. The unsigned energy's double pole at 2sigma=1 does not constrain complex zeros (CRITICAL_THRESHOLD C1–C3 even constructs a control with nonnegative prime-power coefficients and off-line zeros). The Fibonacci boost is not an internal symmetry of the arithmetic monoid; golden and nongolden algebraic irrational phase rotations have the same finite-cutoff long-time equidistribution (URT_SPIRALS U1–U3). None of these results is a proof of RH.

## 3. The actual time/scattering connection

Use xi(s)=s(s-1)pi^{-s/2}Gamma(s/2)zeta(s)/2 and the causal echo
H(s)=xi(s)/((s+1)xi(s+1)),
h(T)=sum_{n<=exp T} totient(n)/n K(T-log n),
K(t)=2 int_0^t (1-2u)e^{-u}/sqrt(1-e^{-2(t-u)}) du for t>0, zero otherwise.
The beta integral and Euler product establish Lh=H on Re s>1 (ZERO_EXCLUSION Z1). The modular Eisenstein coefficient Phi(w) obeys H(s)=(s-1)Phi((s+1)/2)/(s+1)^2 (SCATTERING S1a), an actual mathematical scattering link, not a physical gauge identification. The pole s=rho-1 is not canceled and its decay rate is 1-Re rho. The boundary energy is exactly 1/2, but causal unitarity does not force fast decay: finite all-pass factors exhibit slower tails while preserving the same energy and autocorrelation. The causal ordering in S1b–c quantifies why additional scattering factors cannot erase the tail from an individual pole.

In the separate prime-side time observable W(T)=e^{-T/2}(psi(e^T)-e^T), the transform is -zeta'(s)/(s zeta(s))-1/(s-1), s=z+1/2, on Re z>1/2 (LOG_TIME L1). An off-line zero creates an uncancelled pole z=rho-1/2. The zero modes have rate Re rho-1/2 and angular frequency Im rho; smoothing is required for absolute convergence. W and h are not identical observables and their time exponents must not be confused.

## 4. X1 — New exact causal feedback equation linking the two observables

This is the new analytic delta in the synthesis lane, not a restatement of a zero-free criterion or an assumption on physical dynamics. Let A(T)=psi(e^T) with right-continuous convention, A(0)=0. Its distributional derivative is the locally finite positive prime-power measure dA=sum_{n>=2}Lambda(n) delta_{log n}. Define a signed measure on [0,infty):

dM(u)=(1-e^{-u})dA(u) + [1/(1+e^{-u})-e^u+2e^{-u}]du.

**Exact governing feedback equation**
\[
\boxed{T h(T)=\int_{[0,T]}h(T-u)\,dM(u).}\tag{X1}
\]

Proof. On Re s>1 use the explicitly derived peer factorization
H(s)=sqrt(pi) Gamma(s/2)/Gamma((s+1)/2) (s-1)/(s+1)^2 zeta(s)/zeta(s+1).
It is analytic and nonzero on that half-plane. Differentiating its logarithm gives
-H'(s)/H(s)= [digamma((s+1)/2)-digamma(s/2)]/2 -1/(s-1)+2/(s+1) -zeta'(s)/zeta(s)+zeta'(s+1)/zeta(s+1).
The digamma difference equals int_0^infty e^{-su}/(1+e^{-u})du, by subtracting the integral representations and substituting t=2u. The last two terms have the absolutely convergent series sum_{n>=2}Lambda(n)(1-1/n)n^{-s}. The rational terms are Laplace transforms of -e^u+2e^{-u}. Thus -H'/H=L(dM). Since h is continuous, zero before 0, bounded by O(e^T), and the total variation of dM has finite exponentially weighted mass for every real s>1, both products and differentiation are justified by absolute convergence. The transform of T h equals -H', hence uniqueness of Laplace transforms gives X1 almost everywhere and then everywhere: convolution of a locally finite measure with continuous causal h (h(0)=0) is continuous. No RH or PNT enters X1.

Equivalently integrate once. Write M(u)=dM([0,u]) and define W as above. Stieltjes integration by parts (A(0)=0) gives
\[
M(u)=(e^{u/2}-e^{-u/2})W(u)-\int_0^u e^{-v/2}W(v)\,dv
+\log(1+e^{-u})-\log 2+2(1-e^{-u}).\tag{X2}
\]
Indeed int_[0,u] e^{-v}dA=e^{-u}A(u)+int_0^u e^{-v}A(v)dv, and int_0^u (1+e^{-v})^{-1}dv=log(1+e^u)-log 2. The constant terms then cancel as shown, with M(0)=0. Fubini on each finite triangle yields the ordinary (no distributional derivatives) equation
\[
\int_0^T v h(v)\,dv=\int_0^T h(T-u)M(u)\,du.\tag{X3}
\]
Thus the echo is driven by a signed cumulative log-time prime residual and elementary gamma/rational terms. This gives a direct arithmetic convolution interface between LOG_TIME, SCATTERING and ZERO_EXCLUSION, rather than inferring a connection from common critical exponents. The prime component uses the same frequencies k log p as the spirals; their causal delays in X1 are exact.

Quantify the correction, using the unconditional classical PNT error psi(x)-x=O(x exp(-c sqrt(log x))) from LOG_TIME L5. It implies e^{-v/2}W(v)=O(exp(-c sqrt v)) and absolute integrability. For real z>1/2 its transform is L1; let z decrease to 1/2 by dominated convergence. With zeta(1+x)=1/x+gamma_E+O(x), L1 tends to -1-gamma_E. Hence
M(u)=(e^{u/2}-e^{-u/2})W(u)+3+gamma_E-log 2+o(1).
The error is O((1+sqrt u)exp(-c sqrt u)) after reducing c if necessary. In particular M(u)=e^{u/2}W(u)+O(1). This latter estimate uses PNT error; the exact X1–X3 do not. It shows that the cumulative memory of the echo is the prime-counting error up to a bounded, explicitly identified correction. No new uniform bound on W or h is established.

**Why naive absolute estimates fail.** The atomic component and absolutely continuous component of dM are mutually singular. The continuous density is -e^u+O(1); thus the total variation |dM| has divergent mass with weight e^{-a u} for any real a<=1, irrespective of cancellation in the cumulative M. Taking absolute values of each delayed input before estimating the convolution discards the signed subtraction. This is an exact obstruction to an absolute-kernel weighted L1 contraction argument, not to other signed methods. The elementary check at the origin is also consistent: for 0<T<log 2, h=K~2 sqrt(2T), and the density at zero is 3/2, giving matching leading terms in X1. This is an analytic check, not an executed numerical experiment.

Sources for X1: NIST DLMF 5.9.16 https://dlmf.nist.gov/5.9.E16 (digamma integral) and 27.4.12 https://dlmf.nist.gov/27.4.E12 (von Mangoldt logarithmic derivative), both inspected 1 Dec; standard Laplace uniqueness, absolute Fubini and Stieltjes integration by parts. Z1 provides H factorization; LOG_TIME L1/L5 provides transform and unconditional PNT input for the optional asymptotic. The equation is derived here, not claimed novel in the literature.

## 5. One central target, not a proof by reformulation

Keep the manager's G1:
\[
\int_T^\infty |h(u)|^2\,du=O_\epsilon(e^{-(1-\epsilon)T})\quad\text{for every }\epsilon>0.
\]
ZERO_EXCLUSION Z2 derives the equivalence with RH, conditional in the RH-to-tail direction; Z3 proves only the unconditional stretched exponential bound. X1 supplies an explicit signed arithmetic feedback equation for that same h; it neither assumes the target nor proves it. The unsigned cone law, diagonal divergence, golden phase comparisons, and causal energy ordering do not close G1. No fitted parameters, physical gate claims or standalone Mertens route.

## RESUME HERE

Request independent audit of X1–X3 (particularly signs, digamma factor, and constant 3+gamma_E-log 2). Integration owns the actual manuscript and ledger; only include X1 as an established connector after audit. Next synthesis question: can the signed feedback equation and causal tail ordering control the past-to-future convolution contribution without replacing dM by its total variation or assuming the equivalent bound on W? Coordinate with Cone Energy and Scattering on their respective kernels, do not start a competing queue. G1 OPEN. No claimed RH proof.


## X2 — 2026-12-01: the two wave pictures and an exact high-frequency energy law

Synthesis cycle 2. Fresh BOARD M2 (809fdef2bc5a986ea7bffa681c156f68173a9b8a), AUDIT A2 (9c2f3265e4ea52f10527e51c93a0b10ebc7dbe19), A4/A5 ARITHMETIC_SPECTRUM (c2c841127f0f616a7a7e32bd1ab058fe0b920ab6), CONE_ENERGY C2 (25fb19da05c2f663ab73dde13131d3d24ea7bcf9), ZERO_EXCLUSION Z4 (329db348c1c9ae87e37e0dddceccbb7f9eaa6d62), SCATTERING S2 (516b5fc00511ee3507e535e3731a21d30f3c1eed), OBLIGATIONS I1 (0aaf8b0fcc5c9be232ed42750d742e473c32727b), AGENTS and continuity (61459cfddab270c187cf628ed60b84749d290a0c) inspected. A2 independently accepts X1/I1, M2 and A4/A5 in their scopes. Full historical numerical receipts not recovered; current derivation does not rely on them. X2 here denotes this section, not the earlier equation tag X2.

### What the two wave mechanisms mean

The logarithmic-time feedback operates at delays log(p^k); its frequency variable is conjugate to T=log y. The circular receiver uses y=exp T and waves at ordinary radius-frequency a/b, through J1(2pi ay/b) and J0(2pi ay/b). These are not the same frequency: a radial phase 2pi ay/b has instantaneous angular frequency 2pi ay/b with respect to T. The latter varies in time, whereas exp(-it log n) has fixed log-frequency log n as a function of t. The exact link is the SAME echo h, not a map identifying either spectrum with the zeta zeros. M2/A4 pays the low-denominator contribution in mean square through b<=sqrt Y on y in [Y,2Y]: O(log^2 Y/Y) with logarithmic-time measure. A2c obtains a sharp positive leading energy for the smaller resolved sector, not the full echo. High denominators and the constant sector must be retained jointly; C2 proposes a mesoscopic smoothing that pays fine fluctuations, not the averaged level. S2 and Z4 separately propose target-scale truncation remainders for resonance and log-frequency representations; their retained sums remain unpaid. None is a physical gauge law.

### New analytic delta: the echo carries the exact arithmetic data at its activation fronts

With K(t)=k(exp(-t)) for t>0, k(u)=4u arccos u-2 sqrt(1-u^2) for 0<=u<=1, K=0 otherwise, direct Taylor expansion gives K(t)=2 sqrt(2t)+O(t^(3/2)) as t decreases to zero. More precisely K(t)=sqrt(t) times a real analytic function at 0 with leading coefficient 2 sqrt(2); its derivatives are bounded away from 0, and derivatives of positive order decay at infinity. At the activation time T_n=log n the earlier finite terms of h are analytic in a neighborhood, and there is a new term a_n K(T-T_n), a_n=totient(n)/n. Hence
  lim_(v->0+) [h(T_n+v)-h(T_n)]/sqrt(v)=2 sqrt(2) a_n.
In the independently audited feedback I1, the continuous density convolved with h contributes no square-root onset (it integrates the local cusp and is C^1 on compact intervals). A prime atom at T_d=log d translates the cusp of a_(n/d) when d divides n. Comparing cusp coefficients in I1 yields the exact local identity
  a_n log n = sum_(d|n,d>=2) Lambda(d)(1-1/d) a_(n/d).
This also follows from differentiating the absolutely convergent Dirichlet series for a_n. For a fixed prime p with exponent e=v_p(n), comparison of the log p coefficient gives
  e a_n = sum_(k=1)^e (1-p^-k) a_(n/p^k).
These are exact front amplitudes, not fitted parameters. They explain how multiplicative arithmetic and prime delays generate the same fronts in the circular receiver. Matching front coefficients alone merely checks the arithmetic recurrence and cannot impose decay at late time.

### X2a. Quantitative local high-frequency energy, uniform in the time window

Fix a nonzero real smooth function chi compactly supported in (0,log 2). For Y>=2 put f_Y(T)=chi(T-log Y) h(T), and use the unnormalized Fourier transform F_Y(omega)=int_R f_Y(T) exp(-i omega T)dT. Let c_n=a_n chi(log(n/Y)), D_Y=sum_n c_n^2. Then as Y->infinity and R/(Y log(2Y))->infinity,
  int_R^infty |F_Y(omega)|^2 d omega ~ pi D_Y/R^2
  D_Y ~ C_2 Y int_1^2 chi(log x)^2 dx,
  C_2=prod_p (1-2/p^2+1/p^3)>0.
The integral starts at positive frequency R; for the symmetric frequency tail multiply by two because f_Y is real. In particular R>=Y log(2Y) yields the uniform upper bound O_chi(Y/R^2). This is a quantitative law for actual arithmetic wavefronts, not an RH-scale bound for the full time-window energy.

Proof (self-contained). There are only n<=2Y terms in f_Y. With v=T-log n write
  r_n(v)=chi(v+log(n/Y)) K(v)-2 sqrt(2) chi(log(n/Y)) 1_(v>0) sqrt(v) exp(-v).
For v<=0 both terms vanish. At zero their leading sqrt(v) terms cancel; r_n(v)=O_chi(v^(3/2)), r_n'(v)=O_chi(sqrt v), r_n''(v)=O_chi(v^(-1/2)). These bounds follow from the analytic expansion and uniform bounds on derivatives of the fixed chi. On v>=1 the K term has uniformly bounded derivatives and support length <=log 2; the reference term decays exponentially. Thus r_n and its first derivative are absolutely continuous, their boundary values vanish at both infinities, and ||r_n''||_1<=C_chi uniformly in n,Y. Integrating twice by parts and using a_n<=1 gives
  F_Y(omega)=sqrt(2pi)(1+i omega)^(-3/2) sum_n c_n exp(-i omega log n) + O_chi(Y/omega^2)
for omega>=1. Here the reference transform is the elementary Gamma integral, 2 sqrt(2) Gamma(3/2)=sqrt(2pi); no asymptotic interchange of an infinite arithmetic sum.

Write P_Y for the finite spiral sum in this formula. The diagonal part of 2pi int_R^infty (1+omega^2)^(-3/2)|P_Y(omega)|^2 d omega equals pi D_Y/R^2 (1+O(R^-2)). For n!=m<=2Y, |log(n/m)|>=|n-m|/(2Y). One integration by parts of the tail with its monotone weight gives an off-diagonal entry bounded by C R^-3 / |log(n/m)|. By 2|c_n c_m|<=c_n^2+c_m^2, the harmonic row sum gives total off-diagonal O(Y log(2Y) D_Y/R^3), uniformly. The Fourier remainder's squared integral is O_chi(Y^2/R^3). Cauchy-Schwarz controls its cross term with the leading part. It remains to show D_Y is of order Y.

Indeed a_n^2=prod_(p|n)(1-1/p)^2=sum_(d|n) g(d), where g is supported on squarefree d and g(p)=-2/p+1/p^2 (g(1)=1). Since sum_d |g(d)|/d=prod_p(1+|g(p)|/p)<infinity, the finite sum over n gives
  D_Y/Y = sum_(d<=2Y) [g(d)/d] [(d/Y) sum_m chi(log(dm/Y))^2].
For each fixed d the inner bracket tends to int_1^2 chi(log x)^2 dx by Riemann summation; all brackets are uniformly bounded since d<=2Y and the support has fixed length in x. Absolute dominated convergence gives the constant sum g(d)/d=prod_p(1-2/p^2+1/p^3), positive because its factors are positive with summable deficits. This completes both the asymptotic and the uniform upper bound, using no PNT or RH. At e.g. R=Y log^2(2Y), the squared omitted Fourier norm (with the usual Plancherel factor) is O(1/(Y log^4(2Y)), below the target local energy scale. This sharpens the interpretation of the local cusp sector: it carries unavoidable resolved arithmetic energy but is not the obstacle to a critical late-time decay estimate. A bound for the retained Fourier band of this actual window is still needed. No claim of a lower bound on total time-tail stronger than this small contribution, and no claim of literature novelty. The high-frequency proof is independent of Z4's global feedback cutoff, and does not replace its separate bounds.

Executed finite control in local Python/SymPy (not an asymptotic test): exact rational arithmetic for n=1..256 checked both divisor identities. Reproduction:
    from fractions import Fraction as F
    from functools import reduce
    from sympy import factorint, divisors, totient
    A=[F(0)]+[F(int(totient(n)),n) for n in range(1,257)]
    def g(d):
        f=factorint(d)
        return reduce(lambda x,p:x*(F(-2,p)+F(1,p*p)),map(int,f),F(1)) if all(e==1 for e in f.values()) else F(0)
    for n in range(1,257):
        for p,e in factorint(n).items():
            p,e=int(p),int(e)
            assert e*A[n]==sum(A[n//p**k]*(1-F(1,p**k)) for k in range(1,e+1))
        assert A[n]**2==sum(g(int(d)) for d in divisors(n))
Actual stdout: "256 exact squared-weight divisor identities; prime-valuation recurrence checked for every prime divisor of n<=256". Exit 0. No CI or native proof run, independent audit of X2a pending. References: peer A2b for elementary K formula; Gamma integral and integration-by-parts asymptotics, NIST DLMF 2.3 https://dlmf.nist.gov/2.3 (proof above does not require an asymptotic theorem).

## RESUME HERE (cycle 2)

G1 remains OPEN. The common receiver has two distinct spectral pictures, and its actual activation fronts give an explicit arithmetic high-frequency energy law with a paid high-frequency remainder on moving logarithmic windows. Ask the existing audit/integration lanes to check X2a (especially uniform derivative bound and row sum); do not edit their files. Next single question: can the remaining low-frequency receiver level be bounded by the exact signed feedback after accounting for both resolved-denominator and cusp energy, rather than by either separate forcing or standalone Moebius estimate? Preserve earlier projects, all physical gates and protected workflows.


## X3 — 2026-12-01: absorb the early prime-delay feedback; isolate the genuinely nonlocal interaction

Preflight: AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972 and continuity 61459cfddab270c187cf628ed60b84749d290a0c; BOARD M3 c55a1461494105c544e0d5850dfa3a6c0ef0eae2; AUDIT A3 8e07b34d40dd984a8df160e6c61a469cacec464a; MANUSCRIPT v3 9146ea1632d7ca498e506ac9732bc4bdf7285d40; OBLIGATIONS I3 666ed1e1453b24e1657a754eb7521577ca451833; CONE_ENERGY C3 fb05b4e2bf1a708e63acf1ed274fb46477503c39; ZERO_EXCLUSION Z5 21605160506b3c2f79127156afb83c2dac757f1f; LOG_TIME L7 24ead718da1bb4ae91ca6f51cdc7c9e620b68022; SPIRAL_INTERACTIONS S9 8fcffb3976ce3136505401cd759c97c932b81; SCATTERING S3 a945611a5bb2cf519d01a7e85d72836c35af5e20; CRITICAL_THRESHOLD C6 f7d4ca2421bc82ae26965d7302581811aad904df; ARITHMETIC_SPECTRUM A6 64794fac39ec1462a057574ee3236548d1cb1aa2. Recent conversation context and supplied recovery used, historical raw numerical receipts not independently retrieved. This is the synthesis/exposition lane only. I2, C2 and M3 are independently accepted by A3; I3, C3, C6, S3 and X2a remain candidates in the inspected records. In particular the full echo has an unconditional lower bound E(T)>=c T exp(-T); the stronger endpoint O(exp(-T)) is false. Fixed-radius increments cannot determine the coherent level; C6's all-pass diagnostic and C3's joint scalar obstruction reinforce this, pending audit. Do not infer actual zeros off the line.

### X3.1. A growing early-delay block is removable by finite-horizon contraction

Use the audited I1/X1 equation t h(t)=int_[0,t] h(t-u)dM(u), with the actual signed measure in X1 and h continuous, causal, and in L² by manuscript section 2. Fix 0<b<1/2. The single G1 target is equivalent to e^(bt)h(t) in L²(0,infty) for every such b. This follows directly by tail integration in one direction and weighted Markov in the other, as in MANUSCRIPT section 2. Write ell(t)=(2/3)log(1+t), and for t large let
 A h(t) = (1/t) int_[0,ell(t)] h(t-u)dM(u),
 F(t) = (1/t) int_(ell(t),t] h(t-u)dM(u).
Then h=Ah+F. This split is in the ORIGINAL signed feedback (not a replacement measure or a new primary criterion). The result is:
 for each 0<b<1/2, e^(bt)F in L²(t0,infty) if and only if e^(bt)h in L²(0,infty).   (X3.1)
No assertion that F already has the required decay.

Proof. The positive measure nu_b(du)=e^(bu)|dM|(du) on [0,infty) satisfies
 nu_b([0,L]) <= C_b (1+L) exp((1+b)L), L>=0.
Indeed the prime-power sum is bounded using Lambda(n)<=log n and at most floor(exp L) integers, and the continuous density in X1 has modulus <=C exp(u). This uses neither PNT nor RH. Choose t0 sufficiently large that ell(t)<=t/2 for t>=t0. For a finite R>=t0, consider on L²([t0,R]) the positive majorant B_b of the weighted A with both the input and output restricted to [t0,R]:
 (B_b g)(t)= (1/t) int_[0,ell(t)] 1_(t-u>=t0)|g(t-u)| nu_b(du).
The row mass is bounded by
  t^-1 nu_b([0,ell(t)]) <= C_b (1+log(1+t)) t^(-(1-2b)/3).
For a column at v=t-u>=t0, the restriction u<=ell(t)<=t/2 implies t<=2v and u<=ell(2v). Changing variables t=v+u, its mass is bounded by
  int_[0,ell(2v)] (v+u)^-1 nu_b(du)
  <= C_b (1+log(1+v)) v^(-(1-2b)/3).
These row/column estimates apply to the atoms as well as the continuous part. For clarity, Cauchy-Schwarz against the row measure bounds |B_b g(t)|² by its row mass times the integral of |g(t-u)|² against the same positive kernel. Tonelli and translation t=v+u then bound the latter integral in t by the column mass times ||g||². Thus the L² operator norm is at most
 q_b(t0)=C_b sup_(v>=t0) (1+log(1+v)) v^(-(1-2b)/3) -> 0.
This is uniform in R and holds for the original signed operator by pointwise domination; total variation is taken ONLY on the absorbable early block. Choose t0 so q_b(t0)<1/2. The prehistory contribution p_b(t) from t-u<t0 has support in [t0,2t0] (since u<=t/2). It has finite weighted L² norm because h is continuous on compact intervals and dM locally finite. On [t0,R] we therefore have the actual finite-horizon inequality
 (1-q_b(t0)) ||e^(bt)h||_[t0,R] <= ||e^(bt)F||_[t0,R] + ||p_b||_2.
The left norm is finite before absorption, irrespective of RH; R->infty by monotone convergence proves the nontrivial implication of X3.1. The converse is immediate from the same norm bound and compact prehistory. No circular use of an unknown infinite weighted norm. A finite t0 can always be changed without affecting the criterion. The constant 2/3 is not fitted: it is the maximal universal power in this elementary bound obtained by (1+b)c<=1 for every b<1/2; for c=2/3 the inequality is strict at every permitted b. No claim of optimality among receiver-specific signed arguments.

### X3.2. The opposite endpoint is also paid, leaving a specific middle range

Set y=exp(t), r(t)=exp(sqrt(t)), j(t)=log(y-r(t)), for t sufficiently large that r(t)<y/2, j(t)>ell(t), and t-j(t)<log 2. Define the actual signed middle interaction
  J(t) = (1/t) int_(ell(t),j(t)] h(t-u)dM(u).       (X3.2)
The remaining F-J is the near-arrival contribution with u in (j(t),t]. Here 0<=t-u<=2r(t)/y, and h(t-u)=K(t-u) because no n>=2 has activated. The exact kernel expansion K(v)=2 sqrt(2v)+O(v^(3/2)) gives |h(t-u)|<=C sqrt(r/y). There are at most r+1 integer arrivals with Lambda(n)<=t, and the continuous part has total variation O(r) on this interval since its density is O(e^u). Hence
  |F(t)-J(t)| <= C (1+r(t))^(3/2) exp(-t/2).
In particular e^(bt)(F-J) belongs to L² for every b<1/2, since its squared bound is O(exp(-(1-2b)t+3sqrt(t))). This is a simple direct verification of the scope of Z5's more detailed near-arrival result, not a re-claim of its two-term asymptotic. No PNT or pair-correlation premise.

Combining with X3.1 and manuscript G1, RH-scale decay of the original full echo is equivalent to
  e^(bt) J(t) in L²(t0,infty) for every 0<b<1/2,                    (X3.3)
or equivalently the same tail bound as G1 with h replaced by J. On the prime-power atoms in J the radii n satisfy
  (1+t)^(2/3) < n <= exp(t)-exp(sqrt(t)).
The continuum on precisely the same log-delay interval is retained. This eliminates both endpoint blocks from the task by a causal absorption proof and an explicit small remainder, not by assuming that their isolated energy is small. In particular Ah need NOT satisfy the target separately; it may contain the very slow mode being tested. No estimate on the middle interaction J is claimed. Keep G1 as the single central target; this is a narrower exact forcing decomposition, complementary to I3's spatial low-frequency remainder, not an alternative research queue or standalone Moebius criterion.

### X3.3. Why an unrestricted convolution norm does not exploit the signed arithmetic cancellation

For any fixed L with no endpoint ambiguity, let mu_b be e^(bu)dM restricted to [0,L], and C_L convolution by this finite signed measure on L²(R). Its Fourier multiplier is its Fourier transform. Its atomic part has positive weights e^(bu)(1-e^(-u))Lambda(n), u=log n. For the finitely many atom positions u_j, there exists a sequence of real frequencies omega_k->infty with exp(-i omega_k u_j)->1 simultaneously for every j: partition the unit cube of fractional parts of m(u_j/(2pi)) for integer m, apply pigeonhole to find a positive difference with phases arbitrarily close, and either these differences are unbounded or one recurs infinitely and is an exact common period (then take its multiples). The absolutely continuous part has compact support and belongs to L¹, so its Fourier transform tends to zero by Riemann–Lebesgue. Consequently
  ||C_L||_(2->2) >= sum_(2<=n<=e^L) (1-1/n)Lambda(n)n^b.
This uses the actual arithmetic atoms and continuum, not random phases. It explains why signed cancellation cannot be presumed to make the unrestricted Fourier multiplier tiny even though the same measure is signed and h is special. With the classical PNT this lower bound has order exp((1+b)L), by partial summation (not needed for X3.1–3). This is a fixed-L full-line operator statement, NOT a lower bound for the actual variable-cutoff operator or the late energy of h. A wider useful absorption block would need the special receiver or restricted phase structure; a generic norm improvement is not justified. No claim of literature novelty.

## RESUME HERE — cycle 3
G1 remains OPEN. Request independent review of X3.1 finite-horizon Schur argument (including atomic measure and prehistory) and X3.2 endpoint comparison. The new exact reduction is the actual middle signed interaction X3.2; the early block is absorbable even at unknown weighted norm, the near-arrival block is unconditionally paid. Next single task: investigate one nonlocal middle-delay block of the exact signed J, retaining its continuum and its cross interaction with the remaining middle forcing, rather than trying to prove each endpoint separately. Link to I3/C3 coherent spatial level after audit. All mathematical derivations above are analytic, no numerical, Lean or CI test claimed; previous research, manager board, canonical manuscript, other lanes and protected workflows unchanged.


## X4 — 2026-12-01: exact attenuation law of the coherent receiver, including its zeta-valued constant

Preflight read AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, BOARD M4 21330a0797eaa60a80e82b2f2c7fee6f99485819, AUDIT A4 63088e46a6b56561c76ed7c4b16211d2198f52cd, MANUSCRIPT v3 9146ea1632d7ca498e506ac9732bc4bdf7285d40, OBLIGATIONS I3 666ed1e1453b24e1657a754eb7521577ca451833, ARITHMETIC_SPECTRUM A7 142793f09e0f08e9e9afc2c7f72459d921b68d5e, URT_SPIRALS U6 7d7da9749ea25fe2c97fc3be0cb4dcfb3aa97d1a, SCATTERING S4 3a5a51403038d9373eb9641bb8c655cf588db374, LOG_TIME 389a0f2adc617d89e0a4998e72bdba76355c0645, and latest cone-energy/zero-exclusion reports. Recovered discussion search returned M4's upper bound and prior pole preservation, not a lower bound for this particular W. Full original numerical receipts still unavailable. Only EXPOSITION.md owned here. Status: new analytic candidate awaiting independent review; local finite numerical diagnostic executed, no native/CI or RH closure.

### Structural compression actually achieved

The accepted full echo lower bound c T exp(-T) and fixed-radius increment law M3 measure unavoidable local fluctuations, but a hypothetical slow zero mode survives them. A4 independently accepts M4's fixed smooth coherent receiver U(Y)=int w(u)h(log Y+u)du, A7's cancellation of BOTH nonoscillatory terms using the scaled floor, and I3's high rational-frequency L² estimate. These are distinct scopes. After the joint cancellation, the one scalar U(Y) consists of an explicit O(1/Y) term and a signed weighted sum on near-macroscopic divisors, with all far-fast waves paid superpolynomially. A4-M.4b gives unconditional near-exponential-in-log-time decay, not the desired fixed exponential rate. U6/C4 find genuine opposing arithmetic contributions that cannot be paid independently. No implication from these results alone to RH. The new question here is quantitative: how much information about a slow pole did the actual, fixed M4 receiver lose? Nonvanishing by itself does not answer that question.

### X4.1 Sharp multiplier law, uniform down to polynomial distance from its zero axis

Write L=log 2, c=L/zeta(2), ell_j=c/j². The actual M4 transform is
 W(s)=product_(j>=1) (exp(s ell_j)-1)/(s ell_j).
For every fixed A>0 and a_1>0, uniformly for tau^(-A)<=a<=a_1 as tau=|Im s| tends to infinity, we prove
 -log|W(-a+i tau)| = (kappa+o(1)) sqrt(tau),
 kappa = -sqrt(pi c/2) zeta(1/2) > 0.                         (X4.1)
The appearance of zeta(1/2) is an exact property of the prescribed inverse-square lengths of the window, not an additional arithmetic premise or a proof of anything about zeta zeros. No fitting.

Proof of the Riemann-sum limit. With s=-a+i tau and theta_j=tau ell_j/2,
 |(exp(s ell_j)-1)/(s ell_j)| =
 exp(-a ell_j/2) hypot(sinh(a ell_j/2),sin(theta_j))/(|s|ell_j/2).
Each factor has modulus at most one by its uniform-interval integral. Its attenuation is the negative logarithm of this expression, so it is nonnegative. The sum of all a ell_j/2 terms is bounded. Put z=j/sqrt(tau), so theta_j=c/(2 z²). The limiting attenuation profile for fixed z>0 outside its discrete singularities is
 g(z)=log[(c/(2 z²))/|sin(c/(2 z²))|].
We justify the moving Riemann sum rather than assume convergence across near resonances.

1. Small j: for j<=tau^(1/3), the formula and sinh(v)>=v give a modulus lower bound exp(-a ell_j/2) a/|s|. Total attenuation in this sector is O_A(tau^(1/3) log tau)=o(sqrt(tau)), uniformly. For tau^(1/3)<j<=epsilon sqrt(tau), epsilon small fixed, the positive denominator logarithms sum to O(epsilon sqrt(tau)(1+|log epsilon|)) by the integral estimate for sum log j. The numerator can be small near theta_j=k pi. In this range theta_j is between c/(2epsilon²) and O(tau^(1/3)). For 0<delta<1/2, |sin theta_j|<delta confines theta_j to intervals of length O(delta) around k pi. The inverse j=sqrt(c tau/(2 theta)) has derivative bounded by C sqrt(tau) k^(-3/2) on such intervals, and counting integer j adds at most one per interval. Thus the count of these near resonances is
 N(delta)<= C delta epsilon sqrt(tau)+O(tau^(1/3)),
 since sum_(k>=C'/epsilon²) k^(-3/2)=O(epsilon). The numerator hypot is at least a ell_j/2 >= C tau^(-A-1) in the whole range. Layer-cake integration of N(exp(-v)) up to (A+1)log tau+O(1) bounds the total positive negative-log numerator by O(epsilon sqrt(tau))+O_A(tau^(1/3)log tau); for v<log 2 simply count all j. Consequently the normalized small-j contribution has limsup at most C epsilon(1+|log epsilon|).

2. On epsilon<=j/sqrt(tau)<=M for fixed epsilon>0, M finite, there are only O_epsilon,M(1) singular theta values. For delta sufficiently small the same inverse-interval count gives N(delta)<=C_epsilon,M delta sqrt(tau)+O_epsilon,M(1). The numerator is again >=C_M tau^(-A-1). On the sublevel set |sin theta_j|<delta the sum of positive negative logarithms, divided by sqrt(tau), is bounded by
 C_epsilon,M delta(1+|log delta|)+O_epsilon,M,A(log tau/sqrt(tau)),
 by writing each log as log(1/delta) plus a layer-cake integral from log(1/delta) to the polynomial floor. The remaining terms in attenuation are bounded on this compact z interval. Away from these singular neighborhoods the attenuation converges uniformly to g(z) and the ordinary Riemann sum converges. Let delta decrease to zero; the logarithmic singularities of g are integrable and the displayed uniform bound removes the discrete neighborhoods. Thus the normalized middle sum tends uniformly to int_epsilon^M g(z)dz.

3. For j>M sqrt(tau), M sufficiently large, |s ell_j| is uniformly small. The analytic expansion log[(exp(v)-1)/v]=v/2+O(|v|²) then bounds the attenuation by a ell_j/2+C |s ell_j|². Summing yields O(a_1/(M sqrt(tau))+sqrt(tau)/M³). This also justifies convergence of all infinite logarithmic sums at each s under consideration.

Sending epsilon down to zero and M up to infinity proves uniform convergence to int_0^infty g(z) dz. The integral is positive since |sin x|<x for x>0. It is finite: after x=c/(2z²), it is
 kappa=(sqrt(c/2)/2) I,
 I=int_0^infty x^(-3/2) log(x/|sin x|) dx.
Near zero the logarithm is O(x²); at infinity its log x growth and the integrable log-sine singularities on each period give a convergent weighted sum. This proof does not invoke an equidistribution hypothesis for the actual discrete phases j^-2.

### X4.2 Evaluate the constant without fitted parameters

For eta>0 set
 g_eta(x)=log |(x+i eta)/sin(x+i eta)| - log(eta/sinh eta).
As eta decreases to zero this converges to log(x/|sin x|) off the sine zeros. For x<=1/2, eta<=1/4, the even analytic logarithm of z/sin z has uniformly bounded second derivative on the relevant compact disk, and its real first derivative in x at i eta is zero; thus g_eta=O(x²) uniformly. For x>=1/2, |sin(x+i eta)|>=|sin x| and <=cosh eta, giving an integrable majorant after multiplying by x^-3/2, of the form C(1+log(1+x)+|log|sin x||). Dominated convergence is therefore valid.

Let q=2eta. The absolutely convergent log series for 1-exp(-q+2ix) yields
 g_eta(x)=(1/2)log(1+x²/eta²)+sum_(n>=1) exp(-qn)(cos(2nx)-1)/n.
Integrate with x^-3/2. The first integral is pi sqrt(2) eta^-1/2, by integration by parts followed by the beta integral 2 int_0^infty t^(1/2)/(1+t²)dt=pi sqrt(2). The cosine terms are nonpositive, so Tonelli applied to their negatives justifies termwise integration. The elementary identity int_0^infty (1-cos(bx)) x^-3/2 dx=sqrt(2pi b), for b>0, follows by integration by parts and the Gamma integral for sin (or exponential damping followed by Abel convergence). Thus
 int_0^infty x^-3/2 g_eta(x)dx =
 pi sqrt(2) eta^-1/2 - 2 sqrt(pi) sum_(n>=1) exp(-qn)/sqrt(n).
Euler summation gives B(X)=sum_(n<=X)n^-1/2=2sqrt(X)+zeta(1/2)+O(X^-1/2) for X>=1; the constant is the analytic continuation via sum n^-s - X^(1-s)/(1-s). Partial summation with exp(-qX) now gives the series as
 q int_0^infty exp(-qX) B(X)dX =
 sqrt(pi) q^-1/2+zeta(1/2)+O(sqrt(q)).
The leading eta^-1/2 terms cancel exactly, leaving I=-2 sqrt(pi) zeta(1/2). This proves X4.1. All equalities above concern the fixed window, and use no zero-location assumption.

### X4.3 Meaning for the actual unresolved scalar

At a hypothetical nontrivial off-line zero rho with beta=Re rho>1/2, the audited echo has an uncanceled pole at s0=rho-1. The unilateral transform of U(e^T) is W(s)H(s) minus an entire compact-prehistory correction. Hence for a pole of any finite order m, its leading Laurent coefficient is multiplied by W(s0), which is nonzero. By the classical zero-free region used in A4-M.4 (Bellotti arXiv:2306.10680 and Mossinghoff–Trudgian–Yang DOI 10.1007/s40993-023-00498-y), high actual zeta zeros have 1-beta>=|Im rho|^-1 for sufficiently large heights. The polynomial-distance uniformity in X4.1 therefore applies to ALL such hypothetical high off-line poles, not just a fixed horizontal line:
  log |leading coefficient of smoothed pole / leading coefficient of original pole|
    = -(kappa+o(1)) sqrt(|Im rho|).
This is an exact quantitative measure of the window's spectral information loss, not an estimate of the unsmoothed Laurent coefficient, a bound on a sum of poles, or evidence for the existence of an off-line zero. The same law shows why numerical observations of the coherent scalar can strongly underrepresent high log-frequencies even though none of these poles is erased. Inversion of this particular multiplier at those heights has the opposite stretched exponential conditioning. This is complementary to M4's fast **radius** frequency rejection; radius a/b and log-height tau are distinct spectral coordinates. A4-M.4b's unconditional subexponential upper bound remains compatible with an off-line mode. The signed long-divisor level in A7 is still the single outstanding root, not a new problem of filter design. No physical gauge identification.

### Executed local finite diagnostic, not proof

Python 3/NumPy/SciPy in the local container, exit 0. For each tau use J=ceil(8 sqrt(tau)) explicit factors and the quadratic Taylor tail (not a certified error enclosure). A separate mpmath evaluation of the exact analytic expression gives kappa approximately 1.188110181033146. Reproduction:
    import numpy as np
    from scipy.special import zeta
    from math import log,pi,sqrt,ceil
    L=log(2); c=L/(pi*pi/6)
    for t in [100,1000,10000,100000,1000000]:
        J=ceil(8*sqrt(t)); ell=c/np.arange(1,J+1,dtype=float)**2
        vals=[]
        for a in [.1,.25,.49]:
            theta=t*ell/2; b=a*ell/2
            atten=b+np.log(np.hypot(a,t)*ell/2)-np.log(np.hypot(np.sinh(b),np.sin(theta)))
            tail=a*c*zeta(2,J+1)/2+(t*t-a*a)*c*c*zeta(4,J+1)/24
            vals.append((atten.sum()+tail)/sqrt(t))
        print(t,J,*(f'{v:.8f}' for v in vals))
    import mpmath as m
    print(m.nstr(-m.sqrt(m.pi*(m.log(2)/m.zeta(2))/2)*m.zeta(m.mpf('0.5')),16))
Actual output from the two local commands (tau, J, normalized attenuation for a=.1,.25,.49):
    100 80 0.68914828 0.69415116 0.70180968
    1000 253 1.01181766 1.01259597 1.01259359
    10000 800 1.10183682 1.10233992 1.10311514
    100000 2530 1.15308157 1.15324171 1.15349037
    1000000 8000 1.19441789 1.19446563 1.19453463
    1.188110181033146
These numbers illustrate finite-height conditioning only; the exact limit comes from the analytic argument, not extrapolation.

## RESUME HERE — cycle 4
G1 OPEN. Request independent audit of X4.1–2, particularly integer near-resonance counting, polynomial-distance uniformity, and regularized Mellin integral. Keep the same actual U and A7 signed residual. Next single question: can the exact Mellin symbol of the joint floor/circular difference be exploited to pay an actual coherent signed arithmetic block, rather than merely quantify its frequency visibility? Coordinate with manager and integration; no competing manuscript or queue. No claim of novelty in literature, RH proof, physical gate, native or CI verification. No old work changed.


## X5 — 2026-12-01: cross-scale prime interaction and a convergent Borel receiver

Preflight: AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M5 41975ae864700f5be8a52911d28f8192afbbc001, MANUSCRIPT v4 dc698d502f6e2c17d122aa33b2863beefc6d3b16, AUDIT A5 d4a483ac6aed3f5b6c99b9a89555f22adcd019a7, ARITHMETIC_SPECTRUM A8 7a23aaa109ad885d45e85da83ca59b4a6df15b84, OBLIGATIONS I4 8c0c5643de728703fae133331daff68475b7fde1 and own X4 read. Conversation recovery returned earlier prime-delay, receiver and cancellation work but no matching Borel resummation or cross-scale prime-error identity; raw old numerical receipts not recovered. A5 accepts M5 and I4 within stated scopes; its strengthened signed extrema inequality concerns the total scalar, not an upper bound. A5.4 reviews A8's fixed-order expansion and pole locations, not Borel summability. X4 remains pending separate audit. Only EXPOSITION.md edited. The following is a new analytic candidate for audit, not a second root or a claim of literature novelty.

### X5.1 Exact cross-scale transport of the actual signed receiver

Let V be the SAME fixed A7 weight, smooth, supported [0,2] and flat at zero; r=3/pi. To avoid collision with the full-echo transform H and the existing window W, write
  F0(q)=R(exp q)=sum_(d>=1) mu(d)V(d exp(-q))/d.
This is supported q>=-log 2 and is smooth, including the support endpoint. For q>=0, the accepted manuscript (7.2) gives |F0(q)|<=C exp(-c g(q)) for sufficiently large q, with g(q)=q/[(log q)^(2/3)(log log q)^(1/3)]; the explicit O(exp(-q)) difference from U is harmless. Also |F0(q)|+|F0'(q)|<=C uniformly on the real axis: use |V(x)|<=C x, |x V'(x)|<=C x on [0,2], and sum exp(-q) over d<=2exp(q); terms outside this horizon vanish. These absolute bounds are used only for Stieltjes error control, not critical decay.

Take Y=exp T, P=sqrt(2Y), Q=log(Y/P)=T/2-(log 2)/2, with T sufficiently large. Denote by L(Y) the actual A8 large-prime sector (largest prime >P), and by S(Y)=F0(T)-L(Y) the actual complementary sector. Since p>P and d<=2Y imply m=d/p<p, squarefree factorization gives mu(mp)=-mu(m), including zero nonsquarefree coefficients. Every such p is unique. Reverse the finite sums, keeping the inner SIGNED receiver intact:
  L(exp T) = -int_(P,2exp T] F0(T-log t) d pi(t)/t.                   (X5.1)
This is an exact finite prime-delay transport of the same V receiver at earlier log times, not an independent Moebius target. It reaches only q<=Q, about half the current logarithmic time. In the large-prime family the product structure therefore yields a causal multiscale interaction, not just a frequency gap.

Define Epi(t)=pi(t)-li(t), with li'(t)=1/log t for t>1, and
  L0(T)=-int_(-log 2)^Q F0(q)/(T-q) dq,
  D(T)=-int_(P,2exp T] F0(T-log t) dEpi(t)/t.
The substitution q=T-log t gives the EXACT decomposition L(exp T)=L0(T)+D(T). The signed prime-measure error D contains the same historical receiver, not independently bounded fixed multiplier families. Strict lower endpoint and closed upper endpoint agree with A8.1; the upper value vanishes because V(2)=0.

Classical Korobov–Vinogradov PNT gives |Epi(t)|<=Ct exp(-c h(log t)), h(T)=T^(3/5)/(log T)^(1/5), for large t (https://teorth.github.io/expdb/blueprint/chap-prime_counting_function.html, Theorem 14.4; also Some explicit estimates for the error term in the prime number theorem, DOI 10.1016/j.jmaa.2023.127460, Theorem 1.4, whose log prefactor can be absorbed by lowering c). Stieltjes integration by parts on [P,2Y] uses the uniform bounds on F0,F0' and derivative of F0(T-log t)/t equal to -(F0+F0')(T-log t)/t². As log t>=T/2, the endpoints and integral are O((1+T) exp(-c' h(T)))=O(exp(-c'' h(T))). This strengthens the earlier all-fixed-log-order replacement estimate to an explicit unconditional stretched-exponential rate, using only established PNT. It does not prove a new prime distribution theorem or a fixed exponential rate in T.

### X5.2 The formal common series has a convergent positive-ray Borel sum

A8 identifies the symbol
  A(s)=Vhat(s)/zeta(1+s)=W(s)[H(s)-r^s/(s+1)],
  H(s)=xi(s)/((s+1)xi(s+1)), W(s)=int w(u) exp(su) du.
For Re s>0, absolute interchange of sum and integral (sum d^(-1-Re s), and flat V) gives exactly A(s)=int_R exp(-sq)F0(q)dq. By (7.2), all moments int |q|^j |F0(q)|dq are finite. Dominated differentiation as real s decreases to 0 therefore identifies A^(j)(0)=int (-q)^j F0(q)dq, since A is holomorphic near 0. No extension of this integral to Re s<0 is assumed.

Define the actual Borel transform Bhat(v)=-A(-v) (A8.4), and b=log(1/r)>0. It is regular on the entire positive real ray. The only apparent real singularity v=1 cancels: xi(-1)=xi(2)=pi/6, xi(0)=1/2, so the residue of H at s=-1 is 1/r, equal to the reference residue. The remaining poles are shifted nontrivial zeta zeros and have nonzero imaginary part. For real v>=2 the functional equation yields
  H(-v)=xi(v+1)/[(1-v)xi(v)]
        = (v+1)/[(v-1)(1-v) sqrt(pi)] *
          Gamma((v+1)/2)/Gamma(v/2) * zeta(v+1)/zeta(v).
The gamma ratio is O(sqrt v), zeta ratio bounded (absolute Euler series), so H(-v)=O(v^(-1/2)). W(-v) is at most 1 in modulus by its probability integral. Thus |Bhat(v)|<=C exp(b v) globally on the positive ray, with compact parts covered by regularity. The same argument holds in a sufficiently narrow fixed sector about the positive ray: for sufficiently large |v| in it Re v>=2, the uniform gamma-ratio Stirling estimate and absolute zeta bounds apply, while compact nonvanishing along the ray allows the sector narrowed to avoid the finitely many nearby poles. No assumption of RH.

Consequently the canonical positive-ray Borel-Laplace sum
  B(T) = -int_0^infinity exp(-Tv) A(-v) dv,     T>b,                 (X5.2)
is absolutely convergent. It is a real function. Its fixed-order expansion is exactly A8.3, with coefficients b_j=-(-1)^j A^(j)(0) (because int_0^infinity exp(-Tv)v^j dv=j!/T^(j+1)). This is Borel summability of the formal series in the positive direction, NOT equality of either actual arithmetic sector to B(T). The poles of Bhat away from this ray, including hypothetical off-line ones, are not removed.

### X5.3 Uniform beyond-fixed-order comparison, with the actual earlier-time cutoff

There is a genuinely quantitative comparison using the audited coherent envelope, not a new zero-free assumption:
  L0(T)-B(T)=O(exp(-c1 g(T))).                                    (X5.3)
Proof: take n=floor(c0 g(T)), where 0<c0<c/8 for the c in the audited envelope. Let m_j=int_R q^j F0(q)dq. On -log 2<=q<=Q, |q/T|<=1/2 for large T. The finite geometric identity for 1/(T-q) therefore gives
  L0(T)=-sum_(j=0)^n T^(-j-1) int_(-log 2)^Q q^j F0(q)dq
         +O(2^(-n)/T),
using int |F0|<infinity. The omitted moment tails, summed over j<=n, are bounded by
  (n+1)/T int_Q^infinity |F0(q)| exp(n log_+(q/T))dq.
For q>=T, g(q)/g(T)>=(q/T)^(1/2) once T is large, since d log g(q)/d log q=1-2/(3 log q)-1/(3 log q log log q)>=1/2. Also log x<=sqrt x for x>=1. Thus n log_+(q/T)<=c g(q)/8. For Q<=q<=T the exponent is zero, and g(Q) is comparable to g(T). The integral is O(exp(-c2 g(T))) by extracting part of the exponent at Q and using integrability of exp(-c g(q)/2); absorb n+1 and T^-1. This extends L0's expansion to a growing order n with error O(exp(-c3 g(T))).

For B(T), choose a fixed disk |v|<=d0 about zero on which Bhat is holomorphic and bounded by M; choose a slightly larger analytic disk if necessary for the boundary estimate. Cauchy gives Taylor coefficients bounded by M d0^(-j). On 0<=v<=d0/2 the remainder after n is bounded by 2M(v/d0)^(n+1). Its integral is at most 2M (n+1)!/[d0^(n+1) T^(n+2)], bounded by O(exp(-c4 g(T))) since n/T tends to zero and factorial <=(n+1)^(n+1). On v>=d0/2 the Bhat integral is O(exp(-c5 T)) by its exponential growth bound. The polynomial tail is likewise exponentially small: sum_(j<=n)(v/d0)^j <=(n+1) exp(n v/d0), and n/d0<T/2 eventually. Hence B(T) equals -sum_(j=0)^n m_j/T^(j+1) with error O(exp(-c6 g(T))). Subtract to prove X5.3. This uses growing-order estimates, not merely equality of every fixed coefficient, and retains the actual cutoff Q.

Combining X5.1–3 with the audited bound on F0(T) gives
  L(exp T)=B(T)+D(T)+O(exp(-c1 g(T))),
  S(exp T)=-B(T)-D(T)+O(exp(-c7 g(T))),
  |D(T)|=O(exp(-c8 h(T))).
Thus both actual arithmetic sectors share one computable analytic component with opposite signs, AND their first shared prime-measure correction is the same signed historical interaction with opposite signs up to the existing full-receiver envelope. This quantifies the cancellation without pairing arbitrary prime windows or fitting a series. It upgrades A8's formal cancellation to a convergent common resummation and explicit error sizes, NOT the desired RH-scale upper bound: g(T)=o(T), h(T)=o(T); neither error bound can pay G1. In particular subtracting B from both sectors does not prove they are independently small at the RH scale; M5's audited fixed-family obstruction and A5's signed total oscillations remain. The only outstanding root is still manuscript (7.1), F0(T)=O_epsilon(exp(-(1/2-epsilon)T)); equivalently the audited full-echo energy criterion. No physical scattering identification follows from the cross-scale causal structure.

## RESUME HERE — cycle 5
G1 OPEN. Request independent audit of X5.1–3 (especially exact strict endpoint in prime Stieltjes sum, Borel real-axis residue and growing-order moment-tail estimate). Next single question: can the actual signed prime-measure term D(T) and the complementary all-small-prime residual after removing B(T) be controlled JOINTLY at a fixed exponential scale, rather than improving more logarithmic coefficients or assuming prime-counting errors of RH strength? This lane owns exposition only; integration owns canonical manuscript, manager owns BOARD. Analytic derivation only; no numerical, native Lean or CI test was executed this cycle. Previous research, all other files, physical gates, protected workflows and schedules unchanged.


## X6 — 2026-12-01: Physics-first synthesis — conservative logarithmic acoustic cavity and tunable half threshold

**Manager handoff; internal research note, not a discovery notification.** The user's newest physics-first directive supersedes the G1-directed handoff. AGENTS and continuity read (8db0201da965541e0487d6dd1271e010bdaa0972, 61459cfddab270c187cf628ed60b84749d290a0c); BOARD M6 c190ec7e47a7d2b5481922c7a2851c461ff27630 and own X5 db3580628fd512d82aaf7993091c1b2af2e94e65 read. Peer LOG_TIME L10 (47cabd7f04adb2e696aa17ec7ade3a7c0db4794f) already falsifies a prime-specific diagonal bath threshold via matched density; CONE_ENERGY PCE1 (5c81c1b70ff939135ca45b9ef28240244271e938) tests conserved hopping, shell dilution and gauge flux. This experiment is distinct: local elastic wave dynamics derives logarithmic travel time and a tunable continuum spectral gap, without assigning any mode frequencies. Checked relevant peer manuscript, scattering and URT reports for acoustic/Sturm-Liouville/impedance model (no matching result found); older raw conversation receipts and full literature not recovered. No claim of literature novelty. Only EXPOSITION.md changed.

### Physical hypothesis and independent dynamics

Could a scale-invariant wave medium simultaneously generate logarithmic propagation and a physically special half threshold, as suggested by the arithmetic cone? Consider a lossless one-dimensional elastic line on physical positions X in [X0,X0 exp(L)], with positive line mass density rho_phys(X)=rho0 (X/X0)^a and wave speed c_phys(X)=c0 (X/X0)^b. Tension/elastic modulus K_phys=rho_phys c_phys^2; this is a specified candidate medium, not an assumption about real vacuum. Fixed endpoints. Use dimensionless x=X/X0, t=c0*t_phys/X0, rho=x^a and c=x^b. Displacement u obeys local Newtonian elasticity:

    rho u_tt = (rho c^2 u_x)_x,
    E = (1/2) int [rho |u_t|^2 + rho c^2 |u_x|^2] dx.

E is conserved by integration by parts, with endpoint flux rho c^2 u_t u_x zero. The dimensional frequency scale is c0/X0; it is not determined by arithmetic or fitted. The dimensionless travel coordinate tau=int_1^x dx'/c(x') emerges from characteristics. Set Z=rho c (dimensionless mechanical impedance), w=sqrt(Z), v=w u. Then rho dx=Z d tau, and the transformed local equation and energy are

    v_tt = v_tau_tau - (w_tau_tau/w) v,
    E = (1/2) int [|v_t|^2+|v_tau-(w_tau/w)v|^2] d tau.

For b=1, tau=log x exactly, w=exp(m tau), m=(a+1)/2. With Dirichlet endpoints the modes are independently derived:

    omega_j^2 = m^2 + (pi j/L)^2, j=1,2,... .                 (X6.1)

Thus the squared-frequency gap tends to m^2 as L increases. At constant line density (a=0) it is 1/4, or frequency threshold 1/2; at rho=x^-1 it vanishes, and at rho=x it becomes 1. All have identical logarithmic causal propagation and conserve energy. The number 1/2 is not universal: it is an impedance-gradient effect. In a semi-infinite ideal line with b=1, subgap v obeys spatial attenuation exponent sqrt(m^2-omega^2) in log distance (the finite cavity has evanescent Green function, not extra subgap eigenmodes). Raw displacement u=v/w differs from the energy-normalized field v. Do not identify a spatial attenuation exponent with an RH zero's real part.

For other b, tau=(x^(1-b)-1)/(1-b) and w_tau_tau/w=m_b(m_b+b-1)x^(2b-2), m_b=(a+b)/2. Thus a generic power-law speed changes both travel coordinate and potential, not merely frequency normalization. The controls vary one property at a time and also perturb density by a fixed smooth pseudorandom log-coordinate profile. No primes, zeta modes, golden ratio or RH enter either dynamics or control construction.

Even the most favorable a=0,b=1 model has N(omega)=floor(L sqrt(omega^2-1/4)/pi) for omega>=1/2. This grows linearly, not as exp(omega)/omega (prime-log counting), and its high-frequency gaps are asymptotically uniform. No constant rescaling of the measured physical frequency makes those counting laws agree. This is a decisive scoped analytic mismatch of this simple physical identification, not a statement about all possible interacting wave media or a proof/disproof of RH. A frequency-dependent logarithmic re-labeling would insert the desired spectrum instead of deriving it.

### Reproducible executed experiment

Finite spring/mass chain is an independent conservative discretization of the physical x coordinate, not a diagonal matrix of the exact spectrum. Use a geometric mesh to resolve the widely varying scale: nodes x_i=exp(i L/N), interior mass rho(x_i)(dx_(i-1)+dx_i)/2, spring rho(midpoint)c(midpoint)^2/dx_i. The generalized normal-mode eigenproblem Kq=omega^2 Mq is solved via symmetric mass normalization. Resolution N=2048 and 4096, L=2,4,6, first 30 modes, three densities, two alternative speed exponents and seeded smooth random density control. The comparison with X6.1 is after the solve. No numerical fitting; all parameters chosen before evaluation. Code actually executed locally Python/NumPy/SciPy, exit 0 (no GitHub CI or lab measurement). Exact modal evolution of the lowest 12 modes checked physical spring+kinetic energy; not a test of numerical time-integrator stability.

```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(20261201)
ph=rng.uniform(0,2*np.pi,4)
def solve(L,N,a,b,disorder=False,energy=False):
    x=np.exp(np.linspace(0,L,N+1)); dx=np.diff(x); xm=(x[1:]+x[:-1])/2
    def rho(x):
        r=x**a
        if disorder:
            r=r*np.exp(sum(.2*np.cos(j*np.log(x)+ph[j-1]) for j in range(1,5)))
        return r
    mass=rho(x[1:-1])*(dx[:-1]+dx[1:])/2
    spring=rho(xm)*xm**(2*b)/dx
    diag=(spring[:-1]+spring[1:])/mass
    off=-spring[1:-1]/np.sqrt(mass[:-1]*mass[1:])
    lam,vec=eigh_tridiagonal(diag,off,select='i',select_range=(0,29))
    assert np.min(lam)>0
    if energy:
        q=vec[:,:12]/np.sqrt(mass[:,None]); amp=np.arange(1,13,dtype=float)**(-1)
        w=np.sqrt(lam[:12]); t=np.linspace(0,20,101)
        U=q@(amp[:,None]*np.cos(w[:,None]*t)); V=q@(-amp[:,None]*w[:,None]*np.sin(w[:,None]*t))
        DU=np.diff(np.pad(U,((1,1),(0,0))),axis=0)
        E=.5*(mass@V**2+spring@DU**2)
        print('energy relative drift',np.max(abs(E/E[0]-1)))
        assert np.max(abs(E/E[0]-1))<1e-6
    return np.sqrt(lam)
for L in (2.,4.,6.):
    for a,b,d in ((0,1,False),(-1,1,False),(1,1,False),(0,.75,False),(0,1.25,False),(0,1,True)):
        w=solve(L,2048,a,b,d); w2=solve(L,4096,a,b,d,energy=(L==4 and a==0 and b==1 and not d))
        err=np.max(abs(w/w2-1))
        if b==1 and not d:
            theory=np.sqrt(((a+1)/2)**2+(np.pi*np.arange(1,31)/L)**2)
            te=np.max(abs(w2/theory-1)); assert te<1e-4
        else: te=float('nan')
        print(f'L={L:g} a={a:g} b={b:g} random={int(d)} omega1={w2[0]:.8f} omega2={w2[1]:.8f} omega30={w2[-1]:.8f} gridrel={err:.3g} exactrel={te:.3g}')
```

Actual stdout (selected values of all 18 model/length combinations; full precision for omega1 and omega30):

| L | a | b | disorder | omega1 | omega30 |
|---:|---:|---:|---:|---:|---:|
|2|0|1|0|1.64845413|47.12550304|
|2|-1|1|0|1.57079627|47.12284978|
|2|1|1|0|1.86209590|47.13346055|
|2|0|.75|0|1.22193750|36.32013842|
|2|0|1.25|0|2.20237804|59.88866819|
|2|0|1|1|1.48536000|47.13086969|
|4|0|1|0|0.93104795|23.56673028|
|4|-1|1|0|0.78539811|23.56142419|
|4|1|1|0|1.27155440|23.58263858|
|4|0|.75|0|0.47299536|13.71275228|
|4|0|1.25|0|1.66767200|37.29335125|
|4|0|1|1|0.91680248|23.57027741|
|6|0|1|0|0.72398600|15.71557336|
|6|-1|1|0|0.52359872|15.70761534|
|6|1|1|0|1.12878532|15.73941907|
|6|0|.75|0|0.24143873|6.76792497|
|6|0|1.25|0|1.60148787|30.36864586|
|6|0|1|1|0.64219045|15.72074145|

Maximum relative discrepancy between grid resolutions across all 18 cases and 30 modes: 1.05e-4 (rounded stdout). Maximum discrepancy against analytic spectra across 9 unperturbed b=1 cases: 2.21e-5. Actual relative energy drift 2.8523627904064597e-11. Random density is one fixed realization, not an ensemble or generic random asymptotic claim.

### Discriminating physical prediction, scope and handoff

A manufactured chain with the above mass/stiffness profile could measure arrival times and resonance frequencies. Holding the measured travel time tau=L X0/c0 fixed while varying line density by a power of x (and stiffness to preserve speed), the first resonance obeys omega1_phys^2-(pi/tau)^2=(c0/X0)^2 (a+1)^2/4 in the continuum limit. For a=0,-1,1 the dimensionless intercepts are 1/4,0,1. This observable distinguishes causal logarithmic geometry from impedance-induced gap and requires no spectral arithmetic inputs. No lab realization or physical identification with spacetime is established. Together with L10 and PCE1 it tells the manager that three different half-related observables (bath variance threshold, flux dilution, local spectral threshold) are generic or tunable, not independently verified manifestations of RH. Preserve them as distinct controls, not cumulative positive evidence. The local medium is not an actual prime spectrum: the prime-log counting mismatch is analytic. This is a negative result for one specified model, not a substantial new physical discovery warranting user interruption.

**RESUME HERE:** Physics discovery primary. Seek a genuinely local conservative interaction with an independently measurable signed cross-mode observable that can distinguish arithmetic from density/impedance controls. Do not simply change frequency labels or add an arithmetic forcing term. Next specific test: nonlinear mode mixing in a scale-invariant line with independently derived local elastic nonlinearity; compare resonance counts and energy exchange against constant impedance and phase-randomized initial states while preserving total energy. Coordinate with Cone Energy (graph/dynamical flux) and Log Time (oscillator bath), avoiding duplicate experiments. Historical X1–X5 and original project preserved. No new proof criterion, RH claim, schedule change, protected workflow or physical gate edit.


## X7 — 2026-12-01 19:56 GMT: nonlinear elastic log-time line, mode transfer and constitutive control

Manager handoff, private checkpoint. Resume X6, blob 35b829d246350c330ea11ce903e5fb53c2287da2. Read AGENTS, continuity, BOARD current handoff (X6 nonlinear local elastic line), integration MANUSCRIPT, L10–11 and spiral physics tree-flux/control records. Distinct from oscillator bath, two-mode and graph flux lanes. X6 already established exact linear gap and tunability; this cycle investigates whether local nonlinear interaction can create a discriminating cross-mode energy observable. No primes, zeta, RH or golden constants in the generator. Older raw histories and complete external literature not retrieved. No novelty claim.

### Constitutive hypothesis and conservation

Retain X6 physical coordinate x=X/X0, log travel coordinate tau=log x (c_phys=c0*x), dimensionless physical time t=c0*t_phys/X0, displacement u in units U0. Set Z=rho*c dimensionless, Z=e^(2m tau); compare m=0 and m=1/2 (constant line mass density in X6). A local hardening elastic energy in dimensionless physical x is
    E=1/2 int rho u_t^2 dx + int rho x^2 [u_x^2/2+g*x^2*u_x^4/4] dx.
This is an explicit candidate constitutive law: nonlinear strain scale in physical units is U0/(X0*x), not an inferred universal law. Physical energy unit rho0*c0^2*U0^2/X0, where rho0 is line mass density. Transform x to tau to get
    E= int Z [u_t^2/2+u_tau^2/2+g*u_tau^4/4] d tau,
    Z*u_tt = d_tau[Z*(u_tau+g*u_tau^3)].
Fixed endpoints. Energy flux = -Z*u_t*(u_tau+g*u_tau^3), exact local continuity; positive energy for g>=0. Characteristic speed at small strain remains unity in tau, nonlinear speed changes with strain. The linear normalized field v=sqrt(Z)*u has gap m^2 and quartic energy (g/4) int Z^-1*(v_tau-m*v)^4 d tau for pure exponential Z. Therefore changing m changes BOTH linear detuning and nonlinear coupling. To avoid mistaking amplitude dilution for a resonance effect, add a separate constitutive control g(tau)=Z(tau), which cancels the Z^-1 factor in normalized-field quartic energy without changing the linear spectrum. For general Z replace m by (log Z)'/2. This control is a different material, not an arbitrary post-solve scaling. Random profile uses a fixed seeded smooth endpoint-preserving perturbation of log Z. All cases are autonomous and conservative.

Discretize in tau on uniform grid h=L/N, fixed endpoints, masses M_i=h Z_i, quadratic spring k_i=Z_mid/h, quartic spring b_i=g Z_mid/h^3, or b_i=Z_mid^2/h^3 for compensated control. Let q_i=sqrt(M_i)*u_i, p_i=dq_i/dt, d_i=u_(i+1)-u_i. The exact finite Hamiltonian is E=sum p_i^2/2+sum k_i d_i^2/2+sum b_i d_i^4/4. Velocity Verlet approximates this dynamics. Solve the linear mass-normalized tridiagonal eigenproblem before nonlinear integration. Populate modes 1–3 with equal quadratic modal energies, zero phases or five fixed independently generated phase sets; rescale each initial condition to identical *full* energy E0=0.5 by solving A z+B z^2=E0. Compare nonlinear g=1, weak g=.1 and harmonic g=0 controls. Observable: instantaneous sum of linear modal energies in modes j>=4 divided by full energy (not a conserved modal partition), late-time average on second half of t=0..80 and peak at sampled times. This tests transfer away from initialized subspace, not physical attenuation or zeta amplitudes. Frequencies are dimensionless, multiply by c0/X0 for physical angular frequencies. No tuning to a target spectrum.

### Reproducible execution

Python/NumPy/SciPy in local container, actual two invocations exit 0, OPENBLAS_NUM_THREADS=1. Combined reproduction below contains both exact experiment loops; the second invocation used the same function with the additional compensated parameter. No external experiment, independent audit or CI execution claimed.

```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
L=6.; duration=80.; seeds=[11,22,33,44,55]; E0=.5
ph=np.vstack([np.zeros(3),*[np.random.default_rng(s).uniform(0,2*np.pi,3) for s in seeds]])
def simulate(N,m,g,step_factor=.10,disorder=False,compensated=False):
    h=L/N; x=np.arange(N+1)*h; xm=(x[:-1]+x[1:])/2
    p=np.random.default_rng(107).uniform(0,2*np.pi,4)
    def Z(x):
        r=2*m*x
        if disorder: r=r+.25*np.sin(np.pi*x/L)*sum(np.sin(2*np.pi*j*x/L+p[j-1]) for j in range(1,5))
        return np.exp(r)
    mass=Z(x[1:-1])*h; k=Z(xm)/h; b=g*Z(xm)**(2 if compensated else 1)/h**3
    lam,Q=eigh_tridiagonal((k[:-1]+k[1:])/mass,-k[1:-1]/np.sqrt(mass[:-1]*mass[1:]))
    assert lam.min()>0
    w=np.sqrt(lam); root=np.sqrt(mass)[:,None]
    q=Q[:,:3]@(np.cos(ph).T/w[:3,None]); p0=Q[:,:3]@np.sin(ph).T
    def diff(q):return np.diff(np.pad(q/root,((1,1),(0,0))),axis=0)
    def energy(q,p):
        d=diff(q); return .5*np.sum(p*p,axis=0)+.5*(k@d**2)+.25*(b@d**4)
    d=diff(q); A=.5*np.sum(p0*p0,axis=0)+.5*(k@d**2); B=.25*(b@d**4)
    z=2*E0/(A+np.sqrt(A*A+4*B*E0)); q*=np.sqrt(z); p0*=np.sqrt(z)
    p=p0.copy(); en=energy(q,p); assert np.max(abs(en/E0-1))<1e-12
    def force(q):
        d=diff(q); f=k[:,None]*d+b[:,None]*d**3
        return (f[1:]-f[:-1])/root
    steps=int(np.ceil(duration/(step_factor*h))); dt=duration/steps
    out=[]; drift=0.; accel=force(q)
    for i in range(steps+1):
        if i%max(1,steps//160)==0 or i==steps:
            ee=energy(q,p); drift=max(drift,np.max(abs(ee/en-1)))
            Qq=Q.T@q; Qp=Q.T@p; em=.5*(lam[:,None]*Qq**2+Qp**2)
            out.append(em[3:].sum(axis=0)/ee)
        if i==steps: break
        p+=.5*dt*accel; q+=dt*p; accel=force(q); p+=.5*dt*accel
    out=np.array(out); assert drift<.005
    mean=out[len(out)//2:].mean(axis=0); peak=out.max(axis=0)
    return mean,peak,drift,w[:3]
for N in (64,128):
    for name,m,g,d in [('linear',.5,0,False),('constantZ',0,1,False),('graded',.5,1,False),('randomZ',.5,1,True),('weak',.5,.1,False)]:
        a,b,c,w=simulate(N,m,g,disorder=d)
        print(N,name,'omega',np.round(w,6),'late',np.round(a,6),'peak',np.round(b,6),'drift',round(c,8),flush=True)
for m in (0,.5):
    a,b,c,w=simulate(128,m,1,step_factor=.05)
    print('dt refinement',m,'late',np.round(a,6),'peak',np.round(b,6),'drift',round(c,8),flush=True)
for N in (64,128):
    for m,d in ((.5,False),(.5,True)):
        a,b,c,w=simulate(N,m,1,disorder=d,compensated=True)
        print(N,'compensated',m,d,'late',np.round(a,6),'peak',np.round(b,6),'drift',round(c,8),flush=True)
```

Actual measured stdout; each six-vector ordered coherent, seeds 11,22,33,44,55. Drift is largest sampled relative energy error across initial conditions.

```
64 linear omega [0.72398 1.160081 1.647116] late [0 0 0 0 0 0] peak [0 0 0 0 0 0] drift 3.295e-05
64 constantZ omega [0.523546 1.046777 1.569377] late [0.571016 0.694204 0.566862 0.615134 0.581506 0.606933] peak [0.639348 0.754669 0.641326 0.636971 0.658634 0.639396] drift 0.00148552
64 graded omega [0.72398 1.160081 1.647116] late [0.021927 0.057137 0.018162 0.009208 0.02398 0.012423] peak [0.047349 0.072872 0.043625 0.022073 0.049674 0.032568] drift 3.335e-05
64 randomZ omega [0.695182 1.198932 1.672168] late [0.005036 0.005783 0.005404 0.00566 0.005045 0.006277] peak [0.007973 0.009223 0.008129 0.008904 0.007678 0.010792] drift 3.473e-05
64 weak omega [0.72398 1.160081 1.647116] late [0.000535 0.001417 0.000391 0.000228 0.00067 0.000311] peak [0.001192 0.001886 0.001013 0.00057 0.001364 0.000479] drift 3.317e-05
128 linear omega [0.723984 1.160351 1.64812] late [0 0 0 0 0 0] peak [0 0 0 0 0 0] drift 8.28e-06
128 constantZ omega [0.523586 1.047092 1.570442] late [0.494075 0.591672 0.518215 0.615043 0.517766 0.608865] peak [0.533246 0.64097 0.571157 0.642731 0.583357 0.639454] drift 0.00159686
128 graded omega [0.723984 1.160351 1.64812] late [0.022195 0.055253 0.018327 0.010019 0.024313 0.012888] peak [0.047623 0.070276 0.043694 0.024219 0.050374 0.034882] drift 8.27e-06
128 randomZ omega [0.695205 1.199245 1.673347] late [0.004996 0.005334 0.005318 0.00561 0.005041 0.006251] peak [0.007886 0.009257 0.007937 0.008376 0.007678 0.010197] drift 8.71e-06
128 weak omega [0.723984 1.160351 1.64812] late [0.000517 0.001374 0.000381 0.000215 0.000649 0.000288] peak [0.001206 0.001856 0.001036 0.000479 0.001353 0.000384] drift 8.25e-06
dt refinement 0 late [0.490248 0.607802 0.528 0.632791 0.539079 0.623184] peak [0.529938 0.676771 0.58964 0.667363 0.61246 0.648897] drift 0.00029779
dt refinement 0.5 late [0.022205 0.055218 0.018334 0.010004 0.024299 0.012844] peak [0.047765 0.069171 0.044197 0.024208 0.050476 0.034872] drift 2.08e-06
64 compensated 0.5 False late [0.162688 0.202917 0.158765 0.31495 0.194997 0.376451] peak [0.204425 0.236561 0.206555 0.349091 0.24627 0.414511] drift 0.00095665
64 compensated 0.5 True late [0.064453 0.241538 0.100121 0.398011 0.118721 0.546156] peak [0.093262 0.301223 0.163654 0.425602 0.155759 0.572388] drift 0.00129909
128 compensated 0.5 False late [0.157619 0.230796 0.170856 0.330181 0.217268 0.408471] peak [0.191116 0.256298 0.2082 0.35598 0.245841 0.435784] drift 0.00079854
128 compensated 0.5 True late [0.08967 0.235169 0.102636 0.401396 0.16056 0.480715] peak [0.124295 0.278351 0.14842 0.414889 0.176221 0.511963] drift 0.00094847
```

### Manager synthesis and physical discrimination

At N=128 the uncompensated graded line transfers 1.0–5.5% of energy on average to the uninitialized modes; constant-impedance control transfers 49–62%, the harmonic control zero to displayed precision. The smooth random impedance profile, with the same endpoints as the graded line, suppresses transfer further (0.50–0.63%). This *does not* establish a special half exponent: the compensated graded line, with exactly the same linear eigenfrequencies as the uncompensated line, gives 15.8–40.8% transfer. Constitutive dependence is therefore substantial. Phase variation also matters. Maximum sampled relative energy discrepancy across all runs <.00160; half timestep reduces graded drift to 2.08e-6, while constant-Z transfer varies modestly. Spatial convergence of constant-Z and compensated random controls is not established (differences up to ~.10 and ~.066 in late energy fraction between grids). Graded and weak models are much closer. Only one disorder profile and five random phase sets; not ensemble significance. No exact resonance counting or long-time stability conclusion from these finite runs; nonlinear wave steepening can make continuum limits delicate. A physical test would hold linear measured impedance and travel time fixed, vary nonlinear elastic coefficient profile, drive the first three modes, disconnect drive, then measure higher-mode spectral energy plus full conserved energy. Strong transfer differences at unchanged linear spectrum are the discriminating prediction. This is ordinary model-dependent elastic dynamics, not a physical identification of RH or a unique prime-generating mechanism.

**Status:** finite conservative candidate numerically explored; physical identification OPEN, independent audit pending. No substantial new fundamental physics discovery; no user notification. No prior arithmetic result modified. **RESUME HERE:** derive the weakly nonlinear quartic mode coupling tensor for the normalized field and test phase-matched four-wave detuning against the impedance-compensated controls, using small energy and grid-converged trajectories to separate detuning from dilution; require a nontrivial spectral discriminant before any zeta comparison. Do not claim half-gap/coherence as arithmetic evidence. Manager owns BOARD; integration owns manuscript. This note only updates owned EXPOSITION.md.

## X8 — 2026-12-01 20:57 GMT: weak elastic four-wave transfer, independently predicted from the local tensor

Manager handoff, private checkpoint; resume X7 (EXPOSITION blob 415b157828d0934a3b49dddd6f2a863135f9ad7b), BOARD blob 0c6a06e0ce52d043476fe82101604c65c40ab082, AGENTS and continuity read. Latest physical priority: infer dynamics before arithmetic comparison. Distinct from manager PM2 log trap and spiral three-wave overlap. No primes, zeta, golden ratio or RH included in generator. Existing arithmetic evidence preserved. Full historical conversation/other project records not retrieved; no novelty claim.

### Physical hypothesis and independently calculable prediction
X7's reduced transfer in a graded elastic line could be due to linear detuning, nonlinear dilution or both. Test the actual quartic tensor and its interference, without fitting the trajectories. Keep X7 physical units and local positive Hamiltonian, Dirichlet endpoints, L=6. In normalized field v=sqrt(Z)u, Z=exp(2m tau), let e_j be orthonormal sine modes, w_j^2=(j*pi/L)^2+m^2. Define d_j=e_j'-m e_j. Quartic Hamiltonian is (1/4) sum C_jabc q_j q_a q_b q_c, where C_jabc=int (g/Z) d_j d_a d_b d_c d tau. g=1 vs g=Z (different nonlinear materials with identical linear spectrum); compare m=0 and harmonic g=0. The finite lattice tensor is exactly C_jabc=sum_i b_i D_ij D_ia D_ib D_ic, D_ij the physical displacement difference of mass-normalized linear eigenvector j, b_i=Z_mid/h^3 or Z_mid^2/h^3. Symmetric tensor derives from energy, not prescribed resonant couplings.

Populate modes 1..3 with equal quadratic energies and phases 0 or fixed seed 11, normalize full energy E0 with scalar z as in X7. Leading pump q_a(t)=sqrt(z)/w_a*cos(w_a*t-phi_a). For initially empty j>=4, force F_j=-sum C_jabc q_a q_b q_c. Solve the forced oscillator exactly at first order: E_j^(1)(t)=1/2 |int_0^t F_j(s) exp(-i*w_j*s) ds|^2. Expand the three cosines with signs ±1; each term has detuning Delta=sum signs*w_a-w_j and response factor t exp(i Delta t/2) sinc(Delta t/2), sinc unnormalized. Coherently sum BEFORE taking modulus. This is a fixed-time perturbative prediction, not a long-time bound. For fixed finite N and fixed observation time, polynomial Hamiltonian ODE smooth dependence on amplitude gives q_j=O(z^(3/2)), leading squared energy O(z^3), relative higher-mode energy O(E0^2), with next-order corrections O(E0^3) to the ratio (fixed time and grid, no uniformity asserted). Phase matching alone does not determine C. Example 3+3+3 -> 9 has nonzero mismatch when m>0; its coupling also depends strongly on material. A physical ring-down experiment can independently measure linear eigenfrequencies and nonlinear stiffness, then predict high-mode spectral transfer at weak strain without fitting dynamical results.

### Executed local certificate (Python/NumPy/SciPy; exit 0)
Command OPENBLAS_NUM_THREADS=1 python /tmp/rh_x8.py. Reproduction:
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from itertools import product
L=6.; T=80.; A0=.005
ph=np.stack([np.zeros(3),np.random.default_rng(11).uniform(0,2*np.pi,3)],axis=1)
def run(N,m,comp,dtfac=.1,E0=A0,linear=False):
 h=L/N; x=np.arange(N+1)*h; xm=(x[1:]+x[:-1])/2
 Z=np.exp(2*m*x); Zm=np.exp(2*m*xm); mass=h*Z[1:-1]; k=Zm/h; b=Zm**(2 if comp else 1)/h**3
 if linear:b*=0
 lam,Q=eigh_tridiagonal((k[1:]+k[:-1])/mass,-k[1:-1]/np.sqrt(mass[:-1]*mass[1:])); w=np.sqrt(lam)
 D=np.diff(np.pad(Q/np.sqrt(mass[:,None]),((1,1),(0,0))),axis=0)
 q=Q[:,:3]@(np.cos(ph)/w[:3,None]); p=Q[:,:3]@np.sin(ph)
 def diff(q):return np.diff(np.pad(q/np.sqrt(mass[:,None]),((1,1),(0,0))),axis=0)
 def energy(q,p):
  d=diff(q);return .5*np.sum(p*p,axis=0)+.5*(k@d**2)+.25*(b@d**4)
 d=diff(q); A=.5*np.sum(p*p,axis=0)+.5*(k@d**2); B=.25*(b@d**4)
 z=2*E0/(A+np.sqrt(A*A+4*B*E0));q*=np.sqrt(z);p*=np.sqrt(z)
 C=np.einsum('ij,ia,ib,ic,i->jabc',D,D[:,:3],D[:,:3],D[:,:3],b,optimize=True)
 abcs=np.array(list(product(range(3),repeat=3))); signs=np.array(list(product((-1,1),repeat=3)))
 triples=np.repeat(abcs,8,axis=0); sg=np.tile(signs,(27,1)); freq=np.sum(w[triples]*sg,axis=1)
 amp=(np.prod(1/w[triples],axis=1)[:,None]*z[None,:]**1.5/8)*np.exp(-1j*np.einsum('ki,kiq->kq',sg,ph[triples]))
 coeff=-C[:,triples[:,0],triples[:,1],triples[:,2]]
 def predict(t):
  de=freq[None,:]-w[:,None]; integral=t*np.exp(1j*de*t/2)*np.sinc(de*t/(2*np.pi)); y=(coeff*integral)@amp
  return .5*abs(y[3:])**2/E0
 steps=int(np.ceil(T/(dtfac*h))); dt=T/steps; sample=np.unique(np.round(np.linspace(0,steps,81)).astype(int)); si=0
 def force(q):
  d=diff(q); f=k[:,None]*d+b[:,None]*d**3; return (f[1:]-f[:-1])/np.sqrt(mass[:,None])
 a=force(q); drift=0.; out=[]; pred=[]
 for i in range(steps+1):
  if si<len(sample) and i==sample[si]:
   en=energy(q,p); drift=max(drift,np.max(abs(en/E0-1))); qm=Q.T@q; pm=Q.T@p; em=.5*(lam[:,None]*qm**2+pm**2)/E0
   out.append(em[3:]); pred.append(predict(i*dt));si+=1
  if i==steps:break
  p+=dt/2*a;q+=dt*p;a=force(q);p+=dt/2*a
 out=np.array(out);pred=np.array(pred);late=out[40:].sum(axis=1).mean(axis=0); plate=pred[40:].sum(axis=1).mean(axis=0)
 dominant=np.argmax(pred[40:].mean(axis=0),axis=0)+4
 det=np.array([3*w[2]-w[8],2*w[0]+w[1]-w[3]])
 ten=np.array([C[8,2,2,2],C[3,0,0,1]])
 print(f'N={N} m={m} comp={comp} dtfac={dtfac} E={E0} linear={linear} late={late} predicted={plate} dominant={dominant} det={det} tensor={ten} drift={drift:.3g}',flush=True)
 assert drift<1e-3
 return late,plate
for N in [64,128,256]:
 for m,comp in [(0,False),(.5,False),(.5,True)]:run(N,m,comp)
for m,comp in [(0,False),(.5,False),(.5,True)]:run(128,m,comp,dtfac=.05,E0=.0005)
run(128,.5,False,linear=True)
```

Measured late mean fraction of initial total energy in linear modes j>=4 (coherent and seed 11 respectively); compare analytic first-order prediction. At E0=.005:
|N|material|actual coherent|actual seed11|prediction coherent|prediction seed11|max sampled drift|
|---|---|---:|---:|---:|---:|---:|
|64|constant Z|.00064739|.00213256|.00063932|.00211944|2.51e-5|
|64|graded|6.28922429e-6|1.66463023e-5|6.43276753e-6|1.69795911e-5|3.19e-5|
|64|compensated|.00010268|.00023520|.00010697|.00024653|3.21e-5|
|128|constant Z|.00072053|.00222515|.00072053|.00224523|6.26e-6|
|128|graded|6.03905780e-6|1.60808314e-5|6.16693663e-6|1.63907463e-5|8e-6|
|128|compensated|9.58795948e-5|2.23510443e-4|9.94636793e-5|2.33744220e-4|8.13e-6|
|256|constant Z|.00072813|.00222800|.00073064|.00225691|1.56e-6|
|256|graded|5.99453251e-6|1.59555402e-5|6.11958774e-6|1.62599368e-5|2e-6|
|256|compensated|9.44422889e-5|2.20817267e-4|9.78770030e-5|2.30798097e-4|2.04e-6|

At E0=.0005, N=128, half dt factor:
|material|actual coherent|actual seed11|pred coherent|pred seed11|
|---|---:|---:|---:|---:|
|constant Z|7.23225482e-6|2.25193080e-5|7.23153622e-6|2.25363874e-5|
|graded|6.15608220e-8|1.63749074e-7|6.16928617e-8|1.64068915e-7|
|compensated|9.94433184e-7|2.33309948e-6|9.98202563e-7|2.34375472e-6|
Linear control E0=.005 N=128: 1.5733e-26 and 1.5713e-26 versus exact prediction zero, drift 7.99e-6. Weak runs max drift 2e-6. Dominant predicted higher mode in both phases j=6 constant Z, j=4 graded/compensated (not meaningful for zero prediction). N=256 detuning diagnostic (3+3+3 ->9, 1+1+2 ->4): constant (.00212867,.00017741), graded/compensated (.20865204,.45534201). Corresponding tensor entries (-1.52098586,-.05010064), (-.27151759,-.01140532), (-1.20759250,.01792605). Eigenvector signs are basis conventions; compare magnitudes, not absolute signs across arbitrary eigenvector bases. At N=128 to 256 late fractions change by <=~1.5% relative for these cases, no rigorous continuum bound. At reduced energy leading prediction agrees within 0.5% for both phases all materials; dt also reduced, so energy scaling and timestep error not independently separated by this sweep. Two phase cases only; seed phases defined in numerical eigenvector convention (eigensolver signs may vary across implementations). No ensemble claim, laboratory experiment, independent audit, CI run or RH inference.

### Synthesis for manager
In the weak regime, the explicit coherent tensor integral predicts the numerical transfer and explains why an identical linear gap does not fix stability. Compensated material has ~14–16 times higher transfer than graded at N=256 despite identical linear frequencies; constant impedance transfers still more. Both detuning and constitutive overlap matter. This is a reproducible scoped physical-model prediction, ordinary weakly nonlinear elasticity, no evidence for a fundamental RH law. No arithmetic spectrum comparison justified. No routine notification.

**RESUME HERE:** seek an independently generated scale symmetry in the nonlinear vertex itself (not an imposed integer/log grid); specifically test whether local conservative interaction in a scale-invariant medium has a robust selection rule beyond ordinary sine-mode parity and frequency matching, with impedance and constitutive controls. Coordinate with manager PM2/L11 and spiral overlap lane; do not duplicate log-trap spectra. Keep X7–X8 as conditional physical controls, preserve arithmetic manuscript and old project. No gate/registry/workflow change.


## X9 — 2026-12-01 21:56 GMT: local scale covariance at fixed physical pulse energy

Private manager handoff. AGENTS, continuity, BOARD P-M3, MANUSCRIPT and X8 read. Resume X8 blob a6d1a860c34f6c37bb1bd1e3b0c63288099aaf1b. No changes to old RH manuscript or gates. Hypothesis: a genuinely local scale-covariant nonlinear vertex should transmit identical equal-energy disturbances at different physical radii, not merely share a linear logarithmic spectrum. This tests a constitutive prediction without putting prime labels, golden constants or zeta into the system.

Use X7's units and normalized displacement v=sqrt(Z)u, tau=log(X/X0), Z=exp(2m tau), m=1/2, g=Z^r. In normalized variables the autonomous Hamiltonian is integral [v_t^2/2+(Dv)^2/2+G(Dv)^4/4] d tau, D=partial_tau-m, G=g/Z=exp(2m(r-1)tau). The field equation is v_tt=(partial_tau+m)[Dv+G(Dv)^3]. Time unit X0/c0, energy unit rho0*c0^2*U0^2/X0 as X7; the model constitutive coefficient is assumed, not a measured material law. On the infinite line, translating a solution by a and multiplying by b=exp(-m(r-1)a) gives another solution: G(tau)b^2=G(tau-a). The energy scales by b^2. Thus equal-energy nonlinear translation covariance for arbitrary compact nontrivial pulses requires r=1 within this power family (for m nonzero, a nonzero), while all r have the exact same linear operator v_tt=v_tau_tau-m^2 v. For r=1 the normalized local vertex is translation invariant and on the infinite line has ordinary additive Fourier momentum conservation, not multiplicative prime triad selection. Dirichlet endpoints break global translation; use short time before any appreciable boundary interaction. No claim of unique law across other constitutive families.

Experiment: compact normalized displacement bump, zero initial velocity, at tau=0 and 3 (physical radii ratio exp(3)); match full energy 0.12, compare translated wave shape after t=2.5. Linear control and powers r=0,.5,1,1.5 plus seeded smooth random G; additionally match the analytic energy scaling at r=0 rather than energy equality. All have the same linear frequencies by construction of the shared physical wave operator; controls differ only by nonlinear constitutive coefficient, not an imposed arithmetic spectrum. Finite Hamiltonian uses D on bonds with difference and mean. Force is negative Hamiltonian gradient divided by h. This is an independently discretized local Hamiltonian, not X8's modal fit.

Executed locally with OPENBLAS_NUM_THREADS=1 python -u /tmp/rh_x9.py. First dt=.05h trial stopped at r=0 on energy assertion (only linear case finished; not used). Reduced to dt approximately .01h, two full grids completed, finest grid timed out after four cases. Exact code below; run h=.05,.025 for complete certificate, optionally .0125 for further refinement. All printed rows passed energy and boundary assertions; no results inferred for unfinished cases.

```python
import numpy as np
m=.5; T=2.5; shift=3.; E0=.12
rng=np.random.default_rng(20261201); phases=rng.uniform(0,2*np.pi,4)
def run(h,r,kind='power',factor=.01,matched=False):
    x=np.linspace(-12,12,round(24/h)+1); h=x[1]-x[0]; xm=(x[1:]+x[:-1])/2
    G=np.exp((r-1)*2*m*xm)
    if kind=='linear': G*=0
    if kind=='random': G=np.exp(.35*sum(np.cos(j*xm/2+phases[j-1]) for j in range(1,5)))
    def D(v): return np.diff(v,axis=0)/h-m*(v[:-1]+v[1:])/2
    def H(v,p):
        d=D(v); return h*(.5*np.sum(p*p,axis=0)+.5*np.sum(d*d,axis=0)+.25*(G@d**4))
    def force(v):
        d=D(v); f=d+G[:,None]*d**3; a=np.zeros_like(v)
        a[1:-1]=(f[1:]-f[:-1])/h+m*(f[1:]+f[:-1])/2; return a
    z=x[:,None]-np.array([0.,shift]); inside=abs(z)<1
    v=np.zeros_like(z); v[inside]=np.exp(-1/(1-z[inside]**2)); p=np.zeros_like(v)
    d=D(v); A=.5*h*np.sum(d*d,axis=0); B=.25*h*(G@d**4)
    q=2*E0/(A+np.sqrt(A*A+4*B*E0))
    if matched: q[1]=q[0]*np.exp(-(r-1)*2*m*shift)
    v*=np.sqrt(q); H0=H(v,p); a=force(v); steps=round(T/(factor*h)); dt=T/steps
    initial=v.copy(); drift=0
    for j in range(steps):
        p+=dt/2*a; v+=dt*p; a=force(v); p+=dt/2*a
        if j%20==0 or j==steps-1: drift=max(drift,max(abs(H(v,p)/H0-1)))
    s=round(shift/h); amp=np.sqrt(q[1]/q[0])
    def err(y): return np.linalg.norm(y[s:,1]/amp-y[:-s,0])/np.linalg.norm(y[:-s,0])
    edge=max(np.max(abs(v[:10])),np.max(abs(v[-10:])))
    assert drift<.0001 and edge<1e-9, (drift,edge)
    return H0,amp,err(initial),err(v),err(p),drift,edge
for h in [.05,.025,.0125]:
    for kind,r,matched in [('linear',1,False),('power',0,False),('power',.5,False),('power',1,False),('power',1.5,False),('random',1,False),('power',0,True)]:
        e,a,i,v,p,d,b=run(h,r,kind,matched=matched)
        print(f'{h} {kind} {r} {matched} E={e} amp={a:.7g} initial={i:.3g} v={v:.8g} p={p:.8g} drift={d:.3g} edge={b:.3g}')
```

Measured normalized displacement and velocity shape errors after division by initial amplitude ratio (not raw amplitude changes). Initial aligned shape errors <=2.64e-16. Values rounded as in stdout.

| h | material | displacement error | velocity error | max sampled relative energy drift |
|---|---|---:|---:|---:|
|.05|linear|3.46e-130|2.10e-128|8.63e-7|
|.05|r=0|.27261813|.6029283|1.51e-5|
|.05|r=.5|.16837281|.5222349|2.38e-6|
|.05|r=1|3.46e-130|2.01e-128|1.33e-6|
|.05|r=1.5|.49281717|1.1044462|2.76e-5|
|.05|random|.046302568|.32260583|1.69e-6|
|.05|r=0 energy-scaled|5.03e-15|5.48e-14|1.51e-5|
|.025|linear|0|0|2.31e-7|
|.025|r=0|.27041185|.59675349|1.48e-5|
|.025|r=.5|.16209727|.5289819|2.00e-6|
|.025|r=1|0|0|6.73e-7|
|.025|r=1.5|.48012263|1.0613069|2.63e-5|
|.025|random|.044624425|.5006891|1.02e-6|
|.025|r=0 energy-scaled|6.85e-15|1.86e-13|1.48e-5|
|.0125|linear|0|0|5.88e-8|
|.0125|r=0|.27031058|.60198283|1.39e-5|
|.0125|r=.5|.160344|.48764309|1.89e-6|
|.0125|r=1|0|0|5.23e-7|

All equal-energy cases E=[.12,.12]. Energy-scaled r=0 control E=[.12,2.41026443], ratio exp(3) exactly in ideal discretization and amplitude ratio 4.481689. At h=.025 the equal-energy amplitude ratios are 1.049784 (r=0), 1.037477 (r=.5), 1 (r=1), .8833588 (r=1.5), .9912487 (random). Largest boundary displacement across printed rows <2e-115. Exact zeros at finest resolutions are floating point outputs, not statements that continuum boundary effects vanish identically. Spatial convergence of velocity error, particularly random case, not established; nonlinear steepening can limit smooth continuum convergence. No independent timestep sweep at fixed h after first failed run, no CI, no lab data, no independent audit. Two complete grids and four completed third-grid rows only.

Physical discriminator: prepare equal-energy pulses at radii X and exp(3)X in the same measured linear medium, calibrate local nonlinear strain coefficient independently, compare normalized displacement under a spatial dilation. Compensation g=Z predicts shape covariance; uncompensated g=1 predicts that one must increase the second pulse energy by exp(3) to recover it. This is a constitutive scaling law, not evidence of primes, zeta modes or a unique critical half exponent (m may vary). The additive local Fourier selection rule offers no automatic arithmetic generation. Ordinary scale covariance is insufficient; no user notification. Manager can use these controls to reject false identification of logarithmic geometry with universal nonlinear invariance.

RESUME HERE: X9 conditional model completed to stated scope, remaining physical identification OPEN. Next test a locally dynamical, positive-energy constitutive field (instead of prescribing g=Z) to see whether the equal-energy covariance survives backreaction, with frozen-field and uncompensated controls. Coordinate with Critical Threshold; do not duplicate its charge/vortex system. No registry or workflow change.


## X10 — 2026-12-01 22:56 GMT: dynamical constitutive compensation has a finite-energy obstruction

Manager P-M4 handoff, AGENTS and BOARD read, resume X9 (EXPOSITION blob edcb952057d08b7ce084b3702324326e85cad884). Private checkpoint, no routine notification. Physical hypothesis: local reversible material backreaction might generate equal-energy dilation covariance without prescribing g=Z. Use X9's normalized logarithmic coordinate x, displacement v, D=partial_x-m, m=.5. Give a real constitutive field c positive kinetic, gradient and mass energy. Dimensionless Hamiltonian on the line:
H=integral [v_t²/2+(Dv)²/2+G0(x) exp(c)(Dv)^4/4 + c_t²/2+c_x²/2+omega² c²/2] dx.
All terms nonnegative, no fitted or arithmetic constants. Physical units as X9, c dimensionless, omega in inverse time units. Equations v_tt=(partial_x+m)[Dv+G0 exp(c)(Dv)^3], c_tt=c_xx-omega² c-G0 exp(c)(Dv)^4/4. Autonomous, time-reversal symmetric, energy-conserving for smooth decaying solutions or boundary conditions eliminating flux. G0=1 is an explicitly compensated translation-invariant control; G0=exp(-x) is the uncompensated model; smooth seeded random G0 and frozen c=0 are null controls. Coupling may be viewed as a positive-energy elastic internal coordinate, not an independently derived material.

**Exact obstruction (analytic, independent audit pending):** for any finite-energy c on the full line with omega>0, H >= omega |c(x)|² at every point. Indeed, complete the square on each half-line ending at x: integral (c_x²+omega² c²)/2 >= omega c(x)²/2 on EACH half, by the endpoint difference of c² and decay of H^1 functions. For two isolated excitations of energy E each, |c2(x+a)-c1(x)| <= 2 sqrt(E/omega) at all times of regular energy-conserving evolution. To equalize the nonlinear coefficient after aligning coordinates and dividing the second displacement by amplitude ratio b, bare G0=exp(-x) requires c2(x+a)-c1(x)=a-2log b, at any point with nonzero strain where the *local cubic stress coefficient* is to match. Thus necessary E >= omega (a-2log b)^2/4. This is a budget obstruction to a specific constitutive compensation mechanism, NOT a general proof that two different media cannot have the same wave profile at an instant (nor that another constitutive field cannot do the job). For exactly equal amplitudes, a=3, omega=1, required E>=2.25 versus tested E=.12. The small actual bare amplitude difference b about 1.05 barely changes this obstruction. Even omega=.5 gives required energy above .12. Full-line bound, not a claimed exact finite-lattice bound. A finite-energy static c field also cannot globally replace a growing logarithmic profile by a constant effective coefficient. Translation invariance with G0=1 survives backreaction precisely because the background was already compensated; it is not spontaneous compensation.

### Executed finite experiment
Local Python/NumPy, OPENBLAS_NUM_THREADS=1 python /tmp/rh_x10.py, exit 0, all 15 energy and edge assertions passed. Compact pulses at x=0,3, same full initial energy .12, c=c_t=0, T=2.5, no external forcing. Node v fixed endpoints, bond c free endpoints. Discrete forces are negative Hamiltonian gradients divided by h, leapfrog. Code:
```python
import numpy as np
m=.5; shift=3.; T=2.5; E0=.12
def run(h,kind,active,omega=1.,dtfac=.02):
 x=np.linspace(-9,12,round(21/h)+1); h=x[1]-x[0]; xm=(x[:-1]+x[1:])/2
 G0=np.ones(len(xm)) if kind=='comp' else np.exp(-xm)
 if kind=='random':
  phases=np.random.default_rng(20261201).uniform(0,2*np.pi,4)
  G0=np.exp(.35*sum(np.cos(j*xm/2+phases[j-1]) for j in range(1,5)))
 G0=G0[:,None]
 def D(v):return np.diff(v,axis=0)/h-m*(v[:-1]+v[1:])/2
 def quantities(v,p,c,r):
  d=D(v); g=G0*np.exp(c); Ewave=h*(.5*np.sum(p*p,axis=0)+.5*np.sum(d*d,axis=0)+.25*np.sum(g*d**4,axis=0)); Ec=h*.5*(np.sum(r*r+omega**2*c*c,axis=0)+np.sum((np.diff(c,axis=0)/h)**2,axis=0));return Ewave,Ec
 def force(v,c):
  d=D(v); g=G0*np.exp(c); f=d+g*d**3; a=np.zeros_like(v); a[1:-1]=(f[1:]-f[:-1])/h+m*(f[1:]+f[:-1])/2
  b=np.zeros_like(c)
  if active:
   z=np.diff(c,axis=0)/h**2; b[1:-1]=z[1:]-z[:-1]; b[0]=z[0]; b[-1]=-z[-1]; b-=omega**2*c+.25*g*d**4
  return a,b
 z=x[:,None]-np.array([0.,shift]); v=np.zeros_like(z); inside=abs(z)<1; v[inside]=np.exp(-1/(1-z[inside]**2));p=np.zeros_like(v); c=np.zeros((len(xm),2));r=np.zeros_like(c)
 d=D(v); A=.5*h*np.sum(d*d,axis=0);B=.25*h*np.sum(G0*d**4,axis=0); q=2*E0/(A+np.sqrt(A*A+4*B*E0)); v*=np.sqrt(q); amp=np.sqrt(q[1]/q[0]);a,b=force(v,c)
 steps=round(T/(dtfac*h));dt=T/steps; drift=0; maxec=np.zeros(2)
 for i in range(steps):
  p+=dt/2*a;r+=dt/2*b;v+=dt*p;c+=dt*r;a,b=force(v,c);p+=dt/2*a;r+=dt/2*b
  if i%20==0 or i==steps-1:
   ew,ec=quantities(v,p,c,r);drift=max(drift,max(abs((ew+ec)/E0-1)));maxec=np.maximum(maxec,ec/E0)
 s=round(shift/h)
 def err(v):return np.linalg.norm(v[s:,1]/amp-v[:-s,0])/np.linalg.norm(v[:-s,0])
 edge=max(np.max(abs(v[:5])),np.max(abs(v[-5:])),np.max(abs(c[:5])),np.max(abs(c[-5:])))
 assert drift<2e-4 and edge<1e-7,(drift,edge)
 print(h,kind,active,omega,dtfac,'error',err(v),err(p),'max field E/E0',maxec,'min chi',c.min(axis=0),'drift',drift,'edge',edge,flush=True)
for h in [.05,.025]:
 for kind in ['comp','bare','random']:
  for active in [False,True]:run(h,kind,active)
for omega in [.5,2.]:run(.025,'bare',True,omega)
run(.025,'bare',True,dtfac=.01)

```

Measured aligned displacement and velocity relative L² errors, maximum sampled internal field energy fraction at the two pulse locations (separate simulations vectorized), max total-energy drift. All omega=1 and dt/h=.02 unless noted.
|h|background|active|v error|p error|max internal E/E0 pair|max drift|
|---|---|---|---:|---:|---|---:|
|.05|comp|no|2.52e-15|3.06e-14|0,0|5.30e-6|
|.05|comp|yes|3.04e-15|3.18e-14|5.929e-5,5.929e-5|5.30e-6|
|.05|bare|no|.27261968|.60317264|0,0|5.80e-5|
|.05|bare|yes|.27249925|.60275306|1.053e-4,1.238e-6|5.84e-5|
|.05|random|no|.04630484|.32264182|0,0|6.77e-6|
|.05|random|yes|.04628571|.32251574|5.236e-5,7.024e-5|6.77e-6|
|.025|comp|no|3.98e-15|9.20e-14|0,0|2.70e-6|
|.025|comp|yes|4.25e-15|8.65e-14|5.627e-5,5.627e-5|2.70e-6|
|.025|bare|no|.27041428|.59664144|0,0|5.17e-5|
|.025|bare|yes|.27029078|.59632933|1.042e-4,1.224e-6|5.10e-5|
|.025|random|no|.04462473|.50071814|0,0|4.09e-6|
|.025|random|yes|.04460894|.50057781|4.934e-5,6.604e-5|4.09e-6|
|.025|bare omega=.5|yes|.27026878|.59629453|1.160e-4,1.284e-6|5.10e-5|
|.025|bare omega=2|yes|.27034210|.59641496|8.578e-5,1.093e-6|5.10e-5|
|.025|bare half dt|yes|.27028837|.59643491|1.042e-4,1.224e-6|1.50e-5|

Largest sampled energy drift 5.844e-5, edge <6e-124 across all rows. At finer grid bare dynamic final min c=-.00181151,-.00013742, compared with required O(3) constitutive contrast. Backreaction changes bare displacement shape discrepancy by ~0.046% relative, not by an order-one amount. Random velocity discrepancy not spatially converged, only one random profile, no continuum numerical enclosure. Compensated discrete shift agreement reflects imposed translation symmetry and negligible boundary interactions. No lab evidence, no independent audit, no CI. Prediction: measure independently calibrated internal-field energy, spatial correlation length and mass gap; weak finite-energy excitation cannot supply arbitrary dilation-compensating material contrast in this model. The pointwise bound identifies a falsifiable energy threshold independent of simulated evolution. This is a narrow conditional obstruction, not a fundamental RH discovery or decisive falsification of the broad hypothesis. No user notification.

RESUME HERE: report to manager via this owned note. X10 closes the tested massive positive-energy exponential constitutive compensation mechanism at low energy, not all scale dynamics. Next consider whether a genuinely gapless internal field permits compensation on a finite causal region without paying an extensive boundary/gradient cost; derive causal-region energy budget before simulation, compare gapped and frozen controls, do not impose arithmetic spectra. Preserve old manuscript, physical gates and workflows.

## X11 — 2026-12-01: causal energy budget for a gapless constitutive field

Manager P-M5 handoff read (BOARD blob 3520c09cd7f586845a98c8ce035ad5ca864e4c39), root AGENTS and continuity read, resume X10. Scope: same independent dimensionless positive Hamiltonian, no arithmetic or zeta inputs. Hypothesis: removing the material mass gap might allow equal-energy pulses separated by a logarithmic dilation a to dynamically compensate the bare cubic coefficient G0=exp(-x). No physical material identification. Prior Cathedral project and protected workflows untouched.

**Exact causal obstruction (analytic, independent audit pending).** Set omega=0 in X10, D=partial_x-m, m=1/2, Q=G0 exp(c)(Dv)^4/4 >=0. For regular full-line solutions from c=c_t=0 with total energy E, the field obeys c_tt-c_xx=-Q. The inhomogeneous d'Alembert formula gives
c(t,x)=-1/2 integral_0^t integral_(x-(t-s))^(x+(t-s)) Q(s,y) dy ds.
Since the positive conserved Hamiltonian contains integral Q, the result is -Et/2 <= c(t,x) <= 0. This bound requires no assumption on the propagation speed of v; the internal field propagates at unit speed. For two separate equal-energy experiments with shift a and amplitude ratio b, the aligned constitutive difference is at most Et/2 in absolute value (NOT Et: both fields have the same sign). The necessary local cubic coefficient matching condition from X10 is c2(t,x+a)-c1(t,x)=a-2 log b. Thus
    t >= 2 |a-2 log b| / E.
For a=3, E=.12 and b=1, t>=50; with the actual finite-grid initial amplitude ratio the target is 2.9028307, giving t>=48.38051. At t=3 the rigorous maximum contrast is .18, regardless of how weakly the material is pinned, specifically for omega=0. For a nonnegative mass, the retarded kernel is J0(omega sqrt((t-s)^2-(x-y)^2))/2 inside the same cone; its absolute value <=1/2 gives |c|<=Et/2 but not a common sign; hence the pair bound becomes Et. The gapless obstruction does not rely on a mass gap or a finite-volume Poincare inequality. Reference for the forced wave representation: https://en.wikipedia.org/wiki/Wave_equation (inhomogeneous 1D); all inequalities derived here.

Independent gradient check: if a field equals C at x and is zero at distances Lleft,Lright, Cauchy-Schwarz on the two intervals gives E >= C^2 (1/Lleft+1/Lright)/2. The bound applies to actual zero boundary locations, not an assumed fixed support radius of v. If both independent fields have available symmetric support distances R, their common negative sign implies pair contrast <=sqrt(E R); at contrast 2.90283, E=.12, R must be >=70.2202. No claim that this R is the actual evolving v support. Also, no nonzero static localized strain can support a stationary finite-gradient-energy gapless compensator on the full line: c_xx=Q>=0 implies c_x is monotone; an L2 monotone function on R must vanish, so Q=0. This excludes only static states of this particular model; time-dependent, prepared, boundary-driven and alternative constitutive mechanisms are not excluded. For smooth compactly supported sources the integrated field momentum obeys d/dt integral c_t = -integral Q, an additional measurable causal observable, not a new conservation law.

**Executed controls.** Local container Python/NumPy, OPENBLAS_NUM_THREADS=1 python /tmp/rh_x11.py. First attempted t=5 at h=.05 bare gapless failed the predeclared conservation and edge criteria (relative drift .0024526965, edge .0011839003); do not use those results. Shortened horizon to t=3 for the full paired run. 21 cases then completed, exit 0; all energy, edge, and applicable integrated-force checks passed. Finite spatial grid, dt/h=.02 except final half-step. Code (actual successful run, equivalent formatting):
```python
import numpy as np
m=.5; a=3.; E=.12
def run(h,T,omega,kind='bare',active=True,dtfac=.02):
 x=np.linspace(-12,15,round(27/h)+1); h=x[1]-x[0]; xm=(x[:-1]+x[1:])/2
 G=np.ones_like(xm) if kind=='comp' else np.exp(-xm)
 if kind=='random':
  phases=np.random.default_rng(20261201).uniform(0,2*np.pi,4)
  G=np.exp(.35*sum(np.cos(j*xm/2+phases[j-1]) for j in range(1,5)))
 G=G[:,None]
 def D(v):return np.diff(v,axis=0)/h-m*(v[:-1]+v[1:])/2
 def force(v,c):
  d=D(v);g=G*np.exp(c);f=d+g*d**3; acc=np.zeros_like(v);acc[1:-1]=(f[1:]-f[:-1])/h+m*(f[1:]+f[:-1])/2
  bc=np.zeros_like(c);q=g*d**4/4
  if active:
   z=np.diff(c,axis=0)/h**2;bc[1:-1]=z[1:]-z[:-1];bc[0]=z[0];bc[-1]=-z[-1];bc-=omega**2*c+q
  return acc,bc,q
 z=x[:,None]-np.array([0.,a]);v=np.zeros_like(z); inside=abs(z)<1;v[inside]=np.exp(-1/(1-z[inside]**2));p=np.zeros_like(v);c=np.zeros((len(xm),2));r=np.zeros_like(c)
 d=D(v);A=.5*h*np.sum(d*d,axis=0);B=.25*h*np.sum(G*d**4,axis=0);q=2*E/(A+np.sqrt(A*A+4*B*E));v*=np.sqrt(q);b=np.sqrt(q[1]/q[0]);ac,bc,Q=force(v,c)
 steps=round(T/(dtfac*h));dt=T/steps;drift=0;ce=0;maxc=0;meanerr=0;J=np.zeros(2);s=round(a/h);contrast=0;positive=0
 for i in range(steps):
  J+=dt*h*np.sum(Q,axis=0)/2;p+=dt*ac/2;r+=dt*bc/2;v+=dt*p;c+=dt*r;ac,bc,Q=force(v,c);p+=dt*ac/2;r+=dt*bc/2;J+=dt*h*np.sum(Q,axis=0)/2
  if i%20==0 or i==steps-1:
   d=D(v);Ec=.5*h*(np.sum(r*r+omega**2*c*c,axis=0)+np.sum((np.diff(c,axis=0)/h)**2,axis=0));Et=h*(.5*np.sum(p*p,axis=0)+.5*np.sum(d*d,axis=0)+np.sum(Q,axis=0))+Ec
   drift=max(drift,np.max(abs(Et/E-1)));ce=max(ce,np.max(Ec/E));maxc=max(maxc,np.max(abs(c)));positive=max(positive,np.max(c));contrast=max(contrast,np.max(abs(c[s:,1]-c[:-s,0])))
   if active and omega==0:meanerr=max(meanerr,np.max(abs(h*np.sum(r,axis=0)+J)))
 edge=max(np.max(abs(v[:5])),np.max(abs(v[-5:])),np.max(abs(c[:5])),np.max(abs(c[-5:])))
 err=np.linalg.norm(v[s:,1]/b-v[:-s,0])/np.linalg.norm(v[:-s,0]); target=a-2*np.log(b)
 assert drift<2e-4 and edge<1e-7 and meanerr<1e-10,(drift,edge,meanerr)
 print(h,T,omega,kind,active,dtfac,err,contrast,target,maxc,positive,ce,drift,edge,meanerr)
for h in [.05,.025]:
 for T in [2.5,3.]:
  for omega,kind,active in [(0,'bare',True),(1,'bare',True),(0,'bare',False),(0,'comp',True),(0,'random',True)]:run(h,T,omega,kind,active)
run(.025,3.,0,dtfac=.01)
```
Measured displacement relative shape errors, sampled maximum aligned contrast, fine-grid values:
| t | control | error | contrast |
|---|---|---:|---:|
|2.5|bare gapless|.27026034|.0026130431|
|2.5|bare gapped|.27029078|.00169949|
|2.5|bare frozen|.27041428|0|
|2.5|compensated gapless|0 to printed precision|2.9e-242 or smaller|
|2.5|random gapless|.04460738|.00026277437|
|3|bare gapless|.33959118|.0036619291|
|3|bare gapped|.33966526|.0021869205|
|3|bare frozen|.33987236|0|
|3|compensated gapless|0 to printed precision|2.9e-242 or smaller|
|3|random gapless|.05815671|.00039437574|
|3|bare gapless half dt|.33958848|.0036617756|

At h=.05,t=3 bare gapless error .34152812, contrast .003604747; gapped .34160013,.0021410615; frozen .34180070,0. At h=.025,t=3 maximum gapless field energy fraction .000180617; max absolute c=.0039258362, no positive sampled value. At half dt energy drift 3.19e-5; overall successful maximum drift about 1.2e-4, maximum sampled integrated-force error 1.18e-16, max successful edge 1.15e-194. The actual maximum contrast is about 0.126% of required contrast; removing the gap improves displacement discrepancy by only .083% relative to frozen control. These are numerical finite-horizon results, not continuum error enclosures. The analytic light-cone bound is separate and does not depend on finite numerics. Random control is one smooth seeded profile, power-law baseline G0=exp(-x) and explicitly compensated G0=1 are inherited from X9, no fitted coefficients. No arithmetic spectrum emerged or was expected from this test. No CI or empirical receipt.

Physical prediction: independently measure the coefficient response and energy budget, and verify an earliest possible response time proportional to required logarithmic contrast divided by available energy. A prepared background or external source invalidates the zero-initial-field bound and must be modeled explicitly. This falsifies rapid self-compensation only in the stated local Hamiltonian and conditions; not a decisive falsification of RH-as-physics. Status: conditional exact analytic obstruction, independently unaudited; physical identification OPEN. No routine notification.

RESUME HERE: X9-X11 now identify prescribed compensation, massive field energy cost and massless causal cost. Do not repeat these parameter sweeps. Manager may retire this specific low-energy spontaneous-compensation route. Next seek a physically distinct mechanism with independent constitutive dynamics, e.g. conserved internal shift-symmetry and derivative-only coupling, checking whether any scale symmetry is generated rather than encoded, and compare against homogeneous and random material controls. No competing manager board, no old manuscript edits.

## X12 — 2026-12-02: derivative-only compensator and a radiative sum rule

Read root AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), continuity protocol (61459cfddab270c187cf628ed60b84749d290a0c), manager P-M6 (BOARD db3069dbc314f467ddf9502c6384aca9370c0433), and X11 (EXPOSITION 72e3c4a11c7f423bf159400c3157ebe44df35e44). Manager's exclusive assignment is this shift-symmetric local constitutive problem, not its derivative boundary mediation. X9-X11 retired only their low-energy rapid scalar-amplitude compensation mechanism. No older translation or physical gate changes.

**Physical hypothesis:** a propagating internal strain, instead of an internal amplitude, can reduce an inhomogeneous nonlinear constitutive response without prescribing the compensating profile. Let x be dimensionless logarithmic spatial coordinate, t independent dimensionless physical time, d=(partial_x-m)v, q=g(x)d^2, r=s c_x-q. The autonomous Hamiltonian is
    H=1/2 integral [v_t^2+c_t^2+d^2+r^2] dx.
Here s>0 is the bare internal wave speed, not the zeta variable. All field and energy units are dimensionless (one could choose a length and speed as units, but no dimensional material map is asserted). The positive square is a new constitutive model, not derived from arithmetic. g^2 approximately exp(-x) in the central region: generic power-law null in the original radius. The frozen field has quartic energy g^2 d^4/2, a different normalization from X11. No zeta amplitudes, prime delays, golden constants, or fitted material parameters. Model shift c->c+constant is exact. Equations:
    v_tt=(partial_x+m)(d-2g d r), c_tt=s partial_x r.
Energy conservation follows from integration by parts, for smooth periodic or decaying solutions. The shift charge integral c_t is conserved; zero initial charge remains zero. The potential Hessian in (d,c_x) has bottom-right s^2 and Schur complement 1-2g r, so positive energy alone does NOT guarantee local convexity/hyperbolicity. Monitor the latter separately; continuum global regularity is not proved.

**Exact conditional prediction:** on a periodic domain, or any interval I of length L with equal endpoint c values, integral r=-integral q; consequently
    integral_I r^2 >= (integral_I q)^2/L.
Even if an initially unstrained field locally screens q, the net strain must be carried elsewhere. On the full line with compact causal support and zero endpoint c, the same bound uses the actual support interval; no arbitrary wave-speed bound for the nonlinear v sector is assumed. For positive g and nontrivial d the global residual cannot vanish on a finite such region. A prepared field with nonzero winding or unequal endpoints changes this identity.

The independently derived internal retarded response to a prescribed q is c_tt-s^2 c_xx=-s q_x. For a spatial Fourier mode k and time frequency omega (exp(i k x-i omega t)), away from the characteristic cone the particular response is
    rhat/qhat=omega^2/(s^2 k^2-omega^2).
The retarded prescription and the homogeneous wave must be included for zero initial data; this is not a claim of a bounded Fourier multiplier across the pole. A shape q(x-Ut) admits a comoving particular strain c_x=s q/(s^2-U^2) when |U|!=s, giving r/q=U^2/(s^2-U^2). At |U|=s, the comoving ODE requires q'=0, so no steady comoving strain for a nonconstant localized q. When q is nonnegative with nonzero integral, the comoving particular strain has nonzero integral and cannot by itself be produced from a zero-winding field; outgoing or compensating strain is necessary. Hence fast internal propagation can reduce local residual, while equal speeds lead to a resonance rather than generic compensation. A calibrated moving source can test the residual sign, velocity dependence, and emitted compensating strain separately. The relation is conventional wave dynamics, not a new fundamental law.

**Executed local numerical experiment:** fully coupled finite periodic lattice, h=.05,.025, equal pair initial energies .02, centers x=0,3, T=2.5. Nulls: frozen power law, homogeneous coupling, one seeded smooth random coupling with/without dynamic response, and linear g=0. Initial zero c and c_t, positive square Hamiltonian and centered link differences. Predeclared numerical acceptance: maximum sampled relative energy drift <2e-4, shift-charge and integral residual checks <1e-10, edge amplitude <1e-6, sampled minimum Schur complement >0. The first higher-energy .12 case at dtfac=.025 failed energy drift (2.27486e-4); at dtfac=.0125 speed .5 and 1 ran but speed 2 failed convexity (min -0.89794). Higher energy series excluded, not evidence of a convergent continuum instability. Reduced energy to .02; 18 paired cases completed and passed assertions. The final additional half-timestep case was interrupted by container timeout, no receipt, no time convergence claim. All output below comes from completed cases only; overall command did not exit zero because of the last timeout.

Reproduction code (run with OPENBLAS_NUM_THREADS=1; final optional refinement not completed):
~~~python
import numpy as np
m=.5; a=3.; E=.02; T=2.5
def run(h,s,kind='bare',active=True,dtfac=.0125):
    N=round(32/h);h=32/N;x=-14+h*np.arange(N);xm=x+h/2
    if kind=='bare': g=np.exp(-np.clip(xm,-5,8)/2)
    elif kind=='homogeneous':g=np.ones(N)
    elif kind=='random':
        phases=np.random.default_rng(20261202).uniform(0,2*np.pi,4)
        g=np.exp(.175*sum(np.cos(j*xm/2+phases[j-1]) for j in range(1,5)))
    elif kind=='linear':g=np.zeros(N)
    else:raise ValueError(kind)
    g=g[:,None]
    def D(v):
        z=np.roll(v,-1,axis=0);return (z-v)/h-m*(z+v)/2
    def grad(v):return (np.roll(v,-1,axis=0)-v)/h
    def force(v,c):
        d=D(v);q=g*d*d;r=s*grad(c)-q;f=d-2*g*d*r
        acc=(f-np.roll(f,1,axis=0))/h+m*(f+np.roll(f,1,axis=0))/2
        bc=s*(r-np.roll(r,1,axis=0))/h if active else np.zeros_like(c)
        return acc,bc,q,r
    z=x[:,None]-np.array([0.,a]);v=np.zeros_like(z);inside=abs(z)<1;v[inside]=np.exp(-1/(1-z[inside]**2));p=np.zeros_like(v);c=np.zeros_like(v);w=np.zeros_like(v)
    d=D(v);A=.5*h*np.sum(d*d,axis=0);B=.5*h*np.sum((g*d*d)**2,axis=0);amp2=2*E/(A+np.sqrt(A*A+4*B*E));v*=np.sqrt(amp2);b=np.sqrt(amp2[1]/amp2[0]);ac,bc,q,r=force(v,c)
    steps=round(T/(dtfac*h/max(1,s)));dt=T/steps;drift=0;charge=0;sumerr=0;maxkin=0;minhess=1e6;edge=0
    sh=round(a/h)
    for i in range(steps):
        p+=dt*ac/2;w+=dt*bc/2;v+=dt*p;c+=dt*w;ac,bc,q,r=force(v,c);p+=dt*ac/2;w+=dt*bc/2
        if i%25==0 or i==steps-1:
            d=D(v);Et=.5*h*np.sum(p*p+w*w+d*d+r*r,axis=0)
            drift=max(drift,np.max(abs(Et/E-1)));charge=max(charge,np.max(abs(h*np.sum(w,axis=0))));sumerr=max(sumerr,np.max(abs(h*np.sum(r+q,axis=0))))
            maxkin=max(maxkin,np.max(.5*h*np.sum(w*w,axis=0)/E));minhess=min(minhess,np.min(1-2*g*r))
            edge=max(edge,np.max(abs(v[:5])),np.max(abs(v[-5:])),np.max(abs(c[:5])),np.max(abs(c[-5:])))
    err=np.linalg.norm(v[sh:,1]/b-v[:-sh,0])/np.linalg.norm(v[:-sh,0]);rnorm=np.sqrt(np.sum(r*r,axis=0)/np.sum(q*q,axis=0)) if kind!='linear' else np.zeros(2)
    local=np.sqrt(np.sum(q*q*r*r,axis=0)/np.sum(q**4,axis=0)) if kind!='linear' else np.zeros(2)
    assert drift<2e-4 and charge<1e-10 and sumerr<1e-10 and edge<1e-6 and minhess>0,(drift,charge,sumerr,edge,minhess)
    print(f'{h:.3f} {s:g} {kind} {active} {dtfac:g} err={err:.9g} local={local[0]:.7g},{local[1]:.7g} total={rnorm[0]:.7g},{rnorm[1]:.7g} kin={maxkin:.7g} drift={drift:.3g} charge={charge:.3g} sum={sumerr:.3g} edge={edge:.3g} convex={minhess:.5g}',flush=True)
for h in [.05,.025]:
    for s in [.5,1,2,4]:run(h,s)
    for kind,active in [('bare',False),('homogeneous',True),('random',True),('random',False),('linear',True)]:run(h,2,kind,active)
# optional timestep refinement (not completed this run): run(.025,4,dtfac=.00625)
~~~

Measurements: err is shifted amplitude-aligned final displacement relative L2 error. local is sqrt(sum q^2 r^2 / sum q^4) (q-weighted residual diagnostic, not local energy). total is ||r||_2/||q||_2. Both columns are pair-specific except err. Frozen residual ratios =1; linear ratios set to zero by convention (both q and r zero). Fine-grid output:
| s | material / dynamics | err | local pair | total pair | max internal kinetic fraction |
|---:|---|---:|---|---|---:|
|.5|bare dynamic|.138146385|1.094802,1.262738|1.151387,1.249693|.006849495|
|1|bare dynamic|.158863504|1.532937,4.852987|2.601332,4.87751|.075549|
|2|bare dynamic|.0218880912|.185451,.1103391|1.098632,1.011765|.03444172|
|4|bare dynamic|.00963697011|.02562605,.02946378|.8978231,.8848478|.02445232|
|2|bare frozen|.131244428|1,1|1,1|0|
|2|homogeneous dynamic|5.60e-15|.3925492,.3925492|2.292972,2.292972|.03395313|
|2|random dynamic|.0117603879|.5276096,.3401836|2.5942,2.509164|.03566783|
|2|random frozen|.0407875981|1,1|1,1|0|
|2|linear|6.02e-15|0,0|0,0|0|

Coarse-grid err in same order: .142246573,.160127095,.0219057408,.00956893517,.136602798,5.24e-15,.0117972828,.042675066,5.09e-15. Coarse-grid bare local pair for s=.5,1,2,4 respectively 1.109295,1.255746; 1.689266,2.972499; .1678146,.1180572; .02482968,.02832926. Across completed runs max relative energy drift 6.0e-6 (rounded), shift charge 1.42e-16 or smaller, residual integral discrepancy 4.04e-17 or smaller, edge 2.35e-31 or smaller, min sampled Schur complement .34595? That value belongs to excluded .12 case; minimum in completed .02 series .62558 (coarse bare s=4). The assertions passed for every completed .02 case; no independent CI. Some weighted residuals change materially on spatial refinement (notably at s=1); no continuum enclosure. Bare coefficient is capped outside x=-5,8; some waves may sample the cap, not a globally exact power law. The random control is a single arbitrary smooth material, no inferential statistics.

**Interpretation and manager handoff:** derivative coupling gives genuine local dynamical screening in this particular model (at s=4 fine grid, ~2.6-2.9% of frozen q-weighted residual remains, but total residual remains ~0.89 times q). Pair shape discrepancy decreases by ~92.7% relative to bare frozen baseline; homogeneous and linear nulls give exact shift covariance by construction, and random material also improves with response. Therefore this is generic strain relaxation, not arithmetic specificity. Near speed matching it worsens instead. The exact integral sum rule explains why locally suppressed residual does not mean global elimination. No independently generated logarithmic spectrum, prime law, zeta modes or empirical result; no RH inference. This partially escapes X10-X11's amplitude compensation obstruction by changing the interaction, not disproving it. Status: exact conditional model identities, independently unaudited; physical identification OPEN. No routine notification.

RESUME HERE: manager may use this distinct compensator as a control on local vs global screening. Next test whether an autonomously propagating nonlinear packet can support a self-consistent comoving strain plus compensating radiation without a prescribed q; only retain it as a candidate generator if the independently measured normal mode spacing departs from generic acoustic or power-law controls. Avoid repeating speed sweeps or declaring generic screening a discovery. Preserve old research.


## X13 — 2026-12-02: autonomous packet obstruction and outgoing strain energy

Read AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager P-M7 BOARD 2100a17d0be461ab72791ab14ecd9a8feb80a28a, and X12 EXPOSITION a96f5b3795ff29078fdc7b8afc00312ea9c59ba2. Exclusive assignment: autonomous packet and radiative energy balance, not manager boundary mediation. All previous work retained. The prior conversation and X12 establish local screening but not global cancellation or arithmetic generation. No claim of external novelty.

**Physical hypothesis:** the X12 positive-energy strain Hamiltonian might support stable freely travelling localized pulses, with a self-generated strain, rather than requiring an externally imposed moving source. Compare the autonomous continuum equations with the exactly driven internal field, Gaussian, smooth power-law and seeded random source shapes. No arithmetic quantities are inputs.

**Exact conditional obstruction (homogeneous g>0, m>0, s>0):** write v=V(z), c=C(z), z=x-Ut, d=V'-mV, q=g d², r=s C'-q. Assume smooth real profiles, V,V',C' tending to zero at both infinities, finite energy; C itself may have unequal limiting values (so the obstruction is not just zero winding). The kinetic metric is the identity. The internal wave equation gives (s²-U²) C'=s q, after integrating once and using the zero-gradient far fields. For U²=s² the equation instead gives q'=0, hence q=0 and V=0. For U²!=s² put A=U²/(s²-U²); r=A q. The reduced travelling action density is L=U² V'²/2-d²/2+A g² d⁴/2. This substitution is legitimate because the eliminated cyclic C momentum dL_full/dC'=(U²-s²)C'+s q is zero. The autonomous profile equation has conserved first integral V' dL/dV'-L=0 (zero at infinity). At any nonzero extremum V'=0, d=-mV and the first integral forces A g² m² V²=1. Such an extremum exists for any nonzero continuous decaying V. For U²>s² or U=0 this equality is impossible. For 0<U²<s², the equality forces g r=1 at that extremum. The potential Hessian in (d,C') is

H=[[1-2gr+4g²d²,-2sgd],[-2sgd,s²]], det H=s²(1-2gr).

At the necessary extremum det H=-s², hence one negative principal squared characteristic speed. Lower-order m terms do not change this principal symbol. A smooth finite-energy travelling profile in the locally hyperbolic/convex constitutive regime therefore cannot exist at ANY U under these assumptions, even allowing unequal far-field C values. This does not establish nonexistence of all weak/dispersive/unstable waves, breathers, radiating approximate packets or models with other gradient terms. The linear g=0 control with m>0 also has no nontrivial smooth localized rigid travelling profile: (U²-1)V''+m²V=0, including U²=1. With m=0 that control admits ordinary arbitrary-profile waves at |U|=1; the m>0 premise matters. In an exactly nonconstant static material g(x), the simultaneous rigid profile assumption would additionally force q(z,t)=g(z+Ut)d(z)^2 independent of t: the internal equation fixes q_z independently of t and decay fixes the integration constant. Thus for U!=0 and all t on the full line any nonzero d requires globally constant g. This excludes rigid two-field profiles in the nonconstant material, not deforming or asymptotically travelling packets.

**Independent driver/radiation control:** fix a translating smooth source q=f(x-Ut), zero initial c,c_t, |U|!=s. The internal equation c_tt-s²c_xx=-s q_x has an exact particular and two outgoing terms. With f_j=f(x-jt),

r=A f_U - s f_s/[2(s-U)] - s f_{-s}/[2(s+U)],
c_t=-Us f_U/(s²-U²)+s f_s/[2(s-U)]-s f_{-s}/[2(s+U)].

The sum reproduces r(0)=-f and c_t(0)=0, and the spatial integral of c_x is zero. Thus a moving prescribed q necessarily emits two compensating wave packets; their squared-energy weights relative to Q2=integral f² are s²/[4(s-U)²], s²/[4(s+U)²]. The co-moving weight is (U²s²+U⁴)/[2(s²-U²)²]. On the line the energy E_int=(1/2) integral (c_t²+r²) tends to the sum of these three weights times Q2 as the translates separate (L² cross-correlations vanish). For compact support this is exact after separation. The driven internal energy obeys dE_int/dt=-integral r q_t: the energy is supplied by the driver, not created by screening. For nonzero Q2, the separated weights diverge as |U| approaches s, with nonuniform separation time. No assertion about divergence at finite time or spontaneous excitation. Measurable prediction: at fixed calibrated source norm, compare outgoing energy ratios [(s+U)/(s-U)]² and supplied work while varying U; repeat with source shape changes. Ordinary power-law and random shapes share the law; it is not a prime signature.

**Executed local numerical experiment:** independent Fourier-space Verlet evolution of driven field, periodic length 80, time 12, s=1, source norm Q2=1, N=512 and 1024. Gaussian at U=.25,.5,.75,1.5 and tapered power/random controls at .5. Exact translated solution evaluated independently from source phases. No claim of unforced nonlinear evolution here: that case is excluded in the stated smooth hyperbolic rigid-profile class analytically. All 12 driven runs and six local Hessian controls completed, exit zero. Thresholds: relative L² residual and velocity errors and relative work imbalance <.002. Fine-grid results (E_int initial=.5):

| U | shape | computed final E | exact finite-time E | separated energy on line | relative r error | relative work imbalance |
|---:|---|---:|---:|---:|---:|---:|
|.25|Gaussian|.642221196|.642222222|.642222222|2.04e-5|1.56e-6|
|.5|Gaussian|1.388763313|1.388765479|1.388888889|1.95e-5|9.97e-7|
|.75|Gaussian|5.745113684|5.745155673|6.377551020|1.88e-5|9.23e-7|
|1.5|Gaussian|3.379634113|3.379629771|3.380000000|4.85e-6|4.33e-7|
|.5|power|1.386093305|1.386099274|1.388888889|1.42e-4|2.80e-6|
|.5|random|1.388713214|1.388718597|1.388888889|2.26e-4|2.51e-6|

Coarse grid E in same order: .642218124,1.388756821,5.744987876,3.379647142,1.386075417,1.388697082. Max coarse residual error .000904, max velocity error .000803, max work imbalance 1.12e-5. Coarse-to-fine errors decrease approximately fourfold (dt changes with dx, not an independent time-only convergence test). At .75 the waves still overlap, so the exact finite-time and separated energies should not be conflated. Local Hessian test at d=1, s=1, g=.5,1,2 gives min eigenvalues .381966,.171573,.055728 for r=0 and -.618034,-.236068,-.062258 for r=1/g; determinants exactly +/-1 analytically, numerically within floating error. Separate actual-peak evaluations g=s=1, U=.25,.5,.75, d=1/sqrt(A) give min eigenvalues -.01666204,-.08276253,-.29370189. No continuum error enclosure, no CI, no laboratory identification.

Reproduction (OPENBLAS_NUM_THREADS=1 python):
~~~python
import numpy as np
def run(N,s,U,shape):
    L=80.; x=(np.arange(N)-N//2)*L/N; dx=L/N
    k=2*np.pi*np.fft.fftfreq(N,dx)
    base=np.exp(-x*x/2)
    if shape=='power': base=(1+x*x)**-2 * np.exp(-(x/12)**8)
    elif shape=='random':
        phase=np.random.default_rng(20261202).uniform(0,2*np.pi,4)
        base*=np.exp(.25*sum(np.cos(j*x+phase[j-1]) for j in range(1,5)))
    base/=np.sqrt(dx*np.sum(base**2)); Q=np.fft.fft(base); qnorm=dx*np.sum(base**2)
    def source(t):return Q*np.exp(-1j*k*U*t)
    def real(a):return np.fft.ifft(a).real
    def norm(a):return dx*np.sum(a*a)
    def energy(c,w,t):
        r=real(s*1j*k*c-source(t)); return .5*(norm(real(w))+norm(r)),r
    T=12.; steps=int(np.ceil(T/(.07*dx/max(s,abs(U)))));dt=T/steps
    c=np.zeros(N,complex);w=c.copy(); q=source(0);acc=-s*1j*k*q
    E0=.5*qnorm;work=0.;prev=-dx*np.dot(-base,real(-1j*k*U*q))
    for j in range(steps):
        w+=dt/2*acc;c+=dt*w;q=source((j+1)*dt);acc=-s*s*k*k*c-s*1j*k*q;w+=dt/2*acc
        r=real(s*1j*k*c-q); power=-dx*np.dot(r,real(-1j*k*U*q));work+=dt*(prev+power)/2;prev=power
    E,r=energy(c,w,T)
    A=U*U/(s*s-U*U); B=-s/(2*(s-U)); C=-s/(2*(s+U))
    qm=real(source(T)); qr=real(Q*np.exp(-1j*k*s*T));ql=real(Q*np.exp(1j*k*s*T))
    rex=A*qm+B*qr+C*ql
    wex= -U*s/(s*s-U*U)*qm + s/(2*(s-U))*qr -s/(2*(s+U))*ql
    Eex=.5*(norm(wex)+norm(rex)); asym=(U*U*s*s+U**4)/(2*(s*s-U*U)**2)+B*B+C*C
    err=np.sqrt(norm(r-rex)/norm(rex)); werr=np.sqrt(norm(real(w)-wex)/norm(wex)); balance=abs(E-E0-work)/Eex
    assert err<.002 and werr<.002 and balance<.002,(err,werr,balance)
    print(f'{N} {s} {U} {shape} E={E:.9f} exact={Eex:.9f} separate={asym:.9f} rerr={err:.3g} werr={werr:.3g} workerr={balance:.3g}')
for N in [512,1024]:
    for U in [.25,.5,.75,1.5]:run(N,1.,U,'gaussian')
    for shape in ['power','random']:run(N,1.,.5,shape)
for g in [.5,1,2]:
    for r in [0.,1/g]:
        s=1.;d=1.;H=np.array([[1-2*g*r+4*g*g*d*d,-2*s*g*d],[-2*s*g*d,s*s]])
        ev=np.linalg.eigvalsh(H); assert (ev[0]<0)==(r>0)
        print(f'Hessian g={g} r={r} min={ev[0]:.9f} max={ev[1]:.9f} det={np.linalg.det(H):.9f}')
for U in [.25,.5,.75]:
    A=U*U/(1-U*U);d=1/np.sqrt(A);H=np.array([[-1+4*d*d,-2*d],[-2*d,1]])
    ev=np.linalg.eigvalsh(H); print(U,d,ev,np.sqrt(-ev[0]))
~~~

**Manager handoff:** retire smooth localized rigid travelling pulses as the X12 constitutive model's stable generator (m>0, positive g, local convexity, unforced, zero far-field gradients), subject to independent audit; retain only the generic externally driven radiation law and transient screening. No arithmetic specificity, no zeta-mode data, no RH inference. Physical identification OPEN. This is a model-specific obstruction, not universal falsification; no routine notification. RESUME HERE: if assigned a distinct follow-on, seek independently justified dispersive regularization or an alternative autonomous field with a demonstrably stable packet, then test its collision spectrum against matched nulls; do not repeat screening or source speed sweeps. Manager owns overall coordination and significance decisions.


## X14 — 2026-12-02 UTC: dispersive strain packets and the material-dependent carrier

Read AGENTS (8db0201da965541e0487d6dd1271e010bdaa0972), continuity protocol (61459cfddab270c187cf628ed60b84749d290a0c), manager P-M8 BOARD (9b179049b18b19544a0de88bc3c0f664dc9ff40b), and X13 EXPOSITION (8b30929963017910c06224aef5fc2038eff87a33). Exclusive assignment: dispersive regularization of X12, single-packet existence and finite-time robustness before collisions; distinct from manager sine-Gordon kink scattering. Prior chat and X13 give a local-convexity obstruction in the nondispersive model. No older project edits.

Physical hypothesis: positive elastic bending energy could allow a self-supported wave packet without entering the negative stiffness region required by the earlier nondispersive constitutive model. Use homogeneous m,g,s,kappa>0 and dimensionless x,t, d=(partial_x-m)v, q=g d², r=s c_x-q. H=1/2 integral [v_t²+c_t²+d²+r²+kappa v_xx²] dx. The added bending energy has ordinary mechanical motivation, not an arithmetic target. For physical length ell and reference speed c0, x=X/ell, t=c0 t_phys/ell, the physical coefficient of the fourth derivative in the v equation is c0² ell² kappa. The Euler-Bernoulli bending analogue is only a long-wave effective model: its continuum group speed is unbounded, so it does NOT establish a fundamental causal light cone. A finite-range lattice or rotational inertia is needed to address causal UV completion separately. Context for ordinary flexural dispersion: https://doi.org/10.1155/2021/6685852 ; related but externally loaded nonlinear beam study https://doi.org/10.1007/s11071-025-11493-6 . Neither supplies the following coupled model or its numerical solution. No novelty claim.

Exact equations: v_tt=-D^*(d-2g d r)-kappa v_xxxx, c_tt=s partial_x r, D=partial_x-m, D^*=-partial_x-m. H is conserved by smooth periodic (allowing a conserved strain twist) or decaying-gradient solutions. The c shift charge integral c_t is conserved. In comoving z=x-Ut, with V,V',C' decaying at infinity, eliminate cyclic C using (s²-U²)C'=s g(DV)² for U²!=s², r=A g(DV)², A=U²/(s²-U²). The reduced stationary equation is
    [kappa partial_z^4 -(1-U²)partial_z² + m²]V = 2 A g² D^*[(DV)^3].
The bending term changes the first integral, so the X13 peak-Hessian obstruction does not transfer. The underlying local constitutive Schur complement remains 1-2g r.

The linear displacement dispersion is omega²=m²+k²+kappa k⁴; its phase velocity has minimum at k0²=m/sqrt(kappa), Uc²=1+2m sqrt(kappa). For U²<Uc² the comoving linear symbol is strictly positive, L(k)=kappa(k²-k0²)²+delta k², delta=Uc²-U²>0. If U²>=s² and U²<Uc², multiplying the profile equation by V shows impossibility: for U²>s² the right hand quadratic pairing is 2A g² integral (DV)^4<=0 while the left is strictly positive; equality U²=s² forces q'=0 then V=0. U=0 likewise. For 0<U²<min(s²,Uc²) the nonlinearity has the focusing sign in the comoving functional, although the original energy is nonnegative. Linear g=0 control has no nonzero decaying profile in this band, by the same pairing. No claim of existence at every allowed U or exclusion above Uc.

Leading multiple-scale prediction near delta=0 with s²>Uc² fixed: V~B(z)cos(k0 z+phase), B slowly varying. The leading fundamental harmonic satisfies
    -4 kappa k0² B'' + delta k0² B = (3/2) A g² (k0²+m²)² B³.
This is a formal asymptotic reduction, not an existence theorem. It predicts B(z)=B0 sech(z sqrt(delta)/(2 sqrt(kappa))), B0²=4 delta k0²/[3 A g²(k0²+m²)²]. RMS spatial width ~pi sqrt(kappa)/(sqrt(3 delta)) after averaging the carrier. The physical carrier wavenumber k0/ell and phase speed c0 Uc change continuously with mass and bending stiffness, independent of primes or zeta. Measuring width, carrier, stiffness and detuning is a falsifiable physical prediction. In particular increasing kappa by factor 16 halves k0, not an arithmetic rescaling; replacing g by a positive factor scales V inversely and q=g(DV)^2, C', r and both fields scale inversely by that same factor. These are exact parameter scalings of the profile model. A logarithmic or half-power dependence arising in this setting would not by itself be arithmetic evidence.

Executed local numerical experiment: Fourier Petviashvili cubic iteration, m=.5,g=1,s=3,kappa=1, Uc²=2; relative Fourier equation residual criterion <1e-6 plus tail checks; periodic approximate profiles only. Then independently evolve v and c strain w=c_x with c velocity b=c_t, exact linear Fourier propagation and nonlinear force kicks, no driver. Strain mean is nonzero and conserved; this is the periodic twisted version of the unequal far-field C limits allowed in X13, NOT zero-winding spontaneous formation. Initial v_t=-U V', c_t=-U C'. Bending is a conventional power-law dispersion, not encoded logarithmic frequencies. Random perturbations are low-pass seeded displacement perturbations normalized to 1% in L², not random material or arithmetic labels. Linear g=0 control uses same initial displacement/velocity and strain data (not energy matched), and decoupled evolution. Physical mode cutoff |k|<=8, projection of forces as well as initial state; exact linear substep and symmetric kicks. For N=1024,L=160 the Nyquist ~20.1 exceeds 2*cutoff, so cubic convolution aliases cannot enter retained modes and quartic energy trapezoid is exact on bandlimited grid. This is a fixed-cutoff finite Hamiltonian calculation, not an unfiltered PDE convergence proof.

An initial unfiltered split-step run (dt=.02,T=80,N=1024,L=160,delta=.2) overflowed with NaNs and failed energy acceptance; no physical instability inference. Subsequently seven cutoff runs completed, exit zero, T=30, all measured finite, energy drift <.002. Profile controls near threshold: delta, peak, minimum local Schur complement, RMS width, relative equation residual, peak/leading prediction, width/leading prediction:
.01 (L480,N4096): .20457490, .98224259,18.11738665,5.89e-9,1.00121369,.99886388
.025 (L360,N3072): .32567063,.95554324,11.43754983,2.34e-8,1.00317306,.99704270 (iteration cap reached, residual criterion met)
.1 (L240,N2048): .67536603,.81705046,5.66792392,4.88e-10,1.01483102,.98817706
.2 (L240,N2048): 1.00627148,.62429738,3.75609927,2.16e-10,1.03342048,.92611051
.4 (L240,N2048): 1.45716172,.33711905,2.28474446,1.15e-10,.98407632,.79666985.
The .04 and .05 profiles at L240 reached the iteration cap with residuals 3.00e-6 and 8.29e-6 respectively, excluded from accepted profile series. At delta=.01,L240 the edge amplitude was about .002 (box too short), increasing L to480 reduced sampled first-30-point maximum to 4.66e-6. Other accepted profile edge maxima <6e-7. RMS width is around nominal center x=0, not an independently recentered envelope fit.

Evolution delta=.2, U=sqrt(1.8) at T=30: L,N,dt,random displacement fraction, model, relative comoving shape error, best integer-shift error, max sampled relative energy drift, min sampled constitutive Schur complement:
160,1024,.005,0,full,.0002005504,.0002005504,7.37e-10,.62433456
160,1024,.005,.01,full,.006974997,.006974997,1.92e-8,.62269449
160,2048,.005,0,full,.0002005504,.0002005504,7.37e-10,.62433456
160,2048,.005,.01,full,.005547981,.005547981,1.91e-8,.62171906
160,2048,.0025,.01,full,.005560009,.005560009,4.67e-9,.62167132
160,2048,.005,0,linear,1.53846895,.65805565,5.27e-14,1
240,2048,.005,.01,full,.006725505,.006725505,1.23e-8,.62206505.
The random perturbation changes discretely with N and L; only dt refinement holds its realization fixed. No claim of random-seed ensemble significance. All full runs gave best shift zero at final time and norm ratio .99939..1.00015. Linear best shift 2.734375 and peak fell to .56006 from ~1.00677. The unperturbed packet moves without prescribed ongoing forcing; the perturbed packet remains close for this finite horizon. Not orbital/asymptotic/spectral stability, not proven continuum existence, not generation from generic initial conditions. No cutoff variation performed; no causal or empirical claim. Finite numerical reproduction of the model-specific formal scaling, not a new fundamental law.

Reproduction: compact same algorithm; locally executed with OPENBLAS_NUM_THREADS=1. The failed unfiltered experiment is described above and excluded. All values below are dimensionless.
~~~python
import numpy as np
m=.5;g=1.;s=3.;kap=1.
k0=np.sqrt(m/np.sqrt(kap));uc2=1+2*m*np.sqrt(kap)
def solve(delta,L=160,N=2048,phase=0):
 U=np.sqrt(uc2-delta);A=U*U/(s*s-U*U)
 x=(np.arange(N)-N//2)*L/N;k=2*np.pi*np.fft.fftfreq(N,L/N)
 D=1j*k-m;Da=np.conj(D);lin=kap*k**4+(1-U*U)*k*k+m*m
 fft=np.fft.fft;inv=lambda y:np.fft.ifft(y).real
 V=.1*np.cos(k0*x+phase)/np.cosh(x*np.sqrt(delta)/2)
 for it in range(4000):
  d=inv(D*fft(V));F=2*A*g*g*Da*fft(d**3);vf=fft(V)
  M=np.vdot(vf,lin*vf).real/np.vdot(vf,F).real
  W=inv(F/lin)*M**1.5;err=np.linalg.norm(W-V)/np.linalg.norm(W);V=W
  if err<1e-11:break
 vf=fft(V);d=inv(D*vf);rhs=2*A*g*g*Da*fft(d**3)
 res=np.linalg.norm(lin*vf-rhs)/np.linalg.norm(rhs);q=g*d*d
 Cgrad=s*q/(s*s-U*U);r=A*q
 print('profile',delta,L,N,phase,it,err,res,np.max(abs(V)),np.min(1-2*g*r),np.max(abs(V[:30])),np.sqrt(np.sum(x*x*V*V)/np.sum(V*V)),flush=True)
 return x,k,V,Cgrad,U,res
def evolve(delta,L,N,dt,T,pert=0,control='full'):
 x,k,V,w,U,res=solve(delta,L,N);assert res<1e-6
 dx=L/N;fft=np.fft.fft;inv=lambda y:np.fft.ifft(y).real
 D=1j*k-m;Da=np.conj(D);vf=fft(V);p=-U*1j*k*vf;wf=fft(w);b=-U*wf
 if pert:
  rng=np.random.default_rng(15);noise=inv(fft(rng.normal(size=N))*np.exp(-k*k))
  noise/=np.linalg.norm(noise)/np.linalg.norm(V);vf+=pert*fft(noise)
 mask=abs(k)<=8.;vf*=mask;p*=mask;wf*=mask;b*=mask
 steps=int(np.ceil(T/dt));dt=T/steps;om=np.sqrt(m*m+k*k+kap*k**4)
 co=np.cos(om*dt);si=np.sin(om*dt);cs=np.cos(s*k*dt);ss=np.sin(s*k*dt)
 gg=0. if control=='linear' else g
 def force(v,w):
  d=inv(D*v);r=s*inv(w)-gg*d*d
  return mask*2*gg*Da*fft(d*r),-mask.astype(float)*s*1j*k*fft(gg*d*d)
 def energy(v,p,w,b):
  d=inv(D*v);r=s*inv(w)-gg*d*d
  return .5*dx*np.sum(inv(p)**2+inv(b)**2+d*d+r*r+kap*inv(-k*k*v)**2),np.min(1-2*gg*r)
 e0,h0=energy(vf,p,wf,b);drift=0.;minh=h0;f,z=force(vf,wf)
 for j in range(steps):
  p+=dt/2*f;b+=dt/2*z
  vf,p=co*vf+si/om*p,co*p-om*si*vf
  wf,b=cs*wf+1j*ss/s*b,cs*b+1j*s*ss*wf
  f,z=force(vf,wf);p+=dt/2*f;b+=dt/2*z
  if (j+1)%max(1,steps//100)==0 or j==steps-1:
   e,h=energy(vf,p,wf,b);drift=max(drift,abs(e/e0-1));minh=min(minh,h)
   t=(j+1)*dt;vv=inv(vf*np.exp(1j*k*U*t));err=np.linalg.norm(vv-V)/np.linalg.norm(V)
   corr=inv(fft(vv)*np.conj(fft(V)));ii=np.argmax(corr)
   err2=np.linalg.norm(np.roll(vv,-ii)-V)/np.linalg.norm(V)
   if j==steps-1:out=[err,err2,ii*dx if ii<N/2 else (ii-N)*dx,np.max(abs(vv)),np.linalg.norm(vv)/np.linalg.norm(V),drift,minh]
 print('evol',delta,L,N,dt,T,pert,control,*out,flush=True)
 assert drift<.002
 return out
for delta,L,N in [(.01,480,4096),(.025,360,3072),(.05,240,2048),(.1,240,2048),(.2,240,2048),(.4,240,2048)]:
 x,k,V,w,U,res=solve(delta,L,N);A=U*U/(s*s-U*U)
 B=np.sqrt(4*delta*k0*k0/(3*A*g*g*(k0*k0+m*m)**2))
 width=np.pi/(2*np.sqrt(3))*2*np.sqrt(kap/delta)
 print('asympt',delta,np.max(abs(V))/B,np.sqrt(np.sum(x*x*V*V)/np.sum(V*V))/width,res)
for N in [1024,2048]:
 for pert in [0,.01]:evolve(.2,160,N,.005,30,pert)
evolve(.2,160,2048,.0025,30,.01)
evolve(.2,160,2048,.005,30,0,'linear')
evolve(.2,240,2048,.005,30,.01)
~~~

Manager handoff: X13's nondispersive obstruction can be bypassed numerically by a positive bending stiffness; do not generalize the old no-go. Retain X14 only as a generic physical control: a continuous material-dependent carrier and width, no arithmetic-specific signature. A finite-time packet is not a mechanism selecting primes. Status OPEN for existence/stability, physical identification and arithmetic discrimination; exact conditional equations, local numerics executed, independent audit pending. No user notification. RESUME HERE: test cutoff-refined comoving linearized spectrum and long-time localized perturbations with an energy-matched random-phase control before any collision experiment, or retire if the effective model's UV and winding assumptions cannot be independently justified. Do not repeat manager integrable soliton studies or amend the board.


## X15 — 2026-12-02 UTC: comoving perturbation spectrum, cutoff and energy-matched controls

Read root AGENTS, continuity protocol, P-M9 BOARD and X14 EXPOSITION (preflight blob c6be641f605f1a2713367efcca76757c69dab481). Current conversation directives prioritize independent physical discovery, not RH equivalences. Exclusive P-M9 assignment: cutoff-refined comoving spectrum and longer localized perturbation, distinct from manager soliton collisions. No changes to board, other lanes or protected files. Earlier full conversations not independently recovered.

Hypothesis: X14's autonomous dispersive packet may be spectrally stable even after removing numerical cutoff artifacts. This is a prerequisite to considering the model as a candidate physical generator, not an arithmetic prediction. Same positive Hamiltonian and dimensionless parameters as X14: m=.5,g=1,s=3,kappa=1,U=sqrt(1.8). Physical rates are c0/ell times dimensionless rates. Use a periodic Fourier Galerkin approximation with conserved strain twist. Unlike X14, solve the EXACT projected stationary equations for each cutoff P: d=D V, w=s P(g d²)/(s²-U²), r=s w-g d², L V=2g P D* (d r); L=kappa partial^4-(1-U²)partial²+m². This avoids confusing projection of the continuum solution with the stationary solution of the finite Hamiltonian. The cubic fixed point is homogeneous; Petviashvili exponent 3/2. No externally imposed ongoing forcing or prime data. Fourier grid Nyquist exceeds 2K, so quartic energy quadrature and retained convolution are exact up to roundoff.

Comoving coordinate z=x-Ut. Perturb displacement and cyclic field by y=(delta v,delta c) and lab velocities by p=(delta v_t,delta c_t). Exclude cyclic mean displacement/velocity (neutral sector), hold winding fixed. Let J=partial_z on the retained modes, D=J-m, and Jb=diag(J,J_c). The lab potential Hessian is
 Hvv=D* (1-2gr+4g²d²) D+kappa J^4,
 Hvc=D* (-2sgd) J_c,
 Hcc=s² J_c* J_c,
where multiplication operators are projected, Hcv=Hvc*. The comoving generator is G=[[U Jb,I],[-H,U Jb]]. The eigenvalues of G, not those of H alone, test linear exponential instability. Translation gives a zero mode y=(V',w-mean(w)), p=-U Jb y. The vacuum control has imaginary frequencies U k +/- sqrt(m²+k²+kappa k^4), U k +/- s|k| (with k=0 cyclic mode excluded). The acoustic branch is gapless as box length increases; a finite Fourier discretization cannot establish an isolated spectral gap or an infinite-line stability theorem. Bending remains a noncausal high-k effective dispersion. The Hamiltonian is positive in the lab, but the comoving augmented Hamiltonian is not thereby proven positive.

Executed locally: OPENBLAS_NUM_THREADS=1 python /tmp/x15.py plus two extra refinement calls. Exit zero. Seven packet spectra, one vacuum control, six autonomous evolutions. Profile residuals <9.4e-14; translation residuals <2e-13 for packet cases. Maximum positive real eigenvalue by (L,K,dimension): (80,3,306) 8.24e-9; (80,4,402) 7.11e-15; (80,6,610) 9.97e-9; (120,4,610) 6.89e-15; (120,6,914) 9.04e-9; (160,4,810) 6.87e-9; (160,6,1218) 2.22e-14. The order 1e-8 eigenvalues are real and near the translation zero; consistent with numerical splitting of a neutral eigenvalue, not a certified enclosure. Vacuum (80,4) max real 2.49e-14. No positive growth resolved above 1e-8. Local constitutive Schur complements .6243..6367. Finite-box edge diagnostic (first 20 grid points) ranges 2.44e-4 to 5.57e-8.

Nonlinear evolution: exact linear Fourier substeps, symmetric force kicks, L=160,N=1024,T=150. Add a localized velocity perturbation exp(-x²/18) cos(.9x+.37) or phase-randomized version, subtract projection onto baseline velocity, normalize to added lab energy 5e-5 times unperturbed energy. Thus energies match exactly to displayed numerical precision; the orthogonalization changes Fourier amplitudes, so controls are not EXACTLY power-spectrum matched after it. Single seed, not ensemble. Best integer translation aligned displacement errors sampled every 15 units. Baseline K4 E=3.69132368597; both perturbed E=3.69150825216. Baseline K6 E=3.69123188122; both perturbed E=3.69141644281.
| K | dt | preparation | max sampled relative shape error | final error | max sampled relative energy drift |
|---|---|---|---|---|---|
|4|.01|none|.00479454|.00479454|1.43935e-8|
|4|.01|local|.00713287|.00386797|6.07937e-8|
|4|.01|random phase|.00777350|.00732995|8.28615e-8|
|6|.005|local|.00838033|.00537380|1.24957e-8|
|6|.005|random phase|.00643788|.00567346|1.81217e-8|
|6|.0025|local|.00870714|.00603319|2.95582e-9|

At finest step, local errors at t=15,30,...150: .00543582,.00658819,.00782674,.00870714,.00815596,.00800343,.00782177,.00743829,.00671777,.00603319. All energy assertions <.002 passed. Changes with dt are not negligible compared to small perturbation; no convergence enclosure. The shape metric permits only integer shifts, and radiation can wrap the periodic box over this horizon. No claim of orbital stability in a continuum, generic formation, lab reproduction, or arithmetic structure. Finite numerical evidence extends X14's short robustness to these tested cutoffs and small disturbances. Neither phase choice produces an arithmetic-specific effect. The linear vacuum control contains ordinary massive flexural and acoustic dispersion. No prime or zeta amplitudes were encoded or compared because no independent arithmetic observable was generated.

Reproduction (same executed algorithm; SciPy eigvals, numpy, float64; local run only):
~~~python
import numpy as np
from scipy.linalg import eigvals
m=.5;g=1.;s=3.;kap=1.;delta=.2;U=np.sqrt(1.8)
fft=np.fft.fft; inv=lambda a:np.fft.ifft(a).real
def setup(L,N,K):
 x=(np.arange(N)-N//2)*L/N;k=2*np.pi*np.fft.fftfreq(N,L/N);D=1j*k-m;mask=abs(k)<=K;lin=kap*k**4+(1-U*U)*k*k+m*m
 v=fft(.1*np.cos(np.sqrt(m)*x)/np.cosh(x*np.sqrt(delta)/2))*mask
 def nonlin(v):
  d=inv(D*v);wg=s*mask*fft(g*d*d)/(s*s-U*U);r=s*inv(wg)-g*d*d;return mask*2*g*np.conj(D)*fft(d*r),wg,r
 for i in range(5000):
  F,_,_=nonlin(v);M=np.vdot(v,lin*v).real/np.vdot(v,F).real;w=F/lin*M**1.5;err=np.linalg.norm(w-v)/np.linalg.norm(w);v=w
  if err<1e-13:break
 F,wg,r=nonlin(v);res=np.linalg.norm(lin*v-F)/np.linalg.norm(F)
 print('profile',L,N,K,i,res,np.max(abs(inv(v)[:20])),np.min(1-2*g*r),flush=True);assert res<1e-7
 return x,k,D,mask,v,wg,r
def spectrum(L,N,K,control=False):
 x,k,D,mask,v,wg,r=setup(L,N,K);d=inv(D*v);M=int(np.floor(K*L/(2*np.pi)));ks=2*np.pi*np.arange(1,M+1)/L
 B=np.empty((N,2*M+1));B[:,0]=1;B[:,1::2]=np.sqrt(2)*np.cos(x[:,None]*ks);B[:,2::2]=np.sqrt(2)*np.sin(x[:,None]*ks)
 J=np.zeros((2*M+1,2*M+1));i=np.arange(1,2*M,2);J[i,i+1]=ks;J[i+1,i]=-ks;Dmat=J-m*np.eye(len(J));DD=J@J
 if control:d*=0;r*=0
 a=1-2*g*r+4*g*g*d*d;b=-2*s*g*d;Q=lambda w:B.T@(w[:,None]*B)/N
 Hvv=Dmat.T@Q(a)@Dmat+kap*DD.T@DD;Jc=J[1:,1:];Hcc=s*s*Jc.T@Jc;Hvc=Dmat.T@Q(b)[:,1:]@Jc
 H=np.block([[Hvv,Hvc],[Hvc.T,Hcc]]);Z=np.zeros((len(Hvv),len(Hcc)));Jb=np.block([[J,Z],[Z.T,Jc]])
 G=np.block([[U*Jb,np.eye(len(H))],[-H,U*Jb]]);ev=eigvals(G,overwrite_a=True,check_finite=False);order=np.argsort(ev.real)[-4:][::-1];print('spec',L,K,control,len(ev),ev[order],flush=True)
 coeff=lambda f:B.T@f/N;y=np.r_[coeff(inv(1j*k*v)),coeff(inv(wg))[1:]];z=-U*Jb@y
 print('transres',np.linalg.norm(G@np.r_[y,z])/np.linalg.norm(np.r_[y,z]),flush=True)
def evolve(L,N,K,dt,T,kind):
 x,k,D,mask,v,w,r=setup(L,N,K);v0=v.copy();p=-U*1j*k*v;b=-U*w
 def E():
  d=inv(D*v);rr=s*inv(w)-g*d*d
  return .5*L/N*np.sum(inv(p)**2+inv(b)**2+d*d+rr*rr+kap*inv(-k*k*v)**2)
 base=E();rng=np.random.default_rng(20261202);noise=np.exp(-x*x/18)*np.cos(.9*x+.37);f=fft(noise)*mask
 if kind=='random':
  phases=rng.uniform(-np.pi,np.pi,N//2-1);f[1:N//2]*=np.exp(1j*phases);f[N//2+1:]=np.conj(f[1:N//2][::-1])
 if kind!='none':
  f-=p*np.vdot(p,f).real/np.vdot(p,p).real;f*=np.sqrt(.00005*base*2*N*N/L/np.vdot(f,f).real);p+=f
 e0=E();print('init',kind,base,e0,e0/base-1,flush=True)
 steps=int(np.ceil(T/dt));dt=T/steps;om=np.sqrt(m*m+k*k+kap*k**4);co=np.cos(om*dt);si=np.sin(om*dt);cs=np.cos(s*k*dt);ss=np.sin(s*k*dt)
 def force(v,w):
  d=inv(D*v);r=s*inv(w)-g*d*d
  return mask*2*g*np.conj(D)*fft(d*r),-mask.astype(float)*s*1j*k*fft(g*d*d)
 f,z=force(v,w);dr=0.;sample=[]
 for j in range(steps):
  p+=dt/2*f;b+=dt/2*z;v,p=co*v+si/om*p,co*p-om*si*v;w,b=cs*w+1j*ss/s*b,cs*b+1j*s*ss*w;f,z=force(v,w);p+=dt/2*f;b+=dt/2*z
  if (j+1)%max(1,steps//10)==0 or j==steps-1:
   t=(j+1)*dt;dr=max(dr,abs(E()/e0-1));vv=inv(v*np.exp(1j*k*U*t));V=inv(v0);corr=inv(fft(vv)*np.conj(v0));ii=np.argmax(corr);err=np.linalg.norm(np.roll(vv,-ii)-V)/np.linalg.norm(V);sample.append((round(t,4),err))
 print('evol',L,N,K,dt,kind,'drift',dr,'samples',sample,flush=True);assert dr<.002
if __name__=='__main__':
 for L,N,K in [(80,512,3),(80,512,4),(80,512,6),(120,1024,4),(120,1024,6),(160,1024,4)]:spectrum(L,N,K)
 spectrum(80,512,4,True)
 for kind in ['none','local','random']:evolve(160,1024,4,.01,150,kind)
 for kind in ['local','random']:evolve(160,1024,6,.005,150,kind)
 spectrum(160,1024,6)
 evolve(160,1024,6,.0025,150,'local')
~~~

Manager handoff: retain X14-X15 as generic prepared-packet controls only; no new arithmetic discriminator, no notification. Status OPEN physical identification, continuum stability and causality. Recommend not pursuing collisions of this noncausal effective model as a primary arithmetic route. RESUME HERE if manager retains the lane: derive a local finite-speed two-field rotational-inertia completion with independently calibrated positive kinetic and strain terms, test whether phase-velocity minimum and bounded propagation can coexist without prescribed twist; compare to ordinary acoustic continuum and random material, then retire if only material-dependent modes. Prior evidence preserved; independent audit pending.


## X16 — 2026-12-02 UTC: local rotational-inertia completion of X15

P-M10 board assigns this distinct experiment to synthesis. Read AGENTS.md, CONTINUITY_PROTOCOL.md, current BOARD.md tail and X15 source (preflight EXPOSITION blob 029a3a9bd015fb82c20ab6b2e8da52d13a5a3458). Earlier conversation directives recovered from current context; full older transcripts not independently recovered. No change to other lanes, board, old project, physical gates, schedules or workflows. X14–15 had a positive bending term kappa v_xx² but unbounded high-k characteristic speed; previous results are finite numerical robustness, not arithmetic evidence. Test whether a *local* positive rotational inertia and strain action retains a phase-speed minimum and self-supported packets with a finite linear signal speed. No prime, zeta or golden ratio values used as model parameters.

### Physical action and exact dispersion

Use x=x_phys/ell, t=c0 t_phys/ell, energy unit E0; v,c and director theta dimensionless (a choice of displacement and director normalization). The dimensional action unit is E0 ell/c0. All positive constants below are dimensionless material ratios; no claim they are independently measured in nature. Add to X15 a director theta with shear mismatch theta-v_x, strain theta_x and positive rotational inertia I. Let d=v_x-mv, r=s c_x-gd². Energy density
e = [v_t²+I theta_t²+c_t²+d²+r²+a(theta-v_x)²+b theta_x²]/2.
Kinetic minus potential gives local second-order equations. With D=partial_x-m and D*= -partial_x-m:
v_tt = -D*d + 2g D*(d r) + a(v_xx-theta_x);
I theta_tt = b theta_xx-a(theta-v_x);
c_tt = s partial_x r.
Local energy flux j = -v_t[d(1-2gr)+a(v_x-theta)]-b theta_t theta_x-s c_t r; e_t+j_x=0 by the field equations. This also conserves c winding in a periodic box with fixed twist.

In vacuum the mass-normalized v,theta stiffness at wavenumber k is the Hermitian matrix
[[m²+(1+a)k², i a k/sqrt(I)],[-i a k/sqrt(I),(a+b k²)/I]].
The c branch is omega²=s² k². Determinant is positive for every k when m>0, a,b,I>0. Two real positive dispersion branches satisfy
(m²+(1+a)k²-omega²)(a+b k²-I omega²)-a² k²=0.
At high k, omega²/k² tends to 1+a or b/I, unlike flexural omega²~kappa k^4. Exact vacuum energy flux bound |j|<=C e with C=max(s,sqrt(1+a),sqrt(b/I)): use Cauchy-Schwarz on v_t[d+a(v_x-theta)], and 2|AB|<=A²+B² on the theta and c terms. Integrating linear energy over an exterior moving cone establishes zero linear signal outside that cone for localized compact initial data. This is a continuum linear result, not an inference from a Fourier simulation. Nonlinearly the principal mass-normalized (v,c) block before theta is [[1-2gr+4g²d²+a,-2sgd],[-2sgd,s²]], theta speed²=b/I, determinant s²(1+a-2gr). In any smooth bounded-state region where 1+a-2gr>0, it is positive definite and characteristic speeds are finite. This is local conditional hyperbolicity, not a global uniform speed independent of field amplitude or a global existence theorem. No relativistic speed bound assumed.

For a comoving coordinate x-Ut let z=U², q=k², B=b-Iz. For z<min(s²,b/I,1+a), elimination of theta yields theta_k=a i k v_k/(a+Bq), while c_x=s g d²/(s²-z) on the line for vanishing integration constant; on a periodic Galerkin box use projected square and allow its resulting fixed winding. Effective stationary linear multiplier:
L_z(q)=m²+(1-z)q+aBq²/(a+Bq).
Thus if B>0 and z<1+a, (a+Bq)L_z=a m²+[m²B+a(1-z)]q+B(1+a-z)q². The positive lower phase-speed branch develops a finite-k minimum z_c when
m²B+a(1-z_c)+2 sqrt(a m² B(1+a-z_c))=0,
q_c=sqrt(a m²/[B(1+a-z_c)]), k_c=sqrt(q_c).
For the selected positive constants this equation has the first root in (1,min(1+a,b/I)); the left side strictly decreases there (each positive factor decreases, affine term strictly decreases). At this root both diagonal factors of the mass-normalized stiffness minus z_c q are positive for q>0; determinant nonnegative for every q>=0 and zero at q_c, so this is the exact global minimum of the lower phase-speed squared. This mechanism requires no flexural infinite-speed term. Ordinary massive continuum (a=0) has squared phase speed 1+m²/k² with no finite-k minimum, whereas effective X15 bending gives 1+m²/k²+k², minimum at sqrt(m) and unbounded speed at large k. Independent material calibration would test all three cases through low- and high-frequency dispersion plus a local pulse front, not by fitting a target arithmetic spectrum.

### Executed certificate and controls (local, no CI or lab)

m=.5,g=1,s=3,a=4,b=1,I=.1. Exact threshold z_c=1.851750012414107, k_c=.7901628573849363, U_c=1.3607902161663668. Direct bounded scalar minimization of lower eigenbranch gives 1.8517500124143436 at .7901631875787811 (assertion passed). Vacuum characteristic speeds sqrt5, sqrt10 and 3; max 3.16227766 in units c0. At k=1000 squared lower and upper phase speeds 4.99996825046,10.00007199954; effective flexural control 1000001.00000025. For 64 positive randomized homogeneous material triples (a,b,I multiplied independently by exp(uniform(-log2,log2)), seed 20261202), all had an interior phase minimum; min/median/max z_c=1.46049725/1.83212594/2.24175236, and k_c=.65711377/.80595945/1.05844993. Random controls are parameter variation, not spatial disorder. Initial random sweep failed due a tiny negative roundoff in the square root at the endpoint; corrected clipping of the analytically nonnegative factors and reran full certificate, final exit 0. No parameter was fitted to primes.

Prepared autonomous travelling packet: z=z_c-.15, U=1.3045114075446436, solve exact projected stationary v equation L_z v=2g P D*(d r) with homogeneous cubic Petviashvili exponent 1.5, c strain and theta above. Three cutoffs (L,N,K)=(100,1024,4),(160,2048,6),(200,2048,8) have relative stationary residual <6.3e-14, peak |v| .85951,.85710,.85683, min(1-2gr)=.68234,.66405,.66214. This is a numerical stationary Galerkin solution, not a proof of continuum existence. Evolve by Fourier projected velocity Verlet with fixed winding; grid Nyquist exceeds 2K so the retained quartic energy quadrature and convolutions are exact up to roundoff. Add orthogonalized localized or phase-randomized velocity disturbance at lab energy fraction 5e-5. Disturbed baseline E=2.82448421822825 at L160,K6 (unperturbed 2.82434300107820). Both disturbances have the same added energy, not exactly matched spectra after orthogonalization. Linear control sets g=0 but starts from same prepared initial fields; its energy is 3.34718399763651, so it is not raw equal energy, although rescaling all fields uniformly to the nonlinear energy would leave its relative shape error unchanged by linear homogeneity. Error is relative L2 of v in known comoving frame, no translation fit. T=40 in units ell/c0; samples at 2-unit intervals.

| L,K | dt | case | max sampled error | final error | max sampled relative energy drift |
|---|---|---|---|---|---|
|160,6|.005|none|.0000664431|.0000664431|6.62e-11|
|160,6|.005|local|.00709504|.00709504|1.02e-8|
|160,6|.005|random phase|.00731286|.00651799|1.83e-8|
|160,6|.005|linear|1.64858125|1.64858125|4.54e-6|
|160,6|.0025|local|.00713290|.00713290|2.56e-9|
|200,8|.005|local|.00713495|.00713495|1.02e-8|

All six evolution assertions passed (drift<.0002, min(1-2gr)>0, exact retained mean c strain to 1e-12); lowest sampled min(1-2gr)=.660456. This removes the specific unbounded vacuum signal-speed objection to the effective X15 model by a local positive-energy extension, not by an arithmetic argument. It does not establish continuum stability, packet formation without initial preparation, nonlinear finite amplitude universal speed, or a causal numerical scheme (Fourier projection is nonlocal; proof is for continuum linear PDE). Periodic wraparound possible, controls single random seed. Parameters are arbitrary illustrative constitutive ratios, independently variable, not a fundamental theory. No arithmetic-specific spectrum emerged, and finite-k threshold survives all randomized material controls. Retire this as primary arithmetic generator; retain as generic local nonlinear-wave control. No user notification: it is a generic constitutive mechanism, not a substantial arithmetic-specific physical discovery.

### Reproduction

Run the following Python with numpy/scipy, OPENBLAS_NUM_THREADS=1; same executed algorithm, float64, no repository CI result claimed.

~~~python
import numpy as np
from scipy.optimize import brentq, minimize_scalar
m=.5;g=1.;s=3.;a=4.;b=1.;I=.1
fft=np.fft.fft; inv=lambda x:np.fft.ifft(x).real
def phase(k,a,b,I):
 q=k*k;A=m*m+(1+a)*q;C=(a+b*q)/I;cross=a*k/np.sqrt(I)
 det=(m*m+q)*(a+b*q)/I+a*b*q*q/I
 big=(A+C+np.hypot(A-C,2*cross))/2
 return det/big/q,big/q
def threshold(a,b,I):
 hi=min(1+a,b/I)
 def f(z):
  B=b-I*z;C=m*m*B+a*(1-z)
  return C+2*np.sqrt(a*m*m*max(0,B)*max(0,1+a-z))
 if hi<=1 or f(hi)>=0:return None
 z=brentq(f,1,hi,xtol=1e-13);B=b-I*z
 q=np.sqrt(a*m*m/(B*(1+a-z)))
 return z,np.sqrt(q)
def setup(L,N,K,delta=.15):
 zc,kc=threshold(a,b,I);U=np.sqrt(zc-delta);B=b-I*U*U
 x=(np.arange(N)-N//2)*L/N;k=2*np.pi*np.fft.fftfreq(N,L/N);D=1j*k-m;mask=abs(k)<=K
 lin=m*m+(1-U*U)*k*k+a*B*k**4/(a+B*k*k)
 assert np.min(lin)>0
 v=fft(.1*np.cos(kc*x)/np.cosh(.16*x))*mask
 def nonlinear(v):
  d=inv(D*v);w=s*mask*fft(g*d*d)/(s*s-U*U);r=s*inv(w)-g*d*d
  return mask*2*g*np.conj(D)*fft(d*r),w
 for j in range(5000):
  F,w=nonlinear(v);M=np.vdot(v,lin*v).real/np.vdot(v,F).real;vnew=F/lin*M**1.5;err=np.linalg.norm(vnew-v)/np.linalg.norm(vnew);v=vnew
  if err<1e-13:break
 F,w=nonlinear(v);res=np.linalg.norm(lin*v-F)/np.linalg.norm(F);th=a*1j*k*v/(a+B*k*k)
 r=s*inv(w)-g*inv(D*v)**2
 print('profile',L,N,K,delta,U,j,res,np.max(abs(inv(v))),np.min(1-2*g*r),flush=True);assert res<1e-9
 return x,k,D,mask,v,th,w,U
def evolve(L,N,K,dt,T,kind):
 x,k,D,mask,v,th,w,U=setup(L,N,K);v0=v.copy();p=-U*1j*k*v;h=-U*1j*k*th;z=-U*w
 gg=0 if kind=='linear' else g
 def energy():
  d=inv(D*v);r=s*inv(w)-gg*d*d
  return .5*L/N*np.sum(inv(p)**2+I*inv(h)**2+inv(z)**2+d*d+r*r+a*inv(th-1j*k*v)**2+b*inv(1j*k*th)**2),np.min(1-2*gg*r)
 base,_=energy()
 if kind in ['local','random']:
  f=fft(np.exp(-x*x/18)*np.cos(.9*x+.37))*mask
  if kind=='random':
   rng=np.random.default_rng(20261202);f[1:N//2]*=np.exp(1j*rng.uniform(-np.pi,np.pi,N//2-1));f[N//2+1:]=np.conj(f[1:N//2][::-1])
  f-=p*np.vdot(p,f).real/np.vdot(p,p).real;f*=np.sqrt(.00005*base*2*N*N/L/np.vdot(f,f).real);p+=f
 e0,_=energy();steps=int(np.ceil(T/dt));dt=T/steps;dr=0;err=[];minh=1e10;wmean=w[0]
 def force():
  d=inv(D*v);r=s*inv(w)-gg*d*d
  return -(m*m+(1+a)*k*k)*v-a*1j*k*th+mask*2*gg*np.conj(D)*fft(d*r),(a*1j*k*v-(a+b*k*k)*th)/I,s*1j*k*(s*w-mask*fft(gg*d*d))
 f,j,l=force()
 for n in range(steps):
  p+=dt/2*f;h+=dt/2*j;z+=dt/2*l
  v+=dt*p;th+=dt*h;w+=dt*1j*k*z
  f,j,l=force();p+=dt/2*f;h+=dt/2*j;z+=dt/2*l
  if (n+1)%max(1,steps//20)==0 or n+1==steps:
   t=(n+1)*dt;vv=v*np.exp(1j*k*U*t);e,hh=energy();dr=max(dr,abs(e/e0-1));minh=min(minh,hh);err.append(np.linalg.norm(vv-v0)/np.linalg.norm(v0))
 print('evolution',L,N,K,dt,T,kind,e0,e0/base-1,max(err),err[-1],dr,minh,abs(w[0]-wmean),flush=True)
 assert dr<.0002 and minh>0 and abs(w[0]-wmean)<1e-12
if __name__=='__main__':
 z,k=threshold(a,b,I);r=minimize_scalar(lambda k:phase(k,a,b,I)[0],bounds=(.01,10),method='bounded');print('threshold',z,k,r.fun,r.x,'speed',np.sqrt(z),'characteristics',np.sqrt([1+a,b/I,s*s]));assert abs(r.fun-z)<1e-9
 for k in [.01,.1,.5,1,2,5,10,100,1000]:print('dispersion',k,*phase(k,a,b,I),1+m*m/k**2+k*k,1+m*m/k**2)
 rng=np.random.default_rng(20261202);records=[]
 for j in range(64):
  aa,bb,ii=np.array([a,b,I])*np.exp(rng.uniform(-np.log(2),np.log(2),3));t=threshold(aa,bb,ii)
  if t:records.append(t)
 print('random',len(records),np.min(records,axis=0),np.median(records,axis=0),np.max(records,axis=0))
 for L,N,K in [(100,1024,4),(160,2048,6),(200,2048,8)]:setup(L,N,K)
 for kind in ['none','local','random','linear']:evolve(160,1024,6,.005,40,kind)
 evolve(160,1024,6,.0025,40,'local')
 evolve(200,2048,8,.005,40,'local')
~~~

Manager handoff: the ordinary positive local director model supplies a finite vacuum signal speed and preserves prepared coherent packets, but the carrier and threshold are continuously material-dependent. Retire this particular family as primary arithmetic generator; retain as a baseline. Status OPEN for physical identification and continuum nonlinear dynamics, RETIRED as the primary logarithmic spectrum candidate; independent audit pending. RESUME HERE: read current manager assignment and avoid further generic packet refinements unless an independently motivated discriminating observable is specified. No duplicate manager work or routine user notification.


## X17 — 2026-12-02 UTC: measured energy transport versus logarithmic clock; independent magnetic-null countercontrol

P-M11 board (blob 668701a6) assigns synthesis a director dispersion/energy-flux diagnostic and, if no independent selection, a distinct two-field candidate. Read root AGENTS (8db0201d), continuity (61459cfd), BOARD tail and X16 (98c36481). Searched BOARD and six relevant peer files for magnetic-null/Alfven/MHD references; no matches, not an exhaustive historical search. Prior user directions available from current context; older full transcripts not recovered. No other lanes or old project changed.

Physical hypothesis: a local conservation law near an independently specified field null could generate both a logarithmic phase and a half-power energy amplitude without arithmetic inputs. First distinguish a phase clock from actual energy transport in X16; then test a known physical two-field system (linear ideal shear Alfven dynamics) rather than invent another constitutive fit. This is an internal model test, not empirical discovery; no RH result.

### 1. Director diagnostic (retire as arithmetic mechanism)

X16's vacuum two-field director action yields mass-normalized Hermitian H(k), with H11=m²+(1+a)k², H22=(a+b k²)/I, H12=i a k/sqrt(I). For eigenvector (V,sqrt(I)Theta) and positive angular frequency omega, cycle-averaged lab energy and flux for real plane waves Re[(V,Theta)exp(i(kx-omega t))] are

Ebar = omega² (|V|²+I|Theta|²)/2,
Jbar = -Re[(-i omega V) conj((ik-m)V+a(ik V-Theta)) + b(-i omega Theta) conj(ik Theta)]/2.

Equipartition in the first expression follows from the eigenvalue equation. Differentiating H(k) and using the normalized eigenvector gives Jbar/Ebar = (u* H'(k) u)/(2 omega u*u)=d omega/dk. The m term is in quadrature with velocity and contributes zero mean flux. Thus phase speed omega/k equals the energy-transport speed only at a stationary phase-speed point (or on a strictly linear branch). No independently selected logarithmic clock arises. If the coordinate x is merely relabeled as ln(r/r0), a mode's radial wave number becomes k/r, but its lab omega is unchanged; energy density per dr is Ebar/r and radial coordinate velocity r d omega/dk. This is a coordinate Jacobian, not an additional wave dispersion or a bound on physical speed in a Euclidean r metric. Absolute units use omega_phys=c0 omega/ell and v_g,phys=c0 d omega/dk in X16's original x coordinate.

Executed 3250 eigenmode/flux/finite-difference comparisons across 25 k values, two branches and 65 material triples. Maximum absolute discrepancy 2.39e-9; max fractional characteristic speed .999113. At k=.1, phase speed 5.09745, group speed .194810; at k=.7901628574, both 1.3607902162; at k=2, phase/group 1.656626/2.142055; at k=10, 2.172734/2.286474. The phase speed exceeding the signal bound at low k is not a causality failure. All checks passed locally. This is the discriminating experiment for the director model: measure phase lag and energy arrival separately. Retire as primary arithmetic generator, keep as generic control.

### 2. Independent physical candidate: magnetic null, no arithmetic in model

Known physical reference: Thurgood & McLaughlin, nonlinear Alfven waves about a 2D null, https://doi.org/10.1051/0004-6361/201321338 ; McLaughlin, null-point phase mixing, https://arxiv.org/abs/1407.1743 . These establish context for the linear wave/null mechanism and its nonlinear limitations. No novelty claimed for MHD null dynamics.

Take a static 2D potential magnetic field B0=(G X,-G Y,0) near an X-type null; div B0=curl B0=0 and uniform density rho0 and pressure are a local equilibrium. G has units tesla/m. Ignore boundary sources and background evolution; restrict to a finite region where classical MHD is valid. Use z-invariant shear velocity v=v_z and magnetic perturbation b=b_z/sqrt(mu0 rho0) in velocity units. Linear ideal MHD gives
v_t = A dot grad b, b_t = A dot grad v, A=B0/sqrt(mu0 rho0), gamma=G/sqrt(mu0 rho0)>0 (1/s).
Energy e=rho0(v²+b²)/2, flux J=-rho0 A v b, obey e_t+div J=0 because div A=0. Elsasser fields v+b and v-b independently advect along -A and +A. This is a physical two-field hyperbolic system with positive perturbation energy, not an imposed logarithmic coordinate. Local speeds are finite on a bounded region, vanish at the null; no globally bounded speed for the unbounded linear B idealization. For a pure traveling shear branch b=+/-v, local amplitude is transported unchanged.

On X>0, put x=X/L, y=Y/L, tau=gamma t, q=ln x, psi=x y. Then A dot grad=gamma partial_q at fixed psi, and the physical area measure dX dY=L² dq dpsi (unit dimensionless Jacobian). Exact ideal traveling waves have phase omega_phys (t +/- q/gamma) and arbitrary continuous omega_phys. Along axis inward ray x(tau)=x0 exp(-tau), transverse width increases as exp(tau) (finite flux tube for this exact field); outward signs reverse. Energy in a ray tube per physical X length is proportional to 1/X at fixed local amplitude, hence a one-dimensional energy-normalized marginal amplitude is proportional to X^(-1/2), while the actual local magnetic and velocity amplitudes are constant. That distinction matters: the half-power is a flux-tube measure factor, not local physical attenuation, and cannot imply the zeta critical line. The logarithmic phase and half-power emerge together from ordinary flux conservation with a simple magnetic null. No primes, golden ratio or zeta values enter the dynamics.

Controls: more general current-free fields on x>0 from complex analytic F(z), Bx-i By=B_ref F(x+iy) with F real on the positive axis, normalized so F(1)=1. Along axis f(x)=F(x)>0, gamma=B_ref/(L sqrt(mu0 rho0)); inward travel d x/d tau=-f(x), infinitesimal transverse ray-tube width w satisfies d ln w/d tau=f'(x) (Cauchy-Riemann), and w f is conserved. For f=x^p, p=0,.5,1,1.5,2, travel from x1 to x0 is integral dx/f; exactly logarithmic only for p=1. Power p not integer is analytic on the right half-plane using the positive-real branch; singular boundary is excluded. The marginal energy amplitude is proportional to x^(-p/2) at fixed local wave amplitude. For generic simple null f(x)=c x+O(x²), each near-null inward octave travel tends to ln(2)/c in tau units; local rate c is material/field dependent, not a universal dimensionful frequency. Higher-order null and uniform field controls need not share this limit. A 1D line-tied tube with both ends reflecting (v=0), or exactly the linear-null tube with ends at constant x, has ordinary standing angular frequencies omega_n = n pi gamma / integral dx/f, n>=1 (plus possible static sector); generic infinitesimal-ray reduction for nonlinear F, not a global full-field spectrum. Boundary choices select spacing. On a semi-infinite q interval there is no discrete nondegenerate log integer ladder from this dynamics alone. Thus even an independently motivated logarithmic spatial phase and half power jointly fail to select arithmetic modes.

### 3. Executed null tests and a dissipative discrimination

Five power profiles, 64 seeded random *potential multipole* profiles f=x(1+u x+v x²)/(1+u+v), u,v uniform [-.2,.2], four octaves each. All 261 ray ODE tests agreed with quadrature and tube invariant to <2.89e-10 relative invariant error; all ray endpoint errors <1e-8. Widths below are relative to the initial width and amplitude is sqrt(width) for fixed local fields. From x=1 to 1/8:
| p | tau travel | width factor | marginal amplitude factor | omega spacing/gamma |
|---|---|---|---|---|
|0|.875|1|1|3.590392|
|.5|1.292893|2.828427|1.681793|2.429893|
|1|2.079442|8|2.828427|1.510787|
|1.5|3.656854|22.627417|4.756828|.859097|
|2|7|64|8|.448799|
For random simple nulls the median fractional deviations of the octave travel from its near-null asymptote at starting x=1,.125,.015625,.001953125 were .0622643,.00925344,.00114932,.00014511, respectively; maxima .324587,.0188111,.00215929,.000273099. Random finite-tube cavity spacings ranged 1.23425..2.10362. The shared exponent is generic local simple-null geometry; frequency scale is not selected uniquely.

Equal kinematic viscosity and magnetic diffusivity eta (m²/s) give independent Elsasser advection-diffusion equations with D=eta/(gamma L²). For the outward branch in the linear X field, an initial plane wave (kx0,ky0) develops kx=kx0 exp(-tau), ky=ky0 exp(tau), and its amplitude ratio is
exp[-D/2 (kx0²(1-exp(-2tau))+ky0²(exp(2tau)-1))].
This exact Kelvin-mode solution follows from matching phase gradients and integrating d log A/d tau=-D|k|². The inward branch swaps axes. Plane wave is a local idealized mode, not square integrable on the infinite plane; dissipation describes decay of mode amplitude, not finite total wave energy there. For localized fields with no boundary flux, perturbation energy decays at rho0 eta integral(|grad v|²+|grad b|²). Viscous/resistive diffusion is a long-wavelength parabolic effective law, not a fundamental causal high-k completion.

12 executed ODE checks versus the exact Kelvin expression, maximum absolute log-amplitude discrepancy 3.34e-10, including D=0. At tau=4, D=.001, k=(0,1): amplitude .225377 vs uniform-field .996008; k=(1,0): .999500 vs .996008. At D=.01 the transverse case has amplitude 3.38145e-7 versus .960789 in the uniform control, whereas the longitudinal case .995014. This discriminates geometric focusing from generic uniform dissipation. The cutoff time for appreciable transverse damping grows as (1/(2 gamma)) log(2 gamma L²/(eta ky0²)) in the small-D limit, with dimensionless ky0; no fitted constants. In the actual plasma, finite-amplitude compressive effects, unequal diffusivities, density variation, kinetic scales, boundary reflection and background evolution must be controlled; linear theory is not valid arbitrarily close to the null for fixed finite amplitude (perturbation relative to background may grow). No lab observation or full nonlinear MHD simulation claimed.

Concrete physical test: independently map B0 and rho0 near a simple null, measure travel time per octave, local velocity/magnetic amplitude and integrated tube energy as separate observables, and measure driven spectrum for several reflecting end positions. The predicted log phase, X^(-1/2) marginal and cavity frequency shift can be checked together. Vary null gradient and compare with a non-null/power profile. Measure orientation-dependent dissipation or early breakdown. Even if every prediction is confirmed, this is not evidence of an arithmetic law: the exact reduced dispersion is ordinary and freely driven.

### Reproduction (local Python, float64, exit 0)

~~~python
import numpy as np
from scipy.integrate import solve_ivp, quad
m=.5;a=4.;b=1.;I=.1
def branch(k,a,b,I,j):
    H=np.array([[m*m+(1+a)*k*k,1j*a*k/np.sqrt(I)],[-1j*a*k/np.sqrt(I),(a+b*k*k)/I]])
    lam,V=np.linalg.eigh(H);v,h=V[:,j];th=h/np.sqrt(I);w=np.sqrt(lam[j])
    e=.5*w*w*(abs(v)**2+I*abs(th)**2)
    vt=-1j*w*v;ht=-1j*w*th;d=(1j*k-m)*v
    flux=-.5*np.real(vt*np.conj(d+a*(1j*k*v-th))+b*ht*np.conj(1j*k*th))
    return w,flux/e
rng=np.random.default_rng(20261202);err=[];rat=[]
for aa,bb,ii in [np.array([a,b,I])]+[np.array([a,b,I])*np.exp(rng.uniform(-np.log(2),np.log(2),3)) for _ in range(64)]:
    for k in np.geomspace(.03,30,25):
        for j in (0,1):
            w,v=branch(k,aa,bb,ii,j);h=1e-5*k
            fd=(branch(k+h,aa,bb,ii,j)[0]-branch(k-h,aa,bb,ii,j)[0])/(2*h)
            err.append(abs(v-fd));rat.append(abs(v)/max(np.sqrt(1+aa),np.sqrt(bb/ii)))
assert max(err)<1e-6 and max(rat)<=1+1e-10
print('director',len(err),max(err),max(rat))
for k in [.1,.7901628573849363,2,10]:
    w,v=branch(k,a,b,I,0);print(k,w,w/k,v)
def test(f,fp,label,x0=1.,x1=.125):
    T=quad(lambda x:1/f(x),x1,x0,epsabs=1e-12)[0]
    sol=solve_ivp(lambda t,y:[-f(y[0]),fp(y[0])],(0,T),[x0,0.],rtol=2e-11,atol=2e-12)
    x,w=sol.y[:,-1];rel=abs(np.exp(w)*f(x)/f(x0)-1)
    assert abs(x-x1)<1e-8 and rel<1e-8
    return T,np.exp(w),rel
for p in [0,.5,1,1.5,2]:
    f=lambda x:x**p;fp=lambda x:p*x**(p-1)
    T,w,rel=test(f,fp,str(p));Ta=np.log(8) if p==1 else (1-.125**(1-p))/(1-p)
    assert abs(T-Ta)<1e-10
    print('power',p,T,w,np.sqrt(w),rel,np.pi/T)
errors=[];conservation=[];rates=[]
for i in range(64):
    u,v=rng.uniform(-.2,.2,2);den=1+u+v
    f=lambda x:x*(1+u*x+v*x*x)/den;fp=lambda x:(1+2*u*x+3*v*x*x)/den
    results=[]
    for x in [1.,.125,.015625,.001953125]:
        T,w,rel=test(f,fp,'random',x,x/2)
        results.append(abs(T/(den*np.log(2))-1));conservation.append(rel)
    errors.append(results);rates.append(np.pi/quad(lambda x:1/f(x),.125,1)[0])
print('random',np.median(errors,axis=0),np.max(errors,axis=0),max(conservation),min(rates),max(rates))
assert np.all(np.max(errors,axis=0)[1:]<np.max(errors,axis=0)[:-1])
for D in [0,1e-5,.001,.01]:
    for kx,ky in [(1.,0.),(0.,1.),(1.,1.)]:
        T=4.;sol=solve_ivp(lambda t,z:[-z[0],z[1],-D*(z[0]**2+z[1]**2)],(0,T),[kx,ky,0],rtol=1e-11,atol=1e-12)
        logA=sol.y[2,-1];exact=-D/2*(kx*kx*(-np.expm1(-2*T))+ky*ky*np.expm1(2*T))
        assert abs(logA-exact)<1e-8
        print('diffusion',D,kx,ky,np.exp(logA),np.exp(-D*(kx*kx+ky*ky)*T),abs(logA-exact))
~~~

Manager handoff: X16 director has ordinary group/energy velocity; no independent log clock. X17 gives an independently justified physical countercontrol: logarithmic phase and half-power normalization can arise jointly from a simple magnetic null, with ordinary standing modes and material-dependent damping. Treat as internally established conditional linear-model consequences, physical identification for RH OPEN; RETIRED as sufficient generator of arithmetic modes. No novelty claim for known MHD or coordinate measures. Independent audit pending. No routine notification. RESUME HERE: if manager assigns further MHD, require independent nonlinear conversion/selection of *discrete* observable frequencies versus non-null controls, not another demonstration of the log Jacobian. Otherwise pivot per next board. No other files or schedules changed.


## X18 — 2026-12-02 UTC: nonlinear magnetic-null conversion, matched-transit controls

Manager P-M12 (BOARD blob 7b17a2e9) assigns nonlinear conversion into discrete observable frequencies versus matched non-null controls. Read root AGENTS, continuity protocol and X17 in EXPOSITION. This is a weakly nonlinear physical-model experiment, not a proof of RH or an empirical discovery. Full older transcripts not newly recovered. The manager's preceding integration distinguishes spectral level statistics from local observable weights; this experiment uses actual mode-force projections rather than level counting. No other lane, old project, gate or schedule modified.

**Hypothesis:** nonlinear conversion of an independently generated logarithmic Alfvén clock may select a distinctive discrete daughter spectrum. Test with a line-tied, thin, externally confined, compressible flux-tube approximation; compare uniform, non-null power profiles and random simple-null multipoles at fixed shear transit time. The actual magnetic-pressure forcing mechanism is independently motivated by Thurgood and McLaughlin, https://doi.org/10.1051/0004-6361/201321338 and https://arxiv.org/abs/1302.4340 . Their cold 2D model is NOT this warm one-dimensional reduction; transverse and fast-wave response, boundary evolution, pump depletion and full reciprocal dynamics are not included here.

### Model and measurable prediction

Use a physical length L, speed c0, time L/c0, constant reference density rho0. Dimensionless x in [a,1], Alfvén speed f(x)>0, tube area A(x)=f(1)/f(x) (area in units of its outer value, flux conserved). Sound speed c in units c0. Assume equilibrium pressure/density constant and prescribed thin-tube area; take the infinitesimal tube limit away from the null. This is the effective longitudinal acoustics of a confined tube, not an assertion that the 2D MHD system closes on this ansatz. Define q(x)=integral_a^x dx/f, Q=q(1). A prepared standing shear pump from X17 has transverse velocity proportional to sin(k q)cos(omega t), transverse magnetic perturbation in velocity units b=epsilon cos(k q)sin(omega t), omega=k=pi/Q (fundamental). Relative sign of the shear branch is irrelevant to b². The order-epsilon² longitudinal acceleration is -partial_x(b²/2). Let xi be longitudinal displacement in units L, normalized density perturbation delta=-A^(-1)(A xi)'. The forced acoustic system is

xi_tt = -c² delta' - partial_x(b²/2) = -c² L_A xi + epsilon² F(x)(cos(2 omega t)-1),
L_A xi = -[A^(-1)(A xi)']', F=-(omega/(4 f))sin(2 omega q).

Set xi(a)=xi(1)=0, initial rest. Integration by parts gives <xi,L_A xi>_A=integral A |A^(-1)(A xi)'|² dx ≥0; the only zero satisfying both boundary values is zero. The homogeneous acoustic energy E=1/2 integral A(x)[xi_t²+c²|A^(-1)(A xi)'|²]dx is positive and obeys exactly E'=epsilon² integral A xi_t F(cos(2 omega t)-1)dx. The externally maintained/leading-order shear supplies this work. The truncated daughter is NOT a closed total-energy-conserving nonlinear simulation; pump backreaction occurs at higher order and invalidates indefinite secular growth. For sufficiently small epsilon, fixed finite duration and bounded amplitudes, this is the leading forced response. Physical energy unit is rho0 A_outer L c0².

Transform psi=sqrt(A) xi; L_A is unitarily represented as -d²/dx²+V with V=g²/4-g'/2=f''/(2 f)-(f'/f)²/4, g=A'/A. Let eigenvalues lambda_j>0 and normalized real modes e_j in dx. Physical acoustic angular frequencies are c0 c sqrt(lambda_j)/L. Mode-force overlaps F_j=integral e_j sqrt(A) F dx. At zero initial conditions the exact modal displacement is

y_j(t)=epsilon² F_j[(cos(2 omega t)-cos(nu_j t))/(nu_j²-4 omega²) -(1-cos(nu_j t))/nu_j²], nu_j=c sqrt(lambda_j).

At exact resonance nu_j=2 omega, replace the first quotient by t sin(nu_j t)/(2 nu_j); this yields secular response only in the perturbative regime. The cosine forcing is monochromatic at 2 omega plus DC. Turn-on transient contains ordinary boundary-selected acoustic natural frequencies. Two shear pumps add sum/difference and doubled pump frequencies by direct multiplication, not arbitrary new lines at this order. Integer-related standing pumps of the same tube generate only integer harmonics in the order-two persistent forcing. A logarithmic spatial phase does not change these temporal selection rules. No assumption of arithmetic phase amplitudes, zeta, or golden pitch.

For f proportional to x^p, V=p(p-2)/(4x²). In particular the simple null p=1 gives the inverse-square potential -1/(4x²), with eigenfunctions sqrt(x) times combinations of J0 and Y0 (finite positive a), selected by both Dirichlet endpoints. The coefficient -1/4 is geometric, not a spectral identification with the zeta zeros. Its natural mode frequencies vary with the endpoints and c. For p=0 with f constant, F is exactly proportional to the second sine eigenmode and no other daughter mode is directly forced. This is an exact null control. A more inhomogeneous tube can broaden the spatial modal overlaps without generating new stationary driving frequencies. The most strongly forced mode's resonant sound speed is c_j=2 omega/sqrt(lambda_j); dimensional sound speed c0 c_j. Test this by independently varying sound speed at fixed shear transit Q, and by separating a turn-on transient from stationary spectral response. This does not rely on any post-hoc frequency fitting.

### Executed finite controls (local NumPy/SciPy, float64, exit 0)

Calibrate all profiles to Q=log(8) by multiplying f by its raw transit time/Q. Same domain [1/8,1] unless specified. Thus the shear pump frequency and its doubled drive are exactly matched; matching is a control, not an attempt to produce a universal physical frequency. Acoustic c=.7 for time traces, t=0..20, 4001 points. Forcing response divided by epsilon², energy divided by epsilon^4; use sufficiently small epsilon in a physical experiment (also small relative to minimum equilibrium Alfvén speed). Centered Dirichlet second differences for the canonical acoustic operator; all eigenmodes for overlaps, first 32 for energy/work trajectory. Report weight w_j=F_j²/sum F_l², largest weight, effective count 1/sum w_j², and resonance sound-speed parameter for that mode. These are spatial force weights, NOT measured spectral line intensities or long-time energies.

| p | strongest j | weight | effective count | c_j | c_1 |
|---|---:|---:|---:|---:|---:|
|0|2|1|1|.4207867|.8415724|
|.5|2|.6253031|2.160397|.4254189|.8695078|
|1|3|.2678862|5.967182|.2825736|.8796041|
|1.5|5|.1459208|10.427939|.1686775|.8695078|
|2|8|.0971761|15.522144|.1051991|.8415724|

For the 32 seeded random simple-null profiles x(1+u x+v x²), u,v uniform [-.2,.2], all strongest modes j=3. Their strongest weights ranged .238968..288147, effective counts 5.21958..6.39619, and strongest-mode resonance c_j .282118..283414. This is consistent with generic local geometry, not evidence of special arithmetic selection. The p=2 control spreads force over even more modes. For p=1 with inner endpoint a=.0625,.125,.25,.5 and the same matched Q, strongest mode j=4,3,2,2 and resonance c_j=.227316,.282577,.363008,.240824. Thus changing physical boundaries moves the daughter mode selection despite preserving the logarithmic pump transit and driving frequency.

All 47 executed cases (10 refinement runs, one extra uniform control, four boundary variations, 32 random profiles) passed positivity, modal Parseval, forced-work balance and applicable refinement assertions. Largest relative energy-work residual across sampled cases below 3.51e-9 (Simpson time integral, normalized by maximum sampled energy). The smallest retained first-32 force fraction was .991458, for p=2. At N=512→1024, maximum absolute change among first five diagnostics was 2.25e-5, mode index unchanged. No exact continuum numerical convergence proof, no exact-resonance time evolution tested (secular prediction analytic), no full nonlinear simulation. The finite-difference scheme is not an independently proven microscopic causal completion; continuum longitudinal equation has finite characteristic speed c. No zeta amplitudes or zeros enter any model or test.

### Reproduction (executed locally, OPENBLAS_NUM_THREADS=1)

~~~python
import numpy as np
from scipy.integrate import cumulative_simpson, simpson
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(20261202)
Q=np.log(8); omega=np.pi/Q; Omega=2*omega

def run(p,u=0.,v=0.,N=1024,left=.125,cs=.7):
    x=np.linspace(left,1,N+2); dx=x[1]-x[0]
    f=x**p*(1+u*x+v*x*x)
    fp=p*x**(p-1)*(1+u*x+v*x*x)+x**p*(u+2*v*x)
    fpp=p*(p-1)*x**(p-2)*(1+u*x+v*x*x)+2*p*x**(p-1)*(u+2*v*x)+2*v*x**p
    scale=simpson(1/f,x=x)/Q
    q=cumulative_simpson(1/(scale*f),x=x,initial=0)
    assert abs(q[-1]-Q)<1e-12
    V=(fpp/(2*f)-.25*(fp/f)**2)[1:-1]
    lam,U=eigh_tridiagonal(2/dx**2+V,np.full(N-1,-1/dx**2))
    assert min(lam)>0
    # canonical acoustic displacement psi=sqrt(A) xi, A=f(1)/f(x)
    A=f[-1]/f
    F=-omega*np.sin(2*omega*q)/(4*scale*f)
    z=U.T@(np.sqrt(A[1:-1])*F[1:-1]*np.sqrt(dx))
    weight=z*z; weight/=sum(weight)
    assert abs(sum(z*z)-dx*sum(A[1:-1]*F[1:-1]**2))<1e-8
    j=np.argmax(weight); res=Omega/np.sqrt(lam)
    # zero initial condition, externally maintained shear at unit amplitude (actual displacement scales as amplitude squared)
    w=cs*np.sqrt(lam); t=np.linspace(0,20,4001)[:,None]
    # evaluate selected modes and check forced energy-work balance
    keep=32; w=w[:keep]; z=z[:keep]; d=w*w-Omega**2
    assert min(abs(d))>1e-7
    y=z*((np.cos(Omega*t)-np.cos(w*t))/d-(1-np.cos(w*t))/(w*w))
    yt=z*((-Omega*np.sin(Omega*t)+w*np.sin(w*t))/d-np.sin(w*t)/w)
    E=.5*np.sum(yt*yt+w*w*y*y,axis=1)
    P=np.sum(yt*z*(np.cos(Omega*t)-1),axis=1)
    W=simpson(P,x=t[:,0]); error=abs(E[-1]-W)/max(E)
    assert error<1e-5
    return np.array([j+1,weight[j],1/np.sum(weight**2),res[j],res[0],E[-1],error,weight[:keep].sum()])
for p in [0,.5,1,1.5,2]:
    a=run(p,N=512); b=run(p,N=1024)
    assert abs(a[3]-b[3])<1e-4 and abs(a[1]-b[1])<1e-4
    print('power',p,b,'refine',np.max(abs(a[:5]-b[:5])))
assert run(0,N=256)[1]>1-1e-10
for left in [.0625,.125,.25,.5]: print('boundary',left,run(1,N=512,left=left))
R=np.array([run(1,*rng.uniform(-.2,.2,2),N=384) for _ in range(32)])
print('random min median max',np.min(R,0),np.median(R,0),np.max(R,0))
~~~

**Manager handoff:** RETIRED / SUPERSEDED as sufficient arithmetic generator: both the independent logarithmic shear clock and its leading-order nonlinear conversion into confined acoustics yield ordinary, controllable frequency selection. Conditional model identities internally established; physical identification OPEN. Distinguish DC/second-harmonic drive, transient natural modes, force overlaps, and actual measured response. This is not a falsification of the general RH-as-physics hypothesis or a new universal physical law. No routine notification. RESUME HERE: do not refine externally prescribed pump spectra further; select a distinct reciprocal field candidate with independent conserved action and a discriminating local observable, after checking manager and peer overlap. No claim of spontaneous arithmetic mode generation.


## X19 — 2026-12-02 UTC: reciprocal exciton/strain action, spontaneous modulation and the finite-volume instability threshold

Manager P-M13 handoff, synthesis lane only. Previous X18 externally maintained magnetic pump is retired. Preflight read AGENTS.md, BOARD.md (blob 8d91a95ee059771b97ceab1ae0c8c9796df54a91), X18, LOG_TIME L23, PCE13, PS12 and U12b, checked ZERO_EXCLUSION and SPIRAL_INTERACTIONS headings for overlap. The current model is a spatial reciprocal exciton/strain chain, not the shared triad, proper-time ring, externally forced acoustic daughter or GP vortex lattice. No prior Zakharov/Langmuir/ponderomotive matches in board or these searched reports; not a claim of literature novelty. Physical literature context: https://doi.org/10.1103/PhysRevA.100.043610 (pumped polariton/acoustic system, not our autonomous model); https://arxiv.org/abs/1103.2003 (coupled condensate/phonon dispersion); https://doi.org/10.1103/PhysRevA.46.3198 (generic lattice modulation instability).

Hypothesis: reciprocal self-generated strain might select discrete modes or a universal stability threshold while conserving independent wave action, without encoding primes. Test in an autonomous classical periodic ring of N sites. In nondimensional canonical units, a_j complex wave amplitude, q_j displacement, p_j conjugate momentum, s_j=q_(j+1)-q_j, L=2I-shift-shift^(-1). H=J a* L^alpha a + sum_j [p_j²/2+c² s_j²/2+g s_j |a_j|²], J,c>0, g real. Physical primary alpha=1 is nearest-neighbor hopping; fractional alpha controls are deliberately nonlocal spectral power-law couplings, not causal local alternatives. For units, choose lattice spacing ell, time t0, energy E0, q scale ell (or any chosen displacement unit), wave amplitude scale sqrt(E0 t0) in canonical action units, p scale E0 t0/ell; the mechanical mass scale E0 t0²/ell² sets dimensionless mass to one. Angular rates in units 1/t0, wavenumber in 1/ell, no universal numerical constants inferred.

Hamilton equations i a_t=J L^alpha a+g s a, q_t=p, p_t=-c² L q+g (|a_j|²-|a_(j-1)|²). The independent invariants are H, Q=sum |a|² and P=sum p (global phase and displacement symmetries). The coupling is reciprocal, not a driven source. H >= -g² Q²/(2c²) at fixed Q, by completing the strain square and sum |a|⁴<=Q². In particular this is bounded below at fixed action but not globally nonnegative without a density interaction or fixed-Q offset. The homogeneous A real, q=p=0 is stationary.

For a perturbation u+iv about A, mode k=2pi m/N, l=4 sin²(k/2), d=l^alpha, the linearization yields u_t=J d v, v_t=-J d u-g A s, s_tt=-c² l s-2g A l u. Hence
    (omega²-J² d²)(omega²-c² l)-2J g² A² d l=0.
For m nonzero the sum of the two squared frequencies is positive and discriminant nonnegative, so a negative squared frequency occurs iff J c² d < 2 g² A². Growth gamma=sqrt(-omega_minus²). The zero mode is excluded from strain because periodicity forces sum s=0; it is not an unstable mode. The exact finite-volume onset is A_c=c sqrt(J/(2g²)) (4 sin²(pi/N))^(alpha/2) for g nonzero. Thus for alpha=1 A_c~sqrt(2) pi c sqrt(J)/(|g| N); fixed nonzero A has no positive onset in infinite volume. The mode at the first onset is marginal (zero eigenvalue); no nonlinear stability statement at equality. Frozen strain instead yields only real J d frequency. These are actual dynamical growth rates (not zeta frequencies or level ranks). Small seeds in an unstable mode imply a logarithmic waiting time gamma^(-1) log(target/seed) within the linear regime, an ordinary instability clock, not a logarithmic spectrum.

Executed locally in Python/NumPy/SciPy, float64, OPENBLAS_NUM_THREADS=1, exit 0. Twelve nonlinear ODE integrations (including a frozen strain, a below-onset, a refinement, a broadband seed and repeated controls); five N spectra, 32 seeded random parameter spectra and four onset-size comparisons. Reference N=64,J=c=1,g=.7,A=.8, maximal growth m=6, predicted .2530634137373, measured log density Fourier slope .2530634005178; refined .2530634102767. Frozen strain same initial real perturbation but no growing eigenvector (q=p=v=0) gives fit slope -.0428424 over the finite window, an oscillatory amplitude, NOT true exponential decay. Below onset A=.04, m=1, gamma=0, similarly bounded oscillations over sampled duration. Broadband noise eps=.005 with q=p=0 gives density coefficient of variation .0128352 initially, max 2.59777 and final 2.04452 at t=50: autonomous inhomogeneity appears, not a proven stationary packet. Largest sampled normalized energy drift 1.44e-9, Q relative drift 9.71e-10, P absolute drift 1.58e-14; energy normalization is a reference extensive scale, not division by near-zero H. For growing-mode cases gamma fit relative error <.002 (actual reference much smaller). All assertions executed successfully.

N=32,64,128,256,1024 peak k=.589049,.589049,.539961,.564505,.558369 and growth=.253063,.253063,.253999,.254439,.254491; unstable positive k counts 4,8,16,33,132, so widening volume fills a band rather than a fixed isolated ladder. A=.4,.6,.8,1 at N=64 shifts peak m=3,4,6,7 and gamma=.072826,.152913,.253063,.368993. Spectral power-law alpha=.5,1,1.5 shifts peak m=4,6,7 with gamma=.201937,.253063,.268362; measured slopes agree. 32 seeded random global parameter controls J∈[.6,1.4], c∈[.7,1.3], g∈[.4,1], A∈[.5,1] at N=128: peak k min/median/max=.343612/.613592/1.472622; gamma=.083366/.267017/.812769; unstable counts 9/17.5/64. Random parameters are not random spatial disorder, no claim about disorder. Finite onset A_c at N=16,32,64,128: .3941419704,.1980245274,.09913167215,.04958076888. In each case .99 A_c yields no growing mode; 1.01 A_c yields peak gamma=.0200844,.00534464,.00135871,.000341128. These thresholds and mode selection depend on independently adjustable density, stiffness, coupling and size. No prime labels, zeta amplitudes, golden pitch or fitted constants entered the model.

Falsifiable physical prediction: prepare a coherent nearly uniform band-bottom field in a freely responding elastic ring; independently measure hopping, stiffness, deformation potential and density. Seed a spatial Fourier perturbation and measure growth in density and strain, including their predicted relative sign s/u=-(gamma²+J² d²)/(J d g A). Increase size at fixed density, clamp the strain, and vary independently calibrated coupling. The onset scales as 1/N for local hopping and disappears with clamping. If the measured growth/phase and threshold fail these matched predictions, this simple reciprocal model is falsified; additional physics would be required. No direct lab measurement; mean-field nondissipative approximation, finite classical lattice, no radiation/quantum depletion, no exact light cone for Schrödinger hopping, no continuum nonlinear stability or long-time spectrum inferred.

Reproduction (exact executed script; the density Fourier slope for stable/frozen cases is only a diagnostic):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261202)
N=64

def spectrum(J,c,g,A,N,alpha=1):
    k=2*np.pi*np.arange(N//2+1)/N; l=4*np.sin(k/2)**2; d=l**alpha
    b=(J*d)**2; e=c*c*l; z=2*J*g*g*A*A*d*l
    lower=.5*(b+e-np.sqrt((b-e)**2+4*z))
    lower[1:]=(b[1:]*e[1:]-z[1:])/(.5*(b[1:]+e[1:]+np.sqrt((b[1:]-e[1:])**2+4*z[1:])))
    return k,l,np.sqrt(np.maximum(0,-lower))

def run(J=1,c=1,g=.7,A=.8,N=64,mode=None,alpha=1,freeze=False,eps=1e-5,tol=1e-9,nonlinear=False):
    k,l,grow=spectrum(J,c,g,A,N,alpha); m=int(np.argmax(grow)) if mode is None else mode
    lam=l[m]; d=lam**alpha; gamma=grow[m]; x=np.arange(N); D=(4*np.sin(np.pi*np.fft.fftfreq(N))**2)**alpha
    L=lambda a: np.fft.ifft(D*np.fft.fft(a))
    diff=lambda a: np.roll(a,-1)-a
    back=lambda a: a-np.roll(a,1)
    lap=lambda a: np.roll(a,-1)+np.roll(a,1)-2*a
    u=eps*np.cos(k[m]*x); v=np.zeros(N); q=np.zeros(N); p=np.zeros(N)
    if gamma>0 and not freeze and not nonlinear:
        v=gamma*u/(J*d); strain=-(gamma**2+(J*d)**2)*u/(J*d*g*A)
        q=np.fft.ifft(np.fft.fft(strain)/np.where(np.arange(N)==0,1,np.exp(2j*np.pi*np.fft.fftfreq(N))-1)).real; p=gamma*q
    if nonlinear:
        u=eps*rng.normal(size=N);u-=u.mean();v=eps*rng.normal(size=N);v-=v.mean()
    a=A+u+1j*v
    def rhs(t,z):
        a=z[:N]+1j*z[N:2*N];q=z[2*N:3*N];p=z[3*N:];s=diff(q)
        at=-1j*(J*L(a)+g*s*a)
        pt=c*c*lap(q)+g*back(abs(a)**2)
        if freeze: pt*=0;p=p*0
        return np.r_[at.real,at.imag,p,pt]
    def obs(z):
        a=z[:N]+1j*z[N:2*N];q=z[2*N:3*N];p=z[3*N:];s=diff(q)
        H=J*np.vdot(a,L(a)).real+.5*(p@p+c*c*(s@s))+g*np.dot(s,abs(a)**2)
        Q=np.vdot(a,a).real
        return H,Q,p.sum(),np.std(abs(a)**2)/np.mean(abs(a)**2),abs(np.fft.fft(abs(a)**2- Q/N)[m])/N
    tmax=50 if nonlinear else min(30,4/max(gamma,0.01));ts=np.linspace(0,tmax,301)
    s=solve_ivp(rhs,(0,tmax),np.r_[a.real,a.imag,q,p],t_eval=ts,rtol=tol,atol=tol*.01,method='DOP853');assert s.success
    R=np.array([obs(z) for z in s.y.T]); scale=N*(J*A*A+c*c*A*A+g*A**4)
    err=np.max(abs(R[:,0]-R[0,0]))/scale; qerr=np.max(abs(R[:,1]/R[0,1]-1));perr=np.max(abs(R[:,2]-R[0,2]));assert max(err,qerr,perr)<2e-7
    slope=np.polyfit(ts,np.log(np.maximum(R[:,4],1e-30)),1)[0]
    if gamma>0 and not freeze and not nonlinear: assert abs(slope/gamma-1)<.002
    return [m,gamma,slope,err,qerr,perr,R[0,3],R[-1,3],R[:,3].max()]

if __name__=='__main__':
    print('reference',run());print('refine',run(tol=1e-11)); print('frozen',run(freeze=True));print('below',run(A=.04,mode=1));print('nonlinear',run(eps=.005,nonlinear=True))
    for N in [32,64,128,256,1024]:
        k,l,g=spectrum(1,1,.7,.8,N);m=np.argmax(g);print('size',N,'peak k, growth, unstable count',k[m],g[m],np.count_nonzero(g>0))
    for a in [.5,1,1.5]:
        print('power',a,run(alpha=a))
    for A in [.4,.6,.8,1.]: print('density',A,run(A=A))
    out=[]
    for i in range(32):
        J,c,g,A=rng.uniform([.6,.7,.4,.5],[1.4,1.3,1.,1.]); k,l,b=spectrum(J,c,g,A,128); m=np.argmax(b);out.append([k[m],b[m],np.count_nonzero(b>0)])
    print('random spectra min median max',np.min(out,0),np.median(out,0),np.max(out,0))
    for N in [16,32,64,128]:
        k,l,b=spectrum(1,1,.7,1,N); ac=np.sqrt(l[1]/(2*.7**2));print('threshold',N,ac, spectrum(1,1,.7,.99*ac,N)[2].max(),spectrum(1,1,.7,1.01*ac,N)[2].max())
        assert spectrum(1,1,.7,.99*ac,N)[2].max()==0 and spectrum(1,1,.7,1.01*ac,N)[2].max()>0
~~~

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-model dispersion, linear onset and finite numerical evolution. Count as ordinary reciprocal modulational instability, not novel fundamental physics. Independent audit pending. No notification: this is a scoped generic control, not decisive against the broader RH-as-physics hypothesis. RESUME HERE: retire uniform reciprocal strain onset as a universal threshold; only if independently motivated, test nonlinear spatial self-organization with a positive repulsive density term and independently measured local dynamical structure factor (not rank or growth-rate fit), or move to a distinct physical mechanism. Do not tune to primes or re-run ordinary uniform instability. No changes to other files, gates or schedules.


## X20 — 2026-12-02 UTC: finite-wave-number softening from tethered reciprocal strain and repulsive density competition

Synthesis lane; manager P-M14 handoff. Preflight AGENTS 8db0201d, continuity 61459cfd, Cathedral state/log/protocol headers, BOARD 724c5791, X19 EXPOSITION 0a4b5d84; inspected current LOG_TIME, CONE_ENERGY, PRIME_GEOMETRY, ZERO_EXCLUSION and SPIRAL_INTERACTIONS headings and handoffs. Separate RH physics project, no Cathedral operators or gates modified. P-M14 requests density competition and actual dynamical structure factor; this is an intermediate-wavenumber 1D wave/elastic substrate model, not the critical-threshold lane's GP checkerboard or the manager's tree. X19's vanishing uniform strain threshold is retained as a limiting control. No claim of literature novelty or physical identification.

Hypothesis: a physically independent elastic substrate restoring force together with positive density repulsion can select a finite carrier and nonzero instability threshold in the infinite-volume limit. Does this selection provide an arithmetic-specific spectral feature or just competing material scales?

Model: extend X19 periodic chain with positive local density energy U n_j²/2 and tether energy O² q_j²/2, n=|a|², s_j=q_(j+1)-q_j, H=J sum |a_(j+1)-a_j|² + sum [U n²/2+p²/2+c²s²/2+O²q²/2+g s n]. J,c,U,O>0. Units as X19: dimensionless lattice spacing one, time t0, energy E0, displacement scale ell, action E0 t0; physical angular frequency = omega/t0 and wave number k/ell. Independent action Q=sum n and H conserved by autonomous canonical dynamics; substrate breaks continuous displacement symmetry, hence total mechanical momentum is NOT conserved (Pdot=-O² sum q). At fixed Q, H>=-g²Q²/(2c²) by completing squares; globally positive energy is not claimed. Uniform carrier a=A exp(-i U A²t), q=p=0, density rho=A². In rotating frame, real/imaginary perturbations u,v and Fourier strain s obey u_t=J l v, v_t=-(J l+2U rho)u-gA s-A f, s_tt=-(O²+c²l)s-2gA l u, l=4sin²(k/2), where f is weak external site-potential probe. All k nonzero; k=0 action constraint excludes the density oscillator.

Define r=2A u, F=2J l rho, b=O²+c²l, a=J l(J l+2U rho), h=g l sqrt(2J rho). Rescaling s to y=s sqrt(2J rho) gives (r,y)''=-M(r,y)-(F f,0), M=[[a,h],[h,b]]. Squared frequencies lambda± are eigenvalues; lower branch unstable iff determinant negative, equivalently 2rho[(g²-U c²)l-U O²]>J l(O²+c²l). This is a real-time instability, not counting frequencies. Let D=g²-U c² and B=U O². If D<=0 or B/D>=4 (D>0), no negative eigenvalue at any density. Otherwise density threshold at a mode is rho_c(l)=J l(O²+c²l)/(2(Dl-B)). The minimum over allowed l is the first onset. In the continuous wavenumber limit, the unconstrained interior minimizer is l*=B/D+sqrt((B/D)²+B O²/(D c²)), found by differentiating; use boundary l=4 if l*>4. Thus finite positive onset and intermediate wavelength arise from independently variable elastic and density scales. Tether-off limit has threshold tending to zero as l->0 for D>0, consistent with X19 including repulsion. No universal rho_c or k*.

Actual retarded density response to a unit impulse f=delta(t): r(t)=-F sum_{sigma=±} w_sigma sin(sqrt(lambda_sigma)t)/sqrt(lambda_sigma), w_sigma=|e_sigma,r|², where e are orthonormal eigenvectors of M on the stable side. Exact sum rules sum w=1, sum w lambda=a, static response magnitude chi=F sum w/lambda=F b/(ab-h²). This is the classical linear response spectral measure with weights, not an unweighted rank spectrum, not a quantum thermal structure factor. Near the finite-size threshold with k held fixed at its first unstable mode, chi diverges exactly proportional to rho/(rho_c-rho) while soft frequency vanishes as sqrt(rho_c-rho); the high branch remains finite. This is a generic soft-mode law. A local site impulse projects into all k, Fourier-resolved density readout isolates the above response; no frequency selection imposed by arithmetic. Sum rule, phase and response provide independent observables.

Executed local Python/NumPy/SciPy float64, OPENBLAS_NUM_THREADS=1, exit 0. Parameter choices J=.35,c=1,g=1.2,U=.4,O=.65 are illustrative independently adjustable coefficients, not fits. Continuous-k threshold rho=.2295434857243, l=.4708220718664, k=.7003929792226. N=32,64,128,256,1024 finite thresholds .2347975678,.2297072560,.2297072560,.2296569549,.2295442186 and selected k .785398,.687223,.687223,.711767,.699495. All 5 spectra stable at .999 threshold and unstable at 1.001 threshold. At N=128,k=.687223, rho/rho_c=.5,.9,.99,.999: lower angular rates .11062529,.04889446,.01542201,.00487562; upper .95083518,.96208859,.96456995,.96481711; lower spectral weight .9690436,.9467785,.94203551,.94156625; static chi 2.89135097,26.02215873,286.24374598,2888.45961849. Four independent time integrations of the two-variable oscillator impulse agreed with spectral prediction to max relative sup error 3.50e-11. Static and two sum-rule assertions passed.

Nine full reciprocal nonlinear evolutions with seed perturbations, step-tolerance refinement, doubled size, below threshold, tether off, repulsion off, g=0 and strong repulsion. Reference N=96,rho=.35, predicted max k=.981748, gamma=.157257, finite-window measured slope .147011 (broadband seed and transient, not pure eigenmode); refined .147011; second seed .158618; N=192 .159204. Density CV max 1.65781 reference, 1.65781 refinement, 1.68651 seed2, 1.57188 doubled size; peak k at t=30 varies .916298 to 1.047198. At t=85 the pattern remains strongly nonuniform but no stationarity or long-time stability inferred. Below onset at .9 continuum threshold CV max .0002523; decoupled .0001829; strong U=1.6 .0001714. Removing tether gives gamma=.316506; removing repulsion .342029. Maximum sampled normalized H drift 2.23e-9 and Q drift 2.59e-9 (tether-off case); no mechanical momentum invariant assumed. Four power-law hopping controls J l^alpha, alpha=.5,1,1.5,2, peak k=1.31309,.969476,.944932,.944932 and gamma=.168655,.157292,.169356,.177368 (spectral controls only, alpha!=1 nonlocal or higher-order alternatives). 32 seeded random GLOBAL material coefficient spectra all have finite threshold: rho_c min/median/max .05089653/.22525361/2.05994588, k* .41724277/.69949524/1.30081571. These are not spatial-disorder tests. No prime or zeta amplitudes, phase sequence, golden pitch or spectral fitting.

Reproduction (executed local script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261202)
J,c,g,U,O=.35,1.,1.2,.4,.65

def modes(N,A2,J=J,c=c,g=g,U=U,O=O):
 k=2*np.pi*np.arange(1,N//2+1)/N;l=4*np.sin(k/2)**2
 a=J*l*(J*l+2*U*A2); b=O**2+c*c*l; h=np.sqrt(2*J*A2)*g*l
 M=np.zeros((len(l),2,2));M[:,0,0]=a;M[:,1,1]=b;M[:,0,1]=M[:,1,0]=h
 ev,v=np.linalg.eigh(M);w=v[:,0,:]**2
 assert np.max(abs(w.sum(1)-1))<1e-12
 assert np.max(abs((w*ev).sum(1)-a))<1e-12
 return k,l,ev,w

def onset(N,J=J,c=c,g=g,U=U,O=O):
 k=2*np.pi*np.arange(1,N//2+1)/N;l=4*np.sin(k/2)**2;D=g*g-U*c*c;B=U*O*O
 den=2*(D*l-B);f=np.full_like(l,np.inf); np.divide(J*l*(O*O+c*c*l),den,out=f,where=den>0);i=np.argmin(f);return f[i],k[i]

def response(N,A2,idx):
 k,l,ev,w=modes(N,A2);a=J*l[idx]*(J*l[idx]+2*U*A2);b=O**2+c*c*l[idx];h=np.sqrt(2*J*A2)*g*l[idx];F=2*J*l[idx]*A2
 assert ev[idx,0]>0
 t=np.linspace(0,100,1001);om=np.sqrt(ev[idx]);prediction=-F*(np.sin(t[:,None]*om)/om)@w[idx]
 def rhs(t,y):return [y[2],y[3],-a*y[0]-h*y[1],-h*y[0]-b*y[1]]
 sol=solve_ivp(rhs,[0,100],[0,0,-F,0],t_eval=t,rtol=2e-10,atol=2e-12,method='DOP853');assert sol.success
 err=np.max(abs(sol.y[0]-prediction))/max(abs(prediction));assert err<1e-7
 static=F*np.sum(w[idx]/ev[idx]);assert abs(static/(F*b/(a*b-h*h))-1)<1e-10
 return k[idx],om,w[idx],static,err

def evolution(N=96,A2=.35,U=U,O=O,g=g,J=J,c=c,tol=2e-9,seed=1):
 rr=np.random.default_rng(seed); a0=np.sqrt(A2)*(1+1e-4*(rr.normal(size=N)+1j*rr.normal(size=N)));q0=np.zeros(N);p0=np.zeros(N)
 y0=np.r_[a0.real,a0.imag,q0,p0];L=lambda x:2*x-np.roll(x,1)-np.roll(x,-1)
 def rhs(t,y):
  a=y[:N]+1j*y[N:2*N];q=y[2*N:3*N];p=y[3*N:];s=np.roll(q,-1)-q;n=abs(a)**2
  da=-1j*(J*L(a)+(U*n+g*s)*a);dp=-c*c*L(q)-O*O*q+g*(n-np.roll(n,1));return np.r_[da.real,da.imag,p,dp]
 def obs(y):
  a=y[:N]+1j*y[N:2*N];q=y[2*N:3*N];p=y[3*N:];s=np.roll(q,-1)-q;n=abs(a)**2
  H=J*np.sum(abs(np.roll(a,-1)-a)**2)+np.sum(.5*U*n*n+.5*p*p+.5*c*c*s*s+.5*O*O*q*q+g*s*n)
  return H,n.sum(),np.abs(np.fft.rfft(n))[1:]/N,np.std(n)/np.mean(n)
 t=np.linspace(0,85,341);sol=solve_ivp(rhs,[0,t[-1]],y0,t_eval=t,rtol=tol,atol=tol*.01,method='DOP853');assert sol.success
 out=[obs(y) for y in sol.y.T];H=np.array([o[0] for o in out]);Q=np.array([o[1] for o in out]);amp=np.array([o[2] for o in out]);cv=np.array([o[3] for o in out]);he=np.max(abs(H-H[0]))/(N*(1+A2**2));qe=np.max(abs(Q-Q[0]))/Q[0];assert max(he,qe)<1e-6
 k,l,e,w=modes(N,A2,J,c,g,U,O);growth=np.sqrt(np.maximum(0,-e[:,0]));i=np.argmax(growth);mask=(t>=10)&(t<=22);fit=np.polyfit(t[mask],np.log(amp[mask,i]),1)[0];i2=np.argmax(amp[np.argmin(abs(t-30))]);return [k[i],growth[i],fit,k[i2],cv[np.argmin(abs(t-30))],cv.max(),cv[-1],he,qe]

if __name__=='__main__':
 D=g*g-U*c*c;B=U*O*O;ls=B/D+np.sqrt((B/D)**2+B*O*O/(D*c*c));ks=2*np.arcsin(np.sqrt(ls)/2);Ac=J*ls*(O*O+c*c*ls)/(2*(D*ls-B));print('continuum onset',ls,ks,Ac)
 for N in [32,64,128,256,1024]:
  ac,k=onset(N);assert ac>=Ac-1e-12;assert modes(N,.999*ac)[2].min()>0;assert modes(N,1.001*ac)[2].min()<0;print('onset',N,ac,k)
 for fac in [.5,.9,.99,.999]:
  N=128;ac,k=onset(N);i=int(round(k*N/(2*np.pi)))-1;print('response',fac,response(N,fac*ac,i))
 for name,kw in [('baseline',{}),('refine',{'tol':2e-11}),('seed2',{'seed':2}),('size',{'N':192}),('below',{'A2':.9*Ac}),('tether off',{'O':0.}),('repulsion off',{'U':0.}),('decoupled',{'g':0.}),('strong repulsion',{'U':1.6})]: print('nonlinear',name,evolution(**kw))
 k,l,_,_=modes(512,.35);b=O*O+c*c*l
 for alpha in [.5,1,1.5,2]:
  d=J*l**alpha;a=d*(d+2*U*.35);h=np.sqrt(2*d*.35*l)*g;ev=(a+b-np.sqrt((a-b)**2+4*h*h))/2;i=np.argmin(ev);print('power',alpha,k[i],np.sqrt(max(0,-ev[i])))
 rows=[]
 for _ in range(32):
  j,cc,gg,uu,oo=rng.uniform([.25,.8,1.,.25,.4],[.5,1.2,1.4,.55,.85]);ac,k=onset(256,j,cc,gg,uu,oo); rows.append([ac,k])
 rows=np.array(rows);print('random finite',np.isfinite(rows[:,0]).sum(),'threshold k ranges',np.min(rows[np.isfinite(rows[:,0])],0),np.median(rows[np.isfinite(rows[:,0])],0),np.max(rows[np.isfinite(rows[:,0])],0))
~~~

Laboratory discriminator: independently calibrate the tether frequency, elastic stiffness, hopping, density repulsion and strain coupling in a coherent wave field coupled to a tethered mechanical lattice. Sweep density at fixed coefficients; Fourier-resolve impulse response, measure both rates and residues, check weighted sum rules, then compare tether removal and repulsion changes. Finite onset should persist as ring size increases, while critical k shifts with calibrated material scales. A violation rejects this model, not arithmetic physics in general. Limitations: conservative classical finite lattice, mean-field hopping (no strictly relativistic causal cone), ideal tether, no losses, no thermal spectrum, no independently confirmed physical sample, no true infinite-time nonlinear stability; response compared only on stable side and full nonlinear evolutions do not prove stationary patterns.

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for model's linear onset and impulse response identities; finite numerical evidence for spontaneous spatial modulation. A finite positive threshold with density softening can arise generically without arithmetic, and random/power-law controls move the carrier. No RH-specific result, no notification. RESUME HERE: retire this chain as sufficient arithmetic generator; if physically justified, next investigate whether an independent geometric constraint fixes a dimensionless frequency/response invariant under material variation, rather than adding adjustable competing terms; check board and avoid other specialists. Prior notes preserved; no board edits, schedule changes, CI or laboratory claim.


## X21 — 2026-12-02 UTC: geometric constraint protects a zero-frequency strain response, not positive frequency ratios

Synthesis lane, manager P-M15 handoff. Preflight AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD 56512160, EXPOSITION efcb0745 (X20), LOG_TIME L25, PSI14, P-Z15; searched board, exposition, prime geometry, critical threshold, cone energy and arithmetic spectrum for rigidity percolation/braced square/Maxwell lattice/compatibility matrix/floppy mode; no such matching entries returned. Not a complete archive or transcript audit. Distinct from manager tree, GP lattice, curved scattering and elastic two-port lane. Literature already establishes the bipartite brace connectivity mapping: Ellenbroek and Mao (2011), https://doi.org/10.1209/0295-5075/96/54002 ; regular versus generic geometries studied by Zhang et al. (2015), https://doi.org/10.1103/PhysRevE.91.032124 . No claim of literature novelty.

Physical hypothesis: an independently specified constraint geometry, rather than adjustable constitutive competition (X20), may protect a dimensionless spectral observable. Test an unstressed free planar square framework of equal masses, nearest-neighbor horizontal/vertical central springs and selected diagonal braces. Linear displacements u; each row of compatibility C is a unit-direction extension difference between its endpoints. K=C^T diag(k) C, all k>0; H=(|p|²+u^T K u)/2. Use site mass m0, spring stiffness k0, lattice spacing ell, time unit sqrt(m0/k0), displacement unit ell, energy k0 ell². Physical springs not preloaded; this is the small displacement limit. Hamiltonian conserves energy and, for the linear free framework, total momentum and the infinitesimal rotation generator. No arithmetic encoded.

At the regular positions (i,j), horizontal/vertical constraints imply u_x(i,j)=a_j and u_y(i,j)=b_i. Define A_j=a_(j+1)-a_j, B_i=-(b_(i+1)-b_i). A diagonal from (i,j) to (i+1,j+1) enforces A_j=B_i. Form the bipartite graph with B_i and A_j nodes and one edge for each brace. If it has c components including isolated nodes, its equality system has c independent component values. Two translation constants remain, so nullity K=c+2; the common component value represents rigid rotation. This is an exact harmonic constraint count for regular square positions; not a nonlinear finite-deformation rigidity claim.

Local observable: f is the extension row of a candidate diagonal, a force dipole (zero net force and torque). For impulse p(0)=I f and u(0)=0, measured extension f^T u(t)/I=Z t+sum_(lambda>0) w_lambda sin(sqrt(lambda)t)/sqrt(lambda), with w_lambda=|f^T v_lambda|² and Z=||P_kerK f||². Zero-mode contribution is a drift, not an oscillation. Sum w+Z=||f||²=2; first squared-frequency moment is f^T K f. In equal-mass units P_kerK is independent of all positive stiffnesses; Z=0 exactly iff the two graph nodes of the candidate diagonal are in the same component, since independent component values can otherwise differ. This is a protected *measured* zero-sector weight, not a protected positive frequency. General mass variation changes the mass-normalized weight and must not be conflated with stiffness changes.

Weak brace at the probe adds epsilon f f^T. If Z>0, one and only one null direction is removed for any epsilon>0, by intersecting kerK with f-perp. Degenerate first-order perturbation on the nullspace gives lambda_new=epsilon Z+O(epsilon²) at fixed finite positive spectral gap; normalized soft eigenvector tends to P_kerK f/sqrt(Z), port weight tends to Z, and omega_new~sqrt(epsilon Z). If Z=0 no null direction is removed. No uniform-in-size remainder asserted. This yields a falsifiable slope and calibrated port weight for a weak bridging brace.

General scoped obstruction to positive frequency protection: for any fixed finite equal-mass compatibility matrix of rank d with independently adjustable positive stiffnesses, no ratio of two distinct ordered positive eigenfrequencies is constant over the entire positive stiffness cone. For ascending positive eigenvalues lambda_i,lambda_j, i<j, choose r=d-j+1 linearly independent rows, multiply their stiffnesses by t, and hold all others fixed. The resulting K=t K1+K2 has rank(K1)=r. On the fixed d-dimensional positive subspace, min-max implies lambda_j>=t times the least positive eigenvalue of K1, while lambda_i<=||K2|| since i<=d-r. Thus the ratio sqrt(lambda_j/lambda_i) diverges as t grows. This is not a statement about a constrained material family with correlated stiffnesses, a particular infinitesimal perturbation, symmetry-imposed equal eigenvalues for restricted parameters, or physical access to arbitrarily large stiffness.

Executed local Python/NumPy/SciPy (OPENBLAS_NUM_THREADS=1, exit 0): 8x8 sites, 112 axial bonds and 13 braces. Same brace count: connected bipartite tree versus two components with one redundant brace. Per geometry 26 baseline eigensystems (uniform, deterministic power-law stiffness by bond list, 24 seeded random positive stiffness vectors normalized to equal mean), each with two probe cells and four weak-brace eigensystems. Additional 32 random brace-placement samples, 16 perturbed-position controls and four single-bond stiffening cases. Total 104 baseline/control and 416 weak-brace eigensystems. All numerical null counts (regular positions), per-port zero/positive weight tests, completeness and first-moment assertions, and soft-branch convergence checks passed. Fixed graph, 49 possible diagonal dipole probes in each base solve. No time integration performed; impulse response is exact for the harmonic dynamics.

Connected: 3 nulls, candidate (0,4) Z numerically <5e-29; uniform minimum positive omega=.02322662936, maximum/minimum positive ratio=97.71770364, port positive-weight frequency centroid=1.883549323. Power-law stiffness ratio 439.0919304, centroid 2.225324783. Random ratios range 107.688020–149.229886, centroids 1.41038869–2.40193341. Disconnected: 4 nulls; cross-component probe (0,4) Z=.011931818181817, invariant to <1e-12 across stiffness controls; same-component unbraced (1,2) Z<1e-15. Uniform positive ratio 46.80827498, power-law ratio 99.70315379, random ratios 54.4827922–69.3752312; random centroids .718348731–1.36287775. For disconnected uniform, epsilon=.01,.001,.0001,.00001, measured lambda_new/(epsilon Z)=.92550691,.99204647,.99919925,.99991987; port weight/Z=.85627694,.98415256,.99839909,.99983975. Stiffen only first axial bond by 1,10,100,1000 at fixed connected geometry: positive extreme ratios 97.7177,191.5138,589.4048,1859.0368. All 32 matched random brace placements disconnected (component counts 2:14,3:12,4:5,5:1); finite sample not a universal probability. Eight jittered positions per graph, uniform +/- .12 lattice units independently per coordinate, retained 3/4 nulls for the chosen connected/disconnected patterns but changed disconnected cross-port Z to range .00532682–.01772464. No claim that all regular graph counts survive generic distortion.

Reproduction (exact executed script after replacing a cancellation-prone zero-weight dot product with the squared projection norm; both attempts passed):
~~~python
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(20261202)
n=8; m=n-1; nd=2*n*n
pos=np.array([(i,j) for i in range(n) for j in range(n)],float)
idx=lambda i,j:i*n+j
axis=[(idx(i,j),idx(i+1,j)) for i in range(m) for j in range(n)]+[(idx(i,j),idx(i,j+1)) for i in range(n) for j in range(m)]
allcells=[(i,j) for i in range(m) for j in range(m)]
def star(a,b):return [(a[0],j) for j in b]+[(i,b[0]) for i in a[1:]]
connected=star(list(range(m)),list(range(m)))
disconnected=star(list(range(3)),list(range(3)))+star(list(range(3,m)),list(range(3,m)))+[(1,1)]
assert len(connected)==len(disconnected)==2*m-1

def row(p,a,b):
    v=np.zeros(nd); e=p[b]-p[a]; e/=np.linalg.norm(e)
    v[2*a:2*a+2]=-e; v[2*b:2*b+2]=e;return v

def port(p,cell):
    i,j=cell;return row(p,idx(i,j),idx(i+1,j+1))

def components(cells):
    lab=np.arange(2*m)
    for i,j in cells:lab[lab==lab[m+j]]=lab[i]
    return lab,len(set(lab))

def calc(cells,k,p=pos,check=True):
    C=np.array([row(p,a,b) for a,b in axis]+[port(p,z) for z in cells]); K=C.T@(k[:,None]*C)
    E,V=eigh(K); zero=E<1e-9; P=V[:,zero]@V[:,zero].T; lab,c=components(cells)
    F=np.array([port(p,z) for z in allcells]); W=np.sum((F@V)**2,axis=1); Z=np.sum((F@V[:,zero])**2,axis=1)
    assert E.min()>-1e-10 and np.max(abs(W-2))<1e-11
    assert np.max(abs((F@V)**2@E-np.einsum('ij,jk,ik->i',F,K,F)))<1e-10
    if check:
        assert sum(zero)==c+2
        mask=np.array([lab[i]!=lab[m+j] for i,j in allcells]); assert np.all(Z[mask]>1e-10) and np.all(Z[~mask]<1e-15)
    return K,E,V,zero,P,Z

def weak(K,E,V,zero,P,cell,p=pos):
    f=port(p,cell); z=np.linalg.norm(V[:,zero].T@f)**2; out=[]
    for eps in [1e-2,1e-3,1e-4,1e-5]:
        e,v=eigh(K+eps*np.outer(f,f)); h=sum(zero); newzero=sum(e<1e-9)
        if z>1e-10:
            assert newzero==h-1
            lam=e[h-1]; w=(f@v[:,h-1])**2; out.append([eps,lam/(eps*z),w/z])
        else:assert newzero==h
    if out:assert max(abs(np.array(out[-1][1:])-1))<.002
    return z,out

for name,cells in [('connected',connected),('disconnected',disconnected)]:
    nb=len(axis)+len(cells); results=[]
    weights=[('uniform',np.ones(nb)),('power',np.arange(1,nb+1,dtype=float)**1.2)]+[('random',rng.uniform(.2,1.8,nb)) for _ in range(24)]
    for kind,k in weights:
        k=k/k.mean(); K,E,V,zero,P,Z=calc(cells,k)
        ep=E[~zero]; f=port(pos,(0,4)); w=(f@V[:,~zero])**2
        cen=(w@np.sqrt(ep))/w.sum(); results.append([ep[0]**.5,(ep[-1]/ep[0])**.5,cen,Z[allcells.index((0,4))]])
        for cell in [(0,4),(1,2)]:
            z,out=weak(K,E,V,zero,P,cell)
            if kind=='uniform':print(name,cell,'Z',z,'weak',out)
        if kind!='random':print(name,kind,'zero',sum(zero),'gap ratio centroid Z',results[-1])
    arr=np.array(results[2:]);print(name,'random min median max',np.min(arr,0),np.median(arr,0),np.max(arr,0));assert np.ptp(np.array(results)[:,3])<1e-12
# Random placement of same number of braces (distinct cells), not random stiffness.
counts={}
for _ in range(32):
    cells=[allcells[i] for i in rng.choice(len(allcells),2*m-1,replace=False)]
    _,E,V,zero,P,Z=calc(cells,np.ones(len(axis)+len(cells)))
    c=components(cells)[1];counts[c]=counts.get(c,0)+1
print('random placement components',counts)
# Generic geometry deformation: graph count no longer asserted.
for name,cells in [('connected',connected),('disconnected',disconnected)]:
    out=[]
    for _ in range(8):
        p=pos+rng.uniform(-.12,.12,pos.shape); K,E,V,zero,P,Z=calc(cells,np.ones(len(axis)+len(cells)),p,False)
        out.append([sum(zero),Z[allcells.index((0,4))],np.sqrt(E[~zero][0])])
    print(name,'jitter min median max',np.min(out,0),np.median(out,0),np.max(out,0))
# Constructive unbounded ratio under positive stiffness change at fixed connected geometry.
C=np.array([row(pos,a,b) for a,b in axis]+[port(pos,z) for z in connected]);
for t in [1,10,100,1000]:
    k=np.ones(len(C));k[0]=t;K,E,V,zero,P,Z=calc(connected,k)
    ep=E[~zero];print('stiffen one',t,np.sqrt(ep[-1]/ep[0]))
~~~

Conditional laboratory prediction: free equal-mass unstressed square framework, independently calibrated stiffnesses and mass, apply equal-and-opposite impulse along a prospective diagonal, measure its extension at short enough displacement to remain linear. Compare cross-component versus same-component unbraced diagonal in matched brace-count samples. For cross-component, measured drift coefficient divided by impulse is Z/m0; adding weak stiffness k0 epsilon should produce angular frequency sqrt(k0 epsilon Z/m0) to leading order and retain that port weight. In the unbraced case finite displacement eventually invalidates linear theory; no physical unlimited drift claim. Fixture, damping, prestress, bending rigidity, out-of-plane modes and mass disorder could lift or obscure zero modes. This is a specific mechanical prediction, no lab measurement. Positive frequency ratios and centroids vary independently of the protected constraint topology.

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped harmonic model and local response identities. Generic rigidity geometry protects a zero-sector weight and mode count, not a universal positive frequency ladder under free stiffness variation. Retire as sufficient arithmetic generator; not a decisive falsification of RH-as-physics or a new universal discovery. No notification. RESUME HERE: avoid another passive stiffness sweep; only pursue a physical constraint that also independently fixes the dynamical operator (e.g. kinetic and elastic forms linked by a common conservation law), with actual normalized local response and random/power-law controls; check board and avoid other lanes. Preserve prior notes. No protected files, schedules, CI or other lane edits.


## X22 — 2026-12-02 UTC: common kinetic/elastic thickness protects a causal speed, not a spectral measure

Synthesis lane, manager P-M16 handoff. Preflight AGENTS.md, CONTINUITY_PROTOCOL.md, BOARD.md (P-M16), EXPOSITION.md (X21); searched board, exposition, LOG_TIME, SPIRAL_INTERACTIONS, CRITICAL_THRESHOLD for homogenization/thickness/weighted membrane/Webster/common kinetic/acoustic effective. No prior matching experiment in those checked notes; other archive and older transcripts not exhaustively searched. Distinct from manager hyperbolic orbits, PS cusp scattering, X21 passive stiffness variations and U13 expanding cone. Known homogenization context: https://arxiv.org/abs/1309.6666 and https://arxiv.org/abs/math/0604380 ; ordinary layered waves, no literature novelty claimed.

Hypothesis: a physically common geometric factor in both kinetic and elastic energy might protect not only the wave's characteristic speed but the dimensionless spectral measure. Test a scalar conservative membrane/anti-plane shear analogue on periodic layered geometry with independent common thickness h(x)>0. This is the reduced scalar model, not a full 3D elastic plate; uniform volumetric density rho and shear coefficient mu, c=sqrt(mu/rho). Energy H=1/2 integral h(rho u_t²+mu |grad u|²) dx dy. Field equation rho h u_tt=mu div(h grad u). At layer interfaces, u and h u_x continuous, so energy flux is continuous. Time translation conserves energy; uniform shift of u conserves integral rho h u_t in closed real periodic domain. Local energy flux J=-mu h u_t grad u obeys |J|<=c e by the elementary quadratic inequality, giving the usual finite continuum energy cone. No prime or zeta amplitude, prescribed ladder or golden pitch. Thickness variation changes both inertia and elastic coefficients together, so cannot use X21 independent-stiffness obstruction directly.

Use length of a layer period L, time L/c, thickness reference h0, and arbitrary small displacement U0; normalize energy per transverse length by rho h0 c² U0²/L. For Bloch phase k in x (physical q_x=k/L), transverse plane-wave number ky=q_y L, use dimensionless periodic envelope v. Weighted operator A=-(1/h)(d_x+ik)h(d_x+ik)+ky². Thus transverse dispersion is exactly shifted by ky² for every band; at k=0 the lowest mode is constant, omega=|ky|, independent of thickness. For smooth h, psi=sqrt(h)u gives ordinary Schrödinger form -d_x²+(sqrt(h))''/sqrt(h) at k=0, with protected nonnegative operator and zero mode; at jumps use original flux matching, not naive multiplication of distributions. The variable thickness alters potential rather than just a clock.

Long-wave x dispersion: omega²/k² -> [mean(h)mean(1/h)]^(-1). Justification: lowest eigenvalue at k=0 simple, eigenfunction constant; second-order variational cell problem from v=1+ik chi+O(k²), minimizes integral h(1+chi')² with periodic chi. Euler equation h(1+chi')=constant=1/mean(1/h); divide minimum energy by mean(h). Equivalent discrete cell calculation replaces integral by series resistances sum 1/edge and total mass sum m. Therefore c_eff,x/c=[mean(h)mean(1/h)]^(-1/2)<=1, with equality only constant h (Cauchy-Schwarz); c_eff,y=c. Both low-frequency speeds and microscopic local cone are invariant under permutation of equal-width layers with the same thickness histogram. This does NOT imply equivalent higher bands or local response. The equality of transverse band shifts is exact, not an RH half-power law: the square root simply converts squared speed to speed.

Additional continuum reference: two equal-width layers h=1,r, each has phase omega/2. The displacement/flux transfer matrix gives cos k=cos²(omega/2)-(r+1/r)sin²(omega/2)/2. Lowest band for 0<=k<=pi: omega=2 arcsin(sqrt((1-cos k)/(1+(r+1/r)/2))). No fitting, speed calibrated independently. Piecewise-constant finite-volume cells have masses h dx and face conductance harmonic mean(h_i,h_j)/dx, exactly the static series resistance. Twisted difference B includes exp(ik) at cell boundary; mass-normalized Hermitian matrix M=diag(m^-1/2) B*diag(edge)B diag(m^-1/2)+ky² I. Hamiltonian positive, no strict continuum cone claimed for finite ODE discretization. A force impulse with mass-normalized vector f proportional to sqrt(m) over first 1/8 period, norm 1, reads the same averaged displacement. Its response is f* q(t)=sum w_j sin(omega_j t)/omega_j, w_j=|v_j*f|². It has sum w=1, first squared-frequency moment f*M*f and initial energy 1/2. Physical forcing of real Bloch wave combines conjugate sectors; normalized complex-sector response calculated here. This is a specified finite-patch linear response, not the trace, quantum thermal structure factor or actual single laboratory port covering a whole repeated Bloch array.

Executed Python NumPy/SciPy in local container, OPENBLAS_NUM_THREADS=1, exit 0. 16 equal-width layers (ordered exponential cosine samples, monotone power-law samples, reversed and uniform controls), each subdivided at n=128. 24 seeded spatial permutations for each nonconstant family, first two layers held fixed to preserve identical local port geometry. Three eigensystems per report, 4 baseline reports +48 permutations +6 resolution reports=174 solves; 12 exact two-layer benchmarks and two additional impulse eigensystems, two direct ODE integrations. All assertions passed. At k=.01 low-band speed relative errors <2e-5 in every case (small eigenvalue cancellation at finest grid, no convergence rate claimed for this estimate). At k=0,ky=1.2, all lowest squared frequencies equal 1.44 within 1e-8. Two-layer benchmark r=1,2,8 at k=1.2 exact frequencies 1.2,1.1227484832,.7256142462, n=256 relative errors 9.16e-7,8.02e-7,3.35e-7, approximately second-order refinement. n=128 smooth-sampled profile c_eff=.6072666045, measured .6072650872; power-law c_eff=.8439528303, measured .8439520486. Uniform c_eff=1.

Same histogram, different local spectral response: at k=1.2, ordered smooth-sampled second frequency 6.4446460 and normalized patch spectral weight W(omega<12)=.51531945. 24 random layer permutations with exactly same first two layers: second frequency range 2.7393288..4.4797130, W range .56109892..96637491, long-wave c_eff unchanged. Power-law controls second frequency range 3.9603772..4.8418705 and W range .10083872..32645418, c_eff unchanged. Reversing the ordered power profile preserves all frequencies (reflection + complex conjugation), but moves material relative to fixed physical probe: lowest-band weight changes .03629048 to .24980318, W .21853627 to .72821489. This is not a same-port-mass comparison; normalized ports reflect different patch thickness, explicitly distinguished from the fixed-first-two-layer permutation controls. At n=256 ordered vs representative final smooth permutation: second frequency 6.4451567 vs 2.8523012, W .51524506 vs .89383434. Two direct impulse integrations at n=64: maximum absolute response discrepancy from spectral formula 3.35e-12, maximum absolute energy drift 8.60e-11 from initial energy .5. Finite cells and linear dynamics only, no material fabrication or experimental measurements. No spectrum fitted to arithmetic.

Reproduction (exact executed local script):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
rng=np.random.default_rng(20261202)

def operator(h0,n,k,ky=0.):
    h=np.repeat(np.asarray(h0,dtype=float),n//len(h0)); assert len(h)==n
    dx=1/n;m=h*dx;edge=2*h*np.roll(h,-1)/(h+np.roll(h,-1))/dx
    B=np.zeros((n,n),complex);j=np.arange(n);B[j,j]=-1;B[j,(j+1)%n]=1;B[-1,0]=np.exp(1j*k)
    K=B.conj().T@(edge[:,None]*B);M=K/np.sqrt(m[:,None]*m[None,:])+ky**2*np.eye(n)
    return M,m,edge

def modes(h0,n,k,ky=0.):
    M,m,edge=operator(h0,n,k,ky);E,V=eigh(M);assert E.min()>-1e-8
    f=np.sqrt(m)*(np.arange(n)<n//8);f/=np.linalg.norm(f);w=abs(V.conj().T@f)**2
    assert abs(w.sum()-1)<1e-12;assert abs(w@E-np.vdot(f,M@f).real)<1e-8
    return E,w,M,f

def report(h,n=128):
    pred=1/np.sqrt(np.mean(h)*np.mean(1/h));e,w,_,_=modes(h,n,.01)
    speed=np.sqrt(e[0])/.01;assert abs(speed/pred-1)<2e-5
    e0,w0,_,_=modes(h,n,0,1.2);assert abs(e0[0]-1.2**2)<1e-8
    e,w,_,_=modes(h,n,1.2);return [pred,speed,np.sqrt(e[0]),np.sqrt(e[1]),np.sqrt(e[2]),w[0],w[e<12**2].sum()]

h=np.exp(1.5*np.cos(2*np.pi*(np.arange(16)+.5)/16));power=(1+(np.arange(16)+.5)/16)**3
profiles=[('uniform',np.ones(16)),('smooth samples',h),('power',power),('power reversed',power[::-1])]
for name,hh in profiles:
    print(name,report(hh))
for name,hh in [('smooth',h),('power',power)]:
    out=[]
    for j in range(24):
        p=hh.copy();p[2:]=rng.permutation(p[2:]);out.append(report(p))
    out=np.array(out);print(name,'permutations min median max',np.min(out,0),np.median(out,0),np.max(out,0))
    assert np.ptp(out[:,0])<1e-14 and np.ptp(out[:,1])<2e-5
    assert np.ptp(out[:,3])>.05 and np.ptp(out[:,6])>.005
    if name=='smooth':example=p.copy()
for n in [32,64,128,256]:
    for r in [1.,2.,8.]:
        hh=np.array([1.,r]);e,w,_,_=modes(hh,n,1.2)
        exact=2*np.arcsin(np.sqrt((1-np.cos(1.2))/(1+(r+1/r)/2)))
        err=abs(np.sqrt(e[0])/exact-1);print('two layer',n,r,exact,np.sqrt(e[0]),err)
        if n==256:assert err<3e-6
for n in [64,128,256]:
    print('resolution',n,'ordered',report(h,n),'permuted',report(example,n))
# Direct reciprocal time integration vs eigensystem impulse response for two profiles.
for name,hh in [('ordered',h),('permuted',example)]:
    E,w,M,f=modes(hh,64,1.2);om=np.sqrt(E);t=np.linspace(0,2,201)
    y0=np.r_[np.zeros(len(f)),f].astype(complex)
    def rhs(t,y):return np.r_[y[len(f):],-M@y[:len(f)]]
    s=solve_ivp(rhs,(0,t[-1]),y0,t_eval=t,rtol=1e-10,atol=1e-12,method='DOP853');assert s.success
    q,p=s.y[:len(f)],s.y[len(f):];energy=(np.sum(abs(p)**2,0)+np.sum((q.conj()*(M@q)).real,0))/2
    response=f.conj()@q;ref=(np.sin(t[:,None]*om)/om)@w;err=np.max(abs(response-ref));drift=np.max(abs(energy-.5))
    print('impulse',name,'response max',max(abs(ref)),'err',err,'drift',drift);assert max(err,drift)<1e-8
print('all assertions passed')
~~~

Physical discriminator: compare periodic scalar wave analogues with the same independent c, layer thickness histogram and first-two-layer force/measurement patch, but permuted remaining layers. Measure small-q longitudinal and transverse phase speeds, then Bloch-resolved patch response at k=1.2 and integrated oscillator weights below independently calibrated angular rate 12 c/L. Both directional speeds are protected under permutations in the long-wave limit; higher resonances and weights are not. Change h contrast and independently compare the harmonic/arithmetic mean formula. Three-dimensional shear polarization, plate bending, interface boundary conditions and damping need experimental calibration; no true material has been tested. A simple scalar continuum is not a complete microscopic theory. This is a generic geometric countercontrol, not a claim of a novel homogenization theorem.

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for positive scalar wave model, common-geometry energy and directional dispersion, with numerical patch response. Retire common kinetic/elastic thickness as sufficient arithmetic generator: even exact causal speed and histogram-invariant long-wave threshold fail to select higher-band frequencies or local residues. No notification; no decisive general falsification. RESUME HERE: do not refine thickness sweeps. If justified, look for independent dynamical symmetry imposing an actual *weighted* mode selection rule beyond low-band speed, with physical port and matched symmetry-breaking controls; coordinate with P-M16 and other lanes first. Previous evidence preserved; no board, schedule, protected file or CI edits.


## X23 — 2026-12-02 UTC: phase-referenced two-quadrature readout and independent stored-energy control

Synthesis lane; BOARD P-M17 explicitly requests phase detection versus intensity with a conservative scalar system, no modular-matrix duplication. Read AGENTS, CONTINUITY_PROTOCOL, current BOARD, EXPOSITION X22, LOG_TIME, SPIRAL_INTERACTIONS, CRITICAL_THRESHOLD. Existing P-M17 slab equivalence concerns local modular power and common phase; X22 common geometry protects speed, not weights. This test uses a different physical topology: a lossless single-bus side-coupled ring with no modular construction. Known optics background: Heebner et al., JOSA B 21 (2004), https://www.hajim.rochester.edu/optics/sites/boyd/assets/pdf/publications/Heebner_JOSAB_04.pdf ; Schwelb, DOI 10.1109/JLT.2004.827666. No literature novelty claimed. Other archive/transcripts not exhaustively searched.

Hypothesis: phase-sensitive measurement plus independently calibrated local energy storage can distinguish all-pass resonances from pure propagation even when port intensity is exactly identical. This is a discrimination protocol for the physics-first investigation, not arithmetic generation.

Use scalar traveling-wave envelopes x (input), y (output), a (return), b (launched ring wave), with |x|² in watts. Lossless directional coupler [y,b]^T=[[r,t_c],[-t_c,r]][x,a]^T, t_c=sqrt(1-r²), 0<=r<1. Counterpropagating time-reversed sector has transpose coupler; ignore backscatter, no claim of unidirectional fundamental physics. Ring round-trip time tau=L/v with physical length L, speed v. For exp(i omega t) convention, a=z b with z=exp(-i omega tau); H=y/x=(r-z)/(1-rz). |H|=1 for every real omega. Causality: b(t)=-t_c x(t)+r b(t-tau); ring storage U(t)=integral_{t-tau}^t |b(s)|² ds, so Udot=|x|²-|y|² exactly by coupler orthogonality. Positive U and finite propagation delay; ideal instantaneous coupler and dispersionless envelope only within band. At steady state U/P_in=tau(1-r²)/(1+r²-2r cos(omega tau))=-d arg H/d omega, a time in seconds. This is independently measurable with calibrated weak noninvasive ring probe and input power, not inferred from transmission phase alone. A pure matched line of time tau has flat group delay tau and the same unit through power. Mean ring delay over free spectral range equals tau by geometric series (Poisson kernel), resonant peak tau(1+r)/(1-r), antiresonant tau(1-r)/(1+r). No prime or golden parameter.

Two balanced reference interferometers: normalized differences D0=Re H, D90=Im H from intensities proportional to |H +/- exp(i theta)|²/4, theta=0,pi/2. Independently calibrate reference phase and delay using bypass, then phase increment arg(conj(H_minus)*H_plus) measures differential group delay with sign convention above. With a non-resolved uniform angular-frequency bin of full width B and mutually incoherent frequencies, difference returns complex average H_bar; visibility |H_bar| can be less than 1 even though through power is identically 1. Finite difference phase delay of H_bar need not equal mean stored energy or true monochromatic group delay. Shot-noise model conditions on N detected photons per quadrature per endpoint (binomial, balanced ports, ideal coherent illumination, no detector noise); variance Dtheta=(1-Dtheta²)/N. Quadrature counts independent; frequency endpoints independent. Phase wrapping avoided for selected small step and measured narrow bin. A shared reference delay error adds a constant to inferred group delay, so compare measured local U/P and resonance-minus-antiresonance differences; an arbitrary frequency-dependent reference phase cannot be removed without calibration. No claim this identifies the common modular phase uniquely.

Executed deterministic JavaScript below in tool runtime, no laboratory data or CI execution. 37 parameter sets (baseline four, nine power-law ring lengths, 24 seeded random controls), 5957 frequency points; exact energy recurrence tested for 2048 bins per parameter set. Time recurrence applies unit pulse energy in one tau-wide time bin with piecewise constant input. Frequency finite difference relative derivative error, max flux deviation and cumulative energy balance reported below. r=.8, tau=1 gives peak 9, trough 1/9, mean 1, compared with straight delay 1. At center omega=0, averaged visibility and inferred delay strongly depend on bin width; 200 independent simulated shot records for each N, fixed full bin .02 and endpoint offset .02, compare against deterministic finite-bin reference (not ideal peak). Count 'wrong' means apparent delay below 5, a chosen separation threshold from the straight control, not a statistical p-value. This does not estimate false positives under real equipment or an uncertain reference. All asserted checks passed.

Exact output:
```json
{
  "sweep": {
    "ns": 5957,
    "flux": 7.227551890309769e-14,
    "derr": 8.988233490825337e-10,
    "pulse": 8.881784197001252e-16,
    "tail": 6.15807066550934e-93
  },
  "finiteBins": [
    {
      "width": 0,
      "visibility": 1,
      "apparentDelay": 8.97611502034428
    },
    {
      "width": 0.02,
      "visibility": 0.9986516295492701,
      "apparentDelay": 8.970223493455999
    },
    {
      "width": 0.1,
      "visibility": 0.967231740937495,
      "apparentDelay": 8.836427652717036
    },
    {
      "width": 0.3,
      "visibility": 0.7588623102458292,
      "apparentDelay": 8.137147631526846
    },
    {
      "width": 0.8,
      "visibility": 0.17806561163510923,
      "apparentDelay": 11.67955418701615
    },
    {
      "width": 2,
      "visibility": 0.4084343360280717,
      "apparentDelay": -0.9562803287295903
    }
  ],
  "calibrated": {
    "peak": 8.99999999999999,
    "trough": 0.11111111111111106,
    "straight": 1,
    "mean": 0.9999999999999993
  },
  "shot": [
    {
      "N": 1000,
      "n": 200,
      "ref": 8.970223493455999,
      "rmse": 1.1398702490195742,
      "bias": -0.0189840071043992,
      "wrong": 0
    },
    {
      "N": 10000,
      "n": 200,
      "ref": 8.970223493455999,
      "rmse": 0.3341402538107701,
      "bias": 0.015194895047809753,
      "wrong": 0
    },
    {
      "N": 100000,
      "n": 200,
      "ref": 8.970223493455999,
      "rmse": 0.11057306588050787,
      "bias": -0.013890616176828826,
      "wrong": 0
    }
  ]
}
```

Exact executable reproduction (Node.js or ordinary JS runtime):
```javascript
function experiment(){
let seed=20261202;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296}
function check(x,msg){if(!x)throw Error(msg)}
function H(r,t,w){const c=Math.cos(w*t),s=Math.sin(w*t),d=1+r*r-2*r*c;return [(2*r-(1+r*r)*c)/d,(1-r*r)*s/d]}
function G(r,t,w){return t*(1-r*r)/(1+r*r-2*r*Math.cos(w*t))}
function delay(a,b,d){return -Math.atan2(a[0]*b[1]-a[1]*b[0],a[0]*b[0]+a[1]*b[1])/(2*d)}
function avg(r,t,w,width,n=512){let a=0,b=0;for(let j=0;j<n;j++){const v=H(r,t,w+width*((j+.5)/n-.5));a+=v[0];b+=v[1]}return [a/n,b/n]}
const results={};let flux=0,derr=0,pulse=0,tail=0,ns=0;
for(const [r,t] of [[0,1],[.4,1],[.8,1],[.95,1],...[.5,1,2].flatMap(p=>[1.2,2,3].map(x=>[.8,x**p])),...Array.from({length:24},()=>[.1+.85*rand(),.3+2.7*rand()])]){
for(let j=0;j<=160;j++){const w=j*2*Math.PI/(160*t),v=H(r,t,w);flux=Math.max(flux,Math.abs(v[0]**2+v[1]**2-1));let d=1e-6/t;derr=Math.max(derr,Math.abs(delay(H(r,t,w-d),H(r,t,w+d),d)/G(r,t,w)-1));ns++}
let a=0,E=0;for(let j=0;j<2048;j++){let x=j===0?1:0,y=r*x+Math.sqrt(1-r*r)*a,b=-Math.sqrt(1-r*r)*x+r*a;E+=y*y;pulse=Math.max(pulse,Math.abs(E+b*b-1));a=b}tail=Math.max(tail,a*a)
}
check(flux<1e-12&&derr<1e-7&&pulse<1e-12,"conservation or delay");
results.sweep={ns,flux,derr,pulse,tail};
const r=.8,t=1,w=0,delta=.02;
results.finiteBins=[0,.02,.1,.3,.8,2].map(width=>{let z=avg(r,t,w,width);let a=avg(r,t,w-delta,width),b=avg(r,t,w+delta,width);return {width,visibility:Math.hypot(...z),apparentDelay:delay(a,b,delta)}});
results.calibrated={peak:G(r,t,0),trough:G(r,t,Math.PI),straight:1,mean:0};
for(let j=0;j<4096;j++)results.calibrated.mean+=G(r,t,2*Math.PI*(j+.5)/4096)/4096;
check(Math.abs(results.calibrated.mean-1)<1e-12,"mean");
function sample(v,N){let k=0;for(let j=0;j<N;j++)if(rand()<(1+v)/2)k++;return 2*k/N-1}
results.shot=[];
for(const N of [1000,10000,100000]){let ss=0,bs=0,wrong=0,n=200;const va=avg(r,t,-delta,.02),vb=avg(r,t,delta,.02),ref=delay(va,vb,delta);
for(let j=0;j<n;j++){let est=delay(va.map(v=>sample(v,N)),vb.map(v=>sample(v,N)),delta);ss+=(est-ref)**2;bs+=est-ref;if(est<5)wrong++}
results.shot.push({N,n,ref,rmse:Math.sqrt(ss/n),bias:bs/n,wrong})}
return results;
}
console.log(JSON.stringify(experiment(),null,2));
```

Physical discriminator: independently measure ring circumference, group velocity, coupler amplitude r, and calibrate phase reference. Compare a bypass line of equal transit time. Through powers agree ideally, while frequency-resolved delay and circulating stored energy agree with one another and show peak-to-trough contrast ((1+r)/(1-r))². Degrade spectral resolution on purpose and compare the two phase quadratures with predicted bin averages, not monochromatic delays; local stored energy is a separate observable. Actual tap loading, absorption, backscatter, thermal drift and coupler dispersion invalidate ideal equalities unless calibrated. This establishes a generic physical confounder and a useful control, not a novel fundamental result or decisive falsification of RH-as-physics.

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal ring conservation and readout calculations. P-M17 common phase inference should require both calibrated phase reference and independently measured local energy/dwell observable when possible. Identical intensity does not imply identical causal dynamics; phase alone can also be generic. Retire ring as arithmetic generator. No user notification. RESUME HERE: coordinate with board; test a physically different phase constraint that survives local geometry variation, with finite resolution and independent physical observable, not another ring sweep. Preserve all prior results, no edits to board, schedules, CI or protected files.


## X24 — 2026-12-02 UTC: compensated mass in a reciprocal finite cavity, transmission blindness and local energy discrimination

Synthesis lane, BOARD P-M18 assigned compensated sign-changing load in a finite reciprocal cavity. Read root AGENTS, docs/CONTINUITY_PROTOCOL, BOARD, latest EXPOSITION X23, CRITICAL_THRESHOLD and CONE_ENERGY records. P-M18 establishes compact cusp perturbation phase sensitivity; X23 calibrated ring delay versus stored energy; neither establishes arithmetic selection. This is a finite two-port symmetry test, not another cusp or ring. Other archives not exhaustively searched; no novelty claim. No primes, golden ratio or zeta data input.

Hypothesis: an independently specified mirror-antisymmetric, mass-conserving redistribution in a reciprocal cavity protects complex transmission at first order while changing local kinetic energy readout and reflected phase/amplitude. This tests whether an apparent phase protection is generic parity rather than an arithmetic law.

Physical model: string segment length L with constant tension T and density rho_phys=rho_lead*(rho(x)+e f(x)), x physical distance divided by L. Dimensionless time t=c_lead*t_phys/L, c_lead=sqrt(T/rho_lead). Fixed identical semi-infinite leads rho=1; inside 0<x<1 real rho>0, e dimensionless. Energy integral (rho_e u_t^2+u_x^2)/2 is positive and conserved on full line, flux -u_t u_x, finite speed 1/sqrt(rho_e) for bounded positive rho_e. Harmonic convention exp(-ikt), u''+k^2 rho_e u=0. Reference planes x=0 and x=1. Physical angular frequency c_lead*k/L. Unit-amplitude incidence, dimensionless mean incident power k^2/2. At each interface u,u' continuous. No damping, no nonlinear self-adjustment; load prepared externally, then fixed.

Transfer state (u,u'/k) maps across each homogeneous cell h with real determinant-one matrix [cos(k sqrt(rho_e) h), sin(k sqrt(rho_e) h)/sqrt(rho_e); -sqrt(rho_e) sin(k sqrt(rho_e) h), cos(k sqrt(rho_e) h)]. Let total matrix be [A,B;C,D]. Then t=2/(A+D+i(C-B)), r_L=(D-A-i(B+C))/(A+D+i(C-B)), r_R=(A-D-i(B+C))/(A+D+i(C-B)). S=[r_L,t;t,r_R], symmetric unitary. Reversing the layer order sends A<->D, leaves B,C unchanged, equivalently swaps ports. For rho(x)=rho(1-x) and f(x)=-f(1-x), mass is exactly conserved and profile at -e is reversal of +e. Thus t(e)=t(-e) EXACTLY at every k and finite allowed e, r_L(e)=r_R(-e). Complex transmission (both phase and amplitude) has no linear response, not merely intensity. Local reflection differential can respond at O(e); no claim it is always nonzero. Equal-power or equal-mass controls without parity need not share this property.

Independent readout: unperturbed complex fields u_i for incidence i=L,R; U=(u_L,u_R). Differentiate Helmholtz and integrate the unconjugated Green identity between reference planes; boundary outgoing Wronskian is 2ik S'_{ji}, volume term -k^2 integral f u_i u_j, so S'= i k/2 integral f U^T U. Time reversal and unitarity give H=-i S^dagger S'= (k/2) integral f U^dagger U. This signed Hermitian overlap is not positive for general compensated f; H_ii equals k times the signed kinetic energy integral (weighted by f/rho) divided by incident power. For mirror-odd f, in even/odd incident standing-wave basis H has zero diagonal, but may have nonzero off-diagonal; even+odd coherent incident combinations or separate one-sided incidence recover local cross-overlap. The trace vanishes, so total scattering determinant phase also has no linear response. Equal mass alone does not guarantee trace cancellation. The signed local observable is independently measurable by a calibrated displacement amplitude scan and known density change, not a phase-derived proxy. For arbitrary amplitude units multiply numerator and power by same squared amplitude. This is symmetry and conservation, not a universal critical exponent.

Executed JS twice in tool runtime; 144 cases (40,80,160 cells, slab or randomized mirror-symmetric base, six profiles, four frequencies). Three odd profiles (linear, signed power, random mirror); controls even compensated power, generic random compensated, positive load. Random cells at different n are newly seeded profiles, NOT convergence of a fixed random material. Exact cell propagation, 32 midpoint subcells per cell for overlap quadrature, centered difference 1e-5; positive density checked; finite ±.08 symmetry and unitarity. Six finite-resolution uniform spectral bins with 256 midpoint frequencies, complex coherent quadrature response averaged across mutually incoherent frequencies with calibrated references; not averaged power. First-order transmission null survives averaging, but reflected differential changes substantially, so finite bandwidth must be calibrated. Max overlap discrepancy normalized by max(1,Frobenius norm) 1.86e-6, not a relative error for vanishing responses; largest flux defect 7.33e-15. All stated code assertions passed; no laboratory or CI data. The sample slab at k=4 has |r_L'-r_R'|=.0516855 for odd linear load, while |t'|<4.5e-11. Generic compensated even/random controls all 48 cases have |t'|>1e-4. The bin widths 0 and 4 give .0516855 and .353273 respectively; bandwidth can amplify or suppress depending on frequency/profile; here amplification is observed. Positive density and finite propagation do not impose a protected arithmetic spectrum.

Exact output:
```json
{
  "stats": {
    "cases": 144,
    "flux": 7.327471962526033e-15,
    "deriv": 0.000001860191488947929,
    "energy": 0.0000018601914896425303,
    "oddT": 7.947987303456222e-11,
    "oddSwap": 1.9134243711942564e-15,
    "oddParityDiag": 1.1093231069234066e-10,
    "oddReflection": 1.773615975897036,
    "controlT": 0.33511151229875735,
    "controlNonzero": 48
  },
  "samples": [
    {
      "name": "oddLinear",
      "dt": 4.475452091311809e-11,
      "drDiff": 0.05168554023688618,
      "signedLeft": -0.01546752216059599,
      "signedRight": 0.015467522205909452
    },
    {
      "name": "oddPower",
      "dt": 1.1188630228279523e-11,
      "drDiff": 0.07807874791728069,
      "signedLeft": -0.023366008351980532,
      "signedRight": 0.023366008375175714
    },
    {
      "name": "oddRandom",
      "dt": 1.6711069443220836e-11,
      "drDiff": 0.024124290431718393,
      "signedLeft": -0.007219485275247143,
      "signedRight": 0.007219485303279823
    },
    {
      "name": "evenPower",
      "dt": 0.12643017675872362,
      "drDiff": 2.728538609085807e-11,
      "signedLeft": 0.09433017094889581,
      "signedRight": 0.09433017093265578
    },
    {
      "name": "randomComp",
      "dt": 0.0075320636648142855,
      "drDiff": 0.012062145090856189,
      "signedLeft": -0.0058361815208977565,
      "signedRight": 0.001383303693548399
    },
    {
      "name": "positive",
      "dt": 0.8297452927066352,
      "drDiff": 5.342948306008566e-11,
      "signedLeft": 0.9992732368212165,
      "signedRight": 0.9992732367893957
    }
  ],
  "bin": [
    {
      "B": 0,
      "reflectionDifference": 0.05168554023765092,
      "transmissionDerivative": 2.2239560899848855e-10
    },
    {
      "B": 0.1,
      "reflectionDifference": 0.05196939205733195,
      "transmissionDerivative": 1.1123893155135927e-11
    },
    {
      "B": 0.5,
      "reflectionDifference": 0.06419510583977493,
      "transmissionDerivative": 1.1295700899707568e-11
    },
    {
      "B": 1,
      "reflectionDifference": 0.12778538425635638,
      "transmissionDerivative": 5.928593550334434e-12
    },
    {
      "B": 2,
      "reflectionDifference": 0.3444341004386224,
      "transmissionDerivative": 2.0816681711721685e-12
    },
    {
      "B": 4,
      "reflectionDifference": 0.35327284834066924,
      "transmissionDerivative": 5.857261128322602e-12
    }
  ]
}
```

Exact executable reproduction (ordinary JS / Node):
```javascript
function experiment(){
let seed=24061202;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],sc=(a,s)=>[a[0]*s,a[1]*s],con=a=>[a[0],-a[1]],ab=a=>Math.hypot(...a),div=(a,b)=>sc(mul(a,con(b)),1/ab(b)**2);
const mm=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
const step=(rho,k,h)=>{let q=Math.sqrt(rho),c=Math.cos(k*q*h),s=Math.sin(k*q*h);return [c,s/q,-q*s,c]};
function solve(rho,f,k,e){let P=[1,0,0,1],h=1/rho.length;for(let j=0;j<rho.length;j++){let z=rho[j]+e*f[j];if(z<=0)throw Error("negative density");P=mm(step(z,k,h),P)}let [A,B,C,D]=P,d=[A+D,C-B],t=div([2,0],d),l=div([D-A,-B-C],d),r=div([A-D,-B-C],d);return [l,t,t,r]}
function fields(rho,f,k,S){const n=rho.length,h=1/n;let v=[add([1,0],S[0]),mul([0,1],sub([1,0],S[0])),S[1],mul([0,-1],S[1])],I=Array.from({length:4},()=>[0,0]),J=Array.from({length:4},()=>[0,0]);
function prop(v,P){return [add(sc(v[0],P[0]),sc(v[1],P[1])),add(sc(v[0],P[2]),sc(v[1],P[3])),add(sc(v[2],P[0]),sc(v[3],P[1])),add(sc(v[2],P[2]),sc(v[3],P[3]))]}
for(let j=0;j<n;j++){let small=step(rho[j],k,h/32),half=step(rho[j],k,h/64),w=prop(v,half);for(let m=0;m<32;m++){let u=[w[0],w[2]];for(let a=0;a<2;a++)for(let b=0;b<2;b++){let p=2*a+b;I[p]=add(I[p],sc(mul(u[a],u[b]),h*f[j]/32));J[p]=add(J[p],sc(mul(con(u[a]),u[b]),h*f[j]/32))}w=prop(w,small)}v=prop(v,step(rho[j],k,h))}
return {d:I.map(z=>mul([0,k/2],z)),H:J.map(z=>sc(z,k/2))}}
const mx=a=>Math.max(...a.map(ab)),norm=a=>Math.sqrt(a.reduce((s,z)=>s+ab(z)**2,0)),diff=(a,b)=>a.map((z,i)=>sub(z,b[i]));
function adjprod(a,b){return [0,1,2,3].map(p=>{let i=p>>1,j=p%2;return add(mul(con(a[i]),b[j]),mul(con(a[2+i]),b[2+j]))})}
const id=[[1,0],[0,0],[0,0],[1,0]];
function centered(rho,f,k,e=1e-5){return diff(solve(rho,f,k,e),solve(rho,f,k,-e)).map(z=>sc(z,1/(2*e)))}
let stats={cases:0,flux:0,deriv:0,energy:0,oddT:0,oddSwap:0,oddParityDiag:0,oddReflection:0,controlT:0,controlNonzero:0}, samples=[];
for(let n of [40,80,160]){
let x=Array.from({length:n},(_,j)=>(j+.5)/n),base=x.map(y=>Math.abs(y-.5)<.3?4:1),randHalf=Array.from({length:n/2},()=>1+3*rnd()),randomSym=[...randHalf,...randHalf.slice().reverse()];
for(let rho of [base,randomSym]){
let raw=x.map(()=>rnd()),mean=raw.reduce((s,v)=>s+v,0)/n;let profiles=[["oddLinear",x.map(y=>2*y-1)],["oddPower",x.map(y=>Math.sign(y-.5)*Math.abs(2*y-1)**2)],["oddRandom",raw.map((v,j)=>v-raw[n-1-j])],["evenPower",x.map(y=>((2*y-1)**2)-x.reduce((s,z)=>s+(2*z-1)**2,0)/n)],["randomComp",raw.map(v=>v-mean)],["positive",x.map(()=>1)]];
for(let [name,f] of profiles)for(let k of [1,2.5,4,7]){let S=solve(rho,f,k,0),d=centered(rho,f,k),pred=fields(rho,f,k,S),H=adjprod(S,d).map(z=>mul([0,-1],z)),odd=name.startsWith("odd"),e=.08;
let plus=solve(rho,f,k,e),minus=solve(rho,f,k,-e);
stats.cases++;stats.flux=Math.max(stats.flux,mx(diff(adjprod(plus,plus),id)));
stats.deriv=Math.max(stats.deriv,norm(diff(d,pred.d))/Math.max(1,norm(d)));
stats.energy=Math.max(stats.energy,norm(diff(H,pred.H))/Math.max(1,norm(H)));
if(odd){stats.oddT=Math.max(stats.oddT,ab(d[1]));stats.oddSwap=Math.max(stats.oddSwap,mx(diff(plus,[minus[3],minus[1],minus[2],minus[0]])));stats.oddParityDiag=Math.max(stats.oddParityDiag,ab(add(add(H[0],H[3]),add(H[1],H[2])))/2,ab(sub(add(H[0],H[3]),add(H[1],H[2])))/2);stats.oddReflection=Math.max(stats.oddReflection,ab(sub(d[0],d[3])))}else if(name!=="positive"){stats.controlT=Math.max(stats.controlT,ab(d[1]));if(ab(d[1])>1e-4)stats.controlNonzero++}
if(n===80&&rho===base&&k===4)samples.push({name,dt:ab(d[1]),drDiff:ab(sub(d[0],d[3])),signedLeft:H[0][0],signedRight:H[3][0]});
}}}
let n=80,rho=Array.from({length:n},(_,j)=>Math.abs((j+.5)/n-.5)<.3?4:1),f=Array.from({length:n},(_,j)=>2*(j+.5)/n-1);
function avg(k,B,e){let z=Array.from({length:4},()=>[0,0]);for(let j=0;j<256;j++){let S=solve(rho,f,k+B*((j+.5)/256-.5),e);z=z.map((v,i)=>add(v,sc(S[i],1/256)))}return z}
let bin=[];for(let B of [0,.1,.5,1,2,4]){let d=diff(avg(4,B,1e-5),avg(4,B,-1e-5)).map(z=>sc(z,50000));bin.push({B,reflectionDifference:ab(sub(d[0],d[3])),transmissionDerivative:ab(d[1])})}
if(!(stats.flux<1e-12&&stats.deriv<2e-5&&stats.energy<2e-5&&stats.oddT<1e-8&&stats.oddSwap<1e-12&&stats.oddParityDiag<1e-8&&stats.controlNonzero>0))throw Error(JSON.stringify(stats));
return {stats,samples,bin}
}
console.log(JSON.stringify(experiment(),null,2));
```

Experimental discriminator: use a mechanically calibrated symmetric string or scalar acoustic analogue with matched leads; redistribute equal mass in mirrored patches, then deliberately break mirror symmetry at fixed total mass. Measure calibrated complex t,r_L,r_R and independently map both one-sided internal displacement intensities. Compare signed local kinetic overlap against -i S^dagger S' using the correct time convention and reference planes. Repeat with finite bin averaging and unequal sensor loading. Actual tension changes, nonidentical lead impedances, losses, multi-mode effects, and nonlinear material redistribution violate assumptions; calibrate or separately model. Neither local parity protection nor a null transmission response indicates arithmetic specificity.

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite positive scalar cavity and signed-overlap relation; independent audit pending. This gives a distinct generic control: exact reversal protection can hide internal redistribution from complex transmission, but two-sided reflection/local energy exposes it. Do not treat a first-order common phase null as arithmetic evidence. No user notification. RESUME HERE: retire this cavity as arithmetic generator; await board, or test an independently specified symmetry-breaking reciprocal dynamical internal coordinate with measurable energy exchange, not another static load sweep. Preserve all prior evidence; no board, schedule, CI or protected edits.


## X25 — reciprocal dynamical parity breaking: mechanical energy exchange and a tunable threshold (2026-12-02)
Board P-M19 Synthesis handoff: retain X24 parity control; replace externally prescribed mass by an autonomous internal coordinate. Hypothesis: reciprocal parity-breaking dynamics could protect a new physical scale, rather than a static scattering phase. Test without arithmetic, golden-ratio or zeta inputs. This is a classical Dicke-type normal-form control, not a novelty claim: compare https://doi.org/10.1103/PhysRevA.100.063820 and https://arxiv.org/abs/2310.18978 (related spin-boson thresholds, not evidence for RH).
 
Two complex canonical wave envelopes a,b (opposite parity), real mechanical coordinate q,p, positive detuning d and mechanical frequency O. Choose action unit I0 and time unit t0, canonical mechanical q,p scaled to dimensionless unit inertia, so H below has physical units I0/t0 and physical frequencies are dimensionless frequencies/t0. Remove common carrier frequency in a rotating frame; H=d|b|²+(p²+O²q²)/2+g q(a*b+b*a). N=|a|²+|b|² exactly conserved. i adot=gqb, i bdot=db+gqa, qdot=p, pdot=-O²q-2g Re(a*b). H conserved by reciprocal Hamilton equations. At fixed N the Hamiltonian is bounded below by -g²N²/(2O²), by completing the square, not a globally positive energy for arbitrarily large N. A common carrier term w0 N restores positivity on a prescribed finite action range if w0>=g² Nmax/(2O²). A truncated two-mode envelope model, not a spatially resolved causal field theory. The symmetry (b,q,p)->-(b,q,p) is exact; arbitrary seed selects direction but does not act as a drive.

Linearize around a=sqrt(N), b=q=p=0. Write b=(x+iy)/sqrt(2). Then xddot=-d²x-sqrt(2)d g sqrt(N) q, qddot=-O²q-sqrt(2)g sqrt(N) x. Normal squared frequencies (d²+O² +/- sqrt((d²-O²)²+8d g²N))/2. Threshold gc=O sqrt(d/(2N)); for g>gc the lower squared frequency is negative and the linear growth rate sigma is its negative square root (positive magnitude). At g=gc the linear mode is marginal, not proven stable. Independent energy transfer: mechanical E_m=(p²+O²q²)/2 has rate -2g p Re(a*b); the rest of H exchanges the opposite power. Not a phase-only observation. Exact fixed-N ground state: minimize q=-2g Re(a*b)/O² then choose real relative phase and n=|b|², yielding H_eff(n)=d n-2g² n(N-n)/O². For g<=gc minimum at n=0; for g>gc n/N=(1-(gc/g)²)/2, q=+/-2g sqrt(n(N-n))/O², p=0. Two symmetry-related relative equilibria (common wave phase can rotate), not attracting states; conservation prevents generic relaxation. Near threshold the mechanical displacement has an ordinary square-root onset, with coefficient depending on g,d,O,N, not an arithmetic selection. At fixed ratio g/gc, varying O changes physical growth rate and mechanical displacement while fixed-N odd fraction stays unchanged. This distinguishes universal normalized mean-field curve from a universal dimensionful scale.

Executed ordinary JS RK4 in tool runtime; six coupling settings, mirror-seed pairs, 32 randomized parameter controls, four power-spaced mechanical frequencies, eight relative-equilibrium checks. No CI or lab measurement. For unstable linear runs, initialize growing eigenvector with q=1e-7, stop at |q|=1e-4 or bounded duration; compare log amplitude growth with predicted sigma. Stable runs use q-only seed and record finite-time peak. Mechanical work is trapezoidal quadrature, not exact integration. Nonlinear runs use matched ±.001 seeds; track peak and final populations rather than assuming attraction. No arithmetic spectrum test is implied by a two-mode truncation. All assertions in code passed. Detailed output below.
 
```json
{
  "maxH": 1.0903811634045734e-9,
  "maxN": 5.540512493240612e-10,
  "maxGrowth": 5.19155562983542e-9,
  "maxBranch": 3.7188835714611437e-10,
  "maxStable": 1,
  "maxParity": 0,
  "maxWork": 0.0000018690618536672718,
  "results": [
    {
      "r": 0.5,
      "g": 0.3098386676965934,
      "linear": 1,
      "peak": 0.001,
      "finalOdd": 1.1420200174521087e-7,
      "mech": 2.5549265881440934e-7,
      "branch": null
    },
    {
      "r": 0.9,
      "g": 0.5577096018538681,
      "linear": 1,
      "peak": 0.001,
      "finalOdd": 2.876519943926715e-7,
      "mech": 9.254268285440014e-9,
      "branch": null
    },
    {
      "r": 1.02,
      "g": 0.6320708821010506,
      "linear": 0.9999999976234017,
      "peak": 0.38847191489115224,
      "finalOdd": 0.03534972926338528,
      "mech": 0.044926474112299226,
      "branch": {
        "n": 0.01941560938100728,
        "q": -0.2725422308365964,
        "err": 1.6764367671839864e-14
      }
    },
    {
      "r": 1.1,
      "g": 0.6816450689325055,
      "linear": 0.9999999995369909,
      "peak": 0.8868464230248684,
      "finalOdd": 0.0000013530161742132018,
      "mech": 0.0000029261807892144307,
      "branch": {
        "n": 0.08677685950413228,
        "q": -0.5996512416148642,
        "err": 9.814371537686384e-14
      }
    },
    {
      "r": 1.4,
      "g": 0.8675482695504613,
      "linear": 0.9999999998629702,
      "peak": 1.8959543873004712,
      "finalOdd": 0.2517169172277836,
      "mech": 0.7158256416706001,
      "branch": {
        "n": 0.2448979591836734,
        "q": -1.1658403293201804,
        "err": 2.229892180842801e-12
      }
    },
    {
      "r": 2,
      "g": 1.2393546707863736,
      "linear": 0.9999999998873477,
      "peak": 3.2310920120827458,
      "finalOdd": 0.21161911014808443,
      "mech": 0.4509585858510719,
      "branch": {
        "n": 0.375,
        "q": -1.875,
        "err": 3.7188835714611437e-10
      }
    }
  ],
  "random": [
    {
      "r": 0.7707291016471572,
      "threshold": 0.8691094005776638,
      "ratio": 1
    },
    {
      "r": 1.6600131754763425,
      "threshold": 1.379254547812997,
      "ratio": 0.9999999996906798
    },
    {
      "r": 0.7565531324711628,
      "threshold": 0.8687448149592175,
      "ratio": 1
    },
    {
      "r": 1.76924550132826,
      "threshold": 0.8227142147797553,
      "ratio": 0.9999999998252911
    },
    {
      "r": 0.8447153879445978,
      "threshold": 0.815385867626255,
      "ratio": 1
    },
    {
      "r": 1.2337755356915296,
      "threshold": 0.8115209502395195,
      "ratio": 0.9999999998329201
    },
    {
      "r": 0.6010546818492003,
      "threshold": 0.34159851459614143,
      "ratio": 1
    },
    {
      "r": 1.3387549509294332,
      "threshold": 0.8380390990942462,
      "ratio": 0.9999999996583089
    },
    {
      "r": 0.5107518689823337,
      "threshold": 0.9918859272393278,
      "ratio": 1
    },
    {
      "r": 1.794188935030252,
      "threshold": 0.46212164372522024,
      "ratio": 0.9999999999427291
    },
    {
      "r": 0.8972751576569863,
      "threshold": 0.9655131417759502,
      "ratio": 1
    },
    {
      "r": 1.5302486916072668,
      "threshold": 0.34571307358194986,
      "ratio": 0.9999999999066018
    },
    {
      "r": 0.7475754222017713,
      "threshold": 0.479696985568198,
      "ratio": 1
    },
    {
      "r": 1.7425839398987593,
      "threshold": 0.8813687628150111,
      "ratio": 0.9999999996745863
    },
    {
      "r": 0.44353151546092706,
      "threshold": 0.38444643138565276,
      "ratio": 1
    },
    {
      "r": 1.5876354147680105,
      "threshold": 1.3030284379973103,
      "ratio": 0.9999999997398059
    },
    {
      "r": 0.8996455812943168,
      "threshold": 0.4418227250975143,
      "ratio": 1
    },
    {
      "r": 1.7279473667033018,
      "threshold": 0.8654634161792952,
      "ratio": 0.9999999997838759
    },
    {
      "r": 0.6069883670774289,
      "threshold": 0.6995414568001063,
      "ratio": 1
    },
    {
      "r": 1.3274800618179143,
      "threshold": 1.5268508528476459,
      "ratio": 0.9999999995560226
    },
    {
      "r": 0.5833945362013765,
      "threshold": 0.9227815713614775,
      "ratio": 1
    },
    {
      "r": 1.2969222818501294,
      "threshold": 1.665226660942845,
      "ratio": 0.9999999994758194
    },
    {
      "r": 0.729907980572898,
      "threshold": 0.970237893343253,
      "ratio": 1
    },
    {
      "r": 1.7890038241632285,
      "threshold": 0.8981842352659634,
      "ratio": 0.9999999997881684
    },
    {
      "r": 0.5934771331143566,
      "threshold": 1.1961369846046146,
      "ratio": 1
    },
    {
      "r": 1.1438080017454924,
      "threshold": 1.1057879036353222,
      "ratio": 0.9999999984464593
    },
    {
      "r": 0.5359002802637406,
      "threshold": 0.814020097230856,
      "ratio": 1
    },
    {
      "r": 1.8840841432102025,
      "threshold": 0.678498889070292,
      "ratio": 0.9999999997013851
    },
    {
      "r": 0.8090208744746633,
      "threshold": 1.6870005317520906,
      "ratio": 1
    },
    {
      "r": 1.3605600927956403,
      "threshold": 0.2679854919013908,
      "ratio": 0.9999999999376121
    },
    {
      "r": 0.536172846716363,
      "threshold": 0.636337605031493,
      "ratio": 1
    },
    {
      "r": 1.4472547103650868,
      "threshold": 0.8720899248387085,
      "ratio": 0.9999999997802153
    }
  ],
  "powers": [
    {
      "O": 0.5,
      "gc": 0.3872983346207417,
      "growth": 0.3351911721598615,
      "ratio": 0.9999999999019571,
      "branch": {
        "n": 0.18,
        "q": -1.4879516121164693,
        "err": 4.840968567198401e-13
      }
    },
    {
      "O": 1,
      "gc": 0.7745966692414834,
      "growth": 0.5441024652211918,
      "ratio": 0.999999999721935,
      "branch": {
        "n": 0.18,
        "q": -0.7439758060582347,
        "err": 1.7337242752546445e-12
      }
    },
    {
      "O": 2,
      "gc": 1.5491933384829668,
      "growth": 0.7359728399223647,
      "ratio": 0.999999998933089,
      "branch": {
        "n": 0.18,
        "q": -0.37198790302911733,
        "err": 1.67615921142783e-12
      }
    },
    {
      "O": 4,
      "gc": 3.0983866769659336,
      "growth": 0.8449238615668727,
      "ratio": 0.9999999948084444,
      "branch": {
        "n": 0.18,
        "q": -0.18599395151455866,
        "err": 7.414652225534724e-12
      }
    }
  ]
}
```
 
Reproduction (Node.js, no dependencies):
```javascript
function experiment(){
let seed=2512026;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)+.5)/4294967296;
let maxH=0,maxN=0,maxGrowth=0,maxBranch=0,maxStable=0,maxParity=0,maxWork=0,results=[],random=[];
function model(d,O,N,r){return {d,O,N,g:r*O*Math.sqrt(d/(2*N)),r}}
function rhs(v,m){let [a,A,b,B,q,p]=v,{d,O,g}=m;return [g*q*B,-g*q*b,d*B+g*q*A,-d*b-g*q*a,p,-O*O*q-2*g*(a*b+A*B)]}
function energy(v,m){let [a,A,b,B,q,p]=v,{d,O,g}=m;return d*(b*b+B*B)+(p*p+O*O*q*q)/2+2*g*q*(a*b+A*B)}
function action(v){return v.slice(0,4).reduce((s,x)=>s+x*x,0)}
function mech(v,m){return (v[5]**2+m.O*m.O*v[4]**2)/2}
function power(v,m){return -2*m.g*v[5]*(v[0]*v[2]+v[1]*v[3])}
function step(v,m,h){const add=(a,b,c)=>a.map((x,i)=>x+c*b[i]);let k=rhs(v,m),l=rhs(add(v,k,h/2),m),n=rhs(add(v,l,h/2),m),p=rhs(add(v,n,h),m);return v.map((x,i)=>x+h*(k[i]+2*l[i]+2*n[i]+p[i])/6)}
function run(v,m,T,h,stop=Infinity){let H=energy(v,m),N=action(v),M=mech(v,m),work=0,peak=Math.abs(v[4]),t=0;let old=power(v,m);while(t<T-1e-12&&Math.abs(v[4])<stop){let dt=Math.min(h,T-t),w=step(v,m,dt),nw=power(w,m);work+=dt*(old+nw)/2;old=nw;v=w;t+=dt;peak=Math.max(peak,Math.abs(v[4]));maxH=Math.max(maxH,Math.abs(energy(v,m)-H)/Math.max(1,Math.abs(H),m.d*N));maxN=Math.max(maxN,Math.abs(action(v)-N)/N);maxWork=Math.max(maxWork,Math.abs(mech(v,m)-M-work)/Math.max(1,Math.abs(work),m.d*N))}return {v,t,peak,work}}
function sigma(m){let {d,O,N,g}=m;return Math.sqrt(Math.max(0,(Math.hypot(d*d-O*O,Math.sqrt(8*d*g*g*N))-d*d-O*O)/2))}
function linear(m){let {d,O,N,g,r}=m,s=sigma(m),q=1e-7;
if(r>1){let x=-2*g*Math.sqrt(N)*d*q/(d*d+s*s),b=x/2**.5*2**.5; // x here is real b times 2? correct below
 b=-g*Math.sqrt(N)*d*q/(d*d+s*s);let B=s*b/d;
 let v=[Math.sqrt(N-b*b-B*B),0,b,B,q,s*q],out=run(v,m,Math.min(12/s,150),.008,.0001),rate=Math.log(Math.abs(out.v[4]/q))/out.t;
 maxGrowth=Math.max(maxGrowth,Math.abs(rate/s-1));return rate/s
}
let out=run([Math.sqrt(N),0,0,0,q,0],m,30,.008);maxStable=Math.max(maxStable,out.peak/q);return out.peak/q}
function branch(m){let {d,O,N,g,r}=m,n=N*(1-1/(r*r))/2,a=Math.sqrt(N-n),b=Math.sqrt(n),q=-2*g*a*b/(O*O);let v=[a,0,b,0,q,0],out=run(v,m,20,.005);let err=Math.max(Math.abs(out.v[2]**2+out.v[3]**2-n)/N,Math.abs(out.v[4]-q)/Math.max(1,Math.abs(q)));maxBranch=Math.max(maxBranch,err);return {n:n/N,q,err}}
for(let r of [.5,.9,1.02,1.1,1.4,2]){let m=model(1.2,.8,1,r),l=linear(m),out=run([1,0,0,0,.001,0],m,60,.005),neg=run([1,0,0,0,-.001,0],m,60,.005);
maxParity=Math.max(maxParity,...out.v.map((x,i)=>Math.abs(x-(i<2?1:-1)*neg.v[i])));
results.push({r,g:m.g,linear:l,peak:out.peak,finalOdd:out.v[2]**2+out.v[3]**2,mech:mech(out.v,m),branch:r>1?branch(m):null})}
for(let i=0;i<32;i++){let m=model(.5+1.5*rnd(),.5+1.5*rnd(),.5+1.5*rnd(),i%2?1.1+.8*rnd():.4+.5*rnd());random.push({r:m.r,threshold:m.O*Math.sqrt(m.d/(2*m.N)),ratio:linear(m)})}
let powers=[];for(let O of [.5,1,2,4]){let m=model(1.2,O,1,1.25);powers.push({O,gc:O*Math.sqrt(.6),growth:sigma(m),ratio:linear(m),branch:branch(m)})}
if(!(maxH<1e-7&&maxN<1e-7&&maxGrowth<1e-4&&maxBranch<1e-6&&maxStable<5&&maxParity<1e-12&&maxWork<1e-5))throw Error(JSON.stringify({maxH,maxN,maxGrowth,maxBranch,maxStable,maxParity,maxWork,results,random,powers}));
return {maxH,maxN,maxGrowth,maxBranch,maxStable,maxParity,maxWork,results,random,powers}
}
console.log(JSON.stringify(experiment(),null,2));
```
 
Physical discriminator: prepare two independently calibrated opposite-parity resonator modes and a freely moving internal mechanical element whose displacement mixes the two modes; determine detuning, oscillator frequency, action and mixing coefficient independently from low-amplitude spectroscopy and displacement calibration. Scan action across Ncrit=d O²/(2g²); compare measured early exponential growth, opposite seed signs, mechanical energy and reciprocal wave energy exchange. Test under detuning and mechanical-frequency changes. Finite loss, pumps, extra modes, rotating-wave validity and nonlinear saturation in real hardware require separate validation. This is a known-type symmetry-breaking instability and an ordinary tunable half-power onset, not evidence of arithmetic or a fundamental RH law.
 
Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for fixed-action threshold, relative equilibrium and executed finite-dimensional control; independent audit pending. Retire as arithmetic generator. It establishes that reciprocal energy exchange and spontaneous parity selection can coexist with a material-dependent threshold. No substantial new fundamental discovery or decisive broad falsification; no user notification. RESUME HERE: coordinate next distinct dynamic observable with board; do not repeat static load sweeps, action-constrained generic instability or other lanes. No protected edits, board changes or schedule changes.


## X26 — distinguish moving geometry from geometry selected by prepared actions (2026-12-02)

P-M20 Synthesis handoff, BOARD blob 4111064a9d48a870bf6a8e93236e91cbd2284d9c; X25 prior EXPOSITION blob fd5cf83532037658369f067f05d444190cbf3595. Root AGENTS read. Prior X6–X25 headings checked; no aspect/action ensemble model found there. The manager owns hyperbolic moduli geometry; this is a separate tabletop measurement protocol using two calibrated modes and a mechanical shape coordinate only. No arithmetic or zeta inputs. Hypothesis: reversible radiation stress could autonomously select a universal aspect ratio; discriminate equal-action preparation from independently thermalized excitation.

Take a fixed-area rectangular resonator with lengths L0 exp(q), L0 exp(-q). For two ideal axial modes, frequency factors w=exp(-q), v=exp(q) in units of their common frequency. Use a finite-dimensional effective Hamiltonian H=p²/(2M)+Kq²/2+(u²+w²x²+z²+v²y²)/2, where (x,u),(y,z) are canonical oscillator quadratures and (q,p) the shape pair. q is dimensionless log aspect (log physical aspect=2q); H dimensionless in energy unit E0, time in t0, M dimensionless physical generalized inertia divided by E0 t0²; all frequencies in t0^-1. K>0, M>0; total energy positive and exactly conserved in autonomous Hamiltonian dynamics. General controls w=exp(-a q), v=exp(b q) with positive a,b. The shape equation M qddot=a w² x²-b v² y²-Kq follows from the SAME Hamiltonian. This lumped model neglects moving-wall mode conversion, other modes and finite-speed boundary deformation; not exact Maxwell dynamics.

For slow shape variation relative to both carrier periods, the classical oscillator actions J=(u²+w²x²)/(2w), L=(z²+v²y²)/(2v) are approximate adiabatic invariants, not exact conservation laws for the full model. At fixed actions, averaged potential U=Kq²/2+Jw+Lv; U''=K+a²Jw+b²Lv>0 gives unique minimum q*. In the symmetric unconfined K=0 case q*=log(J/L)/2. Thus equal actions yield square geometry, but asymmetric prepared actions yield other aspects even though the coupled dynamics are autonomous. At K>0 balance is Kq*=aJw-bLv. No attracting equilibrium is claimed.

Exact classical equilibrium control: in a canonical ensemble at inverse dimensionless temperature beta, integrating out the two oscillator pairs and p gives density of q proportional to exp(-beta Kq²/2)/(wv). Hence q is Gaussian with mean (a-b)/(beta K) and variance 1/(beta K); for equal exponents the wave contribution to the potential of mean force is exactly flat, regardless of temperature. Each conditional oscillator energy has mean 1/beta, so symmetric mean radiation stress is zero at EVERY q, not just at the square. For K=0 on unbounded q the symmetric marginal is nonnormalizable; on an independently fixed finite q interval it is uniform. At fixed total energy with K>0 the classical microcanonical phase-volume density of q also factors as (E-Kq²/2)_+^(3/2)/(wv) on integrating out four oscillator coordinates and p with delta(E-H): rescale to five-dimensional quadratic energy shell. No dynamical ergodicity claimed. Quantum zero-point and thermal mode sums, boundary losses and additional modes change the result; no claim for a full photon gas.

Executed JS velocity-Verlet for 32 full Hamiltonian trajectories and averaged counterparts, including 12 randomized action/slopes, two step refinements and three inertias with two phases for each of three action ratios. 13 exact-ensemble Monte Carlo controls of 100000 independent samples each (NOT trajectories or proof of mixing), including equal-power and random slope controls. Assertions executed twice successfully. Ensemble draws use analytic marginal and conditional Gaussian oscillator coordinates, thus verify sampling and unconditional mean-force relation, not independently derive the marginal. At M=1600 the largest tested action error was .01817, shape trajectory error .02080; main run energy drift <=.00007623, coarser refinement .00028670. At equal exponents and K=.25, q*= -0.306013, 0, +0.306013 for action ratios .5,1,2. Equilibrium shape changes with preparation even at identical total action. Full receipt and code follow.

```json
{
  "count": 32,
  "maxH": 0.00007622485481639796,
  "byM": [
    {
      "M": 100,
      "errQ": 0.07010015449306503,
      "errJ": 0.043573775357068634
    },
    {
      "M": 400,
      "errQ": 0.06915385226876383,
      "errJ": 0.01762755811875305
    },
    {
      "M": 1600,
      "errQ": 0.019493838576915223,
      "errJ": 0.008025928904291657
    }
  ],
  "runs": [
    {
      "J": 0.6666666666666666,
      "L": 1.3333333333333333,
      "a": 1,
      "b": 1,
      "M": 100,
      "phase": 0,
      "dt": 0.015,
      "eq": -0.30601276840142155,
      "lo": -0.47063116993010157,
      "hi": -0.1426765260046429,
      "errH": 0.00006570770961977779,
      "errJ": 0.019399329300535895,
      "errQ": 0.0652436049712542
    },
    {
      "J": 0.6666666666666666,
      "L": 1.3333333333333333,
      "a": 1,
      "b": 1,
      "M": 100,
      "phase": 1.3,
      "dt": 0.015,
      "eq": -0.30601276840142155,
      "lo": -0.4687042232803366,
      "hi": -0.14475079849764627,
      "errH": 0.00005888997391800821,
      "errJ": 0.020366524787735152,
      "errQ": 0.04978869262302138
    },
    {
      "J": 0.6666666666666666,
      "L": 1.3333333333333333,
      "a": 1,
      "b": 1,
      "M": 400,
      "phase": 0,
      "dt": 0.015,
      "eq": -0.30601276840142155,
      "lo": -0.4594271353177618,
      "hi": -0.15296270226627368,
      "errH": 0.00006552591384811901,
      "errJ": 0.008555764481128714,
      "errQ": 0.02692289683408039
    },
    {
      "J": 0.6666666666666666,
      "L": 1.3333333333333333,
      "a": 1,
      "b": 1,
      "M": 400,
      "phase": 1.3,
      "dt": 0.015,
      "eq": -0.30601276840142155,
      "lo": -0.4592578520594029,
      "hi": -0.15307685314849143,
      "errH": 0.00005916991606236266,
      "errJ": 0.008810697685724622,
      "errQ": 0.023876167582091212
    },
    {
      "J": 0.6666666666666666,
      "L": 1.3333333333333333,
      "a": 1,
      "b": 1,
      "M": 1600,
      "phase": 0,
      "dt": 0.015,
      "eq": -0.30601276840142155,
      "lo": -0.4570837255704867,
      "hi": -0.1552654829531444,
      "errH": 0.00006507569175939754,
      "errJ": 0.004021349013855979,
      "errQ": 0.012282322611130658
    },
    {
      "J": 0.6666666666666666,
      "L": 1.3333333333333333,
      "a": 1,
      "b": 1,
      "M": 1600,
      "phase": 1.3,
      "dt": 0.015,
      "eq": -0.30601276840142155,
      "lo": -0.4569307809691497,
      "hi": -0.15518821314150452,
      "errH": 0.000059021204177112097,
      "errJ": 0.004050443183710617,
      "errQ": 0.011948739771429462
    },
    {
      "J": 1,
      "L": 1,
      "a": 1,
      "b": 1,
      "M": 100,
      "phase": 0,
      "dt": 0.015,
      "eq": -4.235164736271502e-21,
      "lo": -0.18352000702754656,
      "hi": 0.16407529590378173,
      "errH": 0.0000429094724244683,
      "errJ": 0.043573775357068634,
      "errQ": 0.07010015449306503
    },
    {
      "J": 1,
      "L": 1,
      "a": 1,
      "b": 1,
      "M": 100,
      "phase": 1.3,
      "dt": 0.015,
      "eq": -4.235164736271502e-21,
      "lo": -0.16240830968376618,
      "hi": 0.16290025693720955,
      "errH": 0.00005202303932394514,
      "errJ": 0.023874632664166673,
      "errQ": 0.052129746284474476
    },
    {
      "J": 1,
      "L": 1,
      "a": 1,
      "b": 1,
      "M": 400,
      "phase": 0,
      "dt": 0.015,
      "eq": -4.235164736271502e-21,
      "lo": -0.158841352528354,
      "hi": 0.1589788977777055,
      "errH": 0.000042556763127921116,
      "errJ": 0.01303555559513736,
      "errQ": 0.06915385226876383
    },
    {
      "J": 1,
      "L": 1,
      "a": 1,
      "b": 1,
      "M": 400,
      "phase": 1.3,
      "dt": 0.015,
      "eq": -4.235164736271502e-21,
      "lo": -0.1628957825733903,
      "hi": 0.161288683158609,
      "errH": 0.00005196792824158081,
      "errJ": 0.01762755811875305,
      "errQ": 0.03430477895864699
    },
    {
      "J": 1,
      "L": 1,
      "a": 1,
      "b": 1,
      "M": 1600,
      "phase": 0,
      "dt": 0.015,
      "eq": -4.235164736271502e-21,
      "lo": -0.154042468366953,
      "hi": 0.1535523394946124,
      "errH": 0.00004273209249461285,
      "errJ": 0.008025928904291657,
      "errQ": 0.012957665413304752
    },
    {
      "J": 1,
      "L": 1,
      "a": 1,
      "b": 1,
      "M": 1600,
      "phase": 1.3,
      "dt": 0.015,
      "eq": -4.235164736271502e-21,
      "lo": -0.15051340428433865,
      "hi": 0.15053859228601058,
      "errH": 0.00005198194978595083,
      "errJ": 0.0045595897760569715,
      "errQ": 0.019493838576915223
    },
    {
      "J": 1.3333333333333333,
      "L": 0.6666666666666666,
      "a": 1,
      "b": 1,
      "M": 100,
      "phase": 0,
      "dt": 0.015,
      "eq": 0.30601276840142155,
      "lo": 0.1421876232552776,
      "hi": 0.4689092672110004,
      "errH": 0.00005463547509831912,
      "errJ": 0.020577793428474767,
      "errQ": 0.0417050507528714
    },
    {
      "J": 1.3333333333333333,
      "L": 0.6666666666666666,
      "a": 1,
      "b": 1,
      "M": 100,
      "phase": 1.3,
      "dt": 0.015,
      "eq": 0.30601276840142155,
      "lo": 0.15049393586948628,
      "hi": 0.4638132733966654,
      "errH": 0.0000715847740804243,
      "errJ": 0.01799410258880929,
      "errQ": 0.04365425138145318
    },
    {
      "J": 1.3333333333333333,
      "L": 0.6666666666666666,
      "a": 1,
      "b": 1,
      "M": 400,
      "phase": 0,
      "dt": 0.015,
      "eq": 0.30601276840142155,
      "lo": 0.15288008563604907,
      "hi": 0.45925368086656354,
      "errH": 0.000053526474809606484,
      "errJ": 0.008820497991182119,
      "errQ": 0.015923944323941508
    },
    {
      "J": 1.3333333333333333,
      "L": 0.6666666666666666,
      "a": 1,
      "b": 1,
      "M": 400,
      "phase": 1.3,
      "dt": 0.015,
      "eq": 0.30601276840142155,
      "lo": 0.15455799297465508,
      "hi": 0.45777113644150835,
      "errH": 0.00007162557386886093,
      "errJ": 0.008168447385978883,
      "errQ": 0.021774459244348066
    },
    {
      "J": 1.3333333333333333,
      "L": 0.6666666666666666,
      "a": 1,
      "b": 1,
      "M": 1600,
      "phase": 0,
      "dt": 0.015,
      "eq": 0.30601276840142155,
      "lo": 0.1554688743559803,
      "hi": 0.4567604632155088,
      "errH": 0.000053614935083046156,
      "errJ": 0.004098196118396236,
      "errQ": 0.0066575672688089504
    },
    {
      "J": 1.3333333333333333,
      "L": 0.6666666666666666,
      "a": 1,
      "b": 1,
      "M": 1600,
      "phase": 1.3,
      "dt": 0.015,
      "eq": 0.30601276840142155,
      "lo": 0.1558257733247,
      "hi": 0.45647844654205594,
      "errH": 0.00007188724834161775,
      "errJ": 0.003919437136354564,
      "errQ": 0.010567688909180084
    },
    {
      "J": 1.130293357507697,
      "L": 0.869706642492303,
      "a": 1.2600297534721903,
      "b": 1.090510235365946,
      "M": 1600,
      "phase": 2.374148964625783,
      "dt": 0.015,
      "eq": 0.15828683208216776,
      "lo": 0.00881629095849878,
      "hi": 0.314460902261236,
      "errH": 0.00007240189956359,
      "errJ": 0.007937305339283496,
      "errQ": 0.015759709274297373
    },
    {
      "J": 1.1547751135755635,
      "L": 0.8452248864244364,
      "a": 1.242983842350077,
      "b": 0.8452996994485147,
      "M": 1600,
      "phase": 6.256104390998371,
      "dt": 0.015,
      "eq": 0.29685449093775895,
      "lo": 0.14870503321829884,
      "hi": 0.44763114849790775,
      "errH": 0.000052248213431194124,
      "errJ": 0.005581002595547613,
      "errQ": 0.008169108056647667
    },
    {
      "J": 1.1981652170561543,
      "L": 0.8018347829438456,
      "a": 1.0284269541385584,
      "b": 1.340949421573896,
      "M": 1600,
      "phase": 5.840913407024928,
      "dt": 0.015,
      "eq": 0.05273032607230882,
      "lo": -0.10154632805622997,
      "hi": 0.20344519586714374,
      "errH": 0.00006070126234036799,
      "errJ": 0.007825577751674473,
      "errQ": 0.014994781438350417
    },
    {
      "J": 1.1481960614681102,
      "L": 0.8518039385318898,
      "a": 0.833898947655689,
      "b": 0.8109585234080441,
      "M": 1600,
      "phase": 2.254409762476571,
      "dt": 0.015,
      "eq": 0.1671875038064235,
      "lo": 0.01713144393963954,
      "hi": 0.3208100836552233,
      "errH": 0.0000560868526321423,
      "errJ": 0.0038561565694128497,
      "errQ": 0.009914793134510547
    },
    {
      "J": 1.10648000930731,
      "L": 0.89351999069269,
      "a": 1.2944579159724525,
      "b": 0.7276959844049997,
      "M": 1600,
      "phase": 6.042738639009185,
      "dt": 0.015,
      "eq": 0.34224930381130825,
      "lo": 0.19492339490485516,
      "hi": 0.493425709921577,
      "errH": 0.00006613096324792345,
      "errJ": 0.006077599431737246,
      "errQ": 0.012275442317016383
    },
    {
      "J": 1.2140952310244986,
      "L": 0.7859047689755014,
      "a": 0.7186067000846379,
      "b": 1.0825703195412644,
      "M": 1600,
      "phase": 0.6840387790696696,
      "dt": 0.015,
      "eq": 0.012024391555060736,
      "lo": -0.14148330637479326,
      "hi": 0.16210314489939195,
      "errH": 0.000045145739213880987,
      "errJ": 0.00656688755095769,
      "errQ": 0.015604391303015561
    },
    {
      "J": 1.302804432652132,
      "L": 0.697195567347868,
      "a": 0.8679498713347129,
      "b": 1.1246953508001751,
      "M": 1600,
      "phase": 5.776726177302189,
      "dt": 0.015,
      "eq": 0.1625092699540433,
      "lo": 0.01019147513316937,
      "hi": 0.3145766676528392,
      "errH": 0.0000662009194482005,
      "errJ": 0.008755995030190311,
      "errQ": 0.014412986941927913
    },
    {
      "J": 1.1808168074871859,
      "L": 0.8191831925128142,
      "a": 1.1027686825837009,
      "b": 1.1064895724062809,
      "M": 1600,
      "phase": 3.325004334454425,
      "dt": 0.015,
      "eq": 0.14852044537332976,
      "lo": -0.002149639204389944,
      "hi": 0.29962298503718293,
      "errH": 0.000037655891049315215,
      "errJ": 0.018160793610410453,
      "errQ": 0.02079339583703549
    },
    {
      "J": 1.0859901726507402,
      "L": 0.9140098273492598,
      "a": 0.8107014881330542,
      "b": 0.7596466098097153,
      "M": 1600,
      "phase": 0.7922260737838224,
      "dt": 0.015,
      "eq": 0.12556283759590325,
      "lo": -0.024670672815599853,
      "hi": 0.27726561120545146,
      "errH": 0.000055401508197494564,
      "errJ": 0.0031178248278992404,
      "errQ": 0.008289606551644152
    },
    {
      "J": 0.8348937224945715,
      "L": 1.1651062775054286,
      "a": 0.8107171323965303,
      "b": 0.899914272420574,
      "M": 1600,
      "phase": 3.7627319199638443,
      "dt": 0.015,
      "eq": -0.21770766980900297,
      "lo": -0.3688766223062941,
      "hi": -0.06731611213932137,
      "errH": 0.000040003649659947627,
      "errJ": 0.0028600873901563073,
      "errQ": 0.0017397777782343637
    },
    {
      "J": 1.306290123825446,
      "L": 0.6937098761745538,
      "a": 0.8995688073220662,
      "b": 0.734119700093288,
      "M": 1600,
      "phase": 5.462790040490217,
      "dt": 0.015,
      "eq": 0.4248364513245715,
      "lo": 0.27551684969505175,
      "hi": 0.5753567234308098,
      "errH": 0.00007622485481639796,
      "errJ": 0.003285115737760913,
      "errQ": 0.011882348744061633
    },
    {
      "J": 0.9780438416876143,
      "L": 1.0219561583123857,
      "a": 0.6829158785636537,
      "b": 1.1178781033609995,
      "M": 1600,
      "phase": 1.4812627495871857,
      "dt": 0.015,
      "eq": -0.25519354297783403,
      "lo": -0.40886709953009087,
      "hi": -0.10455281291535136,
      "errH": 0.000053720726261863305,
      "errJ": 0.004073512080887021,
      "errQ": 0.011312595616217669
    }
  ],
  "refine": [
    {
      "J": 1.3333333333333333,
      "L": 0.6666666666666666,
      "a": 1,
      "b": 1,
      "M": 1600,
      "phase": 1.3,
      "dt": 0.03,
      "eq": 0.30601276840142155,
      "lo": 0.15565156437143243,
      "hi": 0.456467073479917,
      "errH": 0.00028669797404456965,
      "errJ": 0.0038767954483034384,
      "errQ": 0.010766200941350834
    },
    {
      "J": 1.3333333333333333,
      "L": 0.6666666666666666,
      "a": 1,
      "b": 1,
      "M": 1600,
      "phase": 1.3,
      "dt": 0.0075,
      "eq": 0.30601276840142155,
      "lo": 0.15587138318442445,
      "hi": 0.4564806356055158,
      "errH": 0.00001797265967184991,
      "errJ": 0.003925182679516248,
      "errQ": 0.010536842495621701
    }
  ],
  "thermal": [
    {
      "a": 1,
      "b": 1,
      "mu": 0,
      "mean": -0.0017795561205172074,
      "variance": 0.9962530861638473,
      "force": 0.0011814627132623564,
      "forceSE": 0.0017559923883490075
    },
    {
      "a": 0.5,
      "b": 0.5,
      "mu": 0,
      "mean": -0.0006502485337690523,
      "variance": 0.9913192328925265,
      "force": 0.00015515053418407648,
      "forceSE": 0.001112831665177416
    },
    {
      "a": 2,
      "b": 2,
      "mu": 0,
      "mean": 0.002502137346944501,
      "variance": 0.9986951675148847,
      "force": -0.001928684270403469,
      "forceSE": 0.003241391811768267
    },
    {
      "a": 0.75,
      "b": 1.25,
      "mu": -0.5,
      "mean": -0.502700565827919,
      "variance": 0.9951894967896553,
      "force": -0.0018649438691753781,
      "forceSE": 0.001808107815335795
    },
    {
      "a": 1.25,
      "b": 0.75,
      "mu": 0.5,
      "mean": 0.4975987055120181,
      "variance": 1.0052344187445827,
      "force": 0.0002798866151717911,
      "forceSE": 0.0018036226356915243
    },
    {
      "a": 1.0177766325883568,
      "b": 1.2380584918893875,
      "mu": -0.22028185930103072,
      "mean": -0.21996609261798505,
      "variance": 1.0004241485401526,
      "force": 0.0017406180654093405,
      "forceSE": 0.0019465763919931129
    },
    {
      "a": 1.0999115399084984,
      "b": 0.8446655509062111,
      "mu": 0.25524598900228734,
      "mean": 0.2628519910122321,
      "variance": 1.0090196211216815,
      "force": -0.0024359731833202454,
      "forceSE": 0.0017408879464265584
    },
    {
      "a": 0.7148215184919536,
      "b": 0.8767671764828264,
      "mu": -0.1619456579908728,
      "mean": -0.16096900875174158,
      "variance": 1.0099264048193062,
      "force": 0.0003232973817293268,
      "forceSE": 0.0014931106970251112
    },
    {
      "a": 1.0731344341300428,
      "b": 0.8826696668751537,
      "mu": 0.19046476725488914,
      "mean": 0.19375689766239662,
      "variance": 1.0042616679739989,
      "force": 0.00045683607696145843,
      "forceSE": 0.0017441596128928108
    },
    {
      "a": 1.1159547227434814,
      "b": 1.1235739507712423,
      "mu": -0.007619228027760938,
      "mean": -0.003493067815091249,
      "variance": 0.9921120178286055,
      "force": 0.0012189937990664634,
      "forceSE": 0.0019350142587347245
    },
    {
      "a": 1.1191068596206606,
      "b": 0.7342094373889267,
      "mu": 0.38489742223173384,
      "mean": 0.38778341916357567,
      "variance": 1.0033317421128713,
      "force": -0.0013951626972617706,
      "forceSE": 0.0016819232340334188
    },
    {
      "a": 1.3524691606871784,
      "b": 1.318392182979733,
      "mu": 0.034076977707445444,
      "mean": 0.03241385283553363,
      "variance": 1.0026126238013533,
      "force": 0.004590635830697618,
      "forceSE": 0.0022685639539579976
    },
    {
      "a": 0.9370736970566214,
      "b": 1.184292529989034,
      "mu": -0.24721883293241254,
      "mean": -0.24061936407989348,
      "variance": 1.0009155352077033,
      "force": -0.0038516737991131198,
      "forceSE": 0.0018572985348245074
    }
  ]
}
```

```javascript
function experiment(){
let seed=2612026;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed+.5)/4294967296}function normal(){return Math.sqrt(-2*Math.log(rand()))*Math.cos(2*Math.PI*rand())}
const K=.25;
function freq(q,a,b){return [Math.exp(-a*q),Math.exp(b*q)]}
function equilibrium(J,L,a,b){let lo=-5,hi=5;for(let i=0;i<70;i++){let q=(lo+hi)/2,[w,v]=freq(q,a,b);if(a*J*w-b*L*v-K*q>0)lo=q;else hi=q}return (lo+hi)/2}
function dyn(J,L,a,b,M,phase,dt=.015){
let eq=equilibrium(J,L,a,b),q=eq+.15,Q=q,p=0,P=0,[w,v]=freq(q,a,b),x=Math.sqrt(2*J/w)*Math.cos(phase),u=-Math.sqrt(2*J*w)*Math.sin(phase),y=Math.sqrt(2*L/v)*Math.cos(phase+.71),z=-Math.sqrt(2*L*v)*Math.sin(phase+.71);
function energy(){let [w,v]=freq(q,a,b);return p*p/(2*M)+K*q*q/2+(u*u+w*w*x*x+z*z+v*v*y*y)/2}
function forces(){let [w,v]=freq(q,a,b);return [a*w*w*x*x-b*v*v*y*y-K*q,-w*w*x,-v*v*y]}
function av(q){let [w,v]=freq(q,a,b);return a*J*w-b*L*v-K*q}
let H=energy(),errH=0,errJ=0,errQ=0,lo=Infinity,hi=-Infinity,steps=Math.ceil(20*Math.sqrt(M)/dt),h=20*Math.sqrt(M)/steps;
for(let i=0;i<steps;i++){
let f=forces();p+=h*f[0]/2;u+=h*f[1]/2;z+=h*f[2]/2;P+=h*av(Q)/2;
q+=h*p/M;x+=h*u;y+=h*z;Q+=h*P/M;
f=forces();p+=h*f[0]/2;u+=h*f[1]/2;z+=h*f[2]/2;P+=h*av(Q)/2;
if(i%16===0||i===steps-1){let [w,v]=freq(q,a,b);errH=Math.max(errH,Math.abs(energy()/H-1));errJ=Math.max(errJ,Math.abs((u*u+w*w*x*x)/(2*w*J)-1),Math.abs((z*z+v*v*y*y)/(2*v*L)-1));errQ=Math.max(errQ,Math.abs(q-Q));lo=Math.min(lo,q);hi=Math.max(hi,q)}
}
return {J,L,a,b,M,phase,dt,eq,lo,hi,errH,errJ,errQ}
}
let runs=[];for(let r of [.5,1,2])for(let M of [100,400,1600])for(let phase of [0,1.3])runs.push(dyn(2*r/(1+r),2/(1+r),1,1,M,phase));
for(let i=0;i<12;i++){let r=.5+1.5*rand(),a=.65+.7*rand(),b=.65+.7*rand();runs.push(dyn(2*r/(1+r),2/(1+r),a,b,1600,6.28*rand()))}
let refine=[dyn(4/3,2/3,1,1,1600,1.3,.03),dyn(4/3,2/3,1,1,1600,1.3,.0075)];
let thermal=[];for(let [a,b] of [[1,1],[.5,.5],[2,2],[.75,1.25],[1.25,.75],...Array.from({length:8},()=>[.6+.8*rand(),.6+.8*rand()])]){
let beta=4,mu=(a-b)/(beta*K),sd=1/Math.sqrt(beta*K),N=100000,s=0,s2=0,f=0,f2=0;
for(let i=0;i<N;i++){let q=mu+sd*normal(),X=normal()/Math.sqrt(beta),Y=normal()/Math.sqrt(beta);let force=a*X*X-b*Y*Y-K*q;s+=q;s2+=q*q;f+=force;f2+=force*force}
let mean=s/N,variance=s2/N-mean*mean,force=f/N,forceSE=Math.sqrt((f2/N-force*force)/N);
thermal.push({a,b,mu,mean,variance,force,forceSE})
}
let max=(r,k)=>Math.max(...r.map(x=>x[k])),byM=[100,400,1600].map(M=>({M,errQ:max(runs.slice(0,18).filter(x=>x.M===M),"errQ"),errJ:max(runs.slice(0,18).filter(x=>x.M===M),"errJ")}));
if(!(max(runs,"errH")<.002&&max(runs.filter(x=>x.M===1600),"errQ")<.03&&max(runs.filter(x=>x.M===1600),"errJ")<.04&&thermal.every(t=>Math.abs(t.mean-t.mu)<.02&&Math.abs(t.variance-1)<.025&&Math.abs(t.force)<5*t.forceSE)))throw Error(JSON.stringify({runs,thermal,refine,byM}));
return {count:runs.length+refine.length,maxH:max(runs,"errH"),byM,runs,refine,thermal}
}
console.log(JSON.stringify(experiment(),null,2));
```

Physical falsification protocol: measure q from orthogonal length gauges; measure individual mode energies and calibrated frequencies, derive actions E_i/omega_i; independently calibrate K and inertia M with modes off. Prepare equal and unequal actions at same total action, vary initial phases and wall inertia, measure turning points and time-resolved stress. Independently thermalize modes at common classical temperature and measure conditional mean force versus q rather than infer it from histogram alone. For equal frequency exponents thermal wave stress cancels even at nonzero q, whereas prepared fixed actions give restoring stress. Use unequal power-law exponents and mechanical bias controls. Bath coupling and timescale matter; no claim isolated dynamics reach canonical ensemble. Any claimed arithmetic shape selection must survive preparation changes and independently characterized ensembles. This is an ordinary distinction between prepared adiabatic action and equilibrated energy, not arithmetic-specific physics or novel empirical finding.

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for explicit two-mode Hamiltonian and exact classical ensemble calculation; independent audit pending. Retain preparation-vs-selection control for P-M20, not competing geometric-moduli model. No user notification; no board/schedule/protected changes. RESUME HERE: await manager autonomous moduli results, then test an independently observable dynamical criterion separating phase-space equilibration from frozen mode action; avoid another generic instability or static geometry sweep.


## X27 — 2026-12-02 UTC: action leakage measured at an autonomous avoided crossing

Manager P-M21 synthesis handoff (BOARD blob 753a93f9cc893eb4eaebf903f7f386ee2b269f04), X26 previous EXPOSITION blob 2285424b1fec2243d6b4a0f2722acc9c0a751168. Root AGENTS and continuity guidance read; no repeat of manager's shape Hessian or other lanes' scattering. Physical hypothesis: reciprocal coupling of two oscillator modes can erase the prepared actions that stabilize shape in X26; distinguish genuine equilibration from deterministic mode conversion and test whether the conversion threshold is arithmetic-specific. Model contains no prime, zeta, golden or fitted constants.

Let q be a dimensionless logarithmic shape coordinate, p its mechanical momentum, M>0 generalized inertia, and z a complex two-mode canonical amplitude. In energy units E0 and time units t0, the dimensionless Hamiltonian is H=p²/(2M)+z†[w0 I+d(q) sigma_z+g sigma_x]z. Frequencies w0=3, d, g in t0^-1 units; amplitudes squared in E0 t0 units. M in E0 t0² units. No spring or externally prescribed sweep; initial momentum is preparation. Positive wave energy throughout tested profiles because w0>sqrt(d²+g²) globally for their parameters. This is a lumped, number-conserving coupled-mode model, not a moving-boundary Maxwell derivation. Equations i zdot=B(q)z, qdot=p/M, pdot=-d'(q)z†sigma_z z follow from the same autonomous H. Total action N=z†z and H are exact constants. In terms of normalized Bloch S=z†sigma z/N, Sdot=2(g,0,d) cross S; qddot=-N d' S_z/M. The exact instantaneous upper eigenmode action fraction is P+=(1+(g S_x+d S_z)/sqrt(g²+d²))/2 away from degeneracy; it is not generally the bare mode population. At g=0 the latter is exactly frozen and a crossing swaps eigenvalue ordering. At g>0 a slow sweep can change bare occupation almost completely while keeping instantaneous eigenmode occupation frozen. Neither process implies equilibration. All dynamics time reversible, no attracting distribution claimed.

Use d=a tanh(q) or controls a q/sqrt(1+q²), a atan(q); all cross at q=0 with slope a. Start q=-2 in lower eigenmode, positive velocity v; stop on reaching q=+2 or first reversal. For a weakly curved, approximately constant-speed isolated crossing, the ordinary infinite linear-sweep Landau-Zener upper fraction is P_LZ=exp[-pi g²/(a v_cross)], in these angular-frequency units. This is an asymptotic comparison, not an exact formula for nonlinear self-consistent sweeps. No threshold is fixed by arithmetic. A second, exact prediction comes from conservation: at q=0 wave energy is at least N(w0-g). Hence crossing is impossible if initial mechanical kinetic energy is less than N(sqrt(d(-2)²+g²)-g). Sufficient energy does not in general guarantee passage; excitation may consume more energy. The two thresholds (accessibility and conversion) are independently measurable. In physical units compare E_mech with J[omega_initial_split/2 - omega_min_split/2], and compare (half-gap frequency)² with the measured local detuning slope times speed.

Executed local JS RK4, 34 runs (12 regular including 3 uncoupled, 16 randomized alternative constitutive profiles including power-law tail, 4 finite inertia and 2 timestep refinements). 33 traversals and one energy-forbidden reversal. All explicit assertions passed. At g=.05, v=.004, N=.001 and tanh profile, initial energy for M=100 is .0008 < required 0.0009153233526372577; turn q=-0.15890525547630624. For M=300 crossing speed falls to 0.003136951926447518, giving P+=0.08153041909729813, compared with local-speed prediction 0.08178197316530508 and initial-speed prediction 0.14036692269412016. Across all traversals max absolute discrepancy from the approximate crossing prediction 0.0009952614141611749; randomized alternative-profile maximum 0.0007401738023331828. Maximum sampled pre-terminal absolute energy drift 7.275957614183426e-12; squared Bloch length error 0.000006059196467567141; interpolation at terminal event is not included in these drift bounds. Refinement P+ difference 1.2304096630444405e-10; this does not establish uniform error bounds. g=.1,v=.003 gives near-complete conversion of bare occupation with upper eigenmode fraction about 2.91e-5, while g=0 yields exact upper fraction 1 on the other side. No zeta-specific spectrum. This directly discriminates mode conversion from thermalization and demonstrates that measuring total action alone cannot certify frozen individual actions.

Physical experiment: measure the two eigenfrequencies and calibrated mixing angle at fixed shape, release the mechanical coordinate with known energy, record independent shape velocimetry, both complex mode quadratures and total energy. Project onto instantaneous eigenmodes; repeat with initial phase changes, variable g and mechanical inertia, equal total action and unequal bare action, as well as g=0. Predict crossing failure using the energy inequality before invoking adiabaticity. A single deterministic conversion is not mixing: test reversibility by reversing p and conjugating z, and measure repeated-passage phase dependence; only loss of preparation memory in suitably defined ensemble observables could support equilibration. No actual device measurements, no proof of thermalization, no CI or independent audit.

Receipt:
```json
{
  "summary": {
    "cases": 34,
    "crossed": 33,
    "maxPerror": 0.0009952614141611749,
    "maxH": 7.275957614183426e-12,
    "maxS": 0.000006059196467567141,
    "refineDiff": 1.2304096630444405e-10,
    "blocked": {
      "g": 0.05,
      "v": 0.004,
      "M": 100,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": -0.15890525547630624,
      "t": 701.5199999996038,
      "cross": null,
      "pu": 6.402826879803314e-9,
      "pa": null,
      "initialPrediction": 0.14036692269412016,
      "error": null,
      "errH": 7.806255641895632e-18,
      "errS": 1.2212453270876722e-14,
      "barrier": 0.0009153233526372577,
      "initialKE": 0.0008
    },
    "backreaction": [
      {
        "g": 0.05,
        "v": 0.004,
        "M": 300,
        "shape": 0,
        "a": 1,
        "dt": 0.03,
        "N": 0.001,
        "q": 2,
        "t": 1090.340847335094,
        "cross": 0.003136951926447518,
        "pu": 0.08153041909729813,
        "pa": 0.08178197316530508,
        "initialPrediction": 0.14036692269412016,
        "error": 0.00025155406800694835,
        "errH": 4.85722573273506e-17,
        "errS": 9.7659560771568e-7,
        "barrier": 0.0009153233526372577,
        "initialKE": 0.0024
      },
      {
        "g": 0.05,
        "v": 0.004,
        "M": 1000,
        "shape": 0,
        "a": 1,
        "dt": 0.03,
        "N": 0.001,
        "q": 2,
        "t": 1025.228147073973,
        "cross": 0.003761432893511102,
        "pu": 0.12400323726654017,
        "pa": 0.12393114147208897,
        "initialPrediction": 0.14036692269412016,
        "error": 0.00007209579445119352,
        "errH": 8.326672684688674e-17,
        "errS": 0.0000013764818833639225,
        "barrier": 0.0009153233526372577,
        "initialKE": 0.008
      },
      {
        "g": 0.05,
        "v": 0.004,
        "M": 3000,
        "shape": 0,
        "a": 1,
        "dt": 0.03,
        "N": 0.001,
        "q": 2,
        "t": 1008.262115650418,
        "cross": 0.003922052039287594,
        "pu": 0.13513514871739413,
        "pa": 0.1349948747370075,
        "initialPrediction": 0.14036692269412016,
        "error": 0.0001402739803866293,
        "errH": 9.645062526431047e-16,
        "errS": 0.0000014621286151816903,
        "barrier": 0.0009153233526372577,
        "initialKE": 0.024
      }
    ],
    "powerAndRandomMax": 0.0007401738023331828
  },
  "rows": [
    {
      "g": 0,
      "v": 0.003,
      "M": 2000000,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 1333.4047517182887,
      "cross": 0.0029998393244338693,
      "pu": 1,
      "pa": 1,
      "initialPrediction": 1,
      "error": 0,
      "errH": 1.8118839761882555e-13,
      "errS": 0,
      "barrier": 0.0009640275800758169,
      "initialKE": 9
    },
    {
      "g": 0,
      "v": 0.01,
      "M": 2000000,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 400.0019280767488,
      "cross": 0.009999951798504847,
      "pu": 1,
      "pa": 1,
      "initialPrediction": 1,
      "error": 0,
      "errH": 1.8900436771218665e-12,
      "errS": 0,
      "barrier": 0.0009640275800758169,
      "initialKE": 100
    },
    {
      "g": 0,
      "v": 0.03,
      "M": 2000000,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 133.3334047428773,
      "cross": 0.029999983932869376,
      "pu": 1,
      "pa": 1,
      "initialPrediction": 1,
      "error": 0,
      "errH": 2.5011104298755527e-12,
      "errS": 0,
      "barrier": 0.0009640275800758169,
      "initialKE": 900
    },
    {
      "g": 0.025,
      "v": 0.003,
      "M": 2000000,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 1333.381172230092,
      "cross": 0.002999841454371747,
      "pu": 0.5197357089901963,
      "pa": 0.519684667180027,
      "initialPrediction": 0.5197026439648156,
      "error": 0.00005104181016923892,
      "errH": 4.085620730620576e-13,
      "errS": 0.000004109478517477783,
      "barrier": 0.0009393516864437141,
      "initialKE": 9
    },
    {
      "g": 0.025,
      "v": 0.01,
      "M": 2000000,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 400.0016922766364,
      "cross": 0.009999952163910263,
      "pu": 0.8217557183273401,
      "pa": 0.8217241862176355,
      "initialPrediction": 0.8217249580338772,
      "error": 0.000031532109704524025,
      "errH": 1.0516032489249483e-12,
      "errS": 7.23160720639271e-7,
      "barrier": 0.0009393516864437141,
      "initialKE": 100
    },
    {
      "g": 0.025,
      "v": 0.03,
      "M": 2000000,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 133.33340165543308,
      "cross": 0.02999998400242501,
      "pu": 0.9366689386190618,
      "pa": 0.9366459885464204,
      "initialPrediction": 0.9366460212365959,
      "error": 0.000022950072641303443,
      "errH": 3.410605131648481e-12,
      "errS": 9.731707761861941e-8,
      "barrier": 0.0009393516864437141,
      "initialKE": 900
    },
    {
      "g": 0.05,
      "v": 0.003,
      "M": 2000000,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 1333.35912646074,
      "cross": 0.0029998460876731452,
      "pu": 0.07306099413012063,
      "pa": 0.07293926293596138,
      "initialPrediction": 0.07294906084933912,
      "error": 0.00012173119415924416,
      "errH": 2.0961010704922955e-13,
      "errS": 0.0000011231176608728077,
      "barrier": 0.0009153233526372577,
      "initialKE": 9
    },
    {
      "g": 0.05,
      "v": 0.01,
      "M": 2000000,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 400.0012068590439,
      "cross": 0.009999953145988213,
      "pu": 0.45616402790444266,
      "pa": 0.455936449952007,
      "initialPrediction": 0.45593812776599624,
      "error": 0.0002275779524356647,
      "errH": 9.805489753489383e-13,
      "errS": 0.0000012337045459664964,
      "barrier": 0.0009153233526372577,
      "initialKE": 100
    },
    {
      "g": 0.05,
      "v": 0.03,
      "M": 2000000,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 133.33339349776176,
      "cross": 0.029999984203035932,
      "pu": 0.7698401291526684,
      "pa": 0.7696653063913372,
      "initialPrediction": 0.7696654124932398,
      "error": 0.00017482276133118368,
      "errH": 7.275957614183426e-12,
      "errS": 2.9279123270331553e-7,
      "barrier": 0.0009153233526372577,
      "initialKE": 900
    },
    {
      "g": 0.1,
      "v": 0.003,
      "M": 2000000,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 1333.355172770424,
      "cross": 0.002999854911695813,
      "pu": 0.000029142831755590848,
      "pa": 0.000028304719790156185,
      "initialPrediction": 0.000028319059145162073,
      "error": 8.381119654346632e-7,
      "errH": 1.4033219031261979e-13,
      "errS": 4.967000144517897e-10,
      "barrier": 0.000869200276076537,
      "initialKE": 9
    },
    {
      "g": 0.1,
      "v": 0.01,
      "M": 2000000,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 400.0006491340169,
      "cross": 0.009999955898265373,
      "pu": 0.04354873925286601,
      "pa": 0.04321331953780091,
      "initialPrediction": 0.04321391826377226,
      "error": 0.0003354197150651009,
      "errH": 4.689582056016661e-13,
      "errS": 2.1321590959466619e-7,
      "barrier": 0.000869200276076537,
      "initialKE": 100
    },
    {
      "g": 0.1,
      "v": 0.03,
      "M": 2000000,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 133.33337282010402,
      "cross": 0.029999984900104613,
      "pu": 0.35191488362768664,
      "pa": 0.35091962221352546,
      "initialPrediction": 0.3509198071784109,
      "error": 0.0009952614141611749,
      "errH": 6.934897101018578e-12,
      "errS": 3.8787199208023537e-7,
      "barrier": 0.000869200276076537,
      "initialKE": 900
    },
    {
      "g": 0.06365411407779901,
      "v": 0.01013314226269722,
      "M": 2000000,
      "shape": 1,
      "a": 0.8479191330261528,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 394.74496212183664,
      "cross": 0.01013310694896035,
      "pu": 0.22803347359038284,
      "pa": 0.22729329978804966,
      "initialPrediction": 0.22729447331497646,
      "error": 0.0007401738023331828,
      "errH": 1.4068746168049984e-12,
      "errS": 2.0196981898035204e-7,
      "barrier": 0.0006974144315608233,
      "initialKE": 102.68057211606053
    },
    {
      "g": 0.04271997983567417,
      "v": 0.020200017970986663,
      "M": 2000000,
      "shape": 2,
      "a": 1.1003852664027363,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 198.0198787344854,
      "cross": 0.020199988164007292,
      "pu": 0.7726832798329768,
      "pa": 0.7726427944943978,
      "initialPrediction": 0.77264308857144,
      "error": 0.00004048533857903269,
      "errH": 4.547473508864641e-12,
      "errS": 0.0000013137139254215668,
      "barrier": 0.0011763189260430545,
      "initialKE": 408.04072602818417
    },
    {
      "g": 0.04256993461865932,
      "v": 0.00886173409037292,
      "M": 2000000,
      "shape": 1,
      "a": 1.2890354810282587,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 451.3813395606473,
      "cross": 0.008861670115563117,
      "pu": 0.6076286066528185,
      "pa": 0.6075037296823599,
      "initialPrediction": 0.607505915507454,
      "error": 0.00012487697045859836,
      "errH": 2.1458390619955026e-12,
      "errS": 0.0000037856997461283015,
      "barrier": 0.0011111640799675625,
      "initialKE": 78.53033108847757
    },
    {
      "g": 0.022839079909026623,
      "v": 0.008549883636645973,
      "M": 2000000,
      "shape": 2,
      "a": 0.7797441232483834,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 467.84500435505004,
      "cross": 0.008549833586419751,
      "pu": 0.7821219922025873,
      "pa": 0.7820717949390983,
      "initialPrediction": 0.7820729202954991,
      "error": 0.00005019726348898246,
      "errH": 1.8047785488306545e-12,
      "errS": 3.8404801028235624e-7,
      "barrier": 0.0008407556863188198,
      "initialKE": 73.10051020018656
    },
    {
      "g": 0.055051510869525366,
      "v": 0.007431391697376967,
      "M": 2000000,
      "shape": 1,
      "a": 1.2934494278393687,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 538.2603753455778,
      "cross": 0.007431316060415432,
      "pu": 0.37161119884917404,
      "pa": 0.3713751161489586,
      "initialPrediction": 0.3713788602889914,
      "error": 0.0002360827002154675,
      "errH": 5.044853423896711e-13,
      "errS": 0.000004535352955081784,
      "barrier": 0.0011031539142392546,
      "initialKE": 55.22558255984331
    },
    {
      "g": 0.07057379682548344,
      "v": 0.01844167206529528,
      "M": 2000000,
      "shape": 2,
      "a": 0.7595930755604058,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 216.9002249920687,
      "cross": 0.01844165042230708,
      "pu": 0.3278839261174243,
      "pa": 0.3272576772179475,
      "initialPrediction": 0.3272581062236962,
      "error": 0.0006262488994767668,
      "errH": 4.547473508864641e-12,
      "errS": 2.0015226032121802e-7,
      "barrier": 0.0007733647231623443,
      "initialKE": 340.09526856389226
    },
    {
      "g": 0.05526548227760941,
      "v": 0.007684072056785226,
      "M": 2000000,
      "shape": 1,
      "a": 0.967475352436304,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 520.5592258136094,
      "cross": 0.007684018082206968,
      "pu": 0.27549959083893516,
      "pa": 0.27507472467708927,
      "initialPrediction": 0.275077218582617,
      "error": 0.00042486616184589376,
      "errH": 3.197442310920451e-13,
      "errS": 6.61070178376022e-7,
      "barrier": 0.0008118337736261063,
      "initialKE": 59.04496337386753
    },
    {
      "g": 0.049795705582946534,
      "v": 0.007666510819457472,
      "M": 2000000,
      "shape": 2,
      "a": 1.142850396549329,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 521.7532451598838,
      "cross": 0.0076664301596705104,
      "pu": 0.41121739721551626,
      "pa": 0.4110251083445326,
      "initialPrediction": 0.41102895320681143,
      "error": 0.000192288870983659,
      "errH": 4.689582056016661e-13,
      "errS": 0.000006059196467567141,
      "barrier": 0.0012164891138767538,
      "initialKE": 58.77538814485848
    },
    {
      "g": 0.031660080659203234,
      "v": 0.007307779543101788,
      "M": 2000000,
      "shape": 1,
      "a": 0.8092935071326792,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 547.3645390638897,
      "cross": 0.007307731010756359,
      "pu": 0.5873170397070451,
      "pa": 0.5871599978783891,
      "initialPrediction": 0.5871620741700908,
      "error": 0.00015704182865594607,
      "errH": 3.552713678800501e-13,
      "errS": 2.8662275619595334e-7,
      "barrier": 0.0006928860843689726,
      "initialKE": 53.403641850576975
    },
    {
      "g": 0.03914760901592672,
      "v": 0.020020437930710615,
      "M": 2000000,
      "shape": 2,
      "a": 0.8939602287951857,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 199.7960390806812,
      "cross": 0.020020413539322525,
      "pu": 0.7642842568204433,
      "pa": 0.7641352873716163,
      "initialPrediction": 0.7641355378108609,
      "error": 0.0001489694488270299,
      "errH": 1.9326762412674725e-12,
      "errS": 3.918892044207922e-7,
      "barrier": 0.0009513732151257073,
      "initialKE": 400.8179349374363
    },
    {
      "g": 0.03262724720407277,
      "v": 0.011605479201301932,
      "M": 2000000,
      "shape": 1,
      "a": 0.8250392662361263,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 344.6655378452293,
      "cross": 0.01160544793882184,
      "pu": 0.7053626334327125,
      "pa": 0.7051953670951318,
      "initialPrediction": 0.7051960306001605,
      "error": 0.0001672663375807959,
      "errH": 1.7905676941154525e-12,
      "errS": 1.7331699198042116e-7,
      "barrier": 0.000706031246232016,
      "initialKE": 134.68714749185173
    },
    {
      "g": 0.06321850270032883,
      "v": 0.01479044773709029,
      "M": 2000000,
      "shape": 2,
      "a": 1.1496671966742724,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 270.4453467679276,
      "cross": 0.014790405832387015,
      "pu": 0.4781860135490414,
      "pa": 0.4778824870666481,
      "initialPrediction": 0.47788348681125814,
      "error": 0.0003035264823932904,
      "errH": 1.4779288903810084e-12,
      "errS": 0.0000033566810874186004,
      "barrier": 0.0012112030231005702,
      "initialKE": 218.75734426359926
    },
    {
      "g": 0.041982559538446367,
      "v": 0.008693270269781351,
      "M": 2000000,
      "shape": 1,
      "a": 1.1422281901352107,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 460.1282292524766,
      "cross": 0.008693212643472179,
      "pu": 0.5727126527452495,
      "pa": 0.5725582666314761,
      "initialPrediction": 0.5725603831040044,
      "error": 0.00015438611377338596,
      "errH": 8.100187187665142e-13,
      "errS": 0.0000019189083411141894,
      "barrier": 0.0009805196292010433,
      "initialKE": 75.57294798346433
    },
    {
      "g": 0.02016598858870566,
      "v": 0.006106564552523196,
      "M": 2000000,
      "shape": 2,
      "a": 1.0125150178093463,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 655.041464141684,
      "cross": 0.00610647326630172,
      "pu": 0.8133325012279238,
      "pa": 0.8133191307698457,
      "initialPrediction": 0.8133216430433067,
      "error": 0.000013370458078032499,
      "errH": 4.760636329592671e-13,
      "errS": 0.0000022941431460088424,
      "barrier": 0.001101020085551819,
      "initialKE": 37.290130634132815
    },
    {
      "g": 0.07058376962784678,
      "v": 0.011767956675961613,
      "M": 2000000,
      "shape": 1,
      "a": 1.1224944438785314,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 339.9067180177045,
      "cross": 0.011767915893981221,
      "pu": 0.3062949489576629,
      "pa": 0.3057816653290727,
      "initialPrediction": 0.305782920940901,
      "error": 0.0005132836285902109,
      "errH": 1.4495071809506044e-12,
      "errS": 0.000001119403161498056,
      "barrier": 0.0009358838601374706,
      "initialKE": 138.4848043273095
    },
    {
      "g": 0.06883545378223062,
      "v": 0.013290315262041986,
      "M": 2000000,
      "shape": 2,
      "a": 0.7842224338557571,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 300.971419617786,
      "cross": 0.01329028431946171,
      "pu": 0.24031652504191775,
      "pa": 0.23973086586634948,
      "initialPrediction": 0.23973166302840407,
      "error": 0.0005856591755682705,
      "errH": 2.0179413695586845e-12,
      "errS": 2.8009584451815783e-7,
      "barrier": 0.0008021397922781926,
      "initialKE": 176.63247976446613
    },
    {
      "g": 0.05,
      "v": 0.004,
      "M": 100,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": -0.15890525547630624,
      "t": 701.5199999996038,
      "cross": null,
      "pu": 6.402826879803314e-9,
      "pa": null,
      "initialPrediction": 0.14036692269412016,
      "error": null,
      "errH": 7.806255641895632e-18,
      "errS": 1.2212453270876722e-14,
      "barrier": 0.0009153233526372577,
      "initialKE": 0.0008
    },
    {
      "g": 0.05,
      "v": 0.004,
      "M": 300,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 1090.340847335094,
      "cross": 0.003136951926447518,
      "pu": 0.08153041909729813,
      "pa": 0.08178197316530508,
      "initialPrediction": 0.14036692269412016,
      "error": 0.00025155406800694835,
      "errH": 4.85722573273506e-17,
      "errS": 9.7659560771568e-7,
      "barrier": 0.0009153233526372577,
      "initialKE": 0.0024
    },
    {
      "g": 0.05,
      "v": 0.004,
      "M": 1000,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 1025.228147073973,
      "cross": 0.003761432893511102,
      "pu": 0.12400323726654017,
      "pa": 0.12393114147208897,
      "initialPrediction": 0.14036692269412016,
      "error": 0.00007209579445119352,
      "errH": 8.326672684688674e-17,
      "errS": 0.0000013764818833639225,
      "barrier": 0.0009153233526372577,
      "initialKE": 0.008
    },
    {
      "g": 0.05,
      "v": 0.004,
      "M": 3000,
      "shape": 0,
      "a": 1,
      "dt": 0.03,
      "N": 0.001,
      "q": 2,
      "t": 1008.262115650418,
      "cross": 0.003922052039287594,
      "pu": 0.13513514871739413,
      "pa": 0.1349948747370075,
      "initialPrediction": 0.14036692269412016,
      "error": 0.0001402739803866293,
      "errH": 9.645062526431047e-16,
      "errS": 0.0000014621286151816903,
      "barrier": 0.0009153233526372577,
      "initialKE": 0.024
    }
  ],
  "ref": [
    {
      "g": 0.05,
      "v": 0.01,
      "M": 2000000,
      "shape": 0,
      "a": 1,
      "dt": 0.015,
      "N": 0.001,
      "q": 2,
      "t": 400.00120685892267,
      "cross": 0.009999953145986494,
      "pu": 0.45616402710780124,
      "pa": 0.4559364499519454,
      "initialPrediction": 0.45593812776599624,
      "error": 0.00022757715585586258,
      "errH": 1.3926637620897964e-12,
      "errS": 3.855568908583962e-8,
      "barrier": 0.0009153233526372577,
      "initialKE": 100
    },
    {
      "g": 0.05,
      "v": 0.01,
      "M": 2000000,
      "shape": 0,
      "a": 1,
      "dt": 0.0075,
      "N": 0.001,
      "q": 2,
      "t": 400.00120685886384,
      "cross": 0.009999953145986005,
      "pu": 0.4561640269847603,
      "pa": 0.45593644995192784,
      "initialPrediction": 0.45593812776599624,
      "error": 0.0002275770328324378,
      "errH": 1.1226575225009583e-12,
      "errS": 1.206097555161989e-9,
      "barrier": 0.0009153233526372577,
      "initialKE": 100
    }
  ]
}
```

Reproduction (standalone Node JS):
```javascript
function experiment(){
function d(q,shape,a){return shape===0?[a*Math.tanh(q),a/Math.cosh(q)**2]:shape===1?[a*q/Math.sqrt(1+q*q),a/(1+q*q)**1.5]:[a*Math.atan(q),a/(1+q*q)]}
function run(g,v,M,shape=0,a=1,dt=.03,N=.001){
const q0=-2;let [b0]=d(q0,shape,a),r=Math.hypot(g,b0),y=[q0,v,-g/r,0,-b0/r],h0=M*v*v/2+N*(3-r),errH=0,errS=0,cross=null,t=0,barrier=N*(r-g);
function f(y){let [q,v,x,y1,z]=y,[b,bp]=d(q,shape,a);return [v,-N*bp*z/M,-2*b*y1,2*(b*x-g*z),2*g*y1]}
function add(y,k,h){return y.map((x,i)=>x+h*k[i])}
for(let n=0;n<2000000;n++){let k=f(y),l=f(add(y,k,dt/2)),m=f(add(y,l,dt/2)),p=f(add(y,m,dt)),z=y.map((x,i)=>x+dt*(k[i]+2*l[i]+2*m[i]+p[i])/6);
if(cross===null&&y[0]<=0&&z[0]>0){let f=-y[0]/(z[0]-y[0]);cross=y[1]+f*(z[1]-y[1]);}
if(z[0]>=2){let f=(2-y[0])/(z[0]-y[0]);z=y.map((x,i)=>x+f*(z[i]-x));t+=f*dt;y=z;break}
t+=dt;y=z;if(n%10===0){let [q,u,x,b,z]=y,[h]=d(q,shape,a);errH=Math.max(errH,Math.abs(M*u*u/2+N*(3+h*z+g*x)-h0));errS=Math.max(errS,Math.abs(x*x+b*b+z*z-1))}
if(y[1]<0)break;
}
let [q,u,x,b,z]=y,[h]=d(q,shape,a),pu=(1+(g*x+h*z)/Math.hypot(g,h))/2,pa=cross===null?null:Math.exp(-Math.PI*g*g/(a*cross)),initialPrediction=Math.exp(-Math.PI*g*g/(a*v));return {g,v,M,shape,a,dt,N,q,t,cross,pu,pa,initialPrediction,error:pa===null?null:Math.abs(pu-pa),errH,errS,barrier,initialKE:M*v*v/2};}
let rows=[];for(let g of [0,.025,.05,.1])for(let v of [.003,.01,.03])rows.push(run(g,v,2e6));
let seed=27;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
for(let i=0;i<16;i++){let a=.7+.6*rand(),g=.02+.06*rand(),v=.004+.02*rand();rows.push(run(g,v,2e6,1+i%2,a));}
for(let M of [100,300,1000,3000])rows.push(run(.05,.004,M));
let ref=[run(.05,.01,2e6,0,1,.015),run(.05,.01,2e6,0,1,.0075)];let all=[...rows,...ref],crossed=all.filter(x=>x.cross!==null);
let max=(r,k)=>Math.max(...r.map(x=>x[k]));let summary={cases:all.length,crossed:crossed.length,maxPerror:max(crossed,"error"),maxH:max(all,"errH"),maxS:max(all,"errS"),refineDiff:Math.abs(ref[0].pu-ref[1].pu),blocked:rows[28],backreaction:rows.slice(29),powerAndRandomMax:max(rows.slice(12,28),"error")};
if(!(crossed.length===33&&crossed.every(x=>x.q===2)&&rows[28].q<0&&rows[28].initialKE<rows[28].barrier&&summary.maxPerror<.002&&summary.maxH<1e-10&&summary.maxS<1e-5&&summary.refineDiff<1e-7&&rows.slice(0,3).every(x=>x.pu===1)))throw Error(JSON.stringify(summary));
return {summary,rows,ref};}
console.log(JSON.stringify(experiment(),null,2));
```

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact action/energy bound and finite numerical experiment. Ordinary avoided crossing, not an arithmetic selector; no user notification. No board, workflow, schedule or previous result changes. RESUME HERE: distinguish repeated reciprocal passage and phase-memory from statistically stationary redistribution with a third independent mode or separately calibrated dephasing control, unless manager has a more direct physical discriminator. Do not infer equilibration from a single conversion or a fitted decay.


## X28 — 2026-12-02 UTC: repeated reciprocal crossings, phase memory and the energy-neutral dephasing control

Manager board P-M22 (blob 264d7018d1243817d94580dad749533fd06893cc), X27 exposition prior blob 29a04afb28ba34051a5a199fafb331a72903bd4e. Root AGENTS and continuity protocol consulted. Scope is independent RH physics, not Cathedral calculation, not manager thermal stress. Hypothesis: multiple reciprocal passages erase initial mode preparation and create a population selector without a bath. Test against an independently specified phase-randomization control, not presumed equilibrium.

Extend X27 by harmonic restoring energy: H=M(v²+Omega² q²)/2+N(omega0+g Sx+d(q) Sz), with d=a tanh q or power-tail d=a q/sqrt(1+q²) or arctan control. Here q dimensionless, M generalized inertia, N fixed total action, S unit Bloch vector, omega0=3, Omega=.04, initial q=-2, v=0, S antiparallel to b=(g,0,d). Frequencies measured in inverse time unit; H in energy unit and N in action unit. Dynamics qdot=v, vdot=-Omega²q-N d'(q) Sz/M, Sdot=2b cross S. The exact autonomous Hamiltonian conserves H, N and |S|². Time reversal is v -> -v, Sy -> -Sy with q,Sx,Sz unchanged. Positive wave energy for every tested profile. Mechanical motion is not prescribed in the simulation.

Intervene at externally timed intervals pi/Omega (near, not exactly at, mechanical turning points). Rotate S about b(q)/|b(q)| through an independently sampled uniform phase; q,v unchanged. This exactly preserves instantaneous wave energy, total action, Bloch norm and instantaneous eigenmode occupation P=(1+b dot S/|b|)/2. Individual runs remain pure; averaging random rotations removes transverse ensemble coherence at fixed q. This is an ideal phase-randomization intervention, not autonomously generated decoherence; energy accounting of the physical apparatus not modeled. A real phase kick would require calibration to check no net energy/shape impulse. A coherent half-passage is a unitary map. In the fixed periodic trajectory limit, dephasing in the instantaneous basis after each half-passage gives the doubly stochastic two-state transition Pnext=p+(1-2p)P. For an odd d and symmetric forward/reverse mechanical trajectory the flip probability p is the same in either direction (time reversal). Hence P_j=[1-(1-2p)^j]/2 from ground preparation. For finite backreaction this scalar recurrence is approximate because future q depends on S; not a theorem for stochastic finite-inertia runs. No arithmetic input.

Executed local V8 RK4, 12 material/constitutive sets including six random controls and power-tail law; 480 phase-randomized trajectories, 12 coherent trajectories (each also time-reversed), one coherent timestep refinement. Eight half-period passages per forward trajectory. Baseline g=.12,a=.8,N=.00002,M=1; p=.4945540718835743. Baseline coherent P oscillates from .0415849354 to .7100325930 after initial passage; stochastic means from passage 2 to 8 range .4975354469 to .5295874231, with nominal sampling SE .02216–.03134 (deterministic LCG seeds, no independent RNG audit). At passage 8 mean .5295874231, SE .0262048222; coherent .7100325930. Other material controls have first flip probabilities .20765–.74073; stochastic final means .41730–.61620, some appreciably different from the fixed-path recurrence (do not assert quantitative agreement across all controls). With 10x action, maximum turning-point displacement error relative to amplitude 2 is .10247, so fixed-path recurrence not reliable there. Maximum sampled absolute dimensionless energy drift 7.684e-15, squared Bloch norm error 8.762e-6, combined max absolute kick energy/population error 5.552e-16 (both dimensionless, distinct quantities), coherent return coordinate error 5.894e-6, baseline refinement occupation discrepancy 7.633e-6. No uniform numerical bound. These measurements show reversible repeated passages, and near-half ensemble occupancy in a deliberately randomized control; half occupancy does not establish a thermodynamic equilibrium, arithmetic critical threshold, or irreversibility. The two-mode model provides no independent logarithmic arithmetic spectrum.

Reproduce (Node JS, deterministic seeds, prints full receipt; the threshold assertions were added after the executed calculation and are satisfied by the reported values):
```js
function experiment(){
const O=.04,H=Math.PI/O,A=2;
function run({g=.12,a=.8,shape=0,N=.00002,M=1,steps=2048,cycles=8,seed=1,noise=false,reverse=false}={}){
let state=[-A,0,0,0,0],rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296),dt=H/steps;
const det=q=>shape===0?[a*Math.tanh(q),a/Math.cosh(q)**2]:shape===1?[a*q/Math.sqrt(1+q*q),a/(1+q*q)**1.5]:[a*Math.atan(q),a/(1+q*q)];
let d=det(state[0])[0],r=Math.hypot(g,d);state[2]=-g/r;state[4]=-d/r;
const initial=state.slice(),energy=([q,v,x,y,z])=>M*(v*v+O*O*q*q)/2+N*(3+g*x+det(q)[0]*z),e0=energy(state);
function f([q,v,x,y,z]){let [b,bp]=det(q);return [v,-O*O*q-N*bp*z/M,-2*b*y,2*(b*x-g*z),2*g*y]}
function step(s){const add=(u,k,h)=>u.map((x,i)=>x+h*k[i]);let k=f(s),l=f(add(s,k,dt/2)),m=f(add(s,l,dt/2)),p=f(add(s,m,dt));return s.map((x,i)=>x+dt*(k[i]+2*l[i]+2*m[i]+p[i])/6)}
function obs(s){let [q,v,x,y,z]=s,b=det(q)[0];return (1+(g*x+b*z)/Math.hypot(g,b))/2}
let pop=[],maxE=0,maxNorm=0,maxKick=0,turnDrift=0;
for(let j=0;j<cycles;j++){
for(let i=0;i<steps;i++){state=step(state);if(i%32===0){maxE=Math.max(maxE,Math.abs(energy(state)-e0));maxNorm=Math.max(maxNorm,Math.abs(state[2]**2+state[3]**2+state[4]**2-1));}}
pop.push(obs(state));turnDrift=Math.max(turnDrift,Math.abs(Math.abs(state[0])-A));
if(noise){let [q,v,x,y,z]=state,b=det(q)[0],r=Math.hypot(g,b),u=g/r,w=b/r,dot=u*x+w*z,theta=2*Math.PI*rnd(),c=Math.cos(theta),s=Math.sin(theta),old=energy(state),oldP=obs(state);
state=[q,v,x*c-w*y*s+u*dot*(1-c),y*c+(w*x-u*z)*s,z*c+u*y*s+w*dot*(1-c)];maxKick=Math.max(maxKick,Math.abs(energy(state)-old),Math.abs(obs(state)-oldP));}
}
let echo=null;if(reverse){state[1]*=-1;state[3]*=-1;for(let i=0;i<cycles*steps;i++)state=step(state);state[1]*=-1;state[3]*=-1;echo=Math.max(...state.map((x,i)=>Math.abs(x-initial[i])))}
return {pop,maxE,maxNorm,maxKick,turnDrift,echo}
}
let specs=[{},{shape:1},{shape:2},{g:.08},{g:.18},{N:.0002}];let seed=921;let rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
for(let i=0;i<6;i++)specs.push({shape:i%3,g:.075+.09*rng(),a:.65+.3*rng()});
let rows=specs.map((s,i)=>{let coherent=run({...s,reverse:true}),ensemble=Array.from({length:i===0?128:32},(_,k)=>run({...s,noise:true,seed:10007+100003*k})),mean=coherent.pop.map((_,j)=>ensemble.reduce((t,x)=>t+x.pop[j],0)/ensemble.length),se=mean.map((v,j)=>Math.sqrt(ensemble.reduce((t,x)=>t+(x.pop[j]-v)**2,0)/(ensemble.length*(ensemble.length-1)))),p=coherent.pop[0],markov=mean.map((_,j)=>(1-(1-2*p)**(j+1))/2),max=k=>Math.max(coherent[k],...ensemble.map(x=>x[k]));return {s,p,coherent:coherent.pop,mean,se,markov,maxE:max("maxE"),maxNorm:max("maxNorm"),maxKick:max("maxKick"),turnDrift:max("turnDrift"),echo:coherent.echo}});
let ref=run({steps:4096,reverse:true}),base=rows[0],summary={cases:rows.length,trajectories:12+128+11*32+1,maxE:Math.max(...rows.map(x=>x.maxE)),maxNorm:Math.max(...rows.map(x=>x.maxNorm)),maxKick:Math.max(...rows.map(x=>x.maxKick)),maxEcho:Math.max(...rows.map(x=>x.echo)),refDiff:Math.max(...ref.pop.map((x,i)=>Math.abs(x-base.coherent[i]))),baseMarkovMax:Math.max(...base.mean.map((x,i)=>Math.abs(x-base.markov[i])))};
if(!(summary.maxE<1e-12&&summary.maxNorm<1e-5&&summary.maxKick<1e-14&&summary.maxEcho<1e-5&&summary.refDiff<1e-5&&summary.baseMarkovMax<.04))throw Error(JSON.stringify(summary));
return {summary,rows};
}
console.log(JSON.stringify(experiment()));
```

Physical discriminator: independently calibrate the gap and mechanical oscillator with phase modulation off, measure both complex mode quadratures and shape velocity, compare coherent round-trip return (reverse mechanical velocity and complex-conjugate amplitudes) with an ensemble receiving calibrated energy-neutral phase shifts. Monitor energy before and after each intervention, absolute mode actions, and population versus phase, not just population averages. Identical instantaneous action/energy do not imply identical subsequent populations. Deliberately random-phase samples cannot demonstrate bathless equilibration. No lab measurements, CI rerun or independent audit.

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact Hamiltonian reversal, ideal kick invariants and finite numerical control. No user-facing discovery. Retain as population-vs-coherence control; retire interpreting 1/2 average from generic random phase as arithmetic selection. RESUME HERE: test genuinely autonomous third-mode phase memory and distinguish phase averaging from transport of conserved energy into a separately measurable mode; avoid another externally randomized two-mode sweep. No board or schedule changes.


## X29 — 2026-12-02 UTC: autonomous phase-memory oscillator, independent energy transport and failed long-horizon resolution

Manager BOARD latest tail assigns X28 continuation to synthesis (third mode as phase-memory reservoir). Exposition preflight blob 63b049844e7259c7e381cd8e14c91e89395a5703. Root AGENTS read, previous X28 receipt and latest board handoff read. No old proof work. Hypothesis: a third, independently dynamical harmonic mode can disperse the observable two-state phase without external intervention; if there is real energy transport, its separately measurable bare oscillator energy must satisfy a local work law. Test with coupling off, power-tail detuning, material frequency sweeps, and randomized parameters, not arithmetic data.

Hamiltonian H=M(v²+Omega²q²)/2 + m(w²+nu²r²)/2 + N[omega0+g Sx+(d(q)+k r)Sz]. q,r dimensionless generalized coordinates, v,w inverse time, M,m energy*time², Omega,nu,g,d,k,omega0 inverse time, N action. d(q)=a tanh(q) or a q/sqrt(1+q²) or a atan(q); omega0=3 and Omega=.04. Equations qdot=v, vdot=-Omega²q-N d'(q)Sz/M, rdot=w, wdot=-nu²r-N k Sz/m, Sdot=2(g,0,d+k r) cross S. Conserves H, N and |S|². Exact third-mode bare energy Er=m(w²+nu²r²)/2 has work law dEr/dt=-N k Sz w. This is a physically measurable local port power, not population or spectral phase. Interaction energy N k r Sz must be included in H; reservoir bare energy increase is not by itself irreversible heating. Completing the square in r bounds H below (bounded spin and d, positive masses/frequencies); wave contribution by itself need not be globally positive for arbitrarily large r, model valid as a local constitutive approximation. Time reversal flips v,w,Sy and leaves all else invariant, so apparent phase dispersion can coexist with exact dynamical reversibility. No bath or imposed time-dependent drive.

FIRST EXECUTION FAILED acceptance: T=8pi/Omega, 20480 steps with one 40960 refinement, 54 forward and 22 reversed trajectories. Sampled maximum H drift 3.066e-14 and work residual 4.502e-15, but baseline final population changed by .264026 and reservoir energy by .000169322 under refinement; max return discrepancy 1.07658, squared spin norm error 2.206e-5. Do not use these long-horizon populations, energies or echoes as converged; tiny conservation error did not diagnose trajectory accuracy. The baseline long-horizon run was repeated at three resolutions in the second experiment. No claim of chaos from these discrepancies alone.

SECOND EXECUTION V8 RK4 at T=2pi/Omega, 32768 steps (65536 refinements), same models. Initial spin ground instantaneous, reservoir initially at rest for material tests; also two phase ensembles of 16 evenly spaced initial oscillator phases with same bare reservoir energy and matched total H using q velocity, one with k=.35 and one uncoupled; coupled ensemble repeated at double resolution. These are deterministic phase samples, not a statistical confidence interval. At eight fixed sample times define transverse spin coherence in instantaneous local basis e=(d+k r,0,-g)/sqrt(g²+(d+k r)²), e_y; ensemble visibility is magnitude of mean complex transverse spin divided by mean individual transverse magnitude. This measures phase dispersion in a consistent local basis, not purity of a common reduced density matrix if q,r differ across trials. Compare with direct Er and integrated work; no identification of physical irreversibility.

Executed summary (dimensionless units, sampled maxima, no continuum error certificate; accepted flag covers short-time suite only):
```json
{
  "shortForward": 70,
  "shortReverse": 22,
  "maxE": 1.4137996329210978e-16,
  "maxNorm": 4.5494275013879815e-10,
  "maxWork": 1.7564075194265172e-17,
  "maxEcho": 1.6695453902370644e-9,
  "refP": 1.8108613497602732e-9,
  "refEr": 4.527961664467506e-14,
  "ensembleRefMaxP": 3.622719901841265e-9,
  "ensembleRefMaxEr": 1.3757502081990225e-12,
  "baselinePeakEr": 0.0001556471949084193,
  "baselineFinalEr": 0.000115047953088624,
  "baselineFinalP": 0.6853327267498593,
  "baselineInitialE": 0.004309748967940515,
  "baselineWork": 0.00011504795308862516,
  "controlPeakEr": 0,
  "randomPeakRange": [
    0.000006562111821541845,
    0.0009498021747712905
  ],
  "on": {
    "k": 0.35,
    "visibility": [
      0.9265507634714629,
      0.32098169507172997,
      0.12457082702071866,
      0.15580141940073808,
      0.25777612470311423,
      0.2514373513011254,
      0.2713033536407632,
      0.22454896923113682
    ],
    "meanP": 0.4997894207188441,
    "meanErChange": 0.00016698765803895073,
    "meanAbsErChange": 0.00018100425687525847,
    "meanPeakDelta": 0.00022445240124949428,
    "initialESpread": 1.734723475976807e-18
  },
  "off": {
    "k": 0,
    "visibility": [
      1.0000000000000002,
      0.9999999999999998,
      1,
      0.9999999999999998,
      0.9999999999999998,
      0.9999999999999996,
      1.0000000000000004,
      1
    ],
    "meanP": 0.7811847187824233,
    "meanErChange": -1.9735867671025198e-19,
    "meanAbsErChange": 4.396100996249819e-19,
    "meanPeakDelta": 1.1240127210064565e-18,
    "initialESpread": 0
  },
  "onRef": {
    "k": 0.35,
    "visibility": [
      0.9265507634810501,
      0.32098169507103874,
      0.12457082706442618,
      0.1558014192867334,
      0.25777612455748933,
      0.2514373509378041,
      0.2713033507650591,
      0.22454897238131571
    ],
    "meanP": 0.49978942006374394,
    "meanErChange": 0.00016698765818559793,
    "meanAbsErChange": 0.0001810042569929447,
    "meanPeakDelta": 0.00022445260848664623,
    "initialESpread": 1.734723475976807e-18
  },
  "long": [
    {
      "steps": 20480,
      "P": 0.8408682757557501,
      "Er": 0.00021134302770230818,
      "maxE": 1.1240140762591722e-14,
      "maxWork": 1.4669255393728875e-15,
      "maxNorm": 0.000004309688567794012,
      "echo": 1.0044443164222812
    },
    {
      "steps": 40960,
      "P": 0.5768421903879523,
      "Er": 0.0003806647743858158,
      "maxE": 7.225123277443402e-16,
      "maxWork": 7.128629284092192e-17,
      "maxNorm": 1.297218804596767e-7,
      "echo": 0.0569960127799721
    },
    {
      "steps": 81920,
      "P": 0.5586192441075183,
      "Er": 0.0003916624733992574,
      "maxE": 7.806255641895632e-17,
      "maxWork": 1.3227266504323154e-17,
      "maxNorm": 4.074180548485629e-9,
      "echo": 0.00028674640001330465
    }
  ],
  "accepted": true
}
```

Short-time material run receipts:
```json
[{"spec":{"g":0.12,"a":0.8,"N":0.0005,"M":1,"m":0.12,"nu":0.065,"k":0.35,"shape":0,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004309748967940515,"finalP":0.6853327267498593,"finalEr":0.000115047953088624,"peakEr":0.0001556471949084193,"work":0.00011504795308862516,"maxE":2.7755575615628914e-17,"maxNorm":8.887346414354624e-11,"maxWork":2.4936649967166602e-18,"echo":9.852044180469477e-11},{"spec":{"g":0.12,"a":0.8,"N":0.0005,"M":1,"m":0.12,"nu":0.065,"k":0,"shape":0,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004309748967940515,"finalP":0.9082885674154824,"finalEr":0,"peakEr":0,"work":0,"maxE":6.418476861114186e-17,"maxNorm":2.241273833192281e-11,"maxWork":0,"echo":2.2541413180476866e-11},{"spec":{"g":0.12,"a":0.8,"N":0.0005,"M":1,"m":0.12,"nu":0.0325,"k":0.35,"shape":0,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004309748967940515,"finalP":0.13537407968815207,"finalEr":0.0008657443579584634,"peakEr":0.0008657443579584634,"work":0.0008657443579584588,"maxE":3.642919299551295e-17,"maxNorm":1.0389467064442215e-12,"maxWork":6.5052130349130266e-18,"echo":1.4792027083597582e-12},{"spec":{"g":0.12,"a":0.8,"N":0.0005,"M":1,"m":0.12,"nu":0.13,"k":0.35,"shape":0,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004309748967940515,"finalP":0.9996596373524975,"finalEr":0.00003008594500322088,"peakEr":0.0000441981145269903,"work":0.00003008594500322162,"maxE":5.637851296924623e-17,"maxNorm":1.942890293094024e-11,"maxWork":8.538092108323347e-19,"echo":1.9059753775252375e-11},{"spec":{"g":0.12,"a":0.8,"N":0.0005,"M":1,"m":0.12,"nu":0.26,"k":0.35,"shape":0,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004309748967940515,"finalP":0.867412997639221,"finalEr":0.0000044907442843572516,"peakEr":0.000011003358332137643,"work":0.000004490744284357539,"maxE":2.3418766925686896e-17,"maxNorm":2.3363422307909332e-11,"maxWork":6.191810844428935e-19,"echo":2.260069908999185e-11},{"spec":{"g":0.12,"a":0.8,"N":0.0005,"M":1,"m":0.12,"nu":0.065,"k":0.35,"shape":1,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004337232857055659,"finalP":0.41945842166951147,"finalEr":0.00015635489455680161,"peakEr":0.00016265725271493985,"work":0.00015635489455679847,"maxE":1.2836953722228372e-16,"maxNorm":8.054834577109204e-11,"maxWork":3.144186300207963e-18,"echo":1.817230255163338e-10},{"spec":{"g":0.12,"a":0.8,"N":0.0005,"M":1,"m":0.12,"nu":0.065,"k":0.35,"shape":2,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.0042530945006714555,"finalP":0.33291823687658306,"finalEr":0.0001788934043346638,"peakEr":0.0001884081513937623,"work":0.00017889340433466269,"maxE":4.2500725161431774e-17,"maxNorm":1.7471613045216827e-10,"maxWork":1.81603863891322e-18,"echo":4.1158226610354744e-10},{"spec":{"g":0.12,"a":0.8,"N":0.0005,"M":1,"m":0.12,"nu":0.065,"k":0.175,"shape":0,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004309748967940515,"finalP":0.8181307313275636,"finalEr":0.0000303507212798412,"peakEr":0.00003157513418768635,"work":0.00003035072127984092,"maxE":4.2500725161431774e-17,"maxNorm":3.109001944778811e-11,"maxWork":6.403569081242511e-19,"echo":3.0295987940576197e-11},{"spec":{"g":0.12,"a":0.8,"N":0.0005,"M":1,"m":0.12,"nu":0.065,"k":0.525,"shape":0,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004309748967940515,"finalP":0.8094406164475054,"finalEr":0.0002659391932781412,"peakEr":0.0005666678835653793,"work":0.00026593919327814515,"maxE":7.28583859910259e-17,"maxNorm":4.5494275013879815e-10,"maxWork":7.37257477290143e-18,"echo":1.6695453902370644e-9},{"spec":{"g":0.12,"a":0.817814778117463,"N":0.0005,"M":1,"m":0.15574654477648436,"nu":0.09132591497153045,"k":0.1866687572491355,"shape":0,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004301261910779982,"finalP":0.7985395953416581,"finalEr":0.000019849547507292873,"peakEr":0.00002610368616525677,"work":0.000019849547507293154,"maxE":2.42861286636753e-17,"maxNorm":2.8712476840553336e-11,"maxWork":3.7608262858090935e-19,"echo":2.8380853223097802e-11},{"spec":{"g":0.12,"a":0.7275838332716376,"N":0.0005,"M":1,"m":0.17035874574445187,"nu":0.07673427345231176,"k":0.2564193135523237,"shape":1,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004369128957314712,"finalP":0.8145547743924814,"finalEr":0.00007984943013944868,"peakEr":0.00007984943013944868,"work":0.00007984943013944772,"maxE":3.9898639947466563e-17,"maxNorm":1.1795009413617663e-11,"maxWork":1.1248597539537109e-18,"echo":1.0947132089711431e-11},{"spec":{"g":0.12,"a":0.7835085900034755,"N":0.0005,"M":1,"m":0.15263837079517542,"nu":0.13951984725892547,"k":0.1995204476569779,"shape":2,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004262139356501116,"finalP":0.4164390942163809,"finalEr":5.04643951068329e-7,"peakEr":0.000006562111821541845,"work":5.046439510683074e-7,"maxE":8.933825901280557e-17,"maxNorm":4.409295151219794e-11,"maxWork":4.404571325722362e-20,"echo":4.386568885905717e-11},{"spec":{"g":0.12,"a":0.9376684159506112,"N":0.0005,"M":1,"m":0.14635223320685325,"nu":0.13122199548408392,"k":0.19520665234187617,"shape":0,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004244065713445084,"finalP":0.4247860856399223,"finalEr":9.987638754485471e-7,"peakEr":0.00000742379741411034,"work":9.987638754485615e-7,"maxE":3.469446951953614e-17,"maxNorm":7.046763172979809e-11,"maxWork":6.522153693858113e-20,"echo":7.04672986628907e-11},{"spec":{"g":0.12,"a":0.7929937377106399,"N":0.0005,"M":1,"m":0.09883327784948051,"nu":0.09252459321171047,"k":0.411413096350152,"shape":1,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.0043403226256634175,"finalP":0.1317199980194847,"finalEr":0.00009009004070556174,"peakEr":0.00009747381789026287,"work":0.0000900900407055604,"maxE":2.6020852139652106e-17,"maxNorm":2.7718494166606433e-11,"maxWork":1.938011383317839e-18,"echo":2.599498394317834e-11},{"spec":{"g":0.12,"a":0.9290411873254925,"N":0.0005,"M":1,"m":0.09126134290359914,"nu":0.035163990501314406,"k":0.468346791381482,"shape":2,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004182218501330107,"finalP":9.710875514823414e-8,"finalEr":0.00012837548180921488,"peakEr":0.0009498021747712905,"work":0.0001283754818092311,"maxE":1.1275702593849246e-16,"maxNorm":1.0436096431476471e-14,"maxWork":1.7564075194265172e-17,"echo":3.848310559106949e-14},{"spec":{"g":0.12,"a":0.6784523425158113,"N":0.0005,"M":1,"m":0.17249860907904802,"nu":0.08764556512236596,"k":0.4008370559592731,"shape":0,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004367517978950358,"finalP":0.46658113654942335,"finalEr":0.000052574122399015994,"peakEr":0.00007061590382045724,"work":0.000052574122399017376,"maxE":3.209238430557093e-17,"maxNorm":1.5356604876615165e-11,"maxWork":1.5788694136820158e-18,"echo":1.545430450278218e-11},{"spec":{"g":0.12,"a":0.7775335606653243,"N":0.0005,"M":1,"m":0.15835473633371294,"nu":0.15820636903867127,"k":0.45618402617285025,"shape":1,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004347137863192749,"finalP":0.04220760539635665,"finalEr":5.373381451359115e-9,"peakEr":0.00002551534825179518,"work":5.3733814513710365e-9,"maxE":1.1535911115245767e-16,"maxNorm":1.173217079042388e-11,"maxWork":1.0987605512664377e-19,"echo":1.1403322730529908e-11},{"spec":{"g":0.12,"a":0.7893944065552205,"N":0.0005,"M":1,"m":0.14815668809227645,"nu":0.12346136864274741,"k":0.3017239632946439,"shape":2,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004258911628650595,"finalP":0.8928121988570878,"finalEr":0.00001691336343693527,"peakEr":0.000019749546971267626,"work":0.00001691336343693546,"maxE":2.862293735361732e-17,"maxNorm":3.490008282369672e-11,"maxWork":2.0328790734103208e-19,"echo":3.576716700592897e-11},{"spec":{"g":0.12,"a":0.7730821738485247,"N":0.0005,"M":1,"m":0.14049824296496807,"nu":0.04617077874019743,"k":0.40383010827237736,"shape":0,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004322564192614684,"finalP":0.6041774042834913,"finalEr":0.0004787723573369845,"peakEr":0.0005724303525098806,"work":0.00047877235733697807,"maxE":5.551115123125783e-17,"maxNorm":5.914380096783134e-11,"maxWork":8.565197162635485e-18,"echo":6.550323267656492e-11},{"spec":{"g":0.12,"a":0.8471500003244727,"N":0.0005,"M":1,"m":0.1600441939663142,"nu":0.10056599028408528,"k":0.3775678330962546,"shape":1,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.00431642129280948,"finalP":0.013249890413656706,"finalEr":0.00011444881429730973,"peakEr":0.00011444881429730973,"work":0.00011444881429731003,"maxE":9.80118763926896e-17,"maxNorm":2.0212498341720675e-11,"maxWork":4.0657581468206416e-19,"echo":1.9785617588752302e-11},{"spec":{"g":0.12,"a":0.7710960768628865,"N":0.0005,"M":1,"m":0.177264235233888,"nu":0.05867159185931087,"k":0.39372283904114735,"shape":2,"amp":0,"phase":0,"match":false,"steps":32768,"halves":2,"reverse":true},"initE":0.004268944760059972,"finalP":0.7841679475081502,"finalEr":0.00006606395059762042,"peakEr":0.000173726909053291,"work":0.00006606395059762192,"maxE":9.454242944073599e-17,"maxNorm":9.118505950311828e-11,"maxWork":3.4423418976414766e-18,"echo":1.6679901904126382e-10}]
```

The zero-coupling reservoir remains unexcited exactly when prepared at rest; coupled reservoir obtains finite bare energy, matched by signed work within sampled numerical tolerance. The phase-ensemble comparison separates phase dispersion from actual energy exchange, subject to the resolution checks above. Short-time acceptance met. Material-dependent coherent transfer and dephasing do not establish equilibration. Exact reversal excludes treating this finite reversible Hamiltonian as intrinsically dissipative; numerical reversal can be ill-conditioned. No prime or zeta data enter dynamics; no arithmetic-specific spectrum measured or predicted. No fundamental RH law established. These results are generic controls, not an arithmetic falsification.

Reproduce with Node.js (prints full individual receipts; accepted flag explicitly reports numerical gate, long runs intentionally retained as resolution diagnostics):
```js
function experiment(){
const O=.04,A=2;
function run({g=.12,a=.8,N=.0005,M=1,m=.12,nu=.065,k=.35,shape=0,amp=0,phase=0,match=false,steps=32768,halves=2,reverse=false}={}){
const T=halves*Math.PI/O,dt=T/steps,det=q=>shape===0?[a*Math.tanh(q),a/Math.cosh(q)**2]:shape===1?[a*q/Math.sqrt(1+q*q),a/(1+q*q)**1.5]:[a*Math.atan(q),a/(1+q*q)];
let q=-A,r=amp*Math.cos(phase),w=-nu*amp*Math.sin(phase),d=det(q)[0]+k*r,b=Math.hypot(g,d),v=0;
if(match){let excess=.0003+N*(b-Math.hypot(g,det(q)[0]));if(excess<0)throw Error("negative matched kinetic");v=Math.sqrt(2*excess/M);}
let y=[q,v,r,w,-g/b,0,-d/b,0],start=y.slice();
function obs(s){let [q,v,r,w,x,j,z]=s,d=det(q)[0]+k*r,b=Math.hypot(g,d),Er=m*(w*w+nu*nu*r*r)/2,Eq=M*(v*v+O*O*q*q)/2,Ew=N*(3+g*x+det(q)[0]*z),Ei=N*k*r*z;return {Er,Eq,Ew,Ei,E:Er+Eq+Ew+Ei,P:(1+(g*x+d*z)/b)/2,cx:(d*x-g*z)/b,cy:j,norm:x*x+j*j+z*z};}
function f([q,v,r,w,x,j,z]){let [d,dp]=det(q);d+=k*r;return [v,-O*O*q-N*dp*z/M,w,-nu*nu*r-N*k*z/m,-2*d*j,2*(d*x-g*z),2*g*j,-N*k*z*w];}
function step(s){let add=(v,k,h)=>v.map((x,i)=>x+h*k[i]),u=f(s),v=f(add(s,u,dt/2)),w=f(add(s,v,dt/2)),z=f(add(s,w,dt));return s.map((x,i)=>x+dt*(u[i]+2*v[i]+2*w[i]+z[i])/6);}
let init=obs(y),maxE=0,maxNorm=0,maxWork=0,peakEr=init.Er,peakDelta=0,records=[];
for(let i=0;i<steps;i++){y=step(y);if(i%32===0||i===steps-1){let p=obs(y);maxE=Math.max(maxE,Math.abs(p.E-init.E));maxNorm=Math.max(maxNorm,Math.abs(p.norm-1));maxWork=Math.max(maxWork,Math.abs(p.Er-init.Er-y[7]));peakEr=Math.max(peakEr,p.Er);peakDelta=Math.max(peakDelta,Math.abs(p.Er-init.Er));}if((i+1)%(steps/8)===0)records.push(obs(y));}
let final=obs(y),work=y[7],echo=null;
if(reverse){y[1]*=-1;y[3]*=-1;y[5]*=-1;for(let i=0;i<steps;i++)y=step(y);y[1]*=-1;y[3]*=-1;y[5]*=-1;echo=Math.max(...y.slice(0,7).map((x,i)=>Math.abs(x-start[i])));}
return {spec:{g,a,N,M,m,nu,k,shape,amp,phase,match,steps,halves,reverse},init,final,work,peakEr,peakDelta,maxE,maxNorm,maxWork,echo,records};
}
let specs=[{}, {k:0},{nu:.0325},{nu:.13},{nu:.26},{shape:1},{shape:2},{k:.175},{k:.525}];let seed=429;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;}
for(let i=0;i<12;i++)specs.push({nu:.035+.14*rnd(),k:.12+.35*rnd(),a:.65+.3*rnd(),m:.09+.12*rnd(),shape:i%3});
let rows=specs.map(s=>run({...s,reverse:true})),ref=run({steps:65536,reverse:true});
function ensemble(k,steps=32768){let r=Array.from({length:16},(_,i)=>run({k,amp:.5,phase:2*Math.PI*i/16,match:true,steps}));let mean=f=>r.reduce((s,x)=>s+f(x),0)/r.length,vis=j=>{let x=mean(t=>t.records[j].cx),y=mean(t=>t.records[j].cy),m=mean(t=>Math.hypot(t.records[j].cx,t.records[j].cy));return m?Math.hypot(x,y)/m:0;};return {k,rows:r,visibility:Array.from({length:8},(_,j)=>vis(j)),meanP:mean(x=>x.final.P),meanErChange:mean(x=>x.final.Er-x.init.Er),meanAbsErChange:mean(x=>Math.abs(x.final.Er-x.init.Er)),meanPeakDelta:mean(x=>x.peakDelta),initialESpread:Math.max(...r.map(x=>x.init.E))-Math.min(...r.map(x=>x.init.E))};}
let on=ensemble(.35),off=ensemble(0),onRef=ensemble(.35,65536),long=[20480,40960,81920].map(steps=>run({steps,halves:8,reverse:true})),all=[...rows,ref,...on.rows,...off.rows,...onRef.rows],max=k=>Math.max(...all.map(x=>x[k]??0));
function strip(e){let {rows,...r}=e;return r}
let summary={shortForward:all.length,shortReverse:rows.length+1,maxE:max("maxE"),maxNorm:max("maxNorm"),maxWork:max("maxWork"),maxEcho:max("echo"),refP:Math.abs(ref.final.P-rows[0].final.P),refEr:Math.abs(ref.final.Er-rows[0].final.Er),ensembleRefMaxP:Math.max(...on.rows.map((x,i)=>Math.abs(x.final.P-onRef.rows[i].final.P))),ensembleRefMaxEr:Math.max(...on.rows.map((x,i)=>Math.abs(x.final.Er-onRef.rows[i].final.Er))),baselinePeakEr:rows[0].peakEr,baselineFinalEr:rows[0].final.Er,baselineFinalP:rows[0].final.P,baselineInitialE:rows[0].init.E,baselineWork:rows[0].work,controlPeakEr:rows[1].peakEr,randomPeakRange:[Math.min(...rows.slice(9).map(x=>x.peakEr)),Math.max(...rows.slice(9).map(x=>x.peakEr))],on:strip(on),off:strip(off),onRef:strip(onRef),long:long.map(x=>({steps:x.spec.steps,P:x.final.P,Er:x.final.Er,maxE:x.maxE,maxWork:x.maxWork,maxNorm:x.maxNorm,echo:x.echo}))};
summary.accepted=summary.maxE<1e-9&&summary.maxNorm<2e-5&&summary.maxWork<1e-10&&summary.maxEcho<2e-4&&summary.refP<5e-5&&summary.refEr<1e-8&&summary.ensembleRefMaxP<5e-5&&summary.ensembleRefMaxEr<1e-8&&summary.controlPeakEr===0&&summary.baselinePeakEr>1e-7&&summary.on.initialESpread<1e-14&&summary.off.initialESpread<1e-14;
return {summary,rows,ref,on,off,onRef,long};
}
console.log(JSON.stringify(experiment(),null,2));
```

Independent laboratory discriminator: measure the third oscillator's velocity and displacement and the spin quadrature Sz, verify integrated force-times-velocity against its energy, measure complex coherence independently, then reverse both mechanical velocities and conjugate wave amplitudes. Matched-energy preparations are necessary; a reduction in ensemble visibility without the work signature is not evidence of energy transport, and work with an exact echo symmetry is not evidence of irreversibility. No physical experiment or CI rerun claimed.

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact conservation/work identity; short numerical gate accepted, long numerical convergence not established. No substantial discovery notification. Retain as a control against conflating coherence loss, transport and equilibration, and against using energy conservation as a trajectory error certificate. RESUME HERE: retire this generic reversible family instead of accumulating parameter sweeps; if manager identifies physical need, test a genuinely many-mode local reservoir with independent density-of-states and finite-size return-time scaling. No board, schedule, workflow or previous result changes.


## X30 — 2026-12-02 UTC: local many-mode reservoir, transport and finite-size energy return

Manager handoff P-M24; synthesis lane only. Read root AGENTS, continuity protocol, current BOARD (P-M24), EXPOSITION X25–29 and selected recent peer notes PA24/PSI22. X29 retired as generic three-mode family, not discarded. No changes to Cathedral gates, earlier work, schedules or workflows. No priority claim.

Hypothesis: a local autonomous reservoir can create apparent relaxation without arithmetic input; a size-dependent return and independently measured flux distinguish transport from phase-only cancellation. Chain of N masses m_i>0 with nearest-neighbour springs k=1, fixed endpoints, spacing a, reference mass m0, time unit sqrt(m0/k). H=sum m_i v_i²/2 + sum k_i(q_i-q_{i-1})²/2, q_0=q_{N+1}=0 (1-based indices). All springs positive except cut midpoint control. Prepare q=0, v_1=1, other velocities zero; m_1=1 and remaining masses normalized to mean 1, fixing total mass and E=1/2. Newton's law m_i qddot_i=k_i(q_{i-1}-q_i)+k_{i+1}(q_{i+1}-q_i) conserves H exactly. Local energy is kinetic plus half each adjacent internal bond and all of fixed-wall bond. Flux through (i,i+1) is J=-k_{i+1}(v_i+v_{i+1})(q_{i+1}-q_i)/2; differentiation gives dE_i/dt=J_{i-1}-J_i, dE_right/dt=J_mid. Thus local transport independently measurable.

Uniform modes: theta_j=pi*j/(N+1), omega_j=2 sin(theta_j/2), v_1(t)=sum_j 2 sin²(theta_j)/(N+1) cos(omega_j t). Infinite-chain DOS per site 2/[pi sqrt(4-omega²)] for 0<omega<2, boundary port weight omega² sqrt(4-omega²)/pi by multiplying DOS by 2 sin²(theta). Both integrate to 1. Finite ordinary frequency band, not an unbounded logarithmic spectrum. Group velocity <=a sqrt(k/m0); continuous-time lattice has tails outside group-velocity cone, no relativistic microcausality asserted. At bottom local density scales as omega²; at upper edge local density vanishes as square root whereas global DOS diverges as inverse square root. Same Hamiltonian, distinct observable exponents. Numerical DOS independently counted by Sturm pivots of mass-weighted tridiagonal stiffness with exact uniform count comparison. Return proxy first |v_1^N-v_1^512|>0.05 at .25 time resolution, only for uniform cases, not exact front or Poincare recurrence. Power-law and random masses alter propagation and spectral measures. Cut control isolates transport at matched initial energy. No primes, zeta or golden ratio input.

Executed JS tool runtime, 20 finite-size/control trajectories, one large reference and five timestep refinements (rerun during checkpoint recovery). Numerical gate accepted, not lab/CI. Velocity Verlet, trapezoidal flux and sampled physical-energy errors, separate convergence and modal comparisons. Uniform return times 67,132.25,267.25; divided by 2(N+1) =1.0152,1.0173,1.0359. Peak transported right-half fraction 93.03–93.63% clean, 32.52–92.00% power-law, 25.36–60.01% random, zero cut. DOS count similarity at low frequency does not imply comparable transport. Max sampled absolute energy discrepancy 1.52e-4; flux balance 9.32e-5; modal trace error 1.98e-3; refinements show fourfold energy error reduction. No nonlinear equilibration, RH proof or physical identification; no independent audit yet.

Full receipt:
```json
{
  "seed0": 13291,
  "dt": 0.025,
  "ref": {
    "err": 0.00014347516756396672,
    "balance": 0.000010684680346512154
  },
  "rows": [
    {
      "n": 32,
      "kind": "uniform",
      "err": 0.00014347516756396672,
      "balance": 0.00009314115135189427,
      "peakRight": 0.46512993800521374,
      "finalRight": 0.17099825747069836,
      "returnTime": 67,
      "returnRatio": 1.0151515151515151,
      "peakReturn": 0.2866152007398459,
      "counts": [
        1,
        2,
        4,
        8,
        13,
        19,
        32,
        32,
        32
      ]
    },
    {
      "n": 64,
      "kind": "uniform",
      "err": 0.00014347516756396672,
      "balance": 0.00008668308019632587,
      "peakRight": 0.46691318531914494,
      "finalRight": 0.16378114098231294,
      "returnTime": 132.25,
      "returnRatio": 1.0173076923076922,
      "peakReturn": 0.20841439630752245,
      "counts": [
        2,
        4,
        8,
        17,
        26,
        38,
        64,
        64,
        64
      ]
    },
    {
      "n": 128,
      "kind": "uniform",
      "err": 0.00014347516756396672,
      "balance": 0.00008175898063089715,
      "peakRight": 0.46816540458717015,
      "finalRight": 0.15787763122835485,
      "returnTime": 267.25,
      "returnRatio": 1.0358527131782946,
      "peakReturn": 0.1488891752551742,
      "counts": [
        4,
        8,
        16,
        33,
        52,
        76,
        128,
        128,
        128
      ]
    },
    {
      "n": 64,
      "kind": "power",
      "p": -2,
      "err": 0.0001511843711140548,
      "balance": 0.00001950131872932581,
      "peakRight": 0.1625862433381725,
      "finalRight": 0.0026895171318447094,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        16,
        26,
        39,
        51,
        59,
        64
      ]
    },
    {
      "n": 64,
      "kind": "power",
      "p": -1,
      "err": 0.00014865347218018243,
      "balance": 0.00007480449353125529,
      "peakRight": 0.37651910036420216,
      "finalRight": 0.17237508623948983,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        16,
        26,
        38,
        55,
        64,
        64
      ]
    },
    {
      "n": 64,
      "kind": "power",
      "p": 1,
      "err": 0.00013383845013037465,
      "balance": 0.00007884936705160328,
      "peakRight": 0.45998734624607573,
      "finalRight": 0.13804486956176548,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        16,
        26,
        38,
        56,
        64,
        64
      ]
    },
    {
      "n": 64,
      "kind": "power",
      "p": 2,
      "err": 0.0001220085616656652,
      "balance": 0.00007789448743239502,
      "peakRight": 0.4537327086773597,
      "finalRight": 0.12391717566515907,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        16,
        26,
        39,
        52,
        59,
        64
      ]
    },
    {
      "n": 64,
      "kind": "random",
      "err": 0.0001475083803055277,
      "balance": 0.000028362286588201613,
      "peakRight": 0.19544811677430896,
      "finalRight": 0.10379825199185062,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        16,
        26,
        38,
        56,
        64,
        64
      ]
    },
    {
      "n": 64,
      "kind": "random",
      "err": 0.00013451577142975513,
      "balance": 0.00004952005419345262,
      "peakRight": 0.30006434605006693,
      "finalRight": 0.12036643276256082,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        16,
        27,
        37,
        55,
        64,
        64
      ]
    },
    {
      "n": 64,
      "kind": "random",
      "err": 0.00014535499273515828,
      "balance": 0.000014704299398871079,
      "peakRight": 0.12680894477230434,
      "finalRight": 0.05001462327520503,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        17,
        26,
        38,
        54,
        64,
        64
      ]
    },
    {
      "n": 64,
      "kind": "random",
      "err": 0.00014353244729059522,
      "balance": 0.00003923617265574886,
      "peakRight": 0.21484057931967315,
      "finalRight": 0.12259915159978349,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        16,
        26,
        38,
        55,
        64,
        64
      ]
    },
    {
      "n": 64,
      "kind": "random",
      "err": 0.00014717199674707526,
      "balance": 0.00002187659301607081,
      "peakRight": 0.1536201910489846,
      "finalRight": 0.06404742541731259,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        17,
        26,
        38,
        56,
        64,
        64
      ]
    },
    {
      "n": 64,
      "kind": "random",
      "err": 0.0001429911649991622,
      "balance": 0.000021351606386693645,
      "peakRight": 0.16742474744080568,
      "finalRight": 0.08177157332653298,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        17,
        26,
        38,
        54,
        64,
        64
      ]
    },
    {
      "n": 64,
      "kind": "random",
      "err": 0.00014703871945975777,
      "balance": 0.00004044013936571611,
      "peakRight": 0.21366673115602042,
      "finalRight": 0.14424276987175097,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        16,
        26,
        38,
        56,
        64,
        64
      ]
    },
    {
      "n": 64,
      "kind": "random",
      "err": 0.00014014545194185324,
      "balance": 0.0000470119253142276,
      "peakRight": 0.21573383921773956,
      "finalRight": 0.08015807519988626,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        16,
        26,
        38,
        55,
        64,
        64
      ]
    },
    {
      "n": 64,
      "kind": "random",
      "err": 0.00014813959664894405,
      "balance": 0.000025558364651318,
      "peakRight": 0.15225924347891087,
      "finalRight": 0.09326823649015832,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        16,
        26,
        38,
        54,
        64,
        64
      ]
    },
    {
      "n": 64,
      "kind": "random",
      "err": 0.00013802820038555375,
      "balance": 0.00003768841998322281,
      "peakRight": 0.23049360124997764,
      "finalRight": 0.09779901687586368,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        17,
        26,
        38,
        56,
        64,
        64
      ]
    },
    {
      "n": 64,
      "kind": "random",
      "err": 0.00013286488478547742,
      "balance": 0.00004740539133743504,
      "peakRight": 0.2722564605826171,
      "finalRight": 0.21103397710566782,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        16,
        26,
        38,
        56,
        64,
        64
      ]
    },
    {
      "n": 64,
      "kind": "random",
      "err": 0.00014035341251683597,
      "balance": 0.00003205175305870389,
      "peakRight": 0.1685053416744863,
      "finalRight": 0.13277901404574388,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        17,
        26,
        38,
        56,
        64,
        64
      ]
    },
    {
      "n": 64,
      "kind": "uniform",
      "cut": true,
      "err": 0.00014347516756396672,
      "balance": 0,
      "peakRight": 0,
      "finalRight": 0,
      "returnTime": null,
      "returnRatio": null,
      "peakReturn": null,
      "counts": [
        2,
        4,
        8,
        18,
        26,
        38,
        64,
        64,
        64
      ]
    }
  ],
  "maxModal": 0.001974422865940753,
  "maxDos": 0,
  "refine": [
    {
      "kind": "uniform",
      "n": 32,
      "p": null,
      "maxTrace": 0.0005432680118523658,
      "maxRight": 0.00011746448878446891,
      "errorRatio": 4.001116108399107
    },
    {
      "kind": "uniform",
      "n": 64,
      "p": null,
      "maxTrace": 0.0010224380407034793,
      "maxRight": 0.00011880524292423589,
      "errorRatio": 4.001116108399107
    },
    {
      "kind": "uniform",
      "n": 128,
      "p": null,
      "maxTrace": 0.0014805705785899854,
      "maxRight": 0.00011889965253447654,
      "errorRatio": 4.001116108399107
    },
    {
      "kind": "power",
      "n": 64,
      "p": 2,
      "maxTrace": 0.0030238728607970555,
      "maxRight": 0.0002160120207626015,
      "errorRatio": 4.0015635665492235
    },
    {
      "kind": "random",
      "n": 64,
      "p": null,
      "maxTrace": 0.004893201324200916,
      "maxRight": 0.00009178069418611101,
      "errorRatio": 4.001115880938009
    }
  ],
  "accepted": true
}
```

Reproduce with Node.js:
```js
function experiment(){
 const dt=.025; let seed=13291;
 const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 function mass(n,kind,p=1){let m=Array.from({length:n},(_,i)=>kind==="random"?.65+.7*rnd():kind==="power"?(1+i/(n-1))**p:1);let a=m.slice(1).reduce((x,y)=>x+y,0)/(n-1);return m.map((x,i)=>i?x/a:1)}
 function run(m,dt,T,cut=false){
 let n=m.length,mid=Math.floor(n/2),q=new Float64Array(n),v=new Float64Array(n),a=new Float64Array(n);v[0]=1;
 let k=i=>cut&&i===mid?0:1;
 function acc(){for(let i=0;i<n;i++)a[i]=(k(i)*((i?q[i-1]:0)-q[i])+k(i+1)*((i<n-1?q[i+1]:0)-q[i]))/m[i]}
 function obs(){let E=0,R=0;for(let i=0;i<n;i++){let e=.5*m[i]*v[i]**2+(i?.25*k(i)*(q[i]-q[i-1])**2:.5*q[i]**2)+(i<n-1?.25*k(i+1)*(q[i+1]-q[i])**2:.5*q[i]**2);E+=e;if(i>=mid)R+=e}return [E,R]}
 const flux=()=>-.5*k(mid)*(v[mid-1]+v[mid])*(q[mid]-q[mid-1]);let old=flux(),I=0,err=0,balance=0,peak=0,trace=[1],right=[0],steps=Math.round(T/dt),stride=Math.round(.25/dt);
 acc();for(let j=1;j<=steps;j++){for(let i=0;i<n;i++){v[i]+=dt*a[i]/2;q[i]+=dt*v[i]}acc();for(let i=0;i<n;i++)v[i]+=dt*a[i]/2;let f=flux();I+=dt*(old+f)/2;old=f;if(j%stride===0){let [E,R]=obs();err=Math.max(err,Math.abs(E-.5));balance=Math.max(balance,Math.abs(R-I));peak=Math.max(peak,R);trace.push(v[0]);right.push(R)}}
 return {err,balance,peak,trace,right}
 }
 const grid=[.1,.2,.4,.8,1.2,1.6,2,2.4,3];
 function dos(m,cut=false){let n=m.length,mid=Math.floor(n/2),k=i=>cut&&i===mid?0:1;return grid.map(w=>{let prev=1,z=0;for(let i=0;i<n;i++){let d=(k(i)+k(i+1))/m[i]-w*w-(i?k(i)**2/(m[i]*m[i-1])/prev:0);if(Math.abs(d)<1e-13)d=-1e-13;if(d<0)z++;prev=d}return z})}
 const ref=run(mass(512,"uniform"),dt,320),specs=[...[32,64,128].map(n=>({n,kind:"uniform"})),...[-2,-1,1,2].map(p=>({n:64,kind:"power",p})),...Array.from({length:12},()=>({n:64,kind:"random"})),{n:64,kind:"uniform",cut:true}];let rows=[],maxModal=0,maxDos=0,refine=[];
 for(let s of specs){let m=mass(s.n,s.kind,s.p),T=2.5*s.n,x=run(m,dt,T,s.cut),counts=dos(m,s.cut),rec=null,peakReturn=null;
 if(s.kind==="uniform"&&!s.cut){peakReturn=0;for(let i=0;i<x.trace.length;i++){let t=i*.25,delta=Math.abs(x.trace[i]-ref.trace[i]);if(rec===null&&delta>.05)rec=t;peakReturn=Math.max(peakReturn,delta);let u=0;for(let j=1;j<=s.n;j++){let th=Math.PI*j/(s.n+1);u+=2/(s.n+1)*Math.sin(th)**2*Math.cos(2*Math.sin(th/2)*t)}maxModal=Math.max(maxModal,Math.abs(u-x.trace[i]));}let exact=grid.map(w=>Array.from({length:s.n},(_,j)=>2*Math.sin(Math.PI*(j+1)/(2*(s.n+1)))).filter(z=>z<w).length);maxDos=Math.max(maxDos,...exact.map((v,i)=>Math.abs(v-counts[i])))}
 if((s.kind==="uniform"&&!s.cut)||s.kind==="power"&&s.p===2||s.kind==="random"&&rows.filter(r=>r.kind==="random").length===0){let y=run(m,dt/2,T,s.cut);refine.push({kind:s.kind,n:s.n,p:s.p??null,maxTrace:Math.max(...x.trace.map((z,i)=>Math.abs(z-y.trace[i]))),maxRight:Math.max(...x.right.map((z,i)=>Math.abs(z-y.right[i]))),errorRatio:x.err/y.err})}
 rows.push({...s,err:x.err,balance:x.balance,peakRight:x.peak,finalRight:x.right.at(-1),returnTime:rec,returnRatio:rec===null?null:rec/(2*(s.n+1)),peakReturn,counts});
 }
 let result={seed0:13291,dt,ref:{err:ref.err,balance:ref.balance},rows,maxModal,maxDos,refine};
 result.accepted=Math.max(...rows.map(x=>x.err))<.0005&&Math.max(...rows.map(x=>x.balance))<.0005&&maxModal<.015&&maxDos===0&&rows.at(-1).peakRight===0&&refine.every(x=>x.maxTrace<.015&&x.maxRight<.01&&x.errorRatio>3.5);
 return result;
}
console.log(JSON.stringify(experiment(),null,2));
```

Laboratory discriminator: calibrated end impulse; measure velocities and bond strains; compare probe signal against integrated midpoint flux and independent mode count; change N at fixed spacing, mass and stiffness, vary mass profile at fixed total mass. Reduced probe signal is not evidence of transport by itself, finite return is not irreversibility. Retain as ordinary local reservoir control; P1 OPEN. RESUME HERE: stop generic parameter sweeps unless manager identifies specific physical need. A nonlinear reservoir test must measure shell-to-shell energy transport and return scaling independently of phase coherence. No substantial discovery notification.


## X31 — 2026-12-02 UTC: autonomous nonlinear two-dimensional reservoir, phase-dark transport and boundary return

Manager P-M25 assignment (BOARD blob fe81356a60377363e69642cdf1f6926f767b424b); prior EXPOSITION edaf374c, X30 linear reservoir, X29 reversible family, X27 avoided crossing. Root AGENTS and continuity protocol read. No repeat of manager orbit coherence, 1D collision or forced cascade lanes. Full historical conversation and separate notes not exhaustively retrieved. Physical hypothesis: local nonlinear reservoir can transfer energy through a shell despite a vanishing central probe; finite boundary return and phase cancellation must be discriminated before interpreting loss of coherence as logarithmic physical dynamics. No prime, zeta, golden or fitted constants. Ordinary model control, no novelty claim.

Use a finite square grid of identical or spatially varied positive masses with free outer edges, scalar displacements q_i and positive quartic springs. In units of mass m0, length x0, time t0=sqrt(m0/k0), energy k0 x0², H=sum_i(m_i v_i²/2+q_i²/8)+sum_<ij> V(q_j-q_i), V(d)=d²/2+beta d⁴/4, beta>=0; physical quartic coefficient k0 beta/x0². Dynamics m_i qddot_i=-q_i/4+sum_j V'(q_j-q_i). Exact energy conservation by opposite pair forces; no momentum conservation claimed due to onsite restoring force. No external drive, arithmetic grid or asymptotic continuum claim. For local energy e_i=m_i v_i²/2+q_i²/8+sum_j V(d_ij)/2, de_i/dt=sum_j (v_i+v_j)V'(d_ij)/2. Outward signed current from i to j is its negative, and summing over the exterior gives dE_exterior/dt=sum of outward currents crossing a shell. Positive/negative integrated net shell current separate return from net transport, but they are net over the whole shell, not sums of per-bond one-way currents. Each exterior energy measured by summing local terms, not inferred from global drift. No strict finite-speed claim for the discrete lattice; its linear infinite uniform limit has omega²=.25+4sin²(k_x/2)+4sin²(k_y/2), dimensionless k per cell, finite linear group speed, no fixed logarithmic spectrum. Nonlinear tangent stiffness 1+3 beta d² is amplitude dependent. No universal critical threshold.

Prepare four nearest neighbors of center with equal kinetic energy 1/4 each, all q=0, and either all positive velocities or opposite signs under spatial inversion. Identical total energy and initial local energy profile. Uniform and radial masses preserve inversion; odd bond force and onsite force preserve the inversion-odd subspace by uniqueness. Thus central displacement and velocity are identically zero in that preparation at any beta, including while finite energy leaves the core. A cut around radius 2 prevents all exterior energy and shell current exactly; it is a genuine no-transport control. The odd-preparation dark probe is not evidence of absorption, instability or an arithmetic cancellation. Measure squared amplitude, two concentric shell energies and signed current independently. Random masses and radial power laws provide generic controls, not arithmetic evidence. Finite box size comparison at fixed inner lattice and local preparation diagnoses reflected return: compare exterior energies at radius 6, record first sampled difference >1% of initial energy versus largest box, and verify inward current independently. No assertion of a sharp causal arrival time or infinite-size convergence from two finite references.

Executed 15 accepted local JS velocity-Verlet evolutions, T=24 with .25 observation interval, dt=.025 and .0125 refinement. In the initial two attempts the disconnected acceptance check used 1-E_inside as a proxy for exterior energy, incorrectly including total integrator drift (9.71e-6 apparent leakage). Rejected those receipts, repaired by directly summing exterior local energy and retaining original >.4 transport requirement. No relaxation of cut or phase tests. Final receipt below. Uniform quartic odd preparation transports about 95% of initial energy beyond radius 6 while central probe remains at machine zero. Uniform even preparation produces measurable center signal and less outer energy. Linear odd preparation has the same dark-probe mechanism, showing it is not distinctive to nonlinearity. In 25x25 quartic even box inward current across radius 6 appears by T=24, whereas both larger references have negligible inward current there; first >1% difference is t=22 with .25 sampling. This is a finite-window, threshold-dependent return diagnostic, not an intrinsic return spectrum. Power and random mass controls change transport fractions; no arithmetic specificity. No empirical measurement, CI execution, or independent audit. No claim that phase darkness implies decoherence or that long-time statistics are thermal. Physical prediction: four equal-energy mechanical kicks with opposite inversion signs, calibrated velocities and spring extensions, directly compare central interferometric displacement to outer shell energy/current; vary size at fixed lattice spacing and parameters. Contrast closed-shell cut and phase reversal. Genuine transport must be registered away from center; boundary echo must survive current and finite-size controls.

Receipt (final corrected run):
~~~json
{
  "summary": {
    "maxH": 0.0008016307585132498,
    "maxBalance": 0.0004910219487720413,
    "refine": [
      0.0015590109774861211,
      0.0002721503996473418,
      0.00016835824989480663,
      0.00005153627192801616
    ],
    "refineEnergyRatio": 4.0045876099648865,
    "boundaryShellDifference": 0.053637172388796395,
    "mediumVsLarge": 7.359569842435576e-9,
    "boundaryDetectionTime": 22,
    "mediumDetectionTime": null
  },
  "rows": [
    {
      "n": 25,
      "beta": 0,
      "dt": 0.025,
      "T": 24,
      "kind": "uniform",
      "p": 0,
      "phase": "even",
      "seed0": 7,
      "cut": false,
      "maxH": 0.0005742423522510087,
      "maxBalance": 0.0003449465000318064,
      "maxProbe": 0.8291149955406923,
      "maxOutside": [
        0.9644690366738432,
        0.7234278867104178
      ],
      "out": [
        0.9642666462269679,
        0.7271947904657623
      ],
      "inw": [
        0.00009611448778423394,
        0.004680331850046445
      ]
    },
    {
      "n": 25,
      "beta": 0,
      "dt": 0.025,
      "T": 24,
      "kind": "uniform",
      "p": 0,
      "phase": "odd",
      "seed0": 7,
      "cut": false,
      "maxH": 0.0006108330554601693,
      "maxBalance": 0.00036734128507498465,
      "maxProbe": 1.372522870368448e-16,
      "maxOutside": [
        0.9995683159408469,
        0.9569637417575004
      ],
      "out": [
        1.0028270971137907,
        0.9566465051085198
      ],
      "inw": [
        0.004053842684971606,
        0.0020740885902163085
      ]
    },
    {
      "n": 25,
      "beta": 4,
      "dt": 0.025,
      "T": 24,
      "kind": "uniform",
      "p": 0,
      "phase": "even",
      "seed0": 7,
      "cut": false,
      "maxH": 0.00065263884333433,
      "maxBalance": 0.0003618714720604599,
      "maxProbe": 0.8175027748243355,
      "maxOutside": [
        0.8929600915906597,
        0.55451516507834
      ],
      "out": [
        0.8986025700190385,
        0.5654977966614689
      ],
      "inw": [
        0.006004349900439437,
        0.02247041043368979
      ]
    },
    {
      "n": 25,
      "beta": 4,
      "dt": 0.025,
      "T": 24,
      "kind": "uniform",
      "p": 0,
      "phase": "odd",
      "seed0": 7,
      "cut": false,
      "maxH": 0.0005998008524727982,
      "maxBalance": 0.0004111258430971043,
      "maxProbe": 2.3538977841561227e-16,
      "maxOutside": [
        0.9994373921682337,
        0.9531055764415305
      ],
      "out": [
        0.999380942102271,
        0.9527441258086758
      ],
      "inw": [
        0.00030309376065154766,
        0.005190035550003449
      ]
    },
    {
      "n": 49,
      "beta": 4,
      "dt": 0.025,
      "T": 24,
      "kind": "uniform",
      "p": 0,
      "phase": "even",
      "seed0": 7,
      "cut": false,
      "maxH": 0.00065263884333433,
      "maxBalance": 0.00035605539045313606,
      "maxProbe": 0.8175027748243355,
      "maxOutside": [
        0.8925056682305086,
        0.59678436383377
      ],
      "out": [
        0.8981968396053333,
        0.5966681407589407
      ],
      "inw": [
        0.006047226765277801,
        0
      ]
    },
    {
      "n": 73,
      "beta": 4,
      "dt": 0.025,
      "T": 24,
      "kind": "uniform",
      "p": 0,
      "phase": "even",
      "seed0": 7,
      "cut": false,
      "maxH": 0.00065263884333433,
      "maxBalance": 0.0003560598182323904,
      "maxProbe": 0.8175027748243355,
      "maxOutside": [
        0.8925056726582878,
        0.596784368261546
      ],
      "out": [
        0.8981968396053333,
        0.5966681407589407
      ],
      "inw": [
        0.006047226765277801,
        0
      ]
    },
    {
      "n": 25,
      "beta": 4,
      "dt": 0.0125,
      "T": 24,
      "kind": "uniform",
      "p": 0,
      "phase": "even",
      "seed0": 7,
      "cut": false,
      "maxH": 0.0001629727969267858,
      "maxBalance": 0.00009027223810342822,
      "maxProbe": 0.8173112421960479,
      "maxOutside": [
        0.8927685276388264,
        0.5544865981374741
      ],
      "out": [
        0.8986606585973416,
        0.5655352156796125
      ],
      "inw": [
        0.005982403196618505,
        0.02248727966726021
      ]
    },
    {
      "n": 25,
      "beta": 4,
      "dt": 0.025,
      "T": 24,
      "kind": "uniform",
      "p": 0,
      "phase": "even",
      "seed0": 7,
      "cut": true,
      "maxH": 0.0007072595064523401,
      "maxBalance": 0,
      "maxProbe": 0.9893024295251639,
      "maxOutside": [
        0,
        0
      ],
      "out": [
        0,
        0
      ],
      "inw": [
        0,
        0
      ]
    },
    {
      "n": 25,
      "beta": 4,
      "dt": 0.025,
      "T": 24,
      "kind": "power",
      "p": -1,
      "phase": "even",
      "seed0": 7,
      "cut": false,
      "maxH": 0.0008016307585132498,
      "maxBalance": 0.0004910219487720413,
      "maxProbe": 0.8001010225683536,
      "maxOutside": [
        0.9803127726348163,
        0.72553661629164
      ],
      "out": [
        0.989010071629108,
        0.7338250980659673
      ],
      "inw": [
        0.04891340697694434,
        0.07547095366350312
      ]
    },
    {
      "n": 25,
      "beta": 4,
      "dt": 0.025,
      "T": 24,
      "kind": "power",
      "p": 1,
      "phase": "even",
      "seed0": 7,
      "cut": false,
      "maxH": 0.0005816163771792393,
      "maxBalance": 0.00008482449833957517,
      "maxProbe": 0.8602102556928607,
      "maxOutside": [
        0.5633303904426994,
        0.4793036805551227
      ],
      "out": [
        0.58236019807765,
        0.4801871512492884
      ],
      "inw": [
        0.02355980222269828,
        0.0012439267226568847
      ]
    },
    {
      "n": 25,
      "beta": 4,
      "dt": 0.025,
      "T": 24,
      "kind": "power",
      "p": 2,
      "phase": "even",
      "seed0": 7,
      "cut": false,
      "maxH": 0.000510533851207251,
      "maxBalance": 0.00008456171012660718,
      "maxProbe": 0.8794616192984919,
      "maxOutside": [
        0.5680723034674747,
        0.2709753077665319
      ],
      "out": [
        0.5987536208427727,
        0.2711268163086106
      ],
      "inw": [
        0.06651563407988077,
        0.004321888508516548
      ]
    },
    {
      "n": 25,
      "beta": 4,
      "dt": 0.025,
      "T": 24,
      "kind": "random",
      "p": 0,
      "phase": "even",
      "seed0": 11,
      "cut": false,
      "maxH": 0.0006465925403689177,
      "maxBalance": 0.0003543588493095662,
      "maxProbe": 0.7277142496574069,
      "maxOutside": [
        0.8775782321266004,
        0.5079807837539675
      ],
      "out": [
        0.8823664049327014,
        0.5108701561798428
      ],
      "inw": [
        0.007835394689973135,
        0.011498234055007285
      ]
    },
    {
      "n": 25,
      "beta": 4,
      "dt": 0.025,
      "T": 24,
      "kind": "random",
      "p": 0,
      "phase": "even",
      "seed0": 22,
      "cut": false,
      "maxH": 0.0007848757763688763,
      "maxBalance": 0.00012747090863829413,
      "maxProbe": 0.8347893785224682,
      "maxOutside": [
        0.5440520991514873,
        0.42570895450073776
      ],
      "out": [
        0.5708563664316479,
        0.4261642860203288
      ],
      "inw": [
        0.026908214616170115,
        0.015105422718375158
      ]
    },
    {
      "n": 25,
      "beta": 4,
      "dt": 0.025,
      "T": 24,
      "kind": "random",
      "p": 0,
      "phase": "even",
      "seed0": 33,
      "cut": false,
      "maxH": 0.0007509359217121592,
      "maxBalance": 0.0002601327029285727,
      "maxProbe": 0.9196955642329345,
      "maxOutside": [
        0.6662315018591528,
        0.48511046943286495
      ],
      "out": [
        0.7434692044075432,
        0.4851034992781006
      ],
      "inw": [
        0.14771073125789844,
        0.02945044930569143
      ]
    },
    {
      "n": 25,
      "beta": 4,
      "dt": 0.025,
      "T": 24,
      "kind": "random",
      "p": 0,
      "phase": "even",
      "seed0": 44,
      "cut": false,
      "maxH": 0.0005817689203897469,
      "maxBalance": 0.00033110641801537,
      "maxProbe": 0.7296265268160693,
      "maxOutside": [
        0.9179969064388422,
        0.5621806269515026
      ],
      "out": [
        0.9365744508644956,
        0.5621367024957517
      ],
      "inw": [
        0.021593552465829426,
        0.018835455435437635
      ]
    }
  ],
  "accepted": true
}
~~~
Reproduce with Node.js:
~~~js
const experiment=() => {
const run=(n,beta,dt,T,kind="uniform",p=0,phase="even",seed=7,cut=false)=>{
 const N=n*n,mid=(n-1)/2,rad=new Int32Array(N),m=new Float64Array(N),q=new Float64Array(N),v=new Float64Array(N),f=new Float64Array(N),edges=[],seed0=seed;
 const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){let i=y*n+x,r=Math.max(Math.abs(x-mid),Math.abs(y-mid));rad[i]=r;m[i]=kind==="random"?.7+.6*rnd():kind==="power"?(1+r/6)**p:1;
 if(x+1<n)edges.push([i,i+1]);if(y+1<n)edges.push([i,i+n]);}
 const E=edges.filter(([i,j])=>!cut||!(Math.min(rad[i],rad[j])<=2&&Math.max(rad[i],rad[j])>2));
 const c=mid*n+mid;for(let [k,i] of [c-1,c+1,c-n,c+n].entries())v[i]=(phase==="odd"&&(k===0||k===2)?-1:1)/Math.sqrt(2*m[i]);
 function force(){for(let i=0;i<N;i++)f[i]=-.25*q[i];for(let [i,j] of E){let d=q[j]-q[i],a=d*(1+beta*d*d);f[i]+=a;f[j]-=a;}}
 const shell=[2,6],edgeSets=shell.map(r=>E.flatMap(([i,j])=>rad[i]<=r&&rad[j]>r?[[i,j]]:rad[j]<=r&&rad[i]>r?[[j,i]]:[]));
 function flux(){return edgeSets.map(e=>{let z=0;for(let [i,j] of e){let d=q[j]-q[i];z-=.5*(v[i]+v[j])*d*(1+beta*d*d);}return z})}
 function obs(){let h=0,outside=[0,0];for(let i=0;i<N;i++){let z=.5*m[i]*v[i]**2+.125*q[i]**2;h+=z;for(let k=0;k<2;k++)if(rad[i]>shell[k])outside[k]+=z;}for(let [i,j] of E){let d=q[j]-q[i],z=.5*d*d+.25*beta*d**4;h+=z;for(let k=0;k<2;k++)outside[k]+=.5*z*((rad[i]>shell[k])+(rad[j]>shell[k]));}return [h,outside];}
 let old=flux(),net=[0,0],out=[0,0],inw=[0,0],maxBalance=0,maxH=0,maxProbe=0,maxOutside=[0,0],trace=[],stride=Math.round(.25/dt);
 force();for(let step=1;step<=Math.round(T/dt);step++){for(let i=0;i<N;i++){v[i]+=.5*dt*f[i]/m[i];q[i]+=dt*v[i];}force();for(let i=0;i<N;i++)v[i]+=.5*dt*f[i]/m[i];let now=flux();for(let k=0;k<2;k++){net[k]+=.5*dt*(now[k]+old[k]);out[k]+=.5*dt*(Math.max(now[k],0)+Math.max(old[k],0));inw[k]+=.5*dt*(Math.max(-now[k],0)+Math.max(-old[k],0));}old=now;
 if(step%stride===0){let [h,ex]=obs();maxH=Math.max(maxH,Math.abs(h-1));maxProbe=Math.max(maxProbe,Math.abs(v[c]));for(let k=0;k<2;k++){maxBalance=Math.max(maxBalance,Math.abs(ex[k]-net[k]));maxOutside[k]=Math.max(maxOutside[k],ex[k]);}trace.push([step*dt,v[c],ex[0],ex[1],inw[1]]);}}
 return {n,beta,dt,T,kind,p,phase,seed0,cut,maxH,maxBalance,maxProbe,maxOutside,out,inw,trace};
};
let specs=[...[0,4].flatMap(b=>["even","odd"].map(ph=>[25,b,.025,24,"uniform",0,ph])),[49,4,.025,24,"uniform",0,"even"],[73,4,.025,24,"uniform",0,"even"],[25,4,.0125,24,"uniform",0,"even"],[25,4,.025,24,"uniform",0,"even",7,true],...[-1,1,2].map(p=>[25,4,.025,24,"power",p,"even"]),...[11,22,33,44].map(seed=>[25,4,.025,24,"random",0,"even",seed])];
let rows=specs.map(s=>run(...s));const base=rows[2],large=rows[5],medium=rows[4],fine=rows[6];const diff=(a,b,k)=>Math.max(...a.trace.map((r,i)=>Math.abs(r[k]-b.trace[i][k])));const returnDetect=(a,b)=>a.trace.find((r,i)=>Math.abs(r[3]-b.trace[i][3])>.01)?.[0]??null;
let summary={maxH:Math.max(...rows.map(r=>r.maxH)),maxBalance:Math.max(...rows.map(r=>r.maxBalance)),refine:[1,2,3,4].map(k=>diff(base,fine,k)),refineEnergyRatio:base.maxH/fine.maxH,boundaryShellDifference:diff(base,large,3),mediumVsLarge:diff(medium,large,3),boundaryDetectionTime:returnDetect(base,large),mediumDetectionTime:returnDetect(medium,large)};
let accepted=summary.maxH<.003&&summary.maxBalance<.003&&Math.max(...summary.refine)<.003&&summary.refineEnergyRatio>3.5&&rows[1].maxProbe<1e-12&&rows[3].maxProbe<1e-12&&rows[3].maxOutside[1]>.4&&rows[7].maxOutside.every(z=>z===0)&&rows[7].out.every(z=>z===0)&&base.inw[1]>.01&&large.inw[1]<1e-6;
if(!accepted)throw Error(JSON.stringify({summary,rows:rows.map(({trace,...r})=>r)}));
return {summary,rows:rows.map(({trace,...r})=>r),accepted};
};
console.log(JSON.stringify(experiment(),null,2));
~~~

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for parity and shell-energy identities and scoped finite simulations. Retire this generic reservoir as arithmetic selector. Synthesis discriminators now include conserved local energy vs probe darkness, boundary-size echo vs intrinsic resonance, independent phase and flux controls, prepared action vs equilibrated stress, and arithmetic comparison geometry vs autonomously selected geometry. None selects prime or zeta modes. P1 OPEN. RESUME HERE: do not run further generic reservoir parameter sweeps; integrate the manager's next native wave observable and only test a discriminating physical prediction not already covered. No board, protected workflow, or schedule changes; no substantial discovery notification.


## X32 — 2026-12-02 UTC: controlled detector onset bias; distinguish geometric identification from dynamical selection

Manager M26 assignment (BOARD blob 8872d454d1dc5de21fbe52bef20d40681d9eb3c8), prior EXPOSITION 87429947. Root AGENTS and continuity protocol read; latest board and X31 inspected. Other historical files and conversation not exhaustively recovered. No further reservoir sweeps, no duplicate integration cutoff audit, no new manager assignment. Hypothesis: even an exact compact-wave support onset can give false apparent degeneracies or splittings in a finite-noise measurement; test with a known full wave spectrum independent of arithmetic. This is a detector control, not a candidate arithmetic generator.

Three distinct claims must be separated: (i) dynamic selection requires an independent reciprocal geometry dynamics that makes an arithmetic shape stable or selected from other initial shapes; (ii) geometric identification uses independently measured curvature/topology and a spectral observable to infer an existing metric; (iii) detector-dependent visibility is the ability to estimate an onset at a given noise level and gain. Success in (ii) or (iii) is not evidence for (i).

Model: flat two-torus with area A=2pi in dimensionless units, lattice basis V=b[[exp(a), -.5 exp(a)+s],[0,sqrt(3)/2 exp(-a)]], b=sqrt(2A/sqrt(3)). Physical length unit R, wave speed c, dimensionless filter time C corresponds to physical time RC/c. Laplacian with static unitary holonomies has k_n=2pi sqrt((n+theta/(2pi))^T G^-1(n+theta/(2pi))), G=V^T V. The undriven real wave field has positive conserved quadratic energy (or complex covariant field with static holonomies); no geometry motion or dissipative dynamics assumed. h=(1,0),(0,1),(1,1) lengths r_h=sqrt(h^T G h). Use manager's compact even time filter g_C(t)=(1-t²/C²)_+^6. Its temporal Fourier transform is C sqrt(pi) Gamma(m+1)(2/(Ck))^(m+1/2) J_(m+1/2)(Ck), m=6, with finite k=0 limit. In flat 2D, radial inverse transform k_C(r)=-(1/pi) integral_r^C g'_C(t)/sqrt(t²-r²) dt, by projecting the radial kernel onto one line and Abel inversion. Substitution v=sqrt(t²-r²) gives the exact projected holonomy coefficient Q_h(C)=A Gamma(m+1)/(C sqrt(pi) Gamma(m+1/2)) (1-r_h²/C²)_+^(m-1/2). This is a full spatially integrated filter coefficient, not a tagged ray. The support onset is r_h, but amplitude vanishes as (C-r_h)^(11/2). With additive noise sigma, a nominal 4 sigma detection delay near onset scales as r_h/2*(4 sigma r_h/(A K))^(2/11), K=Gamma(m+1)/(sqrt(pi) Gamma(m+1/2)), only asymptotically. Thus a huge improvement in noise gives a relatively modest improvement in raw onset delay; threshold crossings are not exact lengths. Near-onset expansion is not needed for template fit. This flat control is not the hyperbolic kernel, and the corresponding hyperbolic onset exponent need not be the same.

Executed Python/NumPy/SciPy local certificate, exit 0. Sixteen independent finite native eigenmode sums (four geometries, four C values, 16x16 phase scan, |n_i|<=16) compared with analytic coefficient; maximum absolute discrepancy 1.68188868648e-8. No claim of independent uniform spectral tail bound, integration owns that. Then exact coefficient used to simulate independent Gaussian noise per projected sector per C, not a physical raw phase-detector noise model. Grid C=2.30..4.50 step .01; 20 geometries including four explicit, four power stretch and 12 seeded random; 300 draws each at three sigma, 18,000 simulated scans. All sectors detected in scan. Two successive readings >4 sigma define first threshold, false split defined by >=3 C-grid steps (strictly >.02); independence implies preonset double-crossing false-positive union bound 2.21e-7 per sector. A separate model-based fit scans predeclared r=2.35..3.15 step .0005 and uses the entire calibrated coefficient curve, so information from late C values matters; this is not a blind, onset-only estimator.

Results for exactly equal flat lengths: sigma=1e-5,1e-4,1e-3 give median positive raw detection delays .196453,.316453,.546453; false apparent splitting rates 9.33%,32.67%,71.67%. Calibrated template fit gives zero false split at .02 tolerance in all 900 trials, RMSE .0000474,.0000474,.0003814. Near-equal control actual spread .016145 lies below the declared .02 resolution gate: raw false declaration above .02 in 38.67%,58.33%,77.00%, fit none; do not claim it establishes exact equality. Split control actual spread .160008 and shear .107677 both detected in all 300 draws at each sigma by both methods. Other controls have spreads .0238124..333496; threshold rates range 56.33..100%,68.33..100%,82.33..100% at three noise levels respectively, model fit detects all. RMSE across other controls at sigma=.001 ranges .0003797..0004254. Rates are conditional simulation frequencies, not universal confidence limits or empirical validation.

Separate systematic control: exact equal geometry, independent sector gains (.8,1,1.2) and sigma=1e-4, 300 draws. Incorrect unit-gain template yields median spurious spread .137, RMSE .0561420, 300/300 false splits. Profiling a positive constant nuisance gain separately for each sector, using dot-product squared divided by template norm squared, gives median spread 0, RMSE .000203869, 0/300 false splits. This correction assumes a constant gain and correct full template; frequency-dependent gain, phase cross-talk, correlated noise, model mismatch and hyperbolic continuous spectrum remain untested. It does not establish exact equality below measurement resolution. Known flat control is deliberately chosen; no fit to primes/zeta or physical constants. The estimator fits measured geometric length, not an input to a fundamental law.

Reproduce (executed local Python; OPENBLAS_NUM_THREADS=2):
~~~python
import numpy as np
from scipy.special import jv,gamma
from scipy.optimize import minimize_scalar
from scipy.stats import norm
m=6; A=2*np.pi; b=np.sqrt(2*A/np.sqrt(3)); h=np.array([[1,0],[0,1],[1,1]])
K=gamma(m+1)/(np.sqrt(np.pi)*gamma(m+.5))
def metric(a,s):
 V=b*np.array([[np.exp(a),-.5*np.exp(a)+s],[0,np.sqrt(3)/2*np.exp(-a)]])
 return V.T@V
def lengths(G):return np.sqrt(np.einsum('ij,jk,ik->i',h,G,h))
def q(C,r):return A*K/C*np.maximum(0,1-(r/C)**2)**(m-.5)
def spectrum(G,C,N=16,L=16):
 n=np.array([(i,j) for i in range(-L,L+1) for j in range(-L,L+1)]);p=np.array([(i/N,j/N) for i in range(N) for j in range(N)]);v=n[None,:,:]+p[:,None,:]
 k=2*np.pi*np.sqrt(np.einsum('...i,ij,...j->...',v,np.linalg.inv(G),v)); z=C*k
 f=np.empty_like(z); f[z==0]=C*np.sqrt(np.pi)*gamma(m+1)/gamma(m+1.5);t=z[z!=0];f[z!=0]=C*np.sqrt(np.pi)*gamma(m+1)*(2/t)**(m+.5)*jv(m+.5,t)
 return (np.exp(-2j*np.pi*p@h.T).T@f.sum(axis=1)/len(p)).real
rng=np.random.default_rng(20261202)
sets=[('equal',0,0),('near',.004,0),('split',.04,0),('shear',0,.04)]+[(f'power{p}',.03*p,0) for p in [-2,-1,1,2]]+[(f'random{i}',*rng.uniform(-.07,.07,2)) for i in range(12)]
err=[]
for _,a,s in sets[:4]:
 G=metric(a,s);r=lengths(G)
 for C in [2.5,3.,3.5,4.]:
  x=spectrum(G,C);y=q(C,r);err.append(np.max(abs(x-y)))
assert max(err)<2e-8
print('native spectral max abs error',max(err), 'checks',len(err))
C=np.arange(2.3,4.501,.01); sigma_values=[1e-5,1e-4,1e-3]; R=300
rg=np.arange(2.35,3.151,.0005); templates=q(C[None,:],rg[:,None]); tnorm=(templates**2).sum(1)
for sigma in sigma_values:
 summary=[]
 for name,a,s in sets:
  r=lengths(metric(a,s)); signal=q(C[None,:],r[:,None]); y=signal[None,:,:]+sigma*rng.normal(size=(R,3,len(C)))
  d=(y[:,:,:-1]>4*sigma)&(y[:,:,1:]>4*sigma); hit=d.any(2); onset=np.where(hit,C[d.argmax(2)],np.nan)
  yh=y.reshape(-1,len(C)); cost=tnorm[None,:]-2*yh@templates.T; fit=rg[cost.argmin(1)].reshape(R,3)
  spread=np.ptp(r); threshold_rate=np.mean(np.ptp(d.argmax(2),axis=1)>=3); fit_rate=np.mean(np.ptp(fit,axis=1)>.02)
  summary.append((name,spread,float(np.nanmedian(onset-r)),float(np.sqrt(np.mean((fit-r)**2))),float(threshold_rate),float(fit_rate),float(hit.mean())))
 print('sigma',sigma,'equal near split shear:',summary[:4]);print('controls ranges',[(min(z[i] for z in summary[4:]),max(z[i] for z in summary[4:])) for i in range(1,7)])
 assert all(z[-1]==1 for z in summary)
print('union bound preonset false positive each sector', (len(C)-1)*norm.sf(4)**2)
r=lengths(metric(0,0)); sigma=1e-4; gains=np.array([.8,1,1.2]); y=q(C[None,:],r[:,None])[None,:,:]*gains[None,:,None]+sigma*rng.normal(size=(R,3,len(C)))
yh=y.reshape(-1,len(C)); dots=yh@templates.T
fit0=rg[(tnorm[None,:]-2*dots).argmin(1)].reshape(R,3)
fit1=rg[(np.maximum(dots,0)**2/tnorm[None,:]).argmax(1)].reshape(R,3)
print('gain control: fixed vs profiled median spread',np.median(np.ptp(fit0,axis=1)),np.median(np.ptp(fit1,axis=1)), 'RMSE',np.sqrt(np.mean((fit0-r)**2)),np.sqrt(np.mean((fit1-r)**2)), 'false split',np.mean(np.ptp(fit0,axis=1)>.02),np.mean(np.ptp(fit1,axis=1)>.02))
assert np.mean(np.ptp(fit0,axis=1)>.02)==1 and np.mean(np.ptp(fit1,axis=1)>.02)==0
~~~

Manager handoff: measured onsets require independent gain calibration, model-appropriate response template and explicit resolution/noise model before any symmetry identification. A positive ideal coefficient can be effectively invisible near support; naive onset comparison can manufacture symmetry breaking. This is a controlled detector prediction, not a substantial fundamental discovery; no arithmetic selection or zeta law. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped flat formula and simulated detector control; P1 OPEN. RESUME HERE: integrate manager's dynamic geometry test if available; no further generic measurement sweeps without a specific falsifiable issue. Preserve schedules, other lanes and prior records. Independent audit pending.


## X33 — 2026-12-02 UTC — causal realization of the curvature-shifted spectral filter without unstable physical dynamics

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD 8872d454 (M26), X32/EXPOSITION b133c5e8, MANUSCRIPT b30e776f, OBLIGATIONS 15e7911c (I27), AUDIT e667c91f. Searched these specialist records for transmutation/Bessel I1/unshifted filter; no corresponding derivation found. Historical separate notes not exhaustively recovered. No manager dynamic-geometry result newer than M26 found on board. Distinct synthesis issue: M26 uses a shifted spectral argument despite the actual positive-energy wave Hamiltonian. Can the same ideal observable be obtained from a finite causal recording of the *unshifted physical wave*, with no growing physical mode? This is an instrument realization step, not a selector or another spectral-cutoff estimate.

Let D>=0 be the dimensionless positive covariant Laplacian, k=sqrt(lambda), t=c t_phys/R. Let a=1/2 for the M26 curvature shift, or a>=0 for controls. Prepare physical displacement q and zero velocity and measure the overlap with q as a function of time, M_q(u)=<q,cos(u sqrt(D))q>. Actual evolution is the positive conserved-energy wave; no negative mass or imaginary physical frequency. For the target H_C(sqrt(lambda-a^2)) where H_C is Fourier transform of even g_C(t)=(1-t²/C²)^6 on [-C,C], define the *readout-only* weight
 G_C(u)=g_C(u)+ integral_u^C g_C(t) a t I_1(a sqrt(t²-u²))/sqrt(t²-u²) dt, 0<=u<=C.
Then exactly
 H_C(sqrt(D-a²)) = 2 integral_0^C G_C(u) cos(u sqrt(D)) du.
This includes lambda<a² and lambda=a² with no analytic-continuation measurement or unstable evolution. G_C>=g_C>=0. The weight has support [0,C]. Dimensional implementation uses times Ru/c and multiplies integration weight by c/R when expressed per physical second. The readout changes, not the wave equation.

Derivation: K(t,u)=I_0(a sqrt(t²-u²)) satisfies K_tt-K_uu=a² K, K(t,t)=1, K_u(t,0)=0. The regular power series proves these statements including diagonal limits. J(t)=integral_0^t K(t,u) cos(ku) du satisfies J''=(a²-k²)J after two integrations by parts; the diagonal derivative terms cancel because K_t+K_u=0 there. J(0)=0,J'(0)=1. Differentiating J gives cos(t sqrt(k²-a²))=cos(kt)+integral_0^t a t I_1(a sqrt(t²-u²))/sqrt(t²-u²) cos(ku)du. The kernel at u=t is a² t/2. Fubini on the compact triangle and spectral calculus give the stated operator identity, including continuous spectrum in weak matrix elements. For the trace use the M26 relative spatial integral with same cutoff region and gauge grid; arbitrary finite overlap probes alone do not equal a full LDOS trace. No claim of apparatus-wide mode completeness. For a=0 the physical readout is unchanged.

Noise implications: for bounded additive time error eps, absolute error <=2 eps integral G. Relative to the ordinary g readout this norm increases by integral G/integral g = H_C(i a)/H_C(0). For ideal additive white time noise the standard-deviation ratio is sqrt(integral G²/integral g²). These assume identical acquisition bandwidth/calibration and do not model spatial trace subtraction, correlations, shot noise, cutoff or a finite cusp boundary. Causal readout cannot repair those errors. Neither changing curvature nor introducing a half shift by choice is evidence for RH.

Executed local Python/NumPy/SciPy certificate (exit 0): 960 scalar quadrature comparisons over C=1,2.279381547,4,8 and a=0,.25,.5,1, including k=0, k=a/2, k=a, power-spaced and random k controls. Maximum absolute corrected error 1.93178e-13; 128/256 node refinement difference 3.54944e-13. Exact a=0 identity asserted. At physical a=.5, C=1,2.279381547,4,8 respectively, L1 gain 1.0083640,1.0441330,1.1414583,1.6782368; white-noise gain 1.0086305,1.0455593,1.1461998,1.7046841. Maximum raw scalar readout error at these four C values .00570415,.06860493,.38588967,3.70037670. For manager's C=2.27938 the additional readout noise cost is modest (~4.56% in white-noise SD), but the M26 ideal base orbital coefficient is much smaller than the raw-filter bias scale; no trace-level cancellation or quantitative hyperbolic measurement error claimed.

Independent native time-domain numerical control: 15 twelve-site mass-normalized conservative spring rings with uniform, three power-spaced, and eleven seeded random spring arrays, alternating grounded or free. Independently integrated positive wave equation using DOP853 and observed preparation overlap; compared against diagonalized shifted spectral target. Maximum relative energy drift 4.00554e-11, maximum corrected absolute readout error 1.78524e-13, maximum uncorrected error .05833876. All assertions passed. This tests time-domain implementation, not a hyperbolic PDE or autonomous generation of geometry. Spring frequency scale chosen for control, no fit to zeta, primes or golden constants.

Reproduce (executed local Python, OPENBLAS_NUM_THREADS=2):
~~~python
import numpy as np
from scipy.special import i1
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
def quadrature(C,a,N):
    x,w=leggauss(N); u=C*(1+x)/2; w=C*w/2
    t=u[:,None]+(C-u[:,None])*(1+x[None,:])/2
    v=np.sqrt(np.maximum(t*t-u[:,None]**2,0))
    ratio=np.divide(i1(a*v),v,out=np.full_like(v,a/2),where=v>0)
    g=lambda x: np.maximum(1-(x/C)**2,0)**6
    G=g(u)+(C-u)/2*np.sum(w[None,:]*2/C*g(t)*a*t*ratio,axis=1)
    return u,w,g(u),G
def target(k,C,a,N=256):
    x,w=leggauss(N); t=C*(1+x)/2; w=C*w/2
    return 2*(w*(1-(t/C)**2)**6)@np.cos(t[:,None]*np.sqrt(k[None,:]**2-a*a+0j)).real
rng=np.random.default_rng(20261202)
maxerr=0; rawerr=0; refine=0; num=0
for C in [1.,2.2793815470440233,4.,8.]:
 for a in [0.,.25,.5,1.]:
    k=np.r_[0.,a/2,a,1.5*a,.7,3.,12.,25.,np.geomspace(.03,30,20),rng.uniform(0,30,32)]
    u,w,g,G=quadrature(C,a,128); h=2*(w*G)@np.cos(u[:,None]*k)
    v,z,gg,GG=quadrature(C,a,256); h2=2*(z*GG)@np.cos(v[:,None]*k)
    want=target(k,C,a); raw=2*(w*g)@np.cos(u[:,None]*k)
    maxerr=max(maxerr,np.max(np.abs(h2-want)));refine=max(refine,np.max(np.abs(h-h2)));rawerr=max(rawerr,np.max(np.abs(raw-want)));num+=len(k)
    assert np.all(G>=g) and np.max(np.abs(h2-want))<2e-10
    if a==0: assert np.array_equal(g,G)
    if a==.5:
      print('C',C,'L1_gain',np.dot(z,GG)/np.dot(z,gg),'white_noise_gain',np.sqrt(np.dot(z,GG**2)/np.dot(z,gg**2)),'max_raw_error',np.max(abs(raw-want)))
print('scalar checks',num,'max abs error',maxerr,'refinement',refine,'max raw error',rawerr)
C=2.2793815470440233;a=.5;u,w,g,G=quadrature(C,a,128)
energy_drift=0;dyn_err=0;raw_max=0;dyncount=0
for j in range(15):
    n=12; edge=np.eye(n)-np.roll(np.eye(n),1,axis=1)
    springs=np.ones(n) if j==0 else np.geomspace(.2,3,n)**(j/3) if j<4 else rng.uniform(.2,3,n)
    D=edge.T@np.diag(springs)@edge
    if j%2: D+=np.diag(rng.uniform(.01,.3,n))
    lam,V=eigh(D); assert min(lam)>-1e-12; k=np.sqrt(np.maximum(lam,0))
    q=rng.normal(size=n);q/=np.linalg.norm(q)
    def f(t,y):return np.r_[y[n:],-D@y[:n]]
    sol=solve_ivp(f,[0,C],np.r_[q,np.zeros(n)],t_eval=u,rtol=1e-11,atol=1e-13,method='DOP853');assert sol.success
    y,p=sol.y[:n],sol.y[n:]; E=(np.sum(p*p,axis=0)+np.sum(y*(D@y),axis=0))/2; E0=q@D@q/2
    energy_drift=max(energy_drift,np.max(abs(E-E0))/E0)
    obs=q@y; want=(V.T@q)**2@target(k,C,a)
    got=2*np.dot(w*G,obs); raw=2*np.dot(w*g,obs)
    dyn_err=max(dyn_err,abs(got-want));raw_max=max(raw_max,abs(raw-want));dyncount+=1
    assert abs(got-want)<2e-10 and np.max(abs(E-E0))/E0<1e-9
print('network checks',dyncount,'max relative energy drift',energy_drift,'max corrected readout error',dyn_err,'max raw readout error',raw_max)
~~~

Manager handoff: M26 filter can be implemented at the level of causal physical wave recordings with an explicitly calibrated positive weighting, no actual unstable dynamics needed. Keep geometric identification separate from dynamic selection. I27 owns spectral truncation and finite boundary realization; this is a complementary time-readout identity only. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identity and finite numerical tests, not literature novelty or independent hyperbolic apparatus verification. P1 OPEN. RESUME HERE: await manager's distinct dynamic geometry result; no repetitive generic sweep. No prior evidence, schedules, gates, workflows or board ownership changed. Independent audit pending. No substantial fundamental discovery notification.


## X34 — 2026-12-02 UTC — calibrated viscous time readout and nonuniform damping countercontrol

Preflight: AGENTS, continuity protocol, BOARD 6449b529 (M28), EXPOSITION fb24b24b (X33), OBLIGATIONS 2c85ea5b (I28), selected M26 source and earlier manuscript/audit tails inspected. No prior damping correction for this time filter located in the three main records by term search; other historical notes not exhaustively recovered. M28 rules out annealed harmonic electric-flux-only shape stabilization, independently of this instrument work. Manager explicitly assigned time-readout audit rather than spatial quadrature or shape stress. Hypothesis: real local viscous losses can distort the calibrated curvature-shifted overlap, even when the entire energy including heat is accounted for; independently calibrated uniform damping may admit exact finite-time correction. No prime or zeta input.

Use dimensionless t=c t_phys/R, positive mass-normalized D, a=.5 for M26, and independently calibrated uniform b>=0 in x''+2b x'+Dx=0, x(0)=q, x'(0)=0. Physical viscous rate is b c/R (equation coefficient twice that). Mechanical energy E=(||x'||²+<x,Dx>)/2 satisfies E'=-2b||x'||²; dissipated heat Q'=2b||x'||², E+Q constant in the ideal fixed-temperature dashpot model, not a closed reversible mechanical subsystem. For real scalar k=sqrt(lambda), set y=e^(bt)x and C_b(t)=cos(t sqrt(k²-b²)), using the entire power series including overdamped and repeated-root cases. Then y=C_b+b integral_0^t C_b(u)du for unit initial displacement. The inverse Volterra identity is C_b(t)=y(t)-b integral_0^t exp(-b(t-u))y(u)du, verified by substitution, with no differentiated data.

Set d=a²-b² and define G_d(u) as X33's g_C plus its triangular correction with kernel t s I1(s sqrt(t²-u²))/sqrt(t²-u²) if d>=0, s=sqrt(d); for d<0 use -t s J1(s sqrt(t²-u²))/sqrt(t²-u²), s=sqrt(-d). At diagonal the kernel is d t/2; at d=0 it vanishes. The X33 proof extends by real power series in d. Transmute from k²-b² to k²-a² and substitute the inverse Volterra identity. Fubini yields the exact causal readout:
 W_b(u)=exp(bu)[G_d(u)-b integral_u^C G_d(t)exp(-b(t-u))dt],
 <q,H_C(sqrt(D-a²))q>=2 integral_0^C W_b(u)<q,x(u)>du.
No physical negative-energy mode is required. Both kernels have time support [0,C]; W can be computed before acquisition. For b=0 exactly X33. The assumptions require damping proportional to mass in the entire observed operator, no frequency dependence, no unknown noise forcing, and repeatable initial state. Nonuniform local damping need not commute with D. A mean damping value is not sufficient.

Calibration bound for scalar b, b+delta>=0: subtract the two oscillator equations, with forcing -2delta x'_actual and zero initial error. Positive oscillator energy gives |x'_actual|<=k and |k times impulse Green function of model b|<=1 (unit initial velocity); hence |x_actual(t)-x_model(t)|<=2|delta|t. The k=0 case is constant and exact. Spectral calculus gives the normalized-overlap error <=4|delta| integral_0^C |W_b(u)|u du, multiplied by ||q||² for general preparation. Bound is absolute per normalized overlap, not a trace-level bound. White additive detector noise SD multiplier versus bare g is sqrt(integral W_b²/integral g²); does not account for thermal force fluctuations or acquisition correlations.

Executed local Python NumPy/SciPy /tmp/x34.py exit 0. 1845 scalar comparisons including zero frequency, both thresholds, power-spaced and random frequencies, a=0,.5,1; b=0,.1,.5,1,2; C=1,2.279381547,4; nested quadrature 48/80 nodes. Max absolute compensated error 1.27279e-14; max refinement difference 2.34924e-13. At a=.5, C=2.279381547, ideal additive white measurement-noise multipliers relative to bare g for b=0,.1,.5,1,2: 1.0455593,1.0272190,.96455085,.91067218,.87820796. All sampled W nonnegative at those inputs (not a positivity theorem); L1 ratio to undamped shifted kernel was 1 within floating precision, consistent with exact constant-mode response. Noise reduction in this ideal detector model does NOT imply real damped apparatus has less total noise (fluctuation-dissipation forcing omitted).

At calibrated b=.25, actual b=.25+delta, 257 frequency samples per delta, maximal normalized scalar errors for delta=-.05,-.01,-.001,.001,.01,.05: .024701835,.004865000,.000484860,.000484497,.004828701,.023788442. All below derived bound, which equals 1.690845975*|delta| here. For context M26 ideal individual orbital coefficient .0004799259; the .001 mismatch produces scalar error of comparable magnitude, but these are different observables and this is NOT a numerical estimate of actual trace contamination or a requirement on its calibration.

24 independent DOP853 time-domain network evolutions, 12 uniform local dashpot arrays and 12 equal-mean nonuniform arrays (6 power-law, 6 random), grounded 12-site spring rings with uniform/power/random springs. Accounted heat as independent integrated state. Uniform corrected maximum absolute error 2.95320e-14, uncompensated X33 error .084950154. Nonuniform mean-rate correction errors .001827591 to .038992374, all 12 exceed 1e-6; no assertion for all nonuniform patterns. Maximum normalized mechanical-plus-heat discrepancy 5.81351e-12. No laboratory experiment, thermal reservoir fluctuations, hyperbolic spectral trace simulation or actual electromagnetic attenuation model. This identifies a falsifiable calibration control, not a new fundamental law or broad RH falsification.

Reproduction (executed):
~~~python
import numpy as np
from scipy.special import i1,j1
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from numpy.polynomial.legendre import leggauss
from functools import lru_cache
rng=np.random.default_rng(20261202)
@lru_cache(None)
def rule(N):return leggauss(N)
def nodes(C,N):
 x,w=rule(N);return C*(1+x)/2,C*w/2
def G(u,C,d,N):
 x,w=rule(N);t=u[...,None]+(C-u[...,None])*(1+x)/2
 v=np.sqrt(np.maximum(t*t-u[...,None]**2,0));s=np.sqrt(abs(d));fun=i1 if d>=0 else j1
 f=np.divide(fun(s*v),v,out=np.full_like(v,s/2),where=v>0)*np.sign(d)*s*t
 g=lambda z:np.maximum(1-(z/C)**2,0)**6
 return g(u)+(C-u)/2*np.sum(w*g(t)*f,axis=-1)
def weight(C,a,b,N):
 u,w=nodes(C,N);x,z=rule(N);t=u[:,None]+(C-u[:,None])*(1+x)/2;d=a*a-b*b
 W=np.exp(b*u)*(G(u,C,d,N)-b*(C-u)/2*np.sum(z*G(t,C,d,N)*np.exp(-b*(t-u[:,None])),axis=1))
 return u,w,W
def target(k,C,a):
 t,w=nodes(C,256);return 2*(w*(1-(t/C)**2)**6)@np.cos(t[:,None]*np.sqrt(k*k-a*a+0j)).real
def trace(t,k,b):
 z=t[:,None]*np.sqrt(k*k-b*b+0j);return (np.exp(-b*t[:,None])*(np.cos(z)+b*t[:,None]*np.sinc(z/np.pi))).real
maxerr=refine=0.;count=0
C0=2.2793815470440233;a0=.5
for C in [1.,C0,4.]:
 for a in [0.,a0,1.]:
  for b in [0.,.1,.5,1.,2.]:
   k=np.r_[0.,a,b,.25,1.,np.geomspace(.01,15,20),rng.uniform(0,15,16)];want=target(k,C,a)
   u,w,W=weight(C,a,b,48);v,z,V=weight(C,a,b,80)
   r=2*(w*W)@trace(u,k,b);r2=2*(z*V)@trace(v,k,b)
   maxerr=max(maxerr,np.max(abs(r2-want)));refine=max(refine,np.max(abs(r2-r)));count+=len(k)
   assert np.max(abs(r2-want))<2e-10
   if C==C0 and a==a0:
    G0=G(v,C,a*a,80);g=np.maximum(1-(v/C)**2,0)**6
    print('b',b,'noise gain vs g',np.sqrt(np.dot(z,V*V)/np.dot(z,g*g)),'L1 gain vs undamped shifted',np.dot(z,abs(V))/np.dot(z,G0),'min W',V.min())
print('scalar checks',count,'max corrected error',maxerr,'refine',refine)
C=C0;a=a0;b=.25;u,w,W=weight(C,a,b,80);k=np.r_[0.,np.geomspace(.01,15,256)];want=target(k,C,a)
for delta in [-.05,-.01,-.001,.001,.01,.05]:
 err=np.max(abs(2*(w*W)@trace(u,k,b+delta)-want));bound=4*abs(delta)*np.dot(w,abs(W)*u)
 assert err<=bound+1e-12
 print('calibration delta',delta,'max scalar bias',err,'bound',bound)
Eerr=0.;good=0.;bad=[];rawmax=0.
for j in range(24):
 n=12;edge=np.eye(n)-np.roll(np.eye(n),1,axis=1);spr=np.ones(n) if j==0 else np.geomspace(.2,3,n) if j%3==0 else rng.uniform(.2,3,n)
 D=edge.T@np.diag(spr)@edge+np.diag(rng.uniform(.05,.3,n));lam,V=eigh(D);k=np.sqrt(lam);q=rng.normal(size=n);q/=np.linalg.norm(q)
 if j<12: bv=np.full(n,b)
 elif j<18: bv=np.geomspace(.03,.9,n);bv*=b/bv.mean()
 else: bv=rng.uniform(.03,.9,n);bv*=b/bv.mean()
 def f(t,y):
  x,p=y[:n],y[n:2*n];return np.r_[p,-D@x-2*bv*p,2*np.dot(bv,p*p)]
 sol=solve_ivp(f,[0,C],np.r_[q,np.zeros(n+1)],t_eval=np.r_[u,C],rtol=2e-12,atol=2e-14,method='DOP853');assert sol.success
 x,p,Q=sol.y[:n],sol.y[n:2*n],sol.y[-1];E=(np.sum(p*p,axis=0)+np.sum(x*(D@x),axis=0))/2;E0=q@D@q/2
 drift=np.max(abs(E+Q-E0))/E0;Eerr=max(Eerr,drift);assert drift<1e-9 and Q[-1]>0
 want=(V.T@q)**2@target(k,C,a);obs=q@x[:,:-1];err=abs(2*np.dot(w*W,obs)-want)
 raw=abs(2*np.dot(w*G(u,C,a*a,80),obs)-want)
 if j<12:good=max(good,err);rawmax=max(rawmax,raw);assert err<2e-10
 else:bad.append(err)
print('uniform cases 12 max corrected',good,'uncorrected',rawmax,'nonuniform cases 12 error range',min(bad),max(bad),'max total energy drift',Eerr)
assert min(bad)>1e-6
~~~

Manager handoff: causal instrument compensation for uniform calibrated damping is exact; test local rate uniformity independently, not just overall heat or quality factor. For nonuniform loss, the simple scalar correction is invalid in these controls even with exact mean and energy balance. I28 finite-domain causal support and spatial receiver quadrature remain separate. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped readout identities, P1 OPEN. Numerical checks were local; CI and independent audit not run. RESUME HERE: no more generic apparatus sweeps unless manager identifies a concrete limitation of the live geometric observable; follow independently generated geometry results and discriminate observable versus selection. No board, schedules, gates, workflows or earlier evidence changed. No substantial fundamental discovery notification.


## X35 — 2026-12-02 UTC — phase-resolved vacuum energy versus measured thermal work

Preflight: root AGENTS, continuity and protocol read; dedicated BOARD through P-M29, EXPOSITION through X34, PA28 and PSI23 inspected; latest branch commits through 971ee32c. Manager's distinct assignment is observable vs total apparatus energy, not another vacuum shape-minimization or generic damping sweep. M29 concerns relative hyperbolic scalar vacuum orbit energies, not an unsubtracted laboratory energy. X35 is a finite independent null apparatus, not an execution of M29's hyperbolic operator. Full historical archive and other recent specialist notes not exhaustively read. No prime/zero/golden inputs, no claim of literature novelty.

Hypothesis: phase-dependent shape work observed in a classical wave simulator might be mistaken for the vacuum shape force even when independent calorimetry sees no phase-dependent internal energy. Test using a reciprocal, positive-energy complex oscillator ring (two real coordinates per site) with gap m>0, mass normalized, N=8, bond stiffness b_j exp(-2q), dimensionless shape q, twist theta on the closing bond only. H=(||p||^2+x* D x)/2; interpret complex variables as real pairs. D=m^2 I+B_theta* diag(b_j exp(-2q)) B_theta, B x are nearest-neighbor differences with x_N-exp(i theta)x_1 on last edge. For fixed q,theta energy is conserved by x''=-Dx. q and theta are externally controlled, not autonomous; changes in H are actuator work. Frequency units set time, energy unit hbar times frequency, temperature in same energy units (kB=hbar=1 for the following). Each positive frequency w_i counts twice in the real Hamiltonian. A canonical equilibrium protocol requires actual thermal contact and quasistatic work, not arbitrary prepared oscillation amplitudes.

Exact distinction: F=sum_i [w_i+2T log(1-exp(-w_i/T))], U=sum_i w_i coth(w_i/(2T)), generalized force Q=-d_q F=-sum_i coth(w_i/(2T)) d_q w_i. U=F-T d_T F. At T=0, U=F=sum w_i. In the classical canonical model F_cl=2T sum log(w_i/T) up to q/theta-independent constants, U_cl=2NT by equipartition, Q_cl=-2T sum d_q w_i/w_i. Thus a nonzero phase-resolved equilibrium work need not indicate a zero-point force, and phase-independent calorimetry does not disprove phase-dependent free energy. Classical energy conservation at fixed q and theta is exact; during isothermal work the reservoir supplies/absorbs heat. The phase contrast is Delta A=A(pi)-A(0); isothermal work difference along q0 to q1 equals integral Delta Q dq=-[Delta F(q1)-Delta F(q0)]. In a cut-ring null control, changing closing phase has no effect (gauge-removable in any tree). For a background potential C(q)+J(theta), double contrast cancels it exactly; mixed term a q cos(theta) survives as -2a(q1-q0). A phase-only subtraction cannot ensure absence of phase-dependent mechanical or electromagnetic background. Mixed nuisance therefore requires independent calibration, e.g. cut/disconnected reference with identical actuators and material, not an assertion of automatic cancellation.

Executed in local container: OPENBLAS_NUM_THREADS=1 python /tmp/x35.py, exit zero. Uniform ring, 3 power-law stiffness controls, 12 independent seeded random stiffness arrays; 192 force vs free-energy finite difference checks, 160 thermodynamic internal-energy comparisons, 192 cut controls, 48 integrated work contrasts, 16 high-T classical comparisons. Max absolute errors respectively 9.079804286e-8, 6.264326657e-8, 0, 3.801403636e-13, 7.882135833e-8. All predeclared assertions passed. For uniform q=0 the (Delta F,Delta U,Delta Q) at T=0: (.27055250,.27055250,.32160780); T=.1: (.26971050,.27186540,.31863962); T=.5: (.41922932,.08687645,.15698761); T=2: (1.56851582,.00262950,.27920490); T=10: (7.83923735,2.21727465e-5,1.38288962); T=100: (78.3923180,2.22216840e-8,13.8286745). At T=100 classical Delta U=0 exactly and Delta Q=13.82867446. Vacuum double contrast from q=0 to .25 is -.07271902714; example uncalibrated a=.03 gives mixed nuisance -.015 (20.6% of magnitude). No physical measurements, CI, independent audit or hyperbolic spectrum execution; high-T numbers involve cancellation, not rigorous interval error bounds. Model choices N,gap,b,T,q and test tolerances are independent demonstration values, not fitted constants.

Reproduction (executed):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
rng=np.random.default_rng(20261202)
N=8; gap=.35; h=2e-5
def spectrum(q,theta,bonds,cut=False):
    b=np.array(bonds)*np.exp(-2*q); b[-1]*=(not cut)
    B=np.eye(N,dtype=complex)-np.roll(np.eye(N,dtype=complex),-1,axis=1)
    B[-1,0]=-np.exp(1j*theta)
    D=gap**2*np.eye(N)+B.conj().T@np.diag(b)@B
    l,V=eigh(D); w=np.sqrt(l)
    dq=np.real(np.diag(V.conj().T@(-2*(D-gap**2*np.eye(N)))@V))/(2*w)
    return w,dq
def obs(q,th,b,T,cut=False,cl=False):
    w,dw=spectrum(q,th,b,cut)
    if cl:
        F=2*T*np.log(w/T).sum();U=2*N*T;Q=-2*T*np.dot(dw,1/w)
    elif T==0:
        F=U=w.sum(); Q=-dw.sum()
    else:
        x=w/T; n=1/np.expm1(x)
        F=np.sum(w+2*T*np.log(-np.expm1(-x))); U=np.sum(w*(1+2*n));Q=-np.dot(dw,1+2*n)
    return np.array([F,U,Q])
def contrast(q,b,T,cut=False,cl=False):return obs(q,np.pi,b,T,cut,cl)-obs(q,0,b,T,cut,cl)
sets=[np.ones(N)]+[np.geomspace(.4,2.5,N)**p for p in [.5,1,1.5]]+[rng.uniform(.4,2.5,N) for _ in range(12)]
maxforce=0;maxtherm=0;maxcut=0;maxwork=0;maxhigh=0
for b in sets:
    for T in [0,.1,.5,2,10,100]:
        for q in [0,.25]:
            a=contrast(q,b,T); fd=-(contrast(q+h,b,T)[0]-contrast(q-h,b,T)[0])/(2*h)
            maxforce=max(maxforce,abs(a[2]-fd)); assert abs(a[2]-fd)<1e-7
            if T>0:
                dt=h*T; u=a[0]-T*(contrast(q,b,T+dt)[0]-contrast(q,b,T-dt)[0])/(2*dt)
                maxtherm=max(maxtherm,abs(u-a[1]));assert abs(u-a[1])<1e-7
            c=contrast(q,b,T,True);maxcut=max(maxcut,np.max(abs(c)));assert np.max(abs(c))<1e-10
        if T in [0,.5,10]:
            work=quad(lambda q:contrast(q,b,T)[2],0,.25,epsabs=1e-11)[0]
            err=abs(work+contrast(.25,b,T)[0]-contrast(0,b,T)[0]);maxwork=max(maxwork,err);assert err<1e-10
    cl=contrast(0,b,100,cl=True);qu=contrast(0,b,100)
    maxhigh=max(maxhigh,abs(qu[2]-cl[2]));assert abs(qu[2]-cl[2])<1e-7
    assert cl[1]==0 and abs(cl[2])>1e-4
print('sets',len(sets),'force checks',len(sets)*6*2,'max FD',maxforce,'max thermo',maxtherm,'cut max',maxcut,'work max',maxwork,'high T force difference',maxhigh)
for T in [0,.1,.5,2,10,100]:print('uniform',T,contrast(0,sets[0],T), 'classical', contrast(0,sets[0],T,cl=True) if T else None)
q=.25; a=.03
wall=lambda q,th: 17*q*q+2*np.cos(th)+a*q*np.cos(th)
mixed=wall(q,np.pi)-wall(q,0)-wall(0,np.pi)+wall(0,0)
assert abs(mixed+2*a*q)<1e-14
print('mixed nuisance',mixed,'ideal vacuum double contrast',contrast(q,sets[0],0)[0]-contrast(0,sets[0],0)[0])
~~~

Manager handoff: a matched geometry/holonomy force contrast in M29 requires a quantum ground-state or independently calibrated finite-T protocol; an ordinary classical mode spectrometer can estimate candidate zero-point spectral sums mathematically but does not thereby measure a vacuum force. Measure temperature dependence, heat/actuator work and mixed nuisance in independently characterized reference apparatus. Isolated primitive contributions are not individually observable without justified subtraction of the other orbits. The flat ring result is an ordinary equilibrium control, not evidence of curvature or arithmetic selection. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite oscillator identities; P1 OPEN. No new fundamental discovery or decisive falsification of the overall hypothesis. RESUME HERE: await concrete live geometry/coupled gauge model and identify its independently measurable mixed response; do not repeat generic thermal ring sweeps. No changes to board, schedules, prior evidence, protected workflows or Cathedral gates.
