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


## Cycle 2 — 2026-12-01: quantitative signed Gram cancellation and a resolution obstruction

Status: analytic derivations, independent audit pending. Preflight read AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), continuity (61459cfddab270c187cf628ed60b84749d290a0c), prior owned S1–S4 (10545d3a3e4e5332518d8ab3dd07d376ea281efc), current manager M2/BOARD.md (809fdef2bc5a986ea7bffa681c156f68173a9b8a), I1/OBLIGATIONS.md (0aaf8b0fcc5c9be232ed42750d742e473c32727b), and peer finite experiment SPIRAL_COMPUTATION.md (30f2f2a8b1547b8b00abb08e452d3144be86259b). M2's Bessel waves are a separate lane; I1 is the actual echo receiver, and the finite peer results are not used as proof. Earlier raw historical receipts remain unrecovered. Only this owned file changed. No old gates/workflows or schedules changed. No native/CI or new numerical execution claim.

### S5. Separate the deterministic continuum subtraction from the signed prime-pair term, with a uniform error

Use S1–S3 at sigma=1/2. Write I=(a,b]=(log X,log(2X)], X>=2; l=1/H in (0,1], tau arbitrary real. Define positive measures alpha=sum_(X<n<=2X) Lambda(n)/sqrt(n) delta_(log n), beta=1_I exp(u/2)du, nu=alpha-beta. Put k_l(d)=(1-|d|/l)_+ cos(tau d), q=sinc²(tau l/2), with sinc(0)=1. Use the real symmetric kernel since these measures are real. Its integral on R is l q, by the triangle's Fourier transform. Let E=Gram(alpha,alpha) from S1, G=Gram(nu,nu) from S3, B=Gram(alpha,beta), C=Gram(beta,beta). Exactly G=E-2B+C. Let eta=eta_X=X^(-1) sup_(X<=x<=2X)|psi(x)-x|. Unconditional PNT gives eta=o(1), uniformly in the dyadic interval.

**Claim (uniform for every H>=1 and every real tau):**
G_X(H,tau)=E_X(H,tau) - (X/H) sinc²(tau/(2H)) + O((X/H)(H^(-1)+eta_X)). (S5)
Absolute implied constants, independent of tau, H and X (using psi(2X)=O(X)). This does not approximate or randomize the prime-pair interaction E.

Proof. For u in I, define P(u)=int_I exp(v/2) k_l(u-v) dv. Extend the integration temporarily to [u-l,u+l]. After factoring exp(u/2), replace exp((v-u)/2) by 1. The absolute error of the integral is O(l²), since |exp(d/2)-1|<=C|d| on [-1,1], |cos|<=1 and the triangular weight <=1. The omitted parts when u lies within distance l of either endpoint cost O(l). Thus
P(u)=exp(u/2)[l q+O(l²+l 1_edge(u))].
The estimate holds even if the edge bands overlap (l>=log 2); the indicator is of their union. All errors are uniform in tau. The edge atom mass in the *unweighted* von Mangoldt measure is O(X(l+eta)): the left band is contained in (X,min(2X,X exp(l))], the right band is (max(X,2X exp(-l)),2X] up to choosing the strict edge convention, and the corresponding psi differences are at most their ordinary lengths plus 2X eta each. At exact distance l the omission is zero, so no endpoint atom needs to be added. Total unweighted mass is psi(2X)-psi(X)=X+O(X eta). Therefore
B=int P d alpha=l q [psi(2X)-psi(X)]+O(l² X+l X(l+eta))
=X l q+O(X l(l+eta)).
Likewise
C=int P d beta=X l q+O(X l²),
since int_I exp(u)du=X and the ordinary length of the two edge bands under exp(u)du is O(X l). Substituting in G=E-2B+C proves S5.

In particular, for ANY sequence H(X)->infinity, uniformly in all tau, the deterministic subtraction is X/H times the explicit sinc² profile, with error o(X/H). This is a joint signed estimate; estimating B and C by unrelated absolute bounds would not give the coefficient or frequency profile. It gives a rigorous continuum calibration for the already executed peer experiment, not an extrapolation of it.

### S6. A two-sided regime distinction; actual unconditional upper bound and atomic lower obstruction

For every H>=1 and real tau,
0<=G_X(H,tau) <= C X H eta_X² [1+sqrt(1/4+tau²)/H]². (S6a)

Proof directly before squaring: in the box identity S3 use any clipped interval J=(c,d] contained in I, of length at most l. Put R0(u)=psi(exp(u))-exp(u), f(u)=exp(-(1/2+i tau)u), z=1/2+i tau. Then int_J exp(-i tau u)dnu(u)=int_(c,d] f(u)dR0(u). Stieltjes integration by parts, with right-continuous R0, gives exactly
f(d)(R0(d)-R0(c))+z int_c^d f(u)(R0(u)-R0(c))du.
This handles clipped endpoint intervals without extending R0 outside I. Each R0 difference is bounded by 2X eta, |f|<=X^(-1/2), so the modulus is <=2 sqrt(X) eta(1+|z|l). The outside integral over window centers in S3 has support of length at most log 2+l<=log 2+1. Multiply the squared bound by H=1/l to prove S6a. The unweighted prime/continuum cancellation has been kept inside the primitive, not bounded as two large independent quantities.

For |tau|<=H, the previous positive-coherence lower E>=c X/H (S2) implies G/E <= C (H eta_X)^2. Hence whenever H eta_X->0 (with H>=1), the continuum subtraction removes asymptotically all of the raw spiral energy, uniformly in |tau|<=H. For example any fixed H works by the ordinary PNT. A quantitative unconditional example from the classical PNT remainder psi(x)-x=O(x exp(-c sqrt(log x))) for some absolute c>0 is H=(log X)^A for any fixed A>=0; an explicit stronger-than-needed published bound is Johnston–Yang, *Some explicit estimates for the error term in the prime number theorem*, arXiv:2204.01980 (abstract: a power of log times exp(-0.8274 sqrt(log x))). No fitted constant is used. S6a is NOT a new PNT estimate; it transfers the classical one into the exact signed spiral energy.

In the opposite direction, for |tau|<=H, S1 gives E>=D_X, hence S5 gives
G_X(H,tau) >= D_X-(X/H)q-O((X/H)(H^(-1)+eta_X)). (S6b)
By S2, D_X~(log 2)log X. If H log X / X -> infinity, this proves G_X/D_X >= 1-o(1) uniformly in |tau|<=H. For H>=2X, there are no surviving distinct-atom pairs (S2); then E=D_X exactly for every tau, giving the sharper two-sided expansion
G_X(H,tau)=D_X-(X/H)q+O((X/H)(H^(-1)+eta_X))
uniformly over ALL real tau. In particular G_X/D_X ->1 in that range. The square of the centered residual cannot go to zero uniformly over resolutions, even if RH holds: a sufficiently narrow log-frequency window isolates actual atomic prime-power energy. This is a mathematical resolution obstruction for this Gram norm only, not a lower bound on the scattering echo tail.

At the intermediate mean-spacing scale H=c X/log X with fixed c>0, |tau|<=H, S5 and S6b give liminf G_X/D_X >= max(0, 1-1/(c log 2)) (using q<=1), independent of prime-pair statistics. No asymptotic for E there is asserted.

### S7. Exact short-interval L² interface (avoids a pointwise PNT requirement)

For a potentially sharper estimate, define the clipped unweighted signed measure m=1_I dR0, M_r(v)=m((v,v+r]), and J_X(r)=int_R |M_r(v)|² dv for 0<=r<=l. These are finite. Use windows with left endpoint v rather than center (translation leaves outer Lebesgue integral unchanged). Stieltjes integration by parts on (v,v+l] gives
int_(v,v+l] f(u)dm(u)=f(v+l)M_l(v)+z int_0^l f(v+r)M_r(v)dr.
Here f is defined on all real u; the nonzero support of M_r lies in a-r<=v<=b, so every f(v+r) multiplying M_r has modulus <=X^(-1/2); the same holds for f(v+l) multiplying M_l. Minkowski's integral inequality now gives the exact upper transfer
sqrt(G_X(H,tau)) <= sqrt(H/X) [sqrt(J_X(l))+|z| int_0^l sqrt(J_X(r))dr]. (S7)
No uniform pointwise prime interval bound is required to apply this inequality, and clipping is explicit. The short-interval J is the square of the signed von Mangoldt minus ordinary-length count at multiplicative interval scale, not unsigned prime density. The extra integral requires estimates down to r=0, not just at r=l. S7 is a candidate input to the shared G1 work, not a claimed implication from this local norm to the echo. In I1 the signed forcing is convolved with h; S6b shows why a proof requiring all local resolutions to have vanishing energy would fail, while S6a shows the broad-resolution cancellation is already classical. Neither result pays the required joint receiver estimate. No new RH equivalence, no physical identification, and no golden-specific effect claimed.

## RESUME HERE — cycle 2 supersedes prior next action

S5 gives a uniform deterministic signed subtraction and S6–S7 quantify its useful and impossible regimes. Request independent audit of S5 endpoints and S7 Stieltjes/Minkowski transfer. The remaining prime-pair term E is not controlled at intermediate resolution. Single next mathematical action: insert a smooth log-window version of S7 into the actual I1 convolution with its signed receiver h, derive the scale-resolved error of that insertion (especially the high-resolution atomic part), and determine whether any part is payable from unconditional short-interval estimates without separately bounding h by the desired RH decay. If the receiver cannot be controlled independently, record the exact obstruction rather than introducing another criterion. Do not duplicate M2's Bessel frequency grouping, the computation lane, or any old translation task.


## Cycle 3 — 2026-12-01: scale-adaptive prime residual insertion with a paid atomic error

Status: exact analytic derivation, independent audit pending. AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, prior owned S1–S7 9d03488b621bdc0cf6fc84fcbd94f5e4dda44e71, manager M2 BOARD 809fdef2bc5a986ea7bffa681c156f68173a9b8a, integration OBLIGATIONS v2 586eeadae509eb834f3b5cdd0c851b4d07623205, LOG_TIME L6 725310e62cf487ae377e5d290b7b3725ae052018, ZERO_EXCLUSION Z4 329db348c1c9ae87e37e0dddceccbb7f9eaa6d62, SCATTERING S2 516b5fc00511ee3507e535e3731a21d30f3c1eed and CONE_ENERGY C2 25fb19da05c2f663ab73dde13131d3d24ea7bcf9 read. I1 and the boundary norm are audited per integration ledger. Prior conversation summaries retained; raw historical spiral receipts still not recovered. No claim of literature novelty or numerical execution. The new delta uses the signed prime forcing in physical log-time cells with varying resolution, not Z4's global Fourier cutoff, L6's commutator expansion, or the other lane's Bessel decomposition.

### S8. Exact receiver norm for signed finite forcing

Extend h by zero at negative time. Use audited |H(it)|²=1/(1+t²), Fourier convention exp(-itu), Plancherel dt/(2pi). For any compactly supported real finite signed measure mu, the convolution h*mu exists in L² and
  ||h*mu||²_2 = (1/2) int int exp(-|u-v|) dmu(u)dmu(v).   (S8a)
Indeed the Fourier transform is H(it) muhat(t), and the elementary inverse transform of (1+t²)^(-1) is exp(-|u|)/2. Fubini is justified by the integrability of the multiplier and finite total variation. The prime-pair, prime-continuum and continuum-continuum terms all retain their signs. If mu=sum_j mu_j in ordered disjoint time shells, the exact energy is
  sum_j ||h*mu_j||²_2 + sum_(j<k) [int exp(u)dmu_j(u)] [int exp(-v)dmu_k(v)].  (S8b)
Thus global cross-shell energy has rank-one factorization; a prefix sum evaluates its cross-shell part in linear time in the number of shells once their two moments are supplied. No O(N) general proof-discovery or local future-norm claim.

If additionally mu(R)=0, let V(u)=mu((−infinity,u]); V is compactly supported and in L², and mu=V' distributionally. Then the same calculation gives the exact identity
  ||h*mu||²_2 = ||V||²_2 - ||h*V||²_2 <= ||V||²_2.       (S8c)
This follows from t²/(1+t²)=1−1/(1+t²). It permits a paid signed small-scale error WITHOUT estimating the receiver h by the target future decay.

### S9. Adaptive box averaging at the actual critical-scale accuracy

Use the audited I1 identity u h(u)=h*dM(u), where
  dM(u)=(1-e^(-u))dR(u)+g(u)du,  dR=d psi(e^u)-e^u du,
  g(u)=e^(-u)(2-1/(1+e^(-u))) for u>=0.
For T>=2 let L=2T, restrict dM to [0,L], and partition that compact interval into disjoint shells I_j=[j,j+1) intersected with [0,L], assigning any last endpoint to the final shell (a singleton shell if L is integer is also allowed). Denote the restrictions by mu_j. All statements below hold for either convention. Define delta_j=exp(-T-j-2), b_delta(v)=delta^(-1) 1_{[-delta/2,delta/2]}(v), and the finite signed averaged forcing
  m_T(v)=sum_j (b_(delta_j)*mu_j)(v).
It is an ordinary compactly supported density, with no random phase model; the box windows average the SIGNED forcing, not the prime atoms alone.

For each j the difference mu_j-b_(delta_j)*mu_j has total mass zero and primitive V_j=P_(delta_j)*mu_j, where P_delta is the primitive of delta_0-b_delta. Explicitly P_delta(v)=-(v+delta/2)/delta for -delta/2<v<0, and P_delta(v)=(delta/2-v)/delta for 0<v<delta/2, zero outside (endpoint values immaterial). Direct integration gives
  ||P_delta||_1=delta/4, ||P_delta||²_2=delta/12.
The atomic part of mu_j consists of weights (1-1/n)Lambda(n) at log n. Distinct integers in a shell have log separation >=exp(-(j+1)), since log(n/m)>=(n-m)/n. Therefore the translates of P_(delta_j) at the actual prime-power atoms have disjoint interiors. Their squared primitive norm is EXACTLY
  (delta_j/12) sum_(log n in I_j) (1-1/n)² Lambda(n)²
  <= C delta_j (j+1)e^j.
The last inequality follows from Lambda(n)<=j+1 and the unconditional Chebyshev/PNT upper bound psi(e^(j+1))<=C e^j. It is not an estimate of prime-pair cancellation. The continuous density of mu_j equals 1-e^u+g(u) restricted to I_j and has squared L² norm <=C e^(2j); Young's inequality gives squared primitive norm <= C delta_j² e^(2j). Keep both parts in V_j, using (a+b)²<=2a²+2b² only for this already small smoothing error:
  ||V_j||²_2 <= C [(j+1)e^(-T)+e^(-2T)].
The supports of the V_j are the shells extended by delta_j/2 at each end; their overlap multiplicity is at most three (including a possible singleton). Thus
  ||sum_j V_j||²_2 <= 3 sum_j ||V_j||²_2 <= C T² e^(-T).
Apply S8c to the *joint* finite measure difference dM|_[0,L]−m_T(v)dv. Causality makes the unsmoothed convolution equal u h(u) on [T,2T], so
  **int_T^(2T) |h(u) − (h*m_T)(u)/u|² du <= C e^(-T).**    (S9)
The constant is independent of T; choices of the resolutions use only the integer-spacing bound and the target error exponent, not data fitting, a hypothesized zero-free strip, or a bound on h's future tail. Although the averaging can leak slightly outside [0,L], S8c applies globally to the difference and pays that leakage as well. Compared with a uniform cell width exp(-3T), the varying widths are much coarser in the early shells and automatically track the shrinking prime-log spacings. This is a direct time-domain alternative to Z4's paid truncation error, not a second independent proof of RH. It proves an approximation at the exact no-epsilon energy rate even though the approximated output itself need not decay at that rate.

### S10. Explicit signed short-interval interface and the remaining obstruction

For each shell let r_j=dR|_(I_j), M_(j,r)(v)=r_j((v,v+r]), J_j(r)=int |M_(j,r)(v)|² dv. These definitions are S7 with an arbitrary unit-length log shell, including its final clipped endpoint. For almost all v,
  delta_j (b_(delta_j)*mu_j)(v+delta_j/2)
   = a(v+delta_j) M_(j,delta_j)(v)
     - int_0^(delta_j) a'(v+r) M_(j,r)(v) dr
     + int_(v,v+delta_j] 1_(I_j)(u) g(u)du,
where a(u)=1-e^(-u). This follows by Stieltjes integration by parts with the clipped measure, valid even if the box straddles a shell edge. Every nonzero M_(j,r) has v+r>=j, so |a|<=1 and |a'|<=e^(-j) at the respective endpoints. Hence
  ||b_(delta_j)*mu_j||_2 <= delta_j^(-1) [sqrt(J_j(delta_j)) + e^(-j) int_0^(delta_j) sqrt(J_j(r))dr] + C e^(-j).
The exact convolution formula retains the signed residual before the receiver. The displayed triangle estimate is only a bound for a single averaged forcing shell; it is not asserted small. At these resolutions atoms are individually resolved. Indeed for the atomic part alone the norm of its box density squared is delta_j^(-1) sum weights², so independent absolute/Young bounds are inappropriate. S9 pays the ERROR of smoothing, not the magnitude of the resolved forcing.

S8 gives an exact global Gram for the averaged density too. But applying its global bound to [T,2T] cannot by itself pay the remaining estimate: for the unsmoothed finite forcing with L>=4, causality implies its global energy is >= int_0^(log 2) |u K(u)|²du>0, a fixed positive constant (n=1 alone there, K(u)~2sqrt(2u)). S9's proof actually gives global squared output error O(T² e^(-T)), so the averaged forcing's global energy is bounded away from zero as well for sufficiently large T. Dividing a global estimate by T² cannot reach exponential decay merely by improving its constant. This is a specific failure of a global-norm shortcut, not a no-go for all receiver methods. On late windows the phase of H, which drops out of S8, must be retained.

For each epsilon>0, the remaining G1 task in this representation is to bound int_T^(2T) |(h*m_T)(u)/u|² du by O_epsilon(exp(-(1-epsilon)T)) with signs and shell interactions intact; then S9 and dyadic summation transfer it to the full tail. This is an explicit finite approximation error estimate, NOT a claim that the remaining inequality has been proved. No new zero criterion, physical gauge law, or golden-ratio hierarchy asserted.

## RESUME HERE — cycle 3
S8 exact global signed cross-shell energy, S9 scale-adaptive time-domain atomic smoothing error, and S10 clipped prime residual interface are ready for independent audit. Request review of endpoint conventions, disjoint primitive supports, shell overlap and the causal truncation. Next single mathematical action: test the L² norm of the actual late-window projection of the averaged forcing against S8b's rank-one cross-shell decomposition, keeping the scattering phase; find a signed estimate for cross-shell leakage or an exact obstruction. Do not repeat Fourier truncation Z4, Bessel grouping M2, or global all-pass lower bounds. G1 remains open; no old project, peer file, protected workflow, physical gate or schedule changed.


## Cycle 4 — 2026-12-01: nonlocal signed pair, endpoint leakage, and the forced resonance cancellation

Status: analytic derivations, independent audit pending; G1 OPEN. Preflight AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, prior S8–S10 8fcffb3976ce3136505401cd759c97c932b81, BOARD M4 21330a0797eaa60a80e82b2f2c7fee6f99485819, SCATTERING S3 a945611a5bb2cf519d01a7e85d72836c35af5e20, LOG_TIME 24ead718da1bb4ae91ca6f51cdc7c9e620b68022, ZERO_EXCLUSION Z6 a0b1ca78af5a5e4e26de6c15ddc682f04a5081d9, AUDIT A3 8e07b34d40dd984a8df160e6c61a469cacec464a, and integration I3 read. Prior summaries retained; raw historical receipts not newly recovered. M4 kernel properties used conditionally on audit, with the endpoint bound proved below directly from its explicit convolution. No old project, peer file, workflow, registry, gate or schedule changes. No numerical or CI execution claimed; no literature novelty asserted.

### S11. Actual nonlocal signed pair: the finite observation interval retains a boundary phase term

Use the audited I1 forcing dM and S8a. Let a=log(3/2), mu_A=dM|_[0,a], mu_B=dM|_[T,T+1] for T>=2. Put F_i=h*mu_i. These are actual disjoint early and distant prime/continuum inputs, not independently randomized phases. All integrals below involve finite signed measures. For t<T, F_B(t)=0 by causality. For L>=T define C_L=int_L^infinity F_A(t)F_B(t)dt (real h). Then

  int_T^L F_A(t)F_B(t)dt = (1/2) A_+ B_- - C_L,       (S11.1)
  A_+=int exp(u)dmu_A(u), B_-=int exp(-v)dmu_B(v).

This follows by the polarized form of S8a, since v>=u everywhere on the pair and there is no cross product before T. At any L>=T, C_L is an actual phase-sensitive double integral with kernel int_L^infinity h(t-u)h(t-v)dt. Fubini follows from the global L² norm of translated h and finite total variation. No factorization of that truncated kernel follows from the full autocorrelation.

The early interval has no prime powers. Writing z=e^u, the signed forcing density with respect to du is c(u)=1-z+2/z-1/(z+1), so

  A_+ = [z-z²/2+2 log z-log(z+1)]_(z=1)^(3/2) >0.

Positivity also follows from c(u)>0 on this interval. The late signed moment is explicitly B_-=int_[T,T+1] exp(-v)(1-exp(-v))dR(v)+int_T^(T+1)exp(-v)g(v)dv. If eta_T=sup_(T-1<=v<=T+1)|R(v)| exp(-v), Stieltjes integration by parts (use R(T-) for a possible endpoint atom) gives |B_-|<=C(eta_T+exp(-2T)). For the endpoint left limit use v approaching T from below in the supremum. Indeed the boundary multiplier is O(exp(-v)) and its derivative is O(exp(-v)); the continuous remainder is O(exp(-2T)). Classical PNT gives eta_T=o(1), and the usual quantitative PNT only pays a subexponential bound in T here, not the required exponent. This estimate is on the actual signed moment; no assumption on prime-pair statistics.

For the energy with division by observation time, set J(x)=int_x^infinity F_A F_B. Absolute continuity and integration by parts give exactly

  int_T^L F_A(t)F_B(t)/t² dt
     = A_+ B_-/(2T²) - J(L)/L² - 2 int_T^L J(x)/x³ dx.       (S11.2)

Thus replacing the finite-window cross term by its rank-one global value would omit two terms. The phase-dependent contributions are necessary; the following section pays an actual portion without presuming that the whole pair is small.

### S12. Paid nonlocal cross interaction with a growing terminal prime block

Let L=2T, T>=2, 1<=r<=exp(T/2), and delta=-log(1-r exp(-L)). Let mu_B be the actual terminal input dM|_(L-delta,L] and let mu_P=dM|_[0,L-delta]. Assign the common endpoint only to mu_P. Put F_B=h*mu_B, F_P=h*mu_P. The late strip corresponds exactly to integers in (exp(L)-r, exp(L)] together with their signed continuous background. Distinct from a moving near-arrival strip, this is ONE fixed block and its cross interaction with ALL earlier times. Causality gives F_B(t)=0 for t<=L-delta (h(0)=0).

For the whole interval [L-delta,L], receiver lags are <=delta<log 2, so h(v)=K(v) and |h(v)|<=C sqrt(v) there. The elementary cusp estimate follows either from K's displayed integral or audited k(e^-v); for K, use |(1-2u)e^-u|<=C and (1-e^-2(v-u))^-1/2<=C(v-u)^-1/2 for v<=log 2. There are at most r+1 actual integers in the strip, each atomic weight <=L, and the signed continuous variation is O(r) by the explicit density in z. Hence TV(mu_B)<=C L(r+1), and delta<=2r exp(-L). Without any bound on h at large positive lag,

  ||F_B||_(L²[T,L]) <= C delta TV(mu_B)
                     <= C L r(r+1) exp(-L).               (S12.1)

Indeed |F_B(t)|<=C sqrt(delta) TV(mu_B) on a set of length delta. In particular ||F_B/t||_(L²[T,L])<=C r(r+1) exp(-2T). I1 and causality give F_P/t+F_B/t=h on [T,L], even at the cutoff atoms by continuity. Use audited ||h||²_2=1/2. Therefore, retaining signs in the exact identity,

  int_T^L |h(t)|²dt - int_T^L |F_P(t)/t|²dt
     = 2 int_T^L F_P(t)F_B(t)/t²dt + int_T^L |F_B(t)/t|²dt,

and

  |2 int_T^L F_P F_B/t²| + int_T^L |F_B/t|²
      <= C r(r+1) exp(-2T) <= C exp(-T).                 (S12.2)

Proof: ||F_P/t||<=||h||+||F_B/t||, then Cauchy–Schwarz. This pays the specific nonlocal cross of the last radius block with the entire past, not just the last block's diagonal energy. No large-delay estimate or RH was assumed; this is a removal of a demonstrably small term only, not an upper bound on the remaining F_P. S9 can be used on the unsmoothed representation without changing this paid accuracy.

### S13. M4 coherent scalar removes an even wider fixed terminal block

Use M4's actual w supported on [0,b], b=log 2, with all derivatives flat at b and ||w^(m)||_infty<=A^(m+1)(m!)². For completeness the derivative estimate follows directly from its convolution of uniforms of lengths l_j=b/(zeta(2) j²): differentiate the first m factors distributionally, leave factor m+1 as a bounded density, then convolve with the remaining probability law. This gives (1/l_(m+1))*prod_(j<=m)(2/l_j), bounded as stated with fixed A; regularity follows from the bounds in all orders. Taylor with integral remainder at b gives, for 0<x<=b and any m>=1,

  |w(b-x)| <= A^(m+1)m! x^m.

Choose m=floor(1/(2Ax)) for sufficiently small x, using m!<=m^m. Then sup_(0<=x<=delta)|w(b-x)|<=C exp(-c/delta) for some fixed c>0. These constants derive from the explicit kernel, not arithmetic fitting.

Now set Y=exp(T), L=T+b, delta=T^(-2) (T sufficiently large), and split dM at L-delta just as in S12. By Chebyshev's upper bound for psi and explicit continuum density, TV(mu_B)<=C exp(L), independently of short-interval estimates. Again F_B vanishes before L-delta, and |F_B|<=C sqrt(delta) TV(mu_B). Therefore the actual scalar U(Y) differs from the scalar formed with F_P(t)/t instead of h(t) by at most

  |int_0^b w(u) F_B(T+u)/(T+u)du|
    <= C exp(L) delta^(3/2) exp(-c/delta)/T
    = O_N(Y^(-N)) for every fixed N>0.                    (S13)

This excises the entire last radius strip (2Y exp(-T^-2),2Y] of width asymptotic to 2Y/(log Y)², including its coherent interaction with all earlier inputs, in the linear M4 test. It is much wider than S12 because the observation weight is flat, not because prime correlations were estimated. This is a distinct time-domain truncation of the same actual feedback, not a new RH criterion. The bounds on the remaining signed earlier contributions are still unpaid.

### S14. Why the early shell cannot be paid independently; explicit cancellation between the early and complementary resonances

For the same real early input mu_A from S11 put M_A(s)=int_0^a exp(-su)c(u)du, entire. We show M_A(s)!=0 for every -1/2<=Re s<=0 (all imaginary parts), so a method that attempts to dispose of this fixed early shell by a separate exponential late-time bound encounters the full off-line-pole obstruction.

Write sigma=Re s and f(u)=exp(-sigma u)c(u). For 1<=z<=3/2, c(u)>=1-3/2+4/3-1/2=1/3>0 and c(u)<=3/2 since c'(u)=-z-2/z+z/(z+1)^2 <= -1-4/3+1/4< -2. Thus f'(u)=exp(-sigma u)(c'(u)-sigma c(u))<0 on [0,a]. If t=Im s>0, integration by parts gives

  t int_0^a f(u)sin(tu)du
    = f(a)(1-cos(ta)) + int_0^a (-f'(u))(1-cos(tu))du >0.

For t<0 take conjugation; for t=0 the real integral is positive. Therefore M_A has no zeros in the stated strip. The argument uses a real signed density of the actual forcing (positive in this interval), not an artificial control input.

By Laplace transformation on Re s>1 and meromorphic continuation, F_A has transform H(s)M_A(s). At a candidate off-line zero rho with Re rho>1/2, s0=rho-1 lies in -1/2<Re s0<0. Audited I1/S1 imply H has a pole there of multiplicity m, and M_A cannot cancel it. A bound int_T^(2T) |F_A(t)/t|²dt=O_epsilon(exp(-(1-epsilon)T)) for every epsilon>0 would imply analyticity of the Laplace transform of F_A throughout Re s>-1/2: apply Cauchy–Schwarz on dyadic time intervals with the extra t factor, choosing epsilon sufficiently small for any compact subset, and sum the exponentially decaying bounds. Hence one cannot assert this separate early-shell estimate independently of excluding off-line zeros. This is an obstruction to the proposed shellwise triangle argument, not a second proof queue or an assertion that the estimate is false. M4's coherent smoothing of the UNDIVIDED F_A also preserves its poles, since W(s) is nonvanishing on this strip and the finite initial correction is entire.

There is an exact signed resonance cancellation with the complementary actual forcing. Let F_C=h*(dM restricted to (a,infinity)), locally causal; its Laplace transform is -H'(s)-H(s)M_A(s) on Re s>1 by I1. This relation continues meromorphically, NOT by treating a divergent Euler sum as convergent at s0. If the pole at s0 is simple and H(s)=c_-1/(s-s0)+analytic, then

  Res_(s0) (H M_A) = c_-1 M_A(s0),
  Res_(s0) (-H' - H M_A) = -c_-1 M_A(s0).

The nonzero simple-pole coefficients cancel exactly between the fixed early continuum and the complementary signed prime/continuum history, leaving the double pole c_-1/(s-s0)^2 of -H'. For multiple zeros, write H=sum_(j=-m)^infty c_j(s-s0)^j; the same coefficient identity holds for the residues (which need not be nonzero), and the leading order m+1 pole of -H' remains. This identifies a real signed interaction that a separated-shell norm destroys. It does NOT cancel the leading growing mode or establish RH, and no independent convergence of a prime spiral at s0 has been asserted.

## RESUME HERE — cycle 4

S11 gives the exact late-window phase term for a fixed early and distant actual forcing pair. S12 pays its terminal-block variant jointly with the entire past at the target exponential energy rate; S13 pays a substantially wider block in M4's actual coherent scalar; S14 shows the separate fixed-early-shell decay estimate cannot be granted from local bounds and derives exact cancellation of the simple-pole coefficients across its complement. Request independent audit of S12 cutoff/TV, S13 Taylor-flat bound and S14 monotone sine argument and transform scope. G1 remains OPEN: the complementary earlier feedback has the leading unresolved resonance. Next single action: use S11's endpoint covariance formula on the remaining middle delay range, attempting cancellation of the residual phase term before norms; if this fails, compute the actual M4 kernel applied to two consecutive nonlocal signed prime shells and isolate their shared coefficient. Do not repeat separate near-arrival estimates, spectral equivalences, global rank-one bounds, or standalone Mertens. No CI/native claim or physical identification.


## Cycle 5 — 2026-12-01: polynomial-size signed prime-shell representation of the actual coherent receiver

Status: analytic derivation, independent audit pending, G1 OPEN. Preflight AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, prior lane 9b727ed12c019df82bf7505d24232656bdf3ef5c, BOARD M4 21330a0797eaa60a80e82b2f2c7fee6f99485819, OBLIGATIONS v4 8c0c5643de728703fae133331daff68475b7fde1, AUDIT A4 63088e46a6b56561c76ed7c4b16211d2198f52cd, LOG_TIME 389a0f2adc617d89e0a4998e72bdba76355c0645, SCATTERING S4 3a5a51403038d9373eb9641bb8c655cf588db374, ARITHMETIC_SPECTRUM A7 142793f09e0f08e9e9afc2c7f72459d921b68d5e, CONE_ENERGY C4 56437d7b52c4df9be6f2c6df3cda4321a658d347 read. Earlier conversation summaries retained; historical raw spiral receipts not recovered. M4 and I1 audited per A4 and A2; no new native/CI or numerical execution claimed. The late-window covariance remainder S11 was not paid by an independent middle-shell norm; proceed with the alternative specifically requested in BOARD M4: use the actual coherent test on consecutive nonlocal signed prime shells. This is a compression in the ORIGINAL PRIME-POWER FORCING time coordinate, not another Bessel/divisor frequency cutoff or smoothing approximation to h. No golden-ratio premise or physical identification.

### S15. Uniform high-order regularity of the actual coherent response as a function of input time

Put b=log 2, T>=2, L=T+b, and let w be the audited M4 probability density supported on [0,b], flat at both ends with ||w^(m)||_infty <= A^(m+1)(m!)^2 for a fixed A. Set g_T(t)=w(t-T)/t on [T,L] and zero elsewhere. Extend the real h by zero to negative arguments. Define the response to one unit of signed input at u by
  Q_T(u)=int_R h(t-u) g_T(t) dt.
Use audited ||h||_2^2=1/2 and I1, t h(t)=h*dM(t), with
  dM=(1-exp(-u))dR+g(u)du, R(u)=psi(exp(u))-exp(u),
  g(u)=exp(-u)(2-1/(1+exp(-u))).
The actual coherent scalar is exactly
  U(exp T)=int_(0,L] Q_T(u)dM(u).                           (S15.1)
There is no atom at u=0. Fubini is justified on the finite forcing horizon by Cauchy-Schwarz in t and finite total variation; causality removes inputs beyond L. Crucially the kernel Q_T contains the phase of the actual h, not its modulus or an artificial covariance.

Leibniz, the denominator derivative bound j!/T^(j+1), and w's flat endpoints give ||g_T^(m)||_2 <= C B^m(m!)^2/T for fixed B,C independent of T,m: each Leibniz summand contains binom(m,j) j! ((m-j)!)^2 <= (m!)^2, and the geometric constants and m+1 terms are absorbed in B. Since Q_T(u)=int h(v)g_T(v+u)dv, differentiation of translations in L² gives
  sup_(u in R)|Q_T^(m)(u)| <= C B^m(m!)^2/T.               (S15.2)
This requires no pointwise bound or derivative on h at large positive lag and uses no RH-scale assumption. It is regularity in the input coordinate of the existing coherent receiver, not an additional filter.

### S16. Shared coefficients for two actual consecutive nonlocal prime shells

For any c in R and 0<r<=1, consider the adjacent halves (c-r,c] and (c,c+r]. A genuinely middle pair is c=floor(T/2)+1, r=1, for large T: these are consecutive unit logarithmic prime shells, not near-arrival atoms. The real even periodic function F(theta)=Q_T(c+r cos(theta)) obeys
  ||F^(m)||_infty <= C D^m (m!)^2/T
uniformly in c,r,T. Proof for m>=1 by the finite composite-derivative formula: after division by m!, the order-l term has F_outer^(l)/l! times a sum of products of l derivatives of r cos(theta), each divided by its derivative factorial, over positive indices summing to m. Each product has modulus <=1 and there are binom(m-1,l-1) compositions. Apply S15.2 to bound the resulting sum by (C/T) sum_(l=1)^m B^l l! binom(m-1,l-1) <= (C/T) D^m m!. The m=0 case is S15.2. No analyticity of the Gevrey function is assumed.

Integrating the Fourier coefficient by parts m times gives |hat F(k)| <= (C/T) D^m (m!)^2 |k|^(-m) for k!=0, with no endpoints by periodicity. Taking m=floor(sqrt(|k|/(4D))) for large |k| yields |hat F(k)| <= (C/T) exp(-d sqrt(|k|)), d>0; bounded k handled with m=0. Hence the Fourier series converges absolutely uniformly to F (e.g. uniqueness via Fejer means). Set alpha_0=hat F(0), alpha_k=2hat F(k) for k>=1, real by evenness. With Chebyshev polynomial C_k(x)=cos(k arccos x),
  P_(c,r,N)(u)=sum_(k=0)^N alpha_k C_k((u-c)/r)
approximates the same Q_T on the ENTIRE pair:
  sup_(|u-c|<=r)|Q_T(u)-P_(c,r,N)(u)| <= (C/T) exp(-d1 sqrt N),  (S16.1)
where d1>0 is fixed, since the tail sum of exp(-d sqrt k) is bounded by C exp(-d1 sqrt N) for d1<d.

Define the two actual signed moments
  J_k^- = int_(c-r,c] C_k((c-u)/r) dM(u),
  J_k^+ = int_(c,c+r] C_k((u-c)/r) dM(u).
Every moment contains BOTH the prime-power atoms (1-1/n)Lambda(n) at log n and the explicit continuum; no random phases. Then by C_k(-x)=(-1)^k C_k(x), the complete coherent contribution of the pair is
  int_(c-r,c+r] Q_T dM
    = sum_(k=0)^N alpha_k [J_k^+ + (-1)^k J_k^-] + error,
  |error| <= (C/T) exp(-d1 sqrt N) TV(dM|_(c-r,c+r]).      (S16.2)
This is the same coefficient for both shells, with exact alternating parity for the reflected half. In particular the even reflected components combine by addition and odd components by subtraction before ANY norm. No equality of those arithmetic moments is assumed. The constant coefficient multiplies the joint signed mass, not two separately estimated masses.

There is an additional exact cancellation at the common boundary. For q=C_k((u-c)/r), a(u)=1-exp(-u), use Stieltjes integration by parts on (c-r,c] and (c,c+r], with the atom at c assigned to the left. Each interval contributes [q a R] at its endpoints minus int R(q a)' du plus int q g du. The two shared terms +q(c)a(c)R(c) and -q(c)a(c)R(c) cancel exactly, for every k, including even k where q(c) is nonzero. Therefore J_k^+ + (-1)^k J_k^- equals
  [q(u)a(u)R(u)]_(c-r)^(c+r)
     - int_(c-r)^(c+r) R(u)(q a)'(u)du
     + int_(c-r)^(c+r) q(u)g(u)du.                        (S16.3)
No endpoint atom is lost, and no uncontrolled internal boundary value remains. This is an actual signed cancellation of an artificial interface in the prime forcing, not the claim that prime remainders or the joint moments themselves vanish.

### S17. All signed forcing at polynomial-size moment resolution, with the late scalar and its interference preserved

Partition (0,L] into consecutive length-two intervals (final clipped interval of length <=2), each split at its midpoint, using half-open right-closed endpoints consistently. For any prescribed fixed A0>0 choose N=ceil(((A0+3)T/d1)^2), increasing the fixed coefficient if needed for small T. The degree is chosen from the analytic regularity bound, not fitted to primes or zeros. Chebyshev's elementary psi(x)<=C x and the explicit continuum give TV(dM|_(0,L])<=C exp(L). Summing S16.1 BEFORE taking any absolute values of the retained moments yields
  U(exp T)=sum_(pairs i) sum_(k=0)^N alpha_(i,k)
                [J_(i,k)^+ + (-1)^k J_(i,k)^-]
                 + O_A0(exp(-A0 T)).                     (S17.1)
Indeed the total error is <= (C/T) exp(-d1 sqrt N) exp(T+b). There are O(T) pairs and O_A0(T^2) coefficients per pair, thus O_A0(T^3) signed moment coordinates (as opposed to the exponentially many individual prime atoms in the original horizon). The count is a representation dimension, NOT an O(T^3) algorithm to compute the arithmetic moments or the response coefficients; those can still be hard. No raw numeric evaluation of these coefficients is claimed. The exact kernel Q_T depends on h, which is known through its actual totient kernel, not presumed small.

More generally replace ANY subset of pairs by their shared polynomial while leaving the complement exact. The same absolute error bound applies uniformly, since the total variation of the replaced subset is <= that of the full horizon. Although a middle-pair contribution and its complement can separately be large, the complete scalar is bounded unconditionally by |U(exp T)|<=||w||_2||h||_2 (Cauchy-Schwarz in the observation variable). Therefore the replacement changes the squared COMPLETE coherent scalar by O_A0(exp(-A0 T)) as well, including all cross terms with the unreplaced inputs. This is a phase-preserving finite representation of the actual middle-delay interference for the M4 test, not a bound for the unsmoothed late-window energy in S11 or L30.

G1 is still OPEN. S17.1 pays the discarded high-order dependence on the positions of the input atoms within each pair, but no estimate of the joint retained signed moments at RH scale has been proved. In particular the k=0 coefficient retains the signed total prime mass and the paired Chebyshev coefficients themselves contain the actual receiver phase. The polynomial dimension alone cannot imply that their sum is small. This is distinct from M4's fast Bessel waves (divisor/radius coordinate), I3's spatial L² band, S9/L7's very fine averaging of the input, and S12/S13's terminal strip removal. No existing proof obligation retired.

## RESUME HERE — cycle 5
Request independent audit of S15–17: translation differentiation in L², composite Gevrey constants, parity and endpoint convention in S16.3, cutoff-uniform error and scalar-versus-energy scope. Next single action: estimate the retained joint Chebyshev moments for a genuinely middle pair together with the actual Q_T coefficients, prioritizing cancellation of the lowest moments across adjacent pairs via S16.3; do not treat a separate PNT remainder estimate as RH-scale closure. If the moment representation only repackages the same unknown cancellation, record that precisely and return to the joint phase estimate, not another equivalent RH criterion. Previous work, peer files, schedules, protected workflows and physical gates unchanged.


## Cycle 6 — 2026-12-01: a noncancelling matched resonance in the lowest middle-pair moment

Status: analytic conditional structural obstruction; independent audit pending; G1 OPEN. Preflight AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M6 c190ec7e47a7d2b5481922c7a2851c461ff27630, OBLIGATIONS v5 1eb5926854dd220a267d2494ddd0665157ac3933, AUDIT A5 d4a483ac6aed3f5b6c99b9a89555f22adcd019a7, prior SPIRAL_INTERACTIONS 977d39e7e6f6fb3d4512d2588308c226fcbf7e66, ARITHMETIC_SPECTRUM 7a23aaa109ad885d45e85da83ca59b4a6df15b84, CRITICAL_THRESHOLD f4838eda0321d728847e75c886a9c533cbb932be and ZERO_EXCLUSION 05058486bbe5b010e3e60c34a8f8003a844ebb31 checked for overlap. This addresses M6's specific lowest-Chebyshev-moment middle-pair sign question, not another representation of the entire scalar. Historical raw spiral tests not retrieved. No numerical/native/CI execution claimed.

### S18. Exact extraction of the matched component of the actual feedback

Use audited I1, t h(t)=(h*dM)(t), with Laplace transforms H(s)=xi(s)/[(s+1)xi(s+1)] and M(s)=-H'(s)/H(s) in Re s>1, followed by meromorphic continuation. Fix any nontrivial zero rho=beta+i gamma of multiplicity m>=1, lambda=rho-1, so -1<Re lambda<0. In particular the argument applies conditionally to an off-line zero with beta>1/2; it does not assume existence of one. H has a pole of order m at lambda because the numerator is nonzero there. Write its principal part sum_(j=1)^m c_(-j)/(s-lambda)^j, c_(-m)!=0. M has principal part m/(s-lambda), from logarithmic differentiation. Define causal complex functions and measure
  h_lambda(v)=1_(v>=0) exp(lambda v) sum_(j=1)^m c_(-j) v^(j-1)/(j-1)!,
  dM_lambda(u)=m 1_(u>=0) exp(lambda u) du.
These are exact algebraic subtractions from the actual h and dM; the two residual transforms are analytic in a neighborhood of lambda. They are not an approximation to the actual time-domain input, not a zero expansion requiring convergence, and not a claim that h_lambda dominates other poles. Linearity gives an exact four-term decomposition of h*dM into matched, two mixed, and residual-residual terms. At lambda the matched term has pole order m+1 and principal leading coefficient m c_(-m), the mixed terms have order at most m and 1 respectively, and the residual-residual term is analytic. This follows from multiplication of the transforms on Re s>1, not by evaluating a divergent prime series at lambda. In real-valued calculations one may add the conjugate component and its conjugate-matched term; mixed conjugate terms remain in the complementary decomposition. No assertion of pointwise dominance or fixed sign for real oscillations follows.

### S19. The lowest Chebyshev mode of consecutive middle pairs has a nonzero shared phase

Use exactly S15's w on [0,b], b=log 2, W(s)=int_0^b w(v)exp(sv)dv (nonzero for Re s<0 by audited M4), and the actual denominator T+v. Fix 0<theta<1/2, e.g. theta=1/4. From the length-two pair partition take all full pairs (c_i-1,c_i+1] contained in [theta T,(1-theta)T], with c_i spaced by 2. This is a truly nonlocal middle sector: both input time and receiver delay grow linearly with T. Apply S16's Chebyshev projection separately to the bilinear matched component (h_lambda,dM_lambda) of the actual feedback. For a simple pole, the kth coefficient of the matched receiver is exactly
  alpha_(i,0)^lambda = c_(-1) exp(lambda(T-c_i)) I_0(lambda) B_T(lambda),
  alpha_(i,k)^lambda = 2 c_(-1) exp(lambda(T-c_i)) (-1)^k I_k(lambda) B_T(lambda), k>=1,
  B_T(lambda)=int_0^b w(v)exp(lambda v)/(T+v)dv,
  I_k(lambda)= (1/pi) int_0^pi exp(lambda cos a) cos(ka) da.
Indeed t-u>=theta T throughout this sector, so causality imposes no additional cutoff. The joint arithmetic moment of the extracted forcing is
  J_(i,k)^lambda = exp(lambda c_i) int_-1^1 C_k(x) exp(lambda x)dx
for m=1 (multiply by m for a multiple pole). The factors exp(-lambda c_i) and exp(lambda c_i) cancel exactly. In particular for m=1
  alpha_(i,0)^lambda J_(i,0)^lambda =
    2 c_(-1) exp(lambda T) B_T(lambda) I_0(lambda) sinh(lambda)/lambda.    (S19.1)
Every middle pair, including consecutive pairs, contributes exactly the SAME complex number to this lowest matched channel. It is not alternating with the pair number. The odd reflected moment within each pair is retained: e.g. the k=1 transfer is -4 I_1(lambda)(lambda cosh(lambda)-sinh(lambda))/lambda^2 times c_(-1) exp(lambda T) B_T(lambda). Summing all k reproduces the exact integral of exp(-lambda x)exp(lambda x)=1 on [-1,1], i.e. the full matched contribution 2 c_(-1) exp(lambda T) B_T(lambda) per pair. Absolute uniform convergence of the Chebyshev expansion follows here directly from analyticity or S16. No estimate on the actual residual moments is used.

The transfer multiplier P(lambda)=I_0(lambda)sinh(lambda)/lambda is nonzero for Re lambda<0. The sinh factor has zeros only at nonzero imaginary multiples of pi. For I_0, let y(r)=I_0(lambda r), 0<=r<=1. Its power series sum_(k>=0)(lambda^2 r^2/4)^k/(k!)^2 follows from its integral by integrating cos^(2k); hence (r y')'=lambda^2 r y, y(0)=1, y'(0)=0. If y(1)=0, multiply by conj(y), integrate by parts, and obtain lambda^2 int_0^1 r|y|^2 dr=-int_0^1 r|y'|^2 dr<0. Strictness follows from the incompatible boundary values of a constant. Thus lambda is purely imaginary, a contradiction. This verifies nonvanishing without a hypothesis about Bessel zeros. Also B_T(lambda)=W(lambda)/T+O_lambda(T^-2) and W(lambda)!=0, so the product in S19.1 is nonzero for all sufficiently large T.

### S20. Multiple poles and the quantitative middle-sector fraction

Write C=c_(-m)/(m-1)!. Uniformly for middle pairs, bounded v in [0,b], x in [-1,1],
  h_lambda(T+v-c_i-x)
   = C exp(lambda(T+v-c_i-x)) (T-c_i)^(m-1)
      + O_lambda,m(exp(Re lambda (T-c_i)) T^(m-2)).
For m=1 the error is zero. This is just the expansion of the finite Laurent polynomial, not a pointwise bound for h. With the actual denominator, the constant Chebyshev coefficient and forcing moment yield
  alpha_(i,0)^lambda J_(i,0)^lambda
   = 2m C W(lambda) P(lambda) exp(lambda T) (T-c_i)^(m-1)/T
      + O_lambda,m,theta(exp(Re lambda T) T^(m-3)).
Summation over the middle centers by a Riemann sum of the fixed polynomial (error O(T^(m-1)) for the unnormalized sum, including at most two missing boundary pairs) gives
  sum_i alpha_(i,0)^lambda J_(i,0)^lambda
   = C W(lambda) P(lambda) [(1-theta)^m-theta^m]
       T^(m-1) exp(lambda T)
       + O_lambda,m,theta(exp(Re lambda T) T^(m-2)).          (S20.1)
Here the factor 2 from the pair length and m from M's residue are both essential; integral_theta^(1-theta) (1-y)^(m-1)dy=((1-theta)^m-theta^m)/m. Integrating the actual matched receiver against dM_lambda on those same full pairs without projection gives S20.1 with P(lambda) replaced by 1, by the identical polynomial estimate or direct integration of the matched convolution. For m=1, theta=1/4, the full middle sector carries one-half of the leading matched scalar coefficient; its constant channel carries P(lambda)/2, a nonzero complex multiple. For m>1 the stated fraction remains strictly positive. No separate lower bound for the ACTUAL scalar on the middle interval follows, since these are extracted bilinear components and the mixed terms on a truncated sector may interfere. The global double/higher pole of -H' is already known; the new delta is its explicit middle-pair, lowest-mode transfer with no cancellation across adjacent pair centers, plus a nonvanishing proof.

This supplies the specific sign/phase obstruction requested by M6. Parity and boundary cancellations in S16.3 do not automatically suppress the lowest matched resonance, even after grouping a macroscopic family of consecutive middle pairs. If beta>1/2, the extracted complex coefficient in (S20.1) has magnitude asymptotic to a positive constant times T^(m-1)exp((beta-1)T); the real conjugate pair oscillates with this envelope. One cannot assert the individual matched channel is O_epsilon(exp((-1/2+epsilon)T)) for epsilon<beta-1/2. But the extracted forcing is not a separately observable prime subset and its pole was used conditionally: this is neither an off-line zero existence result nor a proof of RH. In particular it does not license claiming that the actual low Chebyshev coefficients fail to cancel. No golden frequency assumption or physical identification.

## RESUME HERE — cycle 6
G1 OPEN. Request independent audit of S18–20 (logarithmic derivative residue, exact bilinear subtraction, nonvanishing of I_0, middle-pair summation with multiplicities and denominator). The specific middle-pair parity-only approach has an explicit conditional resonance obstruction; do not spend further cycles on Chebyshev truncation alone. Next single action: use the actual signed prime measure in the complementary mixed middle-sector terms, retaining both receiver and forcing simultaneously, to test whether the M6 half-time transport matches their leading phase before norms; distinguish a conditional pole calculation from an unconditional arithmetic estimate. No old research, peer files, schedules, workflows or physical gates changed.


## Physics PSI2 — 2026-12-01 21 UTC: actual local cubic wave overlap in independently quantized log trap

Status: OPEN physical identification; executed finite model diagnostic, not experiment in matter or RH result. Manager handoff for P1. Read AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL.md 61459cfddab270c187cf628ed60b84749d290a0c, BOARD P-M2/P-M3 blob 8fea21a49a7ce8627f8ee3a878fa49dfd37a602b, previous owned arithmetic S20 blob 254efb9fb6cdfb9ad74929c248ee520b61f9c001. Previous physical receipt is in separate owned SPIRAL_PHYSICS_QUANTUM_GRAPH_2026-12-01.md blob a9a1e336b044abb823819599a7b4120d8dc8516e, commit e89f7a0e7f67c19da645f7d0b978d472354501bb, not missing as suggested by BOARD P-M3. That graph result concerns raw orbit density vs unitary energy threshold, not trap overlaps. Prior records preserved. Manager's latest specific overlap assignment supersedes the graph delay extension for this run. No old Cathedral queue/gates/workflows touched; historical raw spiral experiments not recovered.

### Physical model and measurement

Use PM2's independently specified dimensionless half-line Schrödinger operator L=-1/2 d²/dx² + (1/2)log(1+x²), x>0 with Dirichlet wall at 0, scale x=X/l0, energy E0=hbar²/(m l0²), time tau=t E0/hbar. Denote real unit-L² eigenfunctions f_j and energies E_j. The field psi=sum z_j f_j, in the finite retained modes 2..64, is dimensionless after scaling the field amplitude by the square root of l0. Candidate autonomous Hamiltonian is H=sum w_j |z_j|² + g integral (conj(psi) psi² + psi conj(psi)²) dx + b integral |psi|⁴ dx with b>0 (stabilizing term, can be O(g²) for weak cubic test). Canonical dynamics i dz_j/dtau=partial H/partial conj(z_j), exactly conservative H, but not globally U(1) invariant and not particle-number conserving. This is a model of local three-wave reaction, not standard number-conserving single-species Schrödinger matter; physical realization would require a nonlinear medium with that reaction and calibrated offset. Actual uniform cubic overlap G_abc=integral f_a f_b f_c dx; in physical normalized eigenfunctions the same integral is l0^(-1/2) G_abc. No arithmetic coupling weights or fitted constants. The global frequency reference changes detuning because the reaction is not number-conserving, so it is a distinct physical parameter, not gauge.

In interaction picture the sum-frequency monomial sources mode c with phase exp[-i(w_a+w_b-w_c)tau]. For an isolated weak pump pair the leading target amplitude is -i g (2-delta_ab) G_abc z_a(0)z_b(0) integral_0^tau exp[-i Delta t]dt. Thus normalized single-channel squared response, dividing by g² tau² (2-delta_ab)² |z_a z_b|², is exactly the first-order coefficient Z=|G|² sinc²(tau Delta/2), sinc unnormalized. This is a linear-response coefficient per channel, not a full nonlinear evolution, no assertion other channels vanish; difference-frequency, simultaneous pumps, phase interference, backreaction and quartic effects not included. The fixed tau=4N=256 follows PM2's resolution convention. In SI units t=256 hbar/E0. G normalization is explicitly chosen to remove repeated-index combinatorial factor, and not an absolute conversion probability. A physical experiment could measure weak sum-frequency response versus pump indices and detuning at calibrated reaction offset, with identical pump amplitudes and small g*tau to isolate this coefficient.

Compare ground-transition reference w=E-E1 and Weyl reference w=E-log(sqrt(2pi)) fixed by PM2's asymptotic phase-volume constant. The latter requires external/constitutive reaction frequency calibration independent of arithmetic. No optimizing offset. Arithmetic labels only used after eigenproblem: factor triads 2<=a<=b<c<=64 with ab=c. For each factor triad choose nearest absolute detuning nonfactor at same output c, preferring same repeated-index status if available; and one seeded uniformly random nonfactor from that eligible set. Controls not always close detuning matches, explicitly measure their mismatch. For every output c=4..64 compute max Z over ALL input pairs, not only factors. AUC is fraction of composite/prime output pairs with larger composite maximum (ties half). Compare harmonic half-line trap with exact Hermite eigenfunctions and exact frequencies (no finite-difference detuning artifact), plus sorted random uniform scale samples mapped to logs using the SAME log-trap overlaps as a nonlocal spectral null. No zeta or golden input.

### Executed receipts

Local CPU, OPENBLAS_NUM_THREADS=1, Python NumPy/SciPy, two commands exited 0: python -u /tmp/spiral_overlap.py and python -u /tmp/spiral_overlap_controls.py. Below is the combined reproducible core with the initial finite-difference harmonic runs omitted in favor of exact analytic harmonic energies and functions. Initial finite-difference harmonic energies were too inaccurate relative to the line width, so their response scores are not used. This is backtracking from a numerical obstruction, not cherry-picking the reference. No CI run or rigorous continuum enclosure claimed.

```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import eval_hermite,gammaln
from itertools import combinations_with_replacement
from math import pi
N=64; tau=4*N; rngseed=20261201

def eigen(kind,h,L):
    x=np.arange(1,round(L/h))*h
    V=.5*np.log1p(x*x) if kind=='log' else .5*x*x
    E,Q=eigh_tridiagonal(1/h**2+V,np.full(len(x)-1,-.5/h**2),select='i',select_range=(0,N-1))
    Q*=np.where(Q[np.argmax(abs(Q),axis=0),np.arange(N)]<0,-1.,1.)
    assert np.max(abs(Q.T@Q-np.eye(N)))<1e-9
    return E,Q

def analyze(E,Q,h,ref):
    w=E-(E[0] if ref=='ground' else .5*np.log(2*pi))
    rng=np.random.default_rng(rngseed)
    F=[]; C=[]; R=[]; cache={}
    def rec(a,b,c):
        key=(a,b,c)
        if key not in cache:
            cache[key]=abs(np.dot(Q[:,a-1]*Q[:,b-1],Q[:,c-1]))/np.sqrt(h)
        G=cache[key]; d=abs(w[a-1]+w[b-1]-w[c-1]); S=np.sinc(tau*d/(2*pi))**2
        return (d,G,G*G*S)
    for c in range(4,N+1):
        pairs=np.array(list(combinations_with_replacement(range(2,c),2)))
        fac=pairs[:,0]*pairs[:,1]==c
        a,b=pairs.T; delta=abs(w[a-1]+w[b-1]-w[c-1])
        if not fac.any(): continue
        non=np.flatnonzero(~fac)
        for i in np.flatnonzero(fac):
            eligible=non[(pairs[non,0]==pairs[non,1])==(pairs[i,0]==pairs[i,1])]
            if not len(eligible):eligible=non
            j=eligible[np.argmin(abs(delta[eligible]-delta[i]))]
            k=rng.choice(eligible)
            F.append(rec(*pairs[i],c)); C.append(rec(*pairs[j],c)); R.append(rec(*pairs[k],c))
    F,C,R=map(np.array,(F,C,R))
    print(ref,'count',len(F),'median columns absdet,G,weighted',*[np.median(a,axis=0).tolist() for a in (F,C,R)])
    print('paired win G,weighted',np.mean(F[:,1:]>C[:,1:],axis=0),'random',np.mean(F[:,1:]>R[:,1:],axis=0),'median det match difference',np.median(abs(F[:,0]-C[:,0])))
    print('mean weighted',*[np.mean(a[:,2]) for a in (F,C,R)])
    scores=[]; winner=[]; bestfactor=[]
    for c in range(4,N+1):
        pairs=np.array(list(combinations_with_replacement(range(2,c),2)))
        a,b=pairs.T; f=a*b==c; d=w[a-1]+w[b-1]-w[c-1]
        q=Q[:,:c-1]; M=q.T@(q*Q[:,c-1,None])/np.sqrt(h)
        g=abs(M[a-1,b-1]); z=g*g*np.sinc(tau*d/(2*pi))**2
        j=np.argmax(z); scores.append(z[j]); winner.append(bool(f[j]));bestfactor.append(max(z[f]) if f.any() else np.nan)
    score=np.array(scores); winner=np.array(winner); bestfactor=np.array(bestfactor); comp=~np.isnan(bestfactor)
    print('full c4..N primes/composites',sum(~comp),sum(comp),'median max strength',np.median(score[~comp]),np.median(score[comp]),'factor winner fraction composites',np.mean(winner[comp]),'median factor/best',np.median(bestfactor[comp]/score[comp]))
    diff=score[comp,None]-score[None,~comp]; print('AUC',np.mean(diff>0)+.5*np.mean(diff==0))
    return F,C,R,score

for kind,h,L in [('log',.05,300),('log',.025,300),('log',.0125,300),('log',.025,400)]:
    E,Q=eigen(kind,h,L);print('grid',kind,h,L,'E1,last',E[0],E[-1])
    for ref in ['ground','weyl']: analyze(E,Q,h,ref)

def harmonic_exact(h):
    x=np.arange(1,round(24/h))*h
    n=np.arange(1,N+1); m=2*n-1
    Q=np.column_stack([np.exp(-x*x/2-.5*(k*np.log(2)+gammaln(k+1)+.5*np.log(pi)))*eval_hermite(k,x)*np.sqrt(2*h) for k in m])
    assert np.max(abs(Q.T@Q-np.eye(N)))<1e-10
    return 2*n-.5,Q

for h in [.025,.0125]:
    print('exact harmonic',h); analyze(*harmonic_exact(h),h,'ground')
h=.025; E,Q=eigen('log',h,300); rng=np.random.default_rng(rngseed)
W=np.log(np.sort(rng.uniform(1,N,(32,N)),axis=1));W-=W[:,[0]]
S=[]; C=[]
for c in range(4,N+1):
    a,b=np.array(list(combinations_with_replacement(range(2,c),2))).T
    q=Q[:,:c-1]; G=(q.T@(q*Q[:,c-1,None])/np.sqrt(h))[a-1,b-1]**2
    d=W[:,a-1]+W[:,b-1]-W[:,[c-1]]; z=G[None,:]*np.sinc(tau*d/(2*pi))**2
    S.append(z.max(axis=1)); C.append(np.any(a*b==c))
S=np.array(S).T; C=np.array(C); diff=S[:,C,None]-S[:,None,~C]; auc=np.mean(diff>0,axis=(1,2))+.5*np.mean(diff==0,axis=(1,2))
print('random frequency control AUC mean,sd,min,max',auc.mean(),auc.std(ddof=1),auc.min(),auc.max())
```

Measured all 80 factor pairs, 16 prime/45 composite outputs in 4..64. Fine log h=.0125 L=300 E1=.9770154844778797 E64=5.076351842964382. All discrete eigenvectors orthonormal to asserted tolerance. The normalization in code converts Euclidean Q to f=Q/sqrt(h); overlap quadrature h sum f_a f_b f_c = sum Q_a Q_b Q_c /sqrt(h).

| reference | factor median |G| | nonfactor nearest median |G| | factor median Z | nearest median Z | random median Z |
|---|---:|---:|---:|---:|---:|
| ground | .00488085 | .00305813 | 1.78915e-7 | 5.95943e-8 | 3.82846e-10 |
| Weyl | .00488085 | .00669314 | 1.68329e-5 | 6.27503e-7 | 3.22235e-10 |
| exact harmonic, ground | .00968411 | .01087072 | 1.32277e-12 | 1.74861e-12 | 2.59996e-11 |

(In Markdown above vertical bars in the G heading mean absolute value, not extra data columns.)
Ground/Weyl factor median detuning .06091991/.00795293; nearest nonfactor .06082267/.03116874; median absolute mismatch of paired detunings .00554705/.02394267 respectively. Factor overlap strictly exceeds paired control for .5125/.4875 of comparisons, and exceeds random pair overlap for .35 in both. Weighted paired wins .575/.7625; random .8375/.975. The Weyl matched-control detunings are substantially worse, so its weighted advantage does NOT show an arithmetic-specific matrix element. Mean weighted F/C/R ground=8.04675e-6/4.43119e-7/1.48421e-8, Weyl=6.43966e-5/1.93628e-6/3.18109e-8. Note skew between means and medians.

| model/reference | median max Z prime | median max Z composite | fraction composite outputs won by factor | median best factor / max Z | AUC |
|---|---:|---:|---:|---:|---:|
| log ground fine | 1.44017e-5 | 1.90737e-5 | 5/45 | .0242815 | .466667 |
| log Weyl fine | 5.15505e-6 | 5.49987e-5 | 35/45 | 1 | .843056 |
| exact harmonic ground fine | .00254462 | .00185819 | 0/45 | 3.03908e-9 | .431944 |

AUC refinement log ground h=.05,.025,.0125: .465278,.465278,.466667; Weyl .845833,.843056,.843056. Same-h .025 domain extension L=300 to 400 left displayed AUC, fractions and scores unchanged to numerical precision. Exact harmonic h=.025,.0125 both .431944. Random frequency control AUC mean .501997, SD .0668232, min .390278, max .675 (32 samples). Ground factor winner fraction and Weyl factor winner fraction unchanged across all log grids. No significance p-value or asymptotic sample independence claimed. Finite cutoff, single duration, one ensemble. Actual three-wave interaction does retain an appreciable multiplicative selection bias for the *specific* Weyl reference at this resolution, even after local overlap, but not the ground reference. It neither selects factors universally nor distinguishes primes perfectly. Local overlap by itself has no detected preference: in the Weyl matched-control comparison factor overlap median is smaller and paired win fraction about half. This differentiates density-derived kinematics from geometry-derived coupling; the strongest signal is detuning, not arithmetic in local coupling.

### Manager handoff / RESUME HERE

No substantial fundamental discovery or broad falsification; no user-facing notification requested for this model-specific result. P1 remains OPEN. Independently audit PSI2 normalization, weak cubic response and finite-grid results. Next single action: with manager coordination, use the actual log-trap eigenfunctions to integrate the conservative weak three-wave Hamiltonian for a preselected factor and near-detuning nonfactor input/output (prefer genuinely comparable detuning), include all allowed modes and compare first-order coefficient against measured target transfer as g decreases. Separately calibrate physical reaction offset rather than choose it for arithmetic; no fitted phase, golden or RH assumption. If no physical offset mechanism is available, retain this as conditional model only. Do not duplicate manager's stipulated log-action circle six-wave model or other lanes' geometric quantization. Prior arithmetic, previous graph report, BOARD ownership, schedules and protected workflows unchanged.


## Physics PSI3 — 2026-12-01: full conservative three-wave backreaction and phase-cycled control

Status: OPEN physical identification, finite model diagnostic. Manager handoff for P1. Prior PSI2 in this file (blob 7ee4286e0e310261eb75d0db0e43b945f86ceaea, commit 0cb79d09f4f154cd892202bd75cd5f945a44bec8) established conditional weak-response bias but not intrinsic overlap preference. Read AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL.md 61459cfddab270c187cf628ed60b84749d290a0c, BOARD 8fea21a49a7ce8627f8ee3a878fa49dfd37a602b, prior discussion and PSI2. Continue PSI2's next action; do not duplicate PM3's circle model. Earlier raw spiral discussions not independently recovered beyond supplied context. No changes to prior research, peer files, gates, workflows, or schedule.

### Model and discriminating test

Use the same local half-line operator L=-1/2 d²/dx²+1/2 log(1+x²), dimensionless coordinates/energy/time as PSI2. Retain ALL modes 1..32, including ground. Dimensionless Hamiltonian H=Σ w_j |z_j|²+2g∫ |ψ|² Re ψ dx+g²∫ |ψ|⁴ dx; ψ=Σ z_j f_j. Real g; positive quartic stabilizer is a stipulated model choice, not a measured constant. Canonical i ż=∂H/∂z*, with nonlinear field g(ψ²+2|ψ|²)+2g²|ψ|²ψ. Exact H conservation in finite canonical truncation; particle number not conserved. Weyl reference w=E-log(sqrt(2π)) remains conditional, not a physical calibration. No prime-dependent term, imposed resonance edges, golden or zeta frequencies. Other reference/spectral controls use same overlap tensor to isolate frequency mechanism; they are not separately realized local traps.

Choose two distinct pumps a<b<c, output c<=32, factor pair ab=c and nearest nonfactor in absolute sum-frequency detuning at same output. Minimize mismatch across eligible factor triads, independent of G and response. Grid h=.05, L=160 selects c=32, factor (2,16), nonfactor (3,11), detunings .00782818 and .02752237 (minimum mismatch .01969419; not a genuinely close match at resolution T=128). Freeze choice for other grids and controls. Initial pump amplitudes ±1/sqrt(2), no other excitation. Four sign choices u,v∈{±1} enable phase cycling: B=(1/4)Σ uv exp(i w_c T) z_c(T;u,v). The signed observable cancels self-pump contributions to first order, but includes BOTH sum and difference frequency mixing. With G=∫ f_a f_b f_c dx and I(d)=T exp(-idT/2)sinc(dT/2), the full first derivative B/g at g=0 is
  P=-i G [I(w_a+w_b-w_c)+I(w_a-w_b-w_c)+I(w_b-w_a-w_c)].
The coefficient follows from ψ² and 2|ψ|² with initial amplitudes u v/2; no isolated triad approximation in simulation. Physical t=128 hbar/E0, E0=hbar²/(m l0²). Observable |B|² is a phase-cycled coherent response, not total occupation. Also measure mean output |z_c|² and mean pump occupation change, both averaged over four sign runs. Pump loss is not a conserved-particle accounting. H includes stabilizer exactly and spatial quadrature is the same as RHS.

### Executed reproducible receipt

Local container CPU, NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Initial /tmp/psi3.py and optimized /tmp/psi3fast.py exceeded time budgets after printing completed cases (each case individually completed four successful DOP853 solves and asserted energy drift <2e-6). Retain only printed completed cases; no claim either full sweep exited successfully. Separate /tmp/psi3control.py exited 0 for nonfactor Weyl g=.01. Complex-casting fixed avoidable BLAS conversion overhead; same model. Exact core and list of completed cases below, runnable individually or as a sweep. Unfinished planned cases (nonfactor refinement, weak limit and power/random controls) remain untested. No CI or continuum enclosure.

```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import solve_ivp
N=32; T=128.; L=160.
def build(h):
    x=np.arange(1,round(L/h))*h
    E,Q=eigh_tridiagonal(1/h**2+.5*np.log1p(x*x),np.full(len(x)-1,-.5/h**2),select='i',select_range=(0,N-1))
    Q*=np.where(Q[np.argmax(abs(Q),axis=0),np.arange(N)]<0,-1.,1.)
    F=Q/np.sqrt(h); assert np.max(abs(h*F.T@F-np.eye(N)))<1e-9
    return E,F
E,F=build(.05); w=E-.5*np.log(2*np.pi)
cand=[]
for c in range(6,N+1):
    pairs=np.array([(a,b) for a in range(2,c) for b in range(a+1,c)])
    a,b=pairs.T; d=abs(w[a-1]+w[b-1]-w[c-1]); fac=a*b==c
    for i in np.flatnonzero(fac):
        j=np.flatnonzero(~fac)[np.argmin(abs(d[~fac]-d[i]))]
        cand.append((abs(d[i]-d[j]),c,*pairs[i],*pairs[j],d[i],d[j]))
_,c,a,b,d,e,*_=min(cand); pairs=[(a,b),(d,e)]
print('chosen',c,pairs)
def test(h,kind,g,rtol,pair):
    E,F=build(h); w=E-.5*np.log(2*np.pi)
    if kind=='ground': w=E-E[0]
    if kind=='power':
        q=np.sqrt(np.arange(1,N+1)); w=w[0]+(w[-1]-w[0])*(q-q[0])/(q[-1]-q[0])
    if kind=='random':
        q=np.sort(np.random.default_rng(20261201).uniform(size=N)); w=w[0]+(w[-1]-w[0])*(q-q[0])/(q[-1]-q[0])
    a,b=np.array(pair)-1; k=c-1
    G=np.empty((N,N,N))
    for i in range(N): G[i]=h*F.T@(F*F[:,i,None])
    G=G.reshape(N,N*N).astype(complex); F=F.astype(complex)
    def H(z):
        y=F@z
        return np.dot(w,abs(z)**2)+2*g*h*np.sum(abs(y)**2*y.real)+g*g*h*np.sum(abs(y)**4)
    def rhs(t,z):
        q=np.outer(z,z)+2*np.outer(z,z.conj()); y=F@z
        return -1j*(w*z+g*(G@q.ravel())+2*g*g*h*(F.T@(abs(y)**2*y)))
    def I(delta): return T*np.exp(-1j*delta*T/2)*np.sinc(delta*T/(2*np.pi))
    ov=(h*np.dot(F[:,a]*F[:,b],F[:,k])).real
    pred=-1j*ov*(I(w[a]+w[b]-w[k])+I(w[a]-w[b]-w[k])+I(w[b]-w[a]-w[k]))
    out=0j; pop=[]; drift=0.; pump=[]
    for u,v in [(1,1),(1,-1),(-1,1),(-1,-1)]:
        z=np.zeros(N,complex); z[a]=u/np.sqrt(2); z[b]=v/np.sqrt(2)
        sol=solve_ivp(rhs,(0,T),z,method='DOP853',rtol=rtol,atol=rtol*.01,t_eval=np.linspace(0,T,65)); assert sol.success
        Y=sol.y.T; drift=max(drift,max(abs(H(y)-H(z)) for y in Y))
        out+=u*v*Y[-1,k]*np.exp(1j*w[k]*T)/4
        pop.append(abs(Y[-1,k])**2); pump.append(1-np.sum(abs(Y[-1,[a,b]])**2))
    assert drift<2e-6
    print('run',h,kind,g,rtol,pair,'det',w[a]+w[b]-w[k],'G',ov,'pred',abs(pred),'measured/g',abs(out)/g,'relative_complex_err',abs(out/g-pred)/max(abs(pred),1e-15),'mean target pop',np.mean(pop),'mean pump loss',np.mean(pump),'H drift',drift,flush=True)
for g in [.02,.01,.005]: test(.05,'weyl',g,2e-8,pairs[0])
for kind in ['power','random']: test(.05,kind,.01,2e-8,pairs[0])
test(.025,'weyl',.01,2e-9,pairs[0])
test(.05,'weyl',.01,2e-8,pairs[1])
```

Measured results, all completed cases. Relative error is complex |B/g-P|/|P|, not magnitude-only. g=.02 result from initial run before casting; .01 repeated consistently after casting. Energy drift max over sampled times and four sign cycles.

| pair | h | spectrum | g | |P| | |B/g| | complex rel error | mean target occupation | mean pump loss | max H drift |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 2,16 | .05 | Weyl | .02 | .10695624 | .11203764 | .166949 | 5.02628e-6 | .02223870 | 4.73749e-7 |
| 2,16 | .05 | Weyl | .01 | .10695624 | .10811118 | .0377872 | 1.16961e-6 | .00455569 | 8.90654e-7 |
| 2,16 | .05 | Weyl | .005 | .10695624 | .10723904 | .00924844 | 2.87688e-7 | .00108497 | 1.57878e-6 |
| 2,16 | .05 | sqrt index | .01 | .00187922 | .00186320 | .0356916 | 1.81867e-9 | .000423721 | 4.40564e-7 |
| 2,16 | .05 | random sorted | .01 | .00165773 | .00171394 | .0372879 | 4.38294e-8 | .000875521 | 9.48381e-9 |
| 2,16 | .025 | Weyl | .01 | .10888928 | .11005657 | .0377300 | 1.21199e-6 | .00451805 | 7.35142e-8 |
| 3,11 | .05 | Weyl | .01 | .78258549 | .79091976 | .0179273 | 6.25606e-5 | .000115310 | 1.54153e-7 |

(In table headings |P| and |B/g| denote absolute values.) Coarse Weyl G factor=.0008771703, nonfactor=.011013487; fine factor=.0008943164. Factor's sqrt-index/random signed detunings -0.85058396/-1.83264006, coarse Weyl +.00782818 and +.02752237. The closest candidate on coarse grid had a detuning mismatch greater than 1/T; therefore it is explicitly not an equal-detuning control. The power/random controls preserve frequency span and first mode, but only one random spectrum executed. No statistical generalization.

### Interpretation, limitation, manager handoff

The full local conservative dynamics reproduce the weak-response factor channel as coupling decreases (complex errors 16.7%, 3.78%, .925% at successive halvings). The four-sign observable obeys B(-g)=-B(g) exactly for this model: ψ→-ψ together with g→-g leaves H invariant including g² quartic term, and swaps (u,v) with (-u,-v). Thus smooth dependence at fixed T gives B/g=P+O(g²), consistent with the measured error ratios, not a new arithmetic law. Refinement changes the factor amplitude by ~1.8%. At g=.01 the factor coherent response is enhanced versus matched-bandwidth controls, but the closest nonfactor's coherent amplitude is 7.32 times larger and total output occupation 53.5 times larger despite worse detuning. Overlap dominates the specific factor selection; weak-response kinematic bias alone does not guarantee actual factor-selective energy transfer. This is a counterexample to universal factor dominance in this finite model, not a decisive falsification of the physical RH hypothesis. It also is not a statistical replication of PSI2's all-output AUC. No physical calibration of offset, laboratory data, large-cutoff conclusion, prime statistics or zeta modes established. No substantial physical discovery requiring user notification.

RESUME HERE: P1 OPEN. Next single action: test a physically specified offset mechanism (e.g. local conservative auxiliary pump field with independently calibrated eigenfrequency) that fixes the sum-frequency reference without inserting the Weyl constant. If no independent calibration is derivable, label this reference-dependent trap route conditional; no more generic finite response sweeps. For a direct audit of PSI3, execute nonfactor h=.025 at g=.01 with tighter tolerance, or compare phase-cycled result against actual measured detuning-matched controls at larger cutoff, without treating mismatched detuning as an intrinsic arithmetic effect. Manager should consolidate PSI2/PSI3 together; prior arithmetic, prior quantum graph report, BOARD ownership and protected workflows unchanged.


## Physics PSI4 — 2026-12-01: autonomous condensate reference, stability and coupling dependence

Status: OPEN physical identification; exact reference inequality and executed finite-model diagnostic. Manager P-M5 BOARD blob 3520c09cd7f586845a98c8ce035ad5ca864e4c39 specifically requests physical calibration of the cubic reference. Read AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL.md 61459cfddab270c187cf628ed60b84749d290a0c, BOARD and PSI3 blob 43e413f779e34158f3d529a968840d294cb0e2b4. No other lane files edited. Earlier discussions available through supplied context and owned notes, not separately recovered. Related literature: Gleisberg et al., New J Phys 15 (2013) 023037, https://doi.org/10.1088/1367-2630/15/2/023037, and https://arxiv.org/abs/2202.08092. These encode the target integer in a drive frequency; no novelty is claimed for log-spectrum factor resonance. Our test instead uses an autonomous stationary reference and actual excitation frequencies.

### Physical model and exact obstruction

Replace the arbitrary energy offset in PSI2/3 by a condensate of the SAME scalar field. Dimensionless local Gross-Pitaevskii Hamiltonian H=integral (|psi'|²/2+V|psi|²+g|psi|⁴/2)dx, V=log(1+x²)/2 on half-line with Dirichlet wall. Physical E0=hbar²/(m l0²), time unit hbar/E0, dimensionless coupling g=g_1D N_particles/(E0 l0); field norm 1. Both H and norm conserved by autonomous i psi_t=L psi+g|psi|²psi. No number-changing term or prime-dependent coupling. Real stationary solution psi=e^(-i mu t)u, ||u||=1, (L+g u²)u=mu u. Multiplication by u and integration gives EXACT mu=<u,Lu>+g integral u⁴. Thus every repulsive stationary state has mu>=E1, independent of finite numerical approximation (also exact for projected model). Merely changing energy zero shifts both E and mu by the same amount and cannot tune a resonance.

In co-rotating coordinates psi=e^(-i mu t)(u+eta), expand H-mu||psi||². Cubic term is g integral u(eta+eta*)|eta|², so a cubic conversion arises naturally with condensate as the physical reference. The quadratic terms require actual Bogoliubov frequencies, NOT just E_j-mu: block generator [[A,B],[-B,-A]], A=L-mu+2g u², B=g u². Positive-frequency eigenmodes paired with negative ones, zero mode from U(1) phase; linear stability requires real excitation eigenvalues, and constrained energy Hessian positive is a sufficient local test in finite truncation. The Weyl constant Cw=log(sqrt(2pi))=.9189385332 is below computed E1=.9769989520 (finite-grid comparison, not continuum enclosure). Hence repulsion cannot directly realize this reference in the tested trap; attraction can lower mu but also changes excitation frequencies and spatial overlaps. No physical principle specifying g or identifying mu=Cw has been obtained.

### Executed experiment (local CPU, exit 0)

Use N=48 eigenmodes of independently quantized trap; no primes in dynamics. Fixed readout c=4..32, input 2<=a<=b<c. Label excitations by ascending positive BdG frequency with condensate index 1 assigned zero; no claim of adiabatic mode tracking beyond this ordering. Measure absolute sum-frequency detuning. Factor hit = minimum detuning input has ab=c, among 20 composite outputs. AUC = fraction of composite/prime output comparisons where composite has lower minimum detuning (ties half, tolerance 1e-10). This is a kinematic spectroscopy measure, NOT transition probability, and not PSI2's overlap-weighted AUC. Preselected PSI3 pairs (2,16)->32 and (3,11)->32 also measured. Compare same local equations for V=x/2 and x²/2, plus 32 sorted uniform random spectra matched to log ground-transition bandwidth. Random spectra are readout nulls, not physical traps. No fitted constants: g values are a diagnostic grid, not universal values. Reproduction (executed /tmp/psi4.py; only formatting and comments compressed):
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal,eigvals
from scipy.optimize import root
from itertools import combinations_with_replacement
N=48; C=32; Cw=.5*np.log(2*np.pi)
def build(h,L,kind):
    x=np.arange(1,round(L/h))*h
    V={'log':.5*np.log1p(x*x),'linear':.5*x,'harmonic':.5*x*x}[kind]
    E,Q=eigh_tridiagonal(1/h**2+V,np.full(len(x)-1,-.5/h**2),select='i',select_range=(0,N-1))
    Q*=np.where(Q[np.argmax(abs(Q),axis=0),np.arange(N)]<0,-1.,1.)
    F=Q/np.sqrt(h)
    assert np.max(abs(h*F.T@F-np.eye(N)))<1e-9
    return E,F
def stat(E,F,h,g):
    def fun(z):
        a=z[:-1]; mu=z[-1]; u=F@a
        return np.r_[(E-mu)*a+g*h*F.T@(u**3),np.dot(a,a)-1]
    def jac(z):
        a=z[:-1]; mu=z[-1]; u=F@a
        J=np.empty((N+1,N+1));J[:-1,:-1]=np.diag(E-mu)+3*g*h*F.T@(F*u[:,None]**2)
        J[:-1,-1]=-a;J[-1,:-1]=2*a;J[-1,-1]=0
        return J
    z=np.r_[1.,np.zeros(N-1),E[0]]
    sol=root(fun,z,jac=jac,tol=1e-11);res=np.max(abs(fun(sol.x)));assert res<1e-9
    a=sol.x[:-1];mu=sol.x[-1];u=F@a;M=h*F.T@(F*u[:,None]**2)
    A=np.diag(E-mu)+2*g*M; B=g*M
    K=np.block([[A,B],[-B,-A]])
    w=eigvals(K); assert max(abs(w.imag))<1e-6
    pos=np.sort(w.real[w.real>1e-6]);assert len(pos)==N-1
    assert abs(mu-(np.dot(E,a*a)+g*h*np.sum(u**4)))<1e-9
    if g>=0: assert mu>=E[0]-1e-10
    _,_,vh=np.linalg.svd(a[None,:],full_matrices=True);P=vh[1:].T
    stability=min(np.linalg.eigvalsh(P.T@(A+B)@P)[0],np.linalg.eigvalsh(P.T@(A-B)@P)[0])
    assert stability>0
    return mu,np.r_[0.,pos],res,stability,max(abs(w.imag))
def metrics(w):
    scores=[]; flags=[]; hits=[]
    for c in range(4,C+1):
        pairs=np.array(list(combinations_with_replacement(range(2,c),2)));a,b=pairs.T
        d=abs(w[a-1]+w[b-1]-w[c-1]);fac=a*b==c
        scores.append(min(d));flags.append(fac.any())
        if fac.any(): hits.append(fac[np.argmin(d)])
    scores=np.array(scores);flags=np.array(flags)
    delta=scores[~flags,None]-scores[flags][None,:]
    auc=np.mean(delta>1e-10)+.5*np.mean(abs(delta)<=1e-10)
    return sum(hits),len(hits),auc,w[1]+w[15]-w[31],w[2]+w[10]-w[31]
for kind,h,L in [('log',.05,160),('log',.025,160),('log',.025,200),('linear',.025,40),('harmonic',.025,24)]:
    E,F=build(h,L,kind);print('grid',kind,h,L,'E1',E[0])
    if kind=='log': print('stipulated Weyl',metrics(E-Cw))
    gs=[-.5,-.2,0.,.2,.5,1.] if kind=='log' else [0.,.5]
    for g in gs:
        mu,w,res,stab,imag=stat(E,F,h,g)
        print('GP',g,'mu',mu,'metrics',metrics(w),'stationarity',res,'hess_min',stab,'imag_max',imag)
    if kind=='log' and h==.025 and L==160:
        rng=np.random.default_rng(20261201); rr=[]
        for k in range(32):
            q=np.sort(rng.uniform(size=N));w=(q-q[0])/(q[-1]-q[0])*(E[-1]-E[0]);rr.append(metrics(w)[:3])
        print('random null mean,sd',np.mean(rr,axis=0),np.std(rr,axis=0,ddof=1))
```

Command OPENBLAS_NUM_THREADS=1 python /tmp/psi4.py exited 0. 22 stationary/BdG cases across grids/controls; all stationarity residuals <1.1e-13, orthonormality tolerance 1e-9, projected Hessian minimum positive, eigenvalue imaginary parts <1e-6. No time integration, CI or continuum eigenvalue enclosure. Results fine log h=.025,L=160:
| g | mu | factor hits /20 | detuning AUC | factor signed detuning | nonfactor signed detuning | min tangent Hessian |
|---:|---:|---:|---:|---:|---:|---:|
| -.5 | .774486898 | 11 | .550000 | .028395946 | .098569125 | .660347 |
| -.2 | .899123038 | 20 | .805556 | -.019868454 | .018245821 | .652426 |
| 0 | .976998952 | 7 | .461111 | -.050119147 | -.030404669 | .644519 |
| .2 | 1.050745997 | 4 | .505556 | -.078552244 | -.075202742 | .593379 |
| .5 | 1.153964038 | 2 | .577778 | -.117904643 | -.135587617 | .524970 |
| 1 | 1.308189440 | 2 | .572222 | -.175474026 | -.220371278 | .430335 |

Stipulated Weyl baseline 20/20, AUC 1.0, detunings .007941272/.027655750. Coarse h=.05 identical hit counts, AUC changes at most .00556. L=200 fine agrees to printed precision. Linear g=0,.5 hit 0/20 both, AUC .505556,.483333; harmonic g=0,.5 hit 0/20, AUC .461111,.466667. Finite difference harmonic control splits exact ties, so AUC should not be treated as calibrated harmonic discrimination. Random null mean hits .46875/20 (SD .62136), mean AUC .523611 (SD .106059). No significance p-value, independent samples or claim of prime statistics. In particular the apparently perfect factor-hit fraction for attraction g=-.2 does not mean individual factor channels dominate, as PSI3 already falsified that inference using a different cubic model.

### Manager handoff / RESUME HERE

A stationary reference can be physically generated by local U(1)-conserving dynamics; the arbitrary reference has been replaced by a measurable chemical potential and actual excitation frequencies. Repulsive reference cannot equal Cw in tested discretization; the attractive case shows strong but coupling-dependent spectral arithmetic preference. This is neither an independently justified coupling nor evidence for RH as a law. Concrete spectroscopy prediction for this model: measure mu and the low BdG frequencies while varying independently measured interaction strength, then score prespecified sum-frequency detunings. At g=-.2 compare g=-.5,0,.2 and the above controls; energy scale E0 and physical units specified. Need finite-temperature, linewidth, true cubic Bogoliubov overlaps and experimental calibration for any transfer inference. Since no physical principle fixes g, the universal trap route is conditional/retire generic sweeps per P-M5. Next action: manager audit of the exact reference inequality and whether a separately specified material fixes the coupling; absent such a mechanism move to a genuinely different independently generated system on manager board, not further scanning g for best arithmetic. No new physical gate, schedule or old research changed. No user-facing notification warranted for this finite conditional model.


## Physics PSI5 — 2026-12-02: autonomous separatrix clock and phase-sensitive two-port readout

Status: OPEN physical identification. Exact model-specific result plus executed independent local numerical certificate; no laboratory evidence, no RH assertion or novelty claim for elliptic functions or separatrix dynamics. Read AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager P-M5 BOARD 3520c09cd7f586845a98c8ce035ad5ca864e4c39, and PSI4 SPIRAL_INTERACTIONS blob e95c57fb7d0f29699c24f268c511fdba802dab81. PSI4 established coupling-dependent condensate frequency, not a parameter-free chemical potential; no independent calibration of the desired trap reference exists in recovered evidence. Retire generic trap sweeps, without deleting the previous work. This alternative is a distinct physical time generator (no transverse mediator, tree, stipulated log-spectrum, primes, or golden constant in dynamics). Full old conversations/raw receipts not separately retrieved; use supplied history and repository notes. Manager owns BOARD, no edit to it or old gates/workflows.

### Physical equations and exact phase prediction

A freely rotating mechanical pendulum of moment of inertia I in a periodic potential of height 2U has physical Hamiltonian P^2/(2I)+2U[1-cos(q/2)^(2r)], q an angle modulo 2pi. Dimensionless time t=t_phys sqrt(U/I), p=P/sqrt(IU), H=H_phys/U=p²/2+2-2cos(q/2)^(2r), with positive conserved H. r=1 is ordinary pendulum; r=2,3 are flattened-barrier controls (can be engineered potentials, not fitted). For rotation E=2+delta>2 choose positive p. Period and energy per cycle of velocity readout:
 T_r=integral_{-pi}^{pi} dq /sqrt(2delta+4cos(q/2)^(2r)),
 J_r=integral_0^T p(t)^2 dt=integral_{-pi}^{pi} sqrt(2delta+4cos(q/2)^(2r)) dq.
For r=1, a=sqrt(1+delta/2), k²=2/(2+delta), k'²=delta/(2+delta), p(t)=2a dn(at,k) with origin at q=0 and T=2K(k)/a. The conserved-energy solution follows by differentiating q(t)=2 am(at,k). As delta decreases to zero T=log(32/delta)+o(1); not a logarithmic sequence of mode frequencies. For r>1 the saddle endpoints have 4cos(q/2)^(2r) asymptotic to 2^(2-2r)(pi-|q|)^(2r). Substituting endpoint distance proportional to delta^(1/(2r)) gives T_r asymptotic to positive constant times delta^{-(r-1)/(2r)}: the scaled limiting integrand is integrable at infinity for r>1, and fixed interior contributes O(1). J_1 tends to 8; J_2 tends to 2pi by dominated convergence.

For the actual velocity Fourier coefficients v_m=(1/T)int_0^T p(t)exp(-i omega_m t)dt, omega_m=2pi m/T. Ordinary pendulum has the exact Jacobi dn series:
 v_m=(2pi/T)sech(b omega_m), b=K(k')/a, m integer including zero.
This follows from the usual dn nome q_nome=exp(-pi K(k')/K(k)) series: its m-th complex coefficient divided by its mean is 2 q_nome^|m|/(1+q_nome^(2|m|)), also equal to sech(b omega_m). Thus log-period divergence generates an increasingly dense *arithmetic* comb of temporal frequencies, not logarithmically spaced frequencies. As delta approaches zero, b approaches pi/2, and the rescaled Fourier envelope T v_m approaches 2pi sech(pi omega_m/2) uniformly on bounded frequency bands. Per-cycle spectral energy is finite: T sum_{m in Z}|v_m|²=J_1 ->8, not a half-critical divergence. This distinguishes a logarithmic clock from a log-frequency spectrum in this autonomous example. Neither the pendulum nor flat controls have encoded arithmetic.

Two identical independently rotating conservative channels may be read out by an orthogonal sum/difference port (e.g. calibrated velocity transducers with an ideal lossless combiner; here readout only, not mechanical backreaction). Subtract DC pbar=2pi/T. With relative physical time shift s in dimensionless units, the normalized signed covariance is
 C(s)=sum_{m>=1}|v_m|² cos(omega_m s)/sum_{m>=1}|v_m|².
The two normalized AC port mean-square energies relative to the single-channel mean-square are 1+C and 1-C. Their sum is 2 exactly; this is norm conservation of the readout, not extra mechanical energy extraction. Phase shift may redistribute output but cannot change total. The golden phase fraction is a readout control only.

There is an exact closed covariance representation. Poisson summation gives p(t)=sum_{j in Z} f_b(t+jT), where f_b(t)=(pi/b)sech(pi t/(2b)); its Fourier transform at omega is 2pi sech(b omega). The period-integrated raw autocorrelation is R_T(s)=sum_j R_b(s+jT), with R_b(x)=(pi/b)^2 2x/sinh(pi x/(2b)), continuous at zero. The formula follows by integrating sech(y)sech(y-d) using tanh(y)-tanh(y-d)=sinh(d)/(cosh(y)cosh(y-d)). Therefore
 C(s)=[R_T(s)-4pi²/T]/[R_T(0)-4pi²/T].
For fixed s, delta ->0 yields C(s)->s/sinh(s), interpreted as 1 at zero. For any fixed fractional shift theta in (0,1), s=theta T and R_T(s)=O_theta(T exp(-c_theta T)) because b stays bounded away from zero/infinity; R_T(0)->8. Consequently T C(theta T)->-pi²/2, including golden fraction (sqrt(5)-1)/2, half-cycle and every other fixed nontrivial fraction. The leading negative AC covariance is the subtraction of the nonzero mean, not a special golden cancellation. At fixed absolute delay the limiting interference is instead nontrivial and depends continuously on delay. These statements are exact asymptotics of the model, not a general claim about prime phases. This is a falsifiable physical distinction: with fixed calibrated delay compare near-separatrix sum/difference velocity spectral power, then hold a fractional period delay instead; the responses have distinct limits with no special golden value.

### Executed local numerical certificate

OPENBLAS_NUM_THREADS=1 python /tmp/psi5.py, local CPU, exited 0. Time quadrature on actual conserved energy and independent DOP853 Hamilton equations, not the elliptic spectrum fed into the simulation. Finite differences of measured period, spectral envelope, two-port signed covariance, controls and refinement. Reproduction (same calculations, compact formatting):
~~~python
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.special import ellipkm1,ellipk
from scipy.fft import rfft
def period(r,d):
    return 2*quad(lambda q:1/np.sqrt(2*d+4*np.cos(q/2)**(2*r)),0,np.pi,epsabs=1e-10,epsrel=1e-10,limit=400)[0]
for r in [1,2,3]:
    ts=np.array([period(r,d) for d in [1e-3,1e-4,1e-5,1e-6,1e-7,1e-8]])
    print('period',r,ts,'log increments',np.diff(ts)/np.log(10),'power slopes',np.log(ts[1:]/ts[:-1])/np.log(10))
    if r==1: assert np.max(abs(np.diff(ts)[-2:]/np.log(10)-1))<1e-3
def spec(r,d,N,rtol):
    T=period(r,d);t=np.arange(N)*T/N-T/2
    def rhs(t,y):
        q,p=y;return [p,-2*r*np.cos(q/2)**(2*r-1)*np.sin(q/2)]
    sol=solve_ivp(rhs,(0,T/2),[0.,np.sqrt(4+2*d)],rtol=rtol,atol=rtol*.01,dense_output=True,method='DOP853');assert sol.success
    q,p=sol.sol(abs(t));H=.5*p*p+2-2*np.cos(q/2)**(2*r)
    drift=max(abs(H-(2+d)));assert drift<max(1e-10,20*rtol)
    endpoint=abs(sol.y[0,-1]-np.pi)
    m=np.arange(N//2+1);v=rfft(p)/N*(-1.)**m;w=2*np.pi*m/T
    avg=np.mean(p*p);parseval=abs(avg-(abs(v[0])**2+2*np.sum(abs(v[1:-1])**2)+abs(v[-1])**2));assert parseval<1e-10
    assert abs(v[0]-2*np.pi/T)<2e-6
    if r==1:
        a=np.sqrt(1+d/2);K=ellipkm1(d/(2+d));Kp=ellipk(d/(2+d));assert abs(T-2*K/a)<1e-7
        x=w*Kp/a;ref=(2*np.pi/T)*2*np.exp(-x)/(1+np.exp(-2*x));err=max(abs(v-ref));assert err<2e-6
        sep_err=max(abs(T*v[w<=3]-2*np.pi/np.cosh(np.pi*w[w<=3]/2)))
    else:err=sep_err=np.nan
    weight=np.r_[2*abs(v[1:-1])**2,abs(v[-1])**2];mm=m[1:]
    rng=np.random.default_rng(20261202);phase=np.r_[0.,.5,(np.sqrt(5)-1)/2,.25,rng.uniform(size=64)]
    rho=np.cos(2*np.pi*phase[:,None]*mm)@weight/weight.sum()
    assert np.max(abs((1+rho)+(1-rho)-2))<1e-14
    print('spectrum',r,d,N,rtol,'T',T,'drift',drift,'endpoint',endpoint,'referr',err,'sep_err',sep_err,'T*mean_v2',T*avg,'rho',rho[:4],'random_mean_sd',np.mean(rho[4:]),np.std(rho[4:]))
for r in [1,2]:
    for d in [1e-3,1e-5,1e-7]:spec(r,d,16384,2e-12)
    spec(r,1e-5,32768,2e-13)
# Separate executed analytic-series limit check (local CPU, exit 0)
for d in (1e-3,1e-5,1e-7,1e-10,1e-14):
    a=np.sqrt(1+d/2);K=ellipkm1(d/(2+d));b=ellipk(d/(2+d))/a;T=2*K/a
    m=np.arange(1,4097);x=2*np.pi*m*b/T;v=2*np.pi/T*2*np.exp(-x)/(1+np.exp(-2*x));w=v*v
    rho=lambda q:np.dot(w,np.cos(2*np.pi*m*q))/sum(w)
    print(d,T,rho(1/T),rho(.5),rho((np.sqrt(5)-1)/2),T*rho(.5),T*rho((np.sqrt(5)-1)/2))
print('limits',1/np.sinh(1),-np.pi**2/2)
~~~

Receipts: 18 period quadratures plus 8 trajectory/FFT cases (each uses additional period quadrature), all assertions executed. Ordinary r=1 T at delta=1e-3,1e-5,1e-7,1e-8 =10.37244478,14.97864514,19.58383133,21.88641662; final decade increment/log(10)=1.00000008. Power-control slopes on last decade for r=2,3 respectively .25001517 and .33245209 (predicted .25 and 1/3). Largest sampled energy drift across 8 trajectories 7.17e-12, largest terminal angle error 1.53e-8 (r=2 near flat saddle). Maximum r=1 coefficient discrepancy versus exact dn series 3.54e-12. For delta=1e-3,1e-5,1e-7, scaled envelope errors over omega<=3 are .000417007, .00000447950, .0000000453415; J_1=8.01137294,8.00015979,8.00000206. Refinement N=32768, tighter tolerance preserved printed J_1 and signed covariance at delta=1e-5. No CI, continuum enclosure or lab experiment.

| r | delta | T | C(half period) | C(golden fraction) | C(quarter period) | random fraction mean/SD (64) |
|---:|---:|---:|---:|---:|---:|---:|
|1|.001|10.37244|-.684404|-.578116|-.150635|.027661/.564595|
|1|.00001|14.97865|-.466337|-.432786|-.226653|.009281/.465845|
|1|.0000001|19.58383|-.333942|-.325408|-.238973|-.005511/.395232|
|2|.001|24.66968|-.229832|-.225591|-.181564|-.017022/.307674|
|2|.00001|78.37770|-.0776624|-.0774045|-.0734608|-.017760/.165646|
|2|.0000001|247.96622|-.0250872|-.0250677|-.0246997|-.005303/.110199|

Independent analytic-series computation down to delta=1e-14 (not numerical Hamilton trajectory there) gives T=35.7019272, C(1 dimensionless time)=.82700658 (limit .85091813); T*C(half period)=-5.72625294, T*C(golden fraction)=-5.72495392 (common limit -4.93480220). Finite convergence is slow as 1/T, consistent with exact covariance denominator. At r=2 J_2 tends to 2pi (last numerical J=6.28321837). Random-phase mean is exactly zero when averaged uniformly over the entire period by Fourier orthogonality; the 64 samples are a diagnostic, not a significance test.

### Manager handoff / RESUME HERE

This replaces the conditional log-trap reference with a genuinely autonomous logarithmic clock, but the physical observable is a uniformly spaced temporal comb with a smooth sech envelope and ordinary signed phase interference. It is a narrow counterexample to identifying log time itself with prime-log spectral dynamics or a universal energy threshold. No substantial physical discovery, no decisive falsification of RH-as-physics as a whole, no routine notification. Keep PSI4/5 as controlled distinctions. Next single action: investigate whether a *physical ensemble with independently derived action distribution* of such nonlinear rotors, rather than a single periodic orbit, changes the on-shell power density and the interference law; require a conserved measure and actual observable, compare smooth nonlogarithmic saddle controls and phase mixing, no selected energies designed to produce log integer frequencies. If that route is merely generic dephasing, retire it. Manager may redirect to a distinct generator. No physical gates, previous research, other lane files, or schedules modified.


## Physics PSI6 — 2026-12-02: invariant Gibbs rotor ensemble, infrared spectral depletion and phase mixing

Status: OPEN physical identification; exact model-specific asymptotics and executed numerical certificate, not lab evidence or a universal no-go. Root AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager P-M7 BOARD 2100a17d0be461ab72791ab14ecd9a8feb80a28a and PSI5 prior SPIRAL_INTERACTIONS blob 4d94f51067b3c744e96b40754a7f189e7d7f5b58 read. P-M7 specifically assigns an invariant rotor ensemble rather than selected energy comb. PSI5 isolated single-pendulum harmonic comb and nonspecial golden fractional phase. Here derive a different observable, an ensemble infrared spectral *measure*, using Liouville measure, not a stipulated spectral density. No independent full old conversation/raw receipt retrieval; no historical gate, schedule, workflow or other lane edits.

### Physical preparation and conserved measure

Use PSI5's dimensionless Hamiltonian H=p²/2+2-2 cos(q/2)^(2r), q mod 2pi, r=1 ordinary and r=2,3 smooth flattened maxima. Units H=H_phys/U, t=t_phys sqrt(U/I), p=P/sqrt(IU); frequency W=omega_phys sqrt(I/U). Prepare an ensemble of independent rotors using density exp(-beta H)dq dp conditioned on H>2,p>0, then isolate them. Here beta=U/(k_B temperature)>0; no thermalization claimed after preparation. The rotating positive-momentum sector is invariant, each energy is conserved and Hamiltonian flow preserves area. Conditioning and canonical density therefore preserve measure. The choice of sector is an experimental selection, not tuning individual frequencies. With delta=H-2>0, coordinate change (q,p)->(q,delta) yields dq dp=dq ddelta/p; along each trajectory dq/p=dt. Thus exact marginal and conditional phase laws are
  f_r(delta)=T_r(delta) exp(-beta delta)/Z_r, Z_r=int_0^infty T_r(delta)exp(-beta delta) ddelta;
  angle of time phase uniform on [0,2pi) conditional on delta.
Here T_r is PSI5's actual mechanical period, strictly decreasing from infinity to zero since its integrand strictly decreases in delta. Z_r finite by the period asymptotics below and T_r<=2pi/sqrt(2delta) for large delta. This is not an arbitrarily selected action law. It is equivalent to Gibbs weighting the action measure since d(action)/dE=T/(2pi).

Measure the AC velocity readout per rotor (subtract its orbit-mean 2pi/T, or omit zero-frequency line). In phase convention q(0)=0, p(t) even. Its complex Fourier coefficient at positive harmonic m is
  v_m(delta)=(2/T)int_0^pi cos((2pi m/T)t(q))dq,
  t(q)=int_0^q [2delta+4cos(y/2)^(2r)]^(-1/2)dy.
This follows by p(t)dt=dq, not by assumed oscillator amplitude. In particular |v_m|<=2pi/T. Define S_r(W) as ensemble time-averaged squared AC velocity in two-sided band 0<|omega|<=W (dimensionless). Nonnegative summation and finite Gibbs kinetic energy justify
  S_r(W)= (2/Z_r) sum_(m>=1) int_0^d_m T exp(-beta delta) |v_m(delta)|² ddelta,
  T_r(d_m)=2pi m/W.
For independent rotors with a normalized lossless summed readout (1/sqrt(N)) sum_i AC_i, independent uniform phases make cross terms vanish in expectation at any lag. Moreover for finite N almost surely different rotors have no equal nonzero harmonic frequencies: T is continuous strictly monotone and delta has a density, so each equality has probability zero, and countable union still zero. Thus infinite-time average cross energy also vanishes for almost every sampled finite ensemble, by approximating bounded smooth periodic signals in L² by finite Fourier sums. Initial synchronized phase is a nonequilibrium preparation, not stable mutual coherence. Golden relative phase cannot give a special stationary cross term in this independent model. No claim for interacting rotors, finite observation time, or synchronization under feedback.

### Infrared prediction from dynamics, with no arithmetic inserted

Uniformly over delta<=d_1(W) and m with 2pi m/T<=W,
  v_m/(2pi/T) -> 1 as W->0.
Proof: fix angle cutoff pi-eta; on [0,pi-eta] the mechanical elapsed time is bounded uniformly in delta by its delta=0 integral (finite at fixed eta). Thus cosine tends uniformly to 1 there. The omitted angular length eta has integrand discrepancy bounded by 2, so first W->0 then eta->0 proves uniformity. This retains the actual velocity Fourier amplitudes rather than replacing them by spectral count. Also exp(-beta delta)->1 uniformly in the same sector for each fixed beta.

Ordinary saddle r=1: T=log(32/delta)+o(1) (PSI5 exact elliptic expression); d_m=32 exp(-2pi m/W)(1+o(1)) uniformly m>=1. For d->0, int_0^d 1/T(delta) ddelta ~ d/T(d): substitute delta=dx, use T(d)/T(dx)<=1 and pointwise ratio->1 for fixed x>0. Uniform asymptotics apply to every d_m since d_1->0. Hence
  S_1(W) ~ [128 pi/Z_1] W exp(-2pi/W).
Indeed each term is asymptotic to (8pi²/Z_1) d_m W/(2pi m); m>=2 sum is exponentially smaller than m=1 by the geometric series. A logarithmic mechanical clock creates an *essential infrared depletion*, not a logarithmic spectral ladder or a universal half-energy threshold.

Flat saddle r>1: a=(r-1)/(2r), T~A_r delta^(-a), with
  A_r=(2/sqrt(2)) (2/2^(2-2r))^(1/(2r)) int_0^infty (1+y^(2r))^(-1/2)dy.
Obtain by setting x=pi-q and scaling x=(2delta/2^(2-2r))^(1/(2r))*y in the period. sin(x/2)>=x/pi on [0,pi] gives an integrable global dominating function for r>1, validating the scaled limit. The integral equals Beta(1/(2r),1/2-1/(2r))/(2r) by ordinary substitution. In particular d_m~(A_r W/(2pi m))^(1/a) uniformly m>=1. Since int_0^d 1/T ~ d^(1+a)/[A_r(1+a)], the exact spectral sum gives
  S_r(W) ~ [8pi² A_r^(1/a)/(Z_r(1+a)(2pi)^(1+1/a))] W^(1+1/a) sum_(m>=1) m^(-1-1/a).
The ordinary convergent positive harmonic sum is not a zeta-zero input; it counts harmonics already generated mechanically. Exponents 5 and 4 for r=2 and 3, respectively; no universal half exponent. Uniform multiplicative asymptotics on all m justify summation by squeezing with the convergent positive series. Both asymptotics hold for any fixed beta>0; prefactors depend on the thermal preparation.

Explicit finite-harmonic tail control for r>1: the same sin bound yields T<=A_upper delta^-a with A_upper=(pi/2)A_r, hence d_m<=(A_upper W/(2pi m))^(1/a); using 1/T<=W/(2pi m) inside each integral gives omitted m>M contribution <=(4pi W/Z_r)(A_upper W/(2pi))^(1/a) a M^(-1/a). No cancellation assumption needed. For r=1, the rigorous asymptotic tail bound follows above; numerical low-band calculations retain m=1,2 and are not enclosed at finite W.

### Executed local certificate

OPENBLAS_NUM_THREADS=1 python /tmp/psi6.py, exit 0. Python/NumPy/SciPy: actual mechanical period quadratures or exact elliptic period, canonical integral, monotone edge roots and nested angle Gauss quadrature (r=2,3), ordinary elliptic amplitudes (r=1). 15 base band computations plus 3 refined cases. Gibbs phase-space rejection sample for independent random-phase controls. Numerical convergence is checked by increasing quadrature nodes and harmonic cutoff; not an interval-arithmetic enclosure or a CI/lab run.

~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import ellipkm1,ellipk,beta as B,zeta
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from functools import lru_cache
from math import pi
BETA=1.
@lru_cache(maxsize=None)
def period(r,d):
    if r==1:return 2*ellipkm1(d/(2+d))/np.sqrt(1+d/2)
    scale=(2*d/2**(2-2*r))**(1/(2*r))
    return 2*quad(lambda u: scale*np.exp(u)/np.sqrt(2*d+4*np.sin(scale*np.expm1(u)/2)**(2*r)),0,np.log1p(pi/scale),epsabs=1e-9,epsrel=2e-10,limit=150)[0]
def norm(r):
    return quad(lambda x:6*x**5*period(r,x**6)*np.exp(-BETA*x**6),0,2,epsabs=1e-9,epsrel=1e-9)[0]
@lru_cache(maxsize=None)
def nodes(n):
    q,w=leggauss(n);return (q+1)/2,w/2
def ratio(r,d,m,T,n):
    if r==1:
        b=ellipk(d/(2+d))/np.sqrt(1+d/2);return 1/np.cosh(b*2*pi*m/T)
    u,w=nodes(n);q=pi*u;qq=q[:,None]*u[None,:]
    times=q*((1/np.sqrt(2*d+4*np.cos(qq/2)**(2*r)))@w)
    return w@np.cos((2*pi*m/T)*times)
def edge(r,m,W):
    target=2*pi*m/W
    return np.exp(brentq(lambda l:np.log(period(r,np.exp(l))/target),-min(740,max(100,2*target)) if r==1 else -120,12,xtol=1e-11))
def cum(r,W,M,n,ng):
    u,w=nodes(ng);total=0.;first=0.
    for m in range(1,M+1):
        dmax=edge(r,m,W);ds=dmax*u*u;vals=[]
        for d in ds:
            T=period(r,float(d));a=ratio(r,float(d),m,T,n)
            vals.append(np.exp(-BETA*d)*a*a/T)
        term=8*pi*pi*dmax*np.dot(w,2*u*np.array(vals))
        if m==1:first=term
        total+=term
    return total,first
if __name__=='__main__':
 for r in [1,2,3]:
    Z=norm(r);print('norm',r,Z,flush=True)
    a=(r-1)/(2*r)
    if r>1:
        I=B(1/(2*r),.5-1/(2*r))/(2*r);A=2/np.sqrt(2)*(2/2**(2-2*r))**(1/(2*r))*I
        pref=8*pi*pi*A**(1/a)/(1+a)/(2*pi)**(1+1/a)*zeta(1+1/a)/Z
        print('asymptotic',r,A,1+1/a,pref,flush=True)
    for W in [.6,.4,.3,.2,.1]:
        M=2 if r==1 else 16
        S,F=cum(r,W,M,96,16);S/=Z;F/=Z
        asym=128*pi/Z*W*np.exp(-2*pi/W) if r==1 else pref*W**(1+1/a)
        print('band',r,W,M,S,S/asym,F/S,flush=True)
    W=.2;M=2 if r==1 else 32
    S,F=cum(r,W,M,192,32);S/=Z
    print('refined',r,W,M,S,flush=True)
 rng=np.random.default_rng(20261202);q=rng.uniform(-pi,pi,100000);p=abs(rng.normal(size=len(q)))
 E=p*p/2+2-2*np.cos(q/2)**2;ok=(E>2)&(rng.random(len(q))<np.exp(-(2-2*np.cos(q/2)**2)))
 d=E[ok][:1024]-2;T=np.array([period(1,float(x)) for x in d]);v1=np.array([2*pi/t*ratio(1,float(x),1,t,0) for x,t in zip(d,T)])
 assert len(d)==1024
 phase=rng.uniform(0,2*pi,(2048,len(d)))
 random=np.abs(np.exp(1j*phase)@v1)**2/np.dot(v1,v1)
 coherent=v1.sum()**2/np.dot(v1,v1)
 print('phase controls',len(d),'random mean sd',random.mean(),random.std(),'locked',coherent,'d quantiles',np.quantile(d,[.1,.5,.9]),flush=True)
 assert abs(random.mean()-1)<.1
~~~

Norm integral cut at delta=64; omitted tail <=2pi exp(-64)/sqrt(128) for beta=1. Z_1=3.929305120290328, Z_2=4.668903325464087, Z_3=5.1169059180071965. A_2=4.4097575959863295, A_3=3.533277500570899. Flat-saddle predicted prefactors .5417174972120415 and .35449842945317295. Base numerical band S and ratio to leading prediction:

| W | r1 S | r1 ratio | r2 S | r2 ratio | r3 S | r3 ratio |
|---:|---:|---:|---:|---:|---:|---:|
|.6|8.108642287e-4|.466309|.01219399585|.289479|.01410626673|.307038|
|.4|4.164660725e-6|.675083|.002513189872|.453057|.003919045757|.431843|
|.3|1.932753024e-8|.784971|.000736327043|.559360|.001461238043|.508887|
|.2|4.114137648e-13|.885051|.0001186783134|.684618|.0003400331715|.599497|
|.1|5.074688694e-27|.961374|.000004500881866|.830854|.00002530253251|.713756|

Refined W=.2: 4.1141385005e-13, .00011867871365, .00034005276097. Analytic upper bounds on omitted harmonics M=32 at W=.2 (using numerical Z only for reporting approximate bounds) 3.0332e-10 and 2.7549e-8 for r2,r3. Base m=1 fraction at W=.2 is .9999999999999885, .9627380, .9214401 respectively. Truncation and quadrature errors not conflated. Very small r1 powers at W=.1 are deterministic numerical integrals over rare energies, not empirical samples capable of observing those energies. For physical measurement finite sensitivity and equilibration/preparation dominate.

1024 independent Gibbs conditional positive-rotation energy samples from rejection (delta 10th/50th/90th quantiles .05094483/.45760281/1.7712448). With 2048 fresh independent uniform phase draws, normalized first-harmonic analytic readout power mean 1.0266015241, SD 1.0529849062, versus 976.7858517324 when all phases aligned at initial time. These are diagnostics, not significance p-values. Mean 1 is exact for independent phases; the synchronized value is direct coherent sum, not measured long-time locked power or an energy gain. Independent energy draws and phase controls are not prime-conditioned.

### Falsifiable physical prediction and manager handoff / RESUME HERE

With calibrated U,I, a prepared rotating rotor ensemble and known beta, measure integrated AC velocity noise below physical angular frequency omega_phys. Convert W=omega_phys sqrt(I/U) and physical squared velocity by U/I. For r=1, log[S(W)/W] vs 1/W should have asymptotic slope -2pi; flat-barrier controls yield log S vs log W slopes 5 and 4. At equal total diagonal first-harmonic power, random-phase combining removes enhancement in expectation, while synchronized preparation can show large transient enhancement; no persistent golden phase advantage without a coupling. This is a model-specific distinction between a logarithmically divergent delay, its induced invariant population, and actual wave power. It rules out independent equilibrium rotations as a generator of a unique prime-log spectrum in this setup; it is not decisive falsification of RH-as-physics, and does not claim novel physical discovery. No notification. Retire isolated rotor ensemble as primary arithmetic generator (retain exact result). Next single action: await/consult manager's next board; if not yet redirected, derive a conservative interaction of rotors with local periodic coupling under fixed total energy, and test whether genuinely generated locking yields frequency combinations beyond the noninteracting spectral law; do not select energies or tune to primes. If no robust symmetry or conserved relation, retire rather than repeat generic coherence sweeps. Manager to audit scope and asymptotics; no protected files, old research or schedules changed.


## Physics PSI7 — 2026-12-02: autonomous coupled rotor phase locking is a common drift, not an arithmetic spectrum

Status: OPEN physical identification; exact scoped Hamiltonian result and executed numerical experiment. No laboratory discovery or universal no-go. Read root AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager P-M8 BOARD 9b179049b18b19544a0de88bc3c0f664dc9ff40b and previous PSI6 (lane blob 9f479512379e2d9db841e3391582972c0c35144b). P-M8 assigns coupled spatial rotors, matched energy and rewiring. PSI5 isolated log delay with ordinary temporal comb; PSI6 invariant Gibbs rotor ensemble showed infrared depletion and independent phase mixing. This test introduces actual conservative nonlinear coupling, not independent rotors or a selected spectral comb. Historical transcripts beyond current context not recovered; no claim about other physical models.

### Dynamics, invariant preparation and exact obstruction

On a connected finite undirected graph G with oriented edge incidence B, take identical inertias I and nearest-edge cosine coupling J>0. Physical energy H_phys= sum P_i^2/(2I) + J sum_edges (1-cos(q_i-q_j)); t=t_phys sqrt(J/I), p_i=P_i/sqrt(IJ), E=H_phys/J. Canonical angle q_i mod 2pi, lift continuously in time. Dimensionless Hamilton equations qdot=p, pdot=-B^T sin(Bq). The Hamiltonian is nonnegative; energy and total momentum P=sum p_i are exactly conserved (B 1=0). There is no prime, zeta, phi, or selected oscillator frequency in the Hamiltonian. Uniform microcanonical measure at total momentum zero is invariant by Liouville. Integrating the momenta on the (N-1)-dimensional zero-sum subspace gives angle marginal proportional to (E-V(q))_+^((N-3)/2) and, conditional on q with V<E, uniform momentum sphere of radius sqrt(2(E-V)). The numerical initialization uses finite Metropolis chains targeting this marginal, not asserted equilibrium or independent exact Gibbs draws.

Stronger than generic numerical coherence: if E<2 (at P=0), no single bond can reach an odd multiple of pi since that bond alone would cost 2. More generally subtract conserved center kinetic energy P^2/(2N) and apply the same result if residual E_rel<2. In that regime each lifted difference stays within one interval [2pi k-alpha,2pi k+alpha] with alpha=acos(1-E_rel). Thus for every edge and any observation length L>0,
 |(q_i(L)-q_i(0))/L - (q_j(L)-q_j(0))/L| <= 2 alpha/L.
 Along any graph path this bound adds; using sum_i qdot_i=P yields
 |(q_i(L)-q_i(0))/L - P/N| <= (2 alpha/(N L)) sum_j dist_G(i,j).
Consequently *all* infinite-time mean rotation frequencies are exactly P/N, or zero for P=0, regardless of ring or rewired graph. This is topological no-slip locking, not phase alignment or proof that instantaneous oscillations share one frequency. E_rel>=2 merely removes this sufficient obstruction; it is not a proven unlocking transition. The global rigid rotation separates exactly since V depends on differences. Linearize near all q_i equal: relative qddot=-B^T B q, so the independently derived internal frequencies are sqrt(nonzero graph-Laplacian eigenvalues) in units sqrt(J/I). At fixed finite graph and low-energy initial conditions in the equal-angle component, the linearized motion approximates the nonlinear one over finite time; no assertion of uniformly small errors at infinite time or all low-energy winding sectors. For small E on this fixed graph, potential Taylor error is O(sum_edges |(Bq)_principal|^4); leading finite-time harmonic approximation follows from smooth ODE dependence.

The actual signed velocity interference obeys an independent sum rule at each time. Define u_i=p_i-P/N. Then sum u_i=0, so 2 sum_(i<j) u_i u_j = -sum_i u_i^2 identically. For any common linear time window / Fourier transform A_i(omega) of u_i, the analogous complex identity 2 sum_(i<j) Re(A_i conjugate(A_j)) = -sum |A_i|^2 holds at every bin. Therefore the total uniform AC port is exactly dark even with perfect mean-rate locking, and graph-local cross terms need not vanish or have a unique sign. The same conserved cancellation holds for any fixed coupling graph and arbitrary E. Random independent phase replacement preserves individual bin powers but destroys this sum rule in general: expected cross power is zero, so it is a diagnostic comparison of readouts, not another physical trajectory conserving P. This separates actual signed cancellation from a coincidence of mean rotation frequencies. No golden-specific coefficient is selected. For generic power-law kinetic or edge Hamiltonians the exact zero-sum momentum port persists when global shift symmetry holds and measured signal is momentum, but the velocity identity above assumes identical quadratic inertias; no extension to unrelated nonlinear dynamics claimed.

### Executed local certificate

OPENBLAS_NUM_THREADS=1 python /tmp/psi7.py, exit 0. 16 identical rotors, 32 edges, periodic ring with first/second neighbors vs seeded 4-regular rewiring (both connected, diameters 4 and 3). E=1,32,128 dimensionless, P=0. 18 base conservative nonlinear trajectories (3 initializations for each energy/graph), 6 matched-initial-condition timestep refinements and 6 uncoupled controls with total kinetic energy rescaled to same E. Each integrates to t=256 with velocity Verlet dt=.025 or .0125; sampled every .1. Measured finite-time endpoint drift SD, total sampled crossings of odd-pi bond boundaries (at step resolution), max absolute endpoint bond displacement (NOT a maximum over the entire trajectory), AC velocity power fraction within two angular-frequency bins of graph linear frequencies (Hann window, per-rotor mean subtraction), signed graph-neighbor covariance, random-phase surrogate cross-power mean, relative sampled energy drift and absolute momentum drift. The phase surrogate uses the windowed spectrum, not exactly the same weighting as the unwindowed covariance. 32 random phase draws per meaningful AC spectrum. Free trajectories have exactly constant velocities and no genuine AC signal: ignore FFT/covariance values dominated by roundoff, even where implementation emits finite numbers. No CI, experimental hardware, interval enclosure, mixing proof or stationary high-energy chaos claims.

| graph | E | finite-time rotation-rate SD (3 base seeds range) | bond slips (range) | linear-frequency band fraction (range) | signed neighbor covariance (range) |
|---|---:|---:|---:|---:|---:|
|ring|1|.0005274-.0009886|0|.9989495-.9990437|-.07102 to -.06273|
|rewired|1|.0007916-.0010515|0|.9926420-.9974695|-.18482 to .11899|
|ring|32|.08869-.15976|548-602|.16169-.22285|-.11099 to -.06325|
|rewired|32|.06528-.12714|609-672|.31917-.33449|-.07032 to -.04370|
|ring|128|2.86875-3.17777|5182-6005|.02465-.04361|-.30477 to -.19477|
|rewired|128|2.49086-2.95517|4623-5213|.03043-.04778|-.30682 to -.11880|

Matched free drift SD exactly sqrt(2E/N)=.353553,2,4 (up to floating point). Free slip counts ring 601/3429/6858 and rewired 480/2972/5944 for the same three energies, respective seed 0. Refined low energy band fractions .99904169 ring, .99734813 rewired; all low-energy runs including refinement have zero counted slips. Refined E=32 fractions .16444977,.33249107 and E=128 fractions .03387559,.04090841. High-energy counts and drifts are not pointwise convergent over this long chaotic trajectory; only qualitative distinction is reported. Across coupled trajectories max sampled relative energy drift 4.024e-4 (coarse) and 9.434e-5 (fine), max absolute P drift 6.795e-13. All executed conservation and low-energy no-slip assertions passed. Random-phase mean for coupled cases has absolute value at most .01293 (32 draws each, not a statistical significance test). Ring linear spectrum exhibits degeneracies broken by rewiring; low-frequency eigenvalues .738027 (ring), 1.071791 (rewired) before square root. Frequency band coverage is geometry-specific; not a test against zeta spacings or a universal statement about nonlinear spectra. No selected energies from zeta or prime data; the three E values are nondimensional regime controls, not fitted constants.

Reproduction (same executed script):

~~~python
import numpy as np
from scipy.fft import rfft,rfftfreq
import networkx as nx
N=16
ring=nx.Graph();ring.add_nodes_from(range(N));ring.add_edges_from((i,(i+d)%N) for i in range(N) for d in [1,2])
graphs={'ring':ring,'rewired':nx.random_regular_graph(4,N,seed=20261202)}

def setup(G):
 B=np.zeros((G.number_of_edges(),N))
 for k,(i,j) in enumerate(G.edges):B[k,i]=1;B[k,j]=-1
 return B

def potential(B,q):return np.sum(1-np.cos(B@q))

def sample(B,E,seed):
 rng=np.random.default_rng(seed);q=np.zeros(N);V=0.;accepted=0
 for k in range(20000):
  i=rng.integers(N);r=q.copy();r[i]+=rng.uniform(-1,1)*min(1,np.sqrt(E/N)*2);v=potential(B,r)
  if v<E and np.log(rng.random())<min(0,(N-3)/2*np.log((E-v)/(E-V))):q=r;V=v;accepted+=1
 p=rng.normal(size=N);p-=p.mean();p*=np.sqrt(2*(E-V)/np.dot(p,p));return q,p,accepted/20000

def run(B,q0,p0,E,dt,coupled=True):
 q=q0.copy();p=p0.copy();tmax=256.;steps=round(tmax/dt);stride=round(.1/dt);assert abs(stride*dt-.1)<1e-12
 if not coupled:p*=np.sqrt(2*E/np.dot(p,p))
 def f(q):return -B.T@np.sin(B@q) if coupled else np.zeros(N)
 a=f(q);drift=0.;momentum=0.;slips=np.zeros(len(B),dtype=int);last=np.floor((B@q+np.pi)/(2*np.pi));ps=[];qs=[]
 for k in range(steps+1):
  if k%stride==0:
   en=.5*p@p+(potential(B,q) if coupled else 0.)
   drift=max(drift,abs(en/E-1));momentum=max(momentum,abs(p.sum()));ps.append(p.copy());qs.append(q.copy())
  if k==steps:break
  p+=.5*dt*a;q+=dt*p;a=f(q);p+=.5*dt*a
  now=np.floor((B@q+np.pi)/(2*np.pi));slips+=abs(now-last).astype(int);last=now
 ps=np.array(ps);qs=np.array(qs);mean=(q-qs[0])/tmax
 d=B@(q-qs[0]);assert drift<.003 and momentum<1e-9
 if coupled and E<2:assert slips.sum()==0 and np.max(abs(d))<=2*np.arccos(1-E)+1e-8
 sig=ps-ps.mean(axis=0);win=np.hanning(len(ps));S=np.abs(rfft(sig*win[:,None],axis=0))**2;w=2*np.pi*rfftfreq(len(ps),.1)
 eig=np.linalg.eigvalsh(B.T@B);freq=np.sqrt(np.maximum(eig[1:],0));near=np.min(abs(w[:,None]-freq),axis=1)<=2*(w[1]-w[0]);power=S[1:].sum();frac=S[near].sum()/power if power>1e-20 else np.nan
 ii,jj=np.nonzero(B==1)[1],np.nonzero(B==-1)[1];cross=2*np.sum(sig[:,ii]*sig[:,jj]);diag=np.sum(sig[:,ii]**2+sig[:,jj]**2);coh=cross/diag if diag>1e-20 else np.nan
 rng=np.random.default_rng(17);A=rfft(sig*win[:,None],axis=0)[1:];den=np.sum(abs(A[:,ii])**2+abs(A[:,jj])**2);rc=[]
 if den>1e-20:
  for _ in range(32):
   C=A*np.exp(1j*rng.uniform(0,2*np.pi,A.shape));rc.append(2*np.real(np.sum(C[:,ii]*C[:,jj].conj()))/den)
 return [float(np.std(mean)),int(slips.sum()),float(np.max(abs(d))),float(frac),float(coh),float(np.mean(rc)) if rc else np.nan,float(drift),float(momentum)]

if __name__=='__main__':
 for name,G in graphs.items():
  assert nx.is_connected(G) and G.number_of_edges()==32
  B=setup(G);print('graph',name,'diam',nx.diameter(G),'eig',np.linalg.eigvalsh(B.T@B),flush=True)
  for E in [1.,32.,128.]:
   for seed in [0,1,2]:
    q,p,acc=sample(B,E,20261202+seed);print('sample',name,E,seed,acc,potential(B,q),flush=True)
    print('run',name,E,seed,'coupled',run(B,q,p,E,.025),flush=True)
    if seed==0:
     print('refine',name,E,seed,run(B,q,p,E,.0125),flush=True)
     print('free',name,E,seed,run(B,q,p,E,.025,False),flush=True)
~~~

### Falsifiable measurement and manager handoff / RESUME HERE

In a calibrated array of frictionless coupled torsional rotors with fixed J,I and no external torque, measure actual lifted angle increments, total relative energy, and both uniform and differential velocity readouts. For E_phys-P_phys^2/(2NI)<2J, edge rate differences must shrink at least as 2 alpha / observation time (physical angular rate units), even while the uniform AC port vanishes and differential ports have spectral power. At matched energy and topology budget, low-amplitude relative spectral peaks should move with the graph Laplacian under rewiring. These are model-specific predictions, not a new physical law. Friction, unequal inertia, externally driven channels, energy preparation, periodic-boundary topology and finite sensitivity must be controlled. The results rule out *this* bounded no-slip collective rotation mechanism as a generator of distinct mean prime-log rates; they do not rule out nonlinear internal spectra in general, all interacting rotor models, or RH-as-physics. No independent arithmetic selection or substantial new physical discovery. No routine user notification. Retire this simple rotor locking route as primary arithmetic generator; retain exact conservation and observable distinctions. Next action: consult manager board for a distinct physical generator; if none, investigate whether local energy-conserving rotor *phase-slip events* admit an autonomous renewal law with a stable nontrivial recurrence spectrum, explicitly distinguishing event durations from count labels, and compare with shuffled-event controls; do not repeat coupling/energy sweeps or assume stationarity. No changes to BOARD, other lane files, old research, physical gates, protected workflows or schedules.


## Physics PSI8 — 2026-12-02: autonomous phase-slip correlations and topological noise suppression

Status: OPEN physical identification; exact scoped result and executed local experiment. Root AGENTS and continuity (61459cfddab270c187cf628ed60b84749d290a0c) read; manager P-M9 BOARD 4dc838a31eb7c98e4e7b644fe98684870863676f assigns phase slips, renewal statistics, shuffled durations, not another mean-locking sweep. Prior PSI7 lane blob 9e0b07e2f9c3da11202338aefba27a97887ff31b; full historical transcripts not independently retrieved. No arithmetic labels, primes, zeta or golden ratio in dynamics. No literature novelty asserted.

Hamiltonian on N identical nearest-neighbor cyclic rotors E=sum p_i²/2+sum(1-cos(q_i-q_(i+1))); qdot=p, pdot_i=sin(q_(i-1)-q_i)-sin(q_i-q_(i+1)). Physical t_phys=t sqrt(I/J), energy J E, p=P_phys/sqrt(IJ); E and total momentum conserved. Orient all edges cyclically. d_i=q_i-q_(i+1), k_i=floor((d_i+pi)/(2pi)), theta_i=d_i-2pi k_i. W=sum theta_i/(2pi)=-sum k_i is integer by telescoping. Net signed crossing count over a window C(a,b)=sum_i(k_i(b)-k_i(a))=W(a)-W(b), with consistent half-open endpoints. |W|<=N/2. Also 1-cos theta>=2 theta²/pi² (sin concavity on [0,pi/2]); Cauchy gives E>=8 W²/N. Therefore |C(a,b)|<=min(N,sqrt(N E/2)), independent of duration or unsigned event count. This is an exact topology-induced cancellation, not a physical energy threshold. Sampled signed counts are negative first differences of W; IF stationary second-order W has a spectral density S_W, S_C(omega)=4 sin²(omega/2) S_W(omega) for angular frequency per sample. No stationarity or finite S_W(0) assumed, hence no universal quadratic exponent inferred.

Control: for fixed event times and M signs ±1 with total S, randomly permute signs. A window with m events has exact E_shuffled[C²]=m+m(m-1)(S²-M)/(M(M-1)), M>1, since the mean product of two distinct sampled signs is (S²-M)/(M(M-1)). Approximately linear in m for m<<M and bounded S, unlike the bounded true count. Permutation preserves total count and unsigned times but need not obey intermediate winding constraints: a statistical readout control, not a physical trajectory. No logarithmic spectrum follows.

Executed locally OPENBLAS_NUM_THREADS=1 python /tmp/psi8.py, exit 0. N=16, E=16 and 64, three seeds each and one timestep refinement per E. T=1024, first 256 discarded. Uniform initial angles [-.5,.5], centered Gaussian momenta rescaled to exact E; not asserted equilibrium. Crossings assigned to end of step; paired substep crossings might be missed. Sampled endpoint identities exact. 64 permutations each of signed marks and within-bond waiting intervals. Lag correlation pooled after dividing each bond's intervals by its sample mean. Half-rates are a weak stationarity diagnostic only. Second moments (not centered variances) over all overlapping integer windows lengths 1,4,16,64,256. Monte Carlo means not confidence intervals.

E, seed suffix, dt; events; half-rates; waiting lag (shuffled lag); actual C²; shuffled C²:
16,02,.025;543;.7057,.7083;.05344(-.03190);[.6576,1.4588,1.3984,1.4128,1.3450];[.7000,2.8060,11.3527,40.2166,100.0701]
16,03,.025;549;.7005,.7292;.01361(-.03195);[.6576,1.5242,1.3652,1.4397,1.4133];[.7166,2.8770,11.4655,43.2055,125.2333]
16,04,.025;561;.7526,.7083;-.04334(-.02809);[.6549,1.2706,1.1740,1.1475,1.2144];[.7327,2.9087,11.5696,46.2402,143.4553]
16,02,.0125;562;.7214,.7422;.03800(-.02910);[.6120,1.1464,1.0505,1.1475,1.1248];[.7271,2.8662,11.2362,42.2372,122.7706]
64,02,.025;3972;5.4714,4.8724;.20014(-.00679);[2.4036,2.3490,2.3121,2.4000,2.2339];[5.2283,20.9967,83.1414,311.1402,900.3979]
64,03,.025;5434;7.2969,6.8542;.22107(-.00587);[2.3411,2.2118,2.1620,2.2014,2.4503];[7.1522,28.4494,112.6449,418.7183,1200.5257]
64,04,.025;4384;5.6901,5.7266;.20553(-.00484);[1.7370,2.1020,2.0372,1.9844,1.8577];[5.7419,22.5228,86.0957,317.1566,885.1742]
64,02,.0125;5025;6.4297,6.6562;.10861(-.00439);[2.9674,2.7163,2.7052,2.6099,2.6335];[6.5444,25.7984,99.6171,361.6312,1073.6210]

At length 256, actual second moments <2.634 vs shuffled >100. Predicted by topology, not a new physical law. Observed W spans [-2,2] at E16 and [-4,4] at E64 across runs. Max sampled relative energy drift .00051542 coarse/.00008090 refined; max momentum magnitude 4.30e-13. All executed count/conservation assertions passed. High-energy counts and lag change substantially with refinement, so no converged renewal spectrum, no stationary distribution or universal rate. At most a finite-time indication against simple iid intervals at high E. No direct prime spacing test justified. Power-law control is the approximately linear window second moment of shuffled signs, not an assertion about waiting-tail exponent. No CI or lab claim.

Reproduction (executed algorithm):
~~~python
import numpy as np
N=16
def run(E,seed,dt=.025,T=1024.):
 rng=np.random.default_rng(seed);q=rng.uniform(-.5,.5,N);p=rng.normal(size=N);p-=p.mean()
 def b(q):return q-np.roll(q,-1)
 def V(q):return np.sum(1-np.cos(b(q)))
 def force(q):s=np.sin(b(q));return np.roll(s,1)-s
 p*=np.sqrt(2*(E-V(q))/np.dot(p,p));a=force(q);k=np.floor((b(q)+np.pi)/(2*np.pi)).astype(int)
 ev=[];w=[];err=0.;mom=0.;steps=round(T/dt);stride=round(1/dt)
 for i in range(steps+1):
  if i%stride==0:
   err=max(err,abs((.5*p@p+V(q))/E-1));mom=max(mom,abs(p.sum()));w.append(-k.sum())
  if i==steps:break
  p+=dt*a/2;q+=dt*p;a=force(q);p+=dt*a/2
  new=np.floor((b(q)+np.pi)/(2*np.pi)).astype(int);d=new-k
  assert np.max(abs(d))<=1
  if i*dt>=256:
   for j in np.flatnonzero(d):ev.append(((i+1)*dt,j,d[j]))
  k=new
 assert err<.003 and mom<1e-8 and max(abs(np.array(w)))<=N/2
 ev=np.array(ev);w=np.array(w)[256:];t=ev[:,0];j=ev[:,1].astype(int);s=ev[:,2].astype(int)
 assert s.sum()==w[0]-w[-1]
 bins=np.minimum(np.ceil(t-256).astype(int)-1,767);counts=np.bincount(bins,weights=s,minlength=768)
 assert np.array_equal(counts,-np.diff(w))
 def lagcorr(shuffle=False):
  x=[];y=[]
  for edge in range(N):
   z=np.diff(t[j==edge]);z=z/z.mean()-1
   if shuffle:rng.shuffle(z)
   x.extend(z[:-1]);y.extend(z[1:])
  return np.corrcoef(x,y)[0,1]
 def stats(c):
  cs=np.r_[0,np.cumsum(c)];return np.array([np.mean((cs[L:]-cs[:-L])**2) for L in [1,4,16,64,256]])
 controls=[];lc=[]
 for r in range(64):
  ss=rng.permutation(s);controls.append(stats(np.bincount(bins,weights=ss,minlength=768)));lc.append(lagcorr(True))
 rate=[np.sum(t<=640)/384,np.sum(t>640)/384]
 print('E seed dt',E,seed,dt,'events',len(t),'rate halves',np.round(rate,4),'lag',round(lagcorr(),5),'shuffle lag',round(np.mean(lc),5),'ms',np.round(stats(counts),4),'shuffle ms',np.round(np.mean(controls,axis=0),4),'winding range',w.min(),w.max(),'err',err,'mom',mom,flush=True)
 return err
for E in [16.,64.]:
 for seed in [20261202,20261203,20261204]:run(E,seed)
 run(E,20261202,.0125)
~~~

Manager handoff / RESUME HERE: In calibrated isolated rotor ring measure directed phase differences modulo 2pi, reconstruct W and signed crossings, and test exact bound at fixed total energy, alongside shuffled marks. Open chain (no cyclic constraint) useful further topology control; dissipative or driven ring requires separate energy bound. This is a generic cancellation mechanism, not arithmetic selection. No routine notification or decisive broad falsification. Retire this elementary winding mechanism as prime-log recurrence generator; keep as negative control. Manager to independently audit inequality, count conventions and interpretation. Next single action: consult board for a distinct physical generator; if no new assignment, explore autonomous energy-conserving wave pulse splitting with mobile scatterer backreaction and independently derived timing observable, no imposed arithmetic scales or repeat rotor sweeps. Prior work, other lanes, physical gates, protected workflows and schedules untouched.


## Physics PSI9 — 2026-12-02: reciprocal single-site wave scattering, parity bound and phase controls

Status OPEN physical identification, scoped exact model result, local numerical certificate. Read root AGENTS, continuity protocol, manager P-M9 board blob 4dc838a31eb7c98e4e7b644fe98684870863676f and previous PSI8 (same owned file). Board still assigns rotor event statistics, already delivered in PSI8; its RESUME HERE explicitly moves to reciprocal pulse splitting if no new assignment. No claim of literature novelty; full earlier conversations not independently retrieved. Separate from manager soliton collisions, two-resonator lane, and multiport routing. No prime, zeta or golden ratio input.

Positive Hamiltonian on reflection-symmetric fixed-end uniform chain j=-600,...,600, unit masses and nearest-neighbor springs, movable internal displacement y at j=0:
E= (sum p_j^2 + sum (q_(j+1)-q_j)^2)/2 + M v^2/2 + k0 y^2/2 + U(q_0-y).
Here p=qdot, v=ydot, M=2, k0=1/4. U=d^2/2, d^4/4, or their sum, no fit. Free control U=0, fixed-defect control y=0. Physical units: choose chain mass m, spring stiffness K, displacement scale a; t_phys=sqrt(m/K)t, E_phys=Ka^2 E, internal mass M m, tether stiffness k0 K, quartic coefficient K/a^2. The lattice spacing b independently determines long-wave speed b sqrt(K/m); finite lattice does not have a strict relativistic light cone. Equations qddot_j=q_(j-1)-2q_j+q_(j+1)-delta_(j0)U'(q_0-y), M yddot=U'(q_0-y)-k0 y. Energy conserved exactly by Hamilton equations. Fixed-end supports allow momentum exchange, no momentum conservation claimed.

Exact reflection decomposition q^+=(q+Rq)/2, q^-=(q-Rq)/2, R q_j=q_-j. Orthogonality in both chain quadratic energies follows because reflection commutes with stiffness and mass. q^-_0=0; force at central site is even, so odd dynamics is the homogeneous free chain exactly, even for arbitrary nonnegative nonlinear U. Thus E=E_- + E_+ + D, where D=M v^2/2+k0 y^2/2+U(q_0-y)>=0 and E_- separately conserved. For a pulse supported strictly on one half-chain, with q0=p0=y=v=0 and U(0)=0, reflected support is disjoint, and E_-(0)=E_+(0)=E/2. Hence D(t)<=E/2 for ALL time, independent of nonlinearity or resonance. More generally D(t)<=E-E_-(0). Two-sided equal coherent even inputs yield E_-=0, odd inputs E_-=E and D=0 exactly (zero initial defect). This is an energy-capture upper bound, not a universal half threshold, not the RH critical line. It arises from symmetry and preparation alone. Signed output interference: E_L and E_R on mirrored disjoint regions have identical even/odd diagonal terms and opposite cross term; summing cancels that cross term, while their difference measures it. Does not impose equality of left and right energies for one-sided input. In harmonic limit scattering amplitudes are frequency dependent; nonlinear backreaction changes the bright sector but cannot couple it to the dark sector. A second independent observable is the odd displacement trace, which must match free propagation identically; a symmetry-breaking site perturbation can invalidate the bound. No distinct arithmetic spectrum derived. Retain as a control against interpreting an isolated half fraction as arithmetic.

Executed locally OPENBLAS_NUM_THREADS=1 python /tmp/psi9.py and /tmp/psi9par.py (exit 0). 22 one-sided runs, six two-sided controls. Unitless t=400, dt=.1 and .05 refinements for each mobile potential at amplitude 2 (total energy 4). Pulse supported in j=-220..-20, Gaussian-envelope width 18, central wave number .45 rad/site, momentum chosen by continuum right-moving derivative relation (not exact unidirectional lattice wave); 3 random phase controls at equal energy use three carriers .30,.45,.60, so these change input bandwidth as well as phase, not a phase-only matched-power control. Boundaries beyond pulse travel during run. Peak D/E and mobile kinetic fraction sampled every .5, late energy outside |j|<=50 computed from half-bond energy attribution, core from 1-L-R (can be slightly negative from numerical energy error). No permanent trapping claimed. Max relative sampled total drift 2.792e-4, max relative odd energy drift 3.254e-4 in one-sided runs, refined max total drift 3.040e-5 and odd drift 6.479e-5. Two-sided parity tests max total drift 2.629e-4. No CI or hardware run claimed.

Selected numeric receipts (amplitude, kind: peak D/E, late left/right/core):
.5 free: 0, .000021/.999981/~0; .5 frozen: .065615,.563945/.436058/~0;
.5 linear: .085001,.053746/.946256/~0; .5 quartic: .101976,.087586/.885147/.027267; .5 mixed: .084920,.053706/.946297/~0.
2 free and frozen same normalized outcomes as .5; 2 linear: .085001,.053746/.946256/~0; 2 quartic: .149274,.173116/.824941/.001943; 2 mixed: .083837,.053157/.946845/~0.
Refined amp 2: linear .085001,.053746/.946255/~0; quartic .149273,.173150/.824939/.001911; mixed .083837,.053156/.946845/~0.
Random multicarrier seeds 1,2,3 at amp 2: linear peak .190309,.113455,.133118; late left .234937,.216165,.221753. Quartic peak .233718,.151354,.164955; late left .313749,.363823,.402082. Mixed peak .171569,.108156,.124383; late left .215702,.202149,.206962.
Even coherent two-sided amp 2: peak .170001 (linear), .245066 (quartic), .165774 (mixed). Odd two-sided: exactly 0 for all three, q0=0 throughout. All tested bound/conservation assertions passed. These values depend on preparation, not an approach to a universal half capture. No spectral inference from pulse counts.

Reproduction: unified equivalent script for the two executed variants (one-sided odd error here normalized to total energy instead of odd energy as in original one-sided script; multiply by 2 to recover quoted relative odd error; metrics unchanged).
~~~python
import numpy as np
N=1201; j=np.arange(N)-N//2; c=N//2
def run(kind,seed=0,dt=.1,amp=1.,parity=None):
 M=2.; k0=.25; rng=np.random.default_rng(seed)
 z=j+120.;env=np.exp(-(z/18)**2/2);env[abs(z)>100]=0
 if seed==0:
  q=env*np.cos(.45*z);p=env*(z/18**2*np.cos(.45*z)+.45*np.sin(.45*z))
 else:
  ks=np.array([.30,.45,.60]);ph=rng.uniform(0,2*np.pi,3)
  q=env*np.cos(z[:,None]*ks+ph).mean(axis=1)
  p=env*((z[:,None]/18**2)*np.cos(z[:,None]*ks+ph)+ks*np.sin(z[:,None]*ks+ph)).mean(axis=1)
 if parity is not None:q=q+parity*q[::-1];p=p+parity*p[::-1]
 scale=amp/np.sqrt(.5*(p@p+np.diff(q)@np.diff(q)));q*=scale;p*=scale
 y=v=0.
 def interaction(d):
  if kind=='free':return 0.,0.
  if kind in ('linear','frozen'):return .5*d*d,d
  if kind=='quartic':return .25*d**4,d**3
  if kind=='mixed':return .5*d*d+.25*d**4,d+d**3
  raise ValueError(kind)
 def accel(q,y):
  a=np.zeros(N);a[1:-1]=q[:-2]-2*q[1:-1]+q[2:]
  u,f=interaction(q[c]-y);a[c]-=f
  return a,0. if kind=='frozen' else (f-k0*y)/M
 def chain_energy(q,p):return .5*(p@p+np.diff(q)@np.diff(q))
 def metrics(q,p,y,v):
  u,_=interaction(q[c]-y);de=.5*M*v*v+.5*k0*y*y+u
  odd=chain_energy((q-q[::-1])/2,(p-p[::-1])/2)
  return chain_energy(q,p)+de,odd,de
 E0,O0,_=metrics(q,p,y,v);a,b=accel(q,y);drift=odrift=maxstore=maxkin=0.;maxq0=0.
 for it in range(round(400/dt)+1):
  if it%max(1,round(.5/dt))==0:
   E,O,D=metrics(q,p,y,v);drift=max(drift,abs(E/E0-1));odrift=max(odrift,abs(O-O0)/E0);maxstore=max(maxstore,D/E0);maxkin=max(maxkin,.5*M*v*v/E0);maxq0=max(maxq0,abs(q[c]))
  if it==round(400/dt):break
  p+=dt*a/2;v+=dt*b/2;q+=dt*p;y+=dt*v;a,b=accel(q,y);p+=dt*a/2;v+=dt*b/2
 E,O,D=metrics(q,p,y,v)
 d=.5*p*p;bond=.5*np.diff(q)**2;d[:-1]+=.5*bond;d[1:]+=.5*bond
 left=d[j<-50].sum()/E0;right=d[j>50].sum()/E0;core=1-left-right
 assert abs(O0/E0-({None:.5,1:0.,-1:1.}[parity]))<1e-12 and drift<.003 and odrift<.003 and maxstore<1-O0/E0+.003
 print(kind,seed,dt,amp,parity,'peak_store',maxstore,'peak_mobile_kin',maxkin,'late_LRC',[left,right,core],'late_defect',D/E0,'energy_err',drift,'odd_err_total',odrift,'q0',maxq0)
for kind in ['free','frozen','linear','quartic','mixed']:
 for amp in [.5,2.]:run(kind,amp=amp)
for kind in ['linear','quartic','mixed']:
 for seed in [1,2,3]:run(kind,seed=seed,amp=2.)
 run(kind,dt=.05,amp=2.)
 for parity in [1,-1]:run(kind,amp=2.,parity=parity)
~~~

Manager handoff / RESUME HERE: calibrate mass-spring array, launch one-sided and equal-energy even/odd two-sided pulses, measure internal displacement, kinetic and elastic energy, both outgoing fluxes and odd-channel energy. Predict exact preparation-dependent cap; a calibrated violation at fixed symmetric boundary conditions falsifies this model, not RH. Damping, asymmetric junctions, pulse overlap, lattice dispersion and reflected boundary waves require controls. No substantial arithmetic physical discovery or decisive broad falsification; no user notification. Retain this generic parity mechanism as negative control. Next action: read manager board; if no new assignment, investigate independently generated delays in a symmetry-breaking reciprocal single junction with no imposed delay ladder, explicitly comparing the measured delay distribution to power-law and matched-spectrum random controls; no repeat parity or rotor sweeps. Old project, gates, workflows, board and schedules untouched.


## Physics PSI10 — 2026-12-02: asymmetric reciprocal junction, delay sum rule and logarithmic frequency inversion

Status OPEN physical identification; scoped exact model derivation and local executed tests. Manager P-M11 board blob 668701a6dd860b5492a6c7b20cfb7e1e675893a4 explicitly assigns asymmetric single junction delay distributions, power-law and matched-spectrum random controls. Root AGENTS and docs/CONTINUITY_PROTOCOL read; PSI9 prior parity result inspected in owned file. Prior conversations in current context used; full 23 Nov–1 Dec transcripts not newly recovered. Separate RH lane, no Cathedral changes. No claim of literature novelty; two coupled oscillators and rational scattering are standard. No primes, zeta, phi or fitted parameters input to physical model.

Model: two ideal semi-infinite nondispersive tensioned strings meeting at displacement q, positive characteristic transverse impedances Z_L,Z_R (tension / wave speed), point mass M with positive tether K, and independent side mass m at displacement y connected by spring k. All masses and springs strictly positive. Local energy E_D=(M qdot²+m ydot²+K q²+k(q-y)²)/2. String energy includes kinetic and tension terms integrated over length. Flux balance gives dE_D/dt=Σ Z_j(a_j²-b_j²) for real incident and outgoing junction velocities a_j,b_j with qdot=a_j+b_j. Derive force Σ Z_j(a_j-b_j), M qddot+Kq+k(q-y)=force, m yddot=k(q-y). No momentum conservation claimed because tether and supports. Real physical time measured in sqrt(m0/k0) using chosen base mass m0 and stiffness k0; Z in sqrt(m0 k0); angular frequency inverse time; delay time; energy k0 times squared displacement unit. Strings are lossless, apparent damping is outgoing radiation into leads.

At Laplace s, impedance D(s)=M s+K/s+km s/(k+m s²). Write Z=Z_L+Z_R, u=(sqrt(Z_L),sqrt(Z_R))^T/sqrt(Z). For power-normalized incoming amplitudes the scattering matrix is S=-I+(1+B)uu^T, B=(Z-D)/(Z+D). For exp(i omega t), D=iX with X=M omega-K/omega+km omega/(k-m omega²). X'=M+K/omega²+km(k+m omega²)/(k-m omega²)²>0. S unitary and reciprocal for real omega, and the bright eigenphase delay tau=-d arg(B)/d omega=2 Z X'/(Z²+X²). Dark eigenvalue -1 independent of frequency. Even when impedances differ, the rank-one junction imposes fixed bright/dark axes; asymmetry changes their weights, not intrinsic delay at fixed total impedance. This is not repeating a half capture bound: the observable here is full outgoing energy centroid and frequency-integrated eigenphase delay. Delays measured at junction after subtracting external flight time.

Exact limits tau(0)=2Z/K, tau(omega0)=4Z/k (removable impedance pole at omega0=sqrt(k/m)), tau~2Z/(M omega²) as omega→infinity. X runs strictly from -infinity to +infinity in each of (0,omega0),(omega0,infinity); consequently integral tau d omega=2pi in EACH interval, and total 4pi. This is a winding sum rule with finite spectral delay area, not a half-energy threshold or arithmetic law. For any fixed positive parameters tau is bounded, smooth after pole removal, and sampled delay distributions depend on frequency weighting. No scale-free unbounded time-delay tail at fixed parameters. Outgoing free relaxation has denominator P(s)=Mm s^4+Zm s^3+(Mk+Km+km)s²+Zk s+Kk. Its roots strictly left of imaginary axis: positive local energy decreases at rate -Z qdot², precluding positive real-part eigenvalues; an undamped imaginary mode would have qdot=0 and then zero y for nonzero omega, while positive stiffness excludes omega=0. Thus any junction transient is finite exponential-polynomial, not an infinite logarithmic spectral ladder. This does not cover infinite internal degrees, dispersive leads, nonlinear or moving junctions.

For square-integrable real pulses with finite time moments and zero initial stored energy, Parseval applied to Fourier convention exp(-i omega t) gives sum of outgoing energy-weighted centroids minus input centroid = integral A† Q A d omega / integral A† A d omega, Q=i S† S'=tau uu^T. For purely left input A=(a,0), this equals r times spectral average tau, r=Z_L/Z. Independent of spectral phase, not independent of spectral amplitude. Each individual port centroid need not obey this formula. A physically discriminating test: hold Z and all internal parameters fixed, vary r, and measure both outgoing energy fluxes and their combined first time moment; prediction linear in r even with arbitrary chirped input. No physical apparatus executed.

Additional exact structure, derived before comparing to phi: impose matched uncoupled frequency K/M=k/m=omega0². Then X(omega0²/omega)=-X(omega); differentiate to obtain tau(omega0²/omega)*omega0²/omega²=tau(omega). The log-frequency delay density omega*tau(omega) is exactly reflection-even about ln omega0, with each side area 2pi. Conversely X inversion antisymmetry requires K=M omega0² (the side-oscillator term already changes sign). Matching is a physical constraint, not a universal law. The bright phase crosses +1 at undamped normal modes Omega_- and Omega_+, given by Omega_±/omega0=(sqrt(4+r_m)±sqrt(r_m))/2, r_m=m/M. Product Omega_- Omega_+=omega0². This follows by solving determinant of the mass-weighted conservative stiffness matrix; no impedance parameter in these two phase crossings. Equal masses r_m=1 yield normalized modes (phi^-1,phi) as an output, not an input. Unequal masses continuously change ratio, and detuning the uncoupled frequencies breaks the inversion symmetry. This generates two reciprocal logarithmic offsets with no prime labels; no prime-log ladder or zeta spectrum, no evidence that RH is the associated law. Distinct from Fibonacci A² analogy: these are actual model eigenfrequencies with dimensions and a flux-phase observable. It is an elementary known oscillator mechanism, not a new fundamental result.

Executed local CPU Python /tmp/psi10.py and /tmp/psi10_duality.py, both exit 0; no CI/hardware claim. 3 deterministic +16 seeded positive random parameter sets; numerical quadrature of tau over both intervals, 10,000 log-spaced frequencies, unit modulus and pole checks. All 19 area integrals agreed with 4pi within 7e-13, all poles strictly damped, high-frequency tau*omega²/(2Z/M) within 1.89e-5 of 1 at omega=1000. For base M=m=k=K=1,Z=2 effective decade slopes over .01.. .1, .1..1,1..10,10..100,100..1000: .008555,.292388,-2.292388,-2.008555,-2.000086. This is low-frequency plateau, resonant structure, then generic inertia power -2, not a single logarithmic or power hierarchy. For 5 ratios r=.1,.25,.5,.75,.9 and 33 pulses each (one zero phase +32 seeded smooth randomized phases), matched amplitude spectrum, 65536 samples dt=.025, predicted bright spectral mean delay 4.825543324595061. Measured combined centroid shifts .482554319835,1.206385799588,2.412771599175,3.619157398763,4.342988878516; max prediction residual 1.137e-7, max energy error 4.45e-16, max outer-window energy fraction 1.265e-8 (finite FFT window limits precision). Random phases changed temporal waveform but preserved spectrum. Phase-invariance is an exact theorem, these computations consistency tests. Detuning and mass-ratio controls: r_m=.25,.5,1,2,4 gave reciprocal modes [.78077641,1.28077641], [.70710678,1.41421356], [.61803399,1.61803399], [.51763809,1.93185165], [.41421356,2.41421356]. Max log-density reflection error 7.82e-13. At r_m=1 and K/(M omega0²)=.5,.8,1.2,2, relative max inversion residual .95987,.80073,.79431,.98803. Thus golden values and exact log inversion are conditional, not robust against generic material detuning.

Reproduction, combined core of executed scripts (prints all controls):
~~~python
import numpy as np
from scipy.integrate import quad
def bright(w,M,m,k,K,Z):
    A=w*(k-m*w*w)
    B=(M*w*w-K)*(k-m*w*w)+k*m*w*w
    return (Z*A-1j*B)/(Z*A+1j*B)
def delay(w,M,m,k,K,Z):
    A=w*(k-m*w*w); Ap=k-3*m*w*w
    B=(M*w*w-K)*(k-m*w*w)+k*m*w*w
    Bp=2*M*w*(k-m*w*w)-2*m*w*(M*w*w-K)+2*k*m*w
    return 2*Z*(A*Bp-B*Ap)/(Z*Z*A*A+B*B)
def poles(M,m,k,K,Z):
    return np.roots([M*m,Z*m,M*k+K*m+k*m,Z*k,K*k])
rng=np.random.default_rng(20261202)
for pars in [(1,1,1,1,2),(2,1,3,.5,2),(1,3,.5,2,1)]+[tuple(np.exp(rng.uniform(-1,1,5))) for _ in range(16)]:
    M,m,k,K,Z=pars; w0=np.sqrt(k/m); p=poles(*pars)
    area=quad(lambda w:delay(w,*pars),0,w0,epsabs=1e-10)[0]+quad(lambda w:delay(w,*pars),w0,np.inf,epsabs=1e-10)[0]
    w=np.geomspace(.001,1000,10000); d=delay(w,*pars)
    assert max(p.real)<0 and min(d)>0 and abs(area-4*np.pi)<1e-7
    assert max(abs(abs(bright(w,*pars))-1))<1e-12
    assert abs(delay(w0,*pars)-4*Z/k)<1e-10
    print(pars,max(p.real),area,np.quantile(d,[0,.5,1]),d[-1]*w[-1]**2/(2*Z/M))
pars=(1.,1.,1.,1.,2.); N=65536; dt=.025
t=(np.arange(N)-N//2)*dt; w=2*np.pi*np.fft.fftfreq(N,dt)
S=bright(w,*pars); tau=delay(w,*pars)
amp=np.exp(-((abs(w)-1.35)/.40)**2/2); amp[0]=amp[N//2]=0
freqs=np.array([.23,.71,1.37,2.09,3.17]); weights=amp**2
mean_tau=np.sum(weights*tau)/sum(weights)
def ffttime(a):return np.fft.fftshift(np.fft.ifft(a)).real
def energy(a):return np.sum(a*a)
def cent(a):return np.sum(t*a*a)/energy(a)
for r in [.1,.25,.5,.75,.9]:
    errors=[]; conservation=[]; boundary=[]; shifts=[]
    for seed in range(33):
        phase=np.zeros_like(w) if seed==0 else np.sin(w[:,None]*freqs)@rng.uniform(-2,2,len(freqs))
        a=amp*np.exp(1j*phase); x=ffttime(a)
        y=ffttime(a*(-1+r*(1+S))); z=ffttime(a*np.sqrt(r*(1-r))*(1+S))
        E=energy(x); c=(energy(y)*cent(y)+energy(z)*cent(z))/E-cent(x)
        conservation.append(abs((energy(y)+energy(z))/E-1));errors.append(abs(c-r*mean_tau));shifts.append(c)
        boundary.append(sum(np.sum(v[abs(t)>t.max()*.8]**2) for v in [x,y,z])/E)
    print(r,min(shifts),max(shifts),r*mean_tau,max(errors),max(conservation),max(boundary))
    assert max(errors)<1e-6 and max(conservation)<1e-12
for lo,hi in [(.01,.1),(.1,1),(1,10),(10,100),(100,1000)]:
    print(lo,hi,np.log(delay(hi,*pars)/delay(lo,*pars))/np.log(hi/lo),quad(lambda w:delay(w,*pars),lo,hi)[0])
x=np.linspace(-5,5,10001); w0=1.7; M=2.; Z=.8
for r in [.25,.5,1,2,4]:
    m=r*M;k=m*w0*w0;K=M*w0*w0; pars=M,m,k,K,Z
    w=w0*np.exp(x); q=w*delay(w,*pars);err=max(abs(q-q[::-1]))
    modes=np.sqrt(np.sort(np.linalg.eigvals([[(K+k)/M,-k/M],[-k/m,k/m]])))
    expected=w0*np.array([(np.sqrt(4+r)-np.sqrt(r))/2,(np.sqrt(4+r)+np.sqrt(r))/2])
    assert max(abs(modes-expected))<1e-12 and err<1e-10
    assert max(abs(bright(modes,*pars)-1))<1e-12
    print(r,modes/w0,err)
for detune in [.5,.8,1.2,2]:
    m=M;k=m*w0*w0;K=detune*M*w0*w0;pars=M,m,k,K,Z
    w=w0*np.exp(x);q=w*delay(w,*pars);err=max(abs(q-q[::-1]))/max(q)
    print(detune,err);assert err>.01
~~~

Manager handoff / RESUME HERE: test delay area and log-frequency inversion in a calibrated mass/spring junction with two different string impedances. Inversion requires matching uncoupled frequencies, phi additionally equal masses; test detuning and unequal mass controls. Ordinary inertia produces omega^-2 tail; finite rational scatterer cannot independently generate an infinite hierarchy. No discovery of RH physics, no notification requested. Retain as negative/control example of physical reciprocal log modes; do not repeat parameter sweeps. Next action consult board; if no assignment, investigate a distributed continuum of independently specified internal elastic modes, measuring actual port spectral weight and checking whether a nonrational memory kernel emerges from geometry rather than a prepared log ladder. No edits to manager board, protected workflows, old physical gates, other lanes or schedules.


## Physics PSI11 — 2026-12-02: continuum port memory, exact finite-size echo and noncommuting limits

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated ordinary harmonic-chain model, OPEN for RH-as-physics. Manager P-M12 board blob 7b17a2e90ceea8d3722d742a3ea8949e73d852e7 assigns distributed elastic internal modes, actual port weight, nonrational memory vs finite junction without log ladder. Root AGENTS (8db0201d), continuity protocol (61459cfd), board, and previous PSI10 in owned file (f1d8b05c) consulted. PSI10 finite two-oscillator rational response and conditional reciprocal golden modes are prior evidence, not repeated here. Full older conversations not newly retrieved; current user directive and recovered context used. The separate RH lane does not alter Cathedral native operators, gates, registry, or workflows. The semi-infinite harmonic bath is a standard Rubin-type model (related background DOI 10.1103/PhysRevA.85.042318 and 10.1103/PhysRevA.89.022109); no literature novelty claim.

**Independent dynamics and dimensions.** Identical mass m, spring stiffness k, lattice spacing a; fixed far end at site N+1; boundary port q_0(t); initially resting internal sites 1..N. Internal equation m qddot_j=k(q_(j-1)-2q_j+q_(j+1)). The physical energy is sum m qdot_j²/2 plus all N+1 spring energies k(q_(j+1)-q_j)²/2; its derivative is precisely k(q_0-q_1) qdot_0, the incoming boundary power. If the port is a dynamical oscillator, its reciprocal force is -k(q_0-q_1), so the combined closed system conserves energy. Our executed probe prescribes q_0 and explicitly accounts for its work; not spontaneous arithmetic selection. Set t in units sqrt(m/k), displacement in an arbitrary unit, energy in k times displacement-unit squared. The maximum group speed is a sqrt(k/m); no prime, zeta, golden frequency, amplitude, or fitted exponent in the dynamics.

In dimensionless units, let L=N+1, theta_j=pi*j/L, omega_j=2sin(theta_j/2), w_j=(1+cos(theta_j))/L. Orthogonal sine eigenvectors have squared port coupling b_j²=2 sin²(theta_j)/L, and w_j=b_j²/omega_j². The static spring stiffness is 1/L (linear static profile). Solving the forced normal coordinates gives the causal velocity-to-force impedance Z_N(s)=(1/L)/s+sum_j w_j s/(s²+omega_j²), Re(s)>0. This follows directly from [1-sum b_j²/(s²+omega_j²)]/s, using sum w_j=1-1/L. Hence its causal kernel K_N(t)=1/L+sum_j w_j cos(omega_j t) for t>=0. Physical kernel multiplying velocity in convolution is k K_N(sqrt(k/m)*t).

For the semi-infinite chain the bounded spatial solution is q_j=q_0 r^j, r=(2+s²-s sqrt(s²+4))/2, analytic branch selected by decay for Re(s)>0; impedance Z(s)=(1-r)/s=(sqrt(s²+4)-s)/2. This is nonrational, unlike PSI10. In the limit L->infinity, port frequency density from the Riemann sum is g(omega)=sqrt(4-omega²)/pi on [0,2], zero outside, normalized to one. Its cosine transform is K(t)=J_1(2t)/t (K(0)=1); it also follows from the impedance Laplace transform. The real frequency impedance on the propagating band is sqrt(4-omega²)/2 and vanishes outside; this is radiative energy transfer into the chain, not microscopic dissipation. The bulk density of modes alone is not the actual port density. Uniform impedance scaling or frequency unfolding cannot recover this distinction.

**Signed cancellation and the order of limits.** Large t asymptotic K(t)=cos(2t-3pi/4)/(sqrt(pi)*t^(3/2))+O(t^(-5/2)), hence integral_T^infty K² dt=1/(4pi*T²)+O(T^(-3)); expand cos² and integrate its oscillatory term by parts. The smooth cutoff weight, not a prime-log spectrum, produces this decay. For finite N the frequencies are positive and distinct, so Cesaro mean over t>=0 of K_N² equals L^(-2)+(1/2)sum w_j²=3/(4L), exactly (sum cos theta_j=0, sum cos² theta_j=(N-1)/2). Thus every finite bath's unweighted squared-kernel tail integral diverges despite its positive conserved energy. This is not a claim about RH or its arithmetic tail criterion. Infinite-volume and long-time limits cannot be interchanged when inferring a decay law from a finite oscillator experiment.

**Exact reflected echo.** K_N is the 2L-point periodic trapezoid average of f(theta)=(1+cos theta)cos(2t sin(theta/2)); f is even and 2pi-periodic, endpoint weights give the above static term. Jacobi-Anger expansion yields complex Fourier coefficient c_0=J_0(2t)+J_2(2t)=K(t), c_m=J_(2m)(2t)+(J_(2m-2)(2t)+J_(2m+2)(2t))/2 for m>=1. Discrete orthogonality gives the exact image sum
K_N(t)-K(t)=sum_(ell>=1)[2 J_(4L ell)(2t)+J_(4L ell-2)(2t)+J_(4L ell+2)(2t)].
The series converges absolutely at fixed t by the Bessel power series. For any fixed 0<delta<2, 0<=t<=(2-delta)L, the bound |J_n(z)|<=exp(-n alpha+z sinh alpha) follows by shifting the Fourier coefficient contour (or Laurent coefficient on radius exp(alpha)). Choose alpha>0 small enough that (1-delta/2)sinh alpha<alpha. Summing the resulting geometric bound over ell proves uniform exponentially small pre-return error O_delta(exp(-c_delta L)). It is a dispersive wavefront approximation, not strict finite propagation in this lattice. At the ballistic round trip t=2L, ell>=2 terms are exponentially small and the standard Bessel turning-point asymptotic J_(n+j)(n)~2^(1/3) Ai(0)n^(-1/3) for fixed integer j gives
lim_(L->infty) L^(1/3) [K_N(2L)-K(2L)] = 4*(1/2)^(1/3)*Ai(0) = 1.1271438124394875.
Physical echo time 2(N+1)sqrt(m/k), amplitude in force kernel scaled by k. This is a concrete independently calibrated prediction with no logarithmic ladder, no arithmetic labels, and no arbitrary fitted constants. Echoes are generated by boundary geometry, with a distinct scaling from the infinite-chain algebraic tail and the finite-bath squared plateau. Standard wave physics; no evidence these identities describe zeta modes.

**Executed receipts, local Python NumPy/SciPy, both commands exit 0, not CI/hardware.** N=32,64,128,256,512 pre-return error on t<=.75N: 5.00e-16,6.86e-16,1.17e-15,2.07e-15,2.57e-15; max reflected difference within 1.9N<t<2.5N: .496267,.405302,.327487,.262773,.210100. Exact plateau 3/(4L) checked against finite weights. Numerically integrated continuum tail over [T,128T] with dt=.05: scaled 4pi*T² integral for T=8,16,32,64,128 = .947398,.987261,1.010639,1.000307,1.003822. Flat frequency density and normalized linear power density on [0,2] are controls with same bandwidth and mass; both have nonzero edge weight and T^(-1) squared-tail decay, not T^(-2). Their scaled T*integral at T=128 is .124044 and .496176, near theoretical 1/8 and 1/2 with upper-window truncation. Thirty-two seeded weight shuffles on the SAME 512-mode frequency spectrum (preserve total weight, static term, and infinite-time squared plateau) give RMS kernel difference vs continuum median .094030 on t in [0,100); 32 random-phase controls median .099820 (random phase is synthetic and generally violates even positive autocorrelation; not a passive physical port). No arithmetic signal or significance statistic asserted.

Bessel alias identity tested at N=32,64,128,256,512,1024,2048 on 1001 samples over [0,4L] using ell=1..11. Max measured residual 5.59e-14. Scaled first-return values 1.1255941,1.1265143,1.1268909,1.1270428,1.1271036,1.1271278,1.1271375 converge to the independently derived Airy constant.

Actual driven equations: N=128, compact displacement sin^4(pi*t/24)cos(c*t) on [0,24], otherwise zero. Six velocity-Verlet runs with c=.5,1.5,2.5 and dt=.02,.01. Integrated input work independently from boundary force times boundary velocity. Modal final energy = (1/2)sum w_j |integral qdot_0(t) exp(i omega_j t)dt|² (integration by parts and q_0 endpoint zero). At refined step measured final E=.89560806,4.56797115,.01062566 versus modal .89561098,4.56796018,.01061920; max relative work-energy residual 2.10e-5 at refined step; max relative modal mismatch .000609 (above-band very small energy case). Finite pulse linewidth creates nonzero above-band leakage; no strict zero for a compact pulse. Refinement decreases errors. No conservation of the driven bath alone asserted.

Reproduction (combined exact executable core; local CPU, OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.special import j1,jv,airy
from scipy.integrate import trapezoid
rng=np.random.default_rng(20261202)
def modes(N):
    theta=np.pi*np.arange(1,N+1)/(N+1)
    return 2*np.sin(theta/2),(1+np.cos(theta))/(N+1)
def kernel(t,w,a,dc=0):
    t=np.asarray(t); flat=t.ravel(); y=np.empty(len(flat))
    for i in range(0,len(flat),256): y[i:i+256]=dc+np.cos(flat[i:i+256,None]*w)@a
    return y.reshape(t.shape)
def exact(t):
    t=np.asarray(t); return np.divide(j1(2*t),t,out=np.ones_like(t,dtype=float),where=t!=0)
for N in [32,64,128,256,512]:
    w,a=modes(N); dc=1/(N+1)
    assert abs(a.sum()+dc-1)<1e-14
    assert abs(dc**2+a@a/2-3/(4*(N+1)))<1e-14
    t=np.linspace(0,3*N,3001); y=kernel(t,w,a,dc); d=y-exact(t)
    pre=max(abs(d[t<N*.75])); post=max(abs(d[(t>1.9*N)&(t<2.5*N)]))
    print('size',N,'pre',pre,'echo',post,'plateau',3/(4*(N+1)))
    assert pre<1e-10 and post>.01
for T in [8,16,32,64,128]:
    t=np.arange(T,128*T+.025,.05); yy=exact(t)
    flat=np.sin(2*t)/(2*t); linear=np.sin(2*t)/t+(np.cos(2*t)-1)/(2*t*t)
    print('tail',T,4*np.pi*T*T*trapezoid(yy**2,t), T*trapezoid(flat**2,t),T*trapezoid(linear**2,t))
N=512; w,a=modes(N); t=np.arange(0,100,.05); ref=exact(t); d=[];p=[]
for _ in range(32):
    q=kernel(t,w,rng.permutation(a),1/(N+1));d.append(np.sqrt(np.mean((q-ref)**2)))
    ph=rng.uniform(0,2*np.pi,N); q=np.cos(t[:,None]*w+ph)@a+1/(N+1);p.append(np.sqrt(np.mean((q-ref)**2)))
print('shuffle rms min median max',np.quantile(d,[0,.5,1]),'phase',np.quantile(p,[0,.5,1]))
def pulse(t,D,c):
    if not 0<t<D:return 0.,0.
    x=np.pi*t/D;s=np.sin(x)
    return s**4*np.cos(c*t),4*np.pi/D*s**3*np.cos(x)*np.cos(c*t)-c*s**4*np.sin(c*t)
def driven(N,dt,D,c):
    q=np.zeros(N);v=q.copy();a=q.copy();work=0.;last=0.
    def accel(q,b):return np.r_[b,q[:-1]]-2*q+np.r_[q[1:],0.]
    for j in range(round((D+30)/dt)):
        tt=(j+1)*dt;v+=a*dt/2;q+=v*dt;b,bd=pulse(tt,D,c);a=accel(q,b);v+=a*dt/2
        rate=(b-q[0])*bd;work+=dt*(last+rate)/2;last=rate
    E=.5*(v@v+np.diff(np.r_[0.,q,0.])@np.diff(np.r_[0.,q,0.]))
    w,weights=modes(N); tt=np.arange(0,D+.0005,.001);vel=np.array([pulse(t,D,c)[1] for t in tt])
    V=trapezoid(vel[:,None]*np.exp(1j*tt[:,None]*w),tt,axis=0);expected=.5*np.sum(weights*abs(V)**2)
    print('drive',N,dt,c,'E',E,'work',work,'modal',expected,'rel',abs(E-expected)/expected,'balance',abs(E-work)/expected)
    assert abs(E-expected)/expected<.005 and abs(E-work)/expected<.005
for c in [.5,1.5,2.5]:
    for dt in [.02,.01]:driven(128,dt,24,c)
for N in [32,64,128,256,512,1024,2048]:
    L=N+1; th=np.pi*np.arange(1,L)/L; w=2*np.sin(th/2); a=(1+np.cos(th))/L
    t=np.linspace(0,4*L,1001); k=1/L+np.cos(t[:,None]*w)@a; base=np.divide(j1(2*t),t,out=np.ones_like(t),where=t!=0)
    alias=np.zeros_like(t)
    for ell in range(1,12):
        n=4*L*ell;alias+=2*jv(n,2*t)+jv(n-2,2*t)+jv(n+2,2*t)
    err=max(abs(k-base-alias)); assert err<1e-10
    t0=2*L; echo=1/L+np.cos(t0*w)@a-j1(2*t0)/t0
    print(N,err,echo,echo*L**(1/3),'limit',4*(2/4)**(1/3)*airy(0)[0])
~~~

Manager handoff / RESUME HERE: retain PSI11 as a controlled negative example for the sufficiency of nonrational memory, conserved wave dynamics and signed cancellation. Independent physical prediction: measure force at a fixed driven end of mass-spring arrays of differing length after a calibrated short velocity impulse, subtract infinite-chain pre-return response, compare first-return arrival linear in L and kernel height L^(-1/3) after accounting for finite pulse convolution. Vary length at fixed m,k and spacing; vary edge coupling or termination as controls, account for loss, disorder and measurement bandwidth. Finite-size recurrence plateau differs fundamentally from infinite-system tail; no direct arithmetic interpretation. Not a substantial new fundamental discovery or decisive broad falsification; no user notification. Next consult manager board; if no new assignment, investigate a locally specified nonuniform infinite elastic chain (e.g. alternating masses with independent acoustic/optical bands), derive port weight and threshold signatures without imposing arithmetic, but avoid mere parameter sweeps: seek a robust independently measurable distinction or abandon the class. No old research, other lanes, manager board, protected workflows or schedules changed.


## Physics PSI12 — 2026-12-02: exact two-port cancellation in an isospectral dimerized elastic chain

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the stated linear mechanical model; P1 OPEN. Root AGENTS, continuity, manager P-M12 board (7b17a2e90ceea8d3722d742a3ea8949e73d852e7) and preceding PSI11 (owned blob c48859bdc05596d2aa589cc19851bee19abfb0a4) consulted. P-M12 assignment distributed elastic port memory fulfilled by PSI11; PSI12 tests the proposed distinct nonuniform geometry continuation. Older conversation full transcripts not freshly recovered. No changes to other lanes, old gates, workflows or schedules. The mechanical SSH edge mode is established background (e.g. https://arxiv.org/abs/2310.00547 and https://www.nature.com/articles/s42005-025-01981-x); no novelty claim for its existence. Here independently derive exact signed cancellation of *all other modes* in a measurable differential force response, including finite reflections, and test if it provides any arithmetic-specific law.

Model: odd N=2M+1 identical masses m, fixed right boundary and prescribed left displacement q0, N+1 alternating springs k0*b,k0*a,...,k0*b,k0*a, a,b>0. Reverse the sample to exchange a,b. Use time unit sqrt(m/k0), displacement unit arbitrary, energy unit k0 times displacement unit squared. Positive Hamiltonian E=1/2 sum v_i^2+1/2 sum k_i(q_(i+1)-q_i)^2 in dimensionless units; dE/dt=b(q0-q1) qdot0 exactly (reverse: a). A reciprocal moving port with opposite boundary force conserves combined energy. The probe is driven and its work accounted; no primes, zeta or logarithmic frequency ladder in dynamics.

The stiffness matrix D has constant diagonal d=a+b and alternating off-diagonal -a,-b,... . Let lambda_j=omega_j^2 and normalized real eigenvectors u_j. The causal velocity-to-force kernel is K_b(t)=c+sum_j b^2 u_j(1)^2/lambda_j cos(omega_j t), with static c=(sum_i 1/k_i)^(-1). Similarly K_a(t) probes the reversed chain; same eigenvalues and c since numbers of a,b springs are equal. Physical force kernel is k0 times K evaluated at dimensionless time.

Exact finite signed identity: K_b(t)-K_a(t)=(b-a) cos(sqrt(a+b)t), for every odd N and all t>=0. Proof: let z=lambda-d. On the even sublattice B (M sites), eliminate odd sites A for z != 0. The resulting squared off-diagonal operator is a tridiagonal matrix with diagonal a^2+b^2 and off-diagonal ab, so B eigenvectors are discrete sines with equal absolute endpoint magnitudes. From first and last A equations z*u(1)=-a*u(2), z*u(N)=-b*u(N-1). Thus b^2 u(1)^2=a^2 u(N)^2 for *every* z != 0, so the corresponding port weights cancel exactly. At z=0 the normalized eigenvector has zero even components and u(2j+1)=(-a/b)^j C, C^-2=sum_(j=0)^M (a/b)^(2j). Its differential weight [b^2-a^2(a/b)^(2M)] C^2/d=b-a (telescoping; a=b gives zero). This includes N=1 separately by direct inspection. Neither long-time nor infinite-volume approximation is required. For b>a, near-end weight tends to b-a, far-end weight tends to zero, decay ratio per cell a/b. Golden value b/a=phi is one freely chosen material ratio among infinitely many, not selected.

Semi-infinite check: consider resolvent R(z) of the shifted stiffness at the left end; the alternating Schur complements give R=1/(z-a^2/(z-b^2 R)), so z b^2 R^2-(z^2+b^2-a^2)R+z=0 with branch R~1/z. Imaginary part on the real bands produces the continuum spectral density for squared frequency lambda=d+z: sqrt((d^2-z^2)(z^2-(a-b)^2))/(2 pi b^2 |z|). The z=0 pole has residue 1-a^2/b^2 only when b>a (also obtained from the localized eigenvector). The physical port cosine density on positive omega is
g(omega)=sqrt((d^2-z^2)(z^2-(a-b)^2))/(pi omega |z|), z=omega^2-d,
on [0,sqrt(2 min(a,b))] and [sqrt(2 max(a,b)),sqrt(2d)], zero otherwise. Endpoint omega=0 uses its finite limit sqrt(8ab d)/(pi d). For a != b the continuum contribution is identical under reversal, mass min(a,b), and the edge atom is (b-a)_+ at sqrt(d). This follows from the finite identity and weak limit or the resolvent. For fixed unequal a,b, each nonzero band edge vanishes as a square root, and the even extension at zero is smooth, so the continuum kernel is O(t^-3/2) and its squared-tail integral O(T^-2) (standard endpoint Fourier asymptotics; not uniform as gap closes). Edge atom changes the infinite-volume squared tail from finite to divergent. The long-time Cesaro squared differential kernel is (b-a)^2/2, with no fitted exponent. Ordinary boundary geometry can therefore produce persistent coherent energy with exact signed cancellation of all continuum waves, including a nonrational memory kernel. This is neither an RH criterion nor a candidate prime spectrum.

Falsifiable physical prediction: drive either end of the same odd-mass alternating-spring array with identical calibrated compact displacement pulses, opposite end clamped, initially at rest. Subtract input forces with consistent incoming-force convention; result must equal convolution of (k0*(b-a))*cos(sqrt(k0*d/m)*t) with physical boundary velocity. Entire broadband response, static term and finite reflections cancel in ideal linear theory. Final deposited energy difference is exactly (k0*(b-a)/2)*|integral qdot0(t)exp(i sqrt(k0*d/m)t)dt|^2 (physical units). A carrier near gap center maximizes this relative to background only for sufficiently narrow bandwidth. Use swapped orientations, even N or changed boundary spring as geometry controls; losses, unequal masses, unequal drive/measurement calibration and nonlinear spring forces can break identity. This differs from PSI11 uniform continuum and manager P-M12 synthetic isospectral reassignment: the two probes are physically realizable on the same sample. It remains standard mechanical wave physics, not a substantial new fundamental discovery or broad falsification.

Executed local Python NumPy/SciPy CPU, OPENBLAS_NUM_THREADS=1, two commands exited 0. For N=513, a=1, b=1.1,1.25,phi,2,3 measured near-end edge weights .1,.25,.61803398875,1,2; reversed weights <=5.30e-23 (some numerically zero). Continuum mass agrees with 1 to 1.61e-10, max finite/continuum reversed kernel mismatch 1.61e-10 over sampled t<=120; differential kernel max residual 2.49e-13. Stronger finite test N=3,5,17,65,257 and b=1.01,1.1,phi,2,3, t<=20N: all 25 eigenvalue/weight decompositions and time kernels; max noncentral weight difference 6.14e-14, central weight error 2.00e-15, differential error 6.44e-12. This includes post-reflection times and very small gap. For 32 seeded physical random spring-order controls N=257, a=1,b=2 (same spring counts and end springs), RMS kernel change vs ordered median .79637106, range [.42274704,.93293807], central squared-frequency window |lambda-3|<.05 median mass .0001437312, max .709804197 (other localized modes possible). No significance test. Flat and linear density controls with identical bands and each band mass held fixed give squared-kernel integral over [32,256] .006848085 and .024437365 versus physical .000860356; finite-window comparison only, not tail exponent fit.

Four actual driven velocity-Verlet trajectories N=129, D=24, carrier sqrt(3), dt=.02,.01, both orientations; pulse q0=sin^4(pi*t/D)*cos(sqrt(3)*t) on [0,D], zero outside. At dt=.01 near-end E=31.01027905, integrated work 31.01060543, independent modal prediction 31.00921870; reversed E=.63398036, work .63398922, modal .63412119. Predicted central mode energy difference 30.37509750, independently measured difference 30.37629870. Relative work-energy residual <=1.40e-5 at refined step, and modal errors decrease with refinement. These are simulations, not hardware. No golden-specific effect: residue varies continuously with b-a.

Reproduction (executed core and controls):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad,trapezoid
rng=np.random.default_rng(20261202)
def port(N,a,b,shuffle=False):
    k=np.resize([b,a],N+1).astype(float)
    if shuffle:k[1:-1]=rng.permutation(k[1:-1])
    lam,V=eigh_tridiagonal(k[:-1]+k[1:],-k[1:-1])
    w=np.sqrt(lam);p=k[0]**2*V[0]**2/lam;dc=1/np.sum(1/k)
    assert abs(dc+sum(p)-k[0])<1e-10
    return w,p,dc
def kernel(t,w,p,dc=0):return dc+np.cos(np.outer(t,w))@p
def bands(a,b):return [(0,np.sqrt(2*min(a,b))),(np.sqrt(2*max(a,b)),np.sqrt(2*(a+b)))]
def density(w,a,b):
    z=w*w-a-b
    if w==0:return np.sqrt(8*a*b*(a+b))/(np.pi*(a+b))
    return np.sqrt(max(0,((a+b)**2-z*z)*(z*z-(a-b)**2)))/(np.pi*w*abs(z))
def continuum(t,a,b):
    return sum(quad(lambda w:density(w,a,b)*np.cos(t*w),l,h,epsabs=2e-10,limit=500)[0] for l,h in bands(a,b))
for b in [1.1,1.25,(1+np.sqrt(5))/2,2,3]:
    a=1.;d=a+b;N=513;w,p,dc=port(N,a,b);v,q,dc2=port(N,b,a)
    j=np.argmin(abs(w*w-d));r=(a/b)**2;M=(N-1)//2
    expected=(b*b/d)*(1-r)/(1-r**(M+1));expected2=(a*a/d)*r**M*(1-r)/(1-r**(M+1))
    assert abs(w[j]**2-d)<1e-10 and max(abs(w-v))<1e-10
    assert abs(p[j]-expected)<1e-10 and abs(q[j]-expected2)<1e-10
    t=np.linspace(0,120,301);diff=kernel(t,w,p,dc)-kernel(t,v,q,dc2)-(b-a)*np.cos(np.sqrt(d)*t)
    mass=continuum(0,a,b);assert abs(mass-a)<1e-8 and max(abs(diff))<1e-8
    err=max(abs(kernel(t[::30],v,q,dc2)-np.array([continuum(x,a,b) for x in t[::30]])))
    assert err<1e-8
    print(b,p[j],q[j],mass,max(abs(diff)),err)
a,b=1.,2.;N=257;t=np.linspace(0,100,401);w,p,dc=port(N,a,b);ref=kernel(t,w,p,dc);rms=[];gap=[]
for _ in range(32):
    v,q,c=port(N,a,b,True);rms.append(np.sqrt(np.mean((kernel(t,v,q,c)-ref)**2)));gap.append(q[abs(v*v-a-b)<.05].sum())
print('random',np.quantile(rms,[0,.5,1]),np.quantile(gap,[0,.5,1]))
tt=np.linspace(32,256,1121);C=[];F=[];P=[]
for l,h in bands(a,b):
    x=np.linspace(l,h,8193);g=np.array([density(z,a,b) for z in x]);mass=quad(lambda z:density(z,a,b),l,h)[0]
    C.append(np.array([trapezoid(g*np.cos(z*x),x) for z in tt]))
    F.append(np.array([trapezoid(np.full_like(x,mass/(h-l))*np.cos(z*x),x) for z in tt]))
    P.append(np.array([trapezoid(2*mass*(x-l)/(h-l)**2*np.cos(z*x),x) for z in tt]))
for name,components in [('physical',C),('flat',F),('linear',P)]:
    y=sum(components);print(name,trapezoid(y*y,tt))
def drive(N,a,b,dt,D,c):
    k=np.resize([b,a],N+1).astype(float);q=np.zeros(N);v=q.copy();acc=q.copy();W=0.;prev=0.
    def pulse(t):
        if not 0<t<D:return 0.,0.
        x=np.pi*t/D;s=np.sin(x)
        return s**4*np.cos(c*t),4*np.pi/D*s**3*np.cos(x)*np.cos(c*t)-c*s**4*np.sin(c*t)
    for i in range(round((D+20)/dt)):
        t=(i+1)*dt;v+=dt*acc/2;q+=dt*v;u,ud=pulse(t)
        f=k*np.diff(np.r_[u,q,0.]);acc=np.diff(f);v+=dt*acc/2
        rate=k[0]*(u-q[0])*ud;W+=dt*(rate+prev)/2;prev=rate
    E=.5*(v@v+np.sum(k*np.diff(np.r_[0.,q,0.])**2));w,p,_=port(N,a,b)
    tt=np.arange(0,D+.0005,.001);vel=np.array([pulse(x)[1] for x in tt])
    V=trapezoid(vel[:,None]*np.exp(1j*tt[:,None]*w),tt,axis=0);pred=.5*np.sum(p*abs(V)**2)
    j=np.argmin(abs(w*w-a-b));edge=.5*p[j]*abs(V[j])**2
    print(a,b,dt,E,W,pred,edge)
    assert abs(E-W)<.001*max(E,1) and abs(E-pred)<.001*max(E,1)
for a,b in [(1.,2.),(2.,1.)]:
    for dt in [.02,.01]:drive(129,a,b,dt,24,np.sqrt(3))
for N in [3,5,17,65,257]:
    for b in [1.01,1.1,1.61803398875,2,3]:
        a=1.;w,p,dc=port(N,a,b);v,q,c=port(N,b,a)
        j=np.argmin(abs(w*w-a-b));mask=np.arange(N)!=j;t=np.linspace(0,20*N,501)
        err=max(abs(kernel(t,w,p,dc)-kernel(t,v,q,c)-(b-a)*np.cos(np.sqrt(a+b)*t)))
        print(N,b,max(abs(p[mask]-q[mask])),abs(p[j]-q[j]-(b-a)),err);assert err<1e-8
~~~

Manager handoff / RESUME HERE: PSI12 exact physically realizable isospectral differential probe eliminates every noncentral mode even at finite N. The remaining mode is ordinary SSH localization, tunable continuously in material ratio; a critical energy threshold, persistent coherence or exact interference alone does not imply arithmetic. Retire periodic linear elastic chains as sufficient mechanism, without generalizing to all wave systems. Next consult board; absent fresh assignment, investigate an autonomous nonlinear elastic lattice with local interaction and independently calibrated mode conversion, explicitly test whether frequency multiplicative composition (not just additive harmonics) can emerge; avoid duplication with AS/integration rotor collisions. No user notification warranted; no old project edits.


## PSI13 — 2026-12-02 — protected resonance is not protected interference

Manager handoff: latest BOARD blob 8d91a45ee059771b97ceab1ae0c8c9796df54a91, P-M14 assignment to test PSI12 differential mode selection under independent mass and spring disorder. AGENTS and continuity protocol read. Prior PSI12 report fetched, blob ea7ebcecb85e9a49a6fb0ef0ae9f458b43e080da. Existing reports unchanged. No full historical transcripts recovered; no Cathedral gate, queue, workflow or schedule changes. Physics-first P1 remains OPEN. No arithmetic data enter this model.

### Exact physical prediction and distinction

Same odd chain N=2M+1, positive masses m_i, positive bond springs k_0,...,k_N, with opposite end clamped. Use reference mass m0, spring k0_ref, displacement Q, time sqrt(m0/k0_ref), energy k0_ref Q². All quantities below dimensionless. Optional positive onsite grounding springs g_i. Autonomous energy is (1/2) sum m_i qdot_i² + (1/2) sum k_i(q_(i+1)-q_i)² + (1/2) sum g_i q_i²; driven boundary work rate is k_0(q_0-q_1)qdot_0 at the left and the analogous right expression. No dissipative terms. The mass-normalized stiffness D has diagonal (k_(i-1)+k_i+g_i)/m_i and off-diagonal -c_i=-k_i/sqrt(m_i m_(i+1)). For normalized real eigenvectors v_j, eigenvalues lambda_j>0, the left/right velocity-to-force kernel weights are L_j=k_0² v_j(1)²/(m_1 lambda_j) and R_j=k_N² v_j(N)²/(m_N lambda_j); static terms C_L=k_0-sum L_j and C_R=k_N-sum R_j. These follow by solving driven linear modal equations or Schur complements. Positive force kernels individually; their difference is signed. With no grounding C_L=C_R by series-spring compliance; with grounding this need not hold.

There are two different protection mechanisms, which must not be conflated:

1. Chiral symmetry. Independently compensate each diagonal with positive grounding g_i=m_i d0-k_(i-1)-k_i, d0=4 for nominal a=1,b=2 and perturbations tested here. Then D-d0 I anticommutes with alternating sublattice sign. For ANY positive c_i the central eigenvalue lambda=d0 is exact, unique (recurrence with nonzero bonds), and the mode has zero even-site amplitude and v_(2r+1)=(-1)^r v_1 product_(j=1..r)(c_(2j-1)/c_(2j)). The normalization is the sum of squares of these products. For bounded disorder considered here the ratios remain <1; the mode is localized. The protection is of the frequency, not of its residue. Independently chosen physical grounding is explicit engineering, not spontaneous topological symmetry in the uncompensated mechanical chain.
2. Exact two-port cancellation in PSI12 used periodicity, not merely chiral symmetry. N=3 gives a decisive counterexample within the chiral class: shifted eigenvalues z=±sqrt(c1²+c2²); normalized eigenvectors have endpoint squared amplitudes c1²/[2(c1²+c2²)] and c2²/[2(c1²+c2²)]. Hence the signed weight of each noncentral mode is [k_0² c1²/m_1 - k_3² c2²/m_3]/[2(c1²+c2²)(d0+z)]. It is nonzero for a generic spring perturbation even though the central eigenvalue remains EXACTLY d0. For example take m_i=1, k_0=2,k_3=1,c1=1.1,c2=2,d0=4; all grounding springs positive, numerator 0.84, both bulk weights positive. Thus topology alone cannot protect full signed broadband cancellation, even in a fully reciprocal conservative model. The DC contribution is separate.

For actual ungrounded mass/spring perturbations, the generalized eigenvalue variation of the clean mode u with u^T M u=1 is delta lambda = u^T(delta K-lambda delta M)u to first order. A single mass at i gives derivative -lambda u_i²; a single spring at bond i gives (u_(i+1)-u_i)² with fixed endpoints u_0=u_(N+1)=0. For the clean mode with a/b=1/2, odd-site mass sensitivity and the two adjacent bond sensitivities drop by factor 1/4 per cell from the localized edge. Even-site masses have zero first-order sensitivity (indeed if only even masses change, the clean eigenpair persists exactly because M u is unchanged). Real mass or spring disorder otherwise moves the frequency, in contrast with the compensated chain. These are statements about squared frequencies; physical angular frequency is sqrt(k0_ref/m0)*sqrt(lambda). Physical force kernels multiply by k0_ref.

### Executed experiment (local CPU NumPy/SciPy; not laboratory, CI or numerical integration)

N=129, a=1,b=2. Each of mass-only, internal-spring-only and independent joint disorder tested at 1% and 10% uniform bounded perturbation, 32 seeded samples per cell, with and without grounding. Deterministic positive/negative graded spring perturbations eps/i^p, p=.5,2, as nonrandom power-law controls. Boundary springs fixed. In total 384 random +16 graded +2 clean decompositions, plus 24 defect finite differences and one independent recurrence check. The statistic called leak is sum of absolute signed noncentral weights (not energy, and not a fitted spectral exponent); central mode selected by nearest nominal lambda. Time-domain residual RMS includes DC and excludes central atom, sampled t=0..200. For grounded models, a nonzero clean DC is expected. All matrices positive definite, all grounding springs nonnegative, and all port static terms nonnegative to tolerance. Exact mass-normalized dynamics conserve the Hamiltonian; no time stepping or energy-drift measurement claimed.

Median noncentral leak, 1%/10%: ungrounded mass .0466947/.406703; spring .0539610/.439578; joint .0700521/.539811. Grounded mass .0348901/.311256; spring .0539585/.425750; joint .0618477/.531943. Clean leak <=2.03e-14. At 10% ungrounded joint disorder central lambda range [2.80241984,3.26673420], median central differential weight .993247 (clean 1); compensated joint lambda stayed 4 within 3.6e-15, median central weight .733107 (clean .75). Max joint leak .636866 and .655100 respectively. At 10% ungrounded, RMS residual medians .0390445/.0450824/.0579624 for mass/spring/joint. Grounded RMS includes baseline DC .25 and is not directly comparable. Graded spring perturbations at 10%, p=.5,2, ungrounded median leak .109856/.0800624, grounded .0728685/.0570586; 2 deterministic signs only, not statistical estimates. Frequency protection survives all tested compensated perturbations, exact differential mode isolation does not. No golden value selected. No prime-log ladder or zeta amplitude input. Defect derivative check (dimensionless): first odd-site mass -2.25 vs -2.25000000014, sixth odd-site -0.002197265625 vs -0.002197265614; first boundary spring .75 vs .750000000016, sixth corresponding spring .000732421875 vs .000732421923. All twelve derivative comparisons error <2e-9, independently reconstructed disordered central mode norm error <1e-11. Final exit zero.

### Reproduction (executed)

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(20261202)
a,b=1.,2.; N=129;d=a+b; kref=np.resize([b,a],N+1); mref=np.ones(N)
def modes(k,m,comp=False):
    physical_diag=k[:-1]+k[1:]
    D=4. if comp else 0.
    diag=np.full(N,D) if comp else physical_diag/m
    if comp: assert np.all(m*D-physical_diag>=0)
    lam,V=eigh_tridiagonal(diag,-k[1:-1]/np.sqrt(m[:-1]*m[1:]))
    assert min(lam)>0
    L=k[0]**2*V[0]**2/(m[0]*lam);R=k[-1]**2*V[-1]**2/(m[-1]*lam)
    cL=k[0]-sum(L);cR=k[-1]-sum(R)
    assert min(cL,cR)>-1e-10
    assert abs(cL+sum(L)-k[0])<1e-12 and abs(cR+sum(R)-k[-1])<1e-12
    return lam,V,L,R,cL,cR
def stats(k,m,comp=False):
    lam,V,L,R,cL,cR=modes(k,m,comp);j=np.argmin(abs(lam-(4 if comp else 3))); delta=L-R; w=delta[j]; mask=np.arange(N)!=j
    t=np.linspace(0,200,1001);res=(cL-cR)+np.cos(np.outer(t,np.sqrt(lam[mask])))@delta[mask]
    return np.array([lam[j],w,np.sum(abs(delta[mask])),np.sqrt(np.mean(res**2)), cL-cR, np.sum(V[:,j]**4)])
for comp in [False,True]:
    x=stats(kref,mref,comp);print('clean',comp,x)
    for kind in ['mass','spring','both','power.5','power2']:
        for eps in [.01,.1]:
            rows=[]
            for i in range(32 if kind in ['mass','spring','both'] else 2):
                k=kref.copy();m=mref.copy()
                if kind in ['spring','both']: k[1:-1]*=1+eps*rng.uniform(-1,1,N-1)
                if kind in ['mass','both']: m*=1+eps*rng.uniform(-1,1,N)
                if kind.startswith('power'): k[1:-1]*=1+(-1)**i*eps/np.arange(1,N)**float(kind[5:])
                rows.append(stats(k,m,comp))
            rows=np.array(rows);print(comp,kind,eps,'median',np.median(rows,0),'range lambda',min(rows[:,0]),max(rows[:,0]),'max leak',max(rows[:,2]))
            if comp:assert max(abs(rows[:,0]-4))<1e-12
lam,V,*_=modes(kref,mref);j=np.argmin(abs(lam-3));u=V[:,j];q=np.r_[0,u,0];base=lam[j];eps=1e-5
for kind in ['mass','spring']:
    for r in [0,2,4,6,8,10]:
        k=kref.copy();m=mref.copy();pred= -base*u[r]**2 if kind=='mass' else (q[r+1]-q[r])**2
        if kind=='mass':m[r]+=eps
        else:k[r]+=eps
        x=modes(k,m)[0][j];k=kref.copy();m=mref.copy()
        if kind=='mass':m[r]-=eps
        else:k[r]-=eps
        y=modes(k,m)[0][j];der=(x-y)/(2*eps);print('derivative',kind,r,pred,der)
        assert abs(der-pred)<2e-9
k=kref.copy();k[1:-1]*=1+.1*rng.uniform(-1,1,N-1);m=1+.1*rng.uniform(-1,1,N);lam,V,*_=modes(k,m,True);j=np.argmin(abs(lam-4));c=k[1:-1]/np.sqrt(m[:-1]*m[1:]);v=np.zeros(N);v[0]=1;v[2::2]=np.cumprod(-c[::2]/c[1::2]);v/=np.linalg.norm(v);assert min(np.linalg.norm(v-V[:,j]),np.linalg.norm(v+V[:,j]))<1e-11
~~~

Conditional laboratory discriminator: measure both force/velocity transfer functions of a clamped alternating spring chain, calibrate masses and grounding, then change a known near-edge mass or spring and a remote one by equal small increments. Without compensation the squared-frequency sensitivity ratio is (a/b)^2 per cell; with exact diagonal compensation the frequency is unchanged but two-port broadband leakage grows. Test ungrounded, compensated and smooth graded controls at identical bandwidth and port calibration; damping/noise/nonlinear springs and imperfect compensation not covered. This is standard finite mechanical physics with an exact counterexample to a possible inference, not a fundamental discovery. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite model identities. No general no-go for arithmetic physics.

Manager handoff / RESUME HERE: PSI12 cancellation is fragile under disorder even when the edge frequency is rigorously protected. Therefore no further periodic linear-chain sweeps as evidence for arithmetic; the distinct next step if board permits is autonomous weak nonlinear elastic mode conversion with calibrated local cubic overlap, compare frequency combination lines to actual dynamical selection, not static spectral fits or arithmetic input. No routine notification. Previous research preserved.


## PSI14 — 2026-12-02 — local elastic wave conversion: phase matching, not arithmetic multiplication

Preflight: AGENTS.md and CONTINUITY_PROTOCOL.md read; latest manager BOARD P-M15 directs weak nonlinear elastic conversion with calibrated local overlaps and port weights. PSI13 (blob 4222a5cdfcab7e24ab82ef867a8fe40205642150) retained; prior logarithmic trap work is distinct. Dedicated independent project only; no Cathedral gates, queues, schedules or protected workflows touched. Full old transcripts not recovered. P1 OPEN. No primes, zeta or golden input.

### Independent Hamiltonian and analytic exclusion

Periodic N-site elastic chain with displacement q_i, momentum M qdot, positive site masses m_i, cyclic oriented bond difference B, bond r=B q. In units reference displacement Q, energy K0 Q², time sqrt(m0/K0), the Hamiltonian is H=1/2 sum m_i qdot_i² + sum [k_i r_i²/2 + alpha r_i³/3 + beta r_i⁴/4]. Here alpha=beta=1 dimensionlessly; each is an illustrative material parameter, not fitted to arithmetic. For all tested k_i>=.75 the potential is strictly convex since V''>=k_i-1/3>0. Momentum and energy conserved in continuous time. In mass-normalized coordinates x=sqrt(M)q, D=B M^-1/2, the linear operator D^T diag(k) D is positive semidefinite; discard translation mode, which is exactly decoupled from bond interactions. Let V be its orthonormal positive-mode eigenvectors, w angular frequencies and L=D V actual local strain overlaps. Modal equation:
Qddot_l + w_l² Q_l = -alpha sum_b L_bl (sum_j L_bj Q_j)^2 - beta sum_b L_bl (sum_j L_bj Q_j)^3.
For two initial modes i,j with Q_i(0)=eps/w_i, Q_j(0)=eps/w_j, all modal velocities zero, the leading unpumped-mode response has five coherent terms at nu=0,2w_i,2w_j,w_i+w_j,|w_i-w_j|. Their forcing vectors are -alpha L^T times respectively (r_i²+r_j²)/2, r_i²/2,r_j²/2,r_i r_j,r_i r_j where r_i=(eps/w_i)L_:i. For each forcing vector F_nu the displacement and velocity are F_nu times R_l(nu,t) and dR_l/dt, R=(cos(nu t)-cos(w_l t))/(w_l²-nu²), with resonant limit t sin(w_l t)/(2 w_l). SUM displacements and velocities BEFORE squaring. This is a signed interaction rather than incoherent independent-channel energy addition. At fixed N and finite t, smooth dependence of the polynomial ODE on eps gives a displacement and velocity error O(eps³) for initially unpumped modes; hence absolute linear modal-energy error O(eps^5). This is not a uniform long-time estimate and individual modal energies omit the nonlinear bond energy.

Exact no-resonance statement for the uniform monatomic chain with local cubic bond potential: linear Fourier dispersion w(q)=|exp(iq)-1|=2|sin(q/2)|, q=2pi n/N, and translation invariance requires q3=q1+q2 modulo 2pi for a three-wave sum process. For nonzero q1,q2,q3 modulo 2pi, the triangle inequality on the chord from 1 to exp(iq1) to exp(i(q1+q2)) is strict: three distinct points on a circle cannot lie on a line. Thus w(q3)<w(q1)+w(q2), excluding exact three-wave sum resonance. Difference resonance is the same assertion with a rearrangement of signed wave vectors. Zero q has vanishing strain coupling; it cannot supply the missing channel. This holds for every finite N and extends to nonzero continuous wavevectors, but no positive uniform detuning gap as q approaches zero. It says nothing about quartic/higher resonances, other dispersion laws, multiple branches or strong nonlinear motion. Local cubic frequency addition and arithmetic multiplication of labels would require an independently produced log dispersion in addition to the physical coupling selection rule. No such dispersion emerges here.

### Executed local CPU experiment

48-site periodic ring, fixed T=80 in reference time units, three pairs of positive normal mode ranks (zero-based 2,6; 7,12; 11,16), three eps=.02,.01,.005, uniform masses/springs, diatomic masses 1,2, graded masses 1+i/N (linear power-law control), and one seeded random mass/spring realization with each uniform [.75,1.25]. 36 trajectories at dt=.01 plus 12 refinement runs at dt=.005. No prime labels or arithmetic target. For each output energy vector, compare coherent predicted vector with actual one and 32 random permutations of predicted port energies; permutations preserve energy magnitudes and discard mode assignment, not a different physical trajectory. Energy readout is orthogonal modal kinetic + linear strain energy (a calibrated modal port, not a boundary drive); monitor total nonlinear Hamiltonian separately. No claim of laboratory or CI execution.

All 48 trajectories executed, exit 0. At eps=.02 unpumped linear energy fractions ranged .00024014 to .00335127 over 12 cases; at eps=.005 .0000149686 to .000209935, approximately 16-fold suppression as expected for an O(eps^4) transferred energy over O(eps²) input. Relative L2 energy-vector prediction errors max .0251648 at eps=.02 and .00615482 at eps=.005. Actual/predicted cosine similarity min .9997015, random permutation mean per experiment ranged .0000164 to .210174. Largest sampled relative total-energy drift 2.24746e-5; timestep refinement changed unpumped energy vector by at most .0005011 relative. Finite nonzero-frequency detuning minima for uniform chain N=24,48,96,192: .004466678675, .0005601324805, .00007007282682, .000008760862395, consistent with ~N^-3 closure (not a uniform detuning bound). In degenerate uniform/diatomic bands the precise real eigenvector basis is solver-dependent; experiment uses the same basis for prediction and readout; total energies of a complete degenerate subspace are basis invariant. No disorder ensemble statistics inferred from one physical random realization.

Reproduction (executed core; unused helper omitted):
~~~python
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(20261202)
N=48;T=80.;alpha=1.;beta=1.
B=np.roll(np.eye(N),-1,axis=1)-np.eye(N)
def model(m,k):
    D=B/np.sqrt(m)[None,:]; w2,V=eigh(D.T@(k[:,None]*D)); w=np.sqrt(w2[1:]); V=V[:,1:]; L=D@V
    return D,w,V,L
def simulate(D,w,V,L,k,i,j,eps,dt):
    a=eps/w[i];b=eps/w[j]; x=a*V[:,i]+b*V[:,j]; p=np.zeros(N)
    def force(x):
        r=D@x;return -D.T@(k*r+alpha*r*r+beta*r**3)
    def H(x,p):
        r=D@x;return .5*(p@p)+np.sum(.5*k*r*r+alpha*r**3/3+beta*r**4/4)
    e=H(x,p); drift=0.; f=force(x)
    for n in range(round(T/dt)):
        p+=.5*dt*f;x+=dt*p;f=force(x);p+=.5*dt*f
        if n%100==0:drift=max(drift,abs(H(x,p)/e-1))
    Q=V.T@x;P=V.T@p;actual=.5*(P*P+w*w*Q*Q)
    def response(nu):
        den=w*w-nu*nu;close=abs(den)<1e-10
        q=np.empty_like(w);p=np.empty_like(w)
        q[~close]=(np.cos(nu*T)-np.cos(w[~close]*T))/den[~close]
        p[~close]=(w[~close]*np.sin(w[~close]*T)-nu*np.sin(nu*T))/den[~close]
        q[close]=T*np.sin(w[close]*T)/(2*w[close]);p[close]=(np.sin(w[close]*T)+w[close]*T*np.cos(w[close]*T))/(2*w[close]);return q,p
    r1=a*L[:,i];r2=b*L[:,j]
    terms=[(0,(r1*r1+r2*r2)/2),(2*w[i],r1*r1/2),(2*w[j],r2*r2/2),(w[i]+w[j],r1*r2),(abs(w[i]-w[j]),r1*r2)]
    q=np.zeros_like(w);p=q.copy()
    for nu,r in terms:
        fq=-alpha*L.T@r;v,u=response(nu);q+=fq*v;p+=fq*u
    pred=.5*(p*p+w*w*q*q);mask=np.ones(len(w),bool);mask[[i,j]]=False
    aa=actual[mask];pp=pred[mask];rel=np.linalg.norm(aa-pp)/max(np.linalg.norm(pp),1e-30);cos=aa@pp/(np.linalg.norm(aa)*np.linalg.norm(pp));sh=[]
    for _ in range(32):
        z=rng.permutation(pp);sh.append(aa@z/(np.linalg.norm(aa)*np.linalg.norm(z)))
    return np.array([aa.sum()/e,pp.sum()/e,rel,cos,np.mean(sh),drift]),aa,pp
models={'uniform':(np.ones(N),np.ones(N)), 'diatomic':(np.resize([1.,2.],N),np.ones(N)), 'graded':(1+np.arange(N)/N,np.ones(N)), 'random':(rng.uniform(.75,1.25,N),rng.uniform(.75,1.25,N))}
for name,(m,k) in models.items():
    D,w,V,L=model(m,k)
    for i,j in [(2,6),(7,12),(11,16)]:
        for eps in [.02,.01,.005]:
            z,a,p=simulate(D,w,V,L,k,i,j,eps,.01); print(name,i,j,eps,*['%.9g'%x for x in z]);assert z[-1]<1e-3
            if eps==.005:
                zz,aa,pp=simulate(D,w,V,L,k,i,j,eps,.005);print('refine',name,i,j,np.linalg.norm(aa-a)/np.linalg.norm(aa),zz[-1]);assert np.linalg.norm(aa-a)/np.linalg.norm(aa)<.03
for n in [24,48,96,192]:
    q=np.arange(1,n);w=2*abs(np.sin(np.pi*np.arange(n)/n));p=(q[:,None]+q[None,:])%n;det=w[q,None]+w[None,q]-w[p];mask=p!=0;assert np.min(det[mask])>0;print('triad',n,np.min(det[mask]))
~~~

Conditional physical prediction: in a calibrated periodic mechanical resonator ring, independently measure the linear mode shapes, local cubic elastic coefficients and two pump phases; prepare small displacements then release (no driven energy input). Track kinetic and linear elastic energy at unpumped modal ports at fixed time. Halving both pump displacements predicts a fourfold reduction of absolute modal amplitudes and approximately sixteenfold reduction of transferred modal energy. Alter relative pump phase to change coherent output; this experiment used only zero initial phases, so phase variation remains a prediction. Exact uniform-chain three-wave resonance is excluded by dispersion and translation symmetry even without damping. Finite linewidth, degeneracy, higher-order channels and long-time nonlinear redistribution not modeled.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic exclusion and finite model response. This is a standard-type elastic-wave negative control, not a fundamental physical discovery or decisive exclusion of RH-as-physics. No routine notification. Manager handoff / RESUME HERE: do not pursue more local additive frequency mixing without independently generated log spectrum. If board assigns, test distinct long-range or curved geometry with actual independently derived dispersion, compare low-order interaction conservation and physical observable to uniform/local and random controls. Preserve previous work.


## PSI15 — 2026-12-02 — inverse-chord wave geometry produces a logarithmic ladder, but its local nonlinear selection is additive

Preflight: AGENTS.md, CONTINUITY_PROTOCOL.md, BOARD P-M15 and PSI14 (lane blob 795879e86df116962407d59997cb0302f9825c62) read. P-M15 calls for weak nonlinear elastic conversion; PSI14 already completed that test and specifies the next distinct long-range/curved geometry. No older transcripts or unrelated Cathedral queues re-read; no protected edits. Known background: Andreucci et al., arXiv:2305.00536 (long-range harmonic chains, distinct open-chain geometry); no claim of priority for harmonic-sum spectra. P1 OPEN.

### Physical model and exact discriminants
Consider N equally spaced sites on a circle of radius R, with reciprocal positive couplings inversely proportional to chord distance. Let theta_j=2pi*j/N and set J_r=J*(2pi/N)/(2 sin(pi*r/N)), r=1..N-1; J is an energy scale and can absorb the physical radius and interaction prefactor. The factor 2pi/N is quadrature weight for a fixed-radius continuum, not an arithmetic fit. The Hermitian positive graph Laplacian divided by J has Fourier eigenvalues
lambda_n(N)=(2pi/N) sum_(r=1..N-1) (1-cos(2pi*n*r/N))/(2sin(pi*r/N)).
Thus lambda_0=0 and lambda_(N-n)=lambda_n. Direct subtraction and the finite sine sum give
lambda_n-lambda_(n-1)=(2pi/N) cot((2n-1)pi/(2N)).
For 1<=n<=floor(N/2) these increments are positive and strictly decreasing. As N tends to infinity at fixed n,
lambda_n=4 sum_(j=1..n) 1/(2j-1)=2[digamma(n+1/2)-digamma(1/2)]
=2 log n + 2 gamma + 4 log 2 + O(n^-2).
This follows also from integrating sin((2n-1)theta/2) over a circle. In the regime n/N small, cot expansion gives discretization error O(n^2/N^2). All integer Fourier modes appear, not only primes, and multiplicities are two except for zero (and finite even Nyquist). No zeta zeros, golden ratio or logarithmic eigenvalues were specified. The independently chosen inverse-chord law is itself a model assumption, not a derivation of a universal interaction. Other powers of chord distance are controls.

For a first-order conservative complex amplitude field i*hbar*psi_dot=J L psi, the frequencies are J lambda_n/hbar. A mechanical mass-spring realization with the same dimensionless Laplacian has angular frequencies sqrt(K/m)*sqrt(lambda_n); hence it does NOT have logarithmic frequencies. A uniform shift of the first-order Hamiltonian is a global phase and cannot affect the onsite U(1)-invariant nonlinear mixing below. The physical one-excitation Gibbs trace on the ideal continuum converges precisely for beta J>1/2, since exp(-beta J lambda_n)~const*n^(-2 beta J). At equality the harmonic sum diverges. This half-threshold is generic state counting with a logarithmic energy scale, not RH. Every finite ring has a finite trace, and bounded-bandwidth normalization of the Laplacian by its diverging degree changes the scaling; no assertion of a fixed-density thermodynamic limit or relativistic causality (instantaneous long-range couplings).

Now add repulsive local onsite interaction H/J = sum_n lambda_n |a_n|^2 + (g/2N) sum_j |psi_j|^4, psi_j=sum_n a_n exp(i n theta_j), g=1 in illustrative amplitude units. Time unit hbar/J. Conserves H and sum |a|^2; mode coupling is exactly
i da_l/dt=lambda_l a_l+g sum_(i+j-k=l mod N) a_i a_j conjugate(a_k).
Therefore it is the additive angular momentum index that must be conserved, not multiplicative index. For example, factor-pair labels 2,3 and 6 do not define an allowed direct three-wave process. The model has no cubic Hamiltonian three-wave term in the first place. More generally, even an additional translation-invariant three-wave term would have no exact nonzero-frequency sum resonance with this dispersion: on the cyclic group define d(n)=min(n mod N,(-n) mod N). d(i+j)<=d(i)+d(j); strict decreasing positive increments imply strict subadditivity when the sum of distances is <=floor(N/2), and when it is larger, truncate the second distance to floor(N/2)-d(i) (or use positivity if d(i) is already maximal). Thus lambda_(i+j)<lambda_i+lambda_j for nonzero i,j. A zero mode can change this assertion and is excluded. Four-wave scattering among positive indices whose common sum is <=floor(N/2) has only permutation resonances: lambda_i+lambda_(s-i) strictly increases for i=1..floor(s/2), by decreasing increments. This statement does not cover counterpropagating or wrapped quartets, finite linewidth, strong nonlinearities, nonlocal interaction vertices or all possible physical mechanisms.

With two excited modes i,j and initial amplitudes A,A exp(i*0.37), the first unpumped sidebands are l=2i-j and 2j-i mod N. At fixed T their leading occupation is A^6 T^2 sinc^2(delta*T/2), using sinc(x)=sin(x)/x, delta=2lambda_i-lambda_j-lambda_(2i-j), analogously for the other sideband. This follows by integrating the actual cubic modal equation along free pump evolution. At fixed N,T the leading amplitude is order A^3, next correction order A^5. The onsite phase term is solved exactly in the numerical split-step scheme; conserved energy is checked separately. No arithmetic is in the initial conditions or evolution.

### Executed local CPU experiment
NumPy/SciPy, exit zero. Four mesh refinements N=128,512,2048,8192, exact finite cotangent increments agree within 1e-11. Max continuum error on n=1..32 respectively .210016,.0128676,.000803255,.0000501997. The asymptotic log formula error for n=16..32 at N=8192 is .000312749, no fitted intercept or slope. At N=512, n=8..64, coefficient of variation of local log slopes for chord powers .5,1,1.5,2 is .302706,.0151968,.216150,.389610. Reference-subtracted multiplicative residual f(i)+f(j)-f(ij), f(n)=lambda_n-lambda_1, RMS .704670,.0508316,8.51396,61.4760 respectively on prespecified small pairs. Reference subtraction is only a diagnostic; it cannot be used to alter the energy-momentum selection rules. Even the inverse-chord continuum reference has nonzero asymptotic offset 2 gamma+4 log 2-4. N=512 all nonzero three-wave detunings positive (excluding output zero), min 2.66669177; tested positive quartet monotonicity for sums 4..99.

48 autonomous two-mode trajectories (4 powers x 3 pairs x 2 amplitudes x 2 steps), and 16 random-spectrum control trajectories preserving even symmetry and the physical eigenvalue multiset but permuting its association with momentum. For inverse-chord N=128, at i=11,j=14,A=.02,T=20, output occupations 1.04569936e-8 and 1.86775724e-8 vs predictions 1.02665741e-8 and 1.84379809e-8. Total is 2.9134566e-8 vs random-spectrum median 9.17282607e-11; the random control is a different translation-invariant Hermitian linear Hamiltonian, not a realizable positive inverse-chord spring geometry. It shows frequency placement influences local conversion, not arithmetic selectivity. For inverse chord max relative occupation-vector error .059044 at A=.04 and .014503 at A=.02. Across all powers max errors .111227 and .027352 respectively. Largest timestep-refinement relative error 3.7e-5; sampled energy drift <2.3e-11, norm drift <4e-13. Numerical experiments only, no laboratory or CI execution.

Reproduction (executed core):
~~~python
import numpy as np
from scipy.special import digamma
rng=np.random.default_rng(20261202)
def disp(N,p=1):
    j=np.arange(1,N);r=2*np.sin(np.pi*j/N);a=np.zeros(N);a[1:]=(2*np.pi/N)/r**p
    return a.sum()-np.fft.fft(a).real
for N in [128,512,2048,8192]:
    l=disp(N);n=np.arange(1,33);ex=2*(digamma(n+.5)-digamma(.5));d=(2*np.pi/N)/np.tan((2*n-1)*np.pi/(2*N));assert max(abs(np.diff(l[:33])-d))<1e-11
    print('grid',N,max(abs(l[n]-ex)),max(abs(l[n[15:]]-2*(np.log(n[15:])-digamma(.5)))))
N=512;n=np.arange(8,65);pairs=np.array([(i,j) for i in range(2,9) for j in range(i+1,10) if i*j<=64])
for p in [.5,1,1.5,2]:
    l=disp(N,p);scaled=np.diff(l[n])/np.log(n[1:]/n[:-1]);f=l-l[1];a,b=pairs.T
    print('power',p,np.std(scaled)/np.mean(scaled),l[64],np.sqrt(np.mean((f[a]+f[b]-f[a*b])**2)))
    if p==1:
        q=np.arange(1,N);d=l[q,None]+l[None,q]-l[(q[:,None]+q[None,:])%N];mask=(q[:,None]+q[None,:])%N!=0;print('min triad',d[mask].min());assert d[mask].min()>0
        for s in range(4,100):
            j=np.arange(1,s//2+1);v=l[j]+l[s-j];assert np.all(np.diff(v)>0)
def run(l,i,j,A,dt,T=20):
    N=len(l);a=np.zeros(N,complex);a[i]=A;a[j]=A*np.exp(.37j);dr=0;nd=0
    def H(a):
        x=np.fft.ifft(a)*N;return l@abs(a)**2+.5*np.mean(abs(x)**4)
    E0=H(a);norm=abs(a)@abs(a);phase=np.exp(-.5j*dt*l)
    for k in range(round(T/dt)):
        a*=phase;x=np.fft.ifft(a)*N;x*=np.exp(-1j*dt*abs(x)**2);a=np.fft.fft(x)/N;a*=phase
        if k%50==0:dr=max(dr,abs(H(a)/E0-1));nd=max(nd,abs((abs(a)@abs(a))/norm-1))
    outs=np.array([(2*i-j)%N,(2*j-i)%N]);delta=np.array([2*l[i]-l[j]-l[outs[0]],2*l[j]-l[i]-l[outs[1]]]);pred=A**6*T*T*np.sinc(delta*T/(2*np.pi))**2;actual=abs(a[outs])**2
    mask=np.ones(N,bool);mask[[i,j]]=False;other=mask.copy();other[outs]=False
    return actual,pred,dr,nd,abs(a[other])@abs(a[other]),abs(a[mask])@abs(a[mask])
N=128
for p in [.5,1,1.5,2]:
    l=disp(N,p)
    for i,j in [(4,7),(11,14),(18,23)]:
        for A in [.04,.02]:
            a,b,d,e,o,t=run(l,i,j,A,.02);ar,br,dr,er,oo,tt=run(l,i,j,A,.01)
            print('dyn',p,i,j,A,a,b,np.linalg.norm(a-b)/np.linalg.norm(b),np.linalg.norm(a-ar)/np.linalg.norm(ar),max(d,dr),max(e,er),oo/tt)
            assert max(d,dr)<1e-4 and max(e,er)<1e-10
l=disp(N);out=[]
for k in range(16):
    lr=l.copy();perm=rng.permutation(np.arange(1,N//2));lr[1:N//2]=l[perm];lr[N//2+1:]=lr[1:N//2][::-1]
    a,b,d,e,o,t=run(lr,11,14,.02,.02);out.append([sum(a),sum(b),d,e]);assert d<1e-4 and e<1e-10
print('random medians',np.median(out,axis=0),'physical',run(l,11,14,.02,.02)[:2])
~~~

Conditional lab discriminator: reciprocal complex resonator array with calibrated inverse chord couplings vs inverse square and screened links, measure angular Fourier frequencies and sideband occupations under independently prepared two-mode excitation; repeat using mechanical second-order oscillators to test the square-root rather than logarithmic frequency law. Ring radius, coupling energy, and mode rank are independently measurable; no fit to zeta. Include finite coupling bandwidth, dissipation and retardation in any actual apparatus.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped analytic ring and finite dynamics. This is a concrete physical origin of a logarithmic spectrum and half Gibbs threshold in one model, but ordinary all-integer mode counting and additive angular momentum show why neither entails prime selection. No fundamental discovery, no decisive broader falsification; no routine notification.

Manager handoff / RESUME HERE: PSI15 is distinct from tree and trap geometry. Logarithmic dispersion itself can emerge from inverse-distance interactions without arithmetic input, but translation-invariant local conversion cannot implement multiplication of labels. Retire this specific model as sufficient arithmetic generator; if board permits, test a physically derived nonlocal interaction vertex or dynamic mediator with independently measurable coupling and conserved energy, not manually engineered multiplication. Do not simply insert arithmetic vertices. Keep previous evidence unchanged.


## PSI16 — 2026-12-02 — dynamic local mediator generates a logarithmic *window*, with an exact residue/dispersion constraint

Preflight: root AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL 61459cfd, BOARD P-M16 blob 2445f8e96324b9986f550cc2f02538c27bae54c6, PSI15 tail and current mission/history read. P-M16 requests independently derived nonlocal dispersion/actual overlap; PSI15 already established the instantaneous inverse-chord model. This is a distinct local first-order dynamical mediator, not C22's instantaneous Coulomb model or the scattering specialist's cusp solver. No old Cathedral queue or protected workflows edited; older full transcripts not freshly recovered. P1 OPEN. Known background, not priority claim: Morita and Horiguchi (1972), https://doi.org/10.1088/0305-4470/5/1/011, on lattice Green singularities.

### Independently specified conservative dynamics

Use a periodic one-dimensional line of carrier oscillators, each coupled locally with amplitude gJ to the origin of a transverse d-dimensional cubic tight-binding field. The mediator has ordinary nearest-neighbor hopping Laplacian J along the line and transverse axes, and detuning Delta J relative to carrier on-site energy, with Delta>0. The carrier has no direct hopping. J>0 sets energy units, time unit hbar/J, longitudinal spacing a gives physical wave number k/a; k below is dimensionless. This is a bounded local Hermitian one-particle Hamiltonian, or classical first-order complex amplitude network, not a relativistic theory. Group speeds have finite bounds; no assertion of strictly compact propagation support. Norm and full Hamiltonian are conserved, and a common constant can shift its spectrum positive without changing occupations. No prime, zeta, logarithmic eigenvalue or golden target is input.

At fixed longitudinal Fourier k, the bare carrier has energy 0 and mediator modes have energy D(k)+epsilon(q), D=Delta+2-2cos(k), epsilon=2 sum_j(1-cos(q_j)), local coupling g/sqrt(M) to each transverse plane wave (M sites). Define G_d(b)=average_q 1/(b+epsilon), G2_d(b)=average_q 1/(b+epsilon)^2. The isolated eigenvalue E<0 is the unique root E=-g^2 G_d(D-E): the left side of E+g²G increases strictly from negative to positive as E runs from -infinity to 0. Its normalized carrier weight is Z=(1+g²G2_d(D-E))^-1, from the actual eigenvector with mediator components proportional to -g/(D+epsilon-E). Implicit differentiation, equivalently Hellmann-Feynman since the mediator projection is dH/dD, yields the exact observable identity

dE/dD = 1-Z, hence dE/d(log k) = 2 k sin(k)(1-Z) for 0<k<pi.

In physical units the branch velocity is (Ja/hbar) 2sin(k)(1-Z). This is a testable relation between independently measured spectral slope and carrier/mediator intensity. It is not an adjustable log slope. For the infinite transverse square lattice, epsilon~|q|² near q=0, so G_2(b)=(1/(4pi))log(1/b)+O(1) and G2_2(b)~1/(4pi b) as b goes to zero, by integration over a small momentum disk (the rest stays bounded for G and subleading for its derivative). In d=1 and d=3, G2_d instead scales as b^(-3/2) and b^(-1/2), with constants 1/4 and 1/(8pi). In the weak-coupling intermediate regime Delta<<k²<<1 and g² log(1/k)<<k², D-E~k² and Z~1, giving dE/d(log k)~g²/(2pi). This requires a joint scaling limit, not k→0 at fixed g. The true branch is smooth at k=0, bounded over the Brillouin zone, and dE/dlog k vanishes at both ends. A logarithmic window arises from a constant low-energy transverse density of states, not an infinite logarithmic frequency ladder, nor a half Gibbs singularity. Fixed finite or normalized bounded-band state counting gives no finite-temperature divergence of the PSI15 type.

For any finite transverse volume with distinct full eigenvalues e_j grouped by exact degeneracy and nonnegative carrier weights w_j summing to one, initial bare carrier survival is P(t)=|sum_j w_j exp(-i e_j t)|². The signed cross terms are exactly 2 sum_{i<j} w_i w_j cos((e_i-e_j)t); finite time mean on [0,T] is sum_{i,j} w_i w_j sinc((e_i-e_j)T), sinc(x)=sin(x)/x, and infinite time mean is sum_j w_j². If the bound state has weight Z>=1/2, the triangle inequality yields P(t)>=(2Z-1)² at every t. No prime phases required. A uniform local carrier Kerr term (u/2)sum_x |a_x|^4 has exact isolated-band projected vertex proportional to u sqrt(Z_i Z_j Z_k Z_l) delta_(i+j-k-l mod N), because the actual bound-state carrier component is sqrt(Z_k). Nonlocal linear response changes those weights but preserves additive longitudinal momentum; neither it nor this projected nonlinear interaction gives multiplicative selection. This vertex is an analytic projection, not a nonlinear time-evolution test; leakage outside the branch would need a controlled estimate.

### Executed CPU experiment

NumPy/SciPy local container, exit 0. J=1, g=.02, Delta=1e-5, longitudinal N=4096, predetermined n=32,40,...,128. No prime or zeta input. Integrate the last transverse axis analytically by the elementary integral of (a+2-2cos q)^-1; quadrature remaining axes. d=1/2/3 are power-law dimensional controls. In d=2 at quadrature L=512, energy endpoints -0.000298287608 and -0.000212994023, carrier weight .988393114 to .999158644. Logarithmic slope relative to unfitted g²/(2pi) ranged .878275874 to 1.012501102; CV .03877563. For d=1 CV .1339664 and slope ratio 15.24186..22.78474; d=3 CV .3841134 and ratio .02433464...10198750. L=64,128,256,512,1024 comparison shows coarse L=64 spuriously gives better slope agreement; convergence L=512→1024 changes reported max slope deviation by <3e-11. Fixed g low-n rounding and high-n bounded-band turnover both observed, including zero slope at n=0 and n=2048. 16 random-energy controls (65536 iid uniform [0,8] levels, constant DOS, no physical spatial geometry) yield slope CV .00913..10975, median .04972; mean slope relative to independent g²/4 prediction median .92234. Random constant-DOS controls can imitate the log window, demonstrating non-uniqueness, not physical disorder equivalence.

Six actual real-space finite Hamiltonians (transverse square sizes 12 and 20, n=0,64,256) independently diagonalized, Schur eigenvalue agreement <1e-12, carrier residue agreement <1e-10. Propagated exactly by spectral evolution for 4001 samples through time 20000 each, evaluated full coherent finite-window averages, and checked norm and energy at t=123.45. Maximum sampled norm error 2.56e-14, energy error 2.04e-16 in J units. Finite-window means for L=20 n=0,64,256 were .51238308,.97908789,.99955444; sampled minima .0118611,.9584119,.9991807. Corresponding Z=.5543477,.9894452,.9997772; small box n=0 retains substantial zero-transverse-mode mixing, so those results are not continuum survival estimates. Independent central finite differences verify derivative identity within 1e-8. All executable assertions passed locally, not CI or laboratory.

Reproduction (executed script):
~~~python
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigh
rng=np.random.default_rng(20261202)
g=.02; Delta=1e-5; N=4096
# Units: all energies measured in mediator hopping J; time hbar/J.
# Infinite last transverse lattice direction integrated analytically.
def green(d,L):
    x=2-2*np.cos(2*np.pi*np.arange(L)/L)
    x=0. if d==1 else x if d==2 else x[:,None]+x[None,:]
    def G(b):
        a=b+x; p=a*(a+4)
        return np.mean(p**-.5),np.mean((a+2)*p**-1.5)
    return G

def solve(D,G):
    E=brentq(lambda e:e+g*g*G(D-e)[0],-1,0,xtol=1e-15)
    Z=1/(1+g*g*G(D-E)[1]);return E,Z

def scan(G,ns):
    k=2*np.pi*np.asarray(ns)/N; D=Delta+2-2*np.cos(k)
    a=np.array([solve(x,G) for x in D]); E,Z=a.T
    slope=(1-Z)*2*k*np.sin(k)
    return E,Z,slope
ns=np.arange(32,129,8);target=g*g/(2*np.pi)
for d in [1,2,3]:
    E,Z,S=scan(green(d,512),ns)
    print('dimension',d,'E endpoints',E[[0,-1]],'Z endpoints',Z[[0,-1]],'slope/target',S.min()/target,S.max()/target,'CV',S.std()/S.mean())
for L in [64,128,256,512,1024]:
    E,Z,S=scan(green(2,L),ns)
    print('quadrature',L,'E endpoints',E[[0,-1]],'slope error',max(abs(S/target-1)))
# Random edge-density controls: iid uniformly distributed energies, no spatial geometry.
for i in range(16):
    x=rng.uniform(0,8,65536)
    def G(b):
        a=b+x;return np.mean(1/a),np.mean(1/a**2)
    E,Z,S=scan(G,ns)
    if i==0: rows=[]
    rows.append([S.std()/S.mean(),S.mean()/(g*g/4)])
print('random CV range and slope ratio median',np.min(rows,0),np.max(rows,0),np.median(rows,0))
# Low-k feedback rounding and bounded high-k band.
E,Z,S=scan(green(2,1024),[0,1,2,4,8,16,32,64,128,256,512,1024,2048]); print('crossover',np.c_[[0,1,2,4,8,16,32,64,128,256,512,1024,2048],E,Z,S/target])
# Full finite real-space transverse Hamiltonian vs independent Schur solution.
for L in [12,20]:
    x=2-2*np.cos(2*np.pi*np.arange(L)/L); b0=(x[:,None]+x[None,:]).ravel()
    A=np.zeros((L,L))
    for i in range(L): A[i,i]=2; A[i,(i+1)%L]=-1;A[i,(i-1)%L]=-1
    K=np.kron(A,np.eye(L))+np.kron(np.eye(L),A)
    for n in [0,64,256]:
        k=2*np.pi*n/N;D=Delta+2-2*np.cos(k)
        def G(b):
            z=b+b0;return np.mean(1/z),np.mean(1/z**2)
        E,Z=solve(D,G)
        H=np.zeros((L*L+1,L*L+1));H[1:,1:]=K+D*np.eye(L*L);H[0,1]=H[1,0]=g
        e,V=eigh(H);w=V[0,:]**2
        assert abs(e[0]-E)<1e-12 and abs(w[0]-Z)<1e-10
        t=np.linspace(0,2e4,4001); groups=[]
        for ee,ww in zip(e,w):
            if groups and abs(ee-groups[-1][0])<1e-10:groups[-1][1]+=ww
            else:groups.append([ee,ww])
        ge,gw=np.array(groups).T
        obs=abs(np.exp(-1j*t[:,None]*ge)@gw)**2
        diff=ge[:,None]-ge[None,:]; avg=gw@np.sinc(diff*t[-1]/np.pi)@gw
        c=V@(V[0,:]*np.exp(-1j*e*123.45)); norm=abs(c@c.conj()-1);energy=abs(np.vdot(c,H@c))
        print('full',L,n,'E',E,'Z',Z,'survival min',obs.min(),'mean finite',avg,'infinite',gw@gw,'norm err',norm,'energy err',energy)
        assert norm<1e-10 and energy<1e-10
G=green(2,512)
for n in ns:
    k=2*np.pi*n/N;D=Delta+2-2*np.cos(k);E,Z=solve(D,G); h=1e-7
    deriv=(solve(D+h,G)[0]-solve(D-h,G)[0])/(2*h)
    assert abs(deriv-(1-Z))<1e-8
print('all assertions passed')
~~~
Numerical grouping tolerance 1e-10, so infinite-time means are numerical degeneracy-group estimates rather than exact finite arithmetic; finite-window differences due to grouping are small on the tested time scale. The script calculates the finite-window mean from the sinc formula, not from numerical time quadrature (the sampled time series supplies minimum only). Finite-difference and eigenpair checks are independent. Numerical parameters illustrative and not fitted to any measured constants.

Conditional lab discriminant: fabricate or simulate reciprocal nearest-neighbor resonator line locally hybridized to a 2D transverse bath; measure branch frequency derivative under longitudinal phase twist and its carrier intensity fraction independently, test dE/dD=1-Z with measured J and lattice spacing. Replace the bath by a 1D/3D network or change gap/coupling; distinguish quadratic low-k rounding from a real infinite log ladder. Finite bandwidth, material loss and actual amplitude normalization require calibration. Random constant DOS can mimic the log window; neither the logarithm nor a half exponent is unique to arithmetic. No laboratory experiment performed.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for this scoped model. P1 remains OPEN. No fundamental physical discovery or decisive broader falsification; no routine notification. Manager handoff: PSI16 supplies the dynamical mediator counterpart to PSI15; logarithmic window tied to carrier residue and band-edge DOS, not a prime-selective law. Retire this class as a sufficient arithmetic mechanism; next distinct candidate should supply a physically independent conserved charge or geometry that changes the interaction selection rather than another DOS sweep. No changes to manager board, old projects, gates or schedules.


## PSI17 — 2026-12-02 — internal charge plus spatial rotation protects a dark nonlinear conversion channel, not arithmetic

Preflight: root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity protocol 61459cfddab270c187cf628ed60b84749d290a0c, current manager P-M18 BOARD e201b242f3872ab4eba4e0a10494e64860e64f37, owned record 9939b1e606ffd91a28a10e20754e111d2796de57 (PSI3,4,14,15,16 and prior headings), supplied conversation history read. P-M18 assigns independently conserved internal charge in two-dimensional mode conversion. PSI3 lacked particle-number conservation; PSI14 was a single elastic chain; PSI15/16 retained additive angular momentum. This is a two-charge, two-dimensional local conversion model, with an exact combined rotation/charge invariant subspace, not another fit of logarithmic frequencies. Earlier full transcripts and unrelated Cathedral state not freshly recovered. No old project gates, queues, workflows or peer files touched. P1 OPEN.

### Independent conservative model and exact signed cancellation

On a periodic square lattice with N sites per side and two complex canonical fields a,b, consider the autonomous Hamiltonian (per site, dimensionless)
 H = mean[a* L_a a + b* L_b b + g(b* a² + b a*²)].
L_a is the positive nearest-neighbor square lattice Laplacian with directional hoppings 1+delta,1-delta; L_b is half the isotropic Laplacian plus positive detuning nu. Real coupling g. Units: hopping J, time hbar/J, lattice spacing a0 for physical momentum, dimensionless classical canonical amplitudes in a fixed occupation unit; g is the conversion energy in J units for this amplitude normalization. This is a classical second-harmonic or two-species conversion Hamiltonian, not a claimed physical realization of arithmetic or a laboratory measurement. The fields have canonical equations
 i a_t = L_a a + 2g a* b, i b_t = L_b b + g a².
Independent U(1) charge symmetry (a,b)->(exp(i theta)a,exp(2i theta)b) gives Q=mean(|a|²+2|b|²). H conserved by Hamilton's equations. At finite N, positive conserved Q bounds all amplitudes, giving global solutions regardless of cubic energy sign across different Q sectors. This is bounded dynamics, not an assertion of spectral stability of every stationary state.

With Fourier coefficient normalization a_k=N^-2 sum_x a_x exp(-ik.x), the b vertex is g sum_{p+q=k mod N} a_p a_q; the a vertex is 2g sum_{q-p=k mod N} a_p* b_q. Thus both internal charge and lattice momentum combine additively (charge 1+1=2), not by multiplication of mode labels. At delta=0 the model is invariant under 90-degree spatial rotation R, and R can be combined with the independent charge symmetry. Initially excite the four a modes (r,0),(0,r),(-r,0),(0,-r) with equal amplitude A and phases (1,i,-1,-i), b=0. With R acting on modes by counterclockwise rotation, Ra=-i a. Equivariance of the full coupled ODE and uniqueness then give Ra=-i a and Rb=-b for every time: apply the combined symmetry (i R a,-R b), which fixes the initial condition. Since R fixes the uniform b mode,
 b_0(t)=0 exactly for all t, all g, all A, and any rotation-invariant linear dispersions. This is not a weak-pump approximation, and other b modes are allowed to carry charge. It is a physical mechanism for coherent signed cancellation with nonlinear backreaction, but comes from a prepared spatial representation and charge, not self-selection of prime modes. At fixed T, breaking the a hopping symmetry by delta reverses sign under R; the combined transformation maps delta to -delta with the same initial condition and opposite uniform b amplitude. Smooth ODE parameter dependence makes b_0 odd in delta, hence its intensity O(delta²) near zero even at finite pump strength (no uniform-in-T bound asserted).

The independently chosen resonance readout is nu=2e, e=2-2cos(2pi r/N), which can be calibrated against linear a frequencies; it is explicitly an experimental tuning, not an emergent physical constant. At fixed finite T and small A, a_k is its free evolution plus O(A³); initially empty b is O(A²) with next correction O(A⁴) by smooth dependence and the equations. For arbitrary unit pump phases v_j in the stated ordering,
 b_0(T) = -i 2g A² exp(-i nu T) [v_0 v_2 I(d_x)+v_1 v_3 I(d_y)]+O(A⁴),
 I(d)=T exp(-idT/2) sinc(dT/2), d_x=2e(1+delta)-nu, d_y=2e(1-delta)-nu for the local hopping model; sinc(x)=sin(x)/x.
Thus the signed cross term inside the intensity is 2 Re[v_0 v_2 conj(v_1 v_3) I(d_x) conj(I(d_y))], not a sum of independent pump intensities. For dark phases and small delta, d_x=-d_y=2e delta, yielding leading weak-pump intensity 16 g² A⁴ e² delta² T⁴ as delta->0, with a relative detuning correction O((e delta T)²) for this coefficient. For delta=0 the ratio to the weak bright intensity is cos²(theta/2), theta=arg(v_0 v_2 conj(v_1 v_3)). Golden-angle preparation has no distinguished zero; exact cancellation is at phase difference pi. Changing detuning without breaking rotation leaves the exact symmetry-protected zero. No prime or zeta input, and no golden ratio in the dynamics.

### Executed CPU experiment

NumPy local container, OPENBLAS_NUM_THREADS=1, exit 0. N=24, r=3, g=.3, T=24, 50 complete trajectories: 12 symmetric bright/dark across 3 spectral powers and 2 amplitudes; 10 anisotropy/refinement runs; 4 deterministic phase settings including golden angle; 16 random phase controls; 8 random dispersion controls. Split linear Fourier steps exactly and onsite nonlinear step by RK4, with independent full Hamiltonian and charge checks. The spectral powers p=.5,1,2 preserve the shell frequency and rotation but only p=1 is the stipulated nearest-neighbor model; random real Fourier spectra are Hermitian translation-invariant controls, not asserted to be local. At A=.06 local bright b0 intensity .0049873242, total b charge fraction .7019703; dark b0 intensity 7.3419e-31 but total b charge fraction .01904958. Across all dark C4-preserving tests b0 intensity <1.31e-30, including symmetric random dispersion controls. At weak A=.015, bright .00003943784, dark 4.0827e-34, total b charge fraction .0884891 vs .00093646. Weak prediction bright .0000419904; factor difference from finite backreaction measured rather than tuned. For delta=.005,.01,.02,.04,.08 the dark intensity at dt=.01 is 2.00072241e-7,7.92395870e-7,3.04607205e-6,1.03762891e-5,2.12196535e-5; first doubling ratio 3.96055, the last deviates from quadratic owing to finite detuning. Observed/weak prediction .96509..96745; max timestep-refinement relative intensity difference 2.11e-7. Weak phase controls: phase 0 intensity 3.94378426e-5; pi/2 1.97015543e-5; pi 6.72e-34; golden angle 2.39996323 intensity 5.17088165e-6 (not zero). Random phase median 3.21612217e-5 (range 1.68434227e-7..3.71637443e-5). Four symmetry-breaking random band controls give b0 intensities 2.91054e-7..2.03342e-5; four symmetry-preserving counterparts stay dark even at larger A. Maximum sampled relative full H drift 1.399335e-7, Q drift 1.30851e-12. All assertions passed locally; no CI execution or laboratory result claimed. Numerical dark residual is floating-point roundoff, not the analytic bound.

Executed code:
~~~python
import numpy as np
rng=np.random.default_rng(20261202)
N=24; r=3; g=.3; T=24.; q=2*np.pi*np.fft.fftfreq(N); x=2-2*np.cos(q); ex=x[:,None];ey=x[None,:]; e=x[r]; nu=2*e
modes=[(r,0),(0,r),(-r,0),(0,-r)]
bright=np.ones(4,complex); dark=1j**np.arange(4)
def run(A,phases,delta=0,p=1,dt=.02,random_band=None):
    La=((1+delta)*ex+(1-delta)*ey)**p/e**(p-1);Lb=(ex+ey)/2+nu
    if random_band is not None:La=La+random_band
    aa=np.zeros((N,N),complex)
    for v,ij in zip(phases,modes):aa[ij]=A*v
    a=np.fft.ifft2(aa)*N*N;b=np.zeros_like(a)
    def obs(a,b):
        ca=np.fft.fft2(a)/(N*N);cb=np.fft.fft2(b)/(N*N)
        H=np.sum(La*abs(ca)**2+Lb*abs(cb)**2)+2*g*np.mean((b.conj()*a*a).real)
        Q=np.mean(abs(a)**2+2*abs(b)**2)
        return H,Q,abs(cb[0,0])**2,2*np.sum(abs(cb)**2)
    def f(a,b):return -2j*g*a.conj()*b,-1j*g*a*a
    h0,Q0,*_=obs(a,b);ea=np.exp(-.5j*dt*La);eb=np.exp(-.5j*dt*Lb);dh=dQ=0.
    def step_lin(a,b):return np.fft.ifft2(np.fft.fft2(a)*ea),np.fft.ifft2(np.fft.fft2(b)*eb)
    for j in range(round(T/dt)):
        a,b=step_lin(a,b);u,v=f(a,b);w,z=f(a+dt/2*u,b+dt/2*v);s,t=f(a+dt/2*w,b+dt/2*z);y,k=f(a+dt*s,b+dt*t)
        a+=dt/6*(u+2*w+2*s+y);b+=dt/6*(v+2*z+2*t+k);a,b=step_lin(a,b)
        if j%40==0 or j+1==round(T/dt):
            h,Q,*_=obs(a,b);dh=max(dh,abs(h/h0-1));dQ=max(dQ,abs(Q/Q0-1))
    h,Q,B,Btot=obs(a,b)
    def I(d):return T*np.exp(-1j*d*T/2)*np.sinc(d*T/(2*np.pi))
    pred=abs(2*g*A*A*(phases[0]*phases[2]*I(La[r,0]+La[-r,0]-nu)+phases[1]*phases[3]*I(La[0,r]+La[0,-r]-nu)))**2
    assert dh<2e-5 and dQ<1e-8
    return B,pred,Btot/Q0,dh,dQ
rows=[]
for A in [.06,.015]:
    for p in [.5,1.,2.]:
        for tag,ph in [('bright',bright),('dark',dark)]:
            z=run(A,ph,p=p);rows.append(z);print('symmetric',A,p,tag,z)
            if tag=='dark':assert z[0]<1e-24
for delta in [.005,.01,.02,.04,.08]:
    z=run(.015,dark,delta);zr=run(.015,dark,delta,dt=.01);rows.extend([z,zr]);print('broken',delta,z,zr,'relative weak',z[0]/z[1],'refine',abs(z[0]/zr[0]-1))
for theta in [0, np.pi/2,np.pi,2*np.pi/((1+np.sqrt(5))/2)**2]:
    ph=np.array([1,1,1,np.exp(1j*theta)]);z=run(.015,ph);rows.append(z);print('phase',theta,z)
for j in range(16):
    ph=np.exp(2j*np.pi*rng.random(4));z=run(.015,ph);rows.append(z)
    if j==0:ran=[]
    ran.append(z)
print('random phase median',np.median(ran,axis=0),'range',np.min(ran,axis=0),np.max(ran,axis=0))
for j in range(4):
    f=rng.normal(size=(N,N));idx=(-np.arange(N))%N
    rot=lambda a:a.T[idx,:]
    f=(f+rot(f)+rot(rot(f))+rot(rot(rot(f))))/4;f=.05*(f-f[r,0]);z=run(.06,dark,random_band=f);rows.append(z);assert z[0]<1e-24
    f2=.05*rng.normal(size=(N,N));z2=run(.015,dark,random_band=f2);rows.append(z2);print('random dispersion',j,z,z2)
print('max H, Q drift',np.max(rows,axis=0)[-2:]);print('all assertions passed')
~~~

Conditional laboratory discriminator: a reciprocal square array of two nonlinear mode species with independently calibrated conversion coefficient, hopping anisotropy, charge accounting and detuning. Prepare four equal coherent incoming modes with the specified rotation phases; read the uniform converted mode and the total converted charge independently. Sweep small anisotropy and compare C4-preserving changes, randomized phase and golden-angle preparations. The exact dark constraint survives nonlinear depletion but not arbitrary symmetry breaking; the small-anisotropy coefficient depends on independently measured dispersion. Real material loss, phase preparation error, additional interaction terms and finite geometry would need independent calibration. This is a prepared symmetry selection and known nonlinear-optics/charge-conversion mechanism, not claimed as a new law.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the finite symmetry theorem and executed model; P1 OPEN. No substantial fundamental discovery, no notification. Manager handoff: independent internal U(1) charge in a spatially local two-dimensional conversion system can give exact phase-sensitive signed cancellation, but momentum and charge both compose additively, and no logarithmic or prime hierarchy emerges. Do not keep sweeping symmetric phases. Next distinct candidate if manager permits: test a geometry with a physically independently conserved non-additive group composition or topological fusion channel, and distinguish its actual selection from arithmetic factorization without inserting prime labels; coordinate with certification lane's non-Abelian gauge work before proceeding. Preserve prior evidence and schedule.


## PSI18 — 2026-12-02 — non-Abelian spatial fusion is not arithmetic multiplication; nonlinear cascade discriminator

Preflight: root AGENTS, continuity protocol 61459cfddab270c187cf628ed60b84749d290a0c, manager BOARD P-M18 (latest retrieved handoffs), prior owned record d7e02f9170e0e96a640796232d4e615e1344c5fb including PSI17, and supplied conversation read. PSI17 establishes additive U(1) charge and a prepared C4 dark channel. PSI18 instead tests actual noncommuting SO(3) rotation generators on a spherical wave surface, without a gauge holonomy or loop-order experiment (reserved for certification). Earlier complete transcripts and unrelated Cathedral state not freshly retrieved. No old queues, gates, workflows, peer files or schedule edits.

### Conservative candidate and exact vertex

Let dOmega/(4pi) be the normalized area measure on a round sphere of radius R. Use harmonics normalized in this measure, Y_lm=sqrt(4pi) times the standard unit-area harmonics. Take three complex canonical wave-envelope fields a,c,b on the sphere, with a finite rotation-invariant Galerkin cutoff L. Dimensionless Hamiltonian

 H = sum_{j=a,c,b} <j,Dj> + 2g Re <b,ac> + eps <b,Vb>,
 D = (1 - Delta_unit)^p, V = (3 cos(theta)^2-1)/2.

Units: frequency Omega0, time Omega0^-1, energy per occupation unit hbar Omega0, radius R fixes angular momentum-to-wave-number conversion; p=1/2 is a positive-frequency massive scalar dispersion with c=Omega0 R and gap Omega0. The complex first-order envelope interaction is a stipulated effective conservative mode-conversion system, not a derivation of that nonlinear term from a microscopic local second-order wave equation. Other p values and independently sampled shell dispersions are controls, not claims of identical local material dynamics. g and eps dimensionless, illustrative. The orthogonal projection P_L is applied to products in the equations

 i a_t = Da + g P_L(conj(c)b),
 i c_t = Dc + g P_L(conj(a)b),
 i b_t = Db + g P_L(ac) + eps P_L(Vb).

The autonomous H and two independent charges Qa=||a||²+||b||², Qc=||c||²+||b||² are exactly conserved; positive charges bound finite-dimensional trajectories globally. At eps=0, rotation invariance gives conserved total angular momentum J=sum_j <j,L_vec j>, with L_vec dimensionless SO(3) generators satisfying [Lx,Ly]=i Lz. At eps nonzero the axisymmetric quadrupole preserves only axial rotation; external static anisotropy can exchange transverse angular momentum but not energy. No primes, zeta, golden ratio or arithmetic eigenvalues appear in this evolution.

For pure input shells l,r the first conversion vertex P_L(ac) has angular degrees |l-r|<=s<=l+r with l+r+s even. Upper bound and parity follow from the decomposition of a product of homogeneous harmonic polynomials of degrees l,r into powers of |x|² times homogeneous harmonics; lower bound follows by permuting the three indices in the harmonic integral (conjugation preserves degree) and applying the upper bound to the other pair. Equivalently this is the usual SO(3) product selection; the actual local scalar vertex retains only the parity-allowed channels, even though the tensor representation includes every intermediate spin. Each shell has independently fixed dimension d_l=2l+1. A putative multiplicative output dimension d_s=d_l d_r requires s=(d_l d_r-1)/2=l+r+2lr > l+r for l,r>0. Thus the exact first local vertex is zero at that dimension, regardless of linear resonance, phases, or rotation-invariant dispersion. The tensor-product dimension identity is a SUM over representation dimensions, not a single physical shell. This excludes that particular identification of arithmetic labels with irreducible rotation dimensions, not every form of emergent arithmetic or RH as physics.

Crucially the selection is a first-vertex statement, not an all-time prohibition. For initial a=A a1, c=A c1 in l=r=1 and b=0, finite-dimensional smooth Hamiltonian dynamics imply a,c=O(A) with corrections O(A³), b=A² b2+A⁴ b4+O(A⁶) at fixed time. b2 is supported only in degrees 0,2 for eps=0. Therefore allowed output intensity is O(A⁴), dimension-product output l=4 is O(A⁸), and its coefficient can be nonzero via cascaded conversion. These orders follow from the Duhamel expansion, not fitted exponents; if a leading coefficient happens to vanish they are upper bounds. Under a small quadrupole eps the l=2 output propagates into l=4 at O(eps A²), so l=4 intensity may scale as eps² A⁴ when that path dominates the intrinsic A⁴ amplitude. Interference between these paths is allowed. The physical signed amplitude is a coherent sum of Gaunt-weighted products, not multiplication of intensities. This distinguishes rotation-representation bookkeeping, dynamical multiple conversion, and explicitly broken rotational symmetry.

### Executed finite Hamiltonian experiment (local container)

NumPy / SciPy 1.17 (sph_harm_y), OPENBLAS_NUM_THREADS=1, exit 0. Normalized spherical quadrature uses Gauss-Legendre nodes and periodic azimuth; exact for the needed harmonics and cubic integrals in exact arithmetic (azimuth removes unequal total m; remaining associated-Legendre products with even total |m| are polynomials of bounded degree). Verified Gram matrix to <2e-13. Thirty independent random input-shape pairs over five shell combinations (1,1),(1,2),(1,3),(2,2),(2,3); target degrees 4,7,10,12,17, respectively, computed in L=18 basis, not omitted by cutoff. Worst forbidden power fraction 4.42990268855e-28. Thirty isotropic random output-vector controls (not physical Hamiltonians) put median .06094855 of their power in those target shells, range .02020520..11559625.

Executed 18 full autonomous trajectories: four amplitude runs, three cutoff/timestep controls, three dispersion-power controls, four random positive rotation-invariant shell dispersions, four quadrupole controls (including zero). Initial dipole shapes fixed, g=.25, T=2; no tuning to resonance. For A=.04,.08,.16,.32 the allowed intensities are 1.873953614e-7,2.995190888e-6,4.772319775e-5,7.509763404e-4; corresponding l=4 intensities 1.843272719e-16,4.712584739e-14,1.200110544e-11,3.008900430e-9. Amplitude doubling ratios allowed 15.9833,15.9333,15.7361 (prediction 16); l=4 255.664,254.661,250.719 (prediction 256). A=.16, dt halved target changes relatively 2.38e-7; cutoff 4 versus 6 changes target .000450; cutoff 8 versus 6 agrees to displayed precision. At A=.04, eps=.05,.1,.2 gives l=4 intensity 2.750239599e-11,1.100650561e-10,4.411729610e-10, ratios approximately four. Symmetric random and power-law spectra retain suppressed high-order output; no claim of universal nonzero leading coefficient. Maximum sampled relative H drift 2.075e-9, charge drift 2.258e-9; max rotation-preserving angular-momentum drift normalized by A² 1.412e-9. Quadrupole transfers transverse angular momentum, not a conservation failure. No CI or laboratory execution claimed.

Executed reproduction (the unused conditional in the original f assignment simplified):
~~~python
import numpy as np
from scipy.special import sph_harm_y
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(20261202)
def basis(L):
    x,w=leggauss(2*L+3); p=2*np.pi*np.arange(4*L+3)/(4*L+3)
    th,ph=np.meshgrid(np.arccos(x),p,indexing='ij')
    W=np.repeat(w/2/len(p),len(p))
    ll=np.array([l for l in range(L+1) for m in range(-l,l+1)])
    mm=np.array([m for l in range(L+1) for m in range(-l,l+1)])
    B=np.column_stack([np.sqrt(4*np.pi)*sph_harm_y(l,m,th,ph).ravel() for l,m in zip(ll,mm)])
    P=B.conj().T*W
    assert np.max(abs(P@B-np.eye(len(ll))))<2e-13
    return ll,mm,B,P,th.ravel()
def vec(l,ll):
    a=np.zeros(len(ll),complex)
    z=rng.normal(size=2*l+1)+1j*rng.normal(size=2*l+1)
    a[ll==l]=z/np.linalg.norm(z)
    return a
ll,mm,B,P,th=basis(18); worst=0; random_f=[]
for l,r in [(1,1),(1,2),(1,3),(2,2),(2,3)]:
    target=((2*l+1)*(2*r+1)-1)//2
    for j in range(6):
        a,c=vec(l,ll),vec(r,ll)
        b=P@((B@a)*(B@c)); pow=abs(b)**2
        forbidden=(ll<abs(l-r))|(ll>l+r)|((ll+l+r)%2!=0)
        leakage=pow[forbidden].sum()/pow.sum()
        worst=max(worst,leakage); assert leakage<1e-24
        z=rng.normal(size=len(b))+1j*rng.normal(size=len(b))
        random_f.append((abs(z[ll==target])**2).sum()/(abs(z)**2).sum())
        assert target>l+r
    print('static',l,r,'allowed',list(range(abs(l-r),l+r+1,2)),'target',target)
print('worst forbidden power fraction',worst,'random isotropic target fractions median/range',np.median(random_f),min(random_f),max(random_f))
za=np.array([1+.3j,.4-.7j,-.2+.1j]); za/=np.linalg.norm(za)
zc=np.array([.2-.4j,1+.1j,.3+.8j]); zc/=np.linalg.norm(zc)
g=.25; T=2.
def run(A,L=6,dt=.01,p=.5,eps=0,random_shell=None):
    ll,mm,B,P,th=basis(L); D=len(ll); omega=(1+ll*(ll+1))**p
    if random_shell is not None:omega=omega*random_shell[ll]
    V=P@((.5*(3*np.cos(th)**2-1))[:,None]*B); V=(V+V.conj().T)/2
    jp=np.zeros((D,D),complex)
    for i,(l,m) in enumerate(zip(ll,mm)):
        if m<l:jp[i+1,i]=np.sqrt((l-m)*(l+m+1))
    y=np.zeros((3,D),complex);y[0,ll==1]=A*za;y[1,ll==1]=A*zc
    def f(y):
        a,c,b=B@y[0],B@y[1],B@y[2]
        q=np.array([P@(c.conj()*b),P@(a.conj()*b),P@(a*c)])
        z=omega*y+g*q; z[2]+=eps*(V@y[2]); return -1j*z
    def obs(y):
        a,c,b=(B@y[0],B@y[1],B@y[2])
        E=np.sum(omega*abs(y)**2)+eps*np.vdot(y[2],V@y[2]).real+2*g*np.vdot(y[2],P@(a*c)).real
        Jp=sum(np.vdot(z,jp@z) for z in y); Jz=np.sum(mm*abs(y)**2)
        Q=np.array([np.vdot(y[0],y[0]).real+np.vdot(y[2],y[2]).real,np.vdot(y[1],y[1]).real+np.vdot(y[2],y[2]).real])
        return E,Q,np.array([Jp.real,Jp.imag,Jz])
    E,Q,J=obs(y); drift=np.zeros(3)
    for i in range(round(T/dt)):
        k1=f(y); k2=f(y+dt/2*k1); k3=f(y+dt/2*k2); k4=f(y+dt*k3)
        y+=dt/6*(k1+2*k2+2*k3+k4)
        if i%20==0 or i+1==round(T/dt):
            h,q,j=obs(y)
            drift=np.maximum(drift,[abs(h/E-1),np.max(abs(q/Q-1)),np.linalg.norm(j-J)/A**2])
    pow=abs(y[2])**2; target=pow[ll==4].sum(); allowed=pow[(ll==0)|(ll==2)].sum()
    assert max(drift[:2])<1e-5
    if eps==0:assert drift[2]<1e-5
    return allowed,target,*drift
rows=[]
for A in [.04,.08,.16,.32]:
    z=run(A);rows.append(z);print('amplitude',A,z)
print('doubling allowed and target',np.array(rows[1:])[:,:2]/np.array(rows[:-1])[:,:2])
for L,dt in [(4,.01),(6,.005),(8,.01)]:print('refinement',L,dt,run(.16,L,dt))
for p in [.25,.75,1.]:print('power dispersion',p,run(.16,p=p))
for j in range(4):print('random dispersion',j,run(.16,random_shell=rng.uniform(.7,1.3,7)))
for eps in [.0,.05,.1,.2]:print('quadrupole',eps,run(.04,eps=eps))
print('all assertions passed')
~~~

Conditional physical test: two distinguishable dipole-mode wave species on a spherical resonator with independently calibrated local sum-frequency conversion and a third output species. Record full angular spectrum, not only total emitted power; compare l=0,2 versus l=4 as pump amplitude is doubled, then add calibrated axisymmetric quadrupole perturbation in the output species. Weak regime and fixed observation time required; strong cascades, finite shell symmetry, damping and alternate vertices need independent calibration. An l=4 signal alone does not certify a multiplicative vertex. This is a scoped physical mechanism exclusion with a cascade discriminator, based on standard angular momentum selection, not a new fundamental discovery or universal obstruction. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1 OPEN. No routine notification.

Manager handoff: PSI18 excludes one non-additive representation-dimension interpretation, not all non-Abelian physics. Retire SO(3) single local scalar vertex as sufficient arithmetic selection. Next distinct candidate, subject to manager: a dynamically generated scale coordinate whose mode labels are not a preselected representation dimension; distinguish local scale transport from arithmetic primitive orbits. Avoid certification's gauge-loop experiment and previous logarithmic DOS sweeps. RESUME HERE: check manager board for a fresh physical assignment and preserve PSI18 as an exact selection/cascade negative control.


## PSI19 — 2026-12-02 — autonomous scale expansion creates a half-envelope and logarithmic phase, without arithmetic selection

Preflight: AGENTS 8db0201d, continuity protocol 61459cfd, BOARD fe81356a (P-M25 assignment: dynamically generated scale coordinate with local scale transport, not fixed arithmetic grid), owned prior blob 8fe46437416b5146b5a8987461a0d40d8577d421 including PSI15–18, and supplied conversation read. Earlier complete transcripts and unrelated Cathedral state not freshly retrieved. PSI15 generated a logarithmic dispersion using inverse-chord coupling; PSI18 excluded direct representation-dimension multiplication. Here the scale itself is dynamical, and the phase law comes from expansion, not a prescribed spectrum or external clock. No protected files, old gates, peer files, schedules or queues edited.

### Native model and exact conservation

Consider an ideal radial mechanism with N equal beads at common radius R>0, constrained by frictionless radial/angle guides and uniform radial degree of freedom (effective total radial inertia M, including bead radial inertia). Each bead has angular displacement q_j from its reference position, with nearest-neighbor torsional springs measuring displacement differences; angular inertia m R². The quadratic torsional law is the stipulated ideal mechanical model, not a claim that fixed Cartesian-length springs have this law. Use positive Hamiltonian

 H=P²/(2M)+sum_j p_j²/(2m R²)+ (k/2) sum_j (q_{j+1}-q_j)².

q is dimensionless, k has energy units, m and M mass, R length, P radial momentum, p angular momentum. Rdot=v=P/M, pdot=-K q, qdot=p/(m R²), vdot=sum p_j²/(M m R³), with K=k times periodic graph Laplacian. No primes, zeta, golden ratio, prescribed exponential scale or fitted constants. Set zero mean q,p to remove global rotation. Start at R0>0 and v0>0. H is exactly conserved and v nondecreasing bounded above by sqrt(2H/M); hence no collapse. This is autonomous ideal constrained mechanics, not a fully modeled actuator or moving-boundary field.

Define u=int_0^t dt'/R(t'), w=p/(mR); derivatives in u:

 (log R)'=v, q'=w, w'=-v w-Kq/m, v'=m||w||²/M.
 H=M v²/2 + m||w||²/2 + q^T Kq/2.

The apparent angular damping is exactly radial energy transfer, not dissipative physics. Since v in [v0,sqrt(2H/M)], u diverges as physical t diverges. On the mean-zero subspace K positive, the angular energy E satisfies E'=-m v||w||². A common strict Lyapunov function E+epsilon m q·w proves exponential decay in u: its derivative is -m(v-epsilon)||w||²-epsilon q^T Kq-epsilon m v q·w, negative definite for sufficiently small epsilon by Young's inequality using positive spectral gap, v0>0 and finite upper speed. It is equivalent to E. Consequently v->v_inf=sqrt(2H/M), with exponentially decaying v_inf-v, and R=C exp(v_inf u)(1+o(1)), t~R/v_inf. This proves the logarithmic coordinate emerges asymptotically from the autonomous energy transfer. It is not the assumed prime log time.

For any nonzero normal mode K e_j=m c_j² e_j, its angle obeys Q_j''+v Q_j'+c_j² Q_j=0. Set Q_j=R^(-1/2)Y_j (constant reference R0 can be included to make power dimensionless). The exact transformed equation is

 Y_j''+[c_j²-v²/4-v'/2]Y_j=0.

As u->infinity the bracket tends to c_j²-v_inf²/4 with exponentially decaying correction. If c_j>v_inf/2, the first-order transformed oscillator's bounded fundamental rotation and integrable perturbation imply by variation of constants an asymptotic sinusoid with constant coefficients, not both zero for nonzero initial mode (the rotated propagator and its inverse converge by the integrable perturbation bound). Hence

 Q_j(t)=R(t)^(-1/2) [A_j cos(b_j log(R/R0))+B_j sin(b_j log(R/R0))+o(1)],
 b_j=sqrt((c_j/v_inf)²-1/4).

This is an exact half-amplitude exponent with logarithmic physical phase and a dynamical critical speed, independent of arithmetic. Below threshold the limiting characteristic roots in log radius are -1/2 +/- sqrt(1/4-(c_j/v_inf)²), giving nonoscillatory branches (no claim every initial condition excites the slow branch); at equality the limiting matrix has repeated root, not an oscillatory phase. The critical ratio is material and energy dependent, not a zeta zero statement or Gibbs convergence threshold. The half exponent is caused by a single inverse-radius inertia law and amplitude normalization. In the actual ring c_j=2 sqrt(k/m)|sin(pi j/N)|, not a prime-log grid; even as N grows the standard local dispersion remains nonarithmetic. Random and rank-power positive spring matrices provide spectral nulls with the same transformation, not claims of local springs. For a linear detector combining two propagating mode amplitudes, squared analytic signal contains signed cross term 2 Re(C_j conj(C_l) exp(i(b_j-b_l)log(R/R0)))/R at leading order. Equal b yields phase-controlled cancellation or enhancement; golden phase has no distinguished property without an additional symmetry or dynamics. Neither conserved total energy nor local flux singles out prime labels.

Local transport in ring, exact in u: let d_j=q_{j+1}-q_j, e_j=m w_j²/2+k(d_j²+d_{j-1}²)/4, J_j=-k(w_j+w_{j+1})d_j/2. Then e_j'=J_{j-1}-J_j-m v w_j². Physical time current is J_j/R; local radial work rate m v w_j²/R, whose sum equals d(Mv²/2)/dt. This distinguishes actual energy transport from detector interference.

### Executed tests

Local container, NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, exit 0. Dimensionless units R0=m=k=1, N=12,M=16. Twenty-eight complete u-coordinate trajectories: eight ring tests (four initial speeds .5,1.5,3.5,4.5, two amplitudes .03,.3), eight spectral-control trajectories (rank powers .5,1,2 and random positive matrices at two speeds), eight seeded random controls at v0=1.5 (one repeats seed zero), four tighter tolerance repeats. All energy and monotone-speed assertions passed. The .3 ring tests predict and resolve respectively 11,9,3,0 oscillatory modes of eleven; classifications are calculated from independently known c and total energy, not fitted. Maximum sampled relative energy drift 3.484e-12; terminal angular energy fraction across all runs <=2.323e-6. The maximum measured underdamped phase slope relative deviation from predicted sqrt(c_j²-v_inf²/4) in u was 8.191e-4 (random control), ring <=1.311e-4. At v0=3.5 and A=.3 the late overdamped fit error changes from .05115 to .02127 under tighter tolerance; this fit is not numerically converged, likely mixing decay/transient and near-roundoff, and is not used as a certificate. Other slow-mode fits reported by code, not a universal error bound. Large log radius values up to 135 are ideal-model extrapolation, not physical hardware range. Solver evolved u exactly as transformed independent variable, not a prescribed R(t).

Four separate direct physical-time canonical integrations t=0..8 at A=.3 with integrated local flux and radial sink: maximum individual local energy balance residual 2.20e-13, maximum integrated radial work mismatch 2.04e-14. Measured radial energy gains .0787789962,.0878871196,.0611259393,.0471994398 for v0=.5,1.5,3.5,4.5 respectively, matching angular energy losses. Final radii 5.0564823,13.0223236,29.0060452,37.0036239. No actual hardware or CI execution.

Executed reproduction (first script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=12; M=16.; m=1.; U=30.
def run(v0,amp,kind='ring',tol=1e-10,seed=0):
    gen=np.random.default_rng(seed)
    if kind=='ring':
        K=2*np.eye(N)-np.roll(np.eye(N),1,axis=0)-np.roll(np.eye(N),-1,axis=0)
    else:
        Z=gen.normal(size=(N,N)); Z=Z@Z.T; P=np.eye(N)-np.ones((N,N))/N
        if kind=='random':
            K=P@Z@P; K*=2*N/np.trace(K)
        else:
            _,V=np.linalg.eigh(P@Z@P); vals=4*(np.arange(1,N)/(N-1))**float(kind); K=(V[:,1:]*vals)@V[:,1:].T
    lam,V=np.linalg.eigh(K); q0=V[:,1:]@np.full(N-1,amp/np.sqrt(N-1)); w0=np.zeros(N)
    E0=.5*M*v0*v0+.5*q0@K@q0; vinf=np.sqrt(2*E0/M)
    def f(u,y):
        a,v=y[:2];q=y[2:2+N];w=y[2+N:];return np.r_[v,m*(w@w)/M,w,-v*w-K@q/m]
    us=np.linspace(0,U,1501);sol=solve_ivp(f,[0,U],np.r_[0.,v0,q0,w0],t_eval=us,rtol=tol,atol=tol*1e-3,method='DOP853');assert sol.success
    a,v=sol.y[:2];q=sol.y[2:2+N];w=sol.y[2+N:];E=.5*M*v*v+.5*m*np.sum(w*w,axis=0)+.5*np.sum(q*(K@q),axis=0)
    drift=np.max(abs(E/E0-1)); assert drift<1e-7 and np.min(np.diff(v))>-1e-9
    Q=V.T@q; W=V.T@w; under=np.where(lam>vinf**2/4+1e-8)[0]; over=np.where((lam>1e-8)&(lam<vinf**2/4-1e-8))[0]
    errs=[]; overs=[]
    for j in under:
        Om=np.sqrt(lam[j]-vinf**2/4); phase=np.unwrap(np.angle(Q[j]-1j*(W[j]+vinf/2*Q[j])/Om)); ix=(us>=3)&(us<=min(10,20/vinf))
        slope=np.polyfit(us[ix],phase[ix],1)[0];errs.append(abs(slope/Om-1))
    for j in over:
        r=-vinf/2+np.sqrt(vinf**2/4-lam[j]); ix=(us>=15)&(us<=25); slope=np.polyfit(us[ix],np.log(abs(Q[j,ix])),1)[0];overs.append(abs(slope/r-1))
    return dict(v0=v0,A=amp,kind=kind,vinf=vinf,vfinal=v[-1],under=len(under),over=len(over),phase_err=max(errs,default=None),decay_err=max(overs,default=None),drift=drift,logR=a[-1],internal_fraction=(E[-1]-.5*M*v[-1]**2)/E0)
rows=[]
for v in [.5,1.5,3.5,4.5]:
    for A in [.03,.3]: rows.append(run(v,A))
for v in [1.5,3.5]:
    for kind in ['.5','1','2','random']: rows.append(run(v,.3,kind))
for seed in range(8):rows.append(run(1.5,.3,'random',seed=seed))
for v in [.5,1.5,3.5,4.5]:rows.append(run(v,.3,tol=1e-12))
for row in rows:print(row)
print('max drift',max(r['drift'] for r in rows))
~~~

Independent physical-time script:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
N=12; M=16.; m=1.; K=2*np.eye(N)-np.roll(np.eye(N),1,axis=0)-np.roll(np.eye(N),-1,axis=0)
lam,V=np.linalg.eigh(K);q0=V[:,1:]@np.full(N-1,.3/np.sqrt(N-1));w0=np.zeros(N)
for v0 in [.5,1.5,3.5,4.5]:
    def obs(q,w,v):
        d=np.roll(q,-1)-q;J=-.5*(w+np.roll(w,-1))*d
        ej=.5*w*w+.25*(d*d+np.roll(d,1)**2)
        return ej,np.roll(J,1)-J-v*w*w, v*w*w
    def f(t,y):
        R,v=y[:2];q=y[2:2+N];p=y[2+N:2+2*N];w=p/R
        ej,flux,sink=obs(q,w,v)
        return np.r_[v,(w@w)/(M*R),w/R,-K@q,flux/R,sink.sum()/R]
    y0=np.r_[1.,v0,q0,w0,np.zeros(N),0.]; sol=solve_ivp(f,[0,8],y0,rtol=1e-11,atol=1e-13,method='DOP853');assert sol.success
    y=sol.y[:,-1];R,v=y[:2];q=y[2:2+N];p=y[2+N:2+2*N];ej,*_=obs(q,p/R,v);ej0=obs(q0,w0,v0)[0]
    err=max(abs(ej-ej0-y[2+2*N:2+3*N]));energyerr=abs(.5*M*(v*v-v0*v0)-y[-1]);print(v0,R,err,energyerr,y[-1],np.sum(ej0-ej));assert max(err,energyerr)<1e-9
~~~

Physical discriminator: calibrate bead masses, total radial inertia, torsional stiffness and initial energy separately. Observe R(t), angle mode phases and radial kinetic gain. Test whether sqrt(R/R0) times a propagating angle mode has constant asymptotic amplitude and phase slope b_j versus log(R/R0), and whether increasing initial radial energy crosses the mode-specific speed 2c_j. Finite range, nonideal constraints, actuator work, nonlinear torsion and drag must be measured separately. A frozen radius control has ordinary harmonic phases in physical time and no radial work; random and generic spectral controls show the half-envelope is insensitive to arithmetic. This is a rigorous scoped explanation of logarithmic phase and 1/2 amplitude exponent from ordinary geometry and energy exchange, not evidence for RH, not a claim of literature novelty, and not the earlier squared-prime-energy threshold.

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1 OPEN. Manager handoff: independently emerging log coordinate AND half exponent coexist in a positive conservative model, but are generic across spectra and do not generate prime statistics. Do not promote coincident half factors to physical RH. No routine user notification; manager should audit the Lyapunov/variation-of-constants derivation and distinguish it from other scale-law experiments. Next distinct test, if manager agrees: allow local radial degrees of freedom and finite propagation of scale perturbations, check whether synchronization and half-envelope survive without an infinitely rigid common radial constraint; stop if only the same generic expansion law is reproduced. RESUME HERE: read current board, retain the executed local-work identity as discriminator, no further fixed-spectrum sweeps.


## PSI20 — 2026-12-02 — local radial transport and robustness of the half-envelope (no arithmetic selection)

Preflight: root AGENTS 8db0201d, continuity protocol 61459cfd, current BOARD 8872d454 (P-M26 spiral lane: dynamic scale with measured scale flux), owned PSI19 blob 160332f939ae807ef7022b6fe8084110927ab3e3, supplied conversation. The dedicated directory has no AGENTS.md (404). Other full transcripts and unrelated Cathedral records not exhaustively read; this is the separately directed RH physics project. PSI19 used an infinitely rigid common radius. This run specifically removes that assumption, calculates actual radial work and finite-stiffness bond currents, and compares disconnected expansion. No old gates, workflows, peer notes, schedules or Cathedral queues edited.

### Model, local conservation and asymptotic prediction

N independently moving radial coordinates R_i>0 and angular displacement q_i on ideal fixed reference guides; equal unit masses in dimensionless variables, conjugate momenta v_i,p_i. Positive Hamiltonian
H = sum_i (v_i^2+p_i^2/R_i^2)/2 + kr ||B R||^2/2 + q^T K q/2.
B is oriented incidence of a cycle; K=G^T diag(k_e) G is a connected positive torsion graph (unit nearest-neighbor springs in the native model). In physical units radial stiffness is energy/length^2, angular stiffness is energy, radial momentum is mass times speed and p is angular momentum; scale length and time by independent mechanical units before using the dimensionless equations. No arithmetic amplitudes, phi, zeta, prescribed expansion or fitted frequency law. This is an ideal guide/torsion mechanism, not a claim about ordinary Cartesian springs or relativistic causality. The radial spring has finite stiffness, not a rigid constraint; small radial perturbations on the uniform cycle have dispersion omega_r(k)=2 sqrt(kr)|sin(k/2)| and bounded group velocity in site-index units. No strict finite propagation support for a lattice ODE is asserted.

Rdot=v; vdot=-kr B^T B R + p^2/R^3; qdot=p/R^2; pdot=-K q (componentwise powers). Total H and sum p conserved; set sum p=0. Per-site radial energy e_r,i=v_i^2/2+kr sum_incident (BR)_e^2/4, angular energy e_a,i=p_i^2/(2 R_i^2)+sum_incident k_e (Gq)_e^2/4. Work W_i=v_i p_i^2/R_i^3 transfers angular to radial energy and may have either sign. Radial edge current J_r,e=kr (BR)_e(v_plus+v_minus)/2, angular J_a,e=k_e (Gq)_e(qdot_plus+qdot_minus)/2. With plus/minus following incidence convention:
dot e_r = W - B^T J_r; dot e_a = -W - G^T J_a.
These identities follow from product rule, and distinguish mechanical scale energy transport from a phase-interference detector. Summing cancels currents. Integrate each of the three terms independently as part of the ODE certificate.

For kr>0 and a globally positive outward solution with initial mean speed vbar_0>0, mean acceleration = mean(p_i^2/R_i^3)>=0; energy bounds vbar, so vbar tends to v_inf>0 and Rbar/t -> v_inf. The connected radial graph and energy bound give ||R-Rbar|| <= sqrt(2H/(kr lambda_2(B^TB))) at all times. A sufficient global no-collision condition is initial Rbar greater than this bound (not claimed for the numerical initial condition). Hence R_i/t -> v_inf even if individual radial velocities never converge. For kr=0 and all initial v_i>0, each speed is monotone bounded, so R_i/t -> its own v_i,infty>0; global positivity automatic. Distinct ballistic speeds generically allowed in disconnected case; no universal synchronization of velocities.

Use s=log(1+t), A_i=R_i/(1+t), w=p/(1+t), P=I-11^T/N, Q=Pq. This is a derived asymptotic scale coordinate, not the assumed prime log time. Exactly
 Q'=P diag(A_i^-2) P w, w'=-KQ-w,
and mean acceleration in s is mean(w_i^2/A_i^3) (each individual acceleration for kr=0). A_i tends to the independently determined positive ballistic speed a_i as above. Restricted to mean-zero space, D_inf=P diag(a_i^-2)P is positive definite. Set C=D_inf^(1/2) K D_inf^(1/2); its positive eigenvalues lambda_j give limit matrix roots -1/2 +/- sqrt(1/4-lambda_j). All roots strictly stable. Since the coefficient matrix tends to this Hurwitz limit, a constant positive Lyapunov matrix solving the limiting Lyapunov equation gives eventual exponential decay of Q,w in s. This gives exponential decay of the acceleration of the relevant limiting speeds in s, hence exponential convergence of A_i to a_i (solve Abar'=vbar-Abar, or individual A_i'=v_i-A_i for kr=0; bounded relative radius contributes O(exp(-s)) for kr>0). The coefficient error is therefore integrable in s.

If ALL nonzero lambda_j>1/4, the shifted limiting state matrix after multiplying (Q,w) by exp(s/2) is similar to a direct sum of pure rotations. By variation of constants its bounded rotating propagator and inverse converge after removing the integrable perturbation. Every nonzero initial angular state has a nonzero total asymptotic rotating vector, though an individual mode's limiting coefficient may vanish. In the C eigenbasis, projected angle transformed by D_inf^(-1/2) obeys
 Y_j(t)=(1+t)^(-1/2)[a_j cos(b_j log(1+t))+c_j sin(b_j log(1+t))+o(1)],
 b_j=sqrt(lambda_j-1/4).
Mixed overdamped regimes not covered by this all-mode envelope assertion. In the coupled ring the frequencies are b_j=sqrt(4 sin^2(pi j/N)/v_inf^2-1/4), with v_inf measured independently; in the uncoupled ring use the full generalized matrix with individually measured limiting speeds. The half envelope and logarithmic oscillation survive finite local radial stiffness and even its removal; arithmetic is not selected. A linear coherent detector has cross term 2 Re(c_j conj(c_l) exp(i(b_j-b_l)s))/(1+t) in its squared complex signal. Degenerate b can enhance or cancel depending on excitation; no privileged golden phase. This half exponent is not the prime-energy convergence boundary or a claim about RH.

Additional discriminating prediction: in coupled case the bounded radial difference r=P R satisfies rddot+kr B^TB r=P(p^2/R^3). The forcing is absolutely integrable in physical t from exponential decay of w in s and A bounded away from zero (force O((1+t)^(-1-2alpha)) for some alpha>0). Duhamel on the mean-zero radial graph yields asymptotically free oscillations in r and rdot with finite energy, possibly zero for special data. Thus equality of asymptotic *relative radii* does not imply synchronized velocities or complete conversion to mean expansion; local radial internal energy can survive. The limits kr->0 and t->infty need not commute for relative radius growth: at fixed positive kr the relative spread /t tends to zero, whereas disconnected trajectories can have different limiting velocities. This is a physical distinction measurable without a prime detector.

### Executed certificate

Local container Python/NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, exit 0. Eighteen direct physical-time integrations: four radial stiffness settings 0,.1,1,4; three distance-power angular controls 1,2,4 at kr=.5 (deliberately nonlocal angular controls, radial graph remains local); four random positive nearest-neighbor spring controls; four tighter tolerance repeats; three longer-window repeats. Initial N=8, nonuniform R and v, seeded initial angular state, all seven nonzero modes underdamped and observable in every run. All positivity and conservation checks passed over the executed time interval (not a proof of global positivity for kr>0). Maximum relative energy drift 1.508313585e-9, max absolute per-site radial integrated balance residual 4.228872807e-10, max angular residual 1.558146017e-11. Tighter runs max total drift 9.899081554e-12. At t=600 coupled native ring kr=.1,1,4 total angular work .208517935,.208522987,.208518311; l1 norm of NET integrated radial current divergence .602628723,.125266402,.186204593, respectively. These are not absolute time-integrated current magnitudes. Radial internal energy (subtract mean translational kinetic) .020669996,.036637385,.090092430, nonzero; initial .01663,.03310,.08800. Disconnected case radial work .208515163 and exactly zero radial current; individual final velocities .563563315 to .810480571. At t=600 radial spreads kr=0,.1,1,4 are 148.241568,.237527,.103240,.100343. At t=1200 spreads for 0,.1,1 are 296.391674,.363155,.081598, respectively. Coupled mean speed .6882-.6886, not all energy divided into mean kinetic; all measured values dimensionless.

Using terminal speed estimates (not exact infinite-time measurements), compare measured late log-phase slope to independently calculated generalized spectrum. At t=600 disconnected max fractional phase slope error .0056684, coupled native ring <=.0004659 including tolerance refinements; at t=1200 disconnected .0044236, coupled .0001182. Late envelope span (max-min / median for sqrt(1+t) times analytic phasor magnitude over last half of physical time) <=.01234 across runs; exact finite-sample extrema not converged uniformly with solver tolerance, e.g. kr=1 .00183 to .00670, likely sensitivity of small modal amplitude to degenerate eigenbasis / phase sample; do NOT treat span as a numerical precision estimate. All seven modes exceeded the chosen 1% relative visibility cut in each run. Random and power-law controls produce the same envelope without prime selection. No laboratory, CI or independent manager replay in this run.

Executed reproduction (save as psi20.py; all 18 runs included):

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import null_space
N=8; B=np.roll(np.eye(N),-1,axis=0)-np.eye(N); U=null_space(np.ones((1,N))); rng=np.random.default_rng(20261202)
R0=1+np.array([.05,-.04,.03,-.02,.01,-.05,.04,-.02]);v0=.65+np.array([.08,-.1,.05,-.03,.07,-.06,.02,-.03]);q0=.12*(U@rng.normal(size=N-1));p0=.09*(U@rng.normal(size=N-1))
def run(kr,kind='ring',tol=2e-10,T=600,seed=0):
    if kind=='ring': K=B.T@B; G=B; k=np.ones(N)
    elif kind=='random':
        G=B;k=np.random.default_rng(seed).uniform(.65,1.35,N);K=G.T@(k[:,None]*G)
    else:
        pairs=[(i,j) for i in range(N) for j in range(i+1,N)];G=np.zeros((len(pairs),N));k=[]
        for n,(i,j) in enumerate(pairs):G[n,i]=-1;G[n,j]=1;k.append(min(j-i,N-j+i)**(-float(kind)))
        k=np.array(k);K=G.T@(k[:,None]*G);K*=2*N/np.trace(K);k*=2*N/np.trace(G.T@(k[:,None]*G))
    def f(t,y):
        R,v,q,p=y[:4*N].reshape(4,N); qd=p/R**2;work=v*p*p/R**3;rad=-kr*B.T@(B@R)
        d=B@R; dv=B@v; edge_power=kr*d*(v[np.argmax(B,axis=1)]+v[np.argmin(B,axis=1)])/2
        rf=-B.T@edge_power
        da=G@q; ae=k*da*(qd[np.argmax(G,axis=1)]+qd[np.argmin(G,axis=1)])/2; af=-G.T@ae
        return np.r_[v,rad+p*p/R**3,qd,-K@q,work,rf,af]
    def es(R,v,q,p):
        er=.5*v*v+.25*kr*(abs(B).T@(B@R)**2); ea=.5*(p/R)**2+.25*(abs(G).T@(k*(G@q)**2));return er,ea
    t=np.unique(np.r_[0,np.geomspace(.01,T,1600)]); y0=np.r_[R0,v0,q0,p0,np.zeros(3*N)]
    sol=solve_ivp(f,[0,T],y0,t_eval=t,rtol=tol,atol=tol*.01,method='DOP853');assert sol.success
    R,v,q,p,work,rf,af=sol.y.reshape(7,N,-1);er0,ea0=es(R0,v0,q0,p0); energies=np.array([es(R[:,i],v[:,i],q[:,i],p[:,i]) for i in range(len(t))]); er,ea=energies[:,0].T,energies[:,1].T;E0=sum(er0+ea0)
    energy_drift=np.max(abs((er+ea).sum(axis=0)/E0-1)); local=np.max(abs(er-er0[:,None]-work-rf)); local_a=np.max(abs(ea-ea0[:,None]+work-af));assert min(R.ravel())>0 and max(energy_drift,local,local_a)<2e-6
    vlim=v[:,-1] if kr==0 else np.full(N,v[:,-1].mean()); D=np.diag(1/vlim**2); Dt=U.T@D@U;Kt=U.T@K@U
    dl,dv=np.linalg.eigh(Dt);root=(dv*np.sqrt(dl))@dv.T;inv=(dv/np.sqrt(dl))@dv.T;lam,F=np.linalg.eigh(root@Kt@root);om=np.sqrt(lam-.25);assert min(lam)>.25
    s=np.log1p(t); Q=F.T@inv@U.T@q; Qdot=F.T@inv@U.T@(p/R**2*(1+t)); Z=np.sqrt(1+t)*(Q-1j*(Qdot+.5*Q)/om[:,None]); phase=np.unwrap(np.angle(Z),axis=1);ix=(t>=T/5); ix1=(t>=T/2);
    slopes=np.array([np.polyfit(s[ix],ph[ix],1)[0] for ph in phase]); amp=np.abs(Z); med=np.median(amp[:,ix],axis=1); good=med>.01*np.max(med); phaseerr=max(abs(slopes[good]/om[good]-1)); envspan=max(np.ptp(amp[good][:,ix1],axis=1)/np.median(amp[good][:,ix1],axis=1));
    mean=v.mean(axis=0); radialint=er.sum(axis=0)-N*mean**2/2
    return dict(kr=kr,kind=kind,seed=seed,T=T,tol=tol,energy_drift=energy_drift,local_rad=local,local_ang=local_a,radial_flux_l1=float(np.abs(rf[:,-1]).sum()),angular_work=float(work[:,-1].sum()),initial_radial_internal=float(radialint[0]),final_radial_internal=float(radialint[-1]),radial_spread=float(np.ptp(R[:,-1])),vmin=float(min(vlim)),vmax=float(max(vlim)),phaseerr=float(phaseerr),envelope_span=float(envspan),min_omega=float(min(om)),max_omega=float(max(om)),good=int(sum(good)))
if __name__=='__main__':
    rows=[]
    for kr in [0,.1,1,4]: rows.append(run(kr))
    for kind in ['1','2','4']:rows.append(run(.5,kind))
    for seed in range(4):rows.append(run(.5,'random',seed=seed))
    for kr in [0,.1,1,4]:rows.append(run(kr,tol=2e-12))
    for kr in [0,.1,1]:rows.append(run(kr,T=1200))
    for x in rows:print(x,flush=True)
    print('max errors',max(r['energy_drift'] for r in rows),max(r['local_rad'] for r in rows),max(r['local_ang'] for r in rows))
~~~

Physical test: independently calibrate the radial and torsional springs, guide geometry and starting energy; measure local radius, speed, angular displacement and both types of bond current. Test coupled vs disconnected scale transport, relative-radius collapse without velocity locking, and independently predicted log-phase slope and amplitude. Measure damping/actuator work and nonideal guides separately; extrapolation to infinite radius is not lab evidence. No literature priority asserted. Scoped result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; P1 OPEN. It strengthens the generic nonarithmetic countermodel rather than indicating a new fundamental law. No routine notification.

Manager handoff: PSI20 shows that neither infinite common-radius rigidity nor radial synchronization is necessary for the half-amplitude/log-time pair. Positive conservative local scale dynamics supports independent residual mechanical waves, with measured current balance; disconnected and random/power-law cases retain the half-envelope. Retire further expansion-envelope sweeps unless an independent discriminating mechanism emerges. Next, subject to board: investigate a different autonomous mechanism for discrete scale selection (e.g. collision-induced internal wave resonance with independently measured scale transition flux and an explicit non-arithmetic null), not a preassigned logarithmic ladder or another imposed clock. RESUME HERE: consult latest board and avoid duplicate lanes. 


## PSI21 — 2026-12-02 — autonomous saddle escape, scale recurrence and reciprocal energy transport

Preflight: AGENTS 8db0201d, continuity 61459cfd, board P-M26 (latest fetched section, dynamic scale with measured scale flux), PSI20 owned blob b97549fdad0f61b3079020ad3b52e999b6a1281f, supplied conversation. No dedicated AGENTS (404); unrelated Cathedral records and full historical transcripts not exhaustively recovered. PSI20 retired expansion-envelope sweeps. This experiment instead asks whether a continuously prepared conservative scattering system can generate a *discrete* scale recurrence through an internal oscillator, without any geometric input grid or arithmetic frequencies. General near-separatrix log-periodicity has prior literature: S.S. Abdullaev, Phys. Rev. E 62, 3508 (2000), https://doi.org/10.1103/PhysRevE.62.3508 (abstract checked; driven near-saddle systems, not a claim that the particular reciprocal model below is novel). No claim of literature priority.

### Model and independent prediction

Two unit-mass coordinates x (escape/scale) and y (internal oscillator), momenta u,v. Dimensionless autonomous H = u²/2 - x²/2 + x⁴/4 + [v²+(w²+g x²)y²]/2, w>0,g>=0. H is bounded below by -1/4 (add 1/4 for a nonnegative convention). Use fixed independent length/time/mass units; the coefficient of negative quadratic curvature fixes the escape time unit, g is a stiffness per squared displacement in physical units, w is an independently calibrated angular frequency. No drive, sink, imposed clock, primes, zeta, phi or fitted ratio. Initial x=0,u=e>0,y=A,v=0. Observe first outward crossing x=b=.65, not an asymptotic scattering state. This is a reduced mechanical saddle model, not a field theory. Equations x'=u,u'=x-x³-gxy²,y'=v,v'=-(w²+g x²)y. Define escape energy Ex=u²/2-x²/2+x⁴/4 and internal energy Ey=[v²+(w²+g x²)y²]/2. Then Ex'=-g x u y²=-Ey', and H'=0 identically. This is actual reciprocal transfer, not a receiver phase-only signal. Ey'≥0 along sampled monotone outward trajectories. Integrate W'=g x u y² separately. The unwrapped observable phase theta=arg(y-i v/w), with initial theta=0, obeys theta'=w+g x² cos²(theta)/w. The latter follows by differentiating the argument, and is checked independently against the final complex oscillator phasor.

Exact invariant periodic orbit x=u=0,y=A cos(wt),v=-Aw sin(wt), period P=2pi/w. Its transverse linearized escape equation is x''=(1-gA²cos²(wt))x. For gA²<1 its first-order fundamental matrix over P has determinant one by the trace-zero Wronskian, strictly positive entries, diagonal >1, hence distinct real multipliers m>1,m^-1. Define mu=log(m)/P and r=m^-1. Independently solve this 2x2 periodic linear problem (no finite-amplitude exit data in prediction). For the linear escape dynamics, x(t;e)=e [c_+ f_+(t)+c_- f_-(t)] with Floquet solutions f_±(t+P)=m^±1 f_±(t). The unstable coefficient is nonzero for initial (0,1), since the positive matrix's stable eigenvector has opposite-sign components; the unstable component is positive. Therefore x(t+P;r e)-x(t;e)=e c_- (m^-2-1) f_-(t), and at late fixed positive linear escape level this is O(e²). The linear crossing is monotonic with speed bounded below near the fixed exit (positive coefficient yields u²>=e²+c x²), so its crossing times differ by P+O(e²). This is a genuine discrete recurrence in the continuous *preparation parameter*, not a quantized dynamical spectrum or a set of preferred initial energies. P is the full orbit period; even symmetry y,v -> -y,-v also permits a half-period recurrence for sign-insensitive observables. Do not confuse the chosen full phase period with a unique fundamental scale.

The uncoupled nonlinear limit g=0 gives exact D(e)=int_0^b dx/sqrt(e²+x²-x⁴/2) = log(1/e)+C_b+o(1): subtract the integral with x⁴ term omitted, use dominated convergence for the difference (bounded by Cx near 0). Thus D=-log(DeltaE)/2+C'_b+o(1) for energy excess DeltaE=e²/2 in fixed units; in dimensional variables the coefficient is 1/(2*escape rate). This half coefficient is coordinate conversion, not an RH exponent. For the fully nonlinear reciprocal g>0 model, P recurrence of exit time, phase and integrated work is tested numerically below; no full nonlinear asymptotic theorem is asserted. It would require control of the stable/unstable manifold tracking and crossing away from the periodic orbit.

Discriminator: vary independently the saddle curvature or internal oscillator frequency and measure exit times and transferred energy as a function of continuously prepared initial momentum. For a fixed exit phase, successive preparations have predicted ratio r in the small-e linear limit, ratio r² in excess energy. Any scale universality must survive these variations without retuning. At g=0 the oscillator is a passive timing readout, with exactly zero W; g>0 tests genuine backreaction. In the degenerate control replace escape potential by -x⁴/4+x⁶/6 and set g=0: D(e)=int_0^b dx/sqrt(e²+x⁴/2-x⁶/3). Substitute x=sqrt(e) z, dominate by (1+c z⁴)^-1/2 for fixed b<1 and use dominated convergence on expanding support. Then sqrt(e)D(e) tends to int_0^infty dz/sqrt(1+z⁴/2), a power-law dwell rather than log time. A constant-period phase recurrence cannot imply a fixed nonzero geometric ratio there; successive fixed-phase roots approach ratio 1. The physical mechanism in the quadratic case is hyperbolic growth, not integer multiplication. Generic random positive parameters and a changed barrier exponent are independent controls.

### Executed certificate (local Python/NumPy/SciPy, DOP853, OPENBLAS_NUM_THREADS=1)

Ten independently diagonalized monodromies: uncoupled, four chosen coupled parameter triples, five seeded random triples. Three paired preparations e=1e-2,1e-4,1e-6 for each, plus three tighter paired runs. Four independently phase-targeted roots via brentq on a continuous log-preparation interval, plus three direct nonlinear uncoupled quadrature comparisons. 73 recorded trajectories (additional root-search evaluations not counted). All runs had outward u>0 throughout the sampled interval; max relative drift of unshifted conserved H 1.40354617e-10, max integrated internal energy balance residual 8.09242950e-12, max exit phase-phasor residual 6.17926063e-11. No claim of lab execution, CI or independent manager replay.

Predicted full-phase momentum ratios across the 10 parameter sets: .00186744273,.00237732188,.02860034507,.00031534140,.01202204007,.00497616813,.02221558848,.00055427608,.00889184922,.03003970129. At e=.01 max absolute exit-time recurrence error 1.75664808e-4, max phase error 3.26703401e-4, max work recurrence difference 3.92283696e-6. At e=.0001 max time error 4.58691556e-8, phase error 7.59637757e-8, work difference 1.93270556e-9. At e=1e-6 max time error 1.03010933e-11, phase error 1.24718014e-11, work difference 1.30565003e-12; last digits sensitive to tolerance. The work itself is not negligible or forced equal: e=.0001, (w,g,A)=(1,.6,.5), W=.0252943047294; e=1e-6 at same parameters W=.0053724491567. Uncoupled W=0 exactly. For (1.7,.6,.5), independent exit phase roots theta=2pi*k,k=2,3,4,5 have log e = -6.805906730788234,-10.360240147617333,-13.91457663906276,-17.46891313479219; observed ratios .02860043,.02860035,.02860035 vs independent prediction .028600345073253052. These roots were not chosen on a geometric input grid; the pairing runs deliberately test the predicted shift, while roots are a separate check. Ratio changes strongly with measured w,g,A; no golden or prime-specific scale selection. For comparison phi^-1 and phi^-2 are .618... and .382..., but no fitting or scan to achieve a target.

Flat barrier control e=1e-2,1e-4,1e-6,1e-8: sqrt(e)D(e) = 2.0133156076971757,2.1863673889320783,2.2030340697177686,2.2046943892833775. D(e exp(-2pi))-D(e)=488.2439749244,4881.7611930759,48817.5444405315,488175.4376571482, not constant. Direct quadrature initially emitted roundoff warning at smallest scales; repeated all four with x=sqrt(e)tan(a) substitution without warning, results reproduced above. No reliance on warned result. Direct g=0 quadratic-saddle quadrature versus nonlinear ODE max difference 3.927e-11.

Reproduction (executed operations; omit redundant output formatting; corrected flat control substitution):
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
def floq(w,g,A):
 P=2*np.pi/w
 def rhs(t,z):
  return (np.array([[0.,1.],[1-g*A*A*np.cos(w*t)**2,0.]])@z.reshape(2,2)).ravel()
 z=solve_ivp(rhs,[0,P],np.eye(2).ravel(),rtol=2e-13,atol=2e-15,method='DOP853').y[:,-1].reshape(2,2)
 assert abs(np.linalg.det(z)-1)<2e-6
 mu=np.log(max(abs(np.linalg.eigvals(z))))/P
 return P,mu,np.exp(-P*mu)
def run(e,w,g,A,b=.65,tol=2e-11):
 def f(t,z):
  x,u,y,v,W,theta=z
  return [u,x-x**3-g*x*y*y,v,-(w*w+g*x*x)*y,g*x*u*y*y,w+g*x*x/w*np.cos(theta)**2]
 def event(t,z):return z[0]-b
 event.terminal=True;event.direction=1
 sol=solve_ivp(f,[0,1000],[0,e,A,0,0,0],events=event,rtol=tol,atol=tol*1e-5,method='DOP853',max_step=.25)
 assert sol.success and len(sol.t_events[0])==1
 x,u,y,v,W,theta=sol.y;Ex=u*u/2-x*x/2+x**4/4;Ey=(v*v+(w*w+g*x*x)*y*y)/2;E0=Ex[0]+Ey[0]
 drift=max(abs((Ex+Ey)/E0-1));bal=max(abs(Ey-Ey[0]-W));assert drift<2e-8 and bal<2e-8 and min(u)>0
 phaseerr=abs(np.exp(1j*theta[-1])-(y[-1]-1j*v[-1]/w)/abs(y[-1]-1j*v[-1]/w));assert phaseerr<1e-7
 return np.array([sol.t[-1],theta[-1],W[-1],drift,bal,phaseerr,u[-1]])
rng=np.random.default_rng(20261202)
sets=[(1.,0.,.5),(1.,.6,.5),(1.7,.6,.5),(.75,.3,.7),(1.3,.9,.6)]+[(rng.uniform(.8,1.8),rng.uniform(.1,.8),rng.uniform(.3,.7)) for _ in range(5)]
records=[]
for i,(w,g,A) in enumerate(sets):
 P,mu,r=floq(w,g,A);assert 0<r<1
 for e in [1e-2,1e-4,1e-6]:
  a=run(e,w,g,A);b=run(e*r,w,g,A);records.extend([a,b]);print(i,w,g,A,e,P,mu,r,b[0]-a[0]-P,b[1]-a[1]-2*np.pi,b[2]-a[2],a[2])
 if i<3:
  a=run(1e-6,w,g,A,tol=2e-13);b=run(1e-6*r,w,g,A,tol=2e-13);records.extend([a,b]);print('refine',i,b[0]-a[0]-P,b[1]-a[1]-2*np.pi,b[2]-a[2])
w,g,A=1.7,.6,.5;P,mu,r=floq(w,g,A);roots=[]
for k in [2,3,4,5]:
 def obj(loge):return run(np.exp(loge),w,g,A)[1]-2*np.pi*k
 le=brentq(obj,-40,-.1,xtol=2e-10);records.append(run(np.exp(le),w,g,A));roots.append(le)
print('roots',roots,np.exp(np.diff(roots)),r)
for e in [1e-2,1e-4,1e-6,1e-8]:
 def D(p):
  return quad(lambda a:1/np.sqrt(np.cos(a)**4+np.sin(a)**4/2-p*np.sin(a)**6/(3*np.cos(a)**2)),0,np.arctan(.65/np.sqrt(p)),epsabs=1e-11,epsrel=1e-11)[0]/np.sqrt(p)
 a,b=D(e),D(e*np.exp(-2*np.pi));print('flat',e,a,b,b-a,np.sqrt(e)*a)
for e in [1e-2,1e-4,1e-6]:
 a=run(e,1,0,.5);records.append(a);D=quad(lambda x:1/np.sqrt(e*e+x*x-x**4/2),0,.65,epsabs=1e-10,epsrel=1e-11)[0];assert abs(D-a[0])<2e-7;print('quad',e,D,a[0],abs(D-a[0]))
print(len(records),np.max(np.array(records)[:,3:6],axis=0))
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact model conservation, uncoupled logarithmic/power-law asymptotic, and transverse linear recurrence; full reciprocal nonlinear recurrence is a reproducible finite numerical result only. P1 OPEN. The phase-selected geometric sequence is a generic saddle residence phenomenon, not autonomous quantization: initial conditions are continuous and no dissipative attractor or prime-labelled states occur. Near-saddle log-periodicity is known, so no substantial discovery notification. Manager handoff: real reciprocal scale flux can coexist with discrete recurrence but neither supplies a universal ratio, and degenerate saddle gives a clean power-law control. Do not pursue further parameter sweeps or promote a new RH law. Next distinct direction if board permits: a physically specified many-channel escape network with multiple independently calibrated unstable rates and a measured joint return/escape distribution, testing whether actual autonomous branching generates more than a sum of ordinary geometric ladders; avoid manager's hyperbolic spectral trace and other lanes. RESUME HERE: read latest board, no arithmetic evidence, no old archive/gate/workflow/schedule changes.
