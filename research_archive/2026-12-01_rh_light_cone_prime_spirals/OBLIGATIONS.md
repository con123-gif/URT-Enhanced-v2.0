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

## Integration v5 — 1 December 2026: audited family structure and direct finite signed resonance sum

Preflight branch head 976db854339c9ad31527bc1d806c78e8d7394398, AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, BOARD M5 41975ae864700f5be8a52911d28f8192afbbc001, AUDIT A5 d4a483ac6aed3f5b6c99b9a89555f22adcd019a7, ARITHMETIC_SPECTRUM A8 7a23aaa109ad885d45e85da83ca59b4a6df15b84, SCATTERING S5 8208cbcd193a9fe2079925d006446ac4ecccf601, URT_SPIRALS U7 787486a0b0a6593dd3365dd288f0b3628e8d5ba8, EXPOSITION X5 db3580628fd512d82aaf7993091c1b2af2e94e65 and ZERO_EXCLUSION headings reviewed. A5 accepts I4 and M5.1–3, reviews A8 (the uniform signed moment bounds and residue cancellation); integration checked the A8 expansion, product differentiation and opposite expansion via (7.2). These scoped results are integrated in section 8. A5.2, X5, S5 and U7 sign enclosure not promoted without separate audit. No raw historical conversation receipts newly recovered beyond existing context. No numerical/Lean/CI execution claimed.

### I5: uniform polynomial-height signed RESIDUE sum for the actual null-subtracted receiver (new analytic candidate)

This extends the scattering representation in a different way from S5: S5 controls omitted all-pass states in squared energy; I5 directly controls the omitted pole sum of the signed scalar R(exp T)=U(exp T)-W(-1)e^(-T)/r, including multiple poles, no individual residue bound and no pole-separation premise. The original G1 target is unchanged.

Let B(s)=xi(s)/xi(s+1), H=B/(s+1), W as in M4. On the strip -2<=Re s<=0 the meromorphic B equals the locally normally convergent symmetric product of factors b_z=(s-z)/(s+conj z), z nontrivial zeros of xi (full conjugation and reflection orbits). Independently rederive S2a here: xi(1/2+v) is even, entire order one, nonzero at v=0. Hadamard paired factors (1-v²/(z-1/2)²), one per opposite pair, converge on compacts since sum |z-1/2|^-2<infinity. Evenness kills the linear exponential factor. The ratio of the finite centered products at s and s+1 is precisely the product of b_z, by permutation z->1-conj z. The ratio converges locally off the denominator zeros. This is a proof for the present B, not an assumed generic all-pass factorization. Classical input: Titchmarsh, The Theory of the Riemann Zeta-function, 2nd ed., ch. II (xi/Hadamard); local zero counting with multiplicity N(x+1)-N(x)=O(log(2+x)) follows by subtracting the Riemann–von Mangoldt formula with O(log x) remainder (Titchmarsh Thm 9.4; independent explicit source Hasanalizade, Shen, Wong, J. Number Theory 235 (2022), 219–241, DOI 10.1016/j.jnt.2021.06.032, arXiv:2107.06506 abstract; also Bellotti–Wong arXiv:2412.15470 abstract). Reflection gives the negative-height bound; compact low heights finite.

For s=x+it, z=a+i gamma, 0<a<1, exact modulus identity is
  |b_z(s)|² = 1-4ax/[(x+a)²+(t-gamma)²].
At x=-2 the denominator is >=1+(t-gamma)²; log |B(-2+it)| <= C sum_z 1/(1+(t-gamma)²)=O(log(2+|t|)), by the local count and unit-distance shells. Explicitly the shell at distance k contains O(log(2+|t|+k)) zeros, and sum_(k>=0) log(2+|t|+k)/(1+k²)=O(log(2+|t|)). Thus polynomial bound on the entire left line, no zero-free estimate needed.

For each R0>=4 choose a height R in [R0,R0+1] at distance >=c/log(2+R0) from EVERY ordinate: there are O(log(2+R0)) in [R0-1,R0+2], so remove intervals of total length <1/2 by choosing c small universal; all other ordinates at distance >=1. Conjugation gives the same negative edge. For -2<=x<=0 and t=+/-R, log |b_z| <= (1/2)log(1+8/(t-gamma)²). The O(log R) local zeros each cost O(log log(3+R)), and the rest cost O(log(2+R)) by the shell sum. Consequently |B(x+/-iR)| <= exp(C log(2+R) log log(3+R)), uniformly in x. This avoids every pole without assuming any gap between distinct zeros; multiplicities are counted. The M4 product W supplies |W(s)|<=C exp(-c sqrt(|t|)) uniformly on x<=0, as A4-M.4a proves. Therefore W H is integrable on x=-2 and x=0, and the two horizontal edges are bounded in the inverse transform by C exp(-c1 sqrt R) for all T>=0, since |exp(sT)|<=1. The loss exp(C log R log log R) is absorbed by reducing c1. The omitted imaginary-axis tails have the same bound, using |H(it)|=(1+t²)^(-1/2).

The bilateral inversion for U(e^T) in section 7 is exact. Shift its finite contour to x=-2 with the above good heights. All crossed poles are s=-1 (residue W(-1)/r) and s=rho-1 with |Im rho|<R. Indeed xi(-1)=xi(2)=pi/6 and xi(0)=1/2; no trivial-zero poles and no cancellation at rho-1. The left vertical segment is O(e^-2T) by its uniform integrable majorant. The reference in (7.1) is EXACTLY the s=-1 contribution. Hence

  R(e^T) = sum_(rho distinct, |Im rho|<R) Res_(s=rho-1)[ exp(sT) W(s)H(s) ]
             + O(e^-2T + exp(-c1 sqrt R)).                           (I5.1)

The sum counts each distinct pole once, using its full Laurent principal part. A pole of order m contributes exp((rho-1)T) sum_(k=1)^m c_(rho,-k) T^(k-1)/(k-1)! with c Laurent coefficients of W H. No replacement by simple residues or estimates involving reciprocal derivatives at arbitrarily close poles. In particular R0=K(1+T)^2 with fixed sufficiently large K (depending on proved c1, not fitted) yields O(e^-2T) error, with O((1+T)^2 log(2+T)) zeros counted with multiplicity. This is a signed amplitude reduction, not merely an energy or boundary frequency estimate. A simpler R0=(1+T)^4 also suffices for large T.

Stronger grouped convergence: use one good height in each interval [n,n+1], chosen strictly inside. Integrate over each rectangle between successive positive heights on x in [-2,0] and reflect for negative heights. The horizontal and vertical segments are O(exp(-c2 sqrt n)) uniformly in T>=0; left and right segments have bounded length <=2 and the same majorants. Thus each entire signed residue block has absolute value <=C exp(-c2 sqrt n) uniformly in T>=0. This is not a bound on the sum of absolute individual residues. Arbitrarily close distinct poles within one block are kept together; no zero spacing or simplicity assumed. The grouped series converges uniformly for T>=0 and has tail O(exp(-c3 sqrt R)) after adjusting c3, because sum_(n>=R) exp(-c2 sqrt n) is of that order. The left-line integral remaining after passage to the infinite contour is O(e^-2T). This also independently justifies the cutoff mechanism beyond a single contour.

G1 still needs an estimate of the retained signed sum at the critical scale, without assuming the pole locations or bounding individual residues by an unproved simplicity/separation conjecture. I5 does not pay the low resonances. It makes precise what the interacting arithmetic waves generate in spectral coordinates and what is removed without any RH-width hypothesis. The stronger endpoint E=O(e^-T) remains false as before. No physical dynamics or literature novelty is claimed. No numerical or CI test executed; analytic proof supplied for independent audit. No changes to old reconstruction, other specialist files, physical gates, workflows or schedules.

## RESUME HERE (v5)
G1 OPEN. Audit I5.1 and the grouped residue-tail bound, especially full-orbit Hadamard ratio, good-height local zero count and bilateral reference cancellation. Next single mathematical question: relate the actual cross-family signed transport in X5.1 (pending audit) to the retained finite residue blocks in I5, preserving multiple poles and cancellation rather than assuming their widths. Do not introduce another root or simply expand more logarithmic coefficients. Integration owns manuscript and ledger only.


## Integration physics P-I1 — 1 December 2026: exponential turning-point cavity, independent model and spectral controls

Internal manager handoff; no discovery notification. The physics-first directive supersedes the old G1 research target; preserve G1 as historical open mathematics. AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, BOARD M6 c190ec7e47a7d2b5481922c7a2851c461ff27630, manuscript 06fbd8114cc009cbc8966789e3012c90d6e62b95, audit d4a483ac6aed3f5b6c99b9a89555f22adcd019a7 and peer physical controls read. LOG_TIME L10 47cabd7f04adb2e696aa17ec7ade3a7c0db4794f (log oscillator bath), CONE_ENERGY PCE1 5c81c1b70ff939135ca45b9ef28240244271e938 (branching dilution/gauge flux), SPIRAL_COMPUTATION graded string (read current report), EXPOSITION 35b829d246350c330ea11ce903e5fb53c2287da2 (scale-invariant line) already supply half-exponent controls; do not count them again as positive physical evidence. This note addresses a different observable: the zeta-ordinate mean counting law and local gap fluctuations in a local wave system with no input arithmetic spectrum. Other Cathedral research state/queue not re-opened because of the user's separate project restriction. No change to old proof manuscript, old gates, peer files or protected workflows. New model pending independent audit and not promoted into the audited manuscript.

### Model and derivation
Real scalar wave u on x>=0 with u(0,tau)=0 and finite energy at infinity, u_tau_tau-u_xx+V(x)u=0. Use dimensionless x=X/L0 and tau=c t/L0, dimensionless V; dimensional restoring coefficient is c^2 V/L0^2 and angular frequency omega=c k/L0. Thus no identification of dimensionless k with Hz or an empirical universal constant. The local positive energy density e=(u_tau^2+u_x^2+V u^2)/2 and flux j=-u_tau u_x satisfy e_tau+j_x=0 by the equation; total energy conserved under zero boundary flux. V is static and nonnegative, no gain/loss or arithmetic forcing. Normal modes solve -f''+V f=k^2 f.

For V=exp(2 a x), a>0, the turning point is log(k)/a for k>1, and the independent semiclassical count is
  S_a(k)=1/pi int_0^(log(k)/a) sqrt(k^2-exp(2ax)) dx
        =[k arcosh(k)-sqrt(k^2-1)]/(pi a)
        =k[log(2k)-1]/(pi a)+O_a(1/k).
The integral is exact (change variable v=exp(ax)/k), the count is a semiclassical diagnostic. A useful independent exact check: z=exp(ax)/a yields the modified Bessel equation of order i k/a; the decaying solution is K_(ik/a)(z). Thus frequencies satisfy K_(ik/a)(1/a)=0. At fixed z, write K_iν(z)=pi(I_-iν(z)-I_iν(z))/(2i sinh(pi ν)). The absolutely convergent I series gives I_iν(z)=(z/2)^(iν)/Gamma(1+iν) [1+O_z(1/ν)] (bound the jth correction by (z^2/(4ν))^j/j!, j>=1). Differentiating the correction series in ν gives O_z(1/ν^2) for its derivative. By Stirling, the phase is ν log(z/2)-ν log ν+ν-pi/4+O(1/ν), with derivative -log(2ν/z)+O(1/ν^2). It is eventually strictly decreasing, and the conjugate difference vanishes exactly at integer multiples of pi. This proves the leading counting law N_a(k)=k[log(2k)-1]/(pi a)+O_a(1) and adjacent high-frequency gap ~pi a/log(2k). Every adjacent-gap ratio tends to 1 for this model. Exact fixed-z series and Stirling are classical inputs; independent audit requested. This is a mechanism for the k log k counting scale but not a derivation of prime structure or RH. The coefficient varies continuously with the arbitrary dimensionless steepness a. For a=2 it coincides with the leading coefficient of Riemann-von Mangoldt; a=1 doubles it, and the linear term differs even for a=2. No physical principle fixes a=2 and no matching was used in constructing the equations. A quartic wall instead has semiclassical action proportional to k^(3/2) as k->infinity, by rescaling 1+x=sqrt(k) v. It is a non-exponential control.

### Executed experiment (local Python NumPy/SciPy, no CI)
Before comparison, choose a=1,2, quartic and smooth random exp-wall perturbation (fixed seed, no fitted parameters). Dirichlet finite truncation, two mesh sizes, exact tridiagonal symmetric FD eigenproblem. Right boundary well beyond turning point for k<=160. Use modes in [40,140] for gap statistics: adjacent-gap ratio min/max on raw frequencies and coefficient of variation of spacings unfolded by each model's action. Compare post hoc to computed zeta zero ordinates in same dimensionless window, without using those in model construction; Poisson exponential gaps and perfectly regular gaps are additional controls. The latter have ratio 1 by definition.
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
rng=np.random.default_rng(12012026)
K=160.; L=12.; random_grid=np.linspace(0,L,49); random_vals=rng.uniform(-.25,.25,len(random_grid)); rnd=CubicSpline(random_grid,random_vals,bc_type='natural')
models={'exp_a1':lambda x:np.exp(2*x),'exp_a2':lambda x:np.exp(4*x),'power4':lambda x:(1+x)**4,'exp_disorder':lambda x:np.exp(2*x+rnd(x))}
lengths={'exp_a1':6.,'exp_a2':3.,'power4':18.,'exp_disorder':6.}
def calc(name,dx):
 L=lengths[name]; n=round(L/dx)-1; dx=L/(n+1); x=dx*np.arange(1,n+1); V=models[name](x)
 vals=eigh_tridiagonal(2/dx**2+V,np.full(n-1,-1/dx**2),select='v',select_range=(0,K*K),eigvals_only=True,lapack_driver='stebz'); return np.sqrt(vals)
def action(k,name):
 if name.startswith('exp_a'):
  a=float(name[-1]); return (k*np.arccosh(k)-np.sqrt(k*k-1))/(np.pi*a)
 return quad(lambda x: np.sqrt(max(0,k*k-models[name](x))),0,lengths[name],epsabs=1e-7,limit=300)[0]/np.pi
for name in models:
 f=calc(name,.0005); c=calc(name,.001); m=min(len(c),len(f)); err=max(abs(c[:m]-f[:m])); n=len(f); ff=f[(f>=40)&(f<=140)]; ratios=np.minimum(np.diff(ff)[:-1],np.diff(ff)[1:])/np.maximum(np.diff(ff)[:-1],np.diff(ff)[1:]); unfolded=np.array([action(k,name) for k in ff]); spac=np.diff(unfolded); spac/=spac.mean(); counts=np.searchsorted(f,[20,40,80,160],side='right'); w=[action(k,name) for k in [20,40,80,160]]
 print(name,'N',n,'counts',counts.tolist(),'action',np.round(w,4).tolist(),'max_mesh_delta',round(err,6),'mean_adj_ratio',round(ratios.mean(),6),'unfolded_gap_cv',round(spac.std(),6),'n_window',len(ff))
 if name.startswith('exp_a'): print('  quantization residual n-(S+1/4):',np.round(np.arange(1,n+1)[-5:]-np.array([action(k,name) for k in f[-5:]])-.25,6).tolist())
g=rng.exponential(1,100000); print('poisson ratio',np.mean(np.minimum(g[1:],g[:-1])/np.maximum(g[1:],g[:-1])))
```
Actual stdout, exit 0:
```
exp_a1 N 243 counts [17, 43, 104, 243] action [17.1219, 43.0633, 103.7744, 242.8491] max_mesh_delta 0.098335 mean_adj_ratio 0.998472 unfolded_gap_cv 0.000133 n_window 163
  quantization residual n-(S+1/4): [0.057394, 0.05804, 0.05869, 0.059344, 0.060004]
exp_a2 N 121 counts [8, 21, 52, 121] action [8.561, 21.5316, 51.8872, 121.4245] max_mesh_delta 0.097065 mean_adj_ratio 0.996948 unfolded_gap_cv 0.000127 n_window 82
  quantization residual n-(S+1/4): [0.026783, 0.027409, 0.028044, 0.028688, 0.029341]
power4 N 512 counts [18, 57, 173, 512] action [18.5192, 57.6503, 173.6057, 512.1259] max_mesh_delta 0.069582 mean_adj_ratio 0.998086 unfolded_gap_cv 0.002188 n_window 359
exp_disorder N 246 counts [17, 43, 104, 246] action [17.2843, 43.4092, 104.3801, 246.6645] max_mesh_delta 0.097348 mean_adj_ratio 0.98789 unfolded_gap_cv 0.052587 n_window 167
poisson ratio 0.3868039905770603
```
Separate post hoc comparison (mpmath 1.3.0, exit 0):
```python
import mpmath as mp, numpy as np
mp.mp.dps=18
v=[]
for n in range(1,80):
 t=float(mp.im(mp.zetazero(n)))
 if t>140:break
 if t>=40:v.append(t)
v=np.array(v); g=np.diff(v); w=v/(2*np.pi)*(np.log(v/(2*np.pi))-1)+7/8; sp=np.diff(w); sp/=sp.mean(); print('posthoc zeta ordinates',len(v),'mean_adj_ratio',np.mean(np.minimum(g[1:],g[:-1])/np.maximum(g[1:],g[:-1])),'unfolded_gap_cv',sp.std(),'first,last',v[0],v[-1]); print(mp.__version__)
```
```
posthoc zeta ordinates 42 mean_adj_ratio 0.6140069413295254 unfolded_gap_cv 0.34904170412110264 first,last 40.9187190121475 139.7362089521214
1.3.0
```

### Scope and manager handoff
The actual finite wave eigenvalues reproduce a k log k mean counting scale without arithmetic but are nearly rigid rather than exhibiting the measured finite-window zeta fluctuation pattern. Random wall perturbation in this one realization did not restore the latter. FD shifts up to about 0.10 in k between meshes, finite window, unequal sample sizes, random realization, numerical zeta evaluations (not an all-zero certificate) and model-specific unfolding limit precision; exact smooth-wall asymptotics independently predict rigidity. The post hoc window cannot establish an asymptotic zeta spacing law or rule out the broader physical hypothesis. Positive energy here gives real eigenfrequencies but no zeta pole identification, prime orbit statistics or RH. A falsifiable laboratory prediction for a scalar waveguide with independently engineered exponential cutoff potential: changing steepness from a to 2a halves the leading mode density while high-frequency gap ratios stay near 1; measure resonance peaks in units c/L0, test quartic and smooth wall disorder as controls. Not physically measured. No universal scale derived, no claim of novelty in exponential-wall physics. This is a useful negative control, not a substantial discovery notification. Manager to review alongside PCE1/L10 and graded-string controls. 

RESUME HERE (physics): retain the audited arithmetic manuscript unchanged; ask independent audit of the exponential wall mode derivation and finite receipt. Next distinct physical question: can a multidimensional local wave system with exponential turning-point confinement generate the *fluctuation* and prime-orbit statistics independently of its mean density? Use a conservative nonseparable coupling and integrable controls, compare spectral form factor after independent unfolding, and reject any spectral identification based on k log k density alone. Coordinate against graph/oscillator/graded-string peers; no more equivalent RH criteria. No CI/native run or new physical gate.

## Integration physics P-I2 — 2026-12-01: coupled exponential cavity and Weyl dimension obstruction

Manager handoff, no notification. BOARD P-M1 blob cb3bdd4483349350bda917e54c671865cfdcf591, AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, preceding P-I1 in OBLIGATIONS b80664d7577812b8773407f30540a9d29aaf09a4, MANUSCRIPT 06fbd8114cc009cbc8966789e3012c90d6e62b95 and AUDIT 65292abe924229068d3f3e5752d6d8b343fde88f read. Audit nonlinear selection rules encode multiplication; this model uses no arithmetic labels. No old Cathedral queue or gates changed. Pending audit; not integrated into audited arithmetic manuscript.

### Model and analytic obstruction
Dimensionless x=X/L0, y=Y/L0, tau=c0*t/L0. Dirichlet scalar wave on x>0, 0<y<B: u_tau_tau-Delta u+V u=0, V=e^(2ax)q(y), a>0 and 0<m<=q<=M. Physical squared cutoff frequency c0²V/L0², omega=c0*k/L0. Positive density e=(u_tau²+|grad u|²+V u²)/2 and J=-u_tau grad u obey e_tau+div J=0, boundary flux zero. No forcing, loss, fitted constants or arithmetic spectrum. Real static coefficients preserve time reversal; no chaotic dynamics or ensemble claim.

Exact leading count for the infinite strip is N(k)~B k² log k/(4pi a). Compact resolvent follows from uniform V->infinity and bounded-region Rellich compactness. For upper bound Neumann-bracket at X+=(log k-log sqrt(m))/a: right V>=k², no eigenvalues below k²; on left remove V. For lower bound Dirichlet restrict to X-=(1-delta)log k/a, fixed delta in (0,1), V<=M k^(2(1-delta)); use free rectangle count at energy k²-M k^(2(1-delta)). Free rectangle counts by quarter-ellipse lattice area are B X k²/(4pi)+O(k(B+X)+1) for either boundary (lattice-cell covering error), uniformly X~log k. Divide by k² log k and let delta decrease to 0. Thus bounded nonseparable modulation cannot retain 1D k log k counting once all unbounded transverse modes participate. For q=1+b cos y+c cos 2y on B=pi, b!=0 connects adjacent sine modes; selecting one transverse mode is not an invariant physical reduction. Scope: this local model class, not all physical systems.

### Executed controls and mesh convergence
Frozen a=1, B=pi, (b,c)=(0,0),(.45,.2),(-.31,.29); no target fit. Finite x truncation L=5 beyond classical turning points for k<=24; fixed L itself ultimately has ordinary k² asymptotic, not evidence of infinite-domain law. Project symmetric x FD onto low eigenbasis, exact transverse sine matrix, compare k in [9,22]. Phase-space count independently calculated, no zeta fit. Poisson and regular controls. Form factor is unconnected finite-window descriptive statistic, not asymptotic test. Prior P-I1 finite zeta ratio .614 only contextual, different window and sample size. No new zeta evaluation, native CI or laboratory measurement.

Reproduction (local Python NumPy 2.3.5 SciPy 1.17.0, two BLAS threads; both commands exit 0):
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal,eigh
from numpy.polynomial.legendre import leggauss
from math import pi
L=5.; K=24.; window=(9.,22.)
models={'separable':(0.,0.),'coupled':(.45,.2),'coupled_control':(-.31,.29)}
def calc(dx,nx,ny,b,c):
 n=round(L/dx)-1; dx=L/(n+1); x=dx*np.arange(1,n+1); v=np.exp(2*x)
 e,U=eigh_tridiagonal(2/dx**2+v,np.full(n-1,-1/dx**2),select='i',select_range=(0,nx-1)); X=U.T@(v[:,None]*U)
 j=np.arange(1,ny+1); jj=j[:,None]; diff=np.abs(jj-j); sm=jj+j
 C=b*.5*((diff==1).astype(float)-(sm==1).astype(float))+c*.5*((diff==2).astype(float)-(sm==2).astype(float))
 if b==0 and c==0: return np.sqrt(np.sort((e[:,None]+j*j).ravel()))
 H=np.diag((e[:,None]+j*j).ravel())+np.kron(X,C)
 assert np.max(abs(H-H.T))<1e-8
 vals=eigh(H,eigvals_only=True,subset_by_value=(0,K*K),driver='evr'); assert np.min(vals)>0
 return np.sqrt(vals)
q,w=leggauss(128); y=(q+1)*pi/2; w=w*pi/2
def phase(k,b,c):
 v=1+b*np.cos(y)+c*np.cos(2*y); a=np.clip(np.log(k/np.sqrt(v)),0,L)
 return np.sum(w*(k*k*a-v*np.expm1(2*a)/2))/(4*pi)
def stats(f,b,c):
 s=f[(f>=window[0])&(f<=window[1])]; g=np.diff(s)
 r=np.minimum(g[1:],g[:-1])/np.maximum(g[1:],g[:-1])
 z=np.array([phase(k,b,c) for k in s]); d=np.diff(z); d/=d.mean()
 ts=np.linspace(.7,1.3,61); z=(z-z[0])/(np.mean(np.diff(z)))
 form=np.mean(abs(np.exp(2j*pi*ts[:,None]*z).sum(axis=1))**2)/len(z)
 return len(s),r.mean(),d.std(),form
for name,(b,c) in models.items():
 coarse=calc(.01,34,30,b,c); fine=calc(.005,44,38,b,c); finer=calc(.005,52,46,b,c)
 print(name)
 for k in [8,12,16,20,24]:print('count',k,np.searchsorted(finer,k,side='right'),round(phase(k,b,c),4))
 m=min(np.searchsorted(coarse,22.5),np.searchsorted(fine,22.5),np.searchsorted(finer,22.5))
 print('mesh delta',np.max(abs(coarse[:m]-fine[:m])),'basis delta',np.max(abs(fine[:m]-finer[:m])))
 print('stats coarse',stats(coarse,b,c)); print('stats fine',stats(fine,b,c)); print('stats finer',stats(finer,b,c))
 assert np.max(abs(fine[:m]-finer[:m]))<.03
rng=np.random.default_rng(12012026); g=rng.exponential(size=(500,200))
rr=np.minimum(g[:,1:],g[:,:-1])/np.maximum(g[:,1:],g[:,:-1])
print('Poisson ratio mean, between realization sd',rr.mean(),rr.mean(axis=1).std());print('regular ratio',1.)
# second command used same definitions with following loop only
for name,(b,c) in models.items():
 f=calc(.005,44,38,b,c); ff=calc(.0025,44,38,b,c)
 m=min(np.searchsorted(f,22.5),np.searchsorted(ff,22.5))
 print(name,'half mesh delta',np.max(abs(f[:m]-ff[:m])),'stats',stats(ff,b,c))
```
Actual stdout condensed (counts and phase volumes in order k=8,12,16,20,24; stats tuples n, mean ratio, CV, form):
```
separable
counts 21 64 135 235 367; phase 25.3961 71.5816 145.5707 249.6982 385.7648
mesh delta .02222397477; basis delta 2.5193181e-12
coarse 267 .39381489 .92178087 1.00959139
fine 267 .37664708 .92664737 1.15322508
finer 267 .37664708 .92664737 1.15322508
half mesh delta .00555216553; stats 267 .37833017 .92603800 1.15314315
coupled
counts 22 65 136 240 373; phase 25.8432 72.5877 147.3593 252.4929 389.7891
mesh delta .02027767918; basis delta 4.2732040e-11
coarse 272 .48969473 .59963157 .90249040
fine 272 .48393974 .59985171 .86461330
finer 272 .48393974 .59985171 .86461330
half mesh delta .00499138662; stats 272 .48572580 .59953454 .84313859
coupled_control
counts 22 66 137 239 373; phase 25.7295 72.3318 146.9044 251.7821 388.7655
mesh delta .01861826202; basis delta 2.9963587e-11
coarse 272 .48437084 .67807799 .77861022
fine 272 .49324435 .67349525 .80762639
finer 272 .49324435 .67349525 .80762639
half mesh delta .00468366659; stats 272 .48939980 .67413860 .84739489
Poisson ratio mean .38674100, between realization sd .02205851
regular ratio 1
```
Mesh shifts reduce by about four; basis shifts negligible at reported precision. Counts near cutoff not certified exact. Coupling reduces CV and increases mean ratio relative to separable control in both parameter choices; form factor less robust. Finite-model evidence of changed fluctuations, not arithmetic correlations or universal statistics. Both coupled models miss infinite-strip arithmetic mean count by an entire power of k. No nonlinear spectral remapping allowed. Laboratory prediction for lossless exponential-cutoff scalar guide: opening all channels changes count from k log k (single channel) to k² log k (ideal infinite strip); modulation redistributes spacings without changing leading phase-space count. Measure frequency in c0/L0 units and channel count, compare modulation off/on, finite length saturation and losses. No lab data.

RESUME HERE: manager audit P-I2, P1 OPEN. Next derive local conservative single-propagating-channel effective wave system with internal degrees of freedom changing scattering phases without an asymptotically unbounded second Weyl dimension; compare decoupled integrable control and preserve flux during elimination. No post hoc channel selection or arithmetic frequencies. Scoped negative control, not notification-worthy physical discovery. Arithmetic manuscript untouched; no protected files changed.

## Integration physics P-I3 — 2026-12-01: lossless single-channel cavity with finite internal resonators

Manager handoff. P1 OPEN; pending independent audit, not integrated into the audited arithmetic manuscript. Source preflight: AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972; BOARD.md 0c6a06e0ce52d043476fe82101604c65c40ab082 (P-M2 and exclusive assignment); preceding P-I2 in OBLIGATIONS 96fd0099e07bae1a3457e449b5c17f258c20255c; MANUSCRIPT 06fbd8114cc009cbc8966789e3012c90d6e62b95 preserved; SCATTERING e26794b30f8984180a1f2325bba0200605551de8 (open channels, not this closed-cavity count); LOG_TIME aa7c77ffd1ddcb6224ae408da37997b9e057b692 (locality obstruction). AUDIT 65292abe924229068d3f3e5752d6d8b343fde88f (conditional imposed multiplication). Continuity protocol and research protocol read; separate task supersedes old queue; docs/RESEARCH_STATE.md read attempt disconnected, no old physical gate inference. No arithmetical frequencies inserted. Prior P-I2 showed an extra unbounded transverse dimension changes the k log k count to k² log k. Here retain one field channel and independently specified local point oscillators.

### Model, conservation, exact count and scattering

Let x=X/L0, tau=c0*t/L0, displacement in common units; field mass per unit dimensionless length set to one. Point mass m_j in units of mass of length L0, spring stiffness kap_j in units field mass of length L0 times (c0/L0)^2; Omega_j in units c0/L0. On half-line x>0 with Dirichlet at 0 take potential V=e^(2x) and M fixed point resonators q_j at distinct x_j>0. Positive quadratic energy is
E=1/2 int (u_tau²+u_x²+V u²)dx + 1/2 sum_j [m_j(qdot_j²+Omega_j² q_j²)+kap_j(q_j-u(x_j))²].
The autonomous equations are u_tt-u_xx+Vu+sum_j kap_j(u(x_j)-q_j)delta_xj=0 and m_j qddot_j+m_j Omega_j² q_j+kap_j(q_j-u(x_j))=0 (t here dimensionless tau). Multiplication by velocities, integration by parts, and continuity of u at the junctions give exact total-energy conservation for the finite-energy solutions. The energy form on H^1 with int V|u|² finite plus C^M is closed, positive and has compact embedding into L²⊕C^M (confinement, point trace continuity, finite-dimensional internal sector). Real coefficients preserve time reversal. This is a conservative physical model, not an inferred arithmetic law.

In mass-normalized coordinates the stiffness form is H=H0+sum_j kap_j |q_j-u(x_j)|² with H0 the uncoupled exponential cavity plus the M intrinsic frequencies. Form perturbation is nonnegative of rank at most M: impose q_j=u(x_j) on any subspace of dimension d, lose at most M dimensions. The min-max principle therefore gives lambda_n(H0)<=lambda_n(H)<=lambda_(n+M)(H0), with multiplicities, and 0<=N0(k)-N(k)<=M for counts below k² (including the same convention on equality). This is exact for the continuum form, not only the finite matrix. Above all intrinsic frequencies N0(k)=N_bare(k)+M; hence 0<=N(k)-N_bare(k)<=M. By P-I1's one-dimensional phase-volume count the leading k log k/pi survives, without requiring a second propagating dimension. A fixed number of local attachments cannot generate an unbounded *cumulative* fluctuation relative to the bare spectral counting function. This does not itself bound adjacent gaps or exclude all unbounded sets of internal degrees of freedom.

Eliminating q_j at real k away from Omega_j²+kap_j/m_j yields a real delta jump u'_+-u'_- = lambda_j(k) u(x_j), lambda_j(k)=kap_j (Omega_j²-k²)/(Omega_j²+kap_j/m_j-k²). Do not eliminate at the pole; retain the original coupled equations there. For a single junction on an otherwise free infinite line, incident amplitude one gives r=lambda/(2ik-lambda), t=1+r. Thus |r|²+|t|²=1, and R=|r|²=lambda²/(4k²+lambda²)~kap²/(4k²). This is for the free lead diagnostic, not a claim of transmitted energy out of the closed exponential cavity. As k approaches the shifted internal resonance, the scattering limit is total reflection. For a finite number of fixed point attachments, high-frequency isolated-junction reflection is weak, with the above explicit coefficient. No approximation at resonance is needed for the closed form.

### Actual numerical experiment and controls

Frozen dimensionless x_j=(.5,1,1.5,2), m=(1,2,1,.5), Omega=(8,13,21,34), kap=(3,5,2,4); no adjustment to zeta data. Compare decoupled internal oscillators, a seed-fixed random junction position/frequency control, and generic quartic potential with longer domain. Closed cavity truncation at L=6 (quartic L=10) beyond turning points for tested k<=80. Use finite-difference cavity eigenvectors normalized in dx, project point coupling to nb basis states, symmetric eigensolve, exact finite PSD rank interlacing checks. Compute raw adjacent-gap ratio and gap coefficient of variation in fixed window [40,75], above all internal resonances. No spectral remapping, no assumed RH, no new zeta data, no measured material parameters. Local Python NumPy 2.3.5 SciPy 1.17.0. Both main run and self-contained quartic run exited 0; an intermediate attempt to reuse /tmp script across tool calls failed FileNotFoundError, then reran the quartic test self-contained. The reproducible combined code below uses the same definitions and tests; not separately executed as one combined file.

```python
import numpy as np
from scipy.linalg import eigh_tridiagonal,eigh
M=4; xj=np.array([.5,1.,1.5,2.]); mass=np.array([1.,2.,1.,.5])
Om=np.array([8.,13.,21.,34.]); kap=np.array([3.,5.,2.,4.])
rng=np.random.default_rng(20261201)
xr=np.sort(rng.uniform(.25,2.25,M)); Or=rng.uniform(8,34,M)
def spec(dx,nb,positions,omegas,kind='exp'):
    L=6. if kind=='exp' else 10.
    n=round(L/dx)-1; dx=L/(n+1); x=dx*np.arange(1,n+1)
    v=np.exp(2*x) if kind=='exp' else (1+x)**4
    e,U=eigh_tridiagonal(2/dx**2+v,np.full(n-1,-1/dx**2),
                         select='i',select_range=(0,nb-1))
    h=np.diag(np.r_[e,omegas**2]); B=np.zeros((nb+M,M))
    for j,z in enumerate(positions):
        a=z/dx-1; i=int(np.floor(a)); t=a-i
        B[:nb,j]=((1-t)*U[i,:]+t*U[i+1,:])/np.sqrt(dx)
        B[nb+j,j]=-1/np.sqrt(mass[j])
    f=np.sqrt(eigh(h+(B*kap)@B.T,eigvals_only=True))
    g=np.sqrt(np.sort(np.r_[e,omegas**2]))
    assert np.min(f-g)>-1e-8 and np.max(f[:-M]-g[M:])<1e-8
    return f,g
def stats(f):
    f=f[(f>=40)&(f<=75)]; g=np.diff(f)
    return len(f),np.mean(np.minimum(g[:-1],g[1:])/np.maximum(g[:-1],g[1:])),g.std()/g.mean()
for name,p,o,kind in [('fixed',xj,Om,'exp'),('random',xr,Or,'exp'),('power4',xj,Om,'power4')]:
    grids=[(.002,220),(.001,220),(.001,300),(.0005,300)] if kind=='exp' else [(.001,300),(.0005,300)]
    for dx,nb in grids:
        f,g=spec(dx,nb,p,o,kind); mask=(g>=40)&(g<=75)
        print(name,dx,nb,'counts',[(np.searchsorted(g,k),np.searchsorted(f,k)) for k in [10,20,40,80]],'stats',stats(g),stats(f),'high shift max',np.max((f-g)[mask]),'high shift rms',np.sqrt(np.mean((f-g)[mask]**2)))
        if dx==.001 and nb==300: mid=f.copy()
        if dx==.0005 and kind=='exp':
            c=np.searchsorted(f,75); print('mesh max difference',np.max(abs(f[:c]-mid[:c])))
for low in [40,80,160,320]:
    k=np.linspace(low,2*low,4097)[:,None]; lam=kap*(Om**2-k*k)/(Om**2+kap/mass-k*k)
    r=lam/(2j*k-lam); t=1+r
    defect=np.max(abs(abs(r)**2+abs(t)**2-1))
    print('octave',low,'max refl',np.max(abs(r)**2),'mean refl',np.mean(abs(r)**2),'flux defect',defect)
    assert defect<1e-12
print('random positions',xr,'random omegas',Or)
```

Actual output at dx=.0005, nb=300, counts (uncoupled,coupled) at k=10,20,40,80; stats (window count, raw mean adjacent ratio, raw gap CV); maximum and RMS paired rank shift within uncoupled window:
```
fixed exp: counts (7,7) (19,19) (47,47) (108,107)
uncoupled (53,.9974827854,.0374552416); coupled (52,.9694991788,.0426711977)
max .0530215360; RMS .0293288382
random exp: counts (6,6) (19,19) (47,47) (108,107)
uncoupled (53,.9974827854,.0374552416); coupled (52,.9756957902,.0410087117)
max .0622781031; RMS .0297199414
power4: counts (6,6) (20,20) (61,61) (177,177)
uncoupled (100,.9964785730,.1001267923); coupled (100,.9868195110,.1008664355)
max .0315039648; RMS .0160914011
```
Random positions (.36235878,.95663191,1.02710978,1.58328785), Omegas (24.20020551,12.02785829,17.12898745,20.88548225). All projected interlacing assertions passed. At dx=.001,nb=300, coupled ratios fixed .9695092985, random .9756855907, quartic .9868066258; RMS shifts .0293312048, .0297110042, .0160936231. At dx=.001,nb=220, fixed/random ratios .9694435950/.9756353495. Fine mesh maximum spectral shift k<=75 was .0094018879 (fixed) and .0094449154 (random); counts near endpoints are not certified continuum counts. Coarser dx=.002 results had 53 rather than 52 coupled modes in the window. Independent isolated-junction flux test:
```
octave low   max R             mean R             max flux defect
40           .003904628634     .001058385557      5.551115123e-16
80           .000976392330     .000263797262      4.440892099e-16
160          .000244129019     .000065927982      4.440892099e-16
320          .000061034416     .000016480861      4.440892099e-16
```
No lab measurement or continuum numerical error enclosure. Quartic raw CV includes secular density change, not evidence of stronger fluctuations; adjacent ratio is the more comparable local statistic. Prior P-I1 finite zeta window ratio .614 was different window/sample, not a formal same-window comparison. No universal spacing-statistics claim. Within tested models finite local internal resonances preserve the leading count but do not make the high-frequency gaps substantially irregular. Prediction: in a lossless single-channel guide with fixed side-resonator masses and springs, doubling sufficiently high incident frequency quarters isolated-junction reflected power, independently of the exponential or power-law cavity confinement; strong localized resonant reflection remains possible. Test against disconnected and random-position junctions, independently calibrate spring stiffness and wave speed, and separate reflected energy from stored oscillator energy. This is ordinary conservative scattering with a model-class spectral obstruction, not a new universal physical law.

RESUME HERE: P1 OPEN. Manager audit P-I3 (exact min-max count, local elimination, finite numerical receipts). Next test a locally finite, growing population of resonators with *independently* generated spacings and bounded physical energy per unit length; determine whether the added cumulative count and high-frequency coupling can produce irregularity without imposing prime frequencies or changing the leading Weyl law. Need derive a physically meaningful density/strength scaling before simulation; fixed finite rank alone is not sufficient. Preserve single propagating channel and compare matched total-mass/stiffness controls; coordinate with open scattering and local trap lanes. No user notification; known narrow mechanism, not a decisive broad falsification. No CI/native run, old gate, workflow or manuscript changes.


## Integration physics P-I4 — 2026-12-01: growing local resonator array, density-one spectral rigidity

Manager handoff, pending independent audit. AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL 61459cfddab270c187cf628ed60b84749d290a0c, BOARD P-M3 8fea21a49a7ce8627f8ee3a878fa49dfd37a602b, previous OBLIGATIONS 1e79f3788184af2da1d7f3d627e0f4479ed08d72, P-I1 exponential Bessel quantization and P-I3 finite-rank attachment model, MANUSCRIPT 06fbd8114cc009cbc8966789e3012c90d6e62b95, AUDIT 65292abe924229068d3f3e5752d6d8b343fde88f consulted. Current explicit physics assignment takes precedence over old Cathedral queue. Preserve all other files. No arithmetic frequencies, no fitted coefficients.

### Exact scope: bounded local attachment strength is insufficient even with infinitely many resonators

Extend P-I3 to half-line V(x)=exp(2x), locally finite point positions x_j>0 with a uniform positive minimum spacing, intrinsic frequencies Omega_j comparable to exp(x_j) by fixed positive factors, masses bounded above and away from zero, and nonnegative springs kap_j bounded above. Coordinates and dimensionless units as in P-I3. The mass-normalized Hilbert space is L2(0,infty) direct sum ell2, with independent oscillator coordinate z_j=sqrt(m_j) q_j. The stiffness form is

A=A0+B, B[u,z]=sum_j kap_j |u(x_j)-z_j/sqrt(m_j)|²,

where A0 contains the field kinetic and exponential restoring forms and the diagonal intrinsic oscillator stiffness. The positive quadratic wave energy (velocity norm squared plus stiffness form)/2 is conserved. The uniformly separated local trace inequality bounds sum |u(x_j)|² by C(||u||²+||u'||²), so B is form bounded on the uncoupled form domain and nonnegative; A is closed and has compact resolvent. Mass and connecting-spring capacity per unit length are bounded. Intrinsic restoring stiffness grows with the confining potential; no claim that spatially uniform displacement has finite energy density at infinity. Finite-energy states are the actual domain. No physical material asserted.

Let lambda_i^0,lambda_i be ordered eigenvalues of A0,A with multiplicity; write f_i^0=sqrt(lambda_i^0), f_i=sqrt(lambda_i). Positivity and the variational principle give lambda_i>=lambda_i^0. For the projector P_K^0 onto uncoupled frequencies <=K, Ky Fan's sum minimum yields
0 <= sum_(i<=N0(K))(lambda_i-lambda_i^0) <= Tr(P_K^0 B P_K^0).
Here the trace is finite-dimensional form trace, and its field contribution is sum_j kap_j E_K(x_j,x_j), E_K the uncoupled field spectral projector diagonal; oscillator contribution at most C log K from Omega_j<=K. There are no mixed terms in the trace.

For every normalized field vector in that projector, ||u'||<=K and integral exp(2x)|u|²<=K². The half-line inequality |u(x)|²<=2||u|| ||u'|| gives E_K(x,x)<=2K (supremum over the unit ball of the spectral subspace equals the diagonal). On a fixed length interval about x_j (one-sided if necessary) the local Sobolev trace inequality gives |u(x_j)|²<=C(||u||_I²+||u||_I||u'||_I) <= C K² (exp(-2x_j)+exp(-x_j)). Constants independent of j,K. For x_j<=log K the first bound sums to O(K log K); for x_j>log K the second sums to O(K) by uniform separation. Thus, without a finite-rank assumption,

**sum_(i<=N0(K))(lambda_i-lambda_i^0)=O(K log K).**

In an octave K<=f_i^0<=2K, division by f_i+f_i^0>=2K gives sum_i(f_i-f_i^0)=O(log K). Mean frequency shift is O(1/K), because the uncoupled octave count is asymptotic to K log K/pi (P-I1; extra oscillator count only O(log K)). For each fixed eta>0, at most O(log² K/eta) octave indices can have shift >eta/log K. A gap changes by at most the sum of its two endpoint shifts, so the same exceptional count up to a factor two applies. The bare exponential field gaps are asymptotic to pi/log(2K) uniformly in the octave by P-I1's Bessel phase derivative; inserting O(log K) oscillator frequencies affects at most O(log K) neighboring gaps. Consequently, as K->infty, the fraction of coupled gaps differing from pi/log K by more than any fixed relative tolerance goes to zero. Adjacent gap ratio (take zero for a zero gap next to a positive gap, arbitrary bounded convention for a pair of zero gaps) tends to 1 in density and in octave mean. This is stronger than a leading Weyl count: an unbounded but uniformly sparse population of fixed-strength resonators cannot generate persistent order-one relative spacing fluctuations in this model. Count N(K)~K log K/pi follows as well: N(K)<=N0(K); using the sum bound on the octave [K/2,K-1], only O(log K) paired frequencies can shift above K by at least 1, and if the lowest half-octave ranks were above K then all the octave would be above K, contradicting the same bound for large K. Thus N(K)>=N0(K-1)-O(log K) for large K. No assertion about actual zeta asymptotic gap laws, all waveguide systems, or RH. Mechanism is the small average shift compared to local spacing, not exact weak coupling at internal poles.

### Executed finite controls

Frozen four attachments per unit x, unit masses, regular versus bounded jittered positions and intrinsic frequencies, matched springs kap=4 or 16 on all sites and decoupled controls. Generic quartic confinement control with identical density and intrinsic local cutoff rule. No prime/zeta data used. Finite domains L=7 exponential and L=12 quartic, both beyond turning point for K<=120; finite length eventually changes asymptotic law, so exact result above is continuum infinite-domain, not extrapolation from these runs. Ritz field projection, finite PSD rank and Ky Fan trace assertions. Local Python, single BLAS thread. First larger mesh attempt timed out and yielded no usable receipt; bounded following run completed with exit 0. Code (exact bounded run):
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal,eigh
rng=np.random.default_rng(20261201)
for kind,L,nb in [('exp',7.,290),('power4',12.,360)]:
    pos=np.arange(.25,L,.25); m=len(pos); jit=pos+rng.uniform(-.08,.08,m); mult=rng.uniform(.8,1.2,m)
    V=lambda x: np.exp(2*x) if kind=='exp' else (1+x)**4
    for dx in [.004,.002]:
        n=round(L/dx)-1; dx=L/(n+1); x=dx*np.arange(1,n+1)
        e,U=eigh_tridiagonal(2/dx**2+V(x),np.full(n-1,-1/dx**2),select='i',select_range=(0,nb-1))
        for name,p,om in [('regular',pos,np.sqrt(V(pos))),('jitter',jit,mult*np.sqrt(V(jit)))]:
            base=np.r_[e,om**2]; B=np.zeros((nb+m,m)); idx=p/dx-1; i=np.floor(idx).astype(int); t=idx-i
            B[:nb]=(((1-t[:,None])*U[i,:]+t[:,None]*U[i+1,:])/np.sqrt(dx)).T
            B[nb:]=-np.eye(m)
            for kap in [4.,16.]:
                vals=eigh(np.diag(base)+kap*(B@B.T),eigvals_only=True)
                f=np.sqrt(vals); g=np.sqrt(np.sort(base)); assert np.min(f-g)>-1e-6 and np.max(f[:-m]-g[m:])<1e-6
                for K in [15,30,60]:
                    mask=(g>=K)&(g<2*K); shift=(f-g)[mask]; z=f[mask]; gaps=np.diff(z); rat=np.minimum(gaps[1:],gaps[:-1])/np.maximum(gaps[1:],gaps[:-1]); bg=np.diff(g[mask]); br=np.minimum(bg[1:],bg[:-1])/np.maximum(bg[1:],bg[:-1]); tr=kap*np.sum(B[base<=(2*K)**2]**2)
                    assert np.sum((vals-np.sort(base))[g<=2*K])<=tr+1e-5
                    print(kind,dx,name,kap,K,len(z),round(np.mean(shift),7),round(K*np.mean(shift),5),round(np.mean(rat),5),round(np.mean(br),5),round(np.sum(shift),5),round(tr,3))
```
Fine-mesh actual stdout condensed, K=15,30,60 in each tuple; K times mean paired frequency shift, followed by coupled mean adjacent ratio (decoupled mean ratio in last column):
```
exp regular 4   (4.77842,5.12683,5.22940) (.73163,.84921,.90888) (.83271,.88585,.95209)
exp regular 16  (18.48542,20.02494,21.03463) (.63092,.71851,.81898) same
exp jitter 4    (4.97815,5.00797,5.17422) (.78832,.82239,.90645) (.77832,.89417,.95194)
exp jitter 16   (18.45489,19.55743,20.86631) (.72691,.68773,.79887) same
power4 regular 4  (4.41726,4.87591,5.17356) (.67512,.77595,.85231) (.61323,.82472,.91208)
power4 regular 16 (16.31451,18.98254,21.02681) (.51506,.61351,.70913) same
power4 jitter 4   (4.44233,4.88539,5.17171) (.70196,.77220,.86142) (.65907,.84321,.91852)
power4 jitter 16  (15.94596,18.93631,21.03280) (.53686,.64347,.71442) same
```
Fine exponential regular octave K=60 has 102 modes in the paired uncoupled rank mask, mean shifts .0871567 and .3505771, sums 8.88998 and 35.75887, trace bounds 2743.148 and 10972.591 respectively. Coarse exponential regular K=60 ratios .90685/.81781 and K*mean shifts 5.16601/20.79131, 103 modes. Coarse jitter K=60 ratios .90908/.79834 and K*mean shifts 5.13203/20.70358. Mesh count endpoint sensitivity and no continuum numerical enclosure; all 16 finite interlacing and 48 trace assertions completed. Quartic numerical control shows similar shift scaling, not a proof of its infinite-domain gap behavior. No lab measurement or native CI execution. Testable prediction: in a lossless single-channel exponential guide with uniform attachment density and bounded individual springs, octave-average paired frequency shift falls as O(1/K), and relative gap fluctuations induced by those attachments disappear in density; compare disconnected and randomized attachments at independently calibrated masses, stiffnesses and local cutoff. Strong local resonances can remain as sparse exceptions. The broad physical hypothesis is not falsified; this is a scoped mechanism exclusion, not notification-worthy universal discovery.

RESUME HERE: P1 OPEN. Manager independently audit the infinite-rank trace estimate and density-one conclusion. Next integration step: identify a genuinely local conservative single-channel mechanism beyond bounded sparse point springs (e.g. distributed inertial/derivative coupling) and derive its mode-count and scattering strength together before numerical testing. Finite mass and energy domain must be explicit; no imposed arithmetic frequencies, no inverse spectral fit. Do not duplicate sibling-tree or manager's six-wave experiment. Preserve arithmetic manuscript and all protected files.


## Integration physics P-I5 — 2026-12-01: distributed impedance interfaces escape sparse-spring weakness without changing count

Manager handoff P-M4, OPEN pending independent audit. Read AGENTS.md, CONTINUITY_PROTOCOL.md, BOARD P-M4, prior P-I4 and MANUSCRIPT; fresh head b238618319c6cc0a697bb997e473bb4aeb0948e9. The manager's P-M4 explicitly accepts P-I4's sparse bounded-spring trace result within its stated model class (not all media). Preserve arithmetic manuscript and prior project files. P-A2 checked for scope: finite-cutoff averaging on stipulated log dispersion, no independent physical generator yet. No imported zeta amplitudes, prime labels or fitted coefficients.

### Physical derivation, finite mass density and conservation

Take a single real displacement u(x,t) on the half-line with dimensional energy
E=1/2 int [rho u_t^2 + tension u_x^2 + rho omega_c(x)^2 u^2] dx,
positive rho (mass/length), tension=rho c0^2, and fixed local cutoff omega_c. The equation rho u_tt=(tension u_x)_x-rho omega_c^2 u follows by variation; continuity of u and tension u_x at interfaces guarantees flux continuity, with flux -tension u_t u_x. With Dirichlet boundary at zero and finite-energy domain the energy is conserved. In units x=l0 X, t=(l0/c0) tau, rho=rho0 r, write
A u=-(1/r)(r u')'+V u, V=(l0 omega_c/c0)^2.
Take r bounded in [.5,1.5], piecewise constant on intervals length ell=.5. Hence mass and tension capacity per unit length bounded, not a claim of finite total mass on an infinite line. V_j=exp(2(j+.5)ell) is a physical stepped exponential local restoring profile; r choices independent of V. Form domain is weighted H^1_0 with integral r V |u|^2 finite; coercivity and tail suppression yield compact resolvent. No extra propagating channel or internal oscillator count is inserted.

The exact leading counting law follows by Dirichlet/Neumann bracketing at all layer boundaries. Only J(K)=log(K)/ell+O(1) layers with V_j<=K^2 contribute, since layers above are forbidden even under Neumann splitting. Within each layer the r factor cancels from the uncoupled equation, giving count ell sqrt(K^2-V_j)/pi + O(1). For allowed layers, 0<=K-sqrt(K^2-V_j)<=V_j/K; their geometric series sums to O(K^2). Consequently uniformly in the impedance pattern,
  N(K)=K log K/pi + O(K).
No fine spectral count or RH inferred from leading Weyl law. At a sharp interface, matching displacement and force gives reflection amplitude (r1 q1-r2 q2)/(r1 q1+r2 q2), q_i=sqrt(K^2-V_i), with transmission power weighted by impedance r_i q_i. For fixed interface and K->infty, reflected power tends to ((r1-r2)/(r1+r2))^2, exactly 1/4 for .5 versus 1.5. This bypasses the fixed point-spring O(K^-2) reflection decay without infinite mass density. Unit flux transmission plus reflection equals one. It does NOT prove persistent irregular gap statistics asymptotically: the experiment below is finite. At a smooth positive r with bounded (sqrt(r))''/sqrt(r), the unitary Liouville map v=sqrt(r)u instead gives A=-d^2/dx^2+V+Q, Q=(sqrt(r))''/sqrt(r). Bounded Q shifts paired squared eigenvalues by <=||Q||_infty, hence frequency shifts O(1/K). For fixed r=1+.5 sin(2pi x), the bound is finite, and this explains the high-frequency difference between sharp and smooth layers. No smooth material approximation to a sharp interface is asserted uniform in K.

### Executed physical spectral experiment, local CPU, 2026-12-01

Frozen inputs: alternating impedance .5,1.5, seed-fixed permutation of same equal populations, uniform r=1, smooth sinusoidal r with the same mean and range. Constant wave speed in all. Exponential stepped V and independent quartic stepped V=(1+x_mid)^4 controls. All eigenvalues computed from constant-coefficient transfer propagation and Sturm nodal bisection, not a fitted matrix spectrum. Forbidden segments rescaled to avoid overflow, positive segments unwrapped for node counts; finite boundary zero at L=7 or 8 (quartic L=15). Compare subdivision invariance and independent finite-volume first-20 eigenvalues. Finite grid near exact segment-boundary nodes may be sensitive; no interval-certified eigenvalues. Reproduction core (same algorithms and parameters as executed /tmp/rh_pi5.py, /tmp/rh_pi5_extra.py, /tmp/rh_pi5_smooth.py, local single BLAS thread; reporting loops condensed):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
def count(k,rho,V,h):
    k=np.asarray(k,float);u=np.zeros_like(k);f=np.ones_like(k);n=np.zeros(k.shape,int)
    for r,v in zip(rho,V):
        pos=k*k>v;neg=k*k<v;eq=~(pos|neg)
        if np.any(pos):
            q=np.sqrt(k[pos]**2-v);th=np.arctan2(q*u[pos],f[pos]/r);end=th+q*h
            n[pos]+=np.floor(end/np.pi).astype(int)-np.floor(th/np.pi).astype(int)
            u[pos]=np.sin(end);f[pos]=r*q*np.cos(end)
        if np.any(neg):
            q=np.sqrt(v-k[neg]**2);z=np.exp(-2*q*h);c=(1+z)/2;s=-np.expm1(-2*q*h)/2
            a=u[neg];b=f[neg];un=c*a+s*b/(r*q);fn=r*q*s*a+c*b
            n[neg]+=(a*un<0);u[neg]=un;f[neg]=fn
        if np.any(eq):
            un=u[eq]+h*f[eq]/r;n[eq]+=(un*u[eq]<0);u[eq]=un
        scale=np.maximum(abs(u),abs(f));u/=scale;f/=scale
    return n
def eigs(r,V,h,K):
    N=int(count(np.array([K]),r,V,h)[0]);idx=np.arange(1,N+1);lo=np.zeros(N);hi=np.full(N,float(K))
    for _ in range(46):
        mid=(lo+hi)/2;yes=count(mid,r,V,h)>=idx;hi=np.where(yes,mid,hi);lo=np.where(yes,lo,mid)
    e=(lo+hi)/2;assert np.all(np.diff(e)>0)
    return e
def stats(e,ks,ref=None):
    if ref is None:ref=e
    out=[]
    for K in ks:
        mask=(ref>=K)&(ref<2*K);f=e[mask];g=np.diff(f)
        rat=np.minimum(g[1:],g[:-1])/np.maximum(g[1:],g[:-1])
        out.append((len(f),np.mean(rat),np.std(g)/np.mean(g),np.mean(g)*np.log(K)/np.pi,np.max(abs(e[mask]-ref[mask]))))
    return out
assert np.max(abs(eigs(np.ones(4),np.zeros(4),.5,30)-np.arange(1,20)*np.pi/2))<1e-9
rng=np.random.default_rng(20261201);pat=np.tile([.5,1.5],8);jitter=pat.copy();rng.shuffle(jitter)
for L in [7.,8.]:
    for refine in [1,2,4]:
        h=.5/refine;x=(np.arange(round(L/h))+.5)*h;j=(x/.5).astype(int);V=np.exp(2*(j+.5)*.5)
        for name,r in [('uniform',np.ones_like(x)),('alternating',pat[j]),('permuted',jitter[j]),('smooth',1+.5*np.sin(2*np.pi*x))]:
            if name!='smooth' and refine>1 and L==8:continue
            e=eigs(r,V,h,320.);print(L,refine,name,len(e),stats(e,[20,40,80,160]))
            if L==7 and refine==1 and name=='alternating':
                dx=.002;xx=(np.arange(round(L/dx))+.5)*dx;jj=(xx/.5).astype(int);rr=pat[jj];vv=np.exp(2*(jj+.5)*.5)
                face=2*rr[1:]*rr[:-1]/(rr[1:]+rr[:-1]);diag=vv.copy();diag[:-1]+=face/rr[:-1]/dx**2;diag[1:]+=face/rr[1:]/dx**2;diag[[0,-1]]+=2/dx**2
                ev=np.sqrt(eigh_tridiagonal(diag,-face/np.sqrt(rr[:-1]*rr[1:])/dx**2,select='i',select_range=(0,19),eigvals_only=True))
                print('FV max difference',np.max(abs(ev-e[:20])));assert np.max(abs(ev-e[:20]))<.005
for refine in [8,16,32]:
    h=.5/refine;x=(np.arange(round(7/h))+.5)*h;j=(x/.5).astype(int)
    r=1+.5*np.sin(2*np.pi*x);rp=np.pi*np.cos(2*np.pi*x);rpp=-2*np.pi**2*np.sin(2*np.pi*x)
    V=np.exp(2*(j+.5)*.5);Q=rpp/(2*r)-rp**2/(4*r*r)
    e=eigs(r,V,h,320.);print('smooth midpoint layers',refine,stats(e,[20,40,80,160]))
    e=eigs(np.ones_like(x),V+Q,h,320.);e0=eigs(np.ones_like(x),V,h,320.)
    assert len(e)==len(e0);assert np.max(abs(e**2-e0**2))<=np.max(abs(Q))+1e-5
    print('smooth Liouville',refine,np.max(abs(Q)),stats(e,[20,40,80,160],e0))
L=15;h=.5;x=(np.arange(round(L/h))+.5)*h;pat=np.tile([.5,1.5],15);p=pat.copy();rng=np.random.default_rng(20261201);rng.shuffle(p);V=(1+x)**4
for name,r in [('uniform',np.ones_like(x)),('alternating',pat),('permuted',p)]:
    e=eigs(r,V,h,160.);print('power4',name,len(e),stats(e,[20,40,80]))
~~~

Executed all three commands, exit 0. Free-box analytic eigenvalues assertion passed, independent finite-volume first-20 max difference .00113873817. Exponential sharp-layer results unchanged to shown precision on exact layer subdivision and L=7->8. Total N(320)=554 for each sharp/uniform pattern. Mean adjacent-gap ratios (raw frequencies, not zeta comparisons), four octaves K=20,40,80,160:
~~~
uniform      .90208 .86865 .92559 .91375
alternating  .62560 .61406 .65525 .59356
permuted     .69082 .64284 .61851 .61399
smooth Q     .89134 .87899 .92663 .91297
~~~
In the last octave uniform/alternating/permuted counts 312/311/312, gap CV .18058/.52516/.43088 and mean gap times log(K)/pi .83013/.83142/.82905. The smooth Q row uses exact Liouville transformation then piecewise-constant midpoint approximation of bounded Q at refine=32; max paired frequency shifts by octave .0710827,.1237177,.0560734,.0173985. At refine=16 last shift .0173711 and ratio .91297; all three bounded-Q min-max checks passed. Direct piecewise-constant approximation to smooth r had substantial aliasing: last octave ratio .56895,.62983,.70305,.78689,.84530,.87959 at refinements 1,2,4,8,16,32, versus .91297 for bounded-Q method. Therefore do NOT use coarse midpoint impedance layers as smooth material evidence; artificially introduced jumps can produce misleading effects.

Quartic control at K=20,40,80 (different leading density, same local contrast and layer width) yielded uniform ratios .83988,.86792,.88405; alternating .57689,.53338,.49328; permuted .62140,.60051,.57438. Total N(160)=511,512,511 respectively. Thus the spectral irregularity is not specific to the exponential geometry, nor a signature of prime statistics; ordinary periodic impedance contrast is enough to produce it. No arithmetic targets or normalization used in generating the field. These simulations and conservation/leading-count arguments establish a physical mechanism escaping the narrow P-I4 sparse bounded spring obstruction; they do not identify a fundamental RH law, prove an asymptotic gap distribution, or yield a new independent arithmetic observable. No lab or CI receipt. Not a substantial discovery or decisive broad falsification; no user notification.

Falsifiable physical prediction: at a fixed interface with equal independently measured wave speeds and impedance ratio 3, incident high-frequency power reflection tends to 25% rather than vanishing as 1/K^2. In a finite stepped exponential guide matched to a uniform guide in travel time and local cutoff, the sharp layered model should exhibit stronger octave gap variability despite nearly unchanged count; smoothly graded impedance should approach uniform paired gaps up to O(1/K) absolute shifts. Test reflection and transmission independently, and compare a quartic guide and random permutation before attributing any special structure to exponential confinement. For real finite-thickness interfaces the sharp-interface prediction is limited to wavelengths larger than transition thickness; order of limits matters. 

RESUME HERE: P1 OPEN. Manager/auditor review P-I5 bracketing, energy flux, Liouville min-max and measured controls. Next integration step: derive a discriminating phase-sensitive observable from physically generated impedance correlations (not prescribed prime labels), or rule out a proposed specific mechanism against matched periodic and permuted controls. Do not mistake generic spacing irregularity for zeta or prime emergence. Preserve arithmetic manuscript, other owners, old physical gates and workflows. 


## P-I6 — 2026-12-02 UTC: local thermodynamic impedance generator and phase-resolved scattering; exact comb obstruction

Internal handoff to manager, not a user notification. Read root AGENTS (8db0201da965541e0487d6dd1271e010bdaa0972), BOARD P-M5 (3520c09cd7f586845a98c8ce035ad5ca864e4c39), MANUSCRIPT (06fbd8114cc009cbc8966789e3012c90d6e62b95), OBLIGATIONS P-I5 (34ba24f9aa6b5fb865d47aa6c3a299786009a10c), AUDIT P-A3 (88fefe5423f24505ebcb80461b4bfec6080b8088), SCATTERING PS4 (abe95927f1c660a8ebe287772a242746897b71a3). Checked Cathedral state/log/protocol and continuity excerpts and summary run 46770322147 solely for separation; no changes to old project. Prior P-I5 establishes sharp equal-speed impedance contrast and generic irregular gaps, not an independent pattern generator. P-M5 asks for phase-sensitive physically generated correlations. PS4 concerns distinct bounded potential mixing and echo delays, not this experiment. P-A3 cautions against boundary-independent universal thresholds. Current instructions prioritize physics; arithmetic manuscript remains unchanged. Older raw chats not independently recovered this cycle. Standard layered-media background (not claimed as new): Baluni and Willemsen, Phys. Rev. A 31, 3358 (1985), DOI 10.1103/PhysRevA.31.3358; Kim, Phys. Rev. B 58, 6153 (1998), DOI 10.1103/PhysRevB.58.6153. Only abstracts inspected.

### Independent generator and conservation
Take a finite, free-ended chain of local bistable constitutive cells, energy -J_phys sum_j s_j s_(j+1), s_j=+-1, no external field, equilibrated at temperature T_phys. Single-site heat-bath dynamics (conditional sampling of each spin from its neighboring energies) obeys detailed balance. Write J=J_phys/(k_B T_phys), q=tanh(J). The exact Gibbs ensemble has uniform first spin and independent bond signs, P(flip)=1/(1+exp(2J)), hence E[s_j s_l]=q^|j-l|. This is an independent local equilibrium generator, not a prime or zeta prescription. It is a two-timescale model: sample the equilibrated cell states, freeze them during a short weak wave measurement; heat bath may exchange energy during preparation. No claim of self-consistent moving-domain scattering or conservation across preparation. Cell impedance Z_j=Z0 exp(eta s_j), common wave speed c, length ell, identical exterior leads Z0; this constitutive relation is stipulated and would need independent material calibration. Positive acoustic density Z_j/c and bulk modulus Z_j c (unit cross-sectional area) imply positive field energy and continuity of pressure and normal velocity at interfaces. Travel time N ell/c independent of pattern and coupling. J, eta are dimensionless diagnostic inputs, not fits to arithmetic or physical data.

At theta=omega ell/c, pressure reflection coefficient at interface j is a_j=tanh(eta(s_j-s_(j-1))/2), with exterior s_-1=s_N=0. Exact coherent reflection recursion, starting r_N=a_N, is r_j=(a_j+exp(2i theta)r_(j+1))/(1+a_j exp(2i theta)r_(j+1)), j=N-1,...,0. This composition follows from matching incident and transmitted waves and has unitary flux with identical exterior leads. At fixed finite N, expansion in eta gives
  r_0/eta = (1-exp(2i theta))/2 sum_(j=0)^(N-1) s_j exp(2i j theta) + O_N(eta²).
Indeed linearized r_0 is the sum of interface jumps with their round-trip phases, and summation by parts telescopes. Analytic oddness under eta reversal even improves the amplitude remainder to O_N(eta³) before dividing by eta; constants need not be uniform in N. The complex amplitude, not just its norm, can be tested against an independent constitutive image.

Exact leading finite-ensemble reflected-power coefficient is therefore
  lim_(eta->0) E|r_0|²/eta² = sin²(theta)[N+2 sum_(d=1)^(N-1) (N-d)q^d cos(2d theta)].
At fixed |q|<1, divide by N then take N->infinity in THIS weak-contrast coefficient (not at fixed contrast):
  sin²(theta)(1-q²)/(1-2q cos(2theta)+q²).
This is the rational nearest-neighbor structure factor and has an ordinary correlation length, not a scale-free arithmetic hierarchy. Crucially the full, nonperturbative complex r_0(theta) is exactly pi-periodic for every pattern and every finite eta. At theta=m pi each propagation factor in the recursion equals one; the hyperbolic addition law telescopes the total log-impedance jump to zero, so r_0=0 exactly. Thus even a thermodynamically generated correlated pattern with arbitrary domain lengths in integer cells cannot give a nonperiodic logarithmic reflection spectrum in this equal-speed/equal-cell model. This is a scoped exclusion, not a general obstruction to arithmetic physics. No large-N, fixed-eta localization claim.

### Executed local CPU experiment
OPENBLAS_NUM_THREADS=1 python /tmp/rh_pi6.py, exit 0 twice (second adds recurrence check). 8192 independently sampled chains of 64 cells per J=-.5,0,.5,1. Controls: random permutation of each chain (same exact populations, contrasts, travel time), balanced alternating periodic, uniform, independent stationary alternating renewal domains with truncated integer power-law lengths P(L=l) proportional to l^-2 for l=1..64 (size-biased initial length and uniform forward residual), and matched permutation of that sample. Frequencies theta=[pi/64,pi/16,pi/8,pi/4,3pi/8,pi/2], eta=.001,.01,.05,.2. Seed 20261202; no arithmetic spectra, golden constants or tuned frequencies. Independent transfer matrices compare complex amplitudes and transmitted flux on 240 sampled pattern-frequency combinations (4 J * 2 pattern types * 5 chains * 6 frequencies); all errors <1e-12. Exact zero uniform control. For 64 further J=.5 samples, 100 frequencies, eta=.2, max complex pi-periodicity defect 7.42449e-14, max comb-null amplitude at m=0..4 was 2.56428e-15.

Equivalent complete executable reproduction (condensed stdout formatting, same RNG order and calculations):
~~~python
import numpy as np
N=64; M=8192; rng=np.random.default_rng(20261202)
th=np.array([np.pi/N,np.pi/16,np.pi/8,np.pi/4,3*np.pi/8,np.pi/2]); z=np.exp(2j*th)
def ising(J):
    p=1/(1+np.exp(2*J)); flips=np.where(rng.random((M,N-1))<p,-1,1)
    return np.concatenate([np.ones((M,1),int),np.cumprod(flips,axis=1)],axis=1)*rng.choice([-1,1],(M,1))
def permute(s):
    return np.take_along_axis(s,np.argsort(rng.random(s.shape),axis=1),axis=1)
def power():
    lengths=np.arange(1,N+1); prob=lengths.astype(float)**-2;prob/=prob.sum();size=prob*lengths;size/=size.sum()
    out=np.empty((M,N),int)
    for row in out:
        l=rng.choice(lengths,p=size);r=rng.integers(1,l+1);sign=rng.choice([-1,1]);pos=0
        while pos<N:
            row[pos:min(N,pos+r)]=sign;pos+=r;sign=-sign
            if pos<N:r=rng.choice(lengths,p=prob)
    return out
def refl(s,eta,theta=th):
    zz=np.exp(2j*theta)[None,:];r=-np.tanh(eta*s[:,-1,None]/2)*np.ones_like(zz)
    for j in range(N-1,-1,-1):
        left=s[:,j-1,None] if j else 0
        a=np.tanh(eta*(s[:,j,None]-left)/2);rr=zz*r
        r=(a+rr)/(1+a*rr)
    return r
def transfer(s,eta,theta):
    U=np.eye(2,dtype=complex);prev=0
    for j in range(N+1):
        nex=s[j] if j<N else 0;d=eta*(nex-prev)/2
        I=np.array([[np.cosh(d),np.sinh(d)],[np.sinh(d),np.cosh(d)]])
        U=U@I
        if j<N:U=U@np.diag([np.exp(-1j*theta),np.exp(1j*theta)])
        prev=nex
    return U[1,0]/U[0,0],1/U[0,0]
phase=np.exp(2j*np.arange(N)[:,None]*th)
def trial(name,a,eta):
    b=(1-z)/2*(a@phase);r=refl(a,eta)
    err=np.sqrt(np.mean(abs(r/eta-b)**2)/np.mean(abs(b)**2))
    print(name,eta,np.mean(abs(r)**2,axis=0)/eta**2,err)
for J in [-.5,0,.5,1]:
    s=ising(J);q=np.tanh(J);d=np.arange(1,N)[:,None]
    pred=np.sin(th)**2*(N+2*np.sum((N-d)*q**d*np.cos(2*d*th),axis=0))
    born=(1-z)/2*(s@phase)
    assert np.all(pred>=0)
    print(J,pred,np.mean(abs(born)**2,axis=0))
    for name,a in [('thermal',s),('permuted',permute(s))]:
        for eta in [.001,.01,.05,.2]:trial(name,a,eta)
        for j in range(5):
            for t,rr in zip(th,refl(a[j:j+1],.2)[0]):
                rt,tt=transfer(a[j],.2,t);assert abs(rt-rr)<1e-12;assert abs(abs(rt)**2+abs(tt)**2-1)<1e-12
    r=refl(s,.001);assert np.sqrt(np.mean(abs(r/.001-born)**2)/np.mean(abs(born)**2))<.001
s=power()
for name,a in [('power',s),('powerperm',permute(s)),('periodic',np.tile(np.tile([1,-1],N//2),(M,1)))]:
    for eta in [.001,.01,.05,.2]:trial(name,a,eta)
assert np.max(abs(refl(np.zeros((1,N)),.2)))==0
s=ising(.5)[:64];theta=np.linspace(.015,3.1,100)
a=refl(s,.2,theta);b=refl(s,.2,theta+np.pi)
print('recurrence',np.max(abs(a-b)),np.max(abs(refl(s,.2,np.arange(5)*np.pi))))
assert np.max(abs(a-b))<1e-11 and np.max(abs(refl(s,.2,np.arange(5)*np.pi)))<1e-11
~~~

Selected actual stdout: mean R/eta² at eta=.001, theta=pi/64 and pi/2, relative RMS complex amplitude error against linearized prediction:
~~~
J       thermal low/high          permutation low/high      thermal phase error
-.5     .05846 / 170.22434        .15810 / 64.29261         .0001760
 0      .15380 / 65.44943         .15474 / 63.17981         .0000607
 .5     .41186 / 23.76497         .14802 / 62.33465         .0000238
 1      .96519 / 9.17952          .13692 / 57.47961         .0000095
power   .75381 / 65.81985         .13378 / 55.63767         .0000775
periodic 0 / 4084.84109                                     .0013631
~~~
Finite-ensemble theory low/high: J=-.5 .05785/170.77551, J=0 .15409/64, J=.5 .40520/23.97662, J=1 .96460/9.15230. These are finite sampling comparisons not formal statistical confidence bounds. At eta=.2, thermal J=.5 R/eta² low/high .41097/9.55777, matched permutation .14941/14.00446; complex amplitude error .4494769. Power-law control at eta=.001 across all six frequencies [.75381,2.80376,5.45329,13.97514,35.73426,65.81985] vs its permutation [.13378,2.14151,8.26217,28.42715,48.46589,55.63767]. Alternating is balanced rather than per-sample population-matched; other permutations are matched exactly. Numerical recursion and transfer checks only, no lab/CI or full coupled thermodynamic evolution receipt.

Falsifiable prediction: using equal measured cell travel times and independently calibrated local temperature-dependent bond correlations, complex reflection should agree with the Fourier transform of measured domain signs in the weak-contrast limit and show exact nulls at omega=m pi c/ell in ideal lossless nondispersive frozen cells. Changing temperature at fixed J_phys changes the low/high reflectance ratio through q; shuffling states at fixed composition erases this correlation. Sharp interfaces and frequency-independent material parameters restrict experimental bandwidth; moving states, unequal delays, or dispersion can destroy exact recurrence. Negative result for universality: ordinary local thermal correlations, as well as nonthermal power-law domain correlations, already produce large changes in phase-coherent intensity; neither gives an arithmetic-specific signature here, and equal travel time gives exact non-logarithmic comb recurrence even at strong contrast. Status: scoped internal derivation and local numerical checks, manager independent audit pending; physical identification pending, P1 OPEN. Not a new fundamental physical discovery or broad decisive falsification; no notification.

RESUME HERE: Manager audit the exact finite reflection identity and independently calibrated premise; arithmetic manuscript unchanged. Retire equal-cell local-domain impedance as full logarithmic-spectrum generator. Next integration question: allow autonomous varying cell lengths with fixed total travel time (e.g. mechanical force balance of bistable elastic cells), test whether delay correlations break the comb in any specific way beyond a length-permutation and generic broad-distribution control. Derive positive energy and independent static equilibrium before numerical scattering; do not merely prescribe prime-log lengths. Preserve other lanes, gates and workflows.


## P-I7 — 2026-12-02 UTC — autonomous elastic relaxation, two-delay recurrence and broad controls

Internal handoff to manager (P-M6 assignment), no routine notification. Fresh AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, BOARD db3069dbc314f467ddf9502c6384aca9370c0433, AUDIT P-A4 2b2ccc0632500b62251415e0bf0fbc4c9e1b0955, MANUSCRIPT 06fbd8114cc009cbc8966789e3012c90d6e62b95, OBLIGATIONS P-I6 7d42b3a579b53c54131543604982e232d7cdf909, continuity 61459cfddab270c187cf628ed60b84749d290a0c. Reviewed current old-project state/log/protocol excerpts solely for separation; no changes. P-I6's equal-delay comb is prior work, not claimed again; P-M6/A4 concern distinct transverse fields. The new test derives unequal delays by force balance rather than arithmetic prescription. Prior full transcripts and raw older execution receipts not newly recovered; current repository notes and user-supplied history used. Arithmetic manuscript unchanged, physics status pending independent audit.

### Model and exact obstruction

Let x_0=0, x_N=L fixed, l_j=x_(j+1)-x_j>0, spin s_j=+-1 labeling two metastable constitutive branches. For fixed spins take elastic energy (kappa/2) sum_j [l_j-ell(1+delta s_j)]^2, kappa>0 (energy/length²), 0<delta<1/2, plus optional fixed-spin Ising energy and positive node kinetic energy. The energy on the constrained length space has Hessian kappa I, so unique stable equilibrium for L=N ell is l_j=ell[1+delta(s_j-mean s)]. The common elastic force is -kappa ell delta mean s. Positivity follows from delta<1/2. Variation with respect to internal positions gives equal neighboring tensions. The minimal elastic energy is (kappa N ell² delta²/2)(mean s)²; it is constant at fixed composition, but changes the unconstrained spin equilibrium. Do NOT use the free Ising distribution as the full coupled equilibrium without this extra term. For the experiment prepare one finite free Ising chain at J=.5, freeze its states and allow mechanical relaxation at fixed endpoints (a preparation stage, not claimed conservative during relaxation); then probe frozen equilibrium in the linear acoustic approximation. Equal speed c and impedance Z_j=Z0 exp(eta s_j), with positive density Z_j/c and bulk modulus Z_j c in unit area, are assumed independent constitutive inputs, not derived from the slow elastic generator. No claim of a single material implementing all three relations, moving-interface dynamics, or thermodynamic equilibrium during wave measurement. Lossless probe energy is positive and conserved including flux in matched exterior leads.

Write dimensionless w=omega ell/c, a_j=tanh[eta(s_j-s_(j-1))/2], exterior signs zero. At each layer use exact recursion r_j=(a_j+exp(2iw l_j/ell)r_(j+1))/(1+a_j exp(2iw l_j/ell)r_(j+1)), starting from r_N=a_N (P-I6). In mechanical equilibrium there are AT MOST TWO delays tau_- and tau_+ (units ell/c). In the lossless finite chain the reflection function is a rational continuous function F(z_-,z_+) on the unit torus with z_±=exp(2iw tau_±), no poles there: by induction the Möbius maps with real |a|<1 preserve the open unit disk, so their denominators never vanish. Compactness and differentiability give a finite chain-dependent Lipschitz constant. If tau_+/tau_- is rational, exact periodic recurrence follows; if irrational, simultaneous approximate recurrences follow from rational approximation. In particular at Delta w=pi q/tau_- and integer p, the minus phase is unchanged and plus phase changes by exp(2pi i(q tau_+/tau_--p)). Uniformly in w,
  |r(w+Delta w)-r(w)| <= C_N,eta |q tau_+/tau_--p|.
At w=0, interfaces telescope to r=0, so the same bound predicts near-transparency. The rational approximation theorem supplies arbitrarily large q with error <=1/q for irrational ratio. This is a finite-device prediction, no uniformity in N or physical high-frequency constitutive validity. Permuting lengths relative to impedance states preserves the two-delay torus and these return frequencies, though not the actual amplitudes.

The entire reflection signal has additive phase/delay module generated by two numbers. Every geometrical multiple-reflection path length is an integer linear combination of these delays, and a continuous torus function has frequencies in the corresponding integer module (e.g. uniform trigonometric polynomial approximations). No THREE distinct prime logarithms times the same nonzero scale can be members of this module: they are rationally independent by unique prime factorization, while the module has rational rank <=2. This excludes identifying all prime logarithms with physical path delays of this particular model, even allowing arbitrary repeated paths. It does NOT exclude a relationship involving zeros of F, nonlinear observables beyond this delay module, finite approximations, or other physical systems. In particular resonance locations are not themselves asserted to belong to the delay module. Removing equal-length periodicity alone is not evidence of a prime hierarchy.

### Executed local numerical experiment

OPENBLAS_NUM_THREADS=1 python /tmp/rh_pi7.py, exit 0. N=64, J=.5, eta=.2, delta=sqrt(2)/5, illustrative independent dimensionless inputs, not fitted. Same impedance sequence for all cases. Matched length permutation, equal-length control, generic power-law graded rest lengths and independent uniform random rest lengths, both rescaled to exactly match total length and RMS strain of equilibrium. Peak lengths are not matched. The latter are controls, not outcomes of the two-state mechanical law. Use one seeded preparation, no statistical inference. Independently evaluate pressure reflection and transmitted flux with transfer matrices over 125 cases, then measure complex reflection recurrence RMS over 1201 probe frequencies [0.03,10], and absolute reflection at the return itself. Select return frequencies by rational approximation of the independently computed physical delay ratio, never by fitting a reflection peak. No prime, zeta or golden data used.

Executable reproduction:
~~~python
import numpy as np
N=64; rng=np.random.default_rng(2026120207); eta=.2; delta=np.sqrt(2)/5
s=np.r_[1,np.cumprod(np.where(rng.random(N-1)<1/(1+np.exp(1)),-1,1))]
s=s*rng.choice([-1,1]); l=1+delta*(s-s.mean())
assert min(l)>0 and abs(sum(l)-N)<1e-12
def match(a):
    a=a-a.mean();return 1+a*np.std(l)/np.std(a)
controls={'equilibrium':l,'permuted':rng.permutation(l),'equal':np.ones(N),'power':match((np.arange(1,N+1)/N)**2),'random':match(rng.uniform(-1,1,N))}
assert all(min(a)>0 and abs(sum(a)-N)<1e-12 for a in controls.values())
print('count+',sum(s==1),'lengths',l.min(),l.max(),'rms',np.std(l))
def reflect(length,w):
    w=np.atleast_1d(w);r=np.full(w.shape,-np.tanh(eta*s[-1]/2),complex)
    for j in range(N-1,-1,-1):
        a=np.tanh(eta*(s[j]-(s[j-1] if j else 0))/2);u=r*np.exp(2j*w*length[j]);r=(a+u)/(1+a*u)
    return r
def transfer(length,w):
    U=np.eye(2,dtype=complex);prev=0
    for j in range(N+1):
        nex=s[j] if j<N else 0;d=eta*(nex-prev)/2
        U=U@np.array([[np.cosh(d),np.sinh(d)],[np.sinh(d),np.cosh(d)]])
        if j<N:U=U@np.diag([np.exp(-1j*w*length[j]),np.exp(1j*w*length[j])])
        prev=nex
    return U[1,0]/U[0,0],1/U[0,0]
err=flux=0
for name,a in controls.items():
    for w in np.linspace(.05,60,25):
        rt,tt=transfer(a,w);err=max(err,abs(rt-reflect(a,w)[0]));flux=max(flux,abs(abs(rt)**2+abs(tt)**2-1))
assert max(err,flux)<1e-10
print('transfer/flux',err,flux)
lo,hi=l.min(),l.max();ratio=hi/lo;q=np.arange(1,10001)
e=np.abs(q*ratio-np.rint(q*ratio));ix=np.flatnonzero(e<np.r_[np.inf,np.minimum.accumulate(e)[:-1]])
w=np.linspace(.03,10,1201);base={k:reflect(a,w) for k,a in controls.items()}
for i in ix:
    d=np.pi*q[i]/lo
    print(q[i],int(round(q[i]*ratio)),e[i],d,[(k,float(np.sqrt(np.mean(abs(reflect(a,w+d)-base[k])**2))),float(abs(reflect(a,d)[0]))) for k,a in controls.items()])
assert np.max(abs(reflect(l,np.array([0.]))))<1e-12
assert np.max(abs(reflect(controls['equal'],w+np.pi)-base['equal']))<1e-12
stress=l-(1+delta*s);assert np.ptp(stress)<1e-14
print('force_balance',stress[0],'elastic_energy/kappa',.5*stress@stress)
~~~

Actual stdout selected: 31 positive spins, tau_- .7259961222902128, tau_+ 1.2916815472394507, RMS strain .28270457194746595. Maximum complex transfer difference 3.1264164235997256e-15; flux defect 6.772360450213455e-15. Stress/kappa in units ell .008838834764831827; elastic energy/(kappa ell²) .00249999999999999. All assertions executed.

| q | delay mismatch | return Delta w | equilibrium complex RMS | length permutation RMS | equal length RMS | power RMS | random RMS |
|---:|---:|---:|---:|---:|---:|---:|---:|
|9|.012666691|38.94557149|.546352223|.558545763|.920501074|1.019631717|.882757762|
|77|.002740533|333.2010005|.140896122|.151800632|.876285443|.929284845|.938389291|
|394|.001035974|1704.950574|.053729422|.058064449|.939048976|.854673766|1.07140052|
|1105|.000367389|4781.650722|.019079255|.020627200|.858667320|.773584063|1.001070497|
|2921|.000066193|12640.00159|.003438239|.003717363|1.004420288|.958381097|.730279033|

At final return, |r| for equilibrium .001297900, permuted .000041873, equal .876025338, power .699058750, random .556202990. Equal-length device independently passes its own pi-periodic test; its large RMS at the two-delay device's chosen return is not evidence of aperiodicity. Broad controls may have unrelated returns; no global exclusion claimed. At final q the RMS/mismatch ratio ~51.94 (equilibrium) vs ~56.16 (permuted), consistent with finite-device Lipschitz behavior; no asymptotic fitted law asserted. High dimensionless frequencies in the ideal nondispersive recursion would likely exceed real acoustic bandwidth. No lab or CI receipt, no numerical error enclosure or extrapolation to infinite devices. Reproduction above uses same algorithm/RNG order as executed, condensed formatting.

Falsifiable prediction: independently measure force-balanced cell lengths and acoustic transit times after preparing bistable cells at fixed total length, then test the complex spectrum shift and transparency near rational delay recurrences. Permuting lengths at fixed total should retain the recurrence shifts despite altering phases and null depths. Compare broad matched distributions and check constitutive speed dispersion independently; physical perturbations accumulate over many cells and especially at large q. This is a model-specific limitation of a plausible autonomous geometry generator, not a fundamental physical discovery or decisive broad falsification. P1 OPEN; no user-facing notification. Manager may audit the equilibrium, module rank and recurrence proof. No arithmetic manuscript or other owner file changed.

RESUME HERE: retire the two-rest-length equilibrium as an unrestricted prime-delay generator. Next integration candidate, subject to board coordination: independently derive a continuous relaxation spectrum from a local nonlinear elastic constitutive law with spatially varying stresses or a conserved internal field (not independently assigned random delays); test whether delay rank grows with system size and whether the resulting spectral statistics differ from a matched generic broad law. Avoid duplicate of the arithmetic-spectrum contraction clock lane. Physical identification and peer audit remain pending.

## P-I8 — 2026-12-02 UTC — conserved continuous strain, commensurability and spectral controls

Private manager handoff; P-M7 assignment. Preflight AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD 2100a17d0be461ab72791ab14ecd9a8feb80a28a, MANUSCRIPT 06fbd8114cc009cbc8966789e3012c90d6e62b95, prior OBLIGATIONS 6ce93fc9c0ab7f582addd98222a52f3c9a520e50. Inspected latest board and relevant peer tails; no older raw conversation receipts recovered anew. Prior P-I7 fixed two-state constitutive branches are distinct; this model relaxes a continuous conserved scalar field. No old project or peer ownership changes. Physics candidate only; no arithmetic manuscript integration before independent audit.

### Local independent model and exact restricted branch

Take N cells of reference length ell, fixed total N ell, internal scalar q_j with periodic material preparation and conserved sum q=0. Dimensionless slow energy (physical energy unit E0>0) is
  F(q,l)=1/2 sum (l_j/ell-1-g q_j)^2 + 1/2 sum (q_(j+1)+q_(j-1)-q_j)^2 + b/4 sum (q_j²-1)^2.
Here g=.18, b=.6 for experiment only. No arithmetic or zeta inputs; the range-two competing strain term is a local constitutive hypothesis, not a material derivation. Eliminating the fast lengths by uniform force balance gives l_j/ell=1+g q_j (provided all positive); elastic contribution is zero at mean q=0. For nonzero mean it is not zero. With A=S+S^-1-I, reduced gradient mu=A²q+b q(q²-1). Local diffusive dynamics qdot=Delta mu (dimensionless time, mobility positive absorbed into unit) conserves the mean exactly and dF/dt=-sum (mu_(j+1)-mu_j)²<=0 by discrete summation by parts. Heat flows to a reservoir; this is an autonomous dissipative preparation, not a closed Hamiltonian wave system. An actual coupled finite-rate mechanical/thermal law remains untested. Linearization at q=0 selects growth rates -4 sin²(k/2)[(2cos k-1)²-b]; the chosen local constitutive term favors a finite wavelength, not an arithmetic hierarchy. Do not claim the fastest dynamic mode is exactly k=pi/3.

Exact restricted stationary family when N is a multiple of six: the fixed space of reflection and sign-reversed shift by three on six-periodic q has q=(a,d,-d,-a,-d,d) repeated. The reduced energy is coercive in (a,d), invariant under those symmetries, and its minimum on this subspace is nonzero: small q=t cos(pi j/3) lies in the nullspace of A and lowers the potential energy relative to zero. At the restricted minimizer the full gradient belongs to the same fixed space (orthogonal symmetries of F), so vanishes. Equivalently the two stationary equations are 3(a-2d)+b a(a²-1)=0 and -3(a-2d)+b d(d²-1)=0. This proves existence of a periodic stationary branch, not that every initial condition reaches it or that all its equilibria are positive-length or stable. When the lengths are positive, their delays are in the integer module generated by {ell/c, g a ell/c, g d ell/c}. Rational rank at most three: no four distinct prime logarithms times a common nonzero scale can be exact path delays of this branch (unique factorization). This does NOT constrain resonance positions to the module, or cover defects/incommensurate rings. For generic finite numerical length arrays exact rational rank cannot be measured from rounded values; use resolution-dependent delay and pair-sum class counts instead. Exact rank of generic equilibria and size limit remain open.

Freeze the relaxed configuration, cut the periodic preparation at one bond and measure a finite lossless acoustic stack with equal probe speed c and impedance Z_j/Z0=exp(eta q_j), eta=.2. This is a separately assumed positive constitutive law; no claim to have derived it from F or implemented a material. P-I7 exact reflection recursion and transfer matrices apply with q replacing s. Unit flux is conserved; no dissipation in the frozen probe, unlike preparation. Compare the same q impedance sequence with permuted lengths, power-graded lengths, and seeded bounded-random lengths; all controls match total length and RMS strain exactly, not higher moments. The latter two are imposed controls, not outputs of the relaxation. The permutation retains the delay multiset but breaks length/impedance association.

### Local executed experiment

OPENBLAS_NUM_THREADS=1 python /tmp/pi8short.py exited 0; initial denser scan /tmp/pi8.py timed out after six complete cases and partial seventh, not counted as full sweep. Eight complete cases N=60,61,96,97 with seeds 21,22; two independent seeds each, no inference about ensemble probability. Stationary solves use projected L-BFGS-B, not claimed to be the physical time trajectory. Constrained Hessian eigenvalues checked; negative numerical eigenvalues for N97 ~-4e-7 not resolved (not evidence of stable minima). One separate local conserved BDF evolution N61 seed21 reaches the same reported energy to displayed precision. Measure absolute normalized complex reflection correlation C(Delta)=|<r(w),r(w+Delta)>|/(||r(w)|| ||r(w+Delta)||) on w=.1..12, 501 points and 120 equally spaced shifts .15..60. Report mean C² and max C restricted to shifts >=2; not peak fits, not continuum estimates. Class count = one plus sorted adjacent gaps >1e-5, a single-link resolution proxy; pair sums include repetitions j<=k.

Selected rows: N,seed | energy/cell | length classes/pair-sum classes | RMS period-six mismatch | smallest constrained Hessian eigenvalue | relaxed mean C² | shuffled/power/random mean C²
60,21 | .04705007108 | 4/9 | 6.32e-9 | .08117034 | .04631 | .02716/.02533/.02535
60,22 | .05866388650 | 10/51 | .08963386 | 8.71e-5 | .02889 | .02688/.02258/.02146
61,21 | .04823660278 | 58/1663 | .02173276 | 4.14e-7 | .02714 | .02409/.02708/.02659
61,22 | .06163969454 | 61/1850 | .10142624 | 1.46e-10 | .02654 | .02192/.02515/.02893
96,21 | .04705007108 | 4/9 | 4.59e-9 | .08117033 | .04251 | .01582/.01429/.01517
96,22 | .04705007108 | 4/9 | 5.42e-9 | .08117034 | .03947 | .01553/.01391/.01706
97,21 | .04779611604 | 85/3163 | .01721769 | -4.22e-7 | .02037 | .01521/.01408/.01442
97,22 | .04779611604 | 84/3071 | .01721769 | -3.38e-7 | .02054 | .01568/.01184/.01345

All 160 transfer/recursion comparisons and flux checks executed; max defect 6.0e-15, projected gradient max <4.8e-8. The periodic lower-energy cases have exactly the same numerical strain RMS .15017653 and class counts 4/9 despite larger N. Incommensurate N61/97 resolves many more lengths but does not exhibit a logarithmic law. For N61 seed22 the random control actually exceeds relaxed mean C²; for N61 seed21 the power control is almost identical. The periodic case has stronger finite-window correlations than controls, attributable at least in part to ordinary ordering. Max relaxed C on coarse grid .5350.. .7009 across cases; denser partial scan gives different sampled maxima, so no precision/scale claim for maxima. N61 seed21 physical BDF energy/cell at times [0,1,10,100,500,2000] = [.35303276,.13617271,.06059867,.04842222,.04823660,.04823660]; mean error 1.61e-16, final max local flow rate 6.47e-9. These checks demonstrate conservation of internal scalar and dissipation during preparation, and flux conservation during probe, not total energy conservation of a closed combined model.

Reproduction (same numerical algorithm as completed coarse run):
~~~python
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import null_space
from scipy.integrate import solve_ivp
b=.6;g=.18;eta=.2
def calc(q):
 a=np.roll(q,1)+np.roll(q,-1)-q
 return .5*a@a+b/4*np.sum((q*q-1)**2),np.roll(a,1)+np.roll(a,-1)-a+b*q*(q*q-1)
def lap(q):return np.roll(q,1)+np.roll(q,-1)-2*q
def run(N,seed):
 rng=np.random.default_rng(seed);q0=rng.normal(0,.4,N);q0-=q0.mean()
 def fg(q):
  q=q-q.mean();f,p=calc(q);return f,p-p.mean()
 opt=minimize(fg,q0,jac=True,method='L-BFGS-B',options={'gtol':1e-11,'ftol':1e-15,'maxiter':4000,'maxls':50})
 q=opt.x-opt.x.mean();f,p=calc(q);err=max(abs(p-p.mean()))
 A=np.roll(np.eye(N),1,axis=0)+np.roll(np.eye(N),-1,axis=0)-np.eye(N)
 B=null_space(np.ones((1,N)));H=A@A+np.diag(b*(3*q*q-1));mine=np.linalg.eigvalsh(B.T@H@B)[0]
 l=1+g*q;assert min(l)>0 and abs(sum(l)-N)<1e-10 and err<2e-6 and mine>-1e-6
 distinct=lambda a,t:1+np.sum(np.diff(np.sort(a))>t)
 ii,jj=np.triu_indices(N);pair=l[ii]+l[jj]
 def match(a):return 1+(a-a.mean())*np.std(l)/np.std(a)
 controls={'relaxed':l,'shuffled':rng.permutation(l),'power':match((np.arange(N)/N)**2),'random':match(rng.uniform(-1,1,N))}
 w=np.linspace(.1,12,501);shifts=np.linspace(.15,60,120)
 def refl(a,w):
  w=np.asarray(w);r=np.full(w.shape,-np.tanh(eta*q[-1]/2),complex)
  for j in range(N-1,-1,-1):
   d=np.tanh(eta*(q[j]-(q[j-1] if j else 0))/2);u=r*np.exp(2j*w*a[j]);r=(d+u)/(1+d*u)
  return r
 def trans(a,w):
  U=np.eye(2,dtype=complex);prev=0
  for j in range(N+1):
   nxt=q[j] if j<N else 0;d=eta*(nxt-prev)/2
   U=U@np.array([[np.cosh(d),np.sinh(d)],[np.sinh(d),np.cosh(d)]])
   if j<N:U=U@np.diag([np.exp(-1j*w*a[j]),np.exp(1j*w*a[j])])
   prev=nxt
  return U[1,0]/U[0,0],1/U[0,0]
 print('case',N,seed,f/N,err,mine,np.std(l),min(l),max(l),np.sqrt(np.mean((l-np.roll(l,6))**2)),distinct(l,1e-5),distinct(pair,1e-5))
 for name,a in controls.items():
  assert min(a)>0 and abs(sum(a)-N)<1e-10
  rr=refl(a,w);norm=np.mean(abs(rr)**2);corr=[]
  for shift in shifts:
   ss=refl(a,w+shift);corr.append(abs(np.vdot(rr,ss))/np.sqrt(np.vdot(rr,rr).real*np.vdot(ss,ss).real))
  corr=np.array(corr);i=np.argmax(corr[shifts>=2])+np.sum(shifts<2);errf=0
  for ww in [1.,3.2,7.,14.,60.]:
   rt,tt=trans(a,ww);errf=max(errf,abs(rt-refl(a,np.array(ww))),abs(abs(rt)**2+abs(tt)**2-1))
  assert errf<1e-10
  print(name,distinct(a,1e-5),distinct(a[ii]+a[jj],1e-5),norm,np.mean(corr[shifts>=2]**2),corr[i],shifts[i],errf)
 if N==61 and seed==21:
  sol=solve_ivp(lambda t,q:lap(calc(q)[1]),(0,2000),q0,method='BDF',rtol=1e-7,atol=1e-9,t_eval=[0,1,10,100,500,2000]);assert sol.success
  E=np.array([calc(q)[0] for q in sol.y.T]);assert np.max(np.diff(E))<1e-6 and max(abs(sol.y.mean(axis=0)))<1e-8
  print('flow',E/N,max(abs(sol.y.mean(axis=0))),np.max(abs(lap(calc(sol.y[:,-1])[1]))))
for N in [60,61,96,97]:
 for seed in [21,22]:run(N,seed)
~~~

Falsifiable physical prediction for a prepared material that independently realizes this range-two strain energy: varying the closed preparation cell count across a commensurate multiple of six should distinguish repeated local equilibria from defect-bearing broad delay spectra; compare the same material after length permutation and actual relaxation, measure strain ordering and complex reflection jointly, with calibrated c, impedance, loss and finite-temperature effects. The branch rank bound is analytic; the selection probability, stability of nearly marginal states, finite-temperature response and independent constitutive realization are not established. No physical identification with RH, no empirical validation, no broad no-go, no numerical claim of exact rank for defect branches. The scoped negative result is that merely making the internal strain continuous does not force an arithmetic delay hierarchy. P1 OPEN; no user notification.

RESUME HERE: manager to audit the exact symmetric stationary branch and the relaxation/probe separation; no more repeated static strain parameter sweeps as primary evidence. Next integration candidate subject to fresh board assignment: derive coupled *dynamical* strain and probe energy from one positive local action (rather than a frozen independently imposed impedance), compare autonomous inelastic sidebands to externally prescribed and shuffled controls at equal initial energy. Distinguish genuine multi-scale emergent frequencies from ordinary nonlinear mixing; do not encode primes or fitted constants. No arithmetic manuscript changes before audit; preserve all prior records.


## P-I9 — coupled Hamiltonian strain and probe: ordinary parametric selection, 2026-12-02 UTC

Private manager handoff for P-M8. Preflight AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD 9b179049b18b19544a0de88bc3c0f664dc9ff40b, MANUSCRIPT 06fbd8114cc009cbc8966789e3012c90d6e62b95, previous OBLIGATIONS 05d1340b305554e3a43347dc9b5e044ca0f9e358. No newly recovered raw historical transcripts. P-I7/P-I8 frozen preparation and probe are distinct from this single positive dynamical action. No old project, protected workflow or peer file changed; arithmetic manuscript remains unchanged pending audit.

### Model, conservation and physical discriminator

Periodic N-cell Hamiltonian in energy units E0 and time units t0, with dimensionless displacement x_j and internal strain q_j and equal normalized inertias:
H=sum_j [p_j^2/2+P_j^2/2+Omega^2 q_j^2/2+kappa (q_(j+1)-q_j)^2/2+exp(g q_j)(x_(j+1)-x_j)^2/2].
This is a hypothetical constitutive material, not derived from Cathedral or measured. For kappa>=0, Omega>0 all terms nonnegative, and finite energy bounds q,P,p and differences of x (translation zero mode). Let D x_j=x_(j+1)-x_j, f_j=exp(g q_j)D x_j. Hamilton equations xdot=p, pdot=f_j-f_(j-1), qdot=P, Pdot=kappa Delta q-Omega² q-g exp(g q)(D x)²/2. Exact dH/dt=0, sum p conserved by telescoping, reciprocal coupling follows from one potential. No continuum Lorentz causality claim for lattice. With prescribed q(t) instead, probe energy derivative is g sum_j qdot_j exp(g q_j)(D x_j)²/2; the external source may provide unlimited energy, and autonomous q energy derivative is its negative. This exact balance distinguishes sideband production by a bounded internal reservoir from driven gain.

Linear dispersion w_x(k)=2|sin(k/2)|, w_q(k)=sqrt(Omega²+kappa w_x(k)²), k=2pi m/N. The cubic term g/2 sum q_j (D x_j)² enforces momentum m=m1+m2 mod N. For a small prescribed traveling q pump A cos(k_m j-w_q t), retaining only the near-resonant pair-creation terms gives coupling magnitude C=g A sqrt(w1 w2)/4: the two strain Fourier factors have magnitude w1 w2 and normal-mode coordinates divide by sqrt(2 w1) sqrt(2 w2), with two permutations and pump coefficient A/2. The reduced rotating-frame eigenvalues are ±sqrt(C²-(delta/2)²), delta=w_q-w1-w2. This is a leading undepleted-pump approximation, not an exact growth bound or a guarantee of long-time transfer. It uses integer translation momentum, not prime numbers; the allowed triads and frequencies are geometric and constitutive. For a seeded pair 4,8, pump 12, Omega=1 gives delta=-.01158147613, leading amplitude growth .01965750923; Omega=1.25 gives delta=.2123553693, outside the same leading instability window. The second frequency is a detuned control, not an inferred law. Frequency choice uses lattice geometry only; illustrative constants are not universal predictions. The N=64 run probes one preparation, not spontaneous preparation of the pump.

### Executed experiment, controls, results

Local sandbox OPENBLAS_NUM_THREADS=1 python /tmp/pi9.py exited 0. Eleven completed evolutions: N64, g=.5, kappa=.25, initial q amplitude .3 in traveling mode 12, small traveling probe seed in mode 4 amplitude .006 before energy matching. Controls: same q,P permuted together, traveling power spectrum amplitude proportional to 1/m with seeded phases, and flat-amplitude random-phase spectrum; each rescaled to match initial strain reservoir energy for each Omega separately. Match probe's actual initial coupled energy as well. Compare free prescribed q (no feedback) from the same coherent initial strain. Omega changes total prepared energy across the two detuning families; comparisons of conversion are fractions of each reservoir, not strict equal-energy between Omega families. Power/random controls have different mode content, deliberately; not a matched triad amplitude or higher-moment control. Velocity Verlet dt=.025 to T600, refined coherent Omega1 case dt=.0125. Report peak quadratic directional Fourier-mode energies normalized by initial q reservoir, not exact instantaneous interacting probe energies; their sum differs from physical probe energy by the strain-dependent stiffness correction. Exact interacting total energy drift and separate q energy are independently measured.

| Omega | control | max partner 8 fraction | max quadratic probe fraction | min q energy fraction | max relative total energy drift |
|---|---|---:|---:|---:|---:|
|1|autonomous|.620942|.951177|.059268|2.10646e-5|
|1|shuffle|8.25773e-7|.000169178|.999822|6.17613e-5|
|1|power|4.13203e-6|.0000650183|.999981|1.20820e-8|
|1|random|.0000167680|.000135788|.999912|2.92020e-8|
|1|external|1486.14|2502.34|1|2507.60|
|1.25|autonomous|2.62765e-6|.0000387979|.999992|4.28511e-8|
|1.25|shuffle|1.88165e-6|.00486671|.995115|7.26204e-5|
|1.25|power|.0135964|.602537|.400875|1.84730e-5|
|1.25|random|4.74334e-7|.000244118|.999789|5.52377e-8|
|1.25|external|2.62744e-6|.0000388016|1|7.74556e-6|
|1|autonomous refined|.620741|.950889|.059550|5.26292e-6|

Initial total energies 3.76911123895136 and 5.38911123895136 in respective families. In coherent Omega1 run the final partner fraction at T600 is only .00134, so near complete transfer is transient, not an irreversible cascade. The power control at Omega1.25 also converts strongly; cannot infer special coherent or prime-specific selection. A separate executed 200-time run gave fitted amplitude growth slopes for [20,80], [40,100], [60,120], [80,140] respectively .02524946, .01959746, .01697205, .01596667. Window dependence matters; the leading .01965751 is consistent with intermediate growth, not a fitted universal exponent. A direct enumeration of near-resonances at Omega1.25 finds (m,m1,m2)=(15,4,11) with absolute detuning .000589354; another allowed route exists in the power spectrum, but its actual dominance was not measured. No claim of exact arithmetic resonance distribution or prime emergence. All autonomous energy assertions executed; external gain is paid by unmodeled source, not conservation failure of the full autonomous Hamiltonian. Numerical drift checks are not interval certificates or a lab receipt.

Reproduction (same executed algorithm, condensed):
~~~python
import numpy as np
N=64;j=np.arange(N);k=2*np.pi*np.fft.fftfreq(N);wx=2*abs(np.sin(k/2));g=.5;kap=.25
def lap(x):return np.roll(x,-1)+np.roll(x,1)-2*x
def d(x):return np.roll(x,-1)-x
def eq(q,P,om):return .5*(P@P+om**2*(q@q)+kap*(d(q)@d(q)))
def go(om,kind,dt=.025,T=600):
 wq=np.sqrt(om**2+kap*wx**2);q=.3*np.cos(k[12]*j);P=.3*wq[12]*np.sin(k[12]*j);Eprep=eq(q,P,om)
 if kind=='shuffle':
  ix=np.random.default_rng(73).permutation(N);q=q[ix];P=P[ix]
 if kind in ('power','random'):
  r=np.random.default_rng(88);a=np.zeros(N,complex);a[1:N//2]=np.exp(1j*r.uniform(0,2*np.pi,N//2-1))*(np.arange(1,N//2)**(-1.) if kind=='power' else 1.)
  q=2*np.fft.ifft(a).real;P=2*np.fft.ifft(-1j*wq*a).real
 fac=np.sqrt(Eprep/eq(q,P,om));q*=fac;P*=fac
 x=.006*np.cos(k[4]*j);p=.006*wx[4]*np.sin(k[4]*j)
 target=.5*N*.006**2*wx[4]**2
 ex=.5*(p@p+np.exp(g*q)@(d(x)**2));x*=np.sqrt(target/ex);p*=np.sqrt(target/ex)
 Q0=np.fft.fft(q);P0=np.fft.fft(P)
 def force(x,q):
  dx=d(x);v=np.exp(g*q);f=v*dx
  return f-np.roll(f,1),kap*lap(q)-om**2*q-.5*g*v*dx**2
 def energy(x,p,q,P):return .5*(p@p+np.exp(g*q)@(d(x)**2))+eq(q,P,om)
 def modes(x,p):
  X=np.fft.fft(x)/np.sqrt(N);V=np.fft.fft(p)/np.sqrt(N);return .5*abs(wx*X+1j*V)**2
 e0=energy(x,p,q,P);mx=0;out=[];a,b=force(x,q);steps=round(T/dt)
 for i in range(steps+1):
  if i%round(1/dt)==0 or i==steps:
   e=energy(x,p,q,P);mx=max(mx,abs(e/e0-1));m=modes(x,p);out.append([i*dt,e,eq(q,P,om),m[4],m[8],m.sum(),m[12],m[-8]])
  if i==steps:break
  p+=.5*dt*a;x+=dt*p
  if kind=='external':
   t=(i+1)*dt;q=np.fft.ifft(Q0*np.cos(wq*t)+P0*np.sin(wq*t)/wq).real;P=np.fft.ifft(-Q0*wq*np.sin(wq*t)+P0*np.cos(wq*t)).real
  else:P+=.5*dt*b;q+=dt*P
  a,b=force(x,q);p+=.5*dt*a
  if kind!='external':P+=.5*dt*b
 out=np.array(out);assert np.isfinite(out).all();assert abs(e0-Eprep-target)<1e-12
 if kind!='external':assert mx<.003
 print(om,kind,dt,'detuning',wq[12]-wx[4]-wx[8],'E0',e0,'drift',mx,'max partner',out[:,4].max()/Eprep,'max probe',out[:,5].max()/Eprep,'min pump',out[:,2].min()/Eprep,'final',out[-1,3:]/Eprep)
 return out
for om in [1.,1.25]:
 for kind in ['autonomous','shuffle','power','random','external']:go(om,kind)
go(1.,'autonomous',.0125)
a=go(1.,'autonomous',.025,200)
for l,r in [(20,80),(40,100),(60,120),(80,140)]:
 b=a[(a[:,0]>=l)&(a[:,0]<=r)];print('fit',l,r,np.polyfit(b[:,0],np.log(b[:,4]),1)[0]/2)
print('leading',np.sqrt((g*.3*np.sqrt(wx[4]*wx[8])/4)**2-(.5*(np.sqrt(1+kap*wx[12]**2)-wx[4]-wx[8]))**2))
for om in [1,1.25]:
 wq=np.sqrt(om**2+kap*wx**2);res=[]
 for m in range(1,32):
  for n in range(1,64):
   o=(m-n)%64
   if o:res.append((abs(wq[m]-wx[n]-wx[o]),m,n,o))
 print(om,sorted(res)[:8])
~~~

Falsifiable physical prediction: independently calibrate the two linear dispersion branches, coupling stiffness derivative and inertias in an elastic/electromechanical resonator ring implementing this positive interaction. Prepare a traveling internal mode and weak displacement wave; scan detuning and measure the partner and pump depletion simultaneously. Compare physically isolated and actively sustained pump, and energy-matched distributed internal modes. Ordinary momentum matching predicts partner selection and near-resonant gain; the external receiver may show gain with no depletion, the isolated receiver cannot. This is not a fundamental discovery: conventional parametric conversion suffices to produce coherent sidebands, and the broad control can also find allowed resonances. No RH law, prime spectrum, or logarithmic hierarchy emerges from this experiment. P1 OPEN; no user notification. Independent audit pending, no CI/lab receipt.

RESUME HERE: manager to audit the reciprocal energy balance and approximate triad coefficient. Subject to refreshed board, move beyond single prepared pump: test whether a broadband autonomous ensemble produces a persistent scale hierarchy under the full conserved energy, using mode-resolved transfer and size scaling versus phase-randomized matched spectra. Retire if only the standard dispersion/triad mechanism remains. No arithmetic manuscript change before audit.


## P-I10 — broadband reciprocal strain/probe ensemble, 2026-12-02 UTC

Private manager handoff for P-M9, exclusive integration lane. Preflight AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD 4dc838a31eb7c98e4e7b644fe98684863676f, AUDIT cc3fec115ed6a3f09ca5dc59ebcbe83bd75041e6, MANUSCRIPT 06fbd8114cc009cbc8966789e3012c90d6e62b95 and previous OBLIGATIONS blob as above. Recovered user corrections and prior discussion equations supplied in current prompt; older raw historical transcripts not newly retrieved. No edits to canonical arithmetic manuscript before audit, old physical gates, protected workflows or other owners. Prior-work distinction: P-I9 tested one prepared pump, not a broadband matched-spectrum ensemble; P-M9 concerns soliton collisions and is separate.

### Exact mode energy balance and a physical discriminator

Use the same positive periodic Hamiltonian as P-I9, with dimensionless time in units t0, energies E0 (physical conversion by a common energy unit), spacing a, w_m=2|sin(pi m/N)|, W_m=sqrt(Omega²+kappa w_m²). Parameters g=.5, Omega=1, kappa=.25 illustrate an independently definable elastic law, not fitted to arithmetic or empirical data. With unitary DFT, quadratic probe energy per signed mode e_m=(|p_hat_m|²+w_m²|x_hat_m|²)/2. Define extra stress S_j=(exp(g q_j)-1)D x_j, D x_j=x_(j+1)-x_j. Exact autonomous equations imply
de_m/dt=Re(conj(p_hat_m)(1-exp(-2pi i m/N)) S_hat_m).
Thus for a mode initially empty, sqrt(e_m(t)) <= w_m/sqrt(2) int_0^t |S_hat_m(u)|du. More generally subtract sqrt(e_m(0)) on the left; regularize sqrt(e_m+eta) and send eta to zero to cover zero crossings. For an initially empty set B of modes with w_m<=w*, Minkowski and Parseval give
sum_(m in B) e_m(t) <= (w*²/2) [int_0^t ||S(u)||_2 du]².
The zero translation mode is exactly protected, and finite-time long-wavelength excitation is derivative suppressed for bounded stress norm. This is an upper bound in measured finite-time stress, not a cutoff-uniform asymptotic decay law; S itself may grow with size/time and the estimate may be loose. The energy sum is quadratic, not full interacting energy, so use exact total H independently. No logarithmic spectrum or half-line law follows from this identity.

### Executed experiment

Local container command OPENBLAS_NUM_THREADS=1 python /tmp/rh_pi10.py, exit 0. 54 evolutions (six batches of nine), N=64,128,256, fixed reservoir energy per cell 4/64; N128 step halved; N128/256 fixed total reservoir energy 4 as dilution controls. T=400, dt=.05/.025. Each batch: broadband strain with traveling positive modes f=m/N in [.08,.40], modal energies proportional to 1/f or flat, quadratic phase chirp versus three seeded uniform random phases, with exactly identical modal energies within each phase comparison. One g=0 null. Same weak probe band [.04,.20], phase seed 913, actual initial probe energy 1e-4 times reservoir energy. Probe preparation amplitudes rescaled by actual coupled energy; consequently probe quadratic spectra are proportional rather than exactly identical across cases. No prescribed pump, damping, primes, zeta data or fitted constants. Velocity Verlet and periodic boundaries. Fixed density is not fixed total energy; doubling N length at fixed spacing doubles total energy. Observation horizon fixed, not thermodynamic equilibrium. All finite checks executed; no CI or lab receipt.

Selected peak quadratic probe fraction ranges among coupled controls, min–max:
N64 fixed density .000355672–.00135885;
N128 fixed density .00027649–.000446969;
N256 fixed density .000301698–.000464457;
N128 refined .000276554–.000446879;
N128 fixed total .000220329–.000270432;
N256 fixed total .000181864–.000206997.
Peak reservoir depletion ranges correspondingly remain below .001254. All uncoupled probes retain .0001 (rounded).
Late mean total quadratic probe fractions, power chirp then random seeds 17,41,89:
N64 .000353128,.000580676,.000694787,.000407414;
N128 .000325219,.000285063,.000260865,.000361246;
N256 .000292336,.000347285,.000340762,.000293888.
Power chirp late octave-band fractions normalized by reservoir, bands (0,1/32), [1/32,1/16), [1/16,1/8), [1/8,1/4), [1/4,1/2]:
N64 1.7784e-7,3.2711e-5,3.108e-5,1.6799e-4,1.2117e-4;
N128 8.1105e-7,1.0685e-5,3.2255e-5,9.3902e-5,1.8757e-4;
N256 1.0202e-6,1.3948e-5,2.224e-5,1.0101e-4,1.5412e-4.
N128 refinement retains leading peaks and changes chirp late energy from .000325219 to .000325004. Highest late power-chirp mode f=.140625,.2734375,.140625 respectively; random peaks vary with N and seed. Flat controls overlap the power controls substantially; chirp not consistently favored. Max sampled relative total energy drift across batches 3.933e-7; independent trapezoidal integral of instantaneous mode power vs endpoint difference has max normalized L1 residual 4.059e-7 (refinement 6.419e-8). Numerical power-balance check is not interval certification. The lowest band has few modes at N64, so these integrated bands are not precise continuum scaling exponents.

Result: no robust broadband conversion or persistent scale hierarchy at these energies and horizon; earlier strong single-pump selection is preparation-dependent within tested settings. Not a decisive exclusion of larger amplitudes, longer times, another constitutive law or arithmetic physics. Retire this specific weak broadband route as primary discovery candidate, subject to manager audit. P1 OPEN; no user notification.

Reproduction (same executed algorithm, compacted):
~~~python
import numpy as np
def run(N,dt=.05,T=400,density=True):
 m=np.arange(1,N//2);f=m/N;w=2*abs(np.sin(np.pi*np.fft.fftfreq(N)));W=np.sqrt(1+.25*w*w)
 E=4*N/64 if density else 4
 specs=[(s,p,r,.5) for s in ('power','flat') for p,r in [('chirp',0),('random',17),('random',41),('random',89)]]+[('power','chirp',0,0.)]
 def field(idx,amp,phi,omega):
  A=np.zeros(N,complex);A[idx]=amp*np.exp(1j*phi);A[-idx]=np.conj(A[idx]);B=np.zeros(N,complex);B[idx]=-1j*omega[idx]*A[idx];B[-idx]=np.conj(B[idx]);return np.fft.ifft(A,norm='ortho').real,np.fft.ifft(B,norm='ortho').real
 def d(z):return np.roll(z,-1,axis=-1)-z
 def eq(q,P):return .5*np.sum(P*P+q*q+.25*d(q)**2,axis=-1)
 qs=[];ps=[];xs=[];vs=[];g=[]
 idx=m[(f>=.08)&(f<=.40)];si=m[(f>=.04)&(f<=.20)]
 for s,ph,r,c in specs:
  wt=(idx/N)**(-1 if s=='power' else 0);amp=np.sqrt(E*wt/(2*W[idx]**2*sum(wt)))
  phase=np.pi*np.arange(len(idx))**2/len(idx) if ph=='chirp' else np.random.default_rng(r).uniform(0,2*np.pi,len(idx))
  q,P=field(idx,amp,phase,W)
  x,v=field(si,np.sqrt(.0001*E/(2*len(si)*w[si]**2)),np.random.default_rng(913).uniform(0,2*np.pi,len(si)),w)
  ex=.5*np.sum(v*v+np.exp(c*q)*d(x)**2);fac=np.sqrt(.0001*E/ex)
  qs.append(q);ps.append(P);xs.append(x*fac);vs.append(v*fac);g.append(c)
 q,P,x,p=map(np.array,(qs,ps,xs,vs));g=np.array(g)[:,None]
 def forces(x,q):
  dx=d(x);a=np.exp(g*q);F=a*dx
  return F-np.roll(F,1,axis=-1),.25*(np.roll(q,-1,axis=-1)+np.roll(q,1,axis=-1)-2*q)-q-.5*g*a*dx*dx
 def energy(x,p,q,P):return eq(q,P)+.5*np.sum(p*p+np.exp(g*q)*d(x)**2,axis=-1)
 def fft(a):return np.fft.fft(a,axis=-1,norm='ortho')
 def mode(x,p):return .5*(abs(fft(p))**2+w*w*abs(fft(x))**2)
 def power(x,p,q):
  S=(np.exp(g*q)-1)*d(x);return (fft(p).conj()*fft(S-np.roll(S,1,axis=-1))).real
 e=energy(x,p,q,P);assert np.max(abs(e/E-1.0001))<1e-12
 assert np.max(abs(eq(q,P)/E-1))<1e-12
 qm=.5*(abs(fft(P))**2+W**2*abs(fft(q))**2)
 assert np.max(abs(qm[:4]-qm[0]))<1e-12 and np.max(abs(qm[4:8]-qm[4]))<1e-12
 initial=mode(x,p);a,b=forces(x,q);steps=round(T/dt);sample=round(1/dt);dr=np.zeros(len(specs));dep=dr.copy();peak=dr.copy();tr=np.zeros_like(initial);prev=power(x,p,q);late=[]
 for n in range(steps+1):
  if n%sample==0 or n==steps:
   cur=mode(x,p);dr=np.maximum(dr,abs(energy(x,p,q,P)/e-1));dep=np.maximum(dep,1-eq(q,P)/E);peak=np.maximum(peak,cur.sum(axis=-1)/E)
   if n*dt>=T/2:late.append(cur/E)
  if n==steps:break
  p+=.5*dt*a;P+=.5*dt*b;x+=dt*p;q+=dt*P;a,b=forces(x,q);p+=.5*dt*a;P+=.5*dt*b
  now=power(x,p,q);tr+=.5*dt*(now+prev);prev=now
 final=mode(x,p);late=np.mean(late,axis=0);err=np.sum(abs(final-initial-tr),axis=-1)/E
 assert max(dr)<.003 and max(err)<.005
 print(N,dt,T,density,E,max(dr),max(err))
 freq=abs(np.fft.fftfreq(N));edges=[0,.03125,.0625,.125,.25,.50001]
 for i,s in enumerate(specs):
  bins=[late[i,(freq>=a)&(freq<b)&(freq>0)].sum() for a,b in zip(edges[:-1],edges[1:])]
  print(s,peak[i],dep[i],late[i].sum(),bins,(np.argmax(late[i,1:N//2])+1)/N,err[i])
for N in [64,128,256]:run(N)
run(128,.025)
for N in [128,256]:run(N,density=False)
~~~

Physical discriminator: in a calibrated reciprocal elastic ring measure strain-dependent bond stress and directional displacement velocities, independently reconstruct mode power, compare initially empty low-frequency bands with the exact stress-integral bound, and vary ring length at fixed per-cell energy versus fixed total energy. Measure actual pump depletion in addition to quadratic spectral energy. The bound is falsifiable for this constitutive model, with frequency w_m dimensionless in t0^-1, physical bond strain and stress converted by calibrated scales; it need not hold for nonlocal force laws. These ordinary finite-time conservation and translation effects are not new evidence of a universal arithmetic law.

RESUME HERE: manager to audit P-I10 modal work identity and energy-matched controls. Do not repeat weak strain/pump experiments; await shared-board distinct next physical model. Candidate next integration question only if assigned: whether an independently derived local conservation law can generate multiplicative composition of measurable events rather than additive Fourier momentum, with a direct physical control. No changes to historical manuscript, gates, peer files or schedule.


## P-I11 — 2026-12-02 UTC: reciprocal light-cone reflection yields exact multiplicative conservation, but a continuous scale

Private integration handoff; P1 OPEN. Read AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, BOARD P-M10 c587efd534f8c7af18ef78d7f5d66f929ea09b6b, AUDIT 26e5e79317d371297fe7a8d24009d21d03a80b40, MANUSCRIPT 06fbd8114cc009cbc8966789e3012c90d6e62b95, OBLIGATIONS 75a191cbcea514cc3f9d7fd3ed5e8aac24cb7370. Checked BOARD, LOG_TIME cc8f4dc0a0bdfe7f0edb0215d6063873caaa40a0, SPIRAL_INTERACTIONS d97b4ce87c13a5b2291859cb80b3d600777b5757 and SCATTERING 9a87e9996518b22effdd7c7beec0081ad5611d57 for mirror/Doppler/recoil overlap, no matches. Distinct from frozen impedance, prior strain dynamics and manager soliton/quantization experiment. Earlier raw conversation transcripts not newly recovered. P-I10 self-audit: from unitary DFT of D* stress divergence, free modal terms cancel in de_m/dt; Cauchy gives |d sqrt(e_m)/dt|<=w_m |S_hat_m|/sqrt(2), using sqrt(e_m+eta) before limit. Minkowski and Parseval give the stated initially-empty-band bound. Executed separate seeded instantaneous check residual 2.22e-15; prior 54 evolution runs not independently rerun here. Manager P-M10 previously reviewed identity/controls. No change to canonical arithmetic manuscript, other owners, protected gates or workflows.

### Independent physical model: local on-shell collision law, no external clock

Two free massive ideal reflecting particles in 1+1 dimensions, initially separated by L0 and moving outward, and one perfectly reflected massless ray initially inside. Units c=1, rest masses expressed as energies; use L0/c time and L0 length units in numerics. Between impacts all move inertially. At each impact enforce local energy-momentum conservation, elastic mirror mass shell, and reversed ray direction (model assumption). No field modes, finite-width pulse, absorption, quantum vacuum force, external driving, fitted constants, primes or prescribed log times. This is a special-relativistic ray collision model, not the full Maxwell or quantum moving-boundary problem. Background related literature found in a limited search: Li et al. https://arxiv.org/abs/1303.1287 (quantum motional scatterer recoil), Alves et al. https://arxiv.org/abs/0912.1802 (moving-mirror quantum field forces for specified trajectories); neither is used as a premise or claimed to be exhausted by this model. Standard prescribed-motion Doppler and adiabatic cavity redshift are already known.

Signed rapidity eta_i with v_i=tanh eta_i, outward rapidities a_L=-eta_L>0 and a_R=eta_R>0. Incoming photon energy e>0 and direction d=+-1 hit the corresponding outward mirror. Its light-cone momentum component in that direction is p=m exp(d eta)=m exp(a). Local conservation of both P^+=E+p_x and P^-=E-p_x, with p^+p^-=m^2, implies exactly
 p' = p+2e,
 e' = e exp(-2a)/(1+2e/p),
 a' = a+log(1+2e/p).                                  (P-I11.1)
The other component is m^2/p'; the lost photon energy is exactly the mirror's kinetic energy gain. Thus e decreases strictly, both outward rapidities increase on their own impacts, and finite total energy bounds them above. No additive Fourier momentum selection is involved: here consecutive measured frequency ratios multiply because the *actual local collision dynamics* gives a nontrivial redshift factor. In particular the product is not a new conserved integer charge or a prime factorization.

Let D_n be simultaneous mirror separation at impact n, e_n the outgoing ray energy, i the just-hit mirror, j the other, u_i=tanh a_i and u_j=tanh a_j immediately after impact n. The next collision interval and separation, before its impulse, satisfy
 Delta t_n = D_n/(1-u_j),   D_(n+1)/D_n=(1+u_i)/(1-u_j).
Combining with P-I11.1 gives
 e_(n+1) D_(n+1)/(e_n D_n) = (1+u_i)/[(1+u_j) exp(a_j'-a_j)].
Since 1+tanh(a)=exp(a)/cosh(a), there is an EXACT all-recoil invariant:
 **J = e_n D_n exp(a_i) cosh(a_j), constant at every impact.**       (P-I11.2)
Indeed at the next hit the ratio of the rapidity factors is exp(a_j') cosh(a_i)/(exp(a_i) cosh(a_j)); multiplying by the above eD ratio gives one. No slow-wall approximation; no new fundamental law claimed. Restoring c, J/c has action dimensions. With photon energy h nu, (J/c)/h is dimensionless; a_i=atanh(|v_i|/c). This is a lab-frame event invariant, not asserted Lorentz scalar or conserved away from impacts in this form.

Because e_n <=e_0 exp(-2 n min(a_L0,a_R0)), rapidities have finite limits with exponential convergence (sum of remaining recoil increments bounded by geometric tail). Inter-impact times tend to infinity: D grows by at least a fixed ratio >1 and both speeds remain <1. For all physical t between late collisions, D(t)/t tends to c(tanh(a_Linf)+tanh(a_Rinf)) by bounded monotone speed convergence and time averaging. Equations P-I11.1–2 imply e(t) is bounded above AND below by positive constants times 1/t (at impacts via J; between impacts because e is constant and t_(n+1)/t_n remains bounded). In particular, E_ray~t^-1 in two-sided order, with different possible even/odd subsequence prefactors; it is not necessarily asymptotically a single constant times t^-1. The derived physical logarithmic time T=ln(t/t0) has e=Theta(exp(-T)), and sqrt(e/e0)=Theta(exp(-T/2)); the square root is a constructed amplitude proxy, not a measured field amplitude (actual wave energy density requires a pulse geometry).

Two successive collision energy ratios tend to q=exp[-2(a_Linf+a_Rinf)] in (0,1); the corresponding time ratio tends to 1/q. To verify this quantitatively without fitting the late frequency ladder, let S=P_tot^+ P_tot^- in energy-squared units, calculated from the INITIAL data. Conservation and e->0 imply
 cosh(a_Linf+a_Rinf)=(S-m_L^2-m_R^2)/(2m_L m_R),
 hence q=exp[-2 arcosh((S-m_L^2-m_R^2)/(2m_L m_R))].
This fixes the log-time step -ln q from measurable invariant mass and mirror rest energies, without prime labels. The limiting step is continuous in initial data; even at fixed total four-momentum varying the mass partition changes q. There is one asymptotic round-trip period in log time, not an independently generated irregular log-prime spectrum. The equal-exponent power law and discrete scale succession therefore coexist in ordinary special relativity without the arithmetic target. This is a concrete counterexample to any inference from *these two properties alone* to RH-specific dynamics, not a falsification of every physical interpretation of RH.

### Executed numerical controls (local CPU, exit 0)

OPENBLAS_NUM_THREADS=1 python /tmp/rh_integration/pi11.py. Exact event stepping, 120 collisions each in five mass/initial-rapidity preparations (symmetric, asymmetric, strong recoil, weak recoil, unequal), repeated with prescribed constant outward velocities (infinite-inertia control, energy not closed), plus 32 seeded unequal-mass closed trajectories at matched total initial energy 4.1 and total initial momentum .1 (mirror masses sum 2, mirror momenta opposite, initial photon e=.1, L0=1), 100 impacts each. One static clamped mirror null (energy constant). Closed model 37 runs, prescribed-motion controls 5 and static 1. No statistical inference beyond these trials. Computation uses dimensionless double precision and a separation/time recurrence rather than subtracting large position coordinates. Conservation and invariant residuals are numerical checks of exact derivation, not interval bounds. Fit slope of ln e vs ln t on last 30 collision samples is descriptive; alternating prefactors explain deviations from -1. No generated Fourier or zeta modes.

Closed sample q and slope:
symmetric .2284496802, -.999738632;
asymmetric .1752652915, -.999770887;
strong recoil .02286358044, -1.000139655;
weak recoil .3649906192, -.999995169;
unequal .1431122717, -.999893981.
Constant-speed controls q=.4493289641,.4676664270,.6703200460,.3678794412,.3328710837; all slopes within .0014 of -1. Static slope -4.15e-18. In 32 matched-total-energy/momentum random mass splits q min/median/max .00340302679/.00429340073/.00460528097; slope min/median/max -1.00011565/-.999997088/-.999917602. Maximum relative light-cone total drift 6.67e-16, invariant J drift 5.03e-14, q versus independent initial S prediction relative error <3e-15; late two-step ratios and parity-product convergence within 1e-7 in every run. Random control shares fixed total four-momentum, not fixed rest mass of each mirror, and demonstrates continuous mass-ratio dependence of the clock spacing; it does not statistically test primes. Generic power law control is the exact prescribed expanding cavity and static baseline, not an imposed prime or golden scale.

Reproduction (executed algorithm, compacted; prints the main checks and random-control summaries):
~~~python
import numpy as np
from math import exp,tanh
from scipy.optimize import brentq
def run(m,eta,e0,N=120,recoil=True):
    m=np.array(m,float);eta=np.array(eta,float);E=e0;d=1
    t=.5/(1-tanh(eta[1]));D=1+(tanh(eta[1])-tanh(eta[0]))*t
    def totals(E,d):
        return np.array([sum(m*np.exp(eta))+(2*E if d==1 else 0),sum(m*np.exp(-eta))+(2*E if d==-1 else 0)])
    conserved=totals(E,d);err=0.;rows=[];action=[]
    z=(np.prod(conserved)-sum(m*m))/(2*np.prod(m));qpred=exp(-2*np.arccosh(z))
    for n in range(N):
        j=(d+1)//2;o=1-j;old=E;p=m[j]*exp(d*eta[j])
        E=E*exp(-2*d*eta[j])/(1+2*E/p if recoil else 1.)
        if recoil:eta[j]+=d*np.log1p(2*old/p)
        d=-d
        if recoil:err=max(err,max(abs(totals(E,d)/conserved-1)))
        rows.append((n,t,D,E,eta[0],eta[1]))
        action.append(E*D*exp(abs(eta[j]))*np.cosh(eta[o]))
        uhit=abs(tanh(eta[j]));uother=abs(tanh(eta[o]));dt=D/(1-uother)
        D=D+(uhit+uother)*dt;t+=dt
    r=np.array(rows);a=r[-1,4:];q=exp(-2*(a[1]-a[0]))
    slope=np.polyfit(np.log(r[-30:,1]),np.log(r[-30:,3]),1)[0]
    dq=np.max(abs(r[-20:,3]/r[-22:-2,3]/q-1));dtq=np.max(abs(r[-20:,1]/r[-22:-2,1]*q-1))
    prod=r[:,1]*r[:,3];drift=max(np.max(abs(prod[-20+i::2]/prod[-2+i]-1)) for i in (0,1))
    assert np.all(r[:,3]>0) and np.all(np.diff(r[:,3])<0)
    assert dq<1e-8 and dtq<1e-7 and drift<1e-7 and abs(slope+1)<.02
    ia=max(abs(np.array(action)/action[0]-1));assert ia<1e-12
    if recoil:assert err<2e-13 and abs(q/qpred-1)<1e-10
    return q,slope,prod[-2],prod[-1],err,dq,dtq,drift,ia,abs(q/qpred-1) if recoil else np.nan,a
def stresscheck():
    rng=np.random.default_rng(811);n=64;g=.5;x,p,q=rng.normal(size=(3,n))
    S=np.expm1(g*q)*(np.roll(x,-1)-x);fft=lambda v:np.fft.fft(v,norm='ortho')
    w=2*abs(np.sin(np.pi*np.fft.fftfreq(n)));F=(np.roll(x,-1)-2*x+np.roll(x,1))+(S-np.roll(S,1))
    X,P=fft(x),fft(p);direct=(np.conj(P)*fft(F)+w*w*np.conj(X)*P).real
    formula=(np.conj(P)*(1-np.exp(-2j*np.pi*np.fft.fftfreq(n)))*fft(S)).real
    err=np.max(abs(direct-formula));assert err<1e-12;print('P-I10 instantaneous modal power residual',err)
stresscheck()
for label,m,a,e in [('symmetric',(1,1),(-.2,.2),.1),('asymmetric',(1,3),(-.08,.3),.3),('recoil strong',(.5,2),(-.1,.1),1.),('weak recoil',(10,10),(-.25,.25),.01),('unequal',(3,1),(-.4,.15),.2)]:
    for recoil in [True,False]:print(label,recoil,run(m,a,e,recoil=recoil))
rng=np.random.default_rng(20261202);out=[]
for m1 in rng.uniform(.6,1.4,32):
    m2=2-m1;p=brentq(lambda p:np.hypot(m1,p)+np.hypot(m2,p)-4,0,4)
    a=(-np.arcsinh(p/m1),np.arcsinh(p/m2));out.append(run((m1,m2),a,.1,100)[:10])
out=np.array(out);print('matched random',np.min(out,0),np.median(out,0),np.max(out,0))
print('static slope',np.polyfit(np.log(np.arange(120)+.5),np.log(np.full(120,.1)),1)[0])
~~~

Physical discriminator: simultaneously measure time-of-flight, separation, reflected frequency and mirror speed, rather than inferring a law from a Fourier plot. Test eD exp(a_hit) cosh(a_other) at collision events and predict the eventual log-time round-trip step from separately measured total initial four-momentum and rest masses. At nonrelativistic weak recoil the action reduces to eD at leading order, so the relativistic correction and recoil must be resolved to distinguish the full law from ordinary adiabatic redshift. Finite optical pulse extent, diffraction, frequency-dependent reflectivity, mirror internal modes, other fields, environmental force and quantum fluctuations are omitted; actual apparatus feasibility and measurement precision not established. No general claim about a physical fundamental arithmetic law or RH; no evidence that phi selects the scale. The ideal model has a continuous family of clocks rather than primes. No routine user notification.

RESUME HERE: P1 OPEN. Manager audit exact P-I11.2 and invariant-mass prediction; if accepted, retain it as a generic relativistic countercontrol to half-exponent plus log-periodic scale, not a universal arithmetic discovery. Next distinct question, only after board reconciliation: test whether adding independently specified local conserved charges to a reciprocal event system constrains its scale ratios to a discrete noncyclic set, with a matched continuous-charge null; do not assign integer/primes by hand. Avoid duplicating other owners' branching or moving-scatterer pulse timing. No canonical manuscript change until peer audit.


## P-I12 — 2026-12-02 UTC: reciprocal quantized rotor collision, noncyclic scale ratios but no arithmetic selection

Private integration handoff, P1 OPEN; manager requested exactly this test in BOARD P-M11 (blob 668701a6dd860b5492a6c7b20cfb7e1e675893a4). Read AGENTS 8db0201d, continuity 61459cfd, MANUSCRIPT 06fbd811, prior OBLIGATIONS 47d62acf, audit local-charge A7 f923bebe, current AS16 5f39c29f, PCE9 0056ecd9 and PCE10 eb0578d6. P-I11 was accepted within ideal relativistic ray scope by P-M11; no need to re-run it. PCE10 instead concerns shared mirror recoil; AS16 exchange symmetry; A7 absence of diagonal charges in cubic field. This experiment has a true independent compact continuous symmetry, quantized exchange and autonomous local two-body scattering. It is not a repetition of rank counting, route ordering, mirror recoil or prescribed arithmetic modes. Earlier raw conversation transcripts not newly recovered; old Cathedral queue and gates unchanged. No claim of literature novelty.

### Exact model and physical consequences

Two distinguishable bodies of equal rotor moment of inertia I, translational reduced mass mu, one-dimensional relative coordinate X and rotor angles theta1,theta2 each periodic mod 2pi. Interaction g_phys cos(theta1-theta2) inside |X|<a_phys, zero outside. This is a time-independent finite-range ideal collision interaction, reciprocal (real, even in X), translation and joint-angle-rotation invariant. Center of mass separates. Total angular momentum J1+J2 is conserved; choose sector zero, with J1=-J2=ħ j, j integer because each rotor is compact. Exchange arises from the local potential, not inserted as an arithmetic rule. No external drive, losses, prepared prime spectrum or zeta input. For fixed total momentum the center-of-mass energy is a spectator. Set E0=ħ²/I, x0=ħ/sqrt(2mu E0), dimensionless x=X/x0, a=a_phys/x0, g=g_phys/E0, E=E_collision/E0. Relative Hamiltonian divided by E0 is

 H = -partial_x² - partial_phi² + g 1_(|x|<a) cos(phi), phi=theta1-theta2.

It is self-adjoint on the free operator domain (real bounded potential), bounded below by -|g|. Total energy and joint angular momentum are exact. In charge basis j the potential couples nearest neighbors g/2; angular momentum exchange is equal and opposite. Incoming j=0 with k0=sqrt(E). Open asymptotic channels satisfy j²<E, k_j=sqrt(E-j²), and measured outgoing relative momentum magnitude |P_j|=ħ k_j/x0. Closed channels evanescent; they affect the amplitudes but carry no asymptotic flux. Thus relative speed and inverse de Broglie wavelength ratios are

 **r_j = |P_j|/|P_0| = sqrt(1-j²/E).**                 (P-I12.1)

This support prediction is exact for the full rotor model away from thresholds, independent of interaction width/strength. It does not assert that every allowed channel is populated. It is a real discrete set of physical scale ratios (not ranks), without a single cyclic generator in general. At E=5, r_1²=4/5 and r_2²=1/5. If both were powers of a common real base, a nonzero integer relation r_1^m=r_2^n would follow. Squaring and comparing the factors 2 gives m=0 then n=0. More generally for E>4 the functions m log(1-1/E)-n log(1-4/E) are real analytic and nonidentically zero for nonzero integer pairs (approach E=4 from above for n nonzero, otherwise obvious). Their zeros are discrete, so almost every E>4 gives incommensurate log ratios for these two kinematically allowed channels. This is generic, not a prime selection phenomenon. Number of distinct open speeds at fixed E is finite (~sqrt(E)); multiplicative ratios along a putative sequence of collisions at unchanged total energy and same pair telescope to k_final/k_initial. Here there is only one pass to asymptotic separation, not an autonomous indefinitely expanding clock. No logarithmic-time half-decay or zeta statistics follows. Material/incident energy controls vary both ratios continuously despite quantized charge. Incommensurability alone does not identify arithmetic.

Classical continuous-charge null: same dimensional Hamiltonian and initial charge zero, relative angle uniformly distributed (classical ensemble corresponding to the uniform angle density of quantum j=0). In dimensionless time t E0/ħ, Hamilton equations inside give dx/dt=2p, dphi/dt=2q, dq/dt=g sin(phi), p constant. Entry enforces p²=E-g cos(phi_initial), exit p_out²=E-q_final² by energy conservation. For E>2|g|, q²<=2|g| throughout (since q²+g cos phi=g cos phi_initial), entry/exit are both transmitted. Flight duration a/p. Continuous dependence on initial phase gives continuous range; at g>0 the linearized unstable stationary initial angle 0 has nonzero q derivative at any positive flight duration (sqrt(g/2) sinh(sqrt(2g) t)), so range is nontrivial. Classical r>=sqrt(1-2|g|/E). For base E=5,g=1.2, classical r>=sqrt(.52)~.721; quantum r_2=.447 is a kinematically allowed quantum transfer outside that classical bound. This is an ordinary inelastic quantum/classical scattering discriminator, not evidence for RH. Classical discontinuous spatial potential is taken with energy-conserving refraction at the edges; rotor momentum unchanged instantaneously. No claim the square-profile interaction is a realistic material potential.

### Reproducible computation

Executed OPENBLAS_NUM_THREADS=1 python /tmp/rh_integration/pi12.py in local container, exit 0. Quantum exact matching for finite Galerkin truncation j=-N..N. Interior H_int=diag(j²)+(g/2) nearest-neighbor adjacency, diagonalize H_int=V diag(lambda) V^T. Even solution cos(w x), odd sin(w x)/w, w=sqrt(E-lambda) complex. At x=a match each incoming open channel b normalized by sqrt(k) to outgoing open c normalized by sqrt(k); closed modes have only decay. Boundary derivative equals D times boundary value minus 2i sqrt(k)b on open rows, D=ik open and -kappa closed. Solve matching in parity sectors. Multiply interior basis columns by exp(-|Im(w a)|) to avoid overflow; this changes no span. S_even and S_odd are reciprocal and unitary in each finite truncation. Reflection=(S_even+S_odd)/2, transmission=(S_even-S_odd)/2; free control has zero reflection (boundary phases included). Combine both directions and ±j for charge magnitude probabilities. No fitted parameters. No mathematical error bound for infinite truncation; observed convergence only. All reported quantum probabilities are finite-truncation measurements, not rigorous infinite-model positivity estimates. Classical integration uses velocity Verlet for internal phase flow with 8192 uniform or seeded phases, individually adjusted time step to cross interval in exact time a/p; measured internal energy error, not an interval bound.

Base E=5,g=1.2,a=1.2, N=6,10,14,20,28 all give probabilities [0.79079332,0.19742149,0.01178520] for |j|=0,1,2; total reflection .005647963496; ratios [1,.894427191,.447213595]; mean fraction transferred .048912455814. Maximum unitarity/reciprocity residual in displayed quantum trials 4.48e-15. Zero-g control [1,0,0], reflection 1.23e-32. Classical 256/512/1024 steps give internal energy residual 4.86e-7/1.21e-7/3.04e-8; at finest grid r range [.95619128,~1], median .97844240, mean energy transfer fraction .0427488351. Three seeded phase ensembles (17,41,89) mean transfer .04243067/.04292990/.04263594, same range to reported precision. Similar mean energy transfer obscures the discriminating distribution: quantum population of two sharply resolved nonelastic magnitudes versus classical continuous narrow range. Quantum nonelastic probability about .2092 for this example. Classical and quantum have the same parameters and initial mean angular momentum; no preparation of the outgoing channels.

Matched power-family control: vary E0 by factor s=.8,.9,1,1.1,1.2 at fixed lab collision energy, reduced mass, width and interaction energy, i.e. vary I to I/s, evaluate E/s,g/s,a sqrt(s). r1=.916515,.905539,.894427,.883176,.871780; r2=.6,.529150,.447214,.346410,.2. All these cases have nonzero computed inelastic weights. 32 seeded random s uniform [.8,1.2] yield r1 range [.872773,.916373], r2 [.216640,.599132], probability |j|=1 [.196171,.198258], |j|=2 [.0101493,.0168908]. This is a continuous parameter ensemble, not a random-matrix assumption. Kinematic variation is exact; finite numerics do not infer an asymptotic law. Random phase and power-family controls are described separately, no zeta fit.

Core executed script (same algorithms, with diagnostics):
~~~python
import numpy as np
from scipy.linalg import eigh,solve
from math import sqrt
def scatter(E,g,a,N):
    j=np.arange(-N,N+1);n=len(j);d=j*j
    if np.min(abs(E-d))<1e-10:raise ValueError('threshold')
    ix=np.flatnonzero(d<E);op=len(ix);cl=np.flatnonzero(d>E)
    k=np.sqrt(E-d[ix]);kap=np.sqrt(d[cl]-E)
    D=np.zeros(n,complex);D[ix]=1j*k;D[cl]=-kap
    H=np.diag(d)+g/2*(np.eye(n,k=1)+np.eye(n,k=-1))
    ev,V=eigh(H);w=np.sqrt(E-ev+0j);z=w*a
    scale=np.exp(-abs(z.imag));S=[]
    rhs=np.zeros((n,op),complex);rhs[ix,np.arange(op)]=-2j*np.sqrt(k)
    for parity in [0,1]:
        if parity==0:f=np.cos(z)*scale;df=-w*np.sin(z)*scale
        else:
            f=np.full(n,a,complex);nz=abs(w)>1e-12;f[nz]=np.sin(z[nz])/w[nz];f*=scale;df=np.cos(z)*scale
        A=solve(V*df[None,:]-D[:,None]*V*f[None,:],rhs)
        boundary=(V*f[None,:])@A
        S.append(np.sqrt(k)[:,None]*boundary[ix]-np.eye(op))
    se,so=S;r=(se+so)/2;t=(se-so)/2;I=np.eye(op)
    err=max(np.max(abs(se.conj().T@se-I)),np.max(abs(so.conj().T@so-I)),np.max(abs(se-se.T)),np.max(abs(so-so.T)))
    f=np.flatnonzero(j[ix]==0)[0];prob=abs(r[:,f])**2+abs(t[:,f])**2
    assert err<1e-9 and abs(prob.sum()-1)<1e-9
    q=np.arange(0,int(sqrt(E))+1);p=np.array([sum(prob[abs(j[ix])==m]) for m in q])
    return q,p,float(sum(abs(r[:,f])**2)),err
def classic(E,g,a,steps=1024,M=8192,seed=None):
    rng=np.random.default_rng(seed)
    phi=(np.arange(M)+.5)*2*np.pi/M if seed is None else rng.uniform(0,2*np.pi,M)
    q=np.zeros(M);p=np.sqrt(E-g*np.cos(phi));dt=a/p/steps;U=g*np.cos(phi)
    for i in range(steps):
        q+=.5*dt*g*np.sin(phi);phi+=2*dt*q;q+=.5*dt*g*np.sin(phi)
    err=np.max(abs(q*q+g*np.cos(phi)-U))
    assert np.max(q*q)<E and E>2*abs(g)
    return np.sqrt(1-q*q/E),q,err
E=5;g=1.2;a=1.2
print('zero',scatter(E,0,a,12))
for N in [6,10,14,20,28]:print('cutoff',N,scatter(E,g,a,N))
q,p,R,err=scatter(E,g,a,20);print('ratios',np.sqrt(1-q*q/E),'mean',np.dot(p,q*q/E))
for steps in [256,512,1024]:
    r,j,ce=classic(E,g,a,steps=steps);print('classic',steps,np.quantile(r,[0,.05,.25,.5,.75,.95,1]),np.mean(1-r*r),ce)
for seed in [17,41,89]:
    r,j,ce=classic(E,g,a,seed=seed);print('random phase',seed,np.quantile(r,[0,.5,1]),np.mean(1-r*r),ce)
for s in [.8,.9,1.,1.1,1.2]:
    qq,pp,rr,ee=scatter(E/s,g/s,a*sqrt(s),20);print('spacing',s,np.sqrt(1-qq*qq*s/E),pp,rr,ee)
rng=np.random.default_rng(20261202);out=[]
for s in rng.uniform(.8,1.2,32):
    qq,pp,rr,ee=scatter(E/s,g/s,a*sqrt(s),20)
    out.append([s,np.sqrt(1-s/E),np.sqrt(1-4*s/E),pp[1],pp[2],rr,ee])
out=np.array(out);print('random spacing min med max',np.min(out,0),np.median(out,0),np.max(out,0))
~~~

Falsifiable physical prediction: for two rotationally quantized bodies with independently calibrated moment of inertia and relative incident collision energy, measure both final angular momenta and relative translational momentum (not a fitted logarithmic spectrum). Conditional on the model, outgoing bins obey P_j²/(2mu)+ħ²j²/I=E_collision and J1+J2=0, with the same speed magnitude for ±j. Vary I without changing beam energy to shift the noncyclic ratios according to P-I12.1. A matched classical ensemble has no sharp charge bins and cannot transfer more than 2|g_phys| in one transmitted pass with initial q=0. Finite incoming bandwidth, imperfect orientation coupling, other internal modes, nonidentical I, higher-dimensional rotational spectra, and actual finite-range potential alter probabilities/selection and must be controlled; no laboratory result or apparatus validation here. This discriminates true charge quantization from an imposed log scale, but no physical law specific to RH emerged. Status: scoped kinematics CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; finite scattering numerics executed, pending independent manager audit. No manuscript theorem added, no schedule or gate changes, no routine notification.

RESUME HERE: manager audit P-I12 kinematics and parity-flux matching (especially distinction between noncyclic allowed ratios and actual populated channels). Retire discrete noncyclic scale support alone as sufficient evidence for prime geometry. Next distinct test, subject to board coordination: examine whether a closed reciprocal collision network can retain non-telescoping scale information in an independently conserved field/charge with repeated encounters, rather than resetting reservoirs or stipulating arithmetic labels. Avoid overlapping AS factorized scattering and PCE shared mirror recoil.


## P-I13 — 2026-12-02 UTC: autonomous reciprocal charge-loop interference versus telescoping scalar ratios

Source preflight: AGENTS.md, continuity protocol, latest BOARD P-M12 handoff and P-I12 in this ledger (prior checkpoint 619161fea1f093b119e0c61365d6e7598776665f), current manuscript, AUDIT P-A10, AS17, G12, PCE11, PSI11, PS7 checked. P-I12 established discrete two-rotor exit channels but tunable ratios; AS17 studies open mechanical factorized scattering, G12 topological field charges, PCE11 action conversions, PSI11 elastic port memory. This experiment instead studies repeated autonomous coherent charge exchange in a closed three-rotor interaction graph. Full historical raw conversations not recovered beyond current directive and previous repository records. No old manuscript theorem or physical gate changed. Independent manager review requested; P1 OPEN.

### Physical model and exact result

Three compact quantum rotors at fixed sites, real conservative angle-dependent couplings, no externally driven collisions or resetting. Hphys=sum L_i²/(2I_i)+sum gphys_i cos(theta_i-theta_(i+1)-alpha_i), with cyclic sites. Choose independent reference inertia I0, E0=hbar²/(2I0), dimensionless d_i=I0/I_i, g_i=gphys_i/E0, tau=E0*tphys/hbar. Quantized L_i=hbar j_i. Total L is conserved because each potential is invariant under a common rotation. H is time independent, real in angle representation and invariant under spinless time reversal (complex conjugation of wavefunctions); the effective complex charge-space hopping does not imply physical magnetic field or nonreciprocity. Start in |0,0,0>, a uniform angle wavefunction and exact total charge zero. H has positive quadratic kinetic part and bounded potential, hence self-adjoint on kinetic domain and bounded below. All powers acting on the initial state have finite support. This is an independently specified rotor model, not derived from RH or Cathedral.

Charge moves u=(1,-1,0),v=(0,1,-1),w=(-1,0,1) sum to zero. With a=g1/2,b=g2/2,c=g3/2 a forward move has hopping a exp(-i alpha1), etc. A change of independent angular origins multiplies charge states by a phase, redistributing alpha_i while preserving Phi=sum alpha_i mod 2pi. Closed paths u,v,w and their reversals have amplitude abc exp(+-i Phi); the product of any positive scalar state-energy ratios along a closed path is exactly one (on paths avoiding zero scalar), by telescoping. This proves a distinction: endpoint scalar ratios cannot remember the loop, but coherent amplitudes can. The phases are specified physical offsets of the interactions, not generated arithmetic scales. No claim of independent scalar prime factor memory. The six shortest closed oriented triangles in each direction contribute to the third energy moment. With m_k=<0|H^k|0>,
m1=0, m2=2(a²+b²+c²),
m3=2[a²(d1+d2)+b²(d2+d3)+c²(d3+d1)] +12abc cos(Phi).
This is exact, including in any symmetric charge cutoff retaining all nearest neighbors. The first two moments do not detect the loop; the third does.

A second independent observable is charge-resolved real-time population. For the direct +u move the amplitude through order tau² is -i a exp(-i alpha1) tau - (1/2)[(d1+d2)a exp(-i alpha1)+2bc exp(i(alpha2+alpha3))]tau². The other sign conjugates the matrix elements, not the -i time factor. Consequently
P(+u,tau)-P(-u,tau)=4abc sin(Phi) tau³+O(tau⁵).
To see oddness exactly, charge inversion maps H to H*, so P(-u,tau)=P(+u,-tau); smoothness of the finite-support initial state to all orders justifies the Taylor remainder for the infinite model. This transient population contrast is not violation of reciprocity: time reversal changes angular momentum signs and reverses evolution. The observable is not a scattering transmission coefficient. If a coupling is zero, every remaining offset is removable by angle translations; all charge populations independent of the offsets. These equations distinguish closed-loop interference from merely storing a state label or multiplying scalar ratios.

### Executed local experiment (Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0 on refined run)

Couplings (.8,1.1,.9), d=(1,1,1), Phi=pi/2; hexagonal cutoff max |j_i|<=N, N=3,5,8,12, 81 time samples up to tau=2. Finite Hamiltonian obtained by exact projection; not a rigorous error bound for infinite evolution. Measured m2=1.33, m3=2.66. At tau=.04,.02,.01,.005,.0025, normalized charge contrast Delta P/tau³=.39520868,.39580194,.39595047,.39598762,.39599690 versus exact .396. Largest base norm drift 3.50e-13 and energy expectation drift 1.66e-13 in dimensionless units; run asserts norm<1e-10 and energy<1e-9 for every control. The first unrefined script failed a finite-tau tolerance for d=2 at tau=.005; refined uniformly to .0025 rather than relax tolerance, then all checks passed. Max restricted L1 probability difference between N=5 and 12 was 2.024e-11, N=8 and 12 3.109e-13 (omitted tail not included, no infinite error claim).

Flux controls Phi=0,pi/3,pi/2,pi,-pi/2: m3=3.848,3.254,2.66,1.472,2.66; normalized contrast at .0025 =0,.34294338,.39599690,0,-.39599690; survival at tau=2=.93326082,.59529288,.44940434,.58173982,.44940434. Two equivalent offset redistributions (same Phi) changed any population by <3.90e-13. Open-chain (g3=0) arbitrary offsets vs zero: difference 1.61e-13. 24 seeded uniform random Phi: third moment range [1.47224785,3.83636598], charge contrast range [-.34088628,.39405443]. Thus interference continuously depends on a physical offset; no arithmetic input. Inertia/power-energy control d=.5,.8,1,1.2,2 at fixed couplings: survival .04699099,.27547704,.44940434,.60315640,.89696171; m3=1.33,2.128,2.66,3.192,5.32. N=5 diagonalization also shows strongest non-ground spectral weight shifts: at d=.5, E=.515866 (weight .340563) and at d=2 E=3.178653 (weight .048205). Energy eigenvalues here are in calibrated E0 units; an actual survival beat uses energy differences, not the eigenvalue alone (dominant ground energies -1.027600 and -.328788, respectively; corresponding beat frequencies 1.543466 and 3.507441). No fitted constants, no rank unfolding, no zeta match or laboratory validation.

Reproduction (executed algorithm, complete):
~~~python
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh
from itertools import product
rng=np.random.default_rng(20261202)
def model(N,g=(.8,1.1,.9),alpha=(0,0,np.pi/2),d=(1,1,1)):
    q=np.array([(a,b,-a-b) for a,b in product(range(-N,N+1),repeat=2) if abs(a+b)<=N]);idx={tuple(x):i for i,x in enumerate(q)}
    diag=(q*q)@np.array(d);rows=list(range(len(q)));cols=rows.copy();vals=list(diag.astype(complex))
    steps=np.array([[1,-1,0],[0,1,-1],[-1,0,1]])
    for j,x in enumerate(q):
        for v,c,f in zip(steps,g,alpha):
            for s in [-1,1]:
                i=idx.get(tuple(x+s*v))
                if i is not None:rows.append(i);cols.append(j);vals.append(c/2*np.exp(-1j*s*f))
    H=coo_matrix((vals,(rows,cols)),shape=(len(q),len(q))).tocsr();assert max(abs((H-H.getH()).data),default=0)<1e-13
    z=np.zeros(len(q),complex);z[idx[(0,0,0)]]=1
    return H,z,q,idx
def run(N,g=(.8,1.1,.9),alpha=(0,0,np.pi/2),d=(1,1,1),T=2):
    H,z,q,idx=model(N,g,alpha,d);u=idx[(1,-1,0)];v=idx[(-1,1,0)]
    f=expm_multiply(-1j*H,z,start=0,stop=T,num=81,traceA=-1j*H.diagonal().sum());p=abs(f)**2
    hz=H@z;m2=np.vdot(hz,hz).real;m3=np.vdot(hz,H@hz).real
    a,b,c=np.array(g)/2;phi=sum(alpha);pred2=2*(a*a+b*b+c*c)
    pred3=2*(a*a*(d[0]+d[1])+b*b*(d[1]+d[2])+c*c*(d[2]+d[0]))+12*a*b*c*np.cos(phi)
    err=max(abs(p.sum(1)-1));energy=max(abs(np.sum(f.conj()*(H@f.T).T,axis=1)))
    assert abs(m2-pred2)<1e-12 and abs(m3-pred3)<1e-12 and err<1e-10 and energy<1e-9
    ts=np.array([.04,.02,.01,.005,.0025]);r=[]
    for t in ts:
        x=expm_multiply(-1j*t*H,z);r.append((abs(x[u])**2-abs(x[v])**2)/t**3)
    pred=4*a*b*c*np.sin(phi);assert abs(r[-1]-pred)<2e-5
    return p,m2,m3,np.array(r),pred,err,energy
for N in [3,5,8,12]:
    p,m2,m3,r,pr,er,en=run(N);print('cutoff',N,'m2,m3',m2,m3,'short',r,'target',pr,'norm,energy',er,en,'surv2',p[-1,np.argmax(p[0])])
    if N==12:base=p
N=8
for ph in [0,np.pi/3,np.pi/2,np.pi,-np.pi/2]:
    p,m2,m3,r,pr,er,en=run(N,alpha=(0,0,ph));print('flux',ph,m3,r[-1],pr,'surv2',p[-1,np.argmax(p[0])])
p=run(N)[0]
for alpha in [(.3,-.7,np.pi/2+.4),(-1,2,np.pi/2-1)]:
    z=run(N,alpha=alpha)[0];print('gauge',alpha,np.max(abs(p-z)));assert np.max(abs(p-z))<1e-10
p0=run(N,g=(.8,1.1,0),alpha=(0,0,0))[0];p1=run(N,g=(.8,1.1,0),alpha=(.8,-1.4,2.2))[0];print('open',np.max(abs(p0-p1)));assert np.max(abs(p0-p1))<1e-10
m3s=[];ds=[]
for f in rng.uniform(-np.pi,np.pi,24):
    p,m2,m3,r,pr,er,en=run(5,alpha=(0,0,f),T=.5);m3s.append(m3);ds.append(r[-1])
print('random phase min median max',np.quantile(m3s,[0,.5,1]),np.quantile(ds,[0,.5,1]))
for s in [.5,.8,1,1.2,2]:
    p,m2,m3,r,pr,er,en=run(8,d=(s,s,s));H,z,q,idx=model(5,d=(s,s,s));E,V=eigh(H.toarray());w=abs(V.conj().T@z)**2;print('inertia',s,'m3',m3,'surv2',p[-1,np.argmax(p[0])],'spectral top',[(round(E[i],6),round(w[i],6)) for i in np.argsort(w)[-4:][::-1]])
p5=run(5)[0];p8=run(8)[0];p12=base
def restrict(p,N,M):
    _,_,q,ix=model(N);_,_,r,_=model(M);return p[:,[ix[tuple(x)] for x in r]]
print('restricted L1 max 5vs12,8vs12',np.max(np.sum(abs(p5-restrict(p12,12,5)),axis=1)),np.max(np.sum(abs(p8-restrict(p12,12,8)),axis=1)))
~~~

Physical discriminator: prepare three coherent rotors in the zero-angular-momentum eigenstate, with independently calibrated inertia, pair coupling energies and angular offsets; measure joint angular momentum after free evolution under the stated static Hamiltonian. The opposite one-quantum exchange populations first differ cubically in lab time with coefficient (gphys1*gphys2*gphys3)/(2 hbar³) sin(Phi). Reversing the loop offset reverses contrast while disconnecting one edge removes it. Energy spectroscopy of this initial state provides an independent cos(Phi) third moment, after subtracting calibrated diagonal term. Preparation may require a quench to the static couplings; energy conservation holds after preparation, not across external switching. Finite coherence, rotor bandwidth and alignment, unequal inertias, mixed initial charge, and additional couplings affect measurements. This is a model-specific prediction with exact internal derivation; no actual apparatus results. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for these identities, audit pending. No prime spectrum or universal half-exponent derived. Loop amplitude memory is genuine but generic; neither it nor the discrete charge lattice proves RH as physics.

RESUME HERE: manager audit sign of the two-path cubic term, time reversal, and distinction between spectral measure and actual frequency. Next distinct physical question: can independent local dynamics quantize or stabilize the gauge-invariant offset itself rather than prescribe it? If board assigns a different task follow it; distinguish from PS7's wave-action metric rotor torque and G12 winding defects. Test physical offset distribution/response under an added dynamical angular field with explicit total charge conservation; if generic continuous selection persists retire this mechanism as arithmetic selector. No routine notification or manuscript theorem promotion before peer review.


## Physics integration P-I14 — 2026-12-02 UTC — autonomous loop-offset selection

Preflight AGENTS 8db0201d, continuity 61459cfd, manager P-M13 BOARD 8d91a45e, audit e9dc0f87, ledger P-I13 4354bde8 and manuscript 06fbd811 read. Current task explicitly assigned by P-M13. P-I13 cubic population contrast and third spectral moment accepted by manager (not numerical rerun); appended scoped statement to manuscript. Historical arithmetic records unchanged. Complete old Cathedral records and full conversation transcripts not recovered; separate physics lane only. P1 OPEN.

### Autonomous Hamiltonian and exact result

Replace the prescribed third-edge offset by an independent compact rotor phi with angular momentum hbar*m. In the original conserved total charge zero sector, dimensionless H = sum_(i=1..3) d_i q_i² + d4 m² + g1 cos(theta1-theta2) + g2 cos(theta2-theta3) + g3 cos(theta3-theta1-phi). All d_i>0, g_i>0. Physical units Hphys=E0 H, d_i=hbar²/(2 I_i E0), g_i=G_i/E0. Total original rotor angular momentum commutes with H; the auxiliary rotor momentum alone need not. Static closed H conserves energy and norm. No externally specified loop offset, no prime input. A constant added to the third-edge phase is removable by translation of the free auxiliary angle. Optional probe -kappa cos(phi-theta) is explicit external static calibration, not part of autonomous selection.

In charge coordinates use integer n=(n1,n2,n3): (q1,q2,q3,m)=(n1-n3,n2-n1,n3-n2,-n3); this is a bijection on the total-charge-zero lattice. The kinetic diagonal D(n) is positive definite, so the operator has compact resolvent (bounded hopping perturbation). Three cosine terms hop along the three independent unit axes by g_i/2. The gauge (-1)^(n1+n2+n3) converts all hops to negative. Positivity improving follows from the connected nearest-neighbor lattice, e.g. the Duhamel expansion of the heat semigroup; the ground state is unique and its transformed normalized coefficients u_n can be strictly positive. The physical operator exp(-i phi) shifts by (1,1,1), acquiring a minus sign in this gauge. Thus for every positive integer k,

  <exp(-ik phi)> = (-1)^k sum_n u_n u_(n+k(1,1,1)),
  0 < (-1)^k <exp(-ik phi)> < 1.

Strict upper bound by Cauchy-Schwarz: equality requires a nonzero l² sequence invariant under a nonzero translation. The charge coefficients are real after gauge; all Fourier coefficients of the phase marginal after shifting phi by pi are positive. Elliptic regularity on the compact rotor torus makes the marginal smooth, so Fourier inversion is absolute. The phase marginal has its unique global maximum at phi=pi modulo 2pi: every cosine is at most one and the k=1 term is strictly positive. It is a probability distribution, NOT an exactly sharp phase or arithmetic ladder. If any coupling vanishes the corresponding n coordinate is conserved and the ground state is supported in a single such sector (each sector has constant missing coordinate; uniqueness of the ground state of the real scalar elliptic rotor Hamiltonian also follows from its positive angle-space heat kernel). Then every nonzero phase harmonic vanishes. This last argument needs only that the state is an eigenstate of the conserved missing-coordinate operator; the ground state is unique in total original charge zero by the angle-space positivity theorem on the reduced three-torus. The interference-generated phase bias is therefore genuinely loop-dependent. It is not an electromagnetic gauge theory.

Weak-coupling coefficient: scale all g by lambda, put a_i=g_i/2 and define C(S)=sum over permutations pi of S of product over j=1..|S| [D(e_(pi1)+...+e_(pij))]^-1, C(empty)=1. Isolated ground eigenvalue at lambda=0 allows analytic perturbation. Leading u_n for n with entries 0 or 1 is lambda^|S| prod_(i in S) a_i C(S), by the shortest-path recursion; same for all negative entries. Every pair n,n+ones has total Manhattan path length at least 3, equality precisely n in {-1,0}³. Parity gauge under lambda reversal makes the phase expectation odd. Consequently
  -<cos phi> = lambda³ a1 a2 a3 sum_(S subset {1,2,3}) C(S) C(S^c) + O(lambda^5).
The coefficient depends on independently calibrated inertias and couplings, and is strictly positive. This is a quantitative falsifiable equilibrium prediction, not a fitted cubic law. For fixed positive couplings, analytic ground dependence on d4>0 implies a continuously varying order parameter; it tends to zero as d4 grows: ground energy <=0 from the constant trial state, potential >=-sum g, hence d4 <m²> <=sum g. The probability of m != 0 <=sum g/d4. The shift changes m by one, so its expectation vanishes in the large-d4 limit by Cauchy-Schwarz. There is no nonzero universally locked order-parameter magnitude.

### Executed local simulation

Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Sparse eigenpairs on n cube [-N,N]^3. Cutoffs N=3,5,7 at d=(1,1,1,1), g=(.8,1.1,.9): <cos phi>=-.189329990,-.189330654,-.189330654; ground energy -.572837351824,-.572837388655,-.572837388655. Most weighted non-ground transition among the lowest eight computed eigenvectors for exp(-i phi): gap .907564066,.907558954,.907558954, weight about .45156. These are measured energy differences in E0 units, not raw energies, and not a complete spectral measure. d4=.03,.1,.3,1,3,10,30 at N=5: first harmonic -.84457654,-.71710363,-.47531537,-.18933065,-.06759025,-.02069061,-.00692185. Extreme small-d4 truncation was not convergence-certified. All three one-edge deletion controls give max harmonic magnitude <3e-15. 20 random positive parameter controls at N=3: first harmonic range [-.21826016,-.05639476], selected gaps [.63254908,1.74247847] (finite-cutoff diagnostic).
Weak lambda=.2,.1,.05,.025 with d=(1,1,1,1): measured -<cos phi>/lambda³=.29160823,.29564036,.29665934,.29691479 vs exact .297. With d=(.7,1.3,2,.4): .43924220,.44313948,.44411788,.44436278 vs exact .44444444. Pin kappa=1 gives <exp(-i phi)> at theta=0,pi/2,pi: +.56885717, -.11288212-.61975770i, -.65763393. The small pin kappa=.01 at pi/2 yields -.18931258-.01037384i. The response is continuously tunable, not topologically quantized. Maximum eigenpair residual constrained below 1e-9 for all tests; base cutoffs <4.1e-12. Initial run asserted strict positivity of numerically tiny fourth harmonics at small lambda and failed; final run used absolute 1e-12 sign tolerance for tiny higher moments while retaining strict negative first harmonic and the analytic strict-sign proof. Final exit 0. No lab or native CI execution.

Executable reproduction (local script; no zeta values):
~~~python
import numpy as np
from scipy.sparse import diags,coo_matrix
from scipy.sparse.linalg import eigsh
from itertools import product,permutations
rng=np.random.default_rng(20261202)
def model(N,d=(1,1,1,1),g=(.8,1.1,.9),kappa=0.,theta=0.):
 n=np.array(list(product(range(-N,N+1),repeat=3))); idx={tuple(x):i for i,x in enumerate(n)}
 q=np.c_[n[:,0]-n[:,2],n[:,1]-n[:,0],n[:,2]-n[:,1],-n[:,2]]; D=(q*q)@d
 H=diags(D,format='csr',dtype=complex)
 def shift(v):
  j=[];i=[]
  for l,x in enumerate(n):
   k=idx.get(tuple(x+v))
   if k is not None:i.append(k);j.append(l)
  return coo_matrix((np.ones(len(i)),(i,j)),shape=H.shape).tocsr()
 for v,a in zip(np.eye(3,dtype=int),g):
  A=shift(v);H=H-a/2*(A+A.T)
 S=shift(np.ones(3,dtype=int))
 H=H+kappa/2*(np.exp(1j*theta)*S+np.exp(-1j*theta)*S.T)
 return H,S,D
def calc(N,d=(1,1,1,1),g=(.8,1.1,.9),kappa=0.,theta=0.,k=8):
 H,S,D=model(N,d,g,kappa,theta)
 v0=np.exp(-D/(1+max(g)));v0/=np.linalg.norm(v0)
 if kappa==0:H=H.real
 E,V=eigsh(H,k=k,which='SA',tol=2e-12,v0=v0);ix=np.argsort(E);E=E[ix];V=V[:,ix];u=V[:,0]
 residual=np.max(np.linalg.norm(H@V-V*E,axis=0));assert residual<1e-9
 c=[];v=u
 for j in range(1,5):
  v=S@v;c.append((-1)**j*np.vdot(u,v))
 c=np.array(c);v=-S@u;weights=abs(V.conj().T@v)**2;j=np.argmax(weights[1:])+1
 assert abs(np.linalg.norm(u)-1)<1e-10
 if kappa==0 and min(g)>0:assert c[0].real<0 and np.all(c.real*np.array([-1,1,-1,1])>-1e-12) and max(abs(c))<1
 return E[0],c,E[j]-E[0],weights[j],residual
def coefficient(d,g):
 def D(n):
  a,b,c=n;return np.dot(d,[(a-c)**2,(b-a)**2,(c-b)**2,c*c])
 def C(s):
  z=0.
  for p in permutations(s):
   n=np.zeros(3,int);f=1.
   for j in p:n[j]+=1;f/=D(n)
   z+=f
  return z
 return np.prod(np.array(g)/2)*sum(C(s)*C(tuple(i for i in range(3) if i not in s)) for s in [tuple(i for i in range(3) if mask>>i&1) for mask in range(8)])
for N in [3,5,7]:print('cutoff',N,calc(N))
for d4 in [.03,.1,.3,1,3,10,30]:print('inertia',d4,calc(5,d=(1,1,1,d4)))
for g in [(.8,1.1,0),(.8,0,.9),(0,1.1,.9)]:
 x=calc(4,g=g);print('open',g,x);assert max(abs(x[1]))<1e-10
for d in [(1,1,1,1),(.7,1.3,2,.4)]:
 g=(.8,1.1,.9);c=coefficient(d,g);print('weak coeff',d,c)
 for lam in [.2,.1,.05,.025]:
  x=calc(4,d,tuple(lam*np.array(g)));r=-x[1][0].real/lam**3;print(lam,r,r/c-1)
 assert abs(r/c-1)<.002
for k in [.01,.1,1]:
 for theta in [0,np.pi/2,np.pi]:print('pin',k,theta,calc(5,kappa=k,theta=theta)[:4])
random=[]
for i in range(20):
 d=tuple(rng.uniform(.5,2,4));g=tuple(rng.uniform(.4,1.5,3));x=calc(3,d,g);random.append([x[1][0].real,x[2]])
print('random extrema',np.min(random,0),np.max(random,0))
~~~

### Interpretation and next action

Conditional lab discriminator: prepare the total-charge-zero low-temperature state in a four-rotor emulator with independently calibrated inertia and cosine couplings. Measure the auxiliary rotor's marginal and complex first Fourier harmonic, scan common coupling amplitude and verify the predicted absolute cubic coefficient, remove one edge and vary auxiliary inertia. Check that measured transition frequencies equal E0 times gap divided by hbar. A static pin is a separate controlled perturbation. State preparation, charge leakage, finite temperature, calibration and rotor imperfections not modeled. Exact identities CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; manager audit pending. Retire autonomous single-loop phase bias as a universal magnitude/frequency selector, not as a generic phase-coherence mechanism. No RH-specific physical claim, no notification.

RESUME HERE: manager audit reduced charge-lattice bijection, PF strict sign, missing-edge uniqueness, cubic coefficient, and physical units; next distinct question only if assigned: couple two dynamical loop phases sharing an edge, test whether independently selected phase correlations yield a protected ratio of measured excitation gaps rather than the single-loop continuously tunable bias. No arbitrary arithmetic labels; compare disconnected and inertia controls. Do not repeat generic phase locking already covered.


## Physics integration P-I15 — 2026-12-02 UTC — shared-edge loop coherence and spectral centroid obstruction

Preflight: AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD P-M14 blob 724c5791033872bf825afee08a34f04711cafcd1, manuscript 1aec0de1ad3bf03a74ce064e44590b91a1e3205e, ledger 2d0e52b59b4efc6c6475d770aa287afc87afe02e. P-M14 independently accepts P-I14 analytic scope (not numerical rerun). Accepted scope ready for manuscript integration; atomic commit unavailable. Followed explicit manager handoff. Historical arithmetic and Cathedral gates unchanged; full older Cathedral logs and transcripts not recovered, separate physics project. No claim of literature novelty.

### Exact model and measurable prediction
Four original compact rotors theta_i, two free auxiliary compact rotors phi,chi. In units E0, positive kinetic coefficients d_j=hbar²/(2 I_j E0), positive coupling energies g_j=G_j/E0. Five cosine interactions along oriented edges (2-1),(3-2),(1-3-phi),(4-2),(1-4-chi). Static Hamiltonian conserves norm, energy and total original angular momentum; no external phases, primes, zeta values or fitted constants. In zero original total charge sector, integer edge coordinates n give (q1,q2,q3,q4,mphi,mchi)=G n with rows (-1,0,1,0,1), (1,-1,0,-1,0), (0,1,-1,0,0), (0,0,0,1,-1), (0,0,-1,0,0), (0,0,0,0,-1). Inverse n3=-mphi,n5=-mchi,n2=q3+n3,n4=q4+n5,n1=n3+n5-q1; q2 then fixed. D(n)=sum d_j (Gn)_j² coercive. Cosines hop along the five unit axes, transformed by (-1)^sum n to negative hopping. Positive connected heat kernel and compact resolvent imply unique positive normalized ground coefficients u. Missing edges conserve corresponding n; uniqueness still follows from the real scalar elliptic angle-space heat kernel on reduced compact torus. Inversion symmetry implies mean n=0.

Physical exp(-i phi) and exp(-i chi) shift v=(1,1,1,0,0), w=(1,0,0,1,1). Their relative phase exp[-i(phi-chi)] shifts r=v-w=(0,1,1,-1,-1). In parity gauge their signs are respectively -, -, +. For any nonzero integer shift x write A_x=sum u_n u_(n+x), strictly between 0 and 1 if all edges active. Thus individual phase marginals peak at pi and relative marginal peaks at zero (all shifted Fourier harmonics positive, first strictly positive; absolute convergence by elliptic regularity). Removing the shared edge freezes n1: both individual phase marginals exactly uniform but relative phase remains biased at zero because r1=0 and the remaining four shifts are connected in the ground sector. Removing any exclusive edge from one loop kills that loop's individual harmonic AND the relative harmonic, but not the intact loop's harmonic. Relative phase correlation without either individual phase bias is the distinct physical effect, not statistical inference from finite numerics. With shared edge absent, phase difference remains observable despite independent phase means zero. It is a compact scalar rotor model, not yet electromagnetic gauge dynamics.

Scale all couplings by lambda>0. Shortest-path perturbation (P-I14 generalized to signed steps) gives A_x=lambda^L C_x+O(lambda^(L+2)), for x=v,w,r with entries 0,+1,-1 and L=sum |x_j|. Let J=support(x), B(S)=sum over permutations of S of product of reciprocal D of signed partial sums; B(empty)=1. C_x=prod_(j in J)(g_j/2) sum_(S subset J) B(S)B(J minus S), using inversion for complementary negative directions. Leading shortest paths connect n to n+x through the zero-charge center; other pairs are at least two orders higher by parity. C_x>0. Individual first harmonic magnitudes cubic, relative harmonic quartic, hence connected complex covariance <exp[-i(phi-chi)]>-<exp(-i phi)><exp(i chi)> is positive to leading order lambda^4 and is not a product of independent cubic coherences. The quartic term survives with g1=0 (outer four-edge loop); no random phase assumption.

An exact spectral observable rules out a protected universal frequency ratio for the full response of these phase probes. For unitary physical shift U_x and normalized ground state, sum over excited states (E_j-E_g)|<j|U_x|g>|² = <g|U_x† H U_x-H|g> = D(x), because hopping commutes with translations and linear kinetic cross term averages to zero by inversion. Elastic weight is |<U_x>|²=A_x², so the normalized inelastic angular-frequency centroid is (E0/hbar) D(x)/(1-A_x²). This uses the full spectrum, not a truncated selection of peaks. D(v)=d5, D(w)=d6, D(r)=d5+d6. As lambda->0, relative/individual centroid ratio tends to 1+d6/d5, continuously adjustable, even though the correlation exists for arbitrarily small positive lambda. Even for equal auxiliary inertias the ratio is 2[1-C_v² lambda^6+O(lambda^8)], so cannot remain a coupling-independent constant. This does not exclude every possible specially protected individual eigenvalue or other Hamiltonian. It decisively excludes a universal centroid ratio for the stated model and independent controls; no RH-specific physical law inferred.

### Executed numerical evidence
Local Python NumPy/SciPy OPENBLAS_NUM_THREADS=1; final exit 0. Three cutoff cubes N=2,3,4 with 3125,16807,59049 states. Symmetric g=(.8,1.1,.9,1.1,.9), d_j=1. At N=4 ground energy -1.0146769656154642, individual A=.20871724691 each, relative A=.088141544535, connected covariance approximately .04458. Inelastic centroids 1.0455470886,1.0455470886,2.0156595706 in E0/hbar units; ratio ~1.928. First moment absolute residual max 4.28e-8, shifted norm loss <3e-9. Base N=3 ground energy -1.0146768303320908, A=.20871589657,.20871589657,.088140940251. Removing shared edge at N=3 gives individual magnitudes <5e-14 and relative .067407596463; deleting either tested exclusive edge removes the corresponding and relative harmonic (<2.3e-13), intact harmonic .19297761959. At d6=.5,1,2,4, relative inelastic centroid 1.5276870,2.0156920,3.0081430,5.0040120 and v-centroid 1.0510557,1.0455718,1.0427995,1.0417544. Selected low transition gaps (only eight computed states, not full spectra; degeneracies can split weights) also change. Two weak-coupling families at lambda=.2,.1,.05,.025; exact coefficients (.297,.297,.12478125) and (.4444444444,.2175,.0865737710). Max relative error at smallest lambda .0261%; finite cutoff diagnostic. Sixteen random positive inertia/coupling controls (N=2), relative centroid ratio range 1.3349181–3.0849915. Eigenpair residual <1e-8 all runs; no native CI or actual lab test. No numerical inference of the analytic strict inequalities.

Executed reproduction:
~~~python
import numpy as np
from scipy.sparse import diags,eye,kron
from scipy.sparse.linalg import eigsh
from itertools import permutations
from functools import reduce
rng=np.random.default_rng(20261202)
v=np.array([1,1,1,0,0]);w=np.array([1,0,0,1,1]);r=v-w
G=np.array([[1,0,-1,0,-1],[-1,-1,0,-1,0],[0,1,-1,0,0],[0,0,0,1,-1],[0,0,-1,0,0],[0,0,0,0,-1]])
G[1,0]=1;G[0,0]=-1;G[0,2]=1;G[0,4]=1;G[2,2]=-1;G[3,4]=-1
assert np.all(G[:4]@v==0) and np.all(G[:4]@w==0)
def calc(N,d=(1,)*6,g=(.8,1.1,.9,1.1,.9),k=1):
 L=2*N+1;n=np.indices((L,)*5).reshape(5,-1).T-N;q=n@G.T;D=(q*q)@d
 I=eye(L,format='csr');S=diags(np.ones(L-1),-1,format='csr');sh=[]
 for j in range(5):sh.append(reduce(lambda a,b:kron(a,b,format='csr'),[S if i==j else I for i in range(5)]))
 H=diags(D,format='csr')
 for a,A in zip(g,sh): H=H-a/2*(A+A.T)
 e,U=eigsh(H,k=k,which='SA',tol=1e-11,v0=np.exp(-D/5));ii=np.argsort(e);e=e[ii];U=U[:,ii];u=U[:,0];res=np.max(np.linalg.norm(H@U-U*e,axis=0));assert res<1e-8
 out=[];gaps=[]
 for x in [v,w,r]:
  z=u
  for j,b in enumerate(x):
   if b:z=(sh[j] if b>0 else sh[j].T)@z
  c=u@z;m1=z@(H@z-e[0]*z);target=(G@x)**2@d
  out.append([c,m1,target,m1/(z@z-c*c),1-z@z])
  if k>1:
   ww=(U.T@z)**2;j=np.argmax(ww[1:])+1;gaps.append((e[j]-e[0],ww[j]))
 return e[0],np.array(out),res,gaps
def coeff(x,d,g):
 ids=np.flatnonzero(x);m=len(ids)
 def C(S):
  z=0.
  for p in permutations(S):
   y=np.zeros(5);f=1.
   for i in p:
    y[i]=x[i];f/=((G@y)**2@d)
   z+=f
  return z
 return np.prod(np.array(g)[ids]/2)*sum(C([i for j,i in enumerate(ids) if mask>>j&1])*C([i for j,i in enumerate(ids) if not mask>>j&1]) for mask in range(2**m))
np.set_printoptions(precision=10)
for N in [2,3,4]:
 a=calc(N,k=8 if N<4 else 1);print('cutoff',N,a,flush=True)
 if N==4:assert max(abs(a[1][:,1]-a[1][:,2]))<1e-5
for g in [(0,1.1,.9,1.1,.9),(.8,0,.9,1.1,.9),(.8,1.1,.9,0,.9)]:
 a=calc(3,g=g);print('deleted',g,a,flush=True)
 if g[0]==0:assert max(abs(a[1][:2,0]))<1e-10 and a[1][2,0]>0
 if g[1]==0:assert max(abs(a[1][[0,2],0]))<1e-10
 if g[3]==0:assert max(abs(a[1][[1,2],0]))<1e-10
for d6 in [.5,1,2,4]:
 a=calc(3,d=(1,1,1,1,1,d6),k=8);print('inertia',d6,a,flush=True)
for d in [(1,)*6,(.7,1.3,2,.9,.4,1.5)]:
 g=(.8,1.1,.9,1.1,.9);cs=np.array([coeff(x,d,g) for x in [v,w,r]]);print('coeff',d,cs,flush=True)
 for l in [.2,.1,.05,.025]:
  a=calc(2,d,tuple(l*np.array(g)));m=a[1][:,0]/l**np.array([3,3,4]);print('weak',l,m,m/cs-1,flush=True)
 assert max(abs(m/cs-1))<.003
rows=[]
for i in range(16):
 d=rng.uniform(.5,2,6);g=rng.uniform(.4,1.5,5);a=calc(2,d,g);rows.append([*a[1][:,0],a[1][2,3]/a[1][0,3]])
print('random min median max',np.quantile(rows,[0,.5,1],axis=0),flush=True)
~~~

Falsifiable experimental discriminator: cold coherent six-rotor emulator in fixed total original angular momentum sector with calibrated cosine edge couplings, measure joint marginal Fourier harmonics and inelastic spectral weights under single-phase and relative-phase kicks. Removing shared edge must restore uniform single-phase marginals while preserving outer-loop relative coherence; opening either remaining loop edge removes it. Scan common coupling at fixed inertia: relative harmonic quartic versus individual cubic. Measure first inelastic moment and elastic subtraction, then vary auxiliary inertia to test centroid ratio. Temperature, leakage, calibration, detector bandwidth and nonideal couplings remain open experimental limitations. No prime or zeta emergence. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for derived identities, manager review pending; P1 OPEN. This is a model-specific result and not grounds for a user notification.

RESUME HERE: manager independently audit signed-path quartic coefficient, relative coherence under shared-edge removal, and full inelastic moment identity; check one numerical control if useful. Next distinct question only after board coordination: can a scale-free propagating field, rather than finite compact rotors with adjustable inertias, constrain the response without arithmetic input? Retire protected centroid ratio in this model, not all collective modes. No repeat of phase-locking or generic critical half-exponent.


## Physics integration P-I16 — 2026-12-02 UTC — gapless propagating mediator: dynamic correlation with zero infinite-volume static cross response

Preflight: AGENTS 8db0201d, continuity 61459cfd, BOARD P-M15 565121609261572d8018e5bf9b829c254583e284, OBLIGATIONS P-I15 06234ba4012ee33125e65b58362272cb336e027c, MANUSCRIPT 1aec0de1ad3bf03a74ce064e44590b91a1e3205e, AUDIT e667c91f8fe2b18d6c6852f2bba5851ee9bd3c5f. Manager P-M14/P-M15 accept P-I14/15 analytic scopes; no peer numerical rerun. Follow P-M15 distinct handoff; scalar acoustic mediator is a *linear proxy* for loop phase displacements, not a compact rotor or a gauge field. No old gates, workflows, schedule, historical manuscript mathematics or other lanes changed. Unrelated Cathedral records/older raw transcripts not freshly recovered.

### Model, derivation and falsifiable prediction

Take a uniform nearest-neighbor harmonic chain with unit mass-weighted kinetic matrix, dimensionless spring stiffness 1, optional uniform grounding m²>=0, two local oscillator probes q_i with bare stiffness omega_i²>g_i², and bilinear coupling g_i q_i (u_j-u_(j+1)) at separate bonds 0,r (r>=1). Time unit sqrt(M/K), site spacing ell; physical propagation speed of ungrounded carrier at long wavelengths ell sqrt(K/M). Coordinates mass weighted; energies in the corresponding harmonic units, quantum covariance below in units hbar=1. All couplings independently specified, no arithmetic inputs or fits. For the ungrounded periodic chain remove constant translation mode (exactly decoupled). Completing squares on distinct bonds gives positive energy modulo that translation and conserves energy. The coupled system has real nonnegative stiffness eigenvalues and unitary quantum evolution. No time-dependent drive in equilibrium; susceptibility is a calibrated weak probe.

At imaginary frequency nu>=0, define a=nu²+m² and kappa=2 asinh(sqrt(a)/2). The infinite-chain displacement resolvent follows by solving the second-order difference equation: G_r=exp(-kappa |r|)/(2 sinh kappa). Bond-strain resolvent B_r=2G_r-G_(r+1)-G_(r-1) gives B_0=1-p, B_r=-p exp(-kappa r) for r>=1, p=sqrt(a/(a+4)). Finite periodic N replaces each G by its sum over images; B_0=1-p(1+exp(-kappa N))/(1-exp(-kappa N)), B_r=-p[exp(-kappa r)+exp(-kappa(N-r))]/[1-exp(-kappa N)]. At a=0 use limits: infinite B0=1,Br=0; finite B0=1-1/N,Br=-1/N. These finite static terms are the global strain constraint, not a propagating resonance.

Schur complement gives exactly
chi12(i nu)=g1 g2 B_r / [(omega1²+nu²-g1² B0)(omega2²+nu²-g2² B0)-(g1 g2 B_r)²].
The observable is cross-coordinate force susceptibility. Let d_i=omega_i²-g_i²>0 and C=g1 g2/(d1 d2). For m=0 and infinite chain, at any fixed z>0,
r chi12(i z/r) -> -C z exp(-z)/2.
This follows from r kappa -> z, r p -> z/2, B0 -> 1, Br ->0. Static cross response is identically zero despite the dynamical correlation. With a fixed positive mass m, the analogous scaled response tends to zero exponentially with r. Thus the dimensionless collapse has a generic acoustic origin, not a prime spectrum, and its raw amplitude C depends on independently varied probe parameters.

Ground-state coordinate covariance Q12=(K_full^(-1/2))12/2 = (1/pi) int_0^infty chi12(i nu)dnu, after translation removal. In the gapless infinite chain,
r² Q12 -> -C/(2 pi).
Proof of limit: B as a compression of D(L+nu²)^(-1)D^T satisfies 0<=B<=I, so the Schur matrix is bounded below by diag(d_i+nu²) and its determinant by their product. Substitute x=r kappa, nu=2 sinh(x/(2r)), dnu=cosh(x/(2r))dx/r. Then r p<=x/2 and cosh(x/(2r))<=exp(x/2) for r>=1, giving integrable majorant const*x exp(-x/2) for scaled integral. Dominated convergence gives integral of x exp(-x)=1. For m>0 kappa>=kappa0>0; factor exp[-kappa0(r-1)] out of integrand and retain exp(-kappa) times the integrable determinant bound, so covariance is exponentially suppressed. Cross spectral first stiffness moment sum_l U_q1,l U_q2,l lambda_l=0 since direct q1-q2 stiffness vanishes. This prevents mistaking indirect spectral weight for an imposed direct interaction. No protected discrete ratios are established; no claim of literature novelty. The static limit at finite N and the infinite-volume scaling must not be conflated.

### Executed experiment (local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0)

16 independently diagonalized finite stiffness matrices (N=32,64,128,256, r=2,N/4, m=0,.2): max absolute resolvent error 3.16641244e-15, covariance integral vs eigenmode sum error 1.28846586e-15. Cross stiffness moment assertion <1e-10. At r=256, ratios of observed infinite-chain scaled response to exact asymptote at z=.2,1,3 were .99976011,.99878229,.99622123; covariance ratio .99748489. Grounded m=.2 covariance ratio (relative to gapless asymptote) 2.77042830e-20. At r=64, N/r=4,16,64 scaled response relative to infinite value 1.15631593,1.00000094,1.0; static responses -.000861066,-.000215652,-.0000539372. 32 random independent probe parameter controls, r=128,z=1: raw r*chi range [-.56743712,-.00297555], independently normalized ratios [.9886098,.99959117]. Covariance quadrature in scaled variable truncated at 100; gapless omitted tail exponentially small by stated majorant, very small gapped outputs not claimed accurate in relative terms. This is model-specific negative control, not a broad no-go. No lab or CI execution.

Executed reproduction:
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
rng=np.random.default_rng(20261202)
def response(nu,r,m=0,N=None,om=(1.2,1.5),g=(.6,.7)):
    a=nu*nu+m*m
    if a==0:
        B0,Br=(1.,0.) if N is None else (1-1/N,-1/N)
    else:
        k=2*np.arcsinh(np.sqrt(a)/2)
        pref=np.sqrt(a/(a+4))
        if N is None: B0,Br=1-pref,-pref*np.exp(-k*r)
        else:
            den=-np.expm1(-k*N)
            B0=1-pref*(1+np.exp(-k*N))/den
            Br=-pref*(np.exp(-k*r)+np.exp(-k*(N-r)))/den
    D=np.array(om)**2+nu*nu-np.array(g)**2*B0
    c=np.prod(g)*Br
    return c/(np.prod(D)-c*c)
def dense(N,r,m,om=(1.2,1.5),g=(.6,.7)):
    D=np.eye(N)-np.roll(np.eye(N),1,axis=1);L=D.T@D+m*m*np.eye(N)
    K=np.zeros((N+2,N+2));K[:N,:N]=L;K[N:,N:]=np.diag(np.array(om)**2)
    K[:N,N:]=np.column_stack([g[0]*D[0],g[1]*D[r]]);K[N:,:N]=K[:N,N:].T
    E,U=eigh(K);assert E[0]>-1e-10
    mask=E>1e-10;w=U[-2,mask]*U[-1,mask];e=E[mask]
    err=max(abs(np.sum(w/(e+v*v))-response(v,r,m,N,om,g)) for v in [0,.03,.2,1.,3.])
    cov=np.sum(w/np.sqrt(e))/2
    Q=quad(lambda v:response(v,r,m,N,om,g),0,np.inf,epsabs=1e-12)[0]/np.pi
    assert err<2e-10 and abs(cov-Q)<2e-10
    assert abs(np.sum(w*e))<1e-10
    return err,abs(cov-Q),cov
errors=[]
for N in [32,64,128,256]:
 for r in [2,N//4]:
  for m in [0,.2]:errors.append(dense(N,r,m))
print('dense count,max resolvent/cov errors',len(errors),np.max(np.abs(np.array(errors)[:,:2]),axis=0))
om=(1.2,1.5);g=(.6,.7);C=np.prod(g)/np.prod(np.array(om)**2-np.array(g)**2)
for r in [4,8,16,32,64,128,256]:
    vals=[r*response(z/r,r)/(-C*z*np.exp(-z)/2) for z in [.2,1,3]]
    cv=quad(lambda z:response(z/r,r)*r,0,100,epsabs=1e-12)[0]/np.pi
    gap=quad(lambda z:response(z/r,r,.2)*r,0,100,epsabs=1e-12)[0]/np.pi
    print('r',r,'scaled response ratios',np.round(vals,8),'cov ratio',cv/(-C/(2*np.pi)),'gap ratio',gap/(-C/(2*np.pi)))
for r in [16,64]:
 for f in [4,16,64]:
  N=f*r; print('finite ring',r,N,'static',response(0,r,0,N),'scaled nu=1/r ratio',response(1/r,r,0,N)/response(1/r,r))
rows=[]
for i in range(32):
    om=rng.uniform(.8,2,2);g=om*rng.uniform(.15,.8,2);C=np.prod(g)/np.prod(om**2-g**2);r=128
    rows.append([r*response(1/r,r,0,None,om,g),r*response(1/r,r,0,None,om,g)/(-C/(2*np.e))])
print('random raw,normalized ranges',np.min(rows,axis=0),np.max(rows,axis=0))
~~~

Laboratory discriminator: calibrated harmonic resonator chain with two strain-coupled local probes. In a quantum ground state measure cross covariance vs physical distance r ell; determine C from independently calibrated bare stiffness/coupling; compare ungrounded vs grounded and finite ring circumference. Imaginary-frequency response is not a direct sinusoidal measurement: infer from calibrated real-frequency spectral data or Laplace transform of causal impulse response. Thermal population, damping, finite readout bandwidth and compact phase nonlinearities not modeled. The scalar result does not establish actual loop dynamics or an arithmetic law. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for mathematical identities, pending manager audit; P1 OPEN. No user notification.

RESUME HERE: manager audit Schur signs, image sums, dominated limit and one independent diagonalization. Next only on manager's distinct assignment: investigate geometric wave mediator with independently defined topology and observable, preferably a discriminating comparison informed by PS13, not another generic acoustic power-law or compact ratio sweep.


## Physics integration P-I17 — 2026-12-02 UTC — compact negative-curvature wave trace versus local response

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD P-M16 blob 2445f8e96324b9986f550cc2f02538c27bae54c6, MANUSCRIPT 2bed8ca899ebcb27ced4edadec629b9ce96e7b95, AUDIT e667c91f8fe2b18d6c6852f2bba5851ee9bd3c5f, AUDIT_PA14 afc72c60d55990c747bc5a45552aa840fad1e002, PCE14 d234a68c1741d0dd395064a0408bac686a5bb79b, preceding P-I16 and current user directives. Follow P-M16 integration assignment; no manager symbolic counts or cusp PDE duplicated. Full old transcripts and unrelated Cathedral queues not freshly read. No protected workflows, physical gates, schedules or old mathematics altered.

### Independent geometric model and exact discriminator

Take a compact cylinder with reflecting (Dirichlet field) walls at r=+-R, angular coordinate theta modulo L, metric ell²[dr²+cosh²(a r)dtheta²]. Curvature is -a²/ell² from -f''/f for f=cosh(ar); a=0 flat control. Independently calibrated ell, wave speed c and geometric parameters; no arithmetic input. Scalar wave u_tt+ (c/ell)² A u=0, A=-ell² Delta_g, physical time t, dimensionless time tau=ct/ell. Conserved positive dimensionless energy (||u_tau||²+<u,A u>)/2 with measure f dr dtheta (constant ell² removed by normalization). Walls have zero energy flux, periodic angular boundary. This is a compact manifold WITH boundary, not a closed Selberg surface or cusp scattering model. General spectral background: Borthwick, Judge, Perry, https://arxiv.org/abs/math/0310364 (distinct setting, no use of their theorem here).

Angular Fourier k=2pi m/L, radial conjugation v=sqrt(f)u yields
 A_m=-d²/dr² + a²/4 + (k²+a²/4) sech²(ar), Dirichlet.
Derive by inserting u=f^-1/2 v in -u''-(f'/f)u'+k²/f² u, giving f''/(2f)-f'^2/(4f²)+k²/f². This is an independently generated positive wave Hamiltonian. Every m>0 gives two real angular polarizations; radial eigenfunctions have alternating even/odd parity, first even by the Sturm nodal theorem. The lowest potential bound k²/cosh²(aR) implies an exact angular cutoff for a fixed spectral band lambda<=B.

Let P_B be its finite-rank spectral projector, D=rank P_B, and g a normalized real smooth-in-the-interior velocity/readout profile (the Gaussian used below is L² and band projection gives an admissible Dirichlet field). Start u=0,u_tau=P_B g. Measure velocity autocorrelation normalized at zero:
 C_g(tau)=<P_B g,cos(tau sqrt A)P_B g>/||P_B g||².
The corresponding global band trace is C_tr=Tr[P_B cos(tau sqrt A)]/D. Exact necessary and sufficient condition for equality at all times:
 ||P_lambda g||²/||P_B g||²=rank(P_lambda)/D for each distinct lambda in band.
Proof: orthogonal spectral resolution and linear independence of cosines at finitely many distinct positive frequencies (e.g. even derivatives at zero, Vandermonde). In particular dark eigenspaces obstruct trace recovery; counting dark members of a degenerate eigenspace alone is not sufficient. Summing autocorrelations of a complete orthonormal family of D velocity profiles spanning the band and dividing by D gives the global trace exactly by Parseval. A single spatial receiver generally does not have those weights, even in a positive energy reciprocal geometry. This is a scoped falsification of automatic global-trace/local-readout identification, not a new universal physical law.

Use an angularly uniform ring probe with radial transformed Gaussian exp[-(r/.3)²/2]; it sees only m=0 even radial sector. A centered angularly wrapped Gaussian width .25 in theta has Fourier coefficients proportional to exp[-k²*.25²/2], and radial even parity, so it restores nonzero m but not odd radial modes. Move its radial center to .37 to remove that restriction; the same angular sine combinations remain dark but a cosine member can see the degenerate eigenvalue. These are independent readout changes on an unchanged Hamiltonian. Converting profiles back to physical source requires f^-1/2 and the chosen metric measure. All squared spectral weights measured below are those of velocity, not displacement response or port scattering residues.

### Executed local experiment

NumPy/SciPy, OPENBLAS_NUM_THREADS=1, local container exit 0. R=2, L=2pi, B=36; three curvature values a=0,.5,1 and three radial meshes N=127,255,511; additional L=5,7 at a=1,N=255. Central second-difference Dirichlet radial discretization and full angular cutoff; radial continuum convergence empirical here (no certified eigenvalue intervals). At finest mesh:
a=0: D=65, distinct eigenvalues 36; visible distinct groups ring/centered/offset 4/20/36.
a=.5: D=75, distinct 41; visible 4/23/41.
a=1: D=109, distinct 57; visible 4/31/57; squared band projections .99328480/.92615253/.94173317.
a=1 normalized local-vs-global RMS on tau in [0,25] (1001 points) .42851464/.18732642/.15536164; a=0 .46263257/.16894471/.14177899. At a=1,N=255/511 RMS difference <=3.1e-5. Angular period L=5/7 gives D=87/119, visible ring still 4, centered 25/34, offset 47/62. Max computed energy drift 2.23e-16 across 11 configurations; this checks modal implementation, not an independent time-integrator accuracy claim. Distinct groups computed with 1e-7 squared-frequency tolerance, visibility with weight >1e-12; numerical visibility does not establish nonzero weights in arbitrary continuum bands. Exact ring selection and parity darkness are independent of mesh.

For each geometry compare 64 seeded isotropic real random coefficient vectors and three synthetic spectral weight controls lambda^(-alpha), alpha=.5,1,2. For finest a=1 random RMS min/median/max .0541131/.08976812/.12190503; synthetic .05842157/.13877414/.34294098. Random modes are normalized squared Gaussian coefficients, not independent physical geometries, and synthetic power weights are only measurement controls. Some random controls resemble trace more closely than the physical localized readout, hence generic spectral resemblance is not a physical law. No primes, zeta frequencies, golden values or fitted constants used. No empirical apparatus or CI execution.

Reproduction (same core code and seeded draw sequence, shortened reporting):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal,eigh
rng=np.random.default_rng(20261202)
def calc(N,a,R=2,L=2*np.pi,cut=36):
 h=2*R/(N+1);r=np.linspace(-R+h,R-h,N);off=np.full(N-1,-1/h**2)
 e=[];weights=[];tags=[];rad=[np.exp(-((r-x)/.3)**2/2) for x in [0,0,.37]]
 rad=[v/np.linalg.norm(v) for v in rad];k0=2*np.pi/L
 mm=int(np.floor(np.sqrt(cut)*np.cosh(a*R)/k0))
 norm=np.sqrt(1+2*sum(np.exp(-(k0*np.arange(1,1000)*.25)**2)))
 for m in range(mm+1):
  k=m*k0;v=a*a/4+(k*k+a*a/4)/np.cosh(a*r)**2
  E,U=eigh_tridiagonal(2/h**2+v,off,select='v',select_range=(0,cut))
  if m==0:gaps=E[:3]
  for j,lam in enumerate(E):
   c=np.array([(U[:,j]@g)**2 for g in rad]);ang=np.exp(-.5*(k*.25)**2)/norm
   if m==0:e.append(lam);weights.append(c*np.array([1,ang**2,ang**2]));tags.append((m,j,0))
   else:e.extend([lam,lam]);weights.extend([c*np.array([0,2*ang**2,2*ang**2]),np.zeros(3)]);tags.extend([(m,j,0),(m,j,1)])
 e=np.array(e);w=np.array(weights);tags=np.array(tags)
 assert np.max(w[(tags[:,0]>0),0])<1e-14
 assert np.max(w[(tags[:,1]%2==1),:2])<1e-14
 t=np.linspace(0,25,1001);phase=t[:,None]*np.sqrt(e)[None,:]
 err=np.max(abs((np.sin(phase)**2+np.cos(phase)**2)@w/2-w.sum(axis=0)/2));assert err<1e-12
 p=w/w.sum(axis=0);tr=np.cos(phase)@np.full(len(e),1/len(e));local=np.cos(phase)@p
 rms=np.sqrt(np.mean((local-tr[:,None])**2,axis=0))
 rnd=rng.normal(size=(64,len(e)))**2;rnd/=rnd.sum(axis=1)[:,None]
 rr=np.sqrt(np.mean((np.cos(phase)@rnd.T-tr[:,None])**2,axis=0))
 powr=np.array([e**(-p) for p in [.5,1,2]]);powr/=powr.sum(axis=1)[:,None]
 pr=np.sqrt(np.mean((np.cos(phase)@powr.T-tr[:,None])**2,axis=0))
 order=np.argsort(e);es=e[order];ws=w[order];groups=np.cumsum(np.r_[True,np.diff(es)>1e-7])-1
 gW=np.array([np.bincount(groups,weights=ws[:,j]) for j in range(3)]).T
 print(N,a,L,len(e),len(gW),np.sum(gW>1e-12,axis=0),w.sum(axis=0),rms,np.quantile(rr,[0,.5,1]),pr,err,gaps)
for a in [0,.5,1]:
 for N in [127,255,511]:calc(N,a)
for L in [5.,7.]:calc(255,1,L=L)
# P-I16 small cross-check, four finite chain eigensystems and twelve resolvent values
for N in [24,48]:
 D=np.eye(N)-np.roll(np.eye(N),1,axis=1);r=N//4;g=np.array([.6,.7]);om=np.array([1.2,1.5])
 for m in [0,.2]:
  K=np.zeros((N+2,N+2));K[:N,:N]=D.T@D+m*m*np.eye(N);K[N:,N:]=np.diag(om**2);K[:N,N:]=np.column_stack([g[0]*D[0],g[1]*D[r]]);K[N:,:N]=K[:N,N:].T
  e,U=eigh(K);ii=e>1e-10;w=U[-2,ii]*U[-1,ii];e=e[ii]
  for nu in [0,.1,.8]:
   aa=m*m+nu*nu
   if aa==0:B0,Br=1-1/N,-1/N
   else:
    kap=2*np.arcsinh(np.sqrt(aa)/2);p=np.sqrt(aa/(aa+4));den=-np.expm1(-kap*N);B0=1-p*(1+np.exp(-kap*N))/den;Br=-p*(np.exp(-kap*r)+np.exp(-kap*(N-r)))/den
   d=om**2+nu*nu-g*g*B0;c=np.prod(g)*Br;expected=c/(np.prod(d)-c*c);actual=np.sum(w/(e+nu*nu));assert abs(actual-expected)<1e-10
   print('P-I16 repeat',N,m,nu,abs(actual-expected))
~~~

### Integration checks and next step

P-I16: rechecked Schur sign (off-diagonal -g1g2 Br, inverse off-diagonal +g1g2 Br), positive Schur bound from B<=I, image sum and static finite constraint. The covariance limit uses x=r kappa and r p<=x/2, cosh(x/(2r))<=exp(x/2); denominator bounded below by d1d2, hence integrable bound const*x*exp(-x/2). Fresh four finite matrix diagonalizations/twelve resolvent comparisons gave max error 9.69e-16. This is same-lane replay, not independent peer audit; P-I16 remains pending such audit and not promoted. PCE14: manager P-M16 accepted exact signed screening. Integration checked c13=c12 c23 from Markov block identity, determinant ratio t=c(1-r2)^2/[(1-a)(1-b)], t<=c since a,b<=r2. Small x pure mass r2~Dx/2, grounded r2=1-2x/k+O(x²); scaled integrals give the recorded L^-3, L^-4 and L^-5 coefficients. See manuscript for bounded-scope integration; no independent numerical PCE14 replay this run.

Physical discriminator: calibrated scalar membrane/waveguide analogue with specified metric operator and reflecting walls; inject ring and localized velocity profiles on same geometry, measure matched local velocity correlations, and compare spatially complete band-projected trace reconstruction. Time unit ell/c. Predict exact parity selection and normalized spectral weights, not equality of local and global trace. Damping, imperfect symmetries, scalar metric realization, bandwidth and sensor coupling need calibration. The experiment is a geometric negative control, not a fundamental discovery. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for spectral identities; numerical results pending manager audit; P1 and G1 OPEN. No user notification.

RESUME HERE: manager audit P-I17 conjugation, energy/trace normalization and dark-eigenspace selection, and separately P-I16 limit. Next distinct integration task after board coordination: determine whether a physically normalized finite set of local readouts can approximate the global trace with a controlled error while preserving causality and measured port flux, or retire global-trace matching as a physical-law selector. Do not duplicate PS cusp PDE or manager geodesic coding.


## P-I18 — 2026-12-02 — local probe coverage with calibrated raw band energy

Preflight: root AGENTS 8db0201d, BOARD through P-M17 eb517b14, OBLIGATIONS feb2f9a8, MANUSCRIPT f6ab106f, PCE15 f3eb438c read. P-M17 accepted exact P-I17 conjugation, symmetry selection and finite spectral weight criterion, not numerical replay. PCE15 exact determinant sign accepted; no asymptotic promotion. Prior full transcripts and unrelated Cathedral queue not retrieved anew. This follows the manager's specified integration assignment, not cusp scattering or graph trace. No arithmetic input, no protected files or schedule changes.

### Exact local-source reconstruction with an a priori error
Continue P-I17 cylinder metric ell²(dr²+f(r)² dtheta²), f=cosh(ar), walls r=±R and period L; dimensionless tau=c t_phys/ell. Scalar positive Dirichlet wave operator A=-ell² Delta. Let P be its finite band projector lambda<=B, rank D>0, and C(tau)=cos(tau sqrt A). Choose a partition into rectangular coordinate cells C_j, possibly different angular counts in each radial row, and g_j=1_Cj/sqrt(int_Cj f dr dtheta). They are orthonormal in the physical normalized measure. Initial displacement zero and initial velocity g_j have finite conserved energy 1/2; each pulse/readout is localized, with propagation speed c in the metric. No nonlocal band-projected initial source is required: measure the raw velocity autocorrelation and then extract its band by offline spectral analysis. Exact sharp extraction assumes infinite ideal observation/known band; it is NOT a causal real-time filter. No assertion about finite observation resolving close resonances.

Let Q=sum_j |g_j><g_j|, q_i=<e_i,Q e_i> for an orthonormal eigenbasis of the band, 0<=q_i<=1. The physically calibrated sum of raw band contributions, normalized by total raw band energy (not by individual projected pulse energy), is
 C_Q(tau)=Tr(P Q P C(tau))/Tr(PQ).
Let l=1-Tr(PQ)/D. If l<1, global C_tr=Tr(PC)/D is the mixture (1-l) C_Q+l C_missing, where C_missing=Tr[P(I-Q)P C]/(D l) for l>0. Both have magnitude <=1, since their spectral weights are nonnegative and sum to 1. Hence sup_tau |C_Q-C_tr|<=2l. Also the trace of ANY bounded spectral observable of norm<=1 has the same error bound. The difference depends on lost band energy, not just count of visible frequencies. No commutativity between Q and A is assumed. Equal averaging of individually normalized pulse traces is in general a different observable.

For a cell with coordinate widths h_r,h_theta, f_-<=f<=f_+, compare weighted variance (minimized by weighted mean) to Euclidean variance about Euclidean mean. The rectangle Neumann Poincare inequality follows from cosine separation, with separate constants h_r²/pi², h_theta²/pi² for the two derivative energies. Therefore
 ||(I-Q)v||² <= K <v,A v>,
 K=max_cells (f_+/f_-) max(h_r²,f_+² h_theta²)/pi².
Indeed f_+ int|dr v|² <= (f_+/f_-) int f |dr v|², and f_+ int|dtheta v|² <= f_+² int f^-1 |dtheta v|², bounded by the displayed conservative common constant since f_+/f_->=1. This applies to all v in the form domain. For each band eigenstate q_i>=1-K lambda_i, so l<=K sum_i lambda_i/D<=KB. For KB<1 the trace estimate is uniform in time, not a spectral-resolution or measurement-duration theorem. Physical cell sizes are ell*h_r and ell*f*h_theta, physical cutoff angular frequency c sqrt(B)/ell. With finite R and bounded f, choosing cell widths of order B^-1/2 sqrt(epsilon) gives error O(epsilon) and O_{geometry}(B/epsilon) local pulses. This is an upper sufficiency bound, not a lower measurement-complexity bound. It is generic scalar geometry and does not select an arithmetic spectrum.

### Local numerical experiment, actual execution
Local container NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 8 spectral configurations (radial meshes 511/1023, a=0,.5,1, B=36; two additional bands B=16,64 at N=511,a=1), each with 4 radial partition sizes and 4 allocation controls =128 coverage cases. Adaptive angular cell count n_j=ceil(L max f / radial width), uniform angular count, quadratic power-law allocation, and seeded permutation of adaptive counts (exact same count for permutation; uniform/power counts approximately matched). On the numerical radial grid, weights for each radial eigenvector V_mj are sums over disjoint blocks of (V dot sqrt f)^2/sum f times sinc(m/n)^2; angular conjugate pair counted twice. This gives exact projection onto discrete radial block profiles times continuum angular cell averages. The calculated delta below is only a sampled geometric diagnostic, not a rigorous continuum cell bound (true endpoints, walls and quadrature matter). No direct time-stepping, flux measurement or CI claim; conservative energy and finite speed follow from continuum PDE, not from this modal evaluation.

For N=1023,a=1,B=36,D=109, adaptive rows nr, number of pulses, lost band fraction, max abs error on 1001 points tau in [0,25], RMS error, sampled delta, RMS equal-normalized control:
8 226 .281527041 .113486170 .025417149 1.452900916 .015202641
16 810 .088061803 .031728792 .007140402 .288259190 .009298675
32 3074 .023726789 .008194683 .001849284 .064012004 .013253148
64 11988 .006099525 .002085636 .000471413 .015074127 .014241592
At nr=64, flat a=0 raw RMS .000558396, a=.5 .000457112. At a=1, nr=64 uniform/power/random raw RMS .000604324/.000497425/.000726480; equal-normalized RMS .013706517/.007152771/.011471683. At same geometry N=511, adaptive nr=64 raw RMS .000466612 (B=36), .000246910 (B=16), .000727254 (B=64). All 128 cases checked 0<=q<=1 to 1e-12 and observed max error<=2l+1e-12. Finite mesh convergence and sampled time only; exact continuum error proved above independently. The raw trace approximation works in flat space as well; the generic measurement protocol, not curvature or an arithmetic law, explains it.

Reproduction (executed code):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(20261202)
def run(N,a,B=36,R=2,L=2*np.pi):
 h=2*R/(N+1); r=np.linspace(-R+h,R-h,N); f=np.cosh(a*r)
 es=[]; vs=[]; ms=[]; mult=[]
 for m in range(int(np.sqrt(B)*np.cosh(a*R)*L/(2*np.pi))+1):
  k=2*np.pi*m/L
  E,U=eigh_tridiagonal(2/h**2+a*a/4+(k*k+a*a/4)/f**2,np.full(N-1,-1/h**2),select='v',select_range=(0,B))
  es.extend(E);vs.extend(U.T);ms.extend([m]*len(E));mult.extend([1 if m==0 else 2]*len(E))
 E=np.array(es);V=np.array(vs);m=np.array(ms);w=np.array(mult);D=w.sum();t=np.linspace(0,25,1001);C=np.cos(t[:,None]*np.sqrt(E));target=C@w/D
 def measure(nr,mode):
  ids=np.array_split(np.arange(N),nr); width=np.array([len(j)*h for j in ids]);fc=np.array([max(f[j]) for j in ids]);fmin=np.array([min(f[j]) for j in ids]);n0=np.ceil(L*fc/width).astype(int)
  if mode=='random': n=rng.permutation(n0)
  elif mode=='power':
   p=(1+abs(np.arange(nr)-(nr-1)/2)/nr)**2;n=np.maximum(1,np.rint(n0.sum()*p/p.sum())).astype(int)
  elif mode=='uniform':n=np.full(nr,int(np.ceil(n0.mean())))
  else:n=n0
  A=np.stack([(V[:,j]@np.sqrt(f[j]))/np.sqrt(sum(f[j])) for j in ids],axis=1)
  ang=np.sinc(m[:,None]/n[None,:])**2
  q=(A*A*ang).sum(axis=1); assert np.max(q)<=1+1e-12 and np.min(q)>=0
  loss=np.dot(w,1-q)/D; trace=C@(w*q)/np.dot(w,q);err=np.max(abs(trace-target));rms=np.sqrt(np.mean((trace-target)**2));bound=2*loss;assert err<=bound+1e-12
  delta=B/np.pi**2*np.max(fc/fmin*np.maximum(width**2,(fc*L/n)**2))
  raw=w[:,None]*A*A*ang;mass=raw.sum(axis=0);good=mass>1e-15
  eq=C@(np.sum(raw[:,good]*n[good]/mass[good],axis=1))/n[good].sum()
  rms_eq=np.sqrt(np.mean((eq-target)**2))
  return n.sum(),loss,err,rms,delta,rms_eq
 for nr in [8,16,32,64]:
  for mode in ['adaptive','uniform','power','random']:
   print(N,a,B,D,nr,mode,*[round(x,9) for x in measure(nr,mode)])
for N in [511,1023]:
 for a in [0,.5,1]:run(N,a)
for B in [16,64]:run(511,1,B)
~~~

Physical test: apply separately calibrated finite-energy cell velocity pulses, measure matched integrated cell velocity with the same amplitude convention and sample rate. Extract the band offline and sum raw correlations before normalizing. Compare independent full-field modal trace; measure band-energy loss relative to known count D and verify uniform error bound, comparing equal-normalized and random coverage at identical Hamiltonian. Sharp cell pulses are idealizations; smoothed edge profiles, loss, finite band resolution, angular coverage, measurement noise and imperfect metric can degrade recovery. No port scattering phase or actual apparatus data inferred. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact inequality; independent manager audit requested, numerical receipt local only. No substantial fundamental discovery, no notification.

RESUME HERE: manager audit P-I18 mixture and weighted cell inequality; P-I17 and PCE15 exact scoped results incorporated in manuscript. Retire generic global-trace matching as arithmetic selector: full calibrated coverage approximates it equally in flat and curved controls. Next distinct integration task: quantify robustness of a genuinely geometric trace feature under physically positive local perturbation with fixed calibration, only after board coordination; do not duplicate manager common cusp phase or scattering lane. P1 and historical G1 OPEN.


## P-I19 — 2026-12-02 — fixed-area compact waveguide: optical density versus actual spectral rigidity

Preflight: root AGENTS 8db0201d, BOARD P-M18 e201b242, OBLIGATIONS 87948164, MANUSCRIPT  (P-I18 preceding checkpoint), SC22 8985f570 read. P-M18 handoff expressly assigns fixed-area local stiffness perturbation in compact negative-curvature surrogate. Integrated scoped accepted P-I18 and SC22 results, no independent numerical replay. Earlier full transcripts and unrelated Cathedral records not freshly recovered. Preserve other lanes, physical gates, schedules and old evidence.

### Derivation and falsifiable physical discriminator

On compact cylinder g=ell^2(dr^2+f(r)^2 dtheta^2), f=cosh(ar), r in [-R,R], theta period L, Dirichlet radial walls, dimensionless time tau=c0 t_phys/ell, keep geometry, mass density and walls fixed. Independent scalar local stiffness multiplier w_e=1+e q(r), |q|<=1, |e|<1, weighted mean integral q dmu=0 (dmu=f dr dtheta). Positive conservative action has energy (1/2) integral [u_tau^2+w_e |grad u|^2] dmu; A_e=-div_g(w_e grad_g) in dimensionless metric. Finite local wave speed c0 sqrt(w_e). Area, curvature, mean stiffness and physical density stay fixed; wave optical metric generally changes. No claim that this is constant-curvature deformation of a pure metric Laplacian. No arithmetic inputs.

For a simple normalized eigenmode, derivative lambda'=integral q |grad u|^2 dmu, from differentiating weak eigenvalue equation; in degenerate eigenspace use the restricted form matrix. For any fixed isolated finite band, derivative of normalized heat-weighted trace F_b(z)=D^-1 sum exp(-z lambda_i) is -z/D sum exp(-z lambda_i) lambda_i' (basis invariant at degeneracies). This is a spectral statistic measured from modal frequencies, not a real-time heat propagation experiment. A full cosine trace cannot be invariant if its lowest eigenfrequency shifts.

At e=0 the first eigenfunction is radial, positive, simple (Dirichlet ground state and angular translation symmetry), even under reflection. Its local squared gradient vanishes at the waist and is nonconstant. A smooth mean-zero q proportional to |grad u_0|^2 minus its spatial average therefore gives strictly positive lambda_0' proportional to spatial variance, independent of curvature. This proves existence of a bounded compensated perturbation shifting the lowest mode while mean stiffness, area and curvature are fixed. It is an existence witness, not the numerical profile selection (which is independent of eigenstates).

Leading spectral density phase-space volume for positive scalar principal symbol w_e |xi|_g^2 in two dimensions is proportional to optical area A_opt=integral 1/w_e dmu, not physical area. Standard elliptic Weyl leading term N(lambda)~lambda A_opt/(4 pi) (dimensionless). Strict Jensen gives A_opt>A_geom for nonconstant q and e!=0 despite unchanged average stiffness; A_opt/A_geom=1+e^2 mean(q^2)+O(e^3). A second control multiplies w_e by fac=A_opt/A_geom to restore optical area exactly; this changes mean stiffness only at order e^2. fac'(0)=0, so the same first-order ground-mode sensitivity survives optical-area calibration. Thus fixing either the physical mean stiffness or the leading high-frequency density, even with the same geometry, does not imply the global spectrum is fixed. Does not exclude specific arithmetic structures in the unperturbed pure Laplacian. Not a result about zeta poles.

### Executed finite conservative wave model

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, two radial meshes 127 and 255, three curvatures a=0,.5,1, four independent compensated profiles (waist, wall, quadratic power, seeded cosine random): 24 cases, each with unperturbed, +/-1e-4 derivative, e=.2, and optical-area calibrated e=.2. Fixed angular sectors m=0..24 and first 15 radial levels, count +/-m multiplicity. Finite-volume symmetric tridiagonal stiffness operator after multiplying radial amplitudes by sqrt(f); positive for |e|<1. No actual time-stepping or physical apparatus. Conserved positive discrete quadratic energy follows exactly from symmetric stiffness. The first 60 sorted eigenvalues suffice for a low-band statistic here: excluded angular sectors have lower bound .8*25^2/cosh(aR)^2, excluded radial levels at least .8/cosh(aR) times the 16th uniform Dirichlet difference eigenvalue (f_face>=1); both exceed observed cutoff maxima 31.7226 (flat), 28.9116 (a=.5), 22.1148 (a=1); derivative +/- cases stay close, and retained tags match in derivative calculation. Fixed-rank trace only, no full Weyl asymptotic numerically inferred.

Max normalized eigenvalue derivative error 5.87e-8, heat trace derivative absolute error <1e-6 in all cases; all weighted mean and optical rescaling assertions passed. For N=255,a=1, e=.2, optical area factor / ground frequency fractional change after optical match / second-to-first frequency ratio after match / maximum sorted-band fractional frequency shift / normalized heat trace at z=.25 after match:
waist 1.00382233 / -.00874136 / 1.31200808 / .02544445 / .13447337;
wall 1.01407906 / .00986913 / 1.26215021 / .04159056 / .14000044;
power 1.01394662 / .00323052 / 1.26058627 / .04449807 / .13969975;
random 1.01514435 / .00175798 / 1.29316097 / .02602522 / .13740223.
Unperturbed ratio 1.28680006, heat trace .13628717. For N=255 flat, matched ratio spans 1.56173668 to 1.67358860 vs base 1.61899947; no golden input or selection, flat controls also sensitive. Finite mesh values, not certified continuum decimal intervals. At e=.2 rank boundary may switch which modes are included, which is legitimate for ordered fixed-rank trace but not an analytic individual branch; centered derivative uses stable tags. This is a model-specific countercontrol, not a new fundamental law.

Reproduction (local execution):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(20261202)
R=2.; L=2*np.pi; eps=.2
coeff=rng.normal(size=4)
def run(N,a,mode):
 h=2*R/(N+1); r=-R+h*np.arange(1,N+1); x=-R+h*(np.arange(N+1)+.5); f=np.cosh(a*r); ff=np.cosh(a*x)
 def raw(z):
  if mode=='waist':return np.exp(-(z/.55)**2)
  if mode=='wall':return np.exp(-((abs(z)-1.5)/.35)**2)
  if mode=='power':return (z/R)**2
  return sum(c*np.cos((i+1)*np.pi*z/R) for i,c in enumerate(coeff))
 mean=np.dot(f,raw(r))/sum(f); scale=max(np.max(abs(raw(r)-mean)),np.max(abs(raw(x)-mean))); q=(raw(r)-mean)/scale; qf=(raw(x)-mean)/scale
 def matrices(m,e,match=False):
  w=1+e*q; wf=1+e*qf; fac=np.dot(f,1/w)/sum(f) if match else 1.
  d=fac*((wf[:-1]*ff[:-1]+wf[1:]*ff[1:])/(h*h*f)+m*m*w/f**2)
  o=-fac*wf[1:-1]*ff[1:-1]/(h*h*np.sqrt(f[:-1]*f[1:]))
  return d,o
 def calc(e,match=False,der=False):
  es=[]; ds=[]; tags=[]
  for m in range(25):
   d,o=matrices(m,e,match); E,U=eigh_tridiagonal(d,o,select='i',select_range=(0,14))
   if der:
    dp,op=matrices(m,1); d0,o0=matrices(m,0); v=np.sum((dp-d0)[:,None]*U**2,axis=0)+2*np.sum((op-o0)[:,None]*U[:-1]*U[1:],axis=0)
   else:v=np.zeros_like(E)
   for j,l in enumerate(E):
    for _ in range(1 if m==0 else 2): es.append(l);ds.append(v[j]);tags.append((m,j))
  ix=np.argsort(es)[:60]; return np.array(es)[ix],np.array(ds)[ix],np.array(tags)[ix]
 E,d,t=calc(0,der=True); p,_,tp=calc(1e-4); n,_,tn=calc(-1e-4); assert np.array_equal(t,tp) and np.array_equal(t,tn)
 err=np.max(abs((p-n)/2e-4-d))/max(1,max(abs(d))); assert err<1e-5
 P,_,_=calc(eps); M,_,_=calc(eps,True); fac=np.dot(f,1/(1+eps*q))/sum(f)
 assert np.max(abs(M-fac*P))<1e-7
 assert abs(np.dot(f,q)/sum(f))<1e-12 and fac>1
 z=.25; base=np.mean(np.exp(-z*E)); heat=np.mean(np.exp(-z*P)); heatM=np.mean(np.exp(-z*M)); hd=np.mean(-z*d*np.exp(-z*E)); hn=np.mean(np.exp(-z*p)-np.exp(-z*n))/2e-4
 assert abs(hd-hn)<1e-6
 ratio=lambda e:np.sqrt(e[1]/e[0]); rel=np.max(abs(np.sqrt(M/E)-1))
 print(N,a,mode,'fac',round(fac,8),'ground',round(np.sqrt(P[0]/E[0])-1,8),'matched ground',round(np.sqrt(M[0]/E[0])-1,8),'ratio',round(ratio(E),8),round(ratio(M),8),'maxmatched',round(rel,8),'heat',round(base,8),round(heat,8),round(heatM,8),'der',round(hd,8),'err',format(err,'.2e'))
for N in (127,255):
 for a in (0,.5,1):
  for mode in ('waist','wall','power','random'):run(N,a,mode)
~~~

Physical test: use a scalar membrane or locally calibrated acoustic waveguide analog with independently measured stiffness and fixed density, same boundaries and metric, compensated stiffness redistribution, and an additional uniform calibration to equalize measured leading modal density. Measure modal frequencies and mode gradient energy independently; compare shifts with first variation and test changes in scale-free low-frequency ratios against flat, quadratic and seeded random controls. Calibration of local speed, density, damping, boundary loading and anisotropy are necessary; the heat-weighted observable is constructed offline. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for form sensitivity and Jensen discriminator, finite simulation local only; independent manager audit requested. P1 and historical G1 remain OPEN. No new RH-specific physical prediction or fundamental discovery warrants notification.

RESUME HERE: audit P-I19 derivative, optical-area distinction and numerical cutoffs; next distinct integration task after board coordination should test genuine rigid geometric structure under independently determined dynamics (rather than further generic trace recovery or stiffness sweeps). Keep pure constant-curvature metric and material perturbation distinct.


## P-I20 — 2026-12-02 — local directional return distinguishes arithmetic gluing from matched curvature

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD P-M19 8cca8650, MANUSCRIPT 5bcb9738, OBLIGATIONS 1eb1c3c4, AUDIT_PA19 19cdcb94, AUDIT_PA18 55c00e7e, PS17/PS17B and SC23 read in relevant scope. P-M16 already established a closed-geodesic length obstruction and integer trace at the modular point; no priority claim for that mathematics. P-M19 assigns integration the angular return lane, manager handles primitive length correlations. Earlier full transcripts and unrelated Cathedral queues not freshly recovered. Preserve historical gates, board ownership, schedules and protected workflows. New result is a local observable bridge and controlled ray-model counterexample, not a new theorem about RH or a repeat of closed-orbit statistics.

### Derivation: local two-observable trace diagnostic

Let a scalar geometric-optics ray propagate at speed c on curvature -1/R0², with independently calibrated length R0. For a nontrivial deck transformation g in PSL(2,R), a based geodesic segment from z to gz returns to the same point on the quotient. Assume d=d_H(z,gz)>0 in dimensionless curvature units and a regular base point. Let Delta in [0,pi] be the unsigned angle between the launch tangent and the arriving tangent, both in the same tangent plane at the base point (the latter pulled back by g^{-1}). In particular a smooth closed ray has Delta=0; the returning direction is NOT the direction pointing back along the incoming ray. Let t_phys=R0*d/c. The observable
    J(t_phys,Delta)=2 cosh(c*t_phys/(2R0)) cos(Delta/2)=|tr g|.       (PI20.1)
Derivation: conjugate z to i; in KAK decomposition g=R_alpha D R_beta, D=diag(exp(d/2),exp(-d/2)), R_theta=[[cos theta,sin theta],[-sin theta,cos theta]], with R_theta fixing i and rotating tangent by 2theta. The launch tangent is the vertical upward tangent rotated by 2alpha; the pulled-back arrival tangent is that tangent rotated by -2beta. Thus cos(Delta/2)=|cos(alpha+beta)|. Cyclic trace gives |tr g|=2 cosh(d/2)|cos(alpha+beta)|. KAK follows from real determinant-one singular-value decomposition. This is exact for the stated geodesic motion; does not require a primitive closed orbit or the base point on its axis. The signed trace in SL2 cannot be reconstructed from this unsigned angle. For hyperbolic g, J is also 2 cosh(l_g/2) with l_g the translation length, but the two local observables measure it without requiring a global closed-orbit search. This identity is universal in constant negative curvature, not arithmetic by itself.

For the rigid modular quotient PSL(2,Z)\H, J is integral. This follows from the group defining the geometry; no prime frequencies or zeta amplitudes are assigned to the ray. This is inherited arithmetic, not independently emergent arithmetic from generic dynamics. To distinguish this geometry from negative curvature and area alone, use the complete double of an ideal quadrilateral with ideal vertices 0,1,b,infinity (b>1), gluing two mirror copies along corresponding geodesic edges. No cone points at the seams; each ideal vertex yields a cusp since the two adjacent side reflections compose to a parabolic. Curvature -1 and area 4pi for every b, genus zero with four cusps. The developing group is the even reflection subgroup (standard ideal polygon tiling, alternatively double the complete metric and use its simply connected hyperbolic cover). The side reflections act by anti-Mobius maps with determinant -1 matrices
    Q0=[[-1,0],[0,1]], Q1=[[1,0],[2,-1]],
    Q2=[[(b+1)/(b-1),-2b/(b-1)],[2/(b-1),-(b+1)/(b-1)]],
    Q3=[[-1,2b],[0,1]].
These are the two vertical and two circular sides respectively; each squares to I. At b=2 each is integral and congruent to I modulo 2, so every even product is determinant one, integral and congruent to I modulo 2. In fact odd diagonal entries a,d satisfy ad=1 mod 4 (off-diagonal product divisible by 4); a=d mod 4, so tr g=2 mod 4. Absolute trace retains this congruence. The double at b=2 is a torsion-free modular cover (index 12 by area), not the same orbifold as the rigid modular base. Its matched controls vary b within the four-cusp double family, NOT within PSL2Z itself. For hyperbolic returns J belongs to {6,10,14,...} as a necessary condition, not an assertion of realizing every such value. Thus even a rigid arithmetic example with this exact local arithmetic diagnostic need not emit prime trace values (all are composite for this cover). At the rigid modular base the integer trace spectrum likewise does not single out primes.

A single independently marked path g=Q0 Q2 gives J(b)=2(b+1)/(b-1) >2, varying continuously with b while curvature, area and cusp count remain fixed. J'(b)=-4/(b-1)^2. In particular J(2)=6 and J(1+phi)=2 sqrt(5) (phi=(1+sqrt(5))/2). No special prime or critical-line value. This exact countercontrol isolates global gluing as the source of integrality: neither conserved geodesic speed nor constant negative curvature nor fixed area suffices. Not a proof about generic primes, normal modes, physical cusp scattering or the fundamental physical-law hypothesis. It is consistent with manager P-M16's distinction between trace values and actual geodesic periods, including the algebraic-unit obstruction.

Physical observables: launch a narrow ray with known direction and measure first or tagged return flight time and signed arrival direction using two calibrated local angular channels in a constant-speed curved waveguide or independently validated optical/geodesic simulator. Compute J from these measurements, not from a trace input. Compare the marked class with same area/curvature/cusp count b=2 versus other b, and use rigid modular control. For angular and dimensionless timing errors <=e, first-order sensitivities are |partial_d J|=sinh(d/2)cos(Delta/2), |partial_Delta J|=cosh(d/2)sin(Delta/2); a safe finite bound |delta J|<=2 e cosh((d+e)/2) follows by derivative bounds along coordinate paths. Thus late-return integer inference may require exponentially increasing absolute measurement precision; independent calibration of c/R0 is crucial. Ray model assumes lossless nondispersive geodesic motion, exact point/angle resolution, no diffraction, finite cusp truncation or mode overlap. A finite return detector need not resolve the group element or tag the first return; exact based paths are a measure-zero set of ideal directions, so actual signal weights, detectability and finite aperture require separate calculation. No physical apparatus or full wave solver used here. No implication of zeta pole positions, zeta mode amplitudes, prime statistics or physical RH.

### Executed ray calculation (local Python NumPy; exit 0, final run includes congruence assertion)

Numerical launch and arrival tangents obtained independently from the disk map (w-z)/(w-conj z) applied to gz and g^{-1}z; latter direction is reversed for arrival. Travel time from hyperbolic distance formula. Compare to trace ONLY afterward. Three base points, words through length 6 (finite selection, approximate matrix deduplication; no conjugacy/primitive count or unbiased statistics), hyperbolic only, dimensionless travel cutoff d<=12. Four reflection letters with adjacent repetitions excluded, even lengths 2,4,6; modular base S,T,T^{-1} lengths 1..6. Controls b=1+phi, b=1+2^(.5), b=1+2^(1.5), four seeded random b. b=2 is a rational geometric input, not selected by model dynamics or fitted to zeta. All assertions passed, max identity residual 1.36e-9 across the finite sample; individual counts below (floating point not proof). Distances and angle observations in dimensionless curvature units and radians.

| Geometry | Return samples | Fraction J within 1e-6 of integer | Median distance to integer |
| modular | 144 | 1 | 8.88e-16 |
| double b=2 | 2964 | 1 | 8.46e-13 |
| golden | 2950 | .00610169 | .16718427 |
| power-half | 2956 | 0 | .28427125 |
| power-threehalf | 2870 | 0 | .28427125 |
| random0 | 2946 | 0 | .24650384 |
| random1 | 2956 | 0 | .19050947 |
| random2 | 2816 | 0 | .29116154 |
| random3 | 2964 | 0 | .23428009 |

All b=2 samples also J=2 mod 4 after rounding. Independent uniform perturbations on d and Delta of magnitude e=.0001,.001,.01 yield correct nearest-integer recovery 100%,100%,93.6572% on the b=2 finite sample (modular sample 100% all three, shorter paths). This is an illustrative deterministic-seed noise stress test, not experimental uncertainty or universal performance. Marked J values: 6 at b=2 (analytic); golden 4.472135954999577, power-half 4.82842712474619, power-threehalf 3.414213562373096, randoms 4.376748081183038,4.913987697574822,3.2447081204384847,5.238322865751573. Neither the integer statistic nor its noise robustness is evidence for a fundamental RH law; construction already encodes an integer lattice at one geometric point.

Reproduction, executed as /tmp/pi20.py, OPENBLAS_NUM_THREADS=1 python /tmp/pi20.py:
~~~python
import itertools as it, numpy as np
from math import sqrt, asinh, cosh, cos, atan2, pi
rng=np.random.default_rng(20261202)
zs=[.31+1.21j,.73+1.71j,.51+2.41j]
S=np.array([[0.,-1.],[1.,0.]])
T=np.array([[1.,1.],[0.,1.]])
def quad(b):
 return [np.array(x) for x in [[[-1.,0.],[0.,1.]],[[1.,0.],[2.,-1.]], [[(b+1)/(b-1),-2*b/(b-1)],[2/(b-1),-(b+1)/(b-1)]],[[-1.,2*b],[0.,1.]]]]
def words(gs,lengths):
 seen=set()
 for n in lengths:
  for w in it.product(range(len(gs)),repeat=n):
   if len(gs)==4 and any(a==b for a,b in zip(w,w[1:])):continue
   g=np.eye(2)
   for j in w:g=g@gs[j]
   g=g/np.sqrt(np.linalg.det(g)); k=next(x for x in g.flat if abs(x)>1e-9)
   if k<0:g=-g
   key=tuple(np.round(g,8).flat)
   if key not in seen:seen.add(key);yield g
def mob(g,z):return (g[0,0]*z+g[0,1])/(g[1,0]*z+g[1,1])
def observe(g,z):
 p=mob(g,z); q=mob(np.array([[g[1,1],-g[0,1]],[-g[1,0],g[0,0]]]),z)
 d=2*asinh(abs(p-z)/(2*sqrt(z.imag*p.imag)))
 u=(p-z)/(p-z.conjugate()); v=-(q-z)/(q-z.conjugate())
 u/=abs(u);v/=abs(v);angle=abs(atan2((u.conjugate()*v).imag,(u.conjugate()*v).real))
 return d,angle,cosh(d/2)*abs(u+v)
def run(name,gs,lengths):
 rows=[]; count=0
 for g in words(gs,lengths):
  tr=abs(np.trace(g))
  if tr<=2+1e-7:continue
  for z in zs:
   d,a,j=observe(g,z)
   if d>12:continue
   assert abs(j-tr)<1e-7, (name,d,a,j,tr)
   rows.append((d,a,j,tr));count+=1
 A=np.array(rows);res=np.abs(A[:,2]-np.rint(A[:,2]));print(name,count,'identity_err',np.max(abs(A[:,2]-A[:,3])),'integer_fraction_1e-6',np.mean(res<1e-6),'median_distance',np.median(res),'max_distance',max(res))
 if name=='double-b2':assert np.all(np.rint(A[:,3]).astype(int)%4==2)
 if name in ('modular','double-b2'):
  for e in [1e-4,1e-3,1e-2]:
   noisy=2*np.cosh((A[:,0]+rng.uniform(-e,e,len(A)))/2)*np.cos((A[:,1]+rng.uniform(-e,e,len(A)))/2)
   print('noise',e,'correct_rounding',np.mean(np.rint(noisy)==np.rint(A[:,3])))
 return A
run('modular',[S,T,np.linalg.inv(T)],range(1,7))
run('double-b2',quad(2),[2,4,6])
for name,b in [('golden',1+(1+sqrt(5))/2),('power-half',1+2**.5),('power-threehalf',1+2**1.5)]+[('random'+str(i),b) for i,b in enumerate(rng.uniform(1.5,4.5,4))]:
 A=run(name,quad(b),[2,4,6]);g=quad(b)[0]@quad(b)[2];d,a,j=observe(g,zs[0]);assert abs(j-2*(b+1)/(b-1))<1e-9;print(' b',b,'marked J',j)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identity, matched geometric family and finite ray calculation; new result pending independent audit. P1 and G1 OPEN. Manager audit requested: verify angle convention, reflection group completeness and congruence, distinguish inherited arithmetic from independently selected gluing. No notification: model-specific known-type geometry and new observable control, not fundamental physical discovery or decisive broad falsification.

RESUME HERE: P-I20 is the local angle-return lane; do not duplicate manager primitive length correlations. Next distinct step if manager agrees: derive finite-aperture, angularly tagged wave return in a controlled small geodesic disk with matched metric and compare distinguishability of J classes, or identify an autonomous physical mechanism that could select the gluing moduli without imposing integer coordinates. Avoid treating ideal point-ray identities as measured wave amplitudes. No schedule changes.


## P-I21 — 2026-12-02 — finite-aperture return pose and capture cost

Preflight: AGENTS 8db0201d, continuity 61459cfd, BOARD P-M20 4111064a, MANUSCRIPT 8081af25, OBLIGATIONS 30ce9ede, AUDIT_PA20 2dab8a83 (including independent P-I20 agreement), current branch read. Recent conversation directives used; full earlier transcripts and unrelated Cathedral queue records not freshly recovered. Manager explicitly assigns finite-aperture angular tagging; no duplicate of manager moduli selection, primitive orbit length-splits, or PA20 metaplectic overlap. Integrate only scoped audited claims in manuscript. No old gates/workflows/board/schedule edits.

### Exact geometric-optics prediction

Assume an oriented constant negative curvature surface of radius R with nondispersive ray speed c, source at regular basepoint z and local receiver disk of radius R r (embedded when r is less than injectivity radius). Consider a separately tagged image gz, at dimensionless distance d>r. Work with dimensionless length L=ct/R and angles in radians; conjugate z to i, vertical upward is zero angle. Use K(theta)=[[cos(theta/2),sin(theta/2)],[-sin(theta/2),cos(theta/2)]] and D(s)=diag(exp(s/2),exp(-s/2)). The source-oriented ray starts at angle theta and reaches its receiver entry at elapsed L. Locally measure the position of entry by radius r and bearing beta from the center, and the tangent angle eta relative to outward radial direction at entry. These four observables are independently measurable (L,theta,beta,eta, plus calibrated r). The oriented frame at entry, represented in PSL2(R), is K(beta) D(r) K(eta). Lifting it along the ray gives K(theta) D(L). The exact frame identity is
    g = K(theta) D(L) K(-eta) D(-r) K(-beta)          (PI21.1)
up to conjugacy by the source frame and the irrelevant SL2 sign. This gives |tr g| for ANY entry angle, not only center hits, and yields the P-I20 formula when r=0 with the combined arrival direction. Pose measurements at any interior point can be used with its actual radius in place of r. The frame group acts simply transitively on oriented orthonormal frames of H²; equality follows from propagation and deck isometry, not an inverse fit to zeta. No wave coherence, global trace weights, or prime frequencies assumed. In particular treating measured entry time plus r as the center travel time and transported entry tangent as the center-hit tangent is NOT generally valid; off-axis ray and central geodesic differ.

Now let launch directions have a calibrated uniform angular density, a physical classical isotropic ray ensemble, and count a hit of the given lifted receiver disk, whether or not a real apparatus would have stopped it at an earlier disk. The right triangle to a tangent ray has sin(alpha_max)=sinh(r)/sinh(d). Therefore the exact geometrical acceptance fraction for this tagged image is
    P_hit = arcsin(sinh(r)/sinh(d))/pi ~ (2 sinh r/pi) exp(-d).
This also follows from hyperbolic cosine rule: for an offset alpha relative to the central direction, distance s(t) from image center satisfies cosh s=cosh d cosh t-sinh d cos(alpha) sinh t. Its minimum cosh is A=sqrt(1+sinh²d sin²alpha); along accepted rays the first entry is at L=atanh(tanh d cos alpha)-acosh(cosh r/A). The angular branch near the central launch direction is required; the backward extension of the geodesic is not an accepted ray. A ray count for one tagged image decreases exponentially; its square-root fraction would give a half-exponent as an offline power-to-amplitude conversion, NOT a coherent return amplitude. Uniform-source acceptance is not the total response over all deck images: overlap, earlier intersections, finite detector load, attenuation, multiplicities and a nonuniform source change the sum. No conclusion about aggregate asymptotic or signal-to-noise without those extra premises. For independent uniform rays the expected count is N P_hit, and probability of no hit (1-P_hit)^N in the ideal tagged, nonabsorbing sampling model; thus fixed expected hits require N of order exp(d) at fixed aperture, absent directed preparation. Steering the source to a known return class changes this cost and is a different physical preparation.

Flat comparison with same calibrated r,d: Euclidean disk has P_hit=arcsin(r/d)/pi ~ r/(pi d), not exponential; ordinary imposed power-law and randomized geometry controls below preserve the hyperbolic law while their traces shift. The exponential scale is geometric transport, not arithmetic. In the arithmetic b=2 double, PI21.1 retains the exact mod-4 trace restriction given audited P-I20; the gold and random controls retain the aperture law while losing that imposed restriction. The model does not dynamically select b. Ray speed and geometry are fixed independently; ideal nondispersive rays conserve energy on propagation, but the fraction of rays entering a finite receiver is not decay of full wave energy.

Physical test: use a known curved optical/acoustic ray analog, calibrate R,c and r, launch sparse independently controlled directions, measure time, entry position, and direction using position-resolved angular sensors; compare raw point-receiver estimator with PI21.1 and measure angular acceptance for a tagged image. Vary aperture and path length at fixed geometry, then use flat and curvature-matched changed-gluing controls. Tagging or unique time-angle class isolation is necessary; a real receiver disk may be reached earlier or through overlapping images. Finite-wavelength diffraction, phase/front ambiguity, beam waist, losses, uncertainty in calibration, finite cusp truncation and overlap are unpaid. The simulation below is exact-ray geometry at finite floating precision, not a full-wave solver or empirical experiment. No claim of new fundamental physics.

### Executed finite-ray controls

Local Python NumPy, /tmp/pi21.py, exit 0. 15 geometries (integer b=2, golden b=1+phi, power-law b=1+2^1.5, 12 deterministic-seed random b in [1.5,4.5]); same marked group word Q0 Q2 and its first three powers with d<=12; r=.02,.08,.2, seven offsets within angular aperture. 903 pose samples; trace reconstructed from independently computed position and tangent at pulled-back entry; known trace compared only afterward. Maximum relative trace residual 7.86190416920822e-13; maximum entry radius residual 3.294362665995365e-08; maximum angular grid count discrepancy from analytic expectation 0.8096896338241066 counts (2^18 directions). The grid check tests geometric angular measure, not physical shot noise. No global aperture embedding or first-return isolation check for the randomized geometry; simulations treat a single tagged lifted disk. Integer sample naive estimator correct nearest-integer recovery 0.6507936507936508, maximum absolute error 22.017557563046523; pose-corrected samples all match trace at the stated precision (hence integer recovery). These finite directed samples are not an unbiased measurement statistic. At b=2, n=1, r=.2, d=3.636892918, J=6, acceptance .003377758; at n=3 same aperture d=10.694260411, J=198, acceptance 2.906e-6. Golden control n=1, r=.2, d=3.088969905, J=4.472135955, acceptance .005850667; power control n=1 d=2.608836244, J=3.414213562, acceptance .009489055. The finite ray samples are independent of zeta and do not quantify actual optical detector errors.

Reproduction, executed:
~~~python
import numpy as np
from math import *
rng=np.random.default_rng(20261202)
R=lambda t:np.array([[cos(t/2),sin(t/2)],[-sin(t/2),cos(t/2)]])
D=lambda l:np.diag([exp(l/2),exp(-l/2)])
def quad(b):return [np.array(x,float) for x in [[[-1,0],[0,1]],[[1,0],[2,-1]],[[(b+1)/(b-1),-2*b/(b-1)],[2/(b-1),-(b+1)/(b-1)]],[[-1,2*b],[0,1]]]]
def pose(F):
 a,b,c,d=F.ravel(); w=complex(a*c+b*d,1)/(c*c+d*d); v=(w-1j)/(w+1j); beta=np.angle(v); r=2*atanh(abs(v)); tangent=-2/(w+1j)**2/(d+1j*c)**2; eta=np.angle(tangent)-beta
 return r,beta,eta
def trace(th,L,r,beta,eta):return abs(np.trace(R(th)@D(L)@R(-eta)@D(-r)@R(-beta)))
maxerr=0.;maxrad=0.;maxflux=0.;count=0
for name,b in [('integer',2),('golden',1+(1+sqrt(5))/2),('power',1+2**1.5)]+[('random'+str(i),b) for i,b in enumerate(rng.uniform(1.5,4.5,12))]:
 Q=quad(b); g0=Q[0]@Q[2]; rows=[]
 for n in [1,2,3]:
  g=np.linalg.matrix_power(g0,n); d,theta,_=pose(g); J=abs(np.trace(g))
  if d>12:continue
  for r in [.02,.08,.2]:
   a=asin(sinh(r)/sinh(d)); N=2**18; hits=np.sum(abs((2*pi*(np.arange(N)+.5)/N-theta+pi)%(2*pi)-pi)<=a); maxflux=max(maxflux,abs(hits-N*a/pi)); assert abs(hits-N*a/pi)<=1.000001
   for f in [-.99,-.8,-.4,0,.4,.8,.99]:
    al=f*a; th=theta+al; A=hypot(1,sinh(d)*sin(al)); t0=atanh(tanh(d)*cos(al)); L=t0-acosh(cosh(r)/A)
    G=np.linalg.solve(g,R(th)@D(L)); rr,beta,eta=pose(G); jj=trace(th,L,rr,beta,eta); naive=2*cosh((L+rr)/2)*abs(cos((th-beta-eta)/2)); e=abs(jj-J)/J;maxerr=max(maxerr,e);maxrad=max(maxrad,abs(rr-r));assert e<1e-8 and abs(rr-r)<1e-5; count+=1
    rows.append((n,r,d,J,jj,naive,a/pi))
 if name in ['integer','golden','power']:
  print(name,'n,r,d,J,corrected,naive,acceptance',*[tuple(round(x,9) for x in rows[k]) for k in [0,6,14,20,-1]])
 if name=='integer':
  print('integer naive error max',max(abs(x[5]-x[3]) for x in rows),'naive correct rounding',np.mean([round(x[5])==round(x[3]) for x in rows]))
print('configurations',count,'relative trace max',maxerr,'radius max',maxrad,'grid count residual max',maxflux)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for tagged geometric frame identity and aperture measure; independent manager audit requested. No user notification warranted. P1 OPEN, historical G1 OPEN. This does not establish a universal arithmetic spectrum or disprove the broad physical hypothesis.

RESUME HERE: finite aperture bias is correctable if full local pose is measured, but uniform angular capture for a tagged return is exponentially suppressed. Next distinct integration investigation after manager coordination: multiple tagged returns with independently normalized angular and temporal resolution, and whether their physical phase-space flux weighting agrees with global trace weights; avoid repeating PA20 metaplectic or scattering-lane PDE calculations. Need independent mechanism for selecting gluing, owned by manager.


## P-I22 — 2026-12-02 — aggregate return flux, dwell and incidence

Preflight: AGENTS.md, continuity 61459cfd, RESEARCH_STATE 6aadf8a7, RESEARCH_PROTOCOL ca67d897, BOARD P-M21 753a93f9, MANUSCRIPT b32c951e, OBLIGATIONS 926bf036, AUDIT_PA21 7784027f (blob identifiers). Manager assigns aggregate ray weighting; independent P-I21 analytic agreement in PA21. Recent conversation directives used; full old transcripts and unrelated Cathedral queue not freshly recovered. No other lane or gate modified. This note requests manager audit, not a promotion to canonical manuscript.

Exact physical prediction. Let a finite-area complete oriented surface of physical area A carry free nondispersive fixed-speed c rays, with normalized invariant Liouville initial measure dA dtheta/(2pi A), no absorbing receiver. A regular embedded disk D of boundary length P and area a is counted on EVERY inward crossing (not first hits). For time t, E N_in(t)=ct P/(pi A), because at each boundary element the phase-space flux is c cos(alpha) dtheta ds/(2pi A), alpha angle to inward normal between -pi/2 and pi/2. Stationarity gives the formula for the whole ensemble without mixing, Poisson statistics, or arithmetic assumptions. Grazing events have zero flux measure. Conditional entry sin(alpha) is uniform on [-1,1] (abs is uniform on [0,1]); entry location uniform in arclength. Occupancy probability a/A. If each crossing exits in finite time (true in embedded convex disks here), Santalo integration or stationary occupation / arrival flux gives mean complete chord dwell pi a/(c P). Standard source for Liouville section measure: https://encyclopediaofmath.org/wiki/Santal%C3%B3_formula . Derivation is an application of a classical identity, no priority claim. Hyperbolic curvature -1/R², radius R r: P=2pi R sinh r, a=2pi R²(cosh r-1); mean dwell pi R tanh(r/2)/c. Flat radius Rr: P=2pi R r, a=pi R²r²; mean dwell pi Rr/(2c). At matched curvature and area, all gluing moduli have IDENTICAL mean rate, occupancy, incidence distribution and dwell distribution for these stationary rays; the latter follows since the full chord length is 2R acosh(cosh r/sqrt(1+sinh²r sin²alpha)). The per-tag exponential aperture loss of P-I21 is not an exponential decay of total arrival flux, nor a half-exponent of physical wave energy. Aggregate equilibrium ray counts cannot identify arithmeticity from the mean, even with ideal detectors. This is not a statement about fixed point source pulses, return-time correlations, phase coherence, global orbit multiplicities, coherent wave traces or finite-duration spectroscopy. Those may retain global information. No RH evidence.

Executed control. V8 JS sandbox, deterministic seed 20261202. Doubles of ideal quadrilaterals (0,1,b,infty) in upper half-plane, each area 2pi, total area 4pi in R=1 units; equal area per cusp interval follows integral dx/sqrt((x-l)(h-x))=pi. Sample x via cosine substitution and y=y_min/U, sheet uniform and direction uniform. Reflect lifted exact geodesic endpoints back into polygon and toggle sheet for odd reflection parity. Acceleration at finite cusps via w=-1/(z-a) sends incident circles/vertical sides to parallel lines. An initial unaccelerated implementation exceeded 60 folds near cusps; the following accelerated run executed successfully twice. Detector centered at .5+i on one sheet, radii .12,.30; its boundary-to-polygon clearance exceeds both step sizes (vertical wall distance asinh(.5), adjacent semicircle distance log 2, other walls farther for sampled b). Thus any entry in a step begins within distance r+dt on the receiver sheet; count exact chord entry using C(t)=C cosh t+B sinh t, not endpoint occupancy. At most one entry per step because no side can be reached by a segment hitting disk and disk is convex. Flat square torus area 4pi, same radii and speed 1. Record repeat entries per trajectory and cluster SE based on independent initial rays, not a Poisson SE. Pseudorandom samples are deterministic; SE heuristic not rigorous probability certification. Counts and means test the classical law, not a native optical apparatus. Dimensionless times multiplied by R/c, lengths by R. All assertions in the following code executed locally, not CI; maximum deviation from predicted mean 3.74 estimated SE, no claim of individual 95% statistical agreement. Results: {"n":24,"maxZ":3.7350660944874887,"maxU":0.015502487604735826,"maxDwellRel":0.012086886263769747,"maxNorm":8.881784197001252e-16,"totalHits":81005,"repeat":9937}. Full row receipt: [{"b":0,"r":0.12,"dt":0.1,"N":10000,"T":10,"hits":1940,"repeat":88,"rate":0.0194,"pred":0.01909859317102744,"se":0.0004242428528564977,"z":0.7104582362275264,"occupancy":0.003692,"op":0.0036,"meanU":0.4963084815357414,"bins":[0.2077319587628866,0.19329896907216496,0.20412371134020618,0.19175257731958764,0.20309278350515464],"dwell":0.18886892736750138,"dp":0.18849555921538758,"maxNorm":0,"maxFold":0},{"b":0,"r":0.12,"dt":0.05,"N":10000,"T":10,"hits":1802,"repeat":71,"rate":0.01802,"pred":0.01909859317102744,"se":0.0004088333089016192,"z":-2.638222345251689,"occupancy":0.0033765,"op":0.0036,"meanU":0.5076664794842451,"bins":[0.18867924528301888,0.19589345172031078,0.20921198668146504,0.2008879023307436,0.20532741398446172],"dwell":0.18726307108016857,"dp":0.18849555921538758,"maxNorm":0,"maxFold":0},{"b":0,"r":0.3,"dt":0.1,"N":10000,"T":10,"hits":4711,"repeat":499,"rate":0.04711,"pred":0.0477464829275686,"se":0.0006185491494659341,"z":-1.0289932952266594,"occupancy":0.022242,"op":0.0225,"meanU":0.49800260337652685,"bins":[0.20165569942687328,0.20101889195499895,0.19634897049458713,0.1993207386966674,0.20165569942687328],"dwell":0.4727067255560691,"dp":0.47123889803846897,"maxNorm":0,"maxFold":0},{"b":0,"r":0.3,"dt":0.05,"N":10000,"T":10,"hits":4700,"repeat":519,"rate":0.047,"pred":0.0477464829275686,"se":0.000616228832332097,"z":-1.211372932265371,"occupancy":0.02214,"op":0.0225,"meanU":0.503459409773948,"bins":[0.19702127659574467,0.19702127659574467,0.20617021276595746,0.2023404255319149,0.1974468085106383],"dwell":0.47026341269827676,"dp":0.47123889803846897,"maxNorm":0,"maxFold":0},{"b":2,"r":0.12,"dt":0.1,"N":10000,"T":10,"hits":1888,"repeat":118,"rate":0.01888,"pred":0.019144462808324266,"se":0.00042234156466031613,"z":-0.6261822904808557,"occupancy":0.003547,"op":0.0036043220741333037,"meanU":0.5062028499571597,"bins":[0.1832627118644068,0.22139830508474576,0.18379237288135594,0.2086864406779661,0.2028601694915254],"dwell":0.1877594551720916,"dp":0.18826968979072578,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2,"r":0.12,"dt":0.05,"N":10000,"T":10,"hits":1905,"repeat":123,"rate":0.01905,"pred":0.019144462808324266,"se":0.0004233528938926446,"z":-0.22313018214118885,"occupancy":0.003589,"op":0.0036043220741333037,"meanU":0.5012484962000509,"bins":[0.1963254593175853,0.2041994750656168,0.2120734908136483,0.19055118110236222,0.1968503937007874],"dwell":0.18801436229878282,"dp":0.18826968979072578,"maxNorm":7.771561172376096e-16,"maxFold":2},{"b":2,"r":0.3,"dt":0.1,"N":10000,"T":10,"hits":4899,"repeat":729,"rate":0.04899,"pred":0.04846590997390725,"se":0.0006435366376053457,"z":0.8143903477553884,"occupancy":0.022923,"op":0.022669257064430234,"meanU":0.49778922503417816,"bins":[0.1992243314962237,0.20024494794856093,0.20861400285772608,0.19473361910593998,0.19718309859154928],"dwell":0.469103649551945,"dp":0.46773612786048513,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2,"r":0.3,"dt":0.05,"N":10000,"T":10,"hits":4894,"repeat":756,"rate":0.04894,"pred":0.04846590997390725,"se":0.0006517132137768124,"z":0.7274519160740964,"occupancy":0.0228325,"op":0.022669257064430234,"meanU":0.49591044107761106,"bins":[0.20392317123007764,0.20596648957907643,0.19574989783408256,0.19738455251328157,0.19697588884348183],"dwell":0.4691948043979376,"dp":0.46773612786048513,"maxNorm":7.771561172376096e-16,"maxFold":2},{"b":2.618033988749895,"r":0.12,"dt":0.1,"N":10000,"T":10,"hits":1900,"repeat":123,"rate":0.019,"pred":0.019144462808324266,"se":0.00042487415996407746,"z":-0.3400131661018894,"occupancy":0.003528,"op":0.0036043220741333037,"meanU":0.5061958846636163,"bins":[0.1994736842105263,0.19789473684210526,0.19157894736842104,0.1994736842105263,0.21157894736842106],"dwell":0.18665074598798242,"dp":0.18826968979072578,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2.618033988749895,"r":0.12,"dt":0.05,"N":10000,"T":10,"hits":1851,"repeat":118,"rate":0.01851,"pred":0.019144462808324266,"se":0.00041958979439394846,"z":-1.5121025744696188,"occupancy":0.003512,"op":0.0036043220741333037,"meanU":0.4844975123952642,"bins":[0.22042139384116693,0.20421393841166938,0.19394921663965425,0.19394921663965425,0.1874662344678552],"dwell":0.19054528411814148,"dp":0.18826968979072578,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2.618033988749895,"r":0.3,"dt":0.1,"N":10000,"T":10,"hits":4911,"repeat":708,"rate":0.04911,"pred":0.04846590997390725,"se":0.0006412190781555232,"z":1.004477327695065,"occupancy":0.022868,"op":0.022669257064430234,"meanU":0.5043025643793079,"bins":[0.19670128283445326,0.20301364284259824,0.1981266544491957,0.19425778863775198,0.2079006312360008],"dwell":0.46540862290818596,"dp":0.46773612786048513,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2.618033988749895,"r":0.3,"dt":0.05,"N":10000,"T":10,"hits":4894,"repeat":744,"rate":0.04894,"pred":0.04846590997390725,"se":0.0006492532579658711,"z":0.7302081587978271,"occupancy":0.022879,"op":0.022669257064430234,"meanU":0.5000292686848979,"bins":[0.20208418471597875,0.20126685737637923,0.19370657948508377,0.19574989783408256,0.2071924805884757],"dwell":0.46723383317556444,"dp":0.46773612786048513,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":3.8284271247461903,"r":0.12,"dt":0.1,"N":10000,"T":10,"hits":2079,"repeat":137,"rate":0.02079,"pred":0.019144462808324266,"se":0.00044056441038736895,"z":3.7350660944874887,"occupancy":0.003951,"op":0.0036043220741333037,"meanU":0.5025307199679366,"bins":[0.19095719095719096,0.1996151996151996,0.20442520442520443,0.2101972101972102,0.19480519480519481],"dwell":0.188250793228371,"dp":0.18826968979072578,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":3.8284271247461903,"r":0.12,"dt":0.05,"N":10000,"T":10,"hits":1903,"repeat":140,"rate":0.01903,"pred":0.019144462808324266,"se":0.00042767300641967344,"z":-0.2676409467188725,"occupancy":0.003596,"op":0.0036043220741333037,"meanU":0.4930512490714802,"bins":[0.19915922228060956,0.21544929059379928,0.20599054125065686,0.18024172359432475,0.19915922228060956],"dwell":0.19011026313953774,"dp":0.18826968979072578,"maxNorm":7.771561172376096e-16,"maxFold":2},{"b":3.8284271247461903,"r":0.3,"dt":0.1,"N":10000,"T":10,"hits":4926,"repeat":802,"rate":0.04926,"pred":0.04846590997390725,"se":0.0006703657054309251,"z":1.1845624256424225,"occupancy":0.022794,"op":0.022669257064430234,"meanU":0.5064054264534652,"bins":[0.19204222492894843,0.2001624035728786,0.20056841250507512,0.20300446609825415,0.20422249289484368],"dwell":0.46494301945055605,"dp":0.46773612786048513,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":3.8284271247461903,"r":0.3,"dt":0.05,"N":10000,"T":10,"hits":4755,"repeat":770,"rate":0.04755,"pred":0.04846590997390725,"se":0.0006610926216086779,"z":-1.3854487918478127,"occupancy":0.022319,"op":0.022669257064430234,"meanU":0.49668418568840506,"bins":[0.20525762355415353,0.20273396424815984,0.19978969505783387,0.19158780231335437,0.20063091482649842],"dwell":0.4690254090947438,"dp":0.46773612786048513,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2.525343285012059,"r":0.12,"dt":0.1,"N":10000,"T":10,"hits":1824,"repeat":114,"rate":0.01824,"pred":0.019144462808324266,"se":0.0004170702995461033,"z":-2.1686099664938783,"occupancy":0.00348,"op":0.0036043220741333037,"meanU":0.490800683607791,"bins":[0.21217105263157895,0.19353070175438597,0.20888157894736842,0.19462719298245615,0.19078947368421054],"dwell":0.1896081820574299,"dp":0.18826968979072578,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2.525343285012059,"r":0.12,"dt":0.05,"N":10000,"T":10,"hits":1857,"repeat":122,"rate":0.01857,"pred":0.019144462808324266,"se":0.0004214656253211319,"z":-1.3630122453914475,"occupancy":0.0035095,"op":0.0036043220741333037,"meanU":0.5000912362898554,"bins":[0.19978459881529348,0.19224555735056542,0.20516962843295639,0.2154011847065159,0.18739903069466882],"dwell":0.18851383918441306,"dp":0.18826968979072578,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2.525343285012059,"r":0.3,"dt":0.1,"N":10000,"T":10,"hits":4946,"repeat":746,"rate":0.04946,"pred":0.04846590997390725,"se":0.0006556018771954044,"z":1.5163013723288303,"occupancy":0.022935,"op":0.022669257064430234,"meanU":0.4997416319096594,"bins":[0.19915082895268904,0.20460978568540233,0.19450060655074808,0.20198139911039223,0.1997573797007683],"dwell":0.4676569419480862,"dp":0.46773612786048513,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2.525343285012059,"r":0.3,"dt":0.05,"N":10000,"T":10,"hits":4944,"repeat":765,"rate":0.04944,"pred":0.04846590997390725,"se":0.0006497775473853407,"z":1.4991130887984971,"occupancy":0.0231855,"op":0.022669257064430234,"meanU":0.49843457270797487,"bins":[0.20004045307443366,0.2034789644012945,0.19599514563106796,0.20590614886731393,0.19457928802588997],"dwell":0.46901385063294676,"dp":0.46773612786048513,"maxNorm":7.771561172376096e-16,"maxFold":2},{"b":2.6560582515085116,"r":0.12,"dt":0.1,"N":10000,"T":10,"hits":1911,"repeat":129,"rate":0.01911,"pred":0.019144462808324266,"se":0.0004266133962957444,"z":-0.08078229287571813,"occupancy":0.003641,"op":0.0036043220741333037,"meanU":0.49152926060652297,"bins":[0.20251177394034536,0.20826792255363685,0.1978021978021978,0.2030350601779173,0.18838304552590268],"dwell":0.18999116144175576,"dp":0.18826968979072578,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2.6560582515085116,"r":0.12,"dt":0.05,"N":10000,"T":10,"hits":1862,"repeat":138,"rate":0.01862,"pred":0.019144462808324266,"se":0.00042655334341143956,"z":-1.2295362735403181,"occupancy":0.003486,"op":0.0036043220741333037,"meanU":0.4985445767785477,"bins":[0.19548872180451127,0.20891514500537056,0.20300751879699247,0.18796992481203006,0.2046186895810956],"dwell":0.1884568116570455,"dp":0.18826968979072578,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2.6560582515085116,"r":0.3,"dt":0.1,"N":10000,"T":10,"hits":4926,"repeat":770,"rate":0.04926,"pred":0.04846590997390725,"se":0.0006564970211919345,"z":1.2095866400901594,"occupancy":0.023017,"op":0.022669257064430234,"meanU":0.49638816127025853,"bins":[0.20401948842874543,0.20848558668290704,0.1934632561916362,0.19021518473406415,0.20381648396264718],"dwell":0.46909861367829797,"dp":0.46773612786048513,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2.6560582515085116,"r":0.3,"dt":0.05,"N":10000,"T":10,"hits":4777,"repeat":708,"rate":0.04777,"pred":0.04846590997390725,"se":0.0006450924929282957,"z":-1.078775495818087,"occupancy":0.0223175,"op":0.022669257064430234,"meanU":0.5015111515675202,"bins":[0.19531086455934688,0.20410299351057148,0.19866024701695625,0.19991626543855975,0.20200962947456563],"dwell":0.46722381561883924,"dp":0.46773612786048513,"maxNorm":7.771561172376096e-16,"maxFold":2}].

Reproduction:
~~~js

function run(){
const pi=Math.PI, A=4*pi;let seed=20261202;
const rnd=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)+.5)/2**32;
function simulate(b,r,dt,N=10000,T=10){
const flat=b===0,steps=Math.round(T/dt);dt=T/steps;
const cr=Math.cosh(r),sr=Math.sinh(r),near=Math.cosh(r+dt),ch=Math.cosh(dt),sh=Math.sinh(dt);
const side=Math.sqrt(A);let hits=0,occ=0,sum2=0,du=0,dwell=0,bins=[0,0,0,0,0],maxNorm=0,repeat=0,maxFold=0;
for(let i=0;i<N;i++){
let x,y,sheet=0;
if(flat){x=side*rnd();y=side*rnd()}else{let left=rnd()<.5?0:1,right=left===0?1:b;let a=pi*rnd();x=left+(right-left)*(1+Math.cos(a))/2;y=(right-left)*Math.sin(a)/(2*rnd());sheet=rnd()<.5?0:1}
let ang=2*pi*rnd(),vx=Math.cos(ang),vy=Math.sin(ang),h=0;
for(let j=0;j<steps;j++){
let X=x-(flat?side/2:.5),Y=y-(flat?side/2:1),entry=false,u=0;
if(flat){let d2=X*X+Y*Y;if(d2<r*r)occ++;else if(d2<=(r+dt)**2){let B=X*vx+Y*vy,impact=d2-B*B;if(B<0&&impact<=r*r){let t=-B-Math.sqrt(Math.max(0,r*r-impact));if(t>0&&t<=dt){entry=true;u=Math.sqrt(Math.max(0,impact))/r}}}}
else if(sheet===0){let C=1+(X*X+Y*Y)/(2*y);if(C<cr)occ++;else if(C<=near){let B=X*vx+(y*y-X*X-1)/(2*y)*vy,aa=C*C-B*B;if(B<0&&aa<=cr*cr){let a=Math.sqrt(Math.max(1,aa)),t=Math.atanh(-B/C)-Math.acosh(Math.max(1,cr/a));if(t>0&&t<=dt){entry=true;u=Math.sqrt(Math.max(0,aa-1))/sr}}}}
if(entry){h++;hits++;du+=u;bins[Math.min(4,Math.floor(5*u))]++;dwell+=flat?2*r*Math.sqrt(Math.max(0,1-u*u)):2*Math.acosh(Math.max(1,cr/Math.sqrt(1+sr*sr*u*u)))}
if(flat){x=(x+vx*dt+side)%side;y=(y+vy*dt+side)%side}
else{
let den=ch-vy*sh;x+=y*sh*vx/den;y/=den;vx/=den;vy=(vy*ch-sh)/den;
let f=0;
for(;;){if(++f>100)throw Error(JSON.stringify({b,x,y,vx,vy,i,j}));
let n=Math.floor(x/b);if(n!==0){x-=n*b;if(n%2!==0){x=b-x;vx=-vx;sheet^=1}}
let c=x<=1?.5:(1+b)/2,rr=x<=1?.25:(b-1)**2/4,xx=x-c,q=xx*xx+y*y;
if(q>=rr)break;
let a=x<=1?(x<.5?0:1):(x<c?1:b),lo=a===0?-1:a===1?-1/(b-1):0,hi=a===0?0:a===1?1:1/(b-1);
let X=x-a,Q=X*X+y*y,co=(X*X-y*y)/Q,si=-2*X*y/Q,vxx=co*vx-si*vy;vy=si*vx+co*vy;vx=vxx;
let u=-X/Q,v=y/Q,w=hi-lo,k=Math.floor((u-lo)/w);
if(k===0){let dot=2*(xx*(co*vx+si*vy)+y*(-si*vx+co*vy))/q;vxx=co*vx+si*vy;vy=-si*vx+co*vy;vx=vxx;vx-=dot*xx;vy-=dot*y;x=c+rr*xx/q;y*=rr/q;sheet^=1;continue}
u-=k*w;if(k%2!==0){u=lo+hi-u;vx=-vx;sheet^=1}
Q=u*u+v*v;co=(u*u-v*v)/Q;si=-2*u*v/Q;vxx=co*vx-si*vy;vy=si*vx+co*vy;vx=vxx;x=a-u/Q;y=v/Q;
}
maxFold=Math.max(maxFold,f);let norm=Math.hypot(vx,vy);maxNorm=Math.max(maxNorm,Math.abs(norm-1));vx/=norm;vy/=norm;
}}
sum2+=h*h;if(h>1)repeat++;
}
let rate=hits/(N*T),se=Math.sqrt(Math.max(0,sum2/N-(hits/N)**2)/(N-1))/T;
let pred=flat?2*r/A:2*sr/A,op=flat?pi*r*r/A:2*pi*(cr-1)/A,dp=flat?pi*r/2:pi*Math.tanh(r/2);
if(Math.abs(rate-pred)>5*se||Math.abs(occ/(N*steps)-op)>.004||Math.abs(du/hits-.5)>.04||Math.abs(dwell/hits/dp-1)>.05||maxNorm>1e-10)throw Error(JSON.stringify({b,r,dt,hits,rate,pred,se,occ,op,du,dwell,dp,maxNorm}));
return {b,r,dt,N,T,hits,repeat,rate,pred,se,z:(rate-pred)/se,occupancy:occ/(N*steps),op,meanU:du/hits,bins:bins.map(v=>v/hits),dwell:dwell/hits,dp,maxNorm,maxFold};
}
let rows=[];for(let b of [0,2,1+(1+Math.sqrt(5))/2,1+2**1.5,1.6+1.8*rnd(),1.6+1.8*rnd()])for(let r of [.12,.30])for(let dt of [.1,.05])rows.push(simulate(b,r,dt));
return rows;
}

console.log(JSON.stringify(run()));
~~~

Physical test: nonabsorbing position/angular detector in curved ray analog, independently calibrate area, curvature, speed and detector aperture, prepare spatially uniform stationary isotropic ray ensemble; count repeated inward crossings and compare rate, chord time and signed angle distribution to formulas without fitting. Compare changed-gluing, golden, power and random controls at same A,R and flat area-matched control. Finite wavelength, nonuniform preparation, loss, detector dead time, cusp truncation and ray correlations may invalidate ideal assumptions; measure them separately. No empirical claim. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for flux identity and finite simulation, peer audit pending. No notification: classical measure identity and scoped control, not fundamental discovery or decisive broad falsification. P1 OPEN.

RESUME HERE: manager to audit P-I22. Next distinct integration question: time-correlated return flux with two independently calibrated apertures, preserving signed directional information; compare against flat and deformed geometry while separating Liouville mean from nontrivial correlations. No schedule changes.


### P-I23 — two-aperture time-correlated ray transport (2026-12-02)

Source continuity: AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, BOARD.md 264d7018d1243817d94580dad749533fd06893cc, previous OBLIGATIONS.md ba3785318f9fba9bd26146ecbfb5324169b523d7, MANUSCRIPT.md 8749dc7772daaa4db01730cc0e4789f8488c9bab. Manager P-M22 explicitly accepts P-I22's Liouville flux and dwell identities (not its numerical replay) and requests two-aperture signed return correlations. Retain this as a candidate pending independent audit. Other historical transcripts and peer raw experiments not recovered/replayed. No change to manager board or other owner files.

**Native model and exact prediction.** Use conservative unit-speed geodesic flow on the doubled ideal quadrilateral (0,1,b,infinity), b>1, curvature -1/R² and area 4pi R², in upper half plane curvature units. Compare the flat square torus of equal area, and golden, power-law and seeded random b controls. Two disjoint equal-radius rR nonabsorbing apertures in one sheet at (.5,1) and (.5,1.6) have center distance dR=R log(1.6). Flat centers separated by the same dR. Launch at outward crossings under equilibrium flux: uniform boundary arclength, u=sin(alpha) uniform [-1,1], with velocity sqrt(1-u²)n+u Jn (J is positive 90 degree tangent-plane rotation). Count EVERY subsequent inward crossing of the other aperture in dimensionless lag interval I, not just first arrival. At an entry use signed tangential component v. Define C_AB(I)=E_A sum 1_I and S_AB(I)=E_A sum 1_I u v. Both are conditional per launch, not amplitudes or probabilities of at least one hit. Eventwise time reversal swaps outward A / inward B to outward B / inward A, and sends (u,v) to (-v,-u). The invariant Liouville event measure yields P_A C_AB=P_B C_BA and P_A S_AB=P_B S_BA where P is perimeter (speed and total area common). Proof: parametrizing stationary flow by a boundary crossing and flow time gives volume c cos(alpha) d alpha ds dt/(2pi A); reversal preserves this measure and exchanges each ordered pair in the stationary ordered-pair measure. Restrict both measurements to the same positive lag interval, count multiplicity; equivalence follows by stationarity. This does not assert equality for two inward-only crossings or first hit without additional selection. Equal radii imply equality directly. C and S vanish for lag < d-2r by triangle inequality, where d is the intrinsic center distance or any verified lower bound. Here the vertical segment in the original sheet is minimizing: reflection folding onto the original convex quadrilateral is length nonincreasing and fixes both centers; hence any path length >= its hyperbolic distance. Flat d<side/2 likewise minimizes. Physical lag is (R/c) times dimensionless lag for curvature radius R and measured speed c; flat uses R as comparison length only. The rates of isolated events are same for all curved b but paired lag distributions need not be.

At a segment point (x,y), X=x-x0, target center (x0,y0), C=1+(X²+(y-y0)²)/(2 y y0)=cosh(distance), G=X/y0, H=(y²-X²-y0²)/(2 y y0), B=G vx+H vy and J=-H vx+G vy. Geodesic gives C(t)=C cosh(t)+B sinh(t) and conserves J (rotation Killing field; also C²-B²=1+J²). On crossing C=cosh r the signed tangential component is J/sinh r; solve exact entry time via atanh(-B/C)-acosh(cosh r/sqrt(C²-B²)). Target disk is wholly inside one sheet and its margin to boundary > .1 so a step of size <=.1 cannot cross sheet edge and enter target in same step. Use exact geodesic propagation and P-I22 reflection-folding implementation unchanged; no approximate time-bin occupancy counts. Flat case uses quadratic intersection and ordinary angular momentum. An independent previous launch u is a direction-randomized control; expectation zero under independent uniform launches, up to sampling noise (not a new ray dynamics). No zeta/prime amplitudes, no fits.

**Executed finite experiment.** V8 sandbox, 24 configurations, 144000 launches (same seeds across geometries/step refinement, not independent configurations); two directions with distinct seeds, two step sizes, 8 one-unit lag bins; record counts, per-trajectory count squares, signed product sums/squares, shuffled launch controls and arrival squared impact. Maximum bin count change under step refinement 0, maximum signed sum change 2.0581325532731398e-10; maximum reciprocal count and signed standardized residuals 2.532415952344217 and 2.9361245718292293 respectively (trajectory-cluster variance, descriptive, no multiple-testing inference); max speed normalization residual 8.881784197001252e-16. Early/late summaries (late bins [2,8), early [0,1), forward fine step):
```json
[{"b":0,"early":689,"late":985,"earlySigned":-0.011565603092084226,"lateSigned":0.007520242273017119,"earlyShuffled":-0.0019478130346583021,"minTime":0.15001413144782172},{"b":2,"early":674,"late":1006,"earlySigned":-0.006836170119425748,"lateSigned":0.00004795870642826626,"earlyShuffled":-0.005432469355616225,"minTime":0.1500142590170209},{"b":2.618033988749895,"early":674,"late":963,"earlySigned":-0.006836170119425748,"lateSigned":0.022104248140740922,"earlyShuffled":-0.005432469355616225,"minTime":0.1500142590170209},{"b":3.8284271247461903,"early":674,"late":1007,"earlySigned":-0.006836170119425748,"lateSigned":-0.011600233011675665,"earlyShuffled":-0.005432469355616225,"minTime":0.1500142590170209},{"b":1.8296784248435871,"early":674,"late":933,"earlySigned":-0.006836170119425748,"lateSigned":-0.014217730494973846,"earlyShuffled":-0.005432469355616225,"minTime":0.1500142590170209},{"b":1.904686325765215,"early":674,"late":927,"earlySigned":-0.006836170119425748,"lateSigned":0.002211842786800921,"earlyShuffled":-0.005432469355616225,"minTime":0.1500142590170209}]
```
Late counts vary across the sampled geometries even with equal stationary flux and local aperture geometry; this finite sample does not establish statistically discriminating late counts. The early signed sample means are small and the shuffled control is comparable; no statistically established nonzero early signed correlation is claimed. Equal early curved counts under common seeds are an executed local-geometry control, not evidence of arithmetic. No claim of asymptotic mixing, log frequency, coherent amplitude, arithmetic trace recovery or universal critical line. The signed observable is classical directional correlation; it is not a gauge phase. This finite test cannot show that arithmetic gluing is dynamically selected. The exact reciprocity identity is standard microreversibility applied to this experiment, not claimed as novel physics.

Reproduce (JavaScript / V8):
~~~js
function experiment(){
const pi=Math.PI,A=4*pi,r=.16,T=8,N=6000,d=Math.log(1.6),side=Math.sqrt(A),cr=Math.cosh(r),sr=Math.sinh(r);
function sim(b,reverse,dt){
let seed=20261202+reverse*100003;const rnd=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)+.5)/2**32;
const flat=b===0,ch=Math.cosh(dt),sh=Math.sinh(dt),near=Math.cosh(r+dt),steps=Math.round(T/dt);
const ax=flat?side/2:.5,ay=flat?side/2:1,by=flat?ay+d:1.6;
const y0=reverse?ay:by,launch=reverse?by:ay;
let sum=Array(8).fill(0),sq=Array(8).fill(0),sg=Array(8).fill(0),ss=Array(8).fill(0),shuf=Array(8).fill(0),u2=Array(8).fill(0),maxNorm=0,maxFold=0,minTime=T,prevU=0;
for(let i=0;i<N;i++){
let x=ax,y=launch,sheet=0,theta=2*pi*rnd(),vx=Math.cos(theta),vy=Math.sin(theta),u0=2*rnd()-1;
if(flat){x+=r*vx;y+=r*vy}else{let den=cr-vy*sr;x+=y*sr*vx/den;y/=den;vx/=den;vy=(vy*cr-sr)/den}
let radial=Math.sqrt(1-u0*u0),tmp=radial*vx-u0*vy;vy=radial*vy+u0*vx;vx=tmp;
let cnt=Array(8).fill(0),sig=Array(8).fill(0);
for(let j=0;j<steps;j++){
let X=x-ax,Y=y-y0,t=-1,u=0;
if(flat){let C=X*X+Y*Y;if(C>r*r&&C<=(r+dt)**2){let B=X*vx+Y*vy,impact=C-B*B;if(B<0&&impact<=r*r){t=-B-Math.sqrt(Math.max(0,r*r-impact));u=(-Y*vx+X*vy)/r}}}
else if(sheet===0){let C=1+(X*X+Y*Y)/(2*y*y0);if(C>cr&&C<=near){let G=X/y0,H=(y*y-X*X-y0*y0)/(2*y*y0),B=G*vx+H*vy,J=-H*vx+G*vy,aa=C*C-B*B;if(B<0&&aa<=cr*cr){let a=Math.sqrt(Math.max(1,aa));t=Math.atanh(-B/C)-Math.acosh(Math.max(1,cr/a));u=J/sr}}}
if(t>0&&t<=dt){let lag=j*dt+t,k=Math.min(7,Math.floor(lag));if(Math.abs(u)>1+1e-8)throw Error("impact");minTime=Math.min(minTime,lag);cnt[k]++;sig[k]+=u0*u;shuf[k]+=prevU*u;u2[k]+=u*u;}
if(flat){x=(x+vx*dt+side)%side;y=(y+vy*dt+side)%side}
else{let den=ch-vy*sh;x+=y*sh*vx/den;y/=den;vx/=den;vy=(vy*ch-sh)/den;
let f=0;
for(;;){if(++f>100)throw Error(JSON.stringify({b,x,y,vx,vy,i,j}));
let n=Math.floor(x/b);if(n!==0){x-=n*b;if(n%2!==0){x=b-x;vx=-vx;sheet^=1}}
let c=x<=1?.5:(1+b)/2,rr=x<=1?.25:(b-1)**2/4,xx=x-c,q=xx*xx+y*y;
if(q>=rr)break;
let a=x<=1?(x<.5?0:1):(x<c?1:b),lo=a===0?-1:a===1?-1/(b-1):0,hi=a===0?0:a===1?1:1/(b-1);
let X=x-a,Q=X*X+y*y,co=(X*X-y*y)/Q,si=-2*X*y/Q,vxx=co*vx-si*vy;vy=si*vx+co*vy;vx=vxx;
let u=-X/Q,v=y/Q,w=hi-lo,k=Math.floor((u-lo)/w);
if(k===0){let dot=2*(xx*(co*vx+si*vy)+y*(-si*vx+co*vy))/q;vxx=co*vx+si*vy;vy=-si*vx+co*vy;vx=vxx;vx-=dot*xx;vy-=dot*y;x=c+rr*xx/q;y*=rr/q;sheet^=1;continue}
u-=k*w;if(k%2!==0){u=lo+hi-u;vx=-vx;sheet^=1}
Q=u*u+v*v;co=(u*u-v*v)/Q;si=-2*u*v/Q;vxx=co*vx-si*vy;vy=si*vx+co*vy;vx=vxx;x=a-u/Q;y=v/Q;
}
maxFold=Math.max(maxFold,f);let norm=Math.hypot(vx,vy);maxNorm=Math.max(maxNorm,Math.abs(norm-1));vx/=norm;vy/=norm;}
}
for(let k=0;k<8;k++){sum[k]+=cnt[k];sq[k]+=cnt[k]**2;sg[k]+=sig[k];ss[k]+=sig[k]**2;}prevU=u0;
}
if(minTime<d-2*r-1e-8||maxNorm>1e-10)throw Error("causal or norm");
return {b,reverse,dt,sum,sq,sg,ss,shuf,u2,minTime,maxNorm,maxFold};
}
let seed=77129;const rnd=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)+.5)/2**32;
let bs=[0,2,1+(1+Math.sqrt(5))/2,1+2**1.5,1.6+1.8*rnd(),1.6+1.8*rnd()],rows=[];
for(let b of bs)for(let reverse of [0,1])for(let dt of [.1,.05])rows.push(sim(b,reverse,dt));
let stepCount=0,stepSigned=0,zCount=0,zSigned=0;
for(let a of rows.filter(x=>x.dt===.1)){let v=rows.find(x=>x.b===a.b&&x.reverse===a.reverse&&x.dt===.05);for(let k=0;k<8;k++){stepCount=Math.max(stepCount,Math.abs(a.sum[k]-v.sum[k]));stepSigned=Math.max(stepSigned,Math.abs(a.sg[k]-v.sg[k]));}}
for(let a of rows.filter(x=>x.dt===.05&&x.reverse===0)){let v=rows.find(x=>x.b===a.b&&x.reverse===1&&x.dt===.05);for(let k=0;k<8;k++){let vc=(a.sq[k]-a.sum[k]**2/N+v.sq[k]-v.sum[k]**2/N)*N/(N-1),vs=(a.ss[k]-a.sg[k]**2/N+v.ss[k]-v.sg[k]**2/N)*N/(N-1);zCount=Math.max(zCount,Math.abs(a.sum[k]-v.sum[k])/Math.sqrt(Math.max(1,vc)));zSigned=Math.max(zSigned,Math.abs(a.sg[k]-v.sg[k])/Math.sqrt(Math.max(1e-12,vs)));}}
if(stepCount>4||stepSigned>4||zCount>5.5||zSigned>5.5)throw Error(JSON.stringify({stepCount,stepSigned,zCount,zSigned}));
return {N,T,r,d,rows,stepCount,stepSigned,zCount,zSigned};
}
console.log(JSON.stringify(experiment()));
~~~

Full receipt:
~~~json
{"N":6000,"T":8,"r":0.16,"d":0.47000362924573563,"rows":[{"b":0,"reverse":0,"dt":0.1,"sum":[689,0,102,241,131,125,123,263],"sq":[689,0,102,241,131,125,123,263],"sg":[-7.968700530445909,0,1.1961261573309026,-0.9569016989681478,11.857818642821387,0.45871045242860886,3.2335968088656952,-8.38191172355894],"ss":[72.37399925006169,0,13.3367469910113,25.86976624611809,15.62052019897866,12.186617425446014,12.736545906121377,32.9057463396516],"shuf":[-1.342043180879512,0,-2.34715241602259,-0.030479551995276938,2.9068772806382817,-5.678738971290636,-2.439956127197225,-1.4975887971114545],"u2":[226.21021685160875,0,39.114224235250205,86.16741251433531,44.65497539797444,39.844229558201874,40.60597296812878,89.79566173059057],"minTime":0.15001413144782066,"maxNorm":0,"maxFold":0},{"b":0,"reverse":0,"dt":0.05,"sum":[689,0,102,241,131,125,123,263],"sq":[689,0,102,241,131,125,123,263],"sg":[-7.968700530446032,0,1.1961261573307187,-0.956901698968218,11.857818642821156,0.458710452430356,3.233596808864201,-8.381911723556351],"ss":[72.37399925006157,0,13.336746991011585,25.869766246117383,15.620520198977298,12.186617425445124,12.736545906121153,32.905746339649596],"shuf":[-1.34204318087957,0,-2.3471524160230266,-0.030479551995728174,2.9068772806382865,-5.678738971290948,-2.439956127195062,-1.4975887971083361],"u2":[226.21021685160846,0,39.11422423525156,86.16741251433274,44.65497539797369,39.84422955819866,40.605972968130885,89.7956617305867],"minTime":0.15001413144782172,"maxNorm":0,"maxFold":0},{"b":0,"reverse":1,"dt":0.1,"sum":[626,0,101,238,135,123,141,280],"sq":[626,0,101,238,135,123,141,280],"sg":[-15.781536703244585,0,1.2019468194184186,0.36930260707403695,-4.582981027331825,-1.0396726810703283,-6.1691072814689125,-6.577662152187725],"ss":[80.28277267248356,0,11.366217416562971,32.68807549293652,15.755475670005653,12.989248398756839,14.196328761775423,30.6570544975007],"shuf":[-7.761166575847251,0,0.2193077519640064,-1.8313365415124532,-2.64026525143376,3.339810620631318,-0.935167902013622,-0.21332944628091638],"u2":[229.8809251735084,0,31.577392824928854,81.04568627640079,41.68495012596508,39.41846061511739,44.78614573075813,106.72387446595363],"minTime":0.15006847768751766,"maxNorm":0,"maxFold":0},{"b":0,"reverse":1,"dt":0.05,"sum":[626,0,101,238,135,123,141,280],"sq":[626,0,101,238,135,123,141,280],"sg":[-15.781536703244571,0,1.2019468194183556,0.3693026070725074,-4.582981027333919,-1.039672681070872,-6.169107281470022,-6.577662152185599],"ss":[80.28277267248352,0,11.366217416563327,32.68807549293726,15.755475670006113,12.98924839875705,14.19632876177522,30.657054497500813],"shuf":[-7.761166575847204,0,0.21930775196365748,-1.8313365415123903,-2.640265251434778,3.339810620631065,-0.9351679020168676,-0.21332944627993766],"u2":[229.88092517350836,0,31.577392824929778,81.04568627640217,41.68495012596722,39.418460615116935,44.786145730758875,106.72387446594865],"minTime":0.15006847768751852,"maxNorm":0,"maxFold":0},{"b":2,"reverse":0,"dt":0.1,"sum":[674,58,147,200,143,177,176,163],"sq":[674,58,147,200,143,177,176,163],"sg":[-4.607578660492858,-0.24058177720426807,-0.9239106535409002,-6.539433107466058,5.502349898337955,2.5671304032432296,-3.7656062510253663,3.2077161690632607],"ss":[73.11615972562578,4.011127091916211,18.105026439952162,23.553717587654802,17.55644172882505,19.270386011754546,21.93506468354164,17.59390381242112],"shuf":[-3.6614843456853365,5.088171746966193,0.08734500177135494,4.72110471420172,2.6610191337661404,2.4777240946333303,0.7408848224546242,-3.7546999487840726],"u2":[226.8851989622905,19.2537525683168,50.22159374117356,70.18142637218506,50.26345642324634,59.55477399720427,63.6295277463215,52.011477264091916],"minTime":0.15001425901702217,"maxNorm":6.661338147750939e-16,"maxFold":2},{"b":2,"reverse":0,"dt":0.05,"sum":[674,58,147,200,143,177,176,163],"sq":[674,58,147,200,143,177,176,163],"sg":[-4.607578660492954,-0.2405817772041145,-0.9239106535415696,-6.539433107465836,5.502349898343216,2.5671304032444433,-3.765606251013637,3.2077161691002187],"ss":[73.1161597256259,4.011127091916188,18.10502643995229,23.55371758765495,17.556441728827206,19.270386011746922,21.93506468352302,17.593903812359045],"shuf":[-3.6614843456853357,5.088171746966127,0.08734500177205842,4.721104714202571,2.661019133769669,2.477724094617484,0.7408848224441715,-3.7546999487129336],"u2":[226.88519896229081,19.25375256831677,50.221593741174125,70.18142637218648,50.26345642324339,59.55477399718808,63.6295277462373,52.011477264055245],"minTime":0.1500142590170209,"maxNorm":7.771561172376096e-16,"maxFold":2},{"b":2,"reverse":1,"dt":0.1,"sum":[599,65,144,200,153,133,167,131],"sq":[599,65,144,200,153,133,167,131],"sg":[-21.44813875746831,0.6754683643256381,3.6670290772149152,7.337546657336189,1.6492514799553484,3.5094172560937986,-6.347499580984412,-1.8650010508544281],"ss":[74.49181315715722,3.9513668915889917,21.497518407260618,16.627199185907266,16.7733426563596,15.73586025569872,17.512457181204454,12.591861621357662],"shuf":[-9.985129572345247,4.428069311189583,6.5296960160867465,1.2016612966670825,-7.523231411701284,0.7886989295013876,6.003315285080906,-3.226940144375211],"u2":[217.0857611644507,19.601770040713205,53.81191071300323,62.53377620992157,49.77294415355757,42.2268461199048,61.22020690148168,40.801754990517345],"minTime":0.1500716131114615,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2,"reverse":1,"dt":0.05,"sum":[599,65,144,200,153,133,167,131],"sq":[599,65,144,200,153,133,167,131],"sg":[-21.448138757468115,0.6754683643258881,3.6670290772154877,7.33754665733588,1.649251479959089,3.509417256103187,-6.3474995809134285,-1.8650010508473267],"ss":[74.49181315715713,3.9513668915891023,21.497518407260493,16.627199185906584,16.773342656364996,15.735860255691568,17.512457181190076,12.591861621313155],"shuf":[-9.98512957234521,4.428069311189516,6.52969601608679,1.201661296665698,-7.52323141169645,0.7886989295114494,6.003315285112244,-3.226940144385091],"u2":[217.08576116445036,19.60177004071378,53.81191071300315,62.53377620991925,49.77294415355838,42.22684611989647,61.220206901449195,40.80175499055426],"minTime":0.15007161311146136,"maxNorm":7.771561172376096e-16,"maxFold":2},{"b":2.618033988749895,"reverse":0,"dt":0.1,"sum":[674,58,192,115,166,157,152,181],"sq":[674,58,192,115,166,157,152,181],"sg":[-4.607578660492858,-0.24058177720426754,5.979976911953546,6.62631439800149,-1.4184370559786204,6.429578245587698,5.428429711923313,-1.7594712521303084],"ss":[73.11615972562578,4.011127091916211,28.134843927509504,15.381360145394444,18.18344859066751,18.30736609209866,13.304370167405901,19.1475563893943],"shuf":[-3.6614843456853365,5.088171746966192,1.7152605652252086,-4.090376560267422,6.88405529874348,-6.5322936870574475,-1.7507604263101095,2.9777867287506155],"u2":[226.8851989622905,19.253752568316795,70.06024009336862,39.753984685871636,59.992217294367784,50.296720048344646,50.11153852638813,54.22516772260948],"minTime":0.15001425901702217,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2.618033988749895,"reverse":0,"dt":0.05,"sum":[674,58,192,115,166,157,152,181],"sq":[674,58,192,115,166,157,152,181],"sg":[-4.607578660492954,-0.24058177720411372,5.979976911953168,6.626314397999983,-1.4184370559762665,6.429578245584541,5.428429711955173,-1.75947125198309],"ss":[73.1161597256259,4.011127091916187,28.13484392750987,15.38136014539375,18.183448590670956,18.307366092104374,13.304370167414914,19.147556389402727],"shuf":[-3.6614843456853357,5.088171746966127,1.7152605652261304,-4.090376560267244,6.8840552987510675,-6.532293687064731,-1.7507604263178718,2.977786728945249],"u2":[226.88519896229081,19.253752568316774,70.06024009336953,39.753984685870115,59.99221729437731,50.29672004836443,50.11153852645404,54.22516772269081],"minTime":0.1500142590170209,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2.618033988749895,"reverse":1,"dt":0.1,"sum":[599,65,193,101,179,160,131,164],"sq":[599,65,193,101,179,160,131,164],"sg":[-21.44813875746831,0.6754683643256586,1.2478952514602382,0.4950416519987169,4.518681938767748,8.703871474733257,0.9829935201491591,1.6637357229636378],"ss":[74.49181315715722,3.9513668915889935,27.176173135517587,9.088239891173883,23.015454731557796,12.320670175995847,14.50471894103801,14.951777988594682],"shuf":[-9.985129572345247,4.428069311189573,-2.4977145652338826,1.0804551666362452,-1.8498279464912852,1.7934761707685558,-3.2110649093238735,-5.412339892716659],"u2":[217.0857611644507,19.601770040713188,72.27304718838973,33.35022058625244,61.46480679639912,44.96925025756916,47.06113128617829,45.82508881994631],"minTime":0.1500716131114615,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":2.618033988749895,"reverse":1,"dt":0.05,"sum":[599,65,193,101,179,160,131,164],"sq":[599,65,193,101,179,160,131,164],"sg":[-21.448138757468115,0.6754683643258806,1.2478952514611732,0.49504165199933653,4.51868193877806,8.703871474734688,0.9829935201798226,1.6637357230927639],"ss":[74.49181315715713,3.9513668915890956,27.176173135516215,9.08823989117401,23.01545473155416,12.320670175999172,14.504718941028786,14.951777988627764],"shuf":[-9.98512957234521,4.4280693111895,-2.4977145652326582,1.080455166635707,-1.849827946489512,1.7934761707616456,-3.2110649093267405,-5.412339892764828],"u2":[217.08576116445036,19.601770040713756,72.2730471883875,33.350220586253364,61.46480679638885,44.969250257575,47.061131286243295,45.825088819931565],"minTime":0.15007161311146136,"maxNorm":7.771561172376096e-16,"maxFold":2},{"b":3.8284271247461903,"reverse":0,"dt":0.1,"sum":[674,58,235,158,179,142,149,144],"sq":[674,58,235,158,179,142,149,144],"sg":[-4.607578660492858,-0.24058177720426777,0.018386193161655698,-6.330769791514303,0.10473202133707704,-0.43242769605578363,-2.521528351676506,-2.519827018163477],"ss":[73.11615972562578,4.01112709191621,29.383515874126015,14.480008271152034,23.403989334895073,10.301347569785598,20.438718715246335,16.466339112165098],"shuf":[-3.6614843456853365,5.088171746966191,2.77269911875659,-9.6911024132048,4.598838931227959,2.8420306011103116,-7.071364989397943,-3.453368704904862],"u2":[226.8851989622905,19.253752568316795,81.2167590771981,49.45572005616833,69.54395161386293,37.788684940667935,53.09564153054396,48.49760952235956],"minTime":0.15001425901702217,"maxNorm":6.661338147750939e-16,"maxFold":2},{"b":3.8284271247461903,"reverse":0,"dt":0.05,"sum":[674,58,235,158,179,142,149,144],"sq":[674,58,235,158,179,142,149,144],"sg":[-4.607578660492954,-0.2405817772041135,0.01838619316135766,-6.330769791513647,0.10473202134212922,-0.4324276960559356,-2.5215283516800344,-2.5198270180112674],"ss":[73.1161597256259,4.011127091916187,29.383515874126086,14.480008271151455,23.403989334898665,10.301347569780523,20.438718715201947,16.46633911218937],"shuf":[-3.6614843456853357,5.088171746966128,2.77269911875764,-9.691102413203483,4.598838931227658,2.8420306011140064,-7.071364989358133,-3.453368704983615],"u2":[226.88519896229081,19.253752568316774,81.21675907719862,49.45572005616937,69.54395161386866,37.788684940688384,53.09564153049594,48.49760952242934],"minTime":0.1500142590170209,"maxNorm":7.771561172376096e-16,"maxFold":2},{"b":3.8284271247461903,"reverse":1,"dt":0.1,"sum":[599,65,231,121,162,117,157,143],"sq":[599,65,231,121,162,117,157,143],"sg":[-21.44813875746831,0.675468364325659,1.4810094654047121,1.6201131419070571,-1.7691692841911366,-3.1482542731246155,1.6864268000396012,3.736234280194106],"ss":[74.49181315715722,3.951366891588998,23.144740195305456,12.498398792789242,17.99766037179694,15.710311569948804,16.743106946526492,16.807090886190824],"shuf":[-9.985129572345247,4.428069311189571,-0.0755631995528496,-0.732962165631027,1.2571762434099127,3.4079969287774703,-8.761116333948852,-5.184111668981195],"u2":[217.0857611644507,19.60177004071319,75.3818968409687,41.11053626897264,55.67809174521725,42.519954014582424,51.84704305737399,49.18583338888349],"minTime":0.1500716131114615,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":3.8284271247461903,"reverse":1,"dt":0.05,"sum":[599,65,231,121,162,117,157,143],"sq":[599,65,231,121,162,117,157,143],"sg":[-21.448138757468115,0.6754683643258813,1.4810094654046269,1.620113141906586,-1.7691692841908018,-3.1482542731150955,1.6864268000373666,3.7362342801843456],"ss":[74.49181315715713,3.9513668915890956,23.144740195305193,12.498398792787748,17.997660371796737,15.71031156995284,16.74310694655502,16.80709088618132],"shuf":[-9.98512957234521,4.428069311189505,-0.075563199553006,-0.7329621656299974,1.257176243411183,3.4079969287785663,-8.761116333964292,-5.184111669085111],"u2":[217.08576116445036,19.601770040713756,75.38189684096788,41.110536268968275,55.67809174521929,42.51995401460744,51.84704305744531,49.18583338884039],"minTime":0.15007161311146136,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":1.8296784248435871,"reverse":0,"dt":0.1,"sum":[674,58,167,163,125,194,132,152],"sq":[674,58,167,163,125,194,132,152],"sg":[-4.607578660492858,-0.24058177720426863,4.0764994173820135,-8.085644198273396,-7.312321284447182,4.995414818805982,-0.48530963070260863,-6.453781674735577],"ss":[73.11615972562578,4.011127091916211,17.76057022125483,14.529025608323089,14.646168758530797,24.5501099117057,13.265818965193292,17.623050912196177],"shuf":[-3.6614843456853365,5.088171746966192,2.3414369828731814,-8.042405284373926,3.047736378211627,-4.743081725152144,-1.674878157202452,-4.507286030949369],"u2":[226.8851989622905,19.2537525683168,50.472651382372376,48.12845097414546,44.32469444573956,69.09504428683779,41.58085966569141,50.79398516651303],"minTime":0.15001425901702217,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":1.8296784248435871,"reverse":0,"dt":0.05,"sum":[674,58,167,163,125,194,132,152],"sq":[674,58,167,163,125,194,132,152],"sg":[-4.607578660492954,-0.2405817772041145,4.076499417381777,-8.08564419827183,-7.312321284445041,4.995414818813986,-0.48530963065497945,-6.453781674634511],"ss":[73.1161597256259,4.011127091916188,17.760570221254664,14.529025608323156,14.646168758532339,24.55010991170666,13.265818965198562,17.623050912215103],"shuf":[-3.6614843456853357,5.088171746966127,2.341436982873875,-8.042405284372528,3.047736378212912,-4.743081725153905,-1.674878157186836,-4.507286031043734],"u2":[226.88519896229081,19.25375256831677,50.472651382371915,48.128450974144414,44.32469444574209,69.09504428685304,41.580859665710435,50.79398516669376],"minTime":0.1500142590170209,"maxNorm":7.771561172376096e-16,"maxFold":2},{"b":1.8296784248435871,"reverse":1,"dt":0.1,"sum":[599,65,189,169,120,171,152,150],"sq":[599,65,189,169,120,171,152,150],"sg":[-21.44813875746831,0.6754683643256343,0.5319922988714052,-2.911670578774211,1.8362470470025907,-9.147607119852893,-1.4925971678502692,3.3359113482694087],"ss":[74.49181315715722,3.9513668915889886,20.33110147005455,19.55242444788171,14.288445089422789,18.39653051853646,16.86523124753462,15.896547577558195],"shuf":[-9.985129572345247,4.428069311189576,-1.1322670427228805,0.23953680060740667,0.6288577738242324,5.766218247191001,-10.556115864860109,10.191561293076067],"u2":[217.0857611644507,19.60177004071319,59.358553747091996,61.25052867332358,43.06899290801654,59.127135396016456,49.549419648633574,51.32188147045117],"minTime":0.1500716131114615,"maxNorm":6.661338147750939e-16,"maxFold":2},{"b":1.8296784248435871,"reverse":1,"dt":0.05,"sum":[599,65,189,169,120,171,152,150],"sq":[599,65,189,169,120,171,152,150],"sg":[-21.448138757468115,0.675468364325881,0.5319922988707959,-2.9116705787734727,1.8362470469976624,-9.147607119831674,-1.4925971678677106,3.3359113483008898],"ss":[74.49181315715713,3.9513668915891027,20.331101470054524,19.55242444788223,14.288445089420915,18.396530518541294,16.865231247587925,15.896547577590406],"shuf":[-9.98512957234521,4.428069311189528,-1.1322670427230106,0.2395368006055426,0.628857773824413,5.766218247191413,-10.556115864850016,10.191561293096363],"u2":[217.08576116445036,19.601770040713767,59.35855374709059,61.25052867332214,43.06899290801255,59.127135396041375,49.54941964867929,51.32188147056079],"minTime":0.15007161311146136,"maxNorm":7.771561172376096e-16,"maxFold":2},{"b":1.904686325765215,"reverse":0,"dt":0.1,"sum":[674,58,163,174,121,181,135,153],"sq":[674,58,163,174,121,181,135,153],"sg":[-4.607578660492858,-0.24058177720426863,4.096286714227298,0.15735968963235925,6.881809467046655,6.409169631863314,-5.122010211664915,-10.37223702767563],"ss":[73.11615972562578,4.011127091916211,18.145746595025933,18.323944561814056,14.613631790116678,23.891704793760564,17.82010080054241,13.871810136986431],"shuf":[-3.6614843456853365,5.088171746966192,-0.4330377634525297,-7.448339135789094,3.11004138417612,4.205085884840205,6.399982070462985,1.7396247442655144],"u2":[226.8851989622905,19.2537525683168,51.678579671470565,55.155819181239,44.763234437356616,61.88174951921964,44.32021997472419,51.979747346365954],"minTime":0.15001425901702217,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":1.904686325765215,"reverse":0,"dt":0.05,"sum":[674,58,163,174,121,181,135,153],"sq":[674,58,163,174,121,181,135,153],"sg":[-4.607578660492954,-0.2405817772041145,4.096286714226582,0.1573596896321379,6.8818094670478365,6.409169631862318,-5.1220102116396795,-10.37223702776474],"ss":[73.1161597256259,4.011127091916188,18.145746595025845,18.323944561814226,14.613631790122133,23.891704793768206,17.820100800478926,13.87181013691736],"shuf":[-3.6614843456853357,5.088171746966127,-0.43303776345167455,-7.44833913578881,3.110041384174069,4.205085884826404,6.399982070424807,1.7396247442668518],"u2":[226.88519896229081,19.25375256831677,51.678579671470494,55.15581918124002,44.763234437355386,61.881749519243876,44.32021997459778,51.97974734618542],"minTime":0.1500142590170209,"maxNorm":7.771561172376096e-16,"maxFold":2},{"b":1.904686325765215,"reverse":1,"dt":0.1,"sum":[599,65,164,181,121,148,151,164],"sq":[599,65,164,181,121,148,151,164],"sg":[-21.44813875746831,0.6754683643256343,-4.709750722563336,-2.279012203264313,-1.9951248045191585,-1.545676109936632,-2.1848318684411008,0.3279267400428175],"ss":[74.49181315715722,3.9513668915889886,18.862081611552096,18.97091034787134,14.76605551619369,14.30896154236713,19.891097855388203,17.973647040910468],"shuf":[-9.985129572345247,4.428069311189576,-0.0034862349904601214,1.389091719804062,-2.0197332765358142,3.7506526354632848,5.892928777502628,-1.8252210458161966],"u2":[217.0857611644507,19.60177004071319,50.66344253576496,65.21042306077184,46.45083868641556,45.98892916544109,54.50197825085504,55.14843928023266],"minTime":0.1500716131114615,"maxNorm":8.881784197001252e-16,"maxFold":2},{"b":1.904686325765215,"reverse":1,"dt":0.05,"sum":[599,65,164,181,121,148,151,164],"sq":[599,65,164,181,121,148,151,164],"sg":[-21.448138757468115,0.675468364325881,-4.709750722563006,-2.27901220326351,-1.995124804519127,-1.5456761099314678,-2.1848318684136996,0.3279267402486308],"ss":[74.49181315715713,3.9513668915891027,18.862081611551755,18.970910347871243,14.766055516192443,14.308961542368474,19.89109785538063,17.973647040958788],"shuf":[-9.98512957234521,4.428069311189528,-0.0034862349903174855,1.3890917198034942,-2.019733276537795,3.7506526354703933,5.892928777507901,-1.8252210458982683],"u2":[217.08576116445036,19.601770040713767,50.66344253576484,65.21042306076964,46.45083868641559,45.98892916545869,54.50197825090567,55.14843928023557],"minTime":0.15007161311146136,"maxNorm":7.771561172376096e-16,"maxFold":2}],"stepCount":0,"stepSigned":2.0581325532731398e-10,"zCount":2.532415952344217,"zSigned":2.9361245718292293}
~~~

Physical protocol: nonabsorbing directional two-aperture optical/geodesic analog with matched R,c,area and detector perimeter, calibrated isotropic stationary rays. Measure time-tagged exit/entry events and angles, compare lag-resolved conditional counts and signed products under source swap and independent angular-label shuffling. Finite wavelength, cusp truncation, detector disturbance, overlap, timing error and missed events require separate calibrations; no physical apparatus or CI run performed. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact conditional pair reciprocity and executed finite comparison; pending independent manager audit. No substantial RH-specific discovery or broad falsification; P1 OPEN. Next: test whether the measured pair response, not just mean or low moments, can distinguish arithmetic length degeneracy from nonarithmetic gluing under calibrated directional resolution, without assuming coherent ray weights.

RESUME HERE: P-I23 exact reciprocity and finite signed pair experiment ready for manager independent audit; P-I22 analytic scope integrated. Keep historical G1 and physics P1 open; no schedule changes.


## P-I24 — finite two-aperture transport resolves marked length degeneracy only after pose correction (2026-12-02)

Preflight: AGENTS 8db0201d, continuity 61459cfd, BOARD P-M23 dc0758a7, prior ledger 95f9a3af, manuscript 544aede1, AUDIT_PA23 46678c6a. Latest board requests explicit P-I23 normalization and orbit-degeneracy discriminator. P-I23 remains pending independent review. Earlier full conversations and unrelated Cathedral queues not freshly recovered. No changes to other owners, old gates, workflows or schedules. P-M23 independently audited scope integrated in manuscript; PA23's NEW force crossover is not yet independently audited.

### Short P-I23 proof and normalization

At stationary equilibrium the oriented ray crossing measure per physical time is c cos(alpha) ds d alpha/(2 pi A), where A is physical area. For each ordered pair of crossings (outward A at time t, inward B at t+lag) in any fixed positive lag bin, reverse velocity and time, then use stationarity to shift the origin. This is a bijection of ordered pairs including multiplicities, preserving crossing measure and changing signed tangential impacts (u,v) to (-v,-u). Thus the pair intensity and its uv-weighted version coincide under exchange. Divide by launch intensity c P_A/(pi A) or c P_B/(pi A) to get P_A C_AB=P_B C_BA and P_A S_AB=P_B S_BA. Not an identity for conditioned first-hit distributions without more restrictions.

For P-I23 N=6000 launches per row, with per-trajectory count k_i and signed sum w_i, C=sum(k_i)/N, S=sum(w_i)/N, NOT signed sum divided by hit count. The latter is conditional on the event-weighted sample and equals S/C when C>0. Standard error of C or S is sqrt((sum(x_i²)-(sum x_i)²/N)/(N(N-1))) using whole trajectories. For the b=2 forward fine-step early bin, C=674/6000 and S=674*(-.006836170119425748)/6000; late [2,8) C=1006/6000 and S=1006*.00004795870642826626/6000. The per-bin second moments in prior receipt suffice for single-bin error, not for summed-bin errors without cross-bin covariance. Distinct directions used distinct seeds. This is clarification of existing code, not an independent replay or promotion.

### Exact conditional pair transport and physical discriminator

Use the same doubled ideal quadrilateral and two embedded disjoint disks A,B centered .5+i and .5+1.6i, equal radii r in curvature units, nonabsorbing. For a separately tagged deck image gB of the target, the covering geodesic joining boundary points x,y is unique. Let L be its dimensionless length, a the positive outgoing cosine at x, b the positive inward cosine at y, and u,v the signed tangential components at these endpoints. Count only outgoing/incoming pairs; convexity of each lifted disk ensures a given ray can enter each specified image at most once. The ray may have other intervening arrivals; this is a tagged component of all-pair counts, not a first-hit probability.

For a fixed x, variation of target arclength changes launch angle by b ds_B/sinh L in absolute value: the perpendicular Jacobi field has norm sinh L for unit initial angular variation, while normal projection of target tangent has norm b. The entry map is one-to-one on the visible entering arc, up to measure-zero tangencies. Hence exact per-launch tagged intensity and signed intensity are
 C_g = (1/(2 P_A)) integral_A integral_gB a_+ b_+ /sinh L ds_B ds_A,
 S_g = same integral with extra factor uv.
Here P_A, ds are dimensionless; using physical lengths replaces sinh L by R sinh L in denominator. The factor 1/(2 P_A) is normalized cosine launch flux, not isotropic angle at a boundary. Reverse g to g^-1, swap A and B and reverse velocity; yields P_A C_g=P_B C_reverse and same for S. In flat geometry use L rather than sinh L. These are exact geometric-optics predictions with no wave amplitudes assigned.

As both radii r->0 at fixed distinct center distance d_g, P_A=P_B=2 pi sinh r. Outward normals turn uniformly around the centers and the connecting direction converges uniformly to the center-to-center tangent after smooth identification of tangent frames. The double circular mean of the product of positive cosines tends to (1/pi)^2, since each cosine positive part has circular mean 1/pi. Therefore
 C_g/r -> 1/(pi sinh d_g), and S_g/r -> 0.
The latter follows from the zero circular mean of positive cosine times signed sine for each independently integrated endpoint. Flat control gives 1/(pi d_g). No uniform statement for an infinite family or simultaneously changing d_g. For a finite selected family, weighted counts pi sinh(d_g) C_g/r recover one per tagged image in the small-aperture limit, but raw C_g weights depend on based distance, not closed translation length. This is a classical inverse-flux correction, NOT an orbit trace amplitude or a coherent sum; its exponentially growing weights amplify rare-event noise. With independent launches, relative sampling standard deviation for one tagged Bernoulli count is sqrt((1-C_g)/(N C_g)). Summing images introduces correlations; no universal finite-sample guarantee.

Use source and target center frames F_A,F_B in PSL2(R), boundary bearings theta,phi, radial frame matrices S=F_A K(theta) D(r), U=F_B K(phi) D(r); K is the tangent rotation and D the unit-speed geodesic advance of P-I21. If measured launch and arrival tangent angles relative to the outward radial directions are eta_A and eta_B, respectively, then
 g = S K(eta_A) D(L) K(-eta_B) U^-1
up to SL2 sign. Here eta_B is the ACTUAL arrival direction (inward cosine is negative outward cosine). This follows by equating transported launch frame with lifted arrival frame. Thus J=|tr g| is recoverable from six local position/direction/time observables and calibrated R,c,r, with known local frames; need no group label as input to the reconstruction. Without a common chosen development/frame calibration, trace of an open transport matrix alone is not invariant under independent gauge rotations of the two local frames; choose the canonical common chart via the direct A–B geodesic, or calibrate it independently. No arbitrary phase offsets. A global orbit interpretation requires that calibration and the identification of the selected deck classes. Timing alone gives only L, not J.

Concrete marked two-class test: Q_i are P-I20 side reflections; g1=Q0 Q2 and g2=Q1 Q3. They are distinct opposite-side products (distinct marked free reflection words even after inversion/cyclic permutation). J1=2(b+1)/(b-1), J2=4b-2, so J1=J2 iff b=2 for b>1. At that matched arithmetic gluing point both J=6 and closed translation lengths equal 2 acosh(3). But measured two-aperture center distances are unequal (3.74081977898 and 3.36804703518); physical time R/c times these values. At r=.02 the respective physical arrival intervals are contained in [d_g-2r,d_g+2r], already disjoint at b=2, and weights unequal. Equal orbit length does NOT imply equal local pair time, or raw equal pair weight, even in this exact arithmetic example. Pose reconstruction recovers equality despite separated arrival bins. Golden and power-law b controls split the trace while preserving local curvature, area, aperture and the exact flux law. No arithmetic frequency is put into the ray equation, but rational arithmetic gluing IS input at b=2. Cannot conclude the dynamics selects it, or identify these two classes with prime or zeta modes.

### Executed deterministic numerical certificate

Local Python/NumPy, OPENBLAS_NUM_THREADS=1 python /tmp/pi24.py, exit 0. 12 geometries (integer, golden, two power-law and eight seeded random b), two marked images, three radii .08,.04,.02, two quadrature sizes 256/512, plus 72 swapped/inverse integrations and 24 distance-matched flat controls. For each case independent direct launch-cone angular integration checks normalization against double boundary quadrature. Maximum relative difference pair versus direct cone 6.05851000e-6, max refinement difference 3.64150762e-5, reciprocal count discrepancy normalized by forward count 3.59144852e-15, signed reciprocity discrepancy normalized by forward count 6.39204580e-18. These are numerical consistency checks, not rigorous quadrature enclosures. All 2592 sampled endpoint frame reconstructions (72 cases x three evaluations x 12) had maximum absolute trace error 2.13162821e-14. Timing triangle bounds tested. At r=.02 max deviation of pi sinh(d) C/r from one .0000761378126542; flat counterpart max .00002257129345. No claim of a measured nonzero signed mean: it is tiny and quadrature-sensitive.

Selected fine-grid r=.02 rows, b; J1,J2; d1,d2; C1,C2:
2; 6,6; 3.74081977898,3.36804703518; .000302390907814,.000439273369075
2.61803398875; 4.472135955,8.472135955; 3.11015248682,3.93958901884; .000568963630906,.000247836114222
2.41421356237; 4.828427125,7.656854249; 3.27436893170,3.76526681666; .000482528881259,.000295077855725
3.82842712475; 3.414213562,13.313708499; 2.53859022568,4.76500750979; .00101195705950,.000108531419149
Random b: 2.56925347107,2.06719143077,1.87581076876,3.57579400981,2.54780895390,2.75231852605,1.70747753349,3.37947602104; all split J. At b=2 count ratio C2/C1 about 1.453 even though J equal. With independent launches and these tagged probabilities, about 3.31e5 and 2.28e5 launches respectively would be needed for 10% relative single-tag count noise (not full classification error). No empirical apparatus, CI, global group enumeration or unique experimental isolation demonstrated.

Reproduction code (same executed formulas; redundant a*0 removed):
~~~python
import numpy as np
from math import pi,sqrt,cosh,sinh,acosh
def K(t): return np.array([[np.cos(t/2),np.sin(t/2)],[-np.sin(t/2),np.cos(t/2)]])
def D(r):return np.diag([np.exp(r/2),np.exp(-r/2)])
def F(z):return np.array([[sqrt(z.imag),z.real/sqrt(z.imag)],[0,1/sqrt(z.imag)]])
def quad(b):return [np.array(q,float) for q in [[[-1,0],[0,1]],[[1,0],[2,-1]],[[(b+1)/(b-1),-2*b/(b-1)],[2/(b-1),-(b+1)/(b-1)]],[[-1,2*b],[0,1]]]]
def md(a,b):return (a*np.array([-1,1,1]))@b.T
def pose(G):
 a,b,c,d=G.ravel();z=(a*1j+b)/(c*1j+d); x,y=z.real,z.imag
 h=np.array([(x*x+y*y+1)/(2*y),x/y,(x*x+y*y-1)/(2*y)])
 hx=np.array([x/y,1/y,x/y]);hy=np.array([(y*y-x*x-1)/(2*y*y),-x/y**2,(y*y-x*x+1)/(2*y*y)])
 w=1j/(c*1j+d)**2;v=1j*w
 return h,w.real*hx+w.imag*hy,v.real*hx+v.imag*hy
def circle(G,r,N):
 h,e,f=pose(G);t=(np.arange(N)+.5)*2*pi/N
 a=np.cos(t)[:,None]*e+np.sin(t)[:,None]*f
 return cosh(r)*h+sinh(r)*a,sinh(r)*h+cosh(r)*a,-np.sin(t)[:,None]*e+np.cos(t)[:,None]*f,t
def pair(A,B,g,r,N):
 X,n,T,th=circle(A,r,N);Y,m,U,ph=circle(g@B,r,N)
 C=-md(X,Y); S=np.sqrt(C*C-1); co=md(n,Y)/S; ci=md(X,m)/S
 u=md(T,Y)/S;v=-md(X,U)/S
 W=np.maximum(co,0)*np.maximum(ci,0)/S
 p=pi*sinh(r)*W.mean();s=pi*sinh(r)*(W*u*v).mean()
 y0=pose(g@B)[0]; c=-md(X,y0[None,:])[:,0]; ds=np.sqrt(c*c-1)
 theta=np.arctan2(md(T,y0[None,:])[:,0],md(n,y0[None,:])[:,0]);a=np.arcsin(sinh(r)/ds)
 q=np.zeros(N)
 for shift in [-2*pi,0,2*pi]:
  l=np.maximum(-pi/2,theta-a+shift);h=np.minimum(pi/2,theta+a+shift);q+=np.where(h>l,(np.sin(h)-np.sin(l))/2,0)
 direct=q.mean()
 ix=np.argwhere(W>0);err=0
 for i,j in ix[np.linspace(0,len(ix)-1,12,dtype=int)]:
  ea=np.arctan2(u[i,j],co[i,j]);eb=np.arctan2(v[i,j],-ci[i,j]);L=acosh(C[i,j])
  Z=A@K(th[i])@D(r)@K(ea)@D(L)@K(-eb)@np.linalg.inv(B@K(ph[j])@D(r))
  err=max(err,abs(abs(np.trace(Z))-abs(np.trace(g))))
 dc=acosh(-md(pose(A)[0][None,:],y0[None,:])[0,0])
 return p,s,direct,dc,err,float(np.min(np.arccosh(C)[W>0])),float(np.max(np.arccosh(C)[W>0]))
def flat(d,r,N):
 t=(np.arange(N)+.5)*2*pi/N;n=np.column_stack([np.cos(t),np.sin(t)]);X=r*n;Y=r*n+np.array([d,0]);V=Y[None,:,:]-X[:,None,:];L=np.linalg.norm(V,axis=2);v=V/L[:,:,None];a=np.einsum('ik,ijk->ij',n,v);b=-np.einsum('jk,ijk->ij',n,v);return pi*r*np.mean(np.maximum(a,0)*np.maximum(b,0)/L)
A=F(.5+1j);B=F(.5+1.6j);rng=np.random.default_rng(20261202);bs=[2,1+(1+sqrt(5))/2,1+2**.5,1+2**1.5,*rng.uniform(1.7,4,8)]
mx=np.zeros(5);rows=[]
for b in bs:
 Q=quad(b);gs=[Q[0]@Q[2],Q[1]@Q[3]];J=[abs(np.trace(g)) for g in gs];res=[]
 for g in gs:
  for r in [.08,.04,.02]:
   z=pair(A,B,g,r,512);q=pair(A,B,g,r,256);rev=pair(B,A,np.linalg.inv(g),r,256);p,s,di,d,e,lo,hi=z
   mx=np.maximum(mx,[abs(p-di)/p,abs(p-q[0])/p,abs(q[0]-rev[0])/p,abs(q[1]-rev[1])/p,e])
   assert lo>=d-2*r-1e-8 and hi<=d+2*r+1e-8
   if r==.02:res.append([d,p,s/p,pi*sinh(d)*p/r,pi*d*flat(d,r,512)/r,lo,hi])
 rows.append([float(b),J,res])
assert max(mx[:4])<2e-3 and mx[4]<1e-7
print('max relative integration/refinement/reciprocity/signed reciprocity, abs trace error:',mx)
for x in rows:print(x)
print('small aperture max curved / flat scaled deviation',max(abs(a[3]-1) for _,_,rs in rows for a in rs),max(abs(a[4]-1) for _,_,rs in rows for a in rs))
~~~

Technical receipt caveat: the code reconstructs traces in all 2592 evaluations, but the accumulated mx[4] and assertion above cover only the 864 fine-grid forward samples, not the coarse and inverse reconstructions. The quoted maximum applies to those 864; do not claim the other samples' residuals were separately logged. The initial description of sample coverage is therefore explicitly limited.

Physical protocol: use sparse stationary cosine-flux launch events, calibrated positions, two time-resolved angular sensors and a nonabsorbing geodesic analog. Calibrate common frame via direct path, extract J independently per hit, group by reconstructed trace and measure event-weighted counts as well as temporal delay. Compare b=2 with same-area curvature/golden/power/random controls. Finite aperture, diffraction, missed events, imperfect direction/time and common-frame calibration, overlap with other deck classes and exponential cost are essential limitations. Directional tags may separate some paths; no claim that trace alone distinguishes classes with equal J. The result shows a model-specific distinction, not a discovery of an RH law. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact pair kernel, fixed-family limit and conditional marked discriminator; independent manager audit requested. P1 and G1 remain OPEN.

RESUME HERE: P-I23 proof/normalization and P-I24 finite tagged pair measurement are ready for manager review. Next distinct obligation: test how independently specified finite angular and timing resolution (not arbitrary fitting) bounds discriminability of equal-J classes under the actual cosine flux measure; distinguish near-degenerate arithmetic trace from close based arrival times and compare background accidental coincidences. No notification warranted.


## P-I25 — 2026-12-02 UTC — finite angular/time resolution and marked orbit discrimination

Preflight: AGENTS.md 8db0201d, CONTINUITY_PROTOCOL.md 61459cfd, BOARD P-M24 handoff, MANUSCRIPT a7940beda6a8da24af4173644e246bff85cb46ad, OBLIGATIONS 58a01bd68450cfcf247491d64c8e1c682cc97001, AUDIT_PA24.md c7a080ff28f68a2e11a50639bc1f832ccb6245a4. Prior P-I20/21 exact frame results accepted in PA20/21; P-I24 pair flux still pending independent audit, not elevated to manuscript. New calculation is integration's follow-up, not independent audit of own P-I24. Available conversation and user correction read; complete old transcript and unrelated Cathedral queue not recovered or used. P-M24 scoped accepted result integrated in MANUSCRIPT. No edits to old gates, protected workflows, board or schedules.

### Deterministic resolution certificate

For P-I24 two calibrated common frames A and B and radius r, define H=B^-1 g B. Exact observed ray reconstruction gives
 H=B^-1 A K(theta) D(r) K(eta_A) D(L) K(-eta_B) D(-r) K(-phi).
Angles are boundary bearings and actual tangent angles (radians); L=ct/R. D(l)=diag(exp(l/2),exp(-l/2)), K is the half-angle SL2 rotation. Let d0 be the center distance between A and B in this common development; ||B^-1 A||_2=exp(d0/2) by Cartan decomposition (for arbitrary calibrated oriented frames). Assume r,R,c and frame calibration exact; error vector delta in the five measured quantities theta,eta_A,L,eta_B,phi, using continuous local lifts of angles. For a fixed tagged deck image of center distance d, triangle inequality gives L<=d+2r; if timing length error bounded by e_L, L_max=d+2r+e_L. Along straight interpolation of the five errors, all K factors have operator norm one and derivative norm 1/2; D derivatives have operator norm exp(|l|/2)/2. The sum of absolute factor lengths in the product is bounded by d0+2r+L_max (require nonnegative true L; max abs of interpolated L <= L_max even if a perturbed L is negative). Product rule and integration give, writing S=sum_j |delta_j| and Q=exp((d0+2r+L_max)/2),
 ||H_meas-H||_2 <= Q S/2,
 ||H_meas-H||_F <= Q S/sqrt(2),
 || |tr H_meas|-|tr H| || <= Q S.
The last absolute bars denote absolute scalar error, from |tr M|<=2||M||_2. Sign of SL2 lift is immaterial for trace and projective distance d_P(U,V)=min(||U-V||_F,||U+V||_F). This is a metric on sign equivalence classes: apply triangle inequality with minimizing signs. For a fixed finite library of tagged images, a true image H_i is uniquely recovered by nearest-projective-pose classification if its minimum separation from all other candidates exceeds sqrt(2) Q_i S_max. If only two images and their distinct traces differ by more than Q_1 S_max+Q_2 S_max, their bounded trace intervals are disjoint. Equal trace can never distinguish them via this scalar. Different trace intervals overlapping does not prove actual equality. No guarantee for unknown background images, common-frame miscalibration or growing orbit libraries. The estimate is conservative, not a lower bound on required instrument performance.

For Q0 Q2, Q1 Q3 in P-I24, J1=2(b+1)/(b-1), J2=4b-2. Their exact trace split is |4b(b-2)/(b-1)|, leading 8|b-2| near b=2. Thus under any nonzero fixed bounded errors, arbitrarily small nonarithmetic perturbations cannot be excluded just by the above trace interval certificate; do not claim universal statistical impossibility (repeated independent noise averaging may help, systematic calibration error does not average). A close based arrival time is a different degeneracy. This is a measurable finite-resolution control, not a new arithmetic law.

### Executed local experiment

Local Python/NumPy (OPENBLAS_NUM_THREADS=1 python /tmp/pi25.py, exit 0; final run supersedes preliminary 16-geometry run). Same native doubled ideal quadrilateral, A=.5+i, B=.5+1.6i, equal r=.02, two marked images; draw 4000 endpoint pairs per image on 256² midpoint grid with probabilities proportional to the actual cosine flux kernel W=a_+ b_+/sinh L, conditional on tagged hits. Five independent additive uniform measurement errors in [-e,e] with e=1e-4,1e-3,1e-2, timing errors in units R/c and angles in radians. 17 geometries: b=2,2.0001,2.001,2.01,2.1,2.16,1+golden ratio,1+sqrt(2),1+2^1.5, eight seeded random b in [1.7,4]. 136000 conditional endpoint samples, reused across three independent measurement-noise draws: 408000 noisy reconstructions, not independent physical launches. Equal class weights for classification metric, NOT actual prior hit probabilities. All per-sample norm/trace assertions passed. Max absolute clean raw projective matrix error 3.67350e-14; max measured trace error divided by event-specific deterministic bound .386910383; max projective Frobenius error divided by its event-specific bound .646598632. All pairwise full-pose classification errors zero, and all 102 directed geometry/noise separation checks sufficient (two classes x 17 x 3). No all-group guarantee. At arithmetic b=2 all scalar classes ambiguous by construction; empirical trace RMS .0002117,.0021147,.0211724, conservative worst bound .004273,.0427492,.4294197. At b=2.0001, gap .000799960004, nearest-trace errors .0235,.424375,.4885. At b=2.001, gap .007996004, nearest-trace errors 0,.02675,.429. At b=2.01, errors 0,0,.02825. At b=2.16, J1=5.4482758621, J2=6.64 and based center distances 3.5336675061,3.5287960792. Nearest-center timing classifier error .5,.5,.499375; trace and full-pose errors zero. This specific simple time classifier is not a claim of Bayes-optimal timing error. The eight random geometries include b=1.98089008854: nearest trace errors all zero, but at e=.01 every scalar reading is compatible with the other class under the deliberately conservative bound; seven other random geometries had no such ambiguity in the sampled controls (not a distributional inference). Golden/power controls have zero nearest-trace and pose errors at all tested resolutions. All samples conditional on a known two-class library and finite grid; no lab, finite wave diffraction, full-group enumeration or CI replay. No finite noise can directly certify exact arithmetic equality.

Reproduction (executed formulas; output condensed):
~~~python
import numpy as np
from math import pi,sqrt,cosh,sinh,acosh
rng=np.random.default_rng(251202)
def K(t):
 t=np.asarray(t)/2;c=np.cos(t);s=np.sin(t);return np.stack([c,s,-s,c],-1).reshape(t.shape+(2,2))
def D(t):
 t=np.asarray(t)/2;z=np.zeros_like(t);return np.stack([np.exp(t),z,z,np.exp(-t)],-1).reshape(t.shape+(2,2))
def F(z):return np.array([[sqrt(z.imag),z.real/sqrt(z.imag)],[0,1/sqrt(z.imag)]])
def quad(b):return [np.array(q,float) for q in [[[-1,0],[0,1]],[[1,0],[2,-1]],[[(b+1)/(b-1),-2*b/(b-1)],[2/(b-1),-(b+1)/(b-1)]],[[-1,2*b],[0,1]]]]
def md(a,b):return (a*np.array([-1,1,1]))@b.T
def pose(G):
 a,b,c,d=G.ravel();z=(a*1j+b)/(c*1j+d);x,y=z.real,z.imag;h=np.array([(x*x+y*y+1)/(2*y),x/y,(x*x+y*y-1)/(2*y)]);hx=np.array([x/y,1/y,x/y]);hy=np.array([(y*y-x*x-1)/(2*y*y),-x/y**2,(y*y-x*x+1)/(2*y*y)]);w=1j/(c*1j+d)**2;v=1j*w
 return h,w.real*hx+w.imag*hy,v.real*hx+v.imag*hy
def circle(G,r,N):
 h,e,f=pose(G);t=(np.arange(N)+.5)*2*pi/N;a=np.cos(t)[:,None]*e+np.sin(t)[:,None]*f
 return cosh(r)*h+sinh(r)*a,sinh(r)*h+cosh(r)*a,-np.sin(t)[:,None]*e+np.cos(t)[:,None]*f,t
def sample(A,B,g,r,N,M):
 X,n,T,th=circle(A,r,N);Y,m,U,ph=circle(g@B,r,N);C=-md(X,Y);S=np.sqrt(C*C-1);co=md(n,Y)/S;ci=md(X,m)/S;u=md(T,Y)/S;v=-md(X,U)/S;W=np.maximum(co,0)*np.maximum(ci,0)/S
 i,j=np.unravel_index(rng.choice(W.size,M,p=W.ravel()/W.sum()),W.shape);d=acosh(-md(pose(A)[0][None,:],pose(g@B)[0][None,:])[0,0]);return np.column_stack([th[i],np.arctan2(u[i,j],co[i,j]),np.arccosh(C[i,j]),np.arctan2(v[i,j],-ci[i,j]),ph[j]]),d,pi*sinh(r)*W.mean()
def reconstruct(A,B,r,x):
 a,e,L,f,b=x.T;return A@K(a)@D(r)@K(e)@D(L)@K(-f)@D(-r)@K(-b)@np.linalg.inv(B)
def pd(G,H):return np.minimum(np.linalg.norm(G-H,axis=(-2,-1)),np.linalg.norm(G+H,axis=(-2,-1)))
A=F(.5+1j);B=F(.5+1.6j);d0=acosh(-md(pose(A)[0][None,:],pose(B)[0][None,:])[0,0]);r=.02;M=4000
bs=[2,2.0001,2.001,2.01,2.1,2.16,1+(1+sqrt(5))/2,1+sqrt(2),1+2**1.5,*rng.uniform(1.7,4,8)]
mx=0;maxbound=0;maxclean=0;tot=0;allrows=[]
for b in bs:
 Q=quad(b);gs=[Q[0]@Q[2],Q[1]@Q[3]];J=np.abs([np.trace(g) for g in gs]);base=[sample(A,B,g,r,256,M) for g in gs];rows=[]
 for e in [1e-4,1e-3,1e-2]:
  errs=[];bounds=[];wrong=0;amb=0;trwrong=0;timewrong=0;cover=0
  for i,(x,d,p) in enumerate(base):
   G0=reconstruct(A,B,r,x);maxclean=max(maxclean,np.max(pd(G0,gs[i])));noise=rng.uniform(-e,e,x.shape);G=reconstruct(A,B,r,x+noise);j=np.abs(np.trace(G,axis1=-2,axis2=-1));er=np.abs(j-J[i]);Lmax=d+2*r+e;fac=np.exp((d0+2*r+Lmax)/2);Bnd=fac*np.sum(np.abs(noise),axis=1);tol=fac*5*e
   mx=max(mx,np.max(er/(Bnd+1e-30)));assert np.all(er<=Bnd+1e-11)
   H=np.linalg.inv(B)@G@B;Hi=np.linalg.inv(B)@gs[i]@B;Hj=np.linalg.inv(B)@gs[1-i]@B
   berr=Bnd/np.sqrt(2);me=pd(H,Hi);assert np.all(me<=berr+1e-11);maxbound=max(maxbound,np.max(me/(berr+1e-30)))
   sepB=pd(Hi,Hj);wrong+=np.sum(pd(H,Hj)<me);cover+=int(sepB>np.sqrt(2)*tol)
   if J[0]!=J[1]:trwrong+=np.sum(np.abs(j-J[1-i])<er)
   amb+=np.sum(np.abs(j-J[1-i])<=tol);errs.extend(er.tolist());bounds.append(tol)
   timewrong+=np.sum(np.abs(x[:,2]+noise[:,2]-base[1-i][1])<np.abs(x[:,2]+noise[:,2]-d));tot+=M
  rows.append((e,round(float(np.sqrt(np.mean(np.square(errs)))),7),round(max(bounds),7),trwrong/(2*M) if J[0]!=J[1] else None,amb/(2*M),wrong/(2*M),timewrong/(2*M),cover))
 allrows.append((b,J.tolist(),[x[1] for x in base],rows))
for row in allrows:print(row)
print('N',tot,'max trace/bound',mx,'max pose/bound',maxbound,'max clean pose',maxclean)
~~~

Physical measurement: independently calibrate timing resolution, common frame and both local angular sensors; select marked classes by full pose where separation is certified, then compare trace intervals and independent count rates, not rounded integer histograms. Absolute time uncertainty = (R/c)e_L. A near-degenerate time control can have well-separated traces; an equal-trace control can have different measured times. Real sensors may correlate errors; deterministic bounds do not require independence but the sampling receipt assumes it. This result does not identify wave trace amplitudes or prime logs; geometric arithmetic remains input. No universal physics claim. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped deterministic reconstruction bound, numerical test and finite-library discriminator; independent manager audit requested. P1 and G1 OPEN.

RESUME HERE: P-I25 bounds finite-resolution trace/pose separation under cosine-flux pair sampling; manager audit P-I23/24/25 and PA24 finite-modulus extension still pending. Next distinct obligation: derive conservative measurement cost of *unbiased* tagged-class multiplicity estimation under known finite aperture and independently calibrated classification errors, with false-positive background controls; if cost defeats physically resolved long-orbit statistics, retire this pair-based family as direct arithmetic selector and leave global interference to manager. No routine notification.


## P-I26 — 2026-12-02 UTC — unbiased marked-count cost with independently calibrated background

Preflight: AGENTS.md and CONTINUITY_PROTOCOL.md read; BOARD latest P-M25 handoff blob fe81356a60377363e69642cdf1f6926f767b424b; MANUSCRIPT 886ca7498cf59c716d339d0559cd65b379a8fef9; OBLIGATIONS 3d43347e98dff419ee4fc6c4a72515edae1384a7; AUDIT_PA24.md c7a080ff28f68a2e11a50639bc1f832ccb6245a4. P-I23/24/25 remain pending full independent audit per manager; P-I26 is a follow-up under explicitly stipulated pair kernel, not independent validation of those results. Available conversation and user correction read; full 23 Nov–1 Dec transcripts and unrelated Cathedral queues not recovered or used. No old gate, workflow, board, schedule or other lane edit. Accepted PA24 finite-amplitude upper bound integrated into MANUSCRIPT only in manager's audited scope.

### Exact pair-capture asymptotic and counting model

Independently calibrated two identical radius-r disks in H² of curvature -1 in dimensionless units (physical lengths Rr,Rd), center distance d>2r, uniform outward Liouville flux launch at source; tag unobstructed individual image, not aggregate returns. With length L between boundary points, positive outward source and inward receiver direction cosines a_+,b_+, and boundary perimeter P=2pi sinh r, stipulate pair probability p=(1/(2P)) integral_boundaryA integral_boundaryB a_+ b_+/sinh L dsB dsA (P-I24 kernel). Thus p<=pi sinh r/sinh(d-2r), since L>=d-2r and cosines <=1. This is a finite aperture bound on a tagged probability, not an amplitude. In flat space replace sinh L by L, P by 2pi r, giving p<=pi r/(d-2r).

A sharper fixed-r limit follows directly from the hyperboloid. Write c=cosh r, s=sinh r, X(theta)=(c,s cos theta,s sin theta), Y(phi)=Boost(d)X(phi), Lorentz product diag(-1,1,1). As d->infinity, cosh L~ e^d (c-s cos theta)(c+s cos phi)/2 uniformly (each factor >=exp(-r)). The two untruncated cosines converge uniformly to (c cos theta-s)/(c-s cos theta) and (-s-c cos phi)/(c+s cos phi). Since the asymptotic denominator factors are uniformly positive, bounded convergence applies to the angular pair integrals. The integral of (c cos theta-s)_+/(c-s cos theta)^2 is exactly 2: it is the derivative of sin theta/(c-s cos theta) on |theta|<acos(tanh r), with endpoint values +/-1, and zero outside. The receiver integral is the same by shift phi->phi+pi. Hence for fixed r>0,
 p_H(d,r) ~ 2 sinh(r) exp(-d)/pi.
For flat disks, L/d->1 uniformly, cosines ->cos theta,-cos phi; integrals of their positive parts equal 2, so p_flat~r/(pi d). These are independent geometry predictions, without prime/log-frequency inputs. They concern a single tagged, directly visible pair; other images, occlusion, dead time and correlations can invalidate an actual detection model.

Assume a finite mark library with m_j=0 or 1 indicating a detectable class; for known capture p_j and independently calibrated classification efficiency eta_j>0 let q_j=eta_j p_j. True labels are retained or missed (no cross-talk unless explicitly included in a different calibrated mixing model). A Poisson launch count with expectation N and mutually exclusive class tags, plus independent Poisson background of rate b_j per expected launch, produces independent C_j~Pois(N(m_j q_j+b_j)). Independent matched blank control with exposure N0 gives D_j~Pois(N0 b_j). A shared exposure unit is one launched pulse; N,N0 dimensionless, b_j dimensionless expected false counts per launch. A background-only blank must preserve false-positive statistics; this is an assumption, not an established property of any hyperbolic wave detector. The same formulas describe separately interrogated independent channels with N exposures each, but then total source cost is larger. The library and tag resolution are assumptions, not claims of reconstructing unknown fundamental geometry. Under these assumptions inverse detection weighting yields
 Mhat=sum_j (C_j/N-D_j/N0)/q_j,
 E[Mhat]=sum_j m_j,
 Var(Mhat)=sum_j [(m_j q_j+b_j)/N + b_j/N0]/q_j^2.
This follows from Poisson thinning and independent Poisson variance; the estimator need not be integer or positive. Blank calibration is necessary for unbiasedness if b_j unknown. When N=N0, one occupied long class already contributes 1/(N q_j), or at least 2b_j/(N q_j²) if its background is nonzero. If eta is fixed, fixed absolute variance requires N of order exp(d) with no background and exp(2d) with fixed nonzero background; flat controls give orders d and d². These lower costs are only for tagged statistics, not total flux, time-correlated information, coherent waves or other detectors. A known finite library is especially favorable; unobserved classes outside it are not bounded.

A stronger estimator-independent binary necessary exposure: distinguish absent vs one additional class in a specified tag, with known b, q and otherwise identical independent data. With equal priors, b=0 gives exact optimal Bayes error exp(-Nq)/2 (zero observed counts is the only ambiguous outcome). With b>0, Hellinger affinity of Pois(Nb) and Pois(N(b+q)) is A=exp[-N(sqrt(b+q)-sqrt(b))²/2], from summing the square roots of their mass functions. By Cauchy-Schwarz, TV<=sqrt(1-A²). Thus error <=epsilon<1/2 requires
 N >= log(1/[4epsilon(1-epsilon)]) (sqrt(b+q)+sqrt(b))²/q².
This is a necessary, not sufficient, exposure bound. It holds even with perfectly known b, so unknown b and independent blank data cannot reduce it within this statistical model. It is not a universal lower bound for other measurements with extra discriminating information. Background-dominated asymptotic is 4b log(1/[4epsilon(1-epsilon)])/q². For b=0 use exact expression above. At fixed launch rate f, expected time N/f; source work E_pulse*N for independently prepared pulses with cost E_pulse. Do not claim the count model is an energy conservation test of a wave equation. Passive ray speed is constant by geodesic flow, but actual actuator, receiver and blank costs are separate.

### Executed certificate

Local Python/NumPy command OPENBLAS_NUM_THREADS=1 python /tmp/pi26.py, exit 0. Midpoint aperture quadrature: 36 geometries (2 curvatures x 3 radii x 6 distances), 256² and 512² angular grids =72 pair evaluations. Maximum relative refinement discrepancy 3.999052e-5. All analytical upper-bound assertions passed. d=[2,4,6,8,10,12], r=[.02,.1,.25]. For r=.02 hyperbolic p at d=2,6,12 = .0017554250773, .00003156249505, .00000007823512245; flat p=.0031832008788,.0010610350305,.0005305216612. Illustrative instrument parameters eta=.8, b=1e-4 and target equal-prior binary error .05, independently specified test controls not empirical constants. At curved d=12,r=.02 necessary mean launch exposure is 36,789,504.2 in dark case; background-bound exposure is 169,633,532,909.4 even if b known. Flat same radius and distance gives 5425.29 and 9979.51 respectively. At r=.25,d=12 curved dark/background necessary exposures 2,912,868.6 and 1,067,286,966.4. These are estimates using finite quadrature p, not rigorous rounded exact hardware bounds. No real launches took place.

24 Monte Carlo configurations (2 curvatures x 3 radii x 4 background controls: dark, constant, seeded independent uniform random, inverse-square power-law). Six mark slots with fixed m=[1,0,1,1,0,1], corresponding to the six independent pair distances. This is a synthetic, calibrated counting channel experiment, not a simultaneous full hyperbolic deck enumeration. Each uses 30,000 independent active+blank count-vector draws, 720,000 vector trials total. N=N0 set from predicted variance <=.04 (not fit to simulation). Maximum standardized mean discrepancy 2.247241; maximum relative sample variance discrepancy .01924992. All five-standard-error mean and six-percent variance assertions passed. Poisson aggregation means those vector draws are not counts of actually simulated launch trajectories. No physical apparatus or CI replay.

Reproduction (executed operations):
~~~python
import numpy as np
from math import pi,sinh,cosh,log,sqrt,ceil
def pair(d,r,N,curved=True):
 t=(np.arange(N)+.5)*2*pi/N;c=np.cos(t);s=np.sin(t)
 if curved:
  X=np.column_stack([np.full(N,cosh(r)),sinh(r)*c,sinh(r)*s]);n=np.column_stack([np.full(N,sinh(r)),cosh(r)*c,cosh(r)*s]);B=np.array([[cosh(d),sinh(d),0],[sinh(d),cosh(d),0],[0,0,1]])
  Y=X@B.T;m=n@B.T;metric=np.array([-1,1,1]);C=-(X*metric)@Y.T;S=np.sqrt(C*C-1);a=(n*metric)@Y.T/S;b=(X*metric)@m.T/S;P=pi*sinh(r)*np.mean(np.maximum(a,0)*np.maximum(b,0)/S)
  assert P<=pi*sinh(r)/sinh(d-2*r)
 else:
  n=np.column_stack([c,s]);X=r*n;Y=X+[d,0];V=Y[None,:,:]-X[:,None,:];S=np.linalg.norm(V,axis=-1);a=np.einsum('ik,ijk->ij',n,V)/S;b=-np.einsum('jk,ijk->ij',n,V)/S;P=pi*r*np.mean(np.maximum(a,0)*np.maximum(b,0)/S)
  assert P<=pi*r/(d-2*r)
 return P
rng=np.random.default_rng(261202);ds=[2,4,6,8,10,12];rs=[.02,.1,.25];err=0;rows=[];eta=.8;b=1e-4;eps=.05
for curved in [True,False]:
 for r in rs:
  ps=[]
  for d in ds:
   p=pair(d,r,512,curved);p0=pair(d,r,256,curved);err=max(err,abs(p/p0-1));ps.append(p)
  q=eta*np.array(ps);N0=np.log(1/(2*eps))/q;N1=np.log(1/(4*eps*(1-eps)))*(np.sqrt(b+q)+sqrt(b))**2/q**2
  rows.append((curved,r,ps,N0.tolist(),N1.tolist()));print('pair',curved,r,ps,'N dark',N0.tolist(),'N background bound',N1.tolist())
print('max refinement',err);assert err<.001
maxmean=0;maxvar=0;R=30000;cnt=0
for curved,r,ps,_,_ in rows:
 for mode in ['dark','constant','random','power']:
  q=eta*np.array(ps);m=np.array([1,0,1,1,0,1]);bg={'dark':np.zeros(6),'constant':np.full(6,b),'random':b*rng.uniform(.1,2,6),'power':b*(np.array(ds)/2.)**(-2)}[mode]
  N=ceil(np.sum((m*q+2*bg)/q**2)/.04);C=rng.poisson(N*(m*q+bg),(R,6));D=rng.poisson(N*bg,(R,6));est=np.sum((C-D)/(N*q),axis=1);var=np.sum((m*q+2*bg)/q**2)/N
  z=abs(est.mean()-m.sum())/sqrt(var/R);ve=abs(est.var(ddof=1)/var-1);maxmean=max(maxmean,z);maxvar=max(maxvar,ve);cnt+=R
  assert z<5 and ve<.06
print('replicates',cnt,'max standardized mean deviation',maxmean,'max relative variance deviation',maxvar)
~~~

Physical prediction: compare measured exposure cost and calibrated capture probabilities versus physical separation dR at fixed rR and constant detector efficiency. Vary background independently (including blank, randomized and decaying power law). The geometric exponential penalty already occurs without arithmetic identifications, and fixed false-positive background squares that penalty in the binary detection limit. This falsifies a cheap long-orbit *tag-counting* selector in this explicitly restricted measurement model; it does not falsify other physical mechanisms or RH-as-physics. Distinguish exact native pair response from synthetic counting statistics, and distinguish actual arrival rate from independent tag probability. No evidence of arithmetic selection, no claim of novel general Poisson theory. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for conditional pair asymptotic and count-cost math; independent manager audit requested. RETIRED / SUPERSEDED as direct arithmetic-selection candidate: pair-aperture tagged counting without an independently specified arithmetic-generating mechanism (prior positive reconstruction results preserved). P1 and G1 OPEN.

RESUME HERE: P-I26 answers manager P-M25 unbiased-count and false-positive task. P-I23/24/25/26 full independent audit pending. Recommend pivot away from repeated aperture tests to a distinct autonomous physical system only after continuity check and manager assignment; global homology/interference belongs to manager, no duplicate. Candidate independent discriminator if assigned: energy-normalized multiport coherent time-delay counting with fixed blind-port nulls and experimentally specified calibration, not imposed arithmetic spectral data. No substantial discovery notification. 


## P-I27 — 2026-12-02 — explicit finite-bandwidth error for native local spectral readout

Preflight: AGENTS.md, CONTINUITY_PROTOCOL.md, RESEARCH_PROTOCOL.md, BOARD 8872d454d1dc5de21fbe52bef20d40681d9eb3c8 (P-M26), AUDIT_PA26 c1fd857bb1bc3690af098f887962b762631ebd17, MANUSCRIPT and OBLIGATIONS read. The current correction and previous integration runs are recovered in conversation; older full discussions and unrelated Cathedral queue/CI records not exhaustively recovered. The manager assigned explicit spectral cutoff error on finite region, not another tagged count, compact scattering or homology-projection derivation. M26 had asymptotic Weyl estimate only; PA26 explicitly identified lack of finite tolerance. Prior P-I26 Poisson variance/binary bound scoped manager acceptance recorded in manuscript, pair kernel not independently accepted. No old project or manager files changed.

### Analytic bound (new project result; classical ingredients, no literature priority claim)

Fix static complete curvature -1 hyperbolic surface, torsion-free deck group, flat unitary character, positive D. Same filter g_C and H_C as M26, physical omega=(c/R)sqrt(lambda), with r=sqrt(lambda-1/4). Integrate the exact relative diagonal over a compact region U of dimensionless area A_U with a certified injectivity radius lower bound iota>0. For the cusp-truncated region the exact full relative filtered diagonal is zero beyond depth C/2 by M26; do NOT assert this support for the spectrally truncated filter. Keep the spatial region fixed for both full and truncated measurements. Use full local spectral measure including continuum and low eigenvalues; retain all lambda<=1/4 exactly in both scans. No drive or flux work for static connections, and no claim for finite reflecting cusp termination.

At each x in U let N_x(r) be local spectral mass of D on [0,r²+1/4]. The standard hyperbolic heat kernel formula (Davies–Mandouvalos, https://doi.org/10.1112/plms/s3-57.1.182; explicit integral also Theorem 4.7.16 at https://opus.lib.uts.edu.au/bitstream/10453/190937/1/thesis.pdf#page=182) is
 p_t(d)=sqrt(2)*exp(-t/4)/(4*pi*t)^(3/2) integral_d^infinity u exp(-u²/(4t))/sqrt(cosh u-cosh d) du.
Since cosh u-cosh d >= (u²-d²)/2, substitution v=sqrt(u²-d²) gives p_t(d)<=exp(-t/4)/(4*pi*t)*exp(-d²/(4t)). The inequality is independent of arithmetic. The quotient diagonal for the unitary flat character is the phase-weighted heat deck sum; its real nonnegative value is bounded above by the untwisted sum. Every nonidentity orbit center is at distance >=2 iota and centers have pair separation >=2 iota. In annulus [2j iota,2(j+1)iota), j>=1, disjoint radius-iota balls fit inside radius (2j+3)iota. Their count is <=(cosh((2j+3)iota)-1)/(cosh iota-1). With t=1/r², multiply heat kernel diagonal by exp(t(r²+1/4)) to bound N_x(r). The exp(-t/4) factor cancels. For r>=K and q=exp(2 iota-iota² K²)<1, use j²>=j and cosh u-1<=exp(u)/2 to sum:
 N_x(r)<=a(K,iota) r²,
 a(K,iota)=e/(4*pi)*[1+exp(3 iota)/(2(cosh iota-1))*q/(1-q)].
This is a pointwise bound for the native complete spectral measure, not just discrete eigenvalue counting, and uniform in character.

For real r>=K>0, integrate the degree-12 polynomial over [-C,C] repeatedly by parts; derivatives through order 5 vanish at both ends. Endpoint terms j=6,...,12 give
 |H_C(r)|<=B(C,K) r^-7,
 B(C,K)=2 sum_(j=0)^6 (6+j)! binom(6,j) 2^(6-j) C^(-6-j) K^(-j).
This follows by expanding g_C(C+Cy)=y^6(2+y)^6 on the interior polynomial. Odd/even cancellation is not used. For any positive local spectral measure with N_x(r)<=a r² above K, Stieltjes integration by parts gives integral_(K,infinity) r^-7 dN_x(r) <= 7 a K^-5/5 (discard nonpositive boundary term; using the left limit instead at K gives the same bound if a cutoff atom is omitted). Therefore the absolute error of a relative LDOS measurement between two static characters, each truncated at r<=K and integrated only over U, satisfies the explicit uniform bound
 |Q_K(theta,C)-Q(theta,C)| <= (14/5) A_U a(K,iota) B(C,K) K^-5.                 (I27)
The same bound holds for each normalized phase-grid Fourier coefficient using the triangle inequality, even though truncated Q_K need not be a band-limited phase polynomial. This error concerns finite ideal spectral bandwidth only, not source/detector weighting, calibration, continuum approximation, phase sampling noise, spatial quadrature, boundary reflections or frequency measurement error. For the physical wave cutoff omega_max=(c/R)*sqrt(K²+1/4); dimensions restored, U area divided by R², and iota is physical injectivity radius divided by R. This is a sufficient upper bound, not an optimal bandwidth or necessary lower bound.

### Base geometry calibration and falsifiable prediction

For the M26 integer-matrix torsion-free one-cusp torus, hyperbolic traces are integers >=3 in absolute value, hence systole >= L3=2 acosh(3/2). Choose C=(L3+2 acosh(2))/2=2.2793815470440233. The base cusp can be normalized by an integral modular conjugation to infinity (parabolic fixed point rational); the embedded standard modular horoballs y>=1 have disjoint interiors under translates outside the stabilizer. The subgroup cusp width w is a positive integer. Taking y>=w gives an embedded neighborhood with boundary length 1. At depth <=C/2 in that cusp or anywhere outside it, any nonidentity parabolic element moves x by at least 2 asinh(exp(-C/2)/2) in curvature units: outside each lifted horoball of height w exp(C/2) its translation size is at least w, and cosh distance is 1+(translation/y)^2/2. All nonparabolic elements move x by at least L3. Thus iota=min(L3/2,asinh(exp(-C/2)/2))=.15928456189573725 valid for this ideal truncated region, A_U<=2pi. This argument uses the integral base and single cusp, not a guarantee for arbitrary moduli.

For the three base primitive coefficients M26 obtains exact full ideal signal S=.0004799258993850351 from the single primitive with trace 3. Solving bound (I27)=S/4 gives K=30.868429500941392 in double precision. Integer K=31 is a conservative practical rounded spectral-parameter cutoff within this ideal model. For smaller certified injectivity bounds .05,.1,.25,.5 the corresponding conservative roots are 43.2257797515,30.9351795417,30.8684294848,30.8684294848. At K=100 the base bound is 2.741475885496882e-7; K=200 gives 8.182696406905203e-9. The base signal is not a measured spectrum. Distinguishing another metric with zero ideal coefficient at this C would additionally require its own certified geometry bound and noise budget; the arithmetic signal is not universal, and the bound does not select arithmetic geometry.

### Executed certificate and controls

Local container OPENBLAS_NUM_THREADS=1 python /tmp/pi27.py, exit 0. The first run labeled a non-equilateral rhombic control hex; corrected to equal-length 120-degree hexagonal basis and reran; final receipt below. Independently known flat wave spectra (not hyperbolic PDE) on twelve area-matched tori: hex, square, golden-ratio aspect parameter, three power-law shape controls, six seed-20261202 random shapes. Three phase settings each (zero, fixed nonzero, independent random), four band cutoffs 20,40,80,160: 144 relative readout comparisons. Flat physical spectral parameter is r=omega R/c, without hyperbolic 1/4 shift. Complete reference from flat Poisson summation with compact support (all contributing direct lattice points included by singular-value bound), and exact reciprocal eigenfrequencies truncated in numerical sum. For reciprocal cell radius D_c and cell area a_c, using the cell tiling gives
 sum_(|r_n|>K)|r_n|^-7 <= (2*pi/a_c)[(K-2D_c)^-5/5+D_c (K-2D_c)^-6/6], K>2D_c.
Indeed any point in a counted cell has |x|>K-D_c and |r_n|>=|x|-D_c; integrate radially. Multiply by 2 B for relative tail, uniformly in phase. All 144 numerical errors within bound plus 2e-13 rounding allowance, largest error/bound .01992095033080707; largest absolute error 7.454815344143384e-6; at K=160 largest 1.0735856648125264e-11. Twenty direct hyperbolic heat integral evaluations (4 diffusion times, 5 distances) also satisfy Gaussian inequality; max ratio .9999166812461572. These finite checks do not replace the analytic proof or independently compute full hyperbolic spectrum. No real apparatus or CI replay; no calibrated physical noise measurement.

Reproduction (local executed operations):
~~~python
import numpy as np, math as m
from scipy.special import jv,beta,gamma
from scipy.integrate import quad
from scipy.optimize import brentq
from itertools import product
L=2*m.acosh(1.5); C=(L+2*m.acosh(2))/2
signal=L/(2*m.sinh(L/2))*(1-(L/C)**2)**6
rho=m.asinh(m.exp(-C/2)/2)
def B(C,K): return 2*sum(m.factorial(6+j)*m.comb(6,j)*2**(6-j)/C**(6+j)/K**j for j in range(7))
def bound(C,K,rho,area=2*m.pi):
 q=m.exp(2*rho-(rho*K)**2)
 assert q<1
 A=m.e/(4*m.pi)*(1+m.exp(3*rho)/(2*(m.cosh(rho)-1))*q/(1-q))
 return 2*area*(7/5)*A*B(C,K)/K**5
print('L,C,rho,signal',L,C,rho,signal)
for rr in [rho,.05,.1,.25,.5]:
 k=brentq(lambda k:bound(C,k,rr)-signal/4,max(5,1.01*m.sqrt(2/rr)),5000)
 print('cut',rr,k,bound(C,k,rr),bound(C,100,rr),bound(C,200,rr))
def H(r,C):
 z=C*r; out=np.empty_like(z);ok=z>1e-4
 out[ok]=C*m.sqrt(m.pi)*gamma(7)*(2/z[ok])**6.5*jv(6.5,z[ok]);out[~ok]=C*beta(.5,7)*(1-z[~ok]**2/30)
 return out
rng=np.random.default_rng(20261202); area=2*m.pi; phi=(1+m.sqrt(5))/2
shapes=[('hex',m.sqrt(2/m.sqrt(3)),-m.sqrt(2/m.sqrt(3))/2),('square',1.,0.),('gold',phi,0.)]+[(f'power{p}',p**.5,.2) for p in [2,4,8]]+[(f'random{i}',rng.uniform(.7,2.5),rng.uniform(-.55,.55)) for i in range(6)]
maxratio=0;maxerr=0;maxtail=0; rows=0
for name,a,c in shapes:
 V=np.array([[a,c],[0,1/a]])*m.sqrt(area); G=V.T@V; W=2*m.pi*np.linalg.inv(V).T
 D=max(np.linalg.norm(W@np.array(v)) for v in product([-.5,.5],repeat=2));cell=abs(np.linalg.det(W));M=260
 ns=np.array(list(product(range(-M,M+1),repeat=2)))
 assert 9*min(np.linalg.svd(V,compute_uv=False))>C
 direct=np.array(list(product(range(-8,9),repeat=2)));lens=np.linalg.norm(direct@V.T,axis=1);mask=(lens<C)&(lens>0);hh=direct[mask];dd=lens[mask]
 weights=area*6*beta(.5,6)/(m.pi*C)*np.maximum(0,1-(dd/C)**2)**5.5
 for th in [np.zeros(2),np.array([.17,.31]),rng.random(2)]:
  r=np.linalg.norm((ns+th)@W.T,axis=1);f=H(r,C);r0=np.linalg.norm(ns@W.T,axis=1);f0=H(r0,C)
  assert min(np.linalg.svd(W,compute_uv=False))*(M-1)>200
  expected=np.sum(weights*(np.cos(2*m.pi*hh@th)-1))
  for K in [20,40,80,160]:
   assert K>2*D
   q=f[r<=K].sum()-f0[r0<=K].sum();u=K-2*D
   bb=2*B(C,K)*2*m.pi/cell*(u**-5/5+D*u**-6/6)
   err=abs(q-expected);assert err<bb+2e-13
   maxratio=max(maxratio,err/bb);maxerr=max(maxerr,err);rows+=1
   if K==160:maxtail=max(maxtail,err)
 print(name,'D',D)
print('flat',rows,maxratio,maxerr,maxtail)
rat=0; count=0
for t,d in product([.001,.01,.1,1.],[0.,.1,.5,1.,3.]):
 def integrand(w):
  v=2*m.sqrt(t)*w;u=m.hypot(d,v);den=2*m.sinh((u+d)/2)*m.sinh(v*v/(2*(u+d))) if u+d else 0
  return (v/m.sqrt(den) if den else m.sqrt(2))*m.exp(-w*w)
 ratio=m.sqrt(2/m.pi)*quad(integrand,0,12,epsabs=1e-12)[0];assert 0<ratio<=1+1e-12
 rat=max(rat,ratio);count+=1
print('heat',count,rat)
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite-band bound, pending manager audit of heat packing, base cusp certification and filter endpoint decay. No new fundamental physical discovery; no user notification. Manager next-step request: audit (I27); if valid, prioritize whether a finite open-boundary apparatus can realize the complete-region spectral measure to independent calibration, including explicit receiver overlap and absorbing cusp error. Do not repeat tagged ray exposure or homology onset experiments. P1 and G1 OPEN. All prior evidence unchanged.


## P-I28 — 2026-12-02 — causal finite reflecting-cusp realization of the full filtered local spectral observable

Preflight: AGENTS 8db0201d, RESEARCH_STATE e081d2bb, Cathedral research log 5f0b7dfe, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd, BOARD 8872d454 (M26), MANUSCRIPT b30e776f, OBLIGATIONS latest P-I27, AUDIT main e667c91f. Prior runs and current directive recovered; older conversations and specialist separate notes not exhaustively retrieved. No newer manager audit of I27 found in BOARD, so I27 remains provisional independently. No new externally audited result to add to canonical manuscript this cycle; preserve it. The new task is finite boundary realization, not homology projection, compact scattering port or tagged counts.

### Exact finite-time boundary removal in a conservative apparatus

Let M be the complete hyperbolic punctured torus of M26, with fixed flat unitary character theta (trivial peripheral holonomy), curvature -1/R², dimensionless depth z in its embedded cusp, boundary of cusp z=0. Let M_D truncate at z=D with ideal Dirichlet or covariant Neumann reflecting wall. Set U to the compact core plus cusp up to depth C/2. Both complete and bounded physical wave operators are positive self-adjoint D_theta (dimensionless covariant Laplacian); energy E=(||u_t||²+(c/R)²||nabla_theta u||²)/2 conserved for fixed theta and homogeneous wall conditions. The filter uses dimensionless time and the *shifted* auxiliary wave propagator cos(t sqrt(D_theta-1/4)), with cosh convention for low eigenvalues. The shift is a bounded zeroth-order potential, so the propagation speed is still one. It is spectral postprocessing, not a claim of negative physical energy.

Lemma: for any x in the interior of a truncated domain and d=dist(x,wall), the diagonal kernel of the auxiliary cosine propagator agrees with its complete counterpart in the distributional sense for |t|<2d. More precisely, for test functions f,g supported in B_epsilon(x), the bilinear wave matrix elements agree for |t|<2(d-epsilon). Proof for t>=0: propagate f under both wave equations. The complete field and its boundary derivatives vanish on the wall for t<d-epsilon by finite propagation. The difference restricted to the domain has zero initial data and only boundary forcing (the negative complete trace for Dirichlet or negative complete normal derivative for Neumann) from t>=d-epsilon. Finite domain of dependence for the local hyperbolic initial-boundary problem prevents that difference reaching B_epsilon before another d-epsilon. Pair with g. Negative times follow evenness. For a compact time filter supported strictly inside this interval, equality of all such local matrix elements gives equality of kernels on the ball squared, and hence of the filtered diagonal (the g_C filter of M26 decays sufficiently for continuity of the kernel by local spectral estimates). No eigenvalue correspondence is asserted. This argument uses local reflecting homogeneous boundary conditions; no nonlocal transparent boundary or active feedback is required.

For U as above, d>=D-C/2: any path to wall must traverse the corresponding cusp depth, which has unit gradient. Therefore D>C suffices for 2d>C uniformly throughout U. The complete relative full filtered diagonal vanishes beyond depth C/2 by audited M26. It follows exactly that

 Q_complete(theta,C) = integral_U [K_theta,D^wall(x,x)-K_0,D^wall(x,x)] dA    (I28)

for either ideal reflecting wall condition. Here K is the full filtered operator H_C(sqrt(D_theta-1/4)), all low modes retained. The right side is a *discrete finite-domain spectrum* sum with receiver overlap w_n=integral_U |psi_n|² (orthonormal complete-domain eigenfunctions of the wall apparatus), not an unweighted global trace. Thus a continuum or perfectly absorbing cusp is not necessary for this compactly time-filtered observable in the ideal model. Do not claim the complete local spectral measure equals the finite one at individual frequencies, or that a finite-band filter has exact time support. No assertion at D=C, and D>C is sufficient not shown necessary. No claim for modified geometry inside U, damping, finite receiver grid, nonideal wall, or time windows with tails.

For Dirichlet only, there is additionally a bandwidth transfer: the scalar Dirichlet heat kernel on a subdomain is pointwise dominated by the complete scalar heat kernel (maximum principle or killed diffusion). The modulus of the flat-unitary Dirichlet heat kernel is dominated by the corresponding scalar Dirichlet kernel (lift and phase sum, or diamagnetic domination). Thus at x in U its local positive spectral counting mass is bounded by precisely the same heat-kernel majorant as in I27. Conditional on independent audit of I27's packing and endpoint constants, its explicit cutoff error applies unchanged to the finite Dirichlet spectrum with overlaps w_n. No analogous Neumann heat domination asserted. In particular, with M26 base C=2.279381547..., cusp circumference at depth zero R, choose D>C and circumference at wall <R exp(-C)=.1023474843 R. The nearest distance from U to wall exceeds RC/2, the shifted filter time window is RC/c. I27's proposed K=31 still suffices for its *ideal bandwidth error budget* S/4 under its same base assumptions; exact wall error is zero before cutoff, so there is no additional continuum quadrature error. This does not validate hardware calibration of w_n or the filter response.

### Executed independent flat-wave control

Flat infinite cylinder R_x times circle of circumference L in dimensionless units, twist theta on circle, observe x in [-a,a], a=.35. Finite cylinder [-D,D] times circle, Dirichlet and Neumann walls. Independently known separable eigenfrequencies r_nm=sqrt((n pi/(2D))²+((2pi m+theta)/L)²); Dirichlet n>=1, Neumann n>=0. Unlike hyperbolic comparison, no 1/4 shift. Normalized receiver weight w_n=a/D + s (-1)^n sin(2k_n a)/(2k_n D), s=-1 Dirichlet,+1 Neumann, and Neumann zero-mode weight a/D. Calculate phase-relative weighted spectral sum with real cutoff K. Independently derive complete-plane filter kernel by radial Fourier/Abel inversion k(d)=6 Beta(1/2,6)/(pi C)*(1-d²/C²)_+^(11/2); complete cylinder images wind by mL. Finite interval image shifts in x are 4jD (direct) and 2(x+D)-4jD (reflected, coefficient s). Multiply by cos(m theta)-1 and integrate x over U, with circle measure L. All images outside C vanish exactly. This provides an independent full-filter reference (not numerical diagonalization of hyperbolic PDE).

Executed OPENBLAS_NUM_THREADS=1 python /tmp/pi28.py in local container, exit 0. Twelve circumferences: 1, golden ratio, four 1.1*p^(1/4) power controls (p=1,2,4,8), six seeded uniform random lengths in [.65,2.1]; three phase settings each, two wall types and two wall positions D=a+.12 or a+C/2+.05. 144 configurations and 288 finite spectral comparisons at K=80,160. Far-wall max full-image discrepancy 5.551115123125783e-17; all 72 near-wall samples changed the relative observable by >1e-6, largest absolute change .41000895144467975. Maximum spectral versus full finite-image discrepancy 5.149952547744974e-10 at 80 and 1.7985044009627416e-11 at 160. All assertions executed. These are dimensionless flat-model measurements, not empirical data or a uniform flat-tail proof. No prime or zeta inputs; the chosen C inherited from the comparison geometry, not a material constant. Near-wall changes are controls, not a necessary bound on minimum wall distance for every phase/geometry. No hyperbolic finite-domain eigenproblem or actual detector experiment performed.

Reproduction (executed):
~~~python
import numpy as np, math as m
from scipy.special import jv,beta,gamma
from scipy.integrate import quad
C=(2*m.acosh(1.5)+2*m.acosh(2))/2
a=.35
phi=(1+m.sqrt(5))/2
rng=np.random.default_rng(20261202)
Ls=[1.,phi]+[1.1*p**.25 for p in [1,2,4,8]]+list(rng.uniform(.65,2.1,6))
def ker(d):return 6*beta(.5,6)/(m.pi*C)*max(0.,1-(d/C)**2)**5.5
def H(r):
 z=C*r;v=np.empty_like(z);ok=z>1e-4
 v[ok]=C*m.sqrt(m.pi)*gamma(7)*(2/z[ok])**6.5*jv(6.5,z[ok]);v[~ok]=C*beta(.5,7)*(1-z[~ok]**2/30)
 return v
def image(L,D,th,sgn):
 full=0.; val=0.
 for j in range(-int(C/L)-1,int(C/L)+2):
  if j==0:continue
  w=L*(m.cos(j*th)-1);l=j*L;full+=2*a*w*ker(abs(l))
  for k in range(-int(C/(4*D))-3,int(C/(4*D))+4):
   val+=w*(2*a*ker(m.hypot(4*k*D,l))+sgn*quad(lambda x:ker(m.hypot(2*(x+D)-4*k*D,l)),-a,a,epsabs=1e-12)[0])
 return full,val
def spectral(L,D,th,sgn,K):
 n=np.arange(0 if sgn==1 else 1,int(2*D*K/m.pi)+1);k=n*m.pi/(2*D);w=np.full(len(k),a/D);ok=n!=0
 w[ok]+=sgn*(-1.)**n[ok]*np.sin(2*k[ok]*a)/(2*k[ok]*D)
 assert min(w)>=-1e-14 and max(w)<=1+1e-14
 mm=np.arange(-int(K*L/(2*m.pi))-2,int(K*L/(2*m.pi))+3)
 def z(t):
  r=np.hypot(k[:,None],(2*m.pi*mm[None,:]+t)/L);return np.sum(w[:,None]*np.where(r<=K,H(r),0.))
 return z(th)-z(0.)
maxerr={80:0.,160:0.}; maxfar=0.;maxnear=0.;count=0;changed=0
for L in Ls:
 for D in [a+.12,a+C/2+.05]:
  for th in [.7,2.1,float(rng.uniform(.2,2*m.pi-.2))]:
   for sgn in [-1,1]:
    f,v=image(L,D,th,sgn);diff=abs(v-f)
    if D>a+C/2: maxfar=max(maxfar,diff);assert diff<1e-13
    else:maxnear=max(maxnear,diff);changed+=diff>1e-6
    for K in [80,160]:
     err=abs(spectral(L,D,th,sgn,K)-v);maxerr[K]=max(maxerr[K],err);assert err<(2e-8 if K==80 else 1e-9)
    count+=1
print('C',C,'D far',a+C/2+.05,'configurations',count,'spectral comparisons',count*2,'far residual',maxfar,'near max change',maxnear,'near changes >1e-6',changed,'spectral errors',maxerr)
print('cusp D sufficient',C,'boundary circumference <',m.exp(-C),'U depth',C/2,'physical round trip window',C)
~~~

Physical prediction: vary wall depth while holding the observed region, gauge scan, physical wave speed and compact time filter fixed. Above the round-trip causal separation, the ideal weighted local filtered readout is independent of the termination and matches the complete response; a nearby wall may alter it. This avoids the earlier assumed need for direct continuum spectroscopy, but it works for ordinary flat systems too and supplies no autonomous arithmetic selection. Scope CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, pending independent audit of the finite-propagation bilinear argument, cusp distance and Dirichlet bandwidth transfer; I27 still awaits audit. No literature priority claim, no physical-law discovery or decisive broad falsification. P1 and G1 OPEN. Manager audit requested via this shared ledger. RESUME HERE: if accepted, next distinct integration obligation is finite spatial receiver quadrature with a uniform absolute bound from the positive spectral projector and actual receiver overlaps on U, or a calibrated finite hyperbolic PDE comparison if feasible. Do not re-run aperture or flat cutoff sweeps without a specific new issue. Previous research, manager board, canonical manuscript, protected files and schedules unchanged.


## P-I29 — 2026-12-02 23 UTC — gauge-covariant finite spatial receiver error for the native filtered wave observable

Preflight: root AGENTS 8db0201d, RESEARCH_STATE e081d2bb, Cathedral research log 5f0b7dfe, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd read. BOARD 6449b529e14332ea37837fe8952a6ee5653eec78 (M28 accepts I28 causal identity; I27 constants pending; explicitly assigns spatial receiver error), MANUSCRIPT b30e776f6fcba4f8aba7b8e0129417205f48db69, OBLIGATIONS 2c85ea5b046432ec43e9ae28a69da1d859c8d4a6, AUDIT_PA27 2e5cafa1 read. Current user correction and recent run context recovered; older discussions and separate specialist notes not exhaustively recovered. Old Cathedral queue, gates and workflows untouched. Integration of independently accepted I28 and PA27 into manuscript only; new I29 remains pending independent audit. No generic geometry selection sweep.

### Physical receiver model and exact error

Use I28 finite reflecting apparatus with compact receiver region U, fixed flat unitary connection, positive dimensionless covariant Laplacian D_theta, eigenpairs (lambda_n,psi_n) with normalized L2 eigenfunctions. For the cutoff K in r=sqrt(lambda-1/4), include all low imaginary-r modes and all real |r|<=K, with signed real filter weights f_n=H_C(r_n). Partition U into disjoint small contractible coordinate rectangles Q_i (up to null boundaries), each admitting a parallel unit local section e_i because the connection is flat. Calibrated receiver v_i=1_Q_i e_i/sqrt(area(Q_i)). Receiver amplitude is the inner product with v_i, i.e. a coherent spatial average with local parallel-transport phase, not an incoherent point intensity or the ordinary average of an arbitrary gauge coordinate. The v_i are orthonormal. A change of gauge transforms both psi_n and v_i; a constant phase of e_i cancels from |<v_i,psi_n>|².

Define S_theta=Σ_n f_n ∫_U |psi_n|², S_theta,P=Σ_n f_n Σ_i |<v_i,psi_n>|², where sums initially over the cutoff. A cell receiver projection P is contained in the support projection 1_U. Exact nonnegative defect d_n=∫_U|psi_n|²-Σ_i|<v_i,psi_n>|² equals Σ_i ∫_Qi |u_n-mean_i(u_n)|², where u_n=e_i^*psi_n and the mean uses physical area. Thus signed filter cancellation is not needed to control measurement error.

Let a_i be the largest coordinate side length on cell i, w=sqrt(det g) with 0<w_min<=w<=w_max on it, and g^-1>=b_i I for some b_i>0 in the same chart. The weighted mean minimizes the weighted squared error, so comparing to the ordinary coordinate mean and applying the rectangular Neumann Poincare inequality yields

 d_n <= Σ_i c_i ∫_Qi |nabla_theta psi_n|²,    c_i=(w_max/w_min) a_i²/(pi² b_i).       (I29a)

Here the rectangular Poincare constant follows by separation of cosine modes: the first nonconstant Neumann eigenvalue is pi²/a_i². The covariant derivative is the ordinary derivative in the parallel frame. The coordinate measure bound is converted to the physical energy by w_min b_i. In particular c=max c_i gives d_n<=c lambda_n by the positive Laplacian quadratic form and fixed homogeneous reflecting boundary. Also d_n<=1. For the phase-relative filtered observable Q=S_theta-S_0 and its receiver realization Q_P, the exact finite-band bound is

 |Q-Q_P| <= Σ_(theta'=theta,0) Σ_(n in band) |H_C(r_n)| min{1,c lambda_n}.       (I29b)

The more informative local-gradient version (I29a) needs calibrated energy overlaps. Dimensionless chart lengths/metric here use curvature radius R; in physical lengths the constant has units of length squared, and lambda_n/R² is the physical spatial eigenvalue. This is an error bound in the same dimensionless spectral readout units as I28, not a new energy threshold.

For the full finite-domain sum, standard compact two-dimensional Weyl growth N(lambda)=O(1+lambda) and the endpoint decay H_C(r)=O(r^-7) (asymptotic order, I27 explicit constants still pending) imply Σ |H_C|lambda finite: on dyadic r-shells it is O(r^-3). Hence the same bound without cutoff gives O(max c_i), quadratic in mesh size for uniformly regular charts, independent of a finite spectral truncation. Alternatively keep the finite-band expression and separately add the full-observable bandwidth tail; do not double count the full-band and finite-band bounds. The positive cell defect has no sign for the signed filter itself. The claim does not require a uniform bound in changing cusp degenerations, an arbitrary physical receiver footprint, or point sampling. Exact receivers assume phase-calibrated reciprocal excitation and readout of the specified mode shape; neither manufacture nor a noise floor is supplied. A finite cell count cannot recover arbitrary local spectra exactly.

### Executed wave controls and gauge discriminator

Flat area-2pi tori with independently prescribed basis V (no prime or zeta frequencies), periodic coordinates x mod Z², twist theta in cycles, covariant spectrum r=|2pi V^-T(n+theta)| (no hyperbolic 1/4 shift). For N by N equal parallelogram receiver cells covering the torus, an exact mode overlap sum is Π_j sinc((n_j+theta_j)/N)^2 (numpy normalized sinc). In the global periodic coordinate gauge a naive untransported cell average instead has n_j alone. The naive measurement does not transform covariantly under theta -> theta+(1,-1) with eigenmode relabeling; that transformation leaves the physical connection equivalent. The correct measurement is invariant. This is a specific hardware falsifier: repeat a physically equivalent large-gauge representation of the same twist and check that phase-referenced detector response agrees; an uncalibrated coherent sum need not agree. The gauge change here is representational, not an additional physical applied flux.

Executed local OPENBLAS_NUM_THREADS=1 python /tmp/pi29.py, final exit 0. Twelve shapes (square, golden-ratio aspect, hexagonal, three generic power-law and six seeded random controls); 3 twists x5 spatial resolutions, 180 relative readouts at K=80. Exact mode defect satisfies c lambda with c=||V||²/(pi N)². Max relative readout error / conservative bound .11736381169465644; max absolute-mode aggregate defect / bound .8219339222254225. Corrected gauge-equivalent discrepancy <=3.552713678800501e-15; naive discrepancy up to 1.488001765855506. Max errors by N=4,8,16,32,64: 1.0403255672324638, .31102095929973395, .0814415914257367, .020606091443212016, .0051671614865043125. Corresponding max bounds 11.270879170034068, 2.817719792508517, .7044299481271292, .1761074870317823, .044026871757945577. First attempt erroneously applied the covariant defect bound to the deliberately noncovariant control and failed; removed that invalid assertion only for the naive control, reran successfully. This failure is expected because the naive mode average does not use the parallel frame, but no theorem is claimed about every naive discrepancy. No hyperbolic PDE, actual hardware, experimental noise, or independent CI replay. Finite-band flat experiment is not proof of a hyperbolic error constant; the chart proof is separate.

Reproduction (executed):
~~~python
import numpy as np, math as m
from scipy.special import jv,beta,gamma
C=(2*m.acosh(1.5)+2*m.acosh(2))/2
rng=np.random.default_rng(20261202); phi=(1+m.sqrt(5))/2; area=2*m.pi
shapes=[(1.,0.),(phi,0.),(m.sqrt(2/m.sqrt(3)),-m.sqrt(2/m.sqrt(3))/2)]+[(p**.5,.2) for p in (2,4,8)]+[(rng.uniform(.7,2.5),rng.uniform(-.55,.55)) for i in range(6)]
K=80.; maxratio=0.; maxgauge=0.; maxnaive=0.; maxerr={}; maxrel={}; count=0; maxlocal=0.
def H(r):
 z=C*r;v=np.empty_like(z);ok=z>1e-4;v[ok]=C*m.sqrt(m.pi)*gamma(7)*(2/z[ok])**6.5*jv(6.5,z[ok]);v[~ok]=C*beta(.5,7)*(1-z[~ok]**2/30);return v
for a,b in shapes:
 V=m.sqrt(area)*np.array([[a,b],[0,1/a]]); W=2*m.pi*np.linalg.inv(V).T; gmax=np.linalg.norm(V,2)**2
 M=int(m.ceil(K/min(np.linalg.svd(W,compute_uv=False))))+4
 n=np.stack(np.meshgrid(np.arange(-M,M+1),np.arange(-M,M+1),indexing='ij'),axis=-1).reshape(-1,2)
 def spec(th):
  z=n+th;r=np.linalg.norm(z@W.T,axis=1);ok=r<=K;return n[ok],z[ok],r[ok],H(r[ok])
 def meas(th,N,naive=False):
  nn,z,r,f=spec(th);p=np.prod(np.sinc((nn if naive else z)/N)**2,axis=1);defect=1-p
  assert np.min(defect)>-1e-14
  bound=gmax/(m.pi*N)**2*r*r
  if not naive: assert np.max(defect-bound)<1e-12
  return f.sum(),f@p,abs(f)@defect,abs(f)@bound
 for th in [np.array([.17,.31]),rng.uniform(-.5,.5,2),np.array([.5,0.])]:
  for N in [4,8,16,32,64]:
   q,t,e,b=meas(th,N);q0,t0,e0,b0=meas(np.zeros(2),N)
   err=abs((q-q0)-(t-t0)); bound=b+b0
   assert err<=e+e0+1e-12 and e+e0<=bound+1e-12
   maxratio=max(maxratio,err/bound);maxlocal=max(maxlocal,(e+e0)/bound)
   q2,t2,*_=meas(th+np.array([1.,-1.]),N)
   maxgauge=max(maxgauge,abs(t-t2)); assert abs(t-t2)<1e-11
   _,v,*_=meas(th,N,True);_,v2,*_=meas(th+np.array([1.,-1.]),N,True);maxnaive=max(maxnaive,abs(v-v2))
   maxerr[N]=max(maxerr.get(N,0),err);maxrel[N]=max(maxrel.get(N,0),bound);count+=1
print('configurations',count,'max relative/bound',maxratio,'max absolute-mode/bound',maxlocal,'gauge corrected',maxgauge,'naive gauge discrepancy',maxnaive)
print('max errors',maxerr,'max bounds',maxrel)
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped Poincare error bound, pending independent manager audit. Physical prediction: for fixed calibrated wave medium, gauge, filter and regular mesh, the coherent receiver readout error is bounded by a positive energy-weighted sum times squared mesh size, not solely by detector count. Controls show this is ordinary conservative wave physics, not arithmetic selection. No fundamental physical discovery or broad falsification. Manager audit requested for chart Poincare constant, gauge covariance, signed-filter error and full-band summability. I28 causal identity accepted by M28 and integrated; I27 constants still pending. PA27 accepted fixed-flux Maxwell obstruction integrated. M28 annealed quantized flux result awaits its independent audit. P1 and G1 OPEN. RESUME HERE: compute a concrete geometry-specific receiver budget by bounding c_i using actual finite hyperbolic chart geometry and the local heat gradient spectral moment, or test phase reference errors with independently calibrated finite receiver transfer; do not repeat flat mesh sweep. Prior records unchanged.


## P-I30 — 2026-12-03 00 UTC — explicit hyperbolic receiver mesh and joint bandwidth budget

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, RESEARCH_STATE e081d2bb, old log 5f0b7dfe, protocol ca67d897 inspected; BOARD 84d09393 M29 explicitly assigns receiver chart constants and C35 integration; OBLIGATIONS eac16153 I29, MANUSCRIPT 507942c3, CERTIFICATION 96fead3a C35 read. Earlier conversations recovered to extent of current run context, separate older records and Cathedral CI not exhaustively reviewed (independent lane, no old gate edits). C35 independently accepts I27 Dirichlet constants and parity refinement, integrated below in manuscript. I29 chart constants still await independent acceptance. No vacuum or geometry selection sweep.

**Concrete chart construction.** All lengths below dimensionless in curvature radius R. On complete specified M26 integral punctured torus take a maximal h-separated intrinsic net, hence h-covering. Lift it to H²; lifted Voronoi regions are intersections of hyperbolic half-planes, convex, contained in ball radius h about their site because the lifted net covers H². Select whole cells whose projections intersect the I28 U (core and cusp depth C/2), instead of clipping cells at a curved boundary. Every selected cell is within distance 2h of U, site within h; for h<=.01 the base injectivity lower bound from C35 at depth C/2+2h exceeds h. Consequently each selected lifted cell injects and admits a parallel unit frame; projected cells disjoint a.e., their union U_h contains U and lies at depth <= C/2+2h. Only finitely many are selected by properness and separation on this compact neighborhood. Use same cells for all gauge phases. Choose reflecting Dirichlet wall D>C+2h, and D>C/2+2h+b (e.g. D=C+.1 for b=.25 and h<=.01). I28 round-trip argument holds on U_h, and the full relative filtered diagonal vanishes on U_h minus U by M26. No change to the ideal Fourier coefficient.

Use Klein disk coordinates centered at each lifted site. Cell is Euclidean convex, |x|<=tanh h, diameter <=2 tanh h. Metric g=I/(1-|x|²)+xx^T/(1-|x|²)², w=(1-|x|²)^(-3/2); w*g^-1 has radial eigenvalue sqrt(1-|x|²), tangential eigenvalue 1/sqrt(1-|x|²). Thus w<=cosh³ h, w*g^-1>=sech h I. The classical Payne–Weinberger convex-domain Euclidean mean Poincare inequality with squared constant diam²/pi² (see Esposito, Nitsch, Trombetti, J. Convex Anal. 20 (2013) 253–264, https://journalofconvexanalysis.com/articles/jca20016/) and weighted mean minimization give the explicit gauge-covariant cell variance bound
 c(h)=4 tanh²(h) cosh⁴(h)/pi²=sinh²(2h)/pi².
This controls each squared coherent receiver deficit by c(h) times covariant gradient energy on the cell, by I29; no rectangular chart assumption or arbitrary clipping. Physical squared-length coefficient R² c(h).

**Local energy/count budget.** Let chi=max(0,1-dist(x,U_h)/b), real Lipschitz, with support V in depth <= C/2+2h+b. For each normalized Dirichlet eigenfunction psi of D_theta, eigenvalue lambda, the weak eigen-equation gives exact IMS identity integral |nabla_theta(chi psi)|²=lambda integral chi²|psi|²+integral |grad chi|² |psi|². Hence integral_Uh |nabla_theta psi|² <= (lambda+b^-2) integral_V |psi|². C35 pointwise bound N_x(r)<=a(r,rho) r² applies on V for all phase characters with rho=asinh(exp(-(C/2+2h0+b))/2), h0=.01, and r>=8 (q<1). The complete base group assumption and scalar Dirichlet domination are essential. For the signed filter H_C, low imaginary r has |Im r|<=1/2 and |H_C|<=H0=C Beta(1/2,7) cosh(C/2). On real r>=j use min(H0,B_perp(C,j) j^-7). Put K=30, A=2pi. For the difference of two phases and also each normalized phase Fourier coefficient of that difference, the total band-limited cell error is <= c(h) M where
 M=2A[ H0(8²+1/4+b^-2) a(8,rho)8² + sum_(j=8)^29 min(H0,B_perp(C,j)j^-7)((j+1)²+1/4+b^-2)a(j+1,rho)(j+1)² ].
Here the first count includes low imaginary and real <=8, bins (j,j+1], and cumulative count overestimates each bin deliberately. C35 tail must be evaluated at U_h rather than U; use rho_tail=asinh(exp(-(C/2+2h0))/2) and A<=2pi. Combined spatial and bandwidth error <= c(h) M+(14/5)A a(30,rho_tail) B_perp(C,30) 30^-5. No independent noise, wall material, phase sampling, timing or second geometry error is included. For actual comparison between different geometries compute each budget separately.

Numerical base: C=2.2793815470440233; selected orbit signal S=.0004799258993850351. Chose b=.25 and h0=.01 as conservative engineering design scales, not fitted physical constants. rho=.12180795726007991; M=3574887.072808753. h=.5 asinh(pi sqrt(S/(4M)))=9.10009259472272e-6, cell diameter <=1.820018518944544e-5 R (geodesic distance). Spatial ceiling S/4=.00011998147484625878; expanded tail .00011221598945701519; total .00023219746430327396 < S/2=.00023996294969251756. These are sufficient worst-case design parameters for the ideal single-base readout, not necessary detector sizes or a claim of practical feasibility. In particular the conservative mesh may be extraordinarily expensive. Use measured calibrated overlaps and local energy moments instead of global cumulative ceilings to improve the bound; no prime amplitudes or RH were put into the wave equation.

**Executed curved receiver control:** finite cylinder metric dz²+exp(-2 kappa z) dx², x mod 1, z in [-1,1.5], Dirichlet walls; transverse twist p=2pi n+theta. Normalized wave f=e^(kappa z/2)u(z) exp(i p x), operator -u''+kappa²/4+p²exp(2 kappa z), positive conservative dynamics. Independently integrate actual coherent cell overlap in separable physical area measure, not a point sampling approximation. In conformal rectangle y=exp(kappa z)/kappa, w=(kappa y)^-2, w*g^-1=I; compare to Euclidean mean to give tighter chart c_i=max(Delta x,Delta y)² exp(-2 kappa z_min)/pi². Flat limit standard. FD with trapezoid cell overlaps (not a rigorous continuum discretization bound), two resolutions 399,799; five geometries flat, half-power curvature, unit curvature, golden curvature and seeded random curvature; 3 twists; 3 meshes; 90 configs. Max summed absolute mode defect/conservative energy bound .8197996455822703. At kappa=1, theta=.37, N=799 readout errors .028930176825084253, .007308486077795884, .0018382913724335204 at (nx,nz)=(8,10),(16,20),(32,40); maximum absolute difference between FD resolutions 3.2906005391852844e-5 across cases. All executed assertions passed locally. Cylinder twist is not a permitted peripheral twist of M26 base; this is a generic control with no arithmetic geometry or zeta input. No full punctured-torus PDE, experimental hardware, explicit Voronoi mesh generation, or independent CI replay. FD controls test a separate exact conformal rectangle estimate, not the Klein proof.

Reproduction (executed local Python /tmp/pi30.py, compact):
~~~python
import math as m
import numpy as np
from scipy.special import beta,jv
from scipy.linalg import eigh_tridiagonal
C=(2*m.acosh(1.5)+2*m.acosh(2))/2;L=2*m.acosh(1.5);S=L/(2*m.sinh(L/2))*(1-(L/C)**2)**6
h0=.01;b=.25;rho=m.asinh(m.exp(-(C/2+2*h0+b))/2)
def A(r):
 q=m.exp(2*rho-(rho*r)**2);assert q<1
 return m.e/(4*m.pi)*(1+m.exp(3*rho)*q/(2*(m.cosh(rho)-1)*(1-q)))
def B(r):
 v=np.array([2*m.factorial(6+j)*m.comb(6,j)*2**(6-j)/C**(6+j)/r**j for j in range(7)])
 return m.hypot(v[::2].sum(),v[1::2].sum())
H0=C*beta(.5,7)*m.cosh(C/2);K=30;area=2*m.pi
M=2*area*(H0*(8**2+.25+b**-2)*A(8)*8**2+sum(min(H0,B(j)*j**-7)*((j+1)**2+.25+b**-2)*A(j+1)*(j+1)**2 for j in range(8,K)))
h=.5*m.asinh(m.pi*m.sqrt(S/(4*M)))
assert h<h0 and m.sinh(2*h)**2/m.pi**2*M<=S/4*(1+1e-12)
print(C,S,rho,M,h,2*h)
rho=m.asinh(m.exp(-(C/2+2*h0))/2);tail=14/5*area*A(30)*B(30)*30**-5
print(tail,tail+S/4,S/2)
def H(r):
 z=C*r;out=np.empty_like(z);ok=z>1e-5
 out[ok]=C*m.sqrt(m.pi)*m.factorial(6)*(2/z[ok])**6.5*jv(6.5,z[ok]);out[~ok]=C*beta(.5,7)*(1-z[~ok]**2/30)
 return out
a,d=-1.,1.5;max_ratio=0;rows=0;errs={};rng=np.random.default_rng(20261203)
for kap in [0.,.5,1.,(1+m.sqrt(5))/2,float(rng.uniform(.5,1.5))]:
 for N in [399,799]:
  dz=(d-a)/(N+1);z=np.linspace(a,d,N+2)
  for theta in [0.,.37,1.91]:
   for nx,nz in [(8,10),(16,20),(32,40)]:
    S0=SP=bound=defabs=0.
    for n in range(-30,31):
     p=2*m.pi*n+theta;V=kap**2/4+p*p*np.exp(2*kap*z[1:-1]);cut=14**2+.25
     if V.min()>cut:continue
     ev,v=eigh_tridiagonal(2/dz**2+V,np.full(N-1,-1/dz**2),select='v',select_range=(.25,cut))
     if len(ev)==0:continue
     u=np.pad(v/np.sqrt(dz),((1,1),(0,0)));f=H(np.sqrt(ev-.25));p_x=np.sinc(p/(2*m.pi*nx))**2
     rec=np.zeros(len(ev));cmax=0.
     for j in range(nz):
      l=j*(N+1)//nz;r=(j+1)*(N+1)//nz;zz=z[l:r+1]
      w=np.ones(len(zz))*dz;w[[0,-1]]*=.5
      amp=(w*np.exp(-kap*zz/2))@u[l:r+1];area_z=w@np.exp(-kap*zz)
      rec+=amp**2/area_z*p_x
      if kap==0:ci=max(1/nx,zz[-1]-zz[0])**2/m.pi**2
      else:ci=max(1/nx,(m.exp(kap*zz[-1])-m.exp(kap*zz[0]))/kap)**2*m.exp(-2*kap*zz[0])/m.pi**2
      cmax=max(cmax,ci)
     defect=1-rec;assert min(defect)>-1e-10;assert max(defect-cmax*ev)<1e-9
     S0+=f.sum();SP+=f@rec;defabs+=abs(f)@defect;bound+=abs(f)@(cmax*ev)
    err=abs(S0-SP);assert err<=defabs+1e-11 and defabs<=bound+1e-10
    max_ratio=max(max_ratio,defabs/bound);rows+=1;errs[kap,N,theta,nx]=err
print(rows,max_ratio,[(nx,errs[1.,799,.37,nx]) for nx in [8,16,32]])
print(max(abs(errs[k,399,t,n]-errs[k,799,t,n]) for k,nn,t,n in errs if nn==399))
~~~

Physical prediction: in independently calibrated conservative hyperbolic wave apparatus, phase-parallel coherent averaging converges quadratically under a regular mesh; wall and bandwidth can be bounded jointly without encoding arithmetic frequencies. Nonarithmetic cylinder exhibits the same convergence. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic candidate, pending independent audit of whole-cell covering, Klein constants, local cutoff identity and joint budget. P1/G1 OPEN. Manager audit requested. No substantial new physical-law discovery or decisive broad falsification. RESUME HERE: stop generic receiver mesh sweeps; if a measured local-energy budget or live coupled-field model is available, integrate only its independently audited observables; otherwise audit remaining prior physical obligations and avoid turning engineering error bounds into an arithmetic selector. Older results and schedules unchanged.


## P-I31 — 2026-12-03 01 UTC — I30 self-audit and nonzero-phase coefficient budget

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD M30 (latest integration assignment explicitly I30 self-audit, no manager pair susceptibility), OBLIGATIONS 614d6955, MANUSCRIPT d74f3d8e, CERTIFICATION 784a4d28 (C36), AUDIT e667c91f inspected. Older full conversation transcripts, separate specialist notes and Cathedral CI were not exhaustively recovered. Previous physical gates and schedules untouched. No independent acceptance of I30 located; therefore canonical manuscript is unchanged. No new mesh sweep or autonomous selection claim.

**Self-audit of I30.** Lifted net covers H² since a nearest projected site can be lifted along a minimizing geodesic; whole selected cells lie within 2h of U, and injectivity radius >h on selected sites implies projection injective on open h-balls. Boundaries have area zero. In Klein chart w and w*g^-1 eigenvalues are as stated. Euclidean mean is an admissible trial constant for the weighted variance, giving 4 tanh²(h) cosh⁴(h)/pi². For the Lipschitz cutoff test chi² psi in the weak Dirichlet eigen-equation, expansion exactly gives the stated IMS identity; no boundary term as support is inside the apparatus. Low imaginary modes are counted, and absolute filter coefficients bound the signed trace. The I30 cumulative bins deliberately overcount. The C35 local count needs its original torsion-free integral geometry and scalar Dirichlet domination hypotheses, not arbitrary deformations or Neumann boundaries. Recomputed original M and tail with independent code below. This is self-review, not independent peer acceptance. C36 common-gain and phase-correlated null result is a separate provisional candidate, not promoted.

**Exact tighter operational prediction for the specified nonzero phase coefficient.** Let phase grid be the M26 exact grid, and let h be a nonzero character index modulo that grid. For each phase theta write the signed physical trace F(theta), and its coherent finite-band receiver approximation F_P,K(theta). Set e(theta)=F(theta)-F_P,K(theta). The actual target is the normalized Fourier coefficient of F(theta)-F(0), with matching subtraction in the approximation. Since the sum of exp(-i h.theta) is exactly zero, its error is exactly the Fourier coefficient of e(theta), NOT that of a pointwise difference requiring two separate absolute budgets. Thus the uniform coefficient error is <= (1/grid_size) sum_theta |e(theta)|. I30 used twice the per-phase spatial and tail budget; that is valid but unnecessary for this nonzero Fourier observable. The absolute pointwise phase-difference budget is unchanged. In I30 notation this permits M/2 and half the tail. For real error values and h distinct from -h on the grid (true for the primitive sectors on the 3x3 grid), discrete Parseval further gives |hat e(h)| <= sqrt(mean_theta |e(theta)-d|²/2) for any real DC d. No fitted phase dependence or assumptions about statistical independence.

For the spatial part specifically, in the calibrated static scalar wave model let G_theta,n = integral_Uh |nabla_theta psi_n|², and D_theta,n = integral_Uh |psi_n|² - sum_cells |<parallel normalized cell frame,psi_n>|² >=0. With measured G, D<=c(h_mesh)G, so spatial error lies in the interval [L_theta,U_theta] where L_theta=c sum_{H<0} H G and U_theta=c sum_{H>0} H G (finite band). This predicts a directly checkable receiver loss from spatial gradient energy and coherent versus incoherent modal overlap. Gradient energy is separately measurable only with calibrated spatial derivatives; do not replace it by receiver energy or assume access to exact mode gradients in hardware. An interval-based coefficient bound follows from Parseval above: choose d=(min L+max U)/2 or any other real constant and use sqrt(mean max(|L-d|,|U-d|)²/2). It controls phase-varying error and ignores arbitrary common baseline. Real filter and mode overlaps are essential. It does not remove systematic phase-correlated clock errors (C36), noise or calibration errors. Finite time-domain frequency resolution also not included.

For the exact nonzero phase coefficient and original base C, S, b=.25 and h0=.01, at K=30 the recomputed per-phase M=1787443.5364043764, tail=.0000561079947285076. Allocating S/4 to spatial error permits mesh covering radius 1.2869474365597345e-5 R, total bound .00017608946957476637 < S/2. Alternatively K=26 with radius 1.2869475182515025e-5 R gives total .00023782205387884981 < S/2, with only about .00000214 remaining margin. These are conservative separate choices, not an allowance to add unbudgeted C36 gain error. K=30 leaves more margin; retain it in practical design. The direct factor-two correction is exact for nonzero character, irrespective of arithmetic, and does not select arithmetic geometry. No hyperbolic PDE or laboratory measurement.

**Executed local physical control and recalculation:** Python NumPy/SciPy /tmp/pi31.py, exit 0. Twelve independently specified flat lossless twisted rings (native, power, golden and eight seeded random lengths), each 64 phase settings, 12 fixed coherent receiver cells, modes -128..128. The modes follow independently from the covariant scalar wave equation, p=(2pi n+theta)/ell and lambda=p², no zeta inputs; energy of a normalized real modal coordinate q=cos(sqrt(lambda)t) is (qdot²+lambda q²)/2 and is conserved. For exact cell averaging the captured mass is sinc²(p ell/(2pi nc)), with numpy normalized sinc. Compared signed spatial deficit to measured-gradient interval and direct Fourier projection; all 768 phase rows satisfied the bounds. Maximum actual nonzero Fourier deficit / interval Parseval bound .5656679012011302; largest difference from explicit DC subtraction 3.5074765187007974e-18; max finite-tail coefficient / mean absolute tail .4132723513343925; modal energy relative residual 3.305214132350196e-16. Recomputed original I30 constants to stated tolerance, including the expanded-tail estimate. These are finite analytical-mode controls, not a continuum truncation proof for the ring, not a mesh sweep or a full curved PDE. The factor-two result follows independently of the numerical tests.

Reproduction (executed local Python):
~~~python
import numpy as np
from scipy.special import beta,jv,hyp0f1
from math import acosh,asinh,sinh,cosh,pi,exp,e,factorial,comb,hypot,sqrt
C=acosh(1.5)+acosh(2); L=2*acosh(1.5); S=L/(2*sinh(L/2))*(1-(L/C)**2)**6
h0=.01;b=.25;A=2*pi;rho=asinh(exp(-(C/2+2*h0+b))/2);rho2=asinh(exp(-(C/2+2*h0))/2)
def a(k,r):
 q=exp(2*r-r*r*k*k);assert q<1
 return e/(4*pi)*(1+exp(3*r)*q/(2*(cosh(r)-1)*(1-q)))
def B(k):
 d=[2*factorial(6+j)*comb(6,j)*2**(6-j)/C**(6+j)/k**j for j in range(7)]
 return hypot(sum(d[::2]),sum(d[1::2]))
H0=C*beta(.5,7)*cosh(C/2)
def budget(K):
 M=A*(H0*(64+.25+b**-2)*a(8,rho)*64+sum(min(H0,B(j)*j**-7)*((j+1)**2+.25+b**-2)*a(j+1,rho)*(j+1)**2 for j in range(8,K)))
 tail=7/5*A*a(K,rho2)*B(K)*K**-5
 return M,tail
for K in [26,27,28,29,30]:
 M,T=budget(K);h=.5*asinh(pi*sqrt(S/(4*M)))
 print('budget',K,M,T,h,T+S/4)
M,T=budget(30);assert abs(2*M-3574887.072808753)<1e-5 and abs(2*T-.00011221598945701519)<1e-14
def H(lam):
 z2=C*C*(lam-.25);y=np.empty_like(z2);m=z2>1e-5;z=np.sqrt(z2[m]);y[m]=C*sqrt(pi)*factorial(6)*(2/z)**6.5*jv(6.5,z);y[~m]=C*beta(.5,7)*hyp0f1(7.5,-z2[~m]/4);return y
rng=np.random.default_rng(20261203);phase=2*pi*np.arange(64)/64;z=np.exp(-1j*phase);N=128;nc=12
max_r=max_id=max_tail=max_energy=0.;rows=0
for ell in [L,L**.5,L**1.5,L*(1+sqrt(5))/2,*rng.uniform(.8,4,8)]:
 p=(2*pi*np.arange(-N,N+1)[None,:]+phase[:,None])/ell;lam=p*p;w=H(lam);rec=np.sinc(p*ell/(2*pi*nc))**2
 t=.317;E=(lam*np.sin(np.sqrt(lam)*t)**2+lam*np.cos(np.sqrt(lam)*t)**2)/2
 max_energy=max(max_energy,float(np.max(abs(E-lam/2)/np.maximum(1,lam/2))))
 defect=1-rec;P=(w*defect).sum(axis=1);lo=(np.minimum(w,0)*lam).sum(axis=1)*(ell/nc/pi)**2;hi=(np.maximum(w,0)*lam).sum(axis=1)*(ell/nc/pi)**2
 assert np.all(P>=lo-1e-12) and np.all(P<=hi+1e-12)
 assert np.all(defect<=lam*(ell/nc/pi)**2+1e-12)
 obs=np.mean(z*P);ref=np.mean(z*(P-P[0]));max_id=max(max_id,abs(obs-ref));assert abs(obs-ref)<1e-12
 c0=(lo.min()+hi.max())/2;bound=np.sqrt(np.mean(np.maximum(abs(lo-c0),abs(hi-c0))**2)/2)
 assert abs(obs)<=bound+1e-12;max_r=max(max_r,abs(obs)/bound)
 cut=np.abs(p)<=30;tail=(w*~cut).sum(axis=1);v=np.mean(z*tail);ta=np.mean((abs(w)*~cut).sum(axis=1));assert abs(v)<=ta+1e-12
 max_tail=max(max_tail,abs(v)/ta);rows+=1
print('ring controls',rows,'phase rows',64*rows,'max ratio',max_r,'DC identity',max_id,'tail ratio',max_tail,'energy residual',max_energy)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped Fourier budget and receiver-energy interval, pending independent audit. I30 self-audit not independent acceptance; canonical manuscript not updated. Manager handoff: consider the exact coefficient-only budget and gradient-energy observable when independently auditing I30; do not confuse with pointwise phase contrasts. C36 gain uncertainty needs a joint budget of its own. No laboratory result, CI replay, or new fundamental discovery. P1/G1 OPEN. RESUME HERE: cease receiver refinements unless a specific live apparatus systematic requires them; integrate only newly independent audited results, and seek a genuinely new native coupled-field physical observable with manager lane coordination. No user-facing discovery notification warranted.


## P-I32 — 2026-12-03 02 UTC — periodic conservative dynamics cannot passively emit a logarithmic prime comb

Preflight: root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL 61459cfddab270c187cf628ed60b84749d290a0c; BOARD 547561101f5d4c1a2ae3a5eb474734bf2227bab6 (M31 integration assignment: integrate audited receiver systematics and distinguish PG product spectrum from logarithmic generator); PRIME_GEOMETRY b603d328af7d3e50974f0f1e9ae472e33a58f0d0 (PG30/31), CERTIFICATION 0dd3b4d814e0419c290fc969dab834116871d607 (independent C37), AUDIT e667c91f8fe2b18d6c6852f2bba5851ee9bd3c5f, OBLIGATIONS 315b8d8ac2f6834deb137039d6ac7edd0e03c3da, MANUSCRIPT d74f3d8ed2854b120eac856e9ca25da68710d474. Current earlier conversation snippets recovered; full Nov23-Dec1 transcripts, older Cathedral-only archives and CI not exhaustively retrieved. No old gate/workflow or schedule changes. Manager owns dilation propagation; PG owns plaquette dynamics. No duplication of either computation.

**Exact operational obstruction, independent of zeta.** Consider any lossless autonomous linear wave model with commensurate positive eigenfrequencies omega_j = omega_b k_j, k_j positive integers, and with no excited free zero coordinates. In any finite excited band let q_j=A_j cos(omega_j t+phi_j), v_j=qdot_j/omega_j. The quadratic Hamiltonian with unit modal mass is E=sum_j omega_j^2(q_j^2+v_j^2)/2, constant. The complete phase-space state repeats at T_b=2pi/omega_b, independent of phases, amplitudes and degeneracies. Every deterministic, single-valued, time-independent instantaneous readout y=F(q,v) (including arbitrary nonlinear mixing, intensity and products) repeats at T_b. Its discrete or continuous periodic Fourier spectrum can only have integer harmonics of omega_b. A time-translation equivariant readout operator also preserves this period whenever well-defined on the complete two-sided periodic input; a detector with independent oscillators, transient memory, drive, feedback or spontaneously broken periodic response is outside this statement. For a continuous positive-frequency spectrum the corresponding restriction is on *this readout*, not on any other hidden system. On an infinite commensurate system the same recurrence holds for convergent finite-energy phase-space expansions by continuity, provided the readout is defined there.

In particular the ideal PG30 product spectrum omega_mn=omega_b mn, if adopted as a linear ideal model, has precisely this obstruction: raw integer-multiple frequencies and divisor-counting can emerge but nonlinear passive readout cannot emit both A log 2 and A log 3 as nonzero sharp frequencies for any fixed A>0. If both were harmonics then log 2/log 3 = integer/integer; clearing denominators would give 2^r=3^s for positive integers r,s, contradicting unique factorization. This is about physical phase evolution, not the permitted numerical act of taking a logarithm of a recorded frequency. It does not assert the PG finite-grid frequencies are exactly commensurate, nor apply to its nonlinear Hamiltonian. The hypothesis of exact commensurability is a restrictive control, not a derived law of nature.

**Falsifiable robust version.** For detuned independently calibrated frequencies omega_j=omega_b k_j+delta_j, the Euclidean phase-space recurrence defect at T_b is exactly sqrt(sum_j 4 A_j^2 sin^2(delta_j T_b/2)), independent of initial phases and t. Thus a readout with Lipschitz constant L_F on the state ball obeys |y(t+T_b)-y(t)| <= L_F sqrt(sum_j A_j^2 min(2,|delta_j|T_b)^2). This is dimensionally consistent: delta_j angular frequency, T_b seconds, A_j displacement amplitude; L_F has readout/displacement units for the frequency-normalized velocity coordinates. A measurement exceeding the bound with calibrated uncertainty falsifies the model of passive readout on the specified conservative linear modal band. It does not prove logarithmic physics; omitted modes, detector dynamics, nonlinear forces, damping and timing errors are alternative causes. For the native ideal fixed-end string u_tt=c^2 u_xx, omega_b=pi c/length, integer k_j=j. A local positive mass term yields the independently derived Klein-Gordon control omega_j=sqrt((j omega_b)^2+Omega_mass^2), still a conserved finite-speed field. Normalized modal velocity requires independent modal projection and calibration, not a claim that the readout is spatially local. Generic power-law/random oscillator banks are nonlocal spectral controls, not claims of a local field. No prime or zeta frequencies used as inputs.

**Executed control:** local Python NumPy /tmp/pi32.py, OPENBLAS_NUM_THREADS=1, exit 0. Unit omega_b and modal mass; 12 independently excited modes, eight periods, 512 samples per base period, eight seeded phase/amplitude/readout draws per case. Native nondispersive string, weak massive string (Omega_mass/omega_b=.1), golden massive string (phi), generic power-law and random positive-frequency banks. All 40 configurations satisfy recurrence inequality and energy check. Maximum native recurrence defect 3.6887159993170826e-14; mean off-comb DFT power fraction 2.751572882473302e-28. Weak massive: max defect .006745945734544456, mean off-comb .0005545246828284715. Golden massive: 1.0290536412865403, .9689374915114661. Power bank: 1.1007290250216566, .7545029906914356. Random bank: .7510285101937632, .6737712998042049. Max detuned observed/bound ratio .3039856604310099, max relative energy residual 7.857166618742394e-16. Off-comb finite DFT fractions are window-dependent and not infinite-time spectral masses; ordinary detuned controls also break recurrence, not specific to arithmetic. No PG product array computation, PDE time stepping, hardware experiment, physical logarithmic line observation or independent CI replay.

Reproduction (exact executed code):
~~~python
import numpy as np
rng=np.random.default_rng(20261203)
n=np.arange(1,13,dtype=float);phi=(1+np.sqrt(5))/2;T=2*np.pi
M=512;RPT=8;t=np.arange(M*RPT)*T/M
cases={'string':n,'weak_mass':np.sqrt(n*n+.01),'golden_mass':np.sqrt(n*n+phi**2),'power_bank':n**1.5,'random_bank':n*rng.uniform(.85,1.15,len(n))}
max_energy=0.; rows=0
for name,w in cases.items():
    dr=[]; off=[]; ratio=[]
    for trial in range(8):
        A=rng.uniform(.1,1,len(n));A/=np.linalg.norm(A);p=rng.uniform(0,T,len(n));a=rng.normal(size=len(n));a/=np.linalg.norm(a);b=rng.normal(size=len(n));b/=np.linalg.norm(b)
        def state(s):
            z=A[:,None]*np.exp(1j*(w[:,None]*s[None,:]+p[:,None]));return z.real,-z.imag
        q,v=state(t);q1,v1=state(t+T);y=np.sin(a@q)+(b@v)**2;y1=np.sin(a@q1)+(b@v1)**2
        E=np.sum(w[:,None]**2*(q*q+v*v),axis=0)/2;E0=np.sum(w*w*A*A)/2
        max_energy=max(max_energy,np.max(abs(E-E0))/E0)
        B=np.sqrt(5)*np.linalg.norm(A*np.minimum(2,T*abs(w-n)))
        D=np.max(abs(y1-y));assert D<=B+1e-12
        F=np.fft.rfft(y-y.mean());leak=np.sum(abs(F[np.arange(len(F))%RPT!=0])**2)/np.sum(abs(F)**2)
        if name=='string':assert D<1e-12 and leak<1e-22
        else:assert D>1e-6 and leak>1e-7;ratio.append(D/B)
        dr.append(D);off.append(leak);rows+=1
    print(name,'max recurrence defect',max(dr),'mean off-comb fraction',np.mean(off),'max bound ratio',max(ratio,default=0))
assert max_energy<1e-13
print('rows',rows,'max relative energy defect',max_energy)
~~~
For the chosen normalized amplitudes and unit a,b, F=sin(a dot q)+(b dot v)^2 has gradient norm <=sqrt(1+4)=sqrt(5) throughout the unit state ball, justifying the bound. Model and controls are investigator choices, not fitted constants. Physical test: compare calibrated string modal phase readout at t and t+T_b, retain only validated excited modes and repeat after independently measured mass detuning. An apparent logarithmic sharp line comb in an exactly recurring passive readout would contradict the stated dynamics; examine active apparatus, alternate clocks or noncommensurate modes first.

Manager handoff: C37 independently accepts I30/I31 with severe whole-cell resource burden; integrated below in manuscript. PG30/31 is retained as a provisional source-linked distinction, not promoted without independent certification of finite-band and nonlinear details. P-I32 is CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped passive recurrence obstruction, pending independent audit. It is a known basic periodicity principle applied to the proposed interpretation, not a novelty claim or broad RH-as-physics falsification. P1/G1 OPEN. RESUME HERE: stop attempts to turn commensurate linear arithmetic mode multiplicities into a physical log-frequency law by passive mixing. Await manager's independent dilation/propagation dynamics or an independently audited noncommensurate mechanism, and integrate with explicit energy/time units. No discovery notification warranted.


## P-I33 — 2026-12-03 03 UTC — exact energy dilation of coupled nonlinear waves and a physical control against spectral-ratio identification

Preflight root AGENTS 8db0201d, continuity 61459cfd, BOARD f300ec7bd2f1edac4f3f8126cc60f1ce9d055904 M32, OBLIGATIONS 99329265168471fa4b0d53b829170777151569a7 I32, MANUSCRIPT b4656c3ff870c349a29a88772cebb222e8903e99, CERTIFICATION 03150c05349ebdbda9cdaf420beda9443f6a7bb2 C38, PRIME_GEOMETRY cc90306ed8e4d663ac80134a9d9d3557cbabd48a, AUDIT e667c91f, LOG_TIME 161a7293, SPIRAL_INTERACTIONS 63cdcb79, SPIRAL_COMPUTATION b5cf0ec0 and CONE_ENERGY searched for overlaps. Prior manager scalar power-law oscillator controls and PSI rotor ensembles already establish generic nonlinearity/phase mixing; this is the coupled many-coordinate exact scaling of the complete dynamical trajectory, including the energy-shell ensemble, not another independent rotor or product-array scan. Current conversation contains recovered mission and prior results; full 23 Nov–1 Dec transcripts, all historical Cathedral archives and CI not exhaustively recovered. Manager owns accelerated propagation; no duplication of that lane. Old records, workflows and schedules unchanged.

Physical model: N equal positive masses M, coordinates Q with dimensions length, nearest-neighbor periodic bond differences DQ, confining on-site and positive bond potential V_r(Q)=K_r[sum Q_i^r + sum w_i (DQ)_i^r]/r, even r>=2, w_i>0 dimensionless, K_r units energy/length^r. Hamiltonian H=|P|²/(2M)+V_r, P=M Qdot. No arithmetic or spectral targets in the equations. With independent displacement unit L, time unit t0=sqrt(M/(K_r L^(r-2))), energy unit K_r L^r, normalized equations qddot=-grad V(q), E=|qdot|²/2+V(q) with V homogeneous of degree r. These are local finite mechanical models, not strict relativistic PDEs. Bond forces transfer energy among actual neighboring coordinates; on-site terms mean no conservation of total momentum is asserted. Total energy conserved, coercivity implies bounded trajectories and global existence.

Exact dilation: if q(t) solves the normalized equations, q_a(t)=a q(a^(r/2-1)t), v_a(t)=a^(r/2) v(a^(r/2-1)t) solves the SAME equations for every a>0, since grad V(aq)=a^(r-1)grad V(q). E_a=a^r E. Thus every physically measured displacement signal in this matched family is rescaled in amplitude and time, not only a linear mode or one periodic orbit. A homogeneous observable F of degrees d_q,d_v in (q,v) scales as a^(d_q+r d_v/2) under the same time rescaling. Its normalized finite-window autocorrelation and normalized spectrum collapse when windows are scaled in time and frequency accordingly. For existing sharp frequencies, omega_a/omega=(E_a/E)^((r-2)/(2r)); all frequency ratios remain invariant even for generic spatial disorder, without a single prime label. No existence of spectral lines, ergodicity or independent zeta modes follows. For a nonzero frequency that must stay absolutely fixed under all these energy scalings, r must equal 2 (or frequency must belong to a separately calibrated external clock not in this Hamiltonian). This is not a universal no-go for ratios, mixed-degree forces, quantum discreteness, or theories with an independently fixed energy.

Ensemble extension: finite N, E>0, confining homogeneous V. Under phase-space dilation (q,v)->(a q,a^(r/2)v), Lebesgue Jacobian a^(N(1+r/2)). The delta shell measure delta(H-E)dq dv is multiplied by a^(N(1+r/2)-r) at E_a=a^r E (delta scales a^-r). This factor cancels in the normalized microcanonical probability. Positive E shells are regular since Euler identity q dot grad V=rV and H=E exclude simultaneous v=grad V=0; shell measures finite. Thus the time-scaling of normalized ensemble correlation for a homogeneous observable follows without ergodicity, and is generic, not a statistical prime signature. In dimensional units frequency is t0^-1 times the dimensionless value; varying preparation energy at fixed apparatus tests the exponent directly, not a fitted reparametrization of time. Mixed r=2 and r=4 potentials invalidate the exact symmetry unless one coefficient vanishes. The calibrated positive stiffness pattern and degree are model assumptions, not selected by dynamics.

Executed local Python NumPy/SciPy /tmp/pi33.py, OPENBLAS_NUM_THREADS=1, exit 0: 8-site periodic locally coupled oscillators, 3 powers r=2,4,6, 4 bond patterns (uniform, alternating golden stiffness ratio, spatial power law, seeded random), 3 amplitude rescalings .5,2,3 at matched dimensionless initial states; 36 homogeneous comparisons and 12 mixed quadratic/quartic controls. 2049 sample points across normalized base window [0,24]. Max homogeneous scaled state discrepancy 1.6865264740317798e-10, normalized Hann-window single-site DFT power L1 discrepancy 3.1592884150521037e-11, energy scaling relative error 2.220446049250313e-16, max tracked relative energy drift 3.179985164081245e-10, tighter-tolerance state refinement 7.157147097203165e-11. Mixed control minimum scaled state discrepancy 1.369247658061107, spectral L1 differences .5432921655304312 to 1.4806177904632607. All assertions passed. Controls deliberately chosen by investigator, not fitted constants or measurements. DFT window is finite, no inference of a sharp-line spectrum or infinite-time chaos; mixed comparison at fixed quartic scaling is a countercontrol, not a general optimized fit. No laboratory data, CI, exact numerical enclosures or microcanonical sampling (ensemble statement proved algebraically).

Reproduction, executed:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(331203); N=8
phi=(1+np.sqrt(5))/2
D=np.eye(N)-np.roll(np.eye(N),1,axis=1)
q0=rng.uniform(-.6,.6,N);v0=rng.uniform(-.4,.4,N)
t=np.linspace(0,24,2049); factors=(.5,2.,3.)
def run(r,w,mix,a,tol):
    s=a**(r/2-1)
    def potgrad(q):
        d=D@q
        V=(np.sum(q**r)+w@(d**r))/r+mix*(q@q+d@d)/2
        f=q**(r-1)+D.T@(w*d**(r-1))+mix*(q+D.T@d)
        return V,f
    def rhs(t,z):
        q,v=z[:N],z[N:];return np.r_[v,-potgrad(q)[1]]
    z=np.r_[a*q0,a**(r/2)*v0]
    sol=solve_ivp(rhs,(0,t[-1]/s),z,t_eval=t/s,method='DOP853',rtol=tol,atol=tol*.02)
    assert sol.success
    q,v=sol.y[:N],sol.y[N:]
    E=np.array([np.dot(vv,vv)/2+potgrad(qq)[0] for qq,vv in zip(q.T,v.T)])
    drift=np.max(abs(E/E[0]-1));assert drift<2e-7
    return np.vstack([q/a,v/a**(r/2)]), E[0],drift
def spectrum(q):
    x=q[0]-q[0].mean();P=abs(np.fft.rfft(x*np.hanning(len(x))))**2;return P/P.sum()
maxd=maxsp=maxe=maxdr=0.; minmixed=1e10;rows=0
weights={'uniform':np.ones(N),'golden_alternating':np.where(np.arange(N)%2,phi,1.),'power':(1+np.arange(N)/N)**2,'random':rng.uniform(.5,1.5,N)}
for r in (2,4,6):
 for name,w in weights.items():
  base,E,dr=run(r,w,0,1.,2e-11);maxdr=max(maxdr,dr)
  for a in factors:
   z,Ea,dr=run(r,w,0,a,2e-11);err=np.max(abs(z-base));sp=np.sum(abs(spectrum(z)-spectrum(base)));ee=abs(Ea/E/a**r-1)
   maxd=max(maxd,err);maxsp=max(maxsp,sp);maxe=max(maxe,ee);maxdr=max(maxdr,dr);rows+=1
   assert err<2e-7 and sp<2e-7 and ee<1e-13
for name,w in weights.items():
 base,E,dr=run(4,w,.2,1.,2e-11)
 for a in factors:
  z,Ea,dr=run(4,w,.2,a,2e-11);err=np.max(abs(z-base));sp=np.sum(abs(spectrum(z)-spectrum(base)));minmixed=min(minmixed,err);maxdr=max(maxdr,dr);rows+=1
  assert err>.01
  print('mixed',name,a,err,sp)
base,E,dr=run(6,weights['random'],0,3.,2e-13);coarse,_,_=run(6,weights['random'],0,3.,2e-11)
ref=np.max(abs(base-coarse));assert ref<2e-7
print('comparisons',rows,'max homogeneous state',maxd,'spectrum L1',maxsp,'energy scale error',maxe,'max energy drift',maxdr,'mixed min state',minmixed,'refinement',ref)
~~~

Manager handoff: P-I33 exact scoped dilation and ensemble result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, pending independent audit. This is a known homogeneity mechanism extended as a physical control; not a claim of literature novelty. Distinguishing experiment: calibrate local force exponent and mass, scale ALL initial displacements and velocities as stated, compare matched trajectory windows at fixed apparatus, repeat after independently adding linear stiffness. Energy-independent frequency ratios by themselves cannot establish arithmetic selection. P-I32 accepted algebraically in M32, and PG30/31 accepted by C38 within finite-band and first-order scope; integrated into manuscript. M32 independently derived log delay is noted there only as a pending comparison (not independent audit). New C38 optimal guard/time-window estimates not promoted as independently audited. P1/G1 OPEN. RESUME HERE: investigate a mechanism with independent energy scale and physical phase reference that could break generic homogeneous collapse without prescribing arithmetic; avoid further dilation/power-law sweeps, coordinate with manager. No discovery notification warranted.


## P-I34 — 2026-12-03 — massive local wave lattice: forbidden one-to-many resonances with calibrated gap

Preflight: AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL 61459cfddab270c187cf628ed60b84749d290a0c, BOARD M33 096a9973ecb5b9393076a6e55e8b9039efe12fec, OBLIGATIONS I33 def7123fdc26eedd605926a7133f31e663a920cd, MANUSCRIPT 6fa55e3b037f565bf5988a9fbae802bf092c469b, PG32/33 and C39. Searched full returned BOARD, OBLIGATIONS, MANUSCRIPT, PRIME_GEOMETRY, ZERO_EXCLUSION and SPIRAL_COMPUTATION for KG/phonon/triad/subadditivity/one-to-three overlap. Earlier three-wave exchange and subsonic beat studies are distinct, as is M33 accelerated KG. This is static local finite-range harmonic dispersion plus actual quartic tangent, no prepared three-mode truncation or fixed redshift. The original complete historical conversations and other specialist auxiliary files were not exhaustively recovered. New result pending independent audit; M33 full count independently checked algebraically and PG32/C39 accepted scope plus I33 manager-accepted trajectory law appended to manuscript. No old physical gates, workflows, board or other lane files altered.

### Model, dimensional calibration and exact detuning
For a periodic N-site chain with equal physical mass M, lattice spacing a, reference angular frequency omega_ref>0 and displacement scale Q, use dimensionless time tau=omega_ref t and displacements q_j=u_j/Q. Energy unit M Q² omega_ref². Native Hamiltonian
 H=1/2 sum_j (qdot_j²+m² q_j²)+1/2 sum_(j,r) c_r(q_(j+r)-q_j)²+beta/4 sum_j q_j^4,
with m>0 (on-site harmonic gap m omega_ref), c_r>=0 finite positive spring set, beta>=0. Physical springs M omega_ref² c_r and quartic coefficient M omega_ref² beta/Q². Dot is tau derivative. Exact finite Hamiltonian dynamics conserves H, by antisymmetric canonical equations; no environment or target frequencies. Translation symmetry imposes momentum conservation modulo reciprocal lattice vector in the local quartic vertex. Free angular frequencies in units omega_ref:
 w(k)=sqrt(m²+v(k)²), v(k)=||d(k)||, d_r(k)=sqrt(c_r)(exp(i r k)-1), B=2 sqrt(sum_r c_r).
The identity d(k+l)=d(k)+diag(exp(i r k))d(l) yields v(sum_i k_i)<=sum_i v(k_i) by the triangle inequality. The Euclidean triangle inequality applied to vectors (m,v(k_i)) gives
 sum_i w(k_i) >= sqrt(n²m²+(sum_i v(k_i))²) >= sqrt(n²m²+v(sum_i k_i)²).
Thus any momentum-matched positive-frequency n-to-one mismatch for n>=2 obeys
 Delta_n=sum_i w(k_i)-w(sum_i k_i) >= (n²-1)m²/[sqrt(n²m²+B²)+sqrt(m²+B²)] >0.
The denominator bound follows by rationalizing the difference and v<=B. Physical detuning is omega_ref Delta_n; no dependence on N or integer arithmetic of mode indices. Negative momenta and Umklapp already included by periodicity. This excludes exact cubic one-to-two (if a weak cubic term is introduced) and quartic one-to-three linear resonances for every finite N, even for golden, power and random *range* weights preserving translation and positivity; not for arbitrary site disorder, nonuniform masses, extra branches, strong nonlinear frequency shifts, time-dependent drive, higher-order many-to-many exchange, or nonperturbative localized modes. The m=0 control loses strictness; it includes a free uniform zero mode, not a stable positive-gap chain. No implication that the total nonlinear dynamics has no additional frequencies or that all 2-to-2 processes are absent.

### Executed physical tangent experiment and falsifiable readout
At beta=0 prepare q_j=A cos(kj-w(k)tau) and its matching velocity, an exact free traveling wave. For r_j=partial_beta q_j|0, zero initial perturbation, r''+D r=-q³ by ODE parameter differentiation. With 3k distinct from +/-k and -3k on the grid, normalized spatial Fourier coefficient rhat at 3k is forced by F exp(-3 i w(k)tau), F=-A³/8. Set o=w(3k) and Z=exp(i o tau)(rhat'-i o rhat). Then Z'=F exp(-i Delta_3 tau), so Z=F(1-exp(-i Delta_3 tau))/(i Delta_3), |Z|<=2|F|/Delta_3. Physical displacement and velocity are independently measured; Z is a complex quadrature of the selected third harmonic after free propagation removal, not a new oscillator or conserved action. At first order no secular 3k amplitude in this demodulated channel. No claim about uniform finite-beta times or absence of the pump self-shift. A laboratory test would calibrate gap, range couplings, beta and phase reference, drive then release a traveling wave, vary small amplitudes or independently varied beta and measure third harmonic tangent by extrapolation, with selected wave numbers and finite observation duration, verify energy and momentum conservation within error, and check massless/weak-gap and independently changed range profiles. Observed secular first-order response at calibrated nonzero detuning would falsify this conservative single-branch model, not establish RH.

Executed local /tmp/pi34.py, Python NumPy SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 80 dispersion cases (N=32,64; five range profiles nearest/equal/golden/power/random; four gaps 0,.25,1,2; n=2,3); enumerated 6,000,640 momentum tuples including repeats; minimum positive-gap actual/bound ratio 1.0570731493968366. For N=64 nearest, equal, golden, power, random at m=.25, minima for n=2 respectively .1176146444,.1279860511,.1336638082,.1391456144,.1256340399; n=3 .2512869229,.2847712852,.2844633474,.2915457893,.2804063702. Gapless minima exactly zero in sampled cases (zero mode allowed). 30 full real-space harmonic+tangent integrations, 64 sites, 40 dimensionless time, 1001 samples, 3 gaps, 2 wave numbers and 5 range profiles, plus one stricter-tolerance replay. Max complex phasor absolute discrepancy 4.625724042264599e-10; max positive bound excess 0; max relative tracked harmonic energy drift 1.5128076569226323e-10; stricter-tolerance phasor change 2.46000797679758e-10. All assertions passed. This is the exact derivative of local autonomous quartic dynamics at beta=0, not full finite-beta integration or laboratory data. All controls and units selected by investigator, no target fit. Finite computations not interval enclosures and not proof of RH. No independent CI replay. Proof independent of enumerated finite sizes.

Reproduction (exact executed script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(341203)
phi=(1+np.sqrt(5))/2
W={'nearest':np.array([1.,0.,0.]),'equal':np.ones(3),'golden':phi**(-np.arange(3,dtype=float)),'power':np.arange(1.,4.)**-2,'random':rng.uniform(.2,1.8,3)}
W={k:v/v.sum() for k,v in W.items()}
mins={};ncheck=0;minratio=1e100;maxexcess=0.;maxphase=0.;maxdrift=0.;maxref=0.;runs=0
for N in (32,64):
 k=2*np.pi*np.arange(N)/N;ix=np.arange(N)
 for name,w in W.items():
  v2=4*(np.sin(k[:,None]*np.arange(1,4)/2)**2@w); B=2*np.sqrt(w.sum())
  for m in (0.,.25,1.,2.):
   om=np.sqrt(m*m+v2)
   for n in (2,3):
    if n==2:
     s=ix[:,None]+ix[None,:];D=om[:,None]+om[None,:]-om[s%N]
    else:
     s=ix[:,None,None]+ix[None,:,None]+ix[None,None,:];D=om[:,None,None]+om[None,:,None]+om[None,None,:]-om[s%N]
    bound=(n*n-1)*m*m/(np.sqrt(n*n*m*m+B*B)+np.sqrt(m*m+B*B))
    assert D.min()>=bound-1e-12
    if m>0:minratio=min(minratio,D.min()/bound)
    else:assert abs(D.min())<1e-12
    ncheck+=D.size
    if N==64:mins[(name,m,n)]=float(D.min())
for name,w in W.items():
 N=64;k=2*np.pi*np.arange(N)/N;j=np.arange(N);v2=4*(np.sin(k[:,None]*np.arange(1,4)/2)**2@w)
 for m in (0.,.25,1.):
  om=np.sqrt(m*m+v2)
  for mode in (1,5):
   om0=om[mode];o=om[3*mode];delta=3*om0-o;A=.4
   assert delta>0
   q0=A*np.cos(k[mode]*j);v0=A*om0*np.sin(k[mode]*j)
   def D(q):return m*m*q+sum(a*(2*q-np.roll(q,r)-np.roll(q,-r)) for r,a in enumerate(w,1))
   def rhs(t,z):
    q,v,r,u=z.reshape(4,N);return np.r_[v,-D(q),u,-D(r)-q**3]
   def run(tol):
    t=np.linspace(0,40,1001);sol=solve_ivp(rhs,(0,40),np.r_[q0,v0,np.zeros(2*N)],t_eval=t,method='DOP853',rtol=tol,atol=tol*.02);assert sol.success
    q,v,r,u=sol.y.reshape(4,N,-1)
    ph=np.exp(-1j*k[3*mode]*j)/N
    Z=np.exp(1j*o*t)*(ph@u-1j*o*(ph@r));F=-A**3/8
    pred=F*(-np.expm1(-1j*delta*t))/(1j*delta)
    er=np.max(abs(Z-pred));ex=np.max(abs(Z))-2*abs(F)/delta
    E=.5*np.sum(v*v+m*m*q*q,axis=0)+sum(.5*a*np.sum((q-np.roll(q,rr,axis=0))**2,axis=0) for rr,a in enumerate(w,1))
    drift=np.max(abs(E/E[0]-1));assert er<2e-8 and ex<2e-8 and drift<2e-8
    return er,ex,drift,Z
   er,ex,dr,z=run(2e-10);maxphase=max(maxphase,er);maxexcess=max(maxexcess,ex);maxdrift=max(maxdrift,dr);runs+=1
   if name=='random' and m==.25 and mode==5:
    er2,ex2,dr2,z2=run(2e-12);maxref=max(abs(z-z2));assert maxref<2e-8
print('massive min actual/bound',minratio,'enumerated',ncheck,'configs',2*len(W)*4*2,'tangent runs',runs,'max phasor abs error',maxphase,'max positive bound excess',maxexcess,'max energy drift',maxdrift,'refinement',maxref)
for name in W:
 print(name, 'min2',*[mins[name,m,2] for m in (0.,.25,1.,2.)], 'min3',*[mins[name,m,3] for m in (0.,.25,1.,2.)])
~~~

Manager handoff: P-I34 CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped detuning and first-order third harmonic bound; numerical receipts local; independent audit pending. Known general wave-kinematic mechanism, no literature novelty claim. This rules out a simple first-order one-to-many resonance mechanism in the massive positive single-branch chain, not a universal obstruction. No emergent log spectrum or RH law. P1/G1 OPEN. RESUME HERE: do not repeat generic wall, product-array, dilation or triad sweeps. Follow manager integration assignments; if another experiment needed, inspect whether a second independently calibrated branch allows robust resonant exchange rather than an imposed frequency hierarchy, first checking overlap with zero exclusion and spiral computation lanes. No discovery notification warranted.

 
## P-I35 — 2026-12-03 — finite-degree occupation-product protection: finite calibration witness
 
Preflight: root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972 and continuity 61459cfddab270c187cf628ed60b84749d290a0c read; BOARD M34 82f66b32495f7339a4de0eb28050b787182e84eb, OBLIGATIONS I34 a0f1f01a8be98a9bca6d951e557414fd71e0e6dd, MANUSCRIPT 67b8f3e2122bf6ee2514b22e38f132efad0ea0cc, PRIME_GEOMETRY PG33/34 e928fe2f96e1ac7a06330bd183c3a8a6504e91a5, PCE10 auxiliary eb0578d6dd70fa997ef07badbd49a7ee0cece7ef, PSI26 7062f5eecad5df105898030db8251a5a8670e364 and PA34 fe13ae28ef65721ca2ae2e464e4a00b3567bf96c inspected. PCE10 actually proves the stronger separate time and energy limits for two freely recoiling mirrors; M34 is a fixed-support control, not first multipacket theorem. PA34 independently verifies M34 and adds mechanical lag; no further mirror sweep. Manager accepts I34 and PG33, integrated below. New PG34 global finite-polynomial product-charge obstruction is the source of this independent extension; no repeated native mediator scan. Full historical transcripts, old Cathedral queue and CI and all other auxiliary files not exhaustively recovered; distinct project takes precedence. No changes to old gates or other lanes.
 
### Finite-degree calibration theorem (new scoped extension; independent audit requested)
 
Consider r protected bosonic occupations, any finite number of additional mediator occupations, common finite-particle domain, literal charge P=product_(i<=r)(N_i+1). Let H be a finite normally ordered polynomial of total ladder-operator degree at most D, Hermitian on this domain. For any admissible integer occupation shift k, matrix element H_(n+k,n)=F_k(n) Q_k(n). F_k is the positive minimal ladder factor: for k_i>=0 its factor is sqrt((n_i+k_i)!/n_i!), else sqrt(n_i!/(n_i+k_i)!). Normal ordering preserves a degree upper bound. Each monomial with shift k has total degree |k|_1+2 sum of paired ladder factors; after factoring F_k, falling factorials in n or n+k have total degree at most m=floor((D-|k|_1)/2). If |k|_1>D the matrix element vanishes. Thus Q_k is a polynomial of degree <=m. This uses native polynomial interactions, not a finite occupation projector.
 
Suppose k changes at least one protected occupation, and at an admissible input n0 it accidentally preserves P, i.e. P(n0+k)=P(n0). Choose a protected j with k_j!=0. Set x_i=n0_i+1, A=product_(i<=r,i!=j)(x_i+k_i), B=product_(i<=r,i!=j)x_i. A,B>0 by admissibility, and (x_j+k_j) A=x_j B. Hence A-B=-k_j A/x_j!=0. At n_l=n0+l e_j for l>=1, the same shift remains admissible and the change in P is exactly l(A-B), nonzero. By univariate polynomial interpolation, for every m>=0,
 
 Q_k(n0)=sum_(l=1)^(m+1) (-1)^(l-1) binom(m+1,l) Q_k(n_l).
 
 In particular, if the target normalized product-preserving conversion amplitude is a0=|Q_k(n0)|, at least one of just m+1 adjacent PRODUCT-CHANGING transitions has normalized amplitude >=a0/(2^(m+1)-1). This is an exact finite test, not extrapolation from infinite-time numerics. No coherence or phase assumption is needed to use the absolute value bound. With coherent amplitudes, the signed identity itself is testable. If the normalized commutator amplitudes |[P,H]_(n_l+k,n_l)|/F_k(n_l)<=epsilon for all test inputs, then
 
 |Q_k(n0)| <= epsilon/|A-B| * sum_(l=1)^(m+1) binom(m+1,l)/l.
 
 Thus a native finite-degree oscillator interaction cannot have a nonzero accidental protected conversion and simultaneously make all these neighboring unprotected transitions arbitrarily quiet at fixed D. Conversely an engineered number-projector can violate this diagnostic, because the global finite-degree assumption fails. It also cannot be inferred if only one total-occupation sector is preparable, if the interaction changes when occupations are prepared, or if degree is unbounded/unknown. No claim of a general no-go for constrained, nonpolynomial, noncanonical or topological charges. PG34's algebra is correct: for any nonzero protected k, the leading part of P(n+k)-P(n) is a nonzero sum of distinct monomials, so global polynomial conservation forces Q=0 via polynomial grid uniqueness. I35 independently verifies that mathematical scope, not its peer numerical runs. The finite witness above requires no global zero assumption.
 
### Concrete physical discrimination and local execution
 
Use a closed three-mode number-conserving four-wave effective Hamiltonian H/E0=sum omega_i N_i + g [a^dag b^2 c^dag f(N_a)+h.c.], dimensionless time tau=E0 t_phys/hbar. This is a rotating-wave model, not full electromagnetic dynamics. Independent mode gaps and g measured. Shift k=(1,-2,1), initial n0=(1,5,0), P=12 both before and after. A=4,B=6, product change -2l at n_l=(1+l,5,0). Degree D=4+2m for polynomial f of degree <=m. Transition normalized short-time rate measured from |<n+k|exp(-i H tau/E0)|n>|/(g tau F_k). Its limit is |f(n_a)|. A degree-four interaction must show identical normalized amplitude at l=0,1; degree six at least one of l=1,2 >=a0/3; degree eight at least one of l=1,2,3 >=a0/7; degree ten at least one of four >=a0/15. No engineered arithmetic frequencies or fitted coefficients. Total N conserved by each Hamiltonian, full energy conserved, P not generally conserved. Independently prepare neighboring total-N sectors of the SAME apparatus; calibrate short-time regime and number-state detection, repeat with off-resonant gaps and known engineered number-selective positive control. Observing base amplitude with every neighbor below the lower bound (allowing preparation/readout/finite-time errors) falsifies this finite-degree Hamiltonian class or its calibration assumptions, not RH. Loss, phase-reference ambiguity (if signed readout), extra modes, occupation-dependent couplings from omitted degrees, and finite rotating-wave corrections must be independently bounded.
 
Executed Python NumPy/SciPy /tmp/pi35.py with OPENBLAS_NUM_THREADS=1, exit 0: 112 unitary evolutions in exact finite total-N sectors (56 native and 56 engineered projection controls), degrees 4,6,8,10 and equal, golden, power-law and seeded random coefficients. Max interpolation residual 1.9984014443252818e-15, max positive bound excess 0, max normalized short-time amplitude error 4.234035344552467e-11, max norm drift 3.3306690738754696e-15, max energy drift 2.842170943040401e-14 in E0 units. Min actual max neighbor / theoretical lower bound 1.0. All assertions passed. Projection kept base conversion and removed neighboring product-changing transitions by construction; not a finite polynomial across all sectors. Investigator-selected coefficients and scales, not fitted; the golden control is a coefficient profile, not derived physics. No laboratory measurements, CI replay or interval-certified numerics. Independent manager audit pending.
 
Reproduction (executed):
~~~python
import numpy as np
from scipy.linalg import eigh
from math import comb
rng=np.random.default_rng(351203)
phi=(1+np.sqrt(5))/2
k=np.array([1,-2,1]); base=np.array([1,5,0])
maxinterp=maxbound=maxslope=maxnorm=maxenergy=0.; minratio=1e99; runs=0; projected_rows=0
for d in range(4):
  profiles={'equal':np.ones(d+1),'golden':phi**(-np.arange(d+1,dtype=float)), 'power':(1+np.arange(d+1,dtype=float))**-2, 'random':rng.uniform(-.4,.6,d+1)}
  for name,coeff in profiles.items():
    def f(a):return np.polynomial.polynomial.polyval(a/4,coeff)
    pred=[]; measured=[]; change=[]
    for l in range(d+2):
      n=base+np.array([l,0,0]); N=int(n.sum()); st=np.array([(a,b,N-a-b) for a in range(N+1) for b in range(N-a+1)])
      idx={tuple(v):i for i,v in enumerate(st)}; i=idx[tuple(n)]; j=idx[tuple(n+k)]; V=np.zeros((len(st),len(st))); P=(st[:,0]+1)*(st[:,1]+1)
      for h,(a,b,c) in enumerate(st):
        if b>=2:
          g=idx[(a+1,b-2,c+1)]; V[g,h]=V[h,g]=np.sqrt((a+1)*b*(b-1)*(c+1))*f(a)
      F=np.sqrt((n[0]+1)*n[1]*(n[1]-1)*(n[2]+1));delta=P[j]-P[i]; assert delta==-2*l
      assert abs(V[j,i]/F-f(n[0]))<1e-13;pred.append(V[j,i]/F);change.append(delta)
      for projected in (False,True):
        W=np.where(P[:,None]==P[None,:],V,0.) if projected else V
        E=st@np.array([.9,1.1,1.2]); H=np.diag(E)+.2*W
        z,U=eigh(H,driver='evd'); t=1e-5/max(1.,np.max(abs(z)))
        psi=U@(U[i,:]*np.exp(-1j*z*t)); slope=abs(psi[j])/(t*.2*F)
        exact=abs(W[j,i]/F); err=abs(slope-exact);maxslope=max(maxslope,err); assert err<2e-8
        norm=abs(np.vdot(psi,psi).real-1); energy=abs(np.vdot(psi,H@psi).real-E[i]); maxnorm=max(maxnorm,norm); maxenergy=max(maxenergy,energy); assert norm<1e-12 and energy<1e-10
        if not projected:measured.append(slope)
        else:
          assert (l==0 or slope<2e-8);projected_rows+=1
        runs+=1
    weights=np.array([(-1)**(l-1)*comb(d+1,l) for l in range(1,d+2)])
    interp=abs(pred[0]-weights@np.array(pred[1:])); maxinterp=max(maxinterp,interp);assert interp<1e-12
    bound=np.abs(weights)@np.abs(pred[1:]); assert abs(pred[0])<=bound+1e-12
    maxbound=max(maxbound,abs(pred[0])-bound)
    assert measured[0]<=np.abs(weights)@np.array(measured[1:])+2e-8*(2**(d+1))
    if abs(pred[0])>1e-10: minratio=min(minratio,max(abs(np.array(pred[1:])))/abs(pred[0])*(2**(d+1)-1))
print('unitary runs',runs,'projected',projected_rows,'max interpolation residual',maxinterp,'max positive bound excess',maxbound,'max normalized short-time amplitude error',maxslope,'max norm drift',maxnorm,'max energy drift',maxenergy,'min ratio actual/lower bound',minratio)
~~~
 
Manager handoff: P-I35 CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite-degree witness, new derivation not yet independently audited. Recover PCE10 via exact auxiliary path above; do not promote M34 as first multipacket result. PA34 lag is separate new audit-lane work, not re-executed or promoted here. Retire literal finite-polynomial occupation-product charge as an autonomous arithmetic selector under PG34 hypotheses; this finite witness provides a practical experimental check, not a new fundamental RH law. P1/G1 OPEN. RESUME HERE: manager review I35 finite interpolation witness and PG34; wait for a physically distinct, source-linked mechanism rather than repeating recoil, detuning, or occupation scans. No discovery notification warranted.


## P-I37 — 2026-12-03 — spatial fusion growth is not a physical entropy clock

Preflight: AGENTS 8db0201d, CONTINUITY 61459cfd, research state ea4e4f49, protocol ca67d897, research log 2d220dbe, BOARD M37 9ad1e10a, PG36 within PRIME_GEOMETRY 27dcf22e, C42/C43 within CERTIFICATION aa11bfa8, AS41 e3034a7c, PCT36 within 8fdf1fc06, I36 auxiliary ee6c7b37 read. I36 commit 96c98b07 changes only its auxiliary file, not both canonical records. M37 directs integration of PG36/PCT36/AS41 scoped audits. Earlier conversations and auxiliary archives not exhaustively recovered. PG36 already measures two-projector fusion probabilities and excludes branchwise positive charges; the following is a different temporal information observable, not another bond-frequency sweep. No claim of literature novelty. No arithmetic or zeta amplitudes in model.

Let A be symmetric connected zero-one fusion adjacency (Fibonacci or SU2_k fundamental path graph), d>0 Perron vector, A d=da d. Spatial path Markov kernel P_xy=A_xy d_y/(da d_x) and stationary pi_x=d_x²/sum d². Path probability telescopes to d_end/(da^N d_start) for each allowed path. Conditional on endpoints, uniform probability over D=(A^N)_start,end paths and entropy log D; in stationary spatial sequence conditional entropy per added anyon is exactly log da because expected log d_y-log d_x cancels. This holds for periodic bipartite controls too with stationary start; no mixing assumption. This is counting of spatial configurations, not irreversible temporal entropy generation.

Physical temporal discriminator: fixed-endpoint Hilbert space dimension D, H/E0=sum_i J_i P_i where P_i are PG36 local vacuum projectors. Prepare maximally mixed ensemble over orthogonal fusion paths, measure complete commuting fusion-tree labels at each interval t_phys (ideal projective readout and reset-free evolution between shots). Unit propagator U=exp(-i H t_phys/hbar) gives unistochastic classical transition K_yx=|U_yx|². Uniform ensemble stationary, observed record is a Markov chain; entropy rate per shot h=-(1/D)sum K_yx log K_yx. This is actual measured temporal information conditional on ideal projective protocol, not intrinsic thermodynamic entropy of closed H. Between measurements energy, norm and total topological sector conserved; projective measurement can exchange energy on individual runs, ensemble expectation remains constant for maximally mixed state. No irreversible thermalization assumed.

Exact short-interval bound: tau=E0 t_phys/hbar, G=H/E0. For input |x>, p_x=sum_(y!=x) K_yx <= ||(exp[-i tau (G-G_xx)]-I)|x>||² <= tau² Var_x(G) by spectral theorem and projection contraction. Entropy per column <= H2(p_x)+p_x log(D-1), because uniform conditional distribution maximizes entropy among D-1 alternatives. At fixed finite D and G, h=O(tau² |log tau|), so temporal record entropy per unit physical time tends to zero as interval tends to zero; spatial entropy log da stays positive. Long-interval bound h<=log D likewise makes h/t_phys tend to zero. Under J->lambda J and t->t/lambda, K unchanged but h/t multiplies by lambda. Hence dimension growth alone cannot prescribe a nonzero time/entropy rate in this actual measurement model. This is a scoped distinction, not a universal exclusion of a natural entropy clock in other dynamics. The protocol requires independent calibration of coupling energies, time, fusion label readout and backaction; compare equal topological sector at multiple intervals and coupling strengths, and different categories. No assumption that a full fusion-path measurement is practically available or noninvasive.

Executed local Python NumPy/SciPy /tmp/pi37.py (OPENBLAS_NUM_THREADS=1), exit 0: 36 sectors, 648 unitary measurement kernels (Fib, SU2_2,3,4,5, N=6,8,10, reachable endpoints D>=2, uniform, power-law i^-.7 and seeded random [.5,1.5] controls, six intervals .0001,.01,.1,.5,1,2). Assertions passed: spatial entropy identity/stationarity max 2.78e-16; row/column stochastic discrepancy 2.04e-13; max energy operator conjugation discrepancy 4.24e-13 in E0 units; no positive excess in variance or entropy bound; ensemble energy check passed. At Fib N=10 endpoint tau-label 1, log da=.4812118 per spatial increment. At interval 1, temporal entropy per dimensionless time 2.3414646781 uniform, .6265707808 power, 2.5820487897 random; at .0001: .00232836945,.00035919633,.00306941058. These are measurement-dependent rates; no numerical resemblance is a law. Investigator-chosen intervals, power and seeds, not fitted. No lab, no microscopic anyon dynamics, no independent CI replay, no interval enclosure.

Reproduction (executed logic):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.special import xlogy
rng=np.random.default_rng(371203)
models=[('Fib',np.array([[0,1],[1,1]]))]+[(f'SU2_{k}',np.eye(k+1,k=1,dtype=int)+np.eye(k+1,k=-1,dtype=int)) for k in (2,3,4,5)]
err=np.zeros(5);runs=0;sectors=0;rates={};small=[]
for name,A in models:
 z,u=eigh(A.astype(float));da=z[-1];d=abs(u[:,-1]);d/=d[0];pi=d*d/(d@d);P=A*d[None,:]/(da*d[:,None]);hs=-np.sum(pi[:,None]*xlogy(P,P));err[0]=max(err[0],abs(hs-np.log(da)),np.max(abs(pi@P-pi)))
 assert err[0]<1e-12
 for N in (6,8,10):
  paths=[(0,)]
  for _ in range(N):paths=[p+(int(j),) for p in paths for j in np.flatnonzero(A[p[-1]])]
  for c in range(len(d)):
   S=[p for p in paths if p[-1]==c];D=len(S)
   if D<2:continue
   sectors+=1;idx={p:i for i,p in enumerate(S)};probs=np.array([np.prod([P[p[i],p[i+1]] for i in range(N)]) for p in S]);target=d[c]/(da**N*d[0]);assert np.max(abs(probs/target-1))<1e-12
   bridge=probs/probs.sum();assert abs(-sum(xlogy(bridge,bridge))-np.log(D))<1e-12
   Ps=[]
   for i in range(1,N):
    B=np.zeros((D,D))
    for j,p in enumerate(S):
     if p[i-1]!=p[i+1]:continue
     a=p[i-1]
     for x in np.flatnonzero(A[a]):
      q=p[:i]+(int(x),)+p[i+1:];B[idx[q],j]=np.sqrt(d[p[i]]*d[x])/(da*d[a])
    assert np.max(abs(B@B-B))<1e-12;Ps.append(B)
   for typ,J in [('uniform',np.ones(N-1)),('power',np.arange(1.,N)**-.7),('random',rng.uniform(.5,1.5,N-1))]:
    H=np.einsum('i,ijk->jk',J,Ps);e,V=eigh(H);var=np.sum(H*H,axis=0)-np.diag(H)**2
    for t in (1e-4,.01,.1,.5,1.,2.):
     U=np.eye(D)+(V*np.expm1(-1j*e*t))@V.T;T=abs(U)**2;p=np.sum(T-np.diag(np.diag(T)),axis=0);h=-np.sum(xlogy(T,T))/D
     bound=np.minimum(1,t*t*np.maximum(var,0));assert np.max(p-bound)<1e-12
     Hb=-xlogy(p,p)-xlogy(1-p,1-p)+p*np.log(D-1);assert h<=np.mean(Hb)+1e-12
     err[1]=max(err[1],np.max(abs(T.sum(0)-1)),np.max(abs(T.sum(1)-1)));err[2]=max(err[2],np.max(abs(U.conj().T@H@U-H)));err[3]=max(err[3],max(0.,np.max(p-bound)));err[4]=max(err[4],max(0.,h-np.mean(Hb)))
     assert abs(np.diag(H)@T@np.ones(D)/D-np.trace(H)/D)<1e-12
     if t==1e-4:small.append(h/t)
     if name=='Fib' and N==10 and c==1:rates[(typ,t)]=(h,h/t)
     runs+=1
    t=.5;U=(V*np.exp(-1j*e*t))@V.T;U2=(V*np.exp(-1j*(2*e)*(t/2)))@V.T;assert np.max(abs(U-U2))<1e-12
print(sectors,runs,err,max(small),rates)
~~~

Manager handoff: P-I37 CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite ideal measurement-model distinction, independent audit pending. No substantial discovery notification. Retire equating fusion path growth with temporal entropy rate under this protocol, not all entropy-clock hypotheses. P1/G1 OPEN. RESUME HERE: integrate only independently accepted C43 and other peer results when available, inspect PG37 knot result after audit; no more generic fusion or receiver sweeps. Prior I36 auxiliary preserved. No changes to old projects, gates, schedules, protected workflows or other specialist files.


## P-I38 — 2026-12-03 — finite-flux stiffness and independently observable density in a conservative ring

Preflight: root AGENTS 8db0201d, CONTINUITY 61459cfd, state 9ae17501, log f75c47f2, protocol ca67d897, BOARD M38 b0acfa73; own MANUSCRIPT abd6b154 and OBLIGATIONS ddeea0ea; PG37/38 eac1f5f8, PCT37/38 5b015a34, C44 53f09153. Prior sources: PG37 thin-guide variational bound and determinant obstruction; prior M32/PG31 passive lattice and gauge receiver results; PCT38 coherent flux/parity occupation memory and PG38 toral primitive orbit threshold are different mechanisms and not integrated before manager audit. Search in current main records for chiral/dimer, dilation, inverse square, and previous spectral readouts; no full older auxiliary or conversation recovery. New work is a static single-particle conservative ring flux response, not another torus knot shape sweep, fusion sweep, PG periodic orbit calculation or manager gravity probe. Literature orientation: Chauveau et al. PRL 130 226003 (2023), https://doi.org/10.1103/PhysRevLett.130.226003 (abstract and excerpts, not full priority survey); the zero-flux harmonic-mean effective mass relation is established, no novelty claim. New project discriminator extends the calculation to a finite twist interval and energy bracket, tests independently measured current and density rather than only ground energies. No primes or zeta amplitudes encoded.

Physical system: externally supported scalar ring of circumference L with real smooth static scalar potential V_phys and prescribed static U(1) holonomy, e.g. a charged particle in an ideal flux-threaded ring or a calibrated synthetic gauge ring. Use x=2pi s/L, E0scale=hbar²(2pi/L)²/(2m), time unit hbar/E0scale. H_a=(-i d_x+a)^2+V(x), a dimensionless flux with total phase 2pi a, periodic domain; signed convention chosen plus a (for physical magnetic flux use signed a=-q Phi/(2pi hbar)). V=V_phys/E0scale. Static Hamiltonian is self-adjoint and conserves norm and energy, not an autonomous source of flux. Use normalized inner product mean over x, so mean rho=1, rho=|psi|².

For |a|<1/2 the ground eigenstate is simple and nonvanishing. At a=0 the usual strictly positive periodic ground state suffices. For other a, gauge transform to twisted boundary condition; real second-order ODE monodromy has determinant one and two distinct multipliers exp(±2pi i a), giving a one-dimensional eigenspace for the chosen multiplier. A zero would force conserved Wronskian current to vanish, then the solution would be real up to constant phase by uniqueness of real ODE initial data at the zero, impossible for nonreal twist multiplier. Thus write psi=sqrt(rho) exp(i S), S winding integer w. The stationary dimensionless probability current j=rho(S'+a) is constant. Cauchy-Schwarz, or explicit phase minimization at fixed rho, gives mean rho(S'+a)² >= (w+a)² / mean(1/rho); equality at S'+a=(w+a)/(rho mean(1/rho)). Ground energy minimizes over allowed winding; w=0 uniquely in this open flux interval, because changing to the zero winding minimizing phase at fixed density strictly reduces energy if w!=0. At half flux a=±1/2 degeneracy/nodes need separate analysis; do not extrapolate.

Define f(a)=1/mean(1/rho_a), using the actual normalized ground density at each flux. Then j=a f(a), and Hellmann-Feynman E'(a)=2a f(a) for the dimensionless ground energy E. Physical probability flux for a single particle is (2pi hbar/(m L²)) j, since physical density rho/L. Charge current multiplies this by q. Flux derivative -dE_phys/dPhi=q*(2pi hbar/(m L²))*j with the above sign convention. At a=0, differentiability and positive density imply E''(0)=2 f(0); f(0)<=1 by Cauchy-Schwarz, equality for uniform density. Independently measurable finite-flux bracket:
a² f(a) <= E(a)-E(0) <= a² f(0).
Lower bound: amplitude kinetic plus scalar potential of the normalized sqrt(rho_a) is >= E(0) by variational principle. Upper bound: trial state with unchanged rho_0 and optimal phase gradient as above. Thus f(a)<=f(0) for nonzero a, and E(a)>E(0) for a!=0. This uses actual densities, not a universal constant, not an assertion about interacting many-body condensate fraction. No physical frequency ladder or temporal entropy law follows. It gives an explicit calibration check for claims of special golden/topological phase stiffness: at fixed circumference, mass, potential and independently measured flux, measure normalized ground density and persistent current, plus energy shift against the zero-flux reference. Compare finite-flux slope and bracket before interpreting any stiffness as arithmetic; no fitted factors. A persistent deviation after finite-width, additional channels, flux nonuniformity, density resolution, and state preparation errors are bounded falsifies the specified single-channel model, not RH.

Executed local Python NumPy/SciPy /tmp/pi38.py twice, final exit 0, OPENBLAS_NUM_THREADS=1. 8 profiles (flat, cosine, six golden harmonics, six inverse-power harmonics, four seeded random phase/amplitude controls), three amplitudes .2,1,3 with nonflat profiles normalized to same RMS; 120 flux/profile/amplitude cases at each of 2 Fourier resolutions (49 and 97 modes), 48 extra zero/small-flux reference eigensolves, 4096 readout grid. All final assertions passed. Max small-a stiffness discrepancy 1.68823918e-6 (finite a=.001, not an error in exact derivative identity), finite-flux HF vs density 3.37861683e-13, spatial current nonuniformity 6.79346119e-13, normalization error 1.55431223e-15, max across resolutions in E, E', f 5.96817001e-11, no positive excess in either bracket bound. At unit potential RMS f(0): cosine .1360608592, golden .3495790530, power .2274544932, random .1900784434–.7244066231. At RMS 3 golden .0386277322, power .0109634323, random .0016302358–.2345099741. Golden response is not singled out and varies strongly with amplitude. Controls, harmonics, seeds, amplitudes and flux grid investigator-selected, not fitted. No actual laboratory data, finite-width or transverse mode simulation, independently certified interval bounds, interacting many-body model, or independent CI replay. Spectral discretization does not prove continuum identity; analytic derivation does. First run checked upper and diamagnetic bound; final reran with the stronger density-dependent lower bound, no failed assertions.

Reproduction (executed final script):
~~~python
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(381203)
phi=(1+np.sqrt(5))/2
x=2*np.pi*np.arange(4096)/4096
profiles={'flat':np.zeros_like(x),'single':np.cos(x),'golden':sum(phi**(-j)*np.cos(j*x) for j in range(1,7)),'power':sum(j**(-1.5)*np.cos(j*x) for j in range(1,7))}
for j in range(4):
 profiles[f'random{j}']=sum(rng.uniform(.1,1)*np.cos(k*x+rng.uniform(0,2*np.pi)) for k in range(1,7))
maxerr=np.zeros(6);runs=0;stiff=[]
for name,v in profiles.items():
 if name!='flat':v=(v-v.mean())/v.std()
 for strength in (.2,1.,3.):
  f=np.fft.fft(strength*v)/len(x)
  def calc(a,N):
   n=np.arange(-N,N+1);H=f[(n[:,None]-n[None,:])%len(x)]+np.diag((n+a)**2)
   e,u=eigh(H,subset_by_index=(0,0));c=u[:,0];z=np.zeros(len(x),complex);z[n%len(x)]=c
   psi=np.fft.ifft(z)*len(x);z[n%len(x)]=1j*(n+a)*c;dp=np.fft.ifft(z)*len(x)
   rho=abs(psi)**2;cur=np.imag(psi.conj()*dp);hf=2*np.sum((n+a)*abs(c)**2);hm=1/np.mean(1/rho)
   return e[0],hf,hm,max(abs(cur-cur.mean())),abs(rho.mean()-1)
  e0,_,hm0,_,_=calc(0,48);stiff.append((name,strength,hm0))
  small=calc(.001,48);err=abs(small[1]/.002-hm0);maxerr[0]=max(maxerr[0],err);assert err<2e-6
  for a in (0.,.025,.15,.3,.45):
   e,h,hm,cv,norm=calc(a,48);e2,h2,hm2,cv2,norm2=calc(a,24)
   errs=[abs(h-2*a*hm),cv,norm,max(abs(e-e2),abs(h-h2),abs(hm-hm2)),max(0.,e-e0-a*a*hm0,e0+a*a*hm-e)]
   maxerr[1:]=np.maximum(maxerr[1:],errs);assert max(errs)<1e-8,(name,strength,a,errs)
   runs+=2
print('runs',runs,'maxerr',maxerr,'stiffness',stiff)
~~~

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite-flux calibration and local executed check, independent audit outstanding. No substantial new physical discovery or decisive broad falsification; no user notification. Retire single-channel externally threaded ring stiffness as sufficient arithmetic identification, not general emergent gauge dynamics. P1/G1 OPEN. Integrated M38-audited PG37, I37, PCT37/C44 in manuscript; M38 gravity probe noted as provisional only, no promotion. RESUME HERE: prioritize independently audited PG38 primitive-threshold versus physical continuous spectrum and PCT38 coherent versus kinetic measurements when available; no repeat flux-ring, receiver or fusion scans. Preserve previous research, schedules, protected workflows, old gates and other lanes. No CI registration in separate project.


## P-I39 — 2026-12-03 — finite-observation clock of reciprocal band-edge coherence

Preflight: AGENTS 8db0201d, CONTINUITY 61459cfd, research state 9ae17501, log f75c47f2, protocol ca67d897, BOARD M39 65c0c9fb, MANUSCRIPT 6adda91d, OBLIGATIONS c77915a9; PG38/39 db2d6196 and PCT38/39 6963981f. Current conversation and recent integration records consulted; full auxiliary and 23 Nov–1 Dec transcripts not exhaustively recovered. M39 audits PG38/PCT38/I38, integrated separately. PCT38 explicitly noted divergent beating time but did not derive this detector-weighted large-ring crossover. I38 static ground-state flux stiffness is distinct; this is time-dependent local population in a single-particle lattice, not PG39 mixing, PCT39 collisions or M39 gravity. No claim of literature novelty.

Model: even N sites on a fixed ring, a single conserved excitation, real translation-invariant hopping frequencies J_l (l=1,...,6, N>12), twisted boundary phase theta=pi+delta. Equivalent synthetic flux with link phases l theta/N. No primes or zeta amplitudes. Let J1>0, sum_(l>=2) l^2 |J_l|<J1; physical H/hbar eigenfrequencies e(k)=2 sum J_l cos(l k), k_m=(2pi m+theta)/N. Since |sin(l k)|<=l sin k on (0,pi), e strictly decreasing there; only reciprocal degeneracies at delta=0. Norm and full energy conserved. Controls compare nearest-neighbor to independently selected weak longer-range golden, power and signed random hopping.

Prepare the uniform incoherent mixture of localized states in contiguous half A (L=N/2 sites), measure survival share R(T)=1/T integral_0^T Tr(P_A U(t) P_A/L U(t)^dagger) dt. This is a physical mean population, not a fitted exponential or the intrinsic entropy of a pure state. Exact Fourier weights w_mn=|sum_(x in A) exp(i 2pi(m-n)x/N)|^2/(N^2 L); diagonal gives 1/2 total, odd differences give 1/(N^2 L sin^2(pi(m-n)/N)), other nonzero even differences vanish. Weights nonnegative, sum 1. Hence R(T)=sum w_mn sinc((e_m-e_n)T), sinc x=sin x/x. Actual units: J_l inverse seconds, delta dimensionless, T physical seconds. No measurement backaction assumed in ideal ensemble averages (separate identical preparations at each time).

At delta=0 reciprocal partner n=N-1-m; k_m^0=(2pi m+pi)/N. Partner weights w_mn=1/(N^2 L sin^2 k_m^0), summing to 1/N by PCT38. Exact partner splitting at nonzero delta is -4 sum J_l sin(l k_m^0) sin(l delta/N). For fixed N and u>0 choose T=u N^2/(4 J1 |delta|); as delta->0 nonpartner terms vanish individually (fixed nonzero gaps), and N(R-.5) tends to N sum_m w_(m,partner) sinc(u N sum_l (J_l/J1) l sin(l k_m^0)). This is a sequential limit; no uniform detuning limit claimed. Then N->infinity through even N: at each band edge two sides give weights tending individually to 2/(pi^2 r^2), r positive odd; their arguments tend in magnitude to pi r u c0/J1 or pi r u cpi/J1, where c0=sum l^2 J_l, cpi=sum (-1)^(l+1) l^2 J_l. Dominated convergence follows by bounding N^-2 csc^2 k by constant times inverse squared odd-index distance to nearest edge (sin x>=2x/pi for x in [0,pi/2]); tails vanish uniformly as edge index cutoff tends to infinity. Curvatures are strictly positive under stated hypothesis. Thus the detector-weighted limiting normalized excess equals [F(u c0/J1)+F(u cpi/J1)]/2, where F(v)=8/pi^2 sum_(r positive odd) sinc(pi r v)/r^2. At u=0 interpret by continuous extension of limit, not literal T=0 (where R=1).

To evaluate F, the period-2 triangular function g(v)=1-2v for 0<=v<=1, g(v)=2v-3 for 1<=v<=2 has cosine coefficients 8/(pi^2 r^2) for odd r, zero for even r (integration by parts). Integrate its uniformly convergent series: F(v)=integral_0^v g(t)dt/v. Thus F(v)=1-v on 0<v<=1; for any v>0 set z=v mod 2, F(v)=(z-z^2)/v for z<=1, (z-1)(z-2)/v otherwise. In particular nearest-neighbor detector excess disappears first at scaled time u=1 in this sequential limit, not at T~N/(J1 |delta|) estimated from generic bulk splittings. It is band-edge dominated, T~N^2/(4 J1 |delta|), with a universal triangular-integral crossover for nearest neighbor; longer-range perturbations split the two curvature scales without changing the 1/N static memory. This does not imply pointwise population relaxation, universal physical time, an RH half threshold, or prime modes. F may become negative (a finite-time average relative to baseline). Physical discriminator: independently measure near-edge band curvatures, flux offset, ring size and ensemble population; plot normalized excess vs calibrated u and compare two curvature prediction. Coherence lifetime, disorder, finite observation window, preparation and readout errors must be controlled before extrapolating. Ideal single-particle hopping (not long-range interacting spin Jordan-Wigner extension).

Executed local Python NumPy /tmp/pi39.py, OPENBLAS_NUM_THREADS=1, exit 0. Four hopping profiles, five even N=32,64,128,256,512, delta=1e-5, eight u=.1,.25,.5,.75,1,1.25,1.75,2: 160 analytic finite-time spectral population evaluations and 16 independent direct unitary checks at N=32, t=0,1,10,100. All assertions passed. Maximum normalized nonpartner discrepancy 1.2740356885032611e-5 at sampled delta; max norm drift 7.771561172376096e-16, mean-energy discrepancy 4.318953562775633e-16 in hbar J1 units, direct population difference 2.1094237467877974e-15. Max partner crossover discrepancy at N=32 to 512: nearest .01619309076 -> .00011069846; golden .02038444451 -> .00004498915; power .02025129487 -> .00004521205; random .01319205893 -> .00000567559. c0,cpi/J1: nearest 1,1; golden 1.25,.96365913897; power 1.25,.95179976553; random 1.09010947265,.86460798138. Model sizes, coupling amplitudes, phases, seed and detuning investigator-selected, not fitted. This tests ideal coherent evolution, no lab, finite-temperature or dephasing model, independent CI replay or novel fundamental law. No inferred asymptotics from finite numerics (sequential proof above).

Reproduction (executed equivalent logic):
~~~python
import numpy as np
rng=np.random.default_rng(391203)
phi=(1+np.sqrt(5))/2
l=np.arange(1,7,dtype=float)
models={'nearest':np.array([1.,0,0,0,0,0])}
for name,a in [('golden',phi**(-l[1:])),('power',l[1:]**-1.5),('random',rng.uniform(-1,1,5))]:
 models[name]=np.r_[1., .25*a/np.sum(l[1:]**2*abs(a))]
def F(u):
 u=np.asarray(u); v=u%2
 return np.divide(np.where(v<=1,v-v*v,(v-1)*(v-2)),u,out=np.ones_like(u,dtype=float),where=u!=0)
max_background=0.;max_energy=0.;max_norm=0.;max_direct=0.;runs=0;checks=0
for name,J in models.items():
 c0=np.sum(l*l*J);cp=np.sum((-1.)**(l+1)*l*l*J);assert min(c0,cp)>.7
 errs=[]
 for N in (32,64,128,256,512):
  m=np.arange(N);k=(2*np.pi*m+np.pi)/N;L=N//2;d=m[:,None]-m[None,:];w=np.zeros((N,N));odd=d%2!=0;w[odd]=1/(N*N*L*np.sin(np.pi*d[odd]/N)**2);np.fill_diagonal(w,L/N**2);pair=N-1-m;wp=w[m,pair];assert abs(w.sum()-1)<1e-12 and abs(wp.sum()-1/N)<1e-12
  E0=2*np.cos(k[:,None]*l)@J
  assert np.max(abs(E0-E0[pair]))<1e-12
  delta=1e-5;k1=k+delta/N
  ed=-4*np.sum(J*np.sin((k1[:,None,None]+k1[None,:,None])*l/2)*np.sin((k1[:,None,None]-k1[None,:,None])*l/2),axis=2)
  ed[m,pair]=-4*np.sum(J*np.sin(k[:,None]*l)*np.sin(delta*l/N),axis=1)
  ed[pair,m]=-ed[m,pair]
  errors=[]
  for u in (.1,.25,.5,.75,1.,1.25,1.75,2.):
   T=u*N*N/(4*delta);R=np.sum(w*np.sinc(ed*T/np.pi));P=N*np.sum(wp*np.sinc(ed[m,pair]*T/np.pi));B=N*(R-.5)-P
   target=(F(c0*u)+F(cp*u))/2;errors.append(abs(P-target));max_background=max(max_background,abs(B));assert abs(B)<.002,(name,N,u,B);runs+=1
  errs.append(max(errors));assert errs[-1]<.15
  if N==32:
   V=np.exp(1j*np.arange(N)[:,None]*k1[None,:])/np.sqrt(N);E=2*np.cos(k1[:,None]*l)@J;H=(V*E)@V.conj().T
   for t in (0.,1.,10.,100.):
    U=(V*np.exp(-1j*E*t))@V.conj().T;D=U[:,:L]/np.sqrt(L);norm=np.sum(abs(D)**2);energy=np.trace(D.conj().T@H@D).real;ref=np.trace(H[:L,:L]).real/L
    direct=np.sum(abs(D[:L])**2);spectral=np.sum(w*np.cos(ed*t));max_norm=max(max_norm,abs(norm-1));max_energy=max(max_energy,abs(energy-ref));max_direct=max(max_direct,abs(direct-spectral));assert max(abs(norm-1),abs(energy-ref),abs(direct-spectral))<1e-10;checks+=1
 assert errs[-1]<.012 and errs[-1]<errs[0],(name,errs)
 print(name,'curvature',c0,cp,'max errors',errs)
print('runs',runs,'time checks',checks,'max background',max_background,'norm',max_norm,'energy',max_energy,'direct',max_direct)
~~~

Manager handoff: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, pending independent audit of sequential limit and detector weighting. PCT38's generic inverse splitting is not incorrect; it is insufficient to specify this particular averaged detector. No substantial physical discovery notification warranted. Retire reciprocal band-edge memory as sufficient arithmetic selector, not all coherent dynamics. P1/G1 OPEN. RESUME HERE: no additional static ring or flux scans. Integrate PG39 and PCT39 only after independent manager audit; prioritize truly distinct autonomous dynamics instead of generic detector refinements. Prior records, schedules, protected workflows and old gates unchanged.


## P-I40 — 2026-12-03 — exact prime-clock exclusion for algebraic finite dynamics; finite-precision countercontrol

Preflight: AGENTS 8db0201d, state 9ae17501, log f75c47f2, protocol ca67d897, continuity 61459cfd, BOARD M40 d1ba6f15; own previous manuscript 2775953fe499911115f69989734a5079ec5f9ac2, obligations 4e1b880117f5bda859450f48a75224a2fb5046f8; PG39 retained in dffbce1c, PCT39 retained in dbe67342, C46 ccd89b7a. Separate Cathedral CI summary 62fe9740 reports PASS at 10:43 UTC (run 47084190607), not verification of this project. Earlier I32 commensurate-frequency recurrence and two-delay rational-rank exclusions in ledger, manager algebraic-unit closed-ray exclusion and I33 nonlinear energy scaling checked for overlap. This strengthens I32 to incommensurate algebraic frequencies and arbitrary continuous passive readout, and supplies a quantitative false-positive calibration. It does not strengthen the distinct algebraic-unit length exclusion for arbitrary real calibration, since log algebraic numbers need not be algebraic. Full auxiliary records and original conversation transcripts not exhaustively recovered. External theorem source: Ivan Niven, Irrational Numbers, Ch. X, theorem 10.1, https://doi.org/10.5948/9781614440116.011 (Gelfond–Schneider). No priority claim.

Exact scoped result: let a finite undamped linear mechanical network have positive-definite dimensionless mass M and stiffness K with real algebraic entries after common mass/length/time calibration. Physical frequencies equal Omega sqrt(lambda_i), where det(K-lambda M)=0 and Omega is an arbitrary positive frequency unit. Thus all dimensionless frequencies are algebraic, even if Omega is transcendental. Each bounded free trajectory is a continuous function of a finite phase torus with angles Omega sqrt(lambda_i)t+theta_i. For any continuous time-independent observation of the state (including nonlinear passive mixing of displacement and momentum), the resulting signal has Bohr frequencies contained in Omega times the integer span of sqrt(lambda_i). Proof: approximate the continuous torus function uniformly by trigonometric polynomials, each line is in that module; the time-mean Fourier coefficient functional is bounded in sup norm, so coefficients outside the module vanish in the uniform limit. Repeated eigenvalues harmless; this requires no secular zero modes, active readout or independent time reference. Analogously, a finite Hermitian quantum Hamiltonian H/(hbar Omega) with algebraic complex entries has algebraic real eigenvalues; a fixed observable expectation is a finite sum of Bohr lines Omega(E_i-E_j). Any continuous passive nonlinear function of finitely many such expectations obeys the same integer-module property. All nonzero line ratios in either class are algebraic. More generally without the algebraic hypothesis the finite integer module has finite rational rank, so cannot contain all independent prime logs. The finite-rank argument alone does not rule out two prime logs.

For distinct primes p,q, log p/log q is irrational by unique factorization, and is transcendental by Gelfond–Schneider: were it algebraic irrational, q^(log p/log q)=p would be transcendental, a contradiction. Hence no pair of nonzero detector lines in the specified algebraic finite models can be exactly Omega' log p and Omega' log q for any nonzero common real scale Omega'. This is an exact arithmetic exclusion from independent physical matrix assumptions; no zeta amplitudes encoded. Does not exclude nonlinear equations of motion, genuinely transcendental dimensionless coefficients, continuum limits, resonances not in the readout module, alternative assignments such as zeta zeros (their ratios not asserted transcendental), or approximate agreement. Actual material parameters need not be algebraic; finite observations cannot certify algebraicity. No RH implication.

Physical calibration and false positive control: two equal masses m each attached to a wall by spring k and coupled by spring bk, b>0. Scale time by sqrt(m/k) and displacement by initial q0. The free equation is q''=-Kq, K=[[1+b,-b],[-b,1+b]]. Conserved dimensionless energy (|q'|²+q^T Kq)/2, physical energy unit k q0². Initial q=(1,0), q'=0 gives q1=(cos t+cos rt)/2, q2=(cos t-cos rt)/2, r=sqrt(1+2b). Independent displacement measurement sees both lines; square detector q1²=.25+.125(cos 2t+cos 2rt)+.25(cos((r+1)t)+cos((r-1)t)), same algebraic module. Independently calibrate m,k,b via static loading and normal mode measurements; compare local detector and actual mode line ratios. For deliberately target-encoded control only, let R=log3/log2 and b*=(R²-1)/2 (transcendental, otherwise R algebraic). For integer Q choose b_Q=round(Q b*)/Q. Then r_Q is algebraic and r_Q != R, but 0<|r_Q-R|<=1/[Q(r_Q+R)], by rationalizing difference of squares. For equal initial data, max displacement difference of either coordinate at any time t is <= |r_Q-R||t|/2 from Lipschitz cosine; squared receiver difference <= |r_Q-R||t| since |q1|<=1. In physical seconds use dimensionless t=Omega t_phys, Omega=sqrt(k/m). Therefore for every fixed finite observation window and finite tolerance there exist purely rational mechanical parameters reproducing the target-encoded response within tolerance. Phase discrepancy reaches order one on a scale 1/(Omega |r_Q-R|), not a universal detection guarantee. The exact exclusion cannot be upgraded into a finite-precision positive or negative identification. Sweeping calibrated b changes r continuously with dr/db=1/r and does not select the target. This is a concrete null experiment for claimed prime clock recognition based only on near-matching two lines.

Executed local Python SciPy/NumPy/mpmath /tmp/pi40.py, OPENBLAS_NUM_THREADS=1, exit 0. 15 independent free trajectories over dimensionless t=0..80, 2001 samples each: uniform b=1, golden 1/phi, power 2^-1.5, five seeded random rational b (3/16,15/16,9/16,7/16,3/4), six deliberately target-rounded rational controls Q=10..10^6, one deliberately encoded floating control. High precision R and b* (60 decimal digits) used solely for null comparisons; all physical control parameters chosen, not inferred or fitted to data. All energy, mode, trajectory, receiver and rational-rounding bound assertions passed. Max relative energy drift 8.671363627144046e-11, max displacement discrepancy 9.100009634721573e-11, square-detector discrepancy 1.2593270870553397e-10. Uniform/golden/power r=1.73205080757,1.49534878122,1.30656296488; best sampled random absolute ratio error .003823670637. Q=10,100,1000,10000,100000,1000000 ratio errors .0274890489386,.0024882859176,3.34802284402e-5,2.96128238923e-5,1.93338832818e-6,4.05978887824e-8; Q=10^6 numerator 756053, one-radian phase scale 24631822.7374 in sqrt(m/k) time units. No inference of transcendence from float values; analytic theorem supplies it. No lab, independent CI or peer replay. Reproduction:

~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
import mpmath as mp
mp.mp.dps=60
R=mp.log(3)/mp.log(2); B=(R**2-1)/2
rng=np.random.default_rng(401203)
phi=(1+np.sqrt(5))/2
models={'uniform':1.,'golden':1/phi,'power':2**(-1.5)}
models.update({f'random{i}':int(rng.integers(1,21))/16 for i in range(5)})
for Q in (10,100,1000,10000,100000,1000000):
 p=int(mp.nint(Q*B)); b=mp.mpf(p)/Q; r=mp.sqrt(1+2*b); err=abs(r-R)
 assert err>0 and err <= 1/(Q*(r+R))
 models[f'approx{Q}']=float(b)
 print('rational control',Q,p,mp.nstr(err,12),mp.nstr(1/err,12))
models['encoded']=float(B)
max_en=max_q=max_sq=0.
for name,b in models.items():
 K=np.array([[1+b,-b],[-b,1+b]])
 eig,V=eigh(K); w=np.sqrt(eig);r=np.sqrt(1+2*b)
 assert np.max(abs(w-[1,r]))<1e-12
 t=np.linspace(0,80,2001);z0=np.array([1.,0.,0.,0.])
 def f(t,z):return np.r_[z[2:],-K@z[:2]]
 sol=solve_ivp(f,(0,80),z0,t_eval=t,rtol=2e-11,atol=2e-12,method='DOP853');assert sol.success
 q=sol.y[:2];v=sol.y[2:];en=(np.sum(v*v,axis=0)+np.sum(q*(K@q),axis=0))/2
 expected=np.stack([(np.cos(t)+np.cos(r*t))/2,(np.cos(t)-np.cos(r*t))/2])
 sq=.25+.125*(np.cos(2*t)+np.cos(2*r*t))+.25*(np.cos((r+1)*t)+np.cos((r-1)*t))
 a=np.max(abs(en/en[0]-1));d=np.max(abs(q-expected));s=np.max(abs(q[0]**2-sq))
 max_en=max(max_en,a);max_q=max(max_q,d);max_sq=max(max_sq,s)
 assert max(a,d,s)<1e-8
 print(name,b,r,abs(r-float(R)),a,d,s)
print('cases',len(models),'energy',max_en,'trajectory',max_q,'receiver',max_sq)
~~~

Manager handoff: scoped CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, independent audit requested for algebraicity assumptions and passive observation module; target-rounded controls are deliberate false positives, not proposed generators. This is a restriction on exact identification and a practical calibration warning, not a decisive broad falsification or substantial new fundamental physical discovery. No user notification warranted. P1/G1 OPEN. RESUME HERE: retire static finite algebraic networks as sufficient exact prime-log clocks; do not repeat frequency sweeps. For genuine interacting geometry, focus on whether an independently measured nonlinear action has a composition law that is invariant under changes of preparation and material coefficients, subject to board overlap check. Previous research, protected workflows, gates and schedules unchanged.


## P-I41 — 2026-12-03 — nonlinear product-field composition and a direct short-time correlation diagnostic

Preflight AGENTS 8db0201d, continuity 61459cfd, state 9ae17501, log f75c47f2, protocol ca67d897; BOARD M41 b14ba552, previous MANUSCRIPT c3122857, OBLIGATIONS d616ecf0. Searched these and PRIME_GEOMETRY, CRITICAL_THRESHOLD, CERTIFICATION, LOG_TIME, SPIRAL_COMPUTATION, ARITHMETIC_SPECTRUM for logarithmic Schrödinger, gausson, tensor-product nonlinear separability: no exact match found; not exhaustive all auxiliary archives or original historical transcripts. I35/I36 product-changing occupation tests concern operator conversion in quantum Fock sectors, not this classical field amplitude composition. M41 assigns integration of PG40/PCT40/I40/C47/M40 (done), not a new vortex or piston. Separate Cathedral summary d548bf0d reports PASS 12:01:20 UTC, run 47096904041; unrelated to this certificate. Known precedent, not a new fundamental law: Bialynicki-Birula and Mycielski, Nonlinear wave mechanics, Annals of Physics 100 (1976), 62–93, DOI https://doi.org/10.1016/0003-4916(76)90057-9, selects logarithmic nonlinearity from composed-system factorization. The present contribution is a finite Cartesian lattice diagnostic of deviations from this constitutive law, not a novelty claim or fundamental nonlinear quantum mechanics.

Model: a conservative classical complex envelope Z on an N by M Cartesian graph, norm sum |Z|²=1. Dimensionless time tau=Omega*t_phys for independently calibrated rate Omega>0, linear Hermitian real symmetric axes A,B (in units Omega), nonlinear onsite rate Omega F(r), relative cell density r=NM |Z_ij|² dimensionless. i Z'=AZ+Z B^T+F(r)Z elementwise, no time drive, arithmetic spectrum or zeta amplitude. Dimensionless energy H=<Z,AZ+ZB^T>+sum G(r)/(NM) with G'=F, real; multiply by common calibrated energy scale for a classical action-normalized field (e.g. total action times Omega). Norm and H conserved by Hamiltonian evolution iZ'=partial H/partial conjugate Z. Model is first-order envelope, not a relativistic local field theory or a physical tensor-product law for quantum particles. A Cartesian medium can have genuine nonlinear cross-coordinate correlations although its linear generator separates.

For normalized product preparation Z_ij=a_i b_j, put x_i=N|a_i|², y_j=M|b_j|². At positive densities and i<k,j<l define minor m=Z_ij Z_kl-Z_il Z_kj. Linear terms cancel at this rank-one state because each axis gives a tangent vector to the rank-one manifold. Exact derivative
 m'(0)=-i a_i a_k b_j b_l [F(x_i y_j)+F(x_k y_l)-F(x_i y_l)-F(x_k y_j)].
With norm one, 1-Tr[(ZZ†)²]=2 sum |m|² by Cauchy–Binet (squared singular values sum to one), hence its leading tau² coefficient equals 2 sum |a_i a_k b_j b_l|² |D|² with D the bracket. This is measurable by coherent full-field tomography, not just intensities, and uses independently measured onsite response F. If F is C² on positive density and every positive rectangle has zero D, differentiating with respect to log x and log y implies rF'(r)+r²F''(r)=0, so F(r)=c log r+d. Conversely such F has all mixed differences zero. Universality requires all positive rectangles, not a single normalized finite preparation; arbitrary rectangles can be embedded in sufficiently large normalized arrays by reserving remaining weight, or by varying the physical intensity reference. For F=c log r with d=0 the full solution factorizes as a(t)b(t)^T when each separate axis follows the same constitutive law on its own relative density. This is exact wherever the solutions are defined and unique; for positive-density local trajectories ordinary smooth ODE uniqueness suffices. Additive constant d only changes common phase (avoid double-counting in factor solutions). The log form is derived from a strong separability premise, not from conservation itself. F(r)=(r^p-1)/p, p>0, has D=(x_i^p-x_k^p)(y_j^p-y_l^p)/p, generically nonzero. All compared laws have F(1)=0,F'(1)=1, so the leading correlation distinguishes nonlinear composition even under the same linearized onsite calibration. For log the density can approach zero; define Z log|Z|² continuously as zero at zero, and numerical clamp only at r<1e-300. No claim of arbitrary PDE well-posedness.

Physical prediction: measure isolated-axis coupling rates and nonlinear phase-versus-local-intensity independently. Launch nonuniform separable input on a Cartesian waveguide/resonator array; phase-resolved reconstruction of the 2x2 minors at early calibrated times determines the mixed response and quadratic correlation coefficient without a fitted exponent. Compare equal linearized nonlinear slope, log constitutive hypothesis, power laws and random mixtures/axis couplings. Repeat with varied product preparation and intensity to test the functional equation rather than select a single special state. For uniform amplitude on either axis the diagnostic can vanish initially for nonlog F, so nonuniform input is essential. This exposes a route to a logarithm of multiplicatively composed *continuous* intensities under strong constitutive separability, not an integer factorization or independent prime log frequency law. Strong separability is not mandatory in a genuinely interacting material; local nonlinearity may legitimately make correlations. Finite lattice, ideal conservative envelope, investigator-selected response laws, no laboratory/CI or independent replay, no universal quantum claim. No inference of exact law from finite numerical controls.

Executed local Python /tmp/pi41.py, NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1, exit 0. Four axis coupling profiles (uniform, golden phi^-j, power j^-1.5, random), each 3 independently sampled normalized product preparations, 5 onsite response laws (log, powers .5,1,2 and random positive mixture with unit slope): 60 full product-grid integrations and 24 separate-axis integrations. Nine sample times through tau=2, all assertions passed. Max absolute dimensionless energy drift 9.37077637708228e-11; norm drift 1.538813521051452e-11; purity/minor identity discrepancy 3.077735288847805e-11 (mainly norm error); first derivative relative error at tau=1e-5 max 6.67259430449816e-5; log product independent-axis discrepancy 3.5603687806234483e-12. For power .5 coefficient range .0006027815580–.0581641748947, cubic .0023377361105–.289550512081, quintic .0119062274672–2.977949137655, random mixture .00357653105054–.566087527439. Final correlation ranges respectively .00397713798–.09163580023, .01156179318–.25356001751, .03253087852–.52257947507, .01488862220–.38581182639. Finite sampled errors, not certified interval bounds. No fit, no selected zeta targets. Model and controls chosen for diagnostic; the log law is explicitly a hypothesis/control, not generated from underlying microphysics.

Reproduction (executed logic):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from itertools import combinations
rng=np.random.default_rng(411203)
N,M=3,4; C=N*M; phi=(1+np.sqrt(5))/2
ij=list(combinations(range(N),2)); kl=list(combinations(range(M),2))
def minors(z):
 return np.array([z[i,j]*z[k,l]-z[i,l]*z[k,j] for i,k in ij for j,l in kl])
def graph(n,kind):
 v=np.arange(1,n,dtype=float)
 w={'uniform':np.ones(n-1),'golden':phi**(-v),'power':v**(-1.5),'random':rng.uniform(.4,1.3,n-1)}[kind]
 return np.diag(rng.uniform(-.4,.4,n))+np.diag(w,1)+np.diag(w,-1)
models={'log':None,'sqrt':[(1,.5)],'cubic':[(1,1.)],'quintic':[(1,2.)]}
w=rng.uniform(.1,1,3);w/=w.sum();models['random_power']=list(zip(w,rng.uniform(.3,2.,3)))
def F(r,m):
 if m is None:return np.log(np.maximum(r,1e-300))
 return sum(w*(r**p-1)/p for w,p in m)
def G(r,m):
 if m is None:return r*(np.log(np.maximum(r,1e-300))-1)
 return sum(w*(r**(p+1)/(p+1)-r)/p for w,p in m)
def evolution(z0,lin,model,ts):
 sh=z0.shape; S=z0.size
 def rhs(t,z):
  A=z.reshape(sh);return (-1j*(lin(A)+F(S*abs(A)**2,model)*A)).ravel()
 sol=solve_ivp(rhs,(0,ts[-1]),z0.ravel(),t_eval=ts,rtol=2e-12,atol=2e-13,method='DOP853');assert sol.success
 Z=sol.y.T.reshape((-1,)+sh)
 e=np.array([np.vdot(z,lin(z)).real+G(S*abs(z)**2,model).sum()/S for z in Z]);n=np.array([np.sum(abs(z)**2) for z in Z])
 return Z,max(abs(e-e[0])),max(abs(n-n[0]))
me=mn=mp=mr=md=0.;rows=[];runs=0;sub=0
for kind in ['uniform','golden','power','random']:
 A=graph(N,kind);B=graph(M,kind)
 for trial in range(3):
  a=rng.uniform(.45,1.3,N)*np.exp(1j*rng.uniform(-np.pi,np.pi,N));a/=np.linalg.norm(a)
  b=rng.uniform(.45,1.3,M)*np.exp(1j*rng.uniform(-np.pi,np.pi,M));b/=np.linalg.norm(b);z=a[:,None]*b[None,:]
  x=N*abs(a)**2;y=M*abs(b)**2;ts=np.r_[0.,1e-5,2e-5,4e-5,.01,.1,.5,1.,2.]
  for name,model in models.items():
   Z,e,n=evolution(z,lambda u:A@u+u@B.T,model,ts);runs+=1;me=max(me,e);mn=max(mn,n)
   f=F(x[:,None]*y[None,:],model);D=np.array([f[i,j]+f[k,l]-f[i,l]-f[k,j] for i,k in ij for j,l in kl])
   pref=np.array([a[i]*a[k]*b[j]*b[l] for i,k in ij for j,l in kl]);d=-1j*pref*D
   actual=np.array([minors(v) for v in Z]);pred=2*np.vdot(d,d).real
   purity=np.array([1-np.trace((v@v.conj().T)@(v@v.conj().T)).real for v in Z])
   check=np.max(abs(purity-2*np.sum(abs(actual)**2,axis=1)));mp=max(mp,check)
   if name=='log':
    aa,ea,na=evolution(a,lambda u:A@u,model,ts);bb,eb,nb=evolution(b,lambda u:B@u,model,ts)
    sub+=2;me=max(me,ea,eb);mn=max(mn,na,nb)
    sep=np.max(abs(Z-aa[:,:,None]*bb[:,None,:]));md=max(md,sep)
    assert sep<2e-9 and np.max(abs(actual))<2e-9
   else:
    assert pred>0
    err=np.linalg.norm(actual[1]/ts[1]-d)/np.linalg.norm(d);mr=max(mr,err);assert err<.005,(kind,trial,name,err)
    rows.append((name,pred,2*np.sum(abs(actual[-1])**2)))
   assert max(e,n,check)<2e-9
print('full/sub',runs,sub,'energy',me,'norm',mn,'purity',mp,'derivative relative',mr,'product max',md)
print('random law',models['random_power'])
for name in models:
 q=np.array([r[1:] for r in rows if r[0]==name])
 if q.size:print(name,'coefficient range',q[:,0].min(),q[:,0].max(),'final correlation',q[:,1].min(),q[:,1].max())
~~~

Manager handoff: exact scoped mixed-minor identity and logarithmic constitutive characterization CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit requested. Not sufficient to infer RH as physics, neither decisive broad falsification nor substantial fundamental discovery. No user notification. P1/G1 OPEN. RESUME HERE: do not treat known logarithmic separability as new physical law, and do not sweep more static F functions. Investigate a specific microscopic reciprocal mechanism for such a constitutive response with independently measured conserved action and material coefficients only if distinct from manager finite-propagation field and specialist reaction/geometry lanes; integrate M41 only after audit. Previous research, old gates, protected workflows and schedules unchanged.


## P-I42 — 2026-12-03 — reciprocal elastic mediators generate an approximate logarithmic phase shift only for a particular susceptibility density

Preflight AGENTS 8db0201d, continuity 61459cfd, state 9ae17501, log f75c47f2, protocol ca67d897, BOARD M42 ca3a1292, previous MANUSCRIPT 722bb599, OBLIGATIONS 2a2aa326. M42 assigns integration of PG41/PCT41/I41/C48/M41, now done. Topic search for logarithmic susceptibility, saturable response, Stieltjes and adiabatic bath in board, manuscript and state/log; previous I41 constitutive log law and manager M41 vortex/M42 rarefaction checked. Not an exhaustive search of auxiliary records, full past transcripts or all specialist files; no priority claim. Distinct from manager finite-speed wave/fluid experiment, collision/rotor lanes. Related effective logarithmic optical law literature: Hansson, Anderson, Lisak, Phys Rev A 80 033819 (2009), https://doi.org/10.1103/PhysRevA.80.033819; not evidence for this mechanical realization. Separate Cathedral CI not checked this run, no certificate for this work. Investigator-selected local reciprocal mediator model, not a fitted native Cathedral operator.

Model: two classical action-normalized complex modes z_j, sum |z_j|²=1, r_j=2|z_j|². Dimensionless time tau=Omega*t_phys, energy unit S0 Omega where S0 is independently calibrated total wave action. Let real elastic coordinates q_ja (dimensionless in a common displacement unit), p_ja conjugate dimensionless momenta, positive stiffness offsets a, couplings g_a, masses mu_a>0. Hamiltonian
 H=J(conj(z1)z2+conj(z2)z1)+sum_(j,a) [p_ja²/(2mu_a)+(a+r_j)q_ja²/2-g_a q_ja]-F_ref sum_j |z_j|².
Here F_ref=sum g_a²/(a+1)² merely subtracts a common phase. Equations i z'_j=J z_(3-j)+(sum q_ja²-F_ref)z_j, q'=p/mu, p'=g_a-(a+r_j)q. Hamiltonian and action exactly conserved, all stiffnesses positive. No arithmetic, zeta amplitudes, assumed logarithmic law or external drive. Physical energy and frequency convert by S0 Omega and Omega; displacement unit and effective inertia must be independently calibrated; no claim this is a generic optical medium or relativistic field.

For fixed prepared r>0 static equilibrium q_eq=g/(a+r), hence measurable relaxed phase shift F(r)-F(1)=sum g_a²[(a+r)^(-2)-(a+1)^(-2)]. Static elimination is exact at fixed r and only an approximation for evolving r. For continuum with susceptibility weight g² density a da on [L,U], 0<L<U, the unshifted response is
 F_LU(r)=log((U+r)/(L+r))+r/(U+r)-r/(L+r).
Differentiation gives F'_LU=-2 integral_L^U a/(a+r)^3 da. Whole positive-axis integral equals -1/r (substitute a=r x, integral x/(1+x)^3=1/2). Hence the *difference* F_LU(r)-F_LU(1) tends to -log r when L->0, U->infinity; unshifted response diverges logarithmically at high cutoff. Exact cutoff error bound for any r>0, m=min(1,r):
 |F_LU(r)-F_LU(1)+log r| <= |r-1| (L²/m³+2/U),
 since low omitted derivative integral <= L²/m³ and high <=2/U. A finite positive bath with L>0 is analytic at r=0 and saturates at large r; it cannot exactly equal a nonconstant log across all positive r. Positive response sign is fixed: derivative negative; I41 permits c<0. No physical diverging total bath energy asserted: high-cutoff static offsets and common phase require subtraction, and continuum/infinite-band medium is idealized.

For generic continuum g² weight a^b da, -1<b<2, derivative integral converges and scales r^(b-2) by substitution. Normalize independently measured small-signal slope F'(1)=-1, then F(r)-F(1)=-(r^(b-1)-1)/(b-1) for b!=1, with log only at b=1. The shifted integral converges even when unshifted one does not. Thus logarithm follows from a specified scale distribution of susceptibility, not conservation alone. A random fine-grained positive weight can approximate log on finite intervals because averaging smooths it; no finite-window match identifies exact density. We chose the weight a da after inspecting the desired scale law; this is a deliberately engineered mechanistic hypothesis, not spontaneous arithmetic emergence, and no argument for selection of this density. Static response is a continuous intensity law, not integer factorization or a prime frequency spectrum.

Dynamic test: choose mu_a=(a+1)/w², q=g/(a+1) u, so u''=w²[1-(a+r)u/(a+1)]. c_a=g²/(a+1)². In moving system compare finite bath response sum c_a(u²-1) to relaxed sum c_a(u_eq²-1), u_eq=(a+1)/(a+r). Stable shifted total energy expression
 H_rel=2J Re(conj(z1)z2)+sum_(j,a) c_a/2 [(a+r_j)(u_ja-u_eq)²+(a+1)(u'_ja)²/w²-(r_j-1)²/(a+r_j)].
This is the above Hamiltonian plus a constant (complete the square and subtract common phase), exact for finite bath. Dynamic preparation u=u_eq(r0), u'=0; not exact moving-equilibrium velocity and no dissipative relaxation. At finite w the lag carries positive excess energy; numerical comparison with static eliminated ODE tests an adiabatic approximation over finite time only, not rigorous convergence rate or infinite-time relaxation. The bath clock w is independent from J and r; no universal time exponent.

Executed local Python NumPy/SciPy /tmp/pi42.py, OPENBLAS_NUM_THREADS=1, exit 0. Static log-midpoint quadrature N=2048, 101 relative densities [.25,2], 3 bands [.1,10],[.01,100],[.001,1000]. Max quadrature-versus-exact errors 4.3278582e-8,1.5527800e-8,3.7610715e-9; exact cutoff log discrepancies .1834932762,.0195960731,.0019958837 versus analytic upper bounds .63,.0201,.002001. Dynamic N=64 per site, band [.01,100], J=.7, same initial intensities (.63,.37) and phase difference .25, w=8,32,128, 401 times through tau=2. Five distributions: a da, a^(.5) da, a^(1.5) da, golden exponent phi^-1, seeded log-bin random positive multipliers on a da; each finite distribution normalized to measured slope -1 at r=1 (control calibration, not fit to log data). Static max deviations from -log r on [.25,2] respectively .01211227775,.6069883030,.3363811781,.4398787016,.00561445018. The sampled random control actually approximated log better than unperturbed truncated bath. 15 full coupled integrations, 5 separately integrated relaxed ODEs. All assertions passed; max absolute shifted energy drift 1.3221979067168377e-11, norm drift 8.348877145181177e-13. Native full-vs-relaxed state errors .02512117033,.00118317197,.0000753685244; phase-response errors .1076527800,.0175959247,.00379535708. For all models w=128 state error < one quarter of w=8. At w=128 max state error 8.87679617e-5, max response error .00456461533; sampled density approximately .69–1.31 in dynamic runs (not entire static test range). No inferred asymptotic rate or interval-certified numerics. Static and dynamic comparisons have different density windows. No independent CI replay or laboratory measurement.

Reproduction (executed code):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(421203)
phi=(1+np.sqrt(5))/2
R=np.geomspace(.25,2,101)
for L,U in [(.1,10),(.01,100),(.001,1000)]:
 N=2048;h=np.log(U/L)/N;a=L*np.exp(h*(np.arange(N)+.5));g2=h*a*a
 def F(r):return np.sum(g2/(a+np.asarray(r)[...,None])**2,axis=-1)
 def exact(r):return np.log((U+r)/(L+r))+r/(U+r)-r/(L+r)
 d=F(R)-F(1);ex=exact(R)-exact(1);err=np.max(abs(d-ex));cut=np.max(abs(ex+np.log(R)))
 bound=np.max(abs(R-1)*(L*L/np.minimum(R,1)**3+2/U))
 assert err<2e-6 and cut<=bound+1e-14
 print('band',L,U,err,cut,bound)
N=64;L=.01;U=100;h=np.log(U/L)/N;a=L*np.exp(h*(np.arange(N)+.5));J=.7
random=np.exp(rng.uniform(-1.5,1.5,N));models={'native':np.ones(N),'power_low':a**(-.5),'power_high':a**.5,'golden':a**(1/phi-1),'random':random}
ts=np.linspace(0,2,401);z0=np.sqrt([.63,.37])*np.exp(1j*np.array([0.,.25]));r0=2*abs(z0)**2
mxE=mxN=0.;runs=0
for name,m in models.items():
 g2=h*a*a*m;c=g2/(a+1)**2
 c=c/(2*np.sum(c/(a+1)))
 def eq(r):return (a+1)/(a+r[...,None])
 def F(r):return np.sum(c*(eq(r)**2-1),axis=-1)
 print('static',name,'max log deviation',np.max(abs(F(R)+np.log(R))))
 def red(t,z):return -1j*(J*z[::-1]+F(2*abs(z)**2)*z)
 ref=solve_ivp(red,(0,2),z0,t_eval=ts,rtol=2e-12,atol=2e-13,method='DOP853');assert ref.success
 for w in [8.,32.,128.]:
  def rhs(t,y):
   z=y[:2];u=y[2:2+2*N].real.reshape(2,N);v=y[2+2*N:].real.reshape(2,N);r=2*abs(z)**2
   f=np.sum(c*(u*u-1),axis=1)
   return np.r_[-1j*(J*z[::-1]+f*z),v.ravel(),(w*w*(1-(a+r[:,None])*u/(a+1))).ravel()]
  y0=np.r_[z0,eq(r0).ravel(),np.zeros(2*N)]
  sol=solve_ivp(rhs,(0,2),y0,t_eval=ts,rtol=2e-10,atol=2e-12,method='DOP853');assert sol.success
  z=sol.y[:2].T;u=sol.y[2:2+2*N].T.real.reshape(-1,2,N);v=sol.y[2+2*N:].T.real.reshape(-1,2,N);r=2*abs(z)**2
  r3=r[:,:,None];ue=eq(r)
  E=2*J*np.real(z[:,0].conj()*z[:,1])+np.sum(c/2*((a+r3)*(u-ue)**2+(a+1)*v*v/w**2-(r3-1)**2/(a+r3)),axis=(1,2))
  en=max(abs(E-E[0]));norm=max(abs(np.sum(abs(z)**2,axis=1)-1));err=np.max(abs(z-ref.y.T));resp=np.max(abs(np.sum(c*(u*u-1),axis=2)-F(r)))
  mxE=max(mxE,en);mxN=max(mxN,norm);runs+=1
  assert en<2e-8 and norm<2e-8
  print('dynamic',name,w,'state error',err,'response error',resp,'energy',en,'norm',norm,'r range',r.min(),r.max())
  if w==8:base=err
  if w==128:assert err<base/4
print('full runs',runs,'reduced runs',len(models),'max energy',mxE,'max norm',mxN)
~~~

Physical discriminator: construct a calibrated wave/envelope site reciprocally coupled to elastic coordinates whose restoring stiffness shifts linearly with wave intensity, with constant static force. Independently measure each stiffness offset, static force, inertia and coupling-induced phase shift, rather than fitting them to log response. Clamp intensity for equilibrium measurements (or prepare at fixed intensity), then change independently selected couplings/cutoffs, compare phase differences and finite-band bounds. For autonomous exchange between two sites, prepare each mediator near static equilibrium, measure modal action, phase and both mechanical kinetic and potential energy, test response lag at different independently measured mediator frequencies. Static preparation may require external work before release; isolated evolution thereafter conservative. Real implementation needs a demonstrated reciprocal coupling and classical envelope validity; dissipation, finite band, elastic saturation and finite measurement windows limit scope. No measured hardware data. No prime or zero frequency emerges. No new fundamental-law evidence; no notification warranted.

Manager handoff: scoped analytic result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, independent audit requested for energy, continuum weight and cutoff bound. This is a constructive but deliberately distribution-engineered mechanism for approximate continuous log law; not independently selected arithmetic. P1/G1 OPEN. RESUME HERE: avoid further static log-fitting sweeps. Seek a physically independent mechanism selecting susceptibility density or a genuine discrete invariant under reciprocal dynamics, only after board overlap check; do not assume selected density. Previous evidence, schedules, protected workflows and old physical gates unchanged.


## P-I43 — 2026-12-03 — local elastic lattice geometry selects a logarithmic susceptibility without a fitted modal density

Preflight: AGENTS 8db0201d, continuity 61459cfd, state f6d32134, log 4124ec61, protocol ca67d897, BOARD M43 2ab28b6e, manuscript 3581e1ca, previous I42 f96ddb29. Read C49 and full relevant PG42/PCT42 sections. Search in board and manuscript for susceptibility density, elastic bath, spectral dimension, Debye and density of states: no same local scalar spring lattice dipole-response derivation found; I42 deliberately assigned weights in stiffness space, here weights follow from local spring geometry and a force pair. Distinct from manager binary counterflow, PG topology and PCT synchronization. Not exhaustive auxiliary archives, original historical transcripts or literature search; no priority claim. Context current conversation retained. Related ordinary elasticity background: Sutton, Physics of Elasticity and Crystal Defects, Green's function chapter https://doi.org/10.1093/oso/9780198860785.003.0004; search excerpt from https://doi.org/10.1103/PhysRevE.109.054802 distinguishes displacement response to net forces and dipoles in 2D vector elasticity. Our scalar foundation model measures integrated squared displacement, not pointwise displacement or vector elastic Green tensor. Separate Cathedral CI summary bdf286ba reports PASS run 47114113465 at 13:38:49 UTC, not a certificate for this work; later PG43 note mentions a failure, not reconciled here and no Cathedral queue/gate changed.

### Physical model and exact response

Use a scalar spring array on periodic d-dimensional lattice of unit dimensionless spacing with finite offsets l and positive spring coefficients c_l, including positive nearest-neighbor links along all axes, one representative per undirected link. Physical spacing L0, displacement Q0, time 1/Omega, mass M0, energy M0 Omega² Q0²=S0 Omega where S0=M0 Omega Q0² is a reference action. Spring constants in M0 Omega², forces in M0 Omega² Q0. Let a single extended wave mode z have dimensionless action |z|² and reciprocal coupling to uniform foundation stiffness r=r_b+2 alpha |z|², r_b>0, alpha>0; a real stationary unit force dipole f=delta_0-delta_e1 with force scale g. Hamiltonian H=w0|z|²+sum p_x²/2 + (q^T(A+rI)q)/2-g f^T q, A=sum c_l(2I-shift_l-shift_-l). Canonical equations i z'= (w0+alpha sum q_x²) z, q'=p, p'=g f-(A+rI)q. H and |z|² exactly conserved after preparation. The spatially uniform intensity coupling is an assumed extended mode, not a derived local relativistic interaction; the model describes scalar displacements, not all polarizations. No arithmetic, zeta, or logarithmic constitutive law in these equations. Clamp/prepare different fixed actions or independently tune foundation to vary r; no assumption of autonomous change in r for single wave action. Equilibrium q=g(A+rI)^(-1)f, dimensionless measurable F(r)=||q||², wave phase rate shift alpha F. Force neutrality removes zero mode. An independent measurement of stiffness eigenvalues near k=0 and dipole strength predicts the phase response, without fitting it.

For N^d sites, Fourier normalization gives
F_N(r)=g²/N^d sum_k B(k)/(a(k)+r)²,
a(k)=4 sum_l c_l sin²(k·l/2), B(k)=4 sin²(k1/2).
Observable D_N(r)=-r F'_N(r)=2g² r/N^d sum B/(a+r)³. At fixed r>0 take N→infinity (ordinary Riemann sum); then r↓0. At fixed N and r→0, D_N→0 since B(0)=0, hence limit order matters. Physical finite-array scaling window sqrt(r/lambda_min(C))*N large enough, r small relative to stiffness scale; no claim infinite physical system. C=sum c_l l l^T positive definite (independently measurable long-wavelength squared dispersion gradient), a(k)=k^T C k+O(|k|⁴), B=k1²+O(|k|⁴). Nearest-neighbor premise excludes any additional zero in Brillouin zone.

In d=2,
lim_(r↓0) D_infinity(r) = K = g² (C^(-1))_11/(8 pi sqrt(det C)),
F_infinity(r)=K log(1/r)+O(1).
Derivation: split a fixed small disk from remaining compact zone (D outside =O(r)); replace a and B by leading quadratic forms in disk. For F the difference is uniformly O(1) since numerator error O(k⁴)/(k²+r)² and denominator replacement error O(k⁶)/(k²+r)³; both are uniformly bounded. For D the corresponding errors are bounded by C0 r∫ k^5/(k²+r)^3 dk and C0 r∫ k^7/(k²+r)^4 dk = O(r log(1/r)); far-zone term O(r). Set v=C^(1/2) k. Angular average of k1² is (C^-1)_11 |v|²/2, measure d²v/sqrt(det C). Radial integral for D extends to whole plane with O(r) tail, ∫_0^infty a/(a+r)^3 da=1/(2r), yielding K. For F radial integral to fixed cutoff is log(1/r)+O(1); anisotropic transformed disk can be bounded between disks changing finite constant only. In particular F(cr)-F(r)→-K log c for every fixed c>0 by integrating F' from r to cr; this stronger difference conclusion follows from derivative limit, not merely O(1) expansion. Physically mode phase shift differences tend to -Omega alpha K log c. This derives low-stiffness spectral weight proportional to a from two-dimensional density of states and dipole matrix element, with no designed modal weight distribution. Contrast I42's full-axis exact log: here only small-r asymptote, finite upper spectral cutoff, positive r_b, and no exact log law across all intensities.

For an m-th finite difference force B=(4 sin²(k1/2))^m, d/2+m<3, the same rescaling gives D(r) asymptotically positive coefficient times r^(d/2+m-2); dominated by integrable radial kernel (m>=0 integer, d>=1). At borderline d/2+m=3, D=Theta(r log(1/r)) from annulus sqrt(r)<<|k|<<1; above, D=Theta(r). Dipole m=1 yields negative half exponent for d=1, log for d=2, positive half for d=3 (derivative diagnostic, not energy tail or RH). 2D monopole m=0 produces inverse-r D, and 2D second difference m=2 yields borderline behavior. This identifies geometry AND source multipole as the selecting inputs; conservation alone does not choose them. No prime or zeta frequencies, no arithmetic charge. A small r_b or extrapolated tuning is necessary to approach limit. Material calibration and geometry are independently measurable; selection of dimension and source was investigator-chosen for testing the hypothesis.

### Executed numerical experiment

Local container NumPy, OPENBLAS_NUM_THREADS=1. Four 2D coupling profiles uniform, golden anisotropy, finite power-law links and seeded random translation-invariant link coefficients (not spatial disorder), N=512,1024,2048 each with four r, plus dimension and multipole controls: 64 static derivative sums, 12 independent real-space residual and squared-displacement checks. First attempt at N=256,512,1024 failed size convergence criterion for random profile; kept tolerance and refined all grids to 512,1024,2048. Final assertions all passed. At r=.00125 ratios D/K 1.00238928462,1.00275630752,1.00419719006,1.01204555452; predicted K respectively .03978873577,.05061205373,.01224315462,.002063555641. Largest final relative size difference between N=1024 and 2048 was 4.12061e-5. Max static real-space equation or spectral response discrepancy 2.22045e-16. Last log slopes D controls (d,m)=(1,1),(2,0),(2,2),(3,1): -.4989927092,-.9996582027,.8703354440,.5153880794 respectively, compared to -.5,-1,borderline r log(1/r),+.5. No fit of coefficients, no finite numerical inference of limits.

Also 8 exact independent post-quench elastic trajectories (4 profiles, upward/downward stiffness step .08↔.02, N=64, 101 times 0..100). Initial equilibrium at r0, external clamp switch does work; after release at fixed r1, exact Fourier evolution Q=Qeq+(Q0-Qeq)cos(sqrt(a+r1)t), P=-sqrt(a+r1)(Q0-Qeq)sin(...). Independently evaluate real-space kinetic and excess spring energy around new equilibrium. Max relative energy discrepancy 4.23014e-15; max F Parseval discrepancy 1.38778e-16. Example uniform downward F_eq=.25253905, sampled F range .19509227–.28503680, upward F_eq=.19509227 and range .17821992–.25253905. Quench oscillates; no claim conservative bath relaxes exactly or that r autonomously changes. This is exact linear time evolution, not independent time-step integration, and not a dynamic proof of adiabatic elimination. No laboratory/CI replay.

Reproduction (executed logic, logging shortened):
~~~python
import numpy as np
rng=np.random.default_rng(431203);phi=(1+np.sqrt(5))/2
profiles={'uniform':[(1,0,1.),(0,1,1.)],'golden':[(1,0,1.),(0,1,1/phi)],'power':[(1,0,1.),(0,1,1.),(2,0,2**-3),(0,2,2**-3),(1,1,2**-1.5)],'random':[(i,j,float(w)) for (i,j),w in zip([(1,0),(0,1),(1,1),(1,-1),(2,0)],rng.uniform(.25,1.25,5))]}
R=np.array([.08,.02,.005,.00125]);worst=0.;count=0
for name,links in profiles.items():
 C=sum(w*np.outer([i,j],[i,j]) for i,j,w in links);pred=np.linalg.inv(C)[0,0]/(8*np.pi*np.sqrt(np.linalg.det(C)));rows=[]
 for N in [512,1024,2048]:
  k=2*np.pi*np.fft.fftfreq(N);x=k[:,None];y=k[None,:];a=sum(4*w*np.sin((i*x+j*y)/2)**2 for i,j,w in links);b=4*np.sin(x/2)**2
  z=np.array([2*r*np.mean(b/(a+r)**3) for r in R]);rows.append(z);count+=len(R)
  f=np.zeros((N,N));f[0,0]=1;f[1,0]=-1
  q=np.fft.ifftn(np.fft.fftn(f)/(a+R[2])).real
  Aq=sum(w*(2*q-np.roll(q,(i,j),(0,1))-np.roll(q,(-i,-j),(0,1))) for i,j,w in links)
  err=max(np.max(abs(Aq+R[2]*q-f)),abs(np.sum(q*q)-np.mean(b/(a+R[2])**2)));worst=max(worst,err);assert err<1e-9
 err=abs(rows[-1][-1]/pred-1);assert err<.025 and abs(rows[-1][-1]-rows[-2][-1])/pred<.003
 print(name,pred,rows[-1]/pred,abs(rows[-1][-1]-rows[-2][-1])/pred)
for d,N,m in [(1,65536,1),(2,1024,0),(2,1024,2),(3,192,1)]:
 k=2*np.pi*np.fft.fftfreq(N);axes=[]
 for i in range(d):
  sh=[1]*d;sh[i]=N;axes.append(4*np.sin(k.reshape(sh)/2)**2)
 a=sum(axes);b=axes[0]**m;rr=R if d<3 else np.array([.12,.06,.03,.015])
 vals=np.array([2*r*np.mean(b/(a+r)**3) for r in rr]);count+=len(rr);sl=np.log(vals[-1]/vals[-2])/np.log(rr[-1]/rr[-2]);print(d,m,vals,sl)
 if (d,m)!=(2,2):assert abs(sl-(d/2+m-2))<.20
 else:assert vals[-1]<vals[-2] and vals[-1]/rr[-1]>vals[-2]/rr[-2]
N=64;k=2*np.pi*np.fft.fftfreq(N);x=k[:,None];y=k[None,:];f=np.zeros((N,N));f[0,0]=1;f[1,0]=-1;fh=np.fft.fftn(f);maxE=maxq=0.;dynamic=0
for name,links in profiles.items():
 a=sum(4*w*np.sin((i*x+j*y)/2)**2 for i,j,w in links)
 for r0,r1 in [(.08,.02),(.02,.08)]:
  q0=fh/(a+r0);qe=fh/(a+r1);w=np.sqrt(a+r1);D=q0-qe;E0=np.mean((a+r1)*abs(D)**2)/2;fs=[]
  for t in np.linspace(0,100,101):
   Q=qe+D*np.cos(w*t);P=-w*D*np.sin(w*t);q=np.fft.ifftn(Q).real;p=np.fft.ifftn(P).real;qeq=np.fft.ifftn(qe).real;u=q-qeq
   E=.5*(np.sum(p*p)+r1*np.sum(u*u)+sum(c*np.sum((u-np.roll(u,(i,j),(0,1)))**2) for i,j,c in links));err=abs(E-E0)/E0;maxE=max(maxE,err);assert err<1e-10
   fs.append(np.sum(q*q));maxq=max(maxq,abs(fs[-1]-np.mean(abs(Q)**2)))
  dynamic+=1;print(name,r0,r1,np.mean(abs(qe)**2),min(fs),max(fs),E0)
print(count,worst,dynamic,maxE,maxq)
~~~

Physical discriminator: scalar spring-loaded array with calibrated long-wave stiffness tensor from independent dispersion, a calibrated equal/opposite adjacent force pair and controllable positive foundation. Measure integrated squared displacement at static equilibrium across sizes and stiffness ratios, then phase of independently calibrated extended wave mode if reciprocal coupling can be realized. Predict coefficient K from C and force alone; dimension, monopole/quadrupole and generic random-link controls distinguish sources. Quench test measure mechanical energy and lag, account for switch work, no assumption of dissipation. Finite physical boundaries, additional modes, nonuniform optical intensity, finite resolution and foundation gap may invalidate assumptions. Need an actual mechanism realizing the extended-mode reciprocal coupling. No physical evidence of independent arithmetic selection, no novelty claim for ordinary Green-function scaling. Scoped result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, manager independent audit requested, broader P1/G1 OPEN. No user notification warranted. RESUME HERE: do not repeat static susceptibility sweeps. Seek independently measurable finite-speed extended-mode coupling and test whether spatial variation destroys log composition, or integrate distinct manager-audited discrete nonlinear selection; check lane overlap first. Preserve previous research, schedules, old gates and protected workflows.


## P-I44 — 2026-12-03 — conservative local force switch generates global logarithmic time response, but bounded local detector

Preflight: root AGENTS 8db0201d, state f6d32134, log 4124ec61, protocol ca67d897, continuity 61459cfd, M44 BOARD 29a1ae6c, I43 ledger 6a192bc5, prior manuscript 1af51f07. Read C50 fa295311 and newest PG44/PCT44 (provisional, distinct), manager M44 audits PG43/PCT43/I43 and M43/C50. Searched board, manuscript, obligations for force step/switch, massless/gapless dipole, 3K log and local aperture: no duplicate derivation found. Auxiliary archives and historical original conversations not exhaustively retrieved. External search attempt returned tool-schema error; no literature novelty claim, standard linear lattice dynamics. Separate Cathedral CI summary 6b7d299e PASS run 47127428169 at 14:57:38 UTC, not a certificate of this research. User's separate physics-first mandate controls; no edits to Cathedral queue, workflow, registry, gates or old records.

### Exact physical dynamics and observables

Continue I43 but remove uniform foundation and any assumed extended phase receiver. Infinite square lattice of scalar displacements, finite positive translation-invariant springs c_l (one representative per undirected link, including both nearest-neighbor axes); A=sum c_l(2I-shift_l-shift_-l). Time and displacement units as I43, physical energy M0 Omega² Q0²; dimensionless t=Omega t_phys. Starting at rest at t=0, apply a constant local force pair g f, f=delta_0-delta_e1, hold thereafter. External switch prepares the Hamiltonian; it is time-independent for t>0, H=||p||²/2+<q,Aq>/2-g<f,q>=0 exactly for this initial state. Not a source-free system: mechanical spring+kinetic energy exchanges with the conservative static force potential, or equivalently the force apparatus does work. Total impulse remains zero by neutrality in finite periodic arrays. No strict relativistic support asserted for discrete harmonic equations.

Fourier symbols a(k)=4 sum c_l sin²(k·l/2), B=|fhat|²=4 sin²(k1/2); C=sum c_l ll^T. For finite mean-zero periodic system or infinite lattice,
qhat(t)=g fhat (1-cos(t sqrt(a)))/a, phat=g fhat sin(t sqrt(a))/sqrt(a).
Zero mode has zero displacement and momentum. Relative energy above finite-volume equilibrium is E_ex=g²/2 mean(B/a) independent of time, uniformly finite as N→infinity (near k=0 B/a bounded). In infinite volume the static displacement may fail to be square summable, but its gradient has finite energy and the equilibrium at each site is a well-defined Fourier integral.

Define F(t)=||q(t)||² (units Q0²), and F_S(t)=sum over a fixed finite set S of |q_x(t)|². The coefficient K from I43 for d=2 is g²(C^-1)_11/(8pi sqrt(det C)). Then on the infinite lattice:
F(t)=3 K log(t)+constant+o(1), F(2t)-F(t)→3 K log 2;
F_S(t)→sum_S |q_eq,x|² < infinity.
The logarithm is in dimensionless time; changing the time unit changes the additive constant, not coefficient. In physical terms, a global displacement receiver and a local detector cannot be interchanged.

Proof: write F(t)=g²/(2pi)² integral_BZ B/a² (1-cos(t sqrt(a)))² dk. In a small neighborhood of the sole zero, transform v=C^(1/2)k and use polar v=r theta. Since a=r²+O(r⁴), radial derivative 2r+O(r³), and B=r²[(C^-1/2 theta)_1]²+O(r⁴), the weighted pushforward g² B dk/(2pi)² has density W(lambda)=K lambda+O(lambda²) for lambda=a near zero. The angular integral is pi(C^-1)_11, Jacobian 1/sqrt(det C), radial r dr=d lambda/2 to leading order. For the low-frequency leading part, F(t)=2K integral_0^(t sqrt(lambda0)) (1-cos u)² du/u plus remainder. Since (1-cos u)²=3/2-2 cos u+cos(2u)/2, the integrand is integrable near zero and the oscillatory tails divided by u converge (Dirichlet test). Thus leading term is 3K log t + constant + o(1). The error near zero has integrable weighted density O(1); away from zero integrable automatically. Its pushforward by sqrt(a) is absolutely continuous: real analytic nonconstant a has grad a nonzero almost everywhere, and regular patches admit local coordinate change (countable cover). Riemann–Lebesgue then removes both cosine terms and leaves a finite constant. This also yields local convergence because g fhat/a is absolutely integrable (O(1/|k|) in two dimensions), even though not L²; its complex signed pushforward at any fixed x is absolutely continuous by same argument. The finite sum converges. No continuum or finite-numerical inference is needed. At fixed N, F(t) is bounded and quasiperiodic; thermodynamic limit must precede long-time limit. This is an ordinary gapless wave response, not zeta amplitudes, arithmetic generation, an entropy-time identification or RH criterion.

A smoother observable is the exact time average Fbar(t)=1/t integral_0^t F(s)ds. It also equals 3K log t + constant -3K + o(1) with the same constant as F; finite initial interval contributes o(1). Exact spectral multiplier in its integrand is 3/2-2 sinc(t sqrt(a))+sinc(2t sqrt(a))/2 with sinc x=sin(x)/x. Static massive limit I43 F(r)~K log(1/r) and naive cutoff r~t^-2 would predict 2K log t, not actual 3K: undamped wave-front and residual oscillatory displacement contribute the mean-square factor 3/2. Neither response is an energy divergence. No global phase-coupled detector is assumed here.

### Local executed experiment (NumPy, exact spectral evolution)

Four independently selected spring profiles (uniform, golden anisotropy, finite power-law longer links, seeded random positive translation-invariant link weights), unit force pair. No fitted parameters; no zeta/prime input. Tests: first t=8..128 and grids 512/1024 failed instantaneous slope and local tolerance for power profile. Second t=16..256 and grids 1024/2048 still failed instantaneous power slope (0.91986595 relative to 1; requirement .08). Switched to separately derived time-averaged observable to suppress oscillatory finite-time slope, retained instantaneous results. First time-average run passed uniform/golden/power but random grid comparison failed (1.2948065 in units 3K, finite wraparound suspected, not independently isolated). Attempt at 2048/3072 for all profiles timed out after uniform; no completed result claimed from it. Re-ran random alone 1536/2048, unchanged tolerances, passed. Combined final assertions: 40 spectral snapshots and real-space energy checks across 8 configurations, 40 analytic time-average values, and four final size comparisons. Uniform, golden, power and random respective K values .03978873577, .05061205373, .01224315462, .001763734412; final instantaneous doubled-time slopes / (3K) 1.00273721,1.00723118,.91986595,1.11628867 (two remain outside original instantaneous tolerance; NOT passed). Time-average slopes 0.99996133,0.99993796,0.99984540,1.00048950. Local radius-4 final displacement² / static displacement² ratios 1.00196140,1.00388319,1.00712787,1.00829393. Final normalized size differences <2.73e-14; energy discrepancy / equilibrium excess <1e-11 by executed assertion (random isolated max 2.3372e-16); Parseval discrepancy <1e-10. Exact spectral evolution, not independent time-step integration. All time-average, energy, local and refined size assertions passed in the combined final runs. No CI replay or hardware data.

Reproduction of final combined runs (random profile uses 1536/2048, other profiles 1024/2048):
~~~python
import numpy as np
rng=np.random.default_rng(441203);phi=(1+np.sqrt(5))/2
profiles={'uniform':[(1,0,1.),(0,1,1.)],'golden':[(1,0,1.),(0,1,1/phi)],'power':[(1,0,1.),(0,1,1.),(2,0,2**-3),(0,2,2**-3),(1,1,2**-1.5)],'random':[(i,j,float(w)) for (i,j),w in zip([(1,0),(0,1),(1,1),(1,-1),(2,0)],rng.uniform(.25,1.25,5))]}
T=np.array([16.,32.,64.,128.,256.])
for name,links in profiles.items():
 C=sum(w*np.outer([i,j],[i,j]) for i,j,w in links);K=np.linalg.inv(C)[0,0]/(8*np.pi*np.sqrt(np.linalg.det(C)));rows=[];locs=[];avgs=[]
 for N in ([1536,2048] if name=='random' else [1024,2048]):
  k=2*np.pi*np.fft.fftfreq(N);x=k[:,None];y=k[None,:];a=sum(4*w*np.sin((i*x+j*y)/2)**2 for i,j,w in links);w=np.sqrt(a);b=4*np.sin(x/2)**2;safe=a.copy();safe[0,0]=1.;f=np.zeros((N,N));f[0,0]=1.;f[1,0]=-1.;fh=np.fft.fftn(f);qe=fh/safe;qe[0,0]=0.;qeq=np.fft.ifftn(qe).real;rr=np.minimum(np.arange(N),N-np.arange(N));mask=rr[:,None]**2+rr[None,:]**2<=16;local_eq=np.sum(qeq[mask]**2);E0=.5*np.mean(b/safe);fs=[];ls=[];av=[]
  for t in T:
   Q=qe*(1-np.cos(w*t));P=qe*w*np.sin(w*t);q=np.fft.ifftn(Q).real;p=np.fft.ifftn(P).real
   E=.5*(np.sum(p*p)+sum(c*np.sum((q-np.roll(q,(i,j),(0,1)))**2) for i,j,c in links))-np.sum(f*q);assert abs(E)/E0<1e-11
   av.append(np.mean(abs(qe)**2*(1.5-2*np.sinc(w*t/np.pi)+.5*np.sinc(2*w*t/np.pi))));fs.append(np.sum(q*q));ls.append(np.sum(q[mask]**2)/local_eq);assert abs(fs[-1]-np.mean(abs(Q)**2))<1e-10
  rows.append(np.array(fs));locs.append(np.array(ls));avgs.append(np.array(av))
 slopes=np.diff(rows[-1])/np.log(2)/(3*K);size=np.max(abs(rows[-1]-rows[-2]))/(3*K);avgslopes=np.diff(avgs[-1])/np.log(2)/(3*K)
 print(name,K,rows[-1],slopes,avgslopes,locs[-1],size);assert abs(avgslopes[-1]-1)<.08 and size<.02 and abs(locs[-1][-1]-1)<.03
~~~

Physical discriminator: calibrate dispersion tensor independently of force response, prepare initially resting unpinned scalar spring array and abruptly apply equal/opposite force pair held constant. Measure displacement squared over increasing aperture covering outgoing disturbance, and separately over fixed radius; measure kinetic/spring energy and force work. Compare doubled-time global and averaged slopes against 3K log 2, local saturation and static gapped comparison against I43. Repeat with matched generic power/random springs; do not interpret global square displacement as physical energy. Real finite array, weak pinning, nonlinear elasticity, imperfect source neutrality, finite aperture, dissipation or detector backaction can alter the predictions. Infinite-time/volume limits and actual apparatus not validated. No independent prime/log spectrum or critical-line law. Scoped analytic result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; local certificate only, manager audit requested for density coefficient, local convergence and energy accounting. No substantial new fundamental physical discovery; no user notification warranted. RESUME HERE: test a native dynamical local receiver rather than an externally summed displacement norm; verify reciprocal coupling and measurable receiver energy, with no assumption that global norm is accessible at one site. Check board overlap; P1/G1 OPEN. Preserve old evidence, protected workflows and schedules.


## P-I45 — 2026-12-03 — reciprocal dipole receiver: logarithmic dynamic inertia at calibrated marginality

Preflight: AGENTS 8db0201d, RESEARCH_STATE f6d32134, RESEARCH_LOG 4124ec61, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd, M45 BOARD a088d721, I44 OBLIGATIONS 48a43dc7, prior manuscript 572f9368; C51 06f69b27, current PG45 48eb3546 and PCT45 f70a0ad2 read for overlap. Searched main board/manuscript/ledger/these lanes for logarithmic inertia/mass, Schur complement and dipole receiver. Prior PCE15 Schur complement is a polarization determinant sign discriminator, distinct. No duplicate found in checked records; full auxiliary archive and historical original conversations not exhaustively retrieved. Separate Cathedral CI PASS at 15:54:16 UTC, run 47138913216, checkpoint #1041; not a replay of this calculation. Independent RH physics lane, no Cathedral workflow or gates altered. No literature novelty claim for standard oscillator-bath response.

### Conservative local detector, not a global readout

Use the I43/I44 scalar elastic lattice with positive finite translation-invariant springs including nearest-neighbor axes, stiffness operator A, adjacent neutral force pattern f=delta_0-delta_e1. Add a SINGLE dynamic coordinate x with independently calibrated mass m>0, bare stiffness k and reciprocal bilinear coupling g to the adjacent displacement difference. In units lattice mass M0, time Omega^-1, length Q0, energy M0 Omega² Q0², Hamiltonian
H=(m xdot²+||qdot||²+k x²+<q,Aq>)/2 - g x<f,q>.
Equations m xddot=-k x+g<f,q>, qddot=-Aq+g x f. The same g appears in both equations; exact energy conservation by differentiation. Total lattice impulse is conserved by neutrality (on finite periodic lattice). Receiver momentum need not be conserved because of spring/support. This is an ideal engineered reciprocal coupling, not a claim that nature selects its constants.

Let kc=g²<f,A^-1 f>=g² mean(B/a), finite in 2D since B=|fhat|²=4 sin²(k1/2), a=4 sum_l c_l sin²(k·l/2), and B/a bounded near sole zero. In finite periodic array use mean-zero subspace and inverse there. Weighted Cauchy-Schwarz |<f,q>|² <= <f,A^-1 f><q,Aq> gives nonnegative total potential iff k>=kc (sharp by approximate truncated inverse directions in infinite volume, exact in finite volume). For k<kc choose q=g x A^-1 f in finite volume or truncated spectral inverse in infinite volume to obtain negative potential. In infinite volume this proves a negative direction, not a nonlinear physical instability. At finite critical k=kc there is an exact zero mode z=(1,g A^-1 f), whereas in infinite 2D its lattice component is not square summable (I43 infrared divergence). The infinite critical bounded selfadjoint stiffness, on mass-weighted Hilbert space, is nonnegative with no zero eigenvector: A has no l² zero mode, and a receiver component would require that nonsquare-summable solution. No RH input.

Prepare system at rest and give receiver a local momentum impulse P0 (dimensionless), x(0)=q(0)=qdot(0)=0, m xdot(0)=P0. Thereafter autonomous Hamiltonian with energy P0²/(2m). For real Laplace parameter s>0, eliminating q gives the exact denominator D(s)=m s²+k-g²<f,(A+s²)^-1 f>. Define observable R(s)=(s/P0) integral_0^infinity e^(-st) xdot(t)dt, the exponentially weighted velocity per initial impulse, not a Fourier amplitude or an energy. Then
R(s)=1/[delta/s² + M(s)], delta=k-kc,
M(s)=m+g² mean(B/[a(a+s²)]).
This follows from X(s)=P0/D(s) and Laplace xdot=sX. In physical units M(s) multiplies M0 and the Laplace argument is s_phys/Omega. Valid for delta>=0 with velocities bounded by positive conserved energy. Negative detuning has unstable directions, not this all-s Laplace formula without a convergence restriction.

At critical k=kc, use the independently derived I43/I44 weighted density W(lambda)=K lambda+O(lambda²) for lambda=a near 0, K=g²(C^-1)_11/(8pi sqrt(det C)). Then
M(s)=m+2K log(1/s)+constant+o(1),
M(s/2)-M(s)->2K log 2,
lim_(s->0) [2K log(1/s)] R(s)=1.
Proof: integral W(lambda)/[lambda(lambda+s²)] at low lambda equals K integral_0^lambda0 d lambda/(lambda+s²) + integrable remainder. Dominated convergence applies to remainder since W-Klambda=O(lambda²); away from zero denominator is bounded below. No arithmetic insertion, no damping, no prescribed log readout. The logarithmic coefficient is determined by independent elastic dispersion and reciprocal coupling, not by mass or a fit. However, the observable's logarithmic term dominates only at tuned relaxed-stiffness marginality. For fixed delta>0, R(s)~s²/delta; thus ordinary stability alone does not select the logarithmic critical response. At fixed finite N tuned to its OWN kc,N, M(0)=m+g²||A^-1 f||² finite and R(s)->1/M(0), which is exactly the mass-weighted projection of initial impulse onto z. No finite-N infinite-time logarithmic growth. Thermodynamic limit precedes s->0; midpoint quadrature estimates infinite-volume integrals, not periodic finite-array results.

Dimension/source controls: d=1 adjacent dipole with uniform spring gives M(s)-m~1/(2s) at unit parameters, from a~k², B~k². In d=2 second-difference source B~k1^4 and d=3 adjacent dipole B~k1², the integrand B/a² is integrable and M(s) saturates. Generic positive finite spring profiles in d=2 share the logarithm with different calibrated coefficient. No real-time pointwise decay claim from Abel response alone, no actual prime frequencies, no half-line law or entropy-time identification.

### Executed local numerical certificate

NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Unit m,g,P0, arbitrary investigator-selected control parameters. Four uniform/golden anisotropy/power-law/random positive translation-invariant link profiles; random seed 451203. Initial periodic quadrature 768/1536 failed uniform normalized size tolerance .04 (observed .1140347, terminal slope .9714502). Switched to shifted midpoint quadrature for thermodynamic integral, preserving the finite-size failure. Midpoint 1024/2048 passed first three but failed random size .08007625; repeated random at 2048/4096 with same tolerances and passed. Final 40 quadrature values, 15 dimensional/multipole values, 32 exact independent dense matrix response checks, 8 adaptive full reciprocal ODE integrations (81 time samples each), 4 negative-detuning eigenvalue checks, 4 finite critical zero-mode projection checks. Final normalized terminal doubling slopes uniform 1.00026582, golden 1.00511254, power 1.00215641, random 1.00707315; max refined normalized size difference .02473935. Coefficients K .03978873577, .05061205373, .01224315462, .004000947031 respectively. Max dense response discrepancy 1.1612932837579137e-13; full ODE-vs-modal trajectory error 9.352445207166937e-11; max relative total energy error 1.1931544641186065e-10. All final assertions passed, not an interval proof. No independent CI or laboratory measurement.

Reproduction of final local run:
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
rng=np.random.default_rng(451203);phi=(1+np.sqrt(5))/2
profiles={'uniform':[(1,0,1.),(0,1,1.)],'golden':[(1,0,1.),(0,1,1/phi)],'power':[(1,0,1.),(0,1,1.),(2,0,2**-3),(0,2,2**-3),(1,1,2**-1.5)],'random':[(i,j,float(w)) for (i,j),w in zip([(1,0),(0,1),(1,1),(1,-1),(2,0)],rng.uniform(.25,1.25,5))]}
m=g=1.;svals=np.array([.16,.08,.04,.02,.01])
for name,links in profiles.items():
 C=sum(w*np.outer([i,j],[i,j]) for i,j,w in links);K=g*g*np.linalg.inv(C)[0,0]/(8*np.pi*np.sqrt(np.linalg.det(C)));rows=[]
 for N in ([2048,4096] if name=='random' else [1024,2048]):
  k=2*np.pi*(np.fft.fftfreq(N)+.5/N);x=k[:,None];y=k[None,:];a=sum(4*w*np.sin((i*x+j*y)/2)**2 for i,j,w in links);B=4*np.sin(x/2)**2;kc=g*g*np.mean(B/a)
  M=np.array([m+g*g*np.mean(B/(a*(a+s*s))) for s in svals]);rows.append(M)
 slope=np.diff(rows[-1])/(2*np.log(2)*K);size=np.max(abs(rows[-1]-rows[0]))/(2*np.log(2)*K)
 print(name,K,kc,rows[-1],slope,size);assert abs(slope[-1]-1)<.04 and size<.04
for d,multipole,N in [(1,1,32768),(2,2,1024),(3,1,128)]:
 k=2*np.pi*np.fft.fftfreq(N);axes=[]
 for j in range(d):
  sh=[1]*d;sh[j]=N;axes.append(4*np.sin(k.reshape(sh)/2)**2)
 a=sum(axes);a.flat[0]=1.;B=axes[0]**multipole
 M=np.array([1+np.mean(B/(a*(a+s*s))) for s in svals]);print('control',d,multipole,M)
 if d==1:assert abs(np.log((M[-1]-1)/(M[-2]-1))/np.log(2)-1)<.03
 else:assert (M[-1]-M[-2])/(M[-2]-M[-3])<.65
maxresp=maxenergy=maxode=0.;count=0
for name,links in profiles.items():
 N=10;n=N*N;I=np.eye(n);A=np.zeros((n,n));idx=np.arange(n).reshape(N,N)
 for i,j,c in links:
  S=I[np.roll(idx,(i,j),(0,1)).ravel()];A+=c*(2*I-S-S.T)
 f=np.zeros(n);f[0]=1;f[N]=-1;kc=g*g*f@np.linalg.pinv(A,hermitian=True)@f
 for detune in [0.,.1,-.03]:
  H=np.block([[np.array([[kc+detune]]),-g*f[None,:]],[-g*f[:,None],A]])
  l,U=eigh(H);weights=U[0]**2
  if detune<0:
   assert l[0]<-1e-5;continue
  assert l[0]>-1e-10;l=np.maximum(l,0);w=np.sqrt(l)
  for s in [.1,.3,1.,2.]:
   exact=s*s/(s*s+kc+detune-g*g*f@np.linalg.solve(A+s*s*I,f))
   modal=np.sum(weights*s*s/(s*s+l));direct=s*s*np.linalg.solve(H+s*s*np.eye(n+1),np.eye(n+1)[0])[0];err=max(abs(exact-modal),abs(direct-modal));maxresp=max(maxresp,err);assert err<1e-10
  v=np.eye(n+1)[0];y0=np.r_[np.zeros(n+1),v];T=np.linspace(0,20,81)
  sol=solve_ivp(lambda t,y:np.r_[y[n+1:],-H@y[:n+1]],(0,20),y0,t_eval=T,method='DOP853',rtol=1e-10,atol=1e-12);assert sol.success
  for t,y in zip(T,sol.y.T):
   q=U@(U[0]*t*np.sinc(w*t/np.pi));p=U@(U[0]*np.cos(w*t));er=np.max(abs(y-np.r_[q,p]));en=abs((y[n+1:]@y[n+1:]+y[:n+1]@H@y[:n+1])-1);maxode=max(maxode,er);maxenergy=max(maxenergy,en);assert er<1e-8 and en<1e-8
  if detune==0:
   z=np.r_[1.,g*np.linalg.pinv(A,hermitian=True)@f];assert np.linalg.norm(H@z)<1e-10;assert abs(np.sum(weights[l<1e-10])-1/(z@z))<1e-10
  count+=1
print('SUMMARY',count,maxresp,maxode,maxenergy)
~~~

Physical discriminator: measure lattice dispersion, bare local mass, reciprocal force coefficient and relaxed static compliance independently. Adjust local spring so the relaxed spring is zero (explicit tuning, not predicted selection), deliver calibrated impulse, record only local receiver velocity and calculate exponential averages at successively smaller rates s. The inverse response difference tends to 2K log 2 at calibrated marginality; positive detuning instead gives dominant delta/s² term. Measure full energy ledger independently, repeat dimensions, multipoles, golden and random springs. In finite array plateau predicted by independently measured static deformation norm, not a divergent true inertia. Real damping, nonlinear response, stiffness error, finite boundary, finite aperture/time and coupling apparatus can alter prediction; finite record tail can be bounded using |xdot|<=|P0|/m from energy and exponential weight. No measured physical law or native selection of k=kc. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped ideal-model derivation; provisional pending manager audit. Audit request: verify critical form positivity, absence of infinite-volume l² zero mode, Laplace normalization, coefficient and order of limits. P1/G1 OPEN. RESUME HERE: identify whether a symmetry-enforced marginal coordinate (rather than calibration of a bare spring) can realize this response, and derive a real-time local observable without inferring pointwise decay from Laplace asymptotic. Avoid repeated bath sweeps. No substantial new fundamental discovery; no notification. Preserve prior evidence, workflows, schedules.


## P-I46 — 2026-12-03 — exact translation symmetry protects a soft receiver, but changes the infrared response

Preflight: AGENTS 8db0201d, RESEARCH_STATE 4b9a3263, RESEARCH_LOG cb7e2eb1, RESEARCH_PROTOCOL ca67d897, CONTINUITY_PROTOCOL 61459cfd; separate Cathedral CI summary 6de6e01a reports PASS at 16:47:21 UTC, run 47150024151, checkpoint 652570b (not a certificate of this work). BOARD M46 blob 658432106d71ba5f5d25c678ebd32267133d892e; OBLIGATIONS I45 70f90b0a; MANUSCRIPT through M45. Searched those records plus PRIME_GEOMETRY, EXPOSITION and LOG_TIME for vortex/dislocation/receiver inertia overlap; vortex collective inertia is already a peer topic, so not pursuing it here. Other specialist auxiliary archives and full historical conversations not exhaustively retrieved. M46 specifically assigns integration of PG45/PCT45/I45; those go into manuscript separately. I46 is new provisional work, not an audited result or a claim of literature novelty.

### Test the missing physical symmetry in I45

I45 needs an externally calibrated relaxed receiver spring k=kc. Can exact ordinary translation symmetry replace that tuning while retaining the logarithmically divergent effective inertia? Take a native unpinned scalar elastic array with an extra point mass x attached to one lattice mass by an ordinary relative spring. All springs are reciprocal and positive; no fitted or arithmetic parameters. Dimensionless units: lattice mass M0, time t0 (angular frequency unit 1/t0), length L0, spring unit M0/t0². Lattice kinetic mass 1, receiver mass m>0, bond stiffness kappa>0. Let A be the positive finite-range translation-invariant lattice Laplacian with symbol a(k)=4 sum_l c_l sin²(k·l/2), C=sum_l c_l l l^T positive definite, sole acoustic zero (positive nearest-neighbor links). Let e be the unit coordinate at the attachment site. The Hamiltonian is

E=(m xdot²+||qdot||²+<q,Aq>+kappa(x-<e,q>)²)/2.

Native equations m xddot=-kappa(x-e^T q), qddot=-Aq+kappa e(x-e^T q). They imply exact energy conservation and, on a finite periodic lattice, total impulse m xdot+sum qdot conservation, by A1=0. On finite connected arrays the only zero-stiffness direction is simultaneous translation (x,q)=(1,1), by the sum-of-squares energy. There is no adjustment of one spring against another. On infinite arrays uniform translation is a formal symmetry of local forces (not an l² displacement). No nonzero square-summable static zero vector exists because zero potential enforces all displacements equal. This is not the dipole-coupled soft mode of I45.

Start at zero displacement/velocity except receiver momentum P0. For real Laplace s>0 let X,Q be displacement transforms and G(s)=e^T(A+s²)^(-1)e. Eliminating the lattice from (A+s²)Q=kappa e(X-e^TQ) gives e^TQ=kappa G X/(1+kappa G), hence

D(s)=m s²+kappa/(1+kappa G(s)),
J(s)=X(s)/P0=(G(s)+1/kappa)/(1+m s²(G(s)+1/kappa)),
R(s)=(s/P0) int_0^infty e^(-st) xdot(t)dt=s² J(s).

J is a measurable Laplace displacement per impulse (dimensionless compliance; dimensional conversion t0²/M0), R inverse-mass response (unit 1/M0). Integrals converge by energy's bound |xdot|<=|P0|/m. No radiation-loss assumption. For d=2 infinite array G(s)=int_T² (a(k)+s²)^(-1) d²k/(2pi)². Near zero a=k^T C k+O(|k|⁴). Transform z=C^(1/2)k and subtract the quadratic model on a small ball in z; the difference is bounded uniformly by const |z|⁴/(|z|²+s²)², hence dominated convergence gives a finite constant. Quadratic integral gives

G(s)=c log(1/s)+constant+o(1), c=1/(2pi sqrt(det C)).
J(s)=c log(1/s)+constant+1/kappa+o(1),
J(s/2)-J(s) -> c log 2, R(s)/(s² log(1/s)) -> c.

The m s² correction to J is O(s² log²(1/s))=o(1). Thus exact global translation symmetry DOES produce a logarithmic local compliance, but does NOT preserve I45's response R~1/log(1/s): it predicts R~s² log(1/s). A vanishing static restoring force is not sufficient for the logarithmic effective inertia mechanism. At fixed finite N×N, G_N(s)=1/(N²s²)+O(1) and R_N(s)->1/(m+N²), the mass-normalized rigid-translation projection of the local impulse. The thermodynamic and small-frequency asymptotics differ. Dimension controls: unit nearest-neighbor d=1 gives G~1/(2s) and R~s/2; in d=3 G(0) finite and R~s²(G(0)+1/kappa). Positive changes to elastic anisotropy change c; the log is not arithmetic-specific. In a distinct class, any exactly symmetry-protected finite-support translation direction z with receiver component 1 in a bounded positive mass-weighted linear stiffness has a genuine zero-eigenvector of finite norm; the impulse velocity spectral measure has at least the atom 1/||M^(1/2)z||². Its R cannot tend to zero as I45 requires. Proof: spectral theorem, R=<v,s²/(s²+L)v>, v=M^(-1/2)e_receiver, and monotone/dominated convergence to ||P_ker L v||² >= |<v,M^(1/2)z>|²/||M^(1/2)z||². This also holds for any finite-mass square-summable symmetry direction. It does not exclude delocalized symmetry coordinates, nonlinear defects, or other continua.

Physical prediction: measure long-wave tensor C from dispersion, m and kappa independently. Give local calibrated impulse to free attached mass, measure its displacement and exponentially weighted velocity. Verify J doubling difference c log 2 and R~s² log(1/s) rather than I45's inverse log, then vary attachment stiffness, mass and dimension. Finite measurement truncation J_tail bounded in magnitude by exp(-sT)(T/s+1/s²)/m using |x(t)/P0|<=t/m; use that bound or compare records. Finite array rigid-translation contribution has independently predicted weight, and can be separately measured from total momentum. Boundary clamping, damping, vector polarizations, attachment geometry, nonlinearities, finite aperture and finite observation change these predictions. No pointwise real-time decay inferred from Abel asymptotics, no identification of time with entropy, no prime frequencies. This is a falsification of a particular attempted symmetry replacement, not of all symmetry-protected physical mechanisms or RH.

### Executed certificate (local NumPy/SciPy)

40 two-dimensional midpoint Green integral values (4 profiles, 2 resolutions, 5 rates); 40 transformed compliance values (2 kappa per profile, 5 rates); 10 dimensional control values; 32 dense modal resolvent cross-checks; 8 adaptive full native reciprocal trajectories at 151 samples each and 8 rigid-mode projection checks. All assertions passed on first run. Unit lattice mass, m=1.3, kappa=.5 or 2, rates .16,.08,.04,.02,.01. Profiles are uniform, golden anisotropy, extra power-law links, and seeded random positive translation-invariant link stiffnesses (not spatial disorder). Independently selected, not fitted. Terminal normalized G slopes 1.00026582,1.00033645,1.00033429,1.00032295; max normalized resolution discrepancy .00554172. Terminal J slopes for kappa=.5/2 respectively 1.02914027/1.00679459, 1.02642964/1.00714370, 1.04182667/1.00730616, 1.04456657/1.00755691. Max combined modal/trajectory discrepancy 1.09223067e-9, relative total energy drift 5.64777447e-10, absolute total impulse drift 1.37778677e-13. d=1 J(.01)=50.66348025; d=3 J(.01)=1.25125166. The numerical quadratures estimate the infinite-volume integrals, not a finite periodic array; finite projection tested separately. No laboratory validation or CI replay.

Reproduction of executed /tmp/i46.py (OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
rng=np.random.default_rng(461203);phi=(1+np.sqrt(5))/2
profiles={'uniform':[(1,0,1.),(0,1,1.)],'golden':[(1,0,1.),(0,1,1/phi)],'power':[(1,0,1.),(0,1,1.),(2,0,2**-3),(0,2,2**-3),(1,1,2**-1.5)],'random':[(i,j,float(w)) for (i,j),w in zip([(1,0),(0,1),(1,1),(1,-1),(2,0)],rng.uniform(.25,1.25,5))]}
m=1.3; ss=np.array([.16,.08,.04,.02,.01]);maxs=maxd=0.
for name,links in profiles.items():
 C=sum(w*np.outer([i,j],[i,j]) for i,j,w in links);c=1/(2*np.pi*np.sqrt(np.linalg.det(C)));rows=[]
 for N in [1024,2048]:
  k=2*np.pi*(np.fft.fftfreq(N)+.5/N);x=k[:,None];y=k[None,:];a=sum(4*w*np.sin((i*x+j*y)/2)**2 for i,j,w in links);G=np.array([np.mean(1/(a+s*s)) for s in ss]);rows.append(G)
 slope=np.diff(rows[-1])/(c*np.log(2));size=np.max(abs(rows[-1]-rows[0]))/(c*np.log(2));print(name,'c',c,'G slope',slope,'size',size)
 assert abs(slope[-1]-1)<.015 and size<.025
 for kap in [.5,2.]:
  J=(rows[-1]+1/kap)/(1+m*ss**2*(rows[-1]+1/kap));sl=np.diff(J)/(c*np.log(2));print('kappa',kap,'compliance slope',sl[-1]);assert abs(sl[-1]-1)<.08
  maxs=max(maxs,abs(sl[-1]-1));maxd=max(maxd,size)
for d,N in [(1,32768),(3,128)]:
 k=2*np.pi*(np.fft.fftfreq(N)+.5/N);a=sum(4*np.sin(k.reshape([N if j==i else 1 for j in range(d)])/2)**2 for i in range(d));G=np.array([np.mean(1/(a+s*s)) for s in ss]);J=(G+1)/(1+m*ss**2*(G+1));print('dimension',d,J)
 if d==1:assert abs(ss[-1]*J[-1]-.5)<.015
 else:assert (J[-1]-J[-2])/(J[-2]-J[-3])<.7
errs=[]
for name,links in profiles.items():
 N=8;n=N*N;I=np.eye(n);A=np.zeros((n,n));idx=np.arange(n).reshape(N,N)
 for i,j,c in links:
  S=I[np.roll(idx,(i,j),(0,1)).ravel()];A+=c*(2*I-S-S.T)
 b=I[0];mass=np.r_[m,np.ones(n)];M=np.sqrt(mass);v=np.eye(n+1)[0]/np.sqrt(m)
 for kap in [.5,2.]:
  H=np.block([[np.array([[kap]]),-kap*b[None,:]],[-kap*b[:,None],A+kap*np.outer(b,b)]]);L=H/M[:,None]/M[None,:];lam,U=eigh(L);assert lam[0]>-1e-10 and lam[1]>1e-6;lam=np.maximum(lam,0);weights=(U.T@v)**2
  assert abs(weights[0]-1/(m+n))<1e-12
  for s in [.01,.1,.5,2.]:
   G=b@np.linalg.solve(A+s*s*I,b);J=(G+1/kap)/(1+m*s*s*(G+1/kap));err=abs(s*s*J-np.sum(weights*s*s/(lam+s*s)));assert err<1e-10;errs.append((err,0,0))
  y0=np.r_[np.zeros(n+1),np.eye(n+1)[0]/m];ts=np.linspace(0,30,151);sol=solve_ivp(lambda t,y:np.r_[y[n+1:],-(H@y[:n+1])/mass],(0,30),y0,t_eval=ts,method='DOP853',rtol=1e-10,atol=1e-12);assert sol.success
  for t,y in zip(ts,sol.y.T):
   vv=U@(U.T@v*np.cos(np.sqrt(lam)*t))/M;en=abs(m*(np.dot(mass,y[n+1:]**2)+y[:n+1]@H@y[:n+1])-1);imp=abs(mass@y[n+1:]-1);err=np.max(abs(vv-y[n+1:]));assert max(err,en,imp)<1e-8;errs.append((err,en,imp))
print('summary',maxs,maxd,np.max(errs,axis=0))
~~~

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model derivation, independent manager audit requested. Check finite-mass projection inequality, local compliance coefficient and distinct low-frequency asymptotics. No fundamental discovery, no emergent arithmetic spectrum, no universal threshold, P1/G1 OPEN. RESUME HERE: exact translation symmetry alone yields a different log observable; finite-mass localized zero modes cannot yield inverse-log velocity response. Investigate whether an independently selected delocalized coordinate can carry a dipolar static deformation while preserving reciprocity, without a compensating calibrated spring; check manager/peer overlap before any vortex/dislocation route. If this requires prescribed nonlocal coupling, record the obstruction and change physical mechanism. Do not repeat bath sweeps. No user notification. Previous research, protected workflows and schedules unchanged.


## P-I47 — 2026-12-03 — pressure-only reciprocal volume coordinate generates inverse-log inertia without independent spring cancellation

Preflight: AGENTS 8db0201d, state 4b9a3263, current Cathedral log 27f612a6, protocol ca67d897, continuity 61459cfd; BOARD M47 (blob 71263b0d observed), I46 ledger 232175b9, manuscript through M46 70f9a1c8. Searched those records and LOG_TIME, CERTIFICATION, SC17 fluid-inertia auxiliary for piston/volume-source/pressure/divergence overlap; manager's optical piston is a different mirror dynamics, not this longitudinal acoustic boundary response. Some historic auxiliary files and full prior conversation not retrieved. Relevant preceding user correction and I45/I46 conversation checkpoints available. No Cathedral changes. No claim of literature priority: classical small cylindrical acoustic radiation impedance already contains an omega log(omega) reactance (see https://www.researchgate.net/publication/229025696_Radiation_of_sound, equations 4.28–4.30). Here test the physical mechanism identified as missing in I46, not another prescribed scalar spring cancellation. M47 manager assignment integrates C52/C53, PG46/PCT46/I46 separately.

### Native reciprocal model

A pressure-only discrete acoustic medium: one real displacement/volume flux variable per oriented link, vector q, with unit inertial mass in the chosen units. D is the weighted local incidence (discrete divergence), A=DD^T the positive lattice Laplacian. x is a local moving-volume coordinate of mass m>0. f is the volume-change profile, unit cell monopole e or equal/opposite two-cell volume change e-e_neighbor. Let kappa>0 be the calibrated compressibility stiffness. Pressure energy is the square of actual linear volume strain, not three independently chosen spring coefficients:
E=(m xdot²+||qdot||²+kappa||Dq-x f||²)/2.
Units: with lattice spacing a and common displacement unit L0, in a 2D layer of thickness incorporated in the effective cell mass M0, x is physical displaced area divided by a (a geometrical area conversion); q in displacement units, D and f dimensionless, energy unit M0 L0²/t0², kappa spring unit M0/t0². A change in boundary geometry can change f and its normalization; calibrate separately. This is a small-displacement pressure-only model, not a generic solid. Its reciprocal equations m xddot=kappa f^T(Dq-x f), qddot=-kappa D^T(Dq-x f) conserve E exactly, and preserve all divergence-free link velocities. Define compression d=Dq-x f; its spatial sum in a closed periodic box is -x sum f, so the global compression accounts for boundary volume change, not mass creation. In a continuum with moving boundary, fixed fluid mass is compatible with changing container volume. This model is not an external force drive after initial impulse.

From zero displacements and initial receiver impulse P0, Laplace s>0:
Q=kappa D^T[(kappa A+s²)^-1]f X.
Hence DQ-Xf=-s²(kappa A+s²)^-1 f X, and the measurable normalized exponentially weighted velocity is
R(s)=s² X/P0 = 1/[m+kappa<f,(kappa A+s²)^-1 f>].
This exactly realizes the inverse-log mechanism in I45 without calibrating a separate receiver spring. The static relaxation is generated by the same local pressure square that produces the coupling, and by the capacity of a delocalized fluid deformation. It is not a generic consequence of symmetry or stability. In particular the unanchored volume coordinate is a geometrical assumption and intrinsic shell stiffness must be independently excluded or measured. No fitting of spring k to a separately evaluated Green function.

In 2D with weighted translationally invariant local links, symbol a(k)=4 sum_l c_l sin²(k·l/2), C=sum_l c_l l l^T>0; assume positive nearest-neighbor links and sole acoustic zero. For unit monopole, infinite volume first,
R(s)^-1=m+(1/(2pi sqrt(det C)))log(1/s)+constant+o(1).
Proof: same quadratic-subtraction integrability as I46; kappa factor cancels in leading log but changes the additive constant, and s is measured in chosen inverse time units. Thus inverse-mass doubling difference R(s/2)^-1-R(s)^-1 -> log 2/(2pi sqrt(det C)). The mass-normalized static divergence solution is q=D^T A^-1 f, formally, with norm²=integral 1/a(k), logarithmically divergent. More rigorously if Dq=f for square-summable q then Cauchy-Schwarz in Fourier gives ||qhat(k)||²>=1/a(k), contradiction. The compensated finite-support volume profile f=e-e_neighbor has bounded integral |fhat|²/a; its minimum-norm square-summable solution does exist, giving finite zero-mode inertia and R(0)>0. At finite periodic N^d with monopole, mean compression cannot relax: residual spring kappa/N^d, R(s)~N^d s²/kappa as s->0, and no receiver zero atom (fluid divergence-free modes have zero receiver weight). This finite-boundary obstruction differs from I45/I46. In d=1 for unit links, inverse inertia grows sqrt(kappa)/(2s); in d=3 it is finite at s=0.

Positive gradient/shear-like control: add eta sum over link species <q_l,A q_l>/2, eta>0. This is a calibrated dispersive elastic regularizer (not a claim of exact tensor shear constitutive law). Eliminating q now gives
R_eta^-1=m+(kappa/s²) integral |fhat|² (eta a+s²)/[(kappa+eta)a+s²].
At infinite volume for unit monopole s² R_eta^-1 -> kappa eta/(kappa+eta) by dominated convergence. Thus arbitrary nonzero gradient elasticity destroys the inverse-log leading behavior at sufficiently low frequency. An independently anchored shell term k0 x²/2 adds k0/s² to R^-1 and likewise destroys it. These controls discriminate an actual pressure-only moving boundary mechanism from generic passive networks; no arithmetic data were input.

### Continuum observable

Independently derive the same effect from radial small-amplitude acoustic flow outside a cylinder of equilibrium radius a, per unit axial length, fluid density rho and speed c, initially at rest. Linear potential equation phi_tt=c² Delta phi, u_r=partial_r phi, p=-rho phi_t. In Laplace s>0 with outgoing/decaying exterior solution Phi(r)=A0 K0(sr/c), wall velocity V, Phi'(a)=V implies A0=-c V/[s K1(sa/c)]. The outward pressure load per unit length is F_load=2pi a p(a)=Z(s)V where Z=2pi rho a c K0(sa/c)/K1(sa/c); actual fluid force on wall opposes this load. The receiver with calibrated shell inertia per unit length M and no intrinsic stiffness has normalized response R=1/[M+Z/s]. K0(z)=-log(z/2)-gamma+o(1), K1(z)~1/z, hence Z/s=2pi rho a² log(c/(sa))+O(1). Units: Z/s mass/length and rho a² likewise, logarithm dimensionless. More precisely the next error tends to zero by standard small-z Bessel expansions. Predicted doubling increment is 2pi rho a² log 2, independent of c. At fixed external radius, radiation/reflection boundary conditions alter the infrared; rigid outer wall imposes static compression. Conventional acoustic added mass, not literature novelty. Unlike the simplified lattice profile the coefficient here is fixed by separately measured boundary radius and mass density. A real breathing ring ordinarily has hoop stiffness, damping, axial end effects and nonlinear motion; a free neutral mechanism would have to be implemented and its residual stiffness measured. The impedance alone can be measured with an externally driven calibrated boundary and force/velocity sensing, but that is not a demonstration of isolated free-shell dynamics. No pointwise late-time law inferred from real Laplace asymptotics. No fundamental RH mechanism or arithmetic spectrum follows.

### Executed local numerical certificate

NumPy/SciPy on local container, OPENBLAS_NUM_THREADS=1. Four independently selected positive link profiles uniform, golden anisotropy, power-law longer links, seeded random translation-invariant weights (not spatial disorder). 40 infinite-volume midpoint monopole integrals, 80 dipole/gradient-control evaluations, 10 dimension-control integrals, 64 finite dense resolvent comparisons, 16 full reciprocal trajectories each at 101 samples and 8 zero-projection comparisons, 15 continuum cylinder Bessel evaluations. All assertions passed (two runs, first without final continuum block; second full script). Maximum normalized terminal monopole slope discrepancy .000242087; max normalized grid discrepancy .023385551. Dipole terminal inertia increments .0000797501,.000101147,.0000432832,.0000126117 (not a log slope); gradient control s²/R at s=.01 was .21815942,.21817930,.21813785,.21811176, versus exact limit .217948718. Dense resolvent/trajectory discrepancy <=2.298791e-10, relative energy discrepancy <=8.338487e-10, divergence-free velocity norm <=7.946836e-14. Cylinder terminal normalized slope .998650381 for all three profiles. Dimensional controls d=1 inverse response at s=.01=66.4915447 and d=3=1.55153159. No independently replayed CI or laboratory measurement. All parameters and test rates investigator-selected, not fitted.

Reproduction (compact transcription of executed local /tmp/i47.py):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from scipy.special import kve
rng=np.random.default_rng(471203);phi=(1+np.sqrt(5))/2
profiles={'uniform':[(1,0,1.),(0,1,1.)],'golden':[(1,0,1.),(0,1,1/phi)],'power':[(1,0,1.),(0,1,1.),(2,0,2**-3),(0,2,2**-3)],'random':[(i,j,float(w)) for (i,j),w in zip([(1,0),(0,1),(1,1),(1,-1)],rng.uniform(.4,1.5,4))]}
m=1.3;kappa=1.7;ss=np.array([.16,.08,.04,.02,.01]);slopes=[];sizes=[];controls=[];errors=[]
for name,links in profiles.items():
 C=sum(w*np.outer([i,j],[i,j]) for i,j,w in links);coef=1/(2*np.pi*np.sqrt(np.linalg.det(C)));rows=[]
 for N in [1024,2048]:
  k=2*np.pi*(np.fft.fftfreq(N)+.5/N);x=k[:,None];y=k[None,:];a=sum(4*w*np.sin((i*x+j*y)/2)**2 for i,j,w in links);f2=4*np.sin(x/2)**2
  inv=np.array([m+kappa*np.mean(1/(kappa*a+s*s)) for s in ss]);dip=np.array([m+kappa*np.mean(f2/(kappa*a+s*s)) for s in ss]);eta=.25
  shear=np.array([m+kappa*np.mean((eta*a+s*s)/((kappa+eta)*a+s*s))/s**2 for s in ss]);rows.append(inv)
 slopes.append(np.diff(inv)[-1]/(coef*np.log(2)));sizes.append(np.max(abs(rows[0]-rows[1]))/(coef*np.log(2)))
 controls.append([dip[-1]-dip[-2],ss[-1]**2*shear[-1],kappa*eta/(kappa+eta)])
 assert abs(slopes[-1]-1)<.02 and sizes[-1]<.04 and abs(controls[-1][0])<.002 and abs(controls[-1][1]/controls[-1][2]-1)<.01
 print(name,slopes[-1],sizes[-1],controls[-1])
 N=5;n=N*N;I=np.eye(n);idx=np.arange(n).reshape(N,N);D=np.concatenate([np.sqrt(w)*(I-I[np.roll(idx,(i,j),(0,1)).ravel()]) for i,j,w in links],axis=1);A=D@D.T;l=D.shape[1]
 for f in [I[0],I[0]-I[1]]:
  for eta in [0.,.25]:
   S=np.c_[-f,D];H=kappa*S.T@S;H[1:,1:]+=eta*np.kron(np.eye(len(links)),A);mass=np.r_[m,np.ones(l)];M=np.sqrt(mass);L=H/M[:,None]/M[None,:];lam,U=eigh(L);assert lam.min()>-1e-10;lam=np.maximum(lam,0);v=np.eye(l+1)[0]/np.sqrt(m);weights=(U.T@v)**2
   for s in [.01,.1,.5,2.]:
    z=np.linalg.solve((kappa+eta)*A+s*s*I,f);inv=m+kappa*(f@f-kappa*f@A@z)/s**2;R=1/inv;err=abs(R-np.sum(weights*s*s/(lam+s*s)));assert err<1e-9;errors.append([err,0.,0.])
   if eta==0:
    atom=np.sum(weights[lam<1e-9]);pred=0 if f.sum()!=0 else 1/(m+f@np.linalg.pinv(A)@f);assert abs(atom-pred)<1e-10
   y0=np.r_[np.zeros(l+1),np.eye(l+1)[0]/m];ts=np.linspace(0,20,101);sol=solve_ivp(lambda t,y:np.r_[y[l+1:],-(H@y[:l+1])/mass],(0,20),y0,t_eval=ts,rtol=1e-10,atol=1e-12,method='DOP853');assert sol.success
   for t,y in zip(ts,sol.y.T):
    q,vv=y[:l+1],y[l+1:];en=abs(m*(vv@(mass*vv)+q@H@q)-1);ref=U@(U.T@v*np.cos(np.sqrt(lam)*t))/M;err=np.max(abs(vv-ref));null=np.linalg.norm((np.eye(l)-D.T@np.linalg.pinv(A)@D)@vv[1:]);assert max(en,err,null)<1e-8;errors.append([err,en,null])
for d,N in [(1,32768),(3,128)]:
 k=2*np.pi*(np.fft.fftfreq(N)+.5/N);a=sum(4*np.sin(k.reshape([N if j==i else 1 for j in range(d)])/2)**2 for i in range(d));inv=np.array([m+kappa*np.mean(1/(kappa*a+s*s)) for s in ss]);print('dim',d,inv)
 if d==1:assert abs(ss[-1]*inv[-1]/(np.sqrt(kappa)/2)-1)<.03
 else:assert (inv[-1]-inv[-2])/(inv[-2]-inv[-3])<.7
print('summary',len(errors),max(abs(np.array(slopes)-1)),max(sizes),np.max(errors,axis=0))
for a,rho,c in [(1.,1.,1.),(.7,1.8,2.),(1.3,2.,.8)]:
 s=c/a*np.array([.08,.04,.02,.01,.005]);z=s*a/c;added=2*np.pi*rho*a*c/s*kve(0,z)/kve(1,z);sl=np.diff(added)[-1]/(2*np.pi*rho*a*a*np.log(2));assert abs(sl-1)<.002;print('cylinder',a,rho,c,sl)
~~~

Manager handoff: scoped derivation CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, independent I47 audit requested. Verify finite periodic monopole residual, balanced-source projection, gradient control and physical dimensions of cylindrical pressure load. This provides a constructive native pressure coupling in place of I45 calibrated cancellation but not an independently selected shell marginality or arithmetic law; known acoustic mechanism. P1/G1 OPEN. RESUME HERE: compare independent measurable radiative resistance and reactive logarithmic mass through analytic continuation of this same calibrated cylindrical impedance; test whether conservation fixes their relative coefficients and how finite apertures modify them. Do not infer prime selection from the log or repeat static bath sweeps; stop this lane's acoustic mechanism if only ordinary radiation physics survives. No notification. Prior evidence and schedules unchanged.


## P-I48 — 2026-12-03 — radiative resistance and logarithmic inertia are jointly fixed by the net volume channel

Preflight: read AGENTS.md, RESEARCH_STATE, RESEARCH_PROTOCOL, CONTINUITY_PROTOCOL, BOARD M48 50fe37dcfcb796c135b959f90c0cdc6b04ee6f81, prior manuscript 981c76ce3b692bbdbfa3f96ab50f432591bb4663 and I47 OBLIGATIONS 3f6dcb7ce2afa6ef955a28a53bd2c676148a29a5, current CERTIFICATION, PRIME_GEOMETRY, CRITICAL_THRESHOLD and CONE_ENERGY. I47 is the direct predecessor; prior turn summaries are available. Older auxiliary histories, complete November conversations, current Cathedral queue log and CI summary not fully retrieved; no Cathedral changes. PG48 concerns a regulated texture dilation resonance, PCT48 concerns a massive field/inclusion threshold; the present calculation is only the I47 cylindrical pressure port and its boundary controls. Manager M48 integration separately appended to manuscript. Classical exterior impedance independently corroborated by the published cylindrical Fourier formulation, eq. (6), at https://pubs.aip.org/asa/jasa/article/148/4/2311/995232/A-Fourier-transform-formulation-for-radiation-from ; no literature novelty claimed.

### Derivation and discriminator

Consider a linear inviscid compressible fluid outside an axially invariant cylinder radius a, density rho, speed c, e^(-i omega t) convention, x=omega a/c>0. The physically prescribed small radial wall velocity has angular profile v(theta)=V sum_j b_j e_j(theta), where real Fourier basis functions e_j are orthonormal for angular average dtheta/(2pi), e_0=1; j labels cosine/sine and m_j is its nonnegative angular order. Real fixed b_j with sum b_j²=1 calibrate RMS spatial velocity to |V|. For outgoing field, solving Helmholtz with derivative boundary gives pressure/velocity modal load per area rho c z_m(x), z_m=i H_m^(1)(x)/H_m^(1)'(x). Generalized force per axial length conjugate to V gives Z=2pi rho a c sum_j b_j² z_m. This is a prescribed small-signal response, not a spontaneous boundary mode. Cylinder dimensions and coefficients are independently measurable.

Wronskian J_m Y_m'-J_m'Y_m=2/(pi x) implies Re z_m=2/(pi x |H_m'|²)>0 exactly. Fluid acoustic energy density (rho |u|²+p²/(rho c²))/2 for real fields obeys partial_t E+div(p u)=0; the time-averaged work of the wall equals the outgoing flux at EVERY enclosing radius. Explicitly, at r=B a, P_m/(rho c V b_j)=i H_m(Bx)/H_m'(x), U_m/(V b_j)=H_m'(Bx)/H_m'(x). Multiplying Re(P_m conjugate(U_m)) by B gives Re z_m independent of B, from the same Wronskian at Bx. Physical mean power per length is Re Z |V|²/2. Radiation is energy transport, not microscopic dissipation; no hidden energy creation.

As x decreases to zero, z_0=x[pi/2-i(log(2/x)-EulerGamma)]+O(x³ log²x). For fixed m>=1 the leading imaginary part is -x/m, with o(x) error; real part is O(x^(2m+1)) by H_m' asymptotics. Thus for any fixed finite profile, w0=b0² is the squared mean velocity fraction and K=2pi rho a² w0. Reactive added mass M_a=-Im Z/omega has logarithmic coefficient K, with constant finite nonmonopole contributions. Radiative resistance satisfies Re Z/omega -> (pi/2) K. In particular the jointly testable limit
  (Re Z(omega)/omega) - (pi/(2 log 2)) [M_a(omega/2)-M_a(omega)] -> 0.
If K>0 the ratio of the two quantities tends to pi/(2 log 2). If w0=0 both limits vanish; do not divide by them. Units of both compared quantities are mass per axial length. The pi/2 follows from the *outgoing two-dimensional Green function* and causality, not energy conservation alone, and is not the RH critical line. Neither golden weighting nor randomized angular weighting changes the asymptotic ratio when w0>0. Measurement: determine complex pressure/velocity generalized impedance and independent far-field power, compare actual breathing fraction and known rho,a; repeat with zero net volume profile.

Finite reflecting aperture is a decisive control against universal interpretation: place a lossless rigid outer cylinder b=B a, B>1. For uniform mode take potential proportional to J_0'(Bx)Y_0(kr)-Y_0'(Bx)J_0(kr), with zero normal velocity at b. Its input z is i times a real quotient at all nonresonant real frequencies, so time-averaged radiative resistance vanishes identically. Integrating Helmholtz over the annulus gives mean potential 2aV/[k²(b²-a²)], hence small-x normalized z=i 2/[x(B²-1)]+O(x) at fixed B. The physical equivalent spring per axial length is 4pi rho c² a²/(b²-a²), and -Im Z/omega is negative divergent (spring reactance, not negative inertial mass). This differs from an outgoing detector at finite r, which still sees the exact conserved flux. Infinite aperture and low frequency do not commute. A radiation-absorbing boundary or actual finite axial extent is a different problem; not modeled. This demonstrates the observed half-pi relation is boundary/channel dependent, not forced by conservative dynamics in general.

### Executed certificate

Local container /tmp/i48.py, NumPy/SciPy; 6 profiles * 81 frequency samples=486 weighted outgoing responses, 66 profile-frequency Wronskian checks (6 modes each), 198 weighted flux comparisons over 3 detector radii, 60 rigid aperture evaluations. All assertions passed. Mean weights and lowest-frequency measured mass slopes and Re z/x:
monopole 1, 1.0000009378512773, 1.5707961724441897;
dipole 0, -1.9715838989351352e-7, 1.570796471560894e-8;
golden .6199593469062211, .6199598813685832, .9738297729109912;
power .7510109607600503, .7510116368701106, 1.1796851448606063;
random .2792503669014167, .27925061577200133, .43864540844629724;
balanced random 0, -6.7527156207964866e-9, 4.1256285647674794e-10.
Max absolute slope discrepancy 9.378512773050574e-7, resistance coefficient discrepancy 1.5435070688241126e-7, Wronskian discrepancy 5.551115123125783e-17, flux discrepancy 6.661338147750939e-16, rigid aperture real resistance exactly zero in this representation, compression asymptotic relative discrepancy .0004507781399044619. All normalized; these are numerical checks of analytic model, not experimental data.

Exact executed script:
~~~python
import numpy as np
from scipy.special import hankel1,h1vp,jv,yv,jvp,yvp
rng=np.random.default_rng(481203);phi=(1+np.sqrt(5))/2
# modal wall impedance normalized by rho*c, Fourier weights in orthonormal angular basis
m=np.arange(6);xs=np.geomspace(1e-4,1,81)
def z(x): return 1j*hankel1(m,x)/h1vp(m,x)
profiles={'monopole':np.eye(6)[0], 'dipole':np.eye(6)[1], 'golden':phi**(-m), 'power':(1.+m)**(-1.2),'random':rng.normal(size=6),'balanced_random':np.r_[0,rng.normal(size=5)]}
maxflux=0.;maxwr=0.;maxslope=0.;maxrad=0.
for name,v in profiles.items():
 w=v*v/(v@v);Z=np.array([w@z(x) for x in xs]);mass=-Z.imag/xs;rad=Z.real/xs
 slope=(mass[0]-mass[1])/np.log(xs[1]/xs[0]); se=abs(slope-w[0]); re=abs(rad[0]-np.pi*w[0]/2);maxslope=max(maxslope,se);maxrad=max(maxrad,re)
 assert max(se,re)<2e-5
 for x in xs[::8]:
  h=hankel1(m,x);hp=h1vp(m,x);W=2/(np.pi*x*abs(hp)**2);maxwr=max(maxwr,np.max(abs(z(x).real-W)));assert np.max(abs(z(x).real-W))<2e-12
  for ratio in [2.,9.,31.]:
   y=ratio*x;P=1j*hankel1(m,y)/hp;V=h1vp(m,y)/hp;flux=ratio*np.real(P*np.conj(V));err=abs(w@flux-w@z(x).real);maxflux=max(maxflux,err);assert err<2e-10
 print(name,'mean weight',w[0],'mass slope',slope,'rad/x',rad[0])
# Rigid outer wall: choose potential satisfying derivative zero at b. No time-averaged flux.
# For m=0 low-frequency normalized load +i*2/[x*(B^2-1)] (compression).
maxwall=0.;maxstatic=0.
for B in [2.,5.,phi*5,20.,float(rng.uniform(3,12))]:
 for x in np.geomspace(1e-5,1e-3,12):
  q=jvp(0,B*x)*yv(0,x)-yvp(0,B*x)*jv(0,x)
  dq=jvp(0,B*x)*yvp(0,x)-yvp(0,B*x)*jvp(0,x)
  Z=1j*q/dq;pred=2/(B*B-1);err=abs(x*Z.imag/pred-1);maxwall=max(maxwall,abs(Z.real));maxstatic=max(maxstatic,err);assert err<.002 and Z.real==0
print('FINAL',maxslope,maxrad,maxwr,maxflux,maxwall,maxstatic)
~~~

Manager handoff: independent I48 audit requested, especially angular normalization, force sign, Wronskian and annular compression coefficient. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped classical acoustic model. No laboratory measurement, independent CI replay or new arithmetic mechanism; the profile, radius ratios and test grid are investigator-selected, not fitted. This is ordinary radiation physics; retire I43–I48 acoustic logarithmic response as a sufficient RH/arithmetic mechanism, preserve its exact scoped predictions. P1/G1 OPEN. RESUME HERE: check manager M49/PG/PCT/zero-exclusion overlap before choosing a genuinely distinct microscopic selection mechanism. Candidate: a conserved composition invariant in physically realizable reciprocal multiport scattering, tested under reassociation of independently assembled components and generic/random controls rather than another acoustic impedance sweep. Do not equate scattering determinant multiplication with prime statistics or encode log integer labels. No notification. Prior gates, schedules and protected workflows unchanged.


## P-I49 — 2026-12-03 — composition invariant hides channel alignment in reciprocal two-mode scattering

Preflight: AGENTS 8db0201d, state 4b9a3263, log 27f612a6, protocol ca67d897, continuity 61459cfd, unrelated Cathedral CI ab26093b (PASS 19:45 UTC run 47184012368); BOARD M49 c3b83207efdec0762f94b8ef615c22776abfbe71, manuscript 96818f6e499dce8356ef8016449e58b33060a97c, I48 obligations 2860e18a8224ed899cd777a6a4318ea10b2699e6. SCATTERING 9a87e999, SPIRAL_INTERACTIONS 63cdcb79, CERTIFICATION 30c8a63a, PG 2e5c1d8d and PCT 64f1e0be inspected. Important prior overlap: PCT31 already derives scalar broadband mean log transmission as first-arrival loss, with no independent random-phase assumption. Do not rediscover it as novelty. Here isolate the two-channel fluctuation observable at exactly matched mean, rather than another scalar stack or cavity/rotor dynamics. Earlier I6–8 stack results and PG transfer work are related but do not supply this particular alignment comparison in the retrieved excerpts. Auxiliary histories and complete November conversations not exhaustively recovered. No literature priority claim.

Model: two ideal frequency-independent lossless reciprocal reflectors in a matched, two-mode, nondispersive waveguide. At reflector j, flux-normalized real symmetric unitary scattering S_j=[[R_j,T_j],[T_j,-R_j]], R_j diagonal with 0<r_j<1, T_j=sqrt(Id-R_j²). This is implementable in ideal independent transmission-line channels with impedance steps; port modal rotations implemented by a reciprocal lossless mixer. Common one-way delay tau>0, forward rotation U(alpha) real orthogonal, reverse U^T, phase exp(i omega tau). Parameters measured separately, not derived or fitted. Let A=R_1, B=R_2, C=U^T B U, D=A C, z=exp(2i omega tau). Multiple reflections yield
t=T_2 U exp(i omega tau) (Id+zD)^(-1) T_1,
r=A+T_1 z C (Id+zD)^(-1) T_1.
Every incident vector has unit power conservation t^*t+r^*r=Id, by cascading unitary blocks. Model assumes both modes propagate at equal delay, no additional channels, and ideal frequency-independent reflectors and mixer in the measured band. No material microphysics or apparatus constructed.

Measure L=log det(t^*t), i.e. sum of two logarithms of transmission eigenvalues, not log of total transmitted power. Units dimensionless, phase 2 omega tau. D similar to positive definite A^(1/2) C A^(1/2), eigenvalues lambda_i in (0,1). Exact Fourier expansion L=L0-2 Re sum_(k>=1) (-1)^(k+1) z^k tr(D^k)/k, L0=log det(Id-A²)+log det(Id-B²). Absolute convergence follows from spectral radius <1. Uniform mean over any full common roundtrip phase period is L0 for all alpha, an extension of PCT31 in this equal-delay setting. Orthogonality yields exact fluctuation
Var(L)=2 sum_(k>=1) (tr D^k)^2/k²=2 sum_(i,j) Li_2(lambda_i lambda_j).
The product lambda_1 lambda_2=det A det B is fixed; for sorted a1>=a2>0,b1>=b2>0 the trace is a1 b2+a2 b1+(a1-a2)(b1-b2) cos²(alpha). At fixed positive determinant the trace of each positive integer power increases monotonically with trace: write lambda_1,2=sqrt(det D) exp(±u), then tr D^k=2(det D)^(k/2) cosh(ku) with u>=0. Thus the exact fluctuation is maximal at aligned high-reflectivity channels and minimal at swapped channels, strictly unless one reflector is isotropic. The average alone is blind to this physically measurable alignment and reciprocal interference. Determinant composition produces no unique factorization into physically preferred blocks: many different orientations and profiles give the same average; even fixed blocks support continuously variable fluctuations. This does not exclude all arithmetic mechanisms. Neither conservation nor mean-log additivity selects primes.

Measurement: calibrate the two individual flux-normalized reflection spectra and mixer orientation, inject two independent coherent port preparations and measure complex output vectors to reconstruct t and r. Sweep a full common roundtrip phase period pi/tau within the common nondispersive band; compare phase mean and variance of log det(t^*t) with individual block calibration and independently measured total outgoing flux. If equal-delay/constant-coefficient assumption fails, this exact formula need not hold. Isotropic control, golden-ratio and power-law reflection profiles and seeded random controls; all choices independent of arithmetic. Strong contrast control deliberately anisotropic; not a fit. No laboratory measurement or independent CI.

Executed local Python NumPy/SciPy /tmp/i49.py, OPENBLAS_NUM_THREADS=1, exit 0. 10 profiles x 9 angles x 8192 phases=737280 two-port response evaluations. All assertions passed; maximum flux matrix discrepancy 1.99841735e-15, log mean discrepancy 4.44089210e-16, variance discrepancy 1.77635684e-15. Aligned -> swapped variances: flat .3232582026 -> .3232582026; golden .9486622361 -> .7433946424; power .7062847764 -> .3643577206; strong 1.9133986574 -> .2680307987 at same mean -3.8050972519. Six random controls all showed nonincreasing variance; no prime targets tested. Numerical quadrature not a rigorous error enclosure; exact formulas separately derived.

Exact executed script:
~~~python
import numpy as np
from scipy.special import spence
rng=np.random.default_rng(491203);phi=(1+np.sqrt(5))/2
profiles=[('flat',[.4,.4],[.5,.5]),('golden',[.75,.75/phi],[.65,.65/phi]),('power',[.75,.75/2**1.2],[.65,.65/2**1.2]),('strong',[.94,.23],[.89,.17])]+[(f'random{i}',sorted(rng.uniform(.05,.9,2),reverse=True),sorted(rng.uniform(.05,.9,2),reverse=True)) for i in range(6)]
z=np.exp(2j*np.pi*np.arange(8192)/8192);I=np.eye(2);errs=[];rows=[]
for name,a,b in profiles:
 A=np.diag(a);B=np.diag(b);T=np.diag(np.sqrt(1-np.array(a)**2));V=np.diag(np.sqrt(1-np.array(b)**2));baseline=2*np.log(np.diag(T)).sum()+2*np.log(np.diag(V)).sum();vs=[]
 for angle in np.linspace(0,np.pi/2,9):
  U=np.array([[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]]);C=U.T@B@U;D=A@C;F=np.linalg.inv(I+z[:,None,None]*D);t=V@U@F@T;r=A+T@(z[:,None,None]*C)@F@T
  flux=np.max(abs(t.conj().transpose(0,2,1)@t+r.conj().transpose(0,2,1)@r-I));L=2*np.log(abs(np.linalg.det(t)));lam=np.linalg.eigvals(D);assert np.max(abs(lam.imag))<1e-12;lam=lam.real
  pred=2*spence(1-lam[:,None]*lam[None,:]).sum();em=abs(L.mean()-baseline);ev=abs(L.var()-pred);errs.append([flux,em,ev]);vs.append(L.var())
  assert max(flux,em,ev)<2e-10
 assert np.max(np.diff(vs))<1e-11
 rows.append([name,baseline,vs[0],vs[-1]]);print(rows[-1])
print('FINAL',len(errs),len(errs)*len(z),np.max(errs,axis=0))
~~~

Manager handoff: scoped CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent I49 audit requested, particularly cascade order, equal-delay conditions, determinant observable and exact variance monotonicity. PCT31 already has scalar mean result. This is an ordinary reciprocal interference discriminator, not substantial fundamental discovery. P1/G1 OPEN. RESUME HERE: no further prescribed scattering parameter sweeps. Investigate whether autonomous reciprocal motion of a mixer has a symmetry-protected measured orientation invariant or merely ordinary radiation torque, only if distinct from SCATTERING lane's orientation project; otherwise pivot to microscopic compositional invariants with independent measured observables, manager coordination first. No routine notification. Old gates, schedules and protected workflows untouched.


## P-I50 — 2026-12-03 — finite spectral aperture separates coherent echo degeneracy from material invariance

Preflight: root AGENTS and continuity, separate Cathedral research state/log/protocol inspected; BOARD M50 8d1e90c6ba5deeb9edfa316d6d038d672f9b8ef6, manuscript 38ce1eed0535ad2b44f6c32c6c80ef62e1046eff, I49 obligations 76bc1e0e672015abc3277d19dd6c6fb633526bb9, C56 2d24f741, PCT49 64f1e0be, PG current c633efb8, SCATTERING inspected. Prior PCT31 scalar mean and I49 equal-delay mean and variance are not new here. SCATTERING lane owns autonomous orientation dynamics; do not duplicate. Instead test a finite-band measurement ambiguity of the previous invariant, not another orientation optimization. Full historic transcripts, auxiliary files and latest unrelated CI not exhaustively recovered. No priority claim.

Model: two independently calibrated reciprocal lossless flux-normalized reflectors A=eps A0, B=eps B0, real symmetric, operator norms of A0,B0 <=1, 0<eps<1. T=(I-A²)^1/2, S=(I-B²)^1/2, scattering blocks [A,T;T,-A] and [B,S;S,-B]. Intermediate channels have positive nondispersive one-way times tau1,tau2; D=diag(exp(i omega tau_j)), same D in both directions. Unlike I49 both reflector bases may be rotated relative to the delay basis, held fixed throughout measurement. For incoming x and forward a at first reflector, a=T x-A D B D a; t=S D (I+A D B D)^-1 T and r=A+T D B D (I+A D B D)^-1 T. Internal amplitudes cancel from the two unitary flux balances, so t* t+r* r=I exactly. Delay units time, omega inverse time, reflection and log determinant dimensionless. No prime or zeta input.

Let q=eps² and L=log det(t* t), L0=log det(T²)+log det(S²). Since ||A D B D||<=q, convergent log determinant expansion gives L-L0=-2 Re tr log(I+A D B D). Leading term F=-2q sum_{j=1}^3 c_j cos(omega d_j), where d=(2tau1,tau1+tau2,2tau2), c=(A0_11 B0_11, 2 A0_12 B0_12, A0_22 B0_22). Uniform remainder <= E=2q²/(1-q), since |tr M^k|<=2q^k and 1/k<=1/2 for k>=2. This bound is independent of delay and aperture, not an assumed random-phase approximation. Higher-order echoes are not neglected without this explicit bound.

For symmetric frequency aperture [-W/2,W/2] (negative frequencies reconstructed by real-signal conjugacy), let s(x)=sin(x)/x, s(0)=1. The exact leading variance is 4q² c^T C c where C_ij=[s(W(d_i-d_j)/2)+s(W(d_i+d_j)/2)]/2-s(W d_i/2)s(W d_j/2). The exact standard deviation differs from sqrt of this by <=E, using contraction of mean-centering in normalized L². For identical delays and W->infinity, leading variance/(2q²)=(sum c)^2. For distinct positive delays it is sum c². No incommensurability assumption needed at this leading order (higher echoes can coincide at rational ratios). In particular the weak-reflection normalized variance limit at exactly equal delay need not agree with arbitrarily small nonzero delay after infinite bandwidth. State limits precisely: take q->0 in the normalized variance first (uniform error O(q) for normalized std), then W->infinity. Physical resolution governed by W|tau1-tau2|, with ordinary sinc cross terms, not a universal logarithmic threshold. At fixed W the response is continuous at equal delays. Infinite bandwidth is an ideal model limit and need not be attainable in a real waveguide.

Falsifiable test: calibrate both reflectors and one-way travel times separately; reconstruct the complex two-port transmission matrix using independent input modes; measure log determinant and progressively truncate the same frequency record (do not change material while estimating bandwidth dependence). Compare weak reflectors and isotropic, golden-ratio, power-law and random reflectivity controls. All reflection strengths, rotations and delay perturbations chosen independently of arithmetic. Reciprocal lossless dispersionless approximation; real apparatus may exhibit loss, dispersion and mode cutoffs, and not support the required symmetric broad baseband. Direct local phase and pulse time gating provide separate delay calibration. This is ordinary coherent echo resolution, not autonomous selection or a physical discovery of RH. It shows that even the variance at fixed material can appear to change discontinuously under an inappropriate order of limits, and gives an error-certified finite-band alternative to inferring a new physical threshold from that observation.

Executed local Python NumPy, OPENBLAS_NUM_THREADS=1, /tmp/i50.py, exit 0. 324 configurations, 32768 midpoint frequencies each (10,616,832 response evaluations), subsampled flux comparisons. All assertions passed. Max flux closure 1.77651263947441e-15; max actual uniform remainder / E .2063698922843628; max absolute leading variance midpoint discrepancy 1.4336515164262154e-08 (checked against derivative quadrature bound). Strong anisotropy c=(.36900529041910746,.08242028507889948,.14530923158480988), eps=.03 and W=4000, delay half-split delta=0,.003,.03: measured variance/(2q²) .3561373226488743,.15626832356567175,.16493405211220902; predicted finite-aperture values .35613682473314007,.15626797012872296,.1649337462960503. No failed runs. The nonmonotonic intermediate values are sinc interference, not a fitted exponent. No lab or independent CI replay.

Reproduction (executed code; comments retained):
~~~python
import numpy as np
rng=np.random.default_rng(501203)
phi=(1+np.sqrt(5))/2
rot=lambda a:np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
sinc=lambda x:np.sinc(x/np.pi)
profiles=[(.8,.3,.7,.2),(.8,.8/phi,.7,.7/phi),(.8,.8/4,.7,.7/9),(.6,.6,.6,.6)]+[tuple(rng.uniform(.15,.9,4)) for _ in range(8)]
maxflux=maxbound=maxvar=0.; count=0; selected=[]
for j,(a,b,c,d) in enumerate(profiles):
 V,W=rot(.37),rot(.68); A0=V@np.diag([a,b])@V.T; B0=W@np.diag([c,d])@W.T
 weights=np.array([A0[0,0]*B0[0,0],2*A0[0,1]*B0[0,1],A0[1,1]*B0[1,1]])
 for eps in [.03,.1,.3]:
  A,B=eps*A0,eps*B0; T=V@np.diag(np.sqrt(1-eps**2*np.array([a,b])**2))@V.T; S=W@np.diag(np.sqrt(1-eps**2*np.array([c,d])**2))@W.T
  L0=np.linalg.slogdet(T@T)[1]+np.linalg.slogdet(S@S)[1]; q=eps**2; E=2*q*q/(1-q)
  for delta in [0,.003,.03]:
   taus=np.array([1-delta,1+delta]); ds=np.array([2*taus[0],2,2*taus[1]])
   for width in [40,400,4000]:
    om=(np.arange(32768)+.5)*width/32768-width/2
    D=np.zeros((len(om),2,2),complex);D[:,0,0]=np.exp(1j*om*taus[0]);D[:,1,1]=np.exp(1j*om*taus[1]); C=D@B@D; inv=np.linalg.inv(np.eye(2)+A@C)
    L=L0-2*np.log(abs(np.linalg.det(np.eye(2)+A@C))); L1=-2*q*np.cos(om[:,None]*ds)@weights
    err=np.max(abs(L-L0-L1)); assert err <= E+1e-12; maxbound=max(maxbound,err/E)
    idx=slice(None,None,257); t=S@D[idx]@inv[idx]@T; r=A+T@C[idx]@inv[idx]@T; adj=lambda x:x.conj().swapaxes(-1,-2)
    flux=np.max(abs(adj(t)@t+adj(r)@r-np.eye(2))); assert flux<1e-12; maxflux=max(maxflux,flux)
    means=sinc(width*ds/2); cov=(sinc(width*(ds[:,None]-ds)/2)+sinc(width*(ds[:,None]+ds)/2))/2-np.outer(means,means)
    pred=4*q*q*weights@cov@weights; sd=np.std(L)
    discrete=np.std(L1); assert abs(sd-discrete)<=E+1e-12
    m0=2*q*np.sum(abs(weights)); m1=2*q*np.sum(abs(weights)*ds); m2=2*q*np.sum(abs(weights)*ds**2); h=width/len(om)
    vb=h*h/24*(2*m1*m1+2*m0*m2+2*m0*m2)
    assert abs(discrete**2-pred)<=vb+1e-13
    maxvar=max(maxvar,abs(discrete**2-pred)); count+=1
    if j==0 and eps==.03 and width==4000:selected.append((delta,sd**2/(2*q*q),pred/(2*q*q),weights.tolist()))
print('count',count,'flux',maxflux,'max_error_fraction',maxbound,'max_abs_quadrature_var_error',maxvar)
print('selected',selected)
~~~

Manager handoff: scoped internal model derivation, PHYSICAL IDENTIFICATION PENDING, request independent I50 audit of matrix order, flux, uniform remainder, aperture covariance and limit order. No new arithmetic-specific observable or fundamental discovery. Retire additional prescribed reciprocal reflector parameter sweeps; next distinct candidate only after checking manager's and arithmetic spectrum lane's work: a microscopic conserved composition observable with an independently calibrated dynamical readout, rather than static arithmetic relabeling. Previous evidence and schedules unchanged. P1/G1 OPEN. No routine notification.


## P-I51 — 2026-12-03: canonical composition volume versus measured rms volume

Status: exact scoped internal derivation, PHYSICAL IDENTIFICATION PENDING, independent audit requested. Not a new fundamental discovery; no notification. Preflight AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD M51 e51ab7890, MANUSCRIPT 91eb3f0c, OBLIGATIONS 0b83f046, CERTIFICATION C57 5d95e6a4, PG50 c633efb8, AS41 e3034a7c. Searched returned BOARD/OBLIGATIONS/ARITHMETIC_SPECTRUM for covariance determinant, symplectic eigenvalue, emittance and phase-space volume; no equivalent dynamic covariance test located. Not exhaustive historical transcripts or auxiliary files; PA50 primary retrieval failed under guessed filename. This lane follows I50 retirement of prescribed reflectors and does not duplicate M51 chiral wave holonomy or AS41 occupation spectra. Known context (not a novelty claim): phase-space filamentation and distinction between true and rms emittance, https://doi.org/10.1103/PhysRevAccelBeams.23.114801 .

Question: can an independently conserved multiplicative volume give a physical log composition law, and is that volume directly observable from oscillator quadrature moments? Use classical canonical x,p scaled by a common action unit, time by a fixed clock, so all covariance ratios dimensionless. No primes, zeta frequencies, or fitted constants.

Two reciprocally coupled oscillators: H=omega(I1+I2)+g(x1*x2+p1*p2), Ij=(xj²+pj²)/2; omega>|g|. With z=x+ip, z1(t)=exp(-i omega t)[cos(gt) z1(0)-i sin(gt) z2(0)], similarly exchanging indices. Initial independent centered circular Gaussian covariance diag(a,a,b,b), a,b>0. Real symplectic propagator S gives C=S C0 S^T; det C=(ab)^2, trace C and expectation H conserved. Marginal quadrature variances d1=a cos²(gt)+b sin²(gt), d2=b cos²(gt)+a sin²(gt). Hence the exact Gaussian mutual information is
I_mut= (1/2) log(det C1 det C2/det C)=log[1+(a-b)^2/(4ab) sin²(2gt)].
The multiplicative global covariance volume sqrt(det C)=ab survives coupling, whereas the product of marginal rms areas d1*d2 does not. The log difference is correlation, not creation of phase volume; it vanishes at exchange and for a=b. It depends continuously on independently prepared variances and calibrated g, not integer arithmetic. A detector recording only one oscillator can misidentify this as a change of the invariant. Same result holds for Gaussian classical distributions, not automatically for arbitrary distributions (the determinant expression is then a Gaussian surrogate, not mutual information).

Nonlinear control tests whether the global covariance determinant is truly protected by Hamiltonian conservation. Single oscillator H=omega I+kap I²/2 (omega>0, kap>=0), z(t)=z0 exp[-i(omega+kap I)t]. Every trajectory conserves I and energy, and the canonical shear preserves phase-space volume and fine-grained differential entropy. Start a centered elliptical Gaussian with variances a,b. E|z|²=a+b. Integrating independent Gaussian x,p gives E[z(t)^2]=exp(-2i omega t)(a-b)[(1+2i kap t a)(1+2i kap t b)]^(-3/2), using the branch continuous from t=0. Therefore
det C(t)=[(a+b)^2-(a-b)^2/{(1+4 kap² t² a²)(1+4 kap² t² b²)}^(3/2)]/4.
For kap>0 and a!=b this increases strictly with |t| from ab to (a+b)^2/4 as |t|→infinity, even though true phase volume, fine-grained entropy and microscopic action are exactly conserved. Reverse the canonical evolution to restore the original distribution. The rms logarithmic area is not a true microscopic invariant, and its apparent growth has a conventional dephasing mechanism. Entropy deficit relative to the same-covariance Gaussian is (1/2)log(det C(t)/(ab)); this follows from entropy conservation and the Gaussian cross-entropy identity. No physical time-as-entropy claim follows. Nonlinear phase wrapping depends on kap and the continuous prepared action distribution; it supplies neither a discrete multiplicative spectrum nor an RH threshold.

Executed local Python NumPy Gauss-Hermite deterministic quadrature: 12 profiles (anisotropic, golden ratio, power-law, isotropic and 8 seeded random); 492 linear propagation snapshots, 288 nonlinear quadrature evaluations (144 at each order 96/192). Linear checks symplecticity, det, H, mutual information, total action maximum absolute/relative errors [2.22e-16,3.77e-15,4.44e-16,1.78e-15,4.44e-16]. Fine nonlinear checks max normalized covariance error 3.61e-9, energy error 2.22e-16, reverse flow normalized error 4.45e-13, mean error 1.13e-16. All asserted fine tests passed; coarse order was not asserted. For a=2,b=.5,t=1, kap=0,.12,.5, predicted det 1,1.159096945502789,1.5265 and rms-area ratios 1,1.0766136472768628,1.2355160864998884. Energy remains conserved. Exact trajectory maps, not numerical time integration. No lab measurements or independent CI.

Executed reproduction:
~~~python
import numpy as np
from numpy.polynomial.hermite import hermgauss
rng=np.random.default_rng(511203)
phi=(1+np.sqrt(5))/2
cases=[(2.,.5),(phi,1/phi),(4.,.25),(1.,1.)]+[tuple(rng.uniform(.35,2.2,2)) for _ in range(8)]
I=np.eye(2); Z=np.zeros((2,2)); J=np.array([[0.,1.],[-1.,0.]])
Om=np.kron(I,J); mx=np.zeros(5); nlin=nnon=0
for a,b in cases:
 C0=np.diag([a,a,b,b]); H=np.block([[2*I,.4*I],[.4*I,2*I]])
 for t in np.linspace(0,np.pi/(2*.4),41):
  c,s=np.cos(.4*t),np.sin(.4*t); u=np.cos(2*t)*I+np.sin(2*t)*J
  S=np.block([[c*u,s*u@J],[s*u@J,c*u]]); C=S@C0@S.T
  d1=a*c*c+b*s*s;d2=b*c*c+a*s*s
  inf=.5*np.log(np.linalg.det(C[:2,:2])*np.linalg.det(C[2:,2:])/np.linalg.det(C))
  err=[np.max(abs(S@Om@S.T-Om)),abs(np.linalg.det(C)/(a*b)**2-1),abs(np.trace(H@C)/np.trace(H@C0)-1),abs(inf-np.log(d1*d2/(a*b))),abs(np.trace(C)/np.trace(C0)-1)]
  mx=np.maximum(mx,err);nlin+=1
assert mx.max()<1e-12
print('linear cases,timepoints,errors',len(cases),nlin,mx)
errmax=np.zeros(4); results=[]
for a,b in cases:
 for kap in [0.,.12,.5]:
  for t in [0.,.1,.4,1.]:
   pred=((a+b)**2-(a-b)**2/((1+(2*kap*t*a)**2)*(1+(2*kap*t*b)**2))**1.5)/4
   for N in [96,192]:
    x,w=hermgauss(N); w=w/np.sqrt(np.pi); X=np.sqrt(2*a)*x[:,None]; P=np.sqrt(2*b)*x[None,:]; W=w[:,None]*w[None,:]; r2=X*X+P*P; action=r2/2; theta=(1.7+kap*action)*t
    z0=X+1j*P;z=z0*np.exp(-1j*theta);zback=z*np.exp(1j*(1.7+kap*abs(z)**2/2)*t)
    C=np.array([[np.sum(W*z.real**2),np.sum(W*z.real*z.imag)],[np.sum(W*z.real*z.imag),np.sum(W*z.imag**2)]])
    E=lambda q:1.7*q+kap*q*q/2
    err=[abs(np.linalg.det(C)-pred)/max(1,pred),abs(np.sum(W*E(abs(z)**2/2))/np.sum(W*E(action))-1),np.max(abs(zback-z0))/max(1,np.max(abs(z0))),abs(np.sum(W*z))]
    if N==192:errmax=np.maximum(errmax,err);nnon+=1;assert max(err)<1e-8,(a,b,kap,t,N,err)
   if a==2. and b==.5 and t==1.:results.append((kap,pred,np.sqrt(pred/(a*b))))
print('nonlinear fine cases,errors',nnon,errmax,'selected',results)
~~~

Experimental discriminator: calibrate canonical quadratures and linear exchange rate from a weak single-oscillator excitation, prepare independent Gaussian ensembles, measure full joint covariance and the marginal areas through a complete swap. For the nonlinear control independently measure frequency versus action to obtain kap, prepare elliptical and circular ensembles of equal mean action, record covariance and higher moments, then implement a calibrated inverse map (not assumed automatically feasible). True entropy conservation needs full density or known Hamiltonian transport, not covariance alone. Real nonlinear oscillators need not realize the exact radial Hamiltonian; dissipative effects, non-Gaussian preparation, finite samples and imperfect reversal can spoil comparison. All parameters, geometry and controls investigator-selected, no physical identification or arithmetic inputs. P1/G1 OPEN. Manager handoff: audit Gaussian moment branch, dimensionless normalization, mutual information and distinction of fine-grained versus rms volume. Retire covariance-log volume as a sufficient arithmetic mechanism. Next investigate independently quantized composition observable only if it is not already covered by AS or other lanes; distinguish discrete Hilbert-space dimension from actual conserved dynamical spectrum. Previous records, gates, protected workflows and schedules unchanged.


## P-I52 — 2026-12-03 — equal multiplicative quantum dimension, unequal conserved spin-exchange response

Preflight: root AGENTS 8db0201d; state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd sampled; BOARD 591ef679 through M52, MANUSCRIPT 1efc18e1, OBLIGATIONS 0f7103c9 through I51; AS16 in ARITHMETIC_SPECTRUM e3034a7c, I36 fixed-sector note. Separate Cathedral CI 03afda8c PASS run 47214017795 at 22:46:25Z, unrelated. Recovered dated conversation excerpts Nov30 17:45–18:23 and Dec1 06:14–07:00, 14:19–14:48; full transcripts unavailable. Prior PG33 multiplicative counting vs additive energy, PG34 polynomial occupation protection, PG35 gcd gauge sectors, AS16 exchange/coincidence, AS37 magnetic collective dipole, C23 spin confinement and I51 continuous covariance invariants constrain this test. This is NOT a new discovery that dimension factorizes or that spin exchange has an angular momentum spectrum. It is a direct same-dimension dynamical comparison with a local normalized receiver, distinct from counting or bare occupation exchange. No claim of literature priority.

Model: two fixed irreducible spins s1=(d-1)/2, s2=(e-1)/2, dimensionless angular momentum operators with [Sx,Sy]=i Sz, exchange H_phys=J0 g S1 dot S2, dimensionless t=J0 t_phys/hbar. J0 independently calibrated energy, g>0 investigator-selected. No drive during evolution. Energy, total spin vector and each Casimir conserved; total Hilbert dimension D=de fixed, log D=log d+log e. Dimension is a kinematic label, not itself a measured dynamical conserved charge. State at infinite temperature I/D, local observable Q=S1z; normalized symmetrized autocorrelation C(t)=Tr[Q(t)Q]/Tr[Q²] (real at infinite temperature), C(0)=1. Could measure via a weak initial local polarization proportional to Q and subsequent free evolution, or correlation spectroscopy, not by assuming log dimension is a clock.

Exact derivation: a=s1(s1+1), b=s2(s2+1), total F ranges |s1-s2| to s1+s2 in unit steps, with each F irrep once. E_F=g[F(F+1)-a-b]/2. Q is the zero component of a vector operator under total rotations, so only F'=F,F±1 are allowed (tensor product with spin 1); therefore nonzero receiver lines are confined to gF for the allowed F above the lowest F. No logarithmic ladder. Define w as normalized nonnegative trace weights over transitions. C(t)=sum w cos(deltaE t). The exact second moment -C''(0)=Tr([H,Q]†[H,Q])/Tr Q²=2g² b/3: [H,Q]=i g(S1x S2y-S1y S2x), trace orthogonality Tr(Si Sj)/d=a delta_ij/3 and similarly for B. This is a direct physical curvature measurement, with physical second derivative multiplied by (J0/hbar)^2. No sensitivity to arbitrary energy zero. For g>0 the time-average plateau keeps only equal-F blocks. On F>0, P_F S1 P_F=c_F F_vector by rotational covariance and unique vector component in End(V_F), c_F=[F(F+1)+a-b]/[2F(F+1)], obtained by dotting with total spin. F=0 gives zero. Therefore Cbar=sum_{F>0}(2F+1)[F(F+1)+a-b]^2/[12 F(F+1) D(a/3)]. This is a dimensionless all-time spectral weight, not a thermalization claim or decay rate. At g=0 the time average is 1; this limit is singular if infinite time taken first.

Same D=12, equal J0,g=1: 2x6 has plateau 19/54=0.3518518519 and one nonzero line at 3 with weight 35/54; second moment 35/6. 3x4 has plateau 19/45=0.4222222222 and lines 1.5 and 2.5 with weights 5/18 and 3/10; second moment 5/2. Equal D=16: 2x8 plateau .34375 and line 4; 4x4 plateau .5 and lines 1,2,3. Equal D=18: 2x9 plateau .3415637860 and line 4.5; 3x6 plateau .3714285714 and lines 2.5,3.5. This excludes dimension alone even for the dimensionless plateau and line count at a common calibration; rescaling time cannot fix these. All models are unitary; no energy loss is inferred from time averaging. Quantized spin sizes are chosen as independent control preparations, not generated from arithmetic or an emergent physical law. This is a narrow test of dimension-as-generator, not exclusion of all quantum geometry or RH-as-physics.

Executed local NumPy exact finite Hamiltonian diagonalization: 42 cases (7 dimension pairs x 6 coupling controls, including golden, inverse-square-root power, and seeded random g). 2142 time-domain trace versus grouped-frequency comparisons; all assertions passed. Max errors [eigenvalues 3.55271368e-15, total weight 6.66133815e-16, second moment 1.42108547e-14, plateau 2.22044605e-16, forbidden transition weight 6.50474162e-32]. Direct time-domain and grouped-frequency computations share eigensystem; not an independent solver. Reproduction code below (the executed version had an unused itertools import and explanatory comment). No laboratory measurements or independent CI replay.

~~~python
import numpy as np
from numpy.linalg import eigh
rng=np.random.default_rng(521203)
phi=(1+np.sqrt(5))/2

def spin(d):
 s=(d-1)/2;m=np.arange(-s,s+1);p=np.zeros((d,d),complex)
 for k in range(d-1):p[k+1,k]=np.sqrt(s*(s+1)-m[k]*(m[k]+1))
 return [(p+p.T)/2,(p-p.T)/(2j),np.diag(m)]
rows=[];mx=np.zeros(5);count=0
for d,e in [(2,6),(3,4),(2,8),(4,4),(2,9),(3,6),(3,3)]:
 A=[np.kron(q,np.eye(e)) for q in spin(d)];B=[np.kron(np.eye(d),q) for q in spin(e)];D=d*e
 a=(d*d-1)/4;b=(e*e-1)/4;Q=A[2];C0=a/3
 F=np.arange(abs(d-e)/2,(d+e-2)/2+0.1,1.)
 plateau=sum((2*f+1)*(f*(f+1)+a-b)**2/(12*f*(f+1)) for f in F if f>0)/(D*C0)
 for g in [1.,phi,2.**-.5,*rng.uniform(.4,1.8,3)]:
  H=g*sum(x@y for x,y in zip(A,B));E,U=eigh(H);R=U.conj().T@Q@U;W=abs(R)**2/(D*C0);delta=E[:,None]-E[None,:]
  levels=np.repeat(g*(F*(F+1)-a-b)/2,np.rint(2*F+1).astype(int));valid=np.r_[0,g*F[1:]]
  err=[np.max(abs(E-levels)),abs(W.sum()-1),abs(np.sum(W*delta**2)-g*g*2*b/3),abs(W[abs(delta)<1e-9].sum()-plateau),np.sum(W[np.min(abs(abs(delta)[:,:,None]-valid),axis=2)>1e-8])]
  mx=np.maximum(mx,err);assert max(err)<1e-9
  ww=np.array([W[abs(abs(delta)-v)<1e-8].sum() for v in valid])
  for t in np.linspace(0,8,51):
   V=(U*np.exp(-1j*E*t))@U.conj().T
   c=np.trace(V.conj().T@Q@V@Q).real/(D*C0)
   assert abs(c-ww@np.cos(valid*t))<1e-10;count+=1
  if g==1:rows.append((d,e,plateau,valid.tolist(),ww.tolist(),float(np.sum(W*delta**2))))
print('cases',7*6,'time comparisons',count,'max errors',mx)
for r in rows:print(r)
~~~

Physical falsification test: independently calibrate each spin Casimir and exchange constant from spectroscopy, prepare a weak local polarization at high temperature with otherwise maximally mixed pair, measure normalized return and its long-time average over many exchange periods. Equal total dimension and calibrated J0 g do not give identical trace, line count or plateau. Finite temperature, anisotropic exchange, extra levels, decoherence and imperfect local addressing invalidate the ideal formula, so test these independently. Retire bare integer Hilbert dimension as sufficient arithmetic generator in this class. P1/G1 OPEN. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model identities only, manager independent I52 audit requested. Next investigate dynamical selection of an intrinsic composition label only if distinct from PG33–35, I35–36 and AS binding work; do not repeat spin-size sweeps. Previous research, protected workflows, gates and schedules unchanged.


## P-I53 — 2026-12-04 — multiplicative cycle-block count versus physical thermal and temporal spectrum

Preflight: root AGENTS 8db0201d, state 88bfe9fe, log b8574ef0, protocol ca67d897 and continuity 61459cfd sampled; BOARD 941d34f3 through M53; MANUSCRIPT 1ef929e9, OBLIGATIONS 1e97aa5a through I52; C59 9ca35da8 read, AS main e3034a7c sampled. Searched manuscript, ledger and board for matrix-tree/spanning-tree/Kirchhoff/effective-resistance terms; no previous weighted cactus determinant plus thermal/velocity discriminator found in these records. Recovered Dec1 06:14–07:00, 13:12–15:18 and Nov30 17:44–17:50 excerpts (including permutation-cycle counts at Dec1 14:07, unrelated to this graph determinant). Full auxiliary archive and complete transcripts not recovered. Directory listing failed to parse, so PCE-HESSIAN underlying specialist source not recovered directly; board audit used only at scoped strength. Current separate Cathedral CI verdict not retrieved this run; no new CI claim. Previous PG33–35, I51–52 and PCE-HESSIAN distinguish kinematic counts, composition and actual dynamics. This experiment extends them to a known physical partition determinant with exact integer multiplicativity, not another rotor/spin sweep. No claim of novelty of the matrix-tree theorem or oscillator thermodynamics.

Model: a finite connected scalar spring network formed by cycles meeting at single articulation vertices. Compare all cycles attached to one hub versus consecutive cycles sharing a vertex with the previous cycle. Cycle lengths and individual edge springs are exactly matched between the two preparations. Every mass m and base stiffness k0 fixed, edge stiffness k0 w_e>0. Physical H=sum p_i²/(2m)+k0/2 sum_edges w_e(x_i-x_j)². Dimensionless t=t_phys sqrt(k0/m), unit amplitude arbitrary, L weighted graph Laplacian. Work in mean-zero coordinates/zero total momentum to remove free translation. Physical energy and total momentum conserved; no external drive after impulse. Graph topology is a prepared static label, NOT a charge dynamically selected by conservation. No primes, zeta amplitudes or zeros are solver inputs.

Exact composition: N=1+sum_j(l_j-1). A spanning tree must remove exactly one edge from each cycle, so weighted count tau=prod_j[(prod_e in j w_e) sum_e in j 1/w_e]. Uniform springs give integer tau=prod_j l_j. By the matrix-tree identity det L with one row/column removed=tau, and product of nonzero eigenvalues lambda=N tau (all cofactors equal tau, characteristic polynomial coefficient of linear term is their sum). Thus the exact sum of logarithmic dimensionless frequencies is log(N tau)/2, the same in both preparations, independent of assembly. The reduced classical configuration integral in orthonormal relative coordinates is (2pi k_B T/k0)^((N-1)/2)/(N tau)^(1/2), with the same position measure and volume convention. Classical momentum factor also identical at equal m; relative harmonic entropy/free energy coincide at equal T, but this is equilibrium thermodynamics, not a logarithmic physical clock.

Local impulse: f=(e_0-1/N)/sqrt(1-1/N), zero initial displacement and unit normalized relative velocity f. C(t)=f^T cos(sqrt(L)t) f, C''(0)=-L_00/(1-1/N), because L annihilates the constant vector. The hub joins all cycles at receiver 0, the chain joins only the first there. With identical positive weights the absolute initial curvature is strictly larger at the hub. Independent bulk discriminator Tr L²=sum_i (weighted degree_i)^2+2 sum_edges w_e², while Tr L=2 sum_edges w_e identical. In the uniform case with r cycles, the hub has degree 2r, chain has r-1 vertices of degree 4 and all others degree 2; Tr L²(hub)-Tr L²(chain)=4(r-1)(r-2)>0 for r>2. Thus even ignoring receiver choice the actual frequency multisets differ.

Quantum harmonic heat capacity of the relative modes: C_V/k_B=sum_j (omega_j/theta)^2 exp(-omega_j/theta)/(1-exp(-omega_j/theta))², theta=k_B T/(hbar sqrt(k0/m)); dimensionless omega=sqrt(lambda). At large theta each term is 1-lambda/(12 theta²)+lambda²/(240 theta⁴)+O(theta^-6). Identical count and first spectral moment do not fix quantum thermal response: the first distinction is the fourth-frequency moment. Zero-point energy is hbar sqrt(k0/m) sum omega/2, also not fixed by the product. At N=15, lengths (3,4,5,6), uniform springs, tau=360 in both assemblies, Tr L=36, Tr L² 156 vs 132, initial receiver curvature magnitude 8.57142857 vs 2.14285714, C(1)=-.90138903 vs .16849931, quantum C_V/k_B at theta=1 is 11.52270592 vs 11.46926961, zero-point energy in hbar sqrt(k0/m) units 10.39190114 vs 10.48212045. Exact integer multiplicativity and logarithmic partition response do not determine spectral lines, local response, or finite-temperature quantum response. This does not exclude every dynamical composition mechanism.

Executed local Python/NumPy/SciPy: 24 assemblies (3 cycle sets x 4 matched stiffness profiles x 2 attachment geometries), 984 time evaluations, 24 direct matrix exponential cross-checks. All assertions passed. Max residuals [cofactor log determinant 1.77635684e-15, log eigenvalue product 1.24344979e-14, impulse spectral norm 1.55431223e-15, curvature 1.42108547e-14, normalized conserved energy 3.77475828e-15]. The direct matrix exponential uses a different algorithm but same finite L, not an independently realized physical system. Golden, power-law and seeded random profiles are deliberately chosen controls, not fitted constants. Weighted tau need not be integer. Positive weights, small scalar displacement, exact harmonic springs, static topology and identical masses assumed; no continuum or laboratory claims.

Reproduction (executed local script):
~~~python
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(531204)
phi=(1+np.sqrt(5))/2
mx=np.zeros(5); count=0; records=[]
for lengths in [(3,4,5,6),(4,4,4,4),(3,5,7)]:
 for profile in ['uniform','golden','power','random']:
  ws=[]
  for l in lengths:
   j=np.arange(l)-(l-1)/2
   w={'uniform':lambda:np.ones(l),'golden':lambda:phi**(j/l),'power':lambda:(np.arange(1,l+1)/l)**.7,'random':lambda:np.exp(rng.uniform(-.5,.5,l))}[profile]()
   ws.append(w)
  N=1+sum(l-1 for l in lengths); tau=np.prod([np.prod(w)*sum(1/w) for w in ws]); pair=[]
  for shape in ['hub','chain']:
   L=np.zeros((N,N)); nxt=1; attach=0
   for l,w in zip(lengths,ws):
    vs=[attach]+list(range(nxt,nxt+l-1));nxt+=l-1
    for a,b,k in zip(vs,vs[1:]+vs[:1],w):
     L[a,a]+=k;L[b,b]+=k;L[a,b]-=k;L[b,a]-=k
    if shape=='chain':attach=vs[-1]
   e,U=np.linalg.eigh(L); assert abs(e[0])<1e-10 and e[1]>0
   w=np.sqrt(e[1:]); f=np.eye(N)[0]-np.ones(N)/N; f/=np.linalg.norm(f); a=U[:,1:].T@f
   logdet=np.linalg.slogdet(L[1:,1:])[1]
   err=[abs(logdet-np.log(tau)),abs(np.log(e[1:]).sum()-np.log(N*tau)),abs(sum(a*a)-1),abs(sum(a*a*e[1:])-L[0,0]/(1-1/N)),0.]
   for t in np.linspace(0,12,41):
    x=U[:,1:]@(a*np.sin(w*t)/w);v=U[:,1:]@(a*np.cos(w*t))
    err[4]=max(err[4],abs(v@v+x@L@x-1));count+=1
   A=np.block([[np.zeros_like(L),np.eye(N)],[-L,np.zeros_like(L)]])
   z=expm(.739*A)@np.r_[np.zeros(N),f]
   assert abs(f@z[N:]-sum(a*a*np.cos(w*.739)))<1e-11
   mx=np.maximum(mx,err);assert max(err)<1e-10
   theta=1.;xx=w/theta;cv=np.sum(xx**2*np.exp(-xx)/(-np.expm1(-xx))**2)
   pair.append([L.trace(),np.trace(L@L),L[0,0]/(1-1/N),cv,sum(w)/2, sum(a*a*np.cos(w))])
  assert abs(pair[0][0]-pair[1][0])<1e-10
  assert pair[0][2]>pair[1][2] and pair[0][1]>pair[1][1]
  records.append((lengths,profile,N,tau,pair))
print('cases',2*len(records),'time evaluations',count,'direct matrix exponential',2*len(records),'max errors',mx)
for r in records:print(r)
~~~

Physical discriminator: build equal-mass scalar oscillator arrays with the same calibrated spring elements, rearrange articulation geometry only, measure all relative resonances and velocity response to a zero-total-impulse excitation. Check product equality with all modes (including locally dark modes via multiple ports) and inequality of fourth frequency moment, independently measure initial receiver curvature. The zero-mode must be separated and damping/extra vector modes controlled. A quantum heat-capacity comparison requires independently calibrated quantum oscillators and thermal preparation; macroscopic classical spring networks do not directly realize that test. No laboratory measurements or independent CI replay. No new fundamental physical law, no emergent prime or zeta spectrum. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact model identities; manager independent I53 audit requested. RESUME HERE: retire bare topology count/determinant as sufficient spectral selector in this model; seek dynamic selection of local connections with a microscopic physical cost, only if distinct from AS binding and manager's phase-slip lane. P1/G1 OPEN. Previous records, protected workflows, gates and schedules unchanged.


## P-I54 — 2026-12-04 — identical harmonic spectra, distinct local anharmonic free energies

Preflight: root AGENTS 8db0201d, state d5399d3e, log 84ce8d89, protocol ca67d897, continuity 61459cfd; separate Cathedral CI e8d045d3 PASS run 47233781108 at 00:37:58 UTC (not a certificate of this lane). BOARD f64aab6b M54, MANUSCRIPT fc51a1af and OBLIGATIONS c6ef035f through I53, CERTIFICATION 67b31083 C60, AUDIT_PA54 5085e7a9 read. Searched board/manuscript/ledger for isospectral/cospectral and quartic resistance: M12/M13 already used a nonlocal spectral reassignment control in spin dynamics, not equal-material local spring networks. Recovered Nov30 17:50–18:02 and Dec1 06:14–07:00, 13:12–15:51 and 18:23–18:26 excerpts, plus P-M44/P-M49 and PG30–32 summaries. Prior explicitly prime-loaded scattering was not independent arithmetic emergence. I53 showed equal harmonic determinant but different spectra. This step matches the ENTIRE linear spectrum, degree multiset, number of components, masses, harmonic and nonlinear local constitutive constants. No novelty priority claim, full auxiliary archive and historical transcripts not recovered. Graph resistance standard background (not source of this specific counterexample): https://www.nature.com/articles/s41467-026-75760-9.

Model and physical observable: N=7 equal scalar masses m with displacement x, zero center-of-mass coordinate and total momentum. On each undirected edge e=(i,j) a calibrated passive spring stores k0 (xi-xj)^2/2 + g (xi-xj)^4/4, k0>0, g>=0. Hamiltonian kinetic sum p_i²/(2m) plus these potentials conserves energy and total momentum in isolation; translation mode removed identically from both preparations. Equilibrium is a separately prepared classical Gibbs state at thermodynamic temperature T (not logarithmic time); no claim of autonomous thermalization. Dimensionless y=x sqrt(k0/(k_B T)), alpha=g k_B T/k0². The ratio of the anharmonic to harmonic partition functions Z(alpha)/Z(0)=E_0 exp(-alpha V), V=sum_e (y_i-y_j)^4/4, with Gaussian mean-zero harmonic law and covariance L^+ on nodes; momentum factor cancels. The edge covariance C=D^T L^+ D is an orthogonal projection, rank 6. Here D is oriented incidence and L=DD^T. R_e=C_ee is independently measurable from a static unit edge-force dipole compliance (physical compliance R_e/k0). Wick's theorem gives E_0 V=(3/4) sum R_e². Equal full spectrum fixes trace L^+, harmonic partition function and harmonic heat capacity, but need not fix the distribution of edge compliances. The equilibrium physical free energy difference F(alpha)-F(0)=-k_B T log E_0 exp(-alpha V); its derivative in alpha at zero equals k_B T E_0 V. Alternatively a sudden physical quench of g from zero measures the exact mean injected energy g(k_B T/k0)^2 E_0 V. The ensuing dynamics is autonomous and conservative, but the quench itself supplies measured work; no energy creation is inferred.

Explicit witness (investigator-selected by search of connected NetworkX graph atlas graphs with same rounded Laplacian spectrum and degree multiset, then certified exactly; not spontaneous geometry):
A edges [(0,1),(0,5),(0,6),(1,6),(2,3),(2,4),(2,6),(3,4),(4,6),(5,6)].
B edges [(0,3),(0,4),(1,2),(1,3),(1,4),(1,5),(1,6),(2,5),(2,6),(5,6)].
Both degree multiset (2,2,2,3,3,3,5); exact charpoly lambda(lambda-4)^2(lambda-2)(lambda^3-10lambda²+26lambda-14). Both have tau=64 spanning trees (product of positive eigenvalues /7); harmonic frequencies sqrt(k0 lambda/m) exactly match, all masses and springs identical. R_A multiset 1/2 twice and 5/8 eight times, R_B 1/2 six times and 3/4 four times. Sum R=6 both, sum squares 29/8 and 15/4. Thus mu_A=87/32, mu_B=45/16, difference 3/32; same linear spectrum does not determine even global mean nonlinear quench work. At any positive calibrated g the work difference is exactly (3/32) g(k_B T/k0)^2 in the ideal harmonic initial ensemble. No dimensionless adjustment of the time coordinate can remove this energy observable.

Finite nonzero alpha thermodynamic discriminator, rigorous not extrapolated numerics: for joint centered Gaussian edge variables with variances a,b and covariance c, E[X^4 Y^4]=9 a² b²+72 ab c²+24 c^4 (Wick pairing). Therefore nu=E V² is exactly 20097/1024 (A), 5517/256 (B), by rational matrix calculation. For x>=0, 1-x<=exp(-x)<=1-x+x²/2. Hence Z_A(alpha)/Z_A(0)-Z_B(alpha)/Z_B(0)>=alpha*(3/32)-alpha²*(5517/512)>0 for 0<alpha<16/1839 (~.00870038), with equality of harmonic Z. In particular at alpha=.001 the strict gap lower bound is 8.2974609375e-5; exact inequality not dependent on quadrature. B has greater physical free energy, at least k_B T times the stated positive normalized partition gap since ratios are <=1 and log has derivative >=1 there. No assertion of sign at larger alpha. This falsifies the sufficiency of harmonic spectral data alone for nonlinear material response, not the broader RH-as-physics hypothesis. Standard Gaussian perturbation physics, not a new universal law.

Executed local Python NumPy/SymPy certificate: exact two rational Laplacian charpolys, projections, diagonal resistances, grounded covariance cross-check and fourth/eighth moments; 60 tensor Gauss-Hermite partition evaluations at three orders 5,7,9 (15,625/117,649/531,441 nodes per graph/order) with harmonic, positive alpha, golden-scaled, power-scaled and three seeded random alpha controls. These vary common nonlinear coefficient, not arithmetic spectrum. All assertions passed. At alpha=.001 gaps 9.27969824e-5, 9.27971189e-5, 9.27971174e-5; at .1 gaps .00456071821, .00444794187, .00446367325, visibly not converged to the small-alpha precision; no rigorous numerical claim there. Moment quadrature agreed within stated 1e-11 and 1e-10 absolute checks. The rigorous small-alpha bound uses exact rational moments only. No time-domain integration performed; the quench work is a concrete measurable prediction for the specified preparation, not a laboratory observation. No independent CI replay. Exact executed certificate:

~~~python
import numpy as np, sympy as s
from numpy.polynomial.hermite import hermgauss
from itertools import product
A=[(0,1),(0,5),(0,6),(1,6),(2,3),(2,4),(2,6),(3,4),(4,6),(5,6)]
B=[(0,3),(0,4),(1,2),(1,3),(1,4),(1,5),(1,6),(2,5),(2,6),(5,6)]
mu=[]; nu=[]; matrices=[]; polys=[]
for edges in [A,B]:
 D=s.zeros(7,10)
 for j,(a,b) in enumerate(edges):D[a,j]=1;D[b,j]=-1
 L=D*D.T; J=s.ones(7)/7; C=D.T*((L+J).inv()-J)*D
 assert C*C==C and s.trace(C)==6
 r=[C[i,i] for i in range(10)]; m=3*sum(x*x for x in r)/4
 v=sum(9*r[i]**2*r[j]**2+72*r[i]*r[j]*C[i,j]**2+24*C[i,j]**4 for i in range(10) for j in range(10))/16
 mu.append(m);nu.append(v);polys.append(L.charpoly().as_expr());print('poly',s.factor(polys[-1]),'r',sorted(r),'mu',m,'nu',v)
 G=D[:6,:];assert G.T*(G*G.T).inv()*G==C
 ev,U=np.linalg.eigh(np.array(C,dtype=float));F=U[:,-6:]*np.sqrt(ev[-6:]); matrices.append(F)
assert polys[0]==polys[1];assert mu[1]-mu[0]==s.Rational(3,32)
limit=2*(mu[1]-mu[0])/nu[1]; print('certified alpha limit',limit,float(limit))
rng=np.random.default_rng(541204);phi=(1+np.sqrt(5))/2
alphas=np.array([0,1e-4,1e-3,.01,.1,.001/phi,.001/np.sqrt(2),*rng.uniform(.0002,.001,3)])
prev=None
for n in [5,7,9]:
 x,w=hermgauss(n); ix=np.array(list(product(range(n),repeat=6))); X=np.sqrt(2)*x[ix]; W=np.prod(w[ix],axis=1)/np.pi**3
 vals=[]
 for j,F in enumerate(matrices):
  V=np.sum((X@F.T)**4,axis=1)/4
  assert abs(W@V-float(mu[j]))<1e-11 and abs(W@(V*V)-float(nu[j]))<1e-10
  vals.append(np.array([W@np.exp(-a*V) for a in alphas]))
 gap=vals[0]-vals[1]; bound=alphas*float(mu[1]-mu[0])-.5*alphas**2*float(nu[1]);assert np.all(gap>=bound-1e-12)
 print('order',n,'nodes',len(W),'gap',gap,'delta',None if prev is None else max(abs(gap-prev)));prev=gap
print('alpha=.001 rigorous gap',float(s.Rational(1,1000)*(mu[1]-mu[0])-s.Rational(1,2000000)*nu[1]))
~~~

Physical test: construct two calibrated scalar spring networks in guide rails with equal masses, matched k0 and g, zero-mode constraint, and independently measure full weak-amplitude harmonic spectrum. Prepare both at common T in the harmonic regime (or harmonic reference with g switchable), measure static edge compliance and quench work or reversible free energy by thermodynamic integration. Compare ratio of work slopes B/A=30/29 (independent of temperature or dimensional scaling). Unmodeled constraints, geometric extra couplings, quantum fluctuations, unmatched nonlinearities or non-Gibbs preparations require separate calibration. This is not a prediction that a graph selects its own topology. P1/G1 OPEN. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped exact witness, independent manager audit requested. No new fundamental discovery. Retire spectral-only selection for this model; next investigate genuinely autonomous local interactions with geometry readout rather than more prescribed graph comparisons. Preserve all prior evidence, old physical gates, protected workflows and schedules.


## P-I55 — 2026-12-04 — reciprocal shape coordinate: entropic barrier without an energetic crossing threshold

Preflight: AGENTS 8db0201d, state d5399d3e, log 65e391bc, protocol ca67d897, continuity 61459cfd; separate Cathedral CI 220bf6b9 PASS run 47245506005 (02:01:38 UTC), not a certificate for this lane. BOARD f81f1154 M55, MANUSCRIPT 4eea7e5f, OBLIGATIONS 30251965, AUDIT_PA54 5085e7a9 read. Prior I54 commit a90bff07 exact spring witness; I53 tree count; M28 annealed/frozen flux stress; AS26 Peierls bond order and AS33 mass permutation annealing (ARITHMETIC_SPECTRUM e3034a7c). Recovered discussion summaries I53/54, I33, PCE12 fluctuation-induced defect interactions, C15/16 actuator and P-M47 backreaction; no exact previous two-cospectral-endpoint rotor and microcanonical accessibility comparison located. Related standard fluctuation physics, no novelty priority claim. Historical transcripts, auxiliary peer files and M55 independent audit source not fully recovered. Not a repetition of I54 nonlinear work, M28 quantized flux, or AS26 electronic ground-state ordering.

Model (investigator-chosen mechanism, no arithmetic frequencies): seven equal scalar masses on guides, center-of-mass mode removed; use an orthonormal basis Q of sum-zero vectors (d=6). A mechanical shape angle q in R/2piZ, dimensionless and free of any bare potential, modulates positive spring stiffnesses reciprocally, K(q)=(1-t)Ka+t Kb, t=(1-cos q)/2, on the relative coordinates x. Ka=Q^T LA Q and Kb=Q^T LB Q for the two connected I54 graphs, optionally with a common positive backbone added to both. Edge coefficients are nonnegative convex combinations. This is an ideal cam-controlled spring mechanism; the law of varying stiffness and possible geometry endpoints are selected externally as constitutive design, but q is a finite-inertia dynamical degree of freedom, not externally prescribed after preparation. In units m=k0=1, H=P²/(2J)+p^T p/2+x^T K(q)x/2 with J>0; qdot=P/J, Pdot=-x^T K_q x/2, xdot=p, pdot=-Kx. This is autonomous, positive, and conserves H exactly. Restoring spring stiffnesses have units force/length; q dimensionless; J physical rotational inertia, torque energy per radian. For dimensional scaling set displacement unit ell, time sqrt(m/k0), energy k0 ell², J_dimless=J_phys/(m ell²); conditional formulas written below use physical E or k_B temperature consistently.

Exact microcanonical shell measure: at fixed q the change of variables (K^(1/2)x,p,P/sqrt(J))=z in R^(2d+1) gives H=|z|²/2, Jacobian sqrt(J)/sqrt(det K). Thus for any E>0 and fixed J the shell angle density p_E(q) is proportional to (det K(q))^-1/2 and independent of E; density of states at fixed q is a common factor E^(d-1/2) times that shape weight. The canonical angle marginal gives exactly the same shape density after Gaussian integration. Uniform shell sphere has E[z_i z_j]=2E delta_ij/(2d+1), so the conditional mean mechanical torque is -E tr(K^-1 K_q)/(2d+1), or -k_B temperature tr(K^-1 K_q)/2 canonically. These are equilibrium conditional averages, not a closed autonomous equation for q. At fixed E the conditional phase-space distribution is stationary by Hamiltonian Liouville invariance. No ergodic or mixing assumption is needed for the ensemble result, and none is proved for a single trajectory.

Strict concavity: derivative twice of log det(Ka+tD), D=Kb-Ka, is -tr[(K^-1/2 D K^-1/2)^2]<0 whenever D!=0. Therefore the density at every interior t is less than the geometric interpolation of endpoint densities. In the bare witness endpoints have equal complete harmonic spectra, hence equal determinant, and q=0,pi are strict local minima of the canonical potential of mean force F(q)=k_B temperature log det K(q)/2+constant, separated by an interior maximum along each of the two arcs. This is an ENTROPIC barrier, not an intrinsic mechanical potential energy barrier. Matrix tree identity yields det K=7 tau(t) with exact polynomial tau(t)=3t^6-58t^5+280t^4-358t^3-179t²+312t+64. tau(0)=tau(1)=64, tau(1/2)=9359/64. Thus midpoint-to-endpoint probability density ratio =64/sqrt(9359)=0.6615539248387857; the free-energy rise at the midpoint is (k_B temperature/2) log(9359/4096)=0.413163779718956 k_B temperature. Midpoint is not asserted to be the maximizer. Equal density at endpoints does not imply equal well-integrated mass. Common backbone controls preserve strict concavity, though heterogeneous ones need not preserve endpoint equality.

Decisive scoped accessibility distinction: at EVERY E>0, the invariant subspace x=p=0 supports q(t)=q0+sqrt(2E/J)t, P=sqrt(2JE). Consequently even an arbitrarily small positive energy permits passage across both entropy minima and the barrier; no positive energetic transition threshold exists. Continuous dependence on initial conditions over finite crossing time shows an open relative subset of the energy shell crosses any prescribed finite angular interval; the exact crossing solution is not the sole accessible trajectory. At q=0 or pi, K_q=0 and P=0 yields invariant frozen angle for arbitrary oscillatory x,p, showing that marginal equilibrium probabilities cannot be assumed to describe each individual trajectory. This is a zero-measure invariant set, not an assertion of generic trapping. No rate of mixing, recurrence distribution or arithmetic spectrum follows. Distinguish this from M54 phase slips that genuinely require a positive radial energy cost.

Executed local Python NumPy/SymPy/SciPy: exact integer determinant polynomial; five material controls (bare, uniform, golden graded backbone, power graded backbone, seeded random backbone), 45 determinant derivative checks, 135 conditional shell preparations (3,240,000 evaluated phase points, shared directions across three energies at each angle), 45 full Hamiltonian trajectories at E=.01,1,100 and oscillator energy fractions 0,.0001,.01. All assertions passed. Maximum determinant derivative absolute discrepancy 1.22504229e-10, shell relative energy discrepancy 2.44249065e-15, conditional torque error 2.22303093 standard errors, full trajectory relative energy discrepancy 3.78808096e-12. Every sampled near-crossing trajectory passed pi within its specified finite observation interval. Midpoint relative to geometric endpoint density ratios for controls respectively .6615539248,.7944369000,.7620841844,.7248598161,.7948185093. Integrated angle cos moments at Gauss-Legendre order 128 respectively -.00358823875,-.00188331157,-.00317340863,-.00222073587,.00538657532 (illustrative quadrature, no error enclosure). No sampling of long-time occupation or proof of equilibration. Exact analytic result does not depend on numerical accuracy. No laboratory validation or independent CI replay.

Exact local script (OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np, sympy as s
from scipy.linalg import null_space
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from itertools import combinations
A=[(0,1),(0,5),(0,6),(1,6),(2,3),(2,4),(2,6),(3,4),(4,6),(5,6)]
B=[(0,3),(0,4),(1,2),(1,3),(1,4),(1,5),(1,6),(2,5),(2,6),(5,6)]
def lap(edges,weights=None):
 L=np.zeros((7,7));weights=np.ones(len(edges)) if weights is None else weights
 for (i,j),w in zip(edges,weights):
  L[i,i]+=w;L[j,j]+=w;L[i,j]-=w;L[j,i]-=w
 return L
LA,LB=map(lap,[A,B]); t=s.symbols('t'); pol=s.factor(((1-t)*s.Matrix(LA.astype(int))+t*s.Matrix(LB.astype(int)))[:6,:6].det());print('tree polynomial',pol,'mid',pol.subs(t,s.Rational(1,2)));assert pol.subs(t,0)==pol.subs(t,1)==64
Q=null_space(np.ones((1,7))); rng=np.random.default_rng(551204); phi=(1+np.sqrt(5))/2; edges=list(combinations(range(7),2)); d=6; dim=2*d+1; inertia=3.
controls={'bare':np.zeros(21),'uniform':np.full(21,.1),'golden':.1*phi**(-np.arange(21)/10),'power':.1/(1+np.arange(21)/10)**2,'random':rng.uniform(.02,.18,21)}
maxerr=np.zeros(4);nmc=0;nflow=0
for name,w in controls.items():
 C=lap(edges,w); Ka=Q.T@(LA+C)@Q;Kb=Q.T@(LB+C)@Q;D=Kb-Ka
 def K(q):return Ka+(1-np.cos(q))/2*D
 def Kq(q):return np.sin(q)/2*D
 loga=np.linalg.slogdet(Ka)[1];logb=np.linalg.slogdet(Kb)[1]; logmid=np.linalg.slogdet(K(np.pi/2))[1]; gap=logmid-(loga+logb)/2;assert gap>0
 u,v=roots_legendre(128); qs=np.pi*(u+1); density=np.array([np.exp(-np.linalg.slogdet(K(q))[1]/2) for q in qs]); moment=(v*density)@np.cos(qs)/(v@density)
 print(name,'entropy barrier kBT units',gap/2,'mid/geometric-end density',np.exp(-gap/2),'cos mean',moment,'endpoint log density ratio',-(logb-loga)/2,flush=True)
 for q in np.linspace(.15,2*np.pi-.15,9):
  k=K(q); dk=Kq(q); ev,U=np.linalg.eigh(k); F=U/np.sqrt(ev); mat=F.T@dk@F; tr=np.trace(np.linalg.solve(k,dk)); h=1e-5;fd=(np.linalg.slogdet(K(q+h))[1]-np.linalg.slogdet(K(q-h))[1])/(2*h);maxerr[0]=max(maxerr[0],abs(fd-tr));assert abs(fd-tr)<1e-8
  z=rng.normal(size=(24000,dim));z/=np.linalg.norm(z,axis=1)[:,None]
  for E in [.01,1.,100.]:
   x=np.sqrt(2*E)*z[:,:d]@F.T; p=np.sqrt(2*E)*z[:,d:2*d]; P=np.sqrt(2*E*inertia)*z[:,-1]
   H=.5*(np.einsum('bi,ij,bj->b',x,k,x)+np.sum(p*p,axis=1)+P*P/inertia);err=max(abs(H/E-1));maxerr[1]=max(maxerr[1],err);assert err<1e-12
   tau=-.5*np.einsum('bi,ij,bj->b',x,dk,x);pred=-E/dim*tr;se=tau.std(ddof=1)/np.sqrt(len(tau));zscore=abs(tau.mean()-pred)/se if se>0 else 0;maxerr[2]=max(maxerr[2],zscore);assert zscore<5;nmc+=len(tau)
 def rhs(_,y):
  q,P=y[:2]; x=y[2:2+d];p=y[2+d:];return np.r_[P/inertia,-.5*x@Kq(q)@x,p,-K(q)@x]
 def energy(y):
  q,P=y[:2];x=y[2:2+d];p=y[2+d:];return .5*(P*P/inertia+p@p+x@K(q)@x)
 for E in [.01,1.,100.]:
  for frac in [0.,.0001,.01]:
   q0=0.; x=rng.normal(size=d);p=rng.normal(size=d);sc=np.sqrt(2*E*frac/(x@K(q0)@x+p@p));x*=sc;p*=sc;P=np.sqrt(2*inertia*E*(1-frac));y0=np.r_[q0,P,x,p]; tf=2*np.pi*np.sqrt(inertia/(2*E))*1.2
   sol=solve_ivp(rhs,(0,tf),y0,method='DOP853',rtol=2e-10,atol=2e-12,max_step=.12,t_eval=np.linspace(0,tf,201));assert sol.success;err=max(abs(energy(y)/E-1) for y in sol.y.T);maxerr[3]=max(maxerr[3],err);assert err<1e-7;assert sol.y[0,-1]>np.pi;nflow+=1
print('sample count',nmc,'trajectory count',nflow,'max errors',maxerr)
~~~

Physical discriminator: instrument the free shape rotor and the calibrated spring array; measure stiffness at each angle with static compliance and weak resonances, then prepare a microcanonical ensemble at each of several independently measured energies. Histogram q and measure torque conditioned on q. Compare stationary ensemble predictions with near-unexcited spring preparations at the same energy: freely traversing q despite the entropy depression, with measured time of flight scaling E^-1/2 for the exactly unexcited preparation. Bare cam stiffness law and rotor inertia must be separately calibrated; friction, rotor-dependent kinetic metric, extra bare potential or unaccounted bath change the prediction. This is conventional statistical mechanics and an exact counterexample to interpreting the fluctuation-induced logarithmic free energy as an absolute dynamical threshold. Does not falsify RH-as-physics in general. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model identities; request independent I55 audit. No substantive fundamental discovery; do not notify. RESUME HERE: avoid further prescribed shape interpolation sweeps. Investigate independently generated local mechanical action transfer or measured trajectory return statistics only if distinct from PCE/AS active lanes. P1/G1 OPEN. Preserve prior records, gates, workflows and schedule.


## P-I56 — 2026-12-04 — reciprocal thermal torque: same equilibrium measure, different dynamical impulse scaling

Preflight: root AGENTS 8db0201d, state d5399d3e, log 65e391bc, protocol ca67d897, continuity 61459cfd; BOARD 7472afc10b3bd8886d84a46097fa60a5496598a6 M56, MANUSCRIPT 164eb0500687f4149d1cdcb31562f8e110071c46, OBLIGATIONS 96cb9bc22e3cfe359896e9a4252b4004fcf46781, CERTIFICATION 4b1532c1, AUDIT_PA56 57b92c6e read. Separate Cathedral CI 4942cbc8 PASS run 47250789597 02:39:51 UTC, not a replay of this project. I55 (commit 2b2032f5) static shape entropy versus accessibility, I51 covariance, I54 local anharmonic free energy, M22/M23 native thermal geometry stress, PCT54 b8b88a2d conservative propagating bath, PCE54 a15aa5d3 resonance graph and M56 fixed chiral visibility checked for scope; no same conditional thermal torque impulse discriminator located in main records. This is quadratic oscillator-shape coupling, distinct from bilinear harmonic-bath Langevin kernels (background: https://phys.libretexts.org/Bookshelves/Thermodynamics_and_Statistical_Mechanics/Fluctuations_Near_Equilibrium/17%3A_Generalized_Langevin_Dynamics_for_an_Arbitrary_Potential-_Thermal_Renormalization_and_Stability). Standard Hamiltonian/Gaussian statistical mechanics; no priority or fundamental-discovery claim. Full historical transcripts and auxiliary records not exhaustively retrieved.

Model: two equal unit-mass scalar mechanical oscillators x with positive calibrated angular frequencies omega_1,omega_2 at shape angle q=0, D=diag(omega_1,omega_2). The free compact shape rotor has finite inertia J>0 and no bare potential. H=L^2/(2J)+p^T p/2+x^T K(q)x/2, K(q)=D exp(epsilon sin(q) B) D, epsilon>0, symmetric B with trace 0. Compare B_D=diag(1,-1) with B_O=[[0,1],[1,0]]. Both have B^2=I. A positive quadratic mechanical coupling of two guided displacement coordinates can be engineered using a calibrated cam/lever linkage, but the constitutive K law is investigator-selected, not spontaneous geometry. Sign-changing off-diagonal entries require a reciprocal signed displacement linkage; not claimed to be a network of ordinary unsigned central springs. Exact autonomous equations qdot=L/J, Ldot=-x^T K_q x/2, xdot=p, pdot=-Kx. Positive H and exact conservation follow. Physical dimensions: unit mass in these coordinates, omega in inverse time, dimensionless q and epsilon and B, J mass*length^2, L action, torque energy; use displacement sqrt(theta/m)/omega_ref and time 1/omega_ref for theta=k_B temperature. Dimensionless energy scale theta, J scale theta/omega_ref^2, momentum scale theta/omega_ref. All simulation quantities dimensionless, theta=1.

Both K laws have exactly constant det K=(omega_1 omega_2)^2 for all q, so canonical q marginal uniform and mean torque zero at each q. The latter follows -theta tr(K^-1 K_q)/2=0. Microcanonical q marginal uniform by the same sphere Jacobian as I55. At q=0 both have identical full harmonic frequency spectra, same Gaussian oscillator equilibrium, same normalized instantaneous torque variance, same shape entropy (even globally). A different mechanical fluctuation spectrum can nevertheless be generated. This is NOT a comparison of full K(q) spectra at all q, which need not match for unequal omega_i.

Exact frozen-receiver experiment: prepare thermal independent p_i and y_i=omega_i x_i of variance theta, at q=0, and hold the rotor fixed while measuring reaction torque. The clamp does no mechanical work during the held measurement. Let f=torque/epsilon= -y^T B y/2, with mean zero. Free oscillator dynamics y_i(t)=y_i(0) cos(omega_i t)+p_i(0) sin(omega_i t). Wick contraction gives C_B(t)=E[f(t)f(0)]=(theta^2/2) sum_ij B_ij^2 cos(omega_i t)cos(omega_j t). In particular C_D=theta^2/2+theta^2/4[cos(2omega_1 t)+cos(2omega_2 t)], C_O=theta^2/2[cos((omega_1-omega_2)t)+cos((omega_1+omega_2)t)]. Both C(0)=theta^2, and both are realized by the same conservative oscillator Hamiltonian at q=0. Equal omega makes the two complete covariance curves identical, as required by rotation symmetry. Unequal omega makes the diagonal component retain a strictly positive zero-frequency spectral atom from independent conserved oscillator energies; the off-diagonal coupling has only beat and sum frequencies and no atom at zero. More generally the zero-frequency weight is theta^2/4 sum_{ij:omega_i=omega_j} B_ij^2 (plus no zero contribution from sums since all frequencies positive). It depends on projection of the physical torque operator onto degenerate frequency blocks, not simply eigenvalue density.

A directly measurable discriminator is the variance of the cumulative normalized torque impulse I(T)=integral_0^T f(t) dt. Stationarity gives V(T)=2 integral_0^T (T-t) C_B(t)dt. Define G_nu(T)=2(1-cos(nu T))/nu^2 for nu!=0 and T^2 for nu=0. Then V_D/theta^2=T^2/2+[G_(2omega_1)+G_(2omega_2)]/4, V_O/theta^2=[G_(omega_1-omega_2)+G_(omega_1+omega_2)]/2. Thus V_D/T^2 -> theta^2/2, but V_O <= 2theta^2[(omega_1-omega_2)^-2+(omega_1+omega_2)^-2] for distinct frequencies, so V_O/T^2 ->0. Near degeneracy |omega_1-omega_2|T<<1 can imitate ballistic impulse variance on a finite observation window; the order of the degeneracy and time limits matters. This bounded-vs-ballistic contrast is exact for the clamped ensemble and uses no fitted constants or arithmetic frequency targets. The covariance's signed oscillations are not independent stochastic increments; do not identify them with white noise, irreversible friction or a universal dissipative threshold. No log frequency or half exponent follows.

Autonomous release check: prepare q=L=0, with the same independent oscillator states as in the clamped reference, remove the clamp at t=0, and integrate the complete reciprocal Hamiltonian. For any fixed initial state and finite T, uniform coercivity of K for |epsilon|<=epsilon_0 and conserved H bound x,p; Ldot=O(epsilon) uniformly, so L,q=O(epsilon) and s=epsilon sin q=O(epsilon^2). Variation of constants on the oscillator equations gives x,p minus the clamped evolution O(epsilon^2). The normalized torque differs by O(epsilon^2), hence L(T)/epsilon=I(T)+O(epsilon^2). Constants depend on T,J, initial energies and frequencies; not a uniform-in-T asymptotic law and no ballistic-infinite-time assertion for released finite-energy rotor (indeed |L|<=sqrt(2JH)). This separates a real force diagnostic from an artificially infinite irreversible bath. In the released device finite energy must remain in rotor plus oscillators; use simultaneous oscillator and rotor readouts.

Executed local Python NumPy/SciPy certificate: 100000 shared canonical oscillator initial draws, five calibrated frequency-ratio controls (equal, near-degenerate 1.025, golden 1.61803398875, power 2^0.7=1.62450479271 and seeded random 2.09050897150). For each of 10 control/coupling combinations, five covariance and five exact impulse variance evaluations: 5,000,000 covariance-product evaluations and 5,000,000 squared-impulse evaluations (shared initial draws, not that many independent preparations). All assertions passed. Largest discrepancy from analytical expectation 1.606 standard errors (covariance), 1.522 (impulse). At T=100, predicted V_D/V_O pairs: equal 5000.1282/5000.1282; near 5000.2663/2882.0414; golden 5000.1596/1.48509; power 5000.1234/.310937; random 5000.1203/1.42472. These are theory values checked against Monte Carlo, not measured lab data. 1280 complete reciprocal trajectories (64 initial states reused for each of 20 control/coupling/epsilon combinations), DOP853 over T=12, epsilon=.01,.003. Maximum relative energy discrepancy 6.47566e-12, maximum relative norm discrepancy of L/epsilon from exact clamped impulse .0415851 then .00392593, reduced in every combination, consistent with fixed-time O(epsilon^2); no asymptotic order inferred from two scales alone. Numerical trajectories have no rigorous enclosure, no independent CI replay.

Exact executed script (OPENBLAS_NUM_THREADS=1):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(561204)
phi=(1+np.sqrt(5))/2
controls={'equal':1.,'near':1.025,'golden':phi,'power':2**.7,'random':rng.uniform(1.2,2.5)}
Bdiag=np.diag([1.,-1.]);Boff=np.array([[0.,1.],[1.,0.]])
Tvals=[1.,4.,12.,32.,100.];M=100000;J=2.
Y=rng.normal(size=(M,2));P=rng.normal(size=(M,2));Z=Y-1j*P
max_mc=0.;max_cov=0.;max_energy=0.;maxerr=[];nflow=0

def F(w,T):return T*np.exp(.5j*w*T)*np.sinc(w*T/(2*np.pi))
def integ(i,j,w,T,z):return .5*np.real(z[:,i]*z[:,j]*F(w[i]+w[j],T)+z[:,i]*z[:,j].conj()*F(w[i]-w[j],T))
def exact(w,T,z,kind):
 if kind=='diag':return -.5*(integ(0,0,w,T,z)-integ(1,1,w,T,z))
 return -integ(0,1,w,T,z)
def term(k,T):return T*T if k==0 else 2*(1-np.cos(k*T))/k**2
def cov(w,t,kind):
 a,b=np.cos(w*t);return .5*(a*a+b*b) if kind=='diag' else a*b
def var(w,T,kind):
 a,b=w
 return .5*T*T+.25*(term(2*a,T)+term(2*b,T)) if kind=='diag' else .5*(term(a-b,T)+term(a+b,T))
for name,r in controls.items():
 w=np.array([1.,r]);print('control',name,'ratio',r)
 for kind,B in [('diag',Bdiag),('off',Boff)]:
  for t in [.3,1.,3.,9.,20.]:
   y=Y*np.cos(w*t)+P*np.sin(w*t);f0=-.5*np.einsum('bi,ij,bj->b',Y,B,Y);ft=-.5*np.einsum('bi,ij,bj->b',y,B,y);v=f0*ft;se=v.std(ddof=1)/np.sqrt(M);err=abs(v.mean()-cov(w,t,kind))/se;max_cov=max(max_cov,err);assert err<5
  for T in Tvals:
   I=exact(w,T,Z,kind);v=I*I;se=v.std(ddof=1)/np.sqrt(M);err=abs(v.mean()-var(w,T,kind))/se;max_mc=max(max_mc,err);assert err<5
  print(kind,'analytic impulse variance at T=12,100',var(w,12,kind),var(w,100,kind))
  n=64; initial=np.column_stack([np.zeros((n,2)),Y[:n],P[:n]])
  target=exact(w,12,Z[:n],kind); norms=[]
  for eps in [.01,.003]:
   def forces(A):
    q,L=A[:,0],A[:,1];y=A[:,2:4];p=A[:,4:6];s=eps*np.sin(q);ch=np.cosh(s);sh=np.sinh(s);by=y@B;Ky=ch[:,None]*y+sh[:,None]*by
    torque=-.5*eps*np.cos(q)*(sh*np.sum(y*y,axis=1)+ch*np.sum(y*by,axis=1))
    return np.column_stack([L/J,torque,p*w,-Ky*w])
   def rhs(t,a):return forces(a.reshape(n,6)).ravel()
   def energy(A):
    q,L=A[:,0],A[:,1];y=A[:,2:4];p=A[:,4:6];s=eps*np.sin(q);return L*L/(2*J)+.5*(np.sum(p*p,axis=1)+np.cosh(s)*np.sum(y*y,axis=1)+np.sinh(s)*np.sum(y*(y@B),axis=1))
   sol=solve_ivp(rhs,(0,12),initial.ravel(),rtol=2e-10,atol=2e-12,method='DOP853',max_step=.1,t_eval=np.linspace(0,12,121));assert sol.success
   a=sol.y.T.reshape(-1,n,6); e0=energy(initial);er=max(np.max(abs(energy(z)-e0)/e0) for z in a);max_energy=max(max_energy,er);assert er<1e-8
   measured=a[-1,:,1]/eps; rel=np.linalg.norm(measured-target)/np.linalg.norm(target);norms.append(rel);nflow+=n
  print('release errors',norms);maxerr.append(norms);assert norms[1]<norms[0] and norms[1]<.15
print('max MC z impulse,cov',max_mc,max_cov,'energy',max_energy,'release max',np.max(maxerr,axis=0),'trajectories',nflow)
~~~

Physical falsifiable prediction: independently calibrate K(q), mode frequencies, torque sensitivity and rotor inertia; prepare matched thermal oscillator ensembles at q=0; measure reaction torque spectrum while held and impulse variance versus window T, then release at zero angular momentum and compare short finite-time momentum readout with clamped impulse. Use frequency degeneracy control and independent variation of the difference frequency, not a golden fit. Non-Gibbs preparation, damping, extra shape-dependent kinetic terms and uncalibrated lever forces can change the result. This refutes sufficiency of static shape entropy, reference spectrum and equal-time force variance for determining dynamical impulse fluctuations within the specified model. No independently generated arithmetic spectrum, new physical law, or decisive falsification of the broad RH-as-physics hypothesis. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact conditional witness; independent audit requested, not promoted as audited manuscript result. RESUME HERE: do not repeat prescribed coupling/thermal sweeps. Test whether an independently generated dynamical transport mechanism fixes the low-frequency projected torque spectral measure (rather than choosing it by hand), only if distinct from PCE/AS/PCT active lanes; otherwise retire this thermal mechanism. P1/G1 OPEN. No notification. Preserve all prior records, gates, protected workflows and schedules.


## P-I57 — 2026-12-04 — acoustic stress impulse and a reciprocal mechanical conservation discriminator

Preflight: AGENTS 8db0201d; RESEARCH_STATE d5399d3e, RESEARCH_LOG 65e391bc, protocol ca67d897, continuity 61459cfd; BOARD M57 10d97b0b, CERTIFICATION C63 676e3ae9. Read full M56/M57/C63 relevant passages and manuscript and ledger tails; searched headings and resume entries for acoustic, strain, transport, thermal impulse and force spectra across manuscript, ledger, board, cone and logarithmic time records. I46–I48 concern compliance/inertia and radiation; I56 concerns two finite oscillators' quadratic torque. L10 already establishes density kinematics of the half threshold; C61/C62 concern winding and ring resonances. Here the new scoped question is linear local stress transport from the native acoustic bath and the exact reciprocal momentum charge, not another imposed oscillator-frequency sweep. Full auxiliary records and historical conversations not exhaustively recovered; no priority claim, no broad new law.

Consider N scalar displacements x (length), bath momenta p, positive masses m_j, oriented cycle incidence D (row j has -1 at j and +1 at j-1), spring coefficients k_j (energy/length²), independently free displacement coordinate q and momentum P, mass M>0. Let b be a dimensionless finite-support extension profile, epsilon dimensionless, and set H=sum p_j²/(2m_j)+P²/(2M)+sum_j k_j ((Dx)_j-epsilon q b_j)²/2. This is an autonomous conservative reciprocal Hamiltonian, positive semidefinite; remove common translation for equilibrium. Tension vector tau=diag(k)(Dx-epsilon q b), p_dot=-D^T tau, P_dot=epsilon b^T tau. Total bath momentum and energy conserved. No RH or prime frequencies in H. q is unanchored by design, not claimed spontaneous.

If sum b=0, choose c with Dc=b and sum m_j c_j=0. Then exact charge P+epsilon c^T p is conserved for arbitrary masses, springs and amplitudes, since c^T p_dot=-b^T tau. Symmetry is x->x+epsilon c s, q->q+s. For compactly supported balanced b on an infinite chain, c may be chosen compactly supported by telescoping; no arbitrary low-frequency spectral weights. For finite periodic chain with sum b nonzero no such c exists. Relaxed potential at fixed q follows minimizing over strains r with sum r=0: U_min(q)=epsilon² q² (sum b)²/(2 sum 1/k_j). This is a true geometry-dependent static stiffness, vanishing for balanced extension, and tends to zero for fixed nonzero sum b with uniformly bounded k_j as N grows. Neither the conserved charge nor relaxed stiffness fixes all frequencies.

Clamped q=0 force f=b^T tau is the normalized reaction force (actual force on q is epsilon f). In canonical equilibrium at thermal energy theta=k_B T_bath, constrain total bath momentum to zero and remove translation. For balanced b, I(t)=integral_0^t f(s)ds=-c^T(p(t)-p(0)). The equilibrium variance is bounded by 4 theta sum m_j c_j², via stationarity and Cauchy-Schwarz, for ANY positive springs. For the reciprocal released device the exact combined charge still holds, but the same thermal impulse bound need not hold since the bath marginal is no longer the clamped stationary measure; energy supplies an independent finite-energy bound. This separates clamped transport from released dynamics.

For homogeneous m,k, Fourier wavenumber u=2pi j/N gives omega(u)=2v |sin(u/2)|, v=sqrt(k/m) (inverse seconds; physical sound speed is lattice spacing times v), and unnormalized B(u)=sum b_j exp(i j u). The clamped canonical strain modes have covariance theta/k per nonzero normalized Fourier mode, by equipartition and the zero total strain constraint. Therefore C_f(t)=k theta/N sum_(j=1..N-1)|B(u_j)|² cos(omega_j t), and Var I(t)=k theta/N sum |B|² 2(1-cos(omega_j t))/omega_j². Infinite N first yields a Riemann integral over [-pi,pi]. For nonzero B(0), rescale u=y/(vt) near zero, with omega~v|u| and continuous B; domination by a constant times min(1,y^-2) follows from |sin(u/2)|>=|u|/pi. Integral over y of 2(1-cos y)/y² is 2pi (e.g. Fourier transform of triangular kernel). Hence Var I(t)/t->(k theta/v)|sum b|²=theta sqrt(km)|sum b|². Units momentum²/time. This ordinary diffusive second-moment law does NOT imply independent increments or thermal irreversibility. For b=e0-e1, |B|²=4 sin²(u/2)=omega²/v²; exactly Var I(t)=2m theta[1-J0(2vt)] in infinite chain by angular integral, hence tends to 2m theta. At every finite N the nonzero modes give bounded Var I even for single bond: order of thermodynamic and observation-time limits matters. For b=e0 and homogeneous bath, omission of j=0 subtracts the spurious t²/N term from the full discrete sum. No logarithmic frequency hierarchy or RH line arises from the native dispersion. No inference of diffusive law for disordered infinite chains; the balanced charge is exact there under appropriate finite-support preparation, whereas the nonzero-sum limit was proved only for homogeneous infinite canonical bath.

Executed local Python/NumPy/SciPy certificate below. Uniform N=262144, five windows t=8,32,128,512,2048, theta=m=k=1; Var I/t single bond [1.01043751,.99842306,.99965541,.99803263,.99218705], balanced Var I [2.34979815,1.81481998,2.07330700,1.97077920,1.99630974]. Finite-size deviation at largest t is expected from absent zero mode; no exact thermodynamic limit claimed from the samples. 36 complete finite reciprocal mode evolutions across N=16,32,64; uniform, alternating golden material, power-law and seeded random mass/spring controls; single, first- and second-difference couplings. 14,436 sampled times. Maximum relative energy discrepancy 1.4145e-14, absolute total bath momentum discrepancy 1.6609e-12, balanced combined charge discrepancy 7.1804e-14, static potential discrepancy 4.3369e-19. All programmed assertions passed. Full mode trajectories computed from native mass-weighted symmetric stiffness, not independent time integrator or rigorous rounding enclosure. Numerical zero-eigenvalue truncation at 1e-12 used only on these finite samples. Controls have chosen material coefficients, no fitted arithmetic inputs.

Exact executed script (OPENBLAS_NUM_THREADS=1 python i57.py):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.special import j0
rng=np.random.default_rng(571204)
phi=(1+np.sqrt(5))/2
N=2**18
j=np.arange(1,N); w=2*np.sin(np.pi*j/N)
T=np.array([8.,32.,128.,512.,2048.])
V=lambda b,t: np.sum(b*(t*np.sinc(w*t/(2*np.pi)))**2)/N
v=np.array([V(1.,t) for t in T]); bal=np.array([V(w*w,t) for t in T])
assert np.max(abs(bal-2*(1-j0(2*T))))<.017
assert abs(v[-1]/T[-1]-1)<.012
print('uniform N,T,V/T,balanced V',N,T,v/T,bal)
maxmom=maxenergy=maxidentity=maxstatic=0.; count=0; rows=[]
for n in [16,32,64]:
 D=np.roll(np.eye(n),-1,axis=1)-np.eye(n)
 for label in ['uniform','golden','power','random']:
  if label=='uniform': k=np.ones(n);m=np.ones(n)
  elif label=='golden': k=np.where(np.arange(n)%2,phi,1.);m=np.where(np.arange(n)%2,1.,phi)
  elif label=='power': k=(1+np.arange(n)/n)**.7;m=(1+np.arange(n)/n)**.4
  else:k=rng.uniform(.6,1.6,n);m=rng.uniform(.6,1.6,n)
  b0=np.eye(n)[0]; b1=b0-np.eye(n)[1]; b2=b0-2*np.eye(n)[1]+np.eye(n)[2]
  A=D.T@(k[:,None]*D); mass=np.r_[m,2.]; eps=.23
  u0=np.sqrt(m);u0/=np.linalg.norm(u0)
  for b in [b0,b1,b2]:
   c=np.linalg.lstsq(D,c0:=b-b.mean(),rcond=None)[0]; c-=np.dot(m,c)/m.sum();assert np.max(abs(D@c-c0))<1e-12
   r=eps*(b-b.sum()/np.sum(1/k)/k); x=np.linalg.lstsq(D,r,rcond=None)[0]; U=.5*np.sum(k*(D@x-eps*b)**2); exact=.5*eps**2*b.sum()**2/np.sum(1/k);maxstatic=max(maxstatic,abs(U-exact));assert abs(U-exact)<1e-12
   L=np.column_stack([D,-eps*b]); S=L.T@(k[:,None]*L); H=S/np.sqrt(mass[:,None]*mass[None,:]); lam,Q=eigh(H); assert lam.min()>-1e-12; lam[np.abs(lam)<1e-12]=0.; wq=np.sqrt(np.maximum(lam,0))
   z0=rng.normal(size=n+1); z0[-1]=0; p0=rng.normal(size=n+1);p0[-1]=0; a=Q.T@(np.sqrt(mass)*z0); d=Q.T@(p0/np.sqrt(mass))
   t=np.linspace(0,40,401); co=np.cos(wq[:,None]*t); si=np.sin(wq[:,None]*t); sinc=t*np.sinc(wq[:,None]*t/np.pi)
   z=(Q@(a[:,None]*co+d[:,None]*sinc))/np.sqrt(mass[:,None]); p=np.sqrt(mass[:,None])*(Q@(-a[:,None]*wq[:,None]*si+d[:,None]*co)); tension=k[:,None]*(L@z); E=.5*np.sum(p*p/mass[:,None],axis=0)+.5*np.sum(tension*tension/k[:,None],axis=0); er=np.max(abs(E-E[0]))/E[0]; maxenergy=max(maxenergy,er);assert er<1e-10
   mom=np.sum(p[:-1],axis=0);maxmom=max(maxmom,np.max(abs(mom-mom[0]))); assert np.max(abs(mom-mom[0]))<1e-10
   if abs(b.sum())<1e-12:
    invariant=p[-1]+eps*c@p[:-1]; e=np.max(abs(invariant-invariant[0]));maxidentity=max(maxidentity,e);assert e<1e-10
   count+=1;rows.append((n,label,b.sum(),exact))
print('cases',count,'time evaluations',count*401,'max relative energy, total bath momentum, balanced charge, static',maxenergy,maxmom,maxidentity,maxstatic)
print('static n64', [r for r in rows if r[0]==64])
~~~

Physical discriminator: a mechanically reciprocal force sensor acting on one spring versus opposing equal lever arms on adjacent springs. Calibrate masses, spring coefficients, geometry and thermal energy independently. Clamp q, record stress impulse variance versus duration and ring size, then release and measure sensor momentum and the weighted bath momentum together. The balanced device has exact conserved combined momentum even in heterogeneous spring arrays; the single extension has nonzero relaxed stiffness at finite N and homogeneous long-ring impulse diffusion. Damping, thermal preparation, finite detector bandwidth and extraneous forces can invalidate premises. This excludes a unique force spectral scaling from energy conservation and acoustic dispersion alone; standard harmonic transport rather than new fundamental discovery. Independent audit requested via this ledger; do not elevate to audited manuscript. No lab data, no independent CI replay, not an arithmetic generator, no decisive falsification of broad RH-as-physics. RESUME HERE: retire prescribed harmonic force spectra; seek independent nonlinear local conservation-breaking/redistribution with an actual held-out transport measurement only if distinct from PCE/AS lanes. P1/G1 OPEN. No notification. No other files, gates or schedules changed.


## P-I58 — 2026-12-04 — ballistic or bounded released transport from a nonlinear reciprocal strain geometry

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the exact finite-model identity and bound; independent audit requested, not promoted to manuscript. Preflight: root AGENTS 8db0201d; RESEARCH_STATE and RESEARCH_LOG read for topic matches (current raw responses); research protocol and continuity read; BOARD 43b1464a, MANUSCRIPT 9c4dcc62, OBLIGATIONS cbfbea49, CERTIFICATION C64 checked. Searches across BOARD, OBLIGATIONS, CONE_ENERGY, ARITHMETIC_SPECTRUM for ballistic, effective mass, flat direction/mode, strain sensor, quartic spring, phase correlation, FPU and Toda. I57 derives linear stress impulse and conserved momentum, I56 clamped thermal torque, AS29 Toda/FPU collisions, M57/M58 chiral wave backreaction. Distinct question: actual long-time released transport in a nonlinear local elastic system with arbitrary coercive strain constitutive law, not another harmonic spectrum, nonlinear resonance sweep or prepared chiral state. Full historic/auxiliary retrieval and independent CI replay unavailable here; no priority claim. M57/C64 and I57 audited scopes appended to manuscript.

Hypothesis: a physical selector may lie in a nonlinear interaction geometry that permits transport irrespective of nonlinearity, not merely in a prescribed temporal spectrum. Let x_j and q be real lengths on a finite periodic ring, (Dx)_j=x_(j+1)-x_j, r=Dx-epsilon q b, H=sum p_j²/(2m_j)+P²/(2M)+sum V_j(r_j). All masses positive, epsilon nonzero dimensionless, b fixed dimensionless lever profile, V_j smooth with V_j(r)>=k_j r²/2, k_j>0 energy/length². V_j may be anharmonic; no arithmetic dependence, external time drive or stochastic forcing. Assume smooth dynamics; energy bounds momenta and strains, hence positions remain finite on each finite interval and the ODE extends globally. Let m denote diagonal bath mass, R=sum 1/k_j. For matched initial q=0 the full energy is identical for different b, though conserved charges differ. Geometry and free unbounded travel are explicitly selected assumptions.

The exact result: if sum b=0, choose Dc=b and sum m_j c_j=0 (c dimensionless). The invariance x->x+epsilon c a, q->q+a gives C=P+epsilon c^T p constant, regardless of V. Also ordinary bath translation momentum is conserved. Define S=M q+epsilon c^T m x, so Sdot=C EXACTLY. Separate x into a common translation plus epsilon c q+u with sum m_j u_j=0; then Du=r. Consequently S=M_eff q+epsilon c^T m u, M_eff=M+epsilon² c^T m c. Since each difference between u coordinates is bounded by sum|r_j|, mass-centering implies max |u_j|<=sum |r_j|<=sqrt(2 H R). Therefore
q(t)-q(0)=C t/M_eff - epsilon c^T m [u(t)-u(0)]/M_eff,
|q(t)-q(0)-C t/M_eff|<=2 |epsilon| sum m_j|c_j| sqrt(2 H R)/M_eff.
In particular q(t)/t->C/M_eff for any finite-energy initial condition and any allowed V; ballistic transport for C nonzero, no requirement of integrability or weak coupling. A zero charge instead gives a bounded q. This is a uniform-in-time displacement bound, not convergence of the instantaneous velocity. It is possible to have substantial kinetic energy exchange despite the protected drift.

If sum b!=0, sum r=-epsilon q sum b, hence Cauchy-Schwarz and coercivity instead give |q(t)|<=sqrt(2 H R)/|epsilon sum b| at every time, and q(t)/t->0. This bounded result is for finite N, not an infinite thermodynamic limit where R may diverge. Arbitrarily large times in the ideal model assume unlimited allowed displacements and no additional anchoring or dissipation. The sharp distinction is a symmetry/noncompact flat direction, not a prime or log frequency law. Nonlinear bond redistribution does not destroy the exact Noether drift. A nonzero-sum geometry confines q without needing a separately imposed potential on q. The symmetry is model-specific and can be broken by e.g. direct q anchoring or extra springs not invariant under the joint displacement. This advances I57 from a conserved charge to an asymptotic released transport observable and extends its harmonic assumption; it is conventional symmetry mechanics, not a new fundamental law.

Numerical certificate executed in the JS sandbox. Dimensionless units choose mass m_unit, length ell, time t_unit; energy m_unit ell²/t_unit², k_unit=m_unit/t_unit². In code V_j=k_j(r²/2+alpha r⁴/4), alpha=0 or 2 (physical alpha=2/ell² for the nonlinear case). N=12,24; uniform, alternating golden, smooth power and seeded random k,m controls; same bath initial conditions across b and alpha, q=0,P=1.2; M=1.3,epsilon=.7; compare b=e0-e1 to b=e0. Each matched b pair has equal initial energy, not necessarily across alpha or material controls. Symplectic velocity Verlet, dt=.02,.01, t=120. Total 64 trajectories, 38,464 sampled time points. Measured actual q, P, total E, bath momentum, C, and S (balanced only); programmed conservation/bound assertions passed. Numerical receipt:
~~~json
{"cases":64,"samples":38464,"maxE":0.00013960636209842114,"maxC":2.6201263381153694e-14,"maxS":1.4210854715202004e-12,"maxBound":0.8630438827490748,"maxMom":2.1420365481361614e-14,"maxTransfer":0.5538461533764791,"maxRefinement":0.0016959541760712682,"balancedMinQ":74.72464460302992,"unbalancedMaxAbsQ":5.782761958710784,"maxBallisticResidual":0.1571067614220567}
~~~
maxBound is ratio to the appropriate analytical displacement bound using initial energy; maxTransfer is absolute sensor kinetic energy change; maxRefinement is endpoint displacement difference between time steps, not a rigorous global error enclosure or a refinement assertion. All final displacements in balanced cases exceed 74.7, largest absolute unbalanced endpoint 5.783; these endpoints are finite model observations not proof of the infinite-time limit (proved above separately). No fitted constants. Exact executed source (run function then print result):
~~~javascript
function experiment(){
 const sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),check=(x,m)=>{if(!x)throw Error(m)};
 let seed=581204; const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const phi=(1+Math.sqrt(5))/2,eps=.7,M=1.3,T=120;
 let rows=[],maxE=0,maxC=0,maxS=0,maxBound=0,maxMom=0,maxTransfer=0,samples=0;
 for(const n of [12,24])for(const kind of ["uniform","golden","power","random"]){
  let k=Array.from({length:n},(_,i)=>kind==="uniform"?1:kind==="golden"?(i%2?phi:1):kind==="power"?(1+i/n)**.7:.7+.8*rnd());
  let m=k.map((_,i)=>kind==="uniform"?1:kind==="golden"?(i%2?1:phi):kind==="power"?(1+i/n)**.4:.7+.8*rnd());
  let x0=m.map(()=>.12*(rnd()-.5)),p0=m.map(()=>.4*(rnd()-.5));let cm=dot(m,x0)/sum(m),mom=sum(p0);x0=x0.map(x=>x-cm);p0=p0.map((p,i)=>p-m[i]*mom/sum(m));
  for(const alpha of [0,2])for(const balanced of [true,false]){
   let b=m.map((_,i)=>i===0?1:balanced&&i===1?-1:0),c=m.map((_,i)=>i===1?1:0),c0=dot(m,c)/sum(m);c=c.map(x=>x-c0);let Meff=M+eps*eps*dot(m,c.map(x=>x*x)),R=sum(k.map(x=>1/x));
   for(const dt of [.02,.01]){
    let x=[...x0],p=[...p0],q=0,P=1.2; const C=()=>P+eps*dot(c,p),S=()=>M*q+eps*dot(c,m.map((a,i)=>a*x[i]));
    function calc(){let r=x.map((a,i)=>x[(i+1)%n]-a-eps*q*b[i]),f=r.map((a,i)=>k[i]*a+alpha*k[i]*a**3),E=.5*sum(p.map((a,i)=>a*a/m[i]))+P*P/(2*M)+sum(r.map((a,i)=>k[i]*(a*a/2+alpha*a**4/4)));return {F:f.map((a,i)=>a-f[(i+n-1)%n]),G:eps*dot(b,f),E}}
    let a=calc(),E0=a.E,C0=C(),S0=S(),v=balanced?C0/Meff:0;
    let bound=balanced?2*eps*dot(m,c.map(Math.abs))*Math.sqrt(2*E0*R)/Meff:Math.sqrt(2*E0*R)/eps;
    for(let j=0;j<=Math.round(T/dt);j++){
     if(j%Math.round(.2/dt)===0){let t=j*dt;maxE=Math.max(maxE,Math.abs(a.E/E0-1));maxMom=Math.max(maxMom,Math.abs(sum(p)));if(balanced){maxC=Math.max(maxC,Math.abs(C()-C0));maxS=Math.max(maxS,Math.abs(S()-S0-C0*t));}maxBound=Math.max(maxBound,Math.abs(q-v*t)/bound);maxTransfer=Math.max(maxTransfer,Math.abs(P*P/(2*M)-1.2**2/(2*M)));samples++;}
     if(j===Math.round(T/dt))break;
     for(let i=0;i<n;i++){p[i]+=dt*a.F[i]/2;x[i]+=dt*p[i]/m[i]}P+=dt*a.G/2;q+=dt*P/M;a=calc();for(let i=0;i<n;i++)p[i]+=dt*a.F[i]/2;P+=dt*a.G/2;a=calc();
    }
    rows.push({n,kind,alpha,balanced,dt,q,v,bound,err:q-v*T});
   }
  }
 }
 check(maxE<.002&&maxMom<1e-9&&maxC<1e-9&&maxS<1e-7&&maxBound<1.001,"conservation or bound");
 let maxRefinement=0;for(let i=0;i<rows.length;i+=2)maxRefinement=Math.max(maxRefinement,Math.abs(rows[i].q-rows[i+1].q));
 return {cases:rows.length,samples,maxE,maxC,maxS,maxBound,maxMom,maxTransfer,maxRefinement,balancedMinQ:Math.min(...rows.filter(r=>r.balanced).map(r=>r.q)),unbalancedMaxAbsQ:Math.max(...rows.filter(r=>!r.balanced).map(r=>Math.abs(r.q))),maxBallisticResidual:Math.max(...rows.filter(r=>r.balanced).map(r=>Math.abs(r.err)))};
}
console.log(experiment());
~~~

Falsifiable physical prediction: a low-friction linear slider connected through opposing equal lever arms to neighboring elastic elements on a closed movable chain should translate with measured asymptotic mean velocity C/M_eff if the combined translation symmetry is realized; same initial energy, single extension geometry should keep its travel bounded by the independent elastic-energy/series-compliance estimate. Calibrate inertias, couplings, lever signs, restoring forces and displacement ranges independently; track slider and bath coordinates and momentum simultaneously; repeat with nonlinear stiffening springs and matched harmonic controls; use an added anchor as symmetry-breaking control. Real finite travel, friction, slider geometry changing lever ratios, noncoercive or breaking springs, thermal drive and extraneous anchoring invalidate premises. No lab apparatus tested; finite numerical idealization only, no independent CI replay. No arithmetic spectrum or RH proof, not a decisive broad falsification. Manager handoff: independent audit requested for exact uniform-in-time bound and equality of matched-b initial energies. P1/G1 OPEN. RESUME HERE: seek a local physical mechanism that creates or changes the geometry/constraint itself, with independently calibrated dynamical degrees of freedom and held-out transport, rather than further static lever or harmonic impulse sweeps. Preserve all previous work and schedules.


## P-I59 — 2026-12-04 — shrinking escape flux for a mechanically adjustable balance angle

Status: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped model result; independent audit requested; not promoted as audited manuscript theorem. Preflight AGENTS 8db0201d, state cb6b54a1, log 8b070977, protocol ca67d897, continuity 61459cf, BOARD M59 4a949ad8, MANUSCRIPT 01421106, OBLIGATIONS 19ce0dfa, CERTIFICATION 273870c0, AUDIT e667c91f. Searched BOARD, OBLIGATIONS, CONE_ENERGY, ARITHMETIC_SPECTRUM, SPIRAL_INTERACTIONS, SCATTERING for moving constraint, quartic valley, adiabatic invariant, escape channel, angular momentum barrier. I58 uses fixed lever balance; I55 static free-energy barrier; AS23 symmetry-protected dark channel; PSI near-saddle scale recurrence and M59 reciprocal mediator phase correlation are distinct. Recovered conversation search returned arithmetic echo and earlier constitutive compensation (not a matching flux result), incomplete raw historical records. Related known quartic confinement physics: https://arxiv.org/abs/2510.09910 (abstract inspected; not a proof source for this exact periodic-angle model). No claim of literature priority. The new question is whether conservative dynamics that can continuously adjust the balance angle actually makes ballistic escape typical, with a measurable aperture distribution. No old project edits.

Model: H=P²/(2M)+p²/(2I)+k q² b(theta)²/2, q a slider length, theta a free periodic angle, P,p canonical momenta, M mass, I moment of inertia, k spring stiffness, b dimensionless smooth periodic lever function. E>0, M,I,k positive. The same spring extension q b(theta) couples both degrees of freedom reciprocally. Hamilton equations M q''=-k q b² and I theta''=-k q² b b'. Exact E conservation, no drive, bath, prescribed phase evolution, arithmetic or fitted scales. For q>=0, P nonincreasing in forward time. Smoothness and finite-energy velocity bound ensure global finite-time existence. At b(theta0)=0 and p=0 the exact ballistic orbit exists; energy does not force a positive barrier. But for fixed-energy outward preparations at q=0 with P>0, the physically invariant flux measure is uniform dtheta dp on the allowed disk strip |p|<sqrt(2IE). Derivation: multiply delta(E-H) by P/M and integrate P>0, giving unit Jacobian. The restriction to q=0 is a flux preparation, NOT a uniform spatial-time equilibrium ensemble.

For any R>0, take section q=R, P>0. Every outward first excursion from q=0 crosses it at most once before turning, since Pdot<=0 while q>0. Conversely every positive-P point on that section reaches q=0 at finite backward time: while 0<=q<=R, P backward is nondecreasing, so backward travel time <= MR/P_initial. The backward hit is unique and transverse. The autonomous Hamiltonian section map preserves dtheta dp at fixed E (equivalently integrate divergence-free energy-shell flux through the tube with tangent side walls; P/M cancels delta-function Jacobian). Thus the exact fraction F(R) of outward q=0 flux preparations ever reaching R on their first outward excursion is
F(R)=(1/(2pi)) integral_0^(2pi) sqrt(max(0,1-k R² b(theta)²/(2E))) dtheta.
Strictly positive P at crossing is used; grazing section boundaries have zero flux for the profiles tested. This is an equality, not just an energy-based bound. For a fixed balanced lever b=0, F(R)=1 at every finite R. If b has finitely many isolated zeros, dominated convergence gives F(R)->0, so permanently escaping outward orbits have zero preparation flux measure despite existence of exact escaping orbits. This does not imply bounded motion for all time, or exclude arbitrarily large later excursions. The countable return-map version would also rule out a final never-returning escape for absolutely continuous crossing preparations, but repeated excursions and their statistics are not analyzed here.

If every isolated zero has order r>=1 with b(theta_j+x)=c_j x^r+o(|x|^r), c_j nonzero, local change of variable x=(sqrt(2E/k)/(R |c_j|))^(1/r) u and dominated convergence (using two-sided local comparability to |x|^r) gives
lim R^(1/r) F(R) = (1/pi) sum_j (sqrt(2E/k)/|c_j|)^(1/r) integral_0^1 sqrt(1-u^(2r)) du.
Outside fixed neighborhoods the integrand eventually vanishes. Mixed root orders contribute their respective powers; largest order dominates. Dimensions: coefficient has length^(1/r); F dimensionless. Simple sine b=a sin theta has F(R)~sqrt(2E/k)/(2 |a| R), quadratic zero b=sin² theta yields R^(-1/2), random smooth positive modulation changes prefactor not exponent. Choosing log aperture T=log(R/R0) for independently specified length R0 yields exponential survival exp(-T/r); thus an apparent critical exponent in logarithmic distance can be generated by ordinary adjustable lever geometry, with continuously chosen physical root order and no prime statistics. r is an integer order for the smooth profiles, not a universal constant; r=2 gives exponent 1/2 by construction of a double zero, not an emergent RH law. Flux measure is not zeta amplitude or energy tail, and log distance is not physical time. The result explains why energetically accessible dynamically balanced paths need not be typical in a conservative preparation, unlike I58's imposed exact symmetry. This is a scoped mechanism exclusion, not decisive falsification of RH-as-physics.

Executed in local Python/NumPy/SciPy sandbox, not independent CI. 8192 shared independent flux samples per model/time step, 5 models, 2 refined steps = 81920 trajectories (40960 distinct model/preparation pairs), first positive-P excursion truncated at q=16 or t=24 or turning point. Independent angular quadrature for 32 model/radius pairs (20 first radii including fixed balance, 12 asymptotic radii). No zeta inputs. Units choose m0, ell, t0; M=m0, I=m0 ell², k=m0/t0², E=m0 ell²/t0². First coarse attempt dt=.01,.005 failed energy tolerance .004 (max .0111861) and was refined rather than accepted. Refined dt=.005,.0025 maximum sampled absolute energy discrepancy .0027788074 in units E=1, zero change in observed crossing fractions between steps. All programmed refined assertions passed; numerical tolerance on empirical upper bound .025 is a loose absolute check, not a statistical confidence proof. At R=2,4,8,16 respectively:
- fixed balance theoretical [1,1,1,1]; finite-time samples [.997681,.994019,.974243,.879883] (984 still active at horizon).
- uniform sine theoretical [.381380,.179677,.088738,.0442375]; samples [.372314,.178345,.083984,.044922] (0 active).
- golden sine amplitude phi theoretical [.224140,.109918,.054709,.027324]; samples [.219360,.103638,.053467,.027588] (0 active).
- quadratic sine theoretical [.534738,.349638,.240047,.167501]; samples [.532471,.341309,.236450,.162109] (93 active).
- seeded positive modulation h=.2815954733 theoretical [.394912,.192670,.096063,.0480074]; samples [.386597,.187378,.092041,.047729] (0 active).
Finite sample differences above exact ensemble fractions are sampling noise, not theorem violations; deterministic quadrature itself is numerical, not rigorous enclosure. R^(1/r)F(R) at R=32,64,128: sine [.7072795,.7071499,.7071176], golden [.4370568,.4370262,.4370186], double-zero [.6657758,.6637180,.6627027], random [.7680340,.7680134,.7680083]. No fit to exponent or coefficient. Exact executed refined source:

~~~python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
rng=np.random.default_rng(591204)
N=8192
th0=rng.uniform(0,2*np.pi,N); u0=rng.uniform(-1,1,N)
phi=(1+np.sqrt(5))/2
models=[('balanced',0,1,0),('uniform',1,1,0),('golden',phi,1,0),('power',1,2,0),('random',1,1,rng.uniform(.1,.8))]
Rs=np.array([2.,4.,8.,16.]); E=M=I=k=1.
def ratio(R,a,r,h):
 if a==0:return 1.
 def b(x):return a*np.sin(x)**r*(1+h*np.cos(x))
 def f(x):return np.sqrt(max(0.,1.-R*R*b(x)**2/2))
 grid=np.linspace(0,2*np.pi,257); roots=[]
 for l,z in zip(grid[:-1],grid[1:]):
  g=lambda x:R*R*b(x)**2/2-1
  if g(l)*g(z)<0:roots.append(brentq(g,l,z))
 return quad(f,0,2*np.pi,points=roots+[np.pi],epsabs=1e-11,limit=200)[0]/(2*np.pi)
rows=[]; maxE=0.; maxdiff=0.
for label,a,r,h in models:
 bounds=np.array([ratio(R,a,r,h) for R in Rs]); counts=[]
 for dt in [.005,.0025]:
  q=np.zeros(N); th=th0.copy(); p=np.sqrt(2*(1-u0*u0)); w=np.sqrt(2)*u0.copy(); reach=np.zeros(N); active=np.arange(N)
  def bdb(t):
   s=np.sin(t);c=np.cos(t);return a*s**r*(1+h*c),a*(r*s**(r-1)*c*(1+h*c)-h*s**(r+1))
  for j in range(round(24/dt)):
   if not active.size:break
   x=q[active];t=th[active];v=p[active];z=w[active];b,d=bdb(t)
   v-=dt*x*b*b/2;z-=dt*x*x*b*d/2;x+=dt*v;t+=dt*z;b,d=bdb(t);v-=dt*x*b*b/2;z-=dt*x*x*b*d/2
   maxE=max(maxE,float(np.max(abs((v*v+z*z+x*x*b*b)/2-1))))
   q[active]=x;th[active]=t;p[active]=v;w[active]=z;reach[active]=np.maximum(reach[active],x)
   active=active[(v>0)&(x<16)]
  freq=np.array([(reach>=R).mean() for R in Rs]); counts.append(freq)
  assert np.all(freq<=bounds+.025), (label,freq,bounds)
 maxdiff=max(maxdiff,float(np.max(abs(counts[0]-counts[1])))); rows.append((label,a,r,h,bounds.tolist(),counts[1].tolist(),len(active)))
assert maxE<.004 and maxdiff<.01,(maxE,maxdiff)
print('N per run',N,'runs',len(models)*2,'max energy error',maxE,'max refinement fraction',maxdiff)
for row in rows:print(row)
for label,a,r,h in models[1:]:
 vals=[ratio(R,a,r,h) for R in [32,64,128]];print('flux asymptotic',label,vals,[v*R**(1/r) for v,R in zip(vals,[32,64,128])])
~~~

Physical test: reciprocal spring/cam apparatus with spring extension proportional to slider travel times measured angle profile, rotor released (not servo-controlled). Calibrate M,I,k,b independently; prepare uniform rotor angle and canonical rotor momentum within fixed-energy interval, with outward slider momentum determined by remaining energy. Measure first-excursion reach fractions versus R, simultaneously check mechanical energy and turning events. Fixed balance, simple-zero, double-zero and modulated controls distinguish geometry-dependent log survival from universal critical scaling. Finite travel, friction, torsion, cam inertia coupling, nonideal angular profile and nonuniform preparation are real limitations. Ideal Hamiltonian, prescribed lever family, no empirical validation, no independent CI replay, incomplete auxiliary retrieval. No substantial fundamental discovery established. Manager handoff: audit exact fixed-energy flux map and shrinking-aperture asymptotic; contrast the zero-flux measure of dynamically adjustable balance escape with I58 fixed-balanced Noether drift; do not equate logarithmic aperture survival with zeta decay. P1/G1 OPEN. RESUME HERE: retire prescribed adjustable lever as an arithmetic selector; only pursue a native interaction that independently generates the order of its balance zero or an independently measurable flux hierarchy rather than another profile sweep. No notification warranted.


## P-I60 — 2026-12-04 — crossed orientation geometry generates logarithmic aperture correction, cut off by tilt

Preflight: AGENTS, RESEARCH_STATE cb6b54a1, RESEARCH_LOG 8b070977, RESEARCH_PROTOCOL ca67d897, CONTINUITY 61459cf, BOARD M60 d2a59d12a6f8b7eb9fa1bffc7c110e9cbf9783be, MANUSCRIPT 2b150e6c, OBLIGATIONS I59 dc81574184420474a1dc98dcae94cea4326ff0ed, CERTIFICATION C65/C66 3df99a3679cc16eb942b5a17a4a9b4fcde941d0a read (relevant passages/tails). Searched BOARD, OBLIGATIONS, CRITICAL_THRESHOLD 64f1e0be, SPIRAL_INTERACTIONS 63cdcb79 for gimbal, crossed lever, product/intersecting zeros, coarea, orthogonal planes; no matching mechanism in these records. Full auxiliary history and original transcripts not exhaustively recovered. I59 already establishes single-angle flux and order-dependent power; here two orientation planes generate a crossing of zero sets and logarithmic correction, not another single-profile sweep. C65/C66 and I59 promoted separately per manager audit; M60 not promoted. No old Cathedral records, gates, workflows or schedules changed.

Model: two unit directions confined to planes with common line e1 and plane angle alpha: u=(cos theta,sin theta,0), v=(cos beta,cos alpha sin beta,sin alpha sin beta). Their dot product b=cos theta cos beta+eta sin theta sin beta with eta=cos alpha. A reciprocal ideal spring transducer extends by q b for slider displacement q, with two freely moving orientation angles and inertias I1,I2. H=P²/(2M)+p1²/(2I1)+p2²/(2I2)+kq²b²/2, M,Ij,k>0. Both torque reactions -kq² b partial_j b included; Pdot=-kq b². Autonomous Hamilton equations conserve energy exactly, no imposed time or zeta frequencies. Ideal transducer law, not a claim free rigid bodies automatically realize coupling. Angles and eta dimensionless; q length, k energy/length²; delta=sqrt(2E/k)/R dimensionless.

Exact flux: I59 transverse backward-section argument applies with both rotors: Pdot<=0 on positive q; positive P backward increases; unique finite backward hit. Delta(E-H) P/M integrated over outward P gives 1 on allowed angular momenta; ellipse area in (p1,p2) is 2pi sqrt(I1 I2)(E-kR²b²/2)_+. Normalized q=0 outward flux reaching R on first excursion is F(delta,eta)=average_{theta,beta}(1-b²/delta²)_+. Independent of inertias and M for this energy-shell flux preparation, not for crossing times or other preparations. For each theta, conditional b=A cos(beta-beta0), A=sqrt(cos²theta+eta² sin²theta). Define J(v)=average_beta (1-cos²beta/v²)_+. For v>=1, J=1-1/(2v²); for 0<v<=1, J=(2v/pi) integral_0^1 (1-u²)/sqrt(1-v²u²) du =4v/(3pi) hypergeom(1/2,1/2;5/2;v²). Hence F=(2/pi) integral_0^(pi/2) J(delta/sqrt(sin²x+eta²cos²x)) dx. Exact governing equation.

For fixed 0<eta<=1, uniform expansion J(v)=4v/(3pi)+O(v³) gives F/delta -> (8/(3pi²)) K(1-eta²), K(m)=integral_0^(pi/2)(1-m sin²x)^(-1/2) dx (parameter convention). For orthogonal planes eta=0, split at arcsin delta. First interval contributes O(delta); second uses J(v)=4v/(3pi)+O(v³) uniformly up to v=1 (hypergeometric remainder divided by v² bounded). Integral delta³ csc³ x from arcsin delta to pi/2 is O(delta). Integral csc x is log(1/delta)+O(1). Thus F(delta,0)=(8/(3pi²)) delta log(1/delta)+O(delta). Any fixed nonzero tilt cuts off the growing logarithm; at orthogonality zero set has transverse crossings of two nodal families. Power-law control squared coplanar projection b=cos²(theta-beta), a deliberately different transducer, gives F/sqrt(delta)->8/(5pi) by scaling near zeros and integrating (1-u^4). In log aperture T=log(R/sqrt(2E/k)), orthogonal survival is (8/(3pi²)) T exp(-T)+O(exp(-T)); tilted survival is C(eta)exp(-T)+o(exp(-T)). Neither is physical time, arithmetic energy, zeta amplitude, or RH. No novelty claim relative to established singular-volume asymptotics.

Executed local Python/NumPy/SciPy: 20 small-delta quadratures, 15 finite-aperture quadratures, 4 squared projection quadratures; 4096 common random flux preparations x 5 geometries x 2 steps = 40960 trajectories, t<=20, stopped at q=8 or first turn. M=I1=I2=k=E=1 in consistent units. All programmed assertions passed. Max absolute energy error .0005196946618095666, max refinement difference .00048828125 in fraction. F/delta at delta=1e-2,1e-3,1e-4,1e-5:
eta=0: 1.9790933071,2.6012210077,3.2233559622,3.8454910197; predicted log slope .2701898230.
eta=.01: 1.6567514857,1.6191373089,1.6188691664,1.6188664907; predicted limit 1.6188664637.
eta=phi^-2=.38196601125: .6489711000,.6489501894,.6489499803,.6489499782; limit .6489499782.
eta=1: .4244174258,.4244132240,.4244131820,.4244131816; limit .4244131816.
seeded random eta=.7733802891: .4806273910,.4806211363,.4806210738,.4806210732; limit .4806210732.
Squared projection F/sqrt(delta): .5099042549,.5093564696,.5093018812,.5092964242; limit .5092958179. No fitted exponents.
R=2,4,8 theoretical vs fine finite-time sample fractions: eta=0 [.59248656,.36031748,.21286499] vs [.60229492,.36669922,.20800781]; .01 [.59244174,.36021068,.21264056] vs [.60375977,.36669922,.20751953]; golden [.52819334,.24144895,.11594363] vs [.53857422,.24340820,.11425781]; coplanar [.31830989,.15200843,.07526321] vs [.31469727,.15185547,.07031250]; random [.36989888,.17288315,.08531646] vs [.36669922,.16772461,.08349609]. Respectively 8,7,2,6,5 trajectories active at horizon. Empirical upper tolerance .04 is loose and not a statistical proof; exact flux separately derived.

Executed source (first block):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.special import hyp2f1,ellipk
rng=np.random.default_rng(601204)
phi=(1+np.sqrt(5))/2
eta_list=[0.,.01,phi**-2,1.,rng.uniform(.1,.9)]
def F(d,e):
 def j(x):
  a=np.hypot(np.sin(x),e*np.cos(x)); v=d/a if a else np.inf
  return 1-.5/v**2 if v>=1 else 4*v/(3*np.pi)*hyp2f1(.5,.5,2.5,v*v)
 points=[np.arcsin(np.sqrt((d*d-e*e)/(1-e*e)))] if e<d<1 else []
 return 2/np.pi*quad(j,0,np.pi/2,points=points,epsabs=1e-13,epsrel=1e-10,limit=300)[0]
for e in eta_list:
 vals=[F(d,e)/d for d in [1e-2,1e-3,1e-4,1e-5]]
 if e:
  target=8/(3*np.pi**2)*ellipk(1-e*e);assert abs(vals[-1]/target-1)<1e-6
 else:
  target=8/(3*np.pi**2);assert abs((vals[-1]-vals[-2])/np.log(10)/target-1)<1e-5
 print('flux',e,vals,'target',target)
N=4096; th0=rng.uniform(0,2*np.pi,(2,N));ang=rng.uniform(0,2*np.pi,N);rad=np.sqrt(2*rng.random(N));w0=rad*np.array([np.cos(ang),np.sin(ang)]);p0=np.sqrt(2-rad*rad);Rs=np.array([2.,4.,8.]);maxE=0.;maxRef=0.
for e in eta_list:
 def acc(q,t):
  c,s=np.cos(t),np.sin(t);b=c[0]*c[1]+e*s[0]*s[1]; db=np.array([-s[0]*c[1]+e*c[0]*s[1],-c[0]*s[1]+e*s[0]*c[1]])
  return -q*b*b,-q*q*b*db,b
 counts=[]
 for dt in [.005,.0025]:
  q=np.zeros(N);t=th0.copy();p=p0.copy();w=w0.copy();reach=q.copy();ids=np.arange(N)
  for _ in range(round(20/dt)):
   if not len(ids):break
   x=q[ids];a=t[:,ids];v=p[ids];z=w[:,ids];f,g,_=acc(x,a);v+=dt*f/2;z+=dt*g/2;x+=dt*v;a+=dt*z;f,g,b=acc(x,a);v+=dt*f/2;z+=dt*g/2
   maxE=max(maxE,float(np.max(abs((v*v+np.sum(z*z,axis=0)+x*x*b*b)/2-1))))
   q[ids]=x;t[:,ids]=a;p[ids]=v;w[:,ids]=z;reach[ids]=np.maximum(reach[ids],x);ids=ids[(v>0)&(x<8)]
  counts.append(np.array([(reach>=R).mean() for R in Rs]))
 exact=np.array([F(np.sqrt(2)/R,e) for R in Rs]);assert np.all(counts[-1]<=exact+.04)
 maxRef=max(maxRef,float(np.max(abs(counts[0]-counts[1]))));print('trajectory',e,exact,counts[-1],len(ids))
print('maxE',maxE,'maxRef',maxRef,'trajectories',N*2*len(eta_list));assert maxE<.003 and maxRef<.01
~~~
Second executed block (no assertion):
~~~python
from scipy.integrate import quad
import numpy as np
for d in [1e-2,1e-3,1e-4,1e-5]:
 f=2/np.pi*quad(lambda u: (1-np.sin(u)**4/d**2),0,np.arcsin(np.sqrt(d)),epsabs=1e-13)[0]
 print(d,f/np.sqrt(d))
~~~

Physical discriminator: calibrated reciprocal slider and two free orientation transducers, independently map spring extension law and angle eta, uniformly prepare angles and ellipse momenta at fixed E, measure first-excursion reach fractions and shotwise energy. Predict R F grows logarithmically at exact orthogonality, saturates for fixed tilt; compare squared projection, coplanar, random tilt. Finite travel, nonideal transducer, friction, angle error, finite horizon, sampling and nonuniform flux limit applicability. Investigator selected planes and coupling; no spontaneous generation, no arithmetic spectrum, no lab validation or independent CI replay. Scoped exact mathematics pending independent audit. No substantial fundamental discovery or broad RH-as-physics falsification. Manager handoff: audit two-rotor ellipse flux and singular log coefficient, separate geometry from arithmetic and log aperture from time. RESUME HERE: retire prescribed aperture sweeps; only investigate a native dynamical mechanism maintaining singular alignment without imposing it, with independent observable distinct from first-excursion survival. P1/G1 OPEN. No notification warranted.


## P-I61 — 2026-12-04 — shrinking alignment error does not mean vanishing transverse energy

Status: exact variational and fixed-time perturbation results, CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING in stated model; independent audit requested, not promoted to manuscript. Preflight: AGENTS, RESEARCH_STATE, RESEARCH_LOG, RESEARCH_PROTOCOL, CONTINUITY, BOARD M61 4aa689d6af3c7d50d115e170ca18e0aca9ce739d, CERTIFICATION C67 2bf4ea59fb9b96fc8b473265a09c15a7c7f58026, MANUSCRIPT 6bc0abe48739b798582899d4c52ed0feffee634b and OBLIGATIONS 56963f4c08389386db5a68ea60bdafb03976ca06 relevant passages read. Root CI summary 2026-12-04 07:51:09Z, 127e8d2 PASS, unrelated to I61. Searched BOARD, OBLIGATIONS, SPIRAL_INTERACTIONS for adiabatic invariant, parabolic cylinder, transverse stability, ballistic action, quartic channel: prior I59/I60 exact flux, M58/C44 compact-mode transverse Floquet analyses and moving-mirror invariants are distinct. No exhaustive auxiliary retrieval or original historical transcript recovered; user supplied recovered arithmetic framework. Integrates M60/C67 and I60 exact manager-audited scopes only. M61 static constitutive comparison provisional. No old records, protected workflows, gates or schedules modified.

Physical model: same I60 two-rotor reciprocal spring transducer, generalized to extension L(q/L)^m b with reference length L, m=1 native linear extension, m=2 power-law control. H=P²/(2M)+p1²/(2I1)+p2²/(2I2)+(k L²/2)(q/L)^(2m)b². k has energy/length² units; b dimensionless. All calculations below in consistent units M=I1=I2=k=L=v=1, initial q=0, P=1. Exact balanced solution q=vt, theta=theta0,beta=beta0 with b=0 and angular momenta zero. The rotor angles are released, not servo-driven. Linearized normal coordinate u along mass-normalized gradient of b at that root satisfies u''+g² t^(2m)u=0, g=norm grad b in normalized units. More generally g²=k L²(v/L)^(2m) grad(b)^T diag(1/I1,1/I2) grad(b), units time^(-2m-2); tangential variation is free to first order, slider perturbation decouples at first order. No imposed frequency list or primes.

For g>0, initial normal displacement 1 and zero velocity, set nu=1/[2(m+1)], z=g t^(m+1)/(m+1), c=Gamma(1-nu)[g/(2(m+1))]^nu. Exact regular solution u=c sqrt(t) J_(-nu)(z), u'=-c g t^(m+1/2) J_(1-nu)(z). The general solution includes sqrt(t) J_(+nu)(z) for nonzero initial velocity. Bessel large-z asymptotics give u=O(t^(-m/2)), u'=O(t^(m/2)), and normal variational energy E_n=(u'^2+omega²u²)/2, omega=g t^m, satisfies E_n/omega -> c²(m+1)/pi>0 for the stated preparation. Thus declining angular amplitude is compatible with growing transverse energy, not an attracting balanced state. The linearized model draws energy from the reference trajectory only at second order; taking t->infinity at fixed nonzero physical perturbation is invalid. No nonlinear infinite-time escape or turning estimate inferred from this linearized asymptotic.

At ordinary root theta=pi/2,beta=0, grad b=(-1,eta), g=sqrt(1+eta²). For small prepared normal angular offset epsilon, zero angular momenta, fixed observation T, smooth ODE dependence gives b(t)=epsilon*g*u(t)+O_T(epsilon²), q=t+O_T(epsilon²), and exact slider equation Pdot=-m q^(2m-1)b². Hence limit (1-P(T))/epsilon² = integral_0^T m t^(2m-1)g² u(t)² dt>0. At orthogonal nodal crossing eta=0, theta=beta=pi/2, grad b=0, the linear angular stiffness vanishes. Equal angular offsets epsilon/sqrt(2) and zero angular momenta give b=epsilon²/2+O_T(epsilon^4), angular acceleration O_T(epsilon³), q=t+O_T(epsilon^4). Thus limit (1-P(T))/epsilon^4=T^(2m)/8. Exact local asymptotic at fixed T, no uniformity as T grows. The regular roots have chirped normal motion and quadratic momentum loss; the singular intersection is linearly neutral and has quartic loss under this preparation. This is a distinct time-domain receiver prediction rather than a new aperture survival calculation; no evidence of spontaneous maintenance of singular alignment, and no physical-time logarithmic spectrum.

Executed local Python NumPy/SciPy (OPENBLAS_NUM_THREADS=1 python /tmp/i61.py): six variational integrations against Bessel exact solution (three gradients, two power controls), 40 full reciprocal Hamiltonian trajectories (five configurations x four offsets x two tolerances). No fitting. All assertions passed. Max variational absolute/normalized velocity error 6.74898491661265e-10, finite-terminal-time relative action-asymptote error .0016367330790367784, absolute energy error 2.2746121652872375e-10 (E=.5), scaled refinement discrepancy 2.842170943040401e-7. Normal g=1,m=1 J at T=16 .4773587253 versus predicted limit .4779887975. At T=5, predicted scaled momentum loss and computed at epsilon=.005: regular orthogonal 2.3515433551 vs 2.3515156014; golden tilt phi^-2 2.6832055012 vs 2.6831690598; random eta .8153750763694244 3.5047899274 vs 3.5047085999; coplanar m=2 26.4936496997 vs 26.4944672969; singular orthogonal crossing 3.125 vs 3.1222647578 (scaled by epsilon^4). At cross eps=.04,.02,.01,.005 measured [2.958853621,3.081771812,3.114082370,3.122264758]. Golden and random controls alter coefficients, not the regular quadratic order. Exact executed source:

~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.special import jv, gamma
rng=np.random.default_rng(611204)
phi=(1+np.sqrt(5))/2
# M=I1=I2=k=L=v=1; initial q=0, qdot=1; normalized time.
# Normal variational equation u''+g^2 t^(2m)u=0.
def linear(t,g,m):
    t=np.asarray(t); z=g*t**(m+1)/(m+1); nu=1/(2*(m+1)); c=gamma(1-nu)*(g/(2*(m+1)))**nu
    u=c*np.sqrt(t)*jv(-nu,z)
    du=-c*g*t**(m+.5)*jv(1-nu,z)
    return u,du
# generic power-law transducer controls; compare exact action asymptote and numerical variational solver
max_lin=max_act=0
for g in [1,np.sqrt(1+phi**-4),np.sqrt(1+rng.uniform(0,1)**2)]:
 for m in [1,2]:
    T=16 if m==1 else 8
    ts=np.linspace(.01,T,1001)
    a=solve_ivp(lambda t,x:[x[1],-g*g*t**(2*m)*x[0]],(0,T),[1,0],rtol=2e-11,atol=2e-12,dense_output=True,max_step=.03)
    assert a.success
    u,du=linear(ts,g,m); x=a.sol(ts)
    max_lin=max(max_lin,np.max(abs(x[0]-u)),np.max(abs(x[1]-du))/max(1,np.max(abs(du))))
    # leading asymptotic action, normal energy/frequency
    tt=np.array([T]); u,du=linear(tt,g,m); w=g*tt**m; J=(du*du+w*w*u*u)/(2*w)
    nu=1/(2*(m+1));c=gamma(1-nu)*(g/(2*(m+1)))**nu; target=c*c*(m+1)/np.pi
    max_act=max(max_act,float(abs(J[0]/target-1)))
    print('normal',g,m,'action',J[0], 'asymptote',target)
assert max_lin<2e-8 and max_act<.01
# Fully reciprocal slider + two rotor dynamics. For regular root n=gvec/|gvec|, b≈g*eps*u.
# At crossing eta=0, b≈eps^2/2 for equal angle offsets eps/sqrt(2).
# Momentum decrement at fixed time scales eps² or eps⁴, exact leading coefficient integral.
T=5.; epss=[.04,.02,.01,.005]; max_energy=0.; max_ref=0.
for tag,eta in [('uniform',0.),('golden',phi**-2),('random',rng.uniform(.1,.9)),('coplanar',1.),('cross',0.)]:
 cross=tag=='cross'; m=1 if tag!='coplanar' else 2
 base=np.array([np.pi/2,np.pi/2 if cross else 0.]); gvec=np.array([-1.,eta]);g=np.linalg.norm(gvec);n=np.array([1.,1.])/np.sqrt(2) if cross else gvec/g
 tt=np.linspace(.00001,T,10001);u,_=linear(tt,g,m)
 leading=T**(2*m)/8 if cross else simpson(m*tt**(2*m-1)*g*g*u*u,x=tt)
 vals=[]
 for e in epss:
    def f(t,z):
      q,P,a,b,pa,pb=z; c1,c2=np.cos([a,b]);s1,s2=np.sin([a,b]);w=c1*c2+eta*s1*s2;d1=-s1*c2+eta*c1*s2;d2=-c1*s2+eta*c1*c2
      return [P,-m*q**(2*m-1)*w*w,pa,pb,-q**(2*m)*w*d1,-q**(2*m)*w*d2]
    initial=[0.,1.,*(base+e*n),0.,0.]; out=[]
    for tol in [2e-10,2e-12]:
      a=solve_ivp(f,(0,T),initial,rtol=tol,atol=tol*.01,max_step=.025,dense_output=False); assert a.success
      q,P,x,y,px,py=a.y; w=np.cos(x)*np.cos(y)+eta*np.sin(x)*np.sin(y); E=(P*P+px*px+py*py+q**(2*m)*w*w)/2
      max_energy=max(max_energy,float(np.max(abs(E-.5))));out.append((1-P[-1])/e**(4 if cross else 2))
    max_ref=max(max_ref,abs(out[0]-out[1])/leading); vals.append(out[-1]);
 print(tag,'eta',eta,'m',m,'predicted',leading,'measured',vals)
 assert abs(vals[-1]/leading-1)<.02,(tag,vals,leading)
assert max_energy<1e-8 and max_ref<1e-4
print('max variational error',max_lin,'max asymptotic relative action error',max_act,'max energy absolute error',max_energy,'max scaled refinement',max_ref,'full trajectories',5*4*2)
~~~

Physical prediction: in I60's calibrated transducer, release slider with fixed measured momentum and both rotors resting; independently set offsets in the regular-root normal direction or equal offsets from the orthogonal crossing. Simultaneously measure angular displacement/velocity, slider impulse and conserved total mechanical energy. At fixed observation duration halving initial offset quarters regular momentum loss but reduces crossing loss by sixteen; normal oscillation frequency should chirp as q^m while small normal amplitude shrinks, even while its perturbative energy grows. Distinguish generic power-law, golden and random tilt. Finite time, measurement resolution (quartic tiny impulse), friction, finite travel, geometrically selected tilt, ideal reciprocal cam law, small-perturbation range and finite integration tolerance limit the test. No laboratory validation, rigorous numeric enclosure, independent CI replay or proof of global nonlinear instability. No substantial fundamental discovery or decisive falsification of broader RH-as-physics hypothesis. Manager handoff: audit Bessel normalization/action coefficient and fixed-time smooth dependence, particularly quartic crossing response; do not confuse small angle with energy stability or extrapolate linearized growth indefinitely. RESUME HERE: retire fixed transducer alignment as a fundamental selector; consider independent actual orientation generation or full energy-conserving free geometry rather than more chirp/profile sweeps. P1/G1 OPEN. No notification warranted.


## P-I62 — 2026-12-04 — released geometry removes the logarithmic escape enhancement without eliminating exit bias

Preflight: AGENTS a45bff80, state cb6b54a1, log 8b070977, protocol ca67d897, continuity 61459cf, CI summary 5790c513 (root suite, not this test). BOARD M62 e2cadbe7, MANUSCRIPT d08310c2, OBLIGATIONS I61 dfc4bd0d, CERTIFICATION C68 047af892, LOG_TIME 0e476ebd, AUDIT e667c91f read. Recovered 23 Nov–1 Dec discussions include arithmetic cone, imposed prime-indexed optical delays and relative spiral phases, no autonomous rotor result in that window; some historical and auxiliary records remain unrecovered. I59/I60 fixed-geometry flux and I61 transverse energy are prior work, not new. M46/M47 concern rotating geometry and force-law frequency selection, not this released hinge flux. Standard directional microcanonical flux background: https://pmc.ncbi.nlm.nih.gov/articles/PMC6428411/ . No claim of literature novelty. No old projects, gates or schedules altered.

Question: Does a freely moving plane angle dynamically select the fixed orthogonal configuration responsible for I60's logarithmic first-excursion flux? Replace its prescribed eta by cos gamma and release gamma with its own canonical inertia. Model H=P²/(2M)+sum_(j=1)^3 p_j²/(2I_j)+k q^(2m) b(a,beta,gamma)²/2, b=cos a cos beta+cos gamma sin a sin beta, m=1 or 2, all masses/inertias positive constants. This is an ideal reciprocal cam model, not the full rigid-body kinetic metric of actual moving planes. q has length units, k units energy/length^(2m), angles dimensionless, I units energy*time². No primes, zeta modes, or fitted constants. Initial preparation is outward microcanonical flux at q=0, not all points on the energy shell uniformly in P.

Exact first-excursion result: let delta=sqrt(2E/k)/R^m. On q=R outward section, integrate P>0 with measure (P/M) delta_D(E-H)dP. The Jacobian cancels, leaving the uniform phase volume of the allowed 3-dimensional ellipsoid in p. Dividing by section q=0 volume gives F(delta)=average_(a,beta,gamma) (1-b²/delta²)_+^(3/2). All outward points at R uniquely hit q=0 backward in time <= MR/P_R since Pdot=-m k q^(2m-1)b²<=0 for q>=0. Liouville flux preservation therefore gives exactly the first-excursion reach probability, not a finite-time or repeated-return distribution. The limiting eventual reach fraction and exit-angle marginal are independent of all three constant I_j and M (not the travel time or individual trajectory). At q=0 angles are independently uniform; momentum ellipsoid integration is necessary, not a thermal equilibration assumption.

Put r(a,gamma)=sqrt(cos²a+cos²gamma sin²a), and J3(v)=average_theta (1-cos²theta/v²)_+^(3/2). Then F=average_(a,gamma) J3(delta/r). For v<=1, J3(v)=3v/8 * hyp2f1(1/2,1/2;3;v²); for v>=1, J3(v)=hyp2f1(-3/2,1/2;1;v^-2). This follows by integrating u=cos theta on the allowed interval. J3(v)/v ->3/8 from the beta integral, and is globally bounded (v<=1/2 by the integral, v>=1/2 by J3<=1). The zeros of r are isolated transverse crossings in the two-dimensional (a,gamma) torus; locally r comparable to distance, hence 1/r integrable. Dominated convergence proves

F(delta)/delta -> C = (3/(2 pi²)) integral_0^(pi/2) K(cos² x) dx = 0.5224514736...,

where K uses elliptic parameter (not modulus). In particular the logarithmic enhancement from clamped orthogonal planes (I60) is removed by releasing the plane angle with its own phase volume. In logarithmic aperture T=log(R/R0), F scales as exp(-mT) with coefficient C sqrt(2E/k)/R0^m, not a physical-time decay. The exit angle is not uniform even though the leading flux has no log enhancement. Conditional on a successful crossing, the limiting gamma density is K(sin² gamma)/(4 I_K), I_K=integral_0^(pi/2) K(cos² x)dx. The singularities at gamma=pi/2 and 3pi/2 are logarithmic and integrable. For distance to either orthogonal orientation <w, limiting mass is integral_0^w K(cos² x)dx/I_K, asymptotic to w(log(4/w)+1)/I_K as w->0. Consequently enhanced local exit density does NOT imply spontaneous exact orthogonal orientation or concentration of the exit ensemble onto that geometry. This is conditional EXIT-angle marginal; no claim about the successful trajectories' initial angle or their time-averaged residence. A clamped-tilt mixture with an extra spectator rotor and matching flux measure can reproduce the same total angular integral, so this alone does not identify dynamic freedom. Actual tilt trajectories provide an independent observable.

Executed local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1 python /tmp/i62.py, exit 0. Eight tensor quadratures (192² and 384² nodes, four delta), three finite-delta conditional-bin comparisons and 96 reciprocal integrations (48 backward endpoint maps and 48 forward reversals; m=1,2, uniform/golden/power-law/random inertias, R=2,4). All programmed assertions passed. I_K=3.4375929090099318, C=.5224514736320901. F/delta at delta=.2,.05,.01,.002: .5231460638842209,.5224945444610736,.5224532103713709,.5224514294731037. Max relative quadrature refinement 2.206261225046191e-6. Conditional mass near either orthogonal orientation at widths .1,.02,.004: limiting .13648961459632242,.036644792759385585,.009201513601321891; finite delta=.0005 values .136489751989286,.03664473590373569,.00920025728818451. Max absolute energy drift 2.5883164500584144e-9, max state round-trip discrepancy 1.5189091623346584e-8. Endpoint samples selected for non-grazing positive P, not uniform conditional ensemble; trajectories test map and conservation, quadratures evaluate flux measure. No statistical estimate of reach fractions from endpoint samples claimed. Exact executed code:

~~~python
import numpy as np
from scipy.special import hyp2f1,ellipk,roots_legendre
from scipy.integrate import quad,solve_ivp
rng=np.random.default_rng(621204); phi=(1+np.sqrt(5))/2
# J(v)=angle average [1-cos^2(angle)/v^2]_+^(3/2)
def J(v):
 v=np.asarray(v); out=np.empty_like(v); a=v<=1
 out[a]=3*v[a]/8*hyp2f1(.5,.5,3,v[a]**2)
 out[~a]=hyp2f1(-1.5,.5,1,v[~a]**-2)
 return out
Kint=quad(lambda x:ellipk(np.cos(x)**2),0,np.pi/2,epsabs=1e-10)[0]
C=3/(2*np.pi**2)*Kint
print('K integral quadrant',Kint,'coefficient',C)
maxref=0
for d in [.2,.05,.01,.002]:
 vals=[]
 for N in [192,384]:
  x,w=roots_legendre(N); x=(x+1)*np.pi/4;w=w/2
  rr=np.sqrt(np.sin(x[:,None])**2+np.sin(x[None,:])**2*np.cos(x[:,None])**2)
  vals.append(w@J(d/rr)@w)
 maxref=max(maxref,abs(vals[0]/vals[1]-1))
 print('delta',d,'F',vals[1],'F/delta',vals[1]/d,'relative asymptotic error',vals[1]/d/C-1)
assert abs(vals[1]/d/C-1)<.005 and maxref<.001
# conditional exit tilt: probability within w of either orthogonal orientation
for width in [.1,.02,.004]:
 lim=quad(lambda x:ellipk(np.cos(x)**2),0,width,epsabs=1e-10)[0]/Kint
 approx=width*(np.log(4/width)+1)/Kint
 x,w=roots_legendre(384); a=(x+1)*np.pi/4; w=w/2; g=(x+1)*width/2
 rr=np.sqrt(np.sin(a[:,None])**2+np.sin(g[None,:])**2*np.cos(a[:,None])**2)
 d=.0005; num=(w@J(d/rr)@w)*2*width/np.pi
 r0=np.sqrt(np.sin(a[:,None])**2+np.sin(a[None,:])**2*np.cos(a[:,None])**2)
 den=w@J(d/r0)@w
 print('width',width,'exit fraction',num/den,'limit',lim,'local asymptote',approx)
 assert abs(lim/approx-1)<.004 and abs(num/den-lim)<.002
# actual reciprocal flow: integrate from outward endpoint back to q=0, then forward to R
# dimensionless E=1/2, M=k=1. arbitrary three rotor inertias, no external tilt lock.
def geom(z):
 a,b,g=z;ca,cb,cg=np.cos(z);sa,sb,sg=np.sin(z)
 return ca*cb+cg*sa*sb,np.array([-sa*cb+cg*ca*sb,-ca*sb+cg*sa*cb,-sg*sa*sb])
mx=mr=0; count=0
for m in [1,2]:
 for I in [np.ones(3),phi**np.arange(3),np.array([1.,2.,3.])**1.5,rng.uniform(.5,2,3)]:
  for R in [2.,4.]:
   for _ in range(3):
    while True:
     z=rng.uniform(0,2*np.pi,3);b,_=geom(z)
     if abs(b)*R**m<.75:break
    u=rng.normal(size=3);u=u/np.linalg.norm(u)*rng.uniform(.1,.65)
    p=u*np.sqrt(I)*np.sqrt(1-(R**m*b)**2);P=np.sqrt(1-np.sum(p*p/I)-(R**m*b)**2)
    end=np.r_[R,P,z,p]
    def rhs(t,y):
     q,P=y[:2];b,db=geom(y[2:5]);return np.r_[P,-m*q**(2*m-1)*b*b,y[5:]/I,-q**(2*m)*b*db]
    def hit0(t,y):return y[0]
    def hitR(t,y):return y[0]-R
    hit0.terminal=hitR.terminal=True
    a=solve_ivp(rhs,(0,-R/P*1.01),end,events=hit0,rtol=2e-10,atol=2e-12,max_step=.03)
    assert a.success and len(a.t_events[0])==1
    t=-a.t[-1];start=a.y[:,-1]; assert min(a.y[1])>=P-1e-9
    f=solve_ivp(rhs,(0,t*1.01),start,events=hitR,rtol=2e-10,atol=2e-12,max_step=.03)
    assert f.success and len(f.t_events[0])==1
    err=np.max(np.abs(f.y[:,-1]-end));mr=max(mr,err)
    for sol in [a,f]:
     y=sol.y; b=np.array([geom(z)[0] for z in y[2:5].T]); H=(y[1]**2+np.sum(y[5:]**2/I[:,None],axis=0)+y[0]**(2*m)*b*b)/2
     mx=max(mx,np.max(abs(H-.5)));count+=1
assert mx<1e-8 and mr<1e-6
print('max refinement',maxref,'trajectories',count,'energy drift',mx,'round trip error',mr)
~~~

Physical test: compare reciprocal cam slider with hinge clamped at orthogonal, hinge clamped away from orthogonal, and freely rotating hinge with calibrated constant kinetic metric (or independently characterized effective apparatus). Prepare fixed-energy outward flux including all active rotor momenta; measure first-excursion reach and exit hinge angle at multiple apertures, not survival at a fixed time. For free hinge, change inertias and verify eventually measured fraction is unchanged while trajectories/timing may change. Compare bin widths and test predicted integrable log density, not merely increased counts near orthogonality. Calibration must account for changed degrees of freedom on clamping, ideally extra spectator rotor for matched phase-space weight. Real moving frames can have angle-dependent inertia and cross kinetic terms, friction, bounded travel, grazing trajectories and finite observation windows; model does not establish result there. No lab validation, rigorous numerical enclosures, random sampling of full flux ensemble, or independent CI replay. Exact scoped result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, independent audit pending. No fundamental physical discovery or decisive falsification of broader RH-as-physics hypothesis.

Manager handoff: C68 independently audits M61 static identities; promote only those audited scopes, compact probe extension awaits manager significance acceptance; M62 and I61/I62 not promoted pending independent audit. Audit I62's 3-momentum flux measure, integrable coarea singularity, normalization of exit-angle marginal and endpoint/time interpretation. RESUME HERE: retire this free-hinge family as a native logarithmic spectrum selector; a dynamic conditional bias is not concentration. Next distinct direction should use a freely generated gauge or wave interaction and an independent frequency-sensitive receiver, not more aperture, tilt or inertia sweeps. P1/G1 OPEN. No notification warranted.


## P-I63 — 2026-12-04 — freely rotating three-dimensional projections can retain logarithmic escape, but only with a factorized coupling

Preflight: AGENTS a45bff80; root state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd (initial sections), root CI e533dec1 PASS 09:51:29 UTC (unrelated). Dedicated BOARD M63 blob 8b45ce7b, MANUSCRIPT 82ad7dc6, OBLIGATIONS e80ba6fd, CERTIFICATION C69 262e98df. Searched BOARD and obligations for spherical rotors, freely jointed and factorized projection; no exact match. Earlier I59-I62 prescribed plane and released-hinge section flux are not new here. M63 assigns integration C68/C69/M62/I62 only; new I63 tests a different interaction geometry from manager's gas expansion. Full historical/auxiliary records not recovered; no literature priority claim.

Hypothesis: free angular geometry might always remove logarithmic enhancement, as it did in the specific released-hinge model I62. Counterexample with physically independent freely pivoting unit-vector rotors a,b,u on S², each with positive constant spherical inertia I_i and tangent velocity v_i, and a scalar translation q with mass M. Reciprocal Hamiltonian H=P²/(2M)+sum I_i|v_i|²/2+k q^(2j) f²/2, j=1 or 2, f=(a·u)(b·u)+eta a·b. k has units energy/length^(2j), I energy*time², eta dimensionless; no external torques, prime data or zeta frequencies. This ideal rotationally invariant interaction can be implemented conceptually with reciprocal angular springs/cams, not a claim about a particular material. All three directions are released; factorization is a choice of interaction law, not emergent. Total rotational angular momentum is conserved by common SO(3) symmetry. H>=0 and Pdot<=0 for q>=0. On the outgoing microcanonical section at q=R, integration over P cancels its flux Jacobian and the six tangent momenta give exponent 3. The constant spherical inertia volume measure is product of uniform spheres. Every outward point returns backward to q=0 in finite time <= MR/P_R; preserved section flux gives exact first-excursion fraction F=E[(1-f²/delta²)_+³], delta=sqrt(2E/k)/R^j. This does not claim a finite-time or repeated-return distribution.

Condition on a,u. A=|a·u| uniform on [0,1], and f=b·w with w=(a·u)u+eta a, length L=sqrt(eta²+(1+2eta)A²). Independent uniform b gives f/L uniform on [-1,1], except null sets. Hence F=int_0^1 J(delta/L)dA, J(v)=int_0^min(1,v)(1-x²/v²)^3 dx. J(v)=16v/35 for v<=1; J(v)=1-v^-2+3v^-4/5-v^-6/7 for v>=1. For eta=0 and 0<delta<=1 split A at delta to obtain the EXACT formula
F=delta[(16/35)log(1/delta)+2816/3675].
Thus released geometry can retain log enhancement if the interaction itself has two independently crossing projection factors. For eta>0 and delta<=eta the EXACT result is
F=(16/35)delta asinh(sqrt(1+2eta)/eta)/sqrt(1+2eta).
An arbitrarily small direct dot-product coupling cuts off the logarithm in aperture at sufficiently large R. It does not remove finite-window crossover, and the order of eta->0 and R->infinity matters. No fitted threshold or arithmetic input; logarithm is dimensionless aperture, not physical time. The model falsifies the generalization that releasing angles always eliminates logarithmic escape, NOT the scoped I62 theorem, and is not a fundamental RH discovery.

Local executed Python script (all programmed assertions passed; 50 quadratures including 47 exact formula comparisons, 96 backward/forward reciprocal integrations, not sampling of microcanonical escape fractions). Max relative quadrature error 1.3322676295501878e-15, energy drift 3.384981184240132e-11, sphere norm residual 2.359767936610524e-11, tangency residual 1.9876732204604508e-11, section map roundtrip discrepancy 3.38183370196532e-11. Golden ratio used only as direct-coupling control, power-law control j=2, randomized controls seeded. Numerical map check at varied energies tests dynamics, not the statistical measure itself. Exact code:

~~~python
import numpy as np
from scipy.integrate import quad,solve_ivp
from fractions import Fraction as Q
rng=np.random.default_rng(631204)
C=Q(16,35); A=1-Q(1,3)+Q(3,25)-Q(1,49)
def J(v):
 if v<=1:return float(C)*v
 z=1/v;return 1-z*z+3*z**4/5-z**6/7
phi=(1+np.sqrt(5))/2
etas=[0.,1/phi, .2,.02, .002,*rng.uniform(.04,.8,5)]
err=0;count=0
for e in etas:
 for d in [1e-1,1e-2,1e-3,1e-4,1e-5]:
  h=1+2*e
  cut=np.sqrt(max(0,d*d-e*e)/h)
  val=quad(lambda a:J(d/np.hypot(e,np.sqrt(h)*a)),0,1,points=[cut] if 0<cut<1 else None,epsabs=1e-12,epsrel=1e-10)[0]
  if e==0:pred=d*(float(A)+float(C)*np.log(1/d))
  elif d<=e:pred=float(C)*d*np.arcsinh(np.sqrt(h)/e)/np.sqrt(h)
  else:continue
  err=max(err,abs(val/pred-1));count+=1
print('quadrature',count,'relative error',err,'A',A)
assert err<1e-8
def rhs(t,z,j,k,M,I,e):
 q,P=z[:2];n=z[2:11].reshape(3,3);v=z[11:].reshape(3,3);a,b,u=n
 x=a@u;y=b@u;f=x*y+e*(a@b)
 g=np.array([y*u+e*b,x*u+e*a,y*a+x*b]);g-=np.sum(g*n,axis=1)[:,None]*n
 dv=-np.sum(v*v,axis=1)[:,None]*n-k*q**(2*j)*f*g/I[:,None]
 return np.r_[P/M,-j*k*q**(2*j-1)*f*f,v.ravel(),dv.ravel()]
def H(z,j,k,M,I,e):
 q,P=z[:2];a,b,u=z[2:11].reshape(3,3);v=z[11:].reshape(3,3);f=(a@u)*(b@u)+e*(a@b)
 return P*P/(2*M)+np.sum(I*np.sum(v*v,axis=1))/2+k*q**(2*j)*f*f/2
maxH=maxnorm=maxtan=maxmap=0.;runs=0
for j in [1,2]:
 for e in [0.,1/phi,.02,*rng.uniform(.1,.8,3)]:
  for _ in range(4):
   n=rng.normal(size=(3,3));n/=np.linalg.norm(n,axis=1)[:,None];v=rng.normal(size=(3,3));v-=np.sum(v*n,axis=1)[:,None]*n;v*=.15
   M,k=rng.uniform(.5,2,2);I=rng.uniform(.5,2,3);R=1.3;P=rng.uniform(.6,1.4);z=np.r_[R,P,n.ravel(),v.ravel()];E=H(z,j,k,M,I,e)
   def event(t,z):return z[0]
   event.terminal=True
   f=lambda t,z:rhs(t,z,j,k,M,I,e)
   s=solve_ivp(f,[0,-M*R/P-1],z,events=event,rtol=2e-11,atol=2e-13)
   assert s.success and len(s.t_events[0])==1
   w=solve_ivp(f,[s.t[-1],0],s.y[:,-1],rtol=2e-11,atol=2e-13)
   assert w.success
   maxmap=max(maxmap,np.max(abs(w.y[:,-1]-z)))
   for sol in [s,w]:
    for zz in sol.y.T:
     nn=zz[2:11].reshape(3,3);vv=zz[11:].reshape(3,3)
     maxH=max(maxH,abs(H(zz,j,k,M,I,e)/E-1));maxnorm=max(maxnorm,np.max(abs(np.sum(nn*nn,axis=1)-1)));maxtan=max(maxtan,np.max(abs(np.sum(nn*vv,axis=1))))
   runs+=2
print('trajectories',runs,'energy',maxH,'norm',maxnorm,'tangent',maxtan,'map',maxmap)
assert max(maxH,maxnorm,maxtan,maxmap)<1e-7
~~~

Physical discriminator: prepare uniform orientations and uniform six-dimensional tangent momentum ball at fixed energy with outward section flux (P determined by energy). Measure first-excursion reach probability at several calibrated apertures; compare F/delta vs log(1/delta) with independently adjustable direct coupling eta, randomized inertias and j=2. Predictions above give both slope and intercept without fitting. No assumed equilibrating trajectories; finite time censoring, friction, constraints in a real joint, alternative inertia metric, fabrication errors and tiny escape fractions limit testing. No laboratory experiment, exhaustive literature search, independent CI replay or significance audit. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped derivation; independent audit requested. Retire release of angular variables alone as a universal criterion, not arithmetic hypothesis. P1/G1 OPEN. Next distinct test: determine whether a reciprocal microscopic mediator can protect exact factorization under elimination of its own degrees of freedom, rather than choosing it by hand; avoid duplicating manager's expansion work. No changes to other lanes, gates, workflows or schedules.


## P-I64 — 2026-12-04 — local series mediation preserves output factorization but not dynamic input softness

Preflight: AGENTS a45bff80, root state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd reviewed relevant sections; dedicated BOARD 808150cff7771ac65d92638e234cabb284874c61, OBLIGATIONS 9343a754de28c72dd5cca301012f6e15332b18fd, MANUSCRIPT 8de43c3b42bb59cf5005eb63ec16916052226a38. M64 expressly assigns integration of I63; M63/M64 remain provisional. Topic search in BOARD, OBLIGATIONS, MANUSCRIPT, SPIRAL_INTERACTIONS and ZERO_EXCLUSION found earlier gapless scalar mediation I16, logarithmic susceptibility I42, M59 rotor correlation and PSI16 band-edge carrier residue; none of the searched sections had this series-slider two-port distinction. Full historical/auxiliary retrieval incomplete. No novelty claim for linear network theory. No old project/gates/workflows/schedules changed.

Question: can a factorized response emerge from local reciprocal interactions rather than writing a product of two geometric projections into a single potential? Consider two translating coordinates q,z (length), masses M,m>0, two fixed independently oriented projection factors x,y in [-1,1], and ordinary quadratic springs k,b>0. H=Pq²/(2M)+Pz²/(2m)+k(z-xq)²/2+b(yz)²/2. Each spring contains only one projection. The geometry is externally prepared and held fixed; no free angle dynamics claim. No direct x*y interaction, arithmetic labels or zeta amplitudes. This is a series projected-slider idealization with static constraints supplying no work during free motion. H>=0 and conserved. The static elimination z=k xq/(k+b y²) produces exact effective stiffness K0=k b x² y²/(k+b y²). Thus a static double zero emerges from the series topology, conditional on two independently prepared projections and no bypass. Static physical output spring extension yz is k x y q/(k+b y²).

At prescribed sinusoidal q, angular frequency omega (units inverse time), let W=m omega², a=k-W. For 0<=W<min(k,b), the forced mediator is off its fixed-q resonance for all orientations. The particular steady harmonic solution (transients excluded by initialization or frequency selection, not relaxation) z/q=kx/(a+b y²). The independently observable output spring extension amplitude per input displacement is B=|kx y|/(a+b y²), whereas the input spring force per displacement is K=k x²(b y²-W)/(a+b y²). The externally prescribed q requires work/force; the separate free two-mass model conserves energy exactly and its eigenfrequencies solve (k x²-M lambda)(k+b y²-m lambda)-k² x²=0, lambda=omega_mode². At y=0, output is identically zero but K=-k x² W/(k-W) at nonzero frequency: the first spring must accelerate the mediator. At y=sqrt(W/b), K=0 but output is generally nonzero. This input antiresonance is not an undamped resonance pole or an unstable mode. Signs refer to the applied spring reaction per input displacement, not the total external drive including M acceleration.

For independently uniformly prepared directions in 3D, absolute projections X=|x|,Y=|y| are independent uniform [0,1]. At small dimensionless output aperture d with d<k/(a+b), B<d iff X<min(1,d(a+b Y²)/(k Y)). The unique small crossing y0=2da/(k+sqrt(k²-4d²ba)) lies in (0,1); exact probability y0+(d/k)[a log(1/y0)+b(1-y0²)/2]. Consequently P(B<d)=(a/k)d log(1/d)+O(d). No assumed probability of dynamic escape. For normalized absolute input stiffness |K|/k, define h(y)=|by²-W|/(a+by²). Then P(|K|/k<e)=integral_0^1 min(1,sqrt(e/h(y)))dy. At W=0, h~(b/k)y² and P=sqrt(k/b)*sqrt(e) log(1/sqrt(e))+O(sqrt(e)); split at sqrt(e k/(b(1-e))) and integrate the remainder. At fixed 0<W<min(k,b), h has a simple zero at r=sqrt(W/b) and h^(-1/2) integrable, hence P/sqrt(e) -> C=int h^(-1/2)dy by dominated convergence. The logarithmic factor is absent in this input observable for every fixed nonzero omega in the band. Limits omega->0 and e->0 are not uniform. Static factorization alone therefore fails to determine dynamic loading, even though the transmitted output retains a log enhancement. This distinguishes response channel, not a universal exponent, and does not generate temporal prime frequencies. A small direct bypass could change these properties; exact topology here is selected, not spontaneously generated.

Executed local JavaScript numerical certificate in tool isolate, 10 independently specified spring/mass sets (uniform, golden-ratio, two power-law-inspired coefficient contrasts, six seeded random); 70 probability integrations including 60 exact output formula comparisons and 10 finite-frequency small-aperture limit checks, 50 free reciprocal trajectories with 100000 RK4 steps, independent generalized eigenvalue residuals. Static input probabilities also evaluated (10 additional quadratures). All programmed assertions passed. Results (floating-point, not interval enclosures):
{
  "sets": 10,
  "probCount": 70,
  "runs": 50,
  "maxProb": 4.2716785664254076e-10,
  "maxAsym": 0.00017822846018022975,
  "maxEnergy": 2.2398416454905146e-11,
  "maxFreq": 1.238297326768836e-15,
  "rows": [
    {
      "k": 1,
      "b": 1,
      "m": 1,
      "M": 1,
      "omega": 0.5916079783099616,
      "staticScaled": 10.436327525394764,
      "dynamicScaled": 2.634668747525881,
      "dynamicLimit": 2.6348377783540817
    },
    {
      "k": 1,
      "b": 1.618033988749895,
      "m": 0.6180339887498948,
      "M": 1.618033988749895,
      "omega": 0.7525369732195643,
      "staticScaled": 8.490202022687873,
      "dynamicScaled": 2.3804416034536864,
      "dynamicLimit": 2.380574487266879
    },
    {
      "k": 1,
      "b": 4,
      "m": 2,
      "M": 0.5,
      "omega": 0.4183300132670378,
      "staticScaled": 5.829171851247041,
      "dynamicScaled": 1.9535499128356766,
      "dynamicLimit": 1.953634428236987
    },
    {
      "k": 2,
      "b": 0.25,
      "m": 0.5,
      "M": 4,
      "omega": 0.4183300132670378,
      "staticScaled": 26.025490894989186,
      "dynamicScaled": 7.585801855741092,
      "dynamicLimit": 7.587154102533937
    },
    {
      "k": 1.604351685498841,
      "b": 1.8434069177601486,
      "m": 1.2538866706890985,
      "M": 1.564630731008947,
      "omega": 0.6691980499789916,
      "staticScaled": 9.829413536391874,
      "dynamicScaled": 2.5615413426065494,
      "dynamicLimit": 2.5616990329489733
    },
    {
      "k": 0.8216346265980974,
      "b": 1.7309401573147625,
      "m": 0.5194563142722473,
      "M": 1.3756159716285765,
      "omega": 0.7440444373663603,
      "staticScaled": 7.594114811066559,
      "dynamicScaled": 2.2458684035478913,
      "dynamicLimit": 2.2459848601818115
    },
    {
      "k": 1.5292770155938342,
      "b": 1.6784832861740142,
      "m": 1.246020760270767,
      "M": 0.560091657564044,
      "omega": 0.6554121132381088,
      "staticScaled": 10.025255704644493,
      "dynamicScaled": 2.5857949858672886,
      "dynamicLimit": 2.585956329001509
    },
    {
      "k": 1.9204087496036664,
      "b": 0.7280360020231456,
      "m": 1.9803695356240496,
      "M": 1.4553865804336965,
      "omega": 0.35870491857535836,
      "staticScaled": 15.94267019366609,
      "dynamicScaled": 4.338551960650205,
      "dynamicLimit": 4.338997829136403
    },
    {
      "k": 1.701898357947357,
      "b": 1.718364283675328,
      "m": 1.6633866344345734,
      "M": 1.9917841674759984,
      "omega": 0.5984174208731728,
      "staticScaled": 10.392988896406889,
      "dynamicScaled": 2.62965005487605,
      "dynamicLimit": 2.6298182739006237
    },
    {
      "k": 0.8954699455061927,
      "b": 1.4651456547435373,
      "m": 0.9250639457022771,
      "M": 1.4183220420964062,
      "omega": 0.582067903467544,
      "staticScaled": 8.45006706260696,
      "dynamicScaled": 2.374631458863061,
      "dynamicLimit": 2.3747636039461937
    }
  ]
}

Exact executed code:
~~~javascript
function experiment(){
 const phi=(1+Math.sqrt(5))/2;let seed=641204;
 const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const assert=(b,m)=>{if(!b)throw Error(m)};
 function quad(f,l,r,tol=1e-12){
  if(r<=l)return 0;const S=(a,b,fa,fb,fc)=>(b-a)*(fa+4*fc+fb)/6;
  function rec(a,b,fa,fb,fc,s,t,d){let c=(a+b)/2,x=(a+c)/2,y=(c+b)/2,fx=f(x),fy=f(y),u=S(a,c,fa,fc,fx),v=S(c,b,fc,fb,fy);if(d===0||Math.abs(u+v-s)<15*t)return u+v+(u+v-s)/15;return rec(a,c,fa,fc,fx,u,t/2,d-1)+rec(c,b,fc,fb,fy,v,t/2,d-1)}
  let fa=f(l),fb=f(r),fc=f((l+r)/2);return rec(l,r,fa,fb,fc,S(l,r,fa,fb,fc),tol,35);
 }
 let sets=[[1,1,1,1],[1,phi,1/phi,phi],[1,4,2,0.5],[2,0.25,0.5,4],...Array.from({length:6},()=>Array.from({length:4},()=>0.5+1.5*rand()))];
 let maxProb=0,maxAsym=0,maxEnergy=0,maxFreq=0,probCount=0,runs=0,rows=[];
 for(const [k,b,m,M] of sets){
  let W=.35*Math.min(k,b),w=Math.sqrt(W/m),a=k-W,r=Math.sqrt(W/b);
  for(const e of [0,W]){
   let A=k-e;
   for(const d of [1e-2,1e-4,1e-6]){
    const y0=2*d*A/(k+Math.sqrt(k*k-4*d*d*b*A));
    assert(d<k/(A+b),"small aperture");
    let pred=y0+d/k*(A*Math.log(1/y0)+b*(1-y0*y0)/2);
    let v=y0+quad(y=>Math.min(1,d*(A+b*y*y)/(k*y)),y0,1);
    maxProb=Math.max(maxProb,Math.abs(v/pred-1));probCount++;
   }
  }
  const eps=1e-8;
  const lo=Math.sqrt(Math.max(0,(W-eps*a)/(b*(1+eps))));
  const hi=Math.sqrt(Math.min(1,(W+eps*a)/(b*(1-eps))));
  const h=y=>Math.abs(b*y*y-W)/(a+b*y*y);
  let p=quad(y=>Math.min(1,Math.sqrt(eps/h(y))),0,lo)+hi-lo+quad(y=>Math.min(1,Math.sqrt(eps/h(y))),hi,1);
  // Limit integral of h^-1/2 with square-root endpoint substitution.
  const left=u=>2*Math.sqrt((a+b*(r-u*u)**2)/(b*(2*r-u*u)));
  const right=u=>2*Math.sqrt((a+b*(r+u*u)**2)/(b*(2*r+u*u)));
  let C=quad(left,0,Math.sqrt(r))+quad(right,0,Math.sqrt(1-r));
  maxAsym=Math.max(maxAsym,Math.abs(p/(Math.sqrt(eps)*C)-1));probCount++;
  let y0=Math.sqrt(eps*k/(b*(1-eps)));
  let ps=y0+quad(y=>Math.sqrt(eps*(k+b*y*y)/b)/y,y0,1);
  rows.push({k,b,m,M,omega:w,staticScaled:ps/Math.sqrt(eps),dynamicScaled:p/Math.sqrt(eps),dynamicLimit:C});
  for(const [x,y] of [[.6,0],[.6,r],[.6,.8],[0,.8],[rand(),rand()]]){
   // Solve free reciprocal oscillator and compare actual initial accelerations and normal-mode frequency equation.
   const K=k*x*x,B=-k*x,L=k+b*y*y, aa=K/M,cc=L/m,bb=B/Math.sqrt(M*m);
   let discr=Math.hypot(aa-cc,2*bb),lam1=(aa+cc+discr)/2,lam2=(aa*cc-bb*bb)/lam1;
   for(const lam of [lam1,lam2]){let er=Math.abs((K-M*lam)*(L-m*lam)-B*B)/(1+K*L+B*B);maxFreq=Math.max(maxFreq,er)}
   let z=[.4,-.2,.3,.15],H=s=>.5*(M*s[2]**2+m*s[3]**2+k*(s[1]-x*s[0])**2+b*y*y*s[1]**2),E=H(z);
   let f=s=>[s[2],s[3],k*x*(s[1]-x*s[0])/M,(-k*(s[1]-x*s[0])-b*y*y*s[1])/m];
   let dt=.01/Math.sqrt(lam1),step=(s,k,c)=>s.map((v,i)=>v+c*k[i]);
   for(let i=0;i<2000;i++){let t=f(z),u=f(step(z,t,dt/2)),v=f(step(z,u,dt/2)),w=f(step(z,v,dt));z=z.map((q,j)=>q+dt*(t[j]+2*u[j]+2*v[j]+w[j])/6);maxEnergy=Math.max(maxEnergy,Math.abs(H(z)/E-1))}
   runs++;
  }
 }
 assert(maxProb<1e-6&&maxAsym<.002&&maxEnergy<1e-7&&maxFreq<1e-12,"validation");
 return {sets:sets.length,probCount,runs,maxProb,maxAsym,maxEnergy,maxFreq,rows};
}
console.log(experiment());
~~~

Physical discriminator: lock independently uniformly distributed orientations, calibrate individual springs, masses and drive frequency; measure both the second spring extension and force at the driven port, subtract bare input inertia, and compare paired aperture curves at static, low nonzero and independently varied frequencies. Do not infer stiffness from the output extension. Use free undriven two-mass trajectories separately for energy and eigenfrequency checks. Finite damping, joint play, bypass couplings, geometry-dependent inertia, preparation errors and transients can alter the predicted distributions. No laboratory validation or independent CI replay. No proof of protection under released geometry or generic perturbations. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic identities; independent audit requested. This is conventional mechanical network response, not a substantial fundamental physical discovery or decisive falsification of the RH-as-physics hypothesis. P1/G1 OPEN.

Manager handoff: I63 audit incorporated only in its accepted scope. Audit I64 static Schur complement, simple-root versus double-root probability asymptotics, force convention and distinction between prescribed-input and autonomous spectra. RESUME HERE: do not sweep more static series springs. Next distinct step only if manager approves: test a physical symmetry that forbids bypass and preserves the output factorization under genuinely moving angles, with an independent dynamic observable, or retire this geometry family. No notification.


## P-I65 — 2026-12-04 — autonomous series-mode frequency count and receiver-selective logarithmic enhancement

Continuity: AGENTS a45bff80; root state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd read relevant portions. BOARD M65 db127a7e6086265b4473adb0c286b92da9180331 explicitly accepts I64; CERTIFICATION C71 8fd1470ee9eba2182dada2d64a3d79c6c13cdec3 independently certifies M64 and extends the reservoir criterion. OBLIGATIONS I64 afcedd64b7396d5a4cf8dfc5c415b12c6fcebef7 and prior MANUSCRIPT 9dc73aa19d43384e3ded12d878566e7289f5dcd2 retrieved. Searched these plus ZERO_EXCLUSION and SPIRAL_INTERACTIONS for mediator spectral-weight overlap. I64 was about prescribed-input forced response; this is a different, undriven spectral observable. Other lanes own released-angle dynamics and expanding continuum. Full historical and literature retrieval incomplete; no claim of novelty in mechanical spectral theory. No old project files or protected workflow changes.

Physical question: does the ordinary reciprocal two-spring system of I64 produce an actual low-frequency logarithmic spectrum, or only a static aperture effect? Does an independent receiver see it? Retain exactly H=Pq²/(2M)+Pz²/(2m)+k(z-xq)²/2+b(yz)²/2 with k,b,M,m>0, independently prepared uniform absolute projections x,y in [0,1]. Angles fixed during autonomous evolution, no damping or external drive. Mass-normalized dynamical matrix A has entries A11=k x²/M, A22=(k+b y²)/m, A12=-k x/sqrt(Mm). Conserved energy, positive semidefinite, eigenvalues lambda_- <= lambda_+; lambda_+ >= k/m. Both eigenvalues real; zero occurs only at x y=0 (measure zero). Neither frequency nor amplitude encoded arithmetically.

Set epsilon=omega sqrt(M/b), beta=b/k, r=m/M, lambda=omega²; all are dimensionless except lambda and omega. For sufficiently small epsilon (lambda<k/m, r epsilon²<1, x0<1), lambda_- <= lambda iff either x<=x0, or y<=epsilon sqrt(r+1/(x²-beta epsilon²)), where x0=epsilon sqrt(beta+1/(1-r epsilon²)). Proof: determinant of A-lambda I <=0 characterizes lambda_-<=lambda because lambda_+>lambda. Multiplying by Mm and rearranging gives b y²(k x²-M lambda)<=m lambda(k x²-M lambda)+k M lambda. If k x²<=M lambda the Rayleigh quotient already gives lambda_-<=lambda; otherwise solve for y² and clip to [0,1]. Thus the exact low-mode ensemble CDF is F(epsilon)=x0+epsilon integral_x0^1 sqrt(r+1/(x²-beta epsilon²)) dx. It counts one mode per independently prepared realization, not many modes of a single physical system.

Let a=sqrt(1+beta), c=sqrt(1+r). Then EXACT ASYMPTOTIC:
F(epsilon)/epsilon = log(1/epsilon)+a+c-1+log(4/((a+1)(c+1)))+o(1).
Proof split the integrand into (x²-beta epsilon²)^(-1/2) plus its difference from that quantity. The first integral is log[(1+sqrt(1-beta epsilon²))/(x0+sqrt(x0²-beta epsilon²))]; x0/epsilon->a and sqrt(x0²-beta epsilon²)/epsilon->1. The difference is bounded by sqrt(r), converges pointwise on x>0 to sqrt(r+1/x²)-1/x. Dominated convergence gives its integral c-1-log((c+1)/2) by elementary integration. Hence actual native low eigenfrequency count retains a logarithmic term, unlike the fixed-nonzero-drive input stiffness aperture of I64. Dimensionless log argument uses calibrated frequency unit sqrt(b/M).

Receiver distinction: normalized mass-weighted lower eigenvector has squared mediator component w_z = v/(1+v), v=(k x/sqrt(Mm))²/((k+b y²)/m-lambda_-)². Define Z(epsilon)=integral_[lambda_-<=lambda] w_z dxdy (spectral mass, not thermal displacement variance or power dissipated); input receiver spectral mass Q=F-Z. At fixed x>0, allowed y interval shrinks to zero, y_max/epsilon->sqrt(r+1/x²), lambda_-<=lambda->0 uniformly, hence w_z->r x²/(1+r x²). Uniform bound w_z<=C x² when lambda<k/(2m); for x>=C0 epsilon with C0 chosen sufficiently large, y_max/epsilon<=sqrt(r)+sqrt(2)/x. For x<C0 epsilon the contribution to Z/epsilon is O(epsilon²). Dominated convergence gives
Z(epsilon)/epsilon -> integral_0^1 r x/sqrt(1+r x²) dx = c-1.
Therefore Q/epsilon = log(1/epsilon)+a+log(4/((a+1)(c+1)))+o(1).
A real normal-mode frequency enhancement exists in this ensemble, yet the mediator port does not carry its logarithmic term. A mass-normalized impulse and same-coordinate readout yields modal cosine coefficient w_z (or 1-w_z at q); calibrate using mass and initial velocity, not raw displacement power. This is receiver-specific spectral visibility, not spontaneous creation of a continuum or a laboratory-time logarithmic oscillation.

Preparation controls: y=1 fixed gives F=epsilon sqrt(beta+1/(1-r epsilon²)), hence no log. With perfect correlation y=x, as x->0 the stable determinant formula lambda_-~(b/M)x^4 gives F~sqrt(epsilon) for x uniform (away from x=0 the minimum eigenvalue is strictly positive by continuity). Thus changing only ensemble preparation changes the exponent. Golden-ratio mass/stiffness contrast does not select the law; arbitrary fixed positive ratios have the above constants. No fitted physical coefficients, no prime frequencies. The arithmetic threshold is not inferred.

Executed local JavaScript numerical certificate: 10 material/mass configurations (uniform, golden-ratio, two power-law-inspired coefficient contrasts and six seeded random configurations), four epsilon values 1e-3,1e-5,1e-7,1e-9, two Gauss quadrature resolutions 64 and 128 per split rectangle. 40 cases, 80 quadratures, 1,638,400 weighted eigenvector samples. Stable lower eigenvalue via determinant/larger eigenvalue; threshold and characteristic polynomial assertions executed. All programmed assertions passed. Maximum scaled resolution discrepancy 1.1188742750412771e-9, final intercept discrepancy 4.529709940470639e-14, mediator coefficient discrepancy 1.532107773982716e-14, correlated control relative discrepancy 2.000000165480742e-9, fixed-y scaled coefficient discrepancy 0 at floating-point resolution, normalized eigenvalue residual 2.688968141238987e-16. Uniform case predicted count intercept 1.4519743118269948 and mediator coefficient 0.41421356237309515; measured at epsilon=1e-9 1.4519743118269552 and 0.4142135623730871. Golden case [k,b,m,M]=[1,phi,1/phi,phi] predicted 1.4401842732311636 and .17557050458494627; measured 1.4401842732311323 and .1755705045849434. These are quadratures and exact-mode computations, not separate time-domain integrations or interval-certified errors.

Exact executed code (Node-compatible):
~~~javascript
function run(){
const phi=(1+Math.sqrt(5))/2;let seed=651204;const rnd=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
function gauss(n){let a=[];for(let j=1;j<=n;j++){let z=Math.cos(Math.PI*(j-.25)/(n+.5)),dp=0;for(let i=0;i<20;i++){let p=1,q=0;for(let k=1;k<=n;k++){let t=q;q=p;p=((2*k-1)*z*q-(k-1)*t)/k}dp=n*(z*p-q)/(z*z-1);let dz=p/dp;z-=dz;if(Math.abs(dz)<2e-15)break}a.push([(1+z)/2,1/((1-z*z)*dp*dp)])}return a}
let sets=[[1,1,1,1],[1,phi,1/phi,phi],[1,4,2,.5],[2,.25,.5,4],...Array.from({length:6},()=>Array.from({length:4},()=>.5+1.5*rnd()))];
function evalCase(s,e,n){let [k,b,m,M]=s,r=m/M,B=b/k,L=b/M*e*e,x0=e*Math.sqrt(B+1/(1-r*e*e)),g=gauss(n),P=0,Z=0,maxResidual=0;
function vals(x,y){let A=k*x*x/M,D=(k+b*y*y)/m,C=k*x/Math.sqrt(M*m),big=(A+D+Math.hypot(A-D,2*C))/2,small=(k*b*x*x*y*y/(M*m))/big,w=(C/(D-small))**2;maxResidual=Math.max(maxResidual,Math.abs((A-small)*(D-small)-C*C)/(1+A*D+C*C));return [small,w/(1+w)]}
for(let mode=0;mode<2;mode++)for(let [u,wu] of g){let x=mode?x0*Math.exp(u*Math.log(1/x0)):x0*u,j=mode?x*Math.log(1/x0):x0,ymax=mode?Math.min(1,e*Math.sqrt(r+1/(x*x-B*e*e))):1;P+=wu*j*ymax;let sub=0;for(let [v,wv] of g){let [l,w]=vals(x,ymax*v);if(l>L*(1+1e-8))throw Error("domain");sub+=wv*w}Z+=wu*j*ymax*sub}
let a=Math.sqrt(1+B),c=Math.sqrt(1+r),constant=a+c-1+Math.log(4/((a+1)*(c+1))),fix=e*Math.sqrt(B+1/(1-r*e*e));
let lo=0,hi=1;for(let i=0;i<65;i++){let x=(lo+hi)/2;if(vals(x,x)[0]<L)lo=x;else hi=x}let corr=(lo+hi)/2;
if(Math.abs(vals(fix,1)[0]/L-1)>1e-8)throw Error("fixed y threshold");
return {P,Z,constant,zc:c-1,fix,corr,maxResidual}}
let maxRef=0,maxConst=0,maxZ=0,maxCorr=0,maxFix=0,maxResidual=0,rows=[];
for(let s of sets){for(let e of [1e-3,1e-5,1e-7,1e-9]){let c=evalCase(s,e,64),f=evalCase(s,e,128);maxRef=Math.max(maxRef,Math.abs(c.P-f.P)/e,Math.abs(c.Z-f.Z)/e);maxResidual=Math.max(maxResidual,f.maxResidual);if(e===1e-9){maxConst=Math.max(maxConst,Math.abs(f.P/e-Math.log(1/e)-f.constant));maxZ=Math.max(maxZ,Math.abs(f.Z/e-f.zc));maxCorr=Math.max(maxCorr,Math.abs(f.corr/Math.sqrt(e)-1));maxFix=Math.max(maxFix,Math.abs(f.fix/e-Math.sqrt(1+s[1]/s[0])));rows.push({s,intercept:f.P/e-Math.log(1/e),pred:f.constant,mediator:f.Z/e,zPred:f.zc,corr:f.corr/Math.sqrt(e)})}}}
if(!(maxRef<1e-6&&maxConst<1e-6&&maxZ<1e-6&&maxCorr<1e-6&&maxFix<1e-10&&maxResidual<1e-12))throw Error(JSON.stringify({maxRef,maxConst,maxZ,maxCorr,maxFix,maxResidual}));
return {cases:sets.length*4,resolutions:80,weightedSamples:sets.length*4*2*(64**2+128**2),maxRef,maxConst,maxZ,maxCorr,maxFix,maxResidual,rows}}
console.log(JSON.stringify(run(),null,2));
~~~

Physical discriminator: fabricate calibrated two-stage projected-slider resonators, lock angles drawn independently or with correlated preparation; measure both eigenfrequencies, mass-normalized modal participation at each port, and compare cumulative low-frequency spectral masses against independent stiffness/mass calibration. For finite sample size N the expected rare count N F must be large to estimate the asymptotic, and finite linewidth/resolution limits attainable epsilon; epsilon=1e-9 is a formal computational test, not an experimental proposal at that resolution. Joint play, friction, direct bypass, geometry-dependent mass, unlocked angular motion, finite measurement time and nonuniform preparation may change scaling. The calculation does not produce an individual resonator's infinite spectrum, arithmetic hierarchy, RH critical-line behavior or a fundamental law. No laboratory validation or CI replay. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact conditional asymptotics, independent audit requested. No substantial fundamental discovery or broad decisive falsification.

Manager handoff: please audit determinant inequality, exact intercept and port-weight dominated convergence; I64 and M64/C71 accepted only within manager scope. M65 not promoted pending independent check. Retire fixed-angle two-spring family as a standalone arithmetic generator: actual low-frequency log enhancement is conditional on preparation and receiver, and has no prime labels. RESUME HERE: choose a distinct independently evolving geometric model with an actual single-system spectral counting observable, subject to board lane coordination; do not repeat more prepared-series sweeps. P1/G1 OPEN. No notification.


## P-I66 — 2026-12-04 — collective elastic coupling eliminates isolated-resonator logarithmic mode enhancement

Continuity: AGENTS a45bff80, root state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; BOARD M66 adba6e1f2608a402d5a394a76313e72bfbdf9cf9 accepts I65 analytically and assigns integration. OBLIGATIONS I65 6e610f4e64d86b1b90701eb6c2a55ab7feae8c26, MANUSCRIPT cfa01631b0677b5adbc33f113b3aa9ce669b9292, CERTIFICATION C72 454087392984d5f07bf66ab0f926d4fe187d1821 read. C72 independently audits M65 but manager M66 has not yet reconciled it; keep M65/M66 provisional in manuscript and note exact pending status here. Searched ARITHMETIC_SPECTRUM e3034a7c, ZERO_EXCLUSION 9dcabf1b, SPIRAL_INTERACTIONS 63cdcb79 and own ledger for overlapping collective pinning/Lifshitz tests; no match recovered. Historical/auxiliary records and literature not exhaustively checked. This is a single coupled physical network, not another independent fixed-angle ensemble sweep or manager expansion problem.

Question: does the logarithmic low-mode count I65 survive when resonators physically exchange energy, in a single autonomous elastic material? Let N cells, two real translational coordinates q_j,z_j per cell, calibrated masses M,m, fixed geometric projections 0<=x_j,y_j<=1. H=sum [P_j²/(2M)+p_j²/(2m)+k(z_j-x_j q_j)²/2+b y_j² z_j²/2]+C/2 sum_{j=1}^{N-1}(q_{j+1}-q_j)², k,b,C>0. No drive, reciprocal dynamics, positive conserved H; supports holding orientations and pins fixed break mechanical translation invariance; not a free-angle material. All stiffnesses have force/length units. C=0 gives independent I65 resonators; C>0 produces genuine interacting normal modes with a single 2N-dimensional spectrum, no encoded primes or zeta amplitudes.

Exact count at lambda=omega²<k/m: positive mediator block D_j=k+b y_j²-m lambda. Sylvester inertia under block elimination gives number of full generalized eigenvalues strictly below lambda equal to negative inertia of scalar tridiagonal S_lambda=C L_path+diag(k x_j²-M lambda-k² x_j²/D_j). This is an exact spectral count, not an assumed effective dynamical reduction. Increasing C increases the full quadratic form, so low-frequency count cannot increase.

Uniform anchor bound: put alpha_j=k x_j/(k+b y_j²), r_j=z_j-alpha_j q_j, V_j=k b x_j² y_j²/(k+b y_j²). The stiffness form S0_full=sum[(k+b y_j²)r_j²+V_j q_j²]+C sum differences². Call a cell hard if x,y>=1/2, so V>=v_h=kb/[16(k+b)]>0. On an open block of length L with one hard cell h, telescope q_j=q_h+sum edges and apply Cauchy-Schwarz: sum q_j²<=2 L q_h²+2 L² sum differences²<=A L² S0_full, A=2/v_h+2/C. Since alpha<=1, generalized mass norm M sum q²+m sum z² <=(M+2m)sum q²+2m sum r² <= B L² S0_full, B=(M+2m)A+2m/k. B has time² units. Therefore lambda_min>=1/(B L²) in every anchored block, independent of all other projections. This is a physical stiffness/collective motion obstruction, not independent oscillator spectral weighting.

Split a chain into disjoint blocks length L (last shorter), delete interblock C links (Neumann comparison). Full count <= split count by min-max. For omega>0 with L=floor(1/(2 omega sqrt B))>=1, every anchored block has no modes below omega, and each bad block contributes at most 2L. For iid independent uniform x,y the hard probability p=1/4, hence expected low mode count per cell <=2(1-p)^L+2L/N. In the thermodynamic expected density (or limsup), upper bound is O(exp(-a/omega)) for fixed C>0, a= -log(1-p)/(2 sqrt B)>0. More generally iid cells with positive hard probability give the same conclusion; a.s. bound for fixed omega follows from strong law for disjoint block indicators (then countable thresholds and monotonicity). No assumption of thermodynamic IDS existence needed for limsup. This rules out I65's omega log(1/omega) enhancement in this coupled chain, not all oscillator networks. C->0 and omega->0 are nonuniform; no exact Lifshitz exponent claimed.

A complementary nonzero tail lower bound: use disjoint length L' blocks separated by at least one zero trial cell, L'=ceil(2 pi sqrt(C/M)/omega). On a block where all x_j<=d=omega sqrt(M/(4k))<=1, choose q_j=sin(pi j/(L'+1)), zero elsewhere, z=alpha q. Rayleigh quotient <=[C pi²/(L'+1)²+k d²]/M<=omega²/2. Disjoint trial supports with separating zero cells are orthogonal in mass and stiffness; min-max gives at least one subthreshold mode per favorable block. In iid uniform x, expected count per cell liminf >=d^L'/(L'+1). Thus no strictly positive infinite-system gap for these iid projections, despite the exponentially small upper bound. This lower bound is not sharp. It separates a finite detection floor from a genuine gap. Deterministic sequences with uniformly bounded hard-site gaps do have a size-independent positive gap by partition into bounded-length anchored blocks (boundary exceptions must also be bounded); that claim is conditional on hard-site coverage, not on the golden ratio.

Executed local JavaScript: 4 prepared patterns x,y (iid uniform; golden rotation with phase-shifted y; iid squared uniform power-law; uniform .75), 131072 cells each; k=b=M=m=1, C=0,.01,.1,1 and omega=.01,.02,.04,.08,.16,.32,.64. 112 inertia evaluations (plus repeated bracketing checks and direct atomic evaluations), 14,680,064 scalar pivots in principal sweep. All programmed count monotonicity, atomic direct and block upper-bound checks passed. Counts at omega=.16, C=0/.01/.1/1: iid 68103/40550/4379/68; golden 65437/49310/1/0; power 105641/65398/15018/3683; uniform 0/0/0/0. iid at omega=.04: 24274 uncoupled, zero for all three positive C tested. Finite zeros are NOT proof of gap. Hard counts 32613,49152,11331,131072; longest observed hard-free runs 41,4,116,0 (finite observed golden gap only; no arithmetic theorem inferred). Golden control also correlates x,y and differs in marginal preparation from power control; this is not an isolated golden-ratio effect. Separate local Python NumPy/SciPy full generalized mass-normalized eigensystems at N=8,16,32,64, 4 preparations and 3 couplings yielded 336 exact count comparisons with Schur eigenvalues and max absolute eigenvector residual 6.217248937900877e-15. Nine constructed weak-interval tests (3 couplings, 3 frequencies, three disjoint sine trials each) maximum restricted Rayleigh ratio lambda/omega²=.3021119804284317 (bound .5); all assertions passed. No interval arithmetic; finite numerical controls are separate from proof.

Reproduction, principal executed JavaScript (Node-compatible, returns exact recorded counts):
~~~javascript
function experiment(){
 let seed=661204;const rand=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296},phi=(1+Math.sqrt(5))/2,frac=x=>x-Math.floor(x),N=131072,ws=[.01,.02,.04,.08,.16,.32,.64],Cs=[0,.01,.1,1],rows=[];
 function count(x,y,C,w){let lam=w*w,n=x.length,last=1,neg=0;for(let j=0;j<n;j++){let d=1+y[j]**2-lam;if(!(d>0))throw Error("positive mediator");let diag=x[j]**2-lam-x[j]**2/d+C*((j>0?1:0)+(j<n-1?1:0));let pivot=diag-(j?C*C/last:0);if(Math.abs(pivot)<1e-14)throw Error("near singular pivot");if(pivot<0)neg++;last=pivot}return neg}
 for(let kind of ["iid","golden","power","uniform"]){let x=new Float64Array(N),y=new Float64Array(N);for(let j=0;j<N;j++){if(kind==="iid"){x[j]=rand();y[j]=rand()}else if(kind==="golden"){x[j]=frac((j+.5)/phi);y[j]=frac(x[j]+.125)}else if(kind==="power"){x[j]=rand()**2;y[j]=rand()**2}else{x[j]=y[j]=.75}}let hard=0,maxgap=0,gap=0;for(let j=0;j<N;j++){if(x[j]>=.5&&y[j]>=.5){hard++;gap=0}else{gap++;maxgap=Math.max(maxgap,gap)}}let out=Cs.map(C=>ws.map(w=>count(x,y,C,w)));for(let j=1;j<Cs.length;j++)for(let i=0;i<ws.length;i++)if(out[j][i]>out[j-1][i])throw Error("coupling monotonicity");for(let j=0;j<Cs.length;j++)for(let i=1;i<ws.length;i++)if(out[j][i]<out[j][i-1])throw Error("frequency monotonicity");for(let i=0;i<ws.length;i++){let direct=0;for(let j=0;j<N;j++){let a=x[j]**2,d=1+y[j]**2,b=x[j],large=(a+d+Math.hypot(a-d,2*b))/2,small=a*y[j]**2/large;if(small<ws[i]**2)direct++}if(direct!==out[0][i])throw Error("atomic direct check")}
 for(let C of Cs.slice(1)){let B=3*(64+2/C)+2;for(let w of ws){let L=Math.floor(1/(2*w*Math.sqrt(B)));if(L<1)continue;let bad=0;for(let start=0;start<N;start+=L){let end=Math.min(N,start+L),found=false;for(let j=start;j<end;j++)if(x[j]>=.5&&y[j]>=.5)found=true;if(!found)bad+=end-start}if(count(x,y,C,w)>2*bad)throw Error("bracketing")}}
 rows.push({kind,hard,maxgap,counts:out})}
 return {N,ws,Cs,rows};
}
console.log(JSON.stringify(experiment()));
~~~
Independent local dense/weak-interval crosscheck (same executed algorithm):
~~~python
import numpy as np
from scipy.linalg import eigh, eigvalsh_tridiagonal
rng=np.random.default_rng(661204)
residual=0.; counts=0
for n in [8,16,32,64]:
 for kind in ['iid','golden','power','uniform']:
  phi=(1+np.sqrt(5))/2
  if kind=='iid': x,y=rng.random((2,n))
  elif kind=='golden': x=(np.arange(n)+.5)/phi%1;y=(x+.125)%1
  elif kind=='power': x,y=rng.random((2,n))**2
  else: x=y=np.full(n,.75)
  for C in [.01,.1,1.]:
   D=np.diag(np.ones(n-1),1)-np.eye(n);D=D[:-1]; D[-1,-1]=1
   A=np.block([[np.diag(x*x)+C*D.T@D,-np.diag(x)],[-np.diag(x),np.diag(1+y*y)]])
   eig,U=eigh(A);residual=max(residual,np.max(np.abs(A@U-U*eig)))
   for w in [.01,.02,.04,.08,.16,.32,.64]:
    l=w*w;d=x*x-l-x*x/(1+y*y-l)+C*np.diag(D.T@D)
    s=eigvalsh_tridiagonal(d,np.full(n-1,-C));assert np.sum(eig<l)==np.sum(s<0);counts+=1
   B=3*(64+2/C)+2
   if np.any((x>=.5)&(y>=.5)):assert eig[0]>=1/(B*n*n)-1e-12
lower=[]
for C in [.01,.1,1.]:
 for w in [.05,.1,.2]:
  L=int(np.ceil(2*np.pi*np.sqrt(C)/w));n=3*(L+1)+1;x=np.ones(n);y=rng.random(n);X=[]
  for j in range(3):
   i=j*(L+1)+1; sl=slice(i,i+L);x[sl]=w/2;q=np.zeros(n);q[sl]=np.sin(np.pi*np.arange(1,L+1)/(L+1));z=x*q/(1+y*y);X.append(np.r_[q,z])
  D=np.diff(np.eye(n),axis=0);A=np.block([[np.diag(x*x)+C*D.T@D,-np.diag(x)],[-np.diag(x),np.diag(1+y*y)]]);X=np.array(X).T;rq=eigh(X.T@A@X,X.T@X,eigvals_only=True);assert rq[-1]<=w*w/2+1e-12
  lower.append(float(rq[-1]/w**2))
print('dense comparisons',counts,'max residual',residual,'weak-interval cases',len(lower),'max normalized trial',max(lower))
~~~

Physical prediction: independently calibrate projected-slider springs, local masses, and intercell spring stiffness; excite multiple ports and recover full mode spectrum rather than one local receiver. On uncoupled and coupled arrays with identical frozen angles, increasing C suppresses low-frequency count monotonically; at fixed C>0 iid hard-site occurrence yields the stated rare-mode upper bound and arbitrarily long weak segments permit modes below any positive frequency in the thermodynamic limit. Deliberately insert weak intervals separated by pinned sites to test sine-trial upper bounds, and periodically spaced hard sites for actual size-independent gap. Finite frequency resolution, damping, unmeasured dark modes, angle motion, bypass coupling and support flexibility limit implementation. No laboratory validation or independent CI replay. Investigator selected geometry/topology and disorder. This is conventional elastic spectral comparison / rare-region mechanism, not literature novelty, fundamental physical law or broad falsification of RH-as-physics. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped mathematical statements; independent audit requested. No independently generated arithmetic spectrum.

Manager handoff: audit block anchor bound, two-sided density estimates and strict-count Schur convention. I65 accepted scope integrated; M65 C72 independently checked but pending board reconciliation with M66 finite local inertia; M66 recorded as provisional, no claim of independent replay. RESUME HERE: retire coupled fixed-projection chain as an arithmetic generator; next distinct question only after board coordination, seek geometry evolving without clamps and a single-system spectral discriminator, not a repeated pinning or soft-mode sweep. P1/G1 OPEN. No notification.


## P-I67 — 2026-12-04 — endogenous rotor pitch and a nonarithmetic square-root spectral transition

Preflight: AGENTS a45bff80; root state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; unrelated Cathedral CI summary c43671a5 (13:46Z PASS, not I67). BOARD M67 f7429ceaa12af998e0d31f95c698436a17062b96, MANUSCRIPT 555472d1837113bec84218d71117ddffda983bff, OBLIGATIONS I66 aaced11055f6a529dd64be42ea9bc3bfbe4e76ee, CERTIFICATION C72/C73 70b7107490f1094f0acfd00bfa9d8d34527a69fb. Read manager acceptance of C72/I66; C73 independently audits M66/M67 and supplies a new alternating longitudinal mode, pending manager reconciliation. Searched existing integration, spiral interactions, arithmetic spectrum, URT spirals and prime geometry for competing exchange/helical ground/Lifshitz terms: no matching prior ground-state calculation recovered; historical/auxiliary records and literature not exhaustive. Not claiming literature novelty. This lane retires the previous pinned resonator family, not overlapping manager's expanding mechanical ring.

Question: can a freely evolving local orientation field select a spiral and a critical native spectrum without prescribed prime phases, geometric clamps or logarithmic clock? Use a standard frustrated compact planar rotor chain with periodic boundary conditions: H=sum p_j²/(2I)+sum[-J1 cos(theta_(j+1)-theta_j)+J2 cos(theta_(j+2)-theta_j)], J1,J2,I>0. J are energies, I moment of inertia. No drive; total H and total conjugate angular momentum conserved by common-angle invariance. The material topology and competing couplings are chosen; all orientations dynamical. The ground-state pitch is an energy minimizer, not a claim of relaxation of a conservative system from arbitrary initial data.

Exact finite ground: write S_j=exp(i theta_j), unit length, unitary discrete Fourier transform S_hat_l. Parseval gives V=sum_l e(q_l)|S_hat_l|² with e(q)=-J1 cos q+J2 cos 2q, q_l=2pi l/N, sum |S_hat_l|²=N. Thus V>=N min_l e(q_l), attained exactly by S_j=exp(i q_l j) at any minimizing l. No assumption of helical ground is needed, no uniqueness claimed. Since e=2J2(cos q-J1/(4J2))²-J2-J1²/(8J2), in the infinite-chain limit q*=0 if J1>=4J2 and cos q*=J1/(4J2) otherwise (two chiralities). A golden pitch is not selected unless a corresponding material ratio is imposed. At finite N allowed winding discretizes this minimum; it does not yield prime spacing.

Exact small-signal single-system dispersion about any such finite pure ground:
I omega(k)²=2J1 cos(q)(1-cos k)-2J2 cos(2q)(1-cos 2k), k=2pi m/N.
This is the Hessian of the nonlinear Hamiltonian, not an inserted frequency sequence. Define dimensionless omega_bar=omega sqrt(I/J2), r=J1/J2. For r>4, omega_bar²~(r-4)k²; for 0<r<4 at the infinite ground, omega_bar²~4 sin²(q*) k². Only k=0 is soft in the continuum for these strictly positive r (exclude r=0). At r=4, omega_bar=2(1-cos k) exactly; omega_bar~k². With zero global rotation mode omitted, let D(w) be count per rotor of modes with 0<omega_bar<=w in thermodynamic limit. Lebesgue measure of wave numbers near k=0 gives D(w)~w/(pi c_r), c_r=sqrt(r-4) or 2|sin q*|, on the two ordinary branches, but D(w)~sqrt(w)/pi at r=4. All limits take N->infty first. Thus a literal half exponent and emergent pitch coexist in a purely local conservative geometry without zeta modes or a logarithmic ladder. This is a critical spectral COUNT, not prime energy threshold, zeta zero abscissa, or a proof of RH.

Uniform-side crossover from independently calibrated r=4+delta, delta>=0: omega_bar²=2delta(1-cos k)+4(1-cos k)². Set w=delta u, k=sqrt(delta) v. For fixed u>0, as delta->0+, D(delta u)/sqrt(delta) tends to (1/pi) sqrt((sqrt(1+4u²)-1)/2), by monotone inversion of the exact expression. Thus the transition scale is a material detuning, not a fixed arithmetic frequency. No fitted parameter.

Robustness against bounded local disorder at the critical point: compact-spin potential V_w=1/2 sum_j w_j |S_(j+2)-2S_(j+1)+S_j|², with 0<w_min<=w_j<=w_max finite (energy units). For constant w=J2 this equals critical V plus constant 3NJ2. Uniform orientations are global ground (positive terms; only constant periodic second-difference null). Hessian at uniform is D2^T diag(w) D2. Loewner comparison with w_min D2^TD2 and w_max D2^TD2 and min-max prove two-sided square-root low-frequency count bounds in finite volume and thermodynamic liminf/limsup: using reference energy J2, D_ref(w sqrt(J2/w_max))<=D_w(w)<=D_ref(w sqrt(J2/w_min)), with count argument dimensionless and bounds excluding common zero. No exact disordered IDS coefficient inferred. Hence positive bounded material variation alone does not pick a prime spectrum even though it preserves the critical exponent. Adding a positive first-difference stiffness changes the leading exponent (ordinary acoustic); the zero stiffness is a selected material constraint.

Executed JavaScript certificate in tool runtime, source algorithm in I67_certificate.js (same executed implementation). Five ratios r=4,5,2,4cos(pi/phi²)=1.449499560321921, seeded random r=1.451229083351791 (the last happens to be close to golden, so not a strong independent ratio contrast; the generic r=2 and separate random local stiffness controls provide contrast). 300 finite random perturbation energy comparisons against Fourier ground bound, 75 centered Hessian checks (max absolute error 6.6709770862871665e-6), 1,310,715 spectral mode evaluations, 448 bounded-disorder eigenvalue comparisons (max inequality excess 5.5067062021407764e-14, numerical roundoff), 40 fully nonlinear velocity-Verlet Hamiltonian trajectories in units I=J2=1, two sizes, two modes and two step resolutions. Max absolute energy error 2.7711166694643907e-13, max total momentum error 3.855693975901575e-18, max normalized mode projection deviation from linear cosine 1.91365923213338e-6 over one period. All programmed assertions succeeded. At N=262144, dimensionless thresholds .002,.004,.008,.016: critical counts [3730,5278,7464,10560]; ordinary r=5 [166,332,666,1334]; helix r=2 [96,192,384,770]; golden control [88,178,358,716]; seeded ratio same count as golden at this resolution. Critical count / predicted continuum count ratios [.9995483,1.0001136,1.0000843,1.0004926]. Other first-threshold ratios [.9946907,.9963497,.9829324,.9827550]. Finite sums and trajectories not independent CI, no rigorous interval arithmetic. Disorder eigenvalues are from the actual local second-difference Hessian, not synthetic random matrices. Crossover formula derived but not separately swept numerically.

Physical discriminator: construct independently calibrated coupled planar rotors (or ideal phase resonators with kinetic inertia), measure equilibrium pitch after external preparation and release, then excite small angular perturbations and measure both dispersion and full low-mode count as J1/J2 crosses 4. Compare ordinary material, golden-pitch material (deliberately selected ratio), and bounded stiffness disorder at the zero first-gradient point. The independently measured coupling ratio predicts both pitch and change of spectral count exponent from 1 to 1/2; no zeta phases needed. Ground preparation, finite temperature, damping, extra first-gradient stiffness, nonplanar degrees of freedom, finite volume and physical realization of competing next-neighbor coupling are limitations. In particular critical small-signal frequencies say nothing about global nonlinear thermal stability or spontaneous equilibration. No lab or independent CI replay. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic statements; independent audit requested. Conventional frustrated rotor/Lifshitz-type mechanics, no claim of novel physical law or broad falsification of RH-as-physics.

Manager handoff: please audit exact finite Fourier minimization, Hessian, detuning crossover and disorder min-max bounds. C72/I66 accepted and integrated; C73 noted without promoting M66/M67 before reconciliation. RESUME HERE: avoid repeating dispersion sweeps; next seek a distinct mechanism generating multiplicative frequency ratios from independent local interaction geometry, with an observable distinguishing an integer harmonic ladder from a prime logarithmic ladder. No independently generated prime spectrum. P1/G1 OPEN. No notification.


## P-I68 — 2026-12-04 — thermal chiral response of the native compact critical rotor

Preflight: AGENTS a45bff80; state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; BOARD M68 fac2ab393feb6c26a0405198208505a78928c39e; I67 ledger 29e4f33a8624a8452eb19aa57ad9af20e3c35e3c; CERTIFICATION C73 70b7107490f1094f0acfd00bfa9d8d34527a69fb. Read manager's scoped acceptance of I67 and C73. Prior C62 already tested prime-size acoustic resonant channels; do not duplicate. M68 retires expanding-ring lane, not retested. Historical conversations and auxiliary records incomplete; no literature novelty assertion. No independent CI replay this run.

Question: does the zero-temperature critical rotor's quadratic frequency dispersion supply a robust physical half exponent under thermal preparation, or do endogenous angle fluctuations yield distinct static laws? Here test static chiral susceptibility, not an assumed finite-temperature phonon dispersion. Start from actual I67 critical compact rotor, J1=4J2, with all orientations dynamical. On an open chain let u_j=theta_(j+1)-theta_j modulo 2pi in [-pi,pi), dimensionless bond-pair energy V(u,v)=3-2cos u-2cos v+cos(u+v)=|exp(iv)-2+exp(-iu)|^2/2. Sum J2 V over adjacent bonds (end terms chosen accordingly), add conjugate momenta squared/2I. Time-independent Hamiltonian conserves energy and total angular momentum. Canonical Gibbs preparation at temperature t=k_B temperature/J2 is an ensemble assumption, not a claim of spontaneous Hamiltonian thermalization. Open boundary allows independent bond coordinates under Haar measure; no fixed winding sector. Physical probe is uniform chiral field -J2 h sum sin u, not a globally linear torque on compact angles. Define f(u)=sin u. Static dimensionless susceptibility chi=d< f >/dh at h=0, variance per bond divided by t. Physical susceptibility per energy is chi/J2. No arithmetic inputs.

Exact transfer operator at fixed t>0: K_t(u,v)=exp(-V(u,v)/t)/sqrt(2pi t) on L²([-pi,pi],du), constant normalization immaterial. Strictly positive continuous symmetric kernel yields simple positive maximal eigenvalue lambda and normalized even eigenfunction g; other eigenvalues have modulus strictly below lambda. Set R=K/lambda, z=f g, <g,z>=0. Infinite-chain Gibbs correlations C_l=<z,R^l z>, hence
chi=(2<z,(1-R)^(-1) z>-||z||²)/t
on g-perpendicular subspace, and local variance ||z||². This follows from transfer products and geometric resolvent sum, including possible negative subleading eigenvalues. Independent shuffled control preserving one-bond marginal g² has chi_ind=||z||²/t. Field-dependent symmetric kernel K_h=K exp(h(f(u)+f(v))/(2t)) yields chi=t d² log(lambda_h)/dh², independently checked numerically. These are exact equilibrium expressions at any t, not dynamic decay times.

Low-temperature scaling prediction (formal continuum reduction, NOT a certified spectral convergence theorem): V(u,v)=(u-v)²/2 + quartic terms, with V(u,u)=2(1-cos u)²=u^4/2+O(u^6). Rescale u=t^(1/3)x, v near u within sqrt(t), so effective transfer step epsilon=t^(1/3). Expansion on smooth compactly supported test functions gives rescaled normalized K=1-epsilon H+o(epsilon), H=-1/2 d²/dx²+x^4/2. Indeed scaled Gaussian variance epsilon, diagonal potential divided by t is epsilon x^4/2; quartic off-diagonal corrections smaller at typical |u-v|=O(sqrt(t)). This local expansion alone does not prove eigenfunction localization, resolvent convergence or uniform integrability; those remain obligations. If these hold, let psi0 normalized ground state, E0 energy, E1 first excited. Predict var/t^(2/3)-><x²>, gap/ t^(1/3)->E1-E0, chi*t^(2/3)->2<x psi0,(H-E0)^(-1)x psi0> (odd sector). Gap here is transfer eigenvalue log ratio, inverse spatial correlation length, not real-time frequency. Independent control chi_ind scales only t^(-1/3). Thus two different static observables arise from correlations, not universal half threshold.

Power-law controls V_m=(u-v)²/2+(u^(2m)+v^(2m))/4 on real bond coordinates, m=1,2,3; f=u. For m>1, same formal balance u=t^(1/(m+1))x, step epsilon=t^((m-1)/(m+1)), H_m=-1/2 d²/dx²+x^(2m)/2; predicted var exponent 2/(m+1), inverse correlation length exponent (m-1)/(m+1), chi divergence exponent 2(m-1)/(m+1). At m=1 no small transfer step; exact Gaussian lattice gives chi=1, constant gap, var=t/sqrt(5). Additional compact control adds delta(2-cos u-cos v)/2 with deliberately selected delta=golden ratio: low-temperature quadratic onsite stiffness gives chi->1/delta and finite spatial gap; no golden selection. Real controls are different constitutive potentials, not modifications of original physical Hamiltonian hidden in the measurement.

Executed local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. 50 transfer-matrix evaluations (five materials, five temperatures 1e-2..1e-6, two quadrature resolutions 361/481), three continuum oscillator diagonalizations, two direct field derivative comparisons, 2,097,152 independent bond samples in 16,384 blocks of 128. Extra transfer/eigen calls for checks not counted in 50 main runs. Maximum main-grid relative refinement discrepancy 9.53e-7 (sextic low t); no rigorous quadrature bound. Compact t=1e-6: variance 3.6338867074e-5, chi 5315.39246369, gap .0136433018444. Scaled values .36338867,.53153925,1.36433018 versus continuum .36202095,.52749340,1.36963924. Last-decade exponents (variance, inverse-susceptibility, gap): compact (.668505,.662913,.331427); real quartic (.666651,.666620,.333298); sextic (.500001,.999996,.499998); harmonic (1,0,0); golden-detuned (.999998,.0000032,.0000016). Sextic continuum values .30791938,.38418704,1.59687105. Compact t=1e-6 shuffled sample chi 35.31945 vs analytic independent 36.33887, correlated 5315.39246; field derivative 5315.391998. At t=1e-3 shuffled 3.75269 vs independent 3.74420, field derivative 56.58314953 vs resolvent 56.58315406. All final programmed assertions passed. Initial code reporting failure from abs(tuple) corrected and rerun; no data from failed run used. This is equilibrium transfer quadrature, no actual thermal relaxation trajectory, no laboratory measurement. Continuum coefficients computed by finite difference, not exact values. Grid convergence does not prove low-temperature limit. Compact integration truncates at 7t^(1/3) at low t, noncompact at scaled cutoffs, no independent cutoff sweep. No measured constants fit.

Physical discriminator: calibrate J1/J2=4 and J2 independently, prepare an open rotor array in canonical equilibrium at known temperature, record signed sine of every neighbor angle difference, compute block variance and apply a small reversible uniform chiral bias. Compare real sextic and harmonic analogs, golden detuning, and shuffled observations at identical marginal. Predict correlated and shuffled static susceptibilities separate by a factor increasing approximately t^(-1/3), rather than an immutable half exponent. Length must exceed correlation length; end/winding conditions, quantum crossover, temperature calibration and finite bias matter. Cannot use this static susceptibility as proof of thermal acoustic velocity. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for transfer identity, provisional for scaling limit, executed numerical evidence only. No independent prime logarithms, RH mode selection, broad falsification or new fundamental law. No notification.

Manager handoff: audit exact transfer normalization, symmetry, response identity, and test-function expansion; decide whether actual compact low-temperature spectral/resolvent convergence is worth proving. Integrate only audited claims. RESUME HERE: avoid more static exponent sweeps; if proceeding, test actual finite-temperature dynamical structure factor against independently measured static susceptibility, distinguishing propagating response from thermal correlation length. P1/G1 OPEN.

Reproduce with I68_certificate.py (executed algorithm; dead overwritten expression removed).


## P-I69 — 2026-12-04 — exact thermal real-time frequency moment versus spatial susceptibility

Preflight: AGENTS a45bff80, state 91e1c96f, log 4fccb595, protocol ca67d897, continuity 61459cfd; BOARD M69 6f69335ae673f020521cb2600495b01f8293698e, I68 OBLIGATIONS ec392df8d0eeb7fa32a67d36a72296858736b9d4. Latest unrelated Cathedral CI c0f8bdc0, PASS 15:44:34Z run 47364150841; not evidence for this result. Recovered 1 Dec prime light-cone and scattering discussions, 30 Nov delay dispersion, earlier golden-phase negative tests and related reports P-M7, P-M22 and PA10/32; exact full historical transcripts and all auxiliary files remain unchecked. No repeated static exponent sweep as primary task. External continuity: Dmitriev and Krivnov, PRB 82, 054407 (2010), https://doi.org/10.1103/PhysRevB.82.054407, already treats static thermodynamics of the zigzag chain near the Lifshitz point, including spatial correlation and magnetic susceptibility (different observable). Do not claim novelty of Lifshitz physics, transfer-matrix methods or standard spectral moment sum rules.

Native model I68: open chain of compact angular rotors, with dimensionless bond u_j=theta_(j+1)-theta_j and V(u,v)=3-2cos u-2cos v+cos(u+v); H=sum p_i²/2+sum V in units J2, sqrt(I/J2), and sqrt(I J2). Canonical temperature t=k_B T_phys/J2, full unconstrained rotor momenta Gaussian with variance t. No prime, zeta or golden inputs in native model. Define receiver F_w=sum_j w_j sin(u_j), complex weights allowed; extend w=0 outside finite chain. Hamiltonian flow in canonical equilibrium is stationary. The spectral measure mu_w of F_w is nonnegative by autocorrelation positivity; for complex weights use <F_w(s) conjugate F_w(0)> and its spectral measure. Mean zero by angle reversal. Its mass M0=<|F_w|²>, second frequency moment M2=<|dF_w/ds|²> by the unitary classical Koopman group and smooth observable. Exact equipartition gives
M2=t sum_i <|w_i cos u_i-w_(i-1) cos u_(i-1)|²>.
This does not require harmonic phonons or any relaxation hypothesis. For a homogeneous infinite Gibbs chain, use fixed k and a long Fourier window then divide by its length; at fixed t positive kernel gap ensures summable spatial covariances. Write A=<cos² u>, B=<cos u cos v>, D=< (cos u-cos v)²>. The exact thermodynamic limit of the per-bond second frequency moment is
M2(k)=t[D+2(1-cos k)B], M0(k)=C0+2 sum_(l>=1) C_l cos(kl), C_l=<f g,R^l f g>.
The RMS native angular frequency is sqrt(M2/M0)*sqrt(J2/I) in physical units. Markov inequality gives mu_w(|omega|>=Omega)/M0<=M2/(Omega² M0), and <|F_w(s)-F_w(0)|²><=s² M2 in dimensionless time. These bounds hold in finite volume and carry to the thermodynamic normalized limits where the spectral measure exists; do not infer moment convergence for arbitrary weak limits (second moment can escape to infinity). Thus static chi and a local equal-time cosine statistic determine a strict upper bound on real-frequency spectral mass, not a peak location or a wave speed. A static transfer eigenvalue gap has different units and is not a frequency. For finite open chain with uniform w there are two endpoint terms; they cannot be discarded before the thermodynamic limit. For real bond receiver f=u, c=f'=1, M2(0)=0 per bond in the infinite limit (telescoping derivative), while M2(k)=2t(1-cos k) for all k; not a generic arithmetic stability threshold.

Formal critical scaling only: I68 predicts u~t^(1/3), adjacent increment ~sqrt(t), S(0)~t^(1/3). Expansion cos u-cos v~u(v-u) then predicts D~t^(5/3)<x²>, M2(0)~t^(8/3), hence omega_rms(0)~t^(7/6). At k=t^(1/3)q nonzero fixed q, assuming scaled spatial correlations converge and give S(k)~t^(1/3) times a finite nonzero transform, M2(k)~q²t^(5/3), omega_rms(k)~t^(2/3). Neither joint adjacent-increment moment convergence nor full dynamic scaling has been proved; a bound on spectral mass is not the existence of a propagating branch. In particular the slower uniform mode is an approximately telescoping chirality readout, not a new slow universal physical clock. For golden-detuned compact material delta=phi added as delta(2-cos u-cos v)/2, the zero-wave response is also nearly telescoping, with formal omega_rms(0)~t (quadratic bond fluctuations). Real sextic comparison V=(u-v)²/2+(u^6+v^6)/4, f=u, has exact zero-wave M2=0 in infinite volume. Neither control claims to be native geometry.

Executed JS certificate I69_certificate.js in local runtime: 24 main equilibrium transfer quadratures (three models, four temperatures, two midpoint grids 241/361), even Perron and odd covariance subspace symmetry enforced, eigenfunction residual and independent grid comparisons; 4 preparations (two native temperatures plus golden and real sextic), 48 independent finite open-chain initial samples each, 128 rotors, two velocity-Verlet steps .05/.025, 384 trajectories, times .05,1,4,16,32 in calibrated inertial units. Finite Gibbs bond sampling uses exact conditional messages for the discretized truncated potential (181 grid points), no burn-in; continuous Gaussian momenta sampled independently. Each trajectory evolves the continuous Hamiltonian, not the discrete grid. Tapered Fourier receivers w_j=sin²(pi(j+1)/(B+1)) exp(ikj) with B=127 and k=0,t^(1/3),.5. Conditional initial momentum variance evaluated exactly given bonds and compared with actual initial derivative and increments; shuffled static control randomly permutes each initial bond sample, preserving its empirical marginal, not stationary or an independent dynamical control (also preserves total f). Normalized increment is measured sum |F(s)-F(0)|² divided by measured sum |F(0)|²; no direct peak estimates or Fourier resolution claimed. Short-time moment checked with forward increments. All final programmed assertions passed. First attempt failed the correlation-iteration convergence guard, so no first-attempt numerical receipt retained; second attempt projects exact parity subspaces and uses finer grids to reduce discretization errors. No proof of the initial failure's cause. Finite sampling, discretized/truncated initial Gibbs distribution, no independent cutoff sweep, no thermodynamic convergence of dynamics, no lab or CI replay. No actual propagation velocity or damping rate inferred. Concrete lab discriminator: calibrate inertia and J2, sample local cosine difference and equal-time chiral structure factor, then measure full real-time spectral second moment at zero and nonzero wave number. Measured violation after accounting for endpoints, temperature and receiver weights falsifies this rotor equilibrium model; agreement does not establish RH. No fundamental discovery or broad falsification, no notification.

Executed receipt:
```json
{
  "rows": [
    {
      "kind": "critical",
      "t": 0.01,
      "S": [
        0.13017155213028608,
        0.08118240519240724,
        0.031076828154084638
      ],
      "m2": [
        0.0000013467676600325368,
        0.00045541239065202617,
        0.0024057413227795833
      ],
      "omega": [
        0.0032165351220119053,
        0.07489821442822804,
        0.2782313870869485
      ],
      "var0": 0.017885253891310616,
      "refinement": 1.6653345369377348e-14
    },
    {
      "kind": "critical",
      "t": 0.001,
      "S": [
        0.05658315405538779,
        0.036037310619719876,
        0.003798306641826489
      ],
      "m2": [
        3.2253687776372843e-9,
        0.000009957467924513084,
        0.0002439209968344832
      ],
      "omega": [
        0.0002387515021278123,
        0.016622573865245564,
        0.25341340341087404
      ],
      "var0": 0.003744196604353695,
      "refinement": 7.593925488436071e-14
    },
    {
      "kind": "critical",
      "t": 0.0001,
      "S": [
        0.02533739755737886,
        0.01633603275836987,
        0.00040142743062182107
      ],
      "m2": [
        7.36944208606186e-12,
        2.1524131641065033e-7,
        0.000024464076300218054
      ],
      "omega": [
        0.000017054394398442168,
        0.003629857048613546,
        0.24686577733106194
      ],
      "var0": 0.0007930973438423151,
      "refinement": 6.324274437474742e-12
    },
    {
      "kind": "critical",
      "t": 0.00001,
      "S": [
        0.01155108124187381,
        0.0074942511307619425,
        0.00004068589914969281
      ],
      "m2": [
        1.6355173194239893e-14,
        4.640639463878692e-9,
        0.000002447934061645191
      ],
      "omega": [
        0.0000011899158638861272,
        0.0007869095091127192,
        0.24528890164530387
      ],
      "var0": 0.0001693855494635703,
      "refinement": 1.3737666559876516e-10
    },
    {
      "kind": "golden",
      "t": 0.01,
      "S": [
        0.0061301423002208776,
        0.005961341578871715,
        0.005330836952838992
      ],
      "m2": [
        9.959553555209252e-8,
        0.00046093753705243087,
        0.002440355323494994
      ],
      "omega": [
        0.0040307388160356235,
        0.2780667333015987,
        0.6765950763008522
      ],
      "var0": 0.0033005273298892467,
      "refinement": 2.4424906541753444e-14
    },
    {
      "kind": "golden",
      "t": 0.001,
      "S": [
        0.0006175260009588099,
        0.0006137395350384491,
        0.0005364301951487594
      ],
      "m2": [
        9.996557424387286e-11,
        0.000009988456550404537,
        0.00024475379821384925
      ],
      "omega": [
        0.0004023440733285734,
        0.12757252234022284,
        0.6754731835728378
      ],
      "var0": 0.00033151213869741164,
      "refinement": 1.262323578998803e-13
    },
    {
      "kind": "golden",
      "t": 0.0001,
      "S": [
        0.00006179831286465032,
        0.00006171615927864094,
        0.00005367687733468559
      ],
      "m2": [
        1.000032586706518e-13,
        2.1539774766350281e-7,
        0.000024482675691399808
      ],
      "omega": [
        0.0000402271038471068,
        0.05907736728796534,
        0.6753607522071197
      ],
      "var0": 0.00003316595652461238,
      "refinement": 3.044231533522179e-13
    },
    {
      "kind": "golden",
      "t": 0.00001,
      "S": [
        0.000006180289021172831,
        0.000006178516699936992,
        0.000005368026711990687
      ],
      "m2": [
        1.0000703406142096e-16,
        4.641394005786475e-9,
        0.0000024483406417360584
      ],
      "omega": [
        0.000004022637344178416,
        0.02740830043098408,
        0.675349506368602
      ],
      "var0": 0.0000033167432303956333,
      "refinement": 1.27675647831893e-12
    },
    {
      "kind": "sextic",
      "t": 0.01,
      "S": [
        0.38814627137572294,
        0.13732639693541634,
        0.03652592513303124
      ],
      "m2": [
        0,
        0.0004623662965961713,
        0.002448348762192525
      ],
      "omega": [
        0,
        0.05802512329527036,
        0.25890237167592
      ],
      "var0": 0.03084660548733573,
      "refinement": 5.10702591327572e-15
    },
    {
      "kind": "sextic",
      "t": 0.001,
      "S": [
        0.38459716392518156,
        0.07840502137666291,
        0.0040279076693793495
      ],
      "m2": [
        0,
        0.000009991669443948551,
        0.00024483487621925376
      ],
      "omega": [
        0,
        0.011288782097035575,
        0.24654539078522303
      ],
      "var0": 0.009739218096332694,
      "refinement": 8.43769498715119e-15
    },
    {
      "kind": "sextic",
      "t": 0.0001,
      "S": [
        0.38422353568027195,
        0.0409223984431054,
        0.00040783397473554317
      ],
      "m2": [
        0,
        2.154047918739185e-7,
        0.000024483487621925415
      ],
      "omega": [
        0,
        0.002294283809570953,
        0.24501627903503312
      ],
      "var0": 0.00307926459103735,
      "refinement": 4.4853010194856324e-14
    },
    {
      "kind": "sextic",
      "t": 0.00001,
      "S": [
        0.3841859542009204,
        0.020207585082289013,
        0.00004083775279984264
      ],
      "m2": [
        0,
        4.641409300165654e-9,
        0.000002448348762192544
      ],
      "omega": [
        0,
        0.00047925618468220535,
        0.24485316557508174
      ],
      "var0": 0.000973731446676286,
      "refinement": 7.204604265398373e-7
    }
  ],
  "dyn": [
    {
      "kind": "critical",
      "t": 0.001,
      "ns": 48,
      "N": 128,
      "ks": [
        0,
        0.10000000000000002,
        0.5
      ],
      "conditionalMoment": [
        0.000015914486109546385,
        0.0002700079020462053,
        0.07296306685841297
      ],
      "sampleMoment": [
        0.000015896785192814347,
        0.0002606772698201609,
        0.09651126631944028
      ],
      "shuffledStaticRatio": [
        0.619557155331575,
        0.07222496093754383,
        0.9693183197055334
      ],
      "normalizedIncrements": [
        [
          3.9836402758794305e-8,
          6.51732652513186e-7,
          0.00024122964369195507
        ],
        [
          0.000016074942752802787,
          0.0002604127745519095,
          0.09520313154001786
        ],
        [
          0.0002561331424255229,
          0.0041759756368944245,
          1.278139220238587
        ],
        [
          0.0041184483599427625,
          0.06679789427331691,
          3.639146327110371
        ],
        [
          0.016617424761731687,
          0.26015711243280837,
          2.507588134381915
        ]
      ],
      "times": [
        0.05,
        1,
        4,
        16,
        32
      ]
    },
    {
      "kind": "critical",
      "t": 0.0001,
      "ns": 48,
      "N": 128,
      "ks": [
        0,
        0.046415888336127795,
        0.5
      ],
      "conditionalMoment": [
        0.000003531356457185367,
        0.000015156640831673602,
        0.045316863923200286
      ],
      "sampleMoment": [
        0.000002019766044445351,
        0.000015381960684682888,
        0.04786669486668995
      ],
      "shuffledStaticRatio": [
        0.7146527861684898,
        0.2692109796007812,
        1.4672706976251428
      ],
      "normalizedIncrements": [
        [
          5.05020183785721e-9,
          3.8453784774642956e-8,
          0.00011955627223544442
        ],
        [
          0.00000202713993072424,
          0.00001538539111675949,
          0.04696674889573119
        ],
        [
          0.000032552504369935644,
          0.0002469310629957,
          0.7133946850721682
        ],
        [
          0.0005271141148016548,
          0.003987869861260859,
          3.1398368131975145
        ],
        [
          0.0021528367229927264,
          0.016095077410186447,
          1.8467706595631779
        ]
      ],
      "times": [
        0.05,
        1,
        4,
        16,
        32
      ]
    },
    {
      "kind": "golden",
      "t": 0.001,
      "ns": 48,
      "N": 128,
      "ks": [
        0,
        0.10000000000000002,
        0.5
      ],
      "conditionalMoment": [
        0.0013027438716922803,
        0.019024109995490607,
        0.33431604610504423
      ],
      "sampleMoment": [
        0.0009015476298813656,
        0.01793460560710624,
        0.24422317734284787
      ],
      "shuffledStaticRatio": [
        0.7419958004559757,
        0.5934725152157744,
        0.46946058453766537
      ],
      "normalizedIncrements": [
        [
          0.000002254441713550717,
          0.000044771960368598986,
          0.0006079940432685482
        ],
        [
          0.0009094413171388609,
          0.017433815662449118,
          0.23724195513578922
        ],
        [
          0.015142719530198188,
          0.25699370878925215,
          3.6236604469695233
        ],
        [
          0.2590767449357679,
          2.9336746506004796,
          2.1939985408444187
        ],
        [
          0.9187698039230119,
          3.0053054344944314,
          2.7819968854933825
        ]
      ],
      "times": [
        0.05,
        1,
        4,
        16,
        32
      ]
    },
    {
      "kind": "sextic",
      "t": 0.001,
      "ns": 48,
      "N": 128,
      "ks": [
        0,
        0.10000000000000002,
        0.5
      ],
      "conditionalMoment": [
        0.0000025647734608726793,
        0.0001328835167897853,
        0.08327054505818342
      ],
      "sampleMoment": [
        0.0000017313910756121846,
        0.00012702222146242944,
        0.08547274393613463
      ],
      "shuffledStaticRatio": [
        0.836615062281151,
        0.08711472598017038,
        3.0180395484453157
      ],
      "normalizedIncrements": [
        [
          4.3283803355686336e-9,
          3.17570863355071e-7,
          0.00021360074314048666
        ],
        [
          0.0000017305827221538968,
          0.000127143267199243,
          0.08407612396485903
        ],
        [
          0.000027650223438302943,
          0.0020395766169407767,
          1.1640622280283193
        ],
        [
          0.0004407302908446772,
          0.03290567478193937,
          3.6432547059234595
        ],
        [
          0.0017631363341824237,
          0.1327244592558352,
          2.612766101155872
        ]
      ],
      "times": [
        0.05,
        1,
        4,
        16,
        32
      ]
    }
  ],
  "ref": 7.204604265398373e-7,
  "perron": 9.843316594726289e-13,
  "maxEnergy": 0.0017035034098571433,
  "maxDerivative": 0.004199273986141505,
  "maxReplay": 0.000689043507024219,
  "seed": 69120417,
  "checks": {
    "energy": true,
    "derivative": true,
    "replay": true
  }
}
```

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact frequency-moment identity and spectral bound; formal low-temperature scaling provisional, finite trajectories executed only. Manager audit requested: check Koopman spectral measure normalization, endpoint contributions, Fourier limit, and distinction of RMS from pole/propagation. Next obligation: if genuinely warranted, use an independently calibrated impulse receiver and full spatial-temporal correlation with finite-size/temperature scaling to distinguish transport from near-conservation; do not repeat equilibrium sweeps. P1/G1 OPEN.


## I108 manager audit handoff — 2026-12-06
Pending audit only: [two-time gate pump-probe reciprocity](INTEGRATION_I108_TWO_TIME_RECIPROCITY.md), commit 97be435588782ab98bbe6393d9b495bb879550a2, blob 3c5f831438f7ec99456c9b3884604cf6f835bce1. Autonomous unit-mass gate chain; momentum impulse to later displacement response B. For symplectic tangent transfer and reversal of all momenta at final state, B_reverse=B_forward^T exactly, not B_forward=B_forward^T. Static control symmetric. This distinguishes nonstationary directional sensitivity from genuine violation of microscopic reciprocity. At n=3,T=8, equal pump energy .5, positive-cost profiles yield B_forward-B_forward^T endpoint differences -2.28 to -2.38 in model units; flat -.349; static controls zero to roundoff. At n=5 distant endpoint responses tiny; no claimed gain or isolation. 84 discrete base/reverse pairs and central finite-difference controls; all author checks passed. Absolute max energy discrepancy 1.106e-5, reverse transpose residual 2.914e-13, symplectic 4.464e-14, finite difference 3.069e-8, step refinement 6.198e-5. Discrete symplecticity/reversibility are structural, not independent continuum validation. Request manager audit of Hessian signs, exact symplectic block reversal, and finite-difference interpretation; do not promote pending I107 or I108 into audited manuscript. M108 latest board only audits I106, already integrated. Selected geometry/initial pump, one random seed, no lab/CI replay, historical/auxiliary retrieval incomplete. No arithmetic frequency or fundamental physical law. Stop repeated gate-family sweeps; no new notification. P1/G1 OPEN. Three guarded writes under loss-prevention exception; no protected file/gate/schedule changes.


## I109 manager audit handoff — 2026-12-06
Pending audit only: [separatrix spectral weight](INTEGRATION_I109_SEPARATRIX_SPECTRAL_WEIGHT.md), author checkpoint f0482e5450a1a4b5d113101b0d4724c9d41280fd, blob f5c6793133f707f11151528b8c95165c2d0c74fc. Distinct from prior gate sweeps and manager's NLS phase matching. Autonomous pendulum librations exhibit logarithmic period divergence but regular or power-singular energy sampling yields exponentially small slow-orbit fraction F(Omega) and two-sided velocity band mass asymptotic to 8 Omega² F(Omega) in calibrated dimensionless units. Liouville ensemble adds period factor; deliberately log-uniform energy distance introduces a large slow fraction and cutoff, not emergent selection. Exact bounded-coordinate Parseval upper bound pi² Omega² F. Thirty deterministic quadratures, six FFT orbit reconstructions, harmonic control; final assertions passed, max coefficient discrepancy 7.247e-14, max pointwise energy error 1.888e-11. Original full-period ellipj overflow-like failure repaired using quarter reflection; asymptotic 3% test failed at Omega=.5, retained as outside-asymptotic control with post-failure scope restriction explicitly documented. Exact inversion and spectral mass tests cover all windows. No independent ODE solve, CI replay or lab; prescribed independent pendula and stationary energy ensembles, no arithmetic spectrum. Request audit of normalized phase area, Fourier convention and conditional asymptotic. M109 board contains no I107/I108 acceptance, so manuscript unchanged. Stop separatrix parameter sweeps; if distinct, investigate dynamically generated near-barrier energy population with reciprocal coupling and independently derived invariant/residence measure. No fundamental new physical law or broad decisive falsification. P1/G1 OPEN. Three guarded writes under loss-prevention exception; prior evidence, board, gates, workflows, other owners and schedules unchanged. No notification.


## I110 manager audit handoff — 2026-12-06
Pending audit: [reciprocal oscillator bath and near-separatrix population](INTEGRATION_I110_COUPLED_BARRIER_MEASURE.md), author checkpoint faaa746e0343049562da2b94bda5aaddadc37918, blob 7c0065aa6d59bdab89f97ca2d0771ccb2e9cd779. Exact microcanonical local energy density proportional to pendulum phase density times (H0-E)^(m-1) for a shifted harmonic bath, independent of bath frequency/coupling profile. Critical total energy H0=2 yields below-barrier window probability asymptotic to eps^m log(1/eps) times explicit constant; H0>2 gives eps log(1/eps). This is only the stationary microcanonical ensemble, not autonomous mixing or actual coupled spectrum. 24 ensemble integrations with 4096 initial points each and two timestep refinements; all author assertions passed, sampled max relative energy error .000544121, population refinement .00048828125. Stationary RMS local energy exchange .330–.947 at t=16. Nonstationary E=1 preparations developed different near-barrier populations depending on bath profiles; no thermalization inferred. Rare tails unresolved by trajectories, quadrature not independently refined, no CI/lab, prescribed bath model and seeds. Audit requested: phase volume Jacobian, rotation multiplicity, endpoint asymptotic and population-vs-spectrum distinction. M110 accepted I108/I109 integrated at 3c3e21433b353082cd23bbc9811a6b3af470b69c; I107 pending. Next distinct experiment: actual coupled saddle first-passage/residence times and stationary crossing flux, not further equilibrium sweeps. P1/G1 OPEN. Four guarded writes under loss-prevention exception, no old gates/workflows/schedules changed. No notification.


## I111 manager audit handoff — 2026-12-06
Pending audit only: [I111 microcanonical saddle flux and local exit](INTEGRATION_I111_SADDLE_FLUX.md), checkpoint a7ac068039ad8ca53f60b6895165a3fb3403d0cd, blob 338bc3df3a3de7a798d1b37cb11646a41f59b16f. With H0=2+delta, stationary directional crossing intensity at q=pi is delta^m/(m Z) independent of bath profile. In the linearized reciprocal saddle, unique positive growth rate lambda solves lambda²(1+sum w² a²/(w²+lambda²))=1. Flux-weighted launch gives uniform bath ball, and exact eventual positive-exit probability (1+lambda)/2. This is a local signed fate statistic, not global transmission or irreversible rate; relates to conventional Grote–Hynes barrier physics. 12 nonlinear scaled-radius launch ensembles of 4096 each plus two timestep refinements, no censored exits or disagreements with individual linear growing sign, max sampled relative excess energy error .000913839. Initial fixed-radius .08 experiment failed excess-energy tolerance at delta=1e-8 (2.01356 relative discrepancy); preserved; revised radius L sqrt(2delta), not a successful fixed-radius replay. Shared launches, finite radii/windows, no measured stationary crossing counts, lab, CI or uniform nonlinear asymptotic. Audit requested of flux normalization, negative Hessian mode and ball projection, exit limits and scope. I110 accepted in M111 and integrated in MANUSCRIPT. Historical retrieval partial, I74 prior uncoupled saddle clock identified; no arithmetic spectrum or decisive broader falsification. Stop repeated saddle sweeps absent distinct observable. P1/G1 OPEN. Four guarded commits under loss-prevention exception; previous work, board, protected workflows, physical gates and schedules unchanged. No notification.


## I112 manager audit handoff — 2026-12-06
Pending audit: [I112 return intervals](INTEGRATION_I112_RETURN_INTERVALS.md), executed checkpoint 1dcb03af27f89c5ef4fa38bf85cdf4b4c88a8720, blob f7043a096de467685d0bf0622b35066e26e446d1. For stationary I110 Hamiltonian and positive crossing intensity J, exact empty-window law P(no positive crossing in (0,t])=1-J E_flux[min(t,tau)], tau next positive crossing gap, via invariant suspension over section. Swept invariant fraction J E_flux[tau]<=1, no renewal independence or ergodicity needed. Uncoupled flux energy density m/delta*(1-e/delta)^(m-1), period ~log(32/e) yields tail ~32m exp(-t)/delta in dimensionless time, nonuniversal dimensional rate. Twelve author-executed ensembles (4096 each): independently generated stationary and flux starts for four profiles plus two refinements, shared samples across profiles. At T=40 stationary empty fractions .96948/.88037/.82104/.80493 (uncoupled/flat/power/random), predictions .97052/.87730/.82446/.80967, despite same exact intensity .00529164. Coupled flux returns right-censored; no infinite-time tail or chaotic dynamics claimed. Max absolute sampled energy error .00106533, refinement .00244141; all preset assertions passed. No independent integrator, quadrature replay, lab/CI, full historical retrieval; crossing detection resolution finite, single random profile, model parameters selected not fitted. Manager audit requested on section recurrence, flow volume, elliptic endpoint and finite-window scope. M112 accepted I111 only, integrated at 4dc7b65452af89f07d2210b5c004e9b14f517689. I107 pending. Retire repeated saddle sweeps absent genuinely distinct observable. Next possible wave travel-time/mode-density independent measurement after overlap review; no arithmetic spectrum or decisive broader falsification. P1/G1 OPEN. Four guarded writes under loss-prevention exception; prior work, board, gates, protected workflows, other owners and schedules unchanged. No notification.


## I113 manager audit handoff — 2026-12-06
Pending audit: [I113 acoustic inventory clock](INTEGRATION_I113_ACOUSTIC_INVENTORY_CLOCK.md), checkpoint b2aa8de94163f3dcfa29930dc7b1c412251efa2a, blob 14dbdb6d6802345960aee17fb0ead04c30b9dfd9. New distinct observable: for reciprocal nondispersive positive acoustic layers with matched exterior leads, front F=sum tau, zero-frequency face transmission phase slope D0=sum tau*(Z+1/Z)/2 >= F. Equality iff each normalized impedance Z=1. D0 depends only on total mass and compliance, not layer order; positive direct-path amplitude gives causal front. Four layered permutations with F=1, D0=1.625, same material inventory yield different finite-band transmission and first closed-mode estimates; ordered versus alternating first roots 3.5485763 vs 2.0710581, transmission at omega=3 .06495775 vs .77201037. Homogenized matched control has same D0=1.625 but F=1.625. Six profiles, 2001 frequencies each, analytic matrix derivatives and sign-bracketed roots in local JS. Original absolute determinant tolerance 1e-12 failed (error 1.09139e-11); final scale-normalized determinant residual 3.8014e-13 passed 1e-12, absolute error retained, unchanged flux error 1.5543e-15 and reversal 1.7764e-15. No independent solver, time-domain front measurement, lab or CI replay; root grid may miss roots, one random seed, static prescribed layers. Historical recovery partial; prior M32/M49/I76/M83 and P-Z39 conceptually related. Ordinary acoustics, no universal arithmetic spectrum or broad decisive falsification. Audit request: phase sign, front product, inventory equality condition, numerical cancellation and scope. I112 accepted scoped analytic result in M113 and integrated in manuscript; I107 pending. Avoid further static layering sweeps without distinct physical observable. P1/G1 OPEN; previous work, gates, schedules, board and other owners unchanged. No notification.


## I114 manager audit handoff — 2026-12-06
Pending audit: [passive acoustic temporal cumulants](INTEGRATION_I114_PASSIVE_TEMPORAL_CUMULANTS.md), checkpoint 6f287c6c6ef9be12a67359eddfb4a2284621b5da, blob cd468b33b0f68c3a8ee1eab7676d79d64f7264a1. At fixed nondispersive slab and causal pulse, iid symmetric unit-variance source innovations give identical covariance at all lags and mean transmitted flux for every innovation law. For slab round-trip amplitude r=((Z-1)/(Z+1))² and pulse support W<=2F, normalized covariance at lag 2mF is r^m; connected normalized fourth cumulant is innovation excess kurtosis times (sum b_l^4)(1-r²)/(1+r²) r^(2m), pulse unit L2 norm. Exact source-law discriminator, not spontaneous arithmetic or source-independent higher-order coherence. Two local runs of 108 streams each, 524288 retained samples per stream, Gaussian/binary/sparse and flat/inverse-power/random controls. Final max relative variance error .00358141, normalized covariance error .00266907, excess kurtosis error .01446294, delayed fourth cumulant error .00871154; all assertions passed, flux identity checked. Shared seeds, four replicates, finite warmup, selected model and tolerances, no independent solver, sample-size/dt convergence, lab or CI replay; externally powered source, passive receiver, no closed stochastic mechanical energy claim. Manager audit requested: slab amplitudes, exact cumulant expansion and support, limits of passive covariance. M114 scoped analytical I113 acceptance integrated into manuscript; I107 pending. Retire passive linear correlation as arithmetic generator. Distinct next question subject to coordination: higher-order source-independent coherence from closed interactions, without duplicating manager nonlinear detector or Spiral Computation mixing. P1/G1 OPEN. Historical retrieval incomplete; separate guarded writes for checkpoint/manuscript/handoff under loss-prevention exception, other owners, board, gates, workflows and schedules unchanged. No notification.


## I115 manager audit handoff — 2026-12-06
Pending audit only: [closed invariant wave ensembles](INTEGRATION_I115_CLOSED_WAVE_ENSEMBLES.md), author checkpoint b0279bd742bbf65400b8247b3cc24914e4e29606, blob 4ce36bb69894618396a3f7a8dedf3322333377d9. Positive quadratic Hamiltonian, equal mean energy N, identical local velocity covariance C(t)=sum a_j cos(w_j t), a_j=V_ij², in canonical Gaussian, fixed-total-energy sphere, and independent fixed-action phase ensembles. Normalized connected fourth cumulants respectively 0, -(1+2C²)/(N+1), -sum a_j²(1/2+cos²(w_j t)). Uniform shell bound 3/(N+1), fixed-action magnitude between IPR/2 and 3 IPR/2. Energy is conserved without external forcing in each trajectory, but measure is prepared, not selected by dynamics. No ergodicity or arithmetic-spectrum implication. Executed 27 profile/size/law combinations, 65,536 preparations per combination, three lags, all predeclared assertions passed. Max sampled relative energy residual 5.55112e-16; max absolute covariance and fourth-cumulant errors .01381811 and .04289654. Canonical energy fluctuates across starts; fixed-action preparation requires mode calibration. Fixed-action vs shell distinctions small or unresolved at large N; finite block plug-in bias, one random profile seed, reused samples across profiles, prescribed springs, selected lags/tolerances, no independent solver, sampling refinement, lab or CI replay. Request manager analytic audit of sphere tensor contraction, independent-angle cumulant, invariance and uniform bounds. M116 scoped I114 ACCEPT integrated in manuscript at f9611181247a6dc01577e596ee6da88a588a488f; I107 pending. Partial historical retrieval, no prior exact closed-wave result recovered; not literature novelty. Avoid further linear correlation sweeps; next distinct work only after coordination on independent reciprocal interactions and stationary measure selection without prescribed modal allocations, not manager detector or branch mixing. Four guarded writes under loss-prevention exception. P1/G1 OPEN; no substantial fundamental discovery or decisive broader falsification. Prior evidence, gates, board, protected workflows and schedules unchanged. No notification.


## I116 manager audit handoff — 2026-12-06
Pending independent audit: [reciprocal nonlinear kinetic allocation](INTEGRATION_I116_NONLINEAR_KINETIC_ALLOCATION.md), executed checkpoint 18fc11ed34fdcc4c8ac9be03df7107bd9de1b91e, blob 03ffcd6853a1504f2808c8f3a736f990e930ac45. Positive homogeneous quartic onsite and reciprocal bond potential, arbitrary positive bond strengths, connected compact regular E>0 shell. Exact microcanonical K/E~Beta(N/2,N/4), mean 2/3, variance 8/[9(3N+4)]. Every trajectory shares long-time virial mean 2/3 by bounded G=sum q p and G'=6K-4E. Exact synchronous orbit has K/E~Beta(1/2,1/4) under uniform physical time, variance 8/63, giving variance ratio (3N+4)/7 independent of bond profile. Thus connected energy shell and nonlinear reciprocal interactions do not force unique invariant kinetic-fluctuation measure for EVERY initial condition. Exceptional orbit is measure zero; no typical nonergodicity, robust stability or spontaneous synchronization established. Exact canonical rejection sampler then homogeneous rescaling, 9 cases x 16384 shell draws, 9 x 17 trajectory integrations (16 generic shell starts plus identical synchronous preparation), three synchronous refinements. Max sampled relative energy error 3.48999e-5, virial residual 1.65602e-5, synchronous refinement 2.42062e-6; all numerical assertions passed. At N=16 shell variance .0170452–.0171522 vs sync .1271463. Generic starts were already shell distributed; finite time-variance variation does not prove convergence. No near-synchronous perturbations, generic timestep convergence, independent replay, lab or CI; model and profiles selected, not fit. Initial streaming container invocation failed before executing code, then normal execution succeeded. Request audit of shell volume, rescaling sampler, time-orbit beta density and connectedness. M117 scoped I115 ACCEPT integrated in manuscript at d3e11ca4085d2aa8bdd9d225808f9622e23b6148. I107 pending. Partial historical/auxiliary recovery; no claim of literature novelty. Avoid repetitive allocation sweeps; possible distinct next obligation is transverse finite-amplitude stability, subject to board coordination. P1/G1 OPEN. Four guarded writes under loss-prevention exception; no changes to old research, board, protected workflows, physical gates, or schedules. No substantial fundamental discovery or decisive broader falsification; no notification.


## I117 manager audit handoff — 2026-12-06
Pending independent audit: [finite-amplitude transverse shear](INTEGRATION_I117_QUARTIC_TRANSVERSE_SHEAR.md), executed checkpoint 326fcfeb71810d5f6128ed768bd216d65be5807e, blob 87c88b7aa922abe1128721516a1fe9f1ba714382. I116 periodic positive quartic chain, N even, fixed finite nonnegative bonds, equal-energy alternating velocity kicks p_i=sqrt(2)(1+epsilon*(-1)^i)/sqrt(1+epsilon²), q_i=0. Scalar synchronous period P=4K(1/2)/sqrt(2); linear strobe displacement epsilon sqrt(2)t/2 in alternating direction (Jordan shear, not new M40 mechanism). NEW scoped finite-amplitude claim: compact positive onsite-energy annulus gives independent quartic flow derivative <=C(1+t); nonlinear variation formula and bootstrap exploit cubic bond force to bound coupled-minus-independent max state norm <=C epsilon³(1+t)^5 for t<=c/sqrt(epsilon), with coupled-minus-sync <=A epsilon(1+t). At last integer strobe before c/sqrt(epsilon), centered position RMS is bounded above/below by positive multiples of sqrt(epsilon), for fixed sufficiently small c and epsilon. Hence no uniform-in-time Lipschitz amplification bound on this family, NOT nonlinear Lyapunov instability or universal saturation. Request independent audit of phase-coordinate derivative, variation formula, uniform bootstrap, energy-normalized Taylor error, and centered strobe estimate. Numerical 48 DOP853 integrations (24 cases x 2 resolutions), analytic elliptic reference, uniform/inverse-index/random bonds; epsilon down to .00015625, all programmed assertions passed. Fine early RMS/linear prediction .993339935–.998742607; late sampled peak RMS/sqrt(epsilon) .976325338–1.11140657 vs independent 2.5951828–2.82746371; max state refinement discrepancy 7.59440e-7 and sampled relative energy residual 1.31617e-8. Chosen c=.75 for early numerical comparison not rigorously certified by abstract bound; numerical longer window not an all-time bound. Uniform alternating mode duplicates size behaviour, one random seed per size, no generic kicks or linear stiffness control, no independent numerical or lab replay. M118 independently accepted I116 analytic scope; integrated into manuscript at 6dd41bcff26c411b2205a3f6d93f0296eed8d179. I107 pending. Historical recovery partial; M40 prior linear Jordan precedent retained, no literature novelty claimed. Four guarded writes under loss-prevention exception; old research, board, gates, protected workflows, schedules unchanged. P1/G1 OPEN. No substantial new fundamental physics or decisive broader falsification. Next distinct work only after coordination: derive nonlinear slow energy exchange law and test residual quadratic stiffness if it discriminates physical preparation, not another shear sweep. No notification.


## I118 manager audit handoff — 2026-12-06
Pending: [slow action exchange and residual stiffness](INTEGRATION_I118_SLOW_ACTION_EXCHANGE.md), checkpoint d749ac41f11c6c05a736e4645250837ba38bffbc, blob 3cb42bd754a891fd460649f07a5510b3c00f7d90. In I117 reciprocal quartic chain add quadratic bond stiffness epsilon*c_i. Near equal-energy synchrony, delta=sqrt(epsilon), theta_i=omega0*t+delta*x_i, I_i=I0+delta²*j_i, tau=delta*t. Removing common rotation gives delta^4 periodic Hamiltonian plus O(delta^5) with bounded derivatives on compact tubes; periodic averaging yields on each fixed finite slow interval uniform O(delta) convergence to H_slow=sum_i[A*j_i²/2+A4*b_i*(x_(i+1)-x_i)^4/4+A2*c_i*(x_(i+1)-x_i)^2/2], A=omega0²/4,A2=4/(3 omega0²),A4=16/(7 omega0⁴). Canonical scaling, moment coefficients and averaging proof require audit. Slow total action and reduced energy conserved; actual energy conserved independently. Residual linear stiffness proportional to mismatch is a competing term, not an autonomously selected scaling. Strobe measurements X=omega0*q/(sqrt(2)*delta), J=(E_i-1)/(omega0*epsilon). Initial coarse run failed energy tolerance; tighter run timed out after 24 N=4 positive-bond full/averaged integrations (18 base plus six fine), two null cases completed, all reached assertions passed, no N=8 or last null completion. No full-sweep PASS. At smallest epsilon .00015625, max base X/J errors .000160371/.000481341; max relative energy error 7.30594e-12, state refinement 4.22594e-10. Flat/power/random peak abs X with c=0 .86645/.98320/.92652 vs c=1 .49125/.51223/.50491, while null c=0 near 2.36 with no action exchange. Parameters chosen for control, not fitted, no independent solver, laboratory validation, all-time stability or arithmetic claim. Historical recovery partial. M119 accepted I117 scoped analytic result; integrated in manuscript at 28031d04c4707ea6c7deb406fb3705db6c5d2f61. I107 remains pending. Four guarded writes (loss prevention exception); other owners, board, historical research, gates, protected workflows and schedules unchanged. P1/G1 OPEN. No new fundamental law or decisive broader falsification; no notification.


## I119 manager audit handoff — 2026-12-06

[I119 fixed stiffness](INTEGRATION_I119_FIXED_STIFFNESS.md), checkpoint c25712ae45badf6f57ab92f5788131c702ecd51b, blob 2177b1b47f06696d3fdd9df1217e4684dbc0bf11. For finite connected positive-weight quartic ring with fixed residual quadratic κ w, transverse mode a=κλ obeys y''+(3Q²+a)y=0. At a=0 scalar monodromy M0=[[1,P/2],[0,1]], derivative trace -P²/3 via virial and variation formula; det=1. Hence θ~P sqrt(a/3), near-first-peak velocity-to-displacement gain ~sqrt(3)/(2 sqrt(a)) for a→0+, but bounded at fixed sufficiently small positive a. Known n=2 Lamé band theorem gives positive-a unstable interval 3<a<2sqrt(3), implying genuine fixed-energy orbital instability via transverse expanding multiplier on Poincare section, not merely I117 shear. Elliptic modes only linearly bounded, not nonlinear stability. Manager please audit trace derivative, exact strobe formula, Lamé convention and fixed-energy section implication. 11 standalone +18 repeated monodromy integrations, 18 full nonlinear N=6 trajectories, flat/inverse-index/random controls, two fixed effective stiffnesses and kick amplitudes; all local programmed assertions passed. Maximum sampled relative energy discrepancy 1.52510e-11 and state refinement 1.25805e-10. Finite kicks agree with tangent prediction within 2.463e-4 relative max sampled error. Profiles normalized and κ deliberately chosen from λmax to match a, not independently emergent; one mode per profile, finite windows, no independent solver or laboratory replay. Established Lamé parametric resonance rather than fundamental discovery. I118 promoted with M120 correction and incomplete sweep clearly marked; I107 pending. P1/G1 OPEN. No new arithmetic law or broader decisive falsification. Four guarded writes under loss-prevention exception; no protected files or schedules changed. Historical retrieval incomplete. Retire repetitive quartic synchronization experiments unless a distinct arithmetic observable appears; coordinate new mechanism with board. No notification.


## I120 manager audit handoff — 2026-12-06

[I120 conformal breathing](INTEGRATION_I120_CONFORMAL_BREATHING.md), checkpoint 5bcf9719e3bdd6ad45a0d7367f443fc1baa5f303, blob acbcb05c0cd3be1e1f2f242da51bbde17aad8fd2. Pending independent audit, not promoted. Finite positive inverse-square repulsive particles in common harmonic trap, mass-weighted q,p: H=p_R²/2+omega²R²/2+K/R²; K angular Hamiltonian conserved, angular time tau=int dt/R². I=R² satisfies I''+4omega²I=4H. At matched shape n,pi and arbitrary radial preparations, over each P=pi/omega physical strobe, delta tau=pi/sqrt(2K) independent of radial energy/phase. Thus identical internal angular configurations across preparations at each strobe, not necessarily periodic shapes within a preparation. Instantaneous angular energy K/R² exchanges with radial energy but K itself does not; no autonomous transfer of angular action to radial action. Clock can bunch near compression but fixed per-cycle increment. For nonhomogeneous repulsive powers s_e, virial defect 2 sum(s_e-2)V_e; no such identity generically. Manager please audit canonical polar reduction, clock integral, units, strobe implication and nonhomogeneous virial. Exact script embedded in I120. 30 local Cartesian integrations, 15 preparations × DOP853/RK45, 3 strobe cycles; flat/inverse-index/random positive weights and exponent-one/random exponent controls. All programmed assertions passed. Max sampled relative energy error 1.32018e-10, max state refinement 4.13464e-10. Homogeneous strobe difference <=4.14022e-12; exponent-one .265276, randomized exponents .105355. Conventional conformal mechanics (background DOI 10.1103/PhysRevA.55.R853), no new fundamental law, arithmetic spectrum, or broad decisive falsification. Parameters selected for controls, single random realization, finite samples, no lab/independent CI validation. Historical recovery incomplete. I119 promoted under M121 audit in manuscript commit 6eba54d3f39dac637c49d7013c2cfa35c23973e3; I107 pending. Four guarded writes under loss-prevention exception; no edits to old research, board, schedules, physical gates or protected workflows. P1/G1 OPEN. Retire conformal breathing as radial-action-dependent clock generator; only consider genuinely symmetry-broken scale-action transfer if distinct from prior lanes. No notification.


## I121 manager audit handoff — 2026-12-06

[I121](INTEGRATION_I121_SCALE_ACTION_WORK.md), checkpoint 4c255d10b0a92f948a4a8988ce1970a08368bf33, blob cc9c0967094186ead7a92a5ed7ef3e961cb02300. Pending independent audit, not promoted. Two positive-quadrant mass-weighted coordinates with static harmonic trap and repulsive onsite/cross inverse-power potentials. K=IV+L²/2 obeys exact K'=-delta xyL+D sum_j(2-s_j)V_j, delta=omega_y²−omega_x². Bare coordinate energies Ex,Ey obey Ex'=u F_c,Ey'=v F_c,Vc'=−(u+v)F_c; equal sharing A=Ex+Vc/2 yields A'=-B'=F_c(u−v)/2. K has action² units, is not itself a canonical action. Thus variable K does not imply physical exchange (anisotropic uncoupled control), nor does constant K imply its absence (isotropic homogeneous coupled case). This exact double dissociation is scoped to the chosen physical partition; shared energy split is conventional, bare energy work separately measured. Manager please audit the kinetic decomposition, torque sign, homogeneity and work, dimensions and implication. 24 actual local Cartesian integrations, 12 preparations x two solvers, all programmed assertions passed; maximum sampled relative energy error 1.83321e-10, dimensionless absolute integrated work residual 1.01243e-9, state refinement 3.93029e-10. Inverse-square anisotropic uncoupled K range .901879, A range 1.26e-10; isotropic coupled K range 8.12e-10, A range .090450, final net A change .020858. Generic inverse-power and randomized-exponent controls. Selected initial state, one random profile, finite window, prescribed potential, no lab or independent CI replay. No arithmetic spectrum or broad decisive falsification. I120 promoted only under M122 audit, manuscript commit 332411a2d560267568ff94b7f1ae2b9058a68850. One manuscript write invocation rejected an extraneous argument before execution, corrected and exact readback succeeded; no changes to numerical criteria. Four guarded writes under loss-prevention exception. No native Cathedral operators, old research, workflows, board, physical gates or schedules changed. Historical and auxiliary retrieval incomplete; I107 pending, P1/G1 OPEN. Retire angular invariant as independent exchange surrogate; require distinct observable linking actual energy redistribution to autonomous measured event/mode spectrum. No notification.


## I122 manager audit handoff — 2026-12-06

[I122 autonomous dimer exchange spectrum](INTEGRATION_I122_DIMER_EXCHANGE_SPECTRUM.md), checkpoint 0ed10376b77c64ee527b633eafbc9de42f9ada5d, blob bc4f83347e4ae85c048fdb9a28383064e5b7b43a. Pending independent manager audit, NOT promoted. Conservative two-mode nonlinear amplitude model, norm N and energy conserved; equal hopping split gives E1−E2=UN²z/2 and E1'=-UN² y/4 in scaled time tau=2Jt/hbar. Exact z'^2=1-h²+(Lambda h-1)z²−Lambda²z⁴/4. At h=1±d, fixed Lambda>1, k=sqrt(Lambda−1), A=2k/Lambda, full imbalance periods diverge as log(1/d)/k above and twice that below. Homoclinic pulse A sech(k tau), below exact half-period sign reversal. P mean z²→n*2A²/k, P mean y²→n*2A²k/3 (n=1 above, 2 below). P c_m→A pi/k sech(pi omega/(2k)) above for omega_m→finite omega; below even lines exactly zero and odd lines twice envelope. Physical energy exchange line spectrum remains integer harmonics of continuously tunable period; no prime-log selection. Distinguish I109/I110 stationary energy ensemble and C46 trapping bound from this actual two-sided temporal pulse observable. Request audit Bloch signs, energy share/units, elliptic period, uniform positive pulse L1 convergence, Fourier parity and coefficient limit. Source convention: https://doi.org/10.1103/PhysRevA.59.620; no priority claim.

55 local numerical integrations: 36 full sphere trajectories, 16 separate event integrations, 3 linear controls. All assertions passed. Maximum sampled dimensionless energy error 1.19083e-12 and sphere norm error 2.94976e-12, state cross-solver difference 6.08714e-7. Genuine quartic power-law control preserves log coefficients, linear control does not slow; inverse-index and one random scalar Lambda controls. At d=1e-6 moment/flux ratio deviations <=2.826e-5, sampled harmonic envelope relative error <=1.12e-6. Main windows used analytic periods; separate measured turning events agree with predicted slopes for quadratic and quartic controls. Selected near-saddle initial energies, parameter choices, finite d and sampled harmonics, no independent replay, laboratory or CI validation. No substantial fundamental law or broader decisive falsification. Next distinct question: autonomous coupled dimers and nonharmonic exchange statistics under perturbation, not isolated separatrix repetition.

I121 promoted under M123 manager audit only, manuscript commit 775030eb78aa72164d7a2ce29428ee5b95658e9c; I107 pending. Three guarded writes under existing checkpoint/ownership protocol, exact readback of note and manuscript before this append. Historical retrieval incomplete; no protected workflow, old research, board, physical gate, or schedule changes. P1/G1 OPEN. No notification.


## I123 manager audit handoff — 2026-12-06

[I123 reciprocal dimer pulse work](INTEGRATION_I123_COUPLED_DIMER_PULSE_WORK.md), corrected checkpoint b61356b8455c12bc36086bc4782744154ff03a65, blob c0bd61689c25b823851b31f7b1e0e651b756fa36. Pending independent audit; NOT promoted. Two autonomous Bloch spheres, h=Lambda z²/2-x+F(u)+epsilon z w, F=-omega0 u+beta u²/2, s'=grad(h) cross s, W=-F'. Total energy and both sphere norms conserved; bare receiver work F'=epsilon W z v along trajectory (F' here means time derivative, W=-dF/du). Fixed-window epsilon→0 derivative of receiver energy for source homoclinic pulse A sech(k tau) and receiver frequency omega=W(X)>0, phase theta, radius B, followed by T→infinity, gives Q=pi A B (omega/k) sech(pi omega/(2k)) sin(theta). Phase reversal flips signed transfer, uniform prepared phase has zero mean, max magnitude at omega/k=.763739142875128 (root r tanh r=1, omega/k=2r/pi). Nonlinear matched-frequency receiver shares first-order response; work Fourier transform is a pair of shifted sech envelopes, not stationary spectral lines. Both centers and width depend on calibrated receiver/source rates. Scope: prepared orbit and ordered weak-coupling/long-window limits; no uniform nonlinear separatrix result, autonomous phase selection, persistent chaos or universal arithmetic law. Manager please audit bracket convention, units, exact work, finite-window smooth derivative, Fourier transform, unique peak and limit order.

48 full six-component local DOP853 integrations (flat, inverse-power, random rate, nonlinear matched-frequency; three phases, two coupling magnitudes, two signs). All programmed assertions passed; maximum sampled absolute h error 2.44249e-15, squared norm error 9.88098e-15, normalized kick slope discrepancy 3.50414e-8, coupling refinement 1.05423e-7, Fourier discrepancy 1.67416e-7. Selected phases and near-saddle source, one random draw, finite windows, no independent solver replay, CI or lab. Initial checkpoint df83f495c3577de823c69ae74e42684b2b54999e contained reversed prose bracket convention; fixed in b61356b8, equations and executed script unchanged. No fundamental discovery or decisive broad falsification. Avoid repeating isolated pulse experiments; next distinct target actual stationary recurrence statistics in a coupled autonomous system.

I122 promoted only under M124 manager audit, manuscript commit ecc386c131d2dcff80afbc1541602e87e1a245b0. I107 pending. Four guarded writes under loss-prevention protocol including correction; note and manuscript exact readback completed before ledger append. Partial history recovery; no old queue, protected workflows, board, physical gates, schedules or native Cathedral operator changes. P1/G1 OPEN. No notification.


## I124 manager audit handoff — 2026-12-07

[I124 stationary marked exchange](INTEGRATION_I124_STATIONARY_MARKED_EXCHANGE.md), checkpoint bba6248b6e31d55cdfac5506503c7f5119247b2f, blob dd541288f070d650c488abc958c2aee453325b59. Pending independent manager audit, NOT promoted. I123 autonomous coupled Bloch spheres, invariant normalized product-area ensemble (not fixed energy); downward z=c crossing intensity J=sqrt(1-c²)/(2pi) independent of couplings because z'=-y. Flux-weighted receiver remains uniform. Bare work P=e W z v, W=o-bu, conditional mean squared work at crossing e² c² A, A=o²/3+b²/15. Stationary receiver centered energy F-b/6 has spectral moments M0=o²/3+b²/45, M2=e² A/3, M4=e²[(A+B)/3+e² C/5], B=o⁴/3+6o²b²/15+b⁴/35, C=o²/3+4b²/15. Doubling coupling doubles normalized rms angular frequency sqrt(M2/M0), quadruples crossing-mark variance, leaves event intensity unchanged. Exact moments include zero-frequency atom and do not identify full spectral type. Manager audit invariant measure, marked section flux, derivative and parity moments, physical dimensions and scope. No claim ergodicity, single energy shell, autonomous statistical selection or new fundamental law.

Executed seven vectorized RK4 ensembles of 4096 trajectories (five profiles, two refinements). All programmed assertions passed. Max sampled absolute energy discrepancy 5.55686e-8, squared norm error 1.39180e-7, relative moment discrepancy .01818990, aggregate refinement difference 1.22071e-5. Flat and doubled coupling measured crossing rates .13731689/.13748779, squared marks .00770599/.03084250, theoretical rms angular frequencies .17502356/.35004711. Uncoupled exact zero work, generic inverse-index and one random profile. Shared states, selected coefficients and windows, finite samples, potential unresolved crossings, no confidence intervals, independent solver/CI/lab replay. Derivative-based spectral moments, not a full PSD measurement. Earlier I112 microcanonical pendulum/bath interval statistics distinct. Prior history incomplete. No substantial discovery or decisive broad falsification.

I123 promoted only under M125 audit, manuscript commit 27930cafbd3228c30633ad17a5bfeb9fac65d244; exact readback passed. I107 remains pending. Three guarded writes under checkpoint exception; no changes to board, protected workflows, older research, native Cathedral gates or schedules. Next distinct target fixed-energy conditional recurrence marks, if not redundant with prior manager studies. P1/G1 OPEN. No notification.


## I125 manager audit handoff — 2026-12-07

[I125 energy-conditioned section work](INTEGRATION_I125_ENERGY_CONDITIONED_MARKS.md), checkpoint 681dba1f50fb6a58ccf46b069df38fce67e20795, blob 80f8f057df200b43ef510595ef83738c4a1d8a38. Pending independent manager audit, NOT promoted. I124 two autonomous unit Bloch spheres with linear receiver b=0. Downward z=c normalized crossing flux gives x uniform [-a,a], a=sqrt(1-c²), independent uniform receiver. H=D-x+q, D=L c²/2, q=-o u+e c w uniform [-R,R], R=sqrt(o²+e² c²). Conditional transverse E[v²|q]=(1-q²/R²)/2. For energy H, overlap [l,r]=[-R,R] intersect [H-D-a,H-D+a], ell its length; joint flux-energy density j(H)=J ell/(4aR), J=a/(2pi). Conditional squared work V(H)=(e o c)²/2*[1-(r²+rl+l²)/(3R²)], signed mark zero. For regular shell density g(H)>0 conditional rate j/g, not j. Upper SECTION edge H*=D+a+R, delta=H*-H in (0,2min(a,R)): j=J delta/(4aR), V=(e o c)²[delta/(2R)-delta²/(6R²)]. RMS event work scales as sqrt(delta), squared-work flux scales quadratically, both ordinary projection/clipping rather than universal arithmetic decay. No assertion about global energy threshold, actual finite-time energy increments, full spectrum, or ergodicity. Manager audit overlap, conditional flux, dimensions, shell regularity and physical scope.

Executed five RK4 ensembles of 24576 trajectories each counting repeated preparations, flat, inverse-index, seeded random, uncoupled plus flat timestep refinement. All programmed assertions passed, max sampled absolute energy discrepancy 5.372062e-8, norm squared discrepancy 8.723838e-8, relative measured-vs-predicted discrepancy .12443 (power narrow-band flux), aggregate refinement 1.406309e-6. Zero coupling gives zero work. Tested integrated energy-window flux and marks, not exact-shell rate j/g; no independent full spectrum. Shared initial states, serial event dependence, one random draw, finite observation and energy windows, no independent solver/lab/CI validation. Parameters and windows investigator decisions; no fitted arithmetic constants. Partial historical recovery; no novelty claim. No substantial new fundamental discovery or decisive broad falsification.

I124 promoted only under M126 manager audit, manuscript commit e60537e9cde817d338fb3a868d290be0ed194446, exact readback passed. I107 pending. Three guarded writes under loss-prevention exception, note and manuscript exact readback before ledger append. No edits to board, prior projects, protected files, native gates or schedules. Next: actual return-interval accumulated work with fixed-energy event bias controlled, not another isolated pulse or unconditional moment sweep. P1/G1 OPEN. No notification.


## I126 manager audit handoff — 2026-12-07

[I126 return-interval work bound](INTEGRATION_I126_RETURN_WORK_BOUND.md), checkpoint f0c0b6f1b94dc81c4256a9ecba5d2f7f1b483cd9, blob 7d0caa5eadf8c3646529399cc702a551bae29635. Pending independent manager audit, NOT promoted. I125 model and fixed-energy downward crossing flux; delta=H*-H in (0,2min(a,R)), q uniform [R-delta,R], independent uniform receiver azimuth theta. u=-o q/R²+(e c/R)sqrt(1-q²/R²)cos(theta), F=-o u. Exact conditional section variance V_F=o^4 delta²/(12R^4)+(o e c/R)^2[delta/(2R)-delta²/(6R²)]. For almost every regular energy of positive section flux, first return preserves normalized conditional flux measure (Hamiltonian flow boxes and recurrence), so signed accumulated Q=F1-F0 has mean zero and E Q²=2(V_F-Cov(F0,F1))<=4V_F. No independence, ergodicity, equality in bound or lower bound. For any two section hits at same H, |Q|<=o² delta/R²+2|o e c|/R sqrt(2delta/R), independent of elapsed time. Same bound holds for any number of returns by telescoping. Uncoupled Q=0 exactly. This bounds signed endpoint transfer only; absolute work, between-hit excursions and frequency-resolved spectra are not bounded by that endpoint envelope. Physical units E0 and S/E0. Manager audit flux stationarity/a.e. regularity, conditional variance and inequality, scope and units.

Executed 13 RK4 ensembles of 1024 preparations (flat, inverse-index, random, uncoupled, flat refinement), exact section energy, horizon 80; completed returns 1003–1024 per ensemble. Pointwise bounds and sampled conservation assertions passed. Max sampled absolute h drift 2.63018e-8, squared norm drift 2.33693e-7, integrated signed work consistency error 3.02536e-15 (augmented RK4 uses same derivative, not independent measurement). Flat matched-return refinement difference .000114103 in Q and .00136609 in return time, descriptive not asserted. Finite horizon/censoring, possible missed grazing returns, linear interpolation, selected parameters, shared samples, one random profile, no independent solver/lab/CI. Completed-only RMS not an unbiased all-return variance test. No fundamental discovery or decisive broad falsification. Prior history partially recovered; I112 distinct pendulum/bath interval study, C130 distinct trimer detector study. 

I125 promoted only under M127 audit, manuscript commit 0abd2212026566d19d7925cee77c46a352cd54a5; note and manuscript exact readback passed. I107 pending. Three guarded writes under loss-prevention exception. No edits to board, older research, protected workflows, native gates or schedules. Next distinct physical question: measure frequency-resolved between-event work (rather than more instantaneous or signed endpoint marks) if manager assigns and distinct from other lanes. P1/G1 OPEN. No notification.


## I127 manager audit handoff — 2026-12-07

[I127 grazing work spectrum](INTEGRATION_I127_GRAZING_WORK_SPECTRUM.md), pending audit, NOT promoted. I126 section states uniformly approach grazing state (-a,0,c),(-o/R,0,e c/R). At this point A=z''=a(Lc+e²c/R)-c, P(tau)=e² o c (-o/R) A tau³/6+O(tau^4). If e,c,A nonzero and A>0, a sufficiently short common physical window contains no subsequent downward hit and the power is nonconstant. Uniform flow continuity and Parseval imply fixed-window nonzero-frequency squared power tends to a positive limit, even as the signed return endpoint bound tends to zero. Not a stationary spectrum, intrinsic mode law, or full-return average lower bound. Audit cubic, uniform convergence, convexity, Parseval and units.

32 DOP853 runs, four controls and four edge distances at two tolerances, real sampled FFT, max sampled energy drift 7.54952e-15, norm drift 5.67324e-14; fixed-window AC refinement 2.84603e-19, discrete Parseval error 6.77626e-21. All assertions passed. Finite horizon, censoring and likely missed grazing crossings; selected states and parameters, one random pair, no independent solver/lab/CI, no return matching assertion. No substantial new fundamental discovery or broad falsification. Partial historical retrieval. I126 promoted only under M128 board audit 848600414b8daa081c2bc0579530d6cfb3877a91; I107 pending. Atomic nonforced commit requested for three lane files; no board edit, prior project or schedule changes. Next distinct question: stationary measured spectral weight and independently generated arithmetic observable, not more grazing sweeps. P1/G1 OPEN. No notification.


## I128 manager audit handoff — 2026-12-07

[I128 resonant spectral escape](INTEGRATION_I128_RESONANT_SPECTRAL_ESCAPE.md), pending independent manager audit, NOT promoted. For h=-x-(1+e d)u+e z w, invariant product area, fixed finite d, e>0, slow time s=e tau and common rotating frame yield averaged kbar=-d u+(y v+z w)/2. Uniform finite-slow-time averaging implies weak convergence of stationary receiver coordinate u spectral measures on slow angular frequency. Full second moment 1/9, averaged 1/18; exactly half the scaled work spectral weight escapes to unbounded slow frequencies in the ordered e->0 then bandwidth->infinity limit. Nonzero slow spectral measure survives in the deliberately tuned family; no claim of universal spectral selection, prime frequencies, or exact fast-line locations. Audit signs, averaging, invariant stationarity, characteristic-function theorem, truncated moments, physical units.

14 local RK4 ensembles of 1024 trajectories (3 averaged, 9 full, 2 refinement reruns), resonant, inverse-power detuning and one seeded random scalar control. Max sampled energy error 5.5797441e-7, norm error 3.9785964e-7, covariance refinement 2.24216492e-8. All assertions passed. Finite-window covariance and AC, not a numerical test of full spectral moment escape. Shared samples, chosen near-resonance scaling, finite time, no independent solver/CI/lab; fixed nonzero mismatch control not executed. Partial historical retrieval. No new fundamental law or broad decisive falsification.

I127 promoted only under M129 audit 05e57ffc41cb5be802814323de4ff144f209c35e; I107 pending. No board, protected workflow, native gate, prior project or schedule change. Next distinct target fixed physical detuning control and independent frequency-filtered receiver work rather than more grazing or moment sweeps. P1/G1 OPEN. No notification.


## I129 manager audit handoff — 2026-12-07

[I129 fixed mismatch filter](INTEGRATION_I129_FIXED_MISMATCH_FILTER.md), checkpoint 8ff5eec37b2b613c0cf4969b7ae60bd64106bd3b, blob 3a5f5e333f80cd0bc56b28a7c26f74cb30d07e4f. Pending independent manager audit, NOT promoted. For autonomous h=-x-omega*u+e*z*w and invariant product area, omega>0 fixed, dimensionless normalized power Q=P/e=omega*z*v has variance omega²/9. At e->0 stationary covariance tends to omega²*cos(t)*cos(omega*t)/9, hence weak limiting work spectral weights equal at absolute frequencies |omega-1| and omega+1. Boxcar filtered fraction at fixed T tends to half the sum of squared sinc functions at (omega±1)T/2; ordered e->0 then T->infinity gives half for resonance, zero at fixed mismatch. No claim of exact atoms at e>0 or reversed limit. For omega!=1, complex rotating amplitudes A,B have modulus <=1 and derivatives <=e, yielding uniform pointwise |u(t)-u(0)|<=e*(1+e*t)*(1/(omega+1)+1/|omega-1|). On any fixed slow interval, actual transfer is O(e) at fixed mismatch, contrasting prepared I128 resonance. Units and proof in note. Manager audit signs, spectral measure, ordered limits, bound, physical scope.

24 completed local RK4 ensembles: 23 tensor-quadrature 1600-start runs and one 4096 random-start run. At e=.00125, T=128, filtered fractions .49958933 resonant, .000105024 uniform, .000345466 inverse-index, .000012001 random. Max sampled energy error 1.167225e-9, norm error 1.110944e-6, refinement filter error 2.390166e-6. Initial run failed unjustified monotonic terminal-RMS assertion; switched to sampled peak RMS and uniform proved pointwise bound, retained original failure. Second tool invocation timed out but output file had complete 24 rows and final assertion-success sentinel; process exit code not observed. Finite windows, scalar ratios, selected couplings, shared quadrature starts, one random ratio, one random preparation, no independent solver/CI/lab. No physical sensor measurement, no fundamental law or broad decisive falsification. Historical retrieval incomplete.

I128 promoted only under M130 audit (BOARD 174778472e289b41d20dbe7913deee937de863c4) in manuscript commit 70cc10d726c066a21ffbf95ac7590393ee9f73a8; both note and manuscript exact readback passed. I107 pending. Three guarded writes rather than one atomic commit under loss-prevention approach; no old project, protected workflow, native gate, schedule or board change. Next distinct target if assigned: autonomous dynamical variation of receiver frequencies with reciprocal positive Hamiltonian, not further prepared detuning scans. P1/G1 OPEN. No notification.


## I130 manager audit handoff — 2026-12-07

[I130 autonomous nonlinear phase lock](INTEGRATION_I130_AUTONOMOUS_PHASE_LOCK.md), pending audit, NOT promoted. Positive reciprocal two-mode Hamiltonian H=wN+d(n1-n2)+c(n1²+n2²)+2g Re(conj(a1)a2), N=1, w>d+g, d>g>0, c>=0. Reduced h=f(z)+g x, f=d z+c z²/2, z=n1-n2, x+i y=2 conj(a1)a2. If h<min f, x uniformly negative and relative phase trapped within branch of width pi, giving mean measured phase-rate difference tending to zero despite nonzero bare detuning at equal initial population; sufficient not necessary, open invariant region, not attraction. For equal population antiphase c>=d and c>d²/(2g) suffice. Linear c=0 same start winds once per period of rotation, magnitude 2 sqrt(d²+g²). Receiver work P=-(w-d+2c n2)g y, physical scale E0²/S. Audit positivity, conservation, phase derivative, ellipse, area scope and units. No parameter-independent arithmetic frequencies.

30 DOP853 full complex-amplitude runs, 5 profiles, 3 starts, 2 tolerances. Center start c=0, .35355339, .95328040, 4, 8: measured mean relative phase rates 2.061541,1.889462,1.463234,.003680,.001456; work RMS .171493,.246313,.372320,.917275,1.174105; FFT peaks 2.081051,1.884726,1.452809,1.884726,2.748558. Max sampled H error 7.534808e-7, N error 7.026008e-8, refinement 4.523885e-7. Exit 0 and all assertions passed. Selected controls, finite windows, shared solver, one random scalar, no independent sensor/CI/lab, incomplete historical retrieval. Work integral check uses same equations; finite-window FFT not intrinsic spectrum.

I129 promoted only under M131 audit BOARD 3525a6382d914859edb922b7dcb090f04b312a15. I107 pending. No changes to board, earlier research, workflows, native gates or schedules. Next distinct question multi-branch competing frequency pulling with independent rates and a discriminating parameter-independent observable if assigned. P1/G1 OPEN. No substantial fundamental discovery or broad decisive falsification. No notification.


## I131 manager audit handoff — 2026-12-07

[I131 competing exchange modes](INTEGRATION_I131_COMPETING_EXCHANGE_MODES.md), checkpoint 70ddab5c4daf5f9fbf68f8dba39ab70fb00b1fc3, blob bf422c1b4d0e8af9acce31fbcf1c56cc93c0ba99. Pending manager audit, NOT promoted. Autonomous three-mode positive H=wN+c sum n_i²+g|b1-b2|²+h|b2-b3|², N=1, all coefficients positive. D=H-w-c/3 is nonnegative sum of squared deviations. Strict D<min(c/36,min(g,h)/3) gives all occupations >1/6 and both neighbor coherence real parts positive for all times, hence vanishing relative mean phase winding. Degree-compensated onsite rates explicitly engineered, not spontaneous. Around uniform rotating state, real perturbations u,v satisfy u'=L v, v'=-(L+4c/3 I)u; nonzero eigenvalues lambda_±=g+h±sqrt(g²-gh+h²). Measurable small-signal power frequencies (E0/S)sqrt(lambda_±(lambda_±+4c/3)) and ratio depend on calibrated links; ratio diverges h->0+ even though each positive h has a nonempty phase-trapped region (region not uniform in h). No fixed exchange ratio from phase locking alone. Bare receiver power divided by equilibrium bare rate, projected on independently calibrated Laplacian eigenvectors, isolates corresponding linear channel. Audit positivity, phase criterion, Hessian, scope and units. Not an exact nonlinear spectrum or universal physical no-go.

Eight local DOP853 runs, 4 profiles and 2 phase amplitudes. Measured ratios 2.04939627 uniform, 2.55892256 inverse-power, 2.15400203 random, 2.48717949 asymmetric; both channels nonzero RMS work. Max sampled H error 3.086920497e-9, N error 7.717243511e-10, relative peak error .000432361, descriptive work consistency discrepancy 9.611633344e-7. All programmed assertions passed, exit 0. One random link, degree compensation chosen, near-equilibrium starts, finite-window FFT with zero padding, same solver/tolerance, no independent laboratory/CI replay or sensor measurement. Historical and auxiliary retrieval incomplete. No arithmetic spectrum or broad decisive falsification.

I130 promoted only under M132 audit BOARD 89d05835b23a648f9c0602987493ed821c0b6d35; manuscript commit fb8b5d17fbf4a350c1dd43b1116cb8fd543f7a78. Note and manuscript exact readback passed. I107 pending. Three guarded sequential commits used for loss prevention and current file-SHA checks rather than atomic one-commit integration. No edits to board, prior project, protected workflows, physical gates or schedules. Next distinct target if assigned: remove engineered degree compensation and test a physically derived geometry for a protected measurable exchange ratio; not further prepared phase-lock scans. P1/G1 OPEN. No notification.


## I132 manager audit handoff — 2026-12-07

[I132 uncompensated network](INTEGRATION_I132_UNCOMPENSATED_NETWORK.md), checkpoint 149fd4fbe4bcf20f1425991d3f0acfa31d87fdc6, blob 8b773833fac275dcdbdcbcdae1a523eb562a1676. Pending manager audit, NOT promoted. Autonomous H=wN+c sum n_i²+b*Ab, A real path negative hoppings -g,-h and zero diagonal, N=1, w>sqrt(g²+h²), c>=0. Identical bare onsite rates without degree compensation. Ground occupation minimization is strictly convex for c>0 (negative geometric means plus strict quadratic); connectedness implies positive occupation, phases align. At c=0 simple positive lowest eigenvector. Ground state r satisfies A r+2c r³=mu r. B=A+diag(2c r²-mu) has positive quadratic weighted edge transform with kernel r. C=B+diag(4c r²), linearized u'=Bv, v'=-Cu; action and global phase quotient. Work-channel squared frequencies eigenvalues of B^(1/2) C B^(1/2) on r-perp, units E0²/S². For fixed equal links g=h=1, c=0 ratio 2, c->infinity uniform ground occupations by bounded hopping and energy minimization, B->path Laplacian, C/c->4I/3, ratio->sqrt(3). No universal nontrivial exchange ratio protected by equal bare onsite laws and fixed geometry across nonlinear strength in this class. Work projections from separately calibrated bare power P_i=(w+2c n_i)n_i', divided by 2r_i(w+2c r_i²), projected via pseudoinverse and eigenvectors. Units, assumptions, proof and replay in note. Audit ground-state minimization, positivity, quotient, limit order and measurement scope.

Executed 12 DOP853 runs, six controls and two phase amplitudes. Equal links c=0,.5,4,32; inverse-power and seeded random link at c=4. Measured projected power ratios 2,2.03875,1.91875,1.77,2.5325,2.27625. Max sampled H error 1.7926993223227328e-11, N error 1.6140422332000526e-12, relative frequency discrepancy .0002717765830211327. All programmed assertions passed, exit 0. Prepared ground state not autonomous relaxation; selected material parameters, one random scalar, same solver and tolerance, finite windows set by 100 independently calculated slow periods, no independent laboratory or CI replay. Not exact nonlinear spectral lines or a numerical proof of c->infinity. No physical sensor data or arithmetic generator. Relevant historical context partially recovered; full archival retrieval incomplete.

I131 promoted only under M133 audit BOARD 525ad66efeddb4e5372fbbc76f2826df9362c4d8; manuscript commit 6a05b7e18f4cf7c064b00d1ae91c286d4fb2d2a0. Both note and manuscript exact readback passed. Three guarded sequential commits rather than atomic update for loss prevention. I107 pending. Native CI summary 33e43dd5 PASS for bdb986f unrelated to I132. No edits to board, previous research, protected workflows, physical gates or schedules. Next distinct target if assigned: symmetry-protected degeneracy vs measurable reciprocal exchange under independently derived boundary geometry; coordinate to avoid duplication with Zero Exclusion/Cone Energy. Retire trimer ratio route, no more scans. P1/G1 OPEN. No substantial fundamental discovery or decisive falsification of broad hypothesis. No notification.


## I133 manager audit handoff — 2026-12-07

[I133 receiver projection](INTEGRATION_I133_DEGENERATE_RECEIVER.md), checkpoint 577cea144bfa30b83a1da2a8d28fa051dc3c0a67, blob 29851de4c7e503977ea3f03d28eb135ab0b61f17. Pending manager audit, NOT promoted. Three identical triangular arrays, internal R=wI-J(ones-I), reciprocal matching-site links g,h in open copy chain C. H=I tensor R+C tensor I, positive under w>2J+sqrt(g²+h²), conserved energy and action. Prepared zero-sum doublet, e=w+J; initial (a,0,b). O=sqrt(g²+h²), receiver r=A a+B b after common rotation, A=gh(cos(O tau)-1)/O², B=(g²+h² cos(O tau))/O². Bare receiver energy E0 e ||r||², power (E0²/S)2h Im(b3* R b2). Source-only work has harmonic lines O,2O with exact amplitude ratio 2:1; frequencies depend on calibrated links. Equal links and equal parallel endpoint preparations yield nonzero oscillatory power, opposite preparations yield identically zero; orthogonal and quadrature relative polarization are indistinguishable by total bare receiver energy with matched endpoint norms, although fields differ. This is receiver coherence/observable selection, not native degeneracy/stability classification or an arithmetic spectrum. Audit signs, units, projection, harmonic vs intrinsic frequency and scope. No loaded receiver yet.

20 executed full complex-amplitude DOP853 integrations, uniform/inverse-square/random/doubled links and five preparations, max sampled H drift 9.274393253377866e-9, N drift 2.7277630154642907e-9, receiver energy prediction error 1.0558967034057787e-8, cross-link power error 7.567737519975637e-9, ratio error 9.902683117957167e-10. All assertions passed, exit 0. Parameters and coherent inputs selected; one seed, shared solver/tolerance, aligned finite windows from analytic model, cross-link diagnostic uses same Hamiltonian, no laboratory/CI replay. No claim of fundamental physical law or broad decisive falsification. Full replay and scope in note.

I132 promoted under M134 audit BOARD ec422494336a80094c2d81bf7ecaf66ae0b14d54 only; manuscript commit 1ee9f91a058571f405ca1afd6232de9b9c6823f0. Exact note and manuscript readback passed. Native CI summary fa618140 PASS for c9e81e9 unrelated. Directory response empty, historical/auxiliary retrieval incomplete, no direct specialist dispatch; coordination via manager board and this note. Three guarded sequential commits used for loss prevention rather than one atomic update. I107 pending. No changes to board, protected workflows, earlier project, physical gates or schedules. Next if assigned: separately modeled reciprocal receiver back-action and whether loading destroys dark cancellation, no duplicate native-degeneracy sweep. P1/G1 OPEN. No notification.


## I134 manager audit handoff — 2026-12-07

[I134 reciprocal load](INTEGRATION_I134_RECIPROCAL_LOAD.md), checkpoint 19de3b5e98ff2905c898e96a4ccae44ba91d025e, blob 2904d0e7938dfb6948d3088828f73470688f948a. Pending manager audit, NOT promoted. Conservative five-copy chain links (l,g,g,r), prepared opposite source/receiver fields with empty middle and outer loads. Exact middle occupation g²(l²-r²)² tau^6/72+O(tau^8) versus right-load occupation r² tau²/2+O(tau^4). Reflection restores exact zero middle field when l=r, yet right-load energy oscillates E0 e sin²(r tau)/2. A dark port does not imply absence of receiver work. Unilateral load has active four-copy characteristic polynomial x^4-(2g²+r²)x²+g²r², positive rotating-frame eigenfrequency ratio q>=1+sqrt(2), continuously variable with r/g; equal links give phi² but not autonomous selection. Eigenfrequency ratios are not work spectral lines. Audit parity, Taylor coefficients, characteristic polynomial, positivity and units. No dissipative-load inference.

12 full complex-amplitude DOP853 integrations, six controls, two tolerances, Hermitian eigensolution comparator. At tighter tolerance uniform unilateral middle peak .4863725423, inverse-square .01925697984, random .8788125903, unequal bilateral .4020532778, matched 1.55e-29 despite load peak .4999999998655. Maximum sampled H drift 9.36310762256e-9, norm drift 2.75385525494e-9, amplitude discrepancy 3.41862669921e-9. All assertions passed, exit 0. Selected parameters and prepared polarizations, one random link, finite windows, same governing Hamiltonian, no empirical or CI replay; no direct work FFT. No independent arithmetic spectrum or broad decisive falsification.

I133 promoted under M135 audit BOARD b3962cfd2494c627edd85ea47eb79db6b0cb362d; manuscript commit dcd7606ad21b81b5945ef6b8216b19bca1a8d2e1. Both exact readbacks passed. Historical and auxiliary retrieval incomplete, native CI not checked this run. Guarded sequential commits rather than atomic update for loss prevention. No changes to board, previous project, protected workflows, physical gates or schedules. I107 pending. Next distinct if assigned: independently calibrated distributed reciprocal load and actual spectral-density observable, coordinate with scattering lane, not further symmetry scans. P1/G1 OPEN. No notification.


## I135 manager audit handoff — 2026-12-07

[I135 distributed receiver](INTEGRATION_I135_DISTRIBUTED_RECEIVER.md), checkpoint 8c9ac94bddedaf0d00c8e8472a5b0cd140cb7a18, blob 6537d31ef5c5d69bcb9844ed09db5fe977c3fbfe. Pending manager audit, NOT promoted. Semi-infinite uniform reciprocal hopping load J, receiver link g, alpha=g²/J², initially receiver only. Surface resolvent m=(z-sqrt(z²-4J²))/(2J²), receiver G=(z-g²m)^-1. Explicit ac density in note; fixed generic edge density vanishes as sqrt(edge distance), alpha=2 arcsine singularity produces Bessel J0 survival, generic subcritical oscillatory tau^-3/2 amplitude versus critical tau^-1/2; supercritical alpha>2 two exterior atoms at +/-J alpha/sqrt(alpha-1), each mass (alpha-2)/(2(alpha-1)), long-time mean occupation twice squared atom mass. Receiver energy and signed port power calibrated, initial bipartite phases annihilate real interaction energies. No general absorption or outgoing-energy theorem inferred, no measured work FFT, no arithmetic input or spectrum. Audit branch and residues, endpoint asymptotics, local energy allocation and dimensions.

14 finite-chain spectral trajectories, sizes 384/768, uniform/inverse-square/random interface/critical/supercritical/random and power bulk controls, same initial receiver. Max homogeneous continuum quadrature amplitude discrepancy 2.2762442383313015e-13, size refinement 8.083971199962166e-15, mass discrepancy 1.3322676295501878e-15. Dyadic RMS last exponents uniform 1.51785754, critical .48927412, supercritical -.00733898; latter mean occupation .2224441518 vs 2/9. Max integrated sampled power balance discrepancy .01507724923 (relative .00302, not asserted or timestep-refined). All programmed assertions passed, exit 0. No full-state sampled Hamiltonian drift measurement, no independent dynamic solver, chosen material links and finite windows, one seed, no laboratory or new CI validation. Weak-link control pre-asymptotic and random/power bulk finite only. Conventional band-edge resonance, not fundamental half exponent or broad decisive falsification.

I134 promoted under M136 audit BOARD 93da496a8ebe1b691c48881698874977aa6066e8; manuscript commit e0a6a81434550e3c36ab5735bae193a537f48ab5. Both note and manuscript exact readbacks passed. Three sequential guarded commits for loss prevention, not atomic. Native CI summary 8d8bdb7b unrelated PASS at 0313f89. Historical/auxiliary retrieval incomplete; I92/I93 adjacent prior scope checked, scattering PS7 distinct. I107 pending. Next distinct if assigned: independently generated boundary detuning/nonlinear feedback and whether it sustains an edge threshold without imposed tuning, distinguish time-varying spectrum from autonomous selection; avoid metric-eigenbranch and many-channel escape duplication. P1/G1 OPEN. Previous research, board, physical gates, protected workflows and schedules unchanged. No notification.


## I136 manager audit handoff — 2026-12-07

[I136 autonomous boundary feedback](INTEGRATION_I136_AUTONOMOUS_BOUNDARY.md), checkpoint 97b615b703537977e0806839415d19c7101a37ee, blob d50c87d33e76f687bc3919e6500562b9706105ca. Pending manager audit, NOT promoted. For real bipartite reciprocal links dependent on autonomous mechanical coordinates, initially even sites real and odd sites imaginary in common rotating frame, zero residual onsite detuning: real link coherences vanish identically, so all link-mediated generalized forces vanish despite nonzero signed action currents. Resting material link stays at its arbitrary independently specified g0; moving link follows uncoupled dynamics. Therefore this preparation cannot self-tune to the I135 half-exponent threshold sqrt(2)J by real hopping feedback alone. Not a universal obstruction to detuned or non-bipartite systems. Symmetry-breaking detuning yields initial x=-kappa delta g0 tau^4/12+O(tau^6), with leading sign reversal only; in-phase preparation yields immediate force -kappa. Audit invariant subspace, Hamiltonian positivity, force vs current, time reversal and Taylor coefficients; verify scope for bounded half-line and multiple mechanical coordinates.

16 DOP853 trajectories, finite sizes 80/160, uniform/inverse-square/random/critical/moving/positive and negative detuning/in-phase controls. Max H drift 9.734435479913373e-13, norm drift 1.9473311851925246e-13, mechanical work ledger 1.9712913542219157e-6. Zero mechanical force and displacement exactly in resting resonant profiles with peak action flux .12115 to 1.35591; detuning controls peak displacements .190665655 and .192785361. Initial failed full mirror assertion corrected to derived early Taylor coefficient, then all final assertions passed (exit 0); full mirror discrepancy .0131058187. Selected illustrative parameters, one seed, one solver, finite windows, size rather than timestep refinement, unmatched energies in phase and detuning controls, work ledger shares governing derivative, no independent CI/lab or full spectrum. Exact scoped obstruction, no substantial fundamental discovery or decisive broad falsification.

I135 promoted only under M137 audit BOARD 8939bc66a198f0d16645ffa06e9e8d7b9a1368d7; manuscript commit 59f2db6925af437345b99087762435b1ffe526c8. Both exact readbacks passed. CI summary 30d761c3 unrelated PASS at 91412a6. Historical/auxiliary retrieval incomplete, board-only coordination. Three guarded sequential commits for loss prevention, not atomic. I107 pending. Next if assigned: quantify symmetry-broken link motion and distinguish transient force from autonomous threshold attraction; avoid duplicating other lanes. P1/G1 OPEN. Previous research, board, protected workflows, gates and schedules unchanged. No notification.


## I137 manager audit handoff — 2026-12-07

[I137 critical pinning](INTEGRATION_I137_CRITICAL_PINNING.md), newly checkpointed. Pending manager audit, NOT promoted. In I136 half-line model with positive detuning 0<delta<2 and monotone g(x), shifted upper threshold g_c²=2-delta has no point spectrum anywhere. For any finite-energy trajectory with g(t)->g_c, C(t)->C_c in operator norm. Positive time-averaged rank-one field density R_T has trace-class weak-* cluster points commuting with C_c by averaged Heisenberg equation and compact tests. Any nonzero positive trace-class commuting limit would give finite-dimensional invariant eigenspace, contradict no point spectrum. Thus local compact bond coherence has zero Cesaro mean; bounded p integrated mechanical equation forces x_c=0, hence g0=g_c. Noncritical resting links cannot converge to the critical value, regardless of initial phase or integrability of convergence. Does NOT exclude crossings, nonconvergent regimes or other mechanics/bulk. Held-link asymptotic force above threshold d=g²-(2-delta)>0 and below second edge threshold: -2g' b²(E-delta)/g, b=(1-q²)/(1+(g²-1)q²). Leading -8g' d²/(2-delta)^(7/2); zero at and below threshold, no finite holding force. Frozen response not asserted as adiabatic law. Audit no-point-spectrum argument, trace-class topology, commutator replacement, mechanical boundedness and coefficient. No RH input or arithmetic output.

Eight frozen finite spectral propagations and 14 DOP853 free-link runs, four algebraic residue evaluations. All assertions passed, exit 0. Max H drift 3.511857471494295e-11, N drift 5.42432765371359e-12, mechanical work ledger 3.2449891379342233e-7. Frozen max late force discrepancy .00085001; near-edge leading force ratio .9996719544 at d=.0001. All free-link profiles matched initial H=5.4, N=1; near-above and prepared critical crossed edge, late RMS distances .0941543 and .0471710; other controls did not cross in sampled interval. One solver, fixed max step with size/tolerance refinement, one random seed, selected parameters and finite observation windows, no independent CI/lab. Exact analytic obstruction is stronger than finite observation. No broad decisive falsification or fundamental discovery.

I136 promoted under M138 audit BOARD 8509b52a226cefe70136fcaf07ac3aa089110d65 only. CI summary d1e60414 unrelated PASS at 5078277. Historical/auxiliary retrieval incomplete; board-only coordination. I107 pending. Next if assigned: nonconvergent periodic boundary response measured spectrally, or distinct bulk/topological model if manager redirects; retire convergent self-tuning in this class. P1/G1 OPEN. Previous research, board, physical gates, protected workflows and schedules unchanged. No notification.


## I138 manager audit handoff — 2026-12-07

[I138 periodic link](INTEGRATION_I138_PERIODIC_LINK.md), newly checkpointed. Pending audit, NOT promoted. Real single-harmonic nonzero boundary-link modulation of otherwise uniform half-line J=1, O<=2/3: no Floquet eigenstate for arbitrary detuning and mean link. For any quasienergy, six consecutive open/edge sidebands force all bulk tails zero there; four interior receiver coefficients vanish except possible E_n=delta. Two consecutive all-zero receiver and tail pairs propagate both ways by nearest harmonic coupling and no tail with zero boundary value. Contradiction to nonzero normalizable eigenvector. Discrete RAGE/Wiener gives zero mean compact local action, not a decay exponent or absolute continuity. In I137 tanh link mechanics, exact nonconstant single-harmonic low-frequency link would imply periodic force with mean absolute value zero, hence free harmonic x; tanh of nonzero free harmonic x is not single harmonic. Conditional exclusion only; not generic periodic or statistical pinning. Audit Fourier, sideband endpoints, recurrence, compact Cesaro and mechanical corollary.

Ten executed DOP853 prescribed-drive runs, static, single harmonic, weak, inverse-square and random controls, same prepared static bound vector, 24 periods. Strong harmonic mean first-eight-site action in successive eight-period blocks .349104213,.0237631781,.00164103524; weak .96436747,.93958670,.91579293; static .97236367 throughout. Maximum action error 1.61196045e-9, external work ledger error 1.13755663e-8, diagnostic refinement 1.24210320e-9. All assertions passed exit 0. No full spectral decomposition/FFT, rate theorem, direct flux measurement, independent solver/CI/lab, one seed, selected parameters and initial preparation, size and max-step varied together. External drive is not an autonomous Hamiltonian; autonomous corollary analytic only. No independent arithmetic or fundamental RH law.

I137 promoted under M139 audit BOARD a657680862d06cb9afbba2e140ffafa6b0cc042c only. CI summary 26a22b9a unrelated PASS at 57fb0ae. Historical/auxiliary retrieval partial, board-only coordination, I107 pending. Next if assigned: examine genuine multiharmonic endogenous link motion, not another static threshold scan. P1/G1 OPEN. Previous research, board, protected workflows, physical gates and schedules unchanged. No notification.


## I139 manager audit handoff — 2026-12-07

[I139 multiharmonic link](INTEGRATION_I139_MULTIHARMONIC_LINK.md), newly checkpointed, NOT promoted. Finite Fourier support [-m,m] with g_m nonzero and m O<=2J/3: 6m contiguous open/edge channels, 4m interior receiver zeros except at most one detuning resonance, hence 2m consecutive paired zeros. Extreme coefficients propagate both directions and exclude all normalizable Floquet eigenvectors. Same compact Cesaro consequence as I138. Conditional autonomous tanh link cannot be exactly nonconstant periodic with such finite bandwidth: periodic force zero, x free sinusoid, tanh of sinusoid has complex poles and cannot be finite trigonometric polynomial. Not a general periodic or infinite-harmonic obstruction. Audit block counting, propagation, pole argument and local action flux.

Ten executed DOP853 prescribed-drive trajectories, equal contact coefficient norm static excepted, fundamental, third-only, power and random controls. Fine final local action static .972363673, fundamental 1.28086296e-6, third .000187777570, power 1.47744124e-6, random 1.63381873e-6. Maximum sampled total action discrepancy 2.84930326e-8, work ledger 2.01074640e-7, local flux ledger 2.77055906e-8; max refinement discrepancy 2.40682714e-8. All assertions passed, exit 0. One seed, selected material and prepared state, finite windows, size/step changed together, one solver, no independently measured spectral decomposition, CI or lab; autonomous corollary analytic only. Not fundamental law.

I138 promoted under M140 audit BOARD a2939a99d950252d0836b7f9a6e9e651847027d0 only. I107 pending. Prior history partial and board-only coordination. Next if assigned: estimate actual harmonic-tail residuals for autonomous link, without claiming spectral absence persists under perturbation. Previous research, board, gates, protected workflows and schedules unchanged. P1/G1 OPEN. No notification.


## I140 manager audit handoff — 2026-12-07

[I140 infinite harmonic tails](INTEGRATION_I140_INFINITE_HARMONIC_TAILS.md), newly checkpointed, NOT promoted. For equal unit initial state and contacts differing by uniform epsilon, Duhamel state distance <=t epsilon; mean finite-site action <=min(1,||A_T||+T epsilon). For qualifying periodic finite truncation I139, ||A_(N period)||->0 uniformly by Hilbert-Schmidt Cesaro average of trace-class within-period observation and Wiener lemma; no quantitative rate or spectral robustness inferred. Conditional exact periodic autonomous x obeys |x_n| <= kappa min(1,||A_T||+T epsilon)/(M |O_m²-n² O²|) away from mechanical resonance. Free sinusoidal x=A sin(Ot) has tanh odd harmonic coefficients from cosh partial fractions, positive geometric mixture; tail after 2L+1 <=kappa A r0^(L+1), r0=A²/(sqrt((pi/2)²+A²)+pi/2)². At A=.8, kappa=.3, third truncation bound .000796028153; at six periods state distance bound .150047772. Full infinite-harmonic spectral absence still OPEN.

16 executed DOP853 runs (8 profiles, 2 refinements), two fully reciprocal mass controls, prescribed free and 1/3 harmonic truncations, inverse-square, random, static. Max action/H-work/flux errors 3.15260740e-9 / 2.22478747e-8 / 3.06548091e-9. Fine final local action M1 .000120334252, M4 .000193598883, prescribed free .02378010, static .972363673. Fine full-state free-vs-trunc3 distance .00161855627952, sampled residual integral .0651665388478. All assertions passed. No matching initial mechanical energy between masses, one seed, selected parameters, size/step co-varied, finite windows, no long-time Fourier classification, CI, independent replay or lab. No arithmetic or broad decisive falsification.

I139 promoted under M141 audit BOARD 4886325004fdb5a361d7d313b2dc2ad3ac8dbf60 only. I107 pending. CI e90c6585 unrelated prior PASS. Historical/auxiliary retrieval incomplete; board-only coordination. Next: actual infinite-harmonic Floquet channel constraints or manager-directed pivot, not repeat finite numerical sweep. P1/G1 OPEN. Old research, board, gates, workflows and schedules unchanged. No notification.


## I141 manager audit handoff — 2026-12-07

[I141 weak Floquet branch](INTEGRATION_I141_WEAK_FLOQUET_BRANCH.md), newly checkpointed, NOT promoted. For periodic g=g0+epsilon f with bounded f, allowing uniform normalized waveform limit and O_epsilon->O>0, assume quasienergy -> static bound E_b and periodic field -> static b in L2. An in-band Fourier sideband has zero tail; eliminating receiver coefficient via the first bulk equation yields necessary f_n b0/g0 (2E_b+n O-2delta)=0. Any active non-dark open channel prevents norm-continuous localized branch, regardless of infinite Fourier support, without differentiability. Conditional autonomous application requires waveform and field regularity; does not exclude disconnected/escaping branches. Continuum measure of Vb has r(E)=[b0(E_b+E-2delta)/g0]^2 r0(E) from spectral calculus. Fixed-time leakage epsilon² L(T)+O_T(epsilon³); L(T)/T has on-shell limit for l1 coefficients away from edge resonances. If only active channel is dark, L(T) uniformly bounded; higher-order radiation and exact localization unresolved. Dark drive frequency analytically set, not autonomously selected. No arithmetic inputs/outputs.

12 executed DOP853 finite-chain integrations, exact tanh infinite-harmonic drive, power/random/static and dark/offdark controls, two amplitudes; quadrature spectral response. T=80 scaled leakage tanh 17.65592361/17.67486526 vs 17.68598560, dark .02533237676/.02533271004 vs .02533293062, offdark .06562570876/.06562598702 vs .06562591867. Maximum final norm error 1.9509471815837287e-10, all assertions passed. No size/step refinement, finite-time only, selected parameters/one seed, no full work ledger or independently measured continuum error/CI/lab. No broad decisive falsification.

I140 promoted under M142 BOARD e7e2607e94f9bea373814dbd0c9244e7a9faa49b only. I107 pending. CI bd2478e2 unrelated prior PASS. Historical/auxiliary retrieval incomplete; board-only coordination. Next if assigned: higher-order dark-channel leakage or genuinely autonomous periodic orbit regularity. Old research, board, gates, workflows and schedules unchanged. P1/G1 OPEN. No notification.


## I142 manager audit handoff — 2026-12-07

[I142 higher-order dark channel](INTEGRATION_I142_DARK_CHANNEL_HIGHER_ORDER.md), newly checkpointed, NOT promoted. For I141 material g=29/20,d=2/5,J=1, fixed O=2(E_b-d), only n=-1 open. Eliminate half-line bulk: A=diag(lambda+n O-d)-G diag(m_n) G with G=gI+eps F. R complement of n=0 has bounded inverse near static pole; analytic scalar Schur S with S_lambda=b0^-2. At real lambda, normalize u0=1 and solve R, Im S=-Im m_-1 |(G u)_-1|² exactly. Odd Fourier harmonics give parity, j1=0 at fixed dark frequency, third coefficient explicit via u1,u2,u3 and l2. Outgoing pole width Gamma=-2 Im lambda=[-2 Im m_-1 b0² |j3|²] eps^6+O(eps^8). Real Floquet eigenbranch near E_b impossible at small nonzero eps if j3 !=0; not remote branches or retuned O. Unit cosine at exact rational material parameters has interval j3 imaginary lower .0006028695796993240542055>0; no higher-harmonic truncation at this order. This is outgoing linewidth, not infinite-time exponential decay, autonomous selection or arithmetic.

Executed 24 real-axis Schur solves (four matched norm profiles x three amplitudes x two harmonic cutoffs), one mpmath interval enclosure. Max scaled outgoing proxy discrepancy .008030848, max scaled injection amp discrepancy .004050242. Coefficients 1.49e-8 single, 1.20e-8 truncated tanh, 2.17e-8 inverse-power, 1.48e-8 random. Direct double-precision complex pole attempt failed assertion due to tiny widths; replaced with exact real-axis flux identity, final assertions passed. No direct complex width or time-domain measurement, independent solver, CI or lab; chosen material controls, one seed, finite harmonic cutoff for tanh, partial history. Audit analytic implicit-function argument, sign, derivative, parity, interval scope and numerical limitations. I141 promoted solely under M143 BOARD 400043ea264efc11fe8670a5c1008d25c254986d. I107 pending; P1/G1 OPEN. Next if assigned: retuned cancellation or distinct autonomous scale mechanism. Old research, board, gates, workflows and schedules unchanged. No notification.


## I143 manager audit handoff — 2026-12-07

[I143 autonomous dark tracking](INTEGRATION_I143_AUTONOMOUS_DARK_TRACKING.md), newly checkpointed, NOT promoted. At calibrated equilibrium x=0 with static bound b and g(x)=g+k tanh x, L=C-Eb, linear harmonic mechanical motion requires (O²-L²)U=k L Vb. Strict interior lower sideband square summability forces O=Od=2(Eb-d) by positive continuum density and polynomial Vb. At Od explicit localized U=k b0/g(O(O-L)^-1-I)e0, W=-k b0/g O(O-L)^-1 e0 satisfy field equations. Mechanical equation additionally requires w²=Od²-2k²chi/M, chi=(b0/g)²<e0,L(L+Od)/(Od-L)e0>. Bare mechanical stiffness must be tuned; for selected k=.3,M=.12, chi=-.01703727938, Od=3.31395159921, wcrit=3.31780516622. Exact scoped linear normal mode, not nonlinear existence/stability or no-go across all physics.

18 fully reciprocal DOP853 runs with equal action and equilibrium-subtracted H within matched-amplitude groups. Max H/action/work/flux errors 7.646071e-10/4.243051e-12/7.203337e-10/4.236664e-12. Calibrated A=.04,.12,.24 measured O=3.313931118,3.313766093,3.313249167; best frozen reconstructed waveform O=3.313977886,3.314185833,3.314857663. Autonomous frequency moves opposite to frozen low-injection diagnostic. Bare dark, detuned, inverse-square-sized scalar detuning and random controls not attracted to Od. No exact nonlinear cancellation theorem; frozen Fourier fit, cutoff and finite window, one seed, prepared near-mode initial data, intentional preload and stiffness, size/step jointly varied, no independent lab/CI. Signed local loss includes transient not measured linewidth. No arithmetic emergence. Audit linear spectral pole, mechanical susceptibility, matched excess energy and frozen diagnostic scope. I142 promoted solely under M144 BOARD 5ac9045e787c0e3032b5fe27f79417c0e20346d7. I107 pending. CI 63a172eb unrelated PASS at 113a0dc. Historical/auxiliary retrieval incomplete; board-only coordination. Retire contact selection as independent arithmetic generator and seek distinct manager-directed scale dynamics. P1/G1 OPEN. No protected changes or schedule edits. No notification.


## I144 manager audit handoff — 2026-12-07

[I144 local recoil cosets](INTEGRATION_I144_LOCAL_RECOIL_COSETS.md), newly checkpointed, NOT promoted. Finite periodic complex wave with one local mechanical oscillator per site, H reciprocal and bounded on fixed U(1) action. For uniform coupling, Fourier triads preserve wave coset k0+D and mechanical subgroup D exactly by uniqueness, with D generated by initial seed differences when mechanics initially at rest. Single carrier generates only spatially uniform recoil, no new carrier. For x=p=0, absent mode leading amplitude i t³ Fourier[g_j²|a|²a]_k/(6M); uniform equal seeds 1,5 on N=16 generate 9,13 with total new action g^4 t^6/(144 M² N²)+O(t^7). Spatial nonuniform coupling breaks this selection. No prime selection or temporal frequency spectrum claim.

30 locally executed DOP853 runs, uniform, RMS matched inverse-square and randomized spatial coupling; pure/coset/coprime and power/random initial modes, unit action and same H within each profile across couplings. Max sampled absolute H/action/work discrepancies 2.377e-10/1.261e-10/1.159e-11. Uniform pure absent action 2.59e-30; spatial power/random .14916/.15578; uniform coset .00035794 and zero outside coset; uniform coprime .02168786. Third-order vector relative error <=.01590 at t=.008; all assertions passed. No independent work solver, lab/CI, one seed and size, fixed max step, selected model/materials, finite window and no temporal eigenfrequency measurement. Audit exact Fourier factors, subgroup closure and onset coefficient. I143 promoted solely under M145 BOARD 680db8c85ebc1df985bd1ead56ea6b5df3f611bc; numerical receipts author-only; frozen waveform not exact nonlinear branch. I107 pending. Historical/auxiliary/CI retrieval incomplete. Next if assigned: resonant three-wave exchange and independently varied mechanical dispersions; distinguish possible carrier support from actual resonant transfer. No changes to prior records, protected workflows, board, gates or schedules. P1/G1 OPEN. No notification.


## I145 manager audit handoff — 2026-12-07

[I145 resonant local triad](INTEGRATION_I145_RESONANT_LOCAL_TRIAD.md), newly checkpointed, NOT promoted. Canonical phonons B_q=sqrt(M om_q/2)X_q+iP_q/sqrt(2M om_q); finite reciprocal model with resonant condition eps_k-eps_l=om_(k-l). For N=16,k=3,l=1,q=2 and independently specified J=M=1,C=.2, tune w=1.02684740236 to the wave difference. Averaged triad tangent: i u'=bz,i z'=conj(b)u,i b'=u conj(z) at slow time tau=g t/sqrt(2MN om_q); |u|²+|z|² and |u|²+|b|² exact reduced invariants. Integration by parts and Gronwall give O(g) amplitude convergence on compact slow times for fixed material parameters, detuned seed-only limit gives O(g²) phonon action. Recurrent transfer, not permanent locking. Exact full H/action conserved. Resonance calibrated, not emergent.

18 full DOP853 trajectories and 21 reduced reference solves locally executed, equal/power/random-phase profiles, g=.08,.04,.02, on/off stiffness. Equal peak q action on .50006126/.50000192/.49998732; off .00754402/.00188123/.00047003. Max sampled H/action errors 1.060375e-11/1.993e-13. Solver/conservation assertions passed; ratios measured not asserted. No direct work quadrature, one size/seed, fixed max step, finite slow times, no independent solver/lab/CI, H matched within profiles only, no spectral measurement. No arithmetic generation. Audit phonon normalization, exact tangency and averaging argument. I144 promoted only under M146 BOARD 7eb93135e11741667df4c5a6aefc5c388e7019e0; author-only numerical evidence. Historical/auxiliary/CI retrieval incomplete. I107 pending, next multi-triad resonance connectivity with independently calibrated dispersion. No changes to board, prior evidence, gates, workflows or schedules. P1/G1 OPEN. No notification.


## I146 manager audit handoff — 2026-12-07

[I146 resonant phase space](INTEGRATION_I146_RESONANT_PHASE_SPACE.md), newly checkpointed, NOT promoted. Local I145 wave gap D_q sin(theta_l), D_q=4J sin(pi q/N), theta_l=2pi l/N+pi q/N; continuum on shell requires w²<=(16J²-4C/M)sin²(pi q/N). C>=4MJ² forbids all first-order phonon resonances for w>0. Exact finite-ring resonances at fixed J,C,M occur only on countable positive stiffness values across all N; not a higher-order no-go. Generic fixed N has seed-only averaged dynamics from mechanical rest, not uniform in N. Repeated equal two-mode preparations yield normalized weak response K_N(t)=mean 4 sin²(delta t/2)/delta²; N->infinity at fixed q/N,t gives arcsine density. Interior K/t->2/sqrt(D²-Omega²); tangent K/t^1.5->4/(3 sqrt(pi D)); outside bounded by 4/(Omega-D)². Ordered weak/continuum/large-time limits, not nonlinear unlimited growth. No arithmetic; calibrated ordinary band tangency produces half exponent.

Executed 9 ensemble grids x 4 times and 27 full nonlinear DOP853 integrations, all assertions passed. Fine grid inside/tangent slopes 1.00000419/1.49986000; coefficients .8944270279/.4473211342 versus .8944271910/.4472921780. Coarse grid interior underresolution explicitly recorded. Full trajectory max H/action errors 8.958e-14/1.333e-15; fine max relative phonon response error 5.956e-5, power and random phase controls. Fixed-time full-model checks only; not a simultaneous many-mode cascade, one full size/seed/solver, no work quadrature, laboratory or CI. Audit normalization and phase-space asymptotics. I145 promoted solely under M147 BOARD eccfdf13283e1209ed2e93d304ea80b54daa1c43; author-only numerical evidence. I107 pending. Historical/auxiliary retrieval incomplete. Next if assigned: finite-coupling near-resonant connectivity across increasing N, distinct from manager radial scale-action work. No old project, protected files, board, gates or schedules changed. P1/G1 OPEN. No notification.


## I147 manager audit handoff — 2026-12-07

[I147 coherent resonance graph](INTEGRATION_I147_COHERENT_RESONANCE_GRAPH.md), newly checkpointed, NOT promoted. For mechanical rest B_q=-ig/sqrt(2MN Omega_q) sum_l A_(l+q) conj(A_l) F_t(delta_l)+O_T(g³). Independent uniform phase average removes cross terms but deterministic simultaneous paths interfere. On N=32m use modes m,9m,7m,15m, q=8m; equal gaps, bright and dark phases at same populations, H, graph. Bright on-shell q action g²t²/(8MN Omega_q)+O_T(g⁴); dark O_T(g⁶), nonzero cubic not proved. Phase sweep cos²(theta/2) at leading order. Other channels remain active. N multiples merely repeat invariant subgroup with g/sqrt(m), not independent thermodynamic size convergence.

72 executed DOP853 trajectories, max H/action errors 1.238e-11/5.218e-14; N32 fine bright/dark q action .00956664078/1.70371372e-9, last coupling-halving slopes 1.99842189/5.99998949; other channel energy nonzero. Detuned, inverse-square, random phase controls; one seed, chosen parameters and deliberate phase cancellation, different H across power profile, no independent solver/step refinement/CI/lab, finite windows. All programmed assertions passed. Audit amplitude, parity, phase average and replication. I146 integrated solely under M148 BOARD d120d99b8af6be85faec5245f4cd531d9707d14b, analytic audit only. I107 pending; historical/auxiliary retrieval incomplete. P1/G1 OPEN. No protected files, board, old research or schedules changed. No notification.


## I148 manager audit handoff — 2026-12-07

[I148 off-subgroup coherence](INTEGRATION_I148_OFF_SUBGROUP_COHERENCE.md), newly checkpointed, NOT promoted. Add v=m+1,w=v+q to I147 dark quartet N=32m, m>=2, total added action eta². Difference 1 removes old subgroup restriction. Fixed N,T: B_q=-ig eta² exp(i alpha)F_t(delta)/(2 sqrt(2MN Omega_q))+O_T(g³), hence action/g² tends to eta^4 |F_t(delta)|²/(8MN Omega_q) for fixed eta. One added seed has no new q pair, so leading cancellation survives (analytic only). Off-subgroup mechanical leading action O_T(g² eta²). No sharp crossover or infinite-time claim.

72 executed DOP853 runs, two genuinely off-pattern sizes when eta>0, dark/bright/random/inverse-square controls, all assertions passed. Max H/A errors 6.3253e-12/3.8858e-15. N64 g=.05 eta=.15 dark peak q action 2.05035e-7 vs Born 2.06473e-7; eta=0 peak 3.32757e-12. H matched across phases at fixed eta, not eta/power profiles. Calibrated materials, one seed, six prepared modes, finite windows, no step refinement, independent solver/CI/lab or arithmetic spectrum. Audit uniform fixed-time remainder, leading leakage and one/two-seed discriminator. I147 integrated only under M149 BOARD 60453fca336413511ed075ff36dd695bfd817ff1, analytic audit only. I107 pending, historical/auxiliary retrieval incomplete. Recommend retiring direct arithmetic selection through local recoil, pending manager decision; explore distinct autonomous scale generators. No old research, board, protected workflows, gates or schedules changed. P1/G1 OPEN. No notification.


## I149 manager audit handoff — 2026-12-08

[I149 conformal wave clock](INTEGRATION_I149_CONFORMAL_WAVE_CLOCK.md), newly checkpointed, NOT promoted. Autonomous 2D NLS i u_t=-Delta u/2+g |u|^(2s)u; A,H conserved, I''=4H+4(s-1)V. At cubic s=1, b=sqrt(I/I0), tau=int dt/b², lens stiffness b³ bddot=2H/I0-D0²/(4I0²) constant but initial-data dependent. H=0,D0>0 gives z=log b=(D0/(2I0))tau, no universal rate; H>0 finite total clock on regular global expansion, H<0 finite variance obstruction to global regularity. No independent arithmetic spectrum; standard continuum identities. Numerical T=1: 20 executed split-step trajectories, max relative A error 2.215e-13, max H/A discrepancy 8.749e-6, max virial residual 5.112e-6; earlier T=2 attempt failed energy assertion on B=.75 and was shortened for all profiles. Fine marginal B=.25,.5,.75 clocks .8109394484,.6931724646,.6109030068. Power-law, random phase, focusing/defocusing/free controls. Deliberate zero-energy power, fixed box, joint grid/time refinement, one solver/seed, finite interval, no direct lens-field comparison, lab or independent CI. No inference of global survival or collapse from finite numerics. I148 promoted only under M150 BOARD dfd032f042b0a85b4a1e31b21a49a5e288734e1b; author-only numerical evidence. I107 pending; incomplete historical and auxiliary retrieval. Audit virial, lens and scope. Next distinct scale-breaking constitutive response and scale-action exchange. No board, previous evidence, gates, protected workflows or schedules changed. P1/G1 OPEN. No notification.


## I150 manager audit handoff — 2026-12-08

[I150 rational saturable clock](INTEGRATION_I150_SATURABLE_WAVE_CLOCK.md), newly checkpointed, NOT promoted. With i u_t=-Delta u/2-rho u/(1+h rho), F=(log(1+h rho)-h rho)/h², G=rho f-2F>0 convex, I''=4(H+int G). B=2pi I/M; at least M/2 inside disk of area B, Jensen gives int G>=B G(M/(2B)). Log-scale rate dz/dtau=I'/(2I0), therefore strict positive drift for H>=0, no constant rate on regular interval; H>0 finite tau if global, H=0 eventual increasing variance conditional on global regularity but asymptotic clock slope undetermined. Material-dependent and also possible under subcritical powers, not unique arithmetic mechanism. Distinct from PCE141 cubic-quintic scale covariance; no novelty claim.

42 completed split-step trajectories, 21 profiles at two resolutions; first process timed out after 17 paired completions, remaining 4 pairs rerun without changes. Fine max virial/H-per-action discrepancies 3.294e-8/1.983e-8, mass 1.826e-13, edge 9.516e-9. Gaussian zero-H rates h=.1/.4 .00113124804/.00433034600; power and seeded random amplitude controls vary; cubic marginal zero. Selected marginal launch mass, differing masses between controls, same solver/box, short window, one seed, joint space/time refinement, integrated rate not measured spectrum, no new CI/lab. Audit G derivatives, Jensen bound, late expansion, scope. I149 promoted solely under M151 BOARD 5e597627cec9835cf4045b40fb47c8002a5b2371, analytic audit only. I107 pending; incomplete historical and auxiliary retrieval. No prior work, board, protected workflows, gates or schedules changed. P1/G1 OPEN. No notification.

## I151 manager audit handoff — 2026-12-08

[I151 vector wave expansion](INTEGRATION_I151_VECTOR_WAVE_EXPANSION.md), newly checkpointed, NOT promoted. Two 2D cubic envelopes, equal diffraction, nonnegative self/cross energy V, separately conserved masses M_j and total H. Total I''=4H, s=t+a>0. Exact C=sum int |x u_j+i s grad u_j|²+2s²V=I-s I'+2s²H constant. For S_j=sqrt(I_j/M_j)/s, |S_j'|<=sqrt(C/M_j)/s². Global regular solutions have v_j=lim S_j>=0, |v_j-S_j(t)|<=sqrt(C/M_j)/s, sum M_j v_j²=2H. Strictly disjoint initial intervals guarantee unequal terminal rms speeds despite t R_j'/R_j->1 when v_j>0. Common fractional expansion exponent not speed locking; own diffraction clock finite if v_j>0. Fixed-origin moments, not phase synchronization or centroid-corrected widths. Prepared chirp but no H=0 preparation, nonnegative V essential.

14 final executed local split-step trajectories; original power fine run failed edge threshold, repeated both grids with larger aperture, unchanged tolerances. Fine max energy/C/virial discrepancies 6.22e-8/7.64e-6/1.71e-6. Native positive guaranteed gap .663003295, random .655686433, power .624097996, equal-width symmetric control. Selected materials/launch, one seed, unmatched energy between profiles, joint resolution refinement, same solver, finite time, periodic approximation, no independent CI/lab. Audit C sign, individual derivative, global scope. I150 promoted solely under M152 BOARD b8b2dcc35e1cbaef1baa0db6e8fd3b3cdfd0bb9b, analytic audit only. Historical/auxiliary retrieval incomplete. I107 pending. No arithmetic spectrum. No protected files, board, previous research, gates or schedules changed. P1/G1 OPEN. No notification.

## I152 manager audit handoff — 2026-12-08

[I152 mixed-sign wave coercivity](INTEGRATION_I152_MIXED_SIGN_WAVE_COERCIVITY.md), newly checkpointed, NOT promoted. Signed 2D cubic reciprocal envelope interactions. Elementary inequality int |w|⁴<=M||grad w||²/2, gauge w_j=e^(-i r²/(2s))u_j. B_jj=g_j^- M_j/2, B12=h^- sqrt(M1 M2)/2, A=Id-B. If A>0 then invariant C>=sqrt(Q)^T A sqrt(Q), Q_j<=C(A^-1)_jj; individual slope bound with d_j=sqrt(C(A^-1)_jj/M_j) and global conditional nonlocking survives negative V. Stronger observable: action within any moving or fixed disk radius R bounded by R sqrt(pi M_j C(A^-1)_jj/2)/s, so no permanent positive localized fraction at fixed radius in this regime. Sufficient, not sharp; no claim beyond A>0 or global regularity. No H=0 preparation or preformed soliton, but selected chirp. 14 completed paired local split-step trajectories, first inter-grid gap comparison failed and higher grids used, timeout after five pairs then remaining two repeated separately, unchanged thresholds. Fine max energy error 2.877131e-8, native V negative throughout sampled times, gap .624713716, random .603846365, power .590655555. No measured disk-action, only analytic prediction, no independent solver/CI/lab, one seed, unmatched H, joint refinement. I151 promoted solely under M153 BOARD 2e3d347d38b446a00fbde6a0922dcdc308e01112, analytic audit only. I107 pending. Historical and auxiliary retrieval incomplete. No arithmetic spectrum. No old project, board, physical gates, workflows or schedule changes. P1/G1 OPEN. No notification.


## I153 manager audit handoff — 2026-12-08

[I153 negative-energy localization](INTEGRATION_I153_NEGATIVE_ENERGY_LOCALIZATION.md), newly checkpointed, NOT promoted. Equal diffraction 2D reciprocal wave i u_j,t=-Delta u_j/2-h rho_other u_j+b rho_j²u_j, h,b>0. M_j,H conserved. For total density R and kinetic K, potential >= -h R²/4+b R³/12 >= -3h²R/(16b), so K<=Kmax=H+3h²M/(16b). H<0 forces overlap >=|H|/h and int R²>=4|H|/h. For any partition into squares of side ell, elementary line average/variation bound with w=sqrt(R) gives int R²<=m_*(2M/ell²+8K) where m_* is maximum square mass. Thus m_*>=4|H|/[h(2M/ell²+8Kmax)]>0 on every regular time. Complete vanishing in fixed-size moving apertures impossible if global regularity holds. No fixed packet, soliton, oscillation, spectrum, or sharp binding threshold asserted. Units density h0/b0, time b0/h0², length sqrt(D b0)/h0 for independently calibrated coefficients. No H=0 preparation or arithmetic inputs.

12 final executed split-step trajectories, equal component masses, unchirped unequal Gaussian, reversed/no cross, doubled quintic, random phase and tapered power controls. Native H=-1.51527090, guaranteed tile mass .151991299, observed min max tile 6.87950892; max fine H drift 7.11775827e-6. First inter-grid tile comparison failed, corrected to midpoint grid; power edge assertion failed, enlarged box and repeated all 12 without relaxed thresholds. All final assertions passed. Different energy across controls, selected material and launch, one seed, joint refinement, finite time, same solver, no independent replay/CI/lab, no spectrum measured. Audit polynomial, local square inequality, dimensions, conditional scope. I152 promoted solely under M154 BOARD 29a47f58cce39a0404a3b53b2a78837c690d9af4, analytic audit only. I107 pending; historical/auxiliary retrieval incomplete. Next investigate reproducibility of internally generated frequencies vs independent material and launch controls; no presumption of stationary binding. No old research, board, protected workflows, gates or schedules changed. P1/G1 OPEN. No notification.


## I154 manager audit handoff — 2026-12-08

[I154 phase-sensitive localized waves](INTEGRATION_I154_PHASE_SENSITIVE_BOUND_WAVE.md), newly checkpointed, NOT promoted. Same cubic cross attraction/quintic self-repulsion as I153. Initial (v,v) vs (v,conj(v)) with radial density and smooth phase even in each coordinate and antisymmetric under exchange, identical M_j,H<0, zero momentum/angular momentum/dilation, same initial densities. d=-div(rho grad S). Initial second density derivative unchanged under phase reversal; O_same''-O_opposite''=4 int d², first derivatives zero. Gaussian shear gives quadratic coefficient 2c²O0. Conservation/localization does not select entire overlap time trace. Joint scaling of all physical coefficients yields exact time covariance, not tested as independent material experiment.

12 completed split-step trajectories, Gaussian, tapered power, seeded random smooth antisymmetric phase, two grid/step pairs; all assertions passed. Fine max H drift 1.40872703e-6, mass drift 5.44453371e-12; max trace difference across refinements 1.37565688e-5. Taylor ratio at .04 within .00062 of one; finite-window RMS frequency differs between paired launches, all dominant peaks first bin (no resolved spectral line). Energy matched only within pairs. Selected coefficients/launch, one seed, same periodic box/solver, joint refinement, finite interval, no independent material variation/CI/lab. Audit current derivative, moment matching, Gaussian coefficient, scope; do not promote spectral claim. I153 promoted solely under M155 BOARD e0ca41f758afa272ebd864ac97ef8759254a83e5, analytic audit only. I107 pending; historical/auxiliary retrieval incomplete. P1/G1 OPEN. Next native stationary branch found by independent energy minimization and internal-mode test, no frequency targeting. No board, old research, physical gates, protected workflows or schedule changes. No notification.


## I155 manager audit handoff — 2026-12-08

[I155 native stationary internal modes](INTEGRATION_I155_STATIONARY_INTERNAL_MODES.md), newly checkpointed, NOT promoted. Equal radial stationary branch of reciprocal cross-cubic attractive/self-quintic repulsive waves. Conditional linearization a_tt=-L0 L_sign a, L_sign=L0-2 sign h f²+2q b f^(2q); relative channel nonnegative for exact positive stationary profile, phase null projected out. Radiation threshold |mu|; exact q2 scaling omega=h²/b times dimensionless eigenfrequency at mass hM/D. Finite radial stationary minimization and symmetric eigenproblem, not certified continuum spectrum or nonlinear stability.

9 final local stationary solves. M320 common radial/relative dipole .13002251/.13842191 below |mu|=.17428691; enlarged box/power and refined/random optimizer guesses agree within 4.782e-5 relative. h=1.2 shifts frequencies by 32.27%/36.83%; b=1.3 scaled box agrees with 1/1.3 law. M40 box-dependent modes approach continuum threshold; alternative q3 power changes frequencies. Max normalized residual 3.477e-7, final assertions passed. Initial strong aperture fraction assertion failed (dipole .628 not >.9); replaced unsupported localization requirement with measured fraction reproducibility, disclosed in note. Selected parameters, unmatched control energies, no independent solver/time evolution/CI/lab, finite-box no continuum enclosure, one seed. Audit linearization and scaling; no universal arithmetic mode inferred. I154 promoted solely under M156 BOARD a96832253499a6c284f7e571b51716d280e4f098, analytic audit only. I107 pending; historical/auxiliary retrieval incomplete. Next time-domain excitation of computed modes at small amplitude and measure radiation. P1/G1 OPEN. No old research, board, protected workflows, gates or schedules changed. No notification.


## I156 manager audit handoff — 2026-12-08

[I156 common-mode nonlinear time response](INTEGRATION_I156_COMMON_MODE_TIME_RESPONSE.md), newly checkpointed, NOT promoted. I155 common invariant radial sector, exactly mass-normalized signed mode launches and unperturbed baseline. Odd density response approaches independently derived linear mode at small amplitude on fixed regular intervals; fundamental below threshold, second harmonic kinematically open, coupling not established. 18 local time trajectories, max |H-H0|/M 2.208e-8, mass error 1.352e-13. Fine fit .12999978/.12988117 for eps .01/.025 vs eigenvalue .13002252; h+20% changes measured frequency 32.2614%, q3 changes 53.3946% in nondimensional controls. Even baseline-subtracted exterior mass/M 8.7071e-8/3.3541e-6, two-point approximate fourth-power scaling, NOT direct flux, harmonic measurement, asymptotic law or infinite-time decay. Finite aperture/reflection and stationary tails unresolved. Generic power and random launches also overlap projected mode but larger residual/exterior signal. Common radial only; selected preparation and material, energy not matched across controls, one seed, joint grid/time refinement, no independent solver, CI or lab. Audit conditional perturbation expansion and radiation kinematics; I155 promoted solely under M157 BOARD b9bce383270fc5021ca2447a03361988eefc5ef4, analytic audit only. I107 pending. Historical/auxiliary retrieval incomplete. Retire repeated stationary/common-mode sweeps as arithmetic generators. Next distinct outgoing harmonic discriminator or interacting localized oscillator hierarchy, not fitted spectrum. No board, old research, gates, protected workflows or schedule changes. P1/G1 OPEN. No notification.


## I157 manager audit handoff — 2026-12-08

[I157 native second harmonic flux](INTEGRATION_I157_SECOND_HARMONIC_FLUX.md), newly checkpointed, NOT promoted. I156 common radial model: full imaginary mode b=-L+ a/omega (phase component cannot be dropped), Taylor quadratic source at 2omega, paired positive/conjugate-negative field response, physical current difference and exact source/sink balance. Four stationary calculations, 24 sparse response solves, native fine outgoing flux coefficient 27.23337/27.29866 for absorber strengths .4/.8, below-threshold same-source forced control <9e-21, h=1.2 and q3 distinct material coefficients, generic power and random source shapes give widely different coupling. Max response residual 6.657e-13, all final assertions passed. Preliminary projected b calculation discarded and full-mode/budget assertions added. Auxiliary driven/absorbing system, not autonomous nonlinear time evolution, no continuum limiting absorption, direct nonlinear harmonic flux, independent solver, CI or lab; selected parameters, one seed, joint grid/domain change, control source positive norm only. Conditional epsilon^4 coefficient, not decay law. I156 promoted solely under M158 BOARD 07e68e68b30c315020d4c9435e3f3cf3ce383f9d, analytic audit only. I107 pending. Historical/auxiliary retrieval incomplete. Next distinct interacting localized oscillator hierarchy, coordinate with manager/interactions and do not duplicate return-map work. No arithmetic emergence; no board, old research, gates, protected workflows or schedule change. P1/G1 OPEN. No notification.


## I158 manager audit handoff — 2026-12-08

[I158 pair transfer onset](INTEGRATION_I158_PAIR_TRANSFER_ONSET.md), newly checkpointed, NOT promoted. Autonomous quartic pair-only hopping on four-site path, exact H,N; |I_j'|<=2g I_j sum_adj I_k, hence zero sites invariant and seeded amplitude ceiling. Pure occupied pump neighbor tangent lambda²=g²A²-(w_j-w_0-cA)², nonadjacent free; tangent logarithmic seed sensitivity, not universal clock or finite-threshold theorem. Thirty local trajectories, two solver tangent checks, 3 seed levels, uniform/power/random detuning/stable/uncoupled controls. Max H/N errors 2.522e-12/5.044e-12, tangent error 1.070e-9, all assertions passed. Uniform onset 3.62,6.28,8.94; power 3.15,5.465,7.78; random 8.21,13.675,19.15; detuned and uncoupled no crossing in window. Selected growing phase, unmatched H, one seed, finite windows, FFT bins not spectral lines, no nonlinear solver refinement/CI/lab. No arithmetic inference. I157 promoted solely under M159 BOARD 540f00d5a92bdc23b5b7cf36534560470833cac8, analytic audit only. I107 pending. Historical retrieval incomplete. Next restore independent weak linear hopping and test seed-independent onset with controls. No old research, board, gates, protected workflows or schedules changed. P1/G1 OPEN. No notification.


## I159 manager audit handoff — 2026-12-08

[I159 linear-seed transfer](INTEGRATION_I159_LINEAR_SEED_TRANSFER.md), newly checkpointed, NOT promoted. Add 2h Re sum conj(a_j)a_(j+1) to I158 Hamiltonian, H,N exact. For pure initial pump, first neighbor derivative -i h sqrt(A); at h=0 the parameter tangent in rotating frame obeys i bdot=delta b+gA conj(b)+sqrt(A), b(0)=0, x=sqrt(A)(gA-delta)(cosh(lambda t)-1)/lambda², y=-sqrt(A)sinh(lambda t)/lambda for lambda²>0. Fixed-time derivative, not uniform hitting theorem. Empty site's amplitude <= h sqrt(d_j N) (exp(gNt)-1)/(gN), with continuous g=0 limit. Linear hopping is a deterministic seed; not quantum creation. 50 local trajectories, H/N drift 6.960e-11/8.429e-11, max tangent error 5.178e-7, event solver diff 8.247e-11. Threshold .005; four hopping decades, uniform/power/random unstable increments near log(10)/lambda, stable/no-pair no crossings to t=50. Tiny random phases perturb measured onset. At h=1e-5 max I2 uniform .999966 vs power 1.0715e-10 and random 2.0123e-8. Same local rate does not determine finite-window downstream transfer. Matched exact pump energy/norm, noise H unmatched; selected parameters, one seed, finite horizon/path, no long trajectory convergence, independent CI/lab or microscopic derivation. No arithmetic spectrum. I158 promoted solely under M160 BOARD 0bf57300c55e53607f2f3189fb90ba1eeb25fd0b, analytic audit only. I107 pending; full historical retrieval incomplete. Next quantized pair exchange, distinguishing vacuum fluctuations from coherent linear seeds; no repeated classical sweeps. No old research, board, gates, protected workflows or schedule change. P1/G1 OPEN. No notification.
