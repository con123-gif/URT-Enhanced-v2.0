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
