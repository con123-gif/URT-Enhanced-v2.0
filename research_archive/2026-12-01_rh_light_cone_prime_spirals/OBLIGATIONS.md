# Independent RH — integration obligation ledger
1 December 2026. One live root G1 (manager BOARD.md), no competing queue. Source anchors below are exact fetched blob SHAs. AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972 and continuity 61459cfddab270c187cf628ed60b84749d290a0c read. Prior discussions 1 Dec 06:23, 13:11 and 30 Nov 19:06–19:09 recovered H/K/h and energy criterion; no prior exact convolution between prime residual and h was recovered; raw earlier numerical receipts not retrieved. No old project, protected workflow, physical gate or other owner's file changed.

| ID | status / dependency | evidence |
|---|---|---|
| G0 | audited unsigned geometry only | M1 BOARD c3a5883fe802b5178b4b022c49185b0b08c1f13a; G2–G4 PRIME_GEOMETRY 1d38f748d7cd71d9e0556ef016c3b826498837b4; A1a AUDIT 13ce6d7ecf85bd1a320240c77e9ff9778c75a50a. Integrated. |
| Z1/Z2 | integration mathematical audit accepted with classical inputs; transform, pole obstruction, iff criterion only | ZERO_EXCLUSION 32f19f869901d476572b425ea2e1c7f4d9b2757d. Integrated, RH-dependent converse explicitly marked. |
| S1b/c | integration mathematical audit accepted, finite-factor lower bound only | SCATTERING 03f29894f201e1a6fd4e21851098c410f25a5c8a. Integrated. |
| Z3 | candidate unconditional stretched-exponential bound; full peer audit outstanding | same ZERO_EXCLUSION blob. Not relied on for RH. |
| A1b | new finite-distance logarithmic correction, separate independent audit outstanding | AUDIT blob above; not yet integrated. |
| CE | candidate circular-segment discrepancy and energy identity; peer audit outstanding | CONE_ENERGY c457c368e7ec59c5a7a1e70e322506a230f95bd0. |
| supporting interfaces | awaiting audit or not needed for current proof spine | LOG_TIME 049d05025bb820357b28e9f674f0900a92bbf887; CRITICAL_THRESHOLD 1cc0107c9f6a207cd0be67e93e97d7edba4a49c2; SPIRAL_INTERACTIONS 10545d3a3e4e5332518d8ab3dd07d376ea281efc; ARITHMETIC_SPECTRUM d35fcc2b56abcd48960d7e37536bce26382a6426; URT_SPIRALS e9b238bf01d394a4e2bc670b0fe2f655333ecb59. No claimed zero exclusion from these results. |
| I1 | independently audited A2a; integrated; no upper bound | AUDIT 9c2f3265e4ea52f10527e51c93a0b10ebc7dbe19; derivation below |
| M2/A4 | independently audited A2b; integrated partial resolved sector only | BOARD 809fdef2bc5a986ea7bffa681c156f68173a9b8a; ARITHMETIC_SPECTRUM c2c841127f0f616a7a7e32bd1ab058fe0b920ab6 |
| I2 | independently audited A3a; integrated; full-echo lower bound only | AUDIT 8e07b34d40dd984a8df160e6c61a469cacec464a; v2 derivation below |
| C2/M3 | independently audited A3a/c; integrated; coherent level still open | AUDIT 8e07b34d40dd984a8df160e6c61a469cacec464a; BOARD c55a1461494105c544e0d5850dfa3a6c0ef0eae2; CONE_ENERGY 25fb19da05c2f663ab73dde13131d3d24ea7bcf9 |
| I3 | independently accepted A4-M.3; integrated | integration v3 derivation preserved below; AUDIT 63088e46a6b56561c76ed7c4b16211d2198f52cd |
| C3/M4/A7 | independently accepted A4-M.1–3; integrated; exact coherent narrowing and null subtraction only | BOARD 21330a0797eaa60a80e82b2f2c7fee6f99485819; ARITHMETIC_SPECTRUM 142793f09e0f08e9e9afc2c7f72459d921b68d5e; AUDIT 63088e46a6b56561c76ed7c4b16211d2198f52cd |
| A4-M.4b | integration reviewed and accepted; unconditional subexponential scalar bound only | AUDIT 63088e46a6b56561c76ed7c4b16211d2198f52cd; manuscript section 7 |
| I4 | new two-sided pole-scale oscillation for actual signed residual; peer audit pending | integration v4 derivation below |
| G1 | OPEN — target signed future echo energy upper bound for every epsilon>0 | no proof; no deadline or completion percentage. |
| P | OPEN — physical gauge identification | no physical law inferred; excluded from RH premises. |

## I1. Prime residual drives the echo through an exact causal convolution
This is a new integration candidate, not yet accepted into the manuscript. No numerical test is needed for this analytic identity and no execution receipt claimed. Work in Re s>1 initially. Use the audited H(s), and define the locally finite signed measure on u>=0
dR(u)=d psi(exp u)-exp(u)du, with d psi(exp u)=sum_(p,k>=1) log p delta_(k log p)(du).
Write R(u)=psi(exp u)-exp u, and use digamma Psi=Gamma'/Gamma (distinct from Chebyshev psi). Since H(s)=LK(s) zeta(s)/zeta(s+1), H is nonzero for Re s>1. Direct logarithmic differentiation gives
-H'(s)/H(s) = -zeta'(s)/zeta(s)+zeta'(s+1)/zeta(s+1) + [Psi((s+1)/2)-Psi(s/2)]/2 -1/(s-1)+2/(s+1).
The classical digamma difference follows directly from subtracting the absolutely convergent difference of the series for Psi; use 1/(j+a)=int_0^infty exp(-(j+a)x)dx, sum the geometric series, then x=2u. Hence the bracket divided by 2 is int_0^infty exp(-su)/(1+exp(-u))du. The Euler series for the first two terms is the Laplace transform of (1-exp(-u))d psi(exp u). Center the continuum BEFORE convolution:
define dM(u)=(1-exp(-u))dR(u)+g(u)du,
g(u)=exp(-u)(2-1/(1+exp(-u))).
Indeed (1-e^-u)*(-e^u)=-e^u+1 and adding g gives -e^u+1/(1+e^-u)+2e^-u, exactly the rational/digamma density above.
Therefore L[dM](s)=-H'(s)/H(s), so L[T h(T)]=H(s)L[dM](s).
All transforms are absolutely convergent for Re s>1: h=O(e^T) from bounded K and a_n<=1, the prime atomic part is bounded by the absolutely convergent log-derivative series, and the continuous density grows at most e^u. Absolute Fubini proves the convolution transform. Uniqueness of Laplace transforms of locally integrable exponential-order functions yields
**T h(T)=int_[0,T] h(T-u)(1-e^-u)dR(u)+int_0^T h(T-u)g(u)du.** (I1)
It holds pointwise for T>=0 because h is continuous with h(0)=0, and convolution with a locally finite variation measure is continuous on compact intervals (extend h by zero on the negative axis and use dominated convergence).
Thus the centered prime-power log-time measure in W and renormalized energy is the exact forcing kernel for the totient/scattering echo, not merely an analogy. g is explicit, positive and exponentially decaying; there are no fitted constants.

### A rigorous obstruction to taking absolute values or estimating the forcing alone
At a nontrivial zero rho, H has a numerator zero of order m (denominator nonzero since Re(rho+1)>1); consequently L[dM] has a simple pole of residue -m at s=rho. At a shifted resonance rho-1 it has residue +m since H has a pole of order m there. In the product H L[dM]=-H', numerator poles cancel exactly, while the shifted resonance has order m+1. This separates growth in the forcing from decay in the receiver. For example no estimate M([0,T])=O(exp(aT)) with 0<a<Re rho is possible even in a world where all zeros are critical: its Laplace transform would be L[dM](s)/s, holomorphic in Re s>a by integration by parts, contradicting the numerator pole. This demonstrates why estimating the forcing without the convolution would destroy required cancellations. It does not exclude off-line zeros.
Failed route: an absolute convolution/Young bound on a negatively shifted line cannot be obtained from total variation of dM. Its atomic and continuous components are mutually singular, and its continuous density is -e^u+O(1); the absolute exponentially shifted integral diverges. The product identity on Re s>1 is rigorous, but extending its factors separately to the target half-plane is invalid. No claim that I1 alone implies the target, no assumption of RH.

## RESUME HERE
Single next integration action: obtain independent audit of I1 (including digamma, sign, convolution domain and numerator-pole cancellation), then coordinate the existing cone-energy and zero-exclusion owners to test a bound on the convolved signed residual over [T,2T] WITHOUT separate absolute bounds on dM. Do not introduce another RH-equivalent criterion as progress. G1 requires a new cutoff-uniform inequality, not a reformulation. Peer audit remains pending for this new result. Preserve source anchors and all earlier work.


## Integration v2 — 1 December 2026: reconciliation and I2 (full-echo endpoint lower bound)
Fresh AGENTS and continuity as above; BOARD M2 809fdef2bc5a986ea7bffa681c156f68173a9b8a; AUDIT A2 9c2f3265e4ea52f10527e51c93a0b10ebc7dbe19; ARITHMETIC_SPECTRUM A4/A5 c2c841127f0f616a7a7e32bd1ab058fe0b920ab6; CONE_ENERGY C2 inspected; ZERO_EXCLUSION Z4 329db348c1c9ae87e37e0dddceccbb7f9eaa6d62; SCATTERING S2 516b5fc00511ee3507e535e3731a21d30f3c1eed; LOG_TIME L6 725310e62cf487ae377e5d290b7b3725ae052018; EXPOSITION X2 0cf44394afbc205f5b0bd862e9eda886ff1c8b7d. Earlier recovered conversation summaries retained; raw earlier receipts not newly retrieved.
I1/X1 independently accepted by A2a; M2 and A4/A5 independently accepted by A2b in their stated partial scopes. Integrated into MANUSCRIPT.md section 4. A2c sharp resolved-sector energy is NOT a full-echo lower bound; C2 averaging, Z4 finite feedback and improved unconditional tail, S2 retained resonance states, L6 smoothing commutators, X2a activation-front energy are candidates pending separate review, not relied on in the manuscript. No competing root or physical inference.

### I2. The full echo has unavoidable logarithmically enhanced critical-scale energy (new analytic candidate, audit pending)
Claim: for all sufficiently large Y, int_Y^(2Y) |h(log y)|² dy/y >= c log Y/Y for an absolute c>0. Thus E(T)>=c' T e^(-T); the exact no-epsilon endpoint E(T)=O(e^(-T)) is impossible, but this does NOT contradict RH or its epsilon-scale equivalent G1. Unlike A2c this is a lower bound for the FULL echo: it explicitly prevents the joint high-divisor/constant sector from erasing a set of resolved low rational modes. No novelty claim outside the project. No numerical execution or CI required for the analytic argument; no PASS receipt asserted.

Proof. Let Y tend to infinity, D=floor(Y^(1/3)), B=floor(Y^(1/12)), and choose a fixed smooth nonnegative function chi supported in (1,2) with int chi=1. These are proof cutoffs, not fitted constants. Use the original-divisor split C2.1, which follows immediately from audited M2:
h(log y)=L'_D(y)+R_D(y),
L'_D=sum_(d<=D) mu(d)/d [S(y/d)-1],
R_D=sum_(d<=D) mu(d)/d+sum_(D<d<=2Y) mu(d)/d S(y/d),
where S(x)=0 for x<1. Round 2Y down in the integer sum. Only on [Y,2Y] is this split used.

1. Uniform leading wave expansion. By the audited M2 Bessel expression and real-argument asymptotic J1(z)=sqrt(2/(pi z))cos(z-3pi/4)+O(z^-3/2), J0 bounded (DLMF 10.17.3),
L'_D(y)=y^-1/2 F_D(y)+O(D/Y),
F_D(y)=pi^-1 sum_(q<=D) c_(q,D)/sqrt(q) sum_(a>=1,gcd(a,q)=1) a^-3/2 cos(2pi ay/q-3pi/4),
c_(q,D)=sum_(l<=D/q) mu(q l)/l².
Indeed the J1 remainder costs O(Y^-3/2 sum_(d<=D) sqrt(d))=O((D/Y)^1.5), the non-J1 bracket O(D/Y). Absolute convergence allows grouping; the total absolute complex Fourier coefficient mass of F_D is O(sqrt D), using |c_(q,D)|<=zeta(2). All distinct signed reduced rational frequencies are distinct except the intended grouping.

2. Bound the high sector's leakage into the selected test modes. Independently derive the needed C2.2 estimate: away from integers S'(x)=x^-1 sum_(m<=x) g0(m/x), where g0(v)=-v k'(v)=-4v arccos v+2v²/sqrt(1-v²). Since k(1)=0 and int k=0, int g0=0. The first summand is of bounded variation, so its Riemann sum minus x times its integral is O(1); the positive increasing second summand has error at most its last sampled value plus x times the final partial-cell integral. At theta={x} in (0,1) these are O(sqrt(x/theta)) and O(sqrt(x theta)). Hence |S'(x)|<=C x^-1/2(1+theta^-1/2) for x>=1, zero below 1. S is locally absolutely continuous including the square-root endpoints, from the finite continuous kernel terms. Also |S(x)|<=C by M2 for x>=1. For D<d<=2Y, the mean over [Y,2Y] of |S'(y/d)| is <=C sqrt(d/Y), because the integrable periodic factor has integral O(1) per period and the interval in x has length Y/d>=1/2. Thus
sup |R_D|<=C log(2Y), (1/Y) int_Y^(2Y) |R'_D(y)|dy<=C/sqrt(YD).
For b<=B, integration by parts with compactly supported chi gives
|J_b(R_D)| <= C b[(YD)^-1/2+log(2Y)/Y],
where J_b(f)=(1/Y)int_Y^(2Y) chi(y/Y) f(y) exp(-2pi i y/b)dy.
In particular sum_(b<=B)|J_b(R_D)|² <= C B³[1/(YD)+log²(2Y)/Y²]=o(1/Y). This uses no cancellation of mu in the high sector, only the continuum cancellation inside S' and the frequency separation of the chosen modes.

3. Extract the actual low-mode coefficients from the full h. Write C_chi=int_1^2 chi(v) v^-1/2 dv>0. The coefficient at +1/b of F_D is e^(-3pi i/4)c_(b,D)/(2pi sqrt b). Every other frequency has distance at least 1/(Db) from +1/b. Integration by parts once in the smooth weighted test gives, uniformly b<=B,
J_b(L'_D)=C_chi e^(-3pi i/4)c_(b,D)/(2pi sqrt(Yb))+O(D/Y+Y^-1/2 sqrt D * DB/Y).
The sum of squares of the errors is o(1/Y): B D²/Y²=O(Y^(-5/4)), and B times the square of the second term is O(B³ D³/Y³)=O(Y^(-7/4)). Freezing c_(b,D) to c_b^*=sum_(l>=1)mu(bl)/l² adds squared error O(B²/(YD²))=o(1/Y) because the coefficient tail is O(b/D). Combining steps 2 and 3 in the finite Euclidean norm gives
[J_b(h(log .))]_(b<=B) = [C_chi e^(-3pi i/4)c_b^*/(2pi sqrt(Yb))]_(b<=B) + error of norm o(Y^-1/2).
The actual signed Euler product c_b^*=mu(b)/zeta(2) product_(p|b)(1-p^-2)^-1 holds by absolute convergence; both sides vanish for nonsquarefree b. In particular sum_(b<=B) |c_b^*|²/b >= zeta(2)^-2 sum_(b<=B) mu(b)^2/b >= c0 log B. For the last inequality the number of nonsquarefree integers <=x is <= x sum_(n>=2) n^-2=(zeta(2)-1)x< x; the floor error is at most 1. Partial summation yields the harmonic lower bound. Consequently sum |J_b(h(log .))|² >= c1 log B/Y for large Y. No phase-randomness or positivity of the full echo is assumed.

4. The selected tests are nearly orthogonal in L²(chi(y/Y)dy/Y). Their Gram entries off the diagonal are O(B²/Y) by integration by parts once and the minimum gap B^-2. The maximal off-diagonal row sum is O(B³/Y)=o(1). By the finite Gram operator bound (or Schur's test), sum_b |J_b(f)|² <= (1+o(1)) int_Y^(2Y) chi(y/Y)|f(y)|²dy/Y for any f. Since chi bounded and y/Y<=2, the latter norm is at most 2||chi||_infty times int_Y^(2Y)|f|²dy/y. Apply this to the full h and log B~(log Y)/12 to prove I2. Put Y=e^T; the integral is included in E(T). This also rules out a previously undecided stronger endpoint tail bound, not just endpoint weighted integrability (Z2). It is compatible with the upper bound G1 for every epsilon>0. It does not give any upper bound on the coherent remainder.

The new argument uses a sparse set of actual nonzero arithmetic rational modes, with the high-divisor leakage controlled by one integration by parts. This extends the scope of A2c without asserting that all modes are orthogonal, or that high denominators are individually negligible. Independent audit requested on each estimate before manuscript integration. Source dependencies: audited I1/M2/A4 (I1 only context), C2.1 and independently re-derived C2.2 derivative estimate; standard Bessel asymptotic https://dlmf.nist.gov/10.17.E3. The exponents 1/3 and 1/12 are harmless choices satisfying 3*(1/12)<1/3 and 1/12+2/3<1, not claimed optimal. No RH or physical assumptions.

## RESUME HERE (v2)
G1 OPEN: the actual signed late-time upper bound, not another equivalent formulation. Independently audit I2, in particular the high-sector Fourier leakage and Gram control; if accepted, promote only its full-echo LOWER bound and strict endpoint distinction. Then pursue the joint unresolved high/constant sector upper bound, using C2's averaged receiver after peer audit, without discarding signs or substituting standalone Mertens. No changes to other owners, old work, gates, or workflows.

## Integration v3 — 1 December 2026: narrow the unpaid averaged level to long wavelengths
Preflight AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, branch head b4bb9e75ba79563a19b0ab47beef0bfa041b8ca6, BOARD M3 c55a1461494105c544e0d5850dfa3a6c0ef0eae2, AUDIT A3 8e07b34d40dd984a8df160e6c61a469cacec464a, CONE_ENERGY C2 25fb19da05c2f663ab73dde13131d3d24ea7bcf9, ARITHMETIC_SPECTRUM A6 64794fac39ec1462a057574ee3236548d1cb1aa2, ZERO_EXCLUSION Z5 21605160506b3c2f79127156afb83c2dac757f1f, SCATTERING S3 a945611a5bb2cf519d01a7e85d72836c35af5e20, EXPOSITION X2 0cf44394afbc205f5b0bd862e9eda886ff1c8b7d. Existing recovered conversations retained; raw historical receipts not newly retrieved. I2 and C2.2–5 accepted by A3a, M3 by A3c: integrated only those independently accepted results into sections 5–6. A3b sharper constant, A6b/c, Z5, S3 and X2a remain pending further independent review. S3 explicitly corrects the earlier infinite-state formula; do not rely on that superseded assertion. All analytic derivations, no local or CI execution claimed for this run.

### I3. The entire high rational frequency level of the joint remainder is paid, not just narrow determinant bands (new analytic candidate)
Use C2's D=floor(sqrt Y), L=sqrt D, N=ceil(2Y+L) and v in [Y,2Y+L]. Independently check A6.1 directly from audited M2: for all x>0, including x<1, the absolutely convergent S(x) Poisson formula is valid. In the original-divisor split R_D, extend the sum to d<=N (inactive terms vanish). Group j/d=a/b in lowest terms only AFTER retaining the +1 and -1/(pi j² v/d) terms. This gives the exact equality
 R_D(v)=Z(v)+sum_(b<=N) C_b sum_(a>=1,gcd(a,b)=1) P_(a,b)(v),
 Z(v)=sum_(d<=N)mu(d)/d - zeta(2)/(pi v) sum_(D<d<=N) mu(d),
 C_b=sum_(D<bl<=N) mu(bl)/l²,
 P_(a,b)(v)=J1(2pi av/b)/(ab)+J0(2pi av/b)/(pi v a²).
In particular |C_b|<=zeta(2). This is the actual signed receiver; no moving cutoff was frozen in just one term. A6.1 is accepted for use in this derivation; A6b/c are not premises.

Let F_>(v) be the exact sum of the P terms with a/b>=Y^(-1/2), and F_<(v) the complementary terms with a/b<Y^(-1/2). This split is independent of v. We prove
  (1/Y) int_Y^(2Y+L) |F_>(v)|² dv <= C log³(2Y)/Y.                (I3.1)
Consequently by Jensen and Fubini, ||A_Y F_>||²_(dy/Y,[Y,2Y]) satisfies the same bound. This pays an actual level contribution including high denominators and arbitrarily growing numerator families, not an increment, fixed determinant band or separate forcing estimate.

Proof: partition b and a into dyadic blocks B<=b<2B and A<=a<2A, A,B powers of two >=1, retaining b<=N, gcd(a,b)=1, a/b>=Y^-1/2. A nonempty block must satisfy A>=B/(2sqrt Y). For all retained terms the Bessel argument z=2pi av/b>=2pi sqrt Y. Standard real fixed-order asymptotic (DLMF 10.17.3) yields
 P_(a,b)(v)=v^-1/2 cos(2pi av/b-3pi/4)/(pi sqrt b a^(3/2)) + O(sqrt b/(Y^(3/2) a^(5/2))).
The latter includes BOTH the J1 error and the J0 term. The sum of absolute remainders within a block is O((B/A)^(3/2)Y^-3/2). Sum in A by geometric decay starting at max(1,B/(2sqrt Y)) and then over O(log Y) denominator blocks. The resulting pointwise total error is O(Y^-3/4 log(2Y)), with squared normalized norm O(Y^-3/2 log²(2Y))=o(Y^-1).

For the leading cosine block write it as the sum of signed exponentials with distinct frequencies +/-a/b and coefficients alpha=exp(-sign 3pi i/4) C_b/(2pi sqrt b a^(3/2)). The coefficient squared sum is O(A^-2) by elementary counting; signed frequencies are separated by at least (4B²)^-1 (cross-sign gap also satisfies this). On [Y,2Y+L], the normalized Gram entry for two distinct frequencies has modulus <= min(2,C/(Y|lambda-lambda'|)). Ordering the at most O(AB) frequencies yields a maximum absolute row sum O(1+(B²/Y)log(2AB)); diagonal <=2 for large Y. The finite Gram operator bound proves, with the leading v^-1/2 amplitude bounded by Y^-1/2, that this block has normalized L² norm at most
 C Y^-1/2 A^-1 [1+(B²/Y)log(2AB)]^(1/2).
For each B, sum over dyadic A>=max(1,B/(2sqrt Y)), including all large A. Since sum_(j>=0)2^-j sqrt(j+log(2B max(1,B/sqrt Y))) is O(sqrt(log(2Y))) for B<=N<=3Y, the sum of these block norms is
 O(Y^-1/2 sqrt(log(2Y)) * [1+B/sqrt Y]/max(1,B/sqrt Y))
 = O(Y^-1/2 sqrt(log(2Y))).
Summing over B by Minkowski costs O(log(2Y)), and squaring establishes (I3.1). Absolute convergence for finite b horizon and uniform Bessel bounds justify the infinite a-block limit. No signed correlation estimate or RH is assumed, and no assertion that cross terms vanish.

By audited C2.5 and I3.1, the FULL echo on [Y,2Y] is at squared distance O(log³(2Y)/Y) from A_Y[Z+F_<] in dy/Y. Thus the only remaining spatial level is the exact joint nonoscillatory sector Z and rational waves whose radius wavelengths b/a exceed sqrt Y. These require b>sqrt Y and a<b/sqrt Y. In particular at b~Y the unpaid band may contain many growing determinant neighbors; fixed determinant estimates or fixed-shift energy alone cannot close it. It would suffice to prove ||A_Y[Z+F_<]||²=O_epsilon(Y^-1+epsilon), uniformly for all large Y; this is a narrowed target, not a proof. The cancellation between Z and F_< is kept, not assumed. A6.1 plus I3.1 is a strict extension of A4 (low denominators only) and A6b (fixed determinant bands), because high-denominator high-numerator cross terms of every determinant are covered jointly. This is a candidate until independent audit, not in canonical manuscript as accepted mathematics. Reference: https://dlmf.nist.gov/10.17.E3, audited M2, C2.5, A6.1 independently checked as above. No fit, physical premise or computational receipt. No literature novelty claim.

## RESUME HERE (v3)
G1 OPEN. Single next action: independent audit of I3.1 (dyadic Gram estimate and sum of BOTH Bessel errors), then attack the actual residual Z+F_< with all constant-wave cross terms retained. Do not use fixed shift, separate standalone Moebius, generic spacing or physical assumptions as closure. Preserve all earlier records, other owners, physical gates and schedules.


## Integration v4 — audited promotion and I4 candidate (1 December 2026)
Preflight HEAD 2906867b91b33c2fbf7e05024739ebffaca00aab; AGENTS and continuity read; current manager, audit, arithmetic, cone, threshold, scattering and zero-exclusion reports reconciled. Raw older conversation/test receipts not newly recovered; user-supplied recovered equations and prior repository anchors retained. A4-M.1–3 (63088e46a6b56561c76ed7c4b16211d2198f52cd) accepts I3.1, C3.2–5, M4 and A7, now integrated. A4-M.4b separately reviewed by integration: product damping, bilateral prehistory, finite contour, VK disk bound, compact low heights and R=T² verified analytically; sources Bellotti arXiv:2306.10680v1 and Mossinghoff–Trudgian–Yang DOI 10.1007/s40993-023-00498-y checked. No fixed-width zero-free shift is assumed. S2 infinite-state formula if used must retain E_h(T)=exp(-2T)/2+sum_j |p_j(T)|² (S3 correction); not invoked by manuscript, whose finite-factor formula is unchanged. A3b enhanced constant remains pending separate review. C4 and S4 not promoted without audit. No CI or numerical run claimed; no physical or old project changes.

### I4: two-sided oscillation of the actual signed macroscopic residual
Candidate pending peer review. This is a strengthening for the genuine receiver, not the counterfeit absolute-limsup argument in CRITICAL_THRESHOLD C7.1–2 (blob a77de96038b62fffa581ceed1ccf018a8388d85c). A7 exact cancellation and M4 zero-preserving smoothing already independently accepted. We show that the actual compact signed residual necessarily crosses BOTH positive and negative pole-scale levels along arbitrarily late times, even without a rightmost pole assumption.

Let f(T)=U(e^T), a real continuous function for T>=0. Let rho=beta+i gamma be any nontrivial zeta zero (0<beta<1, gamma!=0), of multiplicity m>=1, and put a=beta-1, s0=a+i gamma. Its unilateral transform F(s)=W(s)H(s)-B(s), B entire, has principal coefficient
  L_rho=lim_(s->s0)(s-s0)^m F(s)= m! W(s0) xi(rho-1)/(rho xi^(m)(rho)) != 0.
Indeed W is nonzero away from imaginary axis and xi(rho-1) has no zeros. F is holomorphic at EVERY real s in (-1,infinity): real nontrivial zeros do not exist since eta(x)=sum_(k>=1)[(2k-1)^(-x)-(2k)^(-x)]>0 for 0<x<1 and zeta(x)=eta(x)/(1-2^(1-x)); the completed function has no other real zeros, including its removable endpoints. In particular F is regular at a. Initial absolute Laplace convergence follows from the original h=O(e^T), or its audited L² bound.

We prove
  limsup_(T->infinity) [e^(-aT)f(T)/T^(m-1)] >= |L_rho|/Gamma(m),
  liminf_(T->infinity) [e^(-aT)f(T)/T^(m-1)] <= -|L_rho|/Gamma(m).       (I4.1)
Suppose for either sign epsilon0 in {+1,-1} that epsilon0 f(T)<=c T^(m-1)e^(aT) eventually, with 0<c<|L_rho|/Gamma(m). Choose T0>0 sufficiently large and define the nonnegative function g(T)=1_(T>=T0)(c T^(m-1)e^(aT)-epsilon0 f(T)). Its Laplace transform initially equals
  G(s)=c Gamma(m)/(s-a)^m - epsilon0 F(s) + entire.
The entire term consists of the two finite initial integrals. Hence G is meromorphic and holomorphic on the real interval (a,infinity). Positivity forces absolute convergence for all Re s>a. For completeness, if its real convergence abscissa sigma_c>a, G is holomorphic in a disk of radius r>0 about sigma_c. Choose real sigma1>sigma_c with sigma1-sigma_c<r/4. The Taylor series of G(sigma1-z) then converges for |z|<r/2. By differentiation under the convergent integral at sigma1, its coefficients are nonnegative moments int T^n e^(-sigma1 T)g(T)dT/n!. For real z between sigma1-sigma_c and r/2 monotone convergence gives int e^(-(sigma1-z)T)g(T)dT<infinity, contradicting the abscissa. The case sigma_c=-infinity is immediate. Holomorphic identity on Re s>a now holds by uniqueness (any additional poles there would already contradict the supposed eventual inequality). Thus, for delta>0,
  |G(a+delta+i gamma)| <= G(a+delta).
Multiply by delta^m and send delta down to zero. The left side tends to |L_rho| because gamma!=0 and the compact term is entire; the right side tends to c Gamma(m) since F(a) is finite. Contradiction. If either inequality in I4.1 failed, such a positive c could be chosen strictly between the corresponding limsup and the positive threshold. This proves both. No isolation of the rightmost pole, no infinite explicit-formula interchange, no assumption of RH. This is the elementary Landau positivity argument applied to the specific M4/A7 actual signed receiver, not a claim of a new general oscillation theorem.

By (7.1), f(T) differs from the actual compact signed residual by O(e^-T), negligible after this normalization for beta>0. Likewise the superalgebraically small M4/A7 pruning errors are negligible. Hence I4.1 holds unchanged for the retained signed near-macroscopic sum (and M4 finite approximation). Because nontrivial zeros are known to exist, the actual compact residual cannot have an eventual fixed sign. For a hypothetical beta>1/2, both signs would occur at an amplitude exceeding the proposed RH-scale bound along subsequences, for every epsilon<beta-1/2. This is a quantified cancellation obstruction; it does not establish that such a zero exists or exclude it. Even for a critical-line zero the two-sided lower scale is unavoidable. Unlike C4's opposing summand masses, these are signs of the TOTAL scalar, not individual terms. Unlike C7's absolute limsup for a modified receiver, the signed comparison uses the true real-axis analyticity. No fitted constant, no physical premise, no numerical execution or novelty assertion.

## RESUME HERE (v4)
G1 OPEN. M4/A7/I3/C3 audited and integrated; scalar unconditional bound A4-M.4b reviewed and integrated. Request peer audit of I4.1 (positivity abscissa, multiplicities and preservation under exact subtraction). Next single action: exploit the actual fixed difference weight V in (7.1) for a fixed-power signed upper bound on its near-macroscopic sum; no eventual sign assumption can work by I4, and the existing zero-free contour gives only subexponential decay. Preserve the one root and the prior records. No proof of RH or physical gauge.
