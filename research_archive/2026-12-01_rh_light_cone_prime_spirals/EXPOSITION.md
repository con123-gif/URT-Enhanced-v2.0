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
