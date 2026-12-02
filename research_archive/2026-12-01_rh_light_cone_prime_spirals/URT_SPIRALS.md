# URT spiral structure — 2026-12-01, first redirected cycle
Status: exact analytic results U1–U3, independent audit pending. No RH proof, numerical simulation, or physical law claimed. Scope: independent RH project only. Read root AGENTS.md (blob 8db0201da965541e0487d6dd1271e010bdaa0972), docs/CONTINUITY_PROTOCOL.md, manager BOARD.md (blob c3a5883fe802b5178b4b022c49185b0b08c1f13a), peer SPIRAL_INTERACTIONS.md (S1–S4). Owned URT_SPIRALS.md and local AGENTS.md returned 404 at preflight. Recovered conversation summaries from 23 Nov–1 Dec: original q=(pi/e) exp(2pi i/phi^2); reported earlier finite coupled/uncoupled and frequency controls did not establish special zeta resonance; raw numerical receipts not recovered, not relied on. The reported earlier first-spiral mismatch does not establish a hierarchy. No older research or gates changed. The new user directive supersedes translation and Cathedral queue selection. No claim of literature novelty.

## U1. Arithmetic cone rigidity: the Fibonacci boost is not an internal symmetry
Let finite P contain at least two primes and define v_p=(log p, log p e_p) in R^(1+|P|), B((T,X),(S,Y))=TS-X·Y. The arithmetic monoid is M_P={sum a_p v_p : a_p nonnegative integers}, containing 0. On its real span, T=sum X_p. The additive atoms of M_P are exactly v_p. A linear bijective Lorentz map L with L(M_P)=M_P therefore permutes the atoms, L v_p=v_{pi(p)}. For p!=q, B(v_p,v_q)=log p log q. If |P|>=3, write r_p=log pi(p)/log p >0; B-invariance implies r_p r_q=1 for every distinct p,q, so three indices force every r_p=1. Then pi(p)=p, L is the identity on span(M_P). For |P|=2 the swap of the two atoms is possible on the span, but is only a finite involution, not a nontrivial dilation group. This classification concerns action on the arithmetic span, not the entire ambient Minkowski space.

Even without the atom/permutation assumption, a standard coordinate boost along a chosen prime p with rapidity eta sends a transverse prime ray v_q (q!=p) to (cosh(eta) log q, X_p'=sinh(eta) log q, X_q'=log q). Hence T'-sum X'=(exp(-eta)-1)log q, nonzero for eta!=0. It leaves even the real arithmetic hyperplane, so cannot preserve M_P. The same proof works for any finite prime set containing p and q; infinite finite-support arithmetic follows by restriction. In particular A=[[1,1],[1,0]] has A^2 eigenvalues phi^2,phi^-2, matching null-coordinate factors of a 1+1 boost with eta=2 log phi, but this is only a linear-algebra analogy. Non-golden control eta=log 2 fails identically. No physical boost law inferred.

Separate frequency-scale check: for algebraic irrational a>0, p^a is transcendental by Gelfond-Schneider, so neither a=phi^2 nor a=sqrt(2) can send even one log p to log n for an integer n>=2. For rational a=r/s>0 in lowest terms, p^(r/s) is an integer iff s=1 (unique factorization); integer a>1 maps a prime to a proper prime power, not a prime, and has no arithmetic inverse. Thus the golden boost is not an exact relabeling of prime logarithms. We make no assertion about transcendental scale a=pi/e here.

## U2. Exact mixed nonlinear moments of the normalized URT spiral and prime phases
This gives an arithmetic interaction result for a precise comparison model, not a dynamical backreaction model. Let P={p_1,...,p_d} finite, sigma>0 fixed, sample integer spectral parameter t=k>=0 (not the integer n whose log is arithmetic time). Define normalized URT phase U_k=q^k/|q|^k=exp(2pi i alpha k), alpha=1/phi^2. Prime phases V_{p,k}=exp(-ik log p); prime-power phases are V_{p,k}^j with amplitude p^(-j sigma). For comparison replace alpha by ANY real algebraic irrational number, e.g. sqrt(2)-1; the same theorem holds.

For integers b,m_p and R=prod p^(m_p) in positive rationals, the mixed character is exp(ik theta), theta=2pi b alpha-log R. A resonance theta=2pi l would imply R=exp(2pi (b alpha-l)). If c=b alpha-l is nonzero algebraic real, exp(2pi c) is a value of (-1)^(-2ic) with log(-1)=i pi. Its base is algebraic and its exponent algebraic nonrational (nonzero imaginary), so Gelfond-Schneider makes the value transcendental, contradiction. Thus c=0, R=1, so m_p=0 by unique factorization, and b=l=0 by irrationality of alpha. The zero character is the sole resonance.

Exactly, for any N>=1, the mixed moment (1/N) sum_{k=0}^{N-1} U_k^b prod V_{p,k}^{m_p} equals 1 if theta in 2pi Z and (1-exp(i N theta))/(N(1-exp(i theta))) otherwise. All nonconstant characters tend to zero for fixed finite P and fixed exponents. By uniform approximation of continuous torus functions by trigonometric polynomials (Stone-Weierstrass), the vector (U_k,V_{p1,k},...,V_{pd,k}) is jointly Haar equidistributed. Consequently time averages of ANY continuous memoryless nonlinear function of these normalized phases and fixed amplitudes agree with its torus integral. In particular for continuous f and g,
lim_N N^-1 sum f(U_k)g((V_{p,k})_p)=(integral f dm_1)(integral g dm_d).
This is exact factorization of the long-time phase statistics, not assumed random phase. It does not say nonlinear observables are zero; their constant Fourier coefficient can be nonzero. It does exclude persistent nonzero mixed Fourier characters generated solely by superposition of the prescribed rotations. The non-golden algebraic-irrational control gives exactly the same result. Rational alpha=a/b in lowest terms is different: U_k^b=1 identically (periodic control). The radial step pi/e cancels under normalization; the unnormalized URT trajectory grows exponentially, and no bounded-time-average claim about it is made. Continuous time or different sampling intervals, an endogenous interaction law changing phases, and zero frequencies are separate problems.

## U3. Actual prime Euler factors and the nonuniformity obstruction
For P fixed and sigma>0 let E_P(k)=prod_{p in P}(1-p^(-sigma)V_{p,k})^(-1). This is continuous on the torus (no denominators vanish). U2 and elementary geometric-series integration give, for every integer b,
lim_N (1/N) sum_{k=0}^{N-1} U_k^b |E_P(k)|^2
= 1_{b=0} prod_{p in P} (1-p^(-2sigma))^(-1).
Indeed for each factor the absolutely convergent double geometric expansion integrates to sum_{j>=0}p^(-2j sigma). This is a fixed-cutoff nonlinear interaction identity, with exactly zero golden harmonic component for b!=0 and the usual unsigned Euler-product threshold. As P grows to all primes the right side for b=0 is finite for 2sigma>1 and diverges for 2sigma<=1 (Euler product and harmonic series at 1, monotonicity below). The order of limits is essential; this is not the analytic continuation of zeta on the critical strip. No RH conclusion.

More precisely the absolute value of a nontrivial character average is bounded by min(1,1/(N|sin(theta/2)|)). There is no uniform decay over all characters even with P={2,3}: log 2/log 3 irrational by factorization, so the pigeonhole principle/Dirichlet approximation gives nonzero integer pairs (m_2,m_3) with 0<|m_2 log 2+m_3 log 3| arbitrarily small. Set b=0. For any fixed N>=2 choose this <1/(10N); each phase k theta then lies in (-0.1,0.1), giving real part of the average >cos(0.1). In fact its supremum over nontrivial pairs is 1. For N=1 all averages are 1. Thus termwise fixed-character cancellation cannot be upgraded to uniform cancellation across arbitrarily high prime powers by equidistribution alone. Weighted estimates may still succeed; the proof does not exclude them. This is the obstacle to importing the finite-cutoff result into G1. Peer S1–S3 treats continuous time windows and signed prime counts; U2/U3 instead treats discrete mixed URT rotations and multiplicative Euler-product moments. Peer S4 handles main-term cancellation by dilations; U1 instead tests preservation of the underlying arithmetic cone and frequencies.

External theorem used: Gelfond–Schneider (complex form, any power value), statement https://en.wikipedia.org/wiki/Gelfond%E2%80%93Schneider_theorem ; recent formalization reference Karatarakis and Wiedijk, arXiv:2603.24823 (https://arxiv.org/abs/2603.24823). No RH-specific outside result used. Remaining proofs elementary and included; no Lean or CI run claimed.

## RESUME HERE
U1 rejects the naive global Lorentz boost and golden rescaling as arithmetic symmetries. U2/U3 give exact finite-cutoff phase averaging but no rate uniform in high characters. Single next question: derive a weighted finite-N mixed Euler-product bound retaining the actual denominators |sin((2pi b alpha-log R)/2)| and the multiplicative coefficients, and determine whether any nontrivial cutoff/time regime at sigma=1/2 survives. Compare a non-golden irrational angle under the same assumptions. Keep a genuinely evolving phase coupling separate from the prescribed-rotation model; no appeal to URT as a theorem premise. Send only audited results to integration. No peer files or protected workflows modified.


## Cycle 2 — 2026-12-01: weighted discrete phase cancellation with a growing prime cutoff (U4)

Status: analytic derivation, independently checkable below; independent audit pending. No numerical or CI execution, no RH proof, no claim of literature novelty. Preflight read root AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, current BOARD.md 809fdef2bc5a986ea7bffa681c156f68173a9b8a (M2 handoff), prior owned report e9b238bf01d394a4e2bc670b0fe2f655333ecb59, ARITHMETIC_SPECTRUM.md d35fcc2b56abcd48960d7e37536bce26382a6426 and SPIRAL_INTERACTIONS.md 9d03488b621bdc0cf6fc84fcbd94f5e4dda44e71. Peer continuous windows and centered prime counts are distinct from this discrete Euler product; no peer results assumed. Prior full historical experiment receipts still not recovered. Old project, peer files and protected workflows unchanged.

### U4a. Exact denominator grouping and weights

Let P_y={primes <=y}, S_y={positive integers with all prime factors in P_y}, and sigma=1/2. At integer spectral samples k let F_y(k)=prod_(p<=y)(1-p^(-1/2) exp(-ik log p))^(-1), D_y=prod_(p<=y)(1-1/p)^(-1). Let alpha be a fixed real algebraic irrational (golden 1/phi² or nongolden sqrt(2)-1), b a fixed integer, and U_k=exp(2pi i alpha k). Define A_N(theta)=N^(-1) sum_(k=0)^(N-1) exp(ik theta). For finite y the Euler and double Euler expansions are absolutely convergent. Writing m=dr,n=ds, gcd(r,s)=1, gives the exact cancellation of the common factor d:
 
Q_b(N,y):= (1/(N D_y)) sum_(k=0)^(N-1) U_k^b |F_y(k)|²
 = sum_(r,s in S_y, gcd(r,s)=1) (rs)^(-1/2) A_N(2pi b alpha-log(r/s)). (U4a)

The diagonal r=s=1 supplies exactly 1 for b=0. Otherwise all characters are nonresonant by U2. In detail, a resonance requires r/s=exp(2pi(b alpha-l)), l integer. For nonzero algebraic c=b alpha-l, exp(2pi c) is a value of (-1)^(-2ic), transcendental by Gelfond-Schneider (complex exponent theorem, any power value); for c=0 the only possibility for irrational alpha is b=l=0 and r=s=1. Thus rational coincidences are excluded, but quantitative irrationality bounds are NOT assumed. Source for theorem: https://en.wikipedia.org/wiki/Gelfond%E2%80%93Schneider_theorem (complex form explicitly stated; theorem also formalized by Karatarakis and Wiedijk, https://arxiv.org/abs/2603.24823). 

### U4b. Uniform control of all but the closest alias in each cell

Take integer M>=2, truncate r,s<=M and remove the exact diagonal if b=0. The omitted absolute weight (using |A_N|<=1 and dropping gcd) is at most
2 M^(-delta) prod_(p<=y)(1-p^(-(1/2-delta)))^(-2)
for every fixed 0<delta<1/2. Indeed 1_(r>M)<= (r/M)^delta, and the unshifted product is at most the shifted product. For a=1/2-delta, -log(1-p^-a)<=C_a p^-a for p>=2; comparison with all integers gives a bound 2 M^(-delta) exp(C_delta y^(1/2+delta)). 

Partition log(r/s) into cells of width 2pi centered at c_l=2pi(b alpha-l), l integer, assigning shared endpoints once. Let d=|log(r/s)-c_l|<=pi. The exact geometric sum satisfies |A_N|<=min(1,pi/(N d)) for d>0, since sin(d/2)>=d/pi; at d=0 use 1. Distinct reduced fractions r/s,r'/s' with r,s,r',s'<=M have logarithms separated by at least M^-2: |log(rs')-log(r's)|>=|rs'-r's|/max(rs',r's)>=1/M². Order the distances in a cell as d_1<=...<=d_K. Spacing implies j<=1+2d_j M², so d_j>=(j-1)/(2M²) for j>=2. Also K<=M². For every fraction in the cell its weight is at most
w_l=exp(pi/2) exp(-|c_l|/2),
since rs>=max(r/s,s/r). The sum of these envelopes over l is finite. Hence the absolute contribution from all but the nearest fraction in each cell is bounded by
(2pi M²/N)(1+2 log M) sum_l w_l. (U4b)
This includes arbitrarily high Fourier degrees through the separate smooth-integer tail bound above. No statistical phase approximation and no quantitative transcendence estimate were used.

### U4c. The nearest aliases vanish under their actual arithmetic weights

Define
B_b(N)=sum_l sup { (rs)^(-1/2) min(1,pi/(N |log(r/s)-c_l|)) : r,s positive coprime integers, |log(r/s)-c_l|<=pi, (b,r,s)!=(0,1,1) },
with empty sup=0. Here the supremum is over ALL rationals, not just smooth ones. By U2 every allowed denominator is nonzero. For fixed l, split max(r,s)>L (weight <=L^-1/2) from max(r,s)<=L (a finite set of nonzero distances, whose contributions all tend to zero as N increases). First take N->infinity and then L->infinity, proving the cell supremum tends to zero. The cell supremum is bounded by w_l, which is summable; dominated convergence for series proves B_b(N)->0. A finite bound can also be made by restricting to |l|<=J, using the finite minimum nonzero distance for r,s<=L there and bounding the outer cells by sum_(|l|>J) w_l; no ineffective exact-alias assumption is made. In particular an arbitrarily good rational approximation to a resonant center cannot have both small height and a nonvanishing weighted contribution.

Combining all three pieces gives, for every finite y, N>=2, M>=2,
|Q_b(N,y)-1_(b=0)| <= 2 M^(-delta) exp(C_delta y^(1/2+delta))
 + (2pi M²/N)(1+2 log M) sum_l w_l + B_b(N). (U4c)
For any fixed 0<A<2 take y=y(N)<= (log N)^A, M=floor(N^(1/4)) (N sufficiently large) and choose fixed 0<delta<1/2 with A(1/2+delta)<1. Then all three terms tend to zero. Therefore, at the critical amplitude sigma=1/2, for every fixed harmonic b and every such growing prime cutoff,
lim_(N->infinity) (1/(N D_y)) sum_(k=0)^(N-1) exp(2pi i b alpha k)|F_y(k)|² = 1_(b=0). (U4)

This is stronger than U3's fixed-P result: the prime set can grow simultaneously with the observation window (e.g. y=(log N)^(3/2), delta=1/8). Even though D_y diverges as y->infinity, the positive sampled intensity has the stated relative diagonal law; its normalized mixed golden harmonics vanish. It is not an absolute bound on a mixed sum before dividing by D_y and not an estimate of analytically continued zeta. It gives no effective universal rate for B_b beyond the finite-minimum envelope above. The same proof works for the nongolden algebraic irrational control sqrt(2)-1, or any fixed real algebraic irrational. For rational alpha and b with b alpha integer the mixed character is identically one and Q_b=Q_0, with limit 1 rather than 0 for such nonzero b. Thus periodic versus irrational behavior is real, but golden specificity is not established. URT radial growth pi/e cancels under normalized phases as in U2; no physical coupling is claimed.

Failed/retired shortcut for this model: a lower bound on nonzero |log(r/s)| does not bound |2pi b alpha-log(r/s)-2pi l|; integer sampling introduces aliases even for b=0. U4 avoids assuming such a bound by rational spacing inside cells and the decaying weight of the one potentially unresolved alias. The result is an analytic proof, not a numerical test. No claim that the bound reaches the cutoff scale needed to approximate zeta or the signed echo. G1 remains unpaid.

## RESUME HERE (supersedes first cycle resume)
Weighted mixed discrete Euler intensity now has a simultaneous growing-cutoff theorem U4, using actual reduced rational denominators, with the same result for nongolden irrational controls. Single next action: determine whether the exceptional alias term B_b(N) can be effectively bounded using the arithmetic coefficients of the *signed* prime-forcing/echo interface I1, rather than increasing the positive Euler-product cutoff for its own sake. Keep the sign structure and the actual kernel; if a transfer fails, give the precise reason. Integration must audit before use; no old or peer file changes.


## Cycle 3 — 2026-12-01: exact URT geometric phase-filter obstruction on the signed echo (U5)

Status: analytical falsification of a specified navigation/filter mechanism; independent audit pending. No RH proof or numerical/CI receipt claimed. Root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager M3 BOARD c55a1461494105c544e0d5850dfa3a6c0ef0eae2, prior U4 31a95a27e8695343e926e60cdd56345ac1beba62, C2 25fb19da05c2f663ab73dde13131d3d24ea7bcf9, S8–S10 8fcffb3976ce3136505401cd759c97c932b81, I1/I2 586eeadae509eb834f3b5cdd0c851b4d07623205 and Z1/Z2 329db348c1c9ae87e37e0dddceccbb7f9eaa6d62 inspected. M3's handoff supersedes U4's cutoff work: test actual signed averaged receiver, no more positive Euler intensity expansion. Prior recovered conversation summaries are in cycles 1–2; original raw experiment receipts not recovered. All old work and peer files unchanged.

### U5a. Exact geometric spiral filter cannot remove any shifted zeta resonance

Use the actual real signed echo h(T)=sum_(n<=exp T) totient(n)/n K(T-log n), extended by zero for T<0. Use audited Z1/Z2: h belongs to L²(R) and its Laplace transform H(s)=xi(s)/[(s+1)xi(s+1)] in Re s>0 (initial identity Re s>1). Each nontrivial zero rho gives a genuine pole at s0=rho-1 in -1<Re s0<0, of the same multiplicity. These facts do not assume RH.

Take R=pi/e>1, delta=log R, theta=2pi/phi², and z=R^a exp(i theta), where a=0 tests the normalized phase and a=1 the original radial growth. For each fixed integer m>=2 define the future geometric phase filter
    F_m(T)=sum_(j=0)^(m-1) z^j h(T+j delta).
This is a proposed linear superposition of the actual signed arithmetic receivers at URT-related radii exp(T) R^j. It is not an axiom connecting URT to zeta, and a shifted echo uses its actual activation cutoff, not a frozen prime set. Compare arbitrary real theta (in particular sqrt(2)-1 times 2pi and zero); no randomness. The direction of rotation is immaterial.

For Re s>0 its one-sided Laplace transform is exactly
    L_+ F_m(s)=P_m(z exp(delta s)) H(s)-B_m(s),
    P_m(w)=sum_(j=0)^(m-1) w^j,
    B_m(s)=sum_(j=0)^(m-1) z^j exp(j delta s) int_0^(j delta) exp(-su) h(u) du.
Every B_m term is entire (compact integration of a continuous function). This boundary term cannot cancel a pole. The only roots of P_m are nonidentity mth roots of unity. Thus its zero set after composition has real part -a. For a=0 or 1 this is outside the open strip of shifted nontrivial zeros. At s0=rho-1, put r=|z exp(delta s0)|=R^(a+Re rho-1). Then
    |P_m(z exp(delta s0))| >= |1-r^m|/(1+r)>0.
If H has leading Laurent coefficient c_(rho) at a pole of any multiplicity, the filtered leading coefficient is P_m(z exp(delta s0)) c_(rho). Every genuine shifted zeta pole therefore survives with unchanged order. The lower bound is independent of theta, including golden, nongolden irrational and rational controls. No finite averaging of this geometric form can annihilate any of those resonances; this is about the signed receiver, not positive Euler-product intensity. It does not rule out general arithmetic-dependent nonlinear interactions or arbitrary nongeometric coefficient choices.

### U5b. Quantitative inversion on the real late-time receiver, with no zero-location assumption

Let U f(T)=z f(T+delta), so (I-U)F_m=(I-U^m)h exactly in L²(R). Write N_f(x)=||f||_(L²([x,infty))). If N_h(T)<=C exp(-beta T) for T>=0 then N_F(T)<= C exp(-beta T) sum_(j=0)^(m-1)|z|^j exp(-beta j delta). The reverse bound follows directly on the actual time-domain signal, not from a claim that meromorphic continuation alone bounds tails.

Suppose N_F(T)<=C exp(-beta T) for T>=0 with 0<beta<1. Since F_m belongs to L²(R), increase C to cover its whole norm; then this bound holds for all real T (for T<0 its right side is >=C).

* Normalized phase a=0: iterate h=(I-U)F_m+U^m h. The remainder U^(Lm)h tends to zero in L²([T,infty)) as L->infty, by h in L² and the future shifts. The series for the other terms converges by Minkowski with the assumed bound. Consequently
    N_h(T) <= C exp(-beta T) (1+exp(-beta delta))/(1-exp(-beta m delta)).
  This direction actually holds for all beta>0.
* Original growth a=1: iterate h=U^(-m)h-U^(-m)(I-U)F_m. This is legitimate on the full real line with h zero on negative times; F_m may be nonzero on [-(m-1)delta,0), and is zero earlier. The remainder U^(-Lm)h has global L² norm R^(-Lm)||h||_2 ->0. The coefficient of each past-shift block is summable after weighting by exp(beta T) because |z|=R and beta<1. Explicitly
    N_h(T) <= C exp(-beta T) [1+R exp(-beta delta)] / [R^(m(1-beta))-1].
  This is obtained by summing for l>=1 the norm of U^(-lm)(I-U)F_m, bounded by C exp(-beta T) R^(-lm(1-beta))[1+R^(1-beta)].

Hence a proof of the critical-scale tail upper bound for the URT-filtered signal would already have to pay the original coherent level. In particular beta=(1-epsilon)/2 for 0<epsilon<1 is within both inversion regimes. This is a bounded quantitative inverse of a particular candidate search transformation, not proposed as a new proof route or an extra RH criterion. It establishes precisely why geometric phase cancellation alone does not pay G1.

### U5c. Apply to the actual signed mesoscopically resolved forcing (S9), preserving the paid error

Conditional only on acceptance of peer S9's analytical approximation, no RH assumption: for t>=4 let m_t denote its explicit adaptive signed density (distinct from the integer filter length m), and g_t(v)=(h*m_t)(v)/v on [t,2t]. S9 gives ||h-g_t||_(L²([t,2t])) <= C exp(-t/2) with uniform C. At base window [T,2T], define
    G_(m,T)(v)=sum_(j=0)^(m-1) z^j g_(T+j delta)(v+j delta).
Each shifted evaluation interval [T+j delta,2T+j delta] is contained in its respective S9 window. The actual signed forcing and continuum remain together inside each convolution. No averaging of their absolute values is substituted. Minkowski now gives
    ||F_m-G_(m,T)||_(L²([T,2T])) <= C exp(-T/2) sum_(j=0)^(m-1) R^((a-1/2)j).
For fixed m this is already the paid critical-scale error. If one could prove the unpaid bound ||G_(m,T)||²=O_epsilon(exp(-(1-epsilon)T)) for all sufficiently large T and a fixed m, dyadic summation would give that bound on N_F(T)², and U5b transfers it to the full h. But the coherent resonances cannot be removed by the geometric phase filter: U5a identifies them exactly, and U5b controls the inverse without assuming RH. Thus the useful part of S9 (signed adaptive smoothing) survives this comparison, while URT rotation supplies no shortcut at the remaining level step. S9 is not promoted before independent audit. Neither the radial growth pi/e nor the golden angle is selected by this obstruction: the same proofs hold with any R>1 and any theta. No fit, physical scattering law or novelty claim.

## RESUME HERE — cycle 3
U5 rules out a specific mechanism: finite geometric URT superposition, normalized or with original radial growth, cannot suppress any shifted zeta pole and cannot improve the exponential tail order. No arbitrary nonlinear URT heuristic has been ruled out. Do not repeat this geometric filter or U4's positive intensity cutoff. Next single action: investigate an arithmetic-dependent, nongeometric weighting of the actual S9 signed shell receiver, retaining the numerator-pole cancellation in I1, and seek a concrete late-window estimate for a selected cross-shell pair or a precise obstruction. Coordinate with SPIRAL_INTERACTIONS owner (who owns unweighted cross-shell Gram) and do not change peer files. G1 remains OPEN; no external physical claim, old project edit, workflow change or schedule change.


## Cycle 4 — 2026-12-01: a signed prime/double-prime block survives the actual M4 coherent receiver (U6)

Status: analytic result and scoped obstruction, independent audit pending. No numerical or CI execution asserted. Preflight read root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, current manager M4 BOARD 21330a0797eaa60a80e82b2f2c7fee6f99485819, prior owned report c5e98fbccb9cef2c1df10f8a3f476c6e831da81b, arithmetic A6 64794fac39ec1462a057574ee3236548d1cb1aa2, cone C3 fb05b4e2bf1a708e63acf1ed274fb46477503c39, integration I3 666ed1e1453b24e1657a754eb7521577ca451833, and S9 8fcffb3976ce3136505401cd759c97c972932b81. M4 handoff supersedes the prior S9 task. Earlier raw spiral experiment receipts remain unrecovered; no historical numerical result assumed. A6c is a general logarithmic upper bound on a macroscopic wave band, not an estimate for the signed *joint* block below. No peer or prior-project edits.

### U6a. Arithmetic selection by complete large-prime families, not geometric frequency selection

Use the actual audited C3/M2 circular receiver
 f(y)=h(log y)=sum_(d<=y) mu(d)/d S(y/d),
 S(x)=sum_(1<=m<=x) k(m/x),
 k(t)=4t arccos(t)-2 sqrt(1-t²), 0<=t<=1,
and S(x)=0 for 0<x<1. Note k(1)=0, so S is continuous at activation thresholds. This is the original finite signed expression, including the zero term when expanded into Bessel waves. Use M4's nonnegative smoothing probability density w(u) on [0,log 2]; in the argument below any probability measure on that interval, including the original delta window, would work. Set N=floor(2Y), and freeze ALL terms d<=N, using the S=0 convention.

For primes p in the fixed macroscopic interval (19Y/20,39Y/40], take the complete family of original divisors d divisible by p up to N. For sufficiently large Y, p>2Y/3, p>2, so this family contains exactly p and 2p: both <=N, while 3p>N. Distinct families are disjoint since p>2. Their signed contribution to the exact smoothed receiver U(Y)=int w(u) f(Y exp u)du is
 V(Y)=-sum_(19Y/20<p<=39Y/40, p prime) (1/p) int w(u) [ S(Y exp u/p) - (1/2) S(Y exp u/(2p)) ] du.   (U6.1)
The minus sign is from mu(p)=-1, mu(2p)=+1; no random phases or removal of either sign. This is a nongeometric, arithmetic-dependent selection of entire divisor families. It includes the correct inactive terms, unlike selection of only one member or one harmonic.

### U6b. The complete opposite-sign pairs cannot cancel, and have a nonzero logarithmic asymptotic

For t in [19/40,39/40], k(t)>0, with a positive uniform minimum on this compact interval. In fact for theta=arccos t in [0,pi/2], theta=arcsin(sin theta)>=sin theta+(sin theta)^3/6 (by integrating (1-z²)^(-1/2)>=1+z²/2). Hence
 k(t)>=sqrt(1-t²)[(2/3)t(7-t²)-2].
The bracket is increasing for 0<=t<=1 and is strictly positive at t=19/40 (direct rational arithmetic). It also follows k(t)>=0 on [19/40,1], including the endpoint.

For x=Y exp(u)/p, u in [0,log 2], we have 40/39<=x<=40/19<3 and 19/40<=1/x<=39/40. If x<2 then S(x)-S(x/2)/2=k(1/x); if 2<=x<3 then it equals k(1/x)+k(2/x)/2 (at x=2 the new term is zero). In the second case 2/x in [19/20,1]. Therefore uniformly for all selected p, Y and u,
 0<c<=S(x)-(1/2)S(x/2)<=C<infinity.     (U6.2)
The constants are fixed by the continuous kernel, not data fits. In particular this is a strict sign bound for the actual pair of opposite Moebius signs, not an unsigned majorant of a whole receiver. The classical unconditional prime number theorem gives
 -V(Y) asymp 1/log Y.
More precisely define for z in [19/20,39/40]
 F(z)=int w(u)[S(exp(u)/z)-S(exp(u)/(2z))]du.
This is a continuous bounded function with F>=c, by the above and dominated convergence (including x=2). Then
 lim_(Y->infty) (-log Y) V(Y)= integral_(19/20)^(39/40) F(z) dz/z >0.     (U6.3)
Proof: the positive measures (log Y)/Y sum_p delta_(p/Y), restricted to the displayed compact interval, converge weakly to ordinary Lebesgue measure there by pi(vY)-pi(uY)~(v-u)Y/log Y for fixed 0<u<v, with endpoint atoms tending to zero. Apply to continuous F(z)/z; equivalently approximate by step functions uniformly. No RH, no short-interval prime conjecture, no standalone Mertens estimate. PNT here is used only on fixed-ratio intervals. Exact sign and lower bound U6.2 are elementary even without PNT. This is a rigorous obstruction to paying individual complete prime families independently at a power scale: both signed members are present, but their amplitude imbalance remains of one sign. No conclusion about the sum with other divisor families is drawn.

### U6c. This block also survives M4's polylogarithmic numerator reduction, including its constant term

For each fixed Y set a_Y(d)=mu(d) if d=p or 2p in the selected families, zero otherwise, for 1<=d<=N. M2/M4's Poisson expansion and grouping are linear in these coefficients. With C_b^V=sum_(l<=N/b) a_Y(bl)/l² and zero term
 Z_N^V(y)=sum_(d<=N) a_Y(d)/d - zeta(2)/(pi y) sum_(d<=N) a_Y(d),
the exact expansion of V is M4 with these replacements. For example C_p^V=-1+1/4=-3/4, C_(2p)^V=1; small b=1,2 are also retained in the exact expansion. These coefficients are the signed contributions before summing over numerator a. In the joint zero term the selected pair contributes exactly -1/(2p) and the second zero-term part vanishes because a_Y(p)+a_Y(2p)=0. Thus that part really cancels; the first part does not. This is an explicit exact cancellation internal to the arithmetic pair, distinct from the unpaid level.

Conditioned only on the pending independent audit of manager M4.1 (not on RH), the same uniform error proof applies to a_Y, since |a_Y(d)|<=1, |C_b^V|<=zeta(2), and no step of M4.1 uses the complete Moebius signs. In particular its bound is uniform in Y-dependent selectors. With R=(log Y)^4, the truncated expression V_R differs from V by O(exp(-c1 log² Y)), smaller than any inverse power of Y. Thus V_R has precisely the nonzero asymptotic U6.3. For sufficiently large Y its only possible retained reduced denominators are p and 2p, since M4.2 excludes b=1,2. The exact joint zero term above must remain. This is a concrete obstruction within the finite numerator/multiplier groups of the actual M4 receiver, not a statement about artificial unsigned data. Removing all fast modes and pairing the opposite signs within every such large-prime family does not yield the target Y^(-1/2+eps) upper estimate, for any fixed eps<1/2. The complementary signed families must cancel this nonzero logarithmic component (plus all other coherent components) if the target holds. Neither this particular subset nor its complement is asserted to dominate the full receiver.

Comparison: no golden angle, radial factor or external phase is used. The sign bound holds unchanged for arbitrary nonnegative probability smoothing on [0,log 2] and for the unsmoothed receiver (choose a point mass); no golden-specific effect or physical gauge law. For the M4 fast-mode rejection use the actual specified Gevrey w, not an arbitrary point mass. Unlike U5, this is not an external geometric filter: it groups the exact original signed arithmetic coefficients before reduction. Unlike A6c, it provides a positive asymptotic magnitude for a specified complete prime-family contribution including its zero term. No claim of literature novelty or proof of RH.

## RESUME HERE — cycle 4
G1 OPEN. U6 proves that a complete prime/double-prime family block in the signed scalar carries a definite order 1/log Y component even after M4 fast-wave rejection. One exact zero-term cancellation is paid; the coherent joint level of this family is not. Next single action: derive the complementary grouped prime-family contribution at the same scale by allowing shorter prime multipliers and compare its exact signed kernel with U6.3; determine whether cancellation of the leading logarithmic terms is forced by an explicit arithmetic identity or needs genuinely stronger distribution estimates. Keep all zero terms and use only actual receiver coefficients; coordinate with the Arithmetic Spectrum owner (who owns growing determinant bands) and Cone Energy owner (joint constant-wave grouping). No prior research, peer file, workflow or schedule changed.


## Cycle 5 — 2026-12-01: growing complete giant-prime families cancel the first logarithmic level, but generate an exact second level (U7)

Status: analytic derivation using independently accepted A7 and classical unconditional number theory; independent audit of U7 pending. One local exact rational constant enclosure executed below; no CI or RH proof. Preflight root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, manager M5 BOARD 41975ae864700f5be8a52911d28f8192afbbc001, own U6 7d7da9749ea25fe2c97fc3be0cb4dcfb3aa97d1a, A7 142793f09e0f08e9e9afc2c7f72459d921b68d5e, C4 56437d7b52c4df9be6f2c6df3cda4321a658d347 and I4 8c0c5643de728703fae133331daff68475b7fde1 read. This answers M5's specific growing multiplier and cross-window task, rather than re-proving M5.1. Earlier raw spiral-test receipts not newly recovered. A7 exact null subtraction and full unconditional subexponential bound accepted per M5. No old work or peer edits.

### U7.1 Exact signed sector and growing-horizon cancellation

Use actual A7 weight V(x)=F(x)-G(x), smooth, supported on [0,2], flat at 0 (all orders), with r=3/pi and W(s)=int omega(u)e^(su)du, W(0)=1. The actual residual is R(Y)=sum_d mu(d)V(d/Y)/d, differing from U(Y) by the explicit O(1/Y) reference. Put T=log Y, D=exp(T^(1/5)). The choice 1/5 is a proof convenience, not a physical constant or fit: any fixed 0<eta<1/3 works for D=exp(T^eta).

Select EVERY original divisor d with a prime factor p>Y/D, retaining all its actual multipliers a=d/p inside 2Y. For sufficiently large Y, (Y/D)^2>2Y and 2D<Y/D. Such p is unique, p>a, and mu(ap)=-mu(a) including nonsquarefree a (both sides zero). Thus the exact signed contribution is
 B(Y)=-sum_(a<=2D) mu(a)/a sum_(Y/D<p<=2Y/a) V(ap/Y)/p.       (U7.1)
This includes the complementary prime windows and all available multipliers for the chosen primes; no omission of the null reference part of V. It contains the corresponding U6 prime windows (now with actual V rather than F). It is distinct from the arithmetic lane's full p>sqrt(2Y) sector: here p is near Y on a logarithmic scale.

Classical de la Vallee-Poussin PNT, pi(t)=Li(t)+O(t exp(-c sqrt(log t))), permits replacing the inner prime measure by dt/log t with error O(exp(-c' sqrt T)(1+log D)), uniformly in a<=2D. Indeed p>=Y/D and hence log p>=T-log D>=T/2; Stieltjes integration by parts with f_a(t)=V(at/Y)/t has boundary errors O(exp(-c' sqrt T)||V||_infty); the derivative error is bounded by the same exponential times int (|V(at/Y)|/t+(a/Y)|V'(at/Y)|)dt <= C(1+log(2D)). Summing with 1/a costs at most O(1+log D). The error is o(T^-M) for every fixed M. Substituting x=ap/Y and swapping the finite a sum with the integral,
 B(Y)=-int_0^2 V(x)/x sum_(a<=Dx) mu(a)/[a(T-log(a/x))] dx + o(T^-M).    (U7.2)
This also proves for each fixed D>1 that lim T B(Y)=-int_0^2 V(x) S_0(Dx) dx/x, S_j(z)=sum_(a<=z) mu(a)(log a)^j/a. The coefficient tends to zero as D tends to infinity, using S_0(z)->0 and dominated convergence (bounded S_0, V/x integrable). This directly explains why the fixed-window logarithmic residual U6 need not persist when *all* growing prime families are combined. It does not prove any individual fixed template can be paid.

### U7.2 The first nonzero coefficient is determined by the actual geometric Mellin symbol

For the chosen growing D, a<=Dx and x<=2 imply -log 2<=q=log(a/x)<=log D. For large T expand
  1/(T-q)=1/T+q/T²+O((1+log D)^2/T³).
Since sum_(a<=2D) 1/a=O(1+log D), the integrated absolute remainder is O((1+log D)^3/T³)=o(T^-2). Hence (with I integrals over 0<x<=2)
 B(Y)=-T^-1 I[V(x) S_0(Dx)/x]
      -T^-2 I[V(x)(S_1(Dx)-log x S_0(Dx))/x]+o(T^-2).       (U7.3)

Justification of the signed moment limits: the classical unconditional estimate sum_(n<=z) mu(n)=O_A(z/(log z)^A) for every A>0 (e.g. Davenport's bound at zero frequency) gives by partial summation, for fixed j=0,1, convergence of S_j and tail O_B((log z)^(-B)) for every B>0. Indeed the derivative of (log t)^j/t has magnitude O_j((1+log t)^j/t²), and integrate the estimate with A>B+j+1. The same bound on tails holds uniformly with an additional t^(-sigma), 0<=sigma<=1, by integration by parts (extra derivative <=1/t times original weight). Therefore the convergent endpoint sums equal the limits of the ordinary Dirichlet series from the right, and
  S_0(infty)=lim_(s->0+)1/zeta(1+s)=0,
  S_1(infty)=lim_(s->0+) -(1/zeta)'(1+s)=-1.
Here (1/zeta)' means the derivative of the reciprocal function, and the values follow from the simple pole of zeta at 1 with residue 1. For x>=D^(-1/2), log(Dx)>=(log D)/2 so S_0(Dx)=O_B(T^(-B/5)), S_1(Dx)=-1+O_B(T^(-B/5)). On x<D^(-1/2), the uniformly bounded S_j and flat V bound the weighted integrals, including |log x|, by O_M(T^-M) for every M. This proves
  lim_(Y->infty) (log Y)^2 B(Y)=int_0^2 V(x)dx/x =: C_V.      (U7.4)
No square-root Moebius bound is assumed; classical cancellation is used only in the short multipliers of this actual prime-family sector.

Compute C_V from accepted A7's Mellin symbol, without a fitted parameter:
  M_V(s)=W(s)[zeta(s) kappa(s)-zeta(s+1) r^s/(s+1)],
  kappa(s)=int_0^1 [4t arccos t-2 sqrt(1-t²)]t^(s-1)dt.
Integration by parts of the arccos term, then the beta recurrence, gives for Re s>0
  kappa(s)=(s-1)/(s+1)^2 B(s/2,1/2).
Indeed the two terms are 2 B((s+2)/2,1/2)/(s+1) and -B(s/2,3/2), respectively. The expansions at 0 are
  B(s/2,1/2)=2/s+2 log 2+O(s),
  kappa(s)=-2/s+6-2 log 2+O(s),
  zeta(s)=-1/2-(log(2 pi)/2)s+O(s²),
  zeta(1+s)=1/s+gamma+O(s).
The two simple poles in M_V cancel exactly; W(0)=1 suffices (its derivative cancels with the poles). Thus
  C_V=log(4 pi²/3)-2-gamma.                            (U7.5)
Here gamma is the Euler-Mascheroni constant, NOT the Cathedral granularity or golden ratio. It is strictly negative, approximately -7.3820751e-5 (see exact enclosure below). The cancellation of the entire T^-1 term therefore leaves a smaller but genuine signed T^-2 residual. The coefficient is independent of the normalized smoothing law among those satisfying A7's flatness and support hypotheses; it is also independent of the golden angle, Fibonacci boost and URT radial factor. Non-golden controls are covered by the same purely arithmetic derivation; none of those parameters appear. No alteration of r=3/pi is authorized: it is fixed by the A7 null subtraction, not by setting C_V to zero.

A7's accepted unconditional full bound implies R(Y)=o(T^-2), so the complementary divisor sector (all prime factors <=Y/D) has the opposite exact leading coefficient:
  lim T² [R(Y)-B(Y)]=-C_V>0.                           (U7.6)
This conclusion imports the already established full subexponential bound, not a new proof of global cancellation. The new result U7.4–5 determines explicitly how much signed mass MUST be transported across these two sectors, after first-order cancellation; it cannot be removed by pruning the giant-prime sector on its own. The T^-2 asymptotic is still much larger than Y^(-1/2+epsilon) for every fixed epsilon<1/2. No assertion of an off-line zero, no physical scattering law, no independent RH proof. Unlike a fixed-template lower bound M5.1, this uses a genuinely expanding template, sums across prime windows, proves actual signed leading cancellation and gives the first surviving coefficient. It is not a new equivalent criterion or a standalone Mertens program.

Classical sources: de la Vallee-Poussin PNT error https://encyclopediaofmath.org/wiki/De_la_Vall%C3%A9e-Poussin_theorem ; Davenport uniform bound, Lemma 3.2 of https://doi.org/10.1007/s00222-022-01153-6 (take phase zero); zeta derivative DLMF 25.6.11 https://dlmf.nist.gov/25.6.E11 ; digamma values DLMF 5.4.12–13 https://dlmf.nist.gov/5.4.ii ; Euler constant DLMF 5.2.3 https://dlmf.nist.gov/5.2.E3 . No literature-novelty claim.

### Local execution: exact rational sign enclosure of U7.5

Python 3, executed locally, exit 0. Use Machin's formula and alternating arctangent series; log via 2 atanh((x-1)/(x+1)) after powers-of-two scaling, bounding positive remainder geometrically; H_N-log N-1/N < gamma < H_N-log N by integral comparison. Fixed-point integer harmonic lower sum and its explicit rounding upper bound avoid enormous fractions. All assertions use exact fractions; printed float endpoints are display only.

```python
from fractions import Fraction as F
def atan_bounds(q,m):
 s=sum((F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(m)), F(0))
 t=s+F((-1)**m,(2*m+1)*q**(2*m+1))
 return min(s,t),max(s,t)
a,b=atan_bounds(5,16); c,d=atan_bounds(239,8)
pl,ph=16*a-4*d,16*b-4*c
def unit_log_bounds(x,m=25):
 assert 1<=x<=2
 z=(x-1)/(x+1)
 s=2*sum((z**(2*j+1)/(2*j+1) for j in range(m)),F(0))
 return s,s+2*z**(2*m+1)/((2*m+1)*(1-z*z))
def log_bounds(x):
 k=0
 while x>2: x/=2;k+=1
 a,b=unit_log_bounds(x);c,d=unit_log_bounds(F(2))
 return a+k*c,b+k*d
N=100000; S=10**16
h=sum(S//j for j in range(1,N+1))
hl,hh=F(h,S),F(h+N,S)
nl,nh=log_bounds(F(N))
gl,gh=hl-nh-F(1,N),hh-nl
ll,_=log_bounds(4*pl*pl/3);_,lh=log_bounds(4*ph*ph/3)
lo,hi=ll-2-gh,lh-2-gl
assert F(-8,100000)<lo<=hi<F(-6,100000)
print('rigorous rational sign enclosure: -0.00008 < C < -0.00006')
print('enclosure endpoints rounded for display:',float(lo),float(hi))
```
Actual stdout:
```
rigorous rational sign enclosure: -0.00008 < C < -0.00006
enclosure endpoints rounded for display: -7.882074765210419e-05 -6.882073765210419e-05
```
This establishes nonzero sign of the derived coefficient, not numerical evidence for the asymptotic or RH.

## RESUME HERE — cycle 5
G1 OPEN. U7 pays the entire 1/log Y leading coefficient of an actual growing complete giant-prime family sector, derives a nonzero signed second coefficient from the fixed geometric Mellin symbol, and identifies its exact compensating leading mass in the remaining sector by accepted A7 bound. Request independent audit of the uniform PNT replacement, short-multiplier endpoint moment limits and Mellin evaluation. Next single action: investigate a joint, nonoverlapping expansion of the complementary two-large-prime sector at order T^-2, using the same actual V and comparing its coefficient to -C_V without importing the full R(Y) estimate as the derivation; coordinate with Arithmetic Spectrum owner to avoid duplicating the full square-root split. No old project, peer file, gate, workflow or schedule change.


## Physics-first P-U1 — 2026-12-01: curvature-induced logarithmic waves in a conical golden tunnel

Manager handoff P-M1, BOARD blob cb3bdd4483349350bda917e54c671865cfdcf591; root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972; continuity 61459cfddab270c187cf628ed60b84749d290a0c. Prior U6/U7 retained unchanged. Physics priority supersedes the U7 complement task. Earlier raw conversation experiments are not independently recovered; no numeric evidence imported. Status: analytic prediction and locally executed model control, independent audit pending, physical identification OPEN. No other owner file changed.

**Hypothesis.** An independently specified thin quantum tunnel following the original scale/angle rule could generate an arithmetic-like logarithmic wave spectrum by curvature alone. Compare with non-golden constant pitch, weak curvature and smooth randomized pitch; no prime or zeta inputs. Use a conical logarithmic helix C(theta)=r0 exp(b theta)(cos theta,sin theta,c), c=1 for the trial, b=log(pi/e)/angle. This is one explicit candidate geometry, not asserted to be the unique golden tunnel. c is a geometric control, not a fitted constant. The original golden angle is 2pi/phi^2. In the following, c can be any real constant.

**Derivation.** In the rotating orthonormal cylindrical basis, C'/r=(b,1,cb), C''/r=(b²-1,2b,cb²), C'''/r=(b³-3b,3b²-1,cb³). Put D=sqrt(1+(1+c²)b²). The cross product of the first two dimensionless vectors is (-cb²,-cb,1+b²). Thus the curvature is sqrt(1+b²)/(r D²), and torsion cb/(r D²). The arc coordinate measured from the virtual apex is s=rD/b for b>0, so
 kappa(s)=sqrt(1+b²)/(b D s), tau(s)=c/(D s).
Import the standard thin-layer, nondegenerate, rotationally symmetric transverse-ground-mode quantum waveguide Hamiltonian (R.C.T. da Costa, Phys Rev A 23, 1982–1987 (1981), https://doi.org/10.1103/PhysRevA.23.1982 ; modern ground-mode/torsion distinction https://arxiv.org/abs/2606.03725, abstract). With the transverse threshold subtracted and a constant transverse width tending to zero, no electromagnetic fields, use H=(hbar²/2m)(-d²/ds²-kappa²/4). Torsion does not enter this scalar ground mode. This is not the Hamiltonian for a generic acoustic tube or photon. Finite Dirichlet ends s0<=s<=s0 exp(T), s0>0, avoid the singular apex and give a self-adjoint bounded-below operator with unitary physical-time evolution, probability and energy conservation. No claim of relativistic causality. All lengths have physical units, t=log(s/s0) and b,c,D are dimensionless. Energy scale hbar²/(2m s0²). Radius of the actual confinement tube must be much smaller than minimum curvature radius and minimum inter-turn separation; numerical result is for the ideal effective operator only.

The potential is exactly inverse-square with dimensionless strength
 g=(1+b²)/(4 b²[1+(1+c²)b²]).
For zero longitudinal energy let u(s)=sqrt(s) v(log(s/s0)). The equation is -v''+(1/4-g)v=0. Thus logarithmic phase oscillations require g>1/4, equivalently b^4(1+c²)<1. For a constant pitch there is one spatial log frequency nu=sqrt(g-1/4), giving successive zero-energy node radii (arc coordinates) ratio exp(pi/nu), not a sequence of noncommensurate prime-log oscillations. This is a real geometry-generated log-frequency, but the factor 1/2 in the amplitude sqrt(s) is a coordinate Jacobian, not a zeta zero condition. In fact the same form yields the exact negative eigenvalue count of the finite longitudinal Hamiltonian relative to the transverse threshold: integrate by parts with zero endpoints to get quadratic form int_0^T (|v'|²+(1/4-g)|v|²)dt, with positive physical norm int_0^T s0² exp(2t)|v|²dt. Inertia is unchanged by this weight. Hence N_-=#{j>=1:(j pi/T)^2 < g-1/4}. Equality gives a zero eigenvalue, not negative. This count is not the actual energy spacing, and does not imply open-lead bound states. There is no golden selection: g varies continuously with b and c, and the golden control is not the largest count.

**Controls and actual execution.** Fixed c=1, log arc range T=4, s0=1 length unit, length exp(4)-1, identical thin circular cross-section (equal tube volume in this ideal geometry). Constant-pitch cases use b=log(pi/e)/angle, including sqrt(2)-1 rotation fraction, rational 1/3 and two weak-curvature controls. Randomized pitch uses eight seeded smooth Fourier perturbations of b with absolute coefficients summing to 0.35, preserving positive pitch and total logarithmic radial growth; each curve is rescaled to the same arc length. For a variable beta=d log r/dtheta use C'/r=(beta,1,c beta), C''/r=(beta²+beta'-1,2beta,c(beta²+beta')), compute actual curvature, not a random potential. The randomized curve has no exact constant-g theorem. The tridiagonal discretization below counts negative directions of the transformed quadratic form, NOT the physical energy eigenvalues. Mesh convergence 512/1024/2048 interior points, 50001 geometry samples. Executed locally Python NumPy/SciPy, exit 0; no CI, physical hardware or time-domain propagation claimed.

```python
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.linalg import eigh_tridiagonal
from math import pi,e,sqrt,log
phi=(1+sqrt(5))/2;c=1.;T=4.;q=log(pi/e)
for label,ang in [('golden',2*pi/phi**2),('rational 1/3',2*pi/3),('sqrt2',2*pi*(sqrt(2)-1)),('small angle',q/0.9),('straightish',q/1.2),('random pitch',2*pi/phi**2)]:
 b=q/ang;theta=np.linspace(0,T/b,50001);w=2*pi/theta[-1];rng=np.random.default_rng(1234);A=rng.uniform(-1,1,8);A*=.35/np.sum(abs(A));ph=rng.uniform(0,2*pi,8);j=np.arange(1,9)[:,None];z=j*w*theta+ph[:,None]
 if label=='random pitch':
  beta=b*(1+np.sum(A[:,None]*np.cos(z),axis=0));bp=-b*np.sum(A[:,None]*j*w*np.sin(z),axis=0);ell=b*theta+b*np.sum(A[:,None]*(np.sin(z)-np.sin(ph[:,None]))/(j*w),axis=0)
 else:beta=np.full_like(theta,b);bp=np.zeros_like(theta);ell=b*theta
 r=np.exp(ell);v=np.stack([beta,np.ones_like(beta),c*beta],axis=-1);a=np.stack([beta**2+bp-1,2*beta,c*(beta**2+bp)],axis=-1);D=np.linalg.norm(v,axis=1);ds=r*D;arc=cumulative_trapezoid(ds,theta,initial=0);scale=np.expm1(T)/arc[-1];s=1+scale*arc;kappa=np.linalg.norm(np.cross(v,a),axis=1)/(scale*r*D**3)
 g=(1+b*b)/(4*b*b*(1+(1+c*c)*b*b));pred=sum((np.arange(1,1000)*pi/T)**2<g-.25)
 counts=[];errs=[]
 for n in [512,1024,2048]:
  dt=T/(n+1);t=np.arange(1,n+1)*dt;ss=np.exp(t);kk=np.interp(ss,s,kappa);U=.25-(ss*kk)**2/4;diag=2/dt**2+U;off=np.full(n-1,-1/dt**2);vals=eigh_tridiagonal(diag,off,eigvals_only=True,select='v',select_range=(-1e5,0));counts.append(len(vals));errs.append(float(np.max(np.abs((ss*kk)**2/4-g))))
 print(label,'b',round(b,8),'g',round(g,8),'nu',round(sqrt(max(0,g-.25)),8),'N',counts,'exact',pred,'maxgerr',errs[-1], 'kmax',max(kappa))
```

Actual stdout:
```
golden b 0.06030504 g 68.49548017 nu 8.26108226 N [10, 10, 10] exact 10 maxgerr 2.92247634092746e-07 kmax 16.552399250847042
rational 1/3 b 0.06910343 g 52.10527146 nu 7.20106044 N [9, 9, 9] exact 9 maxgerr 2.2231546381590306e-07 kmax 14.436796253042775
sqrt2 b 0.05561015 g 80.59258485 nu 8.96340253 N [11, 11, 11] exact 11 maxgerr 3.438614584183597e-07 kmax 17.95467459359836
small angle b 0.9 g 0.21322213 nu 0.0 N [0, 0, 0] exact 0 maxgerr 9.097465003549132e-10 kmax 0.9235196331596506
straightish b 1.2 g 0.10917812 nu 0.0 N [0, 0, 0] exact 0 maxgerr 4.658262386936229e-10 kmax 0.6608422551164395
random pitch b 0.06030504 g 68.49548017 nu 8.26108226 N [10, 10, 10] exact 10 maxgerr 7.214068099493161 kmax 16.20995610097136
```
For random pitch, the printed g, nu and "exact" count are the unperturbed constant-pitch reference only; the computed curvature and N are the random model. Only one random seed, not a statistical ensemble. Constant-pitch error is relative to analytic curvature coefficient in absolute units. The node scale ratios from an additional executed Python calculation exp(pi/nu) are 1.46270618 (golden), 1.54692340 (rational), 1.41976460 (sqrt2). These are falsifiable spatial predictions at zero longitudinal energy, not temporal oscillation frequencies. Weak-curvature control crosses the exact continuum threshold at b=2^(-1/4) for c=1.

**Manager handoff.** Curvature generates a genuine inverse-square geometric potential, logarithmic oscillation and exact threshold without encoding arithmetic; these are generic and the one constant-pitch log oscillation has rigid spacing. In this model golden pitch is neither necessary nor distinguished by negative level count. A single random-pitch realization retains the golden reference count, but cannot test generic random behavior. No prime statistics or RH mode frequencies generated, no literature novelty claim (standard inverse-square mechanism), no general falsification of RH as law. This is a model-specific negative control and concrete physically testable prediction, not sufficient to notify user as a major discovery. Next single action: independently specify two locally coupled noncongruent conical guides with distinct geometry-derived log frequencies and a self-adjoint local coupling, derive the physical return/transmission observable and compare frozen parameters to equal-pitch and smooth random controls; seek genuine nonlattice correlations beyond beating and generic scale invariance, not arithmetic-fitting. Preserve all prior records; no protected workflow, gate, schedule or peer file changed.


## Physics-first P-U2 — 2026-12-01: coupled conical guides, angular-beat phase mismatch

Preflight: root AGENTS.md, continuity protocol, manager BOARD P-M2 and handoff, owned P-U1 (blob a30c82cee9b4d75009795191594fb54d75958c86) read. Status: exact model-specific first-order selection rule plus executed conservative scattering model; physical identification OPEN, independent audit pending. Prior arithmetic work untouched.

Hypothesis: two independently specified noncongruent conical guides could generate new resonances through relative winding. Retain P-U1 curvature model c=1, x=1/b=angle/log(pi/e), t=log(s/s0), nu(x)=sqrt((x^4-2)/(x^2+2))/2. Azimuth difference is delta*t, delta=x1-x2. Use explicit engineered reciprocal coupling between channels at equal arc coordinate s: f(t)=sin²(pi t/L)[1+cos(delta*t)]/2 on 0<t<L. This is local in the effective shared 1D coordinate, not a derivation of microscopic tunneling through 3D space. Fixed trial strength lambda=1 dimensionless; weak-strength controls .5,.1,.05. Alternate overlap exp(cos(delta*t)-1), equal pitch, non-golden pair, and smooth randomized phase modulation (same diagonal geometry, not a randomly curved guide). No primes or zeta in operator or scoring.

Hamiltonian in units hbar²/(2m): -I d²/ds² + s^(-2)[-diag(g_i)+lambda*f(log(s/s0))*sigma_x] on s0<=s<=s0 exp(L), g_i=nu_i²+1/4. Length s; all coefficients dimensionless. At zero longitudinal energy set u=sqrt(s)v to get v''+diag(nu_i²)v-lambda*f*sigma_x*v=0. Symmetry conserves flux Im(v†v')=Im(u†u_s). Reference incoming/outgoing log waves exp(±i nu_i t)/sqrt(nu_i) have unit dimensionless flux. These impedances are realizable with constant-potential leads V_i=-nu_i²/s_j² and real derivative-jump delta interactions +1/(2s0) at left and -1/(2s1) at right (s1=s0 exp L); matching u=sqrt(s)v gives those jumps. Thus full operator self-adjoint, conserves norm/energy in physical time, no singular apex, no assumed absorption. E=0 is not free-space propagation; explicit lead potentials matter. Large L=32 implies an enormous physical scale ratio exp(32), an idealized scaling test.

**Exact model-specific mismatch:** For x>=2, nu²=(x²-2+2/(x²+2))/4 and nu'=x[1-2/(x²+2)²]/(4nu), so 0<nu'<1 since 4nu>=2 sqrt(x²-2)>x. Distinct x1,x2 imply 0<|nu1-nu2|<|delta|. No integer harmonic of the relative angular beat equals the forward mode difference. First Born conversion is lambda² |int f(t) exp(i(nu1-nu2)t)dt|²/(4nu1nu2). All three detunings for cos overlap are nonzero. Window transform W_L(d)=-(exp(i d L)-1)(2pi/L)²/[2i d(d²-(2pi/L)²)], with removable exceptional denominators. For fixed nonzero d this is O(L^-2), so first Born probability O(lambda² L^-4). Same for smooth periodic relative-angle overlap with absolutely summable Fourier coefficients, by uniform separation of harmonics from mismatch. Equal pitch instead has Born amplitude proportional to L. This is not an all-orders or all-energy theorem; numerical ODE below is full coupled linear model, not Born alone.

Local execution: OPENBLAS_NUM_THREADS=1 python /tmp/urt_pu2.py, Python NumPy/SciPy, exit 0. Reproducible code:
```python
import numpy as np
from scipy.integrate import solve_ivp, quad
from math import pi,e,sqrt,log
phi=(1+sqrt(5))/2
q=log(pi/e)
xg=2*pi/phi**2/q; xs=2*pi*(sqrt(2)-1)/q; xr=2*pi/3/q
def nu(x): return .5*sqrt((x**4-2)/(x*x+2))
def scatter(x1,x2,L,kind='cos',seed=0,lam=1.,tol=2e-10):
 n=np.array([nu(x1),nu(x2)]); delta=x1-x2
 rng=np.random.default_rng(seed); freq=np.arange(1,9)*.2; phase=rng.uniform(0,2*pi,8)
 def f(t):
  theta=delta*t
  if kind=='random': theta+=.6/sqrt(8)*np.sin(freq*t+phase).sum()
  val=np.exp(np.cos(theta)-1) if kind=='exp' else (1+np.cos(theta))/2
  return np.sin(pi*t/L)**2*val
 def rhs(t,z):
  Y=z.reshape(4,4); g=lam*f(t)
  return np.vstack((Y[2:],np.array([[-n[0]**2,g],[g,-n[1]**2]])@Y[:2])).ravel()
 sol=solve_ivp(rhs,[0,L],np.eye(4).ravel(),method='DOP853',rtol=tol,atol=tol*.05)
 assert sol.success
 M=sol.y[:,-1].reshape(4,4)
 D=np.diag(1/np.sqrt(n)); Q=1j*np.diag(np.sqrt(n)); B=np.block([[D,D],[Q,-Q]])
 C=np.linalg.solve(B,M@B); A,F,G,H=C[:2,:2],C[:2,2:],C[2:,:2],C[2:,2:]
 R=-np.linalg.solve(H,G); Tp=A+F@R; Rp=F@np.linalg.inv(H); Tm=np.linalg.inv(H)
 S=np.block([[R,Tm],[Tp,Rp]])
 flux=np.max(abs(S.conj().T@S-np.eye(4))); reciprocity=np.max(abs(S-S.T))
 mismatch=n[0]-n[1]
 integ=quad(lambda t:f(t)*np.cos(mismatch*t),0,L,epsabs=1e-10,limit=500)[0]+1j*quad(lambda t:f(t)*np.sin(mismatch*t),0,L,epsabs=1e-10,limit=500)[0]
 born=lam**2*abs(integ)**2/(4*n[0]*n[1])
 return np.array([abs(Tp[1,0])**2,np.sum(abs(R[:,0])**2),born,flux,reciprocity])
if __name__=='__main__':
 print('x,nu',[(x,nu(x)) for x in [xg,xs,xr]])
 for x1,x2,kind in [(xg,xs,'cos'),(xr,xs,'cos'),(xg,xg,'cos'),(xg,xs,'exp')]:
  print('pair',x1,x2,kind,'mismatch',abs(nu(x1)-nu(x2)),'angular',abs(x1-x2))
  for L in [4,8,16,32]: print(L,scatter(x1,x2,L,kind))
 r=np.array([scatter(xg,xs,32,'random',s) for s in range(12)])
 print('mean',r.mean(0),'median',np.median(r,axis=0),'range conversion',r[:,0].min(),r[:,0].max())
 for lam in [1.,.5,.1,.05]: print(lam,scatter(xg,xs,16,lam=lam))
 print('convergence L=32',scatter(xg,xs,32,tol=2e-12))
```
Actual output summarized (probabilities, not percentages):
```
x,nu golden 16.5823611042,8.26108226365; sqrt2 17.9823300064,8.96340252664; rational 14.4710616615,7.20106043978
pair                       L=4           L=8           L=16          L=32
golden/sqrt2 cos           4.25429553e-4 9.07838290e-3 1.95493418e-4 3.78266430e-6
rational/sqrt2 cos         1.31537856e-3 1.21363629e-5 2.36692631e-7 2.47656133e-9
golden/golden cos          .0145820460   .0574776268   .216695785    .678954881
golden/sqrt2 exp           5.25890184e-4 7.35071670e-3 1.59945662e-4 3.74142203e-6
golden/sqrt2 mode mismatch .702320262987385; angular mismatch 1.3999689022026054
rational/sqrt2 mode mismatch 1.7623420868560604; angular mismatch 3.511268344899735
L=32 golden/sqrt2 cos return 1.08424664e-13, Born 3.86415409e-6, unitarity error 1.99415950e-9, reciprocity error 1.99415657e-9
L=32 random phase 12 seeds conversion mean 8.57777956e-4 median 7.95312875e-4 range [3.752424017e-5,.00200274536], mean return 1.05093981e-13
L=16 lambda 1,.5,.1,.05 conversion 1.95493418e-4,4.99829009e-5,2.01384457e-6,5.03575286e-7
corresponding Born 2.01445337e-4,5.03613343e-5,2.01445337e-6,5.03613343e-7
L=32 refined tol 2e-12 conversion 3.78266429e-6 return 1.08424664e-13 Born 3.86415409e-6 unitarity error 1.09570131e-11 reciprocity error 1.09567044e-11
```
Max coarse conservation/reciprocity error 2.161e-9 across deterministic cases. No rigorous continuum error enclosure; tolerance comparison and conservation only. No CI or lab execution. Random phases add unrelated frequencies and increase conversion in this ensemble; not evidence of prime statistics. Equal-pitch conversion at L=32 large and Born not quantitative there. Reflection tiny but not claimed exactly zero. Geometric mismatch (not golden specificity) explains weak-coupling suppression. No prime or zeta emergence or RH proof. Falsifiable prediction for a specified effective coupler, not a decisive falsification of broad RH-as-law or major discovery. No notification.

**Manager handoff / RESUME HERE:** P1 OPEN. Test a third channel or angular-momentum-changing transverse mode with independently derived dispersion; ask whether genuine phase matching emerges from conserved angular momentum and spatial overlap rather than a modulation tuned to the mismatch. Freeze parameters before scoring, quantify flux and non-golden controls. No other owner file, protected workflow, gate or schedule change.


## Physics-first P-U3 — 2026-12-01: angular-channel cutoff in the thin curved tunnel

Manager handoff P-M3, BOARD blob 8fea21a49a7ce8627f8ee3a878fa49dfd37a602b; previous owned file blob 986c74a3044e8553cca244c5f402e82080ebfa3c; root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972 and continuity 61459cfddab270c187cf628ed60b84749d290a0c read. Directory AGENTS not found. Old project/gates untouched. Status: exact model-specific prediction plus locally executed Galerkin calculation; independent audit pending, physical identification OPEN. No prime/zeta inputs.

**Physical hypothesis and discriminating test.** P-U2's ground-mode forward waves did not phase-match through relative angular modulation. Could genuine transverse angular momentum provide an additional low-energy propagating channel? Test a circular Dirichlet quantum tube with constant curvature kappa, radius a, eta=a*kappa<1, no fitted potential, no field. This is an exact constant-curvature planar tube model (locally a circular bend, or a closed ring); a frozen-section control for P-U1's slowly varying helical tunnel, not its complete scattering problem. Energy units hbar^2/(2m a^2). At fixed longitudinal wave number k the straight tube ground threshold is j_(0,1)^2; use this same energy throughout. The radius-to-curvature ratio, not the angle name, is the experimental control.

**Derivation.** Use physical arc coordinate s, transverse coordinates (x,y) in a disk of radius a, volume h dx dy ds with h=1-kappa*x, metric diag(h^2,1,1). Unitarily transform by multiplication by sqrt(h). In dimensionless disk coordinates X=x/a,Y=y/a, the separated operator at dimensionless longitudinal wave number q=a*k is

    L(q)=-Delta_disk - eta^2/[4(1-eta X)^2] + q^2/(1-eta X)^2.

Indeed the transverse differential expression before conjugation is -h^-1 partial_x h partial_x - partial_y^2, and its conjugation contributes (h''/2h)-(h'^2/4h^2)=-kappa^2/(4h^2); the s derivative has constant metric coefficients in s. Dirichlet disk, h>0, bounded real potential and self-adjoint conserved physical-time Hamiltonian. The q term is nonnegative. For all q, min-max gives

    lambda_2(L(q))-j_(0,1)^2 >= Delta - eta^2/[4(1-eta)^2],
    Delta=j_(1,1)^2-j_(0,1)^2.

Consequently at the reference threshold there is at most one transverse propagating band whenever eta<2 sqrt(Delta)/(1+2 sqrt(Delta)) (approximately .856449). This is a sufficient condition, not a claim of the sharp cutoff. At q=0 and eta>0 the first eigenvalue is strictly below threshold by the negative potential, and as |q| grows it tends above threshold; monotonicity in q^2 gives exactly one positive q crossing in the planar dispersion. In a ring q is quantized; band count is not a count of actual finite-ring eigenstates. This restriction is particularly strong in the thin-guide regime eta<<1. For constant torsion a longitudinal covariant derivative contributes a nonnegative form, so the same lower bound at fixed longitudinal Fourier parameter still applies in constant-curvature/torsion coordinates with circular transverse section; the planar q formula itself is not asserted for torsion. For the tapered spiral the frozen result is local only: moving cross-section, nonadiabatic transitions, evanescent tunneling and other guides require a separate full calculation.

Actual angular coupling follows from the potential expansion at q=0:

    V=-eta^2/4 - eta^3 X/2 - 3 eta^4 X^2/4 + O(eta^5).

The first angular-changing term is cubic in eta; X=r cos(theta) couples m to m+-1, while the quadratic-in-X term connects m to m and m+-2. In the disk eigenbasis the unperturbed ground eigenvalue is isolated. Analytic bounded perturbation for eta<1 shows m=1 weight of the perturbed ground state is O(eta^6); the leading coefficient is (1/4) sum over the m=1 disk modes of |<j|X|0>|^2/(E_j-E_0)^2, strictly positive since X|0> is not zero. This supplies a physical selection rule from metric curvature, not an invented overlap or a modulation tuned to frequency difference. Higher angular states can mediate virtual interactions despite being closed channels. No assertion that all angular conversion is absent at higher longitudinal energy.

**Local executed certificate.** Python NumPy/SciPy, command OPENBLAS_NUM_THREADS=1 python /tmp/urt_pu3.py, exit 0. Real disk Bessel basis, 45 and 91 modes (m=0..4,n=1..5 and m=0..6,n=1..7), Gauss radial quadrature and periodic angular quadrature. Refined run Q=140,A=192. Orthogonality and exact lower-bound comparisons asserted. Outputs are dimensionless; finite basis upper approximations, not certified eigenvalue intervals. For pitch controls take P-U1 c=1, a(s)=.005s, K=s*kappa=sqrt(1+b^2)/(b sqrt(1+2b^2)), b=log(pi/e)/angle. This is a diagnostic frozen cross-section with equal relative tube radius, not constant transverse width along the actual tunnel. No zeta amplitudes or frequencies used.

```python
import numpy as np
from scipy.special import jn_zeros,jv
from scipy.linalg import eigh
from numpy.polynomial.legendre import leggauss
from math import pi,e,sqrt,log

def basis(M,R,Q=100,A=128):
    x,w=leggauss(Q); r=(x+1)/2; w=w/2
    th=2*pi*np.arange(A)/A
    weight=np.sqrt(w[:,None]*r[:,None]*2*pi/A)
    xx=(r[:,None]*np.cos(th)).ravel()
    B=[]; energies=[]; ms=[]
    for m in range(M+1):
        for z in jn_zeros(m,R):
            rad=sqrt(2)*jv(m,z*r)/abs(jv(m+1,z))
            for ang in ([np.ones(A)/sqrt(2*pi)] if m==0 else [np.cos(m*th)/sqrt(pi),np.sin(m*th)/sqrt(pi)]):
                B.append((rad[:,None]*ang*weight).ravel()); energies.append(z*z); ms.append(m)
    B=np.array(B); E=np.array(energies); ms=np.array(ms)
    assert np.max(abs(B@B.T-np.eye(len(E))))<1e-11
    return B,E,ms,xx

def run(eta,b):
    B,E,ms,x=b; base=jn_zeros(0,1)[0]**2
    V=-eta**2/(4*(1-eta*x)**2)
    H=np.diag(E)+(B*V)@B.T
    ev,U=eigh(H); gap=ev[1]-base; mix=np.sum(U[ms==1,0]**2)
    coupling=np.linalg.norm(H[np.ix_(ms==1,ms==0)][:,0])
    lower=jn_zeros(1,1)[0]**2-base-eta**2/(4*(1-eta)**2)
    assert gap>=lower-1e-10
    return np.array([ev[0]-base,gap,mix,coupling,lower])
if __name__=='__main__':
    phi=(1+sqrt(5))/2; q=log(pi/e)
    b=basis(4,5); fine=basis(6,7,140,192)
    print('gap exact',jn_zeros(1,1)[0]**2-jn_zeros(0,1)[0]**2)
    print('eta groundshift first_excited_above_threshold m1_ground_weight coupling_norm lowerbound (fine), max abs change')
    for eta in [0,.025,.05,.1,.2,.4,.6,.8]:
        a=run(eta,b); f=run(eta,fine); print(f'{eta:.3f}',*['%.12g'%z for z in f], 'refine','%.3g'%max(abs(a[:3]-f[:3])))
    for label,ang in [('golden',2*pi/phi**2),('sqrt2',2*pi*(sqrt(2)-1)),('rational',2*pi/3)]:
        pitch=q/ang; K=sqrt(1+pitch*pitch)/(pitch*sqrt(1+2*pitch*pitch)); eta=.005*K
        print(label,'K',K,'eta',eta,'results',run(eta,fine))
    gap=jn_zeros(1,1)[0]**2-jn_zeros(0,1)[0]**2
    print('rigorous sufficient eta limit from minmax',2*sqrt(gap)/(1+2*sqrt(gap)))
```

Actual stdout:
```
gap exact 8.898784679177112
eta groundshift first_excited_above_threshold m1_ground_weight coupling_norm lowerbound (fine), max abs change
0.000 0 8.89878467918 0 0 8.89878467918 refine 0
0.025 -0.000156281951715 8.89862835591 8.35662700589e-14 2.58051958306e-06 8.89862031363 refine 7.11e-15
0.050 -0.000625511699876 8.89815850553 5.35875802042e-12 2.06653192276e-05 8.8980921584 refine 2.93e-20
0.100 -0.00250821760295 8.89626581511 3.45674747969e-10 0.000166003979013 8.89569825942 refine 2.13e-14
0.200 -0.0101334721224 8.88847723245 2.2841261804e-08 0.00135039407285 8.88315967918 refine 5.2e-13
0.400 -0.0422756982923 8.85346614075 1.67302978665e-06 0.0115993961177 8.78767356807 refine 2.35e-10
0.600 -0.103005651926 8.77753550983 2.46307161739e-05 0.0449453383448 8.33628467918 refine 4.32e-08
0.800 -0.211275441166 8.6091296712 0.000220370765626 0.138594079778 4.89878467918 refine 5.69e-06
golden K 16.55239924201914 eta 0.0827619962100957 results [-1.71623639e-03  8.89706346e+00  1.10716710e-10  9.39419791e-05
  8.89674934e+00]
sqrt2 K 17.95467458402255 eta 0.08977337292011274 results [-2.02014696e-03  8.89675763e+00  1.80578207e-10  1.19976964e-04
  8.89635283e+00]
rational K 14.436796245343233 eta 0.07218398122671617 results [-1.30485755e-03  8.89747694e+00  4.86546515e-11  6.22728876e-05
  8.89727147e+00]
rigorous sufficient eta limit from minmax 0.8564490171187389
```
The label "gap exact" in stdout displays a numerical evaluation of an exact Bessel-zero expression, not a rigorous decimal enclosure. Doubling eta .025 to .05 increases m=1 weight by 64.125, consistent with sixth-order scaling; straight control is exactly decoupled. Golden m=1 weight ~1.11e-10, sqrt2 control ~1.81e-10, rational ~4.87e-11. All retain a large excited gap; the non-golden sqrt2 geometry produces stronger local mixing. The large eta=.8 case is an exact curved planar model but not a justified thin helical approximation. Numerical refinement checks do not bound continuum discretization error. No full dynamic propagation, CI, empirical claim, RH proof, prime spectrum or literature novelty asserted.

**Manager handoff / RESUME HERE:** P1 OPEN. P-U3 narrows the simple low-energy angular-channel route: it cannot provide a second or third propagating transverse mode at the ground threshold in a thin constant-curvature circular Dirichlet tube. The effect is geometry-generic, so not a discovery about RH-as-law, and not a decisive falsification of that broader hypothesis. Next single action: test virtual closed-channel feedback from the actual curvature-induced angular couplings via a Schur-complement calculation against fixed-width straight and non-golden controls, then assess whether any independent extra log frequencies arise without tuning the longitudinal energy to a transverse resonance. Distinguish frozen local effective potential from longitudinal dynamics. No routine user notification; no other owner file, protected workflow, gate or schedule changed.


## Physics-first P-U4 — 2026-12-01 22:25 UTC: virtual transverse feedback and exact half-flux cancellation

Read root AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, continuity 61459cfddab270c187cf628ed60b84749d290a0c, BOARD.md 0518986a9902be448477ca10f61f3b86c1d25380 (P-M4 assigned Schur complement), owned file 711f9c06a5766aad4def35b4b297af372f448ddd. Local AGENTS absent (404). This is a separate research project; no Cathedral gate or old research changed. Status: model-specific exact derivation and locally executed finite-basis certificate; independent audit pending, physical identification OPEN. No prime or zeta frequencies/amplitudes input. No claim of literature novelty.

**Physical hypothesis.** Can virtual closed angular channels provide a new logarithmic frequency or a low-energy instability in the P-U3 tube, without tuning to a transverse resonance? Use actual geometry-induced coupling and fixed dimensionless longitudinal momentum fractions, with straight, rational, sqrt2 and golden controls. No fitting. The exact planar constant-curvature circular tube operator from P-U3, in units hbar²/(2m a²), can be grouped as

    L(q)=D+C W, D=-Delta_disk, W=(1-eta X)^(-2), C=q²-eta²/4, eta=a*kappa<1.

For the trial range q=eta*l with l in {0,1/4,1/2,3/4,1}, C=eta²(l²-1/4). These are independent dimensionless momentum diagnostics; l=1/2 is singled out by the exact cancellation, not by arithmetic. E0=j_(0,1)² and Delta=j_(1,1)²-E0. P projects onto normalized real disk ground mode u0; Q=1-P. At energies E below the Q-block spectrum, Feshbach elimination gives

    E-E0 = C <u0,W u0> - C² <QW u0,(Q(D+C W)Q-E)^(-1) QW u0>.

This identity holds at a ground eigenvalue with nonzero ground projection (positive ground eigenfunction and u0 positive); the resolvent condition must hold. In the thin regime and fixed bounded l it follows from the unperturbed gap and bounded perturbation. The correction is nonpositive and its magnitude is at most C² ||QW u0||²/[E0+Delta+min(0,C/(1-eta)^2)-E] when denominator positive. This latter bound uses QD Q>=E0+Delta and W positive. Since QW u0=2 eta X u0+O(eta²), and E=E0+O(eta²), for fixed l and eta tending to zero the positive virtual energy magnitude is

    Vvirt = 4 (l²-1/4)² eta^6 <X u0,(Q(D-E0)Q)^(-1) X u0> + O(eta^8).

X u0 is odd under X reflection and hence in Q; the odd expansion coefficients vanish by reflection symmetry eta -> -eta, so the next order is even. The coefficient is strictly positive except at l=1/2. No hidden adjustable coupling. This is a sixth-order analytic energy correction in this regime, not an independently emergent logarithmic spectrum.

**Stronger exact cancellation / gauge observable.** At q=eta/2 the entire perturbation is exactly zero as an operator, at any eta<1: all transverse eigenvalues are the straight-disk values, and virtual mixing vanishes, not merely at leading order. For fixed eta, the ground eigenvalue is strictly increasing in q², since W>=1/(1+eta)^2. It is below E0 at q²<eta²/4 and above E0 at q²>eta²/4 by form ordering. Thus the positive-q reference-energy crossing is exactly q=eta/2; the closed angular channels cannot renormalize this wave number. The derivative dE/d(q²)=<u0,W u0> at the crossing by Hellmann-Feynman, so slopes can change although the crossing cannot. For a planar ring of radius R=1/kappa with circular cross-section radius a<R, q=eta*m for integer angular index m. For a spinless charged particle, thread an Aharonov-Bohm flux Phi through the inaccessible symmetry axis, zero local magnetic field in the tube; the gauge-covariant q is eta*(m-f), f=charge*Phi/h. This follows by minimal coupling in azimuth and the exact cylindrical measure conjugation, which produces the -1/4 centrifugal term. At f=1/2, m=0,1 yield C=0 exactly. All levels in these two azimuthal sectors recover the straight transverse eigenvalues and ground is doubly degenerate: all other m have |m-f|>=3/2, C>0. Energy in physical units is hbar² E/(2m_particle a²). Flux periodicity and conservation follow from the time-independent self-adjoint magnetic Dirichlet Hamiltonian; no dynamical electromagnetic field or spin included. Falsifiable spectroscopy: ground energy equals the independently measured straight-guide threshold at half a flux quantum, irrespective of bend radius; slope is geometry dependent. This is a conventional geometric/AB effect, not evidence of RH or a special golden half. The ring is not the actual tapered helix; torsion, varying curvature, nonlocal inter-turn coupling and cross-section derivative terms can invalidate the planar operator. Do not infer a physical zeta critical line or a global log dispersion from this identity.

**Executed calculation.** Local CPU, OPENBLAS_NUM_THREADS=1 python /tmp/urt_pu4.py, exit 0, NumPy/SciPy. Compare 45/91 real Bessel modes and quadrature Q=100, A=128 / Q=140, A=192. Solve actual finite Schur system using the computed eigenvalue, not a chosen correction. Straight control corresponds to eta=0, q=0 in the scaled-momentum diagnostic; no claim about arbitrary straight q. For pitch comparison use the P-U1 frozen-section eta=.005*K from P-U3 (golden K=16.5524, sqrt2 K=17.9547, rational K=14.4368); this is NOT a claim of planar ring curvature equal to a global conical helix. Equal eta gives identical operator for all angle labels. Reproducer:
~~~python
import numpy as np
from scipy.special import jn_zeros,jv
from scipy.linalg import eigh,solve
from numpy.polynomial.legendre import leggauss
from math import pi,e,sqrt,log
def basis(M,R,Q,A):
    z,w=leggauss(Q); r=(z+1)/2; w=w/2; th=2*pi*np.arange(A)/A
    weight=np.sqrt(w[:,None]*r[:,None]*2*pi/A); x=(r[:,None]*np.cos(th)).ravel()
    B=[]; es=[]; ms=[]
    for m in range(M+1):
        for j in jn_zeros(m,R):
            rad=sqrt(2)*jv(m,j*r)/abs(jv(m+1,j))
            for ang in ([np.ones(A)/sqrt(2*pi)] if m==0 else [np.cos(m*th)/sqrt(pi),np.sin(m*th)/sqrt(pi)]):
                B.append((rad[:,None]*ang*weight).ravel()); es.append(j*j); ms.append(m)
    B=np.array(B); es=np.array(es); ms=np.array(ms); order=np.argsort(es)
    assert np.max(abs(B@B.T-np.eye(len(es))))<1e-11
    return B[order],es[order],ms[order],x
def run(eta,l,b):
    B,E,m,x=b; C=eta**2*(l*l-.25); W=(B*(1-eta*x)**-2)@B.T
    H=np.diag(E)+C*W; val=eigh(H,subset_by_index=[0,1],eigvals_only=True); e0=E[0]
    v=C*W[1:,0]; Q=H[1:,1:]-val[0]*np.eye(len(E)-1)
    virtual=v@solve(Q,v,assume_a='pos'); diagonal=C*W[0,0]
    assert abs(val[0]-e0-diagonal+virtual)<3e-11
    assert virtual>=0 and (C==0 or (val[0]-e0)*C>0)
    gap=val[1]-e0
    return np.array([val[0]-e0,virtual,W[0,0],gap,diagonal])
if __name__=='__main__':
    coarse=basis(4,5,100,128); fine=basis(6,7,140,192)
    phi=(1+sqrt(5))/2; a=log(pi/e)
    cases=[('straight',0),('eta.025',.025),('eta.05',.05),('eta.1',.1),('eta.2',.2),('eta.4',.4),('eta.8',.8)]
    for name,ang in [('gold',2*pi/phi**2),('sqrt2',2*pi*(sqrt(2)-1)),('rational',2*pi/3)]:
        b=a/ang; cases.append((name,.005*sqrt(1+b*b)/(b*sqrt(1+2*b*b))))
    for name,eta in cases:
        for l in [0,.25,.5,.75,1.]:
            out=run(eta,l,fine); err=np.max(abs(out-run(eta,l,coarse)))
            print(name, f'{eta:.8f}',l,*[f'{x:.12g}' for x in out],f'refine={err:.3g}')
    B,E,m,x=fine; coeff=np.sum((B[1:]@(B[0]*x))**2/(E[1:]-E[0]))/4
    print('leading eta^6 virtual coefficient at l=0',coeff)
~~~
Selected actual stdout at l=0 (dimensionless shift, positive virtual correction, slope factor, excited gap above E0, diagonal shift):
~~~
straight 0.00000000 0 0 0 1 8.89878467918 -0 refine=5.88e-15
eta.025 0.02500000 0 -0.000156281951731 7.4445815074e-13 1.00020448621 8.89862835591 -0.000156281950971 refine=7.46e-14
eta.05 0.05000000 0 -0.00062551169978 4.7752663057e-11 1.0008186434 8.89815850553 -0.000625511652123 refine=1.31e-13
eta.1 0.10000000 0 -0.00250821760302 3.08389693319e-09 1.00328580762 8.89626581511 -0.00250821451906 refine=6.66e-14
eta.2 0.20000000 0 -0.0101334721224 2.04729617299e-07 1.01332673928 8.88847723245 -0.0101332673928 refine=4.64e-13
eta.4 0.40000000 0 -0.0422756982924 1.52992327163e-05 1.05650997649 8.85346614075 -0.0422603990596 refine=2.35e-10
eta.8 0.80000000 0 -0.211275441166 0.00226815110633 1.30629556287 8.6091296712 -0.20900729006 refine=5.69e-06
gold 0.08276200 0 -0.00171623639232 9.8726893034e-10 1.00224738973 8.89706345878 -0.00171623540515 refine=1.23e-13
sqrt2 0.08977337 0 -0.00202014696261 1.61052756726e-09 1.00264576735 8.89675762649 -0.00202014535211 refine=9.24e-14
rational 0.07218398 0 -0.00130485755221 4.33748203711e-10 1.0017083354 8.89747694076 -0.00130485711843 refine=1.17e-13
leading eta^6 virtual coefficient at l=0 0.003047016077444784
~~~
All 50 momentum/curvature cases satisfied finite Schur residual <3e-11 and sign checks. At l=.5 all ten cases gave exactly zero shift and virtual term in the numerical basis. Golden and sqrt2 slope factors 1.00224739, 1.00264577; virtual corrections at l=1 were 8.88538253e-9 and 1.44946626e-8, respectively; rational 3.90372423e-9. At l=0 doubling eta .025 to .05 multiplies correction by 64.14; confirms asymptotic trend, not continuum error enclosure. Largest coarse/fine discrepancy across all outputs ~1.16e-5 at eta=.8,l=1; pitch diagnostics <3e-13. At eta=.8 this is a strongly curved planar model, not justified adiabatic spiral. Fine basis coefficient is a numerical approximation to the exact positive expression above. No CI, physical lab test or full time propagation.

**Manager handoff / RESUME HERE.** P1 OPEN. The proposed planar virtual angular feedback cannot alter the threshold longitudinal wave number; genuine gauge-half-flux spectroscopy is generic rather than arithmetic, and low-energy virtual corrections are small and smooth in pitch. Do not elevate this narrowly scoped falsification or standard geometric gauge prediction to a fundamental discovery. No user notification. Next single action: derive or compute a fixed-width, nonplanar varying-curvature tube's longitudinally mediated closed-channel correction, including derivative couplings from torsion/curvature rather than an imposed phase modulation, with straight and non-golden curvature-matched controls. Ask if new noncommensurate spatial frequencies actually emerge, or if scale-breaking corrections only shift the same generic log oscillation. Preserve earlier evidence, ownership, gates, workflows and schedule.


## Physics-first P-U5 — 2026-12-01 23:21 UTC: varying-curvature nonplanar tunnel, exact form and closed-channel feedback

Preflight: root AGENTS 8db0201da965541e0487d6dd1271e010bdaa0972, continuity protocol, BOARD 3520c09cd7f586845a98c8ce035ad5ca864e4c39 (P-M5 explicitly assigns this calculation), P-U1 through P-U4, owned blob fd2deacac77308b0a100068e3e9a53a33fb7d852. Local AGENTS 404. Older Cathedral and translation projects outside current scope. Status: exact local metric form and executed finite Galerkin calculation; physical identification OPEN, independent audit pending. No arithmetic amplitudes, fitted parameters, or zero frequencies input.

Hypothesis: torsion and longitudinal variation of the curvature-induced angular couplings might generate new low-energy log modes absent in frozen planar calculations. Control: identical curvature function with zero torsion, straight tube, and nongolden constant-pitch conical helices. Compare the projected ground channel and its exact finite Schur elimination at zero energy relative to the straight-guide threshold. Use a constant physical radius a, not a scale-tapered transverse confinement.

Derivation: in a parallel (Bishop) normal frame the physical tube metric is diag(h^2,a^2,a^2) in arc and dimensionless disk coordinates (s,x,y), with h=1-a(k1(s)x+k2(s)y). For P-U1 conical helix, kappa=K/s and torsion=J/s, where K=sqrt(1+b^2)/(b sqrt(1+2b^2)), J=1/sqrt(1+2b^2), b=log(pi/e)/angle, c=1. Orient the frame so (k1,k2)=(K/s)(cos(J log(s/s0)),sin(J log(s/s0))); opposite torsion sign is a disk reflection. Require h>0 and local coordinates regular; global physical tube also requires no overlap, not certified here. Dirichlet circular wall and finite endcaps. In units hbar^2/(2m), subtract E0/a^2, E0=j_(0,1)^2. Conjugate physical wavefunction by sqrt(h), omitting constant a normalization, to flat measure. Integration by parts in disk gives the exact transverse geometric potential -kappa^2/(4h^2), and longitudinal form h^(-2)|u_s-h_s u/(2h)|^2. Set s0=1 length unit, t=log(s/s0), u=sqrt(s)v. Then the exact shifted quadratic form is

 Q[v]=int dt dX { h^(-2)|v_t+(1/2-h_t/(2h))v|^2 + (s/a)^2(|grad_X v|^2-E0|v|^2) - K^2/(4h^2)|v|^2 }.

Physical norm proportional to int s^2 |v|^2 dt dX, not the unweighted log norm. h_t=(aK/s)(X_parallel-J X_perp), X_parallel=x cos(Jt)+y sin(Jt), X_perp=-x sin(Jt)+y cos(Jt). Thus torsion derivative coupling is actually present, no imposed phase driving. This is a time-independent Hermitian Schrödinger model, conserving physical probability and energy, not relativistic propagation. Positive physical norm makes negative inertia a threshold bound-state count for the finite Dirichlet model; it is not the physical energy spectrum, and these are not open-lead resonances.

P is disk ground mode times the longitudinal test space, Q its orthogonal complement in log measure. In a finite Galerkin system H with Q-block positive, exact congruence gives negative inertia of H equal to that of S=H_PP-H_PQ H_QQ^(-1) H_QP. The correction is negative semidefinite. In a fixed low longitudinal test space the off-diagonal form block is O(a) as a->0 by smooth h and orthogonality, while Q inverse is O(a^2) by disk gap, so virtual correction O(a^4). This statement is for fixed finite test spaces, not an operator-uniform theorem at arbitrary longitudinal momentum. Projected diagonal tends to thin result diag((j pi/L)^2+1/4-K^2/4); leading O(a) projection vanishes by disk parity. Consequently at fixed low mode index the finite-radius effect is generically a small scale-breaking shift, not an extra log mode by construction. A true additional spatial frequency or spectral count change requires more than this result. Distinguish the Schur-at-zero eigenvalues in log measure from physical frequencies.

Executed local CPU certificate: OPENBLAS_NUM_THREADS=1 python /tmp/urt_pu5.py, exit 0. NumPy/SciPy real disk Bessel basis and log sine Galerkin basis, 10 geometry/radius cases, each at two truncations. L=2 fixed, s0=1, a=.0025,.005 in s0 units; no tuning of longitudinal energy. Coarse disk M=2,R=2, fine M=3,R=3; coarse/fine longitudinal modes 16/24. The code below is the actual executed calculation, excluding an unused zero matrix and changing whitespace only.

~~~python
import numpy as np
from scipy.special import jn_zeros,jv
from scipy.linalg import eigh,solve
from numpy.polynomial.legendre import leggauss
from math import pi,e,sqrt,log

def disk(M,R,Q,A):
    z,w=leggauss(Q); r=(z+1)/2; w=w/2; th=2*pi*np.arange(A)/A
    wt=np.sqrt(w[:,None]*r[:,None]*2*pi/A)
    x=(r[:,None]*np.cos(th)).ravel(); y=(r[:,None]*np.sin(th)).ravel()
    B=[]; es=[]
    for m in range(M+1):
        for j in jn_zeros(m,R):
            rad=sqrt(2)*jv(m,j*r)/abs(jv(m+1,j))
            for ang in ([np.ones(A)/sqrt(2*pi)] if m==0 else [np.cos(m*th)/sqrt(pi),np.sin(m*th)/sqrt(pi)]):
                B.append((rad[:,None]*ang*wt).ravel()); es.append(j*j)
    B=np.array(B); es=np.array(es); order=np.argsort(es)
    assert np.max(abs(B@B.T-np.eye(len(es))))<1e-10
    return B[order],es[order],x,y

def run(K,J,a,d,L,N,TQ):
    B,E,x,y=d; nd=len(E); z,w=leggauss(TQ); t=L*(z+1)/2; w=w*L/2
    f=sqrt(2/L)*np.sin(t[:,None]*np.arange(1,N+1)*pi/L)
    fp=sqrt(2/L)*np.cos(t[:,None]*np.arange(1,N+1)*pi/L)*np.arange(1,N+1)*pi/L
    H=np.zeros((nd*N,nd*N))
    for ti,wi,fi,di in zip(t,w,f,fp):
        s=np.exp(ti); ang=J*ti; X=x*np.cos(ang)+y*np.sin(ang); Y=-x*np.sin(ang)+y*np.cos(ang)
        h=1-a*K/s*X; ht=a*K/s*(X-J*Y); assert min(h)>0
        A=.5-ht/(2*h); W=h**-2
        W0=(B*W)@B.T; W1=(B*(W*A))@B.T; W2=(B*(W*(A*A-K*K/4)))@B.T
        ff=np.outer(fi,fi); df=np.outer(di,fi); dd=np.outer(di,di)
        H+=wi*(np.kron(W0,dd)+np.kron(W1,df+df.T)+np.kron(W2+np.diag((s/a)**2*(E-E[0])),ff))
    assert np.max(abs(H-H.T))<1e-8
    P=H[:N,:N]; Q=H[N:,N:]; C=H[:N,N:]; qmin=eigh(Q,subset_by_index=[0,0],eigvals_only=True)[0]; assert qmin>0
    S=C@solve(Q,C.T,assume_a='pos'); A=P-S
    ep=eigh(P,eigvals_only=True); ef=eigh(A,eigvals_only=True); eth=(np.arange(1,N+1)*pi/L)**2+.25-K*K/4
    assert min(eigh(S,eigvals_only=True))>-1e-9
    assert np.max(ef-ep)<1e-8
    nneg=np.sum(eigh(H,eigvals_only=True)<0); assert nneg==np.sum(ef<0)
    if K==0: assert np.max(abs(ef-eth))<1e-8
    j=np.argmin(abs(eth)); return np.array([nneg,j+1,eth[j],ep[j],ef[j],ep[j]-ef[j],np.linalg.norm(S,2),qmin])

if __name__=='__main__':
    phi=(1+sqrt(5))/2; g=log(pi/e); L=2.0
    cases=[('straight',0,0)]
    for name,ang in [('gold',2*pi/phi**2),('sqrt2',2*pi*(sqrt(2)-1)),('rational',2*pi/3)]:
        b=g/ang; D=sqrt(1+2*b*b); K=sqrt(1+b*b)/(b*D); J=1/D
        cases.append((name,K,J))
        if name=='gold': cases.append(('matched_planar',K,0))
    coarse=disk(2,2,32,48); fine=disk(3,3,48,72)
    print('name radius K J Nminus nearindex thin projected schur virtual_shift schur_norm Qmin refined_first6_maxdiff')
    for name,K,J in cases:
        for a in [.0025,.005]:
            c=run(K,J,a,coarse,L,16,64); f=run(K,J,a,fine,L,24,96)
            print(name,a, f'{K:.8g}',f'{J:.8g}',*['%.10g'%v for v in f], '%.3g'%max(abs(c[:6]-f[:6])))
~~~

Actual stdout:
~~~
name radius K J Nminus nearindex thin projected schur virtual_shift schur_norm Qmin refined_first6_maxdiff
straight 0.0025 0 0 0 1 2.7174011 2.7174011 2.7174011 0 9.959626694e-32 1649805.825 1.91e-14
straight 0.005 0 0 0 1 2.7174011 2.7174011 2.7174011 0 3.981902817e-31 412805.1382 1.91e-14
gold 0.0025 16.552399 0.99638302 5 5 -6.56045266 -6.561114697 -6.561114705 8.176282762e-09 0.0002653293619 1649737.483 1.43e-09
gold 0.005 16.552399 0.99638302 5 5 -6.56045266 -6.56310068 -6.563100812 1.313972575e-07 0.004259099693 412737.2533 2.31e-08
matched_planar 0.0025 16.552399 0 5 5 -6.56045266 -6.561125894 -6.561125899 4.718182289e-09 0.0002695411276 1649737.482 1.09e-09
matched_planar 0.005 16.552399 0 5 5 -6.56045266 -6.563145554 -6.56314563 7.585595352e-08 0.004326641693 412737.2495 1.76e-08
sqrt2 0.0025 17.954675 0.99692178 5 6 8.483854755 8.485478815 8.485478795 2.021447187e-08 0.0003048684288 1649725.407 3.24e-09
sqrt2 0.005 17.954675 0.99692178 5 6 8.483854755 8.490359549 8.490359223 3.251613041e-07 0.004897917011 412725.2431 5.23e-08
rational 0.0025 14.436796 0.99525865 4 5 9.829756049 9.830939255 9.830939243 1.211290623e-08 0.0002083574103 1649753.841 1.08e-09
rational 0.005 14.436796 0.99525865 4 5 9.829756049 9.834492718 9.834492523 1.944084786e-07 0.003340749705 412753.5157 1.73e-08
~~~

Interpretation: all counts agree with the corresponding thin scalar counts in these finite cases. Golden virtual shift grows by factor 16.07 when radius doubles (consistent with fourth order); at a=.005 the nongolden sqrt2 shift is 2.47 times golden, and the curvature-matched torsionless shift is 0.577 times golden. Torsion does make a measurable model-dependent difference but no extra negative direction is generated; the projected correction dominates the virtual one. The largest coarse/fine difference among reported near-threshold diagnostics is 5.23e-8, not a rigorous continuum error bound. The matrix Schur norm also depends on longitudinal cutoff and must not be compared as a continuum bound. No actual lab, time-propagation, global tube embedding, CI, prime-log statistic, or new fundamental law established.

Manager handoff / RESUME HERE: P1 OPEN. This completes P-M5 assigned nonplanar Schur test. Retire the low-energy thin-tube torsion/virtual mechanism as a candidate for a distinctive arithmetic spectrum in the tested regime; not a general exclusion of all waveguides. Next single action: investigate a genuinely new physical premise, two disjoint nearby winding guides with evanescent coupling derived from a shared finite barrier and actual spatial separation (rather than P-U2 imposed cosine). Compare golden and non-golden geometry with matched local separation and barrier strength; derive independent coupling bandwidth before any arithmetic comparison. No user notification, no changes to other lane files, protected workflows, physical gates or schedule.


## Physics-first P-U6 — 2026-12-02 00:19 UTC: finite-barrier coupling of interleaved winding guides

Preflight: root AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972; continuity 61459cfddab270c187cf628ed60b84749d290a0c; BOARD 3520c09cd7f586845a98c8ce035ad5ca864e4c39; owned P-U1/P-U5 and prior spiral results, input blob 9b21299b7507ffb5e7cbf95aa0d7e0a15e1edd53. Local AGENTS 404. This follows P-U5's explicit next action, not a new RH-equivalent criterion. Status: exact local slab-model prediction and executed controlled numerical calculation; physical identification OPEN, audit pending. No prime/zeta input, no fitted parameters, no claim of laboratory evidence.

**Hypothesis.** Two interleaved conical spiral waveguides might maintain physical coupling across scales without inserting an artificial cosine drive. Determine the transverse tunnelling strength from a finite material barrier, compare the same geometry and independently measured single-guide decay constant against non-golden and matched-separation controls. A fixed physical width is the starting premise.

Geometry: A(theta)=r0 exp(b theta)(cos theta,sin theta,1), B(theta)=r0 exp(b(theta-pi))(cos theta,sin theta,1), b=log(pi/e)/angle. This is a half-turn relative rotation of the same conical helix. The infinite ideal centerline family is considered for distance; no claim the fixed-width guides extend to the apex without overlap. By screw-dilation symmetry the distance from any A point of radius r to the full B centerline is r*d_b, where
d_b²=min_theta [2(1-z)²+2z(1-cos theta)], z=exp(b(theta-pi)).
The positive minimum exists since the value at theta=0 is below the r'=0 limit, and the curves cannot intersect (equal radii require theta=pi, incompatible with equal azimuth). In the three numerical cases the minimum is located numerically with a grid and local minimization; beyond [-4pi,4pi] the radial lower bound excludes a smaller value. No interval-certified interior minimization is claimed. For finite guides an endpoint may increase the distance. For the slab proxy set the gap g=(r*d_b-2a)/a between two width-2a wells, provided g>0. This uses actual closest centerline separation, but approximates the local transverse geometry by parallel slabs, not the full nonparallel circular 3D tubes. At closest approach the displacement is perpendicular to B tangent; it need not be perpendicular to A tangent. Longitudinal phase matching and adiabatic propagation are additional assumptions, not automatic consequences of this minimum.

**Finite-barrier dynamics.** In units a and hbar²/(2 m a²) use the 1D self-adjoint Schrödinger operator -d²/dx²+V(x) with two identical disjoint width-2 wells at V=0 and V=V0>0 elsewhere, including gap of width g. Physical probability and energy conserved under this time-independent Hamiltonian. No physical time equals log radius. For isolated well ground level E0 let k0=sqrt(E0), c0=sqrt(V0-E0), where 2k0+2 asin(sqrt(E0/V0))=pi. For the double well, parity matching gives the two lowest levels (for the tested V0>=4):
2k+atan(k/r_parity)+atan(k/c)=pi,
k=sqrt(E), c=sqrt(V0-E), r_even=c tanh(cg/2), r_odd=c coth(cg/2).
The equation follows by solving the gap with cosh or sinh and matching the decaying exterior tail after propagation through the well. In these cases the roots are in (0,V0) and unique on the first phase branch. The splitting Delta=Eodd-Eeven is positive. Expansion at the isolated root yields
Delta(g) ~ A exp(-c0 g),  A=4 k0 c0/[V0 F'(E0)], F'(E0)=1/k0+1/(k0 c0).
Indeed r_even/odd=c(1 ∓2 exp(-cg)+O(exp(-2cg))), so their phase corrections are ±2kc/V0 exp(-cg) to first order. The implicit derivative of the isolated phase condition is positive. This is an asymptotic at fixed barrier height, not a fitted exponent.

Independent falsifiable observable: use two straight matched guides to measure c0 and single-well energy, then vary gap; the logarithmic slope of the doublet splitting in the large-gap limit is -c0 in gap/a units. For co-propagating, phase-matched identical modes, with equal constant longitudinal speed v and no derivative coupling/loss, the reduced two-state amplitude evolves under common energy plus off-diagonal physical splitting/2 (up to a sign), so the transfer probability is sin²(Phi/2) with Phi=int Delta_physical ds/(hbar v). This part is conditional on the adiabatic two-mode approximation. The two-mode generator is Hermitian and preserves norm. In conical arc s=r sqrt(1+2b²)/b, set t=log(r/r0). For fixed a, V0 and v,
dPhi/dt ~ [hbar r0 sqrt(1+2b²)/(2 m a² v b)] A exp(t) exp[-c0(d_b r0 exp(t)/a-2)].
Thus remaining accumulated interaction is asymptotically proportional to exp[-c0 d_b r/a]; specifically in the leading model the integral in r is elementary. Log-radius interaction switches off super-exponentially, rather than creating a persistent logarithmic spectrum. All positive power-law growing gaps (with fixed other parameters) share integrability; constant gap does not. Smooth bounded multiplicative gap modulation also cannot restore a non-decaying envelope. A specially tapered width/barrier or new scale-dependent velocity would be additional physics, not a prediction. Pitch-matched local separation gives identical local splitting; full accumulated physical phase may still differ through path length/velocity, as explicitly factored above.

**Executed numerical check.** Local CPU, OPENBLAS_NUM_THREADS=1 python /tmp/urt_pu6.py, exit 0, NumPy/SciPy/mpmath. a/r0=.025, V0=4,9,16 (dimensionless comparison values, not measured constants), log radius t=0,.25,.5,1,2. 65 decimal precision parity roots and 205 bisections; where c0*g>100 use asymptotic only, label exact/asym nan, not a computed exact root. Eight seeded bounded smooth random gap controls preserve endpoints and positive gap; these are prescribed control profiles, not derived random 3D waveguide geometries. Gap growth exponents .8,1,1.2 and constant gap; compare reduced dimensionless integral int exp(t) Delta_asym dt (omit known arc-length factor D/b and physical constants). Code below reproduces actual executed calculations.

~~~python
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import trapezoid
import mpmath as mp
from math import pi,e,sqrt,log
mp.mp.dps=65
phi=(1+sqrt(5))/2
def sep(b):
    def f(t):
        z=np.exp(b*(t-pi)); return 2*(1-z)**2+2*z*(1-np.cos(t))
    grid=np.linspace(-4*pi,4*pi,4097)
    z=f(grid); ids=np.where((z[1:-1]<z[:-2])&(z[1:-1]<z[2:]))[0]+1
    fits=[minimize_scalar(f,bounds=(grid[i-1],grid[i+1]),method='bounded',options={'xatol':1e-14}) for i in ids]
    best=min(fits,key=lambda x:x.fun)
    assert best.fun<min(2*(1-np.exp(-5*pi*b))**2,2*(1-np.exp(3*pi*b))**2)
    return sqrt(best.fun),best.x
def bisect(f,lo,hi):
    for _ in range(205):
        mid=(lo+hi)/2
        if f(mid)>0:hi=mid
        else:lo=mid
    return (lo+hi)/2
def single(V):
    V=mp.mpf(V)
    return bisect(lambda E:2*mp.sqrt(E)+2*mp.asin(mp.sqrt(E/V))-mp.pi,mp.mpf(0),V)
def splitting(V,g):
    V=mp.mpf(V);g=mp.mpf(float(g));E0=single(V);k=mp.sqrt(E0);c=mp.sqrt(V-E0)
    pref=4*k*c/(V*(1/k+1/(k*c)))
    asym=pref*mp.exp(-c*g)
    if c*g>100:return float(asym),float('nan')
    def F(E,odd):
        k=mp.sqrt(E);c=mp.sqrt(V-E);z=mp.tanh(c*g/2)
        r=c/z if odd else c*z
        return 2*k+mp.atan(k/r)+mp.atan(k/c)-mp.pi
    ev=bisect(lambda E:F(E,False),mp.mpf('1e-50'),V-mp.mpf('1e-50'))
    od=bisect(lambda E:F(E,True),mp.mpf('1e-50'),V-mp.mpf('1e-50'))
    delta=od-ev
    assert delta>0
    return float(delta),float(delta/asym)
if __name__=='__main__':
    a=.025
    d={}
    for name,ang in [('gold',2*pi/phi**2),('sqrt2',2*pi*(sqrt(2)-1)),('rational',2*pi/3)]:
        b=log(pi/e)/ang;d[name],theta=sep(b);print('geom',name,'b',b,'d/r',d[name],'theta',theta,'a*kappa at r0',a*sqrt(1+b*b)/(1+2*b*b))
    for V in [4,9,16]:
        E0=single(V); print('single',V,float(E0),float(mp.sqrt(V-E0)))
        for name,dd in d.items():
            for t in [0,.25,.5,1,2]:
                g=dd*np.exp(t)/a-2
                de,ratio=splitting(V,g)
                print('split',V,name,t, 'gap/a',round(g,6),'delta',f'{de:.9g}','exact/asym',f'{ratio:.9g}')
    for n in [1001,2001,4001]:
        t=np.linspace(0,4,n);V=9;E0=single(V);k=mp.sqrt(E0);c=mp.sqrt(V-E0);pref=float(4*k*c/(V*(1/k+1/(k*c))));c=float(c)
        for name,p,d0 in [(name,1,dd) for name,dd in d.items()]+[('matched_sqrt2',1,d['gold']),('sublinear',.8,d['gold']),('superlinear',1.2,d['gold']),('constant',0,d['gold'])]:
            rate=np.exp(t)*pref*np.exp(-c*(d0*np.exp(p*t)/a-2));total=trapezoid(rate,t);m=t>=1
            print('integral',n,name,f'{total:.9g}',f'{trapezoid(rate[m],t[m])/total:.9g}')
    for V in [4,9,16]:
        for g in [1,2,4]:
            de,ratio=splitting(V,g);print('close',V,g,f'{de:.12g}',f'{ratio:.12g}')
    t=np.linspace(0,4,4001);V=9;E0=single(V);k=mp.sqrt(E0);c=mp.sqrt(V-E0);pref=float(4*k*c/(V*(1/k+1/(k*c))));c=float(c)
    for seed in range(8):
        rng=np.random.default_rng(20261202+seed);A=rng.uniform(-1,1,5);A*=.15/sum(abs(A));phase=rng.uniform(0,2*pi,5);j=np.arange(1,6)[:,None]
        modulation=np.sin(pi*t/4)**2*np.sum(A[:,None]*np.sin(j*pi*t/2+phase[:,None]),axis=0)
        rate=np.exp(t)*pref*np.exp(-c*(d['gold']*np.exp(t+modulation)/a-2));m=t>=1;total=trapezoid(rate,t)
        print('random_gap',seed,f'{total:.9g}',f'{trapezoid(rate[m],t[m])/total:.9g}')
~~~

Selected actual stdout: d_b gold .243346711166, sqrt2 .226104711582, rational .274923941328; corresponding closest angular offsets .02068004477,.01772810879,.02674329082 rad. a*kappa at r0 .02486457,.02488471,.02482255. Single-well E0 at V0=4,9,16: 1.060625068218,1.369183037635,1.568388622717; c0=1.714460536665,2.762393339545,3.798896073504. At V0=9:
~~~text
geometry       t=0 splitting     t=.5 splitting   t=1 splitting
gold           6.50315795e-10    1.72817221e-17    5.59290648e-30
sqrt2          4.37046844e-09    3.99710055e-16    9.92553582e-28
rational       1.98520817e-11    5.48592149e-20    4.25182613e-34
~~~
All these displayed values are high-precision parity-root differences, not asymptotic-only extrapolations. At t=2 they are asymptotic only: gold 1.59951958e-84, sqrt2 2.07836495e-78, rational 1.01675896e-95. For all geometry cases where parity roots were computed, exact/asym printed 1 to nine significant digits. At closer gaps g=1,2,4 for V0=4 the exact/asym ratios .998403092282,.99999474652,1.00000037136; V0=9 .999940001073,.999998540191,.999999999966; V0=16 1.00006022415,1.00000000534,1. These are numerical comparisons, not certified interval bounds.

Reduced leading-envelope integral, N=4001; last column fraction accumulated after log radius t=1 through t=4:
~~~text
gold           2.41868050e-11   8.60357017e-21
sqrt2          1.74942187e-10   2.27179273e-19
rational       6.53552198e-13   2.14279608e-23
matched_sqrt2  2.41868050e-11   8.60357017e-21
sublinear .8   3.05065699e-11   5.93424212e-15
superlinear1.2 2.00362993e-11   6.63441410e-28
constant       3.48557265e-08   .967941397
~~~
For N=1001/2001/4001 golden totals 2.42078464e-11/2.41910138e-11/2.41868050e-11, demonstrating quadrature refinement. Random gap totals for seeds 0..7: [2.41738958,2.41486245,2.4217534,2.42603847,2.41637762,2.41511997,2.41312662,2.41653652]e-11; after-t=1 fractions range 1.85414529e-22 to 1.32896066e-19. Golden is not enhanced versus sqrt2; the local matched-separation control is exactly identical by model construction, which diagnoses the source of the difference. The random profiles perturb the later exponentially suppressed region more than the entrance. No claim of independent prime/zero prediction, full circular transverse solution, causal relativistic dynamics, global embedding or CI. No decisive falsification of RH-as-physics.

Manager handoff / RESUME HERE: P1 OPEN. This is a narrow, physically interpretable exclusion of sustained evanescent coupling between fixed-width expanding interleaved guides in the local, phase-matched slab approximation; the finite-barrier mechanism is conventional and not a fundamental discovery. No user notification. Next single action: test independently engineered or self-consistent width/finite-barrier scaling under a fixed material or conserved flux budget, asking whether any physically viable local dynamics can maintain scale-invariant interaction without externally prescribing a logarithmic phase. Compare fixed width/material and non-golden matched-separation controls; if it requires externally prescribed scaling, retire that route. Preserve old research, peer files, gates, protected workflows and schedule.


## Physics-first P-U7 — 2026-12-02 01 UTC: taper/material-budget test, threshold logarithmic waves

Preflight: root AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972; continuity 61459cfddab270c187cf628ed60b84749d290a0c; BOARD 2100a17d0be461ab72791ab14ecd9a8feb80a28a (P-M7 assignment); P-U6 owned input a8d0277fdfa8a1918b17597bfbad2722ea1aee85. Local AGENTS absent (404). Separate physics project, not old Cathedral queue/physical gates. Status: exact statements within explicitly reduced models, local numerical root experiment executed, physical identification OPEN, no empirical or CI validation.

Hypothesis: can material/flux conservation maintain coupling of expanding interleaved winding guides without externally prescribing a log phase? P-U6 found fixed-width finite-barrier overlap switches off. Consider the physically distinct taper a=w r, w=.1 in the numerical proxy (not an empirically fitted width). For P-U6 conical centerlines b=log(pi/e)/angle, D=sqrt(1+2b²), arc coordinate x=D r/b, a=(wb/D)x; g=(d_b/w)-2 is now a constant positive dimensionless gap. Use the local slab parity model as in P-U6, ignoring longitudinal derivative couplings and global embedding; w=.1 also not an asymptotic proof of adiabaticity. Set exterior energy reference zero, attractive wells of physical depth U(x)=U(x0)(x0/x)^p. In units hbar²/(2ma²), scaled barrier V(x)=2ma²U/hbar²=V0 exp((2-p)t), t=log(x/x0), V0=4. The imposed exponent is a diagnostic control, not a law of nature.

1. **Exact antisymmetric mode loss in the slab.** The odd root exists on the first phase branch iff V>Vcrit(g), where kcrit is the unique positive solution
   2 kcrit + atan(g kcrit/2)=pi/2, Vcrit=kcrit².
Proof: the parity phase equation is the P-U6 equation, its terms increase strictly with E (k increasing, c decreasing, c coth(cg/2) increasing in c). At E=V the exterior atan approaches pi/2 and c coth(cg/2) approaches 2/g. Thus the upper endpoint exceeds pi iff the stated strict inequality holds. At equality the exterior decay constant vanishes, not a normalizable bound state. The even root exists for V>0. For p>2, odd guide mode is lost at t_loss=log(V0/Vcrit)/(p-2); beyond that point the two-mode approximation cannot be continued by assigning a fictional bound mode. For p<2 scaled depth grows and the gap in units of decay length grows; P-U6 exponential splitting asymptotic (or the same parity equation with V increasing) suppresses overlap. Only p=2 maintains the same nontrivial scaled transverse doublet in this particular family. That is imposed taper scaling, not emergence from a conserved dynamics.

2. **Finite material excludes a permanent scaled doublet in this geometry.** For a 2D transverse material cross-section of fixed scaled shape, integrated positive contrast per unit length is proportional to a² U(x), with units energy times area; identifying this with material requires a linear local contrast-per-material constitutive assumption. Total contrast budget is proportional to int a² U dx, finite at infinity only for p>3 in the power family. This 2D material count is not the slab's transverse spectral calculation (the slab alone has per-unit-depth contrast proportional to a U, requiring p>2). Either count excludes sustained p=2 under a finite total budget, and every finite-budget power control loses its odd slab mode. A fixed *per-length* contrast supply instead imposes p=2 in 2D, but total supplied material grows without bound. No claim that all waveguides or materials have this constitutive law.

General exact reduced longitudinal obstruction (not just power laws): take any locally bounded nonnegative U with int_{x0}^infty x² U dx finite, a proportional to x, and a scalar effective attractive potential -u(x) satisfying 0<=u<=2mU/hbar², as for a bound transverse eigenvalue measured from zero exterior. Then int x u dx is finite. For a real zero-energy scalar solution psi''+u psi=0, two zeros a0<b0 far enough out are impossible. Integration by parts gives int |psi'|²=int u |psi|²; Cauchy-Schwarz gives |psi(x)|²<=(x-a0) int |psi'|². Choose a0 so int_{a0}^infty x u(x)dx<1. A nonzero solution with these two zeros would contradict the resulting strict inequality. Thus every real zero-energy solution has at most one zero in the far tail. A complex wave may carry current but cannot sustain an unbounded phase winding, since that would force infinitely many zeros in a real component. This rules out indefinitely repeated logarithmic phase in the scalar adiabatic channels under the stated finite total material assumption, including irregular non-power tapers; not a theorem for general time-dependent, coupled or interacting media.

3. **Even externally supplied exact similarity produces a threshold-only log clock.** In the p=2 slab proxy E_even/odd are constant dimensionless transverse levels. In a reduced longitudinal Hamiltonian (neglecting curvature, taper derivative and virtual channel corrections) the effective parity potentials are -hbar² C_j/(2m x²), C_j=(V0-E_j)(D/(bw))². The positive x>=x0 operator with a fixed self-adjoint entrance condition is bounded below (x0>0); time-independent real Hamiltonian conserves probability and energy. For dimensionless longitudinal energy parameter epsilon=2m E_long x0²/hbar², the transformation psi=sqrt(x) f(t) gives the EXACT scalar reduced equation
    f_j''+[epsilon exp(2t)+C_j-1/4]f_j=0.
At E_long=0 and C_j>1/4 the solutions are sqrt(x) exp(+-i sqrt(C_j-1/4) log(x/x0)). Difference frequency is sqrt(C_even-1/4)-sqrt(C_odd-1/4). Each traveling threshold wave carries constant probability current +-hbar sqrt(C_j-1/4)|A_j|²/m, but nonzero current on an infinite guide stores divergent norm (int x dx); threshold scattering needs an explicitly fed open system. Zero longitudinal energy relative to the exterior is a special tuning, not automatically selected by energy conservation. At any E_long>0, inverse-square tail is integrable and ordinary positive-energy free scattering asymptotics follow: e.g. real Prüfer angle for psi''+(k²+C/x²)psi=0 has theta'=k+C sin²(theta)/(k x²), so the tail phase shift changes by at most C/(k x). The two-channel relative excess phase therefore has a finite limit, not a persistent logarithmic winding. At negative E_long, the tail becomes evanescent. No arithmetic labels or zeta information in these equations. At p=2 changing pitch changes C continuously, not a discrete prime spectrum. The rate diagnostic q_even-q_odd with q_j=sqrt(epsilon exp(2t)+C_j-1/4) is exact for epsilon=0, a local phase (WKB) diagnostic only for epsilon>0, NOT an executed propagation solution. Exact positive-energy saturation follows separately from the Prüfer bound.

**Executed local numerical certificate** (JavaScript V8; root bisections 75 iterations, distance grid 8192, ternary local refinement 70 iterations; no interval certification). Results: golden/sqrt2/rational rotation respectively d/r=.243346711166/.226104711582/.274923941328; Vcrit=.502889295585/.543789109552/.440329969807. At V0=4:
geometry   E_even   E_odd   C_even   C_odd   exact zero-E relative phase/log radius
gold       .775925994 1.317693089 89298.6930 74293.1151 26.261275317
sqrt2      .666236755 1.392319682 108468.7186 84844.5801 38.065014855
rational   .899863909 1.216601710 65540.4811 58844.2757 13.430388069
matched sqrt2 gap .775925994 1.317693089 104899.8235 87272.6622 28.462991377

Matched-gap control uses the golden local separation and sqrt2 arc factor, not a claim of a globally realized centerline. The identical local roots isolate the remaining difference as path-length conversion. At p=3.5, log radii of odd mode loss 1.3824530550/1.3303254231/1.4710168419, respectively; golden radius factor exp(1.38245)=3.98466 approximately. Golden p=2.25,2.5,3,3.5,4 loss times 8.29471833,4.14735917,2.07367958,1.38245306,1.03683979. Random bounded log-depth controls at p=3.5, eight seeds (same entrance depth; positive profiles; |d modulation/dt|<=.15) lost the odd mode at [1.38634555,1.37819703,1.36629856,1.37957041,1.39406267,1.37224932,1.42093219,1.39841770]. They are imposed material profiles, not autonomous random systems. Golden local phase diagnostic for epsilon/C_odd=.01 at t=0,1,2,4,6: [26.14232324,25.41877457,21.45904436,4.95102989,.68207905]; at zero energy 26.26127532 at every t. At epsilon/C_odd=1 diagnostic [18.99601213,9.44715874,3.68828434,.50406940,.06823074]. This is not direct flux measurement.

Reproduction (same V8 calculation, print outputs; no dependencies):
~~~javascript
function bisect(f,a,b){if(!(f(a)<=0 && f(b)>=0))throw Error("bracket "+[f(a),f(b)]);for(let i=0;i<75;i++){let m=(a+b)/2;if(f(m)>0)b=m;else a=m;}return (a+b)/2;}
function geom(growth,angle){let b=Math.log(growth)/angle;let f=t=>{let z=Math.exp(b*(t-Math.PI));return 2*(1-z)**2+2*z*(1-Math.cos(t));};let a=-4*Math.PI,c=4*Math.PI,n=8192,h=(c-a)/n,best=Infinity,theta=0;
for(let i=1;i<n;i++){let t=a+i*h;if(f(t)<=f(t-h)&&f(t)<=f(t+h)){let l=t-h,r=t+h;for(let j=0;j<70;j++){let x=(2*l+r)/3,y=(l+2*r)/3;if(f(x)<f(y))r=y;else l=x;}let u=(l+r)/2;if(f(u)<best){best=f(u);theta=u;}}}
if(!(best<Math.min(2*(1-Math.exp(-5*Math.PI*b))**2,2*(1-Math.exp(3*Math.PI*b))**2)))throw Error("range");
return {b,d:Math.sqrt(best),theta};}
function crit(g){let k=bisect(k=>2*k+Math.atan(k*g/2)-Math.PI/2,0,Math.PI/4);return k*k;}
function roots(V,g){let lim=crit(g);let F=(E,odd)=>{let k=Math.sqrt(E),c=Math.sqrt(V-E),t=Math.tanh(c*g/2),r=odd?c/t:c*t;return 2*k+Math.atan(k/r)+Math.atan(k/c)-Math.PI;};let ev=bisect(E=>F(E,false),V*1e-15,V*(1-1e-14));if(V<=lim*(1+1e-10))return [ev,null];let od=bisect(E=>F(E,true),V*1e-15,V*(1-1e-14));if(!(ev<od&&od<V))throw Error("order");return [ev,od];}
const phi=(1+Math.sqrt(5))/2, w=.1,V0=4;
let gs=[["gold",2*Math.PI/phi**2],["sqrt2",2*Math.PI*(Math.sqrt(2)-1)],["rational",2*Math.PI/3]].map(([name,a])=>({name,...geom(Math.PI/Math.E,a)}));
gs.push({...gs[1],name:"matched_sqrt2",d:gs[0].d});
let results=[];
for(let G of gs){let g=G.d/w-2,D=Math.sqrt(1+2*G.b**2),A=(D/(G.b*w))**2;let vcrit=crit(g),[ev,od]=roots(V0,g);let Ce=A*(V0-ev),Co=A*(V0-od);let qe=Math.sqrt(Ce-.25),qo=Math.sqrt(Co-.25);
let rates=[0,.001,.01,1].map(eta=>[eta,...[0,1,2,4,6].map(t=>(Ce-Co)/(Math.sqrt(eta*Co*Math.exp(2*t)+Ce-.25)+Math.sqrt(eta*Co*Math.exp(2*t)+Co-.25)))]);
let loss=[2.25,2.5,3,3.5,4].map(p=>[p,Math.log(V0/vcrit)/(p-2)]);
results.push({name:G.name,b:G.b,d:G.d,g,vcrit,ev,od,Ce,Co,qe,qo,rate:qe-qo,rates,loss});
}
let G=gs[0],g=G.d/w-2;let random=[];
for(let seed=0;seed<8;seed++){let z=20261202+seed;let rng=()=>{z=(Math.imul(z,1664525)+1013904223)>>>0;return z/4294967296;};let a=Array.from({length:4},()=>2*rng()-1),ph=Array.from({length:4},()=>2*Math.PI*rng());let norm=a.reduce((s,v,i)=>s+Math.abs(v)*(i+1),0);a=a.map(v=>.15*v/norm);let m=t=>a.reduce((s,v,i)=>s+v*(Math.cos((i+1)*t+ph[i])-Math.cos(ph[i])),0);let f=t=>Math.log(crit(g)/V0)+1.5*t-m(t);random.push(bisect(f,0,8));}
let samples=[0,.5,1,2,3,4].map(t=>[t,...[1.5,2,2.5,3.5].map(p=>{let V=V0*Math.exp((2-p)*t);let [ev,od]=roots(V,g);return od===null?null:(od-ev)*Math.exp(-2*t);})]);
console.log(JSON.stringify({results,random,samples}));
~~~

Falsifiable narrow prediction: on geometrically similar tapered slab-guide pairs calibrate dimensionless contrast and separation, observe odd bound-mode cutoff at the derived Vcrit while retaining the even mode, and vary entrance energy to separate threshold log winding from ordinary positive-energy saturation. Real tubes require independent transverse-mode calculation, curvature/taper corrections, full propagation and a constitutive material law; no causal relativistic claim for Schrödinger model. This is a scoped retirement of externally maintained passive expanding-guide similarity as a candidate for autonomous arithmetic spectrum (not broad RH-as-physics falsification). No user notification.

Manager handoff / RESUME HERE: P1 OPEN. Fixed-width and scale-similar passive pair routes both excluded as robust autonomous log-spectrum mechanisms in their stated regimes; do not repeat taper/pitch sweeps. Next single action: test an independently motivated nonlinear local self-focusing field in a winding guide (e.g. conservative Kerr envelope with fixed transported norm and transverse virial identity), asking if self-generated width can scale with radius without an externally specified barrier or phase. Distinguish stable self-trapped profiles from collapse/spreading, compare same norm and geometry to non-golden and unconfined controls; do not insert arithmetic energies. Coordinate via current board first to avoid overlap with manager nonlinear continuum lane. No changes to prior evidence, peer files, gates, workflows or schedule.

## Physics-first P-U8 — 2026-12-02 02 UTC: autonomous Kerr centroid/virial and similarity phase

Preflight: AGENTS blob 8db0201da965541e0487d6dd1271e010bdaa0972; continuity 61459cfddab270c187cf628ed60b84749d290a0c; latest board 9b179049b18b19544a0de88bc3c0f664dc9ff40b (P-M8 explicitly assigns conservative Kerr lane); previous P-U7 owned blob a4320082a17b1b164343cea9105c4b12b7e53d64. Prior fixed-width and imposed taper mechanisms failed in their scoped passive guide models. No changes to other project gates or workflows. Status: exact reduced-model statements, local numerical certificate executed, physical identification OPEN. No novel fundamental law claim.

Physical hypothesis: does conservative self-focusing generate a widening, winding, coherent optical tunnel without an imposed barrier/phase? Use homogeneous 2D focusing cubic paraxial NLS in dimensionless propagation distance z=Z/(k0 w0^2) and transverse x=X/w0, field scaled so cubic coefficient is one. This is a standard approximate optical model, not full Maxwell, relativistic causality or physical time. Reference for model scope/nonparaxial collapse arrest: https://doi.org/10.1364/OE.16.013323. No empirical constants or arithmetic spectra inserted. General test equation:
    i psi_z = -Delta psi/2 - |psi|^2 psi - F(z).x psi.
F=0 is autonomous homogeneous medium; nonzero spatially uniform F is an externally supplied linear index-gradient/force control, NOT a self-consistent winding guide or energy-conserving external apparatus. Assume sufficient regularity, decay and finite variance on R^2 before blowup. P=int |psi|^2 conserved even with real F. Canonical transverse momentum p=int Im(conj(psi) grad psi); centroid c=int x |psi|^2/P. Continuity and integration by parts give c'=p/P, p'=P F. The internal cubic pressure integrates to zero in the total momentum. Thus even interacting lobes in an isolated medium cannot make the total centroid follow a curved trajectory. This does not prohibit relative orbital motion, curved beams with extended nonlocalized tails, inhomogeneous media, or curvature of a physical tube.

For q''=F and arbitrary q(0),q'(0), the exact accelerated translation is
    psi(z,x)=exp(i[q'(z).x + chi(z)]) v(z,x-q(z)), chi'=-|q'|^2/2,
where v solves the homogeneous NLS. Substitute directly: q'.grad v terms cancel and remaining scalar terms reduce to chi'+|q'|^2/2=0. Hence ALL relative intensities, widths and relative phases in the accelerated frame are identical to the free problem, for ANY pitch including golden, sqrt2, rational and random smooth. A common forcing can move two interacting lobes but cannot by itself change their internal interference. Lab phase includes common affine phase; lab Hamiltonian has explicit z dependence (external work). Internal H=int (|grad psi|^2-|psi|^4)/2 - |p|^2/(2P) is invariant; this is the comoving Hamiltonian not physical electromagnetic energy.

Centered moment I=int |x-c|^2 |psi|^2. In the comoving frame the continuity equation yields I'=2 int (x-c).Im(conj psi grad psi); differentiating and integrating by parts in two transverse dimensions gives I''=2 int |grad v|^2-2 int |v|^4=4H with centroid at rest. Thus I(z)=I(0)+I'(0)z+2Hz^2. For real Gaussian centered input psi=sqrt(P/pi) exp(-|x|^2/2), I/P=1, I'=0, H/P=1/2-P/(4pi). Negative H implies finite upper bound on existence of a regular finite-variance solution, z<=sqrt(-I0/(2H)), not a continuation through collapse. Positive H entails asymptotic quadratic total variance IF global, but does not prove scattering or exclude a localized core plus radiative tails. H=0 permits constant or linear variance, not automatic radius selection. Width proportional to expanding radius can occur ballistically, without log-clock dynamics. No universal assertion about higher-order or nonlocal Kerr.

A stricter coherent expansion control is the exact 2D cubic lens symmetry: for b(z)=1+u z>0 and tau(z)=int_0^z b(t)^(-2)dt=z/(1+u z),
    psi(z,x)=b^(-1) exp(i b' |x|^2/(2b)) v(tau,x/b).
This follows by differentiating: b^-2 rescales both diffraction and cubic term; residual quadratic potential is proportional to b'' and vanishes. For a stationary homogeneous profile v=exp(i lambda tau)Q (conditional on existence of localized Q), the chirp-removed internal phase is lambda z/(1+u z), with rate lambda/(1+u z)^2; for u>0 it has finite accumulated phase lambda/u. Norm conserved, peak intensity falls as b^-2, rms width grows as b, so coherent widening itself does not yield repeated logarithmic internal rotation. The quadratic spatial chirp is a separate measurable phase and is not generally a log clock either. This construction prescribes initial outward chirp; it does not show dynamical selection or stability of Q, or rule out nonlinear models with extra fields. A log clock would require new dynamics, not a re-labeling of propagation distance.

Executed certificate: Python NumPy FFT split-step Strang, square periodic approximation L=20, N=96 dt=.01 and N=128 dt=.005, 42 completed cases (21 per resolution); local container not CI. Initial conditions real Gaussian P=2,5 or 7, or two overlapping Gaussians at +/-1.5 with total P=4 and relative phase 0 or pi; initial common boost matches q'(0). Gold/sqrt2/rational controls set q=.005[(1+z)exp(i omega log(1+z))-1], omega=2pi alpha/log(pi/e), alpha=phi^-2,sqrt2-1,1/3; random smooth control uses angle 16 log(1+z)+sum c_j sin(j log(1+z)), seeded c_j in [-.15,.15]. These are deliberately forced dimensionless projected paths; not a claim that optical media generate URT curves, or that all controls have equal external work. Free, golden, sqrt2, rational, random compared for single lobes; free/golden/sqrt2 for two lobes. Centered width values at finer resolution (all geometry controls agree to shown precision):
    P=2, z=1:  I/P=1.6816912, analytic 1.681690114
    P=5, z=1:  I/P=1.2042335, analytic 1.204225285
    P=7, z=.35: I/P=.98602661, analytic .986024636; stopped before any collapse/underresolution; no collapse event claimed.
    P=4, phase 0, z=1: I0/P=3.0354637, Iend/P=3.5160886
    P=4, phase pi,z=1: I0/P=3.5150884, Iend/P=4.4236285
The different relative-phase initializations also have different internal H, not an equal-energy phase sweep. Fine max sampled centroid error vs prescribed path 3.04e-5 (coarse 1.22e-4), fine max virial error/P 8.25e-6 (coarse 3.3e-5); fine max internal H drift/P 2.93e-6, norm relative drift <4e-14, edge norm fraction <9e-11, high spectral mass fraction <1.4e-11. Geometry-independent peak differences on sampled grid are finite sampling/translation effects, not evidence of relative intensity changes. Initial ambitious 128/256 batch timed out without a receipt and is not counted; only the two completed reduced batches reported here. No lens-symmetry numeric certificate claimed (analytic substitution only). Standard numerical convergence checks, not interval bounds or lab measurement.

Reproduction: run with OPENBLAS_NUM_THREADS=1 python file.py. This is the same completed batch algorithm; no dependencies beyond NumPy.
~~~python
import numpy as np
from math import pi, e, sqrt, log
def path(name,z):
    a=.005; R=1+z; phi=(1+sqrt(5))/2
    if name=='free':return 0j,0j,0j
    if name=='random':
        rng=np.random.default_rng(20261202); c=rng.uniform(-.15,.15,4); j=np.arange(1,5); t=log(R)
        th=16*t+sum(c*np.sin(j*t)); d=16+sum(c*j*np.cos(j*t)); dd=-sum(c*j*j*np.sin(j*t))
    else:
        alpha={'gold':phi**-2,'sqrt2':sqrt(2)-1,'rational':1/3}[name]; d=2*pi*alpha/log(pi/e); th=d*log(R); dd=0
    u=np.exp(1j*th)
    return a*(R*u-1),a*u*(1+1j*d),a*u*(-d*d+1j*(d+dd))/R
def run(P,name,phase=None,N=128,L=24.,T=1.5,dt0=.005):
    dx=L/N; x=(np.arange(N)-N//2)*dx; X,Y=np.meshgrid(x,x,indexing='ij'); Z=X+1j*Y
    K=2*pi*np.fft.fftfreq(N,dx); K2=K[:,None]**2+K[None,:]**2
    if phase is None:u=np.exp(-(X*X+Y*Y)/2).astype(complex)
    else:u=np.exp(-((X-1.5)**2+Y*Y)/2)+np.exp(1j*phase)*np.exp(-((X+1.5)**2+Y*Y)/2)
    u*=sqrt(P/(dx*dx*np.sum(abs(u)**2))); v=path(name,0)[1];u*=np.exp(1j*(v.real*X+v.imag*Y))
    steps=round(T/dt0);dt=T/steps;D=np.exp(-.5j*dt*K2)
    def obs(u):
        rho=abs(u)**2; M=dx*dx*rho.sum(); c=dx*dx*np.sum(Z*rho)/M; U=np.fft.fft2(u); gradx=np.fft.ifft2(1j*K[:,None]*U); grady=np.fft.ifft2(1j*K[None,:]*U)
        p=dx*dx*np.sum(np.imag(np.conj(u)*gradx)+1j*np.imag(np.conj(u)*grady)); H=.5*dx*dx*(np.sum(abs(gradx)**2+abs(grady)**2)-np.sum(rho*rho))-.5*abs(p)**2/M
        I=dx*dx*np.sum(abs(Z-c)**2*rho); Iprime=2*dx*dx*np.sum((X-c.real)*np.imag(np.conj(u)*gradx)+(Y-c.imag)*np.imag(np.conj(u)*grady))
        edge=dx*dx*np.sum(rho[(abs(X)>L*.4)|(abs(Y)>L*.4)])/M
        hi=np.sum(abs(U)[K2>(.65*pi/dx)**2]**2)/np.sum(abs(U)**2)
        return M,c,p,H,I,Iprime,edge,hi,rho.max()
    M,c,p,H,I,J,*_=obs(u);errI=errC=errH=errM=edge=hi=0.;peak=0.
    for i in range(steps+1):
        z=i*dt
        if i%max(1,steps//30)==0 or i==steps:
            m,cc,pp,h,ii,j,ed,hh,pk=obs(u); q,v,_=path(name,z)
            errI=max(errI,abs(ii-(I+J*z+2*H*z*z))/P);errC=max(errC,abs(cc-c-q));errH=max(errH,abs(h-H)/P);errM=max(errM,abs(m/M-1));edge=max(edge,ed);hi=max(hi,hh);peak=max(peak,pk)
        if i==steps:break
        f=path(name,z+dt/2)[2];V=-(f.real*X+f.imag*Y)
        u*=np.exp(.5j*dt*(abs(u)**2-V));u=np.fft.ifft2(D*np.fft.fft2(u));u*=np.exp(.5j*dt*(abs(u)**2-V))
    print(P,name,phase,N,T,H/P,I/P,ii/P,pk,peak,errI,errC,errH,errM,edge,hi)
    assert errM<1e-10 and edge<1e-5 and hi<.001 and errI<.003 and errC<.0002 and errH<.002
    return ii/P,pk
for N,dt in [(96,.01),(128,.005)]:
    for P,T in [(2,1.),(5,1.),(7,.35)]:
        for name in ['free','gold','sqrt2','rational','random']:
            run(P,name,N=N,L=20,T=T,dt0=dt)
    for phase in [0,pi]:
        for name in ['free','gold','sqrt2']:
            run(4,name,phase=phase,N=N,L=20,T=1,dt0=dt)
~~~

Falsifiable prediction: in the homogeneous paraxial regime, apply common calibrated transverse linear index gradients to matched input beams, remove measured centroid and affine phase, compare centered moments and interference pattern to free propagation. Any systematic pitch-dependent residual beyond model accuracy indicates nonuniform gradient, nonparaxial effects, boundary/medium response or additional physics, not evidence for arithmetic until independently discriminated. No prime or zeta spectrum, no RH implication, no novel empirical discovery. Routine private checkpoint, no user notification.

Manager handoff / RESUME HERE: P1 OPEN; retire homogeneous Kerr/common linear force as a mechanism for autonomous global winding or pitch-selected internal frequencies. Next single action: investigate a dynamical nonlocal transverse refractive-index response from a reciprocal field action (e.g. screened Poisson medium with positive response cost), test whether stable radius and relative orbital motion arise with no externally imposed pitch, and compare against local cubic and repulsive controls at same norm and initial angular momentum. Distinguish total-centroid conservation from relative rotation. Check current board first to avoid overlapping nonlinear continuum lanes. No arithmetic labels, no old project edits, no schedule changes.
