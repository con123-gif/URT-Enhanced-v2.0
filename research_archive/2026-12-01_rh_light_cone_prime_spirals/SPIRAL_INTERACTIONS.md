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
