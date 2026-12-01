# Prime spiral interactions — 2026-12-01, first redirected cycle

Status: exact analytic derivation, independent audit pending; no RH proof, no numerical execution or physical identification claimed. Source: new project BOARD.md (read at branch newtons-cathedral), user correction 1 Dec, AGENTS.md and continuity protocol read. Prior discussion retrieval recovered the logarithmic cone, prior reported spiral spectra without raw receipts, and the proposed golden scale difference D(X)=S(phi^4 X)-phi^4 S(X) with claimed but unverified equivalence. No earlier exact signed p≠q time-window derivation was recovered. The owned file was absent at preflight. No old project files, queues, gates or workflows are changed.

## S1. Exact signed interaction with a frequency-local time window

Let X>=2, sigma real, H>0, tau real, and n=p^k in (X,2X]. Put a_n=Lambda(n)n^(-sigma)>0, u_n=log n, F_X(t)=sum a_n exp(-it u_n), and D_X=sum a_n^2. This is the log-derivative-weighted prime spiral; finite throughout. There cannot be two powers of one prime in this half-open dyadic block, since their ratio is at least 2. Every distinct pair therefore has p≠q. No independence/random phase assumption.

Choose w_H(v)=(2 pi H)^(-1) sinc^2(v/(2H)), sinc(y)=sin(y)/y, sinc(0)=1. Under Fourier convention integral w_H(v) exp(-iv d) dv=(1-H|d|)_+ (from the autocorrelation of a rectangle, or direct Fourier inversion). This nonnegative window integrates to 1. It is not compactly supported in time. Then exactly

E_X(H,tau)=integral_R w_H(t-tau)|F_X(t)|^2 dt
=D_X+2 sum_{m<n} a_m a_n (1-H log(n/m))_+ cos(tau log(n/m)).

This is the actual signed p≠q cross term. For |tau|<=H every supported term has cos(tau log(n/m))>=cos(1)>0. Thus E_X>=D_X and dividing by D_X (when nonzero) cannot create destructive cancellation. Negative terms do occur at other centers: take X=1.5 (the identity extends to X>1), block (1.5,3] consists of 2,3, H=1, tau=pi/log(3/2); then its only off-diagonal contribution is -2 a_2 a_3(1-log(3/2))<0. There is no universal sign without a center restriction.

## S2. Uniform positive-interference obstruction at sigma=1/2

For H>=1, partition the log interval of length log 2 into B=ceil(2 H log 2) equal bins, with endpoint assignments chosen once. Any pair in the same bin has H|u_n-u_m|<=1/2. With |tau|<=H all other pairs are nonnegative. Including the diagonal, the exact formula implies
E_X(H,tau) >= (cos(1)/2) sum_{b=1}^B (sum_{n in b} a_n)^2
>= (cos(1)/(2B)) A_X^2,
where A_X=sum a_n. This is just finite Cauchy-Schwarz; no prime-gap hypothesis.

At sigma=1/2, the unconditional prime number theorem theta(y)~y and partial summation give
sum_{X<p<=2X} (log p)/sqrt(p) ~ 2(sqrt(2)-1)sqrt(X),
sum_{X<p<=2X} (log p)^2/p ~ (log 2) log X.
For the first, integrate u^(-1/2) against dtheta(u); for the second integrate (log u)/u against dtheta(u). Uniform error on [X,2X] is o(X) for theta(u)-u and integration by parts gives relative o(1). The number of higher prime powers n<=2X is O(sqrt(X) log X), by summing (2X)^(1/k) over 2<=k<=log_2(2X); their total A_X contribution is O(log^2 X)=o(sqrt X) and D_X contribution O(log^3 X/sqrt X)=o(1). Thus the same asymptotics hold for the full dyadic prime-power block.

Consequently E_X(H,tau)/D_X >= c X/(H log X), with some absolute c>0, for all sufficiently large X, all H>=1, |tau|<=H. In particular for any H(X)=o(X/log X) with H>=1, the normalized off-diagonal E_X/D_X-1 tends to +infinity uniformly in |tau|<=H. Conversely for H>=2X, distinct integer n>m in the block satisfy log(n/m)>=(n-m)/n>=1/(2X); the triangular kernel is zero. Then E_X=D_X exactly for every tau and sigma.

This demonstrates noncommuting cutoff and window limits and a concrete obstruction to replacing the time-window average by the diagonal prime energy. It is not a statement about all time windows, all centers, analytically continued zeta, or RH. The PNT is unconditional and is the only arithmetic asymptotic input; see https://www.math.gordon.edu/ntic/ntic2023/section-pnt-slice.html (theta equivalence). The estimate is analytic, not a reported simulation.

## S3. Exact signed centering before the square

The same kernel makes the missing cancellation explicit. For sigma=1/2 define the finite signed real measure on I=(log X,log(2X)]:
dnu(u)=sum_{X<n<=2X} Lambda(n)n^(-1/2) delta_{log n}(du) - 1_I(u) e^(u/2) du.
The second term is the PNT continuum, obtained from u=log x in integral_X^(2X) x^(-1/2-it) dx. For any tau,
integral_R w_H(t-tau)|F_X(t)-integral_X^(2X) x^(-1/2-it)dx|^2 dt
= H integral_R | integral_{|u-v|<=1/(2H)} exp(-i tau u) dnu(u) |^2 dv.
Proof: expand the square on the right; the overlap of two intervals of length 1/H centered at u and u' has length (1/H-|u-u'|)_+. Fubini holds for the finite total variation measure and bounded compact overlap; endpoint conventions are immaterial in the outer Lebesgue integral. The phase is exactly exp(-i tau(u-u')). The left uses the same triangular transform as S1.

At tau=0 the inner integral is the local weighted prime-power count minus its continuum mass, clipped to I. This is a signed short-interval residual, not unsigned cone energy. No smallness follows merely from positivity of the square or the global PNT. A quantitative uniform bound on this residual in the necessary X,H,tau range remains unpaid; no implication to RH is claimed for this particular band-limited norm.

## S4. Golden scale filter: exact no-special-constant result (prior candidate resolved for psi)

Recovered conversation proposed a golden scale difference, but S was not unambiguously recovered. For the precisely defined S=psi, prove a general statement, without asserting anything about other prior S. Let lambda>1 be ANY constant (including lambda=phi^4), R(x)=psi(x)-x, D_lambda(x)=psi(lambda x)-lambda psi(x)=R(lambda x)-lambda R(x). Unconditional PNT gives R(y)/y->0. Telescoping forward for integer J:
R(x)=lambda^(-J) R(lambda^J x)-sum_{j=0}^{J-1} lambda^(-j-1) D_lambda(lambda^j x).
If |D_lambda(y)|<=C y^alpha for every y>=x0 with alpha<1, take J->infinity: the first term tends to 0, the sum converges absolutely, and
|R(x)| <= C x^alpha/(lambda-lambda^alpha) for x>=x0.
Conversely |R(x)|<=C x^alpha implies |D_lambda(x)|<= C(lambda^alpha+lambda)x^alpha. Hence power error bounds are equivalent for all fixed lambda>1. Taking alpha=1/2+epsilon with 0<epsilon<1/2 recovers the classical RH-equivalent psi error criterion, NOT a proof. On the formal zero mode x^rho the filter multiplier lambda^rho-lambda cannot vanish for Re rho<1, since |lambda^rho|<lambda. Golden scaling cancels the linear main term but cannot cancel an off-line zero mode, and has no privileged exact status in this family. The earlier numerical residual percentages were not independently retrieved or executed and are not used.

## RESUME HERE

S1–S4 are exact mathematical results under stated assumptions; independent review pending. Signed centering removes the positive-coherence obstruction in form, not in estimate. Single next question: for the signed measure nu in S3, derive a rigorous upper bound with explicit dependence on H and tau by expanding its local short-interval weighted prime residual, keeping prime-pair and continuum cross terms together. Check whether that bound is genuinely stronger than unconditional PNT and what range would connect to G1; do not assume RH or infer it from finite data. No physical connection or golden hierarchy claimed. No edits to any peer file.
