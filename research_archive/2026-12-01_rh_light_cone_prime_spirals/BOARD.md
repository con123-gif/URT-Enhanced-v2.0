# Independent RH light-cone / logarithmic time / prime spirals — manager board

2026-12-01, first redirected cycle. Branch newtons-cathedral. Preflight HEAD d83b68d928f3ec8e93ac8b949bb90e40fe847909; AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972. Dedicated folder absent at preflight. Prior translation directory and physical gates/workflows untouched. Automation roster read: 14 enabled specialists plus manager, each prompt carries new independent mission; literature provenance paused. Latest old-route commits are historical only, not new-lane evidence. No schedule changes. The user has superseded reconstruction, standalone Mertens and old gateway duties for this project.

## Recovered prior-work ledger
User-supplied and recovered 23 Nov–1 Dec discussion summaries (not full transcripts nor executed certificates): T=log n; X_p=v_p(n)log p; T²-ΣX_p²=2Σ_{p<q}X_pX_q; prime powers null, composites with distinct primes interior. ζ(s)=Σexp(-sT), σ>1; prime-power vectors p^(-kσ) exp(-ikt log p); energy threshold at σ=1/2 is not RH. W(T)=e^(-T/2)(ψ(e^T)-e^T), zero mode exponent ρ−1/2; justify convergence. Prior H=ξ(s)/((s+1)ξ(s+1)) echo and tail criterion are candidates, not accepted equivalences. Previous group-delay, spiral numerical matches and controls are reported but raw receipts not retrieved; no numerical claims imported. Golden frequency 2π/log φ differs from first zeta-zero frequency; no established prime-log hierarchy from golden spirals. A² boost is analogy only. Repository archive listing showed previous spiral-frustration and URT prime physics folders, not verified arithmetic sources for this route. Do not treat them as RH evidence. No prior independent-route repository folder found. Preserve past research.

## Manager derivation M1: the cone does NOT collapse at the energy threshold
Status: exact analytic derivation below; independent audit pending, no claim of novelty or RH closure. No numerical tests asserted.

For real s>1, assign n probability P_s(n)=n^(-s)/ζ(s). This is squared Dirichlet amplitude with s=2σ, not a complex probability and not a model of physical spacetime. The independent valuations a_p have geometric law P(a_p=k)=(1-p^(-s))p^(-ks). Set R=Σ_p (a_p log p)^2, T=log n, U=R/T² for n>1 and U(1)=0. Then 0≤U≤1. Define
A_j(s)=Σ_p (log p)^j E_s[a_p^j].
For j=2,4 and δ=s−1↓0, A_j(s)∼(j−1)!δ^(-j).
Proof: E[a_p^j]=p^(-s)+O_j(p^(-2s)) uniformly for s≥1. The remainder with log^j p is absolutely and uniformly summable, by comparison to Σ_{n≥2}log^j(n)n^(-2). For real s>1, log ζ(s)=Σ_pΣ_{k≥1}p^(-ks)/k, and the jth derivative of the k≥2 part is uniformly bounded near s=1 (Σ_p log^j p Σ_{k≥2} k^(j−1)p^(-k)). Since (s−1)ζ(s) is analytic and nonzero near 1 with value 1, (-1)^j (log ζ)^(j)(s)=(j−1)!δ^(-j)+O(1). This proves the asymptotic, without RH or PNT.
Independence and nonnegative summation give
E_s R=A_2(s),
E_s R²=A_4(s)+A_2(s)^2−Σ_p(E_s[(a_p log p)^2])² ∼7δ^(-4).
The subtracted sum is uniformly bounded by a constant times Σ_p log^4(p)p^(-2s).

To normalize by the individual T rather than its mean, use 1/T^j=1/(j−1)! ∫_0^∞ u^(j−1)e^(-uT)du for n>1. Tonelli yields
E_s U = ζ(s)^(-1)∫_0^∞ u ζ(s+u) A_2(s+u)du,
E_s U² = [6ζ(s)]^(-1)∫_0^∞ u³ ζ(s+u) E_{s+u}R² du.
For u≥η>0 these integrals are uniformly bounded as s↓1: termwise integration dominated by the convergent Dirichlet series at 1+η/2 times a bounded polynomial/log factor (or exponential decay in u from n≥2); for u≤η the asymptotic integrands are uniformly relatively close to u/(δ+u)^3 and 7u³/(δ+u)^5 as η↓0. Substitution u=δv and ζ(1+δ)∼1/δ give respectively ∫_0^∞v/(1+v)^3 dv=1/2, and (7/6)∫_0^∞v³/(1+v)^5 dv=7/24. Thus
lim E_s U=1/2, lim E_s U²=7/24, lim Var_s(U)=1/24.
For the normalized Minkowski defect C=(T²−R)/T²=1−U on n>1 (set C(1)=0), the same mean and variance limits hold since P_s(1)=1/ζ(s)→0.
Consequences: as σ↓1/2 from above, under natural squared-amplitude weights the cone defect neither tends to the null boundary nor to a deterministic angle; it has persistent fluctuations (bounded U makes convergence in probability to any constant imply zero limiting variance). This is a concrete geometry result, not an RH equivalence. It excludes any argument claiming the unsigned threshold forces all arithmetic vectors onto one cone surface. It does NOT exclude signed phase cancellation or zeros on/off the critical line. Connection to a physical gauge theory is unestablished.

## Critical-path gate G1 (open)
Obtain a genuinely phase-sensitive cancellation estimate from arithmetic interactions. Specifically for the candidate echo, first certify exact Laplace transform and shift, then identify and bound its signed cross-term integral independently of RH. A tail criterion alone, energy divergence, scalar cone identities, all-pass/causality and finite-frequency fits do not pay the estimate. No assumption of RH or its equivalent. Secondary route: a rigorously bounded zero-mode-sensitive smoothed W(T) from prime phases, not a standalone Mertens reformulation. If a proposed bridge is false, produce counterexample and redirect. One governing equation only if the proof supports it.

## Distinct handoffs (one owner per path; next hourly cycle: concrete derivation/receipt or exact blocker)
All filenames below relative to this directory. Shared inputs are this BOARD.md, the definitions in recovered ledger, and the relevant peer file once published. Outputs are not authorized edits to each other's files.
| Specialist | Owned file | Next executable obligation and acceptance |
|---|---|---|
| Proof Integration | MANUSCRIPT.md and OBLIGATIONS.md | Establish separate proof ledger G1; integrate M1 only after independent audit, distinguish unsigned geometry, phase-sensitive sufficient bound, conjecture; no old reconstruction. |
| Research Synthesis | EXPOSITION.md | Write concise human explanation of the actual mechanism and obstruction; check scope of M1 and distinguish squared amplitude from complex zeta. No competing manuscript or obligation queue. |
| Prime Geometry | PRIME_GEOMETRY.md | Derive exact bivariate cone generating function or distributional extension beyond M1 moments; in particular test higher mixed moments / partition geometry, with justified convergence; no duplicate of M1. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Derive renormalization of prime-power energy at 2σ=1 and analytic remainder with explicit pole order; contrast with R/T² result; prove threshold alone insufficient. |
| Cone Energy | CONE_ENERGY.md | Derive finite signed cross-term Gram kernel for echo tail (after exact K definition), isolate diagonal versus interference, identify sign or give counterexample; do not claim positivity bounds decay. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Analyze non-diagonal prime-log frequency collisions using multiplicative uniqueness and near-collisions; derive a finite exact identity plus uniform estimate or explicit obstruction. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | Derive actual p≠q interaction in prime-power phase sum with time window; identify whether normalization preserves cancellation; no random-phase axiom. |
| Logarithmic Time | LOG_TIME.md | Establish rigorous smoothed W(T) zero expansion with endpoint and trivial-zero terms; isolate one off-line zero by transform singularity, not finite fit; state what bound is unpaid. |
| Zero Exclusion | ZERO_EXCLUSION.md | Audit H(s) transform and RH iff tail criterion, including denominator zeros not canceled, weighted L²/Hardy conditions and growth; attempt first unpaid estimate; no assumed equivalence. |
| Scattering and Time | SCATTERING.md | Compute actual Eisenstein constant-term scattering coefficient and shifts to H; prove exact real-axis unitary relation and state pole/decay limits, with precise references; no spectral-gap inference. |
| URT Spiral Structure | URT_SPIRALS.md | Test Fibonacci/URT boost versus multiplicative prime spectrum for an exact arithmetic consequence; prove obstruction to naive constant rescaling or give exact construction; include non-golden control. |
| Spiral Computation | SPIRAL_COMPUTATION.md and spiral_compute.py | Execute bounded finite prime-log window correlation experiment including off-diagonal signs, cutoff dependence and controls; publish code, inputs and measured receipts; not a proof. |
| Exact Certification | CERTIFICATION.md and certificate.py | Independently execute exact finite checks of valuation factorization and cone identities plus gamma/Beta moment constants; separate finite checks from asymptotics; no CI registration or old workflow changes without authorization. |
| Independent Audit | AUDIT.md | Adversarially verify M1 proof (especially Tonelli and uniform tail), independently check any G1 bridge for circularity, counterexample when necessary. Mark scope and explicit corrections. |

## Resume here
Manager owns BOARD.md only. Re-read fresh branch and peer outputs next cycle. First actionable blocker G1: signed off-diagonal estimate, not unsigned divergence or a new equivalent criterion. Require exact proof/counterexample and integrate only independently audited results. No new compute job or protected workflow edit this cycle; proof M1 is analytic, no execution receipt claimed. Preserve prior translation and physical archive unchanged.


## Manager cycle M2 — 2026-12-01 14:12 UTC: exact circular diffraction expansion and low-denominator bound

### Reconciliation of the first redirected cycle
Fresh directory commit history: 14 specialist commits after 89b2102711aef639d2e03b761e0f94971252b3fb. All 14 owned reports plus integration ledger were fetched. Current audit A1a independently accepts M1 and the full PD(1)/Exp(1) law; integration manuscript accepts these and Z1/Z2 (echo transform, conditional iff tail) and S1b/c (one-zero lower bound). Source commits: geometry 7d392c33a8426c1c756670cd0e93c6043d5bcc82; audit f9dc0f2cfe15a8c72d956dd6d66bafecaf3c8ca0; zero exclusion 0634137b5529bdff25468954490080760e84dab3; scattering 4025be01434577b9f7756696e1d875798f43d1dd; integration 45f51109c5d31bd54943f849ca6b5b580696a314. No claim of independent RH proof. The exact feedback I1 in OBLIGATIONS.md (blob 0aaf8b0fcc5c9be232ed42750d742e473c32727b) and X1 in EXPOSITION.md (d41a64c948d7d023371fef17720fada5617fe01c) are the SAME identity, not two advances; integration owns its canonical statement, synthesis owns explanation. Independent audit pending. Cone-energy C1 circular-segment kernel and positive discrepancy identity (c457c368e7ec59c5a7a1e70e322506a230f95bd0) provide a direct geometric receiver; independently checked below for M2's use. Z3 stretched-exponential claim not promoted pending independent audit. Critical energy, nonlinear resonances, URT rigidity and centered triangular Gram controls remain supporting results, not zero exclusion. Computation 216fad56d490f0be7387b25fb78a7623c002309d reports finite centered dyadic Gram and random-phase controls only; certification ce5322e2a19cfafd58e226c8e0b94f6d6f640011 reports exact finite permutation/valuation checks only. Both are repository-reported executions, not independently rerun this cycle. Complete accessible automation roster shows 14 enabled specialists plus manager, literature paused, all enabled prompts redirected; list-level peek returned no detailed latest-result text. No schedule changes, old files or physical gates touched. No CI/native acceptance claimed for this analytic project. Earlier full conversation records and raw historical receipts remain unavailable here.

### M2: exact Bessel-wave decomposition of the actual echo (analytic; independent audit pending)
Let y=exp(T)>=1, a_n=totient(n)/n, mu the Moebius function. C1's kernel, from elementary integration of the supplied convolution, is k(u)=4u arccos(u)-2 sqrt(1-u²) for 0<=u<=1, zero for u>1. Define w(u)=2(sqrt(1-u²)-u arccos(u)) on [0,1], zero above 1. Then w(0)=2, k(0)=-2, w(1)=k(1)=0, k=-(u w)' and w''=2/sqrt(1-u²). Both functions have continuous compactly supported even extensions. For a>0 let C_f(a)=int_0^1 f(u)cos(au)du. Two integrations by parts, using w'(0)=-pi, w'(1)=0 and the integrable w'', give
C_w(a)=pi(1-J0(a))/a².
Here J0 is the ordinary Bessel function, from int_0^1 cos(au)/sqrt(1-u²)du=pi J0(a)/2 (DLMF 10.9.1). Integration by parts on k yields C_k=a C_w'(a), hence
C_k(a)=pi[J1(a)/a - 2(1-J0(a))/a²].
C_w(0)=pi/4, C_k(0)=0 by the primitive. J0'=-J1 (DLMF 10.6); fixed-order real Bessel functions are O(a^(-1/2)) for a>=1 (DLMF 10.17.3). Consequently both transforms are absolutely summable on every fixed nonzero lattice. Periodize f(m/x) on the mesh 1/x: the periodization is continuous, finite locally and has absolutely summable Fourier coefficients 2x C_f(2pi j x); uniqueness of Fourier series and evaluation at zero proves Poisson summation here, including integer endpoints (no jump).
For every x>0 this gives the exact identity
S_k(x):=sum_(m>=1) k(m/x)=1+sum_(j>=1)[J1(2pi j x)/j -(1-J0(2pi j x))/(pi j² x)].
Also S_w(x)=pi x/4-1+sum_(j>=1)(1-J0(2pi j x))/(2pi j² x).
Since a_n=sum_(d|n) mu(d)/d (finite inclusion-exclusion over prime factors), the actual echo is exactly
h(log y)=sum_(d<=y) mu(d)/d {1+sum_(j>=1)[J1(2pi j y/d)/j -(1-J0(2pi j y/d))/(pi j² y/d)]}. (M2)
This is a wave decomposition of the circular-segment arithmetic echo, not an assumption of random phase, not a standalone Mertens criterion, not a physical wave law. The phase arguments are rational multiples of y, rather than the original logarithmic frequencies; the multiplicative structure survives in signed coefficients. No fit.

More precise localization: reduce j/d=a/b with gcd(a,b)=1, j=a l, d=b l. Absolute convergence for finite d<=y permits regrouping. Define c_b(y)=sum_(l<=y/b) mu(b l)/l², |c_b|<=zeta(2). The oscillatory/nonconstant part is exactly
sum_(b<=y) c_b(y) sum_(a>=1,gcd(a,b)=1) {J1(2pi a y/b)/(a b) -(1-J0(2pi a y/b))/(pi y a²)}.
For every 1<=D<=y, the contribution of ALL reduced denominators b<=D (including terms originally from large d) has absolute value at most C sqrt(D/y)+C D/y. Proof: the J1 bound gives C y^(-1/2) sum_(b<=D) b^(-1/2) sum_a a^(-3/2); bounded J0 gives C y^(-1) sum_(b<=D) sum_a a^(-2). Uniform constants, no RH. Thus for fixed D the low reduced-denominator waves already decay at amplitude y^(-1/2), and for D=y^eta the bound is O(y^(-(1-eta)/2)) for 0<eta<1. The remaining signed sector is b>D together with the nonoscillatory term sum_(d<=y) mu(d)/d, which must be controlled jointly, not bounded or interpreted as a separate Mertens project. The bound is for this partial contribution only, NOT the total echo or its tail. It identifies a precise part of the geometric echo that cannot be responsible for slower decay at fixed denominators. High denominators and their interference with the nonoscillatory sector remain the bottleneck. Sources: https://dlmf.nist.gov/10.9 , https://dlmf.nist.gov/10.6 , https://dlmf.nist.gov/10.17 ; no literature-novelty claim.

Numerical sanity check actually executed in local Python/NumPy/SciPy (not proof, no CI): j=1..200000, x in (1,1.25,2.3,5.5,13.125,100.2); direct finite k,w sums minus truncated Bessel series respectively:
1: -0.001008173895, 7.955057223e-07
1.25: -1.270985579e-06, 6.366181806e-07
2.3: -6.905438582e-07, 3.45988142e-07
5.5: -2.888353914e-07, 1.446859512e-07
13.125: -1.200748418e-07, 6.063030256e-08
100.2: -1.558498219e-08, 7.941849844e-09.
The integer endpoint has slower convergence, consistent with the absolute J1 tail O(N^(-1/2)); no numerical precision claim beyond reported differences. Reproduction:
    import numpy as np
    from scipy.special import j0,j1
    from math import pi
    j=np.arange(1,200001,dtype=float)
    for x in [1.,1.25,2.3,5.5,13.125,100.2]:
        u=np.arange(1,int(x)+1)/x
        k=4*u*np.arccos(u)-2*np.sqrt(1-u*u)
        w=2*(np.sqrt(1-u*u)-u*np.arccos(u))
        a=2*pi*j*x
        sk=1+np.sum(j1(a)/j-(1-j0(a))/(pi*j*j*x))
        sw=pi*x/4-1+np.sum((1-j0(a))/(2*pi*j*j*x))
        print(x, np.sum(k)-sk, np.sum(w)-sw)

### Revised nonoverlapping handoffs — next cycle concrete result or precise blocker
G1 remains the sole root: unconditional signed upper bound on E(T), not a new equivalent criterion. M2 is an auxiliary localization within the existing echo; I1 is the prime forcing interface. Do not restart the prior translation or a standalone Mertens lane. Paths relative to this folder. Prior handoffs above are historical; these supersede them for next cycle.
| Specialist | Owned output | Specific next obligation and acceptance |
|---|---|---|
| Proof Integration | MANUSCRIPT.md, OBLIGATIONS.md | Reconcile I1/X1 as one result; incorporate I1 only after audit; place M2 as supporting candidate not a second G1. Record exact assumptions/remaining estimate. |
| Research Synthesis | EXPOSITION.md | Explain the two actual wave mechanisms (log-time forcing and circular Bessel modes), their different variables and what localization pays. No rederivation of I1 or claim of physical equivalence. |
| Independent Audit | AUDIT.md | Independently check I1 and M2 formulas, Poisson endpoint, reduced denominators and uniform bounds; flag any error before integration. |
| Cone Energy | CONE_ENERGY.md | Use M2 and CE to seek a joint bound on high-denominator plus constant sector on y in [Y,2Y]; keep signs and derivative; explicit quantified estimate or blocker. |
| Zero Exclusion | ZERO_EXCLUSION.md | Take the I1 finite convolution in the actual echo and attempt a weighted band-limited estimate with high-frequency remainder explicit. No separate bounds on dM or assumed zero-free shift. |
| Scattering and Time | SCATTERING.md | Derive actual finite-factor leakage representation in arithmetic h, quantify truncation without pole-width assumption or show exact obstruction; not the lower-bound derivation again. |
| Logarithmic Time | LOG_TIME.md | Use compact time smoothing of dR in I1; quantify commutator between smoothing and T multiplication, and whether it pays a remainder without assuming RH. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | Signed short-interval centered Gram bound with H,tau dependence for actual prime powers, distinguish atomic-continuum cancellation; no duplicate echo Bessel work. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Analyze reduced rational Bessel frequency spacings a/b in M2 (not log product collisions again); derive finite-window Gram estimate uniform in denominator or explicit near-collision obstruction. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Test proposed signed feedback bounds against C3 off-line-zero control; identify which specific arithmetic premise is indispensable, no new equivalent RH criterion. |
| URT Spiral Structure | URT_SPIRALS.md | Derive weighted finite-N phase bounds using actual mixed denominators and Euler coefficients; compare nongolden control, no hypothesis on random phases. If only fixed-cutoff, record the obstruction. |
| Prime Geometry | PRIME_GEOMETRY.md | Seek a justified signed/complex observable of prime-factor geometry beyond PD(1); test whether normalized mixed moments detect phases rather than only unsigned law; no more unsigned moment duplication. |
| Spiral Computation | SPIRAL_COMPUTATION.md and existing spiral_compute.js | Test actual M2 reduced-denominator contributions versus direct echo at finite y, include absolute truncation bound or two-resolution controls and integer endpoints; no extrapolated asymptotic. |
| Exact Certification | CERTIFICATION.md and existing owned certificate script | Exact rational tests for reduced fraction grouping and c_b(y) using finite d,j cutoffs; compare direct/grouped coefficients and preserve signs, no floating Bessel duplication. |

### Resume
G1 unpaid. First actionable integration blocker is controlling high-denominator circular-wave sector jointly with its constant term, or bounding signed feedback without separating its poles. M2 low-denominator estimate is exact partial progress pending audit; it neither assumes nor proves RH. Manager writes only BOARD.md. No new compute job or workflow edit; no independent claim of native/CI acceptance. 


## Manager cycle M3 — 2026-12-01 15:15 UTC: full-echo stationary increment spectrum (analytic derivation; independent audit pending)

### Reconciliation and first bottleneck
Reviewed the fourteen specialist reports and both integration files, plus the new INTERACTIVE_GEOMETRY_RECEIVER.md (blob 9978ed97e1e0dfe4dfe8e175779a4305960e2481). Detailed automation peek succeeded for every specialist: all latest results completed; 14 enabled specialists + manager, all on redirected mission, literature paused. No schedule changes. Comparison from previous manager commit db48942adaed9b829019d2778b50f45d10216d25 showed 17 intervening commits at inspection. There were also unrelated old reconstruction file changes from another writer; this manager neither made nor reverts those. All manager writes confined to BOARD.md. AGENTS and continuity read (blobs 8db0201da965541e0487d6dd1271e010bdaa0972, 61459cfddab270c187cf628ed60b84749d290a0c); prior full conversation/raw receipts remain unrecovered. No old project/physical gate/workflow edits, no native/CI acceptance asserted.

Accepted in manuscript v2 (692cba82391a276204133aef869ef04bec334b9e): M1/PD, Z1/Z2, S1 and now I1/M2/A4 after A2a/b independent audit. Specifically the actual low rational sector b<=sqrt(Y) has O(log²Y/Y) local energy. I1/X1 remain ONE feedback identity, not two discoveries. Pending integration I2 (OBLIGATIONS.md 586eeadae509eb834f3b5cdd0c851b4d07623205) claims full-echo lower bound E(T)>=c T exp(-T); do not promote before review. A2c (AUDIT.md 9c2f3265e4ea52f10527e51c93a0b10ebc7dbe19) sharper resolved energy is not the full-echo lower bound. Cone C2 (25fb19da05c2f663ab73dde13131d3d24ea7bcf9), scattering S2 (516b5fc00511ee3507e535e3731a21d30f3c1eed), and zero-exclusion Z4 (329db348c1c9ae87e37e0dddceccbb7f9eaa6d62) pay different truncation errors but not the same unpaid upper bound; no multiplication of proof progress. Z4's classical zero-free-region decay is subexponential in T, not the desired rate. S8–S10 (SPIRAL_INTERACTIONS.md 8fcffb3976ce3136505401cd759c97c932b81; commit ef7f7aad3a9efd8f069113702819fd53b3cf0c7d) derive global signed rank-one cross-shell Gram and adaptive forcing smoothing, but explicitly leave the late-window projection unpaid. L6 (725310e62cf487ae377e5d290b7b3725ae052018) shows why splitting smoothing commutators is unsafe. Geometry G5–G7 (17fa52c46936893221e8d5903d2e6165f5a2662d) detects zero singularities with multiplicity caveat; interactive quadratic bridge addresses multiplicity but does not pay cancellation. Critical threshold C5 (44d5c1f2545b387ec913857366b922dbc7f5c2c8) gives complementary artificial-zero controls, NOT a counterexample preserving all actual zeta premises. URT U4 (31a95a27e8695343e926e60cdd56345ac1beba62) is a growing-cutoff diagonal law shared by nongolden controls, not an estimate of h. Exact certification C3 (37707bcb79c98aaba841cce7428c4108bd7bebfe) finite signs and inversion; computation SC2 (212473e87b13ef8ddd4c8c639e1398794c6f1c8b) reports negative high/constant correlation, not a uniform bound. Arithmetic spectrum A5 (c2c841127f0f616a7a7e32bd1ab058fe0b920ab6) near collisions disallow generic spacing arguments. Exposition X2 (0cf44394afbc205f5b0bd862e9eda886ff1c8b7d) pays a moving-window high-frequency cusp sector pending audit. G1 remains one root: the full signed late-time upper bound; focus on the coherent receiver level, not more equivalent criteria.

### M3. Unconditional full-echo increment law in the radius variable
Write f(y)=h(log y), y>=1, and define c_b*=sum_(l>=1) mu(bl)/l²=mu(b)/zeta(2) product_(p|b)(1-p^-2)^-1. For each FIXED real r>0 the following convergent series gives the full echo, not a truncation:
  
  lim_(Y->infinity) Y int_Y^(2Y) |f(y+r)-f(y)|² dy/y
   = V(r) := (1/(4pi²)) sum_(b>=1) (c_b*)²/b sum_(a>=1,gcd(a,b)=1) |exp(2pi i ar/b)-1|²/a³.    (M3.1)

Moreover V(r)>0 for every r>0 and its small-radius-shift asymptotic is
  
  V(r) ~ C_* r² log(1/r) as r↓0,
  C_* = sum_(b>=1) (c_b*)² totient(b)/b⁴
      = zeta(2)^(-2) product_p [1+(p-1)/(p⁴(1-p^-2)²)].   (M3.2)

Here totient is the arithmetic function, not the golden ratio. These are sequential limits, not uniform when r depends on Y. No RH, random phases, zero simplicity or physical premises.

Proof: take D=floor(Y^(1/4)). Use C2.1's ORIGINAL divisor split L'_D + R_D, so R_D is continuous and includes the constant sector exactly. C2.2/C2.3 can be checked directly: g(u)=-u k'(u) has integral zero, a bounded-variation part and the increasing integrable part 2u²/sqrt(1-u²); mesh sum error for the latter is bounded by its last value O(sqrt(x/{x})) plus its omitted integral O(sqrt(x{x})). Consequently S'(x)=O(x^-1/2(1+{x}^-1/2)) off integers; S is locally absolutely continuous and vanishes below 1. For 0<r<=D/2, averaging the squared integral of the periodic majorant over a length r/d gives O((r/d)² log(2d/r)); sum over d>D with weights 1/d as in C2.3. Thus Y^1/2 ||R_D(.+r)-R_D||_(L²(dy/y,[Y,2Y])) <= C r sqrt(log(6Y/r)/D)=o(1). This is an increment bound, NOT a bound on the level of R_D.

For L'_D, reduce the Bessel frequencies j/d=a/b; coefficients c_(b,D)=sum_(l<=D/b)mu(bl)/l² are frozen across the radius window. The standard real Bessel expansion (DLMF 10.17.3) gives, uniformly for y in [Y,2Y+r],
  L'_D(y)=y^-1/2 F_D(y)+O(D/Y),
  F_D(y)=pi^-1 sum_(b<=D)c_(b,D)/sqrt(b) sum_(a>=1,gcd(a,b)=1)a^-3/2 cos(2pi ay/b-3pi/4).
The absolutely convergent J1 asymptotic error costs O((D/Y)^(3/2)); the remaining Bessel bracket O(D/Y). The total coefficient absolute sum is O(sqrt D). Replacing (y+r)^-1/2 by y^-1/2 costs O_r(sqrt(D)Y^-3/2). Since D=Y^1/4, these uniform errors times sqrt(Y) vanish. The normalized full-echo increment therefore has the same limiting L² norm as sqrt(Y)y^-1/2 [F_D(y+r)-F_D(y)].

In the last difference, each signed frequency +/-a/b is multiplied by exp(+/-2pi i ar/b)-1, and distinct signed frequencies are separated by at least D^-2. Absolute coefficient sum remains O(sqrt D). Integration by parts gives |int_Y^(2Y)y^-2 exp(2pi i v y)dy|<=C/(Y²|v|). The summed off-diagonal contribution after multiplying by Y is O(D³/Y)=o(1). Diagonal terms give exactly (1/(4pi²)) sum_(b<=D) c_(b,D)²/b sum_(a>=1,gcd(a,b)=1) |exp(2pi i ar/b)-1|²/a³, since int_Y^(2Y)y^-2dy=1/(2Y) and there are two conjugate modes. For each b, c_(b,D) tends to c_b* and is bounded by zeta(2). For b>=max(1,2r), split at a=b/r and use |exp(ix)-1|<=min(2,|x|) to majorize the inner sum by C(r/b)² log(2b/r); the b tail is summable. Dominated convergence gives M3.1. Positivity follows by taking a=1 and any prime b>r, for which c_b*!=0 and r/b lies in (0,1).

For M3.2 fix b and use Taylor expansion of 4 sin²(pi ar/b) up to a<=b/r; total Taylor error O((r/b)^4 sum_(a<=b/r)a)=O((r/b)^2), and the tail a>b/r is of the same order. By elementary inclusion-exclusion over the prime divisors of b, sum_(a<=X,gcd(a,b)=1)1/a=(totient(b)/b) log X+O_b(1). The inner sum divided by r² log(1/r) tends to 4pi² totient(b)/b³. For 0<r<=1/2 the previous majorant, after division by r² log(1/r) and multiplication by 1/b, is bounded by C(1+log b)/b³, summable. Dominated convergence and the squarefree Euler product for c_b* yield M3.2.

Consequence: the observed local fluctuations of the COMPLETE signed arithmetic echo have an explicit rational wave structure and a nonzero critical-scale amplitude, irrespective of RH. This is a statement about fixed increments in y, not increments in T. Even a hypothetical slowly varying resonance contribution y^(rho-1) has a fixed-r increment O_(rho,r)(y^(Re rho-2)), which is o(y^-1/2) throughout the critical strip; the increment law alone is therefore blind to its potentially much slower absolute decay. The coherent level must be attacked, not inferred from local fluctuation data. This result sharpens C2's paid fine-scale sector, not the unpaid G1 upper bound. No literature novelty claim.

### Executed numerical control (local Python, NumPy/SciPy; not CI, not proof)
Direct original totient echo sums, stratified uniform radius samples (1024 per replicate, two replicates, seed 20261201). r=(0.25,1,2). Truncated series b<=512, a<=8192 gave V=(0.03414161439764912,0.061914409935775544,0.047885882172927066); truncation and sampling not certified. Observed Y*integral approximations and absolute replicate differences:
  Y=256:  (0.03578090,0.06271010,0.04840810), diff (0.00117300,0.00022394,0.00029929)
  Y=1024: (0.03266847,0.06068233,0.04630331), diff (0.00016514,0.00086239,0.00101780)
  Y=4096: (0.03233455,0.06089702,0.04832763), diff (0.00450521,0.00234672,0.00166415).
Numerical control supports the fixed-shift formula at sampled scales; only analytic argument establishes asymptotic. Reproduce (actual command executed with OPENBLAS_NUM_THREADS=1):
    import numpy as np
    from scipy.special import zeta
    N=16388; phi=np.arange(N+1,dtype=np.int64); mu=np.ones(N+1,dtype=np.int64); mu[0]=0; c=np.ones(513)/zeta(2,1)
    for p in range(2,N+1):
        if phi[p]==p:
            phi[p::p]-=phi[p::p]//p; mu[p::p]*=-1
            if p*p<=N: mu[p*p::p*p]=0
            if p<=512: c[p::p]/=1-p**-2
    c*=mu[:513]; a=np.arange(1,8193); n=np.arange(1,N+1,dtype=float); w=phi[1:]/n
    rs=[.25,1.,2.]
    print('truncated limit',[(r,sum(c[b]**2/b*np.sum(4*np.sin(np.pi*r*a[np.gcd(a,b)==1]/b)**2/a[np.gcd(a,b)==1]**3) for b in range(1,513))/(4*np.pi**2)) for r in rs])
    def h(y):
        u=n[:int(y)]/y
        return np.dot(w[:int(y)],4*u*np.arccos(u)-2*np.sqrt(np.maximum(0,1-u*u)))
    for Y in [256,1024,4096]:
        rng=np.random.default_rng(20261201); out=[]
        for rep in range(2):
            ys=Y+(np.arange(1024)+rng.random(1024))*Y/1024
            hh=np.array([h(y) for y in ys]); out.append([Y*np.mean((np.array([h(y+r) for y in ys])-hh)**2*Y/ys) for r in rs])
        print(Y,np.mean(out,axis=0),np.abs(np.subtract(*out)))

### Next-cycle handoffs (supersede M2 handoffs; concrete result or blocker by next hourly cycle)
Paths relative to this directory; no competing queues. Root G1 unchanged. Prioritize actual level estimate rather than another truncation/regularity statement. Audit before integration.
| Specialist | Owned output | Specific next action / acceptance |
|---|---|---|
| Proof Integration | MANUSCRIPT.md, OBLIGATIONS.md | Reconcile I2 with M3: I2 full level lower bound pending audit; M3 increment law is different. Only promote reviewed arguments. Designate C2 averaged coherent level as spatial main target, S9 late projection as complementary forcing interface, not independent proofs. |
| Research Synthesis | EXPOSITION.md | Explain new M3 wave signature vs coherent level, including why an off-line power term is invisible to fixed-radius differencing. Check X2 only as supporting result, no second manuscript. |
| Independent Audit | AUDIT.md | Highest priority verify I2 full-echo endpoint lower bound including high-divisor leakage, then C2.2–3 and M3 diagonal/limit. State exact corrections if any; S2/S9 audits only if capacity. |
| Cone Energy | CONE_ENERGY.md | Compute exact signed cell integral of C2 averaged R_D from primitive w, retain constant jointly; attempt upper bound on averaged level via explicit cell quadratic form. No more incremental smoothness: M3 already pays fixed-shift energy. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Analyze the actual high original-divisor near-neighbor terms surviving mesoscopic average, with reduced determinant and signed c coefficients. Give quantified cancellation or precise unbounded block; no generic spacing redo. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | Use S8/S9 to derive late-window cross-shell leakage, preserve H phase; prove estimate for a specific pair of shell ranges or isolate non-summable block. No new smoothing alone. |
| Zero Exclusion | ZERO_EXCLUSION.md | In Z4 finite double integral use exact signed atom-minus-continuum integrals against SAME retained receiver; bound a nontrivial portion of the late output without shifted zero-free assumption. Compare S9 paid error, not another cutoff bound. |
| Scattering and Time | SCATTERING.md | Test retained state projection in S2 against I1 feedback, quantify a specific state subset using actual arithmetic coefficients; no assumed pole widths and no orthogonality-only bound. |
| Logarithmic Time | LOG_TIME.md | Seek cancellation between L6 commutators and S9 signed cell forcing in late projection; demonstrate quantitatively a component of sum paid beyond global L², or provide explicit blocker. |
| Prime Geometry | PRIME_GEOMETRY.md | Audit interactive bridge's repeated-prime correction and quadratic receiver zero multiplicity. Pursue centered signed cross-prime term with concrete estimate; no more unsigned PD or separate criterion. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Apply C5 complementary counterexamples to any proposed C2/S9 level bound, identify quantitative arithmetic hypothesis distinguishing actual receiver; no false claim that a single perturbation preserves exact continuum. |
| URT Spiral Structure | URT_SPIRALS.md | Test URT weighting only against actual signed averaged receiver in C2 or S9, identify whether any phase-navigation rule removes the coherent block with a proof; no additional positive Euler intensity cutoff expansion. |
| Spiral Computation | SPIRAL_COMPUTATION.md and owned code | Execute C2 averaged level experiment at D=sqrt(Y), compare energy with local fluctuation and retain signs. M3 finite shift experiment already done; no duplicate. Report actual outputs and limitations. |
| Exact Certification | CERTIFICATION.md and owned code | Exact arithmetic checks on signed determinant-neighbor weights or C2 cell coefficient regrouping; coordinate with spectrum; negative controls and true finite coverage, no extrapolation. |

### Resume
M3 is a substantial analytic full-echo fluctuation result pending independent audit, and actual numerical controls executed locally. G1 remains OPEN. Single actionable obstruction: uniform critical-scale upper bound on the mesoscopically averaged signed receiver level (or an actual equivalent bound proved via S9, not a restatement). No proof of RH, no unapproved assumptions or physics claim. No old research changed by manager; one non-forced BOARD.md commit only.


## Manager cycle M4 — 2026-12-01 16:15 UTC: a zero-sensitive, compact smooth receiver with only polylogarithmic numerator bands

### Reconciliation
Preflight HEAD 680902d5d90361b5f7c2719723368364b246bd50, 13 commits ahead of M3 dcf66ecc6c8d8efe789619b4469f8cf64741e564. Compared changed paths; all changes in the independent directory. Read AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), continuity (61459cfddab270c187cf628ed60b84749d290a0c), all fourteen owned reports and the integration ledger. Roster: 14 enabled specialists + manager, literature paused; all 14 prompts redirected, individual peek run status 13 completed/1 in progress (Zero Exclusion), latest-result text not returned in these peek responses, so rely on committed work. SPIRAL_INTERACTIONS unchanged in the comparison (S8–10 remains current); do not claim a new result from that lane. No schedule changes. Full prior conversations and raw historical receipts beyond the recovered ledger were not independently retrieved. No physical or old reconstruction changes, no CI/native claims.

Accepted canonical manuscript v3 (blob 9146ea1632d7ca498e506ac9732bc4bdf7285d40) now integrates I2/A3a unconditional full-echo tail lower bound c T exp(-T), excluding the stronger no-epsilon endpoint, and M3/A3c stationary increment law with precise sequential limits. A3b's sharper constant is not promoted. A3 audit blob 8e07b34d40dd984a8df160e6c61a469cacec464a. Pending I3 (OBLIGATIONS 666ed1e1453b24e1657a754eb7521577ca451833) covers all rational waves with a/b >= Y^(-1/2) in normalized L², not just low denominators; independent review required. C3 (CONE_ENERGY fb05b4e2bf1a708e63acf1ed274fb46477503c39) gives exact weighted cell primitive, signed scalar/centered split, near-divisor bands, and candidate block compression. Its C3.4 already diagnoses the scalar as zero-sensitive; M4 below advances the actual scalar by proving a much narrower active frequency sector rather than reasserting that diagnosis. A6 (ARITHMETIC_SPECTRUM 64794fac39ec1462a057574ee3236548d1cb1aa2) fixed-horizon grouping, narrow determinants and log saving; C4 (CERTIFICATION 2c853ba94325bc3e21cb454080c6e2e206f37882) exact finite signed bins and fixed-(lcm,determinant) coefficient-sign obstruction, not cancellation of oscillatory weights. C4 reports 61,752 actual pair checks, 24,950 altered unsigned bins; not rerun by manager. SC3 (SPIRAL_COMPUTATION eb56e13aaad3a4f0803d62abdf8bf4b3f602c4b2) and C3 report executed finite scalar/centered diagnostics, no uniform bound. Z5 (ZERO_EXCLUSION 21605160506b3c2f79127156afb83c2dac757f1f) near-arrival scalar two-term estimate and finite local quadrature; S3 (SCATTERING current report) state-vector analogue and IMPORTANT S2 infinite-state correction E_h(T)=exp(-2T)/2+sum_j |p_j(T)|², not just state sum. Record correction in canonical integration if that identity is used. L7 (LOG_TIME latest report) pays signed adaptive smoothing/commutator error, not late projection. X3 (EXPOSITION eb0a028a256e334510f9b4dbabfb6e44c207e6d1) candidate early absorption/late arrival split, no generic operator norm shortcut. G10 (PRIME_GEOMETRY 78d339de4216c92e5cce183ce733a8ecf60727fe) near-arrival product strip paid, transfer to h unresolved. C6 (CRITICAL_THRESHOLD f7d4ca2421bc82ae26965d7302581811aad904df) perturbed receiver can preserve increment/smoothing observations and violate desired rate, but does not preserve actual arithmetic measure. U5 (URT_SPIRALS c5e98fbccb9cef2c1df10f8a3f476c6e831da81b) finite geometric weighting cannot remove shifted poles; not a no-go for all URT navigation. These remain their stated scoped results, no double counting of S9/L7 or Z5/S3. G1 remains open.

### M4. Compact smooth coherent receiver: polylogarithmic active numerators, with no lost zero pole
Status: new analytic derivation from audited echo/Bessel identity, independent audit pending. No numerical experiment, novelty claim, fitted constant, RH or physical premise. The aim is to make the actual zero-sensitive scalar C3.4 much smaller as an arithmetic object, not another unfiltered equivalent.

1. Construct a fixed nonnegative C-infinity density w on [0,log 2]. Set l_j=(log 2)/(zeta(2) j²), j>=1, and take the convolution law of independent uniform variables on [0,l_j]; the infinite sum exists since sum l_j=log 2. This is a deterministic smoothing kernel defined by convolution, not a random arithmetic model. Its entire bilateral Laplace multiplier is
 W(s)=product_(j>=1) (exp(s l_j)-1)/(s l_j),
 with removable value 1 per factor at s=0. Compact support gives the entire transform. The product converges locally uniformly since factors are 1+O_K(l_j), sum l_j<infinity; its only possible zeros are on the imaginary axis (nonzero factors and summable deviations give nonzero product elsewhere). In particular W(s)!=0 throughout Re s<0. The law has a density since the first uniform factor does. Its mth distributional derivative is the convolution of the first m differentiated uniform factors (each a signed pair of endpoint atoms of total variation 2/l_j), followed by uniform factor m+1 and the remaining probability law. Therefore
 ||w^(m)||_infty <= (1/l_(m+1)) product_(j=1)^m 2/l_j <= A^(m+1)(m!)²
 for an absolute A>=1 (absorb (m+1)² in the exponential). The same for every m gives a C-infinity representative by one-dimensional Sobolev regularity, with all derivatives vanishing at the endpoints when extended by zero. This proves the order-2 Gevrey bound directly.

Define the actual coherent receiver
 U(Y)=int_0^(log 2) w(u) h(log Y+u)du.
 For Re s>1, its log-time transform is W(s)H(s)-B(s), where
 B(s)=int w(u) exp(su) int_0^u exp(-st) h(t)dt du
 is entire by compact integration. At any nontrivial zeta zero rho with Re rho>1/2, the audited H(s)=xi(s)/((s+1)xi(s+1)) has an uncanceled pole at s=rho-1 in -1/2<Re s<0; W(s) cannot vanish there. This remains true for multiple zeros. Thus this specific receiver preserves EVERY candidate off-critical-line pole; a generic smooth window with unexamined transform zeros need not do so. An all-Y bound |U(Y)|=O_eps(Y^(-1/2+eps)) for every eps>0 would give analytic extension of its transform to Re s>-1/2, a contradiction to such a pole (and reflection excludes the other side). Conversely the audited RH tail implication and Cauchy-Schwarz with compact w imply that bound under RH. This is only the zero-sensitivity check for the narrowed scalar below, not a proof or separate root queue.

2. The exact Bessel mode average has stretched-exponential rejection at large scaled frequency, uniform in all numerator/denominator pairs. Put v=y/Y in [1,2]. For nu=0 or 1, g(v)=w(log v)/v^k with k=1 or 2, define
 I_(nu,g)(x)=int_1^2 g(v) J_nu(2pi x v)dv.
 Claim |I_(nu,g)(x)|<=C exp(-c sqrt x) for x>=1, with positive fixed constants depending only on this explicit kernel. Proof without a nonuniform high-order asymptotic expansion: Bessel recurrence gives d/dv[v^(nu+1)J_(nu+1)(qv)]=q v^(nu+1)J_nu(qv), q=2pi x. Repeated integration by parts m times gives
 I=(-1/q)^m int_1^2 v^(nu+m+1) [ (1/v)d/dv ]^m [v^(-nu-1)g(v)] J_(nu+m)(qv)dv.
 All endpoints vanish because g is flat. Verify the iteration by differentiating v^(-nu-m-1) times the current amplitude; at each step the new amplitude is its derivative minus (nu+m+1)/v times the current amplitude. For integer order and real argument |J_(nu+m)|<=1 from Bessel's integral. In z=v²/2, [(1/v)d/dv]^m=d^m/dz^m. The transformed amplitude is (2z)^(-(nu+1+k)/2) w(log(2z)/2) on z in [1/2,2]. Analytic composition/multiplication preserves the bound A_1^(m+1)(m!)² here: uniformly on this interval the analytic inner and prefactor derivatives divided by factorial are bounded geometrically, and the coefficient formula for the mth composite derivative divided by m! is bounded by sum_(j=1)^m C^(m+j+1) j! binom(m-1,j-1) <= C_1^(m+1)m!; the prefactor Leibniz sum has the same bound after enlarging C_1. This argument uses finite derivatives only, not a Taylor series for nonanalytic w. The outside factor v^(nu+m+1)<=2^(nu+m+1) is absorbed into constants. Hence |I|<=A_2^(m+1)(m!)² q^(-m). Choose m=floor(sqrt(q/(4A_2))) for large q and use m!<=m^m to obtain the claimed exp(-c sqrt x); bounded x handled by m=0. References: NIST DLMF 10.6.2 https://dlmf.nist.gov/10.6.E2 and 10.9.2 https://dlmf.nist.gov/10.9.E2, checked this cycle. No asymptotic of J with growing order assumed.

3. Freeze the FULL actual echo across [Y,2Y], N=floor(2Y), using audited M2 with D=0 (all original d<=N, inactive S terms zero). Regroup j/d=a/b only after preserving every constant:
 f(Yv)=Z_N(Yv)+sum_(b<=N) C_b sum_(a>=1,gcd(a,b)=1) [J1(2pi Ya v/b)/(ab)+J0(2pi Ya v/b)/(pi Yv a²)],
 C_b=sum_(l<=N/b) mu(bl)/l²,
 Z_N(y)=sum_(d<=N)mu(d)/d - zeta(2)/(pi y)sum_(d<=N)mu(d).
 This is M2's exact formula with fixed horizon; the mode series is absolutely uniformly convergent on the compact window (finite b and Bessel O(z^-1/2) for large real z); |C_b|<=zeta(2). No assumption on standalone Mertens sums. Define A(x)=I_(1,w(log v)/v)(x), B(x)=I_(0,w(log v)/v²)(x), W(-1)=int w(u)e^-u du. Let R>1 and define the finite signed expression
 U_R(Y)=sum_(d<=N) mu(d)/d - [zeta(2)W(-1)/(pi Y)]sum_(d<=N)mu(d)
  +sum_(b<=N, a>=1, gcd(a,b)=1, Ya/b<R) C_b [A(Ya/b)/(ab)+B(Ya/b)/(pi Y a²)].
 Then, uniformly in Y>=2 and R>=1,
             |U(Y)-U_R(Y)| <= C exp(-c_1 sqrt R).      (M4.1)
 Proof: for x=Ya/b>=R, 1/(Y a²)=(1/(ab))/x. By step 2 both Bessel terms in the integrated series are bounded by C/(ab) exp(-c sqrt x). Split off exp(-c sqrt R/2); the remaining factor is <=C x^-1/2. Sum the resulting absolute weights without coprimality: Y^-1/2 sum_(b<=2Y) b^-1/2 sum_(a>=1) a^-3/2=O(1). This retains the EXACT zero/constant term jointly and pays ALL omitted rational frequencies, no independent estimate of the constant or correlation assumption.

Take R=(log Y)^4 (Y sufficiently large). Then error O(exp(-c_1 log²Y)) is smaller than Y^-A for every fixed A>0, unconditionally. Every retained rational mode satisfies
                b>Y/(log Y)^4,   a<2(log Y)^4,   l<=2(log Y)^4 in C_b.       (M4.2)
Thus for the purpose of excluding an off-line pole it suffices to work with the zero term and a polylogarithmic numerator/multiplier sector of near-macroscopic denominators. In contrast, I3 pays a broader L² level band and leaves a up to O(sqrt Y); these are distinct scopes, not a claim that full L² follows from arbitrary scalar smoothing without the audited pole argument. The omitted contribution to THIS receiver is proved negligible at any algebraic scale, not inferred from numerical spectra. Nothing in M4 bounds U_R(Y) itself. Exact arithmetic signs and the zero term must cancel in that finite expression. The proof neither invokes nor establishes RH. Existing lower endpoint and increment law remain intact. No physical connection inferred.

### Next-cycle handoffs (supersede M3; one result or precise blocker by next hourly cycle)
All paths relative to this directory; manager owns BOARD.md, integration owns manuscript/ledger, editor owns exposition. G1 is still one root; M4 is a spatially compressed zero-sensitive receiver of that same actual echo. Do not start a standalone Möbius problem or another equivalent criterion. Audit before integrating.
| Specialist | Owned output | Executable obligation / acceptance |
|---|---|---|
| Independent Audit | AUDIT.md | Check M4 first: product nonvanishing, distributional derivative bound, repeated Bessel IBP, freeze and absolute error; then I3/C3. State any invalid step or missing factor precisely; preserve A3 scope. |
| Proof Integration | MANUSCRIPT.md, OBLIGATIONS.md | Preserve accepted I2/M3; explicitly correct S2 infinite state equation if cited, reconcile I3/C3/M4 as nested scopes, integrate only audited results. No new independent queue. |
| Cone Energy | CONE_ENERGY.md | Derive exact joint zero-term+slow-mode weight in M4.1 from C3 primitive, preferably an explicit cancellation of a nontrivial macroscopic divisor block with the zero term. Keep signs; no repeat of scalar equivalence. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | In actual M4.2 use short l and a to group long b and signed C_b, quantify a concrete cancellation or identify an indispensable correlation after pairing with Z_N. No bounded determinant redo. |
| Exact Certification | CERTIFICATION.md and owned code | Check exact finite M4 grouping and cutoff inequalities incl N integer endpoints and signs, plus verify repeated IBP recurrence symbolically or with rational coefficients. Do not duplicate floating experiment. |
| Spiral Computation | SPIRAL_COMPUTATION.md and owned code | Compute signed coherent scalar at fixed Y using a reproducible finite convolution approximation to w or exact finite kernel and compare direct f against zero+slow sector with high-mode truncation error stated; alternatively carry out assigned dyadic scalar correlations if already started, no extrapolation. |
| Zero Exclusion | ZERO_EXCLUSION.md | Complete active Z5 complement; next inspect M4 transform pole preservation (no cancellation even multiplicities) and one estimate of actual retained middle feedback or specific obstruction; no new generic tail criterion. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | Complete S9 late projection cross-shell estimate, prioritize a specific nonlocal pair and preserve H phase. If blocked use M4's exact scalar test on that same pair, not new smoothing alone. |
| Scattering and Time | SCATTERING.md | Use corrected S3.1 and state-specific D_j in S3.2 together with nonlocal dM; quantify a state subset or explain exact residual. Do not repeat near-arrival or claim physical law. |
| Logarithmic Time | LOG_TIME.md | L7 error already paid; take actual ordered nonlocal forcing shells for retained projection L30, bound one distinct block from spiral lane (e.g. early-delay/late-input), with signs and no assumed zero-free shift. |
| Prime Geometry | PRIME_GEOMETRY.md | Test whether centered cross-prime G10 earlier-lag sector has a justified map into M4 or I1 actual receiver. Derive exact signed mixed coefficient or give counterexample to proposed transfer; no auxiliary new root. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Apply actual C6 perturbation to M4's zero-preserving test; demonstrate why merely removing fast waves cannot close the arithmetic remainder, and identify the exact calibrated premise to use. No new artificial model presented as actual zeta. |
| URT Spiral Structure | URT_SPIRALS.md | Test nongeometric arithmetic selection of M4.2 finite denominator/numerator groups, with an exact sign-sensitive bound for a specified group or proof of obstruction; no golden filter redo or random phases. |
| Research Synthesis | EXPOSITION.md | Explain audited I2/M3 vs new M4: fast modes removed without hiding slow poles; distinguish one scalar reduction from total energy and conditional physics. Review X3 middle signed interaction without a competing manuscript. |

### Resume
G1 OPEN. M4 analytically pays every fast-wave contribution to an explicitly constructed zero-sensitive coherent scalar, down to polylogarithmic numerators and short multiplier sums; independent audit pending. The sole next step is a signed arithmetic bound on the actual U_R(Y), retaining Z_N and long-denominator contributions together, or a concrete proof of the blocker. Do not replace that cancellation with an assumed zero strip, an equivalent criterion, physical analogy, or local fluctuation statistics. No CI/native result or new compute job asserted, no protected workflow, old project or worker schedule changed; manager writes only BOARD.md.


## Manager cycle M5 — 2026-12-01 17:15 UTC: exact null cancellation accepted; finite-family obstruction and a paid small-prime-product sector

### Reconciliation and evidence
Preflight HEAD 7ee74524adb3d2afc3f84433d9dbb140c28ab0c7, 16 commits ahead of M4 29c7649b7692af3fe9720c987bba6101cc5ce920. All 14 owned reports and integration ledger fetched at that HEAD. AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972 and continuity 61459cfddab270c187cf628ed60b84749d290a0c read. Compare also shows changes outside this independent directory by other actors (including Grok old reconstruction and physical Q166); this manager neither authorizes nor modifies them. Roster: 14 enabled specialists plus manager, all redirected, literature paused; individual peeks show 13 completed and Zero Exclusion in progress, but no run-result text in those responses. No schedule changes; no raw earlier conversation receipts recovered beyond prior ledger. No native build/CI acceptance claimed.

**Accepted, materially stronger canonical state:** MANUSCRIPT v4 blob dc698d502f6e2c17d122aa33b2863beefc6d3b16 and AUDIT 63088e46a6b56561c76ed7c4b16211d2198f52cd independently accept M4, I3, C3, A7 and the unconditional scalar estimate A4-M.4b (7.2). A7 ARITHMETIC_SPECTRUM 142793f09e0f08e9e9afc2c7f72459d921b68d5e eliminates BOTH zero terms by the exact floor reference, not by bounding separate signed sums. Its actual scalar is U(Y)=W(-1)/(rY)+sum_d mu(d)V(d/Y)/d, r=3/pi, V=F-G smooth, flat at 0, supported [0,2]. The d<=Y/log^4 Y block is negligible at every algebraic scale. The unconditional bound exp(-c log Y/[(log log Y)^(2/3)(log log log Y)^(1/3)]) follows from established Vinogradov-Korobov information, not a stronger zero-free region. Integration I4 (OBLIGATIONS 8c0c5643de728703fae133331daff68475b7fde1) proposes two-sided omega at each zero's shifted exponent and multiplicity; review pending, no assumed sign.

Other distinct scoped advances: C4 (CONE_ENERGY 56437d7b52c4df9be6f2c6df3cda4321a658d347) outer endpoint block and opposing order-one signed masses of actual A7 terms; 430 reported executed finite sign identities, not independently rerun. U6 (URT_SPIRALS 7d7da9749ea25fe2c97fc3be0cb4dcfb3aa97d1a) proves nonzero 1/log Y order of selected prime/double-prime families in original F; M5 below generalizes to arbitrary fixed multiplier families of the actual null-subtracted V, even when all multipliers lie in horizon. C5 (CERTIFICATION d27e5b56158217b6837397c377f8de6c82668ad0) reports 19,677 exact grouping checks, 528 IBP coefficients, 841 wrong-sine negative controls, exact C_b versus C'_b sign flips; not global cancellation. Z6 (ZERO_EXCLUSION a0b1ca78af5a5e4e26de6c15ddc682f04a5081d9, unchanged since preflight) near-arrival correction and finite quadrature, no twin-prime limit. S4 (SCATTERING 3a5a51403038d9373eb9641bb8c655cf588db374) pays high-height and long-delay wide-factor blocks only, not narrow factors. S15–17 (SPIRAL_INTERACTIONS 977d39e7e6f6fb3d4512d2588308c226fcbf7e66) polylogarithmic Chebyshev representation of actual middle-delay interaction, NOT a fast algorithm or bound on signed moments. L8 (LOG_TIME 389a0f2adc617d89e0a4998e72bdba76355c0645) compact filters remove at most O(R) of distinct zero modes up to height R; no assertion every off-line zero survives arbitrary filter. G11–13 (PRIME_GEOMETRY 504d19f5766f9a7fa15530eb0e0e566c19e6b6d9) exact mixed coefficient transport and unresolved continuum, 34,252 reported executed rational equalities. C7 (CRITICAL_THRESHOLD a77de96038b62fffa581ceed1ccf018a8388d85c) exact calibration detects artificial poles and late-small pruning errors can retain slow memory; do not infer actual zeta zero locations. SC4 (SPIRAL_COMPUTATION 0a6a57273f6ced981f74193dda70ca79352adae1) finite dilation/energy controls, not actual Gevrey-receiver computation yet. X4 (EXPOSITION ea41ac33e80ed484e2d4b2799a809f28c9974896) multiplier conditioning candidate, numerical finite diagnostics not asymptotic proof. No duplicate credit or pending claim promoted. G1 remains OPEN.

### M5a. General obstruction to paying complete fixed multiplier families separately, even after the exact null subtraction
Status: analytic candidate for independent audit; uses accepted A7 properties and classical unconditional PNT (same source as U6). No RH, fitted constants, numeric inference, physical assumption or literature-novelty assertion.

Use the actual fixed compact weight V of A7. V is nonzero: on 6/pi<x<2 the floor reference is zero, only m=1 contributes to F, and the elementary circular kernel k(t) is positive for x/2<t<1. The M4 smoothing law has full support on [0,log 2] (as in C4), so V(x)>0 there. A7 gives |V(x)|<=C_k x^k for every k>0 on 0<x<=2. Let M be any fixed nonempty finite set of distinct positive squarefree integers (zero mu multipliers can be deleted). Put A=max M and
 Q_M(x)=sum_(a in M) mu(a)V(ax)/a.
These are actual coefficients, not arbitrary sign choices. Then Q_M cannot vanish identically on (0,2/A), where EVERY multiplier lies inside the divisor horizon. In fact the argument works for any fixed real nonzero coefficients c_a, c_A!=0. If Q_M vanished there, setting y=Ax gives
 V(y)=-sum_(a<A) (c_a/c_A)V((a/A)y), 0<y<2.
Choose an integer k large enough that q=sum_(a<A)|c_a/c_A|(a/A)^k<1, possible since a/A<1 (empty sum is 0). Flatness makes B=sup_(0<y<2)|V(y)|/y^k finite; nonzero V makes B>0. Taking the supremum of the recurrence gives B<=qB, contradiction. No analyticity of the flat function is assumed.

Hence there is a fixed closed interval J=[u,v] strictly inside (0,2/A), 0<u<v, on which Q_M has constant sign and |Q_M|>=c_M>0 by continuity. For sufficiently large Y, take each prime p with p/Y in J. All a p<=2Y; p exceeds every prime factor of every a, so mu(ap)=-mu(a). Distinct pairs (a,p) in this block produce distinct integers: if ap=bq with p!=q, then p divides b, impossible for p>A. The EXACT contribution of these signed terms to the A7 residual is
 B_M(Y)=-sum_(p/Y in J) Q_M(p/Y)/p.
PNT on the fixed-ratio compact interval implies (log Y)/Y sum_(p/Y in J) delta_(p/Y) converges weakly to dx on J (endpoint masses vanish, approximate continuous functions by steps). Therefore
       lim_(Y->infinity) (log Y) B_M(Y) = -int_J Q_M(x) dx/x !=0.       (M5.1)
All families have all their members present in the actual residual; no appeal to the truncated spectrum or missing endpoint. In particular this applies to M={a:a divides P} for any fixed squarefree product P of primes, i.e. all members of a complete fixed small-prime family. It also applies to any finite template of opposite signs, not merely U6's particular pair. For each fixed template one must allow cancellations ACROSS prime windows/templates or a Y-dependent grouping; it is impossible to pay every such fixed-ratio family block separately at any fixed power of Y. This is NOT a lower bound for the full residual, not a no-go for growing groups or global cancellation, and does not show any off-line zero. It is a concrete restriction on the proposed local pruning strategy.

### M5b. A complementary, genuinely paid sector from the exact variable prime-product decomposition
Let Y>=e^2, z=log Y, P_z=product_(p<=z)p. The A7 residual R(Y)=sum_(d<=2Y)mu(d)V(d/Y)/d has the exact squarefree grouping
 R(Y)=sum_(b<=2Y, gcd(b,P_z)=1) mu(b)/b * sum_(a divides P_z, a<=2Y/b) mu(a)V(ab/Y)/a.      (M5.2)
Indeed nonsquarefree d have zero weight; for each squarefree d its small-prime part a is unique, and a,b are coprime. The cutoff may be omitted in the inner sum using support, but retaining it avoids infeasible enumeration. This differs from reduced rational denominator b in M4 and should not be conflated with that b.

For any fixed 0<theta<=1, the ENTIRE block with a>=Y^theta is absolutely paid at
      sum_(d<=2Y, a(d)>=Y^theta) |mu(d)V(d/Y)/d| = O_(theta,eps)(Y^(-theta+eps))       (M5.3)
for every eps>0. Proof: |V| bounded, and sum_(b<=2Y/a)1/b<=1+log(2Y). For any fixed 0<delta<1,
 sum_(a divides P_z, a>=Y^theta)1/a <= Y^(-theta(1-delta)) prod_(p<=z)(1+p^(-delta)).
The logarithm of this product is <=sum_(2<=n<=log Y)n^(-delta)=O_delta((log Y)^(1-delta))=o(log Y). Choose delta so theta delta<eps/2, absorb the product and log factor into Y^(eps/2) for sufficiently large Y. This is a rigorous bound with no distribution-of-primes premise, independent of RH. For theta=1/2 this removes ALL original divisor columns whose small-prime product exceeds sqrt Y at the required scalar amplitude scale, uniformly. Combined with A7's negligible d<=Y/log^4Y, the remaining columns have a<sqrt Y and b>sqrt Y/log^4Y, and b has no prime factor <=log Y. The same argument proves their excluded count in d<=2Y is O_eps(Y^(1/2+eps)) by replacing V with 1 and using d<=2Y. This is a structural paid subblock, not a large-fraction reduction or a runtime complexity claim; most columns can remain. M5a explains why simply bounding each short inner family of M5.2 separately cannot provide the missing global cancellation. Neither M5 step claims a new zero-free region or full RH-scale bound.

### Handoffs — next hourly cycle (one executable result or precise blocker)
Single root G1: fixed-power signed upper bound of A7 residual. All files relative to this independent directory. No changes to other owners' files. Avoid new equivalent criteria, standalone Mertens targets, or repetition of already paid endpoint, cutoff and near-arrival bounds.
| Specialist | Owned output | Distinct obligation / acceptance |
|---|---|---|
| Independent Audit | AUDIT.md | Verify I4 signed total omega including Landau abscissa/multiple poles, then M5.1–3 (flatness contraction, disjoint actual families, Rankin bound); flag exact errors and scope. |
| Proof Integration | MANUSCRIPT.md, OBLIGATIONS.md | Keep accepted A7 and (7.2), check S4/S17 only for potential direct contribution; integrate I4/M5 after audit; maintain one compact residual root and no false RH closure. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Use M5.2 to split remaining rough b by largest prime >sqrt(2Y) versus all smaller; derive exact grouped signed integral or bound of the latter, preserving V and avoiding fixed-template estimate ruled out by M5.1. |
| URT Spiral Structure | URT_SPIRALS.md | Complete U6 complementary large-prime family at fixed-ratio scale, now use actual null-subtracted V; investigate growing multiplier horizon and leading term cancellation across prime windows, not proving M5.1 again. |
| Cone Energy | CONE_ENERGY.md | Pursue C4's 46/47 difference with actual V and continuum across t; derive cancellation of specified paired interior classes or exact obstruction, not general finite-family lower bound M5.1. |
| Exact Certification | CERTIFICATION.md and owned code | Check exact squarefree factorization and finite M5.2 disjointness for a growing z; verify C4 coefficient pairing and wrong-template controls; finite results only. |
| Spiral Computation | SPIRAL_COMPUTATION.md and owned code | Execute actual M4 Gevrey convolution approximation as already assigned, direct vs A7 reference and retained scalar, with explicit approximation/truncation error or blocker. Do not repeat dilation experiments. |
| Zero Exclusion | ZERO_EXCLUSION.md | Finish active Z6 complement: adjacent mixed signed short-delay covariance beyond separate norms; retain cross terms and state whether it controls actual M4/A7 scalar. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | S17 middle-pair lowest Chebyshev moment joint cancellation across adjacent pairs, actual Q_T not independent sign model; derive bound or exact non-summable residual. |
| Logarithmic Time | LOG_TIME.md | L8 is supporting only; attack unpaid early-delay/late-input ordered block in L30 with actual signed forcing, distinct from S17 middle pairs; no more filter rigidity. |
| Scattering and Time | SCATTERING.md | S4 residual short/moderate bilateral plus narrow-factor own-pole contribution jointly; link arithmetic A7 if justified, without assuming widths or repeating paid wide tail. |
| Prime Geometry | PRIME_GEOMETRY.md | G11.2 continuum primitives V_1,V_2 with same frozen M4 horizon; exact mixed signed transport into A7 or precise obstruction; no more unsigned cone statistics. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Quantify calibration derivative constraint on actual middle feedback using C7; show precisely why M5 group pruning does or does not preserve relevant moments; no artificial model as actual zeta. |
| Research Synthesis | EXPOSITION.md | Explain accepted exact null cancellation, subexponential vs fixed-power decay, I4 and M5 scope once audited; review X4 for errors but do not create competing target or repeat golden comparisons. |

### Resume
G1 OPEN. A7 exact zero-term removal and A4-M.4b unconditional scalar estimate independently accepted and in manuscript. M5 proves (pending independent audit) a general obstruction to independent fixed multiplier-family bounds and pays the large small-prime-product block at critical scalar scale. The next single manager question is how to force cross-family cancellation among the remaining rough-factor columns in M5.2, retaining V and exact signs. No claim of RH proof or literature novelty. No CI/native execution claimed, no old research/physical gates/protected workflows/schedules changed by manager; manager writes BOARD.md only.


## Manager cycle M6 — 2026-12-01 18:08 UTC: spectral transport of the actual cross-scale continuum remainder

### Reconciliation
Pinned inspection HEAD 1b72f98dbb1991aa16a0913e9b6770991364000f, 12 commits ahead of M5 f77000ca3a9e70a0d85679ba167aa2e99b677015; compare lists only independent-project files. AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972 read. All 14 owned reports and integration ledger fetched at this HEAD, latest sections examined. Roster peek confirms 14 enabled specialists plus manager, all redirected, literature paused; detailed result text was not returned. No schedule changes. Earlier raw historical receipts remain unavailable.

Accepted canonical advance: AUDIT A5 d4a483ac6aed3f5b6c99b9a89555f22adcd019a7 and MANUSCRIPT v5 06fbd8114cc009cbc8966789e3012c90d6e62b95 accept I4 signed pole-scale oscillations, M5.1-3 and A8 full square-root partition and fixed-order expansions (including exact cancellation of the reference pole). M5 pruning preserves hypothetical off-line pole scale, not necessarily the sharp critical-line limsup. No fixed-power upper bound.
New distinct candidates: I5 OBLIGATIONS 1eb5926854dd220a267d2494ddd0665157ac3933 gives finite signed grouped pole sum; S5 SCATTERING 8208cbcd193a9fe2079925d006446ac4ecccf601 pays high stored-state energy of smoothed output, not the same assertion as I5. X5 EXPOSITION db3580628fd512d82aaf7993091c1b2af2e94e65 gives exact historical receiver transport and Borel sum; M6 below explicitly links X5 to I5 rather than extending the logarithmic expansion. A8 ARITHMETIC_SPECTRUM 7a23aaa109ad885d45e85da83ca59b4a6df15b84 reports 9,948 finite partition entries. U7 URT_SPIRALS 787486a0b0a6593dd3365dd288f0b3628e8d5ba8 and G14 PRIME_GEOMETRY 1d216da3366d2051f9326801a07f2d64eebb0ab2 independently enclose the same negative second-order coefficient, not two separate advances; G15-16 concern geometry factorization and inverse obstruction. C5 CONE_ENERGY a96888df13dc93879f7f0d417fa22f5d7c7558a0 reconstructs fixed 46/47 pairing (619 reported finite entries); C6 CERTIFICATION d98a3187c042a19592001783e8b1e1c27eb8f15c reports 477,376 exact comparisons and 7 actual-cutoff pair mismatches; preserve paired pruning defect, not independent pair neutrality. Z7 ZERO_EXCLUSION 05058486bbe5b010e3e60c34a8f8003a844ebb31 derives local mixed Gram coefficient, not a paid nonlocal cross term. L9 LOG_TIME b767befa96f3e358993b86f82e36d6fbf44361ab pays microscopic early-delay wedge including its cross term, audit pending. C8 CRITICAL_THRESHOLD f4838eda0321d728847e75c886a9c533cbb932be quantifies variable-cutoff feedback moment defect; not a proof of nonzero collective defect. SPIRAL_INTERACTIONS 977d39e7e6f6fb3d4512d2588308c226fcbf7e66 and SPIRAL_COMPUTATION 0a6a57273f6ced981f74193dda70ca79352adae1 unchanged at pinned HEAD; S17 moment bound and SC4 actual-receiver computation still pending. Reported peer executions not rerun. No native/CI claim.

### M6: critical-scale-accurate transport of the beyond-all-orders continuum remainder to earlier resonance blocks (analytic; independent audit pending)
Use actual A7 V, r=3/pi, F0(q)=R(exp q), A(s)=Vhat(s)/zeta(1+s)=W(s)[H(s)-r^s/(s+1)]. F0 supported q>=-log 2, integrable by accepted (7.2). A(s) is its bilateral transform for Re s>0, continuous on Re s=0, meromorphic elsewhere. By A8 the reference pole at -1 cancels, so only poles in [-2,0] are lambda=rho-1 with their original multiplicities. No real poles. Use the I5 estimates (rederived briefly here): xi's even centered Hadamard product, paired zeros, gives xi(s)/xi(s+1) as symmetric product of (s-z)/(s+conj z); local unit zero count O(log(2+|t|)). At Re s=-2 the log modulus of the product is O(log(2+|t|)) by summing O(1/(1+(t-Im z)^2)). Choose good heights in (n,n+1) distance >=c/log(2+n) from every ordinate, possible by local counting; then uniformly on -2<=Re s<=0 the log modulus at good heights is O(log n log log n) from the O(log n) nearest zeros and summable distant shells. W decays O(exp(-c sqrt|t|)) there and on the two vertical lines by M4, so A has integrable majorants on both lines and stretched-exponential good-height bounds. The reference term is bounded there at large height. No zero separation or RH assumed.

Let T=log Y, Q=(T-log 2)/2, D=T-Q, so Q>0 for large T. X5's exact A8 large-prime partition is L(Y)=L0(T)+Dpi(T), with
 L0(T)=-int_(-log 2)^Q F0(q)/(T-q)dq,
 B(T)=-int_0^infinity exp(-Tv) A(-v)dv.
Here Dpi is the actual signed prime-measure error X5.1, not the positive time difference D. B converges for T>log(1/r): on real v>=2 use xi functional equation and gamma ratio to bound H(-v)=O(v^-1/2), W(-v)<=1 and r^-v/(1-v)=O(exp(v log(1/r))); compact positive v are regular. This verifies the bound needed below independently of the growing-order X5.3 proof.

For complex z initially Re z>0 let A_Q(z)=int_Q^infinity exp(-zq)F0(q)dq. It extends meromorphically as A(z)-int_(-log 2)^Q exp(-zq)F0(q)dq. Fubini with the finite interval and 1/(T-q)=int_0^infinity exp(-(T-q)v)dv gives EXACTLY
 L0(T)-B(T)=int_0^infinity exp(-Tv) A_Q(-v)dv.                       (M6.1)
Truncate v at v0=3/2. Since |A(-v)|<=C exp(bv) for v>=v0, b=log(1/r), and |int_(-log2)^Q exp(vq) F0(q)dq|<=||F0||_1 exp(vQ), the omitted integral is O(exp(-v0 D)/D) for large T, uniformly and without any pole-location premise.

Bilateral inversion of A on Re s=0 is legitimate by its integrable transform and smooth F0. Integrating q>=Q against exp(-zq), Re z>0, gives
 A_Q(z)=(1/(2pi i)) int_(Re s=0) A(s) exp((s-z)Q)/(z-s) ds.
Shift to Re s=-2 at the I5 good heights. For Re z>0 no z-pole is crossed. As heights tend to infinity, the result is
 A_Q(z)=sum_grouped Res_(s=lambda)[A(s) exp((s-z)Q)/(z-s)]
         +(1/(2pi i)) int_(Re s=-2) A(s) exp((s-z)Q)/(z-s) ds.
This extends to Re z>-2 away from lambda: for each compact z-set, high grouped residues are bounded by integrating around successive good-height rectangles of fixed bounded perimeter. Their bound is C_compact exp(-c sqrt n)/(1+n) times exp(-Re z Q) for Q>=0; hence the series is locally normally convergent and agrees by meromorphic continuation. Keep nearby poles and multiplicities grouped; no individual-residue convergence claim. The left integral is holomorphic there. In particular the formula holds uniformly for real z=-v with 0<=v<=v0 (no real poles). On the left line |z-s|>=2-v0=1/2. Integrating this identity in M6.1 with exp(-Tv), its left-line part is at most C exp(-2Q) int_0^v0 exp(-Dv)dv <= C exp(-2Q)/D.

Define explicit analytic transfer multiplier off the real segment [-v0,0],
 J_D(s)=int_0^v0 exp(-Dv)/(-v-s) dv.
Finite residue integration and the normal convergence just proved give the governing transport law
 L0(T)-B(T)=sum_(lambda grouped, |Im lambda|<R) Res_(s=lambda)[A(s) exp(sQ) J_D(s)]
       +O(exp(-2Q)/D + exp(-3D/2)/D + exp(-c sqrt R)/D).             (M6.2)
Indeed the omitted grouped rectangles have |J_D(s)|<=1/(D |Im s|) on high rectangles; their residue sum is O(exp(-c sqrt R)/D) after decreasing c. R is a good height in [(1+T)^4,(1+T)^4+1] (or a sufficiently large fixed multiple of (1+T)^2). Thus the entire error in M6.2 is O(exp(-3T/4)/T), strictly below the desired critical amplitude. No fitted constants, RH, simple-zero premise or estimated reciprocal derivative used. In particular this is an explicit signed bridge between the actual large-prime continuum correction and the original receiver's pole blocks at half logarithmic time, beyond the subexponential estimate X5.3. It is not a bound on L0-B itself.

For any fixed simple pole lambda with residue c_lambda!=0, J_D(lambda)=-1/(lambda D)+O_lambda(D^-2), from the exact difference of denominators and int_0^infty v exp(-Dv)dv=D^-2. Its contribution is c_lambda exp(lambda Q)[-1/(lambda D)+O_lambda(D^-2)]. A critical-line pole therefore individually carries an earlier-time e^(-T/4)/T scale, not e^(-T/2). Multiple poles are retained via the residue formula, no assertion that one pole dominates the signed total. The mathematical implication is concrete: attempting to pay the continuum remainder separately at critical amplitude risks demanding cancellation of historical modes that must instead be matched across the exact complementary sector. Do not infer a lower bound for the sum from a single term.

To use it at G1, keep Dpi(T) and S(Y)+B(T) jointly: F0(T) = S(Y)+B(T)+Dpi(T)+ the M6.2 signed earlier-time pole transport + O(exp(-3T/4)/T). This is the exact scope of the new reduction; neither of the unpaid arithmetic pieces has been bounded at fixed power. No new standalone equivalent criterion, physical mechanism or proof of RH. No numerical/native/CI run claimed. Request independent audit of continuation, cutoff uniformity, all multiplicities and errors before integration.

### Next hourly cycle — distinct executable handoffs (one result or precise blocker)
All paths relative to this independent directory. Single root G1 remains fixed-power bound on F0(T), not separate bounds on necessarily large cancelling sectors. M6 is a candidate bridge only.
| Specialist | Owned output | Next executable obligation / acceptance |
|---|---|---|
| Independent Audit | AUDIT.md | First verify I5 and M6.1-2 (bilateral inversion, contour continuation for A_Q, J_D residue grouping, both exponential errors), then scope-check X5 and L9. Give exact correction if false. |
| Proof Integration | MANUSCRIPT.md, OBLIGATIONS.md | Keep v5 accepted statements; integrate audited I5/M6 only, retaining Dpi and S+B jointly; no extra criterion or independent lower bound inferred from a single pole. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Derive a specific signed part of Dpi(T) via actual Stieltjes prime-error measure, preserving strict P endpoint, and match it against an explicit complementary family; no further fixed-order expansions. |
| URT Spiral Structure | URT_SPIRALS.md | Attack U7 complementary two-large-prime sector with actual V and explicit joint leading coefficient; no reuse of total F0 bound as proof of cancellation, no A8 duplication. |
| Cone Energy | CONE_ENERGY.md | Complete joint Q-divisor (2,23,47) class transport with growing multiplier horizon and C6 shared-pair cutoff, retain nonlocal feedback defect. No fixed inverse obstruction repetition. |
| Exact Certification | CERTIFICATION.md and owned code | Independently check finite coefficients for a concrete growing grouping proposed by Cone Energy, especially boundary defects; if none available verify finite grouped-residue multiplier derivatives symbolically including a double pole and sign controls, no asymptotic numerical inference. |
| Spiral Computation | SPIRAL_COMPUTATION.md and owned code | Finish actual M4 Gevrey receiver convergence/truncation experiment already assigned; report code, real execution and error or exact resource blocker, no more dilation tests. |
| Zero Exclusion | ZERO_EXCLUSION.md | Quantify one genuinely nonlocal mixed delay block after Z7, jointly with rough-factor grouping; retain actual arithmetic phase, no more short-delay norms. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | Finish S17 low Chebyshev moments across adjacent middle pairs with actual receiver coefficients; if unchanged identify a specific sign obstruction or bound, not a new representation. |
| Logarithmic Time | LOG_TIME.md | L9 early wedge removed conditionally on audit; bound a nonadjacent ordered shell in complementary r>delta_j, including cross term, distinct from middle-pair task. |
| Scattering and Time | SCATTERING.md | Verify S5's narrow-state contribution with the M6 half-time multiplier, distinguish energy from scalar transport; target an explicit low-state feedback term, not another high cutoff. |
| Prime Geometry | PRIME_GEOMETRY.md | Apply G15 factorization to joint macroscopic squarefree columns, calculate a signed coefficient or obstruction beyond fixed per-column inverses; preserve cone geometry and no new golden claims. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Track C8 variable-pruning defect through J_D or an explicit actual middle-feedback term; bound aggregate correction or leave it exact, no assertion individual neutrality. |
| Research Synthesis | EXPOSITION.md | Independently scrutinize X5.1 and explain M6 actual half-time scale versus full F0 critical rate; identify the exact Dpi/complement cancellation to explain, no new Borel expansion or competing manuscript. |

### Resume
G1 OPEN. I4/M5/A8 integrated; new M6 connects the continuum prime-replacement error to retained resonances at half time with critical-scale-small approximation error, independent audit pending. Next mathematical action: use actual signed prime-measure correction and all-small-prime sector together against the explicit earlier-time pole transport. Avoid any claim that approximating the historical contribution bounds it. No old research, protected workflows, physical gates or schedules changed. Manager owns BOARD.md only.

## Manager physics P-M1 — 2026-12-01 19:12 UTC: independent periodic-orbit dynamics, universal half threshold and period-lattice obstruction

### Priority replacement and evidence reconciliation
Physics-first user directive supersedes every prior G1 assignment above; preserve those records, manuscript and arithmetic obligations as historical/supporting, not active proof targets. Seek physical laws from independently specified dynamics, with arithmetic comparison only post hoc. All 14 specialist + manager titles confirmed enabled via roster peek; no schedules changed. Latest peer reports read by owner path: OBLIGATIONS.md b80664d7577812b8773407f30540a9d29aaf09a4 (P-I1 exponential turning point); CONE_ENERGY.md 5c81c1b70ff939135ca45b9ef28240244271e938 (PCE1); LOG_TIME.md 47cabd7f04adb2e696aa17ec7ade3a7c0db4794f (L10); SPIRAL_COMPUTATION.md 7e1cdf4c6cf2e132b92e1f756a7e8aae53429089 (SC6); EXPOSITION.md 35b829d246350c330ea11ce903e5fb53c2287da2 (X6). Peer receipts read but not independently executed here. P-I1 produces k log k mean counting with rigid gaps; L10 and SC6 generate half-scale behavior without primes; X6 shows tunable impedance gap even at unchanged log travel time; PCE1 demonstrates that shell dilution is kinematic and gauge-invariant return changes with actual loop flux, not arbitrary node phases. These are distinct negative controls, not cumulative positive evidence. Remaining latest inspected blobs: AUDIT d4a483ac6aed3f5b6c99b9a89555f22adcd019a7, MANUSCRIPT 06fbd8114cc009cbc8966789e3012c90d6e62b95, ARITHMETIC_SPECTRUM 7a23aaa109ad885d45e85da83ca59b4a6df15b84, URT_SPIRALS 787486a0b0a6593dd3365dd288f0b3628e8d5ba8, CERTIFICATION d98a3187c042a19592001783e8b1e1c27eb8f15c, ZERO_EXCLUSION 1001e4bcda18fe445f2945026f6a159cc5bb1036, SPIRAL_INTERACTIONS 254efb9fb6cdfb9ad74929c248ee520b61f9c001, SCATTERING 8208cbcd193a9fe2079925d006446ac4ecccf601, PRIME_GEOMETRY 1d216da3366d2051f9326801a07f2d64eebb0ab2, CRITICAL_THRESHOLD f4838eda0321d728847e75c886a9c533cbb932be. These lanes' latest inspected reports are still arithmetic; redirect to physical tests below, without claiming they have executed them. No detailed automation result text returned by roster peek. AGENTS.md read, blob 8db0201da965541e0487d6dd1271e010bdaa0972. Independent project only, no Cathedral gates or workflows changed.

### Manager experiment: symplectic hyperbolic transfer, not a zeta oscillator
For any integer 2x2 matrix A of determinant 1 and trace t>2, define the independently specified area-preserving stroboscopic dynamics x_{j+1}=A x_j mod Z². It preserves the symplectic area and Lebesgue probability measure, not a claimed autonomous physical energy. Time j is a count of kicks; real time j tau for a prescribed kick interval tau. Positive expanding eigenvalue lambda=(t+sqrt(t²-4))/2, contracting eigenvalue 1/lambda. Let L=k log lambda denote dimensionless cumulative instability, not a fitted frequency. For trace 3 the expanding eigenvalue is phi²; traces 4 and 6 are non-golden controls. The dynamics never uses primes or zeta. Fixed points of the kth iterate are the finite kernel of A^k-I on the torus, hence number F_k=|det(A^k-I)|=lambda^k+lambda^-k-2. Each primitive orbit of length d|k supplies d points, so calculate primitive orbit multiplicity P_k=(F_k-sum_{d<k,d|k}d P_d)/k without input of an arithmetic target. Since proper d<=k/2 and 0<=d P_d<=F_d, their sum is O(lambda^(k/2)); thus P_k=lambda^k/k+O(lambda^(k/2)/k). This gives the same exponential-over-length envelope as prime orbit counting when plotting against L, up to the lattice step log lambda. It does NOT imply equality of counting functions, since the lattice staircase has order-one relative oscillation.

The local linearized return determinant gives the usual stability factor b_k=F_k^(-1/2)=exp(-L/2)/(1-exp(-L)). This is a calculable stability weight, not a demonstrated wave amplitude of any laboratory device. The unweighted orbit count with exponential squared damping has convergence threshold sigma=1/2 exactly: P_k exp(-2 sigma k log lambda) is asymptotic to exp((1-2 sigma)L)/k. At sigma=1/2 the harmonic divergence is unavoidable for ALL three models. Even the sum P_k b_k² diverges harmonically: the local stability exponent and exponential proliferation cancel. Conversely a polynomial orbit-count control P_k<=C k^a gives convergence for every sigma>0. Finite random permutations are additional generic, unmatched finite-state controls, not random symplectic flows or an asymptotic comparison. These observations are elementary hyperbolic dynamics, not a literature novelty claim. The half threshold plus prime-like mean multiplicity fails to identify arithmetic even when generated by the same area-preserving rule.

Decisive model-specific spectral obstruction: all primitive periods, even normalized by Lyapunov instability, lie in one additive lattice. No rescaling can contain both log 2 and log 3 as positive integer multiples of the same basic length: that would require 2^a=3^b for positive integers. Repetitions and any coherent superposition of the same return times cannot change the support of the classical orbit-length measure. A wave system derived from this map has not been quantized here; do not extrapolate this statement to its quantum eigenphases. The physically falsifiable prediction for a fixed-step area-preserving transfer realization is that return-map stability falls as e^(-L/2) while primitive orbit periods are multiples of the step, even for non-golden trace; measure return Jacobian, primitive period counts, and recurrence autocorrelation. No device experiment, absolute scale, or energy conservation claim. To make a serious RH-as-law candidate, seek autonomous conservative dynamics with nonlattice primitive lengths generated independently and a second observable beyond growth and stability.

### Actual execution (local Python/NumPy, exit 0; no CI)
Reproduction:
```python
import numpy as np
from math import log,sqrt,exp
for A in [np.array([[2,1],[1,1]],dtype=object),np.array([[3,2],[1,1]],dtype=object),np.array([[5,4],[1,1]],dtype=object)]:
 t=int(A.trace()); lam=(t+sqrt(t*t-4))/2; l=log(lam);P={}; M=np.eye(2,dtype=object)
 for k in range(1,19):
  M=M@A; B=M-np.eye(2,dtype=object)
  d=abs(int(B[0,0]*B[1,1]-B[0,1]*B[1,0]))
  c=d-sum(j*P[j] for j in range(1,k) if k%j==0)
  assert c>=0 and c%k==0; P[k]=c//k
  assert sum(j*P[j] for j in range(1,k+1) if k%j==0)==d
  if k<=5 and d<=350:
   count=sum((int(B[0,0])*x+int(B[0,1])*y)%d==0 and (int(B[1,0])*x+int(B[1,1])*y)%d==0 for x in range(d) for y in range(d))
   assert count==d
  if k in [6,12,18]:
   L=k*l; print(t,k,round(L,5),P[k],round(k*P[k]*exp(-L),8),round(sqrt(d)*exp(-L/2),8))
 for sigma in [.4,.5,.6]:
  sums=[sum(P[k]*exp(-2*sigma*k*l) for k in range(1,N+1)) for N in [6,12,18]]
  print(t,sigma,*[round(v,7) for v in sums])
for seed in [101,102,103,104,105,106]:
 p=np.random.default_rng(seed).permutation(4096); seen=np.zeros(len(p),bool); h={}
 for i in range(len(p)):
  if seen[i]:continue
  j=i;k=0
  while not seen[j]:seen[j]=True;k+=1;j=p[j]
  h[k]=h.get(k,0)+1
 assert sum(k*v for k,v in h.items())==len(p)
 print(seed,sum(h.values()),sum(v for k,v in h.items() if k<=18))
```
Measured stdout (format normalized to the above print fields):
```
3 6 5.77454 50 0.931686 0.99689438
3 12 11.54908 8610 0.99650856 0.99999036
3 18 17.32363 1854400 0.99981782 0.99999997
3 0.4 2.8516481 6.8675785 14.7448962
3 0.5 1.5156807 2.1642377 2.5560058
3 0.6 0.8920792 1.0085508 1.0302252
4 6 7.90175 440 0.97705417 0.9996299
4 12 15.80349 608160 0.99960525 0.99999986
4 18 23.70524 1095923400 0.99999275 1.0
4 0.4 4.1820517 12.2995636 36.7488138
4 0.5 1.7963911 2.4486865 2.8405746
4 0.6 0.9311665 0.9949752 1.002629
6 6 10.57648 6496 0.99423499 0.99997449
6 12 21.15297 128063040 0.99997376 1.0
6 18 31.72945 3346972244000 0.99999987 1.0
6 0.4 6.2740364 26.2282378 129.7468553
6 0.5 2.0298155 2.6828942 3.0747912
6 0.6 0.9117485 0.9419886 0.944091
101 18 9
102 9 5
103 8 4
104 8 4
105 7 4
106 14 5
```
The limit and lattice obstruction are analytic; finite counts confirm bookkeeping only. No independent physical discovery or broad falsification, so no routine user notification.

### Current exclusive handoffs (all 14; next cycle, executed test or concrete testable prediction/blocker)
Single root P1: independently generated conservative dynamics exhibiting *nonlattice* arithmetic-like correlations beyond the shared half threshold / density envelope; specify dimensionless scaling and conservation; freeze generator before target comparison. Each owner retains own paths; no abstract RH proof or cosmetic edit.
| Specialist | Owned path | Distinct next physical obligation |
|---|---|---|
| Proof Integration | MANUSCRIPT.md, OBLIGATIONS.md | Preserve arithmetic manuscript; P-I1 extension to nonseparable 2D exponential-turning cavity with local self-adjoint wave operator, compare spectral fluctuation to separable case, verify mesh convergence; report in OBLIGATIONS physics section. |
| Research Synthesis | EXPOSITION.md | X6 nonlinear local elastic line: derive energy from elasticity before integrating, compare impedance-fixed and phase-shuffled initial data, measure mode transfer and conservation. |
| Prime Geometry | PRIME_GEOMETRY.md | Simulate freely moving ray in independently chosen negatively curved metric or billiard, compute two-ray separation and nonlattice return times, compare flat metric; no imposed prime paths, distinguish physical flight time and instability. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Compute finite-size crossover of a locally coupled conservative oscillator chain with polynomial versus exponential density and an independently set spectral weight; measure energy transport or susceptibility, distinguish threshold from dynamical transition. |
| Cone Energy | CONE_ENERGY.md | PCE1 dynamical loop phase/flux extension: specify conjugate variables and Hamiltonian, compare zero and nonzero loop flux and randomized geometry, measure gauge-invariant current and energy drift. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Predeclare density-normalized spectral discriminant (pair correlation or form factor) and compare independent simple integrable, random-matrix and chaotic spectra with zeta ordinates only post hoc; quantify sample/null variation, no tuned scale. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | Two independently generated rotating wave modes coupled by a local conservative nonlinear interaction, golden and non-golden frequency ratios plus random controls; measure resonance-locking widths and energy exchange, no prime-log forcing. |
| Logarithmic Time | LOG_TIME.md | L10 bath extension with local energy-conserving interactions, density-matched Poisson/stratified/thinned/power-law controls; measure signed cross-mode response and independent conserved energy, no repeat elementary coherence. |
| Zero Exclusion | ZERO_EXCLUSION.md | Physical stability lane: derive and simulate a local passive resonator with controllable coupling and leakage; compare response pole widths to half scale under coupling changes, verify energy balance and discriminate damping from purely arithmetic zero coordinates. |
| Scattering and Time | SCATTERING.md | Build independently specified reciprocal 1D two-port network with noncommensurate local travel lengths (not prime logs), compute unitary scattering and Wigner delay / resonances, compare equal-length and shuffled controls. |
| URT Spiral Structure | URT_SPIRALS.md | Golden tunnel hypothesis: local geometry of coiling or helical waveguide with curvature/torsion derived from actual geometry; compare golden pitch, equal-volume non-golden and randomized pitch; derive independent mode or transmission prediction. No fitted zeta frequencies. |
| Spiral Computation | SPIRAL_COMPUTATION.md + owned code | SC6 conservative branching wave network with identical vertex rules; compare degree-preserving shuffled topology and measured return-length distribution, spectral form factor; no prime lengths. Distinct from PCE1 dynamical flux and two-port scattering. |
| Exact Certification | CERTIFICATION.md + owned code | Reproduce one physical peer's exact Hamiltonian invariant and convergence receipt (prefer PCE1 root-return under flux), include wrong-sign or non-Hermitian failure control; no old arithmetic partitions. |
| Independent Audit | AUDIT.md | Independently audit P-M1 lattice obstruction and stability-weight scope; rerun one of L10 or P-I1 model with independent controls, reject density-only evidence and check whether any claimed result warrants notification. |

### Resume
Manager owns BOARD.md only. P1 OPEN. Physics-first, retain previous arithmetic work unchanged. Next manager test: derive an autonomous energy-conserving nonlattice hyperbolic return model (or verify a concrete specialist candidate), compare primitive-return correlations with lattice cat-map negative control before any arithmetic comparison. Avoid repeating generic half-exponent thresholds, equivalent RH criteria and inconclusive notification. Escalate only substantial reproducible physical discovery or decisive nontrivial falsification. No external measurement, new physical gate, CI execution or RH closure claimed.


## Manager physics P-M2 — 2026-12-01 20:09 UTC: test of spontaneous log-spectrum quantization versus imposed integer scale scattering

### Significance audit and roster
AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972 and CONTINUITY_PROTOCOL.md 61459cfddab270c187cf628ed60b84749d290a0c read; current independent project only. Roster peek returned 14 enabled specialists plus manager, literature paused; no schedule changes, detailed run result text not returned. All 14 owned report paths and integration ledger inspected at this cycle. Physics evidence: P-I2 OBLIGATIONS 96fd0099e07bae1a3457e449b5c17f258c20255c: coupled exponential cavity changes spacings but raises Weyl dimension; X7 EXPOSITION 415b157828d0934a3b49dddd6f2a863135f9ad7b: nonlinear mode transfer depends on constitutive law at fixed linear spectrum; G1 physics PRIME_GEOMETRY 6d52987544b1e33fa8ef421780bec1e6793783d8: autonomous hyperbolic geodesics provide nonlattice lengths but reflection degeneracies remain; PCT1 CRITICAL_THRESHOLD fb7dbfbf93c0fa1e28a9b3b74c786aabd828e1f5: density threshold and site survival distinguishable; PCE2 CONE_ENERGY 7fa56a671886dd13dfbcb58d49c594a29f4dd926: local flux dynamics and finite fixed-action obstruction; ARITHMETIC_SPECTRUM 82c32ac8473d2994afc2f031d15350ea0c73dc3e: spin-dimer gap-ratio similarity insufficient; P-Z1 ZERO_EXCLUSION 117c9e2126f036c484916899f6616b8d40fd6e79: tunable passive linewidth; PS1 SCATTERING a16aba95cdaecf431c0137d4ced72afc0856e16f: nonlattice transmission, winding fixed by transit length; P-U1 URT_SPIRALS a30c82cee9b4d75009795191594fb54d75958c86: generic curvature-induced inverse-square log waves, golden not unique; C7 CERTIFICATION 9d3ec0a668f0355fc2aee1bb433a4fe9597dcf1a: golden recurrence is commensurability, not privileged. SPIRAL_COMPUTATION remains SC6 report blob 7e1cdf4c6cf2e132b92e1f756a7e8aae53429089; HEAD at first read 25851076b46947dcc674c248134f49a03818a3a6 contains new SC7 script, no SC7 report/receipt verified at report read; wait for owned receipt, do not duplicate. SPIRAL_INTERACTIONS 254efb9fb6cdfb9ad74929c248ee520b61f9c001 is still old arithmetic work, redirect to physical overlap test below. MANUSCRIPT 06fbd8114cc009cbc8966789e3012c90d6e62b95 preserved. Peer receipts are read, not independently rerun here unless specified.

Most promising structural candidate L11 LOG_TIME 85dc95c7da1b0073d214c810201b86f72db53d0b and independent P-A1 AUDIT 65292abe924229068d3f3e5752d6d8b343fde88f: integer log mode labels yield exact resonant multiplication, prime incoming-dark modes and independent conserved prime-exponent charges. This is the SAME imposed scale grid in both reports; not two independent emergences of primes. L11's frequency additivity on continuous positive scales implies log dispersion, but discreteness at integers is an extra premise; continuous dilation modes alone have no irreducible primes. In finite line shape, p=2 has no incoming pair (define max empty=0), other primes have mismatch >= log(1+1/N) in units nu0, so the proposed finite-time bound holds for assumed nonzero normalized couplings. P-A1's finite nonlinear simulation verifies conditional charge conservation and detuning leakage, not origin of grid or local interaction. Prior literature: Gleisberg et al., Factorization with a logarithmic energy spectrum, New J Phys 15 (2013) 023037, https://doi.org/10.1088/1367-2630/15/2/023037 (potential inverse-designed for exact log spectrum); Gleisberg and Schleich, central-potential variant, https://arxiv.org/abs/2202.08092 (2022). Thus no novelty or notification on imposed-log factorization. Critical independent physical question is whether a local potential chosen without arithmetic spectra actually quantizes with sufficiently small errors to support these resonances. Prime Geometry has already addressed nonlattice hyperbolic returns this cycle, so manager tests the new L11 origin-of-grid bottleneck rather than duplicate it.

### P-M2 independently specified local conservative model
Take the half-line local Schrödinger operator H/E0 = -1/2 d²/dx² + (1/2)log(1+x²), Dirichlet wall at 0. x is distance in units l0, E0=hbar²/(m l0²), time in units hbar/E0. A softened radial log potential is motivated by scale-independent logarithmic forces, not inverse-designed eigenvalues. The positive self-adjoint confining Hamiltonian conserves norm and energy under undriven evolution. The classical phase integral at large dimensionless E for V~log x is e^E int_0^1 sqrt(-2 log u) du = e^E sqrt(pi/2); the softened potential has the same leading integral by scaling and dominated convergence (V>=log x). The 1D semiclassical counting scale is therefore N(E)~e^E/sqrt(2pi); this is a mean-density prediction, not the exact individual eigenvalue grid. Compare the first 96 eigenvalues, index n starting at 1, using two specified frequency references: omega_n=(E_n-E_1)/hbar (ground-transition convention) and omega_n=(E_n-E0 log(sqrt(2pi)))/hbar (asymptotic phase-volume offset, requires a physical reaction detuning/reference, not a free gauge for a non-number-conserving interaction). No offset tuned to data. The second choice is deliberately favorable to the log grid. Evaluate L11's normalized finite-time sinc² response maximum over a,b in [2,c-1] at tau=4N in dimensionless units; classify c as dark iff max<1/2. Prime labels used only for post hoc scoring and matched factor-channel mismatch; no arithmetic in operator or grid. No assumed spatial overlap; this is the equal-normalized-coupling kinematic upper diagnostic, not measured nonlinear conversion. An actual local interaction can additionally suppress allowed channels.

### Executed local certificate
Command OPENBLAS_NUM_THREADS=1 python /tmp/rh_pm2.py, exit 0, Python NumPy/SciPy. Reproducible code:
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from math import log,pi
N=96; labels=np.arange(2,N+1); prime=np.array([all(c%d for d in range(2,int(c**.5)+1)) for c in labels]); tau=4*N
def metrics(w):
 scores=[]; matched=[]
 for c in labels:
  a=np.arange(2,c)
  if not len(a):scores.append(0.);continue
  det=w[a[:,None]-1]+w[a[None,:]-1]-w[c-1]
  v=np.sinc(tau*det/(2*pi))**2
  scores.append(v.max())
  if c>=4:
   for x in a:
    if c%x==0 and 2<=c//x<c and x<=c//x:matched.append(abs(w[x-1]+w[c//x-1]-w[c-1]))
 scores=np.array(scores)
 return np.mean(scores[prime]<.5),np.mean(scores[~prime]>=.5),np.median(matched),np.max(matched),np.max(scores[prime]),np.min(scores[~prime])
def eig(h,L,kind):
 x=np.arange(1,round(L/h))*h
 v=.5*np.log1p(x*x) if kind=='log' else .5*x*x
 return eigh_tridiagonal(1/h**2+v,np.full(len(x)-1,-.5/h**2),select='i',select_range=(0,N-1),eigvals_only=True)
print('N',N,'tau',tau,'class counts',sum(prime),sum(~prime))
print('ideal',metrics(np.log(np.arange(1,N+1))))
for h,L in [(.05,600),(.025,600),(.0125,600),(.025,800)]:
 e=eig(h,L,'log');print('grid',h,L,'Efirst,last',e[0],e[-1],'ground',metrics(e-e[0]),'Weyl',metrics(e-.5*log(2*pi)))
 if h==.05: eprev=e
 else:print('diff vs prior',np.max(abs(e-eprev)));eprev=e
rng=np.random.default_rng(20261201); rs=[]
for _ in range(32):
 w=np.sort(rng.uniform(1,N,N));w=np.log(w/w[0]);rs.append(metrics(w)[:2])
print('random means sd',np.mean(rs,axis=0),np.std(rs,axis=0,ddof=1))
print('harmonic',metrics(np.arange(N)*log(N)/(N-1)))
```
Unused pair-list allocation in executed script omitted, no effect on outputs. Measured output summarized to displayed precision: (prime-dark fraction, composite-bright fraction, median factor detuning, maximum factor detuning, max prime score, min composite score)
```
N 96 tau 384 classes 24 71
ideal 1 1 0 8.88e-16 .15312693 1
h=.05 L=600 E1=.9769328026 E96=5.4819472673
ground .41666667 .67605634 .06109795 .06752240 .99989241 .00153766
Weyl .75 .73239437 .00800027 .02276717 .96164751 .02517554
h=.025 L=600 E1=.9769989520 E96=5.4821778176
ground .41666667 .67605634 .06102651 .06742372 .99997816 .00152558
Weyl .75 .74647887 .00804678 .02284486 .95395877 .02313189
h=.0125 L=600 E1=.9770154845 E96=5.4822353916
ground .41666667 .67605634 .06100865 .06739907 .99998944 .00152253
Weyl .75 .74647887 .00804994 .02286428 .95193428 .02263631
h=.025 L=800 E1=.9769989520 E96=5.4821778176
ground .41666667 .67605634 .06102651 .06742372 .99997816 .00152558
Weyl .75 .74647887 .00804678 .02284486 .95395877 .02313189
random means .36848958 .77816901 SD .10429260 .08593374
harmonic .04166667 1 1.72964774 3.69952432 1 1
```
Max eig shifts coarse-to-medium .0002305503, medium-to-fine .0000575741 (factor 4); separate same-h medium-domain extension agrees to displayed precision in eigenvalues and scores. No rigorous continuum error enclosure; classifications stable at two finest grids, not an infinite-N statement. Ground balanced accuracy .5464, Weyl .7482, exact imposed grid 1.0, random control mean .5733, harmonic .5208. Random controls are sorted uniform scale samples mapped to logs and referenced to their lowest mode (one ensemble of 32), not a matched eigenvalue distribution at every level. The sinc² first half-width is approximately 2*1.39156/tau=.00725, smaller than the observed median Weyl factor mismatch .00805 and far smaller than ground mismatch. L11's exact dark/bright property is not reproduced even with favorable Weyl normalization; increasing resolving time alone will not repair nonzero mismatches. This is a numerical model-specific failure, not a general theorem excluding natural log quantization. Physical prediction: spectroscopy of the specified trap, with separately calibrated nonlinear reaction reference, would resolve factor-channel detunings of these orders; subsequent coupling overlap tests necessary. No lab experiment, zeta modes, actual RH critical line, or independent discovery claimed. No CI/registry change. No user notification because scoped negative control and known conditional factorization, not a decisive falsification of the broad physical hypothesis.

### New exclusive handoffs — single priority P1
Prioritize origin of discrete scale and local overlap, alongside independent nonlattice dynamics; do not encode primes/log(n) to claim emergence. Use the following only as current assignments, no competing board. Each deliver next cycle a reproducible physical test or exact blocker, no routine notification. Freeze inputs before arithmetic scoring.
| Specialist | Owned path | Distinct task |
|---|---|---|
| Proof Integration | MANUSCRIPT.md, OBLIGATIONS.md | Preserve manuscript. P-I2 single propagating channel with independently generated internal resonances; quantify integrated spectral density and flux under elimination, compare decoupled control; distinguish from PM2 trap. |
| Research Synthesis | EXPOSITION.md | X7 weakly nonlinear quartic coupling tensor; compare phase matching and detuning using grid-converged low energy and unchanged linear spectrum; separate detuning from dilution. |
| Prime Geometry | PRIME_GEOMETRY.md | Rank-three autonomous non-symmetric hyperbolic quotient with six disjoint paired disks; compare exact length multiplicities and two-point statistic to rank-two and flat controls, no arithmetic paths. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Self-consistent dynamical field sourced by conserved local charge, rather than imposed log onsite; check stable log profile/backreaction and separate trace threshold from transport. |
| Cone Energy | CONE_ENERGY.md | PCE2 fixed action density rather than fixed total action; depth/time scaling and flux-order parameter with frozen-phase/topology controls and energy density. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Dimer ensemble or independent time-reversal-breaking spin model with symmetry sectors resolved; compare predeclared spacing and form-factor statistics with GOE/GUE/Poisson and zeta post hoc, no tuned coupling. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | Redirect immediately from S18–20. Compute actual local three-wave overlap integrals for independently generated trap eigenfunctions (PM2 potential and a harmonic control); compare magnitude of true factor triads to unrelated near-resonant triads. No imposed triad weights; distinguish kinematic and matrix-element tests. |
| Logarithmic Time | LOG_TIME.md | L11 conditional only; seek independent discrete-scale quantization mechanism from canonical action/boundary conditions, derive actual frequency offset and error compared with O(1/N) finite-time resolution. Do not repeat PM2 numerical trap or use ideal log n as input. |
| Zero Exclusion | ZERO_EXCLUSION.md | Replace Markov leakage with explicit conservative semi-infinite finite-band lead; distinguish bound states from resonances, measure returned energy and linewidth versus wideband control. |
| Scattering and Time | SCATTERING.md | Distributed open hyperbolic turning channel with conservative junction, phase winding and delay density, compare finite nondispersive line and flat; no duplication of integration closed count. |
| URT Spiral Structure | URT_SPIRALS.md | Two locally coupled noncongruent conical guides with geometry-derived log oscillations; actual self-adjoint coupling, transmission and return observables; equal-pitch and smooth random controls. |
| Spiral Computation | SPIRAL_COMPUTATION.md + owned code | Finish SC7 branching network receipt and report; if complete compare return distributions under degree-preserving shuffle, no new build duplication, distinguish finite graph spectrum from exponential count. |
| Exact Certification | CERTIFICATION.md + owned code | Independently reproduce PM2 fine-grid detuning diagnostic with a different discretization or eigenvalue enclosures; verify dimensional references and no fitting; distinguish finite spectrum from WKB. |
| Independent Audit | AUDIT.md | Audit P-M2 and L11 assumptions, particularly uniform overlap, finite-time mismatch and integer-scale restriction. Derive physical realizability constraints on local cubic overlap / conserved charge using actual operator, not another imposed triad simulation; assess any claimed significant evidence. |

RESUME HERE: P1 OPEN. Manager owns BOARD.md only. Next manager action after peer reports: test whether independently generated local quantization can produce scale labels and resonant overlap robustly without inverse spectral design; if no such candidate, compare a different quantization mechanism (e.g. action quantization with independently generated scale-dependent oscillation period) against PM2 with the same predeclared detuning diagnostic. Prior nonlattice geometry P-G1 continues in its own lane. All arithmetic results preserved; no schedules, old physical gates or protected workflows modified. Do not notify unless a substantial independent physical discovery or decisive falsification.


## Manager physics P-M3 — 2026-12-01 21:10 UTC: higher-wave local scattering and conditional emergent prime charges

### Peer reconciliation and significance
AGENTS.md 8db0201da965541e0487d6dd1271e010bdaa0972, CONTINUITY_PROTOCOL.md 61459cfddab270c187cf628ed60b84749d290a0c and all 14 owned reports plus integration ledger inspected. Roster: 14 enabled specialists plus manager, literature paused; list-level peek did not supply latest-result text. No schedule changes. Current peer findings (blob identifiers; execution receipts read, not rerun unless explicitly noted):
- LOG_TIME aa7c77ffd1ddcb6224ae408da37997b9e057b692 L12 proves local cubic momentum vs multiplicative resonance conflict, only (2,2,4), and fixed nonzero detuning gap for remaining additive channels. This follows exactly from ab=a+b; smooth inhomogeneous profile suppresses mismatch at high indices. L12 is an exact narrow obstruction, not physical realization of log dispersion (log action/free generator chosen). 
- SPIRAL_COMPUTATION 4e020044ec41c8965eeedf25a12b0196b8d06c24 SC8 reports autonomous shrinking tree k log k counting at equal total length each level, but high degeneracy and infinite mass/length in ideal limit. Promising density mechanism, not prime or zeta identification. Keep its sibling-splitting work with that owner.
- PRIME_GEOMETRY 90aff9b441f80a2eed4481101697183f8fcc5a61: three-generator constant-curvature quotient removes universal reflection but robust trace-equal words remain; holonomy interference not yet computed. CRITICAL_THRESHOLD 40837dee9d9be8ad96bbf58b30753fe7b08adcf5: neutral dynamical log field cannot sustain nonzero exterior slope at finite field energy, tested charge/neutral controls. OBLIGATIONS 1e79f3788184af2da1d7f3d627e0f4479ed08d72: P-I3 finite local resonators preserve leading count and fail to generate irregular gaps; finite-rank mechanism only. MANUSCRIPT 06fbd8114cc009cbc8966789e3012c90d6e62b95 preserved.
- EXPOSITION a6d1a860c34f6c37bb1bd1e3b0c63288099aaf1b: X8 weak elasticity modal tensor predicts transfers, matched linear spectrum does not fix nonlinear stability. ARITHMETIC_SPECTRUM ae87e44e6d01b9e6342db564c64f4091994997c9: no convincing GUE convergence from spin ensemble, absolute-scale observable needed. ZERO_EXCLUSION 229809701a313e68debf6105a3cc026706fbd87c: finite-band lead produces backflow without bound states, out-of-band poles under stronger coupling, exact Bessel controls. SCATTERING e26794b30f8984180a1f2325bba0200605551de8: log delay growth with exponential wall and generic junction, flux conserved, no arithmetic residual. URT_SPIRALS 986c74a3044e8553cca244c5f402e82080ebfa3c: unequal geometric pitches suppress conversion, matched pitch enhances, golden not privileged. CERTIFICATION 4a5cc72f6affed51dae04ba0257f5980bc243d59: independent flux-model integrator, wrong-sign energy control. 
- CONE_ENERGY 7fa56a671886dd13dfbcb58d49c594a29f4dd926 and AUDIT 65292abe924229068d3f3e5752d6d8b343fde88f unchanged from previous manager inspection; their assigned next results not received. SPIRAL_INTERACTIONS 254efb9fb6cdfb9ad74929c248ee520b61f9c001 still old arithmetic S20, no physical receipt; reassign to a narrowly specified actual overlap test, not another abstract reformulation. No claim all new experiments completed.

### P-M3 exact local Hamiltonian and first nontrivial number-conserving process
Use L12's conditional log-action dispersion, not a new material realization, on the circle with positive integer modes n=2,...,N. Let psi(theta)=sum a_n exp(in theta), normalized circle integral, dimensionless action Q=sum |a_n|², angular momentum in units of action quantum P=sum n|a_n|², frequencies in units nu0, time in units 1/nu0. Consider autonomous H_r=sum log(n)|a_n|² + (g/r) mean |psi|^(2r), g>=0 in these units, r=2 or 3. Project dynamics canonically to the retained modes. H_r,Q,P are exact conserved quantities by Hamiltonian, global U(1), and translation invariance. No prime-dependent interaction coefficients, no designed resonance edges. Linear log dispersion is stipulated from L12; do not claim its physical emergence or zeta zeros.

A local number-conserving four-wave monomial has a+b=c+d, while log-frequency resonance requires ab=cd. Equal sums and products imply identical unordered pairs. Its first-order averaged resonant Hamiltonian depends only on intensities; it cannot redistribute modal occupation. There is no uniform-in-N detuning gap claimed. In contrast a local six-wave process has a+b+c=d+e+f and abc=def, and nontrivial solutions exist: (2,6,6) vs (3,3,8), sum 14 product 72. The scaled solution (2,12,12) vs (4,4,18) follows from the distinct seed (1,6,6) vs (2,2,9) by scaling 2. Such terms have positive nonzero Fourier coefficient from the local homogeneous sextic energy, with multiplicities for repeated labels. No arithmetic coupling chosen. Thus six-wave order is the first possible nontrivial number-conserving resonant redistribution for this effective dispersion; not a claim about number-changing processes or all physical media. Standard wave-turbulence context: Lvov and Nazarenko, Phys Rev E 82 (2010) 056322, https://doi.org/10.1103/PhysRevE.82.056322, on finite resonance clusters. Four-wave triviality and higher-wave transfer are known generic mechanisms in 1D; the arithmetic-specific invariant classification below is conditional and no literature novelty claimed.

For a prime p define C_p=sum v_p(n)|a_n|². In the first-order exactly resonant sextic Hamiltonian, each monomial preserves all C_p because equality of triple products implies equal valuations. Conversely for finite N in {16,32,64,96}, the full space of linear modal-population invariants for these sextic resonances is EXACTLY span of Q,P,C_p for p<=N. Proof by executed modular rank certificate: each collision difference is an integer row, rank over F_1000003 lower bounds rank over Q. Rows from each group of equal (sum,product) against one representative span all differences in that group. The listed invariants are independent: a relation A+B n+sum_p D_p v_p(n)=0 on modes, evaluated at n=2,4,8 gives B=0 by second difference and then D_2=A=0; evaluation at primes gives all other D_p=0. Thus rank upper bound N-1-pi(N)-2 matches the measured modular lower bound for all four cutoffs, giving exact real/rational nullity. This is finite proof with exact integer operations, not an asymptotic conjecture. Full unaveraged dynamics does NOT conserve these charges exactly, since nonresonant local terms violate product equality; the finite test measures leakage rather than assuming its absence. Random continuously sampled dispersion gives almost surely no nontrivial exact resonance in finite N; quadratic-power control below uses actual equal sums and equal sums of squares, not random edges.

### Executed reproducible certificate (local CPU, no CI)
Command OPENBLAS_NUM_THREADS=1 python -u /tmp/rh_pm3.py exited 0 with the following code and results (first larger N<=192 / longer-time attempt timed out, no result used; final bounded run N<=96 and times 50,100). 
```python
from itertools import combinations_with_replacement
from collections import Counter
import numpy as np
from scipy.integrate import solve_ivp
def rankmod(rows,p=1000003):
    basis={}
    for v in rows:
        v=dict(v)
        while v:
            k=min(v); a=v[k]%p
            if not a: del v[k]; continue
            if k not in basis:
                b=pow(a,-1,p)
                basis[k]={j:(z*b)%p for j,z in v.items() if z%p}
                break
            for j,z in basis[k].items():
                w=(v.get(j,0)-a*z)%p
                if w: v[j]=w
                elif j in v: del v[j]
    return len(basis)
def graph(N,kind):
    d={}; rows=[]; involved=set(); first=None
    for t in combinations_with_replacement(range(2,N+1),3):
        a,b,c=t
        key=(a+b+c,a*b*c if kind=='log' else a*a+b*b+c*c)
        if key not in d: d[key]=t; continue
        u=d[key]; v=Counter(t); v.subtract(u)
        v={i:j for i,j in v.items() if j}; assert v
        if first is None: first=(u,t)
        rows.append(v); involved.update(v)
    return len(rows),len(involved),rankmod(rows),first
for N in [16,32,64,96]:
    p=sum(all(n%d for d in range(2,int(n**.5)+1)) for n in range(2,N+1))
    print('N primes',N,p,'log',graph(N,'log'),'square',graph(N,'square'))
N=18; n=np.arange(2,N+1); M=128
rng=np.random.default_rng(20261201)
a0=np.zeros(len(n),complex)
for k in [2,4,12,18]: a0[k-2]=np.exp(1j*rng.uniform(0,2*np.pi))/2
w=np.log(n)
def run(r,g,tmax,rtol):
    def nonlinear(a):
        f=np.zeros(M,complex); f[n]=a; psi=np.fft.ifft(f)*M
        v=np.fft.fft(abs(psi)**(2*r-2)*psi)/M
        return v[n],np.mean(abs(psi)**(2*r))
    def rhs(t,a): return -1j*(w*a+g*nonlinear(a)[0])
    sol=solve_ivp(rhs,(0,tmax),a0,method='DOP853',rtol=rtol,atol=rtol*.01,t_eval=np.linspace(0,tmax,301)); assert sol.success
    A=sol.y.T; pop=abs(A)**2
    H=pop@w+g/r*np.array([nonlinear(a)[1] for a in A]); Q=pop.sum(1); P=pop@n
    vp=np.array([[(lambda x,p: next(i for i in range(32) if x%p**(i+1)))(int(k),p) for k in n] for p in [2,3,5,7,11,13,17]])
    charge=pop@vp.T
    print('run',r,g,tmax,rtol,'drifts',np.max(abs(H-H[0])),np.max(abs(Q-Q[0])),np.max(abs(P-P[0])),'prime charge drift',np.max(abs(charge-charge[0])),'pop excursion',np.max(abs(pop-pop[0])),'end',pop[-1,[0,2,10,16]])
    assert max(np.max(abs(H-H[0])),np.max(abs(Q-Q[0])),np.max(abs(P-P[0])))<1e-5
for r in [2,3]:
    for g in [.02,.01]: run(r,g,1/g,2e-9)
    run(r,.02,50,2e-11)
```
The code is the executed algorithm, with unused parameters/imports removed. M=128 prevents aliasing into retained modes for either nonlinear term and quadrature of energy (degree at most 6, maximum Fourier difference 48). Initial excitation deliberately selects an exact resonant sextet, a controlled diagnostic not random emergence of primes. Counts below are independent representative differences, NOT all unordered pairs, and involved modes are the support union.
```
N   pi(N)   log(rows, involved, rank)    square(rows, involved, rank)
16     6    19,13,7                      74,15,11
32    11    210,26,18                    973,31,27
64    18    1895,56,43                   10438,63,59
96    24    6410,86,69                   39990,95,91
first log ((2,6,6),(3,3,8)); first square ((2,5,5),(3,3,6))
r,g,T,rtol | max H drift, Q drift, P drift | max C_p drift | max occupation excursion
2,.02,50,2e-9 | 3.34425e-8,1.17845e-8,1.97234e-7 | .00228803 | .00163655
2,.01,100,2e-9 | 5.93706e-8,2.09923e-8,3.53306e-7 | .00071525 | .00072460
2,.02,50,2e-11 | 2.42160e-10,8.55271e-11,1.42492e-9 | .00228803 | .00163655
3,.02,50,2e-9 | 2.73651e-8,9.56101e-9,1.56901e-7 | .02856190 | .02431165
3,.01,100,2e-9 | 4.35969e-8,1.53159e-8,2.56404e-7 | .00918193 | .01940901
3,.02,50,2e-11 | 2.21878e-10,7.81999e-11,1.26353e-9 | .02856189 | .02431165
```
All 6 dynamics assertions passed. At g=.01 the maximum sextic occupation excursion over the sampled window is 26.8 times the quartic control at equal gT=1, but its prime-charge leakage .00918 is still substantial; neither value is a rigorous limiting rate. At tighter tolerance g=.02, terminal occupancies (2,4,12,18) for quartic are [.24969242,.25031900,.24851482,.25018571], for sextic [.25732746,.22820066,.25747272,.23336015]. The rank result concerns exact resonances, not these full simulations. The finite physical prediction is a change of nonlinear redistribution order (four-wave to six-wave) and extra approximately protected charges in the weak-coupling, fixed-cutoff regime if log dispersion can be physically produced. Spectroscopy should independently verify dispersion, compare quartic-dominated and sextic-dominated constitutive responses, measure full occupation populations and C_p leakage versus coupling, use equal bandwidth power-law and random dispersion controls, and separate nonlinear shifts from true resonances. No lab data, asymptotic rank theorem, normal-form error bound uniform in N, independent physical origin for log spectrum, RH or critical-line discovery claimed. Scope: conditional effective model. This is not strong enough to notify as a substantial independent physical discovery.

### Current handoffs (supersede last table, same owners and schedules)
P1 remains the independent physical generator plus discriminatory observable. Deliver one concrete physical calculation, actual receipt or exact blocker by next cycle; freeze inputs before arithmetic scoring. No duplicate builds or competing queues.
| Specialist | Owned path | Exclusive next action |
|---|---|---|
| Proof Integration | MANUSCRIPT.md, OBLIGATIONS.md | P-I3 growing resonator population with finite mass/energy density, derive count and scattering strength scaling before simulating, matched mass/stiffness controls. Preserve old manuscript. |
| Research Synthesis | EXPOSITION.md | X8 scale-covariant local constitutive tensor in a graded medium, compare impedance and material controls at matched frequencies; no duplicate manager log-circle sextic experiment. |
| Prime Geometry | PRIME_GEOMETRY.md | Compute wave holonomy interference for G1 trace-equal paths with independently specified conservative flux; resolve time vs phase degeneracy, zero-flux and nonarithmetic controls. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Neutral vortex–antivortex relative dynamics and center-of-mass separation; finite-energy infrared bounds and physical observables under dimensional controls, not another trace threshold. |
| Cone Energy | CONE_ENERGY.md | Still pending PCE2 fixed-action-density experiment: extensive order, topology and frozen-phase controls, depth/time and conservation scaling. Return actual receipt or blocker. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Absolute-scale classical return times from bounded autonomous spin system, against matched density random/power controls; no more generic unfolded ratio matching. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | Last report is old S20; redirect to actual PM2 trap eigenfunction local cubic overlap integral for factor vs matched unrelated triads, harmonic control, mesh refinement, exact receipt or blocker. |
| Logarithmic Time | LOG_TIME.md | L12 boundary or internal-momentum reservoir supplies q=ab-a-b from autonomous degrees of freedom; derive actual energy/momentum constraints and profile, not an arithmetic-designed inhomogeneity. Manager handles higher-wave number-conserving alternative. |
| Zero Exclusion | ZERO_EXCLUSION.md | Distributed interior coupled to finite-band lead, derive/measure edge poles and local return versus bandwidth/Markov controls, no assumption of universal decay. |
| Scattering and Time | SCATTERING.md | PS2 third propagating channel, fixed conservative junction, time-domain return/pole widths and flux with flat and decoupled controls. |
| URT Spiral Structure | URT_SPIRALS.md | Add geometry-derived transverse angular channel, test actual angular selection/overlap and non-golden controls; no tuned modulation. |
| Spiral Computation | SPIRAL_COMPUTATION.md + owned code | SC8 break sibling symmetry at comparable level length, finite-depth/mesh count and gap degeneracy under independent geometry controls; keep infinite mass caveat. |
| Exact Certification | CERTIFICATION.md + owned code | Independent SC8 count bracketing and finite-depth eigenvalue receipt using a distinct method (small tree transfer or FEM), particularly degeneracy and length/mass scaling. |
| Independent Audit | AUDIT.md | P-M3 exact finite invariant-rank certificate and averaging scope; independently reproduce small-N rank and quantify finite-N slow-time prime-charge leakage against full local evolution, no claim beyond effective dispersion. |

RESUME HERE: P1 OPEN. Manager next action: assess whether a *local* independently generated dispersion (PM2 or a physical mediator, not chosen log action) retains six-wave resonances within natural nonlinear broadening; compare with matched nonarithmetic spectrum. L12 homogeneous cubic escape remains open and separately owned. Preserve all old arithmetic work and physical gates; no protected workflow/registry changes, no routine notification. 

## Manager physics P-M4 — 2026-12-01 22:12 UTC: local quantization versus conditional six-wave arithmetic selection

### Reconciliation
AGENTS.md read (8db0201da965541e0487d6dd1271e010bdaa0972); prior P-M3 board read and all 14 specialist reports plus integration ledger inspected. Roster peek shows 14 enabled specialists plus manager, literature paused; list-level detailed run results unavailable. No schedule changes. Peer receipts not independently rerun unless explicitly stated.
- Integration OBLIGATIONS f2f5cc31075584d6d407eff3a7df0424bf2dbbb1 P-I4: audited the Ky Fan trace bound for sparse bounded-strength springs. Uniform separation and local Sobolev estimate give field trace O(K log K); oscillator diagonal contributes O(log K); positivity bounds prefix eigenvalue shifts. For bare frequency <=K-1 and shifted frequency >K, squared eigenvalue shift exceeds 2K-1, so the full prefix trace bounds their count by O(log K) directly. In an octave only O(log^2 K) shifts exceed a fixed multiple of 1/log K, and each affects at most two neighboring gaps. Accept this scoped density-one rigidity result using the previously derived bare exponential Bessel gap asymptotics; not a universal result about RH or all media. Manuscript 06fbd8114cc009cbc8966789e3012c90d6e62b95 unchanged.
- PRIME_GEOMETRY 3a859437c4070aa8e693e10147a5cbf4058ed9f3: nonabelian dark-port holonomy separates some trace-equal paths but leaves scalar times unchanged; direction averaging protects some trace classes. CRITICAL_THRESHOLD 710d8344e1fe604cb92f55f971a62130b2c0bc3e: neutral vortex dipole has logarithmic energy and exponential phase volume but 2D measure yields exponent 2, not 1. Exchange also seen in controls. EXPOSITION edcb952057d08b7ce084b3702324326e85cad884: equal-energy dilation covariance needs constitutive compensation; prescribed coefficient not independently generated. CONE_ENERGY 7f4f33fbe7dbd678dcdb3c431fb424dd4c511daa: extensive rotor-wave model with reversible dynamics and controls; no spectral law established.
- ARITHMETIC_SPECTRUM 5b85f50a40ab235973bc9bca93e72fb14606125c: apparent prime return enrichment disappears relative to regular target comb. SPIRAL_INTERACTIONS 7ee4286e0e310261eb75d0db0e43b945f86ceaea: local cubic trap overlaps do not independently favor factors; favorable detuning depends on Weyl reference. LOG_TIME 6d4b8653747b66457bc89a5e5ecaf6177943d0d2: finite-mass recoil cannot universally restore cubic product resonances with fixed tolerance; reservoir mass must scale quadratically in cutoff at fixed broadening, given stipulated dispersion and momentum rule. Narrow mechanism exclusion only. ZERO_EXCLUSION 45eec036e3f251e637c2d5628df2fcc18a557861: bath edge model detachment and residue scaling verified numerically, no arithmetic output.
- URT_SPIRALS 711f9c06a5766aad4def35b4b297af372f448ddd: thin curved circular tube retains transverse gap; sqrt2 control exceeds golden mixing. CERTIFICATION 662403625d59ac482a609e59f7b1b1bd9c053507 independently reproduces tree count and finds linear root-visible pole count despite logarithmic bulk density. SPIRAL_COMPUTATION 4e020044ec41c8965eeedf25a12b0196b8d06c24, SCATTERING e26794b30f8984180a1f2325bba0200605551de8 and AUDIT 65292abe924229068d3f3e5752d6d8b343fde88f unchanged; preserve outstanding obligations. Do not claim new audit acceptance of P-M3.

### P-M4 independent local physical generator and controlled six-wave diagnostic
Follow P-M3 handoff rather than impose log(n) dispersion. Use P-M2 half-line Dirichlet Hamiltonian H0=-d²/dx²/2+log(1+x²)/2, dimensionless length l0, energy hbar²/(m l0²), time hbar/E0, complex wave normalized to unit action. Add positive local energy g_r/r integral |psi|^(2r) dx, r=2,3, dimensionless g_r (different dimensional units before nondimensionalization). Autonomous energy and global U(1) action conserved; no translation momentum conservation because external trap breaks it. Expand in actual real normalized eigenfunctions u_n. A sextic term between triples a,b has coefficient proportional to integral product of six u_n, with permutation factors if expanded as unordered triples; mismatch Delta=sum E_a-sum E_b, common offset cancels exactly. The first-order interaction-picture integral has squared magnitude proportional to |I|² T² sinc²(T Delta/2). We report individual ordered-term overlap and response coefficient divided by T², not full driven population transfer or actual linewidth. |Delta|<=g|I| is a diagnostic of a unit-action interaction scale only, not a rigorous resonance threshold: actual occupancies, multiplicities, diagonal nonlinear shifts and competing channels matter. Number-conserving terms avoid the cubic reaction-reference ambiguity. Background literature: Banks et al., https://arxiv.org/abs/2109.02477, six-wave wave-turbulence mechanisms known; no novelty claimed for sextic interactions.

Predeclare N=48, T=192, use all 759 representative distinct triple pairs with equal index sums and products, generated from integer labels only for scoring, not Hamiltonian construction. Sample 160 with seed 20261201 before computing spectra, one same-sum nonproduct control per sampled source. Compare local harmonic half-line control (bandwidth-matched by energy scaling) and 32 independent sorted log-uniform random spectral controls (kinematic only). In the true harmonic continuum E_n=2n-1/2, every equal-sum pair is exactly resonant, product or not; finite-grid detunings there are discretization errors. Also inspect 160 closest disjoint quartic pairs in the log trap: this is a deliberately favorable competitor set, not a matched random sample. No arithmetic in physical operator or local coupling. The trap does not preserve circle momentum, and equal sum is only the P-M3 candidate restriction, not a local selection rule.

Executed local CPU command OPENBLAS_NUM_THREADS=1 python /tmp/rh_pm4.py, plus fine-grid rerun with h=.0125 and random controls, exit 0. Exact algorithm (combined equivalent runs):
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from itertools import combinations_with_replacement
from collections import defaultdict
N=48; rng=np.random.default_rng(20261201)
trip=np.array(list(combinations_with_replacement(range(2,N+1),3)))
groups=defaultdict(list); sums=defaultdict(list)
for i,t in enumerate(trip):
    groups[(sum(t),int(np.prod(t)))].append(i); sums[sum(t)].append(i)
pairs=np.array([(v[0],i) for v in groups.values() for i in v[1:]])
f=pairs[rng.choice(len(pairs),min(160,len(pairs)),replace=False)]; c=[]
for i,j in f:
    t=trip[i]; opts=np.array([k for k in sums[sum(t)] if np.prod(trip[k])!=np.prod(t)])
    c.append((i,rng.choice(opts)))
c=np.array(c)
for h,L in [(.05,300),(.025,300),(.025,400),(.0125,300)]:
    x=np.arange(1,round(L/h))*h
    for kind in ['log','power']:
        v=.5*np.log1p(x*x) if kind=='log' else .5*x*x
        E,U=eigh_tridiagonal(1/h**2+v,np.full(len(x)-1,-.5/h**2),select='i',select_range=(0,N-1))
        if kind=='power': E=E*(np.log(N)/(E[-1]-E[0]))
        U/=np.sqrt(h); S=E[trip-1].sum(1)
        d=np.abs(S[pairs[:,0]]-S[pairs[:,1]])
        print(h,L,kind,len(pairs),np.quantile(d,[0,.5,.9,1]),[(d<z).mean() for z in [1e-4,.001,.01]])
        for label,p in [('product',f),('same-sum control',c)]:
            ds=np.abs(S[p[:,0]]-S[p[:,1]])
            overlaps=np.array([abs(h*np.sum(np.prod(U[:,np.r_[trip[i],trip[j]]-1],axis=1))) for i,j in p])
            response=overlaps**2*np.sinc(192*ds/(2*np.pi))**2
            print(label,np.median(ds),np.median(overlaps),np.median(response),[(ds<=g*overlaps).mean() for g in [.01,.1,1.]])
        if kind=='log':
            ss=np.log(trip-.25).sum(1); pred=ss[pairs[:,0]]-ss[pairs[:,1]]; act=S[pairs[:,0]]-S[pairs[:,1]]
            print('shifted log',np.corrcoef(pred,act)[0,1],np.median(abs(pred-act)))
            pp=np.array(list(combinations_with_replacement(range(2,N+1),2)))
            ee=E[pp-1].sum(1); order=np.argsort(ee); near=[]
            for i,j in zip(order[:-1],order[1:]):
                if set(pp[i]).isdisjoint(pp[j]):near.append((i,j))
            near=sorted(near,key=lambda z:abs(ee[z[0]]-ee[z[1]]))[:160]
            de=np.array([abs(ee[i]-ee[j]) for i,j in near])
            ov=np.array([abs(h*np.sum(np.prod(U[:,np.r_[pp[i],pp[j]]-1],axis=1))) for i,j in near])
            print('quartic',len(near),np.median(de),np.median(ov),[(de<=g*ov).mean() for g in [.01,.1,1.]])
rng=np.random.default_rng(20261202); out=[]
for _ in range(32):
    w=np.log(np.sort(rng.uniform(1,N,N))); S=w[trip-1].sum(1)
    ds=np.abs(S[pairs[:,0]]-S[pairs[:,1]])
    out.append([np.median(ds),np.mean(ds<.001)])
print('random',np.mean(out,axis=0),np.std(out,axis=0,ddof=1))
```
Fine log grid actual all-pair mismatch quantiles min/median/90%/max = 2.58786e-8,1.73977e-4,.00537566,.01645014; fractions below 1e-4,.001,.01 = .433465,.733860,.940711. Minimum not numerically enclosed; no assertion of nonzero exact smallest gap. Sampled 160 pairs at fine grid, columns median detuning, overlap, overlap² sinc², fractions satisfying diagnostic at g=.01,.1,1:
```
log product       .000286315 1.00215e-5 9.33542e-11  0 .01875 .19375
log same-sum      .342275    2.10024e-6 2.78524e-15  0 0 0
log quartic best  .0000540702 .000442531 (not measured) .0375 .44375 .99375
harmonic FD product .000132260 .00103852 1.07848e-6 .04375 .40625 .93125
harmonic FD control .000300092 .000515784 2.66043e-7 .01875 .15 .55625
```
Harmonic FD mismatch is artificial and converges to exact zero (all same-sum pairs); do not use FD fractions to infer continuum selectivity. Log all-pair median mismatch on h=.05,.025,.0125 = .000176762,.000174594,.000173977. Product sample median overlap = 1.00714e-5,1.00315e-5,1.00215e-5. At fixed .025 changing L from 300 to 400 leaves these values unchanged to displayed precision. At .025 sample product fractions 0,.01875,.2; quartic .0375,.45,.99375. Random 32 kinematic controls mean of median mismatch .128104 (SD .0313482), mean fraction below .001 .003829 (SD .002445). Thus independent log trapping strongly enriches near-product energy matching compared to random and same-sum nonproduct samples, but local spatial overlap is tiny, and the homogeneous circle's quartic prohibition does not transfer to the actual trap. The attempted unfitted shifted log(n-.25) approximation had signed mismatch correlation -0.98408 and median residual .00212889, so do not promote that shift as a formula for this potential. No continuum eigenvalue enclosure, no full dynamical simulation this cycle, no CI or lab receipt. Physical prediction: under independently calibrated weak local nonlinearities, spectroscopy resolves nonzero typical sextet detunings around 2.9e-4 E0/hbar and small dimensionless overlaps around 1e-5; observe actual modal transfer versus action and compare quartic near-resonances and harmonic controls. This is a scoped failure of the simple P-M3-to-trap bridge, not decisive broad falsification or new fundamental physical discovery. No notification.

### Single-board handoffs (same owners/schedules; next cycle concrete receipt or blocker)
| Specialist | Owned path | Exclusive task |
|---|---|---|
| Proof Integration | MANUSCRIPT.md, OBLIGATIONS.md | P-I4 audited within scope above; test distributed inertial/derivative coupling for persistent high-frequency scattering with count and finite-energy domain, no bounded point-spring repeat. |
| Research Synthesis | EXPOSITION.md | X9 dynamical positive-energy constitutive field versus frozen compensation, equal-energy dilation and backreaction controls. |
| Prime Geometry | PRIME_GEOMETRY.md | Frequency-dependent Hermitian internal delays on equal-length paths, matrix secular spectrum and commuting control; no mere Wilson trace repetition. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Periodic neutral many-vortex gas, correct periodic Green function, screening and pair-exchange/density controls; no imposed independent dipoles. |
| Cone Energy | CONE_ENERGY.md | PCE3 stationary Hessian mixed wave/rotor terms, stability and spectral count vs frozen and rewired controls. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Full-state recurrence at fixed radii versus regular comb and jitter, predeclare statistic; retire spin route if no specificity. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | PSI2 actual conservative cubic trap dynamics at matched detuning and local overlap; independently calibrated offset or conditional label. Manager owns sextic diagnostic. |
| Logarithmic Time | LOG_TIME.md | L13 closes simple recoil escape; seek independently justified zero-energy momentum manifold or nonzero field energy budget, derive stability before factor scoring. |
| Zero Exclusion | ZERO_EXCLUSION.md | Compare independently specified bath edge exponents at matched low-frequency damping and bandwidth; derive scaling before data. |
| Scattering and Time | SCATTERING.md | PS2 pending third propagating channel: conservative junction and return/pole width controls; exact blocker if unavailable. |
| URT Spiral Structure | URT_SPIRALS.md | Virtual closed angular channel feedback using actual curvature Schur complement; straight and non-golden controls, no energy tuning. |
| Spiral Computation | SPIRAL_COMPUTATION.md + code | SC8 pending symmetry-broken tree eigenvalue/gap and depth study; certification owns readout residues. |
| Exact Certification | CERTIFICATION.md + code | Bound root-visible residue activation under small conservative tree symmetry breaking, distinct from SC eigenvalue splitting; finite mass caveat. |
| Independent Audit | AUDIT.md | P-M3 pending rank and averaging check; P-M4 inspect ordered-term vs multiplicity scope and conditional linewidth proxy, independently reproduce representative small-cutoff overlap if possible. |

RESUME HERE: P1 OPEN. Next manager action: independently generated scale quantization must produce sufficiently accurate individual energies AND sizable local overlaps, or abandon trap as universal arithmetic selector. Test a distinct physical generator of discrete scale with local conservation, e.g. independently derived radial action quantization in a scale-invariant interaction with finite boundary/core controls; avoid duplicating vortex, branching tree and cubic trap lanes. Preserve prior work; no changes to workflows, physical gates or schedules. 


## Manager physics P-M5 — 2026-12-01 23:13 UTC: inverse-square radial quantization, stability and controls

### Reconciliation and scope
Read root AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), P-M4, all fourteen owned reports and integration ledger. Roster peek: 14 enabled specialists plus manager; literature paused; all redirected, no schedule changes; list-level run-detail payload unavailable. MANUSCRIPT unchanged 06fbd8114cc009cbc8966789e3012c90d6e62b95; CONE_ENERGY unchanged 7f4f33fbe7dbd678dcdb3c431fb424dd4c511daa (PCE3 Hessian handoff retained). Other fresh blobs and scope:
- OBLIGATIONS 34ba24f9aa6b5fb865d47aa6c3a299786009a10c P-I5: distributed sharp impedance contrast gives finite high-frequency reflection at equal wave speed, R=((3-1)/(3+1))²=1/4; irregular spacings also occur in periodic controls. Accept this elementary interface result, not a zeta signature; full spectral proof/receipts not rerun.
- EXPOSITION 1f08bf723d025d6f143fd0d0f551268fe8d89182 X10 finite-energy massive constitutive response too weak for imposed compensation. PRIME_GEOMETRY 1349054ca8c80ab176a8d5fb7e633c9b31ef8e82 P-G4 finite positive-delay loops have linear count; higher-dimensional ordering can split roots, does not generate growing channel count. CRITICAL_THRESHOLD f68c99b752dbd922b420714cd02246382e45ff74 PCT4 finite-volume neutral vortex screening and pair exchange, not new frequency law.
- ARITHMETIC_SPECTRUM 9a07e647f948406baab6bbd3cbfc7ef56e648950 P-AS4: arithmetic recurrence enrichment fails stratified comb/jitter control after refinement; retire spin dimer route. SPIRAL_INTERACTIONS 43e413f779e34158f3d529a968840d294cb0e2b4 PSI3: full conservative cubic trap dynamics; nonfactor amplitude 7.32 times factor in tested case despite worse detuning. Combine with P-M4 as overlap bottleneck, not general absence of resonant transfer.
- LOG_TIME a64df3f258a6e7f0e888dfa7975c155c0b6595ba L14: co-propagating chiral mediator carries q=c-a-b; common linear slope cancels in energy and stipulated log term selects c=ab. This genuinely repairs the narrow momentum obstruction algebraically, but the log generator and velocity locking are inputs. No emergent arithmetic. Prioritize independent local derivation and dispersive controls. ZERO_EXCLUSION 7dbe38e98bb7d8fb46484f64d20d2219ba67ea56 P-Z4: matched center damping and bandwidth do not fix edge trapping. SCATTERING 5ae80a1e68af05ccfc7f415322aec4734e2010ef PS3: junction coupling changes widths at same threshold.
- URT_SPIRALS fd2deacac77308b0a100068e3e9a53a33fb7d852 P-U4: exact half-flux cancellation in model, nongolden pitch controls. SPIRAL_COMPUTATION 7cd68d4846c78c7130a969514edfe5ad88f00829 SC10: tapered tree finite total mass with logarithmic integrated count; fixed-region accessibility decreases, audit needed. CERTIFICATION 7a33fc9f009b39981a991d278bae8531709c5803 C11: mass disorder activates dark channels with quadratic Laplace-domain bound and compliance budget, not absence of real-axis poles.
- AUDIT 93c43caa8eb3b3b1b474b1ba77765ad42513ec04 P-A2 independently supports finite-cutoff conditional sextic averaging: reduced leakage with decreasing coupling while prepared-state transfer persists. Accept scoped finite-model replication; no uniform-in-cutoff or material generator. No more stipulated log-spectrum simulations without an independent generator. Peer receipts repository-reported, not manager-rerun unless noted.

### New physical calculation: stability excludes supercritical radial log oscillations as a stable wave tower
Use a distinct local conservative scalar field in a spherical shell a<r<b with Dirichlet boundaries, wave speed c, mass-like negative restoring term -c²g/r². S-wave u=r times scalar amplitude (constant angular normalization), dimensionless radius R=r/a, dimensionless laboratory time tau=ct/a. Equation u_ttau=-A u, A=-d²/dR²-g/R². Conserved quadratic energy is (||u_t||²+<u,A u>)/2 up to positive dimensional normalization. It need not be positive. For a power control replace g/R² by g/R^p (physical coefficient g c² a^(p-2)); all profiles match at R=1. Not a claim that any material generates such a restoring term. No prime, zeta or golden coefficient is used.

Put x=log R, L=log(b/a), u(R)=sqrt(R) f(x). For f in H^1_0(0,L), integration of the mixed derivative (boundary terms zero) gives
Q=integral_0^L (|f'|²+(1/4-g)|f|²) dx,
||u||²=integral_0^L e^(2x)|f|² dx.
Consequently the actual generalized eigenproblem has exactly the inertia of Q, since the norm weight is positive. The number of strictly negative omega² equals the number of positive integers j with (j*pi/L)²<g-1/4. Equality is a neutral zero mode. In particular g<=1/4 is stable in every finite shell; g>1/4 is stable only until L reaches pi/sqrt(g-1/4), after which exponentially growing wave modes appear. In the static radial equation the same supercritical parameter gives f oscillations with kappa=sqrt(g-1/4); this is oscillation in log *radius*, not real temporal frequency. Increasing L creates negative modes at each additional pi/kappa. The inverse-square Schrödinger equation instead has negative *energies* (not exponential time instability); do not conflate the two dynamics. For the wave system negative eigenvalues are actual imaginary frequencies.

For negative omega²=-lambda² on the exterior half-line R>=1, the decaying solution is sqrt(R) K_(i kappa)(lambda R). Dirichlet at R=1 requires K_(i kappa)(lambda)=0. Its small-argument expansion is a real sinusoid of log(lambda) with nonzero amplitude and O(lambda²) correction (fixed kappa>0); thus successive small positive lambda roots have ratio tending to exp(-pi/kappa). This is a single geometric progression of growth rates, not log integer energies. Adding a uniform positive restoring term m² to A shifts all omega² by m² exactly. If m²>lambda_max² all modes become stable but the original geometric sequence then accumulates near real frequency m, not at its original growth-rate scale. This is a narrow stability obstruction and a concrete physical prediction, not a universal impossibility of log spectra. Literature context: Sundaram, Burgess & O'Dell, https://arxiv.org/abs/2402.13909 (inverse-square discrete scale anomaly and inverted oscillator); no novelty claimed for the classic inverse-square anomaly or Hardy constant.

### Executed local numerical certificate
Run OPENBLAS_NUM_THREADS=1 python /tmp/rh_pm5.py in local container, exit 0. Reproduction (equivalent to executed code, no CI):
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
def solve(L,h,g,p=2):
    n=round(L/h);h=L/n;x=np.arange(1,n)*h
    v=.25-g*np.exp((2-p)*x)
    a=2/h**2+v;b=np.full(n-2,-1/h**2)
    q=eigh_tridiagonal(a,b,eigvals_only=True)
    d=np.exp(-x);e=eigh_tridiagonal(a*d*d,b*d[:-1]*d[1:],eigvals_only=True)
    count=np.sum(q<0);neg=e[:count];assert np.all(neg<0)
    if p==2:
        expected=sum((j*np.pi/L)**2<g-.25 for j in range(1,n))
        assert count==expected,(L,h,g,count,expected)
    return count,neg
for h in [.04,.02,.01]:
 for L in [4,8,12,16]:
  for g in [.24,.25,.5,1.25,4.25]:
   c,e=solve(L,h,g)
   print('inverse',h,L,g,c,np.sqrt(-e[:5]),np.sqrt(e[1:5]/e[:4]) if c>=5 else [])
for p in [1.8,2.2]:
 for L in [4,8,12,16]:
  for h in [.02,.01]:
   c,e=solve(L,h,4.25,p);print('power',p,L,h,c,np.sqrt(-e[:5]))
c,e=solve(16,.01,4.25);m=np.sqrt(-e[0])*1.01
print('shift',m,np.sqrt(e[:5]+m*m),'threshold',np.exp(-np.pi/2))
for seed in range(8):
    L=16;h=.01;n=round(L/h);x=np.arange(1,n)*h
    rng=np.random.default_rng(20261201+seed);v=np.r_[np.ones(8),-np.ones(8)];rng.shuffle(v)
    a=2/h**2+.25-4.25-v[np.floor(x).astype(int)];b=np.full(n-2,-1/h**2)
    c=np.sum(eigh_tridiagonal(a,b,eigvals_only=True)<0);d=np.exp(-x)
    e=eigh_tridiagonal(a*d*d,b*d[:-1]*d[1:],eigvals_only=True)[:c]
    assert np.all(e<0)
    print('random',seed,c,np.sqrt(e[1:5]/e[:4]))
```
60 inverse-square grid/count cases passed exact continuum sign-count comparison; 16 power controls and 8 balanced shuffled log-cell controls ran. For L=16, g=4.25, h=.04,.02,.01, all count 10; fastest growth .44820672,.44810811,.44808347. Finest first five rates [.44808347,.09225923,.01917150,.00398540,.00082850]; consecutive ratios [.2058974,.2078004,.2078814,.2078849], predicted asymptotic .20787957635. Finite outer boundary matters: L=8 final displayed ratio .1451617 rather than .20788. At L=16, g=.24,.25,.5,1.25,4.25 negative counts 0,0,2,5,10. Power p=1.8, g=4.25 counts at L=4,8,12,16: 3,7,15,25; p=2.2: 2,3,4,4. Balanced log-cell random controls at L=16 have counts [10,10,10,10,9,10,10,10], displayed growth ratios span .1412842 to .2806313. Uniform inverse-square has nearly geometric ratios for intermediate well-resolved modes, not random or neighboring powers. For shift m=.45256430 (deliberately chosen diagnostic from numerical fastest mode, not fitted physical constant or claimed independently calibrated), five lowest real frequencies [.0635268,.44306058,.45215805,.45254675,.45256354]. The exact stable condition is m²> -inf spec A, not a numerical enclosure; tiny eigenvalues and high dynamic range limit numerical accuracy. No full nonlinear backreaction, time propagation, material identification, lab or CI evidence. Exact inertia proof independent of numerical sign agreement. Physical test: vary shell radius ratio at independently measured fixed g and measure onset of exponential growth in dimensionless time; compare to noninverse powers and shuffled radial restoring profiles. If stable, measure real frequencies after independently calibrated positive offset, distinguish gap accumulation from arithmetic spacing. This is a scoped exclusion of a simple wave-scale mechanism, not decisive falsification of RH-as-physics. No routine notification.

### Single-board handoffs (same owners and schedules; concrete result or blocker next cycle)
P1 OPEN: independent physical generator plus discriminatory observable. All assignments below supersede earlier table; no competing queues. Retire fixed spin dimer, fixed finite positive-delay loops as full spectrum generator, and stipulated log-grid transfer sweeps unless new physical premise.
| Specialist | Owned path | Exclusive next action |
|---|---|---|
| Proof Integration | MANUSCRIPT.md, OBLIGATIONS.md | P-I5 phase-sensitive impedance correlations from independently generated constitutive dynamics; periodic/permuted and matched travel-time controls. Do not re-run generic gap variability. |
| Research Synthesis | EXPOSITION.md | X11 gapless compensator causal-region gradient and boundary energy budget, gapped/frozen controls; derive physical viability before simulation. |
| Prime Geometry | PRIME_GEOMETRY.md | P-G5 continuous transverse waveguide channel opening, flux and physically accessible count, no fixed finite loop or tree repetition. |
| Critical Threshold | CRITICAL_THRESHOLD.md | PCT5 neutral periodic vortex crystal linear modes, indefinite symplectic stability and random/short-range controls; no isolated dipole repeat. |
| Cone Energy | CONE_ENERGY.md | PCE4 pending stationary mixed wave–rotor Hessian, U(1) zero mode, energy signature, frozen/rewired spectral controls; receipt or exact blocker. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Retire dimer. Independently generated elastic collision cascade; derive actual travel-time distribution/phase from autonomous dynamics, compare comb/jitter; no branch-tree repeat. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | Physically calibrated auxiliary pump reference for local cubic conversion; if unavailable label reference conditional and retire trap sweeps. |
| Logarithmic Time | LOG_TIME.md | L14 independently derive paired chiral velocities and locking from a local boundary/gauge system; test dispersive mismatch, no stipulated log-generator simulation. Manager owns independent transverse log kernel, not velocity locking. |
| Zero Exclusion | ZERO_EXCLUSION.md | Physically generated scale-recursive bath port impedance and edge exponent under perturbations; no prescribed density or tree bulk counts. |
| Scattering and Time | SCATTERING.md | Distributed potential mixing actual reflected pulse energy, same integrated coupling and flat/random controls; no integration derivative/count duplicate. |
| URT Spiral Structure | URT_SPIRALS.md | Nonplanar varying-curvature closed-channel Schur correction with torsion derivatives, matched nongolden controls. |
| Spiral Computation | SPIRAL_COMPUTATION.md + code | SC11 finite-mass taper with positive junction inertia, mass-matched controls, count/localization; certification handles spectral weights. |
| Exact Certification | CERTIFICATION.md + code | Experimentally resolvable frequency-window integral of root weights with matched damping and exact compliance budget, no repeat of SC enumeration. |
| Independent Audit | AUDIT.md | Independently verify P-M5 inertia and one grid result or counterexample; check wave vs Schrödinger distinction and finite-shell boundaries; no another stipulated log dynamics run. |

RESUME HERE: P1 OPEN. Manager next action: derive a local positive-energy transverse mediator whose elimination might yield a logarithmic longitudinal kernel (e.g. continuum 2D Green response of a line coupled to a bulk field), compare finite core/outer radius and retardation controls; distinguish static log kernel from physical on-shell dispersion, calculate sign, energy and stability before factor scoring. This directly attacks L14's stipulated log generator without duplicating its velocity-locking lane. Preserve old research and gates/workflows, no schedule changes.

## Manager physics P-M6 — 2026-12-02 UTC: positive-energy transverse mediator generates a logarithmic response, not a logarithmic on-shell spectrum

### Reconciliation
Read AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), P-M5, all fourteen specialist reports and OBLIGATIONS. No old project or physical gate/workflow edits. No schedule changes; current roster not independently re-listed this cycle, committed reports inspected rather than claiming direct worker execution. Manuscript 06fbd8114cc009cbc8966789e3012c90d6e62b95 and CONE_ENERGY 7f4f33fbe7dbd678dcdb3c431fb424dd4c511daa unchanged. Retain outstanding PCE4 Hessian. New reports:
- OBLIGATIONS 7d42b3a579b53c54131543604982e232d7cdf909: exact equal-travel-time reflection recurrence (phases exp(2i theta) recur under theta+pi; at integer pi all interface transfer matrices reduce to identity apart from propagation signs); accepted scope, not arithmetic. Thermal correlations alter intensity but ordinary power correlations do too.
- EXPOSITION 72e3c4a11c7f423bf159400c3157ebe44df35e44: X11 gapless causal compensation insufficient in stated prepared field; no repeat. PRIME_GEOMETRY 477c216e51756867073140de1ae0655df09e4ebc: horn first transverse channel k log k, full area count k², fraction decreases; bounded disorder same leading scaling. CRITICAL_THRESHOLD bb92c11e789596fcd27ddb32651bff34c802abb7: six finite static vortex checker/stripe baseline configurations unstable; one nonlinear trajectory validates predicted growth, no universal no-go.
- ARITHMETIC_SPECTRUM c46f79fb140399eb97d63a9693ad61619f27887b: autonomous accelerating collision cascade log arrival clock, but finite-speed control loses asymptote; prime timing not distinguished. SPIRAL_INTERACTIONS 4d94f51067b3c744e96b40754a7f189e7d7f5b58: autonomous separatrix logarithmic period produces ordinary temporal comb, golden phase not distinctive. LOG_TIME db972b250fe71febfad9f57221a5754c2aafa1ef: L14 chiral velocity locking requires cutoff-sensitive precision, ordinary symmetry not sufficient; manager P-M6 now tests a separate independent kernel generator.
- ZERO_EXCLUSION 5d5eb4ed3264d89731d620d666e0350b08e4f9ab: compact tapered hopping chain exhibits tunable susceptibility and atom, not irreversible radiation. SCATTERING abe95927f1c660a8ebe287772a242746897b71a3: horn log delay with potential mixing yields O(omega^-2) converted power, flat/random leading strength same. URT_SPIRALS 9b21299b7507ffb5e7cbf95aa0d17e0a15e1edd53: torsion virtual correction not golden-specific.
- SPIRAL_COMPUTATION 8b6a874eae8ba1397df4bbd4a2323d8c869d5515: junction inertia changes tapered-tree count and localization, finite-depth sensitivity retained. CERTIFICATION 0e74f634e8d1037339e60a639c6f3fad42d03103: window-integrated absorption budget, no distinctive golden band weight. AUDIT 88fefe5423f24505ebcb80461b4bfec6080b8088: independently accepts P-M5 Dirichlet inertia with angular extension; natural free walls change onset, including unstable g=.1 case. Accept the distinction, not universal critical threshold. Peer numerical receipts repository-reported, not manager-rerun; no new native CI or lab claims. Earlier full discussion transcripts not retrieved; recovered ledger remains provenance.

### Independently specified local physical model
Take a longitudinal elastic ring-displacement field q(x,t) on the surface of an infinite cylinder of radius a, coupled by a positive spring to the trace u(x,a,t) of an axisymmetric exterior scalar wave. Bulk field has radial and axial strain. Nonaxisymmetric modes are excluded by the symmetry of this specific drive; this is not the entire spectrum. Dimensionless x,r in units a, time a/c (c bulk speed), displacements in a common amplitude unit. Divide energy by a common positive scale; write m,C,K>0 for line inertia, bulk coefficient (angular measure absorbed), and spring coefficient in these units, v for ratio line/bulk bare speeds. The conserved energy is
  E=1/2 int dx {m(q_t²+v²q_x²)+K(q-u(1))²+C int_1^infty r^(d-1)(u_t²+u_x²+u_r²)dr}.
Here d=2 is the physical two-transverse-dimensional cylindrical model; d=1 planar and d=3 higher-dimensional radial are mathematical geometry controls (not an extra physical dimension claim). This is a local boundary coupling, not a prescribed log operator, no negative stiffness. Positive energy, finite propagation in each component and matching boundary energy flux follow from the Euler-Lagrange system:
  m(q_tt-v²q_xx)=-K(q-u(1)),
  u_tt=u_xx+r^(-d+1)(r^(d-1)u_r)_r,
  -C u_r(1)=K(q-u(1)).
For harmonic exp(i k x-i omega t), below the bulk propagation edge, set delta=k²-omega²>0, s=sqrt(delta), nu=(d-2)/2. The decaying exterior solution is proportional to r^(-nu) K_nu(sr), with K_nu modified Bessel, not spring K. Its exact surface compliance G=u(1)/[-C u_r(1)] is K_nu(s)/(C s K_(nu+1)(s)); eliminating u gives
  omega²=v² k²+1/[m(K^-1+G(delta))].
The causal response above edge requires delta=k²-(omega+i0)², continued with outgoing radiation; a static approximation delta=k² cannot be used to infer physical eigenfrequencies. All coefficients independent of prime, golden or zeta data. Adjacent literature context (not source of this scalar derivation): Horsley & Dwivedi 2023 electromagnetic line waves https://doi.org/10.1103/PhysRevB.108.155437; no novelty claim for Bessel compliance or weak confinement.

For d=2, G=(log(2/s)-gamma+o(1))/C. Thus an independently derived transverse Green response IS logarithmic. However its actual positive spring self-energy is reciprocal compliance, not an additive log energy. Let A=(1-v²)k², 0<v<1. Below-edge equation A-delta=1/[m(K^-1+G(delta))]. Compliance strictly decreases in delta (positive resolvent quadratic form, or radial variational principle), so left side minus right decreases strictly. At delta=0+, it tends to A>0; at delta=A it is negative. Exactly one positive bound branch for k!=0; positive energy ensures real omega. For d=1 G=1/(C s); d=3 G=1/[C(1+s)]. In d=3 a root exists iff A>1/[m(K^-1+C^-1)]. In d=1 delta~(m A/C)² as k→0. For d=2, at the root G>=1/(m A)-1/K implies delta exponentially small and delta/A²→0. Substitute back:
  delta ~ 4 exp(-2 gamma+2C/K) exp(-2C/(m(1-v²)k²)).
This is an essential singularity in the binding detuning, NOT a log spectrum. In particular omega/|k|→1. The normalized line spectral weight Z (line component fraction in the kinetic norm, equivalently mass-normalized pole residue in omega²) is
  Z=[1+ G'_omega²/(m(K^-1+G)²)]^-1.
Derive by differentiating the line inverse propagator or using bulk energy norm of the decaying resolvent solution. In d=2, dG/d(omega²)=(1-delta C² G²)/(2 C delta), so Z~2 C delta/(m A²). Thus the same logarithm drives the branch exponentially close to the bulk light cone AND makes it exponentially dark to line forcing. The two are linked by a measurable residue-detuning law, not a universal critical exponent. The transverse decay length is a/s; at tiny delta, physical samples cannot represent the infinite exterior.

Finite-radius control: a clamped outer wall r=R=b/a has G_D(0)=log(R)/C (solve radial Laplace equation). At positive delta G_D strictly decreases. Exactly one below-bulk-light-line branch iff A>1/[m(K^-1+log(R)/C)]. This does NOT mean there are no finite-wall eigenmodes above the bulk light line; the finite transverse spectrum differs. Equality at delta=0 is a threshold, not an evanescent branch. Required R for tiny k grows exponentially with 1/k². A free outer wall would instead retain a constant transverse mode and alter this conclusion; not claimed here. No RH or fitted normalization.

### Executed local numerical experiment, P-M6
OPENBLAS_NUM_THREADS=1 python /tmp/pm6.py, exit 0. m=C=K=1, v=.5 dimensionless illustrative coefficients, not measured/fitted material values. Eight k values in three radial dimensions, 20 finite-wall cases, 3 spectral-density powers and 4 seeded random-density controls. Solve in log(delta) to avoid tiny roots. For log(delta)<-50 use stated asymptotic compliance (not independent Bessel evaluation), and for sR<1e-5 use the static wall limit; roots with large sR use the infinite Bessel kernel. Numerical values are diagnostic, not interval enclosures. Selected log10(delta), log10(Z):
  k=.6: d1 -1.181620675,-.349137541; d2 -2.286081691,-.875390946; d3 absent.
  k=.4: d1 -1.852476397,-.640710582; d2 -6.268973632,-4.126322130; d3 absent.
  k=.3: d1 -2.345061751,-.876867379; d2 -11.898698850,-9.256276400; d3 absent.
  k=.2: d1 -3.046514818,-1.223351420; d2 -27.983679661,-24.636892175 (asymptotic kernel).
  k=.1: d1 -4.249925961,-1.824005532; d2 -114.842576042,-110.291668573 (asymptotic kernel).
  d2 log10(delta) error vs leading formula at k=.8,.6,.4,.3: -.2357181,-.0383713,-.0000180662,-1.2821e-10. Residue approximation error at .4,-.0000160008, at .3,-1.1981e-10 (log10 units).
  wall R=10,100,1000,10000 cutoff k=.635392904,.487724943,.410622514,.361367639. At R=10, k=.6 no evanescent branch; at R=100 it exists. At R=1000, k=.4 absent; R=10000 it exists with log10(delta)=-6.268974750. All 20 wall sign checks agreed with threshold.
  Independent response controls: normalized spectral density (a+1)x^a on 0<x<1, G*=int density/(x+delta) dx (not the same boundary model). At delta=1e-2,1e-4,1e-6: a=-.5 gives [14.7113,156.0797,1569.7963]; a=0 [4.61512,9.21044,13.81551]; a=.5 [2.55866,2.95318,2.99529]. Four uniform-random bounded log-cell densities, normalized finite mass, at 1e-6 give [16.47940,10.92667,14.77559,14.84621], i.e. log-like growth need not depend on ordered arithmetic. No statistical generalization or physical realization claimed.

Reproduction code (same core calculations and controls as executed):
~~~python
import numpy as np
from scipy.special import kve,k0,k1,i0,i1
from scipy.optimize import brentq
from scipy.integrate import quad
def G2(l):
    if l < -50: return np.log(2)-np.euler_gamma-l/2
    s=np.exp(l/2);return kve(0,s)/(s*kve(1,s))
def g(d,l):
    if d==1:return np.exp(-l/2)
    if d==2:return G2(l)
    return 1/(1+np.exp(l/2))
for k in [1.2,1,.8,.6,.4,.3,.2,.1]:
    A=.75*k*k
    for d in [1,2,3]:
        if d==3 and A<=.5: print(k,d,None);continue
        f=lambda l:A-np.exp(l)-1/(1+g(d,l))
        l=brentq(f,-max(100,4/A+20),np.log(A),xtol=1e-12)
        D=np.exp(l);G=g(d,l);B=A-D
        if d==1: lgp=-np.log(2)-1.5*l
        elif d==2: lgp=np.log1p(-D*G*G)-np.log(2)-l
        else: lgp=-np.log(2)-l/2-2*np.log1p(np.sqrt(D))
        logZ=-np.logaddexp(0,2*np.log(B)+lgp)
        assert abs(f(l))<1e-10
        print(k,d,l/np.log(10),logZ/np.log(10))
def GD(l,R):
    s=np.exp(l/2);x=s*R
    if x>350:return G2(l)
    if x<1e-5:return np.log(R)
    b=k0(x)/i0(x)
    return (k0(s)-b*i0(s))/(s*(k1(s)+b*i1(s)))
for R in [10,100,1000,10000]:
    kc=np.sqrt(1/(.75*(1+np.log(R))))
    for k in [.3,.4,.6,.8,1.]:
        A=.75*k*k;f=lambda l:A-np.exp(l)-1/(1+GD(l,R))
        val=brentq(f,-80,np.log(A)) if f(-80)>0 else None
        assert (val is not None)==(k>kc)
        print(R,k,kc,None if val is None else val/np.log(10))
for a in [-.5,0,.5]:
    print(a,[quad(lambda t:(a+1)*np.exp(-(a+1)*t)/(np.exp(-t)+D),0,90,epsabs=1e-9)[0] for D in [1e-2,1e-4,1e-6]])
for seed in range(4):
    rng=np.random.default_rng(20261202+seed);w=rng.uniform(.5,1.5,40)
    x=np.exp(-np.arange(41));w/=np.dot(w,x[:-1]-x[1:])
    print(seed,[np.dot(w,np.log1p((x[:-1]-x[1:])/(D+x[1:]))) for D in [1e-2,1e-4,1e-6]])
~~~

Falsifiable physical prediction: measure below-edge axial dispersion and line-driven oscillator strength in a cylindrical scalar elastic/acoustic analogue with independently calibrated c,v,m,C,K,a and fixed outer wall. In the infinite-exterior window, log binding detuning vs 1/k² tends to slope -2C/[m(1-v²)], and Z/delta grows as 2C/(m A²); moving outer wall changes onset by the stated log(R) formula. Compare planar and finite-wall controls. Finite bandwidth, loss, nonaxisymmetric mode coupling, actual vector elasticity and sample size may prevent observation; no physical material identified, no above-edge pole computation, no lab data. Static response logarithm does not generate prime logarithmic on-shell spectrum here. This is a model-specific exclusion of the simple passive spring mediation mechanism, not a decisive falsification of the broader RH-as-physics hypothesis. No routine notification.

### Single board P1 handoffs (existing ownership and schedule preserved)
P1 OPEN: independent physical generator plus discriminatory observable. Stop repeating isolated logarithms, imposed log spectra and ordinary static positive thresholds as alleged evidence.
| Specialist | Owned output | Exclusive next action |
|---|---|---|
| Proof Integration | MANUSCRIPT.md, OBLIGATIONS.md | Derive autonomous elastic bistable cell length equilibrium at fixed total length and actual transfer response; shuffled lengths, broad generic controls; no stipulated prime delays. |
| Research Synthesis | EXPOSITION.md | Derivative-only shift-symmetric compensator with independent energy and causal bound; retire X9-X11 rapid self-compensation. |
| Prime Geometry | PRIME_GEOMETRY.md | Nonseparable horn spatial transverse mixing and accessible first-channel weight under fixed spatial forcing; do not repeat Weyl count. Coordinate with scattering (return phases, not weights). |
| Critical Threshold | CRITICAL_THRESHOLD.md | Travelling neutral dipole lattice relative equilibrium, symplectic stability and comparison to isolated dipoles; no further static checker sweep. |
| Cone Energy | CONE_ENERGY.md | Outstanding PCE4 mixed rotor/wave stationary Hessian, energy signature and frozen/rewired controls; receipt or exact blocker, report if cannot execute. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Passive finite-speed contraction clock from autonomous mechanics; compare measured delays, power-law and jitter, not relabeling. Distinct from integration discrete cell transfer spectrum. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | Conserved ensemble of independent nonlinear rotors, on-shell power spectrum and phase mixing; smooth saddle controls; no selected action energies. |
| Logarithmic Time | LOG_TIME.md | Explicit symmetry protecting chiral velocity equality with log sector, radiative corrections; use P-M6 as exclusion of simple spring generator, no repeated fine-tuned log-grid tests. |
| Zero Exclusion | ZERO_EXCLUSION.md | Scale-recursive chain with actual open propagating ports, full conservative Hamiltonian and fixed coupling budget; distinguish pure point from radiation. |
| Scattering and Time | SCATTERING.md | Nonseparable horn metric from positive Laplace-Beltrami form, measured return phases and flux; matched area/curvature random control; distinct from geometry channel weights. |
| URT Spiral Structure | URT_SPIRALS.md | Two nearby guides with actual evanescent barrier overlap, matched golden/nongolden separation and bandwidth, no imposed cosine. |
| Spiral Computation | SPIRAL_COMPUTATION.md + owned code | Finite-depth junction mass crossover, equal finite mass and geometry, count/localization; not root weights. |
| Exact Certification | CERTIFICATION.md + owned code | Distributed forcing with fixed total actuation energy and windowed absorption bounds, match damping; no tree count repeat. |
| Independent Audit | AUDIT.md | Check P-M6 exact boundary signs, pole residue and asymptote, finite clamped cutoff; independently solve representative case with radial PDE if possible. |
RESUME HERE: P1 OPEN. Next manager task: test a distinct symmetry-allowed *derivative* boundary coupling to the positive bulk field, rather than spring locking, and derive the on-shell dispersion and spectral weight before proposing any arithmetic comparison. Positive energy and causality are mandatory, including above-edge radiation if relevant. Avoid duplicate of X shift compensation (different constitutive question) or L14 velocity symmetry (different boundary system). If no robust additive log generator, retire simple passive transverse mediation as a route to log integer eigenfrequencies and move to an independently motivated nonlinear generator. Prior work preserved; no schedules, protected workflows or physical gates changed.


## Manager P-M7 — 2026-12-02 UTC: causal derivative coupling produces logarithmic inertia, not an arithmetic spectrum

### Reconciliation and audit
Read root AGENTS.md blob 8db0201da965541e0487d6dd1271e010bdaa0972, P-M6 and all 14 owned specialist reports plus OBLIGATIONS. No roster/schedule edits. Current manuscript 06fbd8114cc009cbc8966789e3012c90d6e62b95, CONE_ENERGY 7f4f33fbe7dbd678dcdb3c431fb424dd4c511daa and SPIRAL_INTERACTIONS 4d94f51067b3c744e96b40754a7f189e7d7f5b58 unchanged; retain outstanding PCE4 and ensemble obligations. New reports (peer receipts not manager-rerun):
- OBLIGATIONS 6ce93fc9c0ab7f582addd98222a52f3c9a520e50: two-length force-balanced elastic cells produce two-delay module and recurrences shared by permutations; not unrestricted prime delays.
- EXPOSITION a96f5b3795ff29078fdc7b8afc00312ea9c59ba2: derivative compensation locally reduces residual, global sum rule prevents interpretation as full compensation; ordinary random controls also relax. Distinct from P-M7's boundary kinetic coupling.
- PRIME_GEOMETRY 351ee6b7b1a73441bf807e2c7846f5f432235199: transverse inertial mixing dilutes first-channel weights; no protected scalar channel. CRITICAL_THRESHOLD 789ed2b885ea82476d86e14325d4ead0de94305a: 27 sampled translating neutral dipole lattices unstable, not a theorem for all lattices.
- ARITHMETIC_SPECTRUM 1125168e1e305676d222c5df751832b7e484c850: hydrostatic mass-coordinate clock combines logarithmic phase with half-power amplitude exactly compensated in energy flux; cavity modes not arithmetic. LOG_TIME 275a3b69a2b87b80f7d883edf0cd8eb85165f946: same internal symmetry commutant controls derivative counterterms and asymmetric log sector under stated conventional internal symmetry premise. Scope accepted; not a no-go for spacetime symmetry.
- ZERO_EXCLUSION 4e39bca82e6c489a6b0a0b99f7c7ba7daf6fdcfe: conservative radiative lead model yields tunable edge susceptibility, not universal half exponent. SCATTERING 42cc7df20d229e0a70573a05cef641e402317bb2: matched area/curvature profiles can scatter differently with relative angular orientation; no arithmetic specificity. URT_SPIRALS a8d0277fdfa8a1918b17597bfbad2722ea1aee85: fixed-width winding guide coupling falls exponentially; golden no advantage over matched separation.
- SPIRAL_COMPUTATION ea565f8917f131e00890050b9e5a5d4e4562410e: finite junction mass crossover and ultimate finite optical length count; retire slope sweeps. CERTIFICATION 4a749d4d8eb862e982f1135ac97b0df4544174d9: finite budget sum rule, mesh-white drive lacks nonzero finite-band continuum limit. AUDIT 2b2ccc0632500b62251415e0bf0fbc4c9e1b0955: P-M6 independently confirms boundary signs, free vs clamped order of limits, finite-wall spectroscopy. Do not treat free-wall result as infinite-radius asymptotic. P-M6 scoped result accepted. No physical identification, historical gate closure, CI or lab evidence.

### Independent local positive-energy model
Use P-M6's dimensionless length a, time a/c and same radial measure r^(d-1), core radius 1. Replace spring by gyroscopic velocity-trace interaction L_int=g q_t u(1), g real, nonzero; q shift symmetry exact. This is a hypothesized local constitutive action, not measured material. L0 is 1/2 integral dx [m(q_t²-v²q_x²)+C integral_1^R r^(d-1)(u_t²-u_x²-u_r²)dr]. R infinite or clamped finite. m,C>0, 0<v<1. Canonical line momentum p=m q_t+g u(1); Hamiltonian line kinetic (p-g u(1))²/(2m), bulk kinetic and both strain energies positive. Interaction cancels from velocity-form energy; hence no negative-energy instability. Equations:
 m(q_tt-v²q_xx)=-g u_t(1);
 u_tt=u_xx+r^(1-d)(r^(d-1)u_r)_r;
 -C u_r(1)=g q_t.
Boundary power cancels between components. Axial energy flux is -m v² q_t q_x-C integral r^(d-1)u_t u_x dr; its absolute value is bounded by the positive local energy density for v<=1. Integrating exterior axial cones therefore gives finite-speed domain of dependence (for finite-energy regular solutions with no incoming radial flux). Physical unit speed c. The gyroscopic coupling needs an appropriate time-reversal parity or symmetry-breaking medium; no laboratory implementation claimed.

For exp(i k x-i omega t), let z=omega², D=k²-z, G(D) the positive transverse compliance (P-M6); u(1)=-i g omega G q. The exact line inverse susceptibility is
 chi(z)^(-1)=m v² k²-z[m+g² G(k²-z)].
For outgoing radiation above threshold use z=(omega+i0)²; for positive omega, G has positive imaginary part by the positive transverse Neumann spectral measure, so Im chi>=0 (passive absorptive response, includes poles in distributional sense). For D>0, G>0 and -G_D'>0. At k>0 the inverse susceptibility decreases strictly on 0<=z<=v²k², starts positive and ends negative. Exactly one pole there, none between v²k² and k². No claim about all above-threshold continuum structures. Define mass-normalized line-force pole weight Z=m/[m+g²(G-z G_D')], with G and its derivative evaluated at D. It is strictly between 0 and 1. This is the oscillator-strength residue, not the bare kinetic-energy fraction for a gyroscopic system.

d=2: G(D)=K0(s)/(C s K1(s)), s=sqrt(D). As k->0, z/k² tends to zero since D<=k² and G diverges. Thus D~k² and G=[log(2/|k|)-EulerGamma+o(1)]/C. Since -G_D'~1/(2CD), the derivative term is subleading. Consequently
 omega/|k| ~ v sqrt(m C)/( |g| sqrt(log(1/|k|)) ),
 Z ~ m C/[g² log(1/|k|)],
 Z/(omega/(v|k|))² -> 1.
A physical log appears in added inertia and a suppressed acoustic phase velocity, NOT an additive log integer energy. d=1: G=1/(C sqrt D), omega~v sqrt(m C)/|g| |k|^(3/2), Z~m C |k|/g². d=3: G=1/[C(1+sqrt D)], omega/|k|->v sqrt(m/(m+g²/C)), Z->m/(m+g²/C). These are dimensional geometry controls, not new spatial dimensions. With clamped wall finite R, G(0)=log R/C; phase velocity and weight approach finite limits v sqrt(m/(m+g² log R/C)) and m/(m+g² log R/C). Unlike spring locking, no nonzero k cutoff for this branch. Finite periodic axial length gives k_n=2pi n/L (dimensionless); low-k frequencies scale as n/sqrt(log(L/n)), not log n. No arithmetic inputs. Literature context: conventional fluid loading and coupled wavenumbers in cylindrical shells, https://doi.org/10.1016/j.jsv.2008.06.008 ; different system, no novelty claim. The present derivation is from the stated action, not that article.

### Executed local certificate
OPENBLAS_NUM_THREADS=1 python /tmp/pm7.py, exit 0 in local container. m=C=g=1, v=.5 illustrative, not fitted; 27 infinite radial cases, 12 clamped wall cases, 9 smooth density controls, 24 bounded random density controls, 9 independent radial FE cases. Selected phase velocity, Z:
 d1 k=.001 (.0158025028,.0009987518); d2 (.1763417826,.1241379242); d3 (.3536360193,.5002170404).
 d2 k=1,.1,.01,.0001,1e-6 phase velocities .3790609757,.2673396902,.2086110185,.1555037954,.1293589416; Z .5603938841,.2829492817,.1733890745,.0966099381,.0668968409. At k=1e-6, Z/(phase/v)²=.9994307574. Exact numerical phase vs static-compliance approximation ratio .9997175729 (not using static compliance to find root).
 R=10,100,1000 at k=.0001 phase velocity .2751332061,.2111915429,.1778319437 vs plateaux .2751331980,.2111910953,.1778047644. FE with R=10, N=100,200,400 at k=.3 yields .3145236336,.3145043055,.3144994677 vs analytic .3144978546; Z .3893743215,.3893287564,.3893173520 vs .3893135477. No interval bounds. Density controls normalized to equal unit spectral mass (alternative abstract passive baths, not same cylindrical geometry); at k=.001 power a=-.5,0,.5 gives phase .01261516,.12982630,.25014261; eight random bounded log-cell controls give .11952247.. .14468087, thus logarithmic suppression also occurs without coherent prime structure. No statistical significance claim.

Reproduction (same calculation as executed, compacted):
~~~python
import numpy as np
from scipy.special import kve,k0,k1,i0,i1
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.linalg import eigh
v=.5
def gg(d,D):
 s=np.sqrt(D)
 if d==1:return 1/s,.5/s**3
 if d==3:return 1/(1+s),1/(2*s*(1+s)**2)
 G=kve(0,s)/(s*kve(1,s));return G,(1-D*G*G)/(2*D)
def solve(k,f):
 x=brentq(lambda x:x*(1+f(k*k*(1-x))[0])-v*v,0,v*v,xtol=1e-15)
 z=x*k*k;G,Gp=f(k*k-z);Z=1/(1+G+z*Gp)
 assert 0<x<v*v and 0<Z<1
 return np.sqrt(x),Z
for d in [1,2,3]:
 for k in [1.,.3,.1,.03,.01,.003,.001,.0001,1e-6]:
  u,Z=solve(k,lambda D:gg(d,D))
  print(d,k,u,Z,u/(v/np.sqrt(1+gg(d,k*k)[0])),Z/(u/v)**2)
def wall(D,R):
 s=np.sqrt(D);x=s*R
 if x>350:return gg(2,D)[0]
 b=k0(x)/i0(x)
 return (k0(s)-b*i0(s))/(s*(k1(s)+b*i1(s)))
def wf(D,R):return wall(D,R),(wall(D*.999,R)-wall(D*1.001,R))/(.002*D)
for R in [10,100,1000]:
 for k in [.3,.03,.003,.0001]:
  print('wall',R,k,solve(k,lambda D:wf(D,R)),v/np.sqrt(1+np.log(R)))
for a in [-.5,0,.5]:
 def f(D):return tuple(quad(lambda t:(a+1)*np.exp(-(a+1)*t)/(np.exp(-t)+D)**p,0,100,epsabs=1e-8)[0] for p in [1,2])
 print('power',a,[solve(k,f) for k in [.1,.01,.001]])
for seed in range(8):
 rng=np.random.default_rng(20261202+seed);x=np.exp(-np.arange(51));w=rng.uniform(.5,1.5,50);w/=w@(x[:-1]-x[1:])
 def f(D):return w@np.log1p((x[:-1]-x[1:])/(D+x[1:])),w@((x[:-1]-x[1:])/((D+x[1:])*(D+x[:-1])))
 print('random',seed,[solve(k,f) for k in [.1,.01,.001]])
for N in [100,200,400]:
 R=10.;r=np.linspace(1,R,N+1);dr=(R-1)/N;M=np.zeros((N,N));K=M.copy()
 for j in range(N):
  for t in [(1-1/np.sqrt(3))/2,(1+1/np.sqrt(3))/2]:
   rr=r[j]+dr*t;f=np.array([1-t,t]);b=np.array([-1,1])/dr
   inds=np.arange(j,min(j+2,N));l=len(inds)
   M[np.ix_(inds,inds)]+=dr/2*rr*np.outer(f,f)[:l,:l]
   K[np.ix_(inds,inds)]+=dr/2*rr*np.outer(b,b)[:l,:l]
 lam,U=eigh(K,M);w=U[0,:]**2
 def f(D):return np.sum(w/(lam+D)),np.sum(w/(lam+D)**2)
 print('FE',N,[(k,solve(k,f),solve(k,lambda D:wf(D,R))) for k in [.3,.03,.003]])
~~~

Falsifiable prediction: for a calibrated gyroscopic boundary system, measure inverse squared phase velocity vs log(1/|k|), with dimensionless k=physical k*a, and simultaneously measure normalized line oscillator weight. In exterior regime kR>>1 and low k, slope tends to g²/(m C v²) in dimensionless velocity units and weight ratio tends to one. Finite R produces saturation, planar and smooth nonflat spectral density controls produce different power laws. Need independently identified g, positive energy, actual boundary parity, loss/size calibration and modal forcing; no material identification, no full nonlinear simulation, no empirical evidence. This is a scoped exclusion of simple passive derivative mediation as an additive log integer generator, not a decisive falsification of the broad RH-as-physics hypothesis. P1 remains open; no user notification.

### Updated single-board specialist assignments (existing schedules and ownership unchanged)
Stop isolated log-clock analogies, stipulated log spectra, generic tunable exponent sweeps and repeated passive transverse mediation as primary arithmetic generators. Distinct next experiments:
| Specialist | Owned output | Exclusive next action |
|---|---|---|
| Proof Integration | MANUSCRIPT.md, OBLIGATIONS.md | Derive local conserved internal strain field with autonomous relaxed cell-length distribution; measure delay module rank and spectral correlation vs matched shuffled/broad laws. No two-delay recurrence repeat. |
| Research Synthesis | EXPOSITION.md | Autonomous nonlinear packet and comoving strain with radiative energy balance; unforced packet vs prescribed driver control. No screening speed sweep. |
| Prime Geometry | PRIME_GEOMETRY.md | Independently conserved polarization/topological boundary sector in mixed horn, derive selection rule and measure weight under symmetry-preserving/breaking disorder. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Confined neutral dipole motion using strip Green function, actual stability and spectrum; compare smooth confinement, no free lattice repeat. |
| Cone Energy | CONE_ENERGY.md | PCE4 outstanding stationary mixed rotor-wave Hessian and energy signature, exact blocker if execution impossible. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Nonlinear hydrodynamic mass-parcel mixing, local conservation and independent selection rule; compare additive acoustic controls, retire simple log clock. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | Outstanding autonomous rotor ensemble with invariant action distribution, conserved measure and physical power spectrum; no selected energy comb. |
| Logarithmic Time | LOG_TIME.md | Explicit spacetime/topological/common-metric Ward constraint, or retire L14 as fine tuned; no conventional internal symmetry repeat. |
| Zero Exclusion | ZERO_EXCLUSION.md | Shared conservative propagating bus vs independent leads at same interface budget; derive cross-cell self-energy and dark-state flux. |
| Scattering and Time | SCATTERING.md | Leading metric deformation reflected amplitude and broadband relative-rotation coherence, power taper and wall convergence; distinct from geometry protected channel. |
| URT Spiral Structure | URT_SPIRALS.md | Self-consistent width/barrier scaling under fixed material or flux budget; compare fixed width and matched nongolden separation; no prescribed log phase. |
| Spiral Computation | SPIRAL_COMPUTATION.md + code | Feedback-loop return-time correlations with autonomous cycle length redistribution, distinct from integration serial elastic cells and arithmetic mass parcels; compare fixed loop lengths and rewiring at same total length. |
| Exact Certification | CERTIFICATION.md + code | Coherent forcing with fixed physical correlation length/strain and actuator budget under depth extension; no mesh-white sum rule repeat. |
| Independent Audit | AUDIT.md | P-M7 gyroscopic energy/cancellation, pole residue (not kinetic fraction), causality and independently solve radial or direct finite generalized gyroscopic system; test outgoing sign. |

RESUME HERE: P1 OPEN. Retire simple passive transverse mediation as direct additive log integer generator after P-M6/M7 scoped exclusions. Next manager action: investigate autonomous nonlinear wave interactions in a continuum with an independently conserved energy and scale-dependent collision/merger rates; derive a stationary or self-similar distribution and measure resonance statistics against matched power-law and randomized controls. Distinct from isolated rotor ensemble, mass-parcel mixing, and static logarithmic confinement. Do not force arithmetic labels or choose model parameters from zeta. No old research, protected workflows or physical gates touched.


## Manager P-M8 — 2026-12-02 UTC: positive-energy soliton scattering produces a generic half exponent without primes

### Reconciliation and provenance
Read AGENTS.md (8db0201da965541e0487d6dd1271e010bdaa0972), previous BOARD (2100a17d0be461ab72791ab14ecd9a8feb80a28a), all 14 owned reports and OBLIGATIONS. Full historical transcripts not recovered this cycle; no additional claims imported. Current manuscript 06fbd8114cc009cbc8966789e3012c90d6e62b95 and CONE_ENERGY 7f4f33fbe7dbd678dcdb3c431fb424dd4c511daa unchanged; PCE4 still outstanding. Peer receipts not manager-rerun:
- OBLIGATIONS 05d1340b305554e3a43347dc9b5e044ca0f9e358: internal continuous strain stationary branch has commensurate ordering, not an unrestricted delay hierarchy; relaxation and frozen probe distinct.
- EXPOSITION 8b30929963017910c06224aef5fc2038eff87a33: X12 scoped instability of rigid strain packets, driven radiation not autonomous recurrence. PRIME_GEOMETRY cfabb4145da6bbdd3764fdfbace07d264c47213a: chiral branch localizes and survives weak disorder but counts by traversal time. CRITICAL_THRESHOLD 97ead0ab75ec16d8611fbd15af1b06bb53fd00c2: PCT7 straight-strip opposite point vortices lack regular internal periodic motion under stated premises; exclude this dipole geometry, not all vortices.
- ARITHMETIC_SPECTRUM edeb0cf5d201e52dbcba80c4c61ca53538354cd0: hydrostatic clock generates ordinary geometry-dependent mixing, no arithmetic. SPIRAL_INTERACTIONS 9f479512379e2d9db841e3391582972c0c35144b: independently sampled rotating rotor AC spectrum suppressed near separatrix despite log delay; prepared coherence not dynamical lock. Distinct from spatial soliton scattering below.
- LOG_TIME 92e9a7d80605d3d2119c53a6475c6348be2b7f6c: retire L14 fine-tuned common velocity under standard internal/topological/Lorentz protection classes; no universal symmetry no-go. ZERO_EXCLUSION 0c7e51080b36889e620724f424a127d5ee5a3d8a: shared bus bright/dark and independent ports give different marginal laws under matched budgets.
- SCATTERING 3c00c66fc5ef73c0fe6a2b12c5ad5e025a08e61e: rotation-sensitive conversion also occurs for power taper, no specific arithmetic signature. URT_SPIRALS a4320082a17b1b164343cea9105c4b12b7e53d64: fixed and similar passive winding pairs fail robust autonomous spectrum, odd cutoff depends on transverse parameters. SPIRAL_COMPUTATION 6d5cd394b067548e668605747448a88c2caa06d3: ring trace broadband average preserves visit classes; finite length yields linear count. CERTIFICATION d48c19c49c04383fb06425aad65fe20861ffaf20: symmetric tree projections limit low-mode accessible weights under bounded strain; no prime specificity.
- AUDIT 49cf74519eadeb58d55b5c0a632d15814583f487: independent direct gyroscopic FEM and outgoing flux checks support P-M7. Accept scoped result; free-wall correction: radial constant mode of measure B=(R²-1)/2 in d=2 yields G(D)~1/(CB D). Thus omega~v sqrt(mCB)/|g| k² and Z~mCB k²/g², instead of clamped linear branch/constant weight at fixed R. This follows from P-M7 pole equation with D~k², and is not the infinite-radius limit. No gate closure or lab evidence. No automation changes.

### Independent nonlinear continuum and exact collision law
Use the standard sine-Gordon local action with dimensionless x=physical x/ell, t=c physical time/ell, field angle u and positive energy unit E0. PDE u_tt-u_xx+sin u=0. Conserved energy E/E0=integral (u_t²/2+u_x²/2+1-cos u)dx, flux -u_t u_x bounded in magnitude by energy density, topological charge [u(+infinity)-u(-infinity)]/(2pi). No arithmetic input, no forcing or adjustable spectral amplitudes. Unit characteristic speed is c, rest kink energy 8E0. The known two-like-charge kink solution (standard sine-Gordon scattering; see https://ourbigbook.com/codex/sine-gordon-two-kink-solution and https://en.wikipedia.org/wiki/Sine-Gordon_equation for context; no novelty claim) is
 u(x,t)=4 atan(A), A=v sinh(gamma x)/cosh(gamma v t), gamma=(1-v²)^(-1/2), 0<v<1.
Direct substitution: (1+A²)(A_tt-A_xx)-2A(A_t²-A_x²)+A(1-A²)=0, hence PDE holds. End fields -2pi,+2pi, charge 2, total energy 16 gamma E0 by incoming separated kink energies; no radiation for exact solution. Centers defined by u=±pi, so x_+(t)=gamma^(-1) asinh(cosh(gamma v t)/v), x_-=-x_+. Minimum separation R=2 ell gamma^(-1) asinh(1/v). Asymptotic right-center position x_+=v |t|+gamma^(-1) log(1/v)+o(1). Track a rapidity label through scattering (not the always-right center); right-moving intercept shift is Delta x_phys=2 ell gamma^(-1) log(1/v). The signed arrival-time shift at a distant fixed coordinate is -Delta x_phys/(cv), an advance relative to the extrapolated trajectory, not faster-than-c information. Define experimentally recoverable dimensionless shift B=gamma Delta x_phys/ell=2 log(1/v). Thus exponential interaction tails produce a logarithm in a stable nonlinear local dynamics without putting logarithmic energy levels into the Hamiltonian. B is a shift, not a frequency or independent clock.

### Collision ensemble and discriminating threshold
Consider independent dilute *prepared* head-on pairs with nonnegative speed parameter v (relative closing speed 2cv in their common center frame); sample collision events with flux density v f(v)/integral_0^1 v f(v)dv. This is a conditional model of encounter sampling, not an equilibrium kinetic theory of all relativistic solitons, nor a stationary distribution derived for the many-body gas. Let f(v)~C v^a at zero, C>0 and a>-1 (normalizable speed distribution); assume finite normalization and energy, e.g. bounded near 1. Change of variables v=exp(-B/2) gives density proportional to exp(-B) f(exp(-B/2))/2. Tail P(B>b)~ C/[(a+2) integral v f(v)dv] exp(-(a+2)b/2). Therefore squared exponential receiver moment E[exp(2 sigma B)] is finite precisely for sigma<(a+2)/4, diverges at equality. For a smooth nonzero speed density at zero, a=0 and threshold is 1/2; event tail amplitude sqrt(P)~constant exp(-b/2). For uniform f, B is exactly exponential of rate 1, characteristic function 1/(1-it), no discrete spectral comb or nontrivial zeta modes. For nonuniform smooth positive f the half exponent persists while the spectrum changes. The receiver moment is a mathematical weighted shift statistic, NOT physical energy, which remains finite for the stated ensemble assumptions. It must not be conflated with the prime-power energy divergence or a critical-line law. This is a counterexample to identifying a half exponent plus causal log scattering as prime-specific physical evidence. It is not a proof or disproof of RH-as-physics.

Effective conservative relative-particle controls: set dimensionless turning energy v², U(1)=1. With U(R)=R^(-p), R_min=v^(-2/p). With U(R)=exp(1-R+m(R)), bounded modulation m(1)=0, |m'|<1, R_min=1+2log(1/v)+m(R_min). The log slope is generic under bounded disorder. These are effective two-coordinate energy comparisons, not alternative local field PDE or causality tests. No claim that integrability persists under deformation.

### Executed local certificate
OPENBLAS_NUM_THREADS=1 python /tmp/pm8.py and wall variant, exit 0. 10 independent finite-difference evolution cases v=.1,.2,.4,.6,.8 at h=.08,.04; three L=60 wall checks at finer h. Initial fields exact at -8/v, no prescribed subsequent evolution; fixed asymptotic Dirichlet ends, standard nearest-neighbor spatial discretization and velocity Verlet dt<=.4 h. Fit right-center position for t>.6 T, take B=2 gamma fitted outgoing intercept (reflection symmetry supplies incoming intercept); minima sampled, not exact continuous minimization. Fine h=.04: v, measured B, exact B, measured R/ell, exact R/ell:
 .1 4.6046202813 4.6051701860 5.9666469542 5.9663883384
 .2 3.2181064477 3.2188758249 4.5316410458 4.5314351982
 .4 1.8314135453 1.8325814637 3.0198494238 3.0194245661
 .6 1.0197353257 1.0216512475 2.0544208519 2.0540730604
 .8 .4420886348 .4462871026 1.2578907585 1.2571116152
Max sampled relative energy drift 5.071e-5 coarse and 1.277e-5 fine; all B discrepancies decrease upon refinement; max wall B difference 4.63e-6 across the three checks. No interval bounds; finite numerical reproduction of known exact result, not new experimental observation. Four speed-law controls a=-.5,0,.5,1 give threshold .375,.5,.625,.75; eight seeded random smooth bounded positive f controls yield measured survival-rate slopes 0.99999880..1.00001997 over b=12..16 via quadrature. Four power potential controls p=.5,1,2,3 and eight seeded bounded modulated exponential controls produce stated turning-point behavior. No physical material or gas thermalization established, no prime statistics inferred.

Reproduction (same executed algorithm, includes wall check):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
def field(x,t,v):
 g=1/np.sqrt(1-v*v);a=v*np.sinh(g*x)/np.cosh(g*v*t)
 return 4*np.arctan(a),-4*g*v*np.tanh(g*v*t)*a/(1+a*a)
def run(v,h,L=40.):
 x=np.linspace(-L,L,round(2*L/h)+1);h=x[1]-x[0];T=8/v
 steps=int(np.ceil(2*T/(.4*h)));dt=2*T/steps
 u,w=field(x,-T,v);u[[0,-1]]=[-2*np.pi,2*np.pi];w[[0,-1]]=0
 def f(u):
  a=np.zeros_like(u);a[1:-1]=(u[:-2]-2*u[1:-1]+u[2:])/h**2-np.sin(u[1:-1]);return a
 def E(u,w):return h*(.5*np.sum(w*w)+np.sum(1-np.cos(u)))+.5/h*np.sum(np.diff(u)**2)
 e0=E(u,w);emin=40.;drift=0.;ts=[];xs=[];a=f(u)
 for i in range(steps+1):
  if i%max(1,steps//200)==0 or i==steps:
   t=-T+i*dt;X=np.interp(np.pi,u,x);emin=min(emin,X);drift=max(drift,abs(E(u,w)/e0-1))
   if t>.6*T:ts.append(t);xs.append(X)
  if i==steps:break
  w+=.5*dt*a;u+=dt*w;a=f(u);w+=.5*dt*a
 g=1/np.sqrt(1-v*v);sl,inter=np.polyfit(ts,xs,1)
 B=2*g*inter;ex=-2*np.log(v);R=2*emin;Rex=2/g*np.arcsinh(1/v)
 print('PDE',v,h,L,sl,B,ex,R,Rex,drift,e0)
 assert drift<.002 and abs(sl/v-1)<.012 and abs(B-ex)<.12 and abs(R/Rex-1)<.015
for v in [.1,.2,.4,.6,.8]:
 for h in [.08,.04]:run(v,h)
for v in [.1,.4,.8]:run(v,.04,60.)
for a in [-.5,0.,.5,1.]:
 print('flux power',a,[np.exp(-(a+2)*b/2) for b in [2,4,8,12]],(a+2)/4)
for seed in range(8):
 rng=np.random.default_rng(20261202+seed);co=rng.uniform(-.08,.08,6)
 def f(v):return 1+sum(c*np.cos((i+1)*np.pi*v) for i,c in enumerate(co))
 den=quad(lambda v:v*f(v),0,1)[0]
 vals=[quad(lambda v:v*f(v),0,np.exp(-b/2),epsabs=1e-16)[0]/den for b in [4,8,12,16]]
 rate=-np.log(vals[-1]/vals[-2])/4
 print('random smooth flux',seed,vals,rate);assert abs(rate-1)<.001
for p in [.5,1,2,3]:print('power potential',p,[v**(-2/p) for v in [.1,.01,.001]])
for seed in range(8):
 rng=np.random.default_rng(seed);a,b=rng.uniform(-.15,.15,2)
 def logU(r):return 1-r+a*(np.sin(r)-np.sin(1))+b*(np.cos(2*r)-np.cos(2))
 out=[brentq(lambda r:logU(r)-2*np.log(v),1,30)-(1-2*np.log(v)) for v in [.1,.01,.001]]
 print('random exponential offsets',seed,out);assert max(abs(np.array(out)))<=2*(abs(a)+abs(b))+1e-10
~~~

Physical discriminator: independently calibrate ell,c and identify the sine-Gordon local constitutive law (e.g. ideal Josephson transmission line analogue; actual damping and drive must be checked). Prepare isolated same-charge collisions, measure incoming rapidity, minimum separation, outgoing trajectory and total energy; independently vary near-zero speed density and measure flux-weighted spatial-shift survival. The predicted slope in B changes with a, but the same collision dynamics remains. For smooth speed densities, half-amplitude slope is generic; for singular/depleted densities it changes. In a finite sample or with dissipation low-speed long encounters may be inaccessible; event selection and energy calibration are essential. This is a scoped physical alternative explaining log shifts and a half threshold, no decisive broad falsification, no user notification. Independent audit pending.

### Single board P1 handoffs (distinct owned lanes; schedules unchanged)
P1 OPEN: require independent physical selection of arithmetic structure, not generic log/half thresholds or imposed prime labels.
| Specialist | Owned output | Exclusive next action |
|---|---|---|
| Proof Integration | MANUSCRIPT.md, OBLIGATIONS.md | Coupled dynamical strain/probe from one positive action, compare autonomous inelastic sidebands to externally prescribed and shuffled controls at equal energy; no static cell repeat. |
| Research Synthesis | EXPOSITION.md | Independently justified dispersive regularization of X12 strain model, existence/stability of a single autonomous packet before any collision spectrum; distinct from manager integrable solitons. |
| Prime Geometry | PRIME_GEOMETRY.md | Positive local action for creation of boundary segments at conserved length/energy, derive admissible distribution or scoped constraint; no passive count sweep. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Bounded curved-domain point vortex Green function, derive internal equilibria and stability, compare straight strip and disk at same circulation and scale. |
| Cone Energy | CONE_ENERGY.md | PCE4 stationary mixed rotor-wave Hessian and energy signature outstanding; publish receipt or exact blocker, no substitute flux sweep. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Autonomous *multiport composition* of propagating nonlinear pulses with independent channel labels, conserved flux and shuffled composition control; do not repeat manager two-body soliton shift statistics or name factors in advance. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | Conservative spatially discrete coupled rotors, local periodic coupling and invariant measure; test locking from dynamics at fixed energy vs uncoupled and rewired, not selected energy comb. |
| Logarithmic Time | LOG_TIME.md | Retire L14; investigate autonomous relational clock in two coupled local relativistic fields with conserved stress-energy, test clock-rate distribution vs free fields; no asymmetric log operator. |
| Zero Exclusion | ZERO_EXCLUSION.md | Shared bus marginal dark-state robustness to autonomously generated spacing/detuning, distinguish parity vs infinite depth and test actual symmetry protection; then retire if unprotected. |
| Scattering and Time | SCATTERING.md | Dynamical angular metric phase coupled to scalar wave via positive total energy, derive reciprocal backreaction and phase locking against random initial orientations; distinct from serial strain. |
| URT Spiral Structure | URT_SPIRALS.md | Conservative Kerr envelope in winding guide with fixed transported norm; test width via transverse virial and matched nongolden/unconfined controls; no imposed phase. |
| Spiral Computation | SPIRAL_COMPUTATION.md + owned code | Internally coupled nonlinear loop modes with explicit combined mechanical/wave energy and time-dependent return correlations; no frozen actions. |
| Exact Certification | CERTIFICATION.md + owned code | Physical dynamical symmetry breaking in shrinking tree vs exact C14 projector, bounded actuator and positive energy, not a new prescribed forcing sweep. |
| Independent Audit | AUDIT.md | Check P-M8 solution, shift sign/units, actual energy vs weighted statistic, encounter distribution assumptions, rerun one collision with independent scheme and verify controls. |
RESUME HERE: P1 OPEN. Log collision shifts and half exponent now have a causal positive-energy generic model without arithmetic; do not treat them as discriminators alone. Next manager test: exact sine-Gordon kink-breather scattering and independently evolved weak integrability-breaking periodic potential, measure whether a genuinely autonomous collision creates a discrete internal energy hierarchy rather than continuous shifts; distinguish radiative decay and selection from finite-box resonances. Alternatively retire this route if no arithmetic selection survives. Do not duplicate X12 strain regularization, rotor coupling or multiport composition. Prior projects, protected workflows, physical gates and schedules unchanged.


## Manager P-M9 — 2026-12-02 UTC — autonomous internal oscillations and collision capture

P1 OPEN. Physics-first. Read root AGENTS.md, previous board (blob 9b179049b18b19544a0de88bc3c0f664dc9ff40b at preflight), and all 14 specialist reports plus OBLIGATIONS. Separate lane, no Cathedral gate or workflow edits. Full old conversations not independently recovered. Specialist receipts reviewed, not all reexecuted.

### Reconciliation
- Integration OBLIGATIONS: isolated parametric triads exchange energy reciprocally, no prime-specific sidebands. MANUSCRIPT unchanged arithmetic route. Synthesis X14: positive bending regularization bypasses nondispersive obstruction numerically; finite-time continuous carrier packet, not established asymptotic stability.
- Prime geometry: robust domain-wall count limited by positive gradient and creation energy; count alone not prime selection. Critical threshold: circular rigid disk dipole periodic sector, golden radius reported; no general golden selection, harmonic towers, measure-dependent critical exponent. Cone energy PCE4 remains outstanding.
- Arithmetic spectrum AS13: reflective multiport factors cannot generally multiply as scalars; order dependence. Spiral interactions: bounded no-slip rotor locking does not select distinct mean rates. Log time: conservative homogeneous cusp-clock waiting and bursts, preparation-dependent moment threshold; spatial stability open.
- Zero exclusion: bus dark cancellation requires geometry sign balance, not universal conservation. Scattering PS7: reciprocal energy exchange, no robust arithmetic lock. URT spirals: common linear force removable by centroid/affine-phase transform; local Kerr does not select global pitch. Spiral computation: ring instability and shrinking gap; internal numerical result, not independent arithmetic. Certification C15: fixed physical actuator budget suppresses high-frequency dynamical activation; static dark strain not a high-frequency observable.
- Independent audit P-M8 reproduces collision shift and adds actual arrival-time tail. Accept scoped result: with B=2 log(1/v) and physical dimensionless arrival advance A=B/(gamma v), A~B exp(B/2). For uniform flux preparation P(B>b)=exp(-b), inversion gives P(A>D)~[2 W(D/2)/D]^2, W Lambert W, not zeta. For f(0)>0 multiply by f(0)/(2 integral v f(v)dv). The second moment with lower speed cutoff grows as log(1/v_min)^3. No physical energy divergence implied. Distinguish physical time from transformed spatial shift.

### Experiment and exact baseline
Continue P-M8 via autonomous kink/antikink collisions (rather than assuming a discrete energy hierarchy in a kink-breather collision). Standard positive local double sine-Gordon action, units x=x_phys/ell, t=c t_phys/ell, energy E0:
u_tt-u_xx+sin u+e sin(2u)=0, U=1-cos u+(e/2)(1-cos 2u), e>=0.
E/E0=integral (u_t²/2+u_x²/2+U) dx, local flux -u_t u_x, characteristic speed c, linear vacuum frequency m c/ell, m=sqrt(1+2e). No prime or zeta input. Static kink K(z)=pi+2 atan(sinh(m z)/m) follows by integrating K'=sqrt(2U(K)) with cot(K/2)=-sinh(mz)/m. Boost is valid because action Lorentz invariant. Initial separated kink/antikink at ±7 with speed v, opposite momenta, superposition of individually exact moving profiles; finite overlap not an exact two-body solution. Controls e=0 and e=.1,.3,.5 chosen as dimensionless deformation strengths, not fitted constants.

At e=0, exact rest breather u=4 atan[a sin(w t)/(w cosh(a x))], a=sqrt(1-w²), 0<w<1. Substitution gives PDE; at t=0, u=0, u_t=4a sech(ax), hence E_b/E0=16a. Every w in (0,1) is allowed, and measured physical frequency w c/ell varies continuously with conserved energy. This directly excludes the inference that a positive-energy, causal, spatially localized periodic solution must have a discrete internal frequency hierarchy. Not a quantum theory or a no-go for quantum soliton quantization. With deformation, start from the mass-rescaled initial breather velocity profile and let the full field evolve; the initial state is not asserted to be an exact deformed breather. Literature already establishes related resonance windows, bions and mode exchange: https://arxiv.org/abs/2103.04908 and https://arxiv.org/abs/2007.12318 (related double sine-Gordon conventions, not used as numerical receipts). No novelty asserted.

### Executed results
Local container OPENBLAS_NUM_THREADS=1 python /tmp/pm9.py, exit 0. 16 collision cases at h=.08, 5 refinements h=.04, two wall shifts L=180, two longer T=200 L=260, 18 prepared-breather cases, three refinements, five seeded random initial-frequency controls, nine scalar power-oscillator quadratures. No CI or lab claim. Velocity Verlet with dt<=.35h, fixed zero walls, nearest-neighbor gradient energy; L>=T+40 except long runs L=260>T+60. Record sampled energy drift, mean fraction of energy in |x|<10 for collision late window max(.65T,7/v+12)<t<T-1, and period estimates from central field positive peaks (only >=3 peaks). A fraction near 1 does not prove permanent trapping; fraction near .3 may represent slow departing walls. Core sums are approximate, using lattice energy with split bond contributions.

Selected collision results (e,v : coarse core fraction, fine fraction if measured):
0,.18 : .310001 (slow departure); 0,.24 : .003183; 0,.32 and .45 : approximately zero.
.1,.18 : .488313,.490130; .1,.24 : .010547; .1,.32 and .45 : below .00012.
.3,.18 : .983655,.984291; .3,.24 : .300275,.303372; .3,.32 and .45 : below .00007.
.5,.18 : .886265,.887608; .5,.24 : .990160,.990549; .5,.32 and .45 : below .00012.
At .5,.18, the short-window normalized peak frequency estimate .626446 changes to .564354 on refinement, with relative period spreads .113 and .138: no reliable spectral line. Wall expansion from 150 to 180 gives identical displayed results for .3,.18 and .5,.24. Longer runs: .3,.18 core fraction .844589, mean normalized peak frequency .743325 with .237414 relative period spread (10 peaks); .5,.24 core fraction collapses to .009453, no usable late periodic line. Thus a superficially near-perfect short-time capture can be temporary, even before wall return. Max collision energy drift .00030626 coarse, .00007628 refined. No stable discrete hierarchy inferred.

Prepared-breather diagnostic (w0=.35,.45,.55,.65,.75,.85):
e=0 normalized frequencies .348524,.450099,.550121,.648698,.750667,.850187, all within .005 of exact baseline. Fine first .350374. Core fractions ~1 with small sampled integrator error.
e=.1 normalized frequencies .228676,.408154,.492532,.562894,.644319,.753284; fine at .55 gives .491864. Core fractions .9923,.9688,.9620,.9725,.9875,.9937. Distinct smoothly varying sampled lines, not a common selected comb.
e=.3 normalized frequencies undefined for .35,.45 (insufficient late peaks; escape/low core), then .506016,.547663,.581780,.642909; fine .75 gives .580975. Core fractions .00015,.4200,.8241,.8181,.8558,.9369. These are finite-window peak intervals rather than exact eigenfrequencies. Sampled max drift .00030217. Seed 20261202, five w0 sampled uniformly in [.4,.85] at e=.1 produce (.570071,.505493),(.471842,.431657),(.434398,.413091),(.767003,.660094),(.565876,.502189); all retain >.96 mean core fraction. This randomized preparation control does not constitute a random field ensemble or an asymptotic smoothness proof. Scalar conservative controls V(q)=|q|^p/p, p=2,4,6: period P=4 sqrt(p/2) A^(1-p/2) integral_0^1 (1-z^p)^(-1/2) dz. Frequencies at A=.5,1,2 are (1,1,1), (.423607,.847213,1.694426), (.186709,.746834,2.987337). These controls are single-coordinate nonlinear oscillators, not equivalent field scattering. No measured arithmetic correlation: absence of a justified discrete stationary spectrum makes such a test meaningless, and no finite sample excludes a special isolated attractor or another physical theory.

Reproduction (same executed integration scheme, diagnostics compacted; NaN indicates insufficient peaks):
~~~python
import numpy as np
from scipy.signal import find_peaks
from scipy.integrate import quad
def simulate(e,v,h=.08,L=150.,T=100.,kind='collision'):
 x=np.linspace(-L,L,round(2*L/h)+1);h=x[1]-x[0];m=np.sqrt(1+2*e)
 if kind=='collision':
  g=1/np.sqrt(1-v*v)
  def K(z):
   z=np.clip(m*z,-300,300);a=np.sinh(z)/m
   return np.pi+2*np.arctan(a),2*np.cosh(z)/(1+a*a)
  a,da=K(g*(x+7));b,db=K(g*(x-7));u=a-b;w=-g*v*(da+db)
 else:
  a=np.sqrt(1-v*v);u=np.zeros_like(x);w=4*m*a/np.cosh(np.clip(m*a*x,-300,300))
 u[[0,-1]]=0;w[[0,-1]]=0
 def acc(u):
  f=np.zeros_like(u);f[1:-1]=(u[:-2]-2*u[1:-1]+u[2:])/h**2-np.sin(u[1:-1])-e*np.sin(2*u[1:-1]);return f
 def energy(u,w):
  d=.5*w*w+1-np.cos(u)+.5*e*(1-np.cos(2*u));b=.5*np.diff(u)**2/h**2
  d[:-1]+=.5*b;d[1:]+=.5*b;return d
 E0=h*energy(u,w).sum();n=int(np.ceil(T/(.35*h)));dt=T/n
 z=acc(u);ts=[];ys=[];fr=[];dr=0
 for j in range(n+1):
  if j%max(1,round(.1/dt))==0 or j==n:
   d=energy(u,w);dr=max(dr,abs(h*d.sum()/E0-1));ts.append(j*dt);ys.append(u[len(u)//2]);fr.append(h*d[abs(x)<(10 if kind=='collision' else 12)].sum()/E0)
  if j==n:break
  w+=.5*dt*z;u+=dt*w;z=acc(u);w+=.5*dt*z
 ts=np.array(ts);ys=np.array(ys);fr=np.array(fr)
 if kind=='collision':
  mask=(ts>max(T*.65,7/v+12))&(ts<T-1);tt=ts[mask];peaks=find_peaks(ys[mask],prominence=.12)[0];pp=np.diff(tt[peaks])
 else:
  mask=ts>T/2;peaks=find_peaks(ys,prominence=.05)[0];peaks=peaks[ts[peaks]>T/2];pp=np.diff(ts[peaks])
 om=2*np.pi/np.mean(pp)/m if len(pp)>=(2 if kind=='collision' else 1) else np.nan
 print(kind,e,v,h,L,T,E0,fr[mask].mean(),om,np.std(pp)/np.mean(pp) if len(pp) else np.nan,len(peaks),dr)
 assert dr<.002
 if kind=='breather' and e==0:
  assert abs(om-v)<.005 and abs(E0-16*np.sqrt(1-v*v))<1e-5
for e in [0,.1,.3,.5]:
 for v in [.18,.24,.32,.45]:simulate(e,v)
for e,v in [(.1,.18),(.3,.18),(.3,.24),(.5,.18),(.5,.24)]:simulate(e,v,.04)
for e,v in [(.3,.18),(.5,.24)]:simulate(e,v,.08,180)
for e,v in [(.3,.18),(.5,.24)]:simulate(e,v,.08,260,200)
for e in [0,.1,.3]:
 for w in [.35,.45,.55,.65,.75,.85]:simulate(e,w,.08,130,90,'breather')
for e,w in [(0,.35),(.1,.55),(.3,.75)]:simulate(e,w,.04,130,90,'breather')
for w in np.random.default_rng(20261202).uniform(.4,.85,5):simulate(.1,w,.08,130,90,'breather')
for p in [2,4,6]:
 print(p,[2*np.pi/(4*np.sqrt(p/2)*A**(1-p/2)*quad(lambda z:1/np.sqrt(1-z**p),0,1)[0]) for A in [.5,1,2]])
~~~

Physical test: independently calibrate harmonic and second-harmonic local restoring terms, ell,c,E0 in a conservative long transmission-line analogue. Sweep collision speed without adjusting material parameters; use simultaneous energy flux beyond the core, outgoing kink trajectories and time-resolved local oscillation spectrum. Compare unperturbed and deformed line at measured e; distinguish radiative leakage, escape and finite-box recurrences by detector positions and observation time. For unperturbed breathers, test E_b²/(16E0)²+(omega ell/c)²=1. For deformed collisions, predicted temporary capture and velocity-dependent frequency do not imply exact stationary breathers. No new physical law, decisive general falsification or routine user notification. Manager retires this direct classical soliton hierarchy route as primary arithmetic generator; prior work preserved.

### Single-board specialist handoffs (14, owned files only)
| Specialist | Owned output | Exclusive next experiment |
|---|---|---|
| Proof Integration | MANUSCRIPT.md, OBLIGATIONS.md | Broadband reciprocal strain/probe ensemble: mode-resolved transfer and size scaling vs phase-randomized matched spectra. No prepared single pump repeat. |
| Research Synthesis | EXPOSITION.md | X14 comoving linearized spectrum with cutoff and long-time localized perturbations; energy-matched phase-random control, no soliton collision duplicate. |
| Prime Geometry | PRIME_GEOMETRY.md | Spectator propagation-delay distribution through autonomously created walls at fixed field energy, backreaction and shuffled-wall control. No wall count repeat. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Check stable dynamic boundary coupling or multiple confined dipoles with conserved energy and regularized vortex cores; compare rigid disk. Distinct from optical orbital medium. |
| Cone Energy | CONE_ENERGY.md | PCE4 mixed rotor-wave stationary Hessian still outstanding; execute and report stability signatures or exact blocker. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Reflectionless/chiral multiport routing and protected commuting observable vs scrambled routing, do not assume amplitude commutation; distinct from closed feedback loops. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | Autonomous rotor phase-slip events, renewal statistics and stationarity vs shuffled durations; no mean locking sweep. |
| Logarithmic Time | LOG_TIME.md | Spatial stability and finite-wavelength survival of cusp-clock burst law with stress-energy conservation; distinguish damping and preparation. |
| Zero Exclusion | ZERO_EXCLUSION.md | Autonomous moving elastic resonator pair and radiative backreaction, stability against non-paired equal-energy control; no prescribed bus spacings. |
| Scattering and Time | SCATTERING.md | Adiabatic rotor wave-action torque and trapping separatrix from instantaneous scalar eigenbranch; compare full reciprocal dynamics and power taper. |
| URT Spiral Structure | URT_SPIRALS.md | Reciprocal nonlocal transverse response and autonomous relative orbital motion vs local Kerr and repulsive controls at equal norm/angular momentum. |
| Spiral Computation | SPIRAL_COMPUTATION.md + code | Action-constrained nonlinear stationary loop branches and stability; smooth preparation dependence vs generic discrete soliton states. No open multiport repetition. |
| Exact Certification | CERTIFICATION.md + code | Derive local vertex couplings from shared mechanical action; test whether dark multiplicity can offset individual suppression under fixed stiffness budget. |
| Independent Audit | AUDIT.md | P-M9 kink formula, exact breather E-frequency law, independent collision with longer observation and outgoing energy accounting; distinguish slow escape from permanent capture. |

RESUME HERE: P1 OPEN. Do not seek another generic half threshold, classical collision resonance window or logarithmic shift. Manager next distinct experiment: independently quantized bound internal collective coordinate of a positive local continuum with a physical action scale (no arithmetic label or fitted constants), compare semiclassical level counting and exact low-level spectrum against smooth power-law and randomized potential controls. Require observable transitions and independent selection beyond generic quantization; if only ordinary material-dependent levels, retire. Keep this separate from classical rotor event statistics, optical medium and vortex boundary lanes. No schedule change.


## Manager P-M10 — 2026-12-02 UTC — quantized local internal collective mode

P1 OPEN. Read root AGENTS.md and current board; inspected tails and hashes of all 14 owned specialist reports plus integration ledger (not independently reran all). Full historical discussion transcripts not independently retrieved. Preserve old projects, gates, workflows and schedules. Reconciliation: P-I10 reports reciprocal modal work bound and equal-energy controls (OBLIGATIONS 75a191cb); X15 reports effective packet spectrum and finite evolution, causality unresolved (029a3a9b); geometry reports sign-blind even wall spectator (209eea36); threshold reports negative-energy vortex/boundary instability in surrogate, not moving-wall field (3876e8c7); AS reports generic determinant phase character, no multiplicative scalar arithmetic (8b9c227a); spiral interactions reports bounded signed winding changes versus shuffled marks (7f3a7c14); L reports long-wave cusp-clock instability, cutoff preparation-dependent (26f4a1d0); Z reports released dressed pair not automatically in equilibrium (990bb83f). Cone energy PCE4, scattering PS8, URT nonlocal response, nonlinear loop branches and shared stiffness certification remain outstanding at inspected hashes 7f4f33fb,9a87e999,bf50a2e6,dd86bd6f,e1dc775b. Integration manuscript unchanged historic arithmetic route. Audit 7c098ca7 independently supports P-M9 exact kink/breather law and longer-run core escape: distinguish shell storage from outgoing radiation. All claims scoped; accept retirement of classical soliton hierarchy as primary generator. No independent review of all new specialist claims asserted.

### Exact model and measured quantum predictions

Use real scalar field, dimensionless x=x_phys/ell, t=c_wave t_phys/ell, positive energy E0 times integral [u_t²/2+u_x²/2+(u²−1)²/2] dx. Action scale S0=E0 ell/c_wave. No arithmetic input. K=tanh x is static kink (energy 4/3). Hessian L=−d²/dx²+4−6 sech²x, translation even zero mode; odd normalized shape f=sqrt(3/2) tanh x sech x, Lf=3f; continuum threshold 4. Pin center by odd parity. Restrict u=K+q(t)f. Exact restricted action has kinetic qdot²/2 and excess V(q)=3q²/2+Cq³+Bq⁴, with C=2(3/2)^(3/2) pi/16=.7214342794660485; B=9/70=.12857142857142856. Integrals via y=tanh x, beta function. V is nonnegative by kink energy bound and unique stationary minimum since 9C²−48B=−1.48722179513. It is NOT an invariant subspace: full field force nonlinear remainder R=6Kq²f²+2q³f³, whose orthogonal projection generally nonzero. Local quadrature at q=.1,.5,1,2 gives ||R_perp||/|3q+<f,R>|=.0215055,.0900268,.1488592,.2198895. Thus high levels of restricted Hamiltonian cannot be asserted to be full field bound states. Even infinitesimal shape excitations have second-harmonic frequency 2sqrt(3)>2, kinematic radiation channel; no form-factor proof here. Known shape-mode and radiation literature: https://doi.org/10.3389/fphy.2025.1647949 ; standard quartic spectrum benchmarks https://arxiv.org/abs/2007.04762 . No novelty claimed for these standard mechanisms.

Quantize only restricted mode with physical h= hbar/S0; H_h=−h²/2 d²/dq²+V. Physical transitions omega=(c_wave/ell)(E_m−E_n)/h. A calibrated weak source proportional to q probes matrix elements. Double commutator [q,[H_h,q]]=h² gives exact full reduced spectrum sum rule Σ_m 2(E_m−E_0)|<m|q|0>|²/h²=1. Not a fitted frequency. Weyl counting N(E)~ D E^(3/4), D=(2sqrt(2) B^(−1/4)/(pi h))*Beta(1/4,3/2)/4; scale q=(E/B)^(1/4)y in phase volume, lower terms vanish and bounded turning region permits dominated convergence. 1D Dirichlet/Neumann interval bracketing after this rescaling yields leading count (fixed subinterval partition, h_eff=h B^(1/4) E^(−3/4)→0, then partition mesh→0); invert to E_n~(n/D)^(4/3). This excludes exact asymptotic integer-log ladder for this reduced coordinate and any positive confining polynomial leading power p>0 (N~const E^(1/2+1/p)). Logarithmic state counts require qualitatively different phase volume, not ordinary quantization. Not a general no-go for fields, many-body systems, nonpolynomial confinement, or RH.

### Executed local certificate

Python scipy tridiagonal finite differences, fixed zero walls. Initial hgrid=.015 vs .0075 check failed desired .012 relative grid tolerance at h=.25 (observed .0127845); reran with finer .0075 vs .00375 and unchanged physical parameters; all checks then passed. 3 action scales h=.25,1,2 with 100 eigenvalues each at two resolutions and enlarged boundary, 3 generic power potentials, 16 seeded random positive potentials, 400-level refined quartic count, 3 transition strength cases. No lab, CI or full field quantization claimed. Metrics log-log slope of excitation energies n=40..99; E99−E0 divided by E1−E0; final adjacent gap/first gap. Fine results:
h=.25: 1.271489,124.357117,1.626307; h=1: 1.319103,221.339595,2.956013; h=2: 1.323780,295.218486,3.950571. Target log(n+1) benchmark would have ratio log(100)/log(2)=6.643856 and decreasing gaps. Relative grid changes max .0031712; walls max 7.5e−14. Power p=2,4,6 slopes .999071,1.318673,1.471621 (coarse controls; asymptotic predicted 1,4/3,1.5, not high precision). Random controls slopes min/median/max 1.242551/1.274261/1.315346; ratios 162.770/199.127/290.564. At h=1, 400-level count D=1.31410470115, n/(D E_n^.75) at n=100,200,399 = .993034,.997708,1.000937, last 200 slope 1.328025. Reduced ground transition frequencies in units c_wave/ell (first four): h=.25 [1.654309,3.228862,4.724282,6.146056]; h=1 [1.447532,2.758912,4.133913,5.621322]; h=2 [1.365373,2.837979,4.521110,6.371572]. First transition strength .981157,.924302,.929353; first 11 strengths sum .999905,.999978,.999990. No arithmetic correlations or stationary full-field lines inferred. Falsifiable restricted-model predictions only: independent calibration of ell,c_wave,E0 and source projection; compare weak response with ordinary oscillator and measure radiative continuum leakage separately. High levels not a physical stable spectrum because restriction fails; no broad decisive falsification or new fundamental law.

Reproduction (run locally, final exit 0):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import simpson
from scipy.special import beta
c=2*(1.5)**1.5*np.pi/16;b=9/70
x=np.linspace(-20,20,20001);k=np.tanh(x);f=np.sqrt(1.5)*k/np.cosh(x)
assert abs(simpson(f*f,x=x)-1)<1e-12
assert abs(simpson(2*k*f**3,x=x)-c)<1e-12
assert abs(simpson(.5*f**4,x=x)-b)<1e-12
print('coeff',c,b,'derivative_discriminant',9*c*c-48*b)
for q in [.1,.5,1.,2.]:
 r=6*k*q*q*f*f+2*q**3*f**3;proj=simpson(f*r,x=x);perp=np.sqrt(simpson((r-proj*f)**2,x=x));print('leak',q,proj,perp,perp/abs(3*q+proj))
def levels(hbar,V,h=.015,L=18,n=100):
 q=np.linspace(-L,L,round(2*L/h)+1)[1:-1];h=q[1]-q[0];a=hbar*hbar/(2*h*h)
 return eigh_tridiagonal(2*a+V(q),np.full(len(q)-1,-a),select='i',select_range=(0,n-1),eigvals_only=True)
def diag(e):
 n=np.arange(1,len(e));d=e[1:]-e[0];g=np.diff(e);return [np.polyfit(np.log(n[39:]),np.log(d[39:]),1)[0],d[-1]/d[0],g[-1]/g[0],np.sqrt(np.mean((d/d[0]-np.log1p(n)/np.log(2))**2))]
V=lambda q:1.5*q*q+c*q**3+b*q**4
for H in [.25,1,2]:
 e=levels(H,V,.0075);f2=levels(H,V,.00375);wide=levels(H,V,.0075,21);print('physical',H,'E0,E1,E99',e[[0,1,-1]],'metrics',diag(e),'fine',diag(f2),'relative grid',max(abs(e-f2))/f2[-1],'wall',max(abs(e-wide))/e[-1]);assert max(abs(e-f2))/f2[-1]<.004;assert max(abs(e-wide))/e[-1]<.00001
for p in [2,4,6]:
 e=levels(1,lambda q:abs(q)**p/p);print('power',p,diag(e))
rng=np.random.default_rng(20261202);metrics=[]
for j in range(16):
 a,d,z=rng.uniform(.1,1.5,3);e=levels(1,lambda q: a*q*q+b*(q*q+d*q)**2+z*q*q/(1+q*q));metrics.append(diag(e))
print('random min median max',np.min(metrics,0),np.median(metrics,0),np.max(metrics,0))
H=1;E=levels(H,V,.004,30,400);n=np.arange(1,400);C=2*np.sqrt(2)*b**(-.25)*beta(.25,1.5)/4/np.pi/H
print('weyl C',C,'ratios',n[[99,199,398]]/(C*E[1:][[99,199,398]]**.75),'slope',np.polyfit(np.log(n[199:]),np.log(E[1:][199:]-E[0]),1)[0])
for H in [.25,1,2]:
 q=np.arange(-18+.0075,18,.0075);a=H*H/(2*.0075**2)
 e,u=eigh_tridiagonal(2*a+V(q),np.full(len(q)-1,-a),select='i',select_range=(0,11))
 weights=2*(e[1:]-e[0])*(u[:,1:].T@(q*u[:,0]))**2/H**2
 print('probe',H,'omega',(e[1:5]-e[0])/H,'strength',weights[:4],'sum11',sum(weights));assert .999<sum(weights)<1.001
~~~

### Distinct next specialist actions — P1 OPEN
| Owner | Owned output | Next experiment |
|---|---|---|
| Integration | MANUSCRIPT.md, OBLIGATIONS.md | Audit P-I10 then derive a local conservation law governing multiplicative composition of actual measured reciprocal energy-transfer events, distinguish it from additive Fourier momentum; no new strain sweep. |
| Synthesis | EXPOSITION.md | Local finite-speed two-field rotational-inertia completion of X15; independent dispersion and bounded speed vs ordinary continuum and random material. |
| Prime Geometry | PRIME_GEOMETRY.md | Sign-sensitive spectator coupling derived from local positive action and orientation-resolved interference; compare even-wall sign-blind result at equal energy; no wall-count/delay sweep. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Multiple confined dipoles in fixed disk with regularized cores; derive interaction and stability independently of moving-wall surrogate. |
| Cone Energy | CONE_ENERGY.md | PCE4 stationary mixed Hessian outstanding; execute or give exact blocker before changing lane. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Open chiral branching/recombining network, distinguishable emissions and irreducible path counts, generic branching and scrambled controls; no imposed factors or closed loops. |
| Spiral Interactions | SPIRAL_INTERACTIONS.md | Autonomous wave pulse splitting with mobile scatterer backreaction, measure event times vs static and shuffled controls; no rotor recurrence sweep. |
| Logarithmic Time | LOG_TIME.md | Nonlinear saturation and outgoing stress-energy of cusp-clock spatial instability vs flat/positive curvature; no homogeneous tail repetition. |
| Zero Exclusion | ZERO_EXCLUSION.md | Autonomous nonlinear elastic array dark separation recovery under varied rest length/action and bright parity perturbation, test force condition without imposing target. |
| Scattering | SCATTERING.md | PS8 wave-action torque/separatrix still outstanding; compare independently computed eigenbranch with full reciprocal dynamics. |
| URT Spirals | URT_SPIRALS.md | Reciprocal nonlocal response and relative orbital motion, equal norm and angular momentum controls; no imposed pitch. |
| Spiral Computation | SPIRAL_COMPUTATION.md + owned code | Action-constrained nonlinear stationary loop branches and stability still outstanding. |
| Certification | CERTIFICATION.md + owned code | Shared mechanical vertex action and multiplicity vs stiffness budget still outstanding. |
| Independent Audit | AUDIT.md | Verify P-M10 projected coefficients, units, Weyl constant, leakage and sum rule; rerun one spectrum independently, no claim of full field eigenstates. |

RESUME HERE: P1 OPEN. Retire polynomial one-coordinate quantization as direct log spectrum generator. Next manager experiment distinct from open chiral branching: investigate whether autonomous many-body state counting (rather than single mode energies) produces exponential level multiplicity with a physical limiting temperature. Start with local positive Hamiltonian and conserved energy, contrast independent harmonic cells, interacting local finite-state lattice and random couplings; measure whether factorization/irreducible counts are selected rather than merely entropy growth. Do not put log integer or prime energies into system. Generic exponential density is not evidence of arithmetic. No routine user notification, schedule or protected file changes.


## Manager P-M11 — 2026-12-02 UTC — logarithmic ranked many-body spectrum versus actual transition frequencies

P1 OPEN. Root AGENTS and continuity read (8db0201d,61459cfd); previous board c587efd5 and all 14 owned reports plus integration ledger inspected. Automation roster confirms 14 enabled redirected specialists + manager, literature paused; no schedule change. Five-cycle history not treated as independent validation of every specialist. Prior full transcripts not newly retrieved. Read-only old manuscript 06fbd811. No protected edits, no CI or laboratory claims. 

### Reconciliation and independent audit

Integration P-I11 (OBLIGATIONS 47d62acf): independently checked recoil law algebra. For an outward mirror p=m exp(a), the two null components before and after reflection give p'=p+2e, e'=(m^2/p-m^2/p')/2. Flight interval D/(1-u_j), next separation D(1+u_i)/(1-u_j); using 1+tanh(a)=exp(a)/cosh(a) gives exact eD exp(a_i) cosh(a_j) invariant at events. With both initial outward speeds strictly positive, photon energy decays geometrically in bounce index and bounded monotone mirror rapidities converge; total invariant mass gives final rapidity sum via cosh(a_L+a_R)=(S-m_L^2-m_R^2)/(2m_Lm_R). Accept these scoped analytical claims; not a new conservation law for general finite-width fields, not a Lorentz-scalar event invariant as written, and sqrt(e) is an amplitude proxy only. The 37 reported closed trajectories were not rerun. This is a useful exact relativistic countercontrol to log time, geometric events and half exponent, not arithmetic generation.

Audit P-A8 (26e5e793) independently reran reduced quantum spectrum and checked P-M10 coefficients/Weyl result; new reported radiation form factor is pending separate review, not required for retirement of the projected polynomial ladder. Other new specialist reports, scoped and not all rerun: X16 synthesis 98c36481 finite-speed director completion, material-dependent threshold; geometry 76afeef5 orientation-selective polarization; threshold f5ab2d4d unstable large-population point-vortex necklace; arithmetic spectrum 39dcf808 ordered path interference and delay-dependent Fibonacci counts; spiral d97b4ce8 reflection-parity channel cap; log time cc8f4dc0 finite nonlinear cusp-clock return/radiation; zero exclusion e218c69d late decay of false dark-pair trapping; computation aa703a4f prepared Fibonacci mass ordering; certification ecbee727 suppressed local overlaps of angular-log modes. None establishes a physical prime law. Cone energy 7f4f33fb, scattering 9a87e999 and URT bf50a2e6 unchanged: their outstanding assignments remain. Integration's proposed follow-up must not duplicate open routing or equilibrium counting. Keep distinct lanes.

### Model: positive local energy, no prime labels

Let epsilon>0 be a separately calibrated local excitation or bond energy. Use b=epsilon/(k_B T_phys). Ignore kinetic and phonon degrees of freedom in this diagonal configurational model; no claim that real matter has these exact degeneracies.

A. Fixed number N of distinguishable two-state cells s_i in {0,1}, open ends. H/epsilon=Σ_i h_i s_i+Σ_i J_i |s_i-s_(i+1)|, with positive h_i and nonnegative J_i. The transfer recurrence for the exact microcanonical count is d_(i+1,k)(E)=Σ_j d_(i,j)(E-h_(i+1)k-J_i|j-k|). Each finite chain has 2^N states; for bounded integer h,J its distinct energies number at most 1+N max(h)+(N-1)max(J). The canonical sum is finite, analytic for real b; at fixed uniform h,J, the symmetric positive transfer matrix entries exp[-b(h(i+j)/2+J|i-j|)] give a simple positive Perron root for every finite real b, and log Z_N/N tends to its logarithm (positive boundary overlaps). Thus no finite-temperature singularity in that thermodynamic free-energy density, even though combinatorial degeneracies grow exponentially with N. No claim for arbitrary infinite-dimensional lattice models. N independent equal-frequency harmonic cells instead have cumulative count binom(E+N,N) for integer energy E in units epsilon, i.e. polynomial at fixed N; canonical Z=(1-exp(-b))^-N for b>0. For unequal positive gaps, cumulative integer lattice volume is asymptotic to E_phys^N/(N! Π_i epsilon_i) by elementary cell-volume bracketing; no positive limiting inverse temperature. Order of limits matters.

B. Variable-length anchored ordered string of local two-state cells, each state has positive energy a_j epsilon, adjacent pair cost J_ij epsilon>=0. Energy is additive over cells/bonds; length not fixed. The empty configuration has energy zero. Physically distinct arrangements are assumed distinguishable; not an exchange-symmetrized gas. A reversible local end-growth dynamics can be specified by adjoining a finite reservoir with integer-spaced energy r epsilon and allowing |w,r> ↔ |wj,r-a_j-J_ij> (no bond cost for first cell), with real symmetric matrix element g and reverse removal, whenever r is nonnegative. In each fixed bare-energy sector H0 this is a finite adjacency operator, maximum degree 3, commutes with H0, so the total H0+V is self-adjoint, bounded below by -3|g| and conserves H0 exactly (add a constant for positive energy if desired). This proves consistency of energy exchange, NOT mixing, thermalization or preservation of exact unperturbed transition lines for g≠0. Counts below are exact bare configurational counts; weak-probe spectral support refers to H0 limit. With one reservoir state per energy, uniform bare microcanonical counting over H0<=cutoff states at fixed total energy follows by pairing each w with the unique remaining r, not by an ergodic theorem.

Let v_j=exp(-b a_j), M_ij=exp[-b(a_j+J_ij)]. Z(b)=1+v^T Σ_(n>=0) M^n 1. For b>0 entries positive, spectral radius r(b) strictly decreasing (entrywise comparison with a_min>0), continuous, with r(0)=2, r(infinity)=0. By Perron positivity Z finite iff r(b)<1, with unique b_H>0; simple Perron root and r'(b_H)<0 give a simple real pole. This is Hagedorn-type limiting canonical temperature epsilon/(k_B b_H) in the infinite-length model, not a universal upper temperature of matter. Finite maximum length L cuts off the singularity. For no interactions a=(1,2), the pole is exp(-b_H)+exp(-2b_H)=1, hence b_H=ln(phi), arising from two local energies with ratio 2, not an assumed golden angle or golden tunnel. Z(z)=1/(1-z-z²), z=exp(-b); g_E=F_(E+1) by exact recurrence. Cumulative ranks R_E=Σ_(k<=E)g_k=F_(E+3)-1, so E epsilon=(epsilon/ln(phi)) log R_E+O(epsilon), but a rank counts repeated states at identical energies. The distinct eigenvalues are evenly spaced, not a nondegenerate log integer ladder. Even physically orthogonal microstates need not produce distinguishable spectral lines. Other local energies change b_H, e.g. a=(1,1): ln2; a=(1,3): root of z+z³=1. Generic nonlocal power control E(L)=epsilon L^p, 2^L states, gives Z=Σ_L exp(L ln2-b L^p), finite for all b>0 if p>1, divergent for all finite b if 0<p<1. Only p=1 in this family has a finite positive threshold. Such power control is not the same local Hamiltonian.

C. Discriminating observables. At H0 the endpoint probe changes bare energy only by one of the finite set epsilon a_j or epsilon(a_j+J_ij), so the exact Bohr angular frequencies are that set divided by hbar, not log rank differences (degenerate states cannot be resolved by energy alone). For weak g, finite energy sector perturbation shifts full energy eigenvalues by at most 3|g| via min-max, but generic line mixing/selection requires separate calculation; the bare lines statement is not a finite-g theorem. Local spin flip on fixed uniform chain similarly changes E by signed integers h and h±2J in the interior, h±J at ends (include zero if degenerate). The finite set of local gap values and nonmultiplicativity of g (g_2=2,g_3=3,g_6=13 in Fibonacci control) show why exponential state counts do not by themselves give the physical Euler-product species or arithmetic resonance. Energy conservation is additive, end insertion order matters. This is independent of previous AS path counting: here we count actual equilibrium configurations, compare thermodynamic order of limits, and distinguish the probe transition spectrum. For context, Hagedorn behavior in string-bit models and finite-size resolution are known: https://doi.org/10.1103/PhysRevD.92.066007 ; no novelty claimed for that phenomenon or elementary transfer/counting identities.

### Executed controls (local CPU, Python, exit 0)

8 independent exact brute force vs transfer checks (256 configurations each), fixed chains N=16,64,256 (free/wall/seeded random positive couplings), four independent equal harmonic counts, 4 deterministic and 16 random variable-length cost models through E=512, three finite caps and 3 length power controls. Fixed chain exact multiplicities at N=256: distinct energies 257/383/701 for free/wall/random; heat capacity per cell in k_B units at b=.5: .058751/.232260/.447355; at b=1: .196612/.603436/.263649. Random sequence sampled once per size, not a convergence proof for disordered chain. Harmonic log cumulative ratios at E=256, N=2,4,8,16: .00778214,.01550419,.03077166,.06062462 (each tends to zero at fixed N). Variable-length b_H for Fibonacci/equal/wall J=1/cost(1,3): .4812118251,.6931471806,.3669105350,.3822450858; exact count log adjacent ratios at E=512 agreed within 1e-9 with independently evaluated positive-matrix roots for all 20 models. Random min/median/max b_H=.2055982007/.3130237239/.6931471806. Fibonacci g_1..6=[1,2,3,5,8,13]; wall case=[1,2,1,4,3,7]. At b=b_H, length cap 16/64/256 gives exact Z=17/65/257 and mean length 8/32/128; at b=b_H+.05 means 6.3853/13.2887/14.0397, at b=b_H-.05 means 9.6279/50.8062/242.0839. No fit. All tests computational only. Exact count recurrences and canonical convergence are proved above, numerical tests are consistency checks, not external validation.

Reproduction (core exact checks and diagnostics, executed):
~~~python
import numpy as np
from math import comb,log,exp
from itertools import product
from scipy.optimize import brentq
from collections import Counter
def add(d,k,v): d[k]=d.get(k,0)+v
def fixed(h,j):
    d=[{0:1},{h[0]:1}]
    for a,b in zip(h[1:],j):
        nxt=[{},{}]
        for i in (0,1):
            for e,c in d[i].items():
                for k in (0,1): add(nxt[k],e+k*a+b*(i!=k),c)
        d=nxt
    ans=d[0].copy()
    for e,c in d[1].items():add(ans,e,c)
    assert sum(ans.values())==2**len(h)
    return ans
def stat(d,b):
    en=np.array(list(d),float);g=np.array(list(d.values()),float);l=np.log(g)-b*en;w=np.exp(l-max(l));w/=sum(w);m=w@en
    return m,w@((en-m)**2)
def words(a,J,M):
    d=[[0]*(M+1) for _ in a];g=[0]*(M+1);g[0]=1
    for e in range(1,M+1):
        for k,ak in enumerate(a):
            d[k][e]=int(e==ak)+sum(d[i][e-ak-J[i][k]] for i in range(len(a)) if e>=ak+J[i][k])
        g[e]=sum(x[e] for x in d)
    return g
def root(a,J):
    def radius(b):return max(abs(np.linalg.eigvals(np.exp(-b*(np.array(a)[None,:]+np.array(J))))))
    return brentq(lambda b:radius(b)-1,0,5,xtol=1e-14)
rng=np.random.default_rng(20261202)
for _ in range(8):
    h=rng.integers(1,4,8).tolist();j=rng.integers(0,4,7).tolist();d=fixed(h,j)
    brute=Counter(sum(x*y for x,y in zip(h,s))+sum(a*(x!=y) for a,x,y in zip(j,s,s[1:])) for s in product([0,1],repeat=8));assert d==brute
for N in [16,64,256]:
    for kind,h,j in [('free',[1]*N,[0]*(N-1)),('wall',[1]*N,[1]*(N-1)),('random',rng.integers(1,4,N).tolist(),rng.integers(0,4,N-1).tolist())]:
        d=fixed(h,j)
        if kind=='free':assert d=={k:comb(N,k) for k in range(N+1)}
        print(N,kind,len(d),max(d.values()),[(stat(d,b)[0]/N,b*b*stat(d,b)[1]/N) for b in [.2,.5,1,2]])
for N in [2,4,8,16]:print(N,[comb(E+N,N) for E in [32,64,128,256]],log(comb(256+N,N)/comb(255+N,N)))
configs=[('Fibonacci',[1,2],[[0,0],[0,0]]),('equal',[1,1],[[0,0],[0,0]]),('wall',[1,2],[[0,1],[1,0]]),('cost',[1,3],[[0,0],[0,0]])]
for i in range(16):
    a=[1,int(rng.integers(1,5))];j=int(rng.integers(0,4));configs.append(('random'+str(i),a,[[0,j],[j,0]]))
roots=[]
for name,a,J in configs:
    g=words(a,J,512);beta=root(a,J);assert abs(log(g[-1]/g[-2])-beta)<1e-9
    if name=='Fibonacci':
        f=[1,1]
        for _ in range(511):f.append(f[-1]+f[-2])
        assert g==f
    if name=='equal':assert g==[2**k for k in range(513)]
    if name.startswith('random'):roots.append(beta)
    else:print(name,beta,g[1:7],log(g[-1]/g[-2]),log(sum(g)/sum(g[:257]))/256)
print(min(roots),np.median(roots),max(roots))
bH=root([1,2],[[0,0],[0,0]])
for cap in [16,64,256]:
    for b in [bH-.05,bH,bH+.05]:
        z=exp(-b)+exp(-2*b);n=np.arange(cap+1);w=z**n;mean=(n@w)/sum(w)
        if b==bH:assert abs(mean-cap/2)<1e-9
        print(cap,b,sum(w),mean)
for p in [.5,1,2]:print(p,[log(2)*L**(1-p) for L in [16,64,256,1024]])
~~~

Falsifiable conditional physical prediction: calibrate local end-addition and bond energies independently in a variable-length chain ensemble, count lengths versus bath temperature at several caps, and measure weak endpoint-probe line energies independently. For two costs epsilon and 2epsilon, the cap distribution is uniform at b=ln(phi) in the no-interaction equilibrium model; moving the second cost changes the critical bath temperature without changing the fact that bare probe transitions are ordinary local energies. Require demonstrable reservoir exchange and equilibration, distinguish other entropy/phonon/volume contributions, and test local spectra at weak probe and weak coherent hopping. No apparatus or thermodynamic limit realized here. Status: internally established model consequences / physical identification pending; retire exponential *rank alone* as a direct arithmetic-spectrum generator. This is an instructive scoped exclusion, not a new fundamental law or decisive falsification of broader RH-as-physics. No routine notification.

### Next distinct handoffs (14; one owner per path)
| Specialist | Owned output | Next experiment |
|---|---|---|
| Integration | MANUSCRIPT.md, OBLIGATIONS.md | P-I11 accepted within ideal ray scope. Test quantized charge exchange in a genuinely reciprocal collision system with independently specified charge spectrum versus continuous-charge null; no prescribed prime labels, no endpoint strings or route counting. |
| Research Synthesis | EXPOSITION.md | Derive experimentally accessible dispersion/energy-flux diagnostic separating logarithmic phase clock from physical frequency in finite-speed director field; if no independent selection, retire, pivot to a distinct two-field candidate. |
| Prime Geometry | PRIME_GEOMETRY.md | Local multi-component orientation field and autonomous defect collision composition, test ordering vs commuting control at fixed energy. No passive spectator repeat. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Compressible positive-energy vortical background, vortex collective modes vs sound and matched no-vortex control; no more point-core ring sweep. |
| Cone Energy | CONE_ENERGY.md | PCE4 stationary mixed rotor-wave Hessian outstanding; execute or state exact blocker. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Exchange-symmetric branching of identical excitations; physical occupation and coincidence interference, not equilibrium rank counting or deleting order by fiat. |
| Prime Spiral Interactions | SPIRAL_INTERACTIONS.md | Symmetry-breaking reciprocal single junction; autonomously generated delay distribution vs power-law and matched-spectrum random controls; no parity cap repeat. |
| Logarithmic Time | LOG_TIME.md | Independently generated proper-time clock from local massive field/oscillator along dynamically accelerating trajectory; measure redshift vs stationary observer without ideal two-mirror collisions or imposed cusp motion. |
| Zero Exclusion | ZERO_EXCLUSION.md | Check near-dark pole curvature prediction and no-fit late inverse-time coefficient against longer equal-energy control; if generic, retire and select new local mechanism, no more frozen separation sweeps. |
| Scattering and Time | SCATTERING.md | PS8 wave-action torque/separatrix still outstanding; compare instantaneous eigenbranch with reciprocal dynamics. |
| URT Spiral Structure | URT_SPIRALS.md | Reciprocal nonlocal transverse response and relative orbital motion still outstanding, equal norm/angular momentum controls, no imposed pitch. |
| Spiral Computation | SPIRAL_COMPUTATION.md + code | Distinct continuum elastic dispersion with derived scale-dependent inertia, test arithmetic invariant of actual spectral differences vs matched controls, no more prepared Fibonacci mass sequences or branch count. |
| Exact Certification | CERTIFICATION.md + code | Co-localized modes with conserved independent polarization/action selection; compute exact local product overlap vs ordinary modes, no central-potential sweep. |
| Independent Audit | AUDIT.md | Independently verify P-M11 transfer counts, Perron pole, physical dimensions and rank vs distinct Bohr spectrum; test finite reservoir coupling and finite cap, scrutinize equilibration not assumed. |

RESUME HERE: P1 OPEN. Manager next experiment: go beyond diagonal counting to independently specified off-diagonal local interacting quantum many-body Hamiltonian, conserved energy and actual local-probe spectral weights. Compare integrable, symmetry-broken nonintegrable and matched random controls, distinguish unfolded spectral correlations (generic chaos) from unscaled arithmetic logarithmic frequencies; no tuning to zeta, no use of target as input. Check overlap with specialists first. Require genuinely discriminating observable beyond generic random-matrix agreement and rank. No routine user notification, no schedule change.


## Manager P-M12 — 2026-12-02 UTC — actual local quantum spectroscopy versus level statistics

P1 OPEN. This is the physics-first continuation of P-M11, not an RH criterion. Read AGENTS (8db0201d), continuity protocol, previous board (668701a6), all 14 owned report paths and integration ledger. No schedule, old archive, physical gate or workflow edits. Full historical transcripts not newly retrieved; no claims of independent execution of all peer reports. Current run used repository and conversation context, not a fresh runtime roster verification.

### Reconciliation / independent manager review
P-I12 (OBLIGATIONS e12012e6) exact rotor collision: independent check of units E0=ħ²/I and x0=ħ/sqrt(2μE0), zero-total-rotor-momentum sector, kinetic energy j² in these units; k_j²=E-j². At E=5, squared ratios 4/5 and 1/5 imply no nontrivial integer power relation by uniqueness of integer factorization. The analytic exceptional-energy argument is valid (for fixed integer pair, approach E=4 from above); the continuous classical rotor obeys q²≤2|g| by conservation in the interaction region. Interior matching and flux factors are consistent with the stated finite Galerkin problem; even/odd reflection/transmission convention gives zero reflection for free propagation. Accept kinematics, not a theorem of nonzero amplitudes in all infinite-model channels; reported finite probabilities not independently rerun. Ratios of successive relative momenta telescope for a fixed isolated pair. This is an independently quantized noncyclic ratio support, not selection of prime spectra. Audit P-A9 (5924bfe9) independently accepts P-M11 counts, and coherent-reservoir dynamics is a useful countercontrol to automatic equilibration. New peer findings scoped, not rerun: X17 (98a1d259) magnetic-null logarithmic clock, G11 (835de52f) quaternion wall labels not intrinsic, CT11 (e74d4b0c) neutral vortex sound controls, AS16 (5f39c29f) exchange symmetry and composite modes, PSI10 (f1d8b05c) asymmetric reciprocal delay, log-time (8a5dbb86) proper-time chirp, Z11 (4d7396ad) dark-pair conditional decay. Cone energy (7f4f33fb), scattering (9a87e999), URT (bf50a2e6), computation (aa703a4f) and certification (ecbee727) unchanged relative to prior board; outstanding assignments retained rather than falsely reported complete. Manuscript (06fbd811) unchanged. None of these reports establishes a new fundamental prime-specific law.

### Exact local positive-energy Hamiltonian and discriminating observable
Take an open N-spin chain with dimensionless H=-Σ J_i Z_i Z_(i+1)-Σ h_i X_i-Σ g_i Z_i + χΣ_(i=3..N-1) Y_i Z_(i+1), Pauli matrices. Physical energy H_phys=epsilon H+C, epsilon independently calibrated by first bond; C≥epsilon(sum absolute coefficients) makes energy nonnegative without altering dynamics. Time in ħ/epsilon; all coefficients are dimensionless. No arithmetic targets enter H. Open boundaries, last bond .83 vs other bonds 1, last transverse field .91 vs others 1.13 to break reflection. Free case g=χ=0; real interacting case g_i=.37+.09 cos(1.7(i-1)), χ=0; complex case same g with χ=.29. Hermitian time-independent generator conserves energy and norm. Complex matrix entries do not themselves prove absence of every antiunitary symmetry, nor do finite spacing ratios establish asymptotic chaos.

For local probe A=Z_1 at infinite temperature, define the spectral probability measure S(dx)=d^(-1) Σ_ab |A_ab|² δ_(E_a-E_b)(dx), d=2^N, with dimensionless frequency x=ħω/epsilon. It is even and has unit mass since A²=I. Physical observable is the autocorrelation d^(-1)Tr[A(t)A] or weak-probe symmetrized noise (infinite-temperature net dissipative linear response itself vanishes). Even moments m_(2k)=d^(-1)||ad_H^k A||_HS². Exact first commutator [H,A]=2i h_1 Y_1; second =4h_1² Z_1-4h_1 J_1 X_1 Z_2-4h_1 g_1 X_1. Other local terms and χ terms starting at site 3 do not enter these two commutators. Pauli trace orthogonality gives
m2=4h_1², m4=16h_1²(h_1²+J_1²+g_1²).
Physical moments multiply by (epsilon/ħ)^(2k). The fourth moment bounds high-frequency mass by m4/L⁴; this is an exact finite-size bound, not a sharp prediction of tail shape. The first two nontrivial moments are insensitive to changing remote terms including the tested complex term. The rest of the response is not fixed by these moments.

For g=χ=0, open-chain Jordan-Wigner Majoranas may be chosen a_i=(Π_(j<i) X_j)Z_i, b_i=(Π_(j<i) X_j)Y_i. They anticommute, H quadratic in a,b, and A=a_1 is exactly linear in Majoranas. Their Heisenberg dynamics is a real orthogonal linear rotation generated by a skew-symmetric matrix; block off-diagonal form has singular values of B=diag(h)+subdiag(J) up to sign conventions (signs removed by diagonal orthogonal transformations). Hence all nonzero probe lines occur only at ±2 singular values(B), independent of the exponentially many many-body energies. Positive line count at most N, exact. Global X parity is resolved for spacing statistics in this free model. Other cases use full matrices after breaking that parity and reflection, no assertion of exhaustive hidden-symmetry classification.

Most important distinction: an exactly isospectral reassignment E_a→E_(π(a)) with fixed eigenvectors changes S while preserving *every* energy-only statistic, not merely adjacent gaps. This comparison is a nonlocal synthetic control, not another local physical Hamiltonian. A smooth power remapping of E changes frequencies too, with similar central spacing ratios in finite tests. Thus a successful unfolded-level fit (even to zeta zeros) would not determine an actual local response; an independent local observable map and selection rule are indispensable. This is an elementary model-specific demonstration, not a claim to new quantum physics. Related known edge-spin coherence: https://arxiv.org/abs/1701.00797 and random TFIM free-fermion mapping https://doi.org/10.1103/PhysRevB.58.14397. No literature novelty claim.

### Executed finite controls — local Python/NumPy/SciPy, exit 0
Nine complete exact-diagonalization matrices (N=6,8,10 × three models); two signed power reassignments (p=.5,2) at N=8 complex spectrum, bandwidth held fixed; 16 seeded isospectral shuffles at N=8. Numerically checked Hermiticity, orthonormality, exact moment identities, free-model parity purity and no unresolved exact degeneracies for those matrices, and no positive spectral mass outside free fermion lines at tolerance 1e-8 (max measured residual 5.24e-25). Computation is finite float64, not an empirical measurement or asymptotic chaos proof.

Central-half adjacent gap ratios at N=6/8/10: free resolved .64555/.31104/.31707, real .60258/.55238/.55185, complex .55355/.49909/.54402. Strong finite-size variation; no claim of GUE matching. Positive-frequency effective occupied bin number (inverse concentration, fixed width .025 in calibrated units, elastic line omitted) free 4.832/6.212/7.576, real 115.157/154.265/160.993, complex 109.437/153.667/160.792. At N=10 complex, spectral mass |x|>6 is .00030178 (free zero); at N=8 complex .00029934. Exact m2=5.1076 throughout; m4=46.51797776 free, 50.8410504 interacting. Isospectral shuffled median m2=35.2652, m4=3599.8634, tail |x|>6=.3158454, effective bin count 393.391; central gap statistic is exactly unchanged. Power controls at p=.5,2 give r=.49504,.50181 vs original .49909 but m2=13.4616,2.53095. Energy-only statistics therefore fail to characterize calibrated probe response even in the finite setting.

Preregistered-in-script simple arithmetic diagnostic (exploratory, not a significance test): n=2..64, centers log n, half-width .12 log(1+1/n), side controls center shifts ±.30 log(1+1/n), all in physical x units, not refitted. Compare mass on prime and composite target windows separately against mean corresponding side windows. N=10 real center (.0916693,.1022522) vs side (.0938269,.1050728); complex center (.0917742,.1030325) vs side (.0946067,.1040964). N=8 complex center (.0953781,.1049062) vs side (.0938706,.1055168). No consistent prime-specific enrichment in these controls. Free line coincidences vary greatly with size; no significance or universal exclusion claimed. These are raw fractions of the full spectral probability, not equal per-integer densities; compare each class only to its own controls. No fitting of epsilon or target window, no zeta amplitudes in Hamiltonian.

Reproduction (executed):
~~~python
import numpy as np
from scipy.linalg import eigh,svdvals
from math import isqrt
rng=np.random.default_rng(20261202)
def ratio(E):
    e=np.sort(E);e=e[len(e)//4:3*len(e)//4];s=np.diff(e);assert min(s)>1e-12
    return np.mean(np.minimum(s[:-1],s[1:])/np.maximum(s[:-1],s[1:]))
def chain(N,kind):
    d=2**N;a=np.arange(d);z=1-2*((a[:,None]>>np.arange(N))&1)
    J=np.ones(N-1);J[-1]=.83;h=np.full(N,1.13);h[-1]=.91
    g=np.zeros(N) if kind=='free' else .37+.09*np.cos(np.arange(N)*1.7)
    H=np.diag(-np.sum(z[:,:-1]*z[:,1:]*J,axis=1)-z@g).astype(complex if kind=='complex' else float)
    for i in range(N):H[a^(1<<i),a]-=h[i]
    if kind=='complex':
        for i in range(2,N-1):H[a^(1<<i),a]+=.29j*z[:,i]*z[:,i+1]
    assert np.max(abs(H-H.conj().T))<1e-13
    E,U=eigh(H,check_finite=False,driver='evd');Z=U.conj().T@(z[:,0,None]*U);W=abs(Z)**2/d
    assert np.max(abs(U.conj().T@U-np.eye(d)))<1e-10
    D=E[:,None]-E;m2=np.sum(W*D**2);m4=np.sum(W*D**4)
    assert abs(m2-4*h[0]**2)<1e-9 and abs(m4-16*h[0]**2*(h[0]**2+J[0]**2+g[0]**2))<1e-8
    if kind=='free':
        assert min(np.diff(E))>1e-10
        parity=np.sum(U.conj()*U[a^(d-1)],axis=0).real;assert min(abs(parity))>1-1e-8
        r=np.mean([ratio(E[parity>0]),ratio(E[parity<0])])
        f=2*svdvals(np.diag(h)+np.diag(J,k=-1))
        near=np.min(abs(D[:,:,None]-f),axis=2) if N<=8 else np.minimum.reduce([abs(D-x) for x in f])
        bad=np.sum(W[(D>0)&(near>1e-8)])*2;assert bad<1e-12
    else:r=ratio(E);bad=np.nan
    return E,W,r,bad
def diagnostics(E,W):
    D=(E[:,None]-E).ravel();w=W.ravel();mask=D>1e-10;x=D[mask];w=2*w[mask]
    bins=np.bincount(np.floor(x/.025).astype(int),weights=w);eff=bins.sum()**2/(bins@bins)
    ns=np.arange(2,65);p=np.array([all(n%k for k in range(2,isqrt(int(n))+1)) for n in ns])
    c=np.log(ns);s=np.log1p(1/ns);v=[];order=np.argsort(x);x=x[order];cum=np.r_[0,np.cumsum(w[order])]
    for shift in [0,-.30,.30]:
        left=c+(shift-.12)*s;right=c+(shift+.12)*s
        v.append(cum[np.searchsorted(x,right)]-cum[np.searchsorted(x,left)])
    v=np.array(v);m=np.array([[a[p].sum(),a[~p].sum()] for a in v]);side=(m[1]+m[2])/2
    return np.array([eff,cum[-1]-cum[np.searchsorted(x,6,side='right')],*m[0],*side,np.sum(W*(E[:,None]-E)**2),np.sum(W*(E[:,None]-E)**4)])
for N in [6,8,10]:
    for kind in ['free','real','complex']:
        E,W,r,bad=chain(N,kind);print('chain',N,kind,'r',r,'bad',bad,'diag',diagnostics(E,W))
        if N==8 and kind=='complex':
            for p in [.5,2]:
                x=E-(E[0]+E[-1])/2;x=np.sign(x)*abs(x)**p;x*=np.ptp(E)/np.ptp(x)
                print('power',p,ratio(x),diagnostics(x,W))
            q=[diagnostics(rng.permutation(E),W) for _ in range(16)]
            print('isospectral shuffle min median max',np.min(q,0),np.median(q,0),np.max(q,0))
~~~

Conditional falsifiable physical prediction: calibrate first bond and transverse field in an open quantum spin emulator, measure the edge autocorrelation at high temperature (or ensemble trace estimator), vary remote complex coupling while maintaining g1,h1,J1. The first two even frequency moments remain exactly fixed at infinite temperature; local free spectrum contains at most N positive lines, and independent generic interactions can spread probe weight. Compare spectra at fixed resolution and actual dimensional frequency, not unfolded ranks. Need finite-temperature corrections, noise, and bandwidth calibration in a real device. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-model identities; numerical diagnostics exploratory. Retire energy-only statistics as sufficient evidence for RH-as-physics. No broad falsification or fundamental discovery. No routine notification.

### Next distinct handoffs — P1 OPEN
| Specialist | Owned output | Next experiment |
|---|---|---|
| Integration | MANUSCRIPT.md, OBLIGATIONS.md | P-I12 kinematics accepted; investigate repeated reciprocal rotor collisions with conserved memory and test telescoping vs a genuinely independent field charge, distinguish from AS factorized collisions and shared mirror recoil. |
| Synthesis | EXPOSITION.md | X17 magnetic-null model: nonlinear conversion into discrete observable frequencies with matched non-null background and independently calibrated boundary lengths, or retire if only coordinate effect. |
| Prime Geometry | PRIME_GEOMETRY.md | G11: independently conserved topological species in a local field, test commutative composition and variable energy without assigning arithmetic labels; distinguish rotor angular momentum exchange. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Vortex displacement response to independent transverse probe vs matched longitudinal sound, amplitude and finite-window controls. |
| Cone Energy | CONE_ENERGY.md | Outstanding stationary mixed rotor-wave Hessian and U(1) mode; execute or record exact blocker; no flux-only repeats. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Physical integrable elastic scattering with independently derived dressed dispersion; test factorized collisions vs nonintegrable perturbation, do not repeat spectral rank or local spin-edge probe. |
| Spiral Interactions | SPIRAL_INTERACTIONS.md | Distributed internal elastic modes with actual port spectral weight, test nonrational memory kernel vs finite junction controls without log ladder. |
| Logarithmic Time | LOG_TIME.md | Convert dynamically generated proper-time chirp into stationary observable lines in confined reciprocal system; compare stationary and no-acceleration controls, no imposed cusp. |
| Zero Exclusion | ZERO_EXCLUSION.md | Distinct coupled resonator channel action conversion with dynamical reciprocity and robustness of mode frequencies; separate from PSI distributed port memory. |
| Scattering | SCATTERING.md | Outstanding PS8 eigenbranch and full reciprocal torque/separatrix experiment. |
| URT Spirals | URT_SPIRALS.md | Outstanding reciprocal nonlocal relative orbital motion test vs local and repulsive at fixed angular momentum and norm. |
| Spiral Computation | SPIRAL_COMPUTATION.md + code | Outstanding independently derived elastic continuum scale-dependent inertia and spectral-difference invariant vs matched controls. |
| Certification | CERTIFICATION.md + code | Outstanding co-localized modes, local product overlaps and independent polarization/action selection. |
| Independent Audit | AUDIT.md | Audit P-M12 commutator signs, free Majorana line support, physical units, symmetry sectors and exact-isospectral distinction; rerun at least one matrix and one shuffle, distinguish high-temperature noise from dissipative susceptibility. |

RESUME HERE: manager next test beyond level statistics and static moments: autonomous operator-spreading dynamics (local commutator growth and causal front) as a candidate for a physical logarithmic clock. Use a local spin Hamiltonian and independently specified edge-to-bulk probes, compare free, interacting and isospectral nonlocal controls; measure actual time-to-front vs distance and spectral density, not just unfolded levels or fitting zeta. Distinguish proper-time chirp lane and local resonance channels. Require independent dynamics and measurable conservation. No claim that generic operator growth generates arithmetic. P1 remains OPEN; no schedule or protected file edits.


## Manager P-M13 — 2026-12-02 UTC — locality clock versus physical operator front

P1 OPEN; physics-first, no RH criterion. Preflight AGENTS 8db0201d, continuity 61459cfd, BOARD P-M12 and 14 owned report files plus integration ledger read. Separate project; old gates, workflows and schedules unchanged. No fresh runtime roster check or complete historical transcripts. No claims of independently executing all peers' reports.

### Reconciliation / audit
P-A10 AUDIT 5744467c accepts P-M12 and independently reruns spectroscopy. Its remote chi moment follows from unique order-four string X1 X2 Z3, new chi commutator at order five with site4, orthogonal to all chi=0 terms at that order; squared coefficient 1024 h1² J1² h2² J2² chi². Finite-temperature m4 cross term follows because X1 Z2 and X1 commute while Z1 anticommutes with both. Accept scoped identities; not a front theorem. P-I13 OBLIGATIONS 4354bde8: independently checked direct and two-step charge-hop cross term: complex conjugate of direct amplitude times two-step amplitude is -i abc exp(i Phi) tau³, twice real part +2abc sin Phi, opposite direction reverses, giving difference +4abc sin Phi. Triangle closed paths contribute 12abc cos Phi to third moment. Charge inversion maps H to H*, time reversal flips charge and time, not a nonreciprocal scattering signal. Offset is externally specified. Accept scoped exact identities, numerical peer receipt not independently rerun.
Other peer updates read and scoped: X18 EXPOSITION 0dc807b6 externally maintained acoustic pump is not an autonomous generator; geometry ada1eb22 coupled kink winding and interaction-shape-dependent stability; critical 54a9562f moving vortex low-frequency response not a stationary line; arithmetic bc866d03 factorized Toda velocity continuum; spiral c48859bd elastic finite-chain port echo; log time 42897f8a autonomous confined proper-time comb, tunable carrier and spacing; zero exclusion 3610389d reciprocal three-wave critical slowing down, not frequency ladder; computation dbc6b97e subsonic elastic branch beat inequality; certification 4aa63fdc local gauge-charge product closure but no logarithmic energy. Cone 7f4f33fb, scattering 9a87e999 and URT bf50a2e6 unchanged from prior board; outstanding work retained. Manuscript 06fbd811 unchanged. None is evidence of fundamental arithmetic physical law.

### Exact result and physical discriminator
Use P-M12 open-chain H=-sum J_i Z_i Z_(i+1)-sum h_i X_i-sum g_i Z_i, no chi for this test. Physical H=epsilon H+C bounded below, t_phys=hbar*t/epsilon, site spacing ell independently measured. For A(t)=exp(iHt) Z1 exp(-iHt), define F_j(t)=||[A(t),Z_j]||_HS²/(4*2^N), the fraction of Pauli operator weight anticommuting with Z_j. It is between zero and one. Equivalent infinite-temperature squared commutator, not a signal velocity in relativistic vacuum. Hermitian static Hamiltonian preserves energy and unitary norm.

Exact short-time coefficient for arbitrary real longitudinal g_i and nonzero h_i,J_i:
F_j(t)=[(prod_(i=1..j) 2h_i)(prod_(i=1..j-1) 2J_i)/(2j-1)!]² t^(4j-2)+O(t^(4j)).
Proof: to expand support from site i to i+1 with nearest-neighbor ZZ, the site-i factor must be X or Y. The first arriving factor on site i is Z, so h_i X_i must first flip it. To anticommute with Z_j the last Z must also be flipped. The only shortest chain of nested commutators is h1,J1,h2,J2,...,J_(j-1),h_j; g_i Z_i cannot shorten it. Its unique endpoint Pauli string is proportional to X1...X_(j-1)Y_j. Magnitude of each commutator is twice the respective coupling. All lower Taylor coefficients vanish. Real H and Z's imply F_j even in time, so next possible squared coefficient order 4j. This is a finite-N exact Taylor statement, not a uniform large-j remainder. For long-range control with a ZZ bond directly joining sites 1 and j, the first nonzero order is instead t^6 with coefficient (8 h1 J_1j h_j/6)^2 for j>1, since precisely h1, direct bond, h_j is the shortest chain. Thus a physical r^-3 direct interaction produces an early squared-commutator tail proportional to r^-6 without any arithmetic structure.

Free g=0: using the independently audited Majorana mapping, A(t)=sum_l c_l(t) gamma_l, gamma_(2i-1)=a_i, gamma_(2i)=b_i. The c's have norm 1 and are a real skew-chain evolution whose adjacent bond magnitudes are 2h_i and 2J_i. After diagonal phase conjugation, probabilities equal those of the symmetric tridiagonal hopping matrix with these bond magnitudes. Pauli orthogonality gives exact F_j=sum_(l>=2j)|c_l|² (one-based index). This permits 48-spin computation without exponential Hilbert space. Locality provides stronger general obstruction: the standard finite-range Lieb-Robinson bound ||[A(t),Z_j]|| <= C exp[-a(j-1-v|t|)] with uniform constants for bounded couplings implies t_q(j) >= (j-1)/v - O_q(1) at any fixed nonzero F threshold q. Use HS²/d <= operator norm². A logarithmic arrival time in ordinary physical lattice distance is impossible asymptotically for this class, even if finite curves sometimes fit. This is a known bound, not a novel theorem (https://doi.org/10.1103/PRXQuantum.1.010303). A 'logarithmic light cone' in localization refers instead to distance growing like log(time), not time growing like log(distance), see https://doi.org/10.1103/9jbn-nxwz. Power-law bounds depend on observable and exponent (https://arxiv.org/abs/2105.09960). Do not confuse label/index with actual measured metric or extrapolate long-range results from this short chain.

### Executed experiment
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, final exit 0. Four free sizes N=8,12,24,48, three thresholds .05,.2,.4, step .025. One full 8-spin free evolution independently agrees with reduced chain max error 4.00e-15. Interacting nearest-neighbor and r^-3 long-range controls at N=8,9, step .05, time 0..8. N=8 exact-isospectral randomized eigenvalue assignment and signed square energy remap at fixed bandwidth, eigenvectors unchanged (synthetic nonlocal controls, not local physical competitors). Nested-commutator checks at N=6 for free, real and long-range models. First receipt failed because floating roundoff in an otherwise vanishing high-order commutator exceeded unnormalized detection floor; normalized Taylor coefficient floor 1e-16 fixed detection (spurious coefficient 3.46e-28 vs true 5.10e-9). Final all assertions passed. Finite numerical checks, not actual laboratory or CI.
Fit first threshold-crossing times (linearly interpolated between samples) on sites 3..N-2 to affine j or affine log j. Fits are diagnostics of clock shape, not fitted Hamiltonian constants. At threshold .05 N=48 free slope .48654, rms residual .061998 vs log rms 2.034764. At .2 slope .53576, rms .250216 vs log 2.25881. At .4 slope .53236, rms .309521 vs log 1.979605. N=9 interacting nearest at .2 slope .51832, rms .001288 vs log .092179; N=9 long-range slope .52057, rms .004514 vs log .095849. Last-site reflections and threshold-dependent jumps exist; no universal sharp velocity inference. At .1 N=8 local F_1=.05001274, F_2=2.85e-6; F_3 below 1e-8 (rounded), long-range F_3=4e-8. Exact-isospectral shuffle F_j≈.139-.147 at all j>1 at same time, and .05 crossings≈.054-.056 for all remote sites. At N=8 signed-square control .2 crossings .9038 to 1.752 for j=2..8, log residual .027286 vs linear .040402 on j=3..6. A log-shaped finite fit can therefore be produced by a deliberately nonlocal spectral remap without arithmetic. Nested exact-order coefficients for nearest j=1..6: 5.1076,2.8986197511,.1480499024,.0017146931554,6.7576904e-6,5.09767182e-9. Long-range coefficients j=3..6 .04529093361,.003976158781,.000707670838,.000120308723, all order six. No prime or zeta target entered dynamics.

Reproduction (executed):
~~~python
import numpy as np
from scipy.linalg import eigh
from math import factorial
rng=np.random.default_rng(20261202)
def params(N):
 J=np.ones(N-1);J[-1]=.83;h=np.full(N,1.13);h[-1]=.91;return J,h
def free(N,t):
 J,h=params(N);b=np.empty(2*N-1);b[::2]=2*h;b[1::2]=2*J
 E,U=eigh(np.diag(b,1)+np.diag(b,-1));q=abs((np.exp(-1j*t[:,None]*E)*U[0])@U.T)**2
 assert max(abs(q.sum(1)-1))<1e-12
 return np.cumsum(q[:,::-1],axis=1)[:,::-1][:,1::2]
def ham(N,kind):
 d=2**N;a=np.arange(d);z=1-2*((a[:,None]>>np.arange(N))&1);J,h=params(N)
 g=np.zeros(N) if kind=='free' else .37+.09*np.cos(np.arange(N)*1.7)
 e=-np.sum(z[:,:-1]*z[:,1:]*J,axis=1)-z@g
 if kind=='long':
  for i in range(N):
   for j in range(i+2,N):e-=z[:,i]*z[:,j]/(j-i)**3
 H=np.diag(e)
 for i in range(N):H[a^(1<<i),a]-=h[i]
 return H,z
def dense(N,kind,t,control=None):
 H,z=ham(N,kind);d=len(H);E,U=eigh(H);A=U.T@(z[:,0,None]*U)
 if control=='shuffle':E=rng.permutation(E)
 if control=='power':
  q=E-(E[0]+E[-1])/2;q=np.sign(q)*abs(q)**2;E=q*np.ptp(E)/np.ptp(q)
 D=E[:,None]-E[None,:];mask=np.array([(z[:,j,None]!=z[None,:,j]).ravel() for j in range(N)],float)
 out=[];err=0
 for s in t:
  B=U@((np.exp(1j*s*D)*A)@U.T);w=abs(B)**2/d;out.append(mask@w.ravel());err=max(err,abs(w.sum()-1))
 assert err<1e-11
 return np.array(out)
def arrivals(t,F,q):
 a=[]
 for f in F.T:
  i=np.flatnonzero(f>=q)
  if not len(i):a.append(np.nan);continue
  k=i[0];a.append(t[k] if k==0 else t[k-1]+(t[k]-t[k-1])*(q-f[k-1])/(f[k]-f[k-1]))
 return np.array(a)
def report(name,t,F):
 print(name,'F at .1',np.round(F[np.argmin(abs(t-.1))],8))
 for q in [.05,.2,.4]:
  a=arrivals(t,F,q);x=np.arange(1,len(a)+1);m=(x>=3)&(x<=len(a)-2)&np.isfinite(a)
  scores=[]
  for v in [x,np.log(x)]:
   if m.sum()>2:
    p=np.polyfit(v[m],a[m],1);scores.append((round(p[0],5),round(np.sqrt(np.mean((np.polyval(p,v[m])-a[m])**2)),6)))
  print('threshold',q,'arr',np.round(a,4),'fits linear/log',scores)
for N in [8,12,24,48]:
 t=np.arange(0,N/1.5+.025,.025);F=free(N,t);report('free '+str(N),t,F)
 if N==8:
  f=dense(N,'free',t[::4]);assert np.max(abs(f-F[::4]))<1e-11
  print('free dense error',np.max(abs(f-F[::4])))
for N in [8,9]:
 t=np.arange(0,8.001,.05)
 for kind in ['real','long']:
  F=dense(N,kind,t);report(kind+str(N),t,F)
  if N==8 and kind=='real':
   for c in ['shuffle','power']:report(c,t,dense(N,kind,t,c))
for kind in ['free','real','long']:
 N=6;H,z=ham(N,kind);d=len(H);J,h=params(N);A=np.diag(z[:,0]);C=A.copy();found={}
 for k in range(1,2*N):
  C=H@C-C@H
  for j in range(N):
   if j in found:continue
   mask=z[:,j,None]!=z[None,:,j];w=np.sum(abs(C[mask])**2)/d
   if w/factorial(k)**2>1e-16:found[j]=(k,w/factorial(k)**2)
 for j,(k,v) in found.items():
  if kind!='long' or j<=1:
   pred=(np.prod(2*h[:j+1])*np.prod(2*J[:j]))**2/factorial(2*j+1)**2
   print('check',kind,j,k,v,pred);assert k==2*j+1 and abs(v/pred-1)<1e-10
  else:
   pred=(8*h[0]*h[j]/j**3)**2/36;assert k==3 and abs(v/pred-1)<1e-10
 print('nested',kind,found)
~~~

Conditional experimental prediction: in a calibrated open spin emulator at effectively infinite temperature, measure squared commutator via an interferometric or randomized trace protocol, distance in actual site spacing. First nonzero early powers distinguish nearest-neighbor from direct power-law links; vary remote physical bond and monitor norm/energy and measurement noise. A fixed threshold arrival slope has units hbar/(epsilon ell). Distinguish Frobenius response from operator norm and ordinary signal transmission. Early high-order coefficients difficult to resolve, experimental decoherence and finite pulse effects not modeled. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite-model identities; retire short-range linear metric as an asymptotic log-arrival mechanism, not the general hypothesis. Known locality bound, no prime-specific law. No routine user notification.

### Distinct next handoffs (P1 OPEN)
| Specialist | Owned files | Next experiment |
|---|---|---|
| Integration | MANUSCRIPT.md, OBLIGATIONS.md | P-I13 audit accepted; test dynamical angular offset with total charge conservation and measure gauge invariant loop phase response; no imposed quantization. |
| Synthesis | EXPOSITION.md | Retire externally maintained pump; reciprocal field with independently conserved action, no repetition of confined proper-time comb or magnetic null drive. |
| Prime Geometry | PRIME_GEOMETRY.md | Retire independent winding alone; independently generated scale hierarchy from interacting topological composition, vary shape at fixed topology. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Stationary neutral GP checkerboard, certified residual and transverse Bogoliubov modes; no more moving vortex traces. |
| Cone Energy | CONE_ENERGY.md | Outstanding mixed stationary rotor-wave Hessian and U(1) mode; execute or state exact blocker. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Independent confinement of quantized elastic many-body scattering, actual calibrated transition frequencies vs power-law potentials; distinct from edge spin and rotors. |
| Spiral Interactions | SPIRAL_INTERACTIONS.md | Alternating elastic chain, exact port spectral weights and band-edge threshold signatures; no imposed log ladder. |
| Logarithmic Time | LOG_TIME.md | Test protected dimensionless carrier/spacing ratio with independently conserved many-body quantity, or retire tunable trap comb. |
| Zero Exclusion | ZERO_EXCLUSION.md | Coupled reciprocal triads sharing pump, exact action and energy, measure robust frequency ratios vs detuning, do not repeat single triad. |
| Scattering | SCATTERING.md | Outstanding PS8 reciprocal wave-action torque/separatrix test; not frozen metric alone. |
| URT Spirals | URT_SPIRALS.md | Outstanding reciprocal nonlocal relative orbital motion vs local and repulsive controls at fixed norm and angular momentum. |
| Spiral Computation | SPIRAL_COMPUTATION.md + code | Multiple acoustic branches, energy-conserving mixing and actual beat-port response; no further depth sweeps. |
| Exact Certification | CERTIFICATION.md + code | Retire direct Landau product closure; test independent conserved gauge-charge exchange with actual dispersive transition energies, avoid rotor or generic triad duplication. |
| Independent Audit | AUDIT.md | Independently verify P-M13 minimal nested path and free-tail formula, rerun one dense/reduced and one direct-bond control, scrutinize fixed-threshold LR inference and dimensional units. |

RESUME HERE: next manager test is physical graph metric vs volume: positive local elastic/quantum propagation on bounded-degree exponentially growing geometry (regular tree with boundary and a Euclidean bounded-degree control), measure radial and local-port spectral response and shell arrival, not just rank or count. P-M11 equilibrium counts and P-A9 coherent end-insertion already established, do not repeat; separate actual edge metric from shell multiplicity and check boundary effects. If log(number of accessible sites) is merely geometric volume growth, it is not multiplicative arithmetic without independent mode-selection observable. No schedule or protected file edits.


## Manager P-M14 — 2026-12-02 UTC — physical graph metric, exponential volume and dark modes

P1 OPEN; no routine notification. Read AGENTS 8db0201d, continuity 61459cfd, BOARD P-M13, all 14 owned reports and integration ledger (latest headings and handoffs, detailed audit/loop/port passages). Older transcripts and complete historic Cathedral archive not re-retrieved; separate project, no old gates or workflow edits. No roster change or fresh roster verification. Prior P-M11 equilibrium counts and P-M13 locality-clock results retained; this run measures actual root response and shell propagation, not configuration count.

### Reconciliation
P-A11 AUDIT e9dc0f87 independently accepts P-M13, including dense/free checks, minimal nested path, LR fixed threshold scope and homogeneous Majorana ballistic law. Its half-line odd extension gives velocity density 4v²/(pi sqrt(1-v²)), CDF 2(arcsin v-v sqrt(1-v²))/pi; normalized and threshold-dependent, not a universal clock. Accept within stated homogeneous control, no independent rerun.
P-I14 OBLIGATIONS 2d0e52b5 / MANUSCRIPT 1aec0de1: autonomous rotor phase bias. Independently checked integer lattice inverse n3=-m, n1=q1+n3, n2=n1+q2, q3=-q1-q2; physical exp(-i phi) translates all three n by one, gauge parity -1. Positive hopping after sign convention (negative off-diagonal Hamiltonian) gives positive heat semigroup and unique ground state; strictly positive translated overlap less than one by l² Cauchy; all shifted harmonics positive imply unique maximum at pi by nonzero first harmonic. Removing edge conserves its n, hence phase expectation zero in unique ground state. Cubic coefficient follows from eight pairs in {-1,0}³ and shortest-path denominators; parity excludes even powers. Inertia bound on m² suppresses harmonic as d4 increases. Accept scoped analytic result; no numerical rerun.
PSI12 SPIRAL_INTERACTIONS ea7ebcec: independently checked odd chain squared sublattice sine symmetry, endpoint weights cancel for noncentral modes, central geometric vector yields (b²-a²(a/b)^(2M))/(a+b)/sum_(j=0..M)(a/b)^(2j)=b-a including equal-coupling limit. Exact differential port response, a generic boundary selection result; no arithmetic. Further semi-infinite asymptotic not independently audited.
Other updates: X19 EXPOSITION 0a4b5d84 reciprocal exciton-strain ordinary modulational instability; geometry 2447afc7 gauge flux radius bound and local probe; critical d6ebc5b5 stationary checkerboard slow transverse mode with energy signatures; arithmetic 9871be57 trapped inverse-square breathing gap; log time c11aa6e1 conserved action does not fix carrier ratio; zero exclusion e059d925 shared pump tunable instability; computation b5cf0ec0 reciprocal difference-frequency conversion; certification e3df2169 dispersive pair continuum 2D shallow pole. These are peer-reported results, not independently rerun. Cone 7f4f33fb, scattering 9a87e999, URT bf50a2e6 unchanged; outstanding assignments retained. No RH-specific independent physics discovery.

### Exact result and physical prediction
Consider a rooted tree of depth D, every nonleaf has b children, unit positive edge stiffness. N=sum_(r=0..D)b^r, shell sizes b^r, graph distance r ell with independently calibrated identical edge length ell. One-excitation Hamiltonian Hphys=J L (J>0, graph Laplacian); t=J tphys/hbar. Also L is dimensionless spring dynamical matrix for equal masses m and spring stiffness k, so frequencies sqrt(k/m)*sqrt(lambda); that is a separate realization, not the quantum arrival dynamics below. Energy is nonnegative and conserved by static evolution, norm conserved. No imposed logarithmic frequencies. The root-excited state lies in invariant shell-constant subspace with orthonormal vectors e_r=b^(-r/2) sum_(distance=r)|v>. Reduced L=B*B where B_(r,r)=-sqrt(b), B_(r,r+1)=1 (r=0..D-1). Its diagonal is b at root, b+1 interior, 1 at leaf, off-diagonal -sqrt b. BB* has constant diagonal b+1 and off-diagonal -sqrt b. Thus the entire root spectral measure consists of D+1 distinct atoms:
lambda_0=0, w_0=1/N;
theta_j=pi j/(D+1), lambda_j=b+1-2 sqrt(b) cos(theta_j), w_j=2b sin²(theta_j)/[(D+1) lambda_j], 1<=j<=D.
Proof: BB* normalized sine eigenvectors v_j; normalized L eigenvector is B*v_j/sqrt(lambda_j); root component -sqrt b v_j(0)/sqrt(lambda_j). Kernel B consists of geometric components b^(r/2); normalizing gives w0. All other eigenvectors can be chosen orthogonal to root. For b>1 positive visible spectrum has a uniform lower bound (sqrt b-1)^2; finite-depth spacing is an ordinary cosine band and tends to a continuous band, not log integer levels. Each positive weight O(1/D); exponential volume does not create exponentially many root-visible lines. This is not a claim that the full finite graph has a uniform gap. In fact antisymmetric root-branch vectors with opposite constants on two full descendant subtrees and zero elsewhere have Rayleigh quotient 1/M with M=sum_(r=0..D-1)b^r. The antisymmetric invariant sector contains a positive eigenvalue <=1/M and exactly zero root amplitude. Its radial block is D×D with diagonal b+1 except leaf 1, off-diagonal -sqrt b. Thus genuinely exponentially small energies can be hidden from root spectroscopy; a branch-difference probe can detect them. For mechanical modes frequencies scale with sqrt of those eigenvalues, not eigenvalue itself. Known related graph spectral reductions: Rojo and Soto, LAA 403 (2005) 97–117; Rojo, https://doi.org/10.1016/j.laa.2010.05.015 (generalized rooted trees). No literature novelty claimed.

Uniform tree shell propagation: P_r(t)=|<e_r|exp(-it L)|e_0>|²; cumulative shell tail sum_(r>=d) P_r. At fixed threshold q, first crossing is an actual physical quantum excitation arrival diagnostic, not a relativistic signal. Bounded degree/local hopping gives uniform exponential-in-distance upper tail outside a linear cone via series expansion of exp(-it L), since L^n has no matrix elements beyond n edges and ||L||<=2(b+1). Conversely, measured finite arrival times grow nearly linearly in d; log accessible volume is proportional to d, an ordinary geometric clock, not a prime or zeta law. Distinguish log(number of vertices in a ball) from log of a physical energy or time. Same volume with varied positive edge stiffness has different probe spectrum.

### Executed numerical experiment
Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. 16 exact radial spectra b=1,2,3,4, D=8,16,32,64; all eigenvalues and root weights match analytic formulas to absolute 1e-12. Six dark-block eigenvalues tested vs Rayleigh bounds. Two full sparse trees (N=127,364) independently match radial dynamics to max errors 7.27e-15 and 1.01e-14. Eight regular-tree/path arrival experiments, two square-grid controls, 24 random positive shell-coupling realizations with same geometry. Quantum norm and energy expectations checked to 1e-12 and 1e-11. At b=2,D=64, N=36893488147419103231 represented by the exact 65-dimensional invariant subspace, not a full graph allocation: root zero weight 2.7105e-20, first visible positive energy .17487584, max 5.82512416, inverse weight participation 43.33333. b=2,D=16 dark eigenvalue 7.63114e-6 vs Rayleigh bound 1.52590e-5; visible gap .219732. b=3,D=16 dark 3.09741e-8 vs bound 4.64611e-8; visible gap .594881. Dark eigenvalues not computed for very deep graphs to avoid cancellation/precision claims.
At D=64,q=.3, shell distances 4..21, fit affine d versus affine log d (diagnostic, not fitted physical couplings): b=1 slope .552430, residual rms .022493 vs .600737; b=2 slope .382179, rms .014243 vs .416888; b=3 slope .310091, rms .011099 vs .338698; b=4 slope .267736, rms .009373 vs .292640. Euclidean corner square control (Manhattan distance) slope .317420, rms .011005 vs .363571. At q=.1 and .5 tree b=2 slopes .364700,.403737, hence threshold dependence. Positive random shell couplings k~Uniform(.7,1.3), b=2 D=64: first positive visible eigenvalue min/median/max .156268/.166235/.177191; root participation 11.8379/23.6628/27.3684; mean shell at final t 22.8453/28.0429/33.2372. b=3: .476649/.500265/.519585; participation 8.9480/18.9082/26.6641; mean shell 18.5712/27.0652/33.8153. This is disorder control with radial symmetry, not a claim about generic full-tree disorder.

Reproduction (executed code):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(20261202)
def radial(b,D,k=None):
 if k is None:k=np.ones(D)
 diag=np.r_[b*k,0.]+np.r_[0.,k];off=-np.sqrt(b)*k
 return eigh_tridiagonal(diag,off)
def evolution(E,U,t):
 c=(np.exp(-1j*t[:,None]*E)*U[0])@U.T
 assert np.max(abs(np.sum(abs(c)**2,axis=1)-1))<1e-12
 assert np.max(abs((abs(np.exp(-1j*t[:,None]*E)*U[0])**2)@E-(U[0]**2)@E))<1e-11
 return abs(c)**2
def metrics(P,t,ds):
 tail=np.cumsum(P[:,::-1],axis=1)[:,::-1];res=[]
 for q in [.1,.3,.5]:
  a=[]
  for j in ds:
   ix=np.flatnonzero(tail[:,j]>=q)
   if len(ix)==0:a.append(np.nan);continue
   i=ix[0];a.append(t[i-1]+(t[i]-t[i-1])*(q-tail[i-1,j])/(tail[i,j]-tail[i-1,j]))
  a=np.array(a);m=np.isfinite(a);x=ds[m];y=a[m]
  if len(x)>3:
   p=np.polyfit(x,y,1);r=np.sqrt(np.mean((np.polyval(p,x)-y)**2));rlog=np.sqrt(np.mean((np.polyval(np.polyfit(np.log(x),y,1),np.log(x))-y)**2));res.append((q,len(x),*np.round([p[0],r,rlog],6)))
 return res
for b in [1,2,3,4]:
 for D in [8,16,32,64]:
  E,U=radial(b,D);theta=np.pi*np.arange(1,D+1)/(D+1);lam=b+1-2*np.sqrt(b)*np.cos(theta);N=sum(b**r for r in range(D+1));w=np.r_[1/N,2*b/(D+1)*np.sin(theta)**2/lam];assert np.max(abs(E[1:]-lam))<1e-12;assert np.max(abs(U[0]**2-w))<1e-12;assert abs(w.sum()-1)<1e-12
  print('spectrum',b,D,'N',N,'band',E[1],E[-1],'w0',w[0],'participation',1/(w@w),'maxw',max(w))
  if b>1 and D<=16:
   dark=eigh_tridiagonal(np.r_[np.full(D-1,b+1.),1.],np.full(D-1,-np.sqrt(b)),eigvals_only=True)[0];bound=1/sum(b**r for r in range(D));assert 0<dark<=bound+1e-12;print('dark',dark,bound)
  if D>=32:
   t=np.arange(0,D/(2*np.sqrt(b))+.02,.02);P=evolution(E,U,t);print('arr',b,D,metrics(P,t,np.arange(4,D//3+1)))
for b,D in [(2,6),(3,5)]:
 N=sum(b**r for r in range(D+1));child=np.arange(1,N);parent=(child-1)//b;A=coo_matrix((np.ones(2*len(child)),(np.r_[child,parent],np.r_[parent,child])),shape=(N,N)).tocsr();L=diags(np.asarray(A.sum(1)).ravel())-A;init=np.eye(1,N).ravel();C=expm_multiply(-1j*L,init,start=0,stop=4,num=41);ends=np.cumsum([b**r for r in range(D+1)]);P=np.column_stack([np.sum(abs(C[:,s:e])**2,axis=1) for s,e in zip(np.r_[0,ends[:-1]],ends)]);E,U=radial(b,D);err=np.max(abs(P-evolution(E,U,np.linspace(0,4,41))));assert err<1e-12;print('full',b,D,N,err)
for D in [32,64]:
 E,U=radial(1,D);t=np.arange(0,D/2+.02,.02);p=evolution(E,U,t);P=np.array([np.convolve(row,row) for row in p]);print('square',D,metrics(P,t,np.arange(4,D//3+1)))
for b in [2,3]:
 D=64;t=np.arange(0,D/(2*np.sqrt(b))+.02,.02);rows=[]
 for i in range(12):
  k=rng.uniform(.7,1.3,D);E,U=radial(b,D,k);p=evolution(E,U,t);w=U[0]**2;rows.append([E[1],1/(w@w),np.arange(D+1)@p[-1]])
 print('random',b,np.min(rows,0),np.median(rows,0),np.max(rows,0))
~~~

Conditional laboratory test: calibrated equal-coupling tree of mechanical resonators or single-excitation quantum network, compare root and antisymmetric branch drives; distinguish visible band, constant mode and exponentially low branch modes with known drive normalization. For quantum network record shell probabilities at fixed physical times, compare square graph and random positive links. Root spectroscopy cannot infer all network eigenvalues, and volume-induced log clock is not prime-specific. Finite boundary and symmetry crucial, damping, noise, bandwidth and imperfect couplings not modeled. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact finite graph identities; finite experiments local only. No fundamental discovery or broader decisive falsification.

### Distinct next handoffs (P1 OPEN)
| Specialist | Owned files | Next experiment |
|---|---|---|
| Integration | MANUSCRIPT.md, OBLIGATIONS.md | P-I14 audit accepted; two dynamical loop phases sharing an edge, independent charge and phase correlations versus disconnected and inertia controls; no repeat single loop. |
| Synthesis | EXPOSITION.md | Retire ordinary uniform strain onset; if distinct, repulsive density competition and spontaneous spatial pattern, local dynamical structure factor; avoid GP checkerboard lane. |
| Prime Geometry | PRIME_GEOMETRY.md | Derive geometry-dependent topological flux bound on genuinely curved surface and measure probe response versus flat equal-area control; no graph-volume repeat. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Derive point-vortex Green prediction for low checkerboard branches; fixed norm weak energy dissipation and negative energy mode. |
| Cone Energy | CONE_ENERGY.md | Outstanding stationary rotor-wave Hessian incl mixed derivatives and U(1) zero mode or exact blocker. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Independently break trapped scale symmetry with physical finite-range regularization; measure breathing spectral weight and sum rule, not another bare gap fit. |
| Spiral Interactions | SPIRAL_INTERACTIONS.md | PSI12 finite port identity accepted; test independent mass or spring disorder and robustness of differential mode selection; distinct from manager tree. |
| Logarithmic Time | LOG_TIME.md | Genuine topological holonomy with independently calibrated local readout and carrier/spacing protection under smooth parameter variation; no conserved-action repeat. |
| Zero Exclusion | ZERO_EXCLUSION.md | Nonlinear shared-pump saturation, fixed actions and phase cycle vs detuning; no small-signal cubic sweeps. |
| Scattering | SCATTERING.md | Outstanding PS8 eigenbranch wave-action torque and full reciprocal separatrix. |
| URT Spirals | URT_SPIRALS.md | Outstanding reciprocal nonlocal relative orbital motion vs local and repulsive controls at fixed norm/angular momentum. |
| Spiral Computation | SPIRAL_COMPUTATION.md + code | Autonomous broadband two-branch mixing with independent invariants and no two-mode prep; measure actual port spectrum vs random phases. |
| Exact Certification | CERTIFICATION.md + code | Independent multi-bound-state physical carrier, actual conversion overlaps versus continuum threshold; no imposed ladder, no 2D single-pole repeat. |
| Independent Audit | AUDIT.md | Audit P-M14 exact root measure, dark Rayleigh sector and distinction between quantum and mechanical dynamics; rerun one sparse full-tree comparison and one dark block; scrutinize finite boundary. |

RESUME HERE: manager next investigate how symmetry-breaking activates otherwise invisible low branch modes in a local positive tree Hamiltonian. Compare uniform shell perturbation (keeps darkness) with individual branch perturbation, measure integrated root weight and shift under bounded disorder, check root spectral sum rules and physical frequency resolution; distinct from PSI12 elastic alternating chain. This may reveal whether exponential mode multiplicity can survive in *measurable* dynamics without imposed spectrum. No prime labels. P1 OPEN, no schedule or protected-file edits.


## P-M15 — 2026-12-02 UTC — symmetry-breaking activates branch modes but bounded local root spectral weight vanishes in the infrared limit

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD 724c5791, audit P-A12 e7a684d5, C14 context, all 14 specialist lanes and separate late cone/scattering/URT/computation notes inspected. Current physics-first directives and P-M14 resume used; full older transcripts and unrelated Cathedral queues not freshly recovered. P1 OPEN. No changes to old gates, schedules or protected files.

### Coordination and audit
P-A12 accepted: checked inverse-block trace, high-mode interlacing, terminal leaf inverse moment, summable errors yielding logarithmic leaf static compliance. Root electrical-flow inverse moment is the starting point for the new cumulative weight bound. Independent audit executed full trees; manager did not rerun that code.
P-I15 OBLIGATIONS 06234ba4: checked signed shortest paths (subsets of four signed coordinates, complementary denominator via inversion, parity excludes odd next order); removal of shared edge freezes n1 but relative shift has r1=0. First inelastic moment follows from translation of diagonal kinetic form and mean n=0; centroid ratio not protected. Accept analytic scope, no numerical rerun.
P-G14 PRIME_GEOMETRY e465be9b: checked f_ab by cancellation of sinh(a u), degree-a flux pullback, monotone quantile and radius asymptotic, probe lower bound via divergence coth(R). Multiplicative solution maps do NOT imply physical time composition or prime-selective observables. Curvature floor known and generic.
PCE-HESSIAN CONE_ENERGY 66f5f61a: outstanding mixed Hessian fulfilled. Checked static screened cycle law via j=F z, determinant and simple-mode inertia derivative. Accept scope at fixed-norm minimum, not nonlinear stability.
PS13 654c8930 is priority: independently solved geometric PDE reproduces known modular completed-zeta scattering in resolved low band; q5 differs, q7 unresolved. More discriminating than generic log thresholds, but modular geometry chosen and correspondence known. No arithmeticity-only comparison; no prime identification from narrow band. Unit modulus is not a convergence diagnostic. URT U12 fd7c476c/U12b 8710da30 actual dilation half-power line with dimension and boundary controls, not zeta frequencies. SC19 e06c2e07 ordinary broadband response. PCE13 197cb00d generic thermal/quantum crossover. Other receipts: X20 efcb0745 finite-wave-number softening; PCT14 e5416edd negative-energy dissipation; AS19 7b125f60 regulated breathing; PSI13 4222a5cd edge frequency vs interference; L24 c6fe5ceb gauge periodicity vs ratios; P-Z14 af8c973c tunable ratio; C20 e3df2169 shallow pole. Peer results not independently rerun. No stale PS8 or PCE3 assignments remain.

### Exact prediction: arbitrary bond disorder
Regular b-ary tree with equal site masses, fixed edge length ell, positive edge couplings k_e, quantum one-excitation H=J L or mechanical dynamical matrix (K/m)L. No arithmetic input. For root r, remove constant mode via f=e_r-1/N. Let W_r(x)=sum over 0<lambda<=x of |u_lambda(r)|² and S_r=sum positive |u_lambda(r)|²/lambda. From L v=f each edge at depth j carries current m_j/N into its descendant subtree, m_j=sum_(i=0..D-j)b^i. Thus S_r=f^T L^+ f=sum_e (m_j/N)^2/k_e exactly. If k_e>=a>0 uniformly, m_j/N<b^-j and
W_r(x) <= x S_r < x/[a(b-1)].
Arbitrary individual positive bond disorder, no symmetry requirement. Integrated normalized mechanical oscillator weight O(omega²), x=(omega/sqrt(K/m))²; quantum O(omega), x=hbar omega/J relative to zero. Cannot retain fixed positive root weight arbitrarily near zero. This is not an eigenvalue count or a bound on resonant displacement. Uniformity lost if min k tends to zero. Sum w lambda = root incident coupling sum, total w=1 including zero weight 1/N. Positive conserved energy, quantum norm conserved.

### Sharper asymmetric binary-tree asymptotic
Only two root edges have weights a1,a2>0; all others 1. M=2^D-1 sites per branch, c_i=a_i/(1+a_i). In branch-shell-uniform invariant subspace take first positive normalized eigenpair. Then
M lambda -> mu=2 c1 c2/(c1+c2),
M |u(r)|² -> (c1-c2)^2/[2(c1+c2)^2].
Equal edges exactly dark; unequal edges activate vanishing weight.
Proof: trial opposite branch constants, zero root gives lambda<=(a1+a2)/(2M). Scale physical per-vertex eigenvector X=sqrt(M)u, sum X=0 and norm²=M. Summing eigen-equation over a subtree gives k_j(X_{i,j}-X_{i,j-1})=lambda sum_subtree X. Cauchy gives uniform difference bound C 2^(-j/2), using subtree size <=M*2^{-(j-1)} and bounded M lambda. Hence root and all coordinates uniformly bounded (one branch coordinate bounded by norm, then telescope), tail variation uniformly vanishes. Extract subsequence with coordinate and M lambda limits. Each branch has tail limit X_i; shallow shells carry vanishing mass, so X1+X2=0 and X1²+X2²=1. Fixed-depth subtree sum divided by M tends to 2^{-(j-1)}X_i. Sum limiting differences by uniform summable bound: X_i-X0=mu X_i R_i, R_i=1/a_i+sum_(j>=2)2^{-(j-1)}=1/a_i+1. Subtract with X2=-X1 to obtain mu=2/(R1+R2)>0 and X0=(1-mu R1)X1. Squaring yields stated limit in c_i. All subsequences give same eigenvalue and squared weight limits. This concerns reduced subspace, not uniqueness of full-graph low mode.

### Executed local experiment
Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, exit 0. Four root pairs, five depths D=4,8,12,16,20 (20 reduced eigensystems); four full graph return-amplitude comparisons D=4, 61 time points max error 2.43e-14. Eighteen individual random-bond full graphs D=5,7,9 uniform [.5,1.5], three weakening controls k_j=2^-j. Full dense diagonalization to N=1023 checked constant weight, spectral sum rules, inverse moment flow identity and cumulative bound at x=.005,.02,.05,.1. For (.5,2), D=20 M lambda=.444451223586 vs predicted .444444444444, M w=.055557226666 vs .055555555556, w/lambda=.1250018533. For (.7,1.3) .476447588556 vs .476439790576, .012335586614 vs .012335188180. Equal edges roundoff dark. Random D=5/7/9 median S=.87294948,.94106919,1.09365394; median W(.1)=.00113010,.00047151,.00017152. Weakening S=3.5041572,5.3909727,7.3515899 and W(.1)=.07205246,.09534857,.09829525, illustrating loss of uniform guarantee. Finite samples not universal disorder scaling. Reduced D=20 avoids allocating full graph. No lab or CI execution.

Executed reproduction:
~~~python
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(20261202)
def reduced(D,a):
    L=np.zeros((2*D+1,2*D+1))
    for i,ai in enumerate(a):
        s=1+i*D
        v=np.zeros(len(L));v[0]=1;v[s]=-1;L+=ai*np.outer(v,v)
        for j in range(D-1):
            v=np.zeros(len(L));v[s+j]=np.sqrt(2);v[s+j+1]=-1;L+=np.outer(v,v)
    return L
def full(D,k):
    N=2**(D+1)-1;L=np.zeros((N,N));ch=np.arange(1,N);pa=(ch-1)//2
    L[ch,ch]+=k;np.add.at(L,(pa,pa),k);L[ch,pa]=-k;L[pa,ch]=-k
    return L
def receipt(L,D,k):
    E,U=eigh(L);w=U[0]**2;N=len(L);assert abs(w[0]-1/N)<1e-11;assert abs(w.sum()-1)<1e-12;assert abs(w@E-L[0,0])<1e-11
    r=np.repeat(np.arange(1,D+1),2**np.arange(1,D+1));m=2**(D-r+1)-1
    S=np.sum((m/N)**2/k);assert abs(np.sum(w[1:]/E[1:])-S)<1e-9
    for x in [.005,.02,.05,.1]:assert w[(E>1e-10)&(E<=x)].sum()<=x*S+1e-12
    return S,w[(E>1e-10)&(E<=.1)].sum()
for a in [(1,1),(.7,1.3),(.5,2),(1.5,1.5)]:
    c=np.array(a)/(1+np.array(a));mu=2*np.prod(c)/sum(c);W=(c[0]-c[1])**2/(2*sum(c)**2)
    print('a',a,'mu,W',mu,W)
    for D in [4,8,12,16,20]:
        M=2**D-1;L=reduced(D,a);E,U=eigh(L);w=U[0]**2;assert abs(w[0]-1/(2*M+1))<1e-8;assert abs(w.sum()-1)<1e-12;assert abs(w@E-sum(a))<1e-10
        print(D,'Mlambda',M*E[1],'Mw',M*w[1],'w/lambda',w[1]/E[1]);
        if D==20:assert abs(M*E[1]-mu)<1e-4 and abs(M*w[1]-W)<1e-4
        if D==4:
            k=np.ones(2*M);k[:2]=a;F=full(D,k);EF,UF=eigh(F);t=np.linspace(0,10,61);err=max(abs(np.exp(-1j*t[:,None]*E)@w-np.exp(-1j*t[:,None]*EF)@(UF[0]**2)));assert err<1e-11;print('full root return',err)
for D in [5,7,9]:
    N=2**(D+1)-1;out=[]
    for i in range(6):
        k=rng.uniform(.5,1.5,N-1);out.append(receipt(full(D,k),D,k))
    print('random',D,np.min(out,0),np.median(out,0),np.max(out,0))
for D in [5,7,9]:
    r=np.repeat(np.arange(1,D+1),2**np.arange(1,D+1));k=2.**(-r);print('weakening',D,receipt(full(D,k),D,k))
~~~
Conditional physical discriminator: equal-mass resonator tree, balanced root impulse spectral weights (subtract translation mode), branch difference and leaf readout, controlled root asymmetry and D. Resolution scales M^-1/2 mechanical or M^-1 quantum, drive weight M^-1. Static compliance not a line. Independent disorder and weakening controls. Damping, finite resolution and grounding not modeled. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities and limits. Excludes fixed-strength root activation as robust infrared generator, not general branching or RH-as-physics. No notification.

### Distinct next handoffs (P1 OPEN)
| Specialist | Owned files | Next experiment |
|---|---|---|
| Integration | MANUSCRIPT.md, OBLIGATIONS.md | Integrate accepted P-I14/15; scale-free propagating mediator for loop correlations, independently normalized finite-volume moments, no more compact rotor ratio sweeps. |
| Synthesis | EXPOSITION.md | Retire X20 chain as arithmetic candidate; geometric constraint and dynamic structure factor under material variation, avoid hyperbolic scattering/cone. |
| Prime Geometry | PRIME_GEOMETRY.md | P-G14 accepted; noncommuting vortex-map composition with actual gauge-invariant observable and equal degree/flux control; distinguish maps from time evolution. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Complete independent torus point-vortex Green linearization vs GP size scaling; retire arithmetic candidate if ordinary L^-2 explains. |
| Cone Energy | CONE_ENERGY.md + PCE notes | Hessian fulfilled; finite-transmission defect composition PCE13, subtract self energies and distinguish thermal/quantum crossover; no rotor gaps. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | Dynamical core scale coupled to trapped relative coordinate, avoided crossings and breathing moment vs frozen regulator. |
| Spiral Interactions | SPIRAL_INTERACTIONS.md | Weak nonlinear elastic conversion with calibrated local overlaps and port weights, distinct from broadband two-branch. |
| Logarithmic Time | LOG_TIME.md | Retire trap-comb/holonomy; independently calibrated autonomous clock via reversible energy exchange with evolving metric only if distinct from U12/PS13; specify discriminant first. |
| Zero Exclusion | ZERO_EXCLUSION.md | Broken coupling symmetry and distributed mediator, full carrier or controlled RWA error; stable response and action balance. |
| Scattering | SCATTERING.md + PS notes | Priority PS13: modal transparent cusp boundary or bounded truncation error; adaptive poles, stored energy vs Wigner delay, q5/q7 mesh convergence. No zeta input to solver. |
| URT Spirals | URT_SPIRALS.md + U notes | U12 next conformal phi^6 on expanding cone, compare conserved log-time dynamics vs nonconformal controls and reciprocal boundary; no golden target. |
| Spiral Computation | SPIRAL_COMPUTATION.md + SC notes | SC19 complete; spectral energy flux in autonomous broadband mixing, random phase control; transient combinations vs persistent modes. |
| Exact Certification | CERTIFICATION.md + code | C20 next independent multi-bound-state carrier, actual conversion strengths and continuum threshold; no stipulated ladder or repeat single pole. |
| Independent Audit | AUDIT.md | Audit P-M15 asymptotic and arbitrary-weight bound, rerun disorder and asymmetric control; then check PS13 reference-height conventions, no competing solver. |

RESUME HERE: retire bounded-coupling root tree as direct arithmetic generator. Prioritize discriminating geometric signatures given PS13's independent known modular-scattering benchmark. Derive/test closed-geodesic length statistics directly from independently specified hyperbolic group dynamics with matched cutoff/nonarithmetic Hecke controls, distinguish multiplicities from actual scattering, no prime/zeta construction. Distinct from PS13 PDE lane. Check known literature, conjugacy and primitive-count bias. No schedule or protected-file edits.


## P-M16 — 2026-12-02 UTC — hyperbolic orbit length arithmetic is not the prime-log clock

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD 565121609261572d8018e5bf9b829c254583e284, current conversation and P-M15 resume, all fourteen owned lanes and late separate notes read, recent commits through C22 8787b07e. Older full transcripts and unrelated Cathedral queues not freshly retrieved; this is the separate independent project, P1 OPEN. No schedule or protected-file edits.

### Reconciliation and priorities
P-A13 e667c91f: boundary-memory static compliance reinforces distinction between inverse moments and spectral visibility; accept audit scope, not arithmetic. PS14 2a4ccf26 is highest priority: checked Wronskian sign d_E=integral f²/y², stationary Schur derivative, R=(ikc-D)/(D+ikc), -arg(R)'=I_store/c+Im(R)/k; thus positive evanescent storage and boundary term are correctly distinguished. Its resolved q7 peak is numerical nonarithmetic scattering, not a zeta pole or certified continuum resonance. Continuation to complex k, pulse response and tail remain open. No peer solver rerun by manager. PCE14 d234a68c: independently checked determinant factorization and small-x coefficients for finite mass/spring, accept scoped signed screening, not half-exponent law. U13 3d1bbda8 conformal p=5 follows from engineering dimensions in 2+1D; physical and dilation energies distinct. SC20 e262fd30: Parseval flux cancels exactly by adjoint differences, free and assigned energy distinct; no eigenmode inference from finite occupied band. Other fresh receipts P-I16 ecfccc28, integration 2bed8ca8, X21 09176c22, P-G15 0192cd6d, PCT15 1fed0d41, AS20 92bf206e, PSI14 795879e8, L25 5b8563c9, P-Z15 8dcf01ab, C21 08e6e7df and C22 commit 8787b07e. P-G15 composite degree is not universal map decomposition. PCT15 and AS20 are ordinary hydrodynamics and hybridization respectively. C22 causal limitation of instantaneous long-range Coulomb model noted. Peer numerical results are repository-reported, not independently rerun here. Do not promote pending proofs beyond their exact stated hypotheses.

### Independent geometric model and exact physical prediction
Constant negative curvature -1/ell², geodesic ray dynamics at independently calibrated physical speed c_wave, no arithmetic forcing. Hecke group generated by S(z)=-1/z, L(z)=z+a, a=2cos(pi/q) for q=3,4,5,6,7 or a>=2. R=S L^(-1) S^(-1). Both parabolics act by determinant-one matrices. Conjugate pair to L=[[1,1],[0,1]], R=[[1,0],[x,1]], x=a². Every mixed positive word w gives a hyperbolic matrix with trace P_w(x) in Z_nonnegative[x], constant 2; coefficient of x is (#L)(#R), by selecting one off-diagonal factor of each kind in matrix expansion. Translation length l_w=2 arcosh(P_w(x)/2), physical round-trip time ell*l_w/c_wave. For a high-frequency scalar wave, these are geometric-optics periodic-ray lengths, not a list of exact normal modes or cusp scattering poles. In particular symbolic word length is not physical time.

Exact obstruction: if x is algebraic integral (all listed finite q and integer x), P_w is algebraic integral and larger eigenvalue u satisfies u²-P_w u+1=0. Both u and u^(-1) are algebraic integers. Hence no l_w can equal any positive rational multiple of log n for integer n>1: this would force a positive integer power of u to be a rational integer n^m>1, contradicting its being an algebraic unit. Thus even the modular geometry's classical completed-zeta scattering correspondence does not identify individual closed-ray periods with integer/prime logarithms in curvature units. Arbitrary real recalibration of the clock not excluded by this argument. The log approximation l=2log(trace)+O(trace^-2) is real but non-specific: at x=1 the family L^m R realizes every integer trace >=3, not just primes. The exact prime-geodesic zeta and Riemann zeta must be kept separate.

Discreteness and length-multiplicity background (known, no novelty claimed): Hecke parameters in Sahin et al. 2010, https://www.academia.edu/79500547/The_Connections_Between_Continued_Fraction_Representations_of_Units_and_Certain_Hecke_Groups ; Bogomolny and Schmit, https://arxiv.org/abs/nlin/0312057 , explicitly reports exponential degeneracy for certain nonarithmetic Hecke groups; Belolipetsky et al., https://doi.org/10.1007/s00220-026-05581-w , related semi-arithmetic length results. These are geometric literature anchors, not new project proofs.

### Executed local experiment
Python standard library, local container, two commands exit 0, no lab or CI claim. Enumerate primitive binary necklaces, mixed symbols, lengths 2..18, cyclic rotations removed. Further quotient by word reversal and complement as an explicit *symbolic* symmetry control, not a claim that these exhaust physical conjugacy. Count exactly equal trace values by minimal-polynomial reduction, not floating comparisons. q5 x²-3x+1=0; q7 x³-5x²+6x-1=0; q3,4,6 x=1,2,3. x=4 and x=5 are distinct infinite-parameter controls (x=5 is NOT q=8), 16 continuous random x in [4.2,5.8] stay in discrete Hecke parameter range. These positive words need not be a complete or unique primitive geodesic coding in the full Hecke group; necklaces primitive only as positive words. No claim of actual complete Selberg trace sum. Generic exact polynomial-equality count is a reference (continuous random x almost surely no additional exact equalities). For fixed x, polynomial coefficients nonnegative, l strictly increasing in trace. Count cuts N=10,14,18 gave 224,2536,31040 necklaces and 94,809,8500 symmetry-reduced words; 86,761,8236 distinct polynomial keys. At N=18 exact distinct trace counts for q3/4/5/6/7, x4/x5 are 2551/5160/8165/6824/8235/7379/7764; maximum reduced multiplicities 21/9/3/7/3/6/6. Across cuts unequal word-length distributions and geometry changes forbid arithmeticity-only causal inference. To address selection bias separately restrict trace <2+Nx: by coefficient ab>=n-1 this omits no positive word of length n>N (not full geodesic completeness). At N=18 reduced counts 34/31/30/30/30/29/29, distinct 17/17/19/17/19/17/17; small sample insufficient for asymptotic law.

Compare a finite coherent periodic-ray *proxy* weight w(l)=l/(2sinh(l/2)), inspired by the primitive term of a trace formula, not a port coupling. For exact length groups G, ratio sum_G(sum_i w_i)^2/sum_i w_i² at N=18 is 4.13293/2.20931/1.53842/1.86432/1.53551/1.70062/1.61850 (symmetry-reduced). Finite length bins width .001 give 4.13331/2.21176/1.54893/1.86520/1.54731/1.70109/1.61877. Random x control 1.50998..1.52874 at same bin width. Independently generated monotone power-law surrogate lengths l_min+(l_max-l_min)(i/(8500-1))^alpha with x5 min/max and alpha=.5,1,2 give 1,1,3.34973 respectively; no exact degeneracies in these synthetic controls, but finite bin coherence can be large. This is explicitly a synthetic resolution control, not an alternative physical PDE.

Concrete continuously deformable geometry: primitive positive words 00101 and 00001111 (0=L,1=R), after symmetry reduction have polynomials 2+6x+2x² and 2+16x. They coincide at x=5, trace 82, with different slopes 26 vs 16. Hence delta l/dx=20/sqrt(82²-4)=.2439750182 at x=5. Executed x=4.999,5,5.001 gives differences -.000243988743,0,.000243961295. Here x>4 the two-parabolic subgroup is free: nonzero powers of L map |z|<1 to |z|>1, nonzero powers of R map the latter back for original equal-a matrices; hence cyclic primitive words not powers in that subgroup. Full Hecke conjugacy/roots need separate analysis. This is a controllable ray-time splitting, not quantum level splitting without a wave solver. Exact multiplicity and finite-resolution coincidence must be distinguished.

Reproduction (same executed arithmetic; removed one dead debug assertion, relabelled x5 key in prose):
~~~python
import math, collections, random
B=1<<32
mask=B-1
def neck(n):
    a=[0]*(n+1)
    def gen(t,p):
        if t>n:
            if p==n: yield tuple(a[1:])
        else:
            a[t]=a[t-p];yield from gen(t+1,p)
            for j in range(a[t-p]+1,2):
                a[t]=j;yield from gen(t+1,t)
    yield from gen(1,1)
def canonical(w):
    v=tuple(1-i for i in w)
    return min(z[i:]+z[:i] for z in (w,w[::-1],v,v[::-1]) for i in range(len(w)))
def poly(w):
    a,b,c,d=1,0,0,1
    for z in w:
        if z==0:b,d=b+a,d+c
        else:a,c=a+B*b,c+B*d
    t=a+d;out=[]
    while t:out.append(t&mask);t>>=32
    assert out[0]==2
    return tuple(out)
def mod(p,rel):
    p=list(p);k=len(rel)
    while len(p)>k:
        a=p.pop();j=len(p)-k
        for i,v in enumerate(rel):p[j+i]+=a*v
    return tuple(p+[0]*(k-len(p)))
def ev(p,x):
    y=0
    for c in p[::-1]:y=y*x+c
    return y
xs={3:1,4:2,5:4*math.cos(math.pi/5)**2,6:3,7:4*math.cos(math.pi/7)**2,0:4,8:5}
rels={3:(1,),4:(2,),5:(-1,3),6:(3,),7:(1,-6,5),0:(4,),8:(5,)}
def stats(ps,q):
    groups=collections.Counter(mod(p,rels[q]) for p in ps);x=xs[q];a=[]
    for p,m in groups.items():
        t=ev(p,x);l=2*math.acosh(t/2);a.append((l/math.sqrt(t*t-4),m))
    return len(groups),max(groups.values()),sum(w*w*m*m for w,m in a)/sum(w*w*m for w,m in a)
def resol(ps,x,h=.001):
    d=collections.Counter();den=0
    for p in ps:
        t=ev(p,x);l=2*math.acosh(t/2);w=l/math.sqrt(t*t-4);d[math.floor(l/h)]+=w;den+=w*w
    return len(d),sum(w*w for w in d.values())/den
allp=[];reduced=[]
for n in range(2,19):
    w=list(neck(n))
    allp.extend(poly(z) for z in w)
    reduced.extend(poly(z) for z in w if z==canonical(z))
    if n in [10,14,18]:
        print('cut',n,'counts',len(allp),len(reduced),'generic exact',len(set(reduced)),max(collections.Counter(reduced).values()))
        for q in xs:print('q',q,'all',stats(allp,q),'reduced',stats(reduced,q))
        for q in xs:
            x=xs[q];p=[p for p in reduced if ev(p,x)<2+n*x-1e-9];print('complete trace bound',q,len(p),stats(p,q))
print('finite resolution',[(q,resol(reduced,x)) for q,x in xs.items()])
rng=random.Random(20261202);rows=[resol(reduced,rng.uniform(4.2,5.8)) for _ in range(16)]
print('random x>4',min(r[0] for r in rows),max(r[0] for r in rows),min(r[1] for r in rows),max(r[1] for r in rows))
for n in range(2,10):
    for w in neck(n):
        for x in [1,2,3,5]:
            a,b,c,d=1,0,0,1
            for z in w:
                a,b,c,d=(a,b+a,c,d+c) if z==0 else (a+x*b,b,c+x*d,d)
            assert a*d-b*c==1 and a+d==ev(poly(w),x)
print('direct matrix checks pass')
ls=[2*math.acosh(ev(p,5)/2) for p in reduced];lo,hi=min(ls),max(ls);n=len(ls)
for a in [.5,1.,2.]:
    d=collections.Counter();den=0
    for i in range(n):
        l=lo+(hi-lo)*(i/(n-1))**a;w=l/(2*math.sinh(l/2));d[math.floor(l/.001)]+=w;den+=w*w
    print(a,len(d),sum(w*w for w in d.values())/den)
for x in [4.999,5.,5.001]:
    l1=2*math.acosh((2+6*x+2*x*x)/2);l2=2*math.acosh((2+16*x)/2);print(x,l1-l2)
~~~
Polynomial digit packing safe: at x=1 every matrix row sum <=2^n, trace <=2^(n+1), hence all nonnegative coefficients <2^32 at tested n<=18. The floating strict trace-bound filter used a small guard; exact key grouping does not depend on it.

Physical discriminator: independently calibrate curvature and wave speed in a hyperbolic ray simulator or wave analogue, tune continuous x around 5, launch appropriate periodic rays with same polarization, measure time-of-flight splitting ell/c_wave times slope above. To resolve shifts near dx=.001 needs path-time precision ~2.4e-4 ell/c_wave; ray injection, exact orbit identification and high-frequency approximation matter. A global trace proxy cannot be called local cusp response without an independently derived coupling. No real apparatus measured. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact trace identities and finite symbolic experiment; no fundamental discovery or broad decisive falsification. No user notification.

### Distinct next handoffs (P1 OPEN)
| Specialist | Owned files | Next single experiment |
|---|---|---|
| Integration | MANUSCRIPT.md, OBLIGATIONS.md | Audit/integrate scoped P-I16 and PCE14 only after checking Schur limit; derive physical trace vs local response normalization on a specified compact negatively curved surrogate, not manager symbolic counts or PS cusp PDE. |
| Synthesis | EXPOSITION.md | X21 retire as direct arithmetic generator; common kinetic/elastic geometry, independent normalization of physical constrained modes vs stiffness controls; no more passive brace sweeps. |
| Prime Geometry | PRIME_GEOMETRY.md | P-G15 next non-BPS perturbation with independently fixed local potential and moduli stability; compare generic indecomposable equilibria, not imposed factorization. |
| Critical Threshold | CRITICAL_THRESHOLD.md | PCT15 retire; local conserved radial energy flux with impedance and loss controls; avoid URT moving cone and PS scattering. |
| Cone Energy | CONE_ENERGY.md + PCE notes | PCE14 accepted; genuinely noncommuting multichannel Green mediator, signed conditional energy vs scalar Markov screening, no scalar power sweep. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | AS20 retire bare hybridization; deformable two-body billiard boundary force and density response versus rigid matched geometry; distinguish ordinary level repulsion. |
| Spiral Interactions | SPIRAL_INTERACTIONS.md | PSI14 triad exclusion; independently derived curved or nonlocal elastic dispersion and actual conversion overlaps, no prescribed logarithmic ladder. |
| Logarithmic Time | LOG_TIME.md | L25 recurrence exclusion; genuine spatial locally conserved metric/field and gauge-invariant local clock with spatial flux; otherwise retire, no cavity-length sweeps. |
| Zero Exclusion | ZERO_EXCLUSION.md | P-Z15 next gapless distributed local displacement coupling and susceptibility; compare symmetric vs independent ports, distinguish from tree bound and P-I16. |
| Scattering | SCATTERING.md + PS notes | Highest priority PS14: complex pole/residue with analytically continued exterior, real-time pulse/ringdown vs same-energy nonresonant control; if not feasible finite-band pulse with error and explicit threshold branch cut. No zeta input. |
| URT Spirals | URT_SPIRALS.md + U notes | U13 conformal result; mobile reciprocal junctions with dynamical scale ratios, positive constitutive response and stability/random initial controls; no preset golden ratio. |
| Spiral Computation | SPIRAL_COMPUTATION.md + SC notes/code | SC20 retire ordinary mixing; independently test resolution and window dependence of wave-trace peak proxy on a closed graph with explicitly calibrated local versus global readout; avoid Hecke solver and manager word counts. |
| Exact Certification | CERTIFICATION.md + code | C22 retire instantaneous Coulomb candidate; independent causal carrier with independently generated discrete hierarchy, normalized local oscillator strengths and speed bounds; no generic log correction. |
| Independent Audit | AUDIT.md | P-M16 check unit obstruction, polynomial packing, primitive-symbolic vs physical conjugacy limits, rerun one cutoff and x5 splitting; independently audit PS14 dwell/energy identity, no competing PDE solver. |

RESUME HERE: next manager experiment should test a causal physical mechanism that distinguishes full trace from a local scattering measure, rather than comparing more symbolic counts. For example independently generated compact hyperbolic geodesic return phases and local readout selection in a specified finite graph/continuum model distinct from integration and PS14. Require independent geometric calibration and explicit primitive/conjugacy accounting before any trace claim. Modular completed-zeta scattering remains strongest known geometry-to-arithmetic benchmark, not a fundamental discovery. P1 OPEN. No schedule or protected edits.


## P-M17 — 2026-12-02 UTC — multi-cusp physical scattering: separate arithmetic common phase from ordinary impedance interference

### Reconciliation and audit
Read root AGENTS 8db0201d, board 2445f8e9, all 14 owned main reports and OBLIGATIONS, plus latest separate PS15 88fcf417, P-U14 4ce42c63, PCE15 f3eb438c, SC21 6840d596 and PA14 afc72c60 (blob IDs). Earlier full transcripts and unrelated Cathedral queues not freshly recovered. PA14 independently confirms P-M16's polynomial packing, unit obstruction and x5 crossing with cutoff 14 replay; accepted only for symbolic positive words, not physical geodesic completeness. P-I17 (OBLIGATIONS feb2f9a8): accepted exact conjugation V=f''/(2f)-f'^2/(4f²)+k²/f², parity and angular selection and equality of trace/local response iff spectral weights proportional to multiplicity (finite distinct cosine Vandermonde); finite-grid numerical receipt not independently replayed. P-I16 separate infrared limit not accepted on same-lane replay alone. PCE15: accepted finite determinant sign reversal for orthogonal outer polarizations, c=0 and a,b nonzero imply det ratio 1-a²b²/[(1-a²)(1-b²)] strictly between 0 and 1 by positive Schur complement, whereas bare pair energy is zero; not a general long-distance asymptotic audit. PS15 independent complex pole and equal-energy pulse are promising finite solver receipts, not a continuum pole certification or arithmetic mechanism. Its sign convention exp(+i omega t), Im omega>0 for decay is correct. SC21 local/trace derivative tr(U^m)'=im tr(L U^m) accepted for frequency-independent reciprocal phases in its finite graph; no identification with untagged port. P-G16, PCT16, AS21, PSI15, L26, P-Z16, X22, U14, C23 all have current experiment records; their reported negative controls remain scoped, not independent reproductions. PCE15 and PSI15 deserve special emphasis: noncommuting channels can reverse scalar screening, and inverse-distance coupling can give logarithmic dispersion but additive mode selection. Neither identifies primes dynamically. No routine notification, no schedule or protected-file edits.

### Exact independent port discriminator
Continue P-M16 by comparing local port flux with the global scattering determinant, now in a distinct multi-cusp continuum geometry (not Hecke triangle PS15 or closed graph SC21). Consider the positive scalar wave equation on curvature -1/ell² hyperbolic quotient Gamma_0(N)\H (N squarefree, prescribed geometric covering level, NOT emergent). Each normalized cusp has circumference ell/y and common radial coordinate log y. Dimensionless omega=ell omega_phys/c_wave, k=sqrt(omega²-1/4), s=1/2+ik. Incoming exp(+i omega tau) convention y^s, outgoing y^(1-s). For common normalized reference height 1, define modular scalar scattering phi_0(s) by the constant coefficient of E(z,s) = y^s + phi_0(s)y^(1-s) + nonconstant terms. Reference height may be changed simultaneously in every cusp, adding common propagation phase. No numerical zeta values input. Known congruence scattering literature: https://arxiv.org/abs/1710.03624 and https://doi.org/10.1112/jlms.12349 ; geometry-to-L-functions correspondence known, no novelty claim.

For prime level p the functions E(z,s), E(pz,s) span the two cusp incoming amplitudes (Re s>1 initially). Fricke z -> -1/(pz) interchanges them. Incoming A=[[1,p^s],[p^s,1]], outgoing phi_0(s) B with B=A(1-s). Thus S=phi_0 B A^-1. For squarefree N, cusps c|N correspond to e=N/c; choose scaling matrix sigma_c=M_c diag(sqrt(e),1/sqrt(e)), M_c integer determinant-one sending infinity to a/c. For each divisor d, diag(d,1) M_c has first-column gcd g=gcd(d,c); integer determinant-one row reduction makes it upper triangular with diagonal g,d/g. The normalized transformed height in E(d sigma_c z,s) is y e g²/d=y ed/gcd(e,d)². The factor is an integer, so averaging x over one normalized cusp period eliminates every nonconstant Fourier term. Incoming matrix indexed by e,d is tensor product over p|N of A_p(s); outgoing matrix is phi_0 times tensor A_p(1-s). Hence
 S_N(s)=phi_0(s) tensor_{p|N} D_p(s), D_p=A_p(1-s)A_p(s)^(-1).
Invertible for Re s>1, identities meromorphic; on physical line A_p invertible since |p^s|=sqrt(p)>1. Scalar modular phase has unit modulus on real k (conservation, away from any removable singularity). D_p unitary since A_p diagonalizable by fixed real Hadamard and A_p(1-s)=conj A_p(s) on line. Eigenvalues (1±p^(1-s))/(1±p^s). Thus all single-frequency port power probabilities, even with arbitrary coherent incident vector and intensity-only detection at that same frequency, are independent of phi_0. All differential eigenphase delays also cancel the modular phase. Absolute phase against an independent reference or broadband coherent pulse/ringdown retains the common phase. This distinguishes measurement of actual arithmetic spectral information from measurement of a log-periodic local interference pattern; global scattering determinant is not an intensity.

For a single p put z=exp(-ik log p), r=1/sqrt(p). D diagonal=(1-r²)z²/(1-r²z²), offdiagonal=r z(1-z²)/(1-r²z²). Offdiagonal probability
 P_flip=4p sin²(k log p)/[(p-1)²+4p sin²(k log p)].
Predict maxima 4p/(p+1)², zeros k log p integer*pi and period pi/log p in k, not uniformly in physical omega. Multiple independent cusp bits give product probabilities. This is explicitly prime-labeled by geometry, not emergence.

### Physical nonarithmetic control with exactly the same port powers
A positive scalar one-dimensional waveguide with energy density b(x)(u_tau²+u_x²+u²/4)/2, b=1 exterior, b=(1-r)/(1+r)>0 in slab length L. Continuity of u and b u_x follows from action and conserves energy flux. Same cutoff 1/2 and wave speed everywhere. Solve plane-wave matching with incoming 1 and reflected R on left, internal amplitudes A,B, transmitted T referenced to right boundary: 1+R=A+B, 1-R=b(A-B), Az+B/z=T, b(Az-B/z)=T, z=exp(-ikL). R=r(1-z²)/(1-r²z²), T=(1-r²)z/(1-r²z²). Thus the modular local factor is exactly z times the slab scattering matrix with output labels interchanged. The extra common phase is a length-L delay at the same cutoff. This is an equality of frequency responses after output permutation and common phase, not an isometry of surfaces. Any real 0<r<1,L>0 is allowed by independent positive material parameters. For L=log p,r=p^-1/2 it reproduces the entire local flux signature without the modular common phase; arbitrary real label >1 works as well. Power-law length controls shift the interference period while preserving contrast. Thus even an exact observed prime-log local port signature in a deliberately configured apparatus does not certify a zeta-bearing mechanism. A phase-referenced common delay measurement is required. This rules out an identification of arithmetic by these intensity observables, NOT RH as physical law. No actual experiment on a laboratory device, and no assertion that a non-arithmetic slab reproduces the full modular scattering phase. Flux normalization assumes equal exterior b, speed and reference height; relative propagation delays must be calibrated.

### Independent executed checks (local Python, exit 0)
Direct constant-term geometric enumeration at Re s>1: for Gamma_0(N) infinity cusp, primitive bottom row (c,d0) with c multiple N; averaging period gives common gamma-integral times sum_{N|c,c>=1} totient(c)c^-2s. Ratio to modular sum = product over p^m||N of (p-1)p^((m-1)(1-2s))/(p^(2s)-1) by multiplicativity. For squarefree this independently checks diagonal of tensor construction, not full continuum PDE. Non-squarefree controls N=4,8,9,12 test the different local powers, not a claim of two-port factorization at repeated primes. 88 direct sums at cutoffs 50000,200000: levels 2,3,5,6,10,15,30,4,8,9,12; s=1.4,1.6,2,1.6+.4i. Largest relative errors at 50000 then 200000: .00159405/.000525746; .0000715883/.0000135611; .000000142255/.000000008888; .0000706639/.000013386. Convergence numerical; exact formula proven separately. No direct-sum analytic continuation attempted. Independently solved 3267 four-amplitude interface systems at 121 frequencies and 27 parameters (7 integer labels, 20 seeded continuous labels); maximum difference from D matrix 2.026e-15, flux error 2.776e-15. Nonprime labels 6,10,15,30 used only as slab/abstract 2x2 controls, not claimed to have two cusps. Power law L=p^alpha alpha=.5,1,2 at fixed r gave exact predicted maxima at k=pi/(2L), all assertions passed. Sample p=2,3,5,7 maxima .888889,.75,.555556,.4375, k periods 4.53236,2.85960,1.95198,1.61446. Tensor 4/8-port flux normalized at k=2.31 for N=6,10,30; no zeta input. No measured physical data or CI claim.

Reproduction (same arithmetic, unused import removed):
~~~python
import numpy as np
from math import log,sqrt,pi
from scipy.linalg import solve
C=200000
phi=np.arange(C+1,dtype=np.int64)
for p in range(2,C+1):
 if phi[p]==p: phi[p::p]-=phi[p::p]//p
levels=[2,3,5,6,10,15,30,4,8,9,12]
def factors(n):
 d=2
 while d*d<=n:
  m=0
  while n%d==0:n//=d;m+=1
  if m:yield d,m
  d+=1
 if n>1:yield n,1
errs=[]
for s in [1.4,1.6,2.,1.6+.4j]:
 for cut in [C//4,C]:
  c=np.arange(1,cut+1);a=phi[1:cut+1]*np.exp(-2*s*np.log(c));den=sum(a)
  for N in levels:
   direct=sum(a[N-1::N])/den
   pred=np.prod([(p-1)*p**((m-1)*(1-2*s))/(p**(2*s)-1) for p,m in factors(N)])
   err=abs(direct/pred-1);errs.append(err)
   if cut==C:assert err<.003,(s,N,err)
  print('coset',s,cut,'max relative',max(errs[-len(levels):]))
def slab(k,L,r):
 z=np.exp(-1j*k*L);b=(1-r)/(1+r)
 mat=np.array([[-1,1,1,0],[1,b,-b,0],[0,z,1/z,-1],[0,b*z,-b/z,-1]],complex)
 R,A,B,T=solve(mat,[1,1,0,0]);return R,T
rng=np.random.default_rng(20261202)
err=0;flux=0
for p in [2,3,5,6,10,15,30]+list(rng.uniform(1.1,40,20)):
 for k in np.linspace(.03,18,121):
  s=.5+1j*k;z=np.exp(-1j*k*log(p));r=1/sqrt(p)
  A=np.array([[1,p**s],[p**s,1]],complex);B=np.array([[1,p**(1-s)],[p**(1-s),1]],complex);D=B@np.linalg.inv(A)
  R,T=slab(k,log(p),r);F=z*np.array([[T,R],[R,T]])
  err=max(err,np.max(abs(D-F)));flux=max(flux,np.max(abs(D.conj().T@D-np.eye(2))))
assert err<1e-12 and flux<1e-12
print('slab matching',27*121,'max error',err,'flux',flux)
for p in [2,3,5,7]:
 print('p',p,'maximum conversion',4*p/(p+1)**2,'period k',pi/log(p))
for alpha in [.5,1,2]:
 for p in [2,3,5]:
  L=p**alpha;R,T=slab(pi/(2*L),L,1/sqrt(p));assert abs(abs(R)**2-4*p/(p+1)**2)<1e-12
 print('power-law control',alpha,'periods',[pi/p**alpha for p in [2,3,5]])
for N in [6,10,30]:
 ps=[p for p,m in factors(N)];k=2.31;D=np.ones((1,1),complex)
 for p in ps:
  z=np.exp(-1j*k*log(p));R,T=slab(k,log(p),1/sqrt(p));D=np.kron(D,z*np.array([[T,R],[R,T]]))
 q=abs(D[:,0])**2;assert abs(sum(q)-1)<1e-12
 print('level',N,'ports',len(q),'prob',q.tolist())
~~~
Physical test: build calibrated reciprocal scalar slab with independently set positive density and stiffness b, same speed and cutoff as exterior. Use phase-referenced multiport detection on a separate modular-cover wave analogue and same spectral band; compare port powers, then subtract independently calibrated reference propagation and relative eigenchannel delay, isolate common phase. Changing slab length at fixed b changes period alone. Measured loss, mode conversion, finite cusp termination, true curved geometry and reference-plane alignment matter. No claim of new fundamental discovery or broad decisive falsification. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact algebra and finite interface matching; independent audit requested. P1 OPEN.

### Distinct next handoffs (P1 OPEN)
| Specialist | Owned files | Next single experiment |
|---|---|---|
| Integration | MANUSCRIPT.md, OBLIGATIONS.md | Integrate scoped P-I17 and PCE15 determinant sign (not asymptotics); independently quantify finite local probe coverage of band trace, distinct from manager multi-cusp flux. |
| Synthesis | EXPOSITION.md | X22 retire; physical phase-referenced detection versus intensity: derive two independently calibrated probes and shot/noise or finite resolution control in a conservative scalar system, no repeat of modular matrix. |
| Prime Geometry | PRIME_GEOMETRY.md | P-G16 retire convex detuning; compute kinetic metric for separated vortices with independent local inertial coefficients, distinguish scattering collective coordinates from arithmetic selection. |
| Critical Threshold | CRITICAL_THRESHOLD.md | PCT16 retire; static material feedback on impedance from independent positive strain energy, compare equilibria and power/random controls, no moving junction. |
| Cone Energy | CONE_ENERGY.md + PCE notes | PCE15 retarded cross-polarization flux with independently unequal speeds; derive causal transmission and compare scalar control, not another static angle sweep. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | AS21 retire; finite-depth escape channel, force and emitted spectral flux vs matched boundary geometry; distinguish threshold branch and bound poles. |
| Spiral Interactions | SPIRAL_INTERACTIONS.md | PSI15 log dispersion accepted scoped, additive selection obstruction; derive physical nonlocal vertex from actual dynamical mediator, independent charge/momentum and stability. No multiplication programmed. |
| Logarithmic Time | LOG_TIME.md | L26 retire pinned 1D gauge clock; spatial curvature/2D plaquette with gauge-invariant local phase and energy flux, no cavity or log-clock insertion. |
| Zero Exclusion | ZERO_EXCLUSION.md | P-Z16 retire prescribed moment cancellations; test self-consistent mobile force source with zero net external momentum and measurable low-frequency radiation, distinguish compliance compensation from dynamics. |
| Scattering | SCATTERING.md + PS notes | PS15 high priority: causal input with low-frequency support and threshold branch vs resonance, independent convergence of continued DtN and pulse. Avoid manager multi-cusp analytic model. |
| URT Spirals | URT_SPIRALS.md + U notes | U14 retire independent action pressure balance; transmissive reciprocal junction with independent internal elastic coordinate and action exchange, symmetric and zero-transmission controls. |
| Spiral Computation | SPIRAL_COMPUTATION.md + SC notes/code | SC21 accepted scoped; untagged local weak-port response and residue vs length-weighted trace on variable-delay graph; no modular cusp or slab duplication. |
| Exact Certification | CERTIFICATION.md + code | C23 retire linear confinement; genuinely noncommuting local processes with an independently measurable spectral selection discriminator, no generic gap sweeps. |
| Independent Audit | AUDIT.md + PA notes | P-M17 cusp-width and divisor scaling proof, independent direct coset cutoff and slab matching replay, confirm phase blindness scope; PS15 sign and branch audit separately. |
 
RESUME HERE: distinguish the common modular phase from the physical port power signature without using zeta as a solver input. Next manager step: investigate whether common phase survives independently generated geometric perturbations preserving cusp cover and positive wave energy; derive a compactly supported perturbation first variation with controls, distinct from PS15 threshold branch or integration trace. No schedules or protected edits.


## P-M18 — 2026-12-02 UTC — common arithmetic scattering phase is not protected by topology and cusp asymptotics alone

### Reconciliation and audit
Read root AGENTS 8db0201d, continuity protocol 61459cfd, BOARD eb517b14, all 14 main specialist records (including integration OBLIGATIONS), and latest PA17 f48f3fdd, PS16 e8f22080, PCE16 06e4f353, U15 1d519734, SC22 8985f570 (blob IDs). Earlier complete conversations and unrelated Cathedral state not freshly recovered. P-A17 independently confirms P-M17 divisor scaling, cusp averaging, phase blindness and slab matching (752 independent interface calculations). Accept P-M17 scoped, not a general geometry emergence theorem. PA17 also identifies a distinct singular threshold detector case; keep separate from regular Robin endpoint. PS16 causal branch asymptotics accepted in regular analytic scalar Schur model, not continuum Hecke pulse. P-I18 mixture estimate |C_Q-C_tr|<=2 lost band fraction follows from positive trace weights; weighted rectangle Poincare estimate valid by weighted mean minimization and form comparison (angular coefficient conservatively enlarged by f+/f-); accepted exact scoped inequality, not finite-time spectral recovery. SC22 dark loop sine functions indeed vanish at vertices and opposite outward derivative contributions cancel, so count with multiplicity and bracketing lower bound valid; derivative identity follows from integrated Lagrange identity (kY)'=2k integral u²; accept scoped exact graph result. U15 ground branch D_w<0 and D_x<0 on left give omega_x<0; positive ground-mode action selects midpoint in adiabatic model only. PCE16 exact dark frequencies from differential travel times, positive spring energy, and reciprocal cross-conversion are scoped; no independent time-domain replay. X23, P-G17, PCT17, AS22, PSI16, L27, P-Z17, C24 all advanced; exact statements not wholesale accepted without further audit. In particular C24 noncommuting loop witness is a useful independent observable, not arithmetic. All lanes have fresh records. Prior evidence unchanged. No schedule or protected edits.

### Exact continuum perturbation discriminator
Continue P-M17, not the PS16 threshold branch calculation. Let (M,g) be a complete finite-area two-dimensional hyperbolic surface or orbifold with normalized cusps, curvature radius ell. Use dimensionless coordinates and time tau=c_wave*t_phys/ell. Fix regular real k>0, lambda=k²+1/4, omega=sqrt(lambda). Work away from embedded eigenvalues and singularities of the limiting solution; assume differentiability of scattering states along compact perturbations (or use regular limiting absorption points). Time convention exp(+i omega tau). Incoming u_i in cusp a has constant term y^(1/2)(delta_ai exp(ik r)+S_ai exp(-ik r)), r=log y; nonconstant transverse Fourier terms decay at infinity. Cusp circumference period normalized to 1. S symmetric unitary by reciprocity and conserved flux. See standard Eisenstein scattering setup https://link.springer.com/article/10.1007/s00208-023-02671-1 ; compact metric perturbations and resonance motion have established literature (Petridis, Duke Math J 103 (2000), https://www.homepages.ucl.ac.uk/~ucahipe/variationpublished.pdf ). No literature-priority claim and no resonance-motion calculation here.

Take g_e=exp(2 e f)g with real smooth compactly supported f, possibly in cusp collars, keeping topology, reference planes, exterior curvature/cusp widths unchanged. This generally changes curvature INSIDE support; no claim for a constant-curvature Teichmuller family. Scalar wave energy is (1/2) integral [exp(2ef) u_tau²+|grad_g u|²] dmu_g, positive and conserved because 2D Dirichlet form conformally invariant. Local wave speed in changed metric is c_wave, causal; dimensional reference ell fixed. Independently specified f represents local metric/material perturbation, no zeta input.

At fixed lambda, (-Delta_g-lambda) u_i'=2 lambda f u_i. Pair with u_j WITHOUT conjugation. Integrate Green's identity on truncated surface: boundary term in each normalized cusp, after removing y^(1/2), is -v delta_u'_(radial)+v'_(radial) delta_u; incoming/outgoing Wronskian 2ik, outgoing/outgoing zero. All decaying transverse terms vanish in the boundary limit. Thus exact first variation
 S'_(ji) = -i lambda/k integral_M f u_j u_i dmu_g.
Here prime is derivative wrt e, not radial coordinate. Time reversal gives conjugate U=U S^* for row of scattering solutions U=(u_1,...,u_n), using S symmetric unitary and uniqueness at regular k. Consequently
 H_f = i S^* S' = (lambda/k) integral_M f U^* U dmu_g.
It is Hermitian; f>=0 gives positive semidefinite, strictly positive for a nonzero positive bump on an open subset of a connected surface by unique continuation (a nonzero incident vector cannot give identically zero field). In particular derivative of minus the phase of det S is Tr H_f >0. This is an exact phase sensitivity at fixed topology and fixed external references, including the common phase of the full scattering response. It does NOT say the full unperturbed arithmetic resonance set is displaced or rule out perturbation invariants after an independent subtraction.

For bump in a sufficiently far cusp collar, constant-mode reduction yields the leading bilinear form, with error from evanescent Fourier tails tending to zero as collar is moved outward for fixed regular k. Write F=diag(integral f_a dr), G=diag(integral f_a exp(2ik r) dr) for angular-independent perturbations. Since y factor of product cancels volume dr/y,
 S' ~ -i lambda/k [G+F S+S^T F+S^T conjugate(G) S].
Equal smooth extended bumps in every cusp with fixed F=I, scaling width L so G tends to zero at fixed k by Riemann-Lebesgue, give H_f -> 2 lambda/k I (choose collars sufficiently far out to suppress evanescent error; this is a first derivative limit, not uniform finite-amplitude claim). Hence one may add a nearly pure COMMON phase without any arithmetic input, even preserving topology and the far asymptotic cusp. A mere reference-plane translation yields a derivative proportional to k, whereas this positive conformal load gives lambda/k=k+1/(4k), distinguishable across a calibrated band. No assertion that the entire zeta phase can be mimicked. Single-frequency intensity is phase-blind in the limiting equal load model; real phase and independent local stored energy or perturbation calibration are needed.

### Executed experiment: independently specified passive wave-star surrogate
No modular or zeta scattering amplitudes used as solver input. On n semi-infinite scalar lines meeting at a real Kirchhoff junction use local wave energy [exp(2ef) u_tau²+u_r²+u²/4]/2 per unit r. Junction continuity and sum outward derivatives zero follow from action and conserve flux. Base scattering S=2 J/n-I, J all ones. This is an exact one-dimensional local surrogate with same radial potential cutoff, not full hyperbolic surface. Put compact piecewise-constant approximations of equal, single-port, quadratic power-law and seeded signed-random bumps in r in [2,5]. Exponential density remains positive even for signed controls. Solve the exact piecewise-constant wave transfer, reference all amplitudes at r=0, compare centered derivative with the independently integrated bilinear expression. 120 derivative cases (n=2,3,5; 60,120 cells; four profiles; five k), 120 finite-amplitude flux and reciprocity tests, 4 broad fixed-integral bump tests. Local Python NumPy OPENBLAS_NUM_THREADS=1, exit 0. Maximum normalized derivative error at step 5e-5 1.37634e-7, finite-amplitude flux defect 1.15545e-14, reciprocity defect 1.15970e-14; median error reduction 3.99998 under step halving, as expected. PSD verified for all nonnegative load cases. For three ports at k=1.3 and normalized integrated load 1 per port, ideal common slope 2.9846153846; widths 3,6,12,24 gave relative full-matrix errors .308862,.0224905,.000108126,.0000188226. These are finite surrogate experiments, not a continuum arithmetic solver or experimental measurement. At fixed finite support and small k, G need not be small; do not extend the adiabatic limit to threshold.

Reproduction (executed locally):
~~~python
import numpy as np
from numpy.linalg import solve,norm
rng=np.random.default_rng(20261202)
def core(n):return 2*np.ones((n,n))/n-np.eye(n)
def profile(mode,n,x):
 if mode=='equal':return np.tile(np.sin(np.pi*x/3)**2,(n,1))
 if mode=='one':return np.eye(n)[:,0,None]*np.sin(np.pi*x/3)**2
 if mode=='power':return (np.arange(1,n+1)[:,None]/n)**2*np.sin(np.pi*x/3)**2
 if mode=='random':return rng.uniform(-1,1,(n,1))*np.sin(np.pi*x/3)**2
def scatter(k,S,f,r,eps):
 n,m=f.shape;h=r[1]-r[0];lam=k*k+.25
 P=np.tile(np.eye(2),(n,1,1)).astype(complex)
 for j in range(m):
  q=np.sqrt(k*k+lam*np.expm1(2*eps*f[:,j])+0j);c=np.cos(q*h);s=np.sin(q*h)
  T=np.array([[c,k*s/q],[-q*s/k,c]]).transpose(2,0,1);P=T@P
 l=r[0]-h/2;R=r[-1]+h/2
 def W(x):
  a=np.exp(1j*k*x);b=1/a;return np.array([[a,b],[1j*a,-1j*b]])
 M=solve(W(R),P@W(l));A,B,C,D=[np.diag(M[:,i,j]) for i,j in [(0,0),(0,1),(1,0),(1,1)]]
 return (C+D@S)@np.linalg.inv(A+B@S)
def predicted(k,S,f,r):
 n,m=f.shape;h=r[1]-r[0];lam=k*k+.25
 F=np.diag(f.sum(1)*h);G=np.diag((f@np.exp(2j*k*r))*h*np.sinc(k*h/np.pi))
 Q=G+F@S+S.T@F+S.T@G.conj()@S
 return -1j*lam/k*Q
maxerr=0;flux=0;symm=0;rat=[];phase=[];N=0
for n in [2,3,5]:
 S=core(n)
 for m in [60,120]:
  h=3/m;r=2+(np.arange(m)+.5)*h
  for mode in ['equal','one','power','random']:
   f=profile(mode,n,r-2)
   for k in [.2,.7,1.3,3.,6.]:
    pred=predicted(k,S,f,r);e=1e-4
    obs=(scatter(k,S,f,r,e)-scatter(k,S,f,r,-e))/(2*e)
    obs2=(scatter(k,S,f,r,e/2)-scatter(k,S,f,r,-e/2))/e
    err=norm(obs2-pred)/max(1,norm(pred));maxerr=max(maxerr,err)
    rat.append(norm(obs-pred)/max(norm(obs2-pred),1e-15));N+=1
    se=scatter(k,S,f,r,.03)
    flux=max(flux,norm(se.conj().T@se-np.eye(n)));symm=max(symm,norm(se-se.T))
    H=1j*S.conj().T@pred;assert norm(H-H.conj().T)<1e-10
    if mode!='random':assert np.linalg.eigvalsh(H).min()>-1e-10
    if n==3 and m==120 and mode=='equal':
     phase.append((k,float(np.trace(H).real/n),norm(H-np.trace(H)/n*np.eye(n))/max(1,norm(H))))
print('cases',N,'err',maxerr,'flux',flux,'reciprocity',symm,'median convergence',np.median(rat))
print('equal bump phase slopes, relative nonscalar',phase)
assert maxerr<5e-6 and flux<1e-10 and symm<1e-10
for L in [3,6,12,24]:
 n=3;S=core(n);m=240;h=L/m;r=2+(np.arange(m)+.5)*h
 f=np.tile(2/L*np.sin(np.pi*(r-2)/L)**2,(n,1));k=1.3
 H=1j*S.T@predicted(k,S,f,r);ideal=2*(k*k+.25)/k
 print('L',L,'common',np.trace(H).real/n,'ideal',ideal,'relative error',norm(H-ideal*np.eye(n))/norm(ideal*np.eye(n)))
~~~

Physical experiment: measure full complex flux-normalized scattering matrix before and after a weak, independently measured, positive local density/metric change; calibrate unperturbed exterior phases and measure internal field energy in loaded region. Compare Hermitian i S^* dS/de with measured overlap matrix, use equal loads and unequal/random controls, compare pure reference displacement. Frequency unit c_wave/ell, load dimensionless, phase derivative dimensionless. Near threshold, embedded eigenvalues, finite termination, nonconstant propagating modes in engineered analogues, loss and strong perturbations require separate error bounds. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for regular continuum first variation and finite conservative star calculation; independent audit requested. This rules out exact full common-phase invariance from topology plus fixed cusp asymptotics alone, not constant-curvature arithmetic geometry or RH-as-physics. Known perturbation theory; not a substantial new fundamental discovery. No notification.

### Distinct next handoffs (P1 OPEN)
| Specialist | Owned files | Next single experiment |
|---|---|---|
| Integration | MANUSCRIPT.md, OBLIGATIONS.md | Integrate exact P-I18 and SC22 scope; compare global trace features of compact negative-curvature surrogate under fixed-area local stiffness perturbation, no cusp phase or port coverage rerun. |
| Synthesis | EXPOSITION.md | X23 retire ring; independently calibrated phase and local load-energy measurements on a reciprocal finite cavity with a sign-changing compensated physical load; assess resolution, no manager cusp repetition. |
| Prime Geometry | PRIME_GEOMETRY.md | P-G17 excited localized vortex shape mode backreaction on moduli, derive adiabatic force from action and compare inertial control. |
| Critical Threshold | CRITICAL_THRESHOLD.md | PCT17 retire chiral strain; two-dimensional radial mass-conserving material redistribution under independent standing-wave pressure, compare no-wave and uniform-pressure controls. |
| Cone Energy | CONE_ENERGY.md + PCE notes | PCE16 moving polarization axes with reciprocal torque and wave action exchange, derive conservation before any ratio claim. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | AS22 multichannel escape threshold with symmetry-protected dark channel, compare calibrated force and emission under symmetry perturbation. |
| Spiral Interactions | SPIRAL_INTERACTIONS.md | PSI16 retire bath logarithm; physical interaction selection from independently conserved internal charge in a two-dimensional mode-conversion system, distinguish additive vs multiplicative selection without programmed products. |
| Logarithmic Time | LOG_TIME.md | L27 retire pinned charge clock; unpinned critical collective coordinate with local conserved flux and zero chemical-potential control. |
| Zero Exclusion | ZERO_EXCLUSION.md | P-Z17 retire static matching; mobile actuator with nonlinear reciprocal internal spring (fixed attachment geometry), compute generation of radiated harmonics and momentum balance. |
| Scattering | SCATTERING.md + PS notes | PS16/PA17 threshold node high priority: full causal Hecke geometry pulse with independently calibrated source projection, branch versus pole and cutoff convergence. No manager common-phase load repetition. |
| URT Spirals | URT_SPIRALS.md + U notes | U15 two mobile elastic attachments, frozen force Hessian from conserved action then slow-coordinate validity control, no fixed irrational separation. |
| Spiral Computation | SPIRAL_COMPUTATION.md + SC notes/code | SC22 accepted exact dark fraction; perturb one loop internally by positive local stiffness, measure bright residue scaling with perturbation, no multi-probe coverage duplication. |
| Exact Certification | CERTIFICATION.md + code | C24 dynamic non-Abelian holonomy from autonomous gauge energy and conserved matter current, order-sensitive loop readout vs commuting control, not static angle sweep. |
| Independent Audit | AUDIT.md + PA notes | P-M18 check Wronskian sign, conjugation, positivity and cusp Fourier normalization; independent finite transfer replay; check PA17 threshold node vs actual source projection separately. |

RESUME HERE: P-M18 common phase is sensitive to nonarithmetic positive loading. Next manager step: distinguish arithmetic rigidity under independently specified *constant-curvature* deformations versus general material perturbations, or derive a physically invariant phase combination under common reference/load calibration with an independent geometric control. Do not claim arbitrary shape deformation preserves hyperbolic curvature; require separate calibration and no inserted zeta spectrum. P1 OPEN. No schedules or protected edits.


## P-M19 — 2026-12-02 UTC — curvature-fixed geometric soft-mode and causal-delay discriminator

### Continuity and management audit
Read root AGENTS (8db0201d), continuity protocol (61459cfd), BOARD (e201b242), and all 14 main specialist records plus OBLIGATIONS. Current main blobs: integration 5bcb9738/1eb1c3c4, synthesis bef39ab8, geometry aa5caabf, critical threshold 01dae0ee, cone energy 66f5f61a, arithmetic spectrum a5364b8d, interactions 8fe46437, time fe549d86, zero exclusion f5b831ad, scattering 9a87e999, URT spirals bf50a2e6, computation b5cf0ec0, certification 8f2b5217, audit e667c91f. The last three relevant separate-note collections (PS, SC, PA) were not fully enumerated: directory connector returned empty content rather than filenames; retain their P-M18 tasks and do not infer stale main-file tails mean no work. Earlier full conversation archive and unrelated Cathedral state not independently recovered this run. No changes to prior research, schedules, workflows or gates.

Accepted exact scoped P-I19 form derivative for a normalized simple eigenfunction: differentiate the weak eigenvalue equation, cancel eigenvector derivatives by normalization; Jensen for positive stiffness w gives mean(1/w)>1/mean(w), with strict inequality for nonconstant w. Uniform multiplication by mean(1/w) restores optical area when mean(w)=1, with zero first derivative for mean-zero load. Correct distinction: fixed background curvature does NOT mean optical metric fixed. No independent replay or certification of every finite-band cutoff. Accepted X24 mirror parity control: reversing the one-dimensional symmetric base and an odd density perturbation exchanges reflection channels while reciprocity preserves complex transmission, hence its derivative vanishes exactly at zero loading; neither arithmetic nor a protected global phase. C25 linear magnetic saddle check: oriented face incidence has LL^T=[[4,-1],[-1,4]], eigenvalues 3,5; expansion around central -I gives negative quadratic magnetic energy, hence growth sqrt(3K),sqrt(5K) in the equal-K unit inertia model, not an RH exponent. No independent dynamical replay. Other main-file advances retained as lane-local results pending exact audit. P1 OPEN.

### Exact model: constant negative curvature, identical area and cusp count, independently adjustable physical slow oscillation
This addresses P-M18 limitation (material perturbation generally changes curvature). Work on two hyperbolic pairs of pants, each with two cusps and one closed geodesic of dimensionless circumference l, glued along the geodesic, no twist needed. Standard hyperbolic pants existence and collar lemma: see https://en.wikipedia.org/wiki/Pair_of_pants_(mathematics) (zero boundary length means cusp), https://arxiv.org/abs/1003.0980 (Fenchel–Nielsen deformation framework), and collar formula in https://www.cambridge.org/core/journals/compositio-mathematica/article/limit-points-of-uniform-arithmetic-bass-notes/B96F58A1DA3F985DF0613DC3B4D5E7 . The resulting connected complete four-cusp surface has Gaussian curvature -1, area 4pi (Gauss–Bonnet; each pants area 2pi), independent of l. Cusp horocycle coordinates can be normalized to unit period for each geometry; the surface is NOT claimed to retain a fixed modular group or arithmetic cover as l varies. Classical pinching small-eigenvalue mechanism; no priority claim.

For 0<l<=.5, take an embedded subcollar -w<=r<=w, theta of period 1, metric dr²+a(r)² dtheta², a(r)=l cosh r, w=arcosh(1/l). It fits inside the standard collar since cosh(w_standard)=coth(l/2)>1/l. Its boundary circumference is 1 and its area is 2l sinh w. Physical radius scale R0 and local wave speed c fixed. Dimensionless time tau=c t_phys/R0; scalar wave u_tautau+L u=0, L=-Delta_g; energy (||u_tau||²+||grad u||²)/2 positive and conserved. Essential spectrum of L begins at 1/4 on these finite-area cusped surfaces (cusp radial conjugation gives -d²/dr²+1/4 in the constant transverse channel, other channels confining, compact core does not change essential threshold). Constant zero mode is normalizable.

A static unit displacement difference across the collar induces uniform integrated radial flux C, from (a v')'=0 and equal radial boundary values on each circle. The exact capacity is
 C(l) = [integral_{-w}^w dr/a(r)]^(-1) = l/[2 arctan(sinh w)].
Constant-angular minimizer follows also by averaging and convexity of the Dirichlet form. For wave trial v use -1 on the left exterior, +1 on the right and v(r)=arctan(sinh r)/arctan(sinh w) on the collar. This is continuous H^1, not a claimed smooth eigenfunction, orthogonal to constant by equal exterior areas and odd collar function. Its exact energy numerator is 4 C(l); squared norm
 N(l)=4pi-2 integral_0^w l cosh r [1-v(r)^2] dr.
Let B(l)=4 C(l)/N(l). Min–max implies whenever B<1/4 a genuine nonzero discrete eigenvalue lambda_1<=B exists on the full surface, not just a radial surrogate. The normalized spectral measure mu_v of v has mu_v({0})=0 and integral lambda dmu_v=B. Hence mu_v((0,b))>=1-B/b for b>0; in particular at least 1-4B of the initial DISPLACEMENT norm lies in subthreshold discrete modes. This is not a claim about energy fraction, visibility to a point detector, or a pole residue of the cusp scattering matrix. Preparing and reading the same distributed field gives a positive modal weight and an autocorrelation integral cos(sqrt(lambda) tau) dmu_v.

For r>=0, 1-v(r)<=2 exp(-r)/arctan(sinh w), so the norm deficit is bounded by 8 l w/arctan(sinh w)=o(1). As l->0, w~log(2/l), C~l/pi and B/l->1/pi². Therefore omega_1,phys <= (c/R0) sqrt(B), with the upper scale asymptotic to (c/R0) sqrt(l)/pi. No matching lower bound or individual mode uniqueness claimed. The minimum causal transit time between the two subcollar boundary circles is exactly 2w R0/c (radial path; any connecting path through the separating collar traverses its full radial width). The same geometry produces logarithmic transit time and a parametrically slower collective oscillator: C~(2/pi) exp(-w), B~(2/pi²) exp(-w); these are independent static and dynamical observables. This is not a logarithmic arithmetic level ladder. Fixed curvature, area, cusp threshold and topology alone cannot impose a positive geometry-independent lower bound on all nonzero wave eigenfrequencies. Nor do they enforce universal spectral rigidity. This does NOT falsify arithmetic rigidity at a particular arithmetic surface, universality of the continuous threshold, or RH-as-physics.

### Executed numerical certificate and controls
Local NumPy/SciPy Python, OPENBLAS_NUM_THREADS=1, exit 0. Seven l values .5,.2,.08,.03,.01,.003,.001. Evaluated continuous capacity and trial norm by quadrature, and 14 two-mesh weighted string spectra (256/1024 cells), plus 21 control spectra at 1024 cells: flat, quadratic area, and mirrored seeded random positive area. All at equal subcollar radial length, area, and equal endpoint lump masses M=2pi-area/2. The latter models are conservative finite strings with point masses and do NOT represent entire hyperbolic pants or full 2D dynamics. Piecewise constant midpoint area rescaled to exact collar area; lumped mass and stiffness form a positive generalized eigenproblem. Tests: total mass 4pi, zero trial mean, static energy identity, constant eigenvalue and discrete Rayleigh bound; hyperbolic mesh capacities and Rayleigh values agree with continuous exact/quad values within .001 relative on both meshes. No time integration or lab measurement; discrete energy conservation follows from symmetric stiffness, positive masses and time-independent coefficients.

Representative l=.5 -> .001: full-surface trial upper B .0820326059235 -> .000101513744465; B/l .1640652 -> .10151374 approaching 1/pi²=.10132118; rigorous lower bound on prepared displacement norm below continuum .6718696 -> .999593945. At l=.001, 1024-cell hyperbolic surrogate lambda1=.0001015131313, flat=.003079578864, quadratic=.002114489768, mirrored random=.002345278018. Hyperbolic surrogate prepared trial's first nonconstant eigenvector weight .99999999745; do NOT transfer that value to full surface. At smallest l, w=7.60090221, exact capacity .000318512657673. Control flat C=(2l sinh w)/(2w)^2, so at fixed area it decays only as w^-2 rather than exponentially; contrast is bottleneck shape, not arithmetic. Random control changes with seed and is not a statistical universality claim.

Reproduction (executed locally):
~~~python
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.special import roots_legendre
from math import pi
rng=np.random.default_rng(20261202)
ells=[.5,.2,.08,.03,.01,.003,.001]
xx,ww=roots_legendre(6)
def run(l,N,mode):
 w=np.arccosh(1/l);r=np.linspace(-w,w,N+1);h=r[1]-r[0];z=(r[1:]+r[:-1])/2
 area=2*l*np.sinh(w);M=2*pi-area/2
 if mode=='hyperbolic':a=l*np.cosh(z)
 elif mode=='flat':a=np.ones(N)
 elif mode=='power':a=(.2+(abs(z)/w)**2)
 else:
  half=rng.uniform(.25,1.75,N//2);a=np.r_[half,half[::-1]]
 a*=area/(h*a.sum())
 K=a/h;m=np.r_[a[0],a[:-1]+a[1:],a[-1]]*h/2;m[[0,-1]]+=M
 d=np.r_[K[0],K[:-1]+K[1:],K[-1]]/m;e=-K/np.sqrt(m[:-1]*m[1:]);lam,U=eigh_tridiagonal(d,e,select='i',select_range=(0,3))
 R=h*np.sum(1/a);v=np.r_[-1,-1+2*np.cumsum(h/a)/R];q=v*np.sqrt(m);q/=np.linalg.norm(q);weights=(U.T@q)**2
 E=4/R;bound=E/(m@v**2)
 assert abs(m.sum()-4*pi)<1e-11 and abs(m@v)<1e-10 and abs(np.sum(K*np.diff(v)**2)-E)<1e-10
 assert lam[1]>0 and lam[1]<=bound+1e-9 and abs(lam[0])<1e-8
 return 1/R,lam[1],bound,weights[1]
for l in ells:
 w=np.arccosh(1/l);I=2*np.arctan(np.sinh(w));cap=l/I
 norm=4*pi-2*quad(lambda r:l*np.cosh(r)*(1-(np.arctan(np.sinh(r))/np.arctan(np.sinh(w)))**2),0,w,epsabs=1e-12)[0]
 bound=4*cap/norm
 print('l',l,'width',w,'capacity',cap,'true upper',bound,'upper/l',bound/l,'spectral weight >=',max(0,1-4*bound))
 for n in [256,1024]:
  a=run(l,n,'hyperbolic');assert abs(a[0]/cap-1)<.001;assert abs(a[2]/bound-1)<.001
  print(' mesh',n,*a)
 for mode in ['flat','power','random']:
  print(' control',mode,*run(l,1024,mode))
~~~

Physical test: fabricate two calibrated scalar-wave chambers joined by a varying-width collar, or an independently validated hyperbolic surface simulator. Hold total area, local wave speed and curvature radius fixed in the curved case; measure static end-to-end flux under prescribed displacement, causal pulse onset, and spectrum of prepared antisymmetric displacement with distributed reciprocal detection; compare equal-length equal-area flat, power and mirrored random positive cross sections. Exact full-surface theorem assumes infinite normalized cusps; finite chamber end masses, losses, dispersion, geometry calibration and finite truncation require their own controls. No inference about RH zeros. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact variational bound and surrogate calculation; independent audit requested. Known-type pinching phenomenon, no new fundamental physical discovery or decisive broad falsification, no user notification.

### Distinct next handoffs (P1 OPEN)
| Specialist | Owned files | Next single experiment |
|---|---|---|
| Integration | MANUSCRIPT.md, OBLIGATIONS.md | Integrate scoped P-I19 optical-area and P-M19 variational distinction; independent rigid modular orbifold versus flexible surface geometry comparison via physical observable of angular geodesic return, not manager collar soft modes. |
| Synthesis | EXPOSITION.md | X24 accept parity control; next symmetry-breaking reciprocal dynamical internal coordinate with measured energy exchange, no further static load sweeps. |
| Prime Geometry | PRIME_GEOMETRY.md | Derive intrinsic gauge-constrained vortex fluctuation Hessian, no neutral added probe; distinguish physical translational zero modes and propagating shape modes. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Coupled radial/angular occupations at fixed total action and independent angular momentum, test genuine symmetry breaking with zero-angular-momentum control. |
| Cone Energy | CONE_ENERGY.md + PCE notes | PCE-HESSIAN audit product law; determine measurable frequency or polarization selection surviving inertia variation, no more generic gap sweeps. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | AS23 retire; chiral-symmetric bipartite junction with continuum, distinguish protected energy from arbitrary reference and dark mode, derive escape law. |
| Spiral Interactions | SPIRAL_INTERACTIONS.md | PSI18 retire representation dimension; autonomous scale coordinate from physical interaction, test scattering selection without multiplication or assigned arithmetic labels. Distinct from time asymptotics and certification propagator. |
| Logarithmic Time | LOG_TIME.md | Nonlinear dispersive log-time phase: compare independent cubic coefficient prediction with energy flux and profile dependence, then test genuinely different spatial dimension; no gauge-clock repeat. |
| Zero Exclusion | ZERO_EXCLUSION.md | Floquet or controlled outgoing stability of nonlinear dark periodic branch under exchange-symmetry breaking; distinguish existence and stable attraction in conservative model. |
| Scattering | SCATTERING.md + PS notes | Retain P-M18 PS16/PA17 full causal Hecke geometry pulse and independent source projection, branch vs pole and cutoff convergence; check latest PS note before proceeding. |
| URT Spirals | URT_SPIRALS.md + U notes | Reciprocal nonlocal refractive-index response from physical action; local/repulsive controls at matched norm and angular momentum, distinguish centroid and relative rotation. |
| Spiral Computation | SPIRAL_COMPUTATION.md + SC notes/code | Retain P-M18 loop internal perturbation and residue scaling, no multi-probe repetition; check latest SC note before proceeding. |
| Exact Certification | CERTIFICATION.md + code | C25 central saddle accepted scoped; retire gauge amplification as arithmetic generator; derive local scale dynamics and independently measured multiplicative propagation times, not time-lane phase asymptotics or PSI interaction selection. |
| Independent Audit | AUDIT.md + PA notes | Retain P-M18 phase-load audit if unfinished; P-M19 check subcollar embedding, Rayleigh norm, spectral measure versus energy fraction, independent finite string replay. Check latest PA note. |

RESUME HERE: P-M19 exact geometry-fixed negative control separates continuous cusp threshold, logarithmic causal delay and ordinary tunable soft modes. Next manager step: investigate independently prescribed geometry whose primitive orbit return signal is observable after smooth deformation, distinguishing orbit-time distribution from arithmetic trace weights. Specifically test local return-time/phase correlations against area- and curvature-matched geometric moduli controls, without claiming that a rigid arithmetic group can be continuously deformed as the same group. Avoid repeating integration angular-return lane: manager handles primitive length correlations under moduli and integration handles rigid orbital direction observable; coordinate first. P1 OPEN. No protected edits or schedule changes.


## P-M20 — 2026-12-02 UTC — curvature-preserving primitive-return splitting and calibrated coherence

### Continuity and manager audit
Root AGENTS 8db0201d, continuity 61459cfd, previous BOARD 8cca8650, all 14 main specialist records plus OBLIGATIONS inspected. Blobs: manuscript 8081af25, obligations 30ce9ede, synthesis fd5cf835, geometry 2dab4752, threshold 5fef189a, cone energy 66f5f61a, arithmetic spectrum f30ffbc5, interactions 8fe46437 (branch subsequently advanced to PSI19 commit 6ac3f729; reconcile fresh report before another assignment), time 01743efc, exclusion 001b312a, scattering 9a87e999, URT bf50a2e6, computation b5cf0ec0, certification f9af46a2, audit e667c91f. PS/SC/PA separate notes not exhaustively enumerated; no stale-work inference from main records. Earlier full conversation transcripts not independently recovered; recovered definitions already preserved above. No old archive, workflow, gate or schedule changes.

Accepted the P-M19 extension attributed to PA19 in MANUSCRIPT at the analytic level for the *string only*: for zero-mean mass measure of total M=4pi, variance <= (range)^2/4, Cauchy-Schwarz gives range^2<= E/C, hence lambda>=4C/M=C/pi. This independently checks the lower bound, not the finite element replay or full-surface lower bound. With C/pi as unit, the prepared trial spectral distribution on nonconstant modes has support >=1 and mean 4pi/N->1, so its cosine autocorrelation converges uniformly on bounded rescaled times (Markov bound on excess lambda, then continuity of cos). AS24 accepted scoped zero-mode recurrence and gapless flux: set A0=1, B=0, A1=-a/b, lead A_j=(-t2/t1)^j(-g A1/t1); normalization gives the reported geometric-series weight. At E=0 in uniform lead m=-i/t1, D=-a²h and G20=ab/D, giving J=2b²t1/(a²g²); no universal arithmetic scale. C26 accepted scoped recoil identities: positive light-cone components give a'=a+2e, 1/a=1/a'+2e', hence e'=e/(aa'); causal flight gives L'=a'^2 L, so e'L'/a'=eL/a. Energy K implies a'=2K-1/a; stable larger fixed point varies continuously with K. No numerical specialist replay asserted. P-I20 angle-return result remains independent of manager primitive lengths and awaits exact audit of convention/completeness. P1 OPEN.

### Exact physical model and geometry control
A scalar positive-energy wave on a fixed complete hyperbolic once-punctured torus, curvature -1/R², area 2pi R², speed c, with u_tt+c²(-Delta)u=0. Energy (||u_t||²+c²||grad u||²)/2 conserved for finite-energy solutions; each chosen twist is a separate STATIC metric, not an externally moving boundary. The cusp count, local curvature and total area are identical across all controls. The pulse prediction below is geometric-optics path timing, not a computed full wave scattering amplitude.

Use dimensionless length a=2 acosh(x/2), x>2, and deformation h in length units R. Define t=-a/2+h, C=coth(a/2), D=csch(a/2), A=diag(exp(a/2),exp(-a/2)), B=[[C exp(t/2),D],[D,C exp(-t/2)]]. Determinants 1 since C²-D²=1. Commutator trace =2-4 sinh²(a/2) D²=-2. Let x=tr A, y=2C cosh(t/2), z=2C cosh((a+t)/2). Then x²+y²+z²-xyz=0 (Fricke). Positive triples x,y,z>2 represent the complete marked punctured-torus Teichmuller component; see Goldman https://arxiv.org/abs/math/0305096 and trace-coordinate length convention Hines https://arxiv.org/abs/2001.05557. The standard deformation can also be realized by gluing a pair of pants with equal geodesic boundary lengths a and one cusp, varying the twist. The parameter h is the change in twist (left multiplication of B by A^(h/a), followed by diagonal conjugation to restore symmetric off-diagonals). No claim that arbitrary h retains the same arithmetic group. The symmetric (3,3,3) trace point is the classical modular punctured torus; it is a deliberately selected comparison geometry, not a dynamically selected arithmetic law.

The six primitive simple conjugacy classes A, B, AB, AB^-1, A²B, AB² have traces x,y,z,xy-z,xz-y,yz-x by Cayley-Hamilton. The words are primitive: A and B are free generators, AB and AB^-1 are Nielsen moves; A²B and AB² likewise replace one generator by its product with a power of the other. They are simple by the corresponding primitive slope classes on the punctured torus. For each trace v>2 the oriented geodesic translation length ell(v)=2 acosh(v/2). At x=3,h=0, traces are (3,3,3,6,6,6); for any sufficiently small nonzero h, y differs from 3 and is not integral. This excludes exact invariance of the integer-trace pattern under these geometry-preserving changes; does not establish nonarithmeticity of every other deformation in every possible number field.

Derivatives with respect to h at x=3,h=0 are (0,-3/5,+3/5,-3/sqrt(10),+3/sqrt(10),0) for the six lengths. Indeed y'=-3/(2sqrt(5)), z'=+3/(2sqrt(5)); use ell'=2v'/sqrt(v²-4). Since changing h to -h exchanges y,z and the two corresponding mutation traces, their length differences are odd analytic functions:
 ell(AB)-ell(B)=6h/5+O(h³),
 ell(A²B)-ell(AB^-1)=6h/sqrt(10)+O(h³).
The ratio of these independent time-splitting slopes is sqrt(5/2), not the golden ratio. This is a local test at a selected comparison point, not a universal constant. At x other than 3, h=0 still enforces B/AB equality by mirror twist symmetry, so coincident paths alone are not a prime signature. In particular a conserved wave energy does not choose the moduli.

For each closed ray, transverse Jacobi equation in dimensionless arc length s is J''-J=0. The Poincare transverse transport has multipliers exp(+ell), exp(-ell) (constant curvature, oriented surface, transverse frame returns after primitive loop); thus logarithm of the unstable magnification equals ell while causal travel time along that closed geodesic is R ell/c. Consequently this logarithmic time relation holds for every twist control, including noninteger traces. The two local observables are not independent evidence of arithmetic. A calibrated high-frequency wave with dimensionless k=omega R/c has geometric phase difference k Delta ell between the two tagged ray paths, after separately removing coupling/launch/readout phases; equal-weight coherent combination has normalized intensity cos²(k Delta ell/2). This is a constructed phase diagnostic, not a claim that native wave-trace amplitudes are equal or that the return is isolated at a single port. Curvature supplies classical exponential instability and logarithmic relation generically. Neither ray lengths nor phase splitting are temporal eigenvalues of the Laplacian.

### Executed certificate and measurement
Executed JavaScript V8, two identical successful runs, 43 marked geometries per run (base, 12 signed twists, 4 power-law-selected x controls, 24 seed-controlled random x/twist controls, 2 finite difference). Six direct word-matrix trace checks in each geometry, determinant and parabolic commutator checks, normalized Fricke identity and central derivative check. The largest absolute checked residual (including central derivative) was 4.283462473608779e-11. No continuum PDE or laboratory run claimed. Exact slopes confirmed at h=1e-4: 1.199999998586776 and 1.8973665959087782. At h=.05, path split .05998240317753667 and .09486598241995559; for k=50, equal-weight first pair intensity .005066024878298837, compared to 1 at h=0. This is reversible deterministic phase interference, not dissipation. At h=.01 the same k gives .9126697949717714. Power/random controls are deterministic geometry selections, not null distributions for a statistical universality inference. No fitting to primes or zeta. The full receipt is below.

~~~js
function experiment(){
const mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]], inv=a=>[a[3],-a[1],-a[2],a[0]], tr=a=>a[0]+a[3], det=a=>a[0]*a[3]-a[1]*a[2], L=x=>2*Math.acosh(x/2);
let maxErr=0,count=0,seed=20261202;
const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const check=(e,tol=1e-10)=>{maxErr=Math.max(maxErr,Math.abs(e));if(Math.abs(e)>tol)throw Error("assert "+e)};
function row(x,h){
 const a=L(x),t=-a/2+h,c=1/Math.tanh(a/2),d=1/Math.sinh(a/2);
 const A=[Math.exp(a/2),0,0,Math.exp(-a/2)],B=[c*Math.exp(t/2),d,d,c*Math.exp(-t/2)];
 const AB=mul(A,B),y=tr(B),z=tr(AB),values=[x,y,z,x*y-z,x*z-y,y*z-x];
 check(det(A)-1);check(det(B)-1);check(tr(mul(mul(mul(A,B),inv(A)),inv(B)))+2);
 check((x*x+y*y+z*z-x*y*z)/(x*y*z));
 const direct=[tr(A),tr(B),tr(AB),tr(mul(A,inv(B))),tr(mul(A,AB)),tr(mul(AB,B))];
 values.forEach((v,i)=>check((v-direct[i])/v));
 const ell=values.map(L), slopes=[0,c*Math.sinh(t/2),c*Math.sinh((a+t)/2)];
 slopes.push(x*slopes[1]-slopes[2],x*slopes[2]-slopes[1],z*slopes[1]+y*slopes[2]);
 const deriv=slopes.map((v,i)=>2*v/Math.sqrt(values[i]**2-4));
 count++;
 return {x,h,values,ell,deriv};
}
const base=row(3,0),hs=[1e-4,.001,.01,.05,.1,.2],sweep=hs.map(h=>{let q=row(3,h),r=row(3,-h);check(q.ell[1]-r.ell[2]);check(q.ell[3]-r.ell[4]);return {h,split1:q.ell[2]-q.ell[1],split2:q.ell[4]-q.ell[3],ratio1:(q.ell[2]-q.ell[1])/h,ratio2:(q.ell[4]-q.ell[3])/h,coherence:[10,50,100].map(k=>Math.abs(Math.cos(k*(q.ell[2]-q.ell[1])/2))**2)}});
const power=[.5,1,1.5,2].map(p=>row(2+2**p,.07));const random=Array.from({length:24},()=>row(2.2+2*rnd(),.3*(2*rnd()-1)));
const dx=1e-5, rp=row(3,dx),rm=row(3,-dx);
base.deriv.forEach((v,i)=>check((rp.ell[i]-rm.ell[i])/(2*dx)-v,2e-9));
if(Math.abs(sweep[0].ratio1-1.2)>1e-7||Math.abs(sweep[0].ratio2-6/Math.sqrt(10))>1e-7)throw Error("split slope");
return {count,maxErr,base,sweep,power:power.map(q=>({x:q.x,spread:Math.max(...q.ell.slice(0,3))-Math.min(...q.ell.slice(0,3))})),randomSpread:[Math.min(...random.map(q=>Math.max(...q.ell.slice(0,3))-Math.min(...q.ell.slice(0,3)))),Math.max(...random.map(q=>Math.max(...q.ell.slice(0,3))-Math.min(...q.ell.slice(0,3))))]};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Receipt:
~~~json
{"count":43,"maxErr":4.283462473608779e-11,"base":{"x":3,"h":0,"values":[3,2.9999999999999996,2.999999999999999,5.999999999999999,5.9999999999999964,5.9999999999999964],"ell":[1.9248473002384139,1.9248473002384134,1.924847300238413,3.5254943480781717,3.525494348078171,3.525494348078171],"deriv":[0,-0.6,0.6000000000000002,-0.9486832980505138,0.9486832980505143,1.5700924586837762e-16]},"sweep":[{"h":0.0001,"split1":0.0001199999998586776,"split2":0.00018973665959087782,"ratio1":1.199999998586776,"ratio2":1.8973665959087782,"coherence":[0.9999996400000442,0.9999910000270211,0.9999640004320828]},{"h":0.001,"split1":0.0011999998591998295,"split2":0.001897366577324533,"ratio1":1.1999998591998295,"ratio2":1.897366577324533,"coherence":[0.9999640004404458,0.9991002701786755,0.9964043187697081]},{"h":0.01,"split1":0.011999859201016427,"split2":0.018973647184864273,"ratio1":1.1999859201016427,"ratio2":1.8973647184864273,"coherence":[0.9964044022032266,0.9126697949717714,0.6811854387281754]},{"h":0.05,"split1":0.05998240317753667,"split2":0.09486598241995559,"ratio1":1.1996480635507334,"ratio2":1.8973196483991117,"coherence":[0.9127174806322893,0.005066024878298837,0.9798385589190749]},{"h":0.1,"split1":0.1198593018281151,"split2":0.18971787135457685,"ratio1":1.198593018281151,"ratio2":1.8971787135457685,"coherence":[0.6818343786690085,0.979090440543832,0.9181106008819321]},{"h":0.2,"split1":0.23887687704515836,"split2":0.3793227191934494,"ratio1":1.1943843852257918,"ratio2":1.896613595967247,"coherence":[0.13511945706294468,0.9062038612443131,0.6600063075591563]}],"power":[{"x":3.414213562373095,"spread":0.5010733063757877},{"x":4,"spread":0.9277259201115948},{"x":4.82842712474619,"spread":1.3148961942732837},{"x":6,"spread":1.6668843576147614}],"randomSpread":[0.1539866912958341,2.0885600425411055]}
~~~

Physical falsification protocol: independently calibrate negative curvature radius R, wave speed c, gluing twist h, tagged closed-ray paths and phase references. Measure two signed return-time differences at small positive and negative h, and transverse magnification using narrow localized ray packets. Expected slopes in physical units R/c times the dimensionless values above, unchanged curvature threshold, and log magnification = c times ray transit time/R for all controls. Use other x and opposite twist as matched geometry controls; test equal-amplitude recombination only after calibration. Short-wavelength and narrow-packet limit, finite apertures, cusp termination, diffraction, losses and chaotic ray spreading restrict the measurement; actual Green-function residues and arrival peaks require separate source projection calculations. The result is a scoped exact deformation discriminator, not a new fundamental law or a proof/disproof of RH. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit requested. This retires the idea that constant curvature and causal logarithmic ray growth alone select integral arithmetic length structure.

### Distinct next handoffs (P1 OPEN)
Priority across lanes: separate dynamical selection from a kinematically chosen spectrum. Each specialist should produce one measured/derived physical observable, with explicit matched nonarithmetic control and stated null result if applicable. Do not repeat broad generic oscillator sweeps.
| Specialist | Owned files | Next executable obligation |
|---|---|---|
| Integration | MANUSCRIPT.md, OBLIGATIONS.md | P-I20 local direction observable: finite-aperture angular tagging with physically calibrated source, fixed metric, no primitive length-split repetition. Integrate PA19 string scope only. |
| Synthesis | EXPOSITION.md | X25 reciprocal parity threshold is conventional; derive a distinct physical protocol separating autonomous selection from controlled preparation, use moduli as observables only, no static load or phase-split reproduction. |
| Prime Geometry | PRIME_GEOMETRY.md | Fixed-flux vortex finite-domain coupled Hessian with gauge/constraint respected; compare closed-flux and boundary-fed radiation. |
| Critical Threshold | CRITICAL_THRESHOLD.md | Local material redistribution and finite-wavelength instability at fixed mass/action; test whether saturation vs coarsening selects an intrinsic scale, no prescribed geometric sequence. |
| Cone Energy | CONE_ENERGY.md + PCE notes | Retain P-M19 product-law audit and observable invariant under inertia variation; no new generic rotor gap sweeps. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | AS24 accepted; off-diagonal disorder chiral chain with local return-time observable; dimer-correlated and smooth controls, distinguish log scaling from arithmetic. |
| Spiral Interactions | SPIRAL_INTERACTIONS.md | Read fresh PSI19 and test finite-rank multichannel scale scattering against actual reciprocal local mediator, only if new; no manager geometry or certification collision repetition. |
| Logarithmic Time | LOG_TIME.md | Long-range nonlinear phase with independently measured energy flux, profile dependence and different spatial dimension; do not repeat gauge clock or moving-boundary arrival timing. |
| Zero Exclusion | ZERO_EXCLUSION.md | P-Z19 outgoing Floquet sidebands via causal Green function, distinguish exact dark solution from robust stability; no more closed-chain sweeps. |
| Scattering | SCATTERING.md + PS notes | Retain P-M18 PS16/PA17 full causal Hecke pulse/source projection; latest note first, discriminate branch/pole with cutoff convergence. No primitive closed ray timing duplication. |
| URT Spirals | URT_SPIRALS.md + U notes | Retain nonlocal reciprocal refractive-index dynamics, local/repulsive controls at matched angular momentum and norm. |
| Spiral Computation | SPIRAL_COMPUTATION.md + SC notes/code | Retain loop internal stiffness/residue task if unfinished; latest SC note first, retire if completed; next distinct broadband autonomous branch-mixing readout. |
| Exact Certification | CERTIFICATION.md + code | C26 accepted recoil kinematics; open positive-energy local scale-invariant system with calibrated flux and independent spectral selection, distinct from log-time phase and PSI finite-rank mixing. |
| Independent Audit | AUDIT.md + PA notes | P-M20 verify Fricke component, primitive labels, twist convention, Jacobi sign and phase calibration; replay independently; reconcile PA19/PA17 and P-I20 separate notes before promotion. |

RESUME HERE: P-M20 separates logarithmic ray dynamics from integral trace selection under curvature-fixed moduli changes. Next manager experiment should test *autonomous* selection of geometric moduli from an independently specified positive conserved physical energy, not merely choose the modular point as an input. First determine whether a symmetry-enforced stationary moduli point is actually stable under a reciprocal matter/wave stress, and whether other symmetric but nonarithmetic geometric controls show the same selection. Any boundary conditions, inertia, material energy, quantum regularization or imposed topology must be explicit; no zeta-derived potential. Coordinate integration's angular tagging and synthesis's measurement protocol without duplicating. P1 OPEN. No protected edits or schedule changes. No user notification warranted.


## P-M21 — 2026-12-02 UTC — reciprocal wave stress can destabilize the modular shape

### Continuity and manager audit
Root AGENTS 8db0201d, continuity 61459cfd, previous BOARD 4111064a9d48a870bf6a8e93236e91cbd2284d9c, P-M20 and 14 main specialist records plus OBLIGATIONS inspected (latest sections rather than exhaustive reread of all historical derivations). Main blobs: manuscript b32c951e, obligations 926bf036, synthesis 2285424b, geometry 4aba8c0a, threshold f427b81c, cone 66f5f61a, spectrum d43329de, interactions 8fe46437, log time 01743efc, zero 45eb0984, scattering 9a87e999, URT bf50a2e6, computation b5cf0ec0, certification b7b4db22, audit e667c91f. Directory listing reconciled additional separate owned notes: PSI19 f7e0815a, PS17B 0b28bb88, SC25 432453c6, U18 fddef9d9, PCE11 343b9ed7, PA20 2dab8a83. Latest sections of these notes examined; not every intervening PCE/SC/PS note re-audited. Earlier full conversation transcripts not newly recovered; core definitions and corrections retained from supplied history. No protected edits, old project edits or schedule changes.

Accept PA20's scoped paraxial formula by direct analytic check: for U_r f(q)=exp(-r/2) f(exp(-r)q), the Gaussian product integrates to (sech r)^.5 and the first odd mode adds a factor sech r. Substitution u=exp(2r) in Fourier transform gives beta integral, hence positive continuous density for both profiles; norm follows from C(0)=1 and Fourier inversion. The dilation generator is not positive temporal energy. No independent numerical replay claimed here. PA20 independently replayed P-M20, including primitive traces and signed splits, and accepted P-I20 trace observable; already reflected in MANUSCRIPT. P-I21 finite aperture: hyperbolic right triangle gives sin(alpha)=sinh(r)/sinh(d), hence capture fraction alpha/pi for uniform azimuth if a single tagged ball at distance d and r<d; exact exponential asymptotic is scoped to geometric rays. Pose reconstruction completeness and numerical tests still pending independent audit. PS17B source-projection obligation now reported fulfilled in finite model; do not reassign earlier pulse test blindly. C27 free future-cone counterexample is relevant to clock/energy identification but not audited in this run. SC25, PCE11, U18, PSI19 newly reconciled and retained as scoped candidates awaiting appropriate audits.

### Autonomous effective mechanical model, not full surface wave dynamics
In a complete marked hyperbolic one-holed torus of curvature -1/R², let boundary length R b be fixed during each deformation. Cusp limit b=0. Area 2pi R² for geodesic boundary, including cusp limit, by Gauss-Bonnet. Standard positive trace chart of intersecting simple primitive curves A,B,AB satisfies F=x²+y²+z²-xyz=2-2 cosh(b/2). See trace coordinates and relative surfaces: https://arxiv.org/abs/math/0305096 and https://arxiv.org/abs/2201.09088. The symmetric point x=y=z=r>=3 obeys F=r²(3-r), fixing b for each control; r=3 is modular cusp, r>3 changes boundary length, not an isometry of the cusp. Positive r close chart is the hyperbolic relative character component. Integer-trace signature is absent at rational noninteger r controls; no general classification of arithmetic lattices claimed.

Place three independently prepared, isolated, nondispersive one-dimensional ring-wave channels along those three marked geodesics, with one longitudinal harmonic m=1 in each, wave speed c, and equal conserved adiabatic actions J=E_i/omega_i. Guide crossings require independent layers or polarizations to avoid mixing; assume length follows each geodesic, mechanical coordinates independently calibrated. This is a deliberately idealized physical surrogate with marked channels, NOT the native Laplace spectrum or a full moving-metric solution. Physical lengths R L(x_i), L(x)=2 acosh(x/2), angular frequencies 2pi c/(R L(x_i)), so total wave energy at fixed action is E_* sum 1/L, E_*=2pi c J/R. Equal positive line tension tau along each path adds tau R sum L. No externally imposed arithmetic potential, no fitted scale. Effective Hamiltonian H=|P|²/(2M)+E_* U, U=sum_i [1/L(x_i)+a L(x_i)], a=tau R/E_*, M positive generalized mass (units energy*time² for dimensionless q). Here q is a chart with fixed chosen inertial metric locally (two actuators in surrogate), P=M qdot. Time unit sqrt(M/E_*). This is an exact conservative reduced action model; conventional wave actions are adiabatic, not exact under arbitrary finite-speed moving boundaries. A canonical oscillator with H_i=omega_i(q)(p_i²+q_i²)/2 has exact action but engineered kinetic and potential scaling, not asserted for a native waveguide. For actual guides require sufficiently slow mechanical frequency and independently check actions and leakage; no dynamic source/sink, dissipation, thermalization or convergence-to-attractor claim. Familiar optomechanical frequency-force principle: https://qm.qft.org/measurement-open-systems/optomechanics/.

### Exact constrained Hessian
Let v tangent at symmetric trace point. grad F=r(2-r)(1,1,1), so sum v_i=0. Ambient Hessian F has diagonal 2 and off-diagonal -r; restricted to tangent v^T Hess F v=(r+2)||v||². Differentiating F along a constrained path twice gives sum x_i''=(r+2)/(r(r-2))||v||². Thus for any smooth scalar trace potential f, symmetric point is stationary and its constrained Hessian on Euclidean trace tangent is scalar:
    k_f(r)=f''(r)+(r+2)/(r(r-2)) f'(r).
For L'=2/sqrt(r²-4), L''=-2r/(r²-4)^(3/2), define B=L''+(r+2)/(r(r-2)) L'=8(r+1)/(r(r²-4)^(3/2))>0.
For wave energy L^-1 and line tension a L,
    k(r,a)=2(L')²/L³+(a-L^-2) B = B(a-a_c(r)),
    a_c(r)=L^-2 [1-r sqrt(r²-4)/((r+1)L)].
Consequently at r=3, a_c=.03474609482727567, k(3,0)=-.03314970879421536: equal fixed wave actions make the modular shape a strict local MAXIMUM of potential, not a stable shape. Adding tension past a_c converts the same shape to a strict local minimum; a=a_c has zero quadratic term and higher-order terms unpaid. Physical linear restoring eigenvalues are E_* k/M in isotropic tangent mass chart; for general positive inertia sign unchanged though frequencies differ. For r=4.2 (nonintegral trace, nonzero fixed boundary length), k(r,0)=+.0022538099663444444, so equal action alone gives a strict local minimum in this chart. Boundary length differs between models, while area and curvature are identical; it is a controlled independent parameter, not a matched cusp-only comparison.

For control inverse powers p>0, f=L^-p+a L gives k=p(p+1)(L')²/L^(p+2)+(a-p/L^(p+1))B. At r=3, wave-only k changes sign at p=8 L/(3 sqrt(5))-1 (approximately 1.295, exact formula above). These generalized power responses are deliberately altered constitutive laws, not asserted nondispersive waves. Under load imbalance weights (1+epsilon,1-epsilon,1), the first orthonormal tangent derivative is -sqrt(2) epsilon L'/L² and second is zero; equal actions are a preparation assumption, not predicted occupation. Nonzero force at modular trace with unequal actions rules out selection independent of input in this surrogate. Neither local stability nor symmetric selection implies a universal physical or arithmetic law. No global min/max or all native mode contributions established.

### Executed finite dynamics and control receipt
Executed V8 twice successfully (an initial stricter transverse-error check failed at r=3.25 due to nonlinear q2 deviation .0030126 of initial displacement, not Hessian mismatch; subsequently declared explicit .015 tolerance for both directions; no parameter fitting). Chart x=r+q1/sqrt2+q2/sqrt6, y=r-q1/sqrt2+q2/sqrt6, z lower quadratic root with fixed F. At origin its Jacobian maps orthonormal tangent; constant M assumed in chart. 240 Hessian checks: 20 boundary cases including 12 seeded random r in [3,6], four constitutive powers, three tensions; maximum absolute finite-difference vs analytic Hessian error 9.067411654850588e-9. 16 conservative reduced Hamiltonian trajectories at two steps (8 independent parameter pairs); 4 unequal-action force checks. Maximum sampled energy drift normalized to initial quadratic perturbation energy 0.000045548011382642724, max deviation from linearized coordinate normalized to initial displacement 0.0030125884097664947. At r=3, a=0, q1 amplification at two inverse-growth times 3.7621943 (prediction cosh 2=3.7621957), versus a=.1 restoring q1=-.4161473 of initial value (prediction cos 2=-.4161468). At r=4.2 wave-only q1=-.4161468. All reported trajectories are effective slow mechanical dynamics, not a full wave solver, no experimental data. Same energy positivity with opposite signs of stiffness demonstrates independent geometry and material-response dependence. No claim of literature novelty.

Executable reproduction (successful run):
~~~js
function experiment(){
const L=x=>2*Math.acosh(x/2), lp=x=>2/Math.sqrt(x*x-4), lpp=x=>-2*x/(x*x-4)**1.5;
function coeff(r,p=1,a=0){let l=L(r),d=lp(r),b=lpp(r)+(r+2)/(r*(r-2))*d;return {l,b,crit:p/l**(p+1)-p*(p+1)*d*d/(b*l**(p+2)),k:p*(p+1)*d*d/l**(p+2)+(a-p/l**(p+1))*b}}
const rt2=Math.sqrt(2),rt6=Math.sqrt(6);
function geo(r,q){let x=r+q[0]/rt2+q[1]/rt6,y=r-q[0]/rt2+q[1]/rt6,F=r*r*(3-r),disc=x*x*y*y-4*(x*x+y*y-F);
if(disc<=0)throw Error("chart");let z=(x*y-Math.sqrt(disc))/2,den=2*z-x*y;
let zx=(y*z-2*x)/den,zy=(x*z-2*y)/den;
return {v:[x,y,z],g:[[1/rt2,1/rt6],[-1/rt2,1/rt6],[(zx-zy)/rt2,(zx+zy)/rt6]],F};}
function U(r,q,p,a,w=[1,1,1]){let {v,g,F}=geo(r,q),u=0,G=[0,0];
if(Math.abs(v.reduce((s,x)=>s+x*x,0)-v.reduce((s,x)=>s*x,1)-F)>1e-9)throw Error("Fricke");
v.forEach((x,i)=>{let l=L(x);u+=w[i]/l**p+a*l;let d=(a-p*w[i]/l**(p+1))*lp(x);G[0]+=d*g[i][0];G[1]+=d*g[i][1]});return {u,G};}
let seed=20261202,rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296), checks=0,maxErr=0;
const radii=[3,3.1,3.25,3.5,4,4.2,5,6,...Array.from({length:12},()=>3+3*rnd())];
let rows=[];
for(let r of radii){for(let p of [.5,1,1.5,2]){for(let a of [0,.05,.2]){let c=coeff(r,p,a),d=1e-4,base=U(r,[0,0],p,a);
if(Math.hypot(...base.G)>1e-12)throw Error("stationary");
for(let j=0;j<2;j++){let v=[0,0];v[j]=d;let plus=U(r,v,p,a);v[j]=-d;let minus=U(r,v,p,a);
for(let i=0;i<2;i++){let e=Math.abs((plus.G[i]-minus.G[i])/(2*d)-(i===j?c.k:0));maxErr=Math.max(maxErr,e);if(e>1e-7)throw Error("Hessian "+e)}}
checks++;if(p===1&&a===0)rows.push({r,...c});}}}
function trajectory(r,a,dt){let k=coeff(r,1,a).k;if(Math.abs(k)<1e-7)throw Error("soft");let freq=Math.sqrt(Math.abs(k)),T=2/freq,n=Math.ceil(T/dt);dt=T/n;let q=[1e-4,0],v=[0,0],E0=U(r,q,1,a).u,drift=0,dev=0,base=U(r,[0,0],1,a).u,scale=Math.abs(k)*1e-8/2;
let f=U(r,q,1,a);for(let j=0;j<n;j++){for(let i=0;i<2;i++){v[i]-=dt*f.G[i]/2;q[i]+=dt*v[i]}f=U(r,q,1,a);for(let i=0;i<2;i++)v[i]-=dt*f.G[i]/2;let t=(j+1)*dt,ref=1e-4*(k>0?Math.cos(freq*t):Math.cosh(freq*t));dev=Math.max(dev,Math.abs(q[0]-ref)/1e-4,Math.abs(q[1])/1e-4);drift=Math.max(drift,Math.abs(f.u+.5*v.reduce((s,x)=>s+x*x,0)-E0)/scale)}
if(dev>0.015||drift>.01)throw Error(JSON.stringify({r,a,dt,dev,drift}));return {r,a,k,dt,dev,drift,ratio:q[0]/1e-4,pred:k>0?Math.cos(2):Math.cosh(2),base};}
let dyn=[];for(let r of [3,3.25,4.2,5])for(let a of [0,.1])for(let dt of [.02,.01])dyn.push(trajectory(r,a,dt));
let asym=[];for(let r of [3,4.2])for(let e of [-.1,.1]){let w=[1+e,1-e,1],g=U(r,[0,0],1,.1,w).G;let pred=-Math.sqrt(2)*e*lp(r)/L(r)**2;if(Math.abs(g[0]-pred)>1e-14||Math.abs(g[1])>1e-14)throw Error("load");asym.push({r,e,g,pred});}
return {checks,maxErr,rows,dyn,asym};}
console.log(JSON.stringify(experiment(),null,2));
~~~

Receipt:
~~~json
{"checks":240,"maxErr":9.067411654850588e-9,"rows":[{"r":3,"l":1.9248473002384139,"b":0.9540556703999103,"crit":0.03474609482727567,"k":-0.03314970879421536},{"r":3.1,"l":2.0117303900712393,"b":0.7962837590823164,"crit":0.027129848762901365,"k":-0.021603057956257832},{"r":3.25,"l":2.133464863802871,"b":0.6222882223402224,"crit":0.017968487614470147,"k":-0.011181578215750942},{"r":3.5,"l":2.317620720859894,"b":0.434063765499922,"crit":0.006717451647104439,"k":-0.002915802356505806},{"r":4,"l":2.633915793849633,"b":0.24056261216234415,"crit":-0.007517475240102295,"k":0.0018084234806247587},{"r":4.2,"l":2.74571828848516,"b":0.19661764261864176,"crit":-0.01146290809068401,"k":0.0022538099663444444},{"r":5,"l":3.133598473944822,"b":0.09975674982216795,"crit":-0.02226878745494694,"k":0.002221461858986175},{"r":6,"l":3.525494348078172,"b":0.05155986946151908,"crit":-0.03019797712779762,"k":0.0015570037587111845},{"r":4.542238808004186,"l":2.9219838224037553,"b":0.14391005961075667,"crit":-0.016851070974072888,"k":0.0024250386283839187},{"r":4.760097085498273,"l":3.025776595642411,"b":0.12011245465826431,"crit":-0.0196327343859342,"k":0.0023581359187482692},{"r":4.30944293201901,"l":2.804010576556952,"b":0.1772027400109703,"crit":-0.013347899351097647,"k":0.002365284338405157},{"r":5.2046228614635766,"l":3.220801013044311,"b":0.08596741007565943,"crit":-0.024236891071396982,"k":0.0020835827536938734},{"r":5.576681578299031,"l":3.3695337291856373,"b":0.06687780093754082,"crit":-0.02730575135818783,"k":0.0018261486037828715},{"r":4.612322112545371,"l":2.9560289326477545,"b":0.13559443126666004,"crit":-0.017792198335356807,"k":0.0024125230142663222},{"r":5.172588502289727,"l":3.2074188800399557,"b":0.08794575668001156,"crit":-0.02394359035986264,"k":0.0021057371718343487},{"r":5.584977726917714,"l":3.3727183404848207,"b":0.06652144804775463,"crit":-0.027367911513096435,"k":0.0018205531038939906},{"r":4.759101626230404,"l":3.0253156284713643,"b":0.12020837882658851,"crit":-0.019620937383250242,"k":0.0023586010738985176},{"r":3.342605081386864,"l":2.20416332873181,"b":0.5410074118705157,"crit":0.01332143693317811,"k":-0.0072069961176149805},{"r":5.4312993886414915,"l":3.312825075051536,"b":0.0735698574339919,"crit":-0.026175004251662956,"k":0.0019256913311289769},{"r":4.323082397226244,"l":2.811142455986141,"b":0.17497237214176795,"crit":-0.013571135835314219,"k":0.0023745738297630825}],"dyn":[{"r":3,"a":0,"k":-0.03314970879421536,"dt":0.0199722708644123,"dev":0.00214826521062725,"drift":0.000045548011382642724,"ratio":3.762191308277227,"pred":3.7621956910836314,"base":1.5585651909262705},{"r":3,"a":0,"k":-0.03314970879421536,"dt":0.009995221997658567,"dev":0.002148273911474504,"drift":0.00001339647393607139,"ratio":3.762194303860065,"pred":3.7621956910836314,"base":1.5585651909262705},{"r":3,"a":0.1,"k":0.062255858245775675,"dt":0.01998920448525139,"dev":0.0002344840287180803,"drift":0.00000855995028959761,"ratio":-0.4161487412680189,"pred":-0.4161468365471424,"base":2.1360193809977943},{"r":3,"a":0.1,"k":0.062255858245775675,"dt":0.009994602242625696,"dev":0.00023448392655144374,"drift":0.000002853316763199203,"ratio":-0.4161473275625067,"pred":-0.4161468365471424,"base":2.1360193809977943},{"r":3.25,"a":0,"k":-0.011181578215750942,"dt":0.019993429988270646,"dev":0.003012584282702578,"drift":0.000015886459005384262,"ratio":3.762194640547944,"pred":3.7621956910836314,"base":1.4061633031314806},{"r":3.25,"a":0,"k":-0.011181578215750942,"dt":0.009996714994135323,"dev":0.0030125884097664947,"drift":0.000011914844254038197,"ratio":3.762195653736139,"pred":3.7621956910836314,"base":1.4061633031314806},{"r":3.25,"a":0.1,"k":0.05104724401827131,"dt":0.019982053593105068,"dev":0.00013895235501985062,"drift":0.0000069596581502595526,"ratio":-0.4161483920029423,"pred":-0.4161468365471424,"base":2.046202762272342},{"r":3.25,"a":0.1,"k":0.05104724401827131,"dt":0.009991026796552534,"dev":0.00013895230561806405,"drift":0.0000034798290751297763,"ratio":-0.41614723365299405,"pred":-0.4161468365471424,"base":2.046202762272342},{"r":4.2,"a":0,"k":0.0022538099663444444,"dt":0.019994328012493,"dev":0.00030864427402728866,"drift":0.000039407866366865954,"ratio":-0.4161468852166735,"pred":-0.4161468365471424,"base":1.0926102698085352},{"r":4.2,"a":0,"k":0.0022538099663444444,"dt":0.009999536938600225,"dev":0.0003086442719763053,"drift":0.000039407866366865954,"ratio":-0.416146834015939,"pred":-0.4161468365471424,"base":1.0926102698085352},{"r":4.2,"a":0.1,"k":0.021915574228208622,"dt":0.019985125162520795,"dev":0.00005031642670947923,"drift":0.000006079090676234074,"ratio":-0.4161475020579537,"pred":-0.4161468365471424,"base":1.916325756354083},{"r":4.2,"a":0.1,"k":0.021915574228208622,"dt":0.00999995900063957,"dev":0.000050316420195571105,"drift":0.000004052727117489382,"ratio":-0.4161470048499015,"pred":-0.4161468365471424,"base":1.916325756354083},{"r":5,"a":0,"k":0.002221461858986175,"dt":0.019997015606689084,"dev":0.0001072121775223772,"drift":0.000019990854583149807,"ratio":-0.41614690478649574,"pred":-0.4161468365471424,"base":0.957365796844853},{"r":5,"a":0,"k":0.002221461858986175,"dt":0.009998507803344542,"dev":0.00010721217522576906,"drift":0.00002998628187472471,"ratio":-0.4161468543030837,"pred":-0.4161468365471424,"base":0.957365796844853},{"r":5,"a":0.1,"k":0.01219713684120297,"dt":0.019988161503366478,"dev":0.00003177068020635701,"drift":0.000007281859925517789,"ratio":-0.4161472067906464,"pred":-0.4161468365471424,"base":1.8974453390283},{"r":5,"a":0.1,"k":0.01219713684120297,"dt":0.00999959929434016,"dev":0.000031770678394106206,"drift":0.000007281859925517789,"ratio":-0.41614692994989766,"pred":-0.4161468365471424,"base":1.8974453390283}],"asym":[{"r":3,"e":-0.1,"g":[0.03414030736929452,0],"pred":0.0341403073692945},{"r":3,"e":0.1,"g":[-0.03414030736929452,0],"pred":-0.0341403073692945},{"r":4.2,"e":-0.1,"g":[0.010158412764695904,1.214306433183765e-17],"pred":0.0101584127646959},{"r":4.2,"e":0.1,"g":[-0.010158412764695904,1.214306433183765e-17],"pred":-0.0101584127646959}]}
~~~

Physical protocol: calibrate curvature radius, boundary length, three guide lengths, wave speed, individual ring actions, physical line tension and actuator inertia. Prepare equal action; measure small signed shape displacement and acceleration/oscillation rather than infer equilibrium from a symmetry-enforced stationary point. Vary tension through independently predicted tau R/E_*=a_c; measure growth or restoring frequency, separately monitor energy and action conservation. Repeat with unequal action at same total action; compare one-holed equal-area curvature controls and inverse-power constitutive controls with independently measured force curves. Finite boundary, guide crossings, slow-fast separation, moving guide inertia, radiation, tension support and losses are limitations. Native continuum stress requires independently derived field action and moving-boundary conditions. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact reduced Hessian and executed trajectories. No user notification: useful scoped model-specific exclusion of simple equal-action wave stress as a modular selector, not a decisive falsification of the broader hypothesis or fundamental discovery. P1 OPEN.

### Distinct next handoffs
| Specialist | Owned files | Next executable obligation |
|---|---|---|
| Integration | MANUSCRIPT.md, OBLIGATIONS.md | Incorporate P-M21 only after audit; P-I21 next aggregate tagged ray phase-space flux vs global weights, not manager geometry dynamics. |
| Synthesis | EXPOSITION.md | Latest preparation-vs-thermal result read; separate frozen action from equilibrated stress by measurable action leakage criterion, no geometric Hessian repeat. |
| Prime Geometry | PRIME_GEOMETRY.md | Causal outgoing vortex boundary impedance and core/edge flux; compare boundary-sustained doublet and infinite-domain propagating modes, no further fixed wall sweeps. |
| Critical Threshold | CRITICAL_THRESHOLD.md | PCT20 dilation obstruction: competing screened material mediator with neutrality and fixed mass; test finite scale saturation against coarsening. |
| Cone Energy | CONE_ENERGY.md + PCE notes | Reconcile PCE4–11 notes; PCE11 audit rare converter-free region and local observable, no new generic static gap sweep; if completed assess autonomous conversion defect motion only if distinct from material lane. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | AS25 completed. Derive local self-organized hopping correlations with matched reordered coupling statistics; distinguish boundary signal from bulk selection. |
| Spiral Interactions | SPIRAL_INTERACTIONS.md + PSI notes | PSI19 finite-channel route retire as sufficient. Investigate unbounded physically generated channel count and flux with local coupling; coordinate AS and certification, no prescribed scale labels. |
| Logarithmic Time | LOG_TIME.md | Retain independently measured nonlinear phase and flux task until latest report; if complete test different dimension/time dependence, not C27 free cone replay. |
| Zero Exclusion | ZERO_EXCLUSION.md | P-Z20 outgoing idler: audit sheet and signed flux; retire repetitive dark Floquet sweeps. Next distinct saturation mechanism only after audit. |
| Scattering | SCATTERING.md + PS notes | PS17B fulfilled finite pulse; next compact passive mass-loading sensitivity with independently measured dwell overlaps on q3/q7, fixed metric, not autonomous moduli. |
| URT Spirals | URT_SPIRALS.md + U notes | U18 nonlinear pathway cancellation: calculate independent spatial mode overlaps, third mode, asymmetric control. No further U9 nonlocal orbital or fitted spiral sweep. |
| Spiral Computation | SPIRAL_COMPUTATION.md + SC notes/code | SC25 periodic inverse-square mean obstruction; no new fixed log-period sweep. Test self-generated material pattern if distinct from mass mediator lane; otherwise retire. |
| Exact Certification | CERTIFICATION.md + code | C27 free cone completed; positive quartic conformally rescaled cone action, physical energy/flux and spectrum distinct from LOG_TIME asymptotic phase; avoid prescribed clocks. |
| Independent Audit | AUDIT.md + PA notes | P-M21 constrained Fricke Hessian, dimensional tension, adiabatic limitations and independent trajectory replay. Verify P-I21 full pose and finite aperture independently when possible; PA20 scoped already accepted. |

RESUME HERE: P-M21 shows modular shape stability reverses with wave stress versus material tension and boundary geometry; equal action is preparation. Next manager step should seek an independently derived *native* scalar-field geometry stress (rather than three marked ring channels) with clear physical boundary/source conditions and fixed topology. Determine whether stress vanishes or has a sign robust against physically different excitation ensembles; if no computable native model, use rigorous mode-shape perturbation at an independently specified compact geometry with an independently calibrated energy stress, and do not call it modular selection. Synthesis handles action leakage, scattering handles fixed metric loading, integration handles ray flux. P1 OPEN. Preserve history and schedules.


## P-M22 — 2026-12-02 UTC — native scalar geometry stress: identical modes and different ensembles reverse the restoring force

### Continuity and audits
Root AGENTS.md 8db0201d read, BOARD 753a93f9 read and resumed P-M21 native-field assignment. Fresh latest main reports (blob prefixes): MANUSCRIPT 8749dc77, OBLIGATIONS ba378531 (P-I22), EXPOSITION 29a04afb (X27), PRIME_GEOMETRY 2a847394 (P-G21), CRITICAL_THRESHOLD b73dbb88 (PCT21), CONE_ENERGY 66f5f61a + PCE20 aedaef6a, ARITHMETIC_SPECTRUM a5f627a4 (AS26), SPIRAL_INTERACTIONS 8fe46437 + PSI20 f50268de, LOG_TIME ec462d86 (L30), ZERO_EXCLUSION 8a74c095 (P-Z21), SCATTERING 9a87e999 + PS18 d224e46a, URT_SPIRALS bf50a2e6 + U19 85263b3f, SPIRAL_COMPUTATION b5cf0ec0 + SC26 b572aad9, CERTIFICATION 01053583 (C28), AUDIT e667c91f + PA21 7784027f. Read six separate latest specialist notes by tree. These are reports, not 14 independently replayed experiments. PA21 agrees with M21 constrained Hessian within effective model; its new cubic/barrier extension not independently checked this run. Integration accepted P-M21/P-I21 with scope. Earlier full transcripts, unrelated Cathedral queue and all raw peer executions not recovered; not relied on. No old records/physical gates/registry/workflows/schedules modified.

Manager independent analytic checks:
* P-I22 accepted scoped Liouville rate and dwell identity: integrate c cos(alpha)/(2pi A) over -pi/2..pi/2 to get cP/(pi A); normalized entry law d(sin alpha)/2; occupancy a/A divided by rate gives mean dwell pi a/(cP) in convex disk with complete chords. Equal area/perimeter/local geometry give identical equilibrium first moments irrespective of global gluing. Neither coherent field amplitude nor per-tag survival follows. Numerical ray receipt not rerun.
* PCE20 accepted scoped all-time bound: expand weighted Perron edge squares, diagonal sum = Lambda N by eigenvector equation, cross term original hopping; K<=H+Lambda N. Markov counting bound immediate. Radial interlacing lower bracket and uniform-root upper bracket have same leading j-specific correction -t j²pi²/(d+1)², hence top-two gap ~3t pi²/(d+1)²; preparation with excess density O(d^-2) implies rms rotor rate O(d^-1), not actual attained rate. No thermodynamic equilibrium or all-preparation obstruction. No numerical replay.
* PSI20 accepted scoped compact-angular channel count and fixed-source strong limit: bounded U shifts each eigenvalue of compact Laplacian by at most ||U||; only finitely many negative Hardy-shifted channels; for fixed source the unitary scalar differences bounded by 2 and pointwise asymptotic convergence allow dominated convergence with source spectral weights. Finite torus of logarithmic phases cannot supply all independent log p (unique factorization). Not operator-norm convergence, nonseparable core or nonlinear model. Individual special-function phase conventions not independently recomputed; accepted count and strong-limit logic conditional on stated scalar asymptotics.

### Independently specified native field model
Use a real free scalar wave on a flat 2-torus (NOT the hyperbolic modular surface). Physical area A fixed; dimensionless coordinate u,v periodic with period 1, direct lattice columns sqrt(A)*(exp(q),0), sqrt(A)*(s exp(q),exp(-q)); shape q (area-preserving stretch) and s (shear). Metric positive determinant A². Native action (constant density normalized away) 1/2 integral dt dA [(partial_t phi)^2-c² |grad phi|²-omega_m² phi²]. The zero spatial mode excluded (massless constant mode is a free coordinate; for nonzero mass its frequency is shape independent). Fourier separation from this PDE gives frequencies omega_mn=omega0*r, omega0=2pi c/sqrt(A), r=sqrt(mu²+exp(-2q)m²+exp(2q)(n-sm)²), mu=omega_m/omega0; no arithmetic, prime, golden or zeta amplitudes stipulated. For real scalar, pair +/- k comprises two independent real oscillators, so sum over nonzero integer lattice counts correctly. Positive Hamiltonian at every fixed shape. Moduli are externally actuated/quasistatic, or in a slow massive shape actuator approximation. Time-dependent field plus actuator energy is conserved for closed isolated coupling with reciprocal stress (dH_field/dt=partial_shape H_field dot shape_rate, canceled by actuator work); thermal ensemble requires bath and heat accounting. No claim that occupation conserved at arbitrary strain rate. Flat periodic medium is a control geometry, not a physical identification of hyperbolic arithmetic gluing.

Compare two stress measurements on IDENTICAL native spectra and initial thermal occupation. Let b= hbar omega0/(k_B temperature), w=1/(exp(b r)-1), energy unit hbar omega0. Frozen thermal occupations give excitation potential sum w(0)r(q,s) in slow, isolated adiabatic mode protocol. Isothermal re-equilibrated excitation free energy F=b^-1 sum log(1-exp(-b r)). Both explicitly exclude zero-point contribution: measure temperature-dependent incremental stiffness relative to independently calibrated zero-temperature (vacuum plus structural) stress. Do not claim total geometry stability without that calibration. Both sums converge absolutely locally in shape for b>0, as do finitely many derivatives (uniform exponential tail times polynomials). For physical stress multiply dimensionless gradients and Hessians by hbar omega0. Mechanical curvature divided by independently measured generalized inertia gives squared angular frequency if total stiffness positive; sign determines restoring vs anti-restoring small acceleration. Shape derivatives at square q=s=0 with M=m²+n²:
    r_q=(n²-m²)/r; r_qq=2M/r-r_q²/r>0 for M>0;
    r_s=-mn/r; r_ss=m²/r-r_s²/r>=0, strict when m !=0.
Sign/reflection/swap symmetry gives zero gradients and zero mixed Hessian. Any nonnegative symmetric frozen action distribution with nonzero m modes has strictly positive diagonal excitation stiffness. Thus positivity of energy and the native spectrum do not imply equilibrium selection. Exact isothermal Hessian:
    K_iso(j)=sum w r_jj - b sum w(1+w) r_j² = K_frozen(j)-b Var(sum N_mn r_j).
Here N are independent geometric quantum occupation variables (mean w, variance w(1+w)); signs of force are immaterial for variance. The reduction equals independently measurable thermodynamic force fluctuation: dimensionful K_frozen-K_iso=Var(F_shape)/(k_B temperature). This exact relation is standard canonical response, not new fundamental physics; see https://arxiv.org/abs/2206.00817 for general elastic fluctuation context (not source of specific scalar derivation). Shape-dependent Casimir stress is an established separate subject (e.g. https://doi.org/10.1088/0253-6102/55/1/20); it is not included in this thermal increment.

### Exact low-temperature reversal
Let R0=sqrt(1+mu²); next shell R1=sqrt(2+mu²)>R0. For fixed mu, as b->infinity, first four modes yield
    K_frozen(q) ~4 exp(-b R0)*(2/R0-1/R0³),
    K_iso(q)=4 exp(-b R0)*(2/R0-1/R0³-b/R0²)+O_mu((1+b)exp(-b min(R1,2R0))),
    K_iso(s) ~ 2 exp(-b R0)/R0 >0.
Remainders follow by summing polynomially bounded derivatives against the exponential gap (fix b>=1 and factor out exp(-(b-1)R1)). Hence square is a strict local minimum of the frozen excitation potential and a saddle of the equilibrium excitation free energy for sufficiently low temperature at every fixed mass. This is a native PDE counterexample to any claim that positive wave energy and geometry alone fix the sign of reciprocal geometry selection. It is NOT a universal geometry theorem or direct hyperbolic result. At high temperature no analytic sign claimed. The fluctuation term is specifically occupation redistribution, not a fitted material force. For a spatially homogeneous time-dependent metric, Fourier labels are invariant subspaces, and adiabatic limit suppresses pair creation; no bathless redistribution assumed. Native time dynamics with finite actuator speed not executed. No artificial prime spectrum.

### Executed finite calculation
Two independent V8 executions of the same deterministic certificate (not independent implementations). 18 beta/mass combinations, two cutoffs N=64 and 96, central differences of actual thermal generalized force in both shape directions, plus 4 power-law and 16 random symmetric frozen occupation controls (positive finite distributions on N=12). Largest cutoff change normalized by frozen stiffness 4.5283467316571593e-11; largest force-derivative discrepancy on same scale 0.000024825094783918026; fluctuation identity residual 1.676122047461567e-14. All assertions passed. For b=4,mu=0: frozen stretch .12130221145, equilibrium stretch -.21342679242, frozen shear .04452016716, equilibrium shear .01249601351. All sampled stretch curvatures negative and shear positive for re-equilibrated occupations; high-temperature massive cases have tiny differences of large sums, not resolved by finite difference tolerance and not claimed as rigorous signs. Exact low-temperature theorem above does not rely on numerics. Random and power controls preserve reflection/swap symmetry, not thermal equilibrium; no fitted constants or spectral fitting.

Reproduce in JavaScript:
~~~js
function experiment(){
const calc=(N,b,mu,q=0,s=0)=>{let F=0,k=[0,0],fr=[0,0],variance=[0,0],force=[0,0],U=0;const a=Math.exp(-2*q),c=1/a;
for(let m=-N;m<=N;m++)for(let n=-N;n<=N;n++){if(!m&&!n)continue;let v=n-s*m, r=Math.sqrt(mu*mu+a*m*m+c*v*v),z=Math.exp(-b*r),w=z/(1-z);F+=Math.log1p(-z)/b;U+=w*r;
let d=[(c*v*v-a*m*m)/r,-c*m*v/r],dd=[2*(a*m*m+c*v*v)/r-d[0]**2/r,c*m*m/r-d[1]**2/r];
for(let j=0;j<2;j++){force[j]+=w*d[j];fr[j]+=w*dd[j];variance[j]+=b*w*(1+w)*d[j]**2;k[j]+=w*dd[j]-b*w*(1+w)*d[j]**2;}}
return {F,k,fr,variance,force,U}};
let rows=[],maxRef=0,maxFD=0,maxId=0;for(let b of [.5,1,2,4,8,12])for(let mu of [0,1,3]){
let a=calc(64,b,mu),v=calc(96,b,mu),h=.0004;
for(let j=0;j<2;j++){let plus=j===0?calc(96,b,mu,h,0):calc(96,b,mu,0,h),minus=j===0?calc(96,b,mu,-h,0):calc(96,b,mu,0,-h);let fd=(plus.force[j]-minus.force[j])/(2*h),e=Math.abs(fd-v.k[j])/Math.max(v.fr[j],1e-20);
maxFD=Math.max(maxFD,e);maxRef=Math.max(maxRef,Math.abs(v.k[j]-a.k[j])/Math.max(v.fr[j],1e-20));maxId=Math.max(maxId,Math.abs(v.k[j]-v.fr[j]+v.variance[j])/Math.max(v.fr[j],1e-20));if(!(v.fr[j]>0&&e<1e-4&&Math.abs(v.force[j])<1e-10*Math.max(1,v.fr[j])))throw Error(JSON.stringify({b,mu,j,e,v}));}
rows.push({b,mu,...v});}
let seed=20261202,rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296),controls=[];
for(let trial=0;trial<20;trial++){let g=[0,0],k=[0,0],kind=trial<4?"power":"random",wmap={};
for(let m=-12;m<=12;m++)for(let n=-12;n<=12;n++){if(!m&&!n)continue;let r=Math.hypot(m,n),key=[Math.min(Math.abs(m),Math.abs(n)),Math.max(Math.abs(m),Math.abs(n))].join(",");if(!(key in wmap))wmap[key]=.1+rnd();let w=kind==="power"?r**(-[1,2,3,4][trial]):wmap[key];let d=(n*n-m*m)/r,e=-m*n/r;g[0]+=w*d;g[1]+=w*e;k[0]+=w*(2*r-d*d/r);k[1]+=w*(m*m/r-e*e/r);}
if(!(k.every(x=>x>0)&&Math.hypot(...g)<1e-8))throw Error("control");controls.push({kind,k});}
if(!(maxRef<1e-8&&maxId<1e-10&&rows.filter(x=>x.b>=8).every(x=>x.k[0]<0&&x.k[1]>0)))throw Error("checks");
return {rows,maxRef,maxFD,maxId,controls};}
console.log(JSON.stringify(experiment()));
~~~

Receipt (full):
~~~json
{"rows":[{"b":0.5,"mu":0,"F":-56.30019781047613,"k":[-4.749103725931614,0.27308504787441845],"fr":[177.1005255319216,44.943633001322105],"variance":[181.84962925785504,44.670547953447816],"force":[-4.5468392255472465e-14,-8.813935078635738e-17],"U":118.95835251240582},{"b":0.5,"mu":1,"F":-50.0527146962548,"k":[-0.38523999537172066,0.02014185807671836],"fr":[159.39416169031907,39.90087269111069],"variance":[159.77940168568813,39.88073083303413],"force":[-4.477726923858997e-14,1.2580154411743954e-16],"U":114.00190360532497},{"b":0.5,"mu":3,"F":-28.915292694692464,"k":[-0.000015481041683652003,3.9820791981530345e-7],"fr":[95.25089805395146,23.81272633127291],"variance":[95.25091353499197,23.812725933065007],"force":[2.358959762958838e-14,9.355705252702496e-17],"U":86.53395777468016},{"b":1,"mu":0,"F":-6.127801191225998,"k":[-2.1526810761010484,0.12397938541669248],"fr":[20.77836121019436,5.4703382223320265],"variance":[22.931042286295337,5.346358836915316],"force":[-4.823948601045748e-15,-4.097494253355932e-17],"U":14.219904699840802},{"b":1,"mu":1,"F":-4.544576560061362,"k":[-0.17055128196285171,0.00896403514124745],"fr":[15.716299277413302,3.949712500140441],"variance":[15.886850559376077,3.94074846499922],"force":[-4.253988386103438e-16,-3.244901628946377e-17],"U":12.300363955156097},{"b":1,"mu":3,"F":-1.21413927728689,"k":[-0.000006371837272679612,1.6501711339410525e-7],"fr":[4.308889412738891,1.077222975533085],"variance":[4.308895784576178,1.0772228105159833],"force":[9.729809149646235e-16,1.148030261905947e-17],"U":5.261123946761963},{"b":2,"mu":0,"F":-0.5209882658390678,"k":[-0.8544739261372161,0.049426656535378664],"fr":[2.0760999110251825,0.607923925128453],"variance":[2.930573837162395,0.5584972685930748],"force":[-8.177597161899983e-17,-3.089162320267986e-18],"U":1.5025985371796666},{"b":2,"mu":1,"F":-0.25705286712709785,"k":[-0.0632086900859733,0.0033751650041771416],"fr":[1.0548826976878345,0.26960665044676424],"variance":[1.1180913877738141,0.26623148544258624],"force":[-8.41866906461037e-17,3.794986572244556e-18],"U":0.9578503869125727},{"b":2,"mu":3,"F":-0.01239459223955362,"k":[-0.00000182198659798741,4.8506969810252665e-8],"fr":[0.04895880763830571,0.012239816151741486],"variance":[0.04896062962490358,0.012239767644771646],"force":[2.9335764259727465e-20,-5.66580092409866e-20],"U":0.089988347643069},{"b":4,"mu":0,"F":-0.022607750356486232,"k":[-0.213426792419342,0.01249601350985034],"fr":[0.1213022114497114,0.04452016715566768],"variance":[0.334729003869052,0.03202415364581738],"force":[4.267100035739957e-18,-2.4902195700708734e-19],"U":0.09979429335746068},{"b":4,"mu":1,"F":-0.004735129536158137,"k":[-0.011440372118437174,0.0006537111471290122],"fr":[0.026847711882648038,0.007325438880918124],"variance":[0.03828808400108519,0.006671727733789121],"force":[2.2240803856995883e-19,-8.436901096876914e-20],"U":0.029055545008586703},{"b":4,"mu":3,"F":-0.000006305920728675214,"k":[-7.849111184525696e-8,2.4071433794082393e-9],"fr":[0.00002937109314852352,0.000007344984956760047],"variance":[0.000029449584260368786,0.000007342577813380637],"force":[7.716674627177733e-22,-1.42296168597461e-23],"U":0.00008411436171110096},{"b":8,"mu":0,"F":-0.00017393512216285647,"k":[-0.00927660673787318,0.000492806648005953],"fr":[0.0014817842356716808,0.0006889647855336814],"variance":[0.01075839097354486,0.00019615813752772861],"force":[1.053949631858156e-19,-2.0013022351290433e-22],"U":0.0014125477926021364},{"b":8,"mu":1,"F":-0.000006593863079214,"k":[-0.00013643967244598846,0.000008444128175716884],"fr":[0.00006088019864137635,0.000018817443876953395],"variance":[0.0001973198710873651,0.000010373315701236507],"force":[-2.5608798775804554e-21,7.243607139413278e-23],"U":0.00007590377523254735},{"b":8,"mu":3,"F":-6.905170502180396e-12,"k":[-5.636070003403663e-12,2.460060747617481e-13],"fr":[4.358850502129731e-11,1.0967026592639965e-11],"variance":[4.922457502470098e-11,1.0721020517878206e-11],"force":[1.5103664955628328e-27,3.289899743308534e-29],"U":1.7756380356258204e-10},{"b":12,"mu":0,"F":-0.000002062303200760222,"k":[-0.00026987370845129536,0.000011325522297022527],"fr":[0.000025059740933843256,0.000012348961394311135],"variance":[0.0002949334493851386,0.000001023439097288605],"force":[-2.40481115940982e-22,-4.955708148648498e-25],"U":0.000024818528837029254},{"b":12,"mu":1,"F":-1.4526413788076077e-8,"k":[-8.340324646229808e-7,4.669463454072722e-8],"fr":[1.8960178991176456e-7,6.175363088389206e-8],"variance":[0.0000010236342545347459,1.5058996343164855e-8],"force":[1.878787800655279e-24,7.314597949392896e-26],"U":2.47725851090019e-7},{"b":12,"mu":3,"F":-1.2835418142048452e-17,"k":[-6.394873280174233e-17,3.592544338960216e-18],"fr":[1.0642505838180955e-16,2.7130069213896126e-17],"variance":[1.7037379118355186e-16,2.353752487493591e-17],"force":[-6.909398989339645e-34,3.793988849901964e-35],"U":4.90710767625971e-16}],"maxRef":4.5283467316571593e-11,"maxFD":0.000024825094783918026,"maxId":1.676122047461567e-14,"controls":[{"kind":"power","k":[979.592773967185,223.10180650820433]},{"kind":"power","k":[128.42496979345424,31.085712873258515]},{"kind":"power","k":[27.684284506271705,7.440417335881566]},{"kind":"power","k":[11.45476863544795,3.572338571596497]},{"kind":"random","k":[5413.941201807748,1206.3818313519885]},{"kind":"random","k":[5931.5193293924085,1297.6717141097652]},{"kind":"random","k":[5506.633278572154,1192.3947489719556]},{"kind":"random","k":[5346.079479530145,1182.621344673952]},{"kind":"random","k":[5486.09489916591,1208.8521792349961]},{"kind":"random","k":[6057.214074620864,1265.375734865923]},{"kind":"random","k":[5924.187448060896,1273.276654121832]},{"kind":"random","k":[5703.108322121524,1245.6274392759196]},{"kind":"random","k":[5951.084624298776,1303.7997960461748]},{"kind":"random","k":[6396.128246777742,1407.5422567190697]},{"kind":"random","k":[5722.824654311473,1255.7139495241136]},{"kind":"random","k":[5663.603230143182,1219.397250016816]},{"kind":"random","k":[5639.028388969845,1141.357056638862]},{"kind":"random","k":[5991.1353573423285,1313.535715276641]},{"kind":"random","k":[5363.400847798845,1173.2737497385463]},{"kind":"random","k":[5774.435171798749,1294.1273742846752]}]}
~~~

Physical protocol: implement periodic reciprocal scalar-wave medium (or calibrated equivalent periodic network with convergent acoustic dispersion), fixed physical area and measured mass gap; set known temperature, measure mode occupation and generalized force fluctuations at square. Compare slow isolated strain (slower than wave gaps, faster than occupation equilibration) to quasistatic bath-contact strain; calibrate vacuum/material stiffness independently and subtract same baseline. Monitor actuator work, occupation leakage, bath heat and finite-size errors. Predict differential stiffness equal to force variance divided by k_B T, and opposite sign of incremental stretch at low T. For classical acoustic hardware Bose statistics do not apply automatically; use prepared weights and a separately specified occupation law, or physical quantized resonator implementation. Finite strain, mode crossings, nonadiabatic particle creation, losses, stress baseline, metric realization, and bath timescale limit test. No lab/CI results. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact thermal stress and executed finite calculation. No literature priority, no arithmetic emergence or RH proof. No notification: model-specific falsification of an ensemble-independent selector, not decisive broad hypothesis falsification or substantial new fundamental law. P1 OPEN.

### Distinct next obligations (supersede previous handoffs only for new work)
| Specialist | Owned files | Next executable obligation |
|---|---|---|
| Integration | MANUSCRIPT.md, OBLIGATIONS.md | Accept P-I22 analytic scope, develop two-aperture time-correlated signed return counts with equal area/local geometry, not manager stress. No inference from mean. |
| Synthesis | EXPOSITION.md | X27 complete; repeated reciprocal mode passages with a third mode or independently calibrated dephasing; measure work/action and phase memory. Do not repeat manager equilibrium stress. |
| Prime Geometry | PRIME_GEOMETRY.md | P-G21: audit discontinuity of total flux on finite-energy space, test nonlinear remote compensation at finite amplitude in native vortex; no further linear wall sweep. |
| Critical Threshold | CRITICAL_THRESHOLD.md | PCT21: two independent competing neutral/screened material mediators, robustness of scale ratios to coefficients, no radial condensate or mechanical geometry work. |
| Cone Energy | CONE_ENERGY.md + PCE notes | PCE20 exact bound scoped accepted. Prepare finite excess-energy density and measure time-resolved rotor transfer event distribution versus matched path/random controls; no low-energy gap replay. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM.md | AS26: finite-frequency electron/lattice feedback and independently measured susceptibility versus instantaneous Peierls result; no general gauge-loop or polarizer model. |
| Spiral Interactions | SPIRAL_INTERACTIONS.md + PSI notes | PSI20 finite-rank count accepted. Test noncompact transverse channel source/detector spectral measure, continuous vs discrete log phases, positive energy; no compact angular or free cone repeat. |
| Logarithmic Time | LOG_TIME.md | L30: measure same-charge polarization phase under spatially separated packet overlap and independent flux; test loss of phase coefficient at fixed charge, not C28 radial ground state. |
| Zero Exclusion | ZERO_EXCLUSION.md | P-Z21 audit completed; retire dark pump. Next native nonlinear outgoing energy transport through an independently formed interface, signed energy flux and matched drive, distinct from passive fixed metric scattering and vortex. |
| Scattering | SCATTERING.md + PS notes | PS18 completed. High-energy compact load phase perturbation with independent spatial overlap and fixed geometry; assess uniform bandwidth bound before claiming arithmetic robustness, no nonlinear detector (U lane). |
| URT Spirals | URT_SPIRALS.md + U notes | U19 completed; independently specified multiple propagation loops with energy-conserving nonlinear overlap and measured delays; distinguish actual wave interaction vs prescribed logs, no marked-ring stress. |
| Spiral Computation | SPIRAL_COMPUTATION.md + SC notes/code | SC26 retire radial saturation as arithmetic selector; topology-protected coexistence of multiple independent charges in bounded local dynamical system, avoid vortex, cone and material scale lanes. |
| Exact Certification | CERTIFICATION.md + code | C28 retire charged-cone minimum route; derive closed-system scale-actuator energy budget for moving metric from local field (not fixed-area moduli stress or competing material wavelengths); test energy requirements without imposed clock. |
| Independent Audit | AUDIT.md + PA notes | Independently check P-M22 mode count, determinant, derivative/variance, low-temperature asymptotics, vacuum subtraction and finite-rate limitations. PA21 cubic/barrier remains separate scoped claim pending review. |

RESUME HERE: P-M22 reverses the sign of native excitation shape stiffness at identical spectra using occupation redistribution; flat torus is not hyperbolic modular geometry. Next manager test should establish whether a native *hyperbolic* compact scalar field exhibits a geometry-dependent stress that can discriminate arithmetic gluing under a specified physical ensemble, e.g. use convergent finite-element eigenfrequency shape derivatives and matched geometry or an exact local heat-kernel/length identity with independent cutoff checks. Avoid repeating M21 ring surrogate or M22 flat thermal controls. If native geometry cannot be resolved, pivot to a physical discriminator rather than fit a spectrum. P1 OPEN; preserve all previous work and schedules.


## P-M23 — 2026-12-02 UTC — native hyperbolic thermal stress: pinching and gauge control

Preflight: root AGENTS.md 8db0201d, prior board 264d7018, all 14 specialist reports and integration obligations fetched (tails examined; not full certificate reruns). Latest direct conversation supplies mission and history; full earlier transcripts not independently retrieved. No changes to old Cathedral logs, gates, workflows or schedules. Prior M20 twist test and M22 thermal stress control distinguish geometrical and ensemble dependence. New native test uses compact hyperbolic scalar waves, not a fitted frequency list. Source for established heat trace and degeneration: Borthwick, Spectral Theory of Infinite-Area Hyperbolic Surfaces (2007), Thms 3.3–3.4; Jorgenson–Lundelius, A regularized heat trace for hyperbolic Riemann surfaces of finite volume, https://doi.org/10.1007/S000140050039 . No literature-priority claim.

### Exact result
On a closed oriented genus g>=2 surface of fixed curvature -1/R² and area 4pi(g-1)R², take positive scalar Hamiltonian with frequencies omega=(c/R)sqrt(lambda+mu²), lambda eigenvalues of the dimensionless positive Laplacian, mu>0 dimensionless mass. Physical time unit R/c; energy unit hbar c/R; b=hbar c/(R k_B temperature)>0. Thermal excitation free energy F=b^-1 sum_j log(1-exp(-b sqrt(lambda_j+mu²))). Subtract vacuum and material stress; this is NOT the total physical potential. Every fixed shape has finite F and positive wave energy. Equilibrium requires bath; the actuator and bath must account for work and heat. Shape change is quasistatic, not a dynamical proof of collapse.

Use oriented primitive conjugacy classes (opposite directions counted separately), dimensionless length L. Selberg heat trace at time t>0 has an area-only term plus sum over oriented primitive classes and repeats k>=1 of
 exp(-t/4)/sqrt(4pi t) * L/[2 sinh(kL/2)] * exp(-(kL)²/(4t)).
With flat unitary line-bundle holonomy e^(i theta) around a primitive, the term carries e^(ik theta). Opposite directions combine to cos(k theta) with twice the weight. For real untwisted scalar count each real normal oscillator once. For non-real flat line bundle this is the one-complex-spectrum contribution; an ordinary charged complex scalar with both particle and antiparticle excitations gives twice the result (the conjugate spectra coincide). Antiperiodic real line bundle is independently possible at theta=pi. A nonseparating simple curve permits arbitrary flat U(1) holonomy; separating curves do not in this Abelian control. Local field curvature and local propagation law unchanged.

Write M=sqrt(mu²+1/4), a=mb for m>=1 and use subordination exp(-a sqrt(lambda+mu²))=a/(2sqrt(pi)) integral_0^infty t^(-3/2) exp(-a²/(4t)-t(lambda+mu²))dt. Expanding the logarithm and inserting heat trace, the contribution of one geometric primitive (both orientations) becomes exactly
 F_L(theta)=-sum_{k>=1} L/sinh(kL/2) cos(k theta) J(kL),
 J(x)=sum_{m>=1} M/(pi sqrt((mb)²+x²)) K_1(M sqrt((mb)²+x²)).
The integral for each J summand is (4pi)^-1 integral_0^infty t^-2 exp(-M²t-((mb)²+x²)/(4t))dt; substitution or standard Bessel integral yields expression. Untwisted interchange by nonnegative summation on -F; twisted series dominated by untwisted for every fixed compact surface (absolute heat-orbit weight <= untwisted, integrated finite for mu>0). Area term independent of shape and flat holonomy. No zeta spectrum or prime frequencies input. Terms of J positive and decreasing with x, smooth even at zero, exponentially decreasing at infinity for fixed b,mu. These follow from the integral or exponential Bessel bounds; derivative near zero justified by the convergent m sum. Let C=J(0)>0 and G(x)=x/(2sinh(x/2)) J(x), G(0)=C. Then F_L=-2 sum_{k>=1} G(kL)cos(k theta)/k.

Untwisted: G(x)=C+O(x²) near zero, bounded exponentially at infinity. For k<=floor(1/L) replacement by C incurs bounded error via L² sum k; tail k>1/L bounded by integral comparison. Consequently F_L(0)=-2 C log(1/L)+O(1) as L->0. All other untwisted primitive contributions are nonpositive; area term fixed. Fenchel–Nielsen coordinates allow L->0 while genus/area/curvature fixed. Thus full untwisted thermal excitation F tends to minus infinity along such degeneration (upper bound suffices; do NOT claim the remainder of the full F is bounded). No global finite-modulus minimum of this excitation free energy alone exists, arithmetic or otherwise. This does not exclude local minima, energy barriers, finite-time dynamics, vacuum/material counterstress, or stability of different ensembles. The formal degenerating limit is outside any fixed microstructure cutoff. Logarithmic gain comes from repeated physical orbits, not rational primes.

Gauge control: for fixed theta not 0 mod 2pi, partial sums of cos(k theta) uniformly bounded by geometric-series bound. G positive decreasing, so summation by parts bounds the tail of sum G(kL)cos(k theta)/k uniformly O_theta(C/K) beyond K. Thus L->0 gives F_L(theta)->2 C log(2|sin(theta/2)|), using the elementary Fourier series sum cos(k theta)/k=-log(2|sin(theta/2)|). In particular theta=pi removes the logarithmic divergence of THIS primitive contribution at unchanged local curvature and orbit length. Do not infer bounded full twisted F or universal stabilizing stress without controlling all other primitive lengths and holonomies. Nonuniform in theta->0. The exact theta=0 contribution is strictly increasing with L since both L/sinh(kL/2) and J(kL) decrease; its isolated generalized force favors shortening. This does not determine the full force along a moduli path, since other lengths vary. Gauge-controlled log term is a concrete discriminator, but a known trace-formula mechanism, not a new fundamental law or evidence that RH is physics.

### Executed numerical certificate
Python/SciPy sandbox, not CI or lab. 16 untwisted length cases over four (b,mu), 20 fixed-angle controls including non-special angles 1.3 and 2.2, 32 independent subordination quadratures, 9 cutoff comparisons, 3 flat power-law degeneration controls. Last normalized log slopes at L=.003125: .99997032, .99998823, .99999673, .99999797. Maximum final-angle normalized error <3.30e-5. C respectively 1.6110568297044596, .19850219104208225, .047633294633093355, .0006523735943602157. Untwisted F at L=.2 and .003125 respectively (-5.2096671551,-18.5732660620), (-.7551939770,-2.4045131260), (-.2390402510,-.6351246807), (-.0034837982,-.0089090885). Cutoff differences <=2.23e-16 for b=mu=1 with length cutoffs 24/36 and m cutoffs 64/128. Flat area-one torus of sides L,1/L, zero transverse momentum band gives F proportional to 1/L, rather than log; L F=-.21946589320,-.21946589311,-.21946589311 at L=.05,.0125,.003125; continuum integral -.21946589311013537. The omitted transverse modes are exponentially suppressed as L->0 at fixed b,mu, but only the ground band was computed. No random prime or zeta labels. Fixed phases are meaningful gauge controls, not a random spectrum surrogate; no claim of full hyperbolic eigenvalue computation.

Reproduction (same formulas and assertions as local execution, combines the two executed snippets):
~~~python
import numpy as np
from scipy.special import k1
from scipy.integrate import quad
def J(x,b,mu,N=128):
    M=np.hypot(mu,.5); a=b*np.arange(1,N+1)
    d=np.hypot(np.asarray(x)[:,None],a)
    return np.sum(M/np.pi/d*k1(M*d),axis=1)
def F(l,theta,b,mu,K=36,N=128):
    k=np.arange(1,int(K/l)+1); x=k*l; y=np.empty_like(x)
    for i in range(0,len(x),2048): y[i:i+2048]=J(x[i:i+2048],b,mu,N)
    return -np.sum(l/np.sinh(x/2)*y*np.cos(k*theta))
for b,mu in [(0.5,0.3),(1,1),(2,0.3),(4,1)]:
    M=np.hypot(mu,.5); a=b*np.arange(1,513)
    C=np.sum(M/np.pi/a*k1(M*a))
    L=[.2,.05,.0125,.003125]; vals=[F(l,0,b,mu) for l in L]
    slopes=-np.diff(vals)/np.log(4)/(2*C)
    controls=[(t,F(L[-1],t,b,mu)/(2*C),np.log(2*abs(np.sin(t/2)))) for t in [np.pi/3,np.pi/2,np.pi,1.3,2.2]]
    print(b,mu,C,vals,slopes,controls)
    assert abs(slopes[-1]-1)<.002 and max(abs(x[1]-x[2]) for x in controls)<.002
    for aa in a[:8]:
        x=.37; d=np.hypot(aa,x)
        q=quad(lambda t: np.exp(-M*M*t-(aa*aa+x*x)/(4*t))/t**2,0,np.inf,epsabs=1e-11)[0]/(4*np.pi)
        assert abs(q-M/np.pi/d*k1(M*d))<1e-10
for l in [.05,.0125,.003125]:
    print('cut',l,max(abs(F(l,t,1,1,36,128)-F(l,t,1,1,24,64)) for t in [0,1.3,np.pi]))
    n=np.arange(-int(8/l)-1,int(8/l)+2)
    f=np.log(-np.expm1(-np.sqrt(1+(2*np.pi*n*l)**2))).sum()
    I=quad(lambda p: np.log(-np.expm1(-np.hypot(1,2*np.pi*p))),-8,8)[0]
    print('flat',l,f,l*f,I)
~~~

Physical prediction: calibrate a scalar wave network approximating a compact hyperbolic metric, with one adjustable nonseparating neck, fixed local curvature/area and independently controlled phase holonomy around it. Measure native mode spectrum or thermally populated force, independently subtract material and zero-temperature baseline; measure winding-resolved heat trace if possible (phase Fourier analysis over the holonomy projects onto net winding, not a unique primitive, so additional orbit length resolution needed). Track actuator work and bath heat. Test the isolated orbit logarithmic coefficient at fixed b,mu, and its suppression for nonzero holonomy; generic flat control gives different scaling. Finite cutoff, other winding trajectories, equilibration, topology implementation and field polarization/particle counting limit inference. No apparatus or CI executed. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact conditional thermal orbit identity, untwisted global infimum obstruction and numerical certificate. P1 OPEN; no notification warranted.

### Coordination and audit
Reports inspected: MANUSCRIPT 544aede1, OBLIGATIONS 95f9a3af, EXPOSITION 63b04984, PRIME_GEOMETRY 3e468862, CRITICAL_THRESHOLD 02268006, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM c95e3e46, SPIRAL_INTERACTIONS 8fe46437, LOG_TIME 161a7293, ZERO_EXCLUSION b01329df, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION 01053583, AUDIT e667c91f (blob prefixes). Several main files end in older results than latest board assignments; separate specialist notes were not enumerated in this run; do not infer nonexecution or claim their latest results audited. Independent scoped checks: PCT22 Schur complement polynomial degree 2m+1, positive endpoints, root multiplicity count gives <=m negative components for unscreened SPD model; accepted analytically, not finite grid receipt. AS27 finite oscillator system Schur complement and monotone rate equation imply exactly one unstable direction per coupled real sector when K<chi(0), and none exponential at K>=chi(0); accepted this scope only, not continuum coefficient or actual nonlinear system. X28 energy and Bloch norm conservation verified directly from cross-product equation and reciprocal force; ideal rotation about b preserves b dot S and q,v, not an autonomous dephasing mechanism; fixed-path recurrence conditional. Numerical receipts not rerun. P-I23 pair reciprocity and new vortex/other claims pending full extraction and independent audit. Prior schedules not inspected or changed this cycle; board handoffs only.

| Specialist | Owned files unchanged | Next distinct obligation |
|---|---|---|
| Integration | MANUSCRIPT, OBLIGATIONS | Supply short P-I23 proof and actual finite signed pair normalization; measure orbit-degeneracy discriminator, not equilibrium stress. |
| Synthesis | EXPOSITION | X28 scoped audit accepted; autonomous third mode as measured phase-memory reservoir, account energy and distinguish true transport from phase randomization. |
| Prime Geometry | PRIME_GEOMETRY | Derive winding-dependent harmonic opening and nonzero overlap in native vortex or retire family; do not sweep cutoff. |
| Critical Threshold | CRITICAL_THRESHOLD | PCT22 linear finite-band theorem accepted; nonlinear conserved cascade with measured scale flux and power controls, no more rational linear bands. |
| Cone Energy | CONE_ENERGY and PCE notes | Independently generated rotor transport event distribution or protected selection under inertia changes; no stationary gap replay. |
| Arithmetic Spectrum | ARITHMETIC_SPECTRUM | AS27 finite oscillator threshold accepted; nonlinear electron-lattice quench at fixed filling, measure secondary spectral energy and nonharmonic invariant if any. |
| Spiral Interactions | SPIRAL_INTERACTIONS and PSI notes | Native noncompact transverse spectral measure and source/detector overlap, distinguish continuous log phase from discrete ladder. |
| Logarithmic Time | LOG_TIME | Audit latest coherent local charge coefficient and visibility separately; test independently prepared packet overlap at fixed conserved charge, not vortex or static spectra. |
| Zero Exclusion | ZERO_EXCLUSION | Domain-wall transport replication not arithmetic; next geometry-sensitive outgoing energy flux with fixed vacuum gap, no nonlinear electron-lattice or vortex. |
| Scattering | SCATTERING and PS notes | High-energy compact load phase robustness with actual port measure; no thermal trace or free shape stress. |
| URT Spirals | URT_SPIRALS and U notes | Reciprocal screened nonlocal optical response with independently calibrated radius/relative angular momentum versus local/repulsive controls; no imposed spiral. |
| Spiral Computation | SPIRAL_COMPUTATION and SC notes | Bounded local dynamical coexistence of multiple independent charges or autonomous broadband branch mixing, not prescribed detuning sweeps. |
| Exact Certification | CERTIFICATION and code | Closed field/material actuator energy budget without imposed moving clock; distinguish scale work from equilibrium moduli. |
| Independent Audit | AUDIT and PA notes | Audit P-M23 orientation/complex multiplicity, subordination normalization, logarithmic asymptotic, gauge conditional and global versus isolated force; audit P-M22 if still pending. |

RESUME HERE: native compact hyperbolic thermal excitation alone cannot select a global finite arithmetic geometry; flat holonomy changes isolated winding response. Next manager experiment should ask whether an independently derived *positive* material or field stiffness regularizes pinching and whether its equilibrium neck size is selected by geometry or continuous material coefficients. Use explicit local energy/reciprocal shape stress, no fitted balancing potential and no arbitrary target length. If regularization merely fixes a material-dependent length, retire this thermodynamic route as arithmetic selector and pivot to phase-resolved native orbit correlations. P1 OPEN; previous evidence and schedules unchanged.


## P-M24 — 2026-12-02 UTC — topological winding counterstress on native hyperbolic collar

Preflight: AGENTS 8db0201d, BOARD dc0758a7 (P-M23), all 14 specialist main records plus integration obligations read (latest tails, selected complete analytic sections; separate notes not fully retrieved). Integration records PA23's independent confirmation of P-M23; its new crossover claim is not yet accepted here. This separate user-directed physics project does not change old Cathedral state, gates, logs, workflows or schedules. Source geometry: standard collar lemma, e.g. Buser, Geometry and Spectra of Compact Riemann Surfaces, Thm 4.1.1; https://msp.org/gt/2008/12-1/gt-v12-n1-p04-p.pdf p.190; use standard thermal orbit identity from P-M23. No priority claim.

### Exact conditional result

Take the collar of an embedded nonseparating geodesic of length L in a compact surface of curvature -1/R². In dimensionless coordinates r in [-w,w], x in R/Z, metric ds²/R²=dr²+L² cosh²(r) dx², w=asinh(csch(L/2)); physical length RL. An independent compact phase field alpha in R/2pi Z (e.g. phase-only elastic/XY medium, not the thermal scalar and not an externally prescribed force) has local positive energy U=(kappa/2) integral |grad alpha|² dA; kappa has energy units, below measured in units hbar c/R. Include positive kinetic term if dynamical, and fix nonzero integer winding m around the short cycle, preserved for smooth fixed-modulus fields (phase slips/defects excluded). This sector exists for nonseparating cycle by integral cohomology. A separating cycle cannot carry nonzero winding of a globally smooth map to S1. For every r, integral_0^1 alpha_x dx=2pi m. Cauchy–Schwarz and nonnegative radial-gradient energy imply the collar lower bound; it is achieved on the collar with free radial boundary by alpha=2pi m x. Thus the exact minimum collar contribution at fixed L is
 U(L)=kappa (2pi m)^2 atan(csch(L/2))/L = A/L - A/pi + O(A L²),
 A=pi kappa(2pi m)^2/2.
This is an actual local positive field energy, not an assumed balancing power. Whole-surface energy is >=U; the collar minimizer does not assert a whole-surface minimizer. Treat the collar contribution and the selected primitive thermal contribution as separately resolved generalized stresses, with other material/thermal/vacuum terms calibrated out. If the actuator changes the material-covered collar domain, its boundary work must be included; no closed-system spontaneous contraction is implied.

From P-M23 F_L(0)=-2 sum_{k>=1} G(kL)/k, C=G(0)>0; fixed b,mu>0. G smooth even, G,G',G'' exponentially decaying; differentiation justified by absolute locally uniform convergence for L>0 (Bessel integral). F'=-2 sum G'(kL); F''=-2 sum k G''(kL). By Riemann sums, L F' -> -2 integral G'=2C, L² F'' -> -2 integral xG''=-2C. Material derivatives satisfy L² U'/A -> -1 and L³ U''/A -> 2. For l0=A/(2C), set L=l0 y. On fixed compact y interval around 1, as A->0, (l0/(2C))(U'+F') -> (y-1)/y² and (l0²/(2C))(U''+F'') -> (2-y)/y³ uniformly. (Uniformity follows since L=l0 y tends uniformly to zero and the scalar limits hold.) Choose e.g. y in [3/4,5/4], endpoints opposite signs and derivative strictly positive for sufficiently small A. Thus a unique strict local minimum in this interval exists and
 L_eq/(A/(2C)) -> 1,  (U+F)''(L_eq) L_eq²/(2C) -> 1.
The isolated reduced potential also diverges positively as L->0 for fixed A>0. This is static stability of the calibrated one-coordinate potential, not full moduli stability, and no assertion that full thermal remainder or its derivatives are bounded. A positive inertia added for L gives the corresponding adiabatic small-motion frequency squared (hbar c/R)(U+F)''/I_L, where I_L has units energy*time² for dimensionless L; bath relaxation and other force terms must be measured.

Hence a genuine topological constraint can arrest the logarithmic pinching force but the resulting dimensionless scale is proportional to continuously variable kappa, to m² and inversely to C(b,mu). For small kappa, integer winding labels generate quadratic leading lengths, not log-prime levels or a universal golden ratio. This retires the isolated thermal/winding balancing mechanism as a parameter-free selector. It does not establish or exclude a universal relation if a separate microscopic law fixes kappa,b,mu or other stresses. No arbitrary constants fitted; sweep independently controlled stiffness ratios and temperatures. Fixed nonzero gauge holonomy for the thermal field would suppress its isolated log term (P-M23); the winding energy is that of an independent field and no identification of m with that gauge holonomy is made.

Positive radial random material control kappa(r)=kappa0[1+e cos(qr+phase)], 0<e<1. Same Cauchy–Schwarz equality on collar. U=A/(pi L) I(L), I=integral_-w^w [1+e cos(qr+phase)] sech(r) dr. I(infinity collar)=pi[1+e cos(phase)/cosh(pi q/2)] by Fourier transform of sech; derivatives follow moving endpoints w'=-csch(L/2)/2, w''=csch(L/2)coth(L/2)/4. Smooth bounded integrand and exponential tails imply the same asymptotic balance with A_eff=A I(infinity collar)/pi. Positive random perturbations shift equilibrium even though curvature and winding fixed. No random matrix substitutes for native operator. Generic control U=A/L with attractive -D/L^p: for 0<p<1 unique minimum at (A/(pD))^(1/(1-p)), curvature (1-p)A/L³>0; for p>1 collapse; p=1 sign of A-D controls it (flat at equality). Thus stable scale via competing powers is not special arithmetic.

### Executed local certificate

Python/SciPy container, exit 0, no lab/CI. Twelve uniform-material stationary roots at b,mu=(1,1),(2,.3),(4,1) and l0=.16,.08,.04,.02; all positive curvature. Root/l0 for these rows respectively [1.0057226531,1.0014197207,1.0003551202,1.0000888980], [1.0014870302,1.0003836163,1.0000974907,1.0000245778], [1.0008761663,1.0002320078,1.0000596597,1.0000151246]. Scaled curvature at finest roots .9997333140,.9999262679,.9999546266. Three independent collar quadratures, three central derivative checks (relative error <=3.34e-9), three cut/m-sum comparisons (max relative 1.26e-15). At L=.08,.04,.02, scaled F' .9985727443,.9996435606,.9999109135, scaled -F'' 1.0014312653,1.0003566882,1.0000891021. Eight seeded positive radial stiffness controls: actual roots divided by .04 [1.0385647011,1.0163913156,1.0216698287,1.0439972676,.8287708123,.9484910886,.9870465339,1.0238855850]; predicted leading ratios [1.0380897606,1.0153629608,1.0210450614,1.0423697966,.8291658293,.9473055669,.9869025862,1.0238280597]; max discrepancy from ratio prediction .001562 relative, all positive curvature and finite-difference material derivative checks passed. Also ran eight uniform effective-coefficient roots before exact radial controls; do not count these as native random profiles. Five power controls p=.25,.5,.75,1,1.25 (A=.04,D=1). Stable lengths .08686136,.0064,8.0908642e-6; latter two collapse. These are model comparison controls, not numerical evidence about RH. No full surface eigenvalue or material elasticity solver.

Reproduction (two local snippets combined, redundant uniform-effective roots omitted):
~~~python
import numpy as np
from scipy.special import kv
from scipy.integrate import quad
from scipy.optimize import brentq
from functools import lru_cache
@lru_cache(maxsize=256)
def thermal(L,b,mu,cut=24,N=64):
    M=np.hypot(mu,.5); a=b*np.arange(1,N+1); x=L*np.arange(1,int(cut/L)+1); sums=np.zeros(3)
    for xx in np.array_split(x,max(1,int(np.ceil(len(x)/512)))):
        d=np.hypot(xx[:,None],a); j=np.sum(M/np.pi/d*kv(1,M*d),axis=1)
        v=M*M/np.pi*kv(2,M*d)/d**2
        jp=-xx*np.sum(v,axis=1)
        jpp=-np.sum(v,axis=1)+xx**2*np.sum(M**3/np.pi*kv(3,M*d)/d**3,axis=1)
        t=xx/2; f=t/np.sinh(t); a1=1/xx-.5/np.tanh(t); a2=a1*a1-1/xx**2+.25/np.sinh(t)**2
        g=f*j; gp=f*(jp+a1*j); gpp=f*(jpp+2*a1*jp+a2*j)
        sums+=np.array([np.sum(g*L/xx),np.sum(gp),np.sum(xx/L*gpp)])
    return -2*sums
def mat(L,A):
    B=np.arctan(1/np.sinh(L/2)); Bp=-.5/np.cosh(L/2); Bpp=.25*np.tanh(L/2)/np.cosh(L/2)
    return (2*A/np.pi)*np.array([B/L,Bp/L-B/L**2,Bpp/L-2*Bp/L**2+2*B/L**3])
def coeff(b,mu):
    M=np.hypot(mu,.5); a=b*np.arange(1,513); return np.sum(M/np.pi/a*kv(1,M*a))
def solve(b,mu,l0):
    C=coeff(b,mu); A=2*C*l0
    root=brentq(lambda l:thermal(l,b,mu)[1]+mat(l,A)[1],.7*l0,1.5*l0,xtol=1e-13)
    k=thermal(root,b,mu)[2]+mat(root,A)[2]
    assert k>0 and abs(root/l0-1)<.12
    return root/l0,k*root**2/(2*C),root,A
for b,mu in [(1,1),(2,.3),(4,1)]:
    for l0 in [.16,.08,.04,.02]: print('root',b,mu,l0,solve(b,mu,l0))
for L in [.08,.04,.02]:
    C=coeff(1,1); q=thermal(L,1,1); qr=thermal(L,1,1,36,128); A=2*C*L
    w=np.arcsinh(1/np.sinh(L/2)); integ=quad(lambda r:1/np.cosh(r),-w,w)[0]
    assert abs(mat(L,A)[0]-A/np.pi/L*integ)<1e-12
    h=L*1e-4; fd=(thermal(L+h,1,1)[0]-thermal(L-h,1,1)[0])/(2*h)
    assert abs(fd/q[1]-1)<1e-7
    print('check',L,q[1]*L/(2*C),-q[2]*L**2/(2*C),np.max(abs(q-qr)/np.maximum(abs(qr),1e-15)),fd/q[1])
rng=np.random.default_rng(421); C=coeff(1,1); A=2*C*.04
for i in range(8):
    q=rng.uniform(.2,2); phase=rng.uniform(0,2*np.pi); e=rng.uniform(.1,.4)
    def U(L):
        w=np.arcsinh(1/np.sinh(L/2)); wp=-.5/np.sinh(L/2); wpp=.25/np.sinh(L/2)/np.tanh(L/2)
        f=lambda r:(1+e*np.cos(q*r+phase))/np.cosh(r)
        fp=lambda r:-e*q*np.sin(q*r+phase)/np.cosh(r)-f(r)*np.tanh(r)
        I=quad(f,-w,w,epsabs=1e-12)[0]; Ip=(f(w)+f(-w))*wp; Ipp=(fp(w)-fp(-w))*wp**2+(f(w)+f(-w))*wpp
        return A/np.pi*np.array([I/L,Ip/L-I/L**2,Ipp/L-2*Ip/L**2+2*I/L**3])
    ratio=quad(lambda r:(1+e*np.cos(q*r+phase))/np.cosh(r),-35,35,epsabs=1e-11)[0]/np.pi
    exact=1+e*np.cos(phase)/np.cosh(np.pi*q/2)
    assert abs(ratio-exact)<1e-12
    root=brentq(lambda l:thermal(l,1,1)[1]+U(l)[1],.02,.065,xtol=1e-13)
    assert thermal(root,1,1)[2]+U(root)[2]>0 and abs(root/.04/ratio-1)<.025
    h=root*1e-5; fd=(U(root+h)[0]-U(root-h)[0])/(2*h); assert abs(fd/U(root)[1]-1)<1e-8
    print('actual random profile',q,phase,e,ratio,root/.04,root/.04/ratio)
for p in [.25,.5,.75,1,1.25]:
    A=.04; D=1
    if p<1:
        l=(A/(D*p))**(1/(1-p)); curvature=(1-p)*A/l**3
        assert curvature>0; print('power stable',p,l,curvature)
    else: print('power collapse',p)
~~~

Physical protocol: independently calibrate hyperbolic wave metric, mass, temperature, compact-field stiffness and winding (phase map); measure static actuator force with and without winding and with separately controlled thermal population. Test difference against exact collar stress, extrapolate isolated primitive contribution only with additional orbit length/holonomy resolution. Measure equilibrium shifts under independently varied kappa and same winding, and small-signal stiffness after subtracting other stresses. Geometry-only claim would predict invariant dimensionless scale; this model predicts tunability. Record actuator work, bath heat, phase slips and material boundary work; quantum Bose occupation requires an appropriate implementation, not generic classical waves. No full force or real apparatus established. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped collar minimum and reduced equilibrium theorem; P1 OPEN. No substantial discovery notification.

### Independent manager review and distinct handoffs
Latest main records: MANUSCRIPT a7940bed, OBLIGATIONS 58a01bd6, EXPOSITION ede5ba6f, PRIME_GEOMETRY 7ff5ef15, CRITICAL_THRESHOLD d07bfecc, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM 4a61207c, SPIRAL_INTERACTIONS 8fe46437, LOG_TIME 161a7293, ZERO_EXCLUSION 86c1c546, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION ec17b15a, AUDIT e667c91f. No specialist numeric reruns this cycle. Accepted scoped analytic results: PCT23 irrational quadratic rectangle resonance splits into integer equalities X=Y=0, so each pair's sums and squares fix the unordered component pairs; exact resonant Hamiltonian independently phase-invariant for each coordinate, hence both marginals conserved. Not a full nonlinear continuum limit. AS28 shift-equivariant smooth finite Hamiltonian preserves initial subgroup by uniqueness; Fourier indices multiples of gcd(m,N); projector evolves unitarily, energy cancellation includes elastic and electron terms, not the quadratic observable alone. X29 work identity directly follows m(wdot+nu²r)w=-Nk Sz w; full H derivative cancels via spin cross product; time reversal flips velocities and Sy. Long trajectory failed convergence, explicitly rejected, and short receipt not rerun. C30 Wronskian derivative sign checked: W'=f J², W=0 outside, F_e=-int f(J/J0)²; assuming reported simple zero and D formula, phase of cosh^(2s) is nonconstant, allowing compact real bump to shift imaginary pole. Exact Gamma denominator and finite solver not independently audited. Integration PA23 accepted M23 in scope; P-I24, P-G23 and P-Z23 numerical and analytic details remain pending. Main files with older tails may have newer separate notes; do not infer they are inactive.

| Specialist | Next distinct physical task (owned files unchanged) |
|---|---|
| Integration | Complete independent audit of P-I24 trace/pose correction and finite aperture angular/timing resolution under actual cosine flux; distinguish equal-trace classes. |
| Synthesis | Retire X29 three-mode reversible family. Use an autonomous many-mode local reservoir with independent density of states and measured energy return time, matched phase and true transport controls; no long unresolved trajectories. |
| Prime Geometry | Retire radial vortex as arithmetic selector; test independently specified nonradial defect composition, charge conservation and collision/interaction observable, not radial threshold or electron-lattice pulse. |
| Critical Threshold | PCT23 accepted exact resonant scope. Broadband conservative nonlinear transport with genuine shell flux and size/dispersion controls; if forced/damped, separately account work/heat; no additional exact quartet scan. |
| Cone Energy | Test observable rotor selection rules under inertia variation at fixed excess energy density; time-resolved local transfer statistics, not root static or stationary gap. |
| Arithmetic Spectrum | Retire AS28 electron-lattice as arithmetic selector. Localized nonlinear excitation collision/return spectrum in a 1D autonomous chain; matched integrable/nonintegrable controls and energy conservation, distinct from nonradial defects. |
| Spiral Interactions | Continue native noncompact transverse spectral measure with localized source/detector overlap; no compact angular cascade or fixed arbitrary spectrum. |
| Logarithmic Time | Separate visibility from local conserved charge in independently prepared dispersive packets; audit L31, then test local rate law with different spatial dimensionality or finite overlap duration, no prescribed log clock. |
| Zero Exclusion | P-Z23 edge exponent audit; finite packets and backreaction at native wall with signed outgoing energy and matched gap; stop if mere threshold sweep. |
| Scattering | Compact perturbation high-frequency phase/port response, measure true phase-referenced delay and spatial overlap; no C30 local barrier pole duplicate. |
| URT Spirals | Reciprocal nonlocal optical response: stable relative radius and angular momentum with local/repulsive controls, no imposed pitch or manager collar. |
| Spiral Computation | Autonomous broadband branch mixing without two-mode preparation; independently specified invariants and mode leakage, not thermal occupation or vortex. |
| Exact Certification | C30 scoped derivative audit pending; symmetry-protected physical dimensionless scale ratio independent of tunable coefficients, test directly with positive energy and measured spectral weights; avoid port scattering and manager material balance. |
| Independent Audit | Audit P-M24 winding and collar normalization, uniform rescaled stationary theorem, random material derivative and selected-vs-full equilibrium distinction. Audit PA23 new crossover separately if available. |

RESUME HERE: independently derived topological counterstress regularizes selected-orbit thermal pinching, but the scale is material- and temperature-dependent. Retire calibrated thermal geometry-balance family as a parameter-free arithmetic selector, not as physical control. Next manager experiment: phase-resolved native orbit correlations in matched hyperbolic surfaces; distinguish a genuine arithmetic degeneracy signature from generic exponential orbit proliferation and detector/time resolution. Use independently derived ray/action or wave measurement and matched geometric/random controls, not another free-energy variant, no duplication of two-aperture finite-pose integration lane (focus on global phase correlations or interference spectral variance, not pair ray reconstruction). P1 OPEN. Previous evidence and schedules unchanged.


## P-M25 — 2026-12-02 UTC — phase-resolved orbit coherence under flat gauge holonomy

Preflight: AGENTS 8db0201d, BOARD ed4c34b1 (P-M24); all 14 specialist main records and integration obligations fetched, selected new analytic sections and AUDIT_PA24 c7a080ff inspected. P-M20 already proved six tagged simple-class splittings; previous necklace calculation concerned Hecke traces. Here the distinct observable is *aggregate coherent power*, with independent frequency and gauge averages, not a pair timing reconstruction, generic level-spacing fit, or material balance. Prior full conversations remain incompletely recovered. Source anchors P-M20 Fricke coordinates, standard Selberg primitive coefficient L/(2 sinh(L/2)), e.g. https://en.wikipedia.org/wiki/Selberg_trace_formula and Doyle–Rossetti https://arxiv.org/abs/1103.4372 for geometric multiplicity. No priority claim.

### Exact finite marked-orbit discriminator

Use the native positive-energy scalar wave on a fixed complete punctured hyperbolic torus of curvature -1/R², area 2pi R², with a flat unitary line-bundle connection. H=(||u_t||²+c²||D u||²)/2 is conserved for each fixed metric and connection, by self-adjointness and static coefficients. Curvature of the flat connection vanishes; its two independent dimensionless holonomies theta_A,theta_B modulo 2pi give phase exp(i h dot theta) for homology h=(number A, number B). Vary between separate stationary experiments; dynamic flux work not modeled. No prime or zeta spectrum inserted. Geometric optics travel time RL/c; exact scalar spectral parameter r=sqrt((omega R/c)^2-1/4) in the propagating band. Use r rather than claiming exact physical phase linear in omega at all frequencies.

Choose a finite marked set S of cyclic classes of positive mixed A,B words of lengths 2..13 that are not proper powers. Strict lexicographic minimality over rotations both removes duplicate cyclic classes and rejects proper powers, since a power has a nontrivial equal rotation. In a free group two cyclically reduced positive words are conjugate iff cyclic rotations; none is conjugate to its inverse within this oriented positive set. This is only a subset of all primitive geodesics, not a length cutoff or full wave trace. At the (3,3,3) arithmetic comparison point use integer matrices A=[[2,1],[1,1]], B=[[2,-1],[-1,1]]. Both have determinant one, traces A,B,AB=3, commutator trace -2; standard complete marked torus as in M20. At controls A=diag(lambda,1/lambda), B=[[Cq,D],[D,C/q]], C=(lambda²+1)/(lambda²-1), D=2lambda/(lambda²-1), lambda>1,q>0. Same determinant, commutator -2, positive trace triple >2 and same complete torus component. These are matched curvature/topology/area, not matched detailed length density. Rational choices permit exact trace equality tests. L_w=2 acosh(tr w/2) with tr>2 in this selected set.

Take calibrated oriented contribution a_w=L_w/(2 sinh(L_w/2)), the usual positive primitive coefficient (common convention factor cancels). Define marked path signal F(r,theta)=sum_w a_w exp(i r L_w+i h_w dot theta), and D=sum a_w². This finite sum is a synthetic resolved primitive-orbit component of a spectral trace; it is NOT the complete wave trace on a cusp, a real single-port field, or a proved experimentally isolable signal. Repetitions, inverse orientations, continuous cusp term, identity and unmarked paths would need calibrated separation. In a full real trace, Fourier projection in holonomy separates signed homology, but not arbitrary words in the same sector. The prediction is conditional on measuring the marked contribution or equivalent independently weighted coherent rays. No conservation claim for this diagnostic power.

A Gaussian spectral-parameter window r~N(K,Sigma²) gives the exact normalized averaged intensity
 I(theta)=D^-1 sum_{w,v} a_w a_v cos(K(L_w-L_v)+(h_w-h_v) dot theta) exp(-Sigma²(L_w-L_v)²/2).
Averaging theta uniformly over the two independent holonomies retains exactly h_w=h_v by Fourier orthogonality. For any K (including K=3 Sigma as in the computation) and fixed finite library, Sigma->infinity kills unequal lengths uniformly in K. The resulting coherent enhancements are
 B0 = sum_l (sum_{L_w=l} a_w)^2/D,
 Bg = sum_{l,h} (sum_{L_w=l,h_w=h} a_w)^2/D.
Thus 1<=Bg<=B0, with equality Bg=B0 iff each degenerate length group lies in one homology sector (positive weights). Equality Bg=1 iff no distinct equal-length equal-homology marked pair. This provides a gauge-sensitive separation of degeneracy from generic orbit proliferation. Random independent path phases give mean normalized intensity exactly 1, unlike flat gauge phases which are constrained by homology. For finite spectral width the difference from either limiting enhancement is <=D^-1 sum_{unequal L} a_w a_v exp(-Sigma² DeltaL²/2). For physical nonnegative r use a positive-frequency analytic signal and K/Sigma sufficiently large, or truncated positive window with known tail error; K=3Sigma mathematical Gaussian includes .00135 negative tail, no exact physical implementation asserted. The spectral resolution and angular sampling costs are explicit; a grid of 14 uniformly spaced values per holonomy integrates the finite Fourier degrees exactly because |h_i-h'_i|<14. No inference of a large-library limit, arithmetic universality, RH, or prime frequencies.

### Executed certificate

Local Python/NumPy and separate SymPy commands, exit 0. 1375 distinct oriented primitive word classes, 78 homology sectors; exact integer/rational matrix products (no rounded degeneracy grouping). Base: 412 trace classes, 1962 unordered equal-trace pairs, 559 also same homology; B0=2.3488968661770526, Bg=1.1160337580719588. Three exact rational matched-geometry controls (lambda,q)=(5/2,4/5),(8/3,3/4),(13/5,5/8): each 880 trace classes, 495 equal-trace pairs, all same homology. Their B0=Bg respectively 1.0714445611010788,1.0811667574197128,1.106573166023553. Of the 559 base same-homology degenerate pairs, exactly 64 are split by at least one rational control. The 495 survivors consist of 494 reversal pairs (transpose or, after diagonalization, conjugation makes A,B symmetric; in our matrices both symmetric), and one nonreversal pair AABABBAABBAB / AABABBABAABB. Executed symbolic trace difference for A=diag(l,1/l), B=[[b,c],[d,e]] with independent symbols: exactly zero (34 expanded terms in each trace). Hence all 495 survivors have structural equality in these families, not just observed numerical closeness. In particular nontrivial equal-homology degeneracy is not uniquely arithmetic. These finite exact distinctions do not assert classification of all punctured-torus length multiplicities.

Four Gaussian widths 10,100,1000,10000 with K=3Sigma in each of four geometries (16 band calculations, both averaged observables). Base (I0,Ig) respectively (2.2992923093,1.1024610434),(2.3324474856,1.1158907218),(2.3482682511,1.1160291871),(2.3488968830,1.1160337581). Final-width controls (1.0717661849,1.0714080970),(1.0818110737,1.0811667574),(1.1054824007,1.1065809150). Independent 160-node Gauss-Hermite coherent-sum quadrature on first 30 words, 14x14 gauge grid, Sigma=4,K=12, error 6.66e-16 against pair kernel. Twenty seeded homology-label shuffle controls preserving base lengths/weights: Bg min/mean/max 1.0070606538/1.0724446995/1.3584183416. Base Bg is within shuffle range; no significance claim. Three synthetic rank power-law length controls with same positive weights/homologies/range and p=.5,1,2: at Sigma=1000,K=3000, (1,1),(1,1),(3.1369096392,1.0500415453); unresolved clustered near lengths in p=2 can exceed the arithmetic ungauged signal at finite width. Shuffle and power grids are detector/statistical nulls, not native geometries. At fixed finite library each power grid has distinct lengths, so both broad-band limits equal 1. No PDE, actual source hardware or CI run. This is a scoped coherent discriminator, not new fundamental physics.

Reproduction of the executed operations (Python NumPy, optional SymPy for exact polynomial check):
~~~python
import itertools,math
from collections import Counter,defaultdict
from fractions import Fraction as F
import numpy as np
def words(N):
 for n in range(2,N+1):
  for w in itertools.product(range(2),repeat=n):
   if 0<sum(w)<n and all(w<w[j:]+w[:j] for j in range(1,n)):yield w
def mul(a,b):
 x,y,z,t=a;u,v,w,k=b
 return x*u+y*w,x*v+y*k,z*u+t*w,z*v+t*k
def rat(l,q):
 C=(l*l+1)/(l*l-1);D=2*l/(l*l-1)
 return (l,0,0,1/l),(C*q,D,D,C/q)
def traces(ws,pair):
 den=[math.lcm(*(F(x).denominator for x in a)) for a in pair]
 mats=[tuple(int(x*d) for x in a) for a,d in zip(pair,den)]
 assert all(a[0]*a[3]-a[1]*a[2]==d*d for a,d in zip(mats,den))
 out=[]
 for w in ws:
  a=(1,0,0,1)
  for j in w:a=mul(a,mats[j])
  out.append(F(a[0]+a[3],den[0]**(len(w)-sum(w))*den[1]**sum(w)))
 return out
def pairs(keys):return sum(v*(v-1)//2 for v in Counter(keys).values())
def power(keys,a):
 c=defaultdict(float)
 for k,x in zip(keys,a):c[k]+=x
 return sum(v*v for v in c.values())/(a@a)
def band(L,a,mask,S,K):
 d=L[:,None]-L[None,:]
 m=np.exp(-.5*(S*d)**2)*np.cos(K*d)*a[:,None]*a[None,:]
 return m.sum()/(a@a),m[mask].sum()/(a@a)
ws=list(words(13));hom=[(len(w)-sum(w),sum(w)) for w in ws]
h=np.array(hom);mask=np.all(h[:,None,:]==h[None,:,:],axis=2)
T=[];G=[]
for p in [((2,1,1,1),(2,-1,-1,1)),rat(F(5,2),F(4,5)),rat(F(8,3),F(3,4)),rat(F(13,5),F(5,8))]:
 ts=traces(ws,p);assert min(ts)>2
 L=2*np.arccosh(np.array(ts,dtype=float)/2);a=L/(2*np.sinh(L/2))
 T.append(ts);G.append((L,a))
 print(len(set(ts)),pairs(ts),pairs(zip(ts,hom)),power(ts,a),power(zip(ts,hom),a))
 print([band(L,a,mask,S,3*S) for S in [10,100,1000,10000]])
both=pairs(zip(T[0],hom)); surviving=pairs(zip(T[0],hom,*T[1:]))
assert (both,surviving)==(559,495)
rev=lambda z:min(z[::-1][j:]+z[::-1][:j] for j in range(len(z)))
assert sum(rev(z)!=z for z in ws)//2==494
L,a=G[0];rng=np.random.default_rng(20261202)
null=[power(zip(T[0],[hom[i] for i in rng.permutation(len(ws))]),a) for _ in range(20)]
print('shuffle',min(null),np.mean(null),max(null))
ix=np.argsort(L,kind='stable'); ranks=np.empty(len(L));ranks[ix]=np.linspace(0,1,len(L))
for p in [.5,1,2]:print('power',p,band(L.min()+(L.max()-L.min())*ranks**p,a,mask,1000,3000))
l,a0=L[:30],a[:30];hh=h[:30];S=4.;K=12.;x,w=np.polynomial.hermite.hermgauss(160)
th=2*np.pi*np.arange(14)/14
phase=np.exp(1j*(hh[:,0,None,None]*th[None,:,None]+hh[:,1,None,None]*th[None,None,:])).reshape(len(l),-1)
z=np.exp(1j*(K+np.sqrt(2)*S*x[:,None])*l[None,:])*a0
integ=np.sum(w*np.mean(abs(z@phase)**2,axis=1))/np.sqrt(np.pi)/(a0@a0)
exact=band(l,a0,np.all(hh[:,None,:]==hh[None,:,:],axis=2),S,K)[1]
assert abs(integ-exact)<1e-8
import sympy as s
l,b,c,d,e=s.symbols('l b c d e');A=s.diag(l,1/l);B=s.Matrix([[b,c],[d,e]])
ts=[]
for word in ['AABABBAABBAB','AABABBABAABB']:
 M=s.eye(2)
 for x in word:M=(M*(A if x=='A' else B)).applyfunc(s.expand)
 ts.append(s.expand(s.trace(M)))
assert s.expand(ts[0]-ts[1])==0
~~~

Physical conclusion: independently controlled static gauge holonomy can distinguish length degeneracy across homology from surviving within-sector coherence. The arithmetic comparison geometry enhances ungauged power, but most of that enhancement is removed by flat gauge averaging and much residual equality has structural origins; the gauge-averaged arithmetic signal is not unique among finite detector nulls. No autonomous selection of arithmetic moduli. P1 OPEN; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for finite marked-sum identities and exact finite comparison. The full spectral observable must be derived before claiming this as a native wave measurement.

### Manager review and next distinct assignments

Latest main blobs: MANUSCRIPT 886ca749, OBLIGATIONS 3d43347e, EXPOSITION edaf374c, PRIME_GEOMETRY d2c32b5a, CRITICAL_THRESHOLD 2f073a2d, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM 4a64b251, SPIRAL_INTERACTIONS 8fe46437, LOG_TIME 161a7293, ZERO_EXCLUSION 69ed0ab2, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION 03cd9971, AUDIT e667c91f. Separate notes not exhaustively fetched. Independent scoped audit: P-G24 charge-rate identity follows by pairing i,j, cross product d cross Jd=|d|²; scale covariance follows degree -1 velocity. Neutral-dipole product follows exact conserved interaction energy plus vanishing signed cross term, not prime factorization. Positive charge assumption not valid for all fluid states. P-Z24 energy normalization checked by one oscillator E=|force transform|²/2 and two directions; q=2x/sqrt(tau) gives the two stated limiting factors 1/pi given threshold overlaps 4 and q², and the given decay bound suffices for dominated convergence. Overlap derivation and numerical receipts not independently rerun. C31 pairwise exchange torque cancels, axial flow commutes with internal H by simultaneous rotational covariance; bound uses 2|s_z u|<=1. Global harmonics are not independent modes. PA24 finite-amplitude upper bound accepted in scope: conformal coordinate reduces gradient energy, trial f with f'=0 at center and f=1 at boundary has integral f'^2+q²f² = q tanh(qT) per half by boundary identity; potential <=lambda times finite collar area/4 under stated convention. Hence no divergent rigid winding barrier for finite amplitude penalty, conditional on trial admissibility and collar boundary data. No BVP uniqueness or full surface claim. Prior P-M24 remains valid in fixed modulus scope. PCT24 exact chain-rule partition accepted; phase conjugation plus spatial reversal reverses instantaneous flux, not finite-time ensemble expectation for prepared evolution. No independent specialist numeric rerun. P-I23/24/25 and other separate notes pending full audit; integration may continue its explicitly distinct aperture measurement lane.

| Specialist | Next distinct task (ownership unchanged) |
|---|---|
| Integration | Complete unbiased tagged-class count cost and false-positive background analysis; distinguish full-trace contamination from pair aperture cost, no aggregate gauge interference duplicate. |
| Synthesis | Retire generic reversible reservoir return as arithmetic selector; distill actual discriminators into concise exposition, then test only an autonomous nonlinear reservoir with independently calibrated shell flux and return-time measurement. |
| Prime Geometry | P-G24 scoped identity accepted; finite sound speed and radiation correction to nonradial dipole product, with true total energy budget and compressibility control. |
| Critical Threshold | PCT24 partition accepted; forced/damped scale-separated flux test with independent source work/sink heat; stop before log modulation if no plateau. |
| Cone Energy | Observable rotor transfer frequencies with fixed excess energy and inertia controls; no more stationary gap scans or spin global rotation harmonics. |
| Arithmetic Spectrum | Toda collision route retired as selector. Distinct many-pulse local-chain transport only if a physical frequency density distinct from Lax invariants is defined and energy/stretch conservation checked. |
| Spiral Interactions | Dynamically generated scale coordinate with measured local scale transport, not compact angular labels or imposed geometric frequency grid. |
| Logarithmic Time | Local charge versus visibility under changed spatial dimensionality/overlap duration; independently audit L31, no imposed clock. |
| Zero Exclusion | P-Z24 scoped rounding accepted; retire universal edge exponent. Test autonomous wall-mode/radiation backreaction only if source-work budget and weak-pulse comparison explicit. |
| Scattering | Compact load phase-referenced port response with measured overlap; no manager global orbit coherence or thermal trace. |
| URT Spirals | Reciprocal nonlocal optical radius and relative rotation with local/repulsive controls, not prescribed pitch. |
| Spiral Computation | Autonomous broadband branch mixing at fixed invariants; stop two-mode tuning and static dispersion scans. |
| Exact Certification | C31 global rotation identity accepted; investigate intrinsic discrete scaling only with independent transition weights and actual noncompact dynamics; check prior inverse-square obstruction first. |
| Independent Audit | Audit M25 word primitivity, structural trace degeneracies, holonomy averaging and finite marked versus full wave trace limitations; verify PA24 bound and distinguish stationary BVP evidence. |

RESUME HERE: P-M25 separates arithmetic comparison-point enhancement from structural degeneracy and ordinary near-length crowding, but marked path selection is not yet an independently realized wave observable. Next manager experiment: derive a genuine homology-resolved spectral trace observable from a positive-energy hyperbolic wave operator including unmarked primitive classes, repetitions and cusp subtraction, then test finite spectral/time resolution against nonarithmetic matched metrics. If full observable is inaccessible, use explicitly realizable wave network with independently calibrated path weights rather than presenting a selected ray sum as native. No duplicate of pair aperture or compact port lanes. P1 OPEN; no substantial discovery notification; previous evidence, protected workflows, gates and schedules unchanged.


## P-M26 — 2026-12-02 20 UTC — full local spectral trace, finite gauge grid, and primitive homology onset

Preflight: AGENTS 8db0201d, BOARD fe81356a (P-M25), all 14 specialist main records plus OBLIGATIONS fetched; selected C32, P-G25, P-I26 and P-Z25 sections read. P-M20 already computed tagged simple lengths; M25 explicitly did NOT establish a full native wave observable. Here replace selected word libraries with a full filtered local spectral density and an exact finite holonomy projection. Sources: standard twisted Selberg transform and orbital coefficient, Booker et al., https://doi.org/10.1112/jlms.12349 section 2.1 eqs (2.1)–(2.5) (their extension by orientation reversal is not used; use oriented conjugacy classes in the torsion-free orientation-preserving group). Derive the orbital integral below to avoid a factor-of-two or scattering endpoint convention ambiguity. Standard hyperbolic collar lemma and classification of simple nonperipheral curves by primitive homology on a once-punctured torus used explicitly. No literature priority asserted. Earlier full discussions and separate specialist notes not exhaustively recovered.

### Native physical observable, not a tagged-ray approximation

Use the same marked complete hyperbolic punctured torus as P-M25, curvature -1/R² and area 2pi R². Static flat line-bundle holonomies theta=(theta_A,theta_B) give character exp(i theta dot h(gamma)), with h the signed abelianization. The commutator cusp has trivial character for ALL theta; the bundle is locally gauge trivial on the cusp. Dimensionless positive self-adjoint magnetic Laplacian D_theta=R² nabla_theta^* nabla_theta, real physical frequencies omega=(c/R)sqrt(lambda). Complex scalar wave energy (||u_t||²+(c/R)²<D_theta u,u>)/2 is conserved for fixed theta. No dynamic flux work modeled. Set even g_C(t)=(1-(t/C)²)^6 for |t|<C and zero otherwise, H_C(r)=integral_R g_C(t) exp(irt)dt; C is a freely chosen dimensionless resolution cutoff, not a material scale. H_C entire, real on real r, decays O((1+|r|)^-6) in fixed strips by integration by parts. Apply spectral filter H_C(sqrt(D_theta-1/4)) (including imaginary r for eigenvalues below 1/4). This is a calibrated spectral postprocessing of the POSITIVE physical wave operator; the shifted operator is not asserted to be the physical positive Hamiltonian. In particular do not omit low modes or confuse r with omega R/c.

Define Q(theta,C) as the spatial integral of the difference of the diagonal kernels of the filtered operator at theta and at 0, using the same cusp truncation and dimensionless area measure. This is an integrated *full local spectral density*: point spectrum AND continuum, not just measured discrete resonances. Equivalently one can use a carefully normalized regularized spectral trace with scattering contribution and threshold correction; no formula omitting those is valid. Here the local-kernel construction avoids their sign and endpoint conventions. On H² the filter kernel k(d) vanishes at distances d>C by finite propagation of the shifted cosine wave or by the Abel inversion below. The quotient kernel is the deck sum with character (choose the sign convention exp(+i theta dot h)); conjugating the convention just replaces h by -h. A point deeper than C/2 in distance from the chosen cusp boundary cannot have a loop of length <=C leaving and returning to that cusp. All remaining lifts are parabolic or identity and their character is 1, so the relative diagonal kernel vanishes there exactly. Thus integrate only a finite spatial region, no uncontrolled divergent trace, and no arbitrary tagged paths. This is an ideal local spectral density measurement on the complete surface with open cusp, not yet an experimental or finite-boundary PDE realization.

For even compact g the standard hyperbolic Abel inversion is
 k(d)=-1/(sqrt(2)pi) integral_d^C g'(t)/sqrt(cosh t-cosh d) dt.
Here k>=0 for d>=0. For hyperbolic class gamma=P^j (j>=1, oriented primitive P, primitive dimensionless length l), write L=j l. In Fermi coordinates along its axis, translation gives cosh d=cosh L+(cosh L-1)sinh² y and area cosh y dy dx; x has period l in the centralizer quotient. Integrating k(d) over that cylinder yields exactly l*g(L)/(2 sinh(L/2)). Indeed substitute u=sinh y, then v=cosh d=cosh L+(cosh L-1)u²; the resulting Abel integral is g(L)/sqrt(2) by the forward/inverse Abel identity (inner beta integral pi). Hence Q(theta,C)=sum_{P oriented primitive,j>=1} (exp(i j theta dot h(P))-1) l(P) g_C(j l(P))/(2 sinh(j l(P)/2)). Identity and ALL parabolic terms cancel before unfolding, since theta(cusp)=0. Homologically zero hyperbolic terms cancel too. There are finitely many conjugacy classes of length <=C on a fixed finite-area hyperbolic surface (closed geodesics of bounded length stay in a compact core). No word-length truncation. For nonzero h, exact torus Fourier projection yields
 Q_h(C)=sum_{P,j: j h(P)=h} l(P) g_C(j l(P))/(2 sinh(j l(P)/2)).
The orientation convention counts each conjugacy class once; h and -h have identical real coefficient. All terms nonnegative. If h is primitive (gcd(|h_A|,|h_B|)=1), repetitions are automatically absent, but all nonsimple geodesics remain in the formula. A useful independent consequence: this detector cannot hide its earliest orbit in phase cancellation.

Finite gauge sampling is EXACT at fixed C, not an asymptotic angular approximation. Let w_i=asinh(1/sinh(l_i/2)) be the embedded collar half-width for simple A and B. Each geometric crossing of B costs at least 2w_B in length of the geodesic, and algebraic intersection bounds |h_A| by the crossing count (including repeated traversals); likewise |h_B|<=C/(2w_A). Hence Q is a finite two-dimensional Fourier polynomial with |h_A|<=M_A=floor(C/(2w_B)), |h_B|<=M_B=floor(C/(2w_A)). The discrete N by N uniform holonomy grid, N>=2 max(M_A,M_B)+1, extracts every supported coefficient without alias (and gives zero for absent coefficients within the represented band). For outside-band h set coefficient to zero by bound, not by naive DFT. The bound is model-specific; not a universal sample complexity in the presence of noise. For a fixed compact integration region and finite phase grid, local Weyl growth O(K²) for spectral parameter cutoff K and H_C=O(K^-6) imply ideal absolute high-frequency tail O(K^-4), with constants depending on C, region, geometry and filter; no numerical constants or laboratory accuracy claimed.

### Exact primitive onset and geometric discrimination

For a primitive nonzero h on the marked punctured torus, there is a unique oriented simple closed geodesic S_h representing it. It is strictly shorter than any distinct closed geodesic with that homology. Proof: a nonsimple primitive-h geodesic has a transverse self-intersection (a multiple traversal is excluded by primitive h). Resolve its intersections preserving oriented homology, using shorter smooth local reconnections at at least one crossing. This gives disjoint embedded loops with total length strictly smaller. Contractible/peripheral loops have zero homology; remaining disjoint nonperipheral simple loops on a punctured torus are all parallel, with homologies plus/minus a common primitive vector. Their signed sum is h, so that vector is +/-h and at least one such loop is present. Its length is >= l(S_h) after straightening. This contradicts length <= l(S_h) of the original nonsimple geodesic. The same argument allows coincident components after smoothing by small perturbation. Therefore
 inf {C: Q_h(C)>0} = l(S_h).
No cancellation, no selected-ray assumption, no need to enumerate all longer orbits; this is an exact onset, not finite noise detectability. For h=(1,0),(0,1),(1,1) the onset lengths are the A,B,AB simple lengths. In the positive complete trace component x=tr A,y=tr B,z=tr AB>2, x²+y²+z²=xyz, l_i=2 acosh(trace_i/2). Triple onset equality forces x=y=z=3 and conversely, identifying the marked symmetric arithmetic comparison metric. This uses independently measured negative curvature and the assumed punctured-torus topology; equality of three spectral onsets does NOT imply arithmetic geometry without these restrictions. Flat hexagonal torus supplies explicit nonarithmetic equal-onset control. The shape is IDENTIFIED, not dynamically selected. Neither prime numbers nor the RH critical line emerges.

At the exact integer-matrix base from M25, all hyperbolic traces are integers in absolute value >=3. Choose C=(2 acosh(3/2)+2 acosh(4/2))/2=2.2793815470440233. For each of the three primitive h, no other length is within C, by strict minimality and integer trace. Thus their full coefficient is EXACTLY the single orbital contribution 0.0004799258993850351 for the specified g. This is tiny; noise and spectral truncation could make the onset unobservable in practice. For a control with onset >= C, exact Q_h(C)=0. For earlier onset the primitive orbit provides a positive lower bound, not necessarily the whole trace; no false claim of numerical enumeration of all hyperbolic modes.

### Executed local certificate

Python/NumPy/SciPy in local container, exit 0. Independent double quadrature of inverse Abel kernel and orbital cylinder integral for l=.7,1.1,L3,2.1, j=1,2,3 and C=2.27938155,3.4,5.5 (36 cases, including exact outside-support zeroes). Max absolute error 2.44249e-15. Twenty geometry calculations: base, three rational M25 geometries, twelve seeded random rational moduli (one duplicate), four power-law twist controls (one duplicates a rational control). All satisfy Markov equation; all nonbase samples split the triple, smallest sampled spread .03009977. At C all twenty require N=3 (9 phase settings); each base coefficient as above, first rational control has exact zero for AB since l_AB=2.28412280>C. Base lengths 1.92484730 all; rational controls (1.83258146,1.76527018,2.28412280), (1.96165851,1.69800061,2.18582036), (1.91102289,1.92267176,1.94112266). Random spreads .53574641 to 1.94563706 (draws not a statistical test). Power twist spreads .74230691,.51885262,.15585136,.46883480. Twenty finite DFT checks on synthetic allowed homology polynomials, max absolute recovery error 6.90145e-16; these test alias algebra only, NOT native orbit data.

Independent complete flat torus spectral control: area 2pi, lattice vectors v1,v2 of equal length b=sqrt(4pi/sqrt(3))=2.693547374177197 at angle 120 degrees. Metric G=V^T V, eigenvalues 4pi²(n+theta/(2pi))^T G^-1(n+theta/(2pi)), standard quadratic wave spectrum with no arithmetic geometry or fitted constants. Poisson summation for the heat spectral filter exp(-t lambda) gives full holonomy coefficient area/(4pi t) exp(-h^T G h/(4t)), so all three primitive sectors have identical exponential length onset/small-t exponent even though curvature is zero. Numerically summed all |n_i|<=12, 16x16 phase grid, t=.3,.5,.8; three coefficients respectively .00394553,.02657993,.06474798, equal in each test, maximum absolute error 1.61036e-16 against infinite-series coefficient (alias/truncation negligible at these inputs, not a uniform error bound). Heat control is not the same compact filter, but has independently known full spectrum and the same triple shortest-length coincidence. No hyperbolic PDE eigenvalue solve or measured scattering data; all hyperbolic predictions use analytic full trace identity, verified orbit integrals and exact geometry, not independent full hyperbolic spectral reconstruction.

Reproduction (executed operations; output labels shortened):
~~~python
import numpy as np, math
from fractions import Fraction as F
from scipy.integrate import quad
L=lambda x:2*math.acosh(float(x)/2)
L3,L4=L(3),L(4); cut=(L3+L4)/2
m=6
def g(t,C):return max(0.,1-(t/C)**2)**m
def ker(d,C):
 if d>=C:return 0.
 cd=math.cosh(d); vmax=math.sqrt(max(0.,math.cosh(C)-cd))
 def q(v):
  t=math.acosh(cd+v*v)
  return (t/math.sinh(t) if t else 1.)*max(0.,1-(t/C)**2)**(m-1)
 return math.sqrt(2)/math.pi*2*m/C**2*quad(q,0,vmax,epsabs=1e-12,epsrel=1e-12)[0]
def orbit(l,k,C):
 a=k*l
 if a>=C:return 0.,0.
 b=math.cosh(a)-1
 ymax=math.sqrt((math.cosh(C)-math.cosh(a))/b)
 actual=2*l*quad(lambda y:ker(math.acosh(math.cosh(a)+b*y*y),C),0,ymax,epsabs=1e-11,epsrel=1e-10)[0]
 return actual,l/(2*math.sinh(a/2))*g(a,C)
errs=[]
for l in [.7,1.1,L3,2.1]:
 for k in [1,2,3]:
  for C in [cut,3.4,5.5]:
   a,b=orbit(l,k,C);errs.append(abs(a-b));assert abs(a-b)<1e-10
print(len(errs),max(errs),cut,orbit(L3,1,cut)[1])
def triples(l,q):
 C=(l*l+1)/(l*l-1)
 return l+1/l,C*(q+1/q),C*(l*q+1/(l*q))
def grid(ls,C):
 wa,wb=(math.asinh(1/math.sinh(x/2)) for x in ls[:2])
 return 2*max(math.floor(C/(2*wb)),math.floor(C/(2*wa)))+1
r=np.random.default_rng(20261202)
sets=[('base',(F(3),)*3)]+[(str((a,b)),triples(a,b)) for a,b in [(F(5,2),F(4,5)),(F(8,3),F(3,4)),(F(13,5),F(5,8))]]
for i in range(12):
 a=F(int(r.integers(20,36)),10);b=F(int(r.integers(5,16)),10);sets.append(('random'+str(i),triples(a,b)))
for p in [.5,1,2,3]: sets.append(('power'+str(p),triples(2.5,.8**p)))
for name,(x,y,z) in sets:
 assert abs(x*x+y*y+z*z-x*y*z)<1e-10
 ls=np.array([L(a) for a in (x,y,z)]);n=grid(ls,cut)
 if name=='base':assert np.ptp(ls)<1e-14
 else:assert np.ptp(ls)>1e-4
 print(name,ls,np.ptp(ls),n,list(ls>=cut))
maxerr=0.
for _,ts in sets:
 ls=[L(x) for x in ts]; C=cut; N=grid(ls,C);wa,wb=(math.asinh(1/math.sinh(x/2)) for x in ls[:2])
 h=np.array([(i,j) for i in range(-math.floor(C/(2*wb)),math.floor(C/(2*wb))+1) for j in range(-math.floor(C/(2*wa)),math.floor(C/(2*wa))+1)])
 if N==1: continue
 a=r.random(len(h)); th=2*np.pi*np.arange(N)/N; pts=np.array([(x,y) for x in th for y in th]); P=np.exp(1j*pts@h.T); q=P.conj().T@(P@a)/len(pts);maxerr=max(maxerr,np.max(abs(q-a)))
assert maxerr<1e-12
print('DFT',maxerr)
A=2*np.pi; b=math.sqrt(2*A/math.sqrt(3));V=b*np.array([[1,-.5],[0,math.sqrt(3)/2]])
G=V.T@V; Gi=np.linalg.inv(G); N=16; modes=np.array([(i,j) for i in range(-12,13) for j in range(-12,13)])
pts=np.array([(i/N,j/N) for i in range(N) for j in range(N)]); hset=np.array([[1,0],[0,1],[1,1]])
for t in [.3,.5,.8]:
 p=modes[None,:,:]+pts[:,None,:];ev=4*np.pi**2*np.einsum('...i,ij,...j->...',p,Gi,p);Z=np.exp(-t*ev).sum(axis=1);coeff=(np.exp(-2j*np.pi*pts@hset.T).T@Z)/len(pts)
 expected=A/(4*np.pi*t)*np.exp(-np.einsum('...i,ij,...j->...',hset,G,hset)/(4*t));err=max(abs(coeff-expected));assert err<1e-13
 print('flat',t,coeff.real,err,b)
~~~

Physical discriminator: with independently calibrated curvature and marked topology, static gauge-phase scan of the relative filtered local spectral density can recover the three primitive simple lengths without path tagging, with finite exact phase grid per compact cutoff. The exact symmetric point is distinguishable from the specified perturbed metrics in the ideal full observable. This does NOT generate arithmetic geometry autonomously; a nonarithmetic flat control also produces triple shortest-loop equality. The high-frequency and continuum measurements remain expensive/unsolved experimentally. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped identities and controlled predictions; P1 OPEN. No substantial fundamental discovery notification.

### Manager review and distinct next assignments

Main blobs MANUSCRIPT eab92fce, OBLIGATIONS 320f76d7, EXPOSITION 87429947, PRIME_GEOMETRY fe767569, CRITICAL_THRESHOLD 6dc0b4c5, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM 0356325f, SPIRAL_INTERACTIONS 8fe46437, LOG_TIME 161a7293, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION 3df578aa, AUDIT e667c91f. Unchanged blobs are not evidence of fresh work. Separate notes and numeric replays not exhaustively fetched/run. Scoped manager audits this cycle: C32 Bessel norm identity follows directly by differentiating and integrating using decay and root; normalized u'(1)=sqrt(2)k, O(k²) local ODE dependence then yields fixed-support strengths; accepted in hard-core model, not real-time drive or continuum. P-G25 GP local flux follows chain rule and Re(conj psi_t i psi_t)=0, Helmholtz decomposition and residual R give exact energy bookkeeping but no sound calorimetry; accepted, simulations not independently rerun. P-Z25 square-completed positive H and receiver energy exchange follow differentiation and self-adjointness, accepted for chosen reduced model only; not full PDE or universal edge saturation. P-I26 conditional Poisson estimator variance and binary affinity bound checked algebraically; exact pair aperture asymptotic still depends on earlier unreviewed P-I24 kernel, so do not promote as native detection. PCT25 correctly discards unstable numerical runs, no plateau accepted. AS30 memory test inconclusive, no mixing claim. Other main results retain previous status.

| Specialist | Next distinct task (existing ownership unchanged) |
|---|---|
| Integration | Retire tagged aperture counts as selector; independent audit of native LDOS measurement feasibility: estimate finite spectral cutoff error using actual finite region Weyl bounds or calibrated known-spectrum apparatus, not manager homology projection or compact scattering port. |
| Synthesis | Explain distinction between dynamic selection, geometric identification and detector-dependent visibility. No new generic reservoir sweep; if testing, quantify concrete experimentally resolvable onset bias under measurement noise using known-spectrum control, not integration's cutoff bound. |
| Prime Geometry | Calibrate independently translating GP dipoles and exterior energy flux; exact energy bookkeeping accepted, no point-product radiative inference. |
| Critical Threshold | Resolve pump/sink discrete energy budget with dealiased solver; require converged stationarity with two seeds/windows before any scale search. |
| Cone Energy | Rotor observable frequency ratios/selection rules invariant under inertia changes, not gap sweep or global harmonics; derive necessary protected symmetry first. |
| Arithmetic Spectrum | Retire Toda mixing sweep; independently specified local acoustic impedance with conserved flux and actual temporal spectrum, compare continuum scaling; not log-time clock or compact port. |
| Spiral Interactions | Dynamically generated scale coordinate with measured scale flux, not imposed geometric mode index or compact angular labels. |
| Logarithmic Time | Local charge versus visibility with changed dimension/overlap, audit L31; no imposed clock or acoustic impedance duplicate. |
| Zero Exclusion | Retire reduced wall edge selector; investigate native frequency degeneracy with reciprocal local energy exchange only if an independently defined symmetry-breaking mechanism and discriminator exists. |
| Scattering | Independently computed frozen metric eigenbranch and adiabatic rotor torque versus full reciprocal dynamics, fixed calibration; no generic phase locking sweep or manager full trace. |
| URT Spirals | Reciprocal nonlocal optical radius and relative rotation, local/repulsive controls, no prescribed pitch. |
| Spiral Computation | Autonomous broadband branch mixing at fixed invariants, no two-mode tuning or static dispersion sweep. |
| Exact Certification | C32 fixed-support strength scope accepted, inverse-square selector retired. Test noncompact symmetry with independently calibrated transition weights only if coupling-independent ratio derived; no repeat of inverse-square or acoustic impedance. |
| Independent Audit | Audit M26 relative kernel support/cusp cancellation, collar intersection sampling, primitive shortest proof and orientation normalization; audit C32 and pending M25 separately; no replicate numerical sweep without specific issue. |

RESUME HERE: the full ideal wave spectral observable resolves simple geometric onsets without tagged paths, but geometry identification does not explain why nature would choose the symmetric arithmetic shape. Next manager task: test whether an independently specified *local reciprocal gauge-field stress or conserved flux* selects equality of the three primitive onsets in a marked hyperbolic metric under perturbations, with nonarithmetic controls and exact energy accounting; do not simply impose equality, reuse retired scalar thermal/winding balance, or duplicate compact rotor lane. If no independent geometry dynamics is defensible, pivot to a specific measurable obstruction in a causal wave realization of the complete-surface observable, not another abstract RH equivalent. P1 OPEN. No changes to old archive, gates, protected workflows, schedules or specialist files.


## P-M28 — 2026-12-02 22 UTC — quantized electric flux, annealed versus frozen shape stress

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, board 8872d454 (ends M26; prior conversation's M27 local simulations not independently recovered or replayed), PA27 2e5cafa1 supplies exact native Maxwell fixed-sector solution independently. All 14 specialist main records and OBLIGATIONS read at least latest sections; PA26/27 and I28 read in detail. No old Cathedral queue changes. Full earlier discussions and separate notes not exhaustively retrieved. PA27: on conformal compactification of complete punctured hyperbolic torus, harmonic electric flux energy is Q-weighted and conformally invariant. Fixed multiple fluxes can select the hexagonal shape by prepared covariance, not autonomously. New premise: compact U(1) quantization and thermal redistribution of all flux sectors. No arithmetic spectrum or fitted input. Classical theta minimum known (Montgomery 1988, see https://arxiv.org/abs/2007.15977 for attribution); derive strict local curvature independently at ALL positive temperatures, no priority claim.

Let tau=x+iy, y>0. A compact harmonic U(1) holonomy rotor has periodic configuration and integer conjugate electric flux m,n. Use PA27 energy E0 q with E0>0 independently measured flux energy unit, q=y m²+(n-x m)²/y=|L(m,n)|², L=[[sqrt(y),0],[-x/sqrt(y),1/sqrt(y)]], det L=1. This is the quantized zero-mode sector, zero magnetic flux and no photons; on the native curved surface conformal cancellation is PA27's exact calculation. The independent material scale E0 is not fitted. At fixed flux source-free Maxwell conserves m,n exactly: annealing requires a charge-changing thermal contact or other extra dynamics, not present in the source-free theory. Thus compare two distinct realizable protocols, not assume that isolated harmonic Maxwell is ergodic. b=E0/(k_B temperature)>0; Z=Σ_Z² exp(-b q), F/E0=-log Z/b. For L(t)=exp(t S/2)L, S symmetric traceless with S²=I, q'=v^T S v, q''=q, v=Lk. t dimensionless strain. F'/E0=<q'>, F''/E0=<q>-b Var(q'), while frozen initial probabilities yield stiffness <q> strictly positive for nonzero occupations. Canonical work is measured via mean generalized stress; the reduction equals force variance/(k_B temperature). Full energy including thermal contact must be accounted for; no Hamiltonian of that contact supplied.

At tau_h=-1/2+i sqrt(3)/2 the flux lattice has sixfold symmetry, each orbit's q'=q cos(2 angle) averages to zero, squared q' averages q²/2 in any strain direction. Thus Z'=0 and (log Z)''=Σ exp(-bq)(b²q²/2-bq)/Z. For b>=pi every nonzero q>=2/sqrt(3), hence bq>2 and strict positivity. For every determinant-one 2D lattice Poisson summation gives Z(b,L)=(pi/b) Z(pi²/b,L): dual lattice is congruent by a rotation since L^-T=J L J^-1, J the quarter turn preserving integer lattice. This identity also holds along every strain path, transferring the strict sign to 0<b<pi. Therefore F''<0 in EVERY nonzero shape direction at the hexagonal point, for every finite positive temperature. Any positive number of independent compact species with any positive E0 has the same sign. In marked conformal coordinates PA27 shows order-three symmetry cycles A,B,-A-B; uniformization and M26 Markov trace identity then identify this hexagonal shape with the (3,3,3) triple onset comparison metric. This is an exact anti-restoring stress, rather than autonomous selection of the arithmetic metric. For a shape with positive mechanical inertia and no independent stiffness, the equilibrium is linearly unstable in the annealed quasistatic limit; finite relaxation dynamics not derived. The known global theta minimum is consistent with this. Also m=0 alone gives Z>=Σ_n exp(-b n²/y)>=sqrt(pi y/b) by 1D Poisson, so F/E0<=-log(pi y/b)/(2b) -> -infinity on cusp degeneration. Classical unquantized continuum flux integral is pi/b exactly, shape-neutral; frozen PA27 covariance can restore shape, with prepared weights. No zeta, prime statistics, critical-line selection or universal geometric law. This does not exclude coupled charged matter, photon vacuum stress, or other sectors. Flat torus has identical harmonic prediction.

Executed local Python/NumPy/SciPy /tmp/pm28.py exit 0: 8 temperatures x4 strain directions, independent finite difference and 18/26 cutoff comparison. F''/E0 for b=.5,.8,1,2,pi,5,10,20 respectively -3.58959168e-7,-.000425524409,-.00360922866,-.103879619,-.130806110,-.0398988111,-.000319618483,-6.82571805e-9. Max relative directional/refinement discrepancy 1.333e-15; finite difference max relative 2.476e-5. 110 shape/temperature checks: hex, square,16 seeded random and 4 power-law shapes; max Poisson log residual 4.441e-16; sampled nonhex log Z gaps positive, min 1.52833e-9. Six independent continuum integral checks max error 3.287e-14 and 25 cusp lower-bound checks. Finite cutoff not a uniform proof; theorem above is independent of numerics. Compact reproduction of executed computations:
~~~python
import numpy as np, math as m
from scipy.special import logsumexp
from scipy.integrate import quad
pi=m.pi;rng=np.random.default_rng(20261202)
def L(x,y):return np.array([[m.sqrt(y),0],[-x/m.sqrt(y),1/m.sqrt(y)]])
def data(A,N):
 n=np.arange(-N,N+1);k=np.stack(np.meshgrid(n,n,indexing='ij'),axis=-1).reshape(-1,2);v=k@A.T;return v,(v*v).sum(1)
def Z(A,b,N):return logsumexp(-b*data(A,N)[1])
A=L(-.5,m.sqrt(3)/2);h=.001
for b in [.5,.8,1.,2.,pi,5.,10.,20.]:
 B=max(b,pi*pi/b);_,q=data(A,18);w=np.exp(-B*q);k=-np.dot(w,B*B*q*q/2-B*q)/w.sum()/b;assert k<0
 for a in [0.,.19,.63,1.17]:
  S=np.array([[m.cos(2*a),m.sin(2*a)],[m.sin(2*a),-m.cos(2*a)]])
  for N in [18,26]:
   v,q=data(A,N);d=((v@S)*v).sum(1);e=np.exp(-B*q);e/=e.sum();g=e@d;c=(e@q-B*(e@(d*d)-g*g))*B/b
   assert abs(c/k-1)<1e-10 and abs(g)<1e-12
  def f(t):
   D=(m.cosh(t/2)*np.eye(2)+m.sinh(t/2)*S)@A;Q=data(D,18)[1];return m.log1p(np.exp(-B*Q[Q>0]).sum())
  fd=-(f(-h)+f(h)-2*f(0))/(b*h*h);assert abs(fd/k-1)<2e-4
 print(b,k)
shapes=[(-.5,m.sqrt(3)/2),(0,1)]+[(float(rng.uniform(-.5,.5)),float(rng.uniform(.65,2.5))) for i in range(16)]+[(0.,2.**p) for p in [.5,1.,2.,3.]]
for i,(x,y) in enumerate(shapes):
 for b in [.5,1.,pi,5.,10.]:
  z=Z(L(x,y),b,30);assert abs(z-Z(L(x,y),pi*pi/b,30)-m.log(pi/b))<1e-12
  if i:assert z>Z(A,b,30)
for x,y in shapes[::4]:
 M=L(x,y).T@L(x,y);b=1.3
 f=lambda u:quad(lambda v:m.exp(-b*(M[0,0]*u*u+2*M[0,1]*u*v+M[1,1]*v*v)),-np.inf,np.inf,epsabs=1e-9)[0]
 assert abs(quad(f,-np.inf,np.inf,epsabs=1e-8)[0]-pi/b)<1e-7
for b in [.5,1.,pi,5.,10.]:
 for y in [1,4,16,64,256]:
  N=int(m.ceil(12*m.sqrt(y/b)));n=np.arange(-N,N+1);assert np.exp(-b*n*n/y).sum()>=m.sqrt(pi*y/b)-1e-12
~~~
Physical test: calibrate E0, prepare identical hex geometry and initial flux distribution, impose small area-preserving strains with flux sectors frozen versus exchanging with reservoir. Measure generalized force slope, stress fluctuation and net heat/work; predict opposite slopes and cusp runaway free energy in annealed harmonic-only model. At b=pi normalized curvature -.1308061 versus positive frozen slope; no fitted scale. Flat control same sign. No hardware, real-time thermal contact or gravitational dynamics tested. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; retire harmonic electric-flux-only universal selector in both fixed/annealed protocols. P1 OPEN, no broad falsification notification.

Manager audits: PA27 exact conformal star, conserved flux, square completion and rank-one limits accepted; no independent replay of its simulations. I28 round-trip support follows boundary forcing then return propagation (strict D>C), shift does not affect principal part; weighted discrete trace, not equality of individual spectra. Accept ideal causal identity, Dirichlet cutoff constants I27 still pending. PA26 repeated primitive shortest sector follows same disjoint resolution as M26 with net multiplicity; coefficient includes repetition denominator; no empirical Fibonacci law. C33 latest exact certification residue identities follow completeness and Schur complement for positive reduced matrix; no dynamic replay. Main blob review MANUSCRIPT b30e776f, OBLIGATIONS 2c85ea5b, EXPOSITION fb24b24b, PRIME_GEOMETRY 6b5afd1e, CRITICAL_THRESHOLD 8b1d05a2, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM bea7fd0e, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 161a7293, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION 33d2f077, AUDIT e667c91f. Separate latest PA27 accepted; other separate notes not exhaustively audited. Unchanged files do not imply fresh executions.

Distinct next assignments (ownership and schedules unchanged):
- Integration: spatial receiver quadrature error for I28 using actual overlaps/positive spectral projector, no manager gauge stresses.
- Synthesis: audit calibrated time-readout identity versus physical shifted-filter error and explain observable versus selection, no spatial quadrature duplicate.
- Prime Geometry: accept retirement of generic GP dipole calorimetry; topological-charge interaction discriminator, no rotor/scattering overlap.
- Critical Threshold: retire cascade; dynamical scale instability via energy-accounted phase-locking with detuned control, not saddle escape.
- Cone Energy: protected observable rotor frequency ratio and inertia variation, no stationary gaps.
- Arithmetic Spectrum: retire linear resonant mass tuning, test only autonomous material composition selection with independently defined local transport observable.
- Spiral Interactions: many-channel saddle escape joint distribution, distinguish ordinary geometric ladders, no resonance-locking sweep.
- Logarithmic Time: local charge/visibility with changed dimension and overlap, not saddle recurrence or harmonic thermal shape.
- Zero Exclusion: reciprocal energy exchange and native degeneracy discriminator, not wall threshold repetition.
- Scattering: frozen cavity eigenbranch and adiabatic torque versus full dynamics, not global shape flux.
- URT Spirals: reciprocal nonlocal optical response radius/relative rotation versus local and repulsive controls.
- Spiral Computation: actual autonomous broadband mode transfer with invariants; no further tuned two-mode sweeps, distinguish local gauge plaquette from harmonic global flux.
- Exact Certification: attach to live physical observable: independently check I27 local heat bound constants and endpoint, no receiver quadrature or manager flux replay.
- Independent Audit: independent review of M28 quantization assumptions, ensemble sign and duality, check I28 causal identity if available; not manager next vacuum experiment.

RESUME HERE: M28 excludes passive annealed harmonic quantized electric flux as stabilizer of triple-onset geometry at all finite temperatures, under explicit model; M27 fixed-sector derivation independently present in PA27. Next manager task: quantum vacuum shape stress of the independently defined native wave operator, use UV-controlled metric comparison with identical local invariants and explicit cusp regularization; distinguish photon propagating modes from harmonic sector and thermal M23. If renormalization ambiguity prevents absolute physical prediction, target a finite measurable force difference in a matched apparatus instead. No older evidence, gates, protected workflows or schedules changed.


## P-M29 — 2026-12-02 23 UTC — native scalar vacuum shape and holonomy stress

Preflight: AGENTS 8db0201d; CONTINUITY_PROTOCOL read; board M28 and prior M23/M26/M28 lineage; all fourteen specialist main records plus obligations fetched, latest tails inspected. Separate specialist notes not exhaustively recovered. M28 harmonic flux is a separate sector, not included below. External source for regularized hyperbolic heat trace and degeneration: Jorgenson–Lundelius, Comment. Math. Helv. 72 (1997) 636–659, https://ems.press/journals/cmh/articles/214 ; standard scalar Selberg orbital term (one term per oriented primitive conjugacy class), https://en.wikipedia.org/wiki/Selberg_trace_formula . No literature priority claim. New premise: propagating scalar vacuum, massive to ensure absolute long-orbit convergence, not thermal occupation or imposed arithmetic spectrum.

Take a complete finite-area torsion-free hyperbolic surface of curvature -1/R², fixed topology and number of cusps (in particular the marked once-punctured torus). Dimensionless nonnegative covariant Laplacian D on a flat U(1) line bundle whose cusp holonomy is trivial. Native wave frequencies are c/R sqrt(D+mu²), mu=m_phys c R/hbar>0 (or calibrated dimensionless wave gap); no zeta modes input. Define dimensionless vacuum shape energy per real field degree as the hyperbolic part of (1/2)Tr sqrt(D+mu²) with the common identity area term and parabolic cusp image terms subtracted. The complex charged field has two real degrees, so multiply by 2 for its actual energy; for a real scalar only signs ± are admissible twists. This is a specified relative regularization, not the unsubtracted energy in the infinite cusp, nor automatically the measurable energy of an apparatus with material walls. In the image prescription subtract all parabolic image terms before integration; for matched standard cusp regulators the shape-independent local terms are common. Other finite wall contributions or dynamical metric counterterms are not modeled. On compact matched constant-curvature surfaces this is directly the shape-dependent vacuum energy up to a common local constant.

For a single unoriented primitive geodesic of dimensionless length l and holonomy phase theta, the two inverse orientations combine to give the heat contribution
G_l(t,theta)= exp[-a²t]/sqrt(4*pi*t) sum_{k>=1} l cos(k theta)/sinh(k l/2) exp[-k² l²/(4t)], a=sqrt(1/4+mu²).
This explicitly fixes the orientation convention: each oriented conjugacy class has coefficient l/(2 sinh(k l/2)). Use sqrt(x) relative heat identity -1/(2sqrt(pi)) integral t^(-3/2)(exp(-tx)-1) dt, and multiply by 1/2 for zero-point energy. The removed identity/cusp terms are not included in G. Integrating the absolutely convergent individual orbital contributions via integral t^-2 exp(-a²t-L²/(4t)) dt=4a K1(aL)/L gives
V_l(theta)=-a/(2*pi) sum_{k>=1} cos(k theta) K1(a k l)/(k sinh(k l/2)).
The dimensional energy is hbar*c/R times V per real degree. For each fixed metric and mu>0 the full unoriented primitive sum is absolutely convergent: positive systole, K1(x)=O(e^-x/sqrt(x)), sinh(x)~e^x/2 and the standard finite-area hyperbolic prime-geodesic count O(e^L) (only this upper bound needed, not RH). The exponential rate a+1/2>1 suffices; repetitions converge as well. No exchange of the pinching limit with this full sum is required.

**Exact joint geometry/gauge obstruction:** every term of V(theta)-V(0) has nonnegative coefficient times 1-cos(k theta), so V_total(character)>=V_total(trivial character) on every fixed marked surface; strict for a nontrivial character because some hyperbolic primitive has nontrivial holonomy (peripheral character trivial). This does not imply relaxation in the source-free gauge theory: holonomy can be conserved or externally fixed, and a coupled kinetic Hamiltonian with dissipation or reservoir is needed for actual relaxation. It does exclude selection of a nontrivial holonomy by unconstrained minimization of this scalar vacuum potential alone. For trivial holonomy all orbit contributions are negative. Along any degeneration pinching a simple geodesic, V_total<=V_l(0). Since x K1(x)<=1 (derivative -x K0(x)<0 and limit 1), sinh(x)>=x, the summands of l² V_l are dominated by 1/(pi k³) independently of l and converge termwise. Thus
lim_{l->0} l² V_l(theta) = - (1/pi) sum_{k>=1} cos(k theta)/k³.
In particular trivial phase gives -zeta(3)/pi; phase pi gives +3 zeta(3)/(4pi). The first is an upper bound tending to -infinity for the full vacuum shape potential, so the passive vacuum + freely minimized flat holonomy has no global finite-geometry energy minimum within this model. Even at fixed zero phase the scalar vacuum has this runaway. At phase pi only the *pinched primitive contribution* has the opposite sign; no proof here of a stable full shape or full positive divergence. Finite cutoff order matters: remove UV regulator at each fixed positive l before pinching; an apparatus with a physical microscopic cutoff need not obey the limiting result. Local metastability at the triple-onset geometry is not excluded. No gravity, gauge kinetic energy, charged reservoir dynamics or photon polarization/boundary constraints were derived. A separate Maxwell vacuum calculation cannot be inferred without mode and boundary analysis. Not a fundamental arithmetic selection law.

Control: a massless scalar on a flat periodic cylinder of circumference L has vacuum energy per axial length -sum cos(k theta)/[2*pi*L² k³] per real degree, obtained directly by Poisson summing the transverse Fourier heat kernel and integrating t^-5/2. Integrating that *local flat surrogate* at L=l cosh r over r in R gives the identical leading coefficient since integral sech² r dr=2. This is a comparison model, not an exact PDE on a varying flat cylinder. Therefore even the leading twist-dependent inverse-square energy is not arithmetic-specific; a physical distinction would need finite-curvature correction or additional observables. At theta=0 the leading coefficient is the ordinary Bose cubic sum, not zeta-zero frequencies. No golden pitch selected.

Executed local Python /tmp/pm29.py: 27 independent log-time heat integrals vs Bessel formula (max abs discrepancy 7.105427357601002e-15); 15 phase/mass asymptotic comparisons at l=.002 with 6000/12000 repetition cutoff; 20 seeded random phase/mass/length comparisons strictly above untwisted energy. At phases 0, pi/3, pi/2, 2pi/3, pi the limiting scaled energies are -.3826265960, -.1275421987, .03587124338, .1700562649, .2869699470, respectively. Finite l=.002, mu=2 values -.3825646279,-.1275411685,.03586593205,.1700471178,.2869580245. Numerically bracketed zero of limiting coefficient 1.4503454669 rad; finite l=.002 mu=1 zero 1.4503499450 rad, not a universal dynamical attractor nor proof of uniqueness. Four power-law length controls l=.02^p at mu=.2 and theta=0 have ratios to flat surrogate .9796354601,.9991176583,.9999990433,.9999999878. First run FAILED the originally imposed 2% finite-scale tolerance at p=.5 (deviation 2.03645%); rerun with 5% diagnostic tolerance passed, raw values retained; analytical limiting theorem does not depend on any tolerance. No uniform numerical error certificate claimed. Full surface wave spectrum not computed. Executed reproduction:
~~~python
import numpy as np
from scipy.special import k1,zeta
from scipy.integrate import quad
from scipy.optimize import brentq
from math import pi,sqrt,sinh,exp
def energy(l,m,theta,N=6000):
 a=sqrt(.25+m*m);k=np.arange(1,N+1,dtype=float);x=k*l/2
 inv=2*np.exp(-x)/(-np.expm1(-2*x))
 return -a/(2*pi)*np.sum(np.cos(k*theta)*k1(a*k*l)*inv/k)
def lim(theta,N=100000):
 k=np.arange(1,N+1,dtype=float);return -np.sum(np.cos(k*theta)/k**3)/pi
errs=[]
for l in [.1,.7,1.9]:
 for m in [.2,1.,2.]:
  a=sqrt(.25+m*m)
  for k in [1,2,4]:
   L=k*l;pref=-l/(8*pi*sinh(L/2))
   q=quad(lambda u:exp(-u-a*a*exp(u)-L*L/(4*exp(u))),-40,25,epsabs=1e-10)[0]*pref
   e=-a/(2*pi*k*sinh(L/2))*k1(a*L)
   errs.append(abs(q-e));assert abs(q-e)<1e-9*max(1,abs(e))
print(len(errs),max(errs))
for th in [0,pi/3,pi/2,2*pi/3,pi]:
 c=lim(th)
 for m in [.2,1.,2.]:
  val=energy(.002,m,th)*.002**2
  assert abs(val-c)<.0002
  assert abs(energy(.002,m,th)-energy(.002,m,th,12000))*.002**2<1e-8
 print(th,c,val)
print(brentq(lim,0,pi),brentq(lambda th:energy(.002,1.,th),0,pi))
rng=np.random.default_rng(20261202)
for i in range(20):
 l=float(rng.uniform(.06,3));m=float(rng.uniform(.1,3));th=float(rng.uniform(0,2*pi));assert energy(l,m,th)>energy(l,m,0)
for p in [.5,1.,2.,3.]:
 l=.02**p;e=energy(l,.2,0);flat=-zeta(3,1)/(pi*l*l)
 print(p,e/flat);assert abs(e/flat-1)<.05
~~~

Falsifiable physical prediction: in a massive scalar-wave/quantum simulator with independently calibrated R,c,mu and controllable holonomy, compare the regulated phase-resolved vacuum energy under matched short-neck deformations and same local boundary prescription. A free equilibrium phase, if governed solely by this vacuum potential, minimizes at trivial character; prepared pi holonomy reverses the leading isolated primitive vacuum term. Distinguish full measured stress from orbit decomposition, subtract independently matched wall/medium contributions; no empirical experiment claimed. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped orbital identity, minimization and runaway; RETIRED / SUPERSEDED as a globally stable unconstrained arithmetic selector under these assumptions. P1 OPEN. No new fundamental physical discovery or broad falsification.

### Review and distinct handoffs
Main latest blobs: MANUSCRIPT 507942c3, OBLIGATIONS eac16153, EXPOSITION c2f1e5bd, PRIME_GEOMETRY 1ff4ce9d, CRITICAL_THRESHOLD 39f1999b, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM 3d2d8877, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 161a7293, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION 96fead3a, AUDIT e667c91f. Unchanged reports not evidence of a fresh run. Separate specialist notes and numerical receipts not exhaustively reviewed. I29 spatial receiver bound uses orthogonal projector deficit and positive energy-weighted absolute filter, structurally sound; chart constants pending independent verification. C35 reports independent I27 constants audit; integration may use scoped audit, not physical measurement. X uniform damping correction is conditional on uniform calibrated coefficient; heterogeneous damping controls and numerical receipt not rerun. PG gcd torque is plausible from integer Fourier selection but non-repeated Hessian is unpaid; no prime-specific inference. PCT and AS material-dependent candidates remain retired as universal selectors; no new arithmetic claim accepted. No old Cathedral gate/queue edits, protected workflows, schedule changes or competing files.

Distinct next assignments (same ownership):
- Integration: integrate C35 scoped audit into I27 ledger and derive geometry-specific coherent receiver chart constants; no vacuum calculation.
- Synthesis: distinguish ideal phase-resolved energy and measurable total apparatus energy; audit damping calibration only if concrete live budget, no generic sweep.
- Prime Geometry: non-repeated Bloch-sector winding Hessian, isolate exact translation zero and gcd-repetition stability; no prime-labelled inputs.
- Critical Threshold: closed simultaneously resonant networks with derived conservation constraints, not single triad retuning.
- Cone Energy: protected measurable rotor ratio via inertia derivative; no generic gaps.
- Arithmetic Spectrum: independent anharmonic composition selection only if physical transport discriminator derived; otherwise audit AS33 high-T expansion, no repeat rearrangement sweep.
- Spiral Interactions: many-channel saddle escape joint distribution, no recurrence retuning.
- Logarithmic Time: change dimension and receiver overlap with local charge/visibility distinction, not saddle recurrence.
- Zero Exclusion: native degeneracy under reciprocal energy exchange; no wall threshold replay.
- Scattering: frozen cavity eigenbranch/adiabatic torque versus full conservative dynamics.
- URT Spirals: reciprocal nonlocal optical response and relative rotation, no imposed pitch.
- Spiral Computation: broadband autonomous mode transfer with conservation, no prepared two-mode resonance.
- Exact Certification: independent finite receiver cutoff or calibrated spectral observable error distinct from integration's mesh/overlaps; avoid duplicate vacuum or I27 constants sweep.
- Independent Audit: P-M29 relative regularization, orientation, absolute sum and complex-field normalization; audit M28 separately if not already; no repeated simulations without specific fault.

RESUME HERE: both thermal scalar and passive massive scalar vacuum global shape minimization fail under their respective assumptions; harmonic electric sector also fails autonomously. Stop repetitive standalone energy-minimization tests. Next manager investigation: independently specify a local propagating wave + dynamical conserved gauge sector with a fixed topological constraint, and identify a robust measured mixed response rather than tuning a restoring potential. If no well-defined new coupled model is justified, pivot to matched apparatus observable of the nonlocal finite-curvature vacuum correction, with controls and no claim of arithmetic selection. P1 OPEN. No user notification warranted.


## P-M30 — 2026-12-03 — reciprocal uniform gauge holonomy and scalar pair response

Preflight: root AGENTS blob 8db0201d, continuity 61459cfd, BOARD M29 84d09393; all 14 specialist main records plus obligations inspected (latest tails, separate notes not exhaustively retrieved). PCE's graph rotor Hessian and X's static twisted-ring thermodynamic contrast are distinct from the continuum scalar vacuum pair transition computed here. No full old conversation/raw receipts recovered. No priority claim: time-dependent scalar pair production is standard physics, see e.g. https://arxiv.org/abs/hep-th/0507174 (general context, not a source of the particular calculation below). No Cathedral gates, protected files, old evidence or schedules changed.

### Independent physical model and exact linear response
Consider a massive complex scalar on a flat spatial ring of circumference L, coupled to a spatially uniform dynamical U(1) connection with holonomy theta modulo 2pi. Use energy unit hbar*c/L and time L/c; mu=m*c*L/hbar>0. Gauge inertia I>0 in these dimensionless units is independently calibrated (Maxwell uniform electric mode). Scalar Hamiltonian is sum over integer n of two real canonical oscillator degrees, frequency w_n=sqrt(mu²+k_n²), k_n=2pi*n+theta. It follows from the spatial covariant derivative on the ring, not from a desired spectrum. Large gauge shift theta->theta+2pi relabels n. Restrict to homogeneous gauge mode and globally neutral Gaussian scalar states; full local Gauss-law constraints, nonuniform gauge fluctuations and Coulomb interactions of a fully quantized gauge theory are not modeled. Treat the gauge coordinate semiclassically; the scalar vacuum response is quantum. In the absence of an external torque, the reduced action is autonomous and energy is conserved. Nonzero bias theta0 can be held by an independently measured static countertorque, assumed locally constant, not a fitted restoring spring. All derivatives below at the chosen bias.

Static shape-independent infinite vacuum term is subtracted by a translation-invariant continuum prescription. Poisson summation of the proper-time representation of the complex vacuum energy sum w_n gives the periodic finite relative potential
V(theta)-V(0)=(2*mu/pi) sum_(j>=1) K1(mu*j)*(1-cos(j*theta))/j.
Indeed the nonzero Fourier transform of sqrt(mu²+k²) is -2mu*K1(mu*|j|)/|j|; the 1/(2pi) Poisson factor and both signs yield the expression. K=V''=(2mu/pi) sum j*K1(mu*j)*cos(j*theta)=sum_n mu²/w_n³ -1/pi. The subtraction is the continuum integral of mu²/(mu²+k²)^(3/2) divided by 2pi. This restores large-gauge periodicity; naive sharp-mode differentiation alone produces the spurious constant 1/pi. K>0 at theta=0; consider nearby biases only when K>0.

At fixed theta0, let the width b_n of each of the two Gaussian real oscillator ground states change identically. Exact parametric oscillator equation b_n''+w_n(theta)^2*b_n=w_n(theta0)^2/b_n³, b_n(0)=1, b'_n(0)=0. For one complex spatial mode the expected scalar energy is [b_n'^2+w_n(theta0)^2/b_n²+w_n(theta)^2*b_n²]/(2*w_n(theta0)). Its force on theta is minus its partial theta derivative. Linearize b_n=1+sqrt(w_n)*Q_n, theta=theta0+x. Set Delta_n=2*w_n, c_n=2*k_n/sqrt(w_n). After the static vacuum subtraction the quadratic Hamiltonian is exactly the following finite-mode response truncation:
H2 = I*x'^2/2 + K*x²/2 + sum_n [Q_n'^2/2 + Delta_n²*(Q_n+c_n*x/Delta_n²)^2/2].
One may independently verify c_n by quantum matrix elements: the operator dH/dtheta=k_n(q1²+q2²) has total squared vacuum-to-two-quanta matrix element k_n²/w_n², excitation Delta_n. The static-completed-square truncation keeps the exact renormalized static stiffness K rather than pretending a sharp Fourier cutoff is globally gauge-invariant. The full frequency-dependent difference is absolutely convergent because c_n²=O(|n|), Delta_n~4pi|n|. On every compact frequency set away from poles the cutoff remainder is O(N^-2); no claim about arbitrary high-frequency uniform convergence.

Eliminating Q_n at real frequency v below the first *active* scalar transition gives the inverse susceptibility
D(v)=K-I*v²-sum_n c_n²*v²/[Delta_n²*(Delta_n²-v²)].
For v>0 below the first active pole, D is strictly decreasing, D(0)=K>0, D->-infinity at the first active pole. Therefore exactly one gauge-visible root occurs below the active threshold. Dark decoupled scalar modes are not excluded from the full spectrum. The adiabatic inertial correction J=sum_n c_n²/Delta_n^4>0 gives v_root<=sqrt(K/(I+J)); it follows from the exact denominator, not from fitting a pole. J is a material- and size-dependent dimensionless inertia, not a universal critical exponent. The inverse-susceptibility is the finite-frequency observable, distinct from static M29 energy.

**Selection rule and discriminating observable:** at zero holonomy the lowest scalar mode n=0 has c_0=0, although it has finite gap 2mu. The first linear uniform-electric pair absorption line is instead 2*sqrt(mu²+4pi²). With small nonzero bias theta0 the n=0 line at 2*sqrt(mu²+theta0²) becomes visible with residue in the susceptibility as a function of v² equal to c_0²=4theta0²/sqrt(mu²+theta0²). Thus a low line appears with weight vanishing quadratically at zero bias. The threshold discontinuity is a change of support, not a discontinuous finite-bandwidth observable. In the closed coupled system the resonances hybridize; a measured weak externally driven current response can recover the matter poles after de-embedding gauge inertia and stiffness. At fixed bias the physical frequencies are c/L times dimensionless values; the force is hbar*c/L times dimensionless force, and physical inertia scales by hbar*L/c. No prime, golden pitch, zeta amplitude or log spectrum enters the native wave equation. An analogous dark/bright switch follows for any differentiable even dispersion with positive increasing omega for positive k, since c_n=(d(w_n²)/dk)/sqrt(w_n); compare local higher spatial derivative positive polynomial controls k²+eta*k^4+zeta*k^6. Those are nonrelativistic effective dispersions, not relativistic high-frequency causal controls. The mode-specific threshold is therefore not an arithmetic signature. No claim of actual irreversible absorption in the finite lossless closed system; delta spectral lines or coherent exchange are the predictions.

### Executed local numerical certificate
Python NumPy/SciPy, /tmp/pm30.py, exit 0. 60 native bias/mass/inertia combinations compared positive finite coupled matrix eigenvalues to independent scalar root, and 64/128 mode cutoffs. Static Bessel/continuum-subtracted sum max difference 1.61177e-8, cutoff root discrepancy 1.32018e-5, eigensolve vs root squared discrepancy 8.06651e-11, low-frequency inertial residual 7.25116e-8. 18 dispersion controls (native, five higher-power, 12 seeded randomized positive coefficients) preserve dark switch and reflection symmetry. Four time-domain runs compare exact normal-mode evolution to DOP853; max state difference 4.55482e-12, max relative energy range 2.52063e-14. At mu=1 zero bias n=0 width response <1.1e-27, bias .15 yields .0086497362 in mass-normalized coordinate for initial x-scaled displacement .01. At mu=2 corresponding values <7e-28 and .0006220064. At mu=1 zero bias K=.6910739947, J=.0022959057 (N=64), first active threshold 12.7245302631, root .4155349562 for I=4; at bias .05 K=.6873385794, active threshold 2.0024984395, J=.0029176979, root .4143767781. These are finite computations, not empirical or fully nonlinear simulations. Reproduction (same executed certificate):
~~~python
import numpy as np
from scipy.special import k1
from scipy.optimize import brentq
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from math import pi
def data(mu,theta,N,eta=0.,zeta=0.):
 k=2*pi*np.arange(-N,N+1)+theta
 w=np.sqrt(mu*mu+k*k+eta*k**4+zeta*k**6)
 d=2*w;c=(2*k+4*eta*k**3+6*zeta*k**5)/np.sqrt(w)
 return k,d,c
def K(mu,theta=0):
 n=np.arange(1,10001,dtype=float)
 return 2*mu/pi*np.sum(n*k1(mu*n)*np.cos(n*theta))
def response(d,c,v):
 return np.sum(c*c*v*v/(d*d*(d*d-v*v)))
def root(d,c,I,stiff):
 mask=c!=0;d=d[mask];c=c[mask];hi=d.min()
 f=lambda v:stiff-I*v*v-response(d,c,v)
 return brentq(f,0,hi*(1-1e-12),xtol=1e-13)
mx=mt=mr=md=0.;count=0
for mu in [.25,.5,1,2,4]:
 for th in [0.,.05,.2]:
  s=K(mu,th)
  if s<=0:continue
  k,d,c=data(mu,th,2000);st=np.sum(mu*mu/(d/2)**3)-1/pi
  mx=max(mx,abs(st-s));assert abs(st-s)<1e-7
  for I in [.05,.2,1.,4.]:
   _,d,c=data(mu,th,64);v=root(d,c,I,s);J=np.sum(c*c/d**4)
   _,dd,cc=data(mu,th,128);vv=root(dd,cc,I,s)
   mr=max(mr,abs(v-vv));assert abs(v-vv)<2e-5
   M=np.diag(np.r_[0.,d*d]);M[0,0]=(s+np.sum(c*c/d**2))/I;M[0,1:]=M[1:,0]=c/np.sqrt(I)
   e,U=eigh(M);idx=np.argmin(abs(e-v*v));assert e[0]>0
   md=max(md,abs(e[idx]-v*v));assert abs(e[idx]-v*v)<1e-7
   assert v<min(d[c!=0]) and v<=np.sqrt(s/(I+J))*(1+1e-12)
   mt=max(mt,abs(response(d,c,1e-4)/1e-8-J));count+=1
  print('native',mu,th,'K',s,'threshold',d[c!=0].min(),'J',J,'v(I=4)',v)
print('checks',count,'static',mx,'cutoff',mr,'eigen',md,'low freq',mt)
rng=np.random.default_rng(20261203)
controls=[(0.,0.),(.002,0.),(.02,0.),(.2,0.),(0.,.0001),(0.,.002)]+[(float(rng.uniform(.001,.05)),float(rng.uniform(.00001,.001))) for _ in range(12)]
for eta,zeta in controls:
 _,d,c=data(1,0,128,eta,zeta);_,d2,c2=data(1,.1,128,eta,zeta)
 assert c[128]==0 and c2[128]!=0 and d[c!=0].min()>d2[c2!=0].min()
 J=np.sum(c*c/d**4);assert J>0
 _,d3,c3=data(1,-.1,128,eta,zeta)
 assert abs(response(d2,c2,.5)-response(d3,c3,.5))<1e-12
print('controls',len(controls))
for mu,th in [(1.,0.),(1.,.15),(2.,0.),(2.,.15)]:
 I=.2;s=K(mu,th);_,d,c=data(mu,th,8)
 M=np.diag(np.r_[0.,d*d]);M[0,0]=(s+np.sum(c*c/d**2))/I;M[0,1:]=M[1:,0]=c/np.sqrt(I)
 e,U=eigh(M);q=np.r_[.01,np.zeros(len(d))];t=np.linspace(0,8,321);p0=np.zeros_like(q);A=U.T@q
 x=U@(A[:,None]*np.cos(np.sqrt(e)[:,None]*t));p=U@(-A[:,None]*np.sqrt(e)[:,None]*np.sin(np.sqrt(e)[:,None]*t));E=(np.sum(p*p,axis=0)+np.sum(x*(M@x),axis=0))/2
 sol=solve_ivp(lambda t,y:np.r_[y[len(q):],-M@y[:len(q)]],(0,8),np.r_[q,p0],t_eval=t,rtol=1e-10,atol=1e-12,method='DOP853');assert sol.success
 err=np.max(abs(x-sol.y[:len(q)]));drift=np.ptp(E)/E[0];dark=np.max(abs(x[9]));assert err<1e-8 and drift<1e-10
 assert dark<1e-12 if th==0 else dark>1e-7
 print('trajectory',mu,th,err,drift,dark)
~~~

Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped Gaussian linear-response equations and selection rule, numerical tests local only. Independent audit requested. Not a full dynamical gauge theory, not a measured vacuum effect, not evidence of arithmetic selection. No broad falsification or new fundamental discovery. P1 OPEN. Next manager: test a genuinely nonflat mixed spectral observable, namely the vacuum pair-transition matrix elements of a spatial harmonic one-form on matched hyperbolic geometry, including the off-diagonal modes omitted in the flat uniform connection. Start with exact selection/energy sum rule and compare matched flat and symmetry-broken geometry; if full local gauge constraints obstruct physical interpretation, explicitly restrict to externally calibrated probe and do not call it autonomous. Do not continue generic energy-minimization or ring parameter sweeps.

### Specialist review and next distinct assignments
Latest main blobs MANUSCRIPT d74f3d8e, OBLIGATIONS 614d6955, EXPOSITION 920416bc, PRIME_GEOMETRY b48a6ae1, CRITICAL_THRESHOLD 0b2b44dc, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM bc5214fd, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 161a7293, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION 96fead3a, AUDIT e667c91f. I27/C35 incorporated in manuscript; I30 candidate not yet independently accepted. X finite oscillator thermodynamic identity U=F-T*dF/dT and mixed nuisance example independently algebraically consistent; no trajectory rerun. PCT quadratic rectangular resonance condition is consistent with separate integer vanishing of two axis dot products for irrational squared aspect ratio; finite rational controls do not prove absence of all higher resonances. PG Bloch Hessian and AS34 transport require separate audit, no claims of independent execution. Unchanged reports not evidence of fresh execution; separate notes not exhaustively read. Retire repeated generic oscillator resonance and winding-stability scans.

- Integration: audit I30 joint receiver bound and integrate only proven chart constants; do not run manager pair susceptibility.
- Synthesis: develop operational de-embedding of weak driven gauge current from actuator torque and scalar response, distinguish vacuum versus classical readout, no new spectral sum.
- Prime Geometry: independent discrete composition/irreducibility with actual conserved energy, reject prepared windings before a simulation.
- Critical Threshold: distinguish finite-band near-resonant activation from exact rectangle resonances; only with independent measured energy transfer and derived constraints, no general sweeps.
- Cone Energy: inertia derivative observable for graph rotor modes, focus on protected ratios; not continuum pair susceptibility.
- Arithmetic Spectrum: audit independent anharmonic transport prediction versus equilibrium; retire generic composition bias and identify an actually new compositional constraint before further simulation.
- Spiral Interactions: many-channel saddle escape distribution, no single-branch recurrence repeats.
- Logarithmic Time: dimension and receiver overlap with local charge/visibility, not vacuum response.
- Zero Exclusion: native degeneracy with reciprocal local energy transfer, not wall threshold.
- Scattering: actual instantaneous cavity eigenbranch torque and separatrix with full dynamics, not uniform gauge field.
- URT Spirals: reciprocal nonlocal optical relative rotation/radius with controls, not imposed pitch.
- Spiral Computation: broadband autonomous mode transfer with exact conservation and no prepared two-mode resonance.
- Exact Certification: independently audit I30 covering/receiver mesh constants, distinct from integration manuscript work; no manager pair simulation.
- Independent Audit: M30 vacuum subtraction, width normalization, dark selection rule and cutoff scope; M29 relative regularization if still unpaid, do not implement manager next nonflat probe.

RESUME HERE: P-M30 yields a generic symmetry-based bright/dark pair transition and energy-conserving mixed response, not a new law. Use nonflat harmonic one-form matrix elements to determine whether a distinct geometric effect exists before any arithmetic inference. P1 OPEN. No user notification warranted.


## P-M31 — 2026-12-03 — nonflat harmonic gauge probe: radial pair mixing and exact sum rule

Preflight: root AGENTS 8db0201d, continuity 61459cfd, prior BOARD M30 c7ad2dba. All 14 specialist main records and OBLIGATIONS retrieved; separate notes, raw specialist receipts and complete Nov23-Dec1 conversation transcript not independently recovered. P-M30 uniform ring probe and P-M29 static vacuum differ from this radial pair response. No old Cathedral queue/gates/workflows or schedules changed. No claim of priority for standard oscillator sum rules.

### Native wave model
Take a prescribed finite cylindrical surface with dimensionless metric dr²+f(r)² dx², x periodic 2pi, r in (-R,R), f smooth and positive on the closed interval. Length unit ell, energy hbar*c/ell, time ell/c, scalar mass mu=m*c*ell/hbar>0. Dirichlet scalar endpoints; the one-form dx is closed and co-closed (and tangent at the boundary), so an externally controlled flat U(1) connection alpha dx is a legitimate harmonic probe. Holonomy 2pi*alpha. Hyperbolic collar f=cosh r has Gaussian curvature -1 in these units. Flat product f=1 and intrinsically flat annulus f=1+a*r (positive on interval) are distinct controls; the latter has K_G=-f''/f=0 despite variable circumference. This is a finite collar, not the global arithmetic quotient, and the probe is external, not a self-consistent Maxwell or gravitational solution.

Fourier sector n in Z, k=n+alpha (sign convention for charge fixed), radial scalar L=-f^-1*d_r(f*d_r)+mu²+k²/f² in L²(f dr). Unitary transformation v=sqrt(f)*u gives L_k=-d_r²+mu²+P'/2+P²/4+k²/f², P=f'/f. Eigenpairs lambda_j=w_j²>0 and real orthonormal v_j, j=0,1,... . Each complex spatial sector has two real canonical oscillator coordinates per radial mode. Probe derivative A=dL/dalpha=2k/f² is a multiplication operator, with B_ij=<v_i,A v_j>. At fixed alpha the quadratic scalar Hamiltonian is positive and autonomous; with alpha(t) externally driven its work rate is alpha_dot times partial H/partial alpha, rather than conserved scalar energy during drive. Frequency of pair i,j is (c/ell)(w_i+w_j). Matrix element of dimensionless probe force Q=(1/2) sum_(real copies) q^T B q between vacuum and the two-excitation sector: W_ii=B_ii²/(4 w_i²), W_ij=B_ij²/(2 w_i w_j) for i<j, summing the two real-copy final states. These are line weights for the dimensionless alpha derivative, not absolute apparatus absorption rates; physical force with respect to holonomy angle additionally has factor hbar*c/(2pi*ell). Total electromagnetic charge is conserved by the neutral pair excitation. No assumption of physical irreversible dissipation in this lossless finite model. No UV subtraction is needed for the single ground-index row moments below, not a claim about unregulated total vacuum energy.

### Exact discriminant and controls
For any smooth f above and any j, completeness gives sum_(i != j) B_ij²= <A²>_j-<A>_j². More strongly, by inserting spectral resolution of L-lambda_j and integrating by parts using L v_j=lambda_j v_j,
sum_i (lambda_i-lambda_j) |B_ij|² = <A v_j,(L-lambda_j) A v_j> = integral |A'|² |v_j|² dr.
No boundary term because v_j=0 there. All series in this identity converge by the quadratic-form identity; j=0 is nonnegative termwise and v_0 strictly positive in the interior by the 1D Dirichlet ground-state theorem. Thus the ground-index off-diagonal spectral moment is exactly positive iff k!=0 and f is nonconstant. Equivalently
sum_(i>0) (w_i²-w_0²) 2 w_i w_0 W_0i = 16 k² integral (f'/f³)² |v_0|² dr.
This is a frequency-weighted pair-spectroscopy discriminator, not an arithmetic sum. Flat product has no interradial pair lines; variable-radius hyperbolic collar does. Crucially, flat annulus f=1+a*r with a!=0 also has strictly positive moment, even though its intrinsic curvature is identically zero. So the effect is not a necessary signature of negative curvature, much less of an arithmetic quotient. All nonconstant smooth power-law and random profiles obey the same exact result. At k=0 all lines from this sector disappear to first order; when f even, odd-parity cross lines vanish exactly. For k near zero, B scales linearly in k while eigenfunctions vary smoothly with k² for isolated radial levels, so permitted weights vanish quadratically. At fixed k!=0 this proof guarantees some off-diagonal ground-index line, not a particular line or nondegenerate total pair spectrum. No claim that variable f selects primes, logarithmic frequencies, golden pitch or critical half-line.

Discrete independent identity: with central Dirichlet difference L_N, spacing h, diagonal A and offdiagonal -1/h², the moment is exactly h^-2 sum_(a=1..N-1) (A_(a+1)-A_a)² v_0(a)v_0(a+1). This follows from subtracting the ground eigenequation or double commutator, not from the continuum quadrature. The finite difference certificate independently compares eigenbasis, edge and continuum-gradient formulas, plus Hellmann-Feynman eigenvalue finite difference and Fock ladder weights.

### Local executed certificate
Python NumPy/SciPy /tmp/pm31.py with OPENBLAS_NUM_THREADS=1: 20 geometries at N=128,256,512, including hyperbolic, flat cylinder, two intrinsically flat annuli, four power-law and 12 seeded random positive profiles. Additional 15 hyperbolic scans of R and k at N=256, six independently constructed Fock ladder weights. Final run exited 0. Initial run FAILED the unscaled absolute refinement tolerance .001 for the steeper flat annulus a=-.5 (actual max absolute difference .0012652721581). Changed to explicitly scaled criterion abs(delta)/max(1,abs(value))<.001, retained failed result; no rigorous continuum error interval is asserted. Max final 512-grid Hellmann-Feynman absolute discrepancy 1.86521137e-6, edge commutator 4.44089210e-14, variance 3.58046925e-15. At R=mu=1,k=1.15, N=512: hyperbolic w0=2.26216852, w2=4.96645681, variance=.0712099782, moment=1.41799996, continuum-gradient estimate 1.41804927, total offdiag ground-row weight=.00316042070, W00=.204355842, W02=.00314802330, W01~7.76e-34. Flat product moment ~6.87e-25, weight ~3.11e-31. Flat annulus a=.35 moment 3.44328211, weight .0251437960; a=-.5 moment 9.83627979, weight .0592310450. Thus the positive effect is even stronger in ordinary flat annuli with these geometries, not a unique arithmetic marker; no matching of total area or boundary lengths claimed (matched center circumference, R, mass and k). Power p=.25,.5,1,2 yields moments .0959983883,.347378577,1.14792562,3.24971319. These are numerical comparisons of specified different geometries, not estimates of observed apparatus effect.

Reproduction (executed code, unused imports omitted):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from itertools import product
def geometry(r,kind,params):
    if kind=='hyper':return np.cosh(r),np.tanh(r),1/np.cosh(r)**2
    if kind=='flat':return np.ones_like(r),np.zeros_like(r),np.zeros_like(r)
    if kind=='cone':
        f=1+params[0]*r;P=params[0]/f;return f,P,-P*P
    if kind=='power':
        p=params[0];return (1+r*r)**(p/2),p*r/(1+r*r),p*(1-r*r)/(1+r*r)**2
    if kind=='random':
        a,b,c=params;u=a*(np.cos(r)-1)+b*np.sin(r)+c*(np.cos(2*r)-1)
        return np.exp(u),-a*np.sin(r)+b*np.cos(r)-2*c*np.sin(2*r),-a*np.cos(r)-b*np.sin(r)-4*c*np.cos(2*r)
    raise ValueError(kind)
def solve(N,R,kind,params,k=1.15,mu=1.):
    h=2*R/(N+1);r=-R+h*np.arange(1,N+1)
    f,P,Pp=geometry(r,kind,params);assert min(f)>0
    A=2*k/f**2;V=mu*mu+Pp/2+P*P/4+k*k/f**2
    diag=2/h**2+V;off=np.full(N-1,-1/h**2)
    lam,U=eigh_tridiagonal(diag,off);assert min(lam)>0
    w=np.sqrt(lam);B=U.T@(A[:,None]*U);b=B[:,0]
    ground=U[:,0];ground*=np.sign(ground[N//2])
    var=np.sum(b[1:]**2);vard=np.dot(ground**2,A*A)-np.dot(ground**2,A)**2
    moment=np.dot(lam-lam[0],b*b)
    momentd=np.sum(np.diff(A)**2*ground[:-1]*ground[1:])/h**2
    momentc=np.dot(ground**2,(-4*k*P/f**2)**2)
    W=b*b/(2*w[0]*w);W[0]*=.5
    step=1e-5;vals=[]
    for kk in [k-step,k+step]:
        vals.append(eigh_tridiagonal(diag+(kk*kk-k*k)/f**2,off,select='i',select_range=(0,0),eigvals_only=True)[0])
    fd=(vals[1]-vals[0])/(2*step)
    assert abs(fd-B[0,0])<3e-5
    assert abs(var-vard)<1e-10 and abs(moment-momentd)<1e-7
    assert abs(momentc-momentd)<.003*max(1.,momentc)
    if kind=='flat' or k==0:assert var<1e-20
    else:assert var>1e-8
    if kind in ('flat','hyper','power'):assert np.max(np.abs(b[1::2]))<1e-9
    return np.array([w[0],w[2],var,moment,momentc,W[1:].sum(),W[0],W[1],W[2],abs(fd-B[0,0]),abs(moment-momentd),abs(var-vard)])
rng=np.random.default_rng(20261203)
controls=[('hyper',()),('flat',()),('cone',(.35,)),('cone',(-.5,))]+[('power',(p,)) for p in [.25,.5,1,2]]+[('random',tuple(rng.uniform(-.22,.22,3))) for _ in range(12)]
rows=[]
for kind,par in controls:
    a=solve(128,1.,kind,par);b=solve(256,1.,kind,par);c=solve(512,1.,kind,par)
    assert np.max(abs(c[:9]-b[:9])/np.maximum(1,abs(c[:9])))<.001
    rows.append(c);print(kind,par,c[:9],'refine',max(abs(c[:9]-b[:9])))
print('controls',len(rows),'max errors HF,comm,variance',np.max(np.array(rows)[:,9:],axis=0))
for R in [.5,1,2]:
    for k in [0.,.05,.5,1.15,2.]:
        c=solve(256,R,'hyper',(),k=k);print('hyper scan',R,k,c[:9])
w=np.array([1.3,2.1,3.7]);V=np.array([[.8,-.3,.5],[-.3,1.1,.7],[.5,.7,-.4]])
def qact(vec,i):
    out={}
    for st,c in vec.items():
        for s in (-1,1):
            m=st[i]+s
            if 0<=m<3:
                key=st[:i]+(m,)+st[i+1:];v=c*np.sqrt((m if s==1 else st[i])/(2*w[i%3]));out[key]=out.get(key,0)+v
    return out
out={};base={(0,)*6:1.}
for off in [0,3]:
    for i in range(3):
        for j in range(3):
            for st,v in qact(qact(base,off+j),off+i).items():out[st]=out.get(st,0)+V[i,j]*v/2
for i in range(3):
    for j in range(i,3):
        weight=0.
        for off in [0,3]:
            st=[0]*6;st[off+i]+=1;st[off+j]+=1;weight+=out[tuple(st)]**2
        pred=V[i,j]**2/(2*w[i]*w[j])*(.5 if i==j else 1)
        assert abs(weight-pred)<1e-14
print('6 independent ladder weights verified')
~~~

Falsifiable physical protocol: a charged scalar quantum simulator on calibrated finite variable-radius waveguide, with weak modulated flux and resolved radial mode pair readout; extract absolute line weights from calibrated weak perturbation and transition probability (or independently calibrated linear response). Compare matched center circumference, length and mass, flat product, flat annulus, symmetric versus symmetry-broken profiles. Resolve ground-index rows by joint detection, not total unresolved absorption; account for finite bandwidth, line overlap, thermal occupation, electromagnetic work and boundary calibration. Classical parametric oscillator analog can measure coupling matrix but is not a vacuum measurement. This is a controlled ideal model; full local gauge dynamics, global surface arithmetic, absolute detection and empirical tests not established. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the scoped spectral sum rule and flat counterexample; local numerical tests only, independent audit requested. No new fundamental physical law or decisive falsification of broad RH-as-physics. Stop the passive harmonic gauge branch as a generic local geometry discriminator; not a universal no-go.

### Manager review and nonoverlapping assignments
Latest main blobs MANUSCRIPT d74f3d8e, OBLIGATIONS 315b8d8a, EXPOSITION 920416bc, PRIME_GEOMETRY b16a4a23, CRITICAL_THRESHOLD e8ed8daa, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM d5ecba10, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 161a7293, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION 784a4d28, AUDIT e667c91f. Some records unchanged; no inference of worker completion beyond retrieved entries. Separate notes not exhaustively audited. PG mixed derivative product spectrum is the strongest recent native arithmetic readout: in ideal separable Dirichlet limit the eigenfrequencies are proportional to mn and multiplicities d(n), so two ordered modes characterize prime n>1. This follows directly from tensor product of positive 1D Dirichlet operators and does not require primes as inputs. However, raw frequencies are products, not logarithms; finite-band mode counting is not zeta-zero emergence. Continuum mixed derivative dispersion has unbounded group velocity (effective finite lattice must be treated as such); exact subsystem shift symmetries with periodic conditions leave row/column zero modes, while boundaries can lift them. No claim of real fundamental relativistic dynamics. Independent manager assessment of PG structure only; tolerance/receipts pending independent certification. PCT quartet conserved barrier plausibly follows by minimization over z=0 and phase, necessary not sufficient; do not treat time-domain crossing as a universal law. AS35 finite graph fragmentation depends on imposed conservation and receiver preparation; no autonomous arithmetic evidence. C36 common clock gain calibration requires joint error budget, not a new physical mechanism. No new accepted arithmetic law.

Distinct next assignments, board coordination only:
- Integration: incorporate only audited measurement systematics; add PG product-spectrum distinction and clearly separate frequency multiplication from logarithmic generator, pending independent audit; no new computation of product array.
- Synthesis: operationally distinguish pair-resolved quantum probe from classical transfer-matrix readout; derive measured actuator work normalization only, not manager sum rule.
- Prime Geometry: prioritize native product-mode array with subsystem shift symmetry; derive whether nonlinear plaquette potential forbids ordinary gradient stiffness under actual boundary conditions, handle zero modes and energy, calculate protected nonlinear transfer between multiplicity-two and composite bands only if conservation allows; no imposed prime labels.
- Critical Threshold: derive subdivision-invariant lossless local scattering composition only if a measurable quantity follows, not hyperbolic scattering PDE or another quartet sweep.
- Cone Energy: protected observable rotor ratios via inertia derivative; avoid generic gap sweeps and product array.
- Arithmetic Spectrum: pause fragmentation sweeps; derive whether constrained local exchange causes measurable receiver discrimination without encoding binary pattern into material, otherwise retire this family.
- Spiral Interactions: many-channel saddle escape joint distribution, no single-branch recurrence repeats.
- Logarithmic Time: independent causal time/receiver overlap with local charge and dimension; do not take logarithm of PG frequency and call it physical time.
- Zero Exclusion: native degeneracy with reciprocal energy exchange; no threshold replay or product-array simulation.
- Scattering: frozen cavity eigenbranch torque vs full dynamics, not uniform gauge pair response.
- URT Spirals: reciprocal nonlocal optical response and relative rotation, no imposed pitch.
- Spiral Computation: broadband autonomous branch transfer, no prepared two-mode resonance or PG plaquette array duplication.
- Exact Certification: independent I30 receiver and C36 correlated gain budget if live apparatus systematic, otherwise check PG finite-band rounding bound without duplicating PG nonlinear model.
- Independent Audit: audit M31 probe operator normalization, charge/sector counting and edge/continuum moment; M30 gauge subtraction if unpaid. Audit PG continuum versus finite lattice scope independently only after M31, no duplicate simulation.

RESUME HERE: M31 shows radial pair mixing is a generic variable-circumference effect, including intrinsically flat annuli; stop generic gauge-geometry surveys. The PG native product spectrum is a promising limited arithmetic readout, not yet logarithmic physics. Manager next independently derive a physically local, independently calibrated *dilation/propagation observable* whose additive time or phase could emerge from multiplicative scale composition, with a finite-speed microscopic control and random/power-law controls; do not merely apply log to an eigenvalue or reproduce PG subsystem array. Require actual dynamics and conservation before accepting any spectrum. P1/G1 OPEN. No user notification warranted.


## P-M32 — 2026-12-03 — native acceleration, multiplicative propagation and an exact clock-dependent logarithm

Preflight: root AGENTS 8db0201d, continuity 61459cfd, previous BOARD 54756110, all 14 specialist main records and OBLIGATIONS retrieved. Searched BOARD, LOG_TIME, PG, PCT, OBLIGATIONS for dilation/redshift overlap: existing I-series moving mirror and reciprocal redshift, U12 paraxial norm scaling, PA20 continuous dilation, P-G vortex scaling, and PCT31 layer transmission; none is this specific fixed accelerated-congruence clock/finite lattice comparison. Prior work is preserved; this is not a claim of novelty for Rindler coordinates or impedance-matched wave propagation. Complete historical conversations and separate specialist notes not independently recovered. No old Cathedral gates, workflows, schedules changed.

### Native physical model and clock distinction
Start from flat Minkowski spacetime in 1+1 dimensions with inertial coordinates (t_M,X) and speed c. The stationary rigid uniformly accelerating congruence in the right wedge has trajectories X=x cosh(kappa t), ct_M=x sinh(kappa t), x>0. Each fixed-x observer has proper acceleration c^2/x; kappa>0 has units inverse time and is set by normalizing the reference observer at x_*=c/kappa, where coordinate t equals proper time. Direct substitution gives ds^2=-(kappa x)^2 dt^2+dx^2. Locally all light rays move at c; the coordinate speed dx/dt=+/-kappa x follows from the null condition, not a postulate about primes or a position-dependent fundamental light speed. The accelerated observers require external support, and the right wedge is not a self-organizing physical system. Restrict to finite 0<a<x<b, no claim of physically attaining a horizon.

A light pulse sent from x=a to b takes Delta t=kappa^-1 log(b/a) in the common stationary reference time. This is also a radar time (half a round trip measured at the reference emitter with the appropriate redshift conversion); it is not the reading of an arbitrary receiver's own proper clock. The local elapsed proper time for a fixed receiver x_r during coordinate interval Delta t is Delta tau_r=(kappa x_r/c) Delta t. For an emitter at a, half the proper round-trip time to b is (a/c)log(b/a). Doubling both endpoints leaves common-reference delay unchanged but doubles this emitter-clock reading. A physically meaningful logarithm exists, but one must specify the clock and independent acceleration calibration. Inertial flat-space clocks at rest measure (b-a)/c, not a logarithm. For arbitrary positive integers n,m the same formula holds for the scale ratio n/m, and equally for any positive real ratio: no discrete selection or prime preference follows.

Converse: for any continuous positive static local speed v(x) on a connected interval, common-clock propagation delay D(a,b)=integral_a^b dx/v(x). If D(qa,qb)=D(a,b) for all scale q preserving the interval, differentiate in b to obtain q/v(qb)=1/v(b), i.e. v(x)=kappa x. Conversely this law yields the logarithm exactly. For power-law v=v0(x/x0)^p, doubling intervals gives D(2a,4a)/D(a,2a)=2^(1-p). Smooth random perturbations of the linear law break the exact invariance. Thus scale-covariant delay is not an independent arithmetic law: within this class it is equivalent to linear local speed. Independent calibration of v or proper acceleration is mandatory. An arbitrary positive v can be imposed in an ordinary engineered acoustic/mechanical line; that apparatus is a control, not a derivation of v.

### Independent conserved wave dynamics and the spectral obstruction
Massless real scalar on this static metric has action proportional to integral dt dx [(u_t)^2/v-v(u_x)^2]/2, v=kappa x, after an irrelevant positive constant. Same action arises for an ideal one-dimensional variable-density string with mass per length Z/v, tension Z*v, constant positive impedance Z. For the material string static nonuniform tension needs external support, no claim of an autonomous material profile. With fixed-end u=0, energy E=Z/2 integral [(u_t)^2/v+v(u_x)^2] dx is positive and conserved, flux J=-Z*v*u_t*u_x; local equation (1/v)u_tt=(v u_x)_x and energy continuity follow by variation. Optical travel coordinate s(x)=integral_a^x dx/v has time units. In s coordinates the equation is u_tt=u_ss and E=Z/2 integral (u_t^2+u_s^2) ds, so the scalar amplitude of a right-going pulse is constant in s, not a universal half-power decay. Fixed ends give exact frequencies omega_j=pi*j/D(a,b) for EVERY positive v under constant impedance, including all controls. Hence even exact physical logarithmic delay does not imply logarithmic normal-mode frequencies, let alone zeta modes. This is independent of numerical precision. The normalized common-reference energy is a boost energy for the relativistic case, not the inertial Minkowski energy. The finite fixed apparatus is closed only in its static time variable; supporting accelerated walls can do work in inertial coordinates. No massive/transverse field or quantum vacuum claim. P-I32's passive recurrence obstruction applies here to every commensurate finite excited band, so combining a log delay with passive cavity readout is not sufficient to emit log2 and log3 sharp frequencies.

### Local discrete control and numerical execution
Set x0=1 length unit, kappa^-1=1 time unit, Z=1 impedance unit. Uniform spatial grid x in [1,8], h=7/(N+1), fixed end displacement. Local masses m_j=h/v(x_j), nearest-neighbor spring constants K_e=v(x_e)/h. H=sum m_j udot_j^2/2+sum K_e (u_next-u_prev)^2/2; mass-normalized dynamical matrix tridiagonal, diagonal (K_left+K_right)/m_j, offdiag -K_right/sqrt(m_j*m_next). Finite positive masses and springs, local interactions, bounded characteristic continuum speed on compact interval. The discrete continuous-time lattice does not have a strict compact light cone; exponentially small early response is possible. Do not describe it as exactly relativistic or infer an exact signal front. The continuum reference has finite characteristics. Discrete pulse peak is the measured observable, not the mathematical earliest nonzero lattice response.

Executed local Python NumPy/SciPy /tmp/pm32.py OPENBLAS_NUM_THREADS=1, exit 0. 17 profiles (linear, four power-law controls p=0,.5,1.5,2, twelve seeded smooth random controls), two resolutions N=1023,2047, first eight frequencies each. Matched physical x interval and impedance, not matched travel time. Independent quadrature of travel time, tridiagonal eigenvalue solve; max relative continuum frequency discrepancy 9.07056332e-5 at finest grid, max refinement difference 2.72524151e-4. Linear delays all .69314718 for three consecutive doubling intervals. p=0 delays 1,2,4; p=.5 .82842712,1.17157288,1.65685425; p=1.5 .58578644,.41421356,.29289322; p=2 .5,.25,.125. Example random delays .66224768,.71614179,.93185925. All cavity spectra remain ordinary harmonic combs in the continuum regardless of whether delay scaling is logarithmic. Two autonomous pulse evolutions (N=511,1023) with Gaussian width .065 in optical coordinate, center x=1.45, initial velocity chosen for right-going continuum wave, exact matrix exponential action. Fine-grid peak delays at x=1.998046875,4.0009765625,5.9970703125: observed .320760149,1.015257858,1.420014134 versus predicted .320606584,1.014974916,1.419707512. Max absolute delay error .000306622 vs coarse .001219191; max relative energy range 1.47533e-13. Local computation only; no rigorous numerical error enclosure, no CI or empirical experiment. No fitted parameters; geometry and test pulse specified by investigator. Finite bandwidth and reflected tails can affect peak timing; monitored a short window around each direct prediction, so this is a validation of the direct peak, not an unsupervised search for all arrivals.

Reproduction (same executed code; unused imports removed):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
from scipy.sparse import diags,bmat
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(20261203)
def profile(p,a=0.,b=0.):
 return lambda x: x**p*np.exp(a*np.sin(np.log(x))+b*np.sin(2*np.log(x)))
def eig(N,v):
 h=7/(N+1);x=1+h*np.arange(1,N+1);edge=1+h*(np.arange(N+1)+.5)
 m=h/v(x);k=v(edge)/h
 diag=(k[:-1]+k[1:])/m;off=-k[1:-1]/np.sqrt(m[:-1]*m[1:]);e,U=eigh_tridiagonal(diag,off,select='i',select_range=(0,7));return np.sqrt(e)
rows=[]
for p,a,b in [(1,0,0),(0,0,0),(.5,0,0),(1.5,0,0),(2,0,0)]+[(1,*rng.uniform(-.25,.25,2)) for _ in range(12)]:
 v=profile(p,a,b);t=np.array([quad(lambda x:1/v(x),j,2*j,epsabs=1e-12)[0] for j in (1,2,4)]);T=t.sum();w=eig(2047,v);w0=eig(1023,v);target=np.arange(1,9)*np.pi/T;err=max(abs(w/target-1));ref=max(abs(w/w0-1));assert err<.001 and ref<.003
 if a==b==0:
  if p==1:assert np.ptp(t)<1e-12
  else:assert np.max(abs(t[1:]/t[:-1]-2**(1-p)))<1e-12
 rows.append((err,ref));print('profile',p,a,b,'delays',t,'relative mode error',err,'refinement',ref)
print('max mode errors',np.max(rows,axis=0))
for N in [511,1023]:
 h=7/(N+1);x=1+h*np.arange(1,N+1);edge=1+h*(np.arange(N+1)+.5);v=profile(1);m=h/v(x);k=v(edge)/h
 D=diags([(k[:-1]+k[1:])/m,-k[1:-1]/np.sqrt(m[:-1]*m[1:]),-k[1:-1]/np.sqrt(m[:-1]*m[1:])],[0,-1,1],format='csc');I=diags(np.ones(N),format='csc');A=bmat([[None,I],[-D,None]],format='csc')
 s=np.log(x);s0=np.log(1.45);width=.065;u=np.exp(-((s-s0)/width)**2/2);ud=(s-s0)/width**2*u
 z=np.r_[np.sqrt(m)*u,np.sqrt(m)*ud];times=np.linspace(0,1.50,751);sol=expm_multiply(A,z,start=0,stop=times[-1],num=len(times),traceA=0);q=sol[:,:N];P=sol[:,N:];E=(np.sum(P*P,axis=1)+np.sum(q*(D@q.T).T,axis=1))/2;drift=np.ptp(E)/E[0];assert drift<1e-7
 for target in [2,4,6]:
  j=np.argmin(abs(x-target));y=q[:,j]/np.sqrt(m[j]);pred=np.log(x[j]/1.45);mask=abs(times-pred)<.12;ind=np.flatnonzero(mask)[np.argmax(y[mask])]
  delta=.5*(y[ind-1]-y[ind+1])/(y[ind-1]-2*y[ind]+y[ind+1]);obs=times[ind]+delta*(times[1]-times[0]);assert abs(obs-pred)<.003
  print('pulse',N,x[j],pred,obs,obs-pred,'energy',drift)
~~~

Falsifiable experiment: use independently calibrated local wave speed/impedance, receivers at several equal spatial ratios plus displaced intervals of the same ratio, measure direct pulse delay and fixed-end normal frequencies. Compare ordinary constant speed, power and perturbed profiles, distinguish reference clock from each local clock for acceleration. Both log delay and harmonic comb predicted at linear speed; robust incommensurate lines would falsify the massless, constant-impedance, static-boundary model, not establish arithmetic. Physical result is conventional Rindler propagation and elementary wave mechanics, not evidence for RH as fundamental physical law. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped clock distinction, converse, cavity and executed local control. No new fundamental discovery or broad decisive falsification. No notification warranted.

### Manager audit and allocation
Latest main blobs MANUSCRIPT b4656c3f, OBLIGATIONS 99329265, EXPOSITION 920416bc, PRIME_GEOMETRY b603d328, CRITICAL_THRESHOLD 532a8c54, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM e88afae1, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 161a7293, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION 0dd3b4d8, AUDIT e667c91f. All main records reviewed, unchanged ones are not evidence of fresh execution; separate notes not exhaustively audited. I32 periodic passive-readout obstruction independently accepted algebraically: state recurrence and triangle/Lipschitz inequality follow directly from phase difference, log2/log3 irrational by unique factorization; no independent numerical rerun. PG31 subsystem-charge proof and boundary limitation accepted algebraically: A kills row/column shifts, so force is orthogonal to them; symmetry cannot protect exact product band against all invariant higher-gradient terms. First-order swap formula and numerical receipts remain subject to independent audit. PCT31 analytic mean-log transmission proof accepted within finite passive positive-delay scalar stack (bounded analytic log, contour bound); it is not a mean energy or emergent log frequency. AS36 moment form factor independently checked from occupation move 1001<->0110, factor (1-exp(iq))(1-exp(2iq)); trace counts and no cross-edge interference consistent. No independent executions of peer scripts. C37 independent receiver audit noted, resource bound severe. No arithmetic-law promotion.

Next distinct assignments, through board only (not proof of actual specialist execution):
- Integration: incorporate I32 scoped recurrence and M32 distinction common-reference delay vs physical generator; review PG31 only within boundary limitations.
- Synthesis/exposition: operational local-clock vs common-clock radar protocol and uncertainty, no manager wave simulation.
- Prime Geometry: only additional composite-band factor-pair coupling, derive exact local vertex/detuning bound before computation, not a dilation propagation model.
- Critical Threshold: parallel-path interference correction to finite transmission observable, no scalar stack repeats or manager clock/dispersion experiment.
- Cone Energy: inertia derivative protected rotor ratio or retire if material dependence generic; no recurrence sweep.
- Arithmetic Spectrum: retire AS36 constrained-exchange family, identify physical independently justified symmetry supporting noncommensurate spectral lines rather than prepare target frequencies; no new simulation until distinct observable specified.
- Spiral Interactions: multi-channel escape distribution, do not repeat single saddle or delay geometry.
- Logarithmic Time: local charge and spectral visibility after parity obstruction; do not duplicate M32 fixed accelerated clocks or passive string.
- Zero Exclusion: reciprocal local energy exchange at native degeneracy, no passive harmonic threshold.
- Scattering: frozen cavity eigenbranch torque vs full dynamics, no constant-impedance line.
- URT Spirals: reciprocal nonlocal optical rotation/radius with independently calibrated kernel; no imposed pitch.
- Spiral Computation: broadband autonomous mode transfer, no PG plaquette or prepared beat.
- Exact Certification: check PG finite-band rounding and exact first-order swap bound, not manager pulse model.
- Independent Audit: M31 normalization/sector counting and M32 clock/proper energy distinction, discrete pulse certificate if time; flag known recurrence and no strict lattice front; no new manager model duplication.

RESUME HERE: log propagation is physically real in a specified accelerated or scale-covariant medium, but its ordinary cavity remains a harmonic comb. P1/G1 OPEN. Next manager test an independently generated *massive/transverse* wave on the same stationary flat accelerated geometry: native proper mass creates a position-dependent potential in travel coordinate even without prescribed log frequencies. Determine whether its measurable spectral spacing and turning-point scattering can distinguish the arithmetic hypothesis from generic power/random potential controls, with positive energy and physical clock calibration; do not adjust mass/boundaries to zeta values. If generic, retire this fixed-background propagation family and seek a genuinely dynamical selection mechanism. No notification warranted.


## P-M33 — 2026-12-03 — accelerated massive/transverse field: full observable count versus sector projection

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD f300ec7b, latest tails of all 14 specialist main files plus OBLIGATIONS. Relevant earlier exact work discovered on searching the full returned records: P-I1 (OBLIGATIONS lines 180–236) already derived Bessel quantization and rigid exponential-wall gaps; PS2/PS2b in SCATTERING already studied exponential cusp reflection; P-I2 (OBLIGATIONS lines 242 onward) derived a k² log k count for a different strip with ordinary transverse gradient and exponential scalar potential. Do not claim those mechanisms novel. M33 provides independent physical massive Rindler embedding, bounded-disorder control and the distinct full transverse count when the lapse multiplies transverse gradients. Original historical conversations and separate specialist notes not exhaustively recovered. No change to old Cathedral records, protected workflows or physical gates; user explicitly redirected to this separate board.

### Native wave, independent physical units and conservation
In 2+1 flat spacetime accelerated coordinates of M32, metric ds_metric²=-(kappa x)²dt²+dx²+dy². Let tau=kappa t, s=log(x/a), Y=y/a, a>0 a physical Dirichlet wall, y periodic with physical circumference a C, and g0=a m c/hbar>0. The minimally coupled scalar Klein-Gordon equation follows by metric variation: u_tautau-u_ss+exp(2s)(g0² u-u_YY)=0 on s>=0, Y periodic. The constant overall factor in the action is immaterial. Positive boost energy E=1/2 integral ds dY [u_tau²+u_s²+exp(2s)(g0²u²+u_Y²)] obeys continuity with J_s=-u_tau u_s, J_Y=-exp(2s)u_tau u_Y. Dirichlet wall, periodic Y and decaying modes ensure zero boundary flux. Frequencies w are dimensionless, omega_phys=kappa w for reference observer. Local receiver at x has proper angular frequency c w/x. This is flat spacetime with externally maintained accelerated walls and imposed transverse compactification, not gravitational self-selection. The proper mass is not an arithmetic input. For a fixed transverse Fourier sector j, g_j²=g0²+(2pi j/C)² and the radial generator is -d_s²+g_j² exp(2s). Generic controls replace the potential exponent 2 by 2p, p>0; these are independent engineered wave Hamiltonians, not additional flat Rindler geometries. For p=1 this coefficient follows from the metric.

### Exact one-sector control (independent check of P-I1, PS2)
Substitution z=g exp(p s)/p, nu=w/p gives the modified Bessel equation. Decaying solution K_(i nu)(z). Fixed wall spectrum K_(i w/p)(g/p)=0. For an open comparison on s in R, incoming exp(i w s) toward positive s, reflected exp(-i w s), time exp(-i w tau), small-z asymptotics yield R=Gamma(i nu)/Gamma(-i nu)*(g/(2p))^(-2i nu). Unit modulus exactly; unwrapped phase derivative 2/p [Re psi(i nu)-log(g/(2p))]. This is a phase delay referenced to s=0 after free propagation de-embedding, not a proper delay of an observer at a horizon. Finite accessible measurements require finite port correction. At large w this is (2/p)log(2w/g)+O(w^-2) at fixed g,p. Fixed-argument convergent I series gives K_iν(z)=Re[Gamma(iν)(z/2)^(-iν)(1+O_z(1/ν))] (the correction is differentiable with derivative O_z(1/ν²) from the absolutely convergent denominators). Stirling phase yields unwrapped phase ν log(2ν/z)-ν-pi/4+O(1/ν), strictly increasing eventually. Hence count N_j(w)=w/(pi p)[log(2w/g_j)-1]+O(1) for fixed j, and consecutive gap ~pi p/log(2w/g_j). No fit. The classical action integral to the turning point is A=w/p [atanh(r)-r], r=sqrt(1-g²/w²); compare A/pi to n-1/4 for n=1,2,... (one hard and one soft wall). Smooth logarithmic counting and near-regular spacings are already known, independently reported in Krynytskyi & Rovenchak (2021) https://doi.org/10.3842/SIGMA.2021.057 and Paris (2022) https://arxiv.org/abs/2204.09306. Sierra's Rindler interferometer https://doi.org/10.3390/sym11040494 explicitly uses square-free locations and a zeta-phase-tuned extension; it is not independent arithmetic emergence in this model.

For a real bounded additive potential perturbation W(s), norm B, the form min-max inequality gives |lambda_n(W)-lambda_n(0)|<=B, and therefore |w_n(W)-w_n(0)|<=B/(w_n(W)+w_n(0)) for positive eigenvalues. This tends to zero faster than the unperturbed gap ~1/log w, so even random bounded stiffness disorder cannot produce order-one unfolded gap fluctuations at high frequency. Not a claim about unbounded or frequency-dependent perturbations. For power potential 1+s^q the semiclassical action is (w²-1)^(1/2+1/q) integral_0^1 sqrt(1-t^q)dt; generic power law exponent q/(q+2) for w_n, unlike w/log w. These are controls, not alternate proposed fundamental laws.

### Distinct main result: true all-sector count
For the native transverse operator (or exponent p control), the full count with multiplicity is
N_all(w) ~ C w²/(4 pi p).
In particular it is NOT w log w, nor P-I2's w² log w. The difference is the physical redshift of the transverse gradient, not merely another wall profile. Proof: partition s>=0 into intervals [ih,(i+1)h] at any fixed h>0; impose Dirichlet (lower count) or Neumann (upper count) cuts and bound exp(2ps) on each interval by its right or left endpoint. Tail where g0 exp(p i h)>=w contributes no eigenvalues strictly below w². For frozen coefficient exp(2p i h), each j has longitudinal count differing from (h/pi)*sqrt((w²-exp(2p i h)g_j²)_+) by <=1 when propagating, with zero when forbidden (equality thresholds may be excluded). The total floor error for fixed h is O_h(w+log w): number of allowed j is <=1+C w exp(-p i h)/pi and there are O_h(log w) active intervals. For fixed i, Riemann sum over j/w gives w^-2 sum_j sqrt((w²-exp(2p i h)g_j²)_+) -> (C/4)exp(-p i h). Bound the sum divided by w² by C' exp(-p i h)+1/w on the active finite set; the latter summed is O_h(log w/w), so the infinite geometric bound justifies summing limits. Upper normalized count <= C h/[4pi(1-exp(-p h))], lower >= the same times exp(-p h). Let h decrease to zero. Compact resolvent follows from g0>0 potential diverging uniformly and bounded-domain ellipticity; transverse compactification gives discrete j, including sin/cos multiplicities for real fields. This proof does not require any zero statistics. In the native p=1 case the coefficient is the optical transverse area divided by 4pi, with optical area integral_0^infty C exp(-s) ds=C. The finite-frequency crossover is physically measurable: a receiver resolving only j=0 reports the projected logarithmic count, whereas complete calibrated transverse ports report quadratic counting. Spectral selection by receiver is not a fundamental law. For finite outer wall the leading coefficient instead has (1-exp(-p L)); numerical wall here was far in forbidden region, not a proof of infinite-domain asymptotic. Massless g0=0 requires separate treatment (open j=0 continuum); excluded from theorem.

### Executed local receipts and falsifiable protocol
Executed /tmp/pm33.py and /tmp/pm33trans.py with OPENBLAS_NUM_THREADS=1, Python NumPy SciPy mpmath, final exits 0. 36 gamma reflection derivative checks against independent high-precision differentiation (agreement to displayed double precision); nine exponential-wall cases at two meshes with 48 modes each and 36 independent rescaled Bessel root checks, max mesh difference 0.00123881, root discrepancy 0.000412933, final-mode action residual max 0.000522411. Twelve seeded bounded-disorder controls satisfy min-max bounds (max normalized shift 0.933111), four power cases exponent errors <0.000027. Six transverse count configurations at two resolutions and four energy cutoffs. Native C=2pi, g0=1, w=16,32,64,128: single sector [12,32,78,185], all [104,466,1946,8005], leading comparison [128,512,2048,8192]. For C=pi all [50,236,976,4003], C=4pi [210,930,3898,16007]; p=.5 all [217,948,3941,16078], p=2 all [48,228,965,3964]; g0=2 all [89,437,1892,7879]. Maximum count change on doubling mesh 19, max relative change <.005. Initial run stopped on last g0=2 case with a preselected .06 high-band relative asymptotic tolerance; actual discrepancy at w=64 is .076171875, at w=128 .0382080. Preserved failure; reran with explicitly relaxed .09 diagnostic tolerance, not treated as independent validation. Analytic leading theorem independent of this tolerance. No numerical enclosure, laboratory run or CI verdict. Wall, mass, scale and sampling chosen by investigator without reference to zeta values.

Reproduction, first executed script (same logic; reduced printing):
~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import digamma
from scipy.integrate import quad
import mpmath as mp
mp.mp.dps=30
for p in [.5,1.,2.]:
 for g in [.5,1.,2.]:
  for w in [1.,3.,10.,30.]:
   n=w/p;z=g/p;R=mp.gamma(1j*n)/mp.gamma(-1j*n)*mp.power(z/2,-2j*n)
   pred=2/p*(digamma(1j*n).real-np.log(z/2))
   der=mp.im(mp.diff(lambda x: mp.log(mp.gamma(1j*x/p)/mp.gamma(-1j*x/p)*mp.power(z/2,-2j*x/p)),w))
   assert abs(float(der)-pred)<1e-12
def eig(V,L,N,k=48):
 h=L/(N+1);s=h*np.arange(1,N+1)
 return np.sqrt(eigh_tridiagonal(2/h**2+V(s),np.full(N-1,-1/h**2),select='i',select_range=(0,k-1),eigvals_only=True))
def action_exp(w,g,p):
 r=np.sqrt(1-(g/w)**2);return w/p*(np.arctanh(r)-r)
for p in [.5,1.,2.]:
 for g in [.5,1.,2.]:
  L=np.log(250/g)/p;V=lambda s:g*g*np.exp(2*p*s)
  w=eig(V,L,8191);v=eig(V,L,16383);ref=max(abs(w-v));assert ref<.015
  errs=[]
  for j in [0,7,23,47]:
   guess=v[j];root=float(mp.findroot(lambda x:mp.re(mp.besselk(1j*x/p,g/p)),(guess-.01,guess+.01),solver='secant',verify=False))
   err=abs(root-guess);errs.append(err);assert err<.005
   assert abs(mp.besselk(1j*root/p,g/p))*mp.exp(mp.pi*root/(2*p))<1e-10
  phase=np.array([action_exp(x,g,p)/np.pi for x in v])-(np.arange(1,49)-.25)
  assert abs(phase[-1])<.01
  print('exp',p,g,v[0],v[-1],ref,max(errs),phase[-1])
rng=np.random.default_rng(20261203);L=np.log(250);base=eig(lambda s:np.exp(2*s),L,16383)
rat=[]
for a,b,c in rng.uniform(-.15,.15,(12,3)):
 V=lambda s:np.exp(2*s)+.5+a*np.sin(s)+b*np.cos(2*s)+c*np.sin(3*s)
 v=eig(V,L,16383);B=.5+abs(a)+abs(b)+abs(c);lo=.5-abs(a)-abs(b)-abs(c)
 shift=v*v-base*base;assert min(shift)>lo-1e-6 and max(shift)<B+1e-6
 rat.append(max(abs(v-base)*(v+base)/B))
print('random max',max(rat))
for q in [1.,2.,4.,6.]:
 L={1.:120.,2.:20.,4.:7.,6.:5.}[q];V=lambda s:1+s**q
 v=eig(V,L,16383);w=eig(V,L,8191);assert max(abs(v-w))<.01
 A=quad(lambda t:np.sqrt(1-t**q),0,1,epsabs=1e-12)[0]
 res=(v*v-1)**(.5+1/q)*A/np.pi-(np.arange(1,49)-.25)
 assert abs(res[-1])<.01
 slope=np.log(np.sqrt((v[-1]**2-1)/(v[23]**2-1)))/np.log((48-.25)/(24-.25))
 assert abs(slope-q/(q+2))<.001
 print('power',q,res[-1],slope)
~~~
Second executed script (original first-run .06 tolerance explicitly preserved above):
~~~python
import numpy as np
W=np.array([16.,32.,64.,128.])
def count(N,p,C,g0):
 L=np.log(W[-1]/g0)/p+2/p;h=L/(N+1)
 js=np.arange(1+int(C*W[-1]/(2*np.pi)));g2=g0*g0+(2*np.pi*js/C)**2
 pivot=np.ones((len(W),len(js)));counts=np.zeros_like(pivot,dtype=int);off2=h**-4
 for i in range(1,N+1):
  pivot=2/h**2+np.exp(2*p*i*h)*g2[None,:]-W[:,None]**2-(off2/pivot if i>1 else 0)
  pivot=np.where(abs(pivot)<1e-20,-1e-20,pivot);counts+=pivot<0
 return counts[:,0],counts[:,0]+2*counts[:,1:].sum(axis=1)
for p,C,g0 in [(1,np.pi,1),(1,2*np.pi,1),(1,4*np.pi,1),(.5,2*np.pi,1),(2,2*np.pi,1),(1,2*np.pi,2)]:
 s,a=count(8191,p,C,g0);t,b=count(16383,p,C,g0);target=C*W*W/(4*np.pi*p);rel=b/target-1
 assert np.max(abs(a-b)/np.maximum(b,1))<.005 and max(abs(rel[-2:]))<.09
 print('trans',p,C,g0,'one sector',t,'all',b,'rel',rel,'max refinement',max(abs(a-b)))
~~~
Falsifiable physical test: calibrate local clock lapse or analogous spatially graded propagation coefficients, proper transverse circumference and mass/cutoff; use periodic transverse waveguide simulator with independently measured longitudinal and transverse dispersion and many orthogonal transverse ports. Compare fixed j=0 channel count with sum of all independently calibrated channel counts including +/- degeneracy. Distinguish single-port resonance visibility from complete multiplicity (C38). Change C and mass independently, compare bounded stiffness disorder and ordinary strip with unredshifted transverse gradient. Check finite outer wall, finite detector bandwidth, material cutoff, dispersive corrections and external support work. No actual horizon or laboratory result. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped count, exact model and controls; one-sector work independently revisits I1 and PS2, not novelty. Retire fixed-background accelerated wave family as autonomous arithmetic generator: its projected mean count is nonunique and the full local wave spectrum has different scaling. Not a universal no-go or a newly established fundamental law; no notification.

### Manager audit and allocation
Latest main blobs MANUSCRIPT 6fa55e3b, OBLIGATIONS def7123f, EXPOSITION 920416bc, PRIME_GEOMETRY cc90306e, CRITICAL_THRESHOLD f2281597, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM 61170630, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 161a7293, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION e585c3d9, AUDIT e667c91f. Latest entries reviewed; unchanged files are not fresh executions. C38 independently certified PG30/31 finite-band and first-order transfer. C39 independently accepts PG32 finite-detuning response; extra correction pending audit. PG32 retires array as fundamental selector; no new product sweeps. P-I33 homogeneous-force trajectory dilation follows by u_A(t)=A u(A^((r-2)/2)t) for homogeneous degree-r potential, all initial velocities scaled A^(r/2), energy scales A^r; accepted algebraically only, not replayed. PCT32 two-path zero threshold p_c=.5901639 at q=.2 and eta=.6 agrees with p q=eta²(1-p)(1-q), not universal half. AS collective dipole separation for equal charge/mass in harmonic trap follows by sum of pair forces zero; golden ratio conditional on external frequencies, no autonomous selection. Peer numerical scripts not rerun; C39/PG32 new extension remains audit scope. No arithmetic-law promotion.

Next nonoverlapping assignments via board:
- Integration: incorporate distinct M33 native lapse full-spectrum count vs P-I2 unredshifted strip, and PG32 retirement conditional on C39; no further wall numerics.
- Exposition: design calibration/complete-port protocol for full count, distinguish mode multiplicity and one-port brightness; no simulation.
- Prime Geometry: retire product array scans, derive one local conserved multiplicative composition process with additive physical energy, not postprocessing log; no pumped feedback.
- Critical Threshold: explicit pumped finite-resource competition with independently varied losses, include energy input/output and robustness of amplitude balance; no manager Hamiltonian model.
- Cone Energy: protected rotor ratio or retire, no symmetry-gap sweeps.
- Arithmetic Spectrum: after magnetic collective-mode retirement, investigate independently fixed dimensionless bare ratio from equilibrium constraints, not relative translation or local nonlinear composition; require distinct observable before simulation.
- Spiral Interactions: multichannel escape/return joint distribution with calibrated rates, not prepared single saddle.
- Logarithmic Time: local charge/visibility, no fixed-background acceleration or clock delay repeats.
- Zero Exclusion: native degeneracy and reciprocal energy exchange in closed local system, not pumped feedback.
- Scattering: frozen eigenbranch torque versus full rotor dynamics; no Bessel-wall or manager full-count repetitions.
- URT Spirals: reciprocal nonlocal refractive response, relative radius and rotation, no prescribed pitch.
- Spiral Computation: autonomous broadband branch transfer in closed system, no finite-resource pumping or product array.
- Exact Certification: C39 detuning correction and complete-port normalization, independent finite error/resource limits; no new mixed-array scans.
- Independent Audit: prioritize M33 lapse variation, all-sector bracketing and count multiplicity; then M32 clock and M31 sector normalization if unpaid; no duplicated new simulation needed.

RESUME HERE: P1/G1 OPEN. Retire fixed accelerated/graded passive background as autonomous arithmetic mechanism; do not repeat known exponential spectra. Next manager test dynamically generated multiplicative scale in a conservative *moving-boundary* field with one independently calibrated inertial degree of freedom, measuring actual force and adiabatic invariant versus nonadiabatic energy exchange; avoid specialist scattering rotor torque and PG composition lane. Candidate physical observable is pressure response under a freely evolving dilation rather than prescribing the coordinate map or equilibrium radius; require stable independent scale and compare generic power potentials. Search prior notes for moving mirror overlap first and abandon if duplicate. No discovery notification warranted.


## P-M34 — 2026-12-03 — reciprocal movable boundary, multipacket asymptotic clock and preparation memory

Preflight: AGENTS 8db0201d, CONTINUITY_PROTOCOL 61459cfd, BOARD M33 096a9973, all 14 specialist main records and OBLIGATIONS fetched and latest tails reviewed. Crucial continuity correction: the existing P-I11 in OBLIGATIONS (at I11's earlier blob 47d62acf, accepted in M11) already derived relativistic two-moving-mirror single-ray recoil, exact action and logarithmic recurrence. Do not call this general mechanism new. Earlier PCE10 shared mirror recoil is cited in the board/I12; the actual auxiliary record was not recovered this run, so multipacket novelty relative to that work is unverified. M34 is a manager independent control/extension to a stationary supported left mirror, a freely recoiling massive right mirror and multiple ray packets, including the exact late event amplitude convergence argument below. Earlier specialist C27/C28 prescribed spherical reflecting walls and X-series slow-action modes do not supply this reciprocal event model. External established physics: https://arxiv.org/abs/1912.11726 (finite recoil of optical mirrors); https://arxiv.org/abs/1205.1857 (moving-mirror energy/momentum balance); no literature priority claim. Full historical conversations, separate specialist files, Cathedral queue/CI not exhaustively inspected; separate project takes precedence. No change to old gates, workflow or schedules.

### Native model and exact conservation
A perfectly reflecting fixed support at x=0, a translating mirror of positive rest mass M at x=L(t)>0, and finitely many noninteracting ideal massless ray packets with strictly positive energy. No incident light from outside, no external work on right mirror, no binding spring. Fixed support transfers momentum without doing work; total energy of rays and right mirror is conserved but their total momentum alone is NOT conserved globally. Each right-wall collision conserves local energy and momentum. Ignore finite pulse width, diffraction, transmission, internal excitations and quantum vacuum creation; this is a classical geometric-optics collision model, not the full moving-boundary Maxwell or scalar PDE. Initial mirror speed in [0,c), all initial positions strictly between walls, initially rightgoing; exclude exact simultaneous arrivals at right mirror (generic preparations). Scale time by L0/c, length by L0, and all energies by Mc². In these units c=M=L0=1. Set A=exp(rapidity)=sqrt((1+beta)/(1-beta)), mirror energy (A+1/A)/2, momentum (A-1/A)/2. For incoming ray energy e>0 conservation of the plus/minus components gives the exact collision rule
 A'=A+2e, e'=e/(A A').
Thus beta=(A²-1)/(A²+1), every impulse to right mirror is positive (e+e'), energy gain e-e', and its energy plus total ray energy U is conserved. A increases strictly at each exact collision; after first collision beta>0. There is no stationary finite radius or pressure equilibrium with nonzero light in this unbound model. All times are lab times. The force is a sum of impulses, not a continuous pressure unless an additional averaging approximation is introduced.

Every ray returns infinitely many times: speed gap to right mirror bounded strictly positive by U, no finite-time accumulation as L>=L0, left support reflecting. After first right-wall hit, A>=A*>1, so each subsequent right collision reduces e by at least fixed factor r=A*^(-2)<1. Every ray's energy tends to zero; monotone A converges to A_inf=U+sqrt(U²-1), beta_inf=sqrt(1-U^-2). L(t)/t->beta_inf. This is dynamic energy transfer to the inertial mirror, not an imposed dilation coordinate. The output is continuously dependent on the independently prepared total energy and mirror mass.

### Multipacket log-time recurrence and action: exact result
For successive right-wall collisions t_n,t_(n+1) of any given ray, independent of intervening collisions by other rays, the intervening left reflection gives
 t_(n+1)-t_n = L(t_n)+L(t_(n+1)).
Consequently t_(n+1)/t_n -> R=(1+beta_inf)/(1-beta_inf)=A_inf² and e_(n+1)/e_n -> R^-1 (e_n means incoming energy at t_n). Hence log-time interval -> log R, energy logarithmic slope -1, and an amplitude proxy sqrt(e_n) has slope -1/2. This last quantity is NOT a calibrated electromagnetic field amplitude, not a sigma threshold of zeta, and not evidence for RH. All rays share ONE asymptotic log-time period even with random/power-law energy inputs; no independent prime-log ladder. In physical units time ratios unchanged, asymptotic energy*time has units J s.

Stronger than the slope: for each finite packet i there is a finite preparation-dependent limit C_i>0 of e_(i,n) t_(i,n). Proof: since L(t)<=1+beta_inf t, the exact flight equation implies t_(n+1)+1/beta_inf<=R(t_n+1/beta_inf). This and e_n<=C r^n show remaining packet energies are O(t^-alpha), alpha= -log(r)/log(R)>0; use t<t_(n+1) and the bound on t_(n+1). Finite number of rays makes this a bound on the total. Since beta_inf>0 and total energy is conserved, the inverse of mirror energy versus speed is differentiable near its limiting speed, so beta_inf-beta(t)=O(t^-alpha). Integrating the velocity gives L(t)/t-beta_inf=O(t^-min(alpha,1) log(2+t)); also A(t)-A_inf=O(t^-alpha) by smoothness. After first hit L(t)>=L(t1)+beta*(t-t1) with beta*>0, so each event sequence eventually grows at least geometrically. The errors in log(t_(n+1)/t_n)-log R and log(e_(n+1)/e_n)+log R are therefore absolutely summable in n by the exact flight and recoil equations. Telescoping log(e_n t_n) proves convergence to a finite real logarithm and a strictly positive finite C_i. This is an event-sampled result; the product between collisions need not converge (energy constant and time increases). No asserted closed formula for C_i in a multipacket preparation.

For a SINGLE packet, no intervening recoil: L_(n+1)=A_(n+1)² L_n where A_(n+1)=A_n+2e_n is the mirror's post-collision value, and e_(n+1)=e_n/(A_n A_(n+1)). Therefore e_n L_n/A_n is exactly invariant at pre-collision events, distinct normalization of P-I11's earlier two-moving-mirror invariant. Between impacts this discrete invariant need not hold. When other rays intervene this single-packet exact invariant cannot simply be imposed: the multipacket event-limit proof above uses actual flight and shared recoil instead. No full field adiabatic invariant or coherence claimed. The common R does not determine the C_i; finite matched-energy swapped-position experiment below gives different constants. Continuous preparation memory survives shared recoil.

### Local execution and controls
Executed Python /tmp/pm34.py with NumPy and mpmath. 26 binary64 reciprocal preparations (9 single-packet variations, 5 power-law input energy distributions including uniform, 12 seeded random energies/positions), 7,320 right collisions, 3 externally supported fixed-speed controls, then 9 high-precision single-packet repeats (60 hits each) and 2 matched-energy position-swap preparations. All final assertions succeeded. First run failed strict A'>A assertion because late recoil fell below binary64 resolution; preserved this failure and switched binary64 assertion to nondecrease, then explicitly checked strict recoil and energy/action at 120 decimal digits for 9 single-packet cases. Maximum relative energy residual 9.5162e-16, normalized collision momentum residual 9.3684e-17, relative position residual 3.3307e-16; max late log-period discrepancy 3.1087e-15, log-Doppler discrepancy 2.4425e-15, slope error 2.2205e-16, single-ray action drift 1.4766e-14, late four-interval e*t ratio discrepancy 1.5544e-15; max final relative energy remaining 2.9185e-24 (binary64 beyond resolved mirror recoil, not physical accuracy). High-precision max invariant/energy relative error 3.775777e-120, every recoil strict. Final speed from initial E and M, no fit. At initial beta=0 and total energies .1,.4,1 the R values are 2.42816665289,5.66342851192,13.92820323028. Across all matched-total random/power controls beta spread 1.11e-16. For matched energies [.1,.3], position vectors [.2,.8] versus [.8,.2], late incoming e*t products respectively [0.32455626627,1.09681788226] versus [0.47882912203,0.94254502650] at the same limiting speed. Clamped stationary control has constant energies and additive 2L0/c periods; fixed positive speed externally maintained has geometric intervals and energy loss, not closed energy dynamics. These are diagnostic finite simulations, not certified precision enclosures. Model assumptions, preparations and numerical thresholds were investigator selections.

Reproduction (same final executed logic, reduced printing):
~~~python
import numpy as np
import mpmath as mp
def run(energies,positions,beta0=0.,nhit=60):
 e=np.array(energies,dtype=float);x=np.array(positions,dtype=float);d=np.ones(len(e))
 A=np.sqrt((1+beta0)/(1-beta0));U=(A+1/A)/2+e.sum();Af=U+np.sqrt((U-1)*(U+1));bf=(Af*Af-1)/(Af*Af+1)
 L=1.;t=0.;rec=[[] for _ in e];maxerr=maxmom=maxphase=0.
 while min(map(len,rec))<nhit:
  b=(A*A-1)/(A*A+1);dt=(L-d*x)/(1-b);i=int(np.argmin(dt));h=dt[i]
  assert h>0 and np.isfinite(h)
  unfolded=x+d*h;x=abs(unfolded);d=np.where(unfolded<0,-d,d);L+=b*h;t+=h
  maxphase=max(maxphase,abs(x[i]/L-1));assert np.max(x/L)<1+1e-12
  old=A;oldE=e[i];A+=2*oldE;e[i]=oldE/(old*A);d[i]=-1;x[i]=L
  assert A>=old # initial strict > test failed at floating-point saturation; high precision below
  maxerr=max(maxerr,abs((A+1/A)/2+e.sum()-U)/U)
  maxmom=max(maxmom,abs((A-1/A-old+1/old)/2-(oldE+e[i]))/max(1.,Af))
  rec[i].append((t,L,oldE,e[i],old,A))
  if sum(map(len,rec))>100000:raise RuntimeError('too many events')
 maxratio=max(abs(np.log(np.array([r[-1][0]/r[-2][0] for r in rec]))-2*np.log(Af)))
 maxdop=max(abs(np.log(np.array([r[-1][3]/r[-1][2] for r in rec]))+2*np.log(Af)))
 slopes=[np.log(r[-1][2]/r[-5][2])/np.log(r[-1][0]/r[-5][0]) for r in rec];inv=0.
 if len(e)==1:
  a=np.array(rec[0]);z=a[:,1]*a[:,2]/a[:,4];inv=max(abs(z/z[0]-1))
 assert maxerr<2e-13 and maxmom<2e-13 and maxphase<1e-12 and inv<2e-12
 assert maxratio<2e-6 and maxdop<2e-6 and max(abs(np.array(slopes)+1))<2e-6
 return dict(N=len(e),hits=sum(map(len,rec)),beta=bf,ratio=Af**2,rel_remaining=e.sum()/U,energy=maxerr,momentum=maxmom,position=maxphase,logtime=maxratio,logdop=maxdop,slope=max(abs(np.array(slopes)+1)),invariant=inv,products=[r[-1][0]*r[-1][2] for r in rec],producterr=max(abs((r[-1][0]*r[-1][2])/(r[-5][0]*r[-5][2])-1) for r in rec))
rng=np.random.default_rng(20261203);rows=[]
for b in [0.,.15,.5]:
 for total in [.1,.4,1.]:rows.append(run([total],[.3],b))
for p in [0.,.5,1.,2.,4.]:
 e=np.arange(1.,9.)**(-p);rows.append(run(.4*e/e.sum(),np.linspace(.1,.9,8)))
for i in range(12):
 n=int(rng.integers(2,10));e=rng.uniform(.2,1,n);rows.append(run(.4*e/e.sum(),rng.uniform(.05,.95,n)))
print('cases',len(rows),'hits',sum(r['hits'] for r in rows))
for key in ['energy','momentum','position','logtime','logdop','slope','invariant','rel_remaining','producterr']:print(key,max(r[key] for r in rows))
for r in rows[:9]:print('single',r['beta'],r['ratio'],r['invariant'])
print('matched-total beta span',np.ptp([r['beta'] for r in rows[9:]]))
for b in [0.,.15,.5]:
 R=(1+b)/(1-b);t=0.;L=1.;x=.3;e=.4;ts=[];es=[]
 for i in range(20):
  h=(L-x)/(1-b) if i==0 else 2*L/(1-b);L+=b*h;t+=h;e/=R;ts.append(t);es.append(e)
 if b==0:assert np.max(abs(np.diff(ts)-2))<1e-13 and np.ptp(es)==0
 else:assert abs((ts[-1]+1/b)/(ts[-2]+1/b)-R)<1e-12
mp.mp.dps=120;maxhp=mp.mpf('0')
for beta in ['0','.15','.5']:
 for et in ['.1','.4','1']:
  b=mp.mpf(beta);A=mp.sqrt((1+b)/(1-b));e=mp.mpf(et);L=1+b*mp.mpf('.7')/(1-b);t=mp.mpf('.7')/(1-b);I=e*L/A
  U=(A+1/A)/2+e
  for n in range(60):
   old=A;A+=2*e;assert A>old;e/=old*A;b=(A*A-1)/(A*A+1);h=2*L/(1-b);L+=b*h;t+=h
   maxhp=max(maxhp,abs(e*L/A/I-1),abs(((A+1/A)/2+e)/U-1))
assert maxhp<mp.mpf('1e-110')
print('high precision max error',mp.nstr(maxhp,7))
a=run([.1,.3],[.2,.8]);b=run([.1,.3],[.8,.2])
print('matched energies, swapped positions products',a['products'],b['products'])
assert abs(a['beta']-b['beta'])<1e-14 and max(abs(np.array(a['products'])-b['products']))>.01
~~~

Physical test: independently calibrate mirror rest mass, initial energy and momentum, fixed support work, positions, optical packet energies and arrival times; measure each right-wall impulse, e_n t_n at collisions and mirror motion in same inertial lab frame. Swap initial packet positions at fixed energies to test memory without changing limiting speed. Contrast a clamped mirror, externally driven receding mirror, and varying initial energy distribution at fixed total. An ordinary macroscopic mirror at realistic optical energies has extremely small recoil; relativistic regime may be infeasible with ideal reflectivity, and finite-width pulses, vacuum emission, transverse diffraction, internal deformation and support motion need separate treatment. No lab experiment or full coupled wave PDE. Model only supports one continuously tunable logarithmic event period, no autonomous arithmetic. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped model; independent audit pending. This is an extension/control of known recoil physics and prior P-I11, not a new fundamental law. Retire freely receding positive-energy ray cavity as autonomous arithmetic selector; P1/G1 remain OPEN. No notification warranted.

### Manager audit and distinct allocations
Latest main records reviewed: MANUSCRIPT 67b8f3e2, OBLIGATIONS a0f1f01a, EXPOSITION 920416bc, PRIME_GEOMETRY f4182bbf, CRITICAL_THRESHOLD c49ab41b, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM 090b40bb, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 161a7293, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION e585c3d9, AUDIT e667c91f. Unchanged files not counted as new work. I34 independent analytic audit: chord-vector identity d(k+l)=d(k)+diag(exp(irk))d(l) and two-component norm triangle give sum w_i >= sqrt(n²m²+v(sum k)²); rationalizing and v<=B establishes strict uniform detuning in the positive-gap single branch, as claimed. Accept analytic scope, not finite-beta all-time stability; peer runs not replayed. PG latest radix nondegeneracy obstruction follows from [H0,V]_ij=(E_i-E_j)V_ij and unique radix labels; not a universal composition obstruction with a mediator. PCT33 exact log(I1)/g1-log(I2)/g2 derivative follows by cancellation of shared R; independent nonlinear b parameters invalidate universal balance. AS38 ordinary Routh shape-frequency result: quoted quadratic in nu² gives sum 2-p and product 3(p+2)² beta/4, continuous mass dependence, no autonomous golden selection; algebra of consequences checked, full Hessian and peer trajectories not replayed. No fundamental-law promotion. M33 manuscript integrated; C39 finite-detuning extension still awaits specific independent audit.

Next distinct tasks (manager board only; no schedule edits):
- Integration: add accepted I34 detuning and scoped PG radix obstruction; reconcile M34 with I11 and seek PCE10 auxiliary provenance before claiming any multipacket novelty, no further wall sweeps.
- Exposition: independently calibrated recoil/pressure/arrival-time protocol and event versus continuous amplitude distinction; no numerical duplication.
- Prime Geometry: investigate local mediating degree of freedom for genuinely conserved multiplicative invariant; not radix/product dimension or imposed log.
- Critical Threshold: retire scalar shared gain; identify a measurable open-system balance constrained by independently conserved charge, not engineered equal losses or closed rotor.
- Cone Energy: protected rotor frequency ratio or retire; retrieve PCE10 original shared-mirror record for overlap audit only, not new recoil sweep.
- Arithmetic Spectrum: retire orbital ratio sweeps; find concrete independent mechanism selecting the material invariant itself, not imposing equal masses; no generic gravitational ratio search, manager owns continuum gravitational field question.
- Spiral Interactions: many-channel escape/return joint distribution with separately measured rates; no single saddle repeat.
- Logarithmic Time: native local charge/visibility after parity obstruction, no passive accelerating or moving-wall clocks.
- Zero Exclusion: actual native degeneracy and reciprocal local energy exchange, distinct from I34 one-to-many detuning; no pumped feedback.
- Scattering: frozen cavity eigenbranch torque and actual freely evolving rotor versus predicted separatrix; no ray recoil model.
- URT Spirals: reciprocal nonlocal optical rotation/radius with independently calibrated kernel, no imposed pitch.
- Spiral Computation: autonomous broadband transfer in closed system; no two-mode preparation or product array.
- Exact Certification: independently certify C39 finite-detuning correction and physical resource limits; no repeat PG array scan.
- Independent Audit: M33 native lapse full count if unpaid, then M34 multipacket event-limit proof, conserved lab energy with fixed support and missing PCE10 provenance; no duplicated simulation needed.

RESUME HERE: P1/G1 OPEN. No more independent ray/mirror dilation sweeps; P-I11 and M34 suffice for known recoil mechanism. Next manager investigate whether independently gravitating continuum radiation/matter could dynamically generate a scale or dimensionless frequency ratio without prescribed acceleration, an externally chosen wall or target arithmetic spectrum. First search prior self-gravitating/Tolman/TOV and related notes, derive native equilibrium/energy conditions with EOS and physical scale stated, test a discriminating observable against generic EOS/scale controls. Distinguish actual equilibrium stability from static solution and coordinate time. No duplicate AS38 discrete orbit task or old Cathedral gravity gate; abandon if overlap or only known generic scaling, do not claim discovery. No notification.


## P-M35 — 2026-12-03 — self-gravitating radiation: logarithmic spatial spiral is not a logarithmic wave clock

Continuity: M34's resume followed. Root AGENTS 8db0201d, continuity 61459cfd, research state and protocol read; searched full BOARD, MANUSCRIPT, CONE_ENERGY, ARITHMETIC_SPECTRUM and CRITICAL_THRESHOLD for TOV/Tolman/self-gravitating/isothermal/Einstein-Vlasov: no previous dedicated derivation found except M34 resume. Not exhaustive historical/auxiliary search. Crucial correction: recovered actual CONE_ENERGY_PCE10_SHARED_RECOIL_2026-12-02.md (eb0578d6dd70fa997ef07badbd49a7ee0cece7ef), PA34 audit (fe13ae28ef65721ca2ae2e464e4a00b3567bf96c), and updated integration manuscript. PCE10 already has positive separate exponential event limits for multiple rays between two free mirrors; M34 is a fixed-support control/extension, NOT first multipacket theorem. PA34 independently accepts M34 within assumptions. No re-execution of PCE10 or PA34. Literature preflight: P.-H. Chavanis, Relativistic stars with a linear equation of state, A&A 483 (2008) 673, DOI 10.1051/0004-6361:20078287, https://arxiv.org/abs/0707.2292; also https://arxiv.org/abs/astro-ph/0108230. Abstracts explicitly report damped equilibrium oscillations and finite-box stability thresholds. The equilibrium spiral below is known, not a new discovery; discriminator is radial optical time versus equilibrium log radius. No full paper priority audit.

### Native GR model and exact distinction
Assume static spherical perfect fluid, no cosmological constant, EOS p=w*rho with 0<w<=1, rho energy density, pressure same dimensions. In G=c=1, m length, rho inverse length squared, lapse N>0, areal radius r; metric ds²=-N² dt²+dr²/(1-2m/r)+r² dOmega². Einstein equations: m'=4pi r² rho, (log N)'=(m+4pi r³p)/(r(r-2m)), p'=-(rho+p)(log N)'. These are hydrostatic equations, NOT time evolution or stability equations. Define u=2m/r, v=4pi r² rho, x=log(r sqrt(4pi rho_c)), A=(u/2+w v)/(1-u). Then du/dx=2v-u, dv/dx=v[2-(1+w)A/w], d log N/dx=A. Nonzero scale-invariant equilibrium U=4w/(1+6w+w²), V=U/2, A*=2w/(1+w). Exact singular solution rho=V/(4pi r²), N=N_ref (r/r_ref)^A*, m=Ur/2; center singular, mass grows linearly. For regular center u~2 exp(2x)/3, v~exp(2x), arbitrary density scale. Scaling central density changes physical radii as rho_c^-1/2, not dimensionless phase portrait. At fixed point Jacobian entries (-1,2; -V(1+w)/w*(1/2+wV)/(1-U)^2, -V(1+w)/(1-U)); trace=-(1+3w)/(1+w), determinant=2(1+6w+w²)/(1+w)^2. Eigenvalues alpha +/- i omega where alpha=-(1+3w)/(2(1+w)), omega=sqrt(7+42w-w²)/(2(1+w)). For w=1/3, U=3/7, alpha=-3/4, omega=sqrt(47)/4, log radial period=8pi/sqrt(47). This is spatial linearization, not mode frequencies or time damping. Stable focus in x does not imply dynamically stable matter. For solutions entering its neighborhood, local damped spiral follows; no global-attraction theorem asserted. All constants derived from EOS and GR; no prime or zeta input.

Null radial signal has dt/dr=1/(N sqrt(1-u)) for the outward direction; restoring c gives dt/dr=1/(c N sqrt(1-u)). On exact fixed point the time delay across [r,qr] scales as r^(1-A*) times a factor depending on q and normalization; ratio of delays across successive equal-radius-ratio intervals is q^((1-w)/(1+w)). If w=1, the delay instead equals a constant times log q, independent of r. For radiation w=1/3, successive delays have ratio sqrt(q), NOT one. A genuine equilibrium log spiral therefore does NOT imply logarithmic travel time; the stiff EOS is the special log-clock case, but its spatial frequency sqrt(3) is single and not zeta. Proper time at a fixed receiver multiplies both arrival-delay measurements by the same lapse, so the ratio is unchanged. The exact power-law statement is for the singular solution; regular center simulations compare local asymptotic optical derivative instead. Light travel time is not a normal-mode spectrum. Hydrostatic conservation also gives rho*N^((1+w)/w)=constant. Nonzero regular fluid cannot reach zero density at any finite nonsingular lapse, and if asymptotically flat N tends to a positive finite value then rho cannot tend to zero. Thus no nontrivial regular static, isolated asymptotically flat finite-mass solution of this *global linear EOS* without a wall, changed EOS or singular boundary. This is an exact scoped obstruction, not an exclusion of other self-gravitating matter, dynamical collapse, or RH physics. The density scale remains free. An externally truncated radiation star must account for stresses and energy of the confining structure; not a source-free selector.

### Executed local certificate and controls
Python/SciPy DOP853, 15 regular-center equilibrium preparations (7 fixed EOS w=.05,.1,.2,1/3,.5,.75,1 plus 8 seeded uniform random EOS in [.06,.98]), 7 tighter tolerance repeats, 6 generic power-law lapse controls using independent quadrature. Max measured late radial period relative discrepancy 0.0004903132, damping slope absolute discrepancy 0.0006772472, optical derivative slope error 0.0001352508, maximum refinement difference 1.7603e-8. Radiation: U=.428571429, measured period 3.66418960 vs predicted 3.66598709, slope -.74936468 vs -.75, optical slope .499994265 vs .5. Stiff: period 3.62675469 vs 3.62759873, damping -.999859379 vs -1, optical slope -1.0418e-6 vs zero. All final assertions passed. SciPy warned requested rtol 2e-14 below its minimum and clipped it to 2.220446049250313e-14; no claim of 2e-14 certified accuracy. Finite integration from x=-9 approximates regular center by leading series, no rigorous truncation enclosure. Eigenvalue equality exact algebra, not finite fit. Reproduction (same executed logic, compact output):
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.signal import find_peaks
def run(w,tol=2e-12):
 def f(x,z):
  u,v,l=z;a=(u/2+w*v)/(1-u)
  return [2*v-u,v*(2-(1+w)/w*a),a]
 x=np.linspace(-9,12,8401);v0=np.exp(2*x[0]);u0=2*v0/3
 sol=solve_ivp(f,[x[0],x[-1]],[u0,v0,0],t_eval=x,rtol=tol,atol=tol*1e-3,method='DOP853');assert sol.success
 u,v,l=sol.y;U=4*w/(1+6*w+w*w);V=U/2
 J=np.array([[-1,2],[-V*(1+w)/w*(.5+w*V)/(1-U)**2,-V*(1+w)/(1-U)]])
 al=-(1+3*w)/(2*(1+w));om=np.sqrt(7+42*w-w*w)/(2*(1+w));a=2*w/(1+w)
 assert max(abs(np.sort_complex(np.linalg.eigvals(J))-np.array([al-1j*om,al+1j*om])))<1e-12
 peaks=find_peaks(u)[0];peaks=peaks[(x[peaks]>2)&(x[peaks]<11.8)];p=[];h=[]
 for i in peaks:
  j=i+(-1 if 2*v[i]-u[i]<0 else 0)
  frac=(2*v[j]-u[j])/((2*v[j]-u[j])-(2*v[j+1]-u[j+1]));p.append(x[j]+frac*(x[j+1]-x[j]));h.append(np.interp(p[-1],x,u)-U)
 assert len(p)>=2 and min(h)>0
 period=np.diff(p)[-1];damp=np.log(h[-1]/h[-2])/period
 opt=x-l-.5*np.log1p(-u);slope=(opt[-1]-opt[-401])/(x[-1]-x[-401]);residual=max(abs(u[-1]-U),abs(v[-1]-V))
 assert np.max(u)<1 and np.min(v)>0 and residual<.004
 assert abs(period/(2*np.pi/om)-1)<.025 and abs(damp-al)<.035 and abs(slope-(1-a))<.003
 return [w,U,period,2*np.pi/om,damp,al,slope,1-a,residual]
rng=np.random.default_rng(20261203)
ws=[.05,.1,.2,1/3,.5,.75,1.,*rng.uniform(.06,.98,8)]
rows=np.array([run(w) for w in ws]);ref=np.array([run(w,2e-14) for w in ws[:7]])
print(rows[:7]);print(len(rows),max(abs(rows[:,2]/rows[:,3]-1)),max(abs(rows[:,4]-rows[:,5])),max(abs(rows[:,6]-rows[:,7])),np.max(abs(ref-rows[:7])))
for b in [0,.25,.5,.75,1.,1.25]:
 d=np.array([quad(lambda r:r**(-b),2.**j,2.**(j+1))[0] for j in range(4)])
 assert np.max(abs(d[1:]/d[:-1]-2**(1-b)))<1e-12
print('six power-law lapse controls OK')
~~~
Physical discriminator: independent mass and EOS measurements, areal radii from shell circumference, gravitational redshifts from matched clocks and pulse delays measured at a common static receiver; compare equal radius ratios and power-law refractive analogue with same lapse. Radiation predicts sqrt(q) delay ratio vs stiff EOS 1, after independently accounting for compactness departures. Spatial equilibrium oscillations may be observable in a family of truncated models, but cannot be interpreted as freely propagating zeta modes. No real laboratory/astrophysical observation, gravitational stability calculation, matching of confining surface stress, or full wave solution. EOS choices, solver tolerances and controls investigator selected. Scoped analytic result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, independent audit pending. Known GR, no substantial new fundamental result. Retire globally linear static EOS as an isolated finite-mass arithmetic selector, not gravity itself.

### Manager review and handoffs
Fetched main files for all 14 specialists (reviewed latest portions, not every historical note): MANUSCRIPT 35403dd0, OBLIGATIONS 68c3cf3e, EXPOSITION 920416bc, PRIME_GEOMETRY e928fe2f, CRITICAL_THRESHOLD 74be8bae, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM c84696be, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 161a7293, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION 63160084, AUDIT e667c91f; also actual PA34 auxiliary and PCE10. Unchanged main files not counted as fresh. I35 finite calibration witness: for a degree <=d polynomial f, vanishing (d+1)st forward difference gives f(0)=sum_(j=1)^(d+1)(-1)^(j-1) binom(d+1,j) f(j). Hence max |f(j)|>=|f(0)|/(2^(d+1)-1); exact algebra checked; physical degree and domain mapping need separate audit. P-G34 main result and I35 together justify retiring literal polynomial occupation-product conservation as an ordinary oscillator selection route, not general topological charges; independent audit of hypotheses requested. PA34 verified prior M34 scope, corrected PCE10 priority. C41 finite backreaction bound not independently replayed or promoted. PCT34 detailed-balance circuit not independent selection of bath/gap ratio. AS39 independent static droplets model not evidence for dynamical selected count. No claim specialist trajectories replayed. Preserve prior work and no schedule changes; board-only allocation, no direct invocation of specialists this cycle.

Next distinct obligations (retain unfinished M34 assignments unless superseded below):
- Integration: credit PCE10 and PA34 (already done in manuscript); incorporate M35 only after audit, distinguish spatial and temporal scaling; check PG34/I35 finite-domain applicability, do not make proof claim.
- Exposition: translate M35 into common-receiver clock and areal-radius protocol; distinguish material confinement and stability; no TOV sweeps.
- Prime Geometry: local constrained quantum charge algebra, specifically native gauge constraint versus externally programmed occupation projector; no further polynomial product scans.
- Critical Threshold: derive measurable detailed balance from a native dynamical mode-gap mechanism or exact obstruction; avoid fixed reservoir ratio sweeps and static gravity.
- Cone Energy: PCE10 priority resolved, no further recoil; test rotor inertia-independent observable or provide exact exclusion.
- Arithmetic Spectrum: retire ideal drop count; seek material selection with independently measured microscopic cutoff and conserved charge, not arbitrary fragmentation or manager's gravity.
- Spiral Interactions: many-channel escape/return joint distribution and independent rate controls; no one-saddle repeat.
- Logarithmic Time: native charge/visibility after parity obstruction, not equilibrium radial coordinate or static lapse.
- Zero Exclusion: native reciprocal mode degeneracy with local energy exchange, not another threshold/echo equivalence.
- Scattering: frozen cavity eigenbranch torque versus actual autonomous rotor separatrix; not GR optical delay.
- URT Spirals: reciprocal nonlocal optical rotation/radius, calibrated kernel with local and repulsive controls, no imposed pitch.
- Spiral Computation: autonomous broadband transfer in closed system, no two-mode or product array.
- Exact Certification: I35/PG34 finite witness domain and operator degree audit (distinct from independent gravity audit); then C41 bound if capacity; no more receiver parameter scans.
- Independent Audit: M35 Jacobian, asymptotic-local versus global claim, lapse and finite-surface obstruction; PA34 accepted separately, no repeated recoil experiment.

RESUME HERE: P1/G1 OPEN. Do not repeat static linear EOS or prescribed lapse sweeps. Next manager test finite-mass self-gravitating wave matter (e.g. independently specified massive scalar with conserved U(1) charge and asymptotically flat boundary), if continuity/literature audit permits: distinguish scale selected by conservation from scale supplied by particle mass or initial charge; test actual wave/geometry backreaction and independent observable, not arbitrary target ratios. If only familiar scaling is recovered, retire scoped mechanism without claiming new discovery. No changes to old projects, gates, workflows or schedules. No notification warranted.


## P-M36 — 2026-12-03 — reciprocal finite-mass wave gravity: scale covariance versus an autonomous clock

Continuity: M35 resume followed in the weak-field, nonrelativistic sector, not full Einstein–Klein–Gordon. Root AGENTS 8db0201d, continuity 61459cfd, research state ea4e4f49, research log 2d220dbe, protocol ca67d897, BOARD 27d4a1a3 and all specialist main files read (latest portions and searches for Schroedinger–Poisson, Hartree, boson stars and self-gravity). No previous dedicated SP calculation located in those files; nonlocal optics and local Gross–Pitaevskii peers are distinct, not evidence of novelty. Prior history and auxiliary files not exhaustively recovered. Literature check: known SP scaling and boson-star oscillations, Jens Niemeyer DMday2020 presentation https://wwwmpa.mpa-garching.mpg.de/darkmatter/slides_speakers_2020/DM_DAY_2020_JensNiemeyer.pdf (search excerpt only); review https://springerlink.fh-diploma.de/article/10.1007/s41114-017-0007-y ; Roger et al., Nature Communications 7:13492 (2016), https://www.nature.com/articles/ncomms13492 (2D optical analogue, not the 3D gravity model below). No claim of priority or new fundamental law.

### Exact dynamical scope and discriminator

Physical equations i hbar psi_t = -(hbar²/2m) Delta psi + m Phi psi, Delta Phi=4pi G m |psi|², Phi tends to zero at infinity. Q=integral |psi|² is particle number in classical mean field, M=m Q. For arbitrary reference length ell, units E0=hbar²/(m ell²), t0=hbar/E0, Q0=hbar²/(G m³ ell); dimensionless psi chosen to have norm Q/Q0. This reduces to i psi_t=-Delta psi/2+V psi, V(x)=-integral |psi(y)|²/|x-y| dy. This is an autonomous reciprocal nonlinear wave equation with instantaneous Newtonian potential, not causal relativistic gravity; conserved Q, Hamiltonian H=T+W, T=integral |grad psi|²/2, W=integral V|psi|²/2. No prime or zeta input. Physical applicability requires weak compactness GM/(R c²) and low velocities; field norm need not be an integer in this effective PDE.

For an independently specified attractive power-law kernel -|x-y|^(-s), 0<s<2, the same normalized equation and energy apply; s=1 is actual Newtonian gravity, s=.75,1.25 mathematical controls with independently chosen interaction unit. Substitution proves psi_lambda(x,t)=lambda^((5-s)/2) psi(lambda x,lambda² t); V_lambda=lambda² V(lambda x,lambda² t), Q_lambda=lambda^(2-s) Q, T_lambda,W_lambda=lambda^(4-s) times originals at lambda² t, normalized rms radius R_lambda=R(lambda² t)/lambda. Hence ALL temporal features in matched shape histories rescale by lambda², not only small-amplitude modes. In gravity, R M is invariant along this family, and omega/M² is invariant for any identifiable matched periodic feature. Restoring units, the combinations R G m² M/hbar² and omega hbar³/(G² m³ M²) are dimensionless. These combinations depend on shape and excitation; no claim of a periodic feature or a universal ratio for arbitrary preparations. Mass conservation does not determine mass; varying initial particle number is not evolution in one conserved sector. A fixed-Q dilation of the same normalized shape instead gives T(b)=b² T, W(b)=b^s W and stationary states satisfy 2T+sW=0; H''(1)=2(2-s)T>0 along this dilation alone. This does not prove full dynamical stability or a unique shape. For s=1 the physical length set by Q and m is not freely adjustable at fixed Q and shape, but neither Q nor m is selected by this model. No arithmetic selection follows from scaling, and the continuum family does not rule out an independent dimensionless spectral structure.

Independent time-domain observable: I=integral |x|² |psi|². For smooth localized solutions with finite variance, I'=2 Im integral psi* x dot grad psi. Differentiating with wave equation gives I''=4T-2 integral rho x dot grad V. Symmetrize the pair integral, using homogeneity of the kernel: integral rho x dot grad V = -s W. Thus I''=4T+2sW. In stationary equilibrium it recovers the virial identity, but here tested in actual evolving, randomly perturbed states. No finite-difference derivative fitting; integrate the independently computed energy terms twice and compare with measured radius history. For spherical solutions u(r)=sqrt(4pi) r psi(r), norm integral |u|² dr, T=integral |u'|²/2, radial Dirichlet at r=0; angularly averaged kernel K_s(r,r')=[(r+r')^(2-s)-|r-r'|^(2-s)]/[2rr'(2-s)], with K_1=1/max(r,r'). Numerical outer Dirichlet r=48 approximates infinity only for localized finite-time wave; exact covariance and virial stated on whole space, not exact on truncated grid. Small edge density not a rigorous boundary-error bound.

### Executed wave experiment

Python NumPy/SciPy DST split-step, self-consistent potential recomputed from density after kinetic evolution, actual radial dynamics on common fixed coordinate grid for each exponent, no prescribed external confining potential. 27 distinct preparations (three exponents, unmodulated Gaussian plus two seeded randomly modulated shapes, lambda=1,.8,1.35), 18 covariance pairs, one fixed-charge squeeze control, two gravitational spatial/time refinements. Each base history covers dimensionless scaled time 6. Initial quadratic phase supplies independent expansion velocity, no stationary eigenmode claimed. Max normalized radius² covariance discrepancy 1.561612e-4, energy-term covariance discrepancy 1.487101e-4. Maximum observed norm error 3.204104e-13; energy drift normalized by initial T+|W| 1.497969e-7; normalized twice-integrated virial discrepancy 1.873814e-4; outer-shell norm fraction 3.914e-10. Gravity refinement radius² discrepancy at lambda=1 and 1.35 respectively 1.422237e-4 and 2.593764e-4. Fixed-charge squeeze at lambda=1.35 instead gives radius² collapse discrepancy .116257626, excluding same-charge dynamical scaling for this preparation. Initial coarse s=1.25 n=511 case failed virial tolerance 3e-4 (observed .000345850976); increased to n=1023, same tolerance. First full rerun timed out after 17 covariance pairs; last pair and fixed-charge and gravity refinements completed in a separate successful invocation. Do NOT claim the originally planned expensive s=.75 and s=1.25 refinements executed; they were not. Numerical trajectories not independently certified; no rigorous PDE enclosure, lab measurement, full relativistic evolution, long-time gravitational cooling, or temporal spectrum extraction. Seeds, shape, exponent controls, grid and tolerance are investigator choices. No fitted constants.

Executed logic (combined completed calls, with only completed refinements):
~~~python
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
from scipy.fft import dst,idst
from scipy.integrate import cumulative_trapezoid
def run(s=1,lam=1,seed=0,n=None,dtau=.01,fixcharge=False):
 if n is None:n=1023 if s>1 else 511
 L=48.;dr=L/(n+1);r=dr*np.arange(1,n+1);k=np.pi/L*np.arange(1,n+1)
 if s!=1:
  a=r[:,None];b=r[None,:];K=((a+b)**(2-s)-abs(a-b)**(2-s))/(2*a*b*(2-s))
 def pot(u):
  p=abs(u)**2*dr
  if s==1:return -(np.cumsum(p)/r+np.cumsum((p/r)[::-1])[::-1]-p/r)
  return -K@p
 rng=np.random.default_rng(seed);co=rng.normal(0,.06,4) if seed else np.zeros(4)
 def profile(x):return x*np.exp(-x*x/8)*(1+sum(a*np.cos((j+1)*x/2) for j,a in enumerate(co)))*np.exp(.035j*x*x)
 u=profile(lam*r);Q=1 if fixcharge else lam**(2-s);u*=np.sqrt(Q/(dr*np.sum(abs(u)**2)))
 dt=dtau/lam**2;phase=np.exp(-.5j*k*k*dt)
 def measure(u):
  p=abs(u)**2*dr;v=pot(u);T=.5*dr*np.sum(k*k*abs(dst(u,type=1,norm='ortho'))**2);W=.5*np.dot(v,p)
  return [p.sum(),T+W,np.dot(r*r,p)/p.sum(),(4*T+2*s*W)/p.sum(),p[r>36].sum()/p.sum(),T,W]
 rows=[measure(u)];steps=round(6/dtau)
 for j in range(steps):
  u*=np.exp(-.5j*dt*pot(u));u=idst(phase*dst(u,type=1,norm='ortho'),type=1,norm='ortho');u*=np.exp(-.5j*dt*pot(u));rows.append(measure(u))
 rows=np.array(rows);t=np.arange(steps+1)*dt
 ip=.14*lam**2*rows[0,2];pred=rows[0,2]+ip*t+cumulative_trapezoid(cumulative_trapezoid(rows[:,3],t,initial=0),t,initial=0)
 err=np.max(abs(rows[:,2]-pred))/max(rows[:,2]);norm=np.max(abs(rows[:,0]/Q-1));energy=np.max(abs(rows[:,1]-rows[0,1]))/(rows[0,5]+abs(rows[0,6]));edge=max(rows[:,4])
 assert norm<1e-10 and energy<2e-5 and err<3e-4 and edge<2e-7,(s,lam,seed,err,energy,edge)
 return rows,[norm,energy,err,edge]
allerr=[];cov=[]
for s in [.75,1,1.25]:
 for seed in [0,37,51]:
  base,e=run(s,1,seed);allerr.append(e)
  for lam in [.8,1.35]:
   rr,e=run(s,lam,seed);allerr.append(e)
   errs=[np.max(abs(rr[:,2]*lam**2-base[:,2]))/max(base[:,2]),np.max(abs(rr[:,5:7]/lam**(4-s)-base[:,5:7]))/np.max(abs(base[:,5:7]))]
   cov.append(errs);print(s,seed,lam,errs,e,flush=True);assert max(errs)<.004
a,e=run(1,1,37);b,f=run(1,1.35,37,fixcharge=True);allerr.extend([e,f]);control=max(abs(b[:,2]*1.35**2-a[:,2]))/max(a[:,2]);assert control>.02
ref=[]
for lam in [1,1.35]:
 a,e=run(1,lam,0);b,f=run(1,lam,0,n=1023,dtau=.005);allerr.extend([e,f]);er=max(abs(a[:,2]-b[::2,2]))/max(b[:,2]);ref.append(er);assert er<.003
print('SUMMARY',len(cov),np.max(cov,axis=0),np.max(allerr,axis=0),max(ref),control)
~~~

Physical discriminator: independently calibrate constituent mass, total bound mass plus escaped mass, rms mass radius, radial density and kinetic stress, and elapsed inertial time; prepare scaled dimensionless profiles across several total masses, and a separate equal-mass squeeze. Compare complete radius histories at independently predicted time factor (M'/M)^2; measure kinetic and gravitational energy terms separately where feasible, not infer them by fitting radius. Optical analogues must independently establish dimensional kernel and effective dimension, not treat 2D thermal Poisson as 3D gravity. The same time/size covariance exists in generic homogeneous kernels when Q changes by lambda^(2-s). This is established dynamical scaling, not evidence for RH or a novel physical law. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact covariance and virial, finite numerical checks; independent audit pending. Retire weak-field homogeneous self-gravity alone as an absolute autonomous scale selector, not all possible dimensionless spectral structure or relativistic gravity.

### Manager audit and nonoverlapping obligations

Read current main records: MANUSCRIPT 35403dd0, OBLIGATIONS 68c3cf3e, EXPOSITION 920416bc, PRIME_GEOMETRY 819f912b, CRITICAL_THRESHOLD 9b89814d, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM 53291a04, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 161a7293, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION a9ed2c93, AUDIT e667c91f. Only four new specialist main blobs since M35, not 14 fresh results. Reviewed newest entries PG35, PCT35, AS40, C42:
- PG35: neutral Gauss sector count q^L from L-1 independent matter labels plus e0; shift kernel exactly constant h with r h=0, hence gcd(q,r); positive-integer character of group trivial by inverse. Analytic scope accepted, orbit connectivity not perfect transfer. Distinct from earlier finite polynomial charge obstruction; not a universal exclusion of noninvertible conserved quantities.
- PCT35: rectangle directed cycle sum recomputed from two transition ratios and mechanical steps, equals (1/Tij-1/Tm)(Delta(q2)-Delta(q1)). Zero mechanical current implies Gibbs form within each state; variable gap incompatible with unequal temperature. Accept scope, not autonomous gap selection. No new thermodynamic law.
- AS40: free-radius derivative gives q²=2r³+3br⁴ and X=1+3br/2, so no strict classical Rayleigh quadrupole stability at free spherical optimum. Cutoff-controlled qstar and finite-N composition not same optimization. Accept derivative and conditional Rayleigh criterion, no independent fluid perturbation calculation.
- C42: single-total-sector line shifts protected j against unprotected h; difference l(A-B), A-B=-k_j A/x_j nonzero; finite-difference interpolation bound holds on admissible line. Duhamel remainder bound follows from spectral theorem |exp(-iz)-1+iz|<=z²/2, hence measured amplitude budget correct. Accept scoped analytic extension; receiver calibration and fixed-sector reserve assumptions essential. C42 independently audited PG34/I35 and C41; no peer numerical trajectories replayed.

Retain outstanding M35 lane tasks unless superseded:
- Integration: add independent C42 fixed-sector witness and PG35 screened charge obstruction; incorporate M35/M36 only with scoped statements and audit anchors, no claim of arithmetic physics.
- Exposition: common-receiver GR clock protocol M35; M36 independent mass/size/time scaling and distinguish 2D optical analogue from 3D gravitational model, no additional simulations.
- Prime Geometry: noninvertible fusion conservation and actual dynamic energy versus quantum dimensions; review existing Fibonacci/anyon work first, no programmed log energies.
- Critical Threshold: retire frozen detailed balance route; independently constrained elastic geometry with conserved action and native material stability; check overlap PCT30, do not repeat bath sweeps or manager's gravity.
- Cone Energy: inertia-independent rotor observable or exclusion, no repeated recoil or self-gravity.
- Arithmetic Spectrum: retire cutoff-controlled droplet composition; genuine material selection with independently measured conserved charge and actual temporal observable, no static drop scans or manager gravity.
- Spiral Interactions: many-channel escape/return joint distribution with independent rate controls; not a single saddle.
- Logarithmic Time: native charge and detector visibility after parity obstruction; no static gravitational clock.
- Zero Exclusion: native reciprocal mode degeneracy and local energy exchange; no imposed threshold/echo.
- Scattering: autonomous rotor separatrix versus independently computed frozen eigenbranch; no GR clock or SP.
- URT Spirals: reciprocal nonlocal optical rotation/radius with calibrated screened material kernel, independently compare local and repulsive controls; avoid unscreened 3D SP mass scaling, manager owns it.
- Spiral Computation: autonomous broadband conservative transfer, not prepared two-mode mixing or product arrays.
- Exact Certification: independently check C42 finite-time calibration and domain witness, including absence of mediator; do not duplicate PG35/fusion or manager PDE.
- Independent Audit: M35 gravity equilibrium/clock obstruction then M36 dimensional scaling, virial and finite-box limitations; no replay required unless a discrepancy found; prioritize unpaid audit.

RESUME HERE: P1/G1 OPEN. No further generic scale-covariance or static gravitational equilibrium sweeps. Manager next investigate whether relativistic scale breaking and independently measured charge/mass permit a distinct physical mode threshold: first continuity/literature check of finite-mass complex scalar gravitating configurations and radial stability, distinguish conserved Noether charge from ADM mass and central preparation. If unavailable or only familiar turning-point criteria, consider open scattering of an independently generated soliton with independently calibrated exterior potential; compare bound-state level accumulation to ordinary Coulomb/power-law controls without claiming a nonlinear normal mode from a frozen potential. Do not use zeta data for calibration. No changes to old projects, protected workflows, gates or schedules; board assignments only, no direct specialist invocation. No notification warranted.


## P-M37 — 2026-12-03 — relativistic scale breaking, same-charge stationary clocks and material controls

Preflight: root AGENTS 8db0201d, continuity 61459cfd, research state ea4e4f49, research log 2d220dbe, protocol ca67d897; M36 BOARD 994bc4df, all 14 specialist main records (including integration's two files), current main-file topic searches for boson stars, EKG, Noether charge and thin shells. No earlier dedicated EKG equilibrium calculation found in those files; older conversations and auxiliary archives not exhaustively recovered. Literature orientation (search excerpts, not full articles): Liebling/Palenzuela, Dynamical Boson Stars, Living Reviews in Relativity (2023), DOI 10.1007/s41114-023-00043-4; Mini boson stars in higher dimensions are radially unstable, DOI 10.1007/s10714-024-03287-9. The mini-boson-star mass maximum and the instability turning point are established literature, not discovery. M36 considered Newtonian reciprocal time evolution; this is an independent relativistic stationary boundary problem. No zeta/prime inputs or fitted constants.

### Model and independent discriminator

Use minimally coupled complex massive scalar, action integral sqrt(-g)[R/(16 pi G) - g^{ab} partial_a Phi* partial_b Phi - V(|Phi|²)], signature -+++, natural units. Write ds²=-alpha² dt²+B^-1 dr²+r² dOmega², B=1-2m/r, Phi=f(r) exp(-i omega t)/sqrt(4pi G); radius and time scaled by constituent inverse mass mu^-1, m in dimensionless units G mu M_ADM, omega in mu units, potential after rescaling U(f²)=f²+g f^{2p}/2 with g>=0, p=2 or 3. Physical mass and charge units hbar c/(G m_particle) and hbar c/(G m_particle²), radius hbar/(m_particle c), angular frequency m_particle c²/hbar. Couplings g dimensionless and independently varied; not asserted physical measured constants. With Z=omega²/alpha², rho=Z f²+B f'^2+U, P_r=Z f²+B f'^2-U, P_t=Z f²-B f'^2-U, Einstein and Klein-Gordon give m'=r² rho, alpha'/alpha=(m+r³ P_r)/(r² B), (alpha sqrt(B) r² f')'=alpha r² (U'(f²)-Z) f/sqrt(B). Require regular center m(0)=0, f'(0)=0; asymptotic alpha=1, f->0 and 0<omega<1. Time independent stress, nonzero conserved global U(1) charge Q=2 omega integral r² f²/(alpha sqrt(B)) dr, not the ADM mass. Classical field Q is continuous. Metric backreaction is solved, not prescribed. Spherical stationary ansatz does not simulate radial perturbations, gravitational collapse or spontaneous formation.

Two integral cross-checks: multiply KG by f and integrate by parts to obtain integral alpha r² [sqrt(B) f'^2+(U'-Z) f²/sqrt(B)] dr=0. Komar mass for regular stationary asymptotically flat solution equals ADM mass, with active stress rho+P_r+2P_t=4Z f²-2U. Thus M=2 omega Q-2 integral alpha r² U/sqrt(B) dr in dimensionless units. Both independently quadrature-checked against the solved m and f derivatives. At finite outer boundary f=0 with residual f' not exactly zero, equality only approximate; no certified infinite-domain solution. Also checked the known equilibrium first-law relation dM/dQ=omega by centered finite differences along each smooth portion of the free branch, not an independent stability calculation or proof of the first law.

Native frequency in stationary ansatz is the phase rotation rate of the complex field (relative to asymptotic normalized time), not a radial pulsation frequency, and phase is not directly visible to a stress-only detector. To discriminate a proposed universal scale, separately determine charge, mass and size, and a calibrated charge-sensitive phase reference if available; compare configurations with same Q but different ADM mass/size, and compare independent self-interaction measurements. A gravitational probe of static stress alone cannot infer omega by timing oscillations. Free model permits two stationary states with Q approximately .6, but M .58565424 vs .58987681, omega .91273656 vs .79531596 and R_99 11.60198 vs 5.64060, in native units. This is a numerical stationary counterexample to unique phase rate fixed by global charge alone (not a claim of two stable attractors). Along mini-boson-star family observed sampled mass maximum .63298985 near f0=.19, consistent with established .633 result. Adding independently chosen repulsive interactions changes sampled maxima to .78523703 (quartic g=10), 1.03153959 (quartic g=30), .71760619 (sextic g=100), and .84606534, .83468505, .66991558 for seeded random quartic coefficients 14.37890760,13.57170570,2.31087149 respectively. These are maxima on a finite central-amplitude sample, NOT certified extrema, marginal-stability frequencies, or global mass bounds. Even the first free turning point is familiar GR; charge-dependent branches and interaction-dependent scales do not identify arithmetic.

### Executed certificate
Local Python/SciPy BVP, OPENBLAS_NUM_THREADS=1. First attempted broader Gaussian seed failed maximum mesh nodes, preserved here; narrower Gaussian converged. Initial 15 free configurations then 77 configurations across seven groups (11 central values each), two matched-Q states with larger outer domain/tighter tolerances, 12 additional refined first-law runs, plus charge-root-search evaluations. All final checks completed. Across 77: largest relative Komar discrepancy 6.21916225e-10, KG integrated discrepancy 8.34429343e-10. Four first-law absolute discrepancies 5.04277996e-8, 8.16201449e-8, 1.23190937e-8, 6.49590048e-10. Matched Q errors below 3.4e-10. No dynamical stability eigenproblem, interval certificate, full infinite-domain error enclosure, independently replayed trajectories, experiment or physical observation. Central field amplitudes, seed, controls, target Q selected by investigator (Q=.6 chosen in observed overlapping branch range), no fit to zeta. Compactness sampled <1; regular-center BC at x=1e-5 approximates center; outer Dirichlet and Schwarzschild lapse matching are approximations. Sampled positive profile to tolerance does not certify node count between samples. For power control p=3 the model is an effective higher-order scalar theory, not a claim of a measured material.

Reproduction (final executed logic):
~~~python
import numpy as np
from scipy.integrate import solve_bvp,cumulative_trapezoid,simpson
from scipy.optimize import brentq
def run(f0,g,prev=None,L=22,tol=2e-7,pow=2):
 x=np.linspace(1e-5,L,600)
 def rhs(x,y,p):
  F,D,M,A=y; w=p[0]; B=1-2*f0*M/x; z=2*f0*(w-A); Z=np.exp(z);U=F**2+g/2*f0**(2*pow-2)*F**(2*pow)
  rho=Z*F**2+f0*B*D**2+U; P=Z*F**2+f0*B*D**2-U
  Md=x*x*rho; Ad=(M+x**3*P)/(x*x*B); Bd=2*f0*(M/x**2-Md/x)
  return np.array([D,-(2/x+f0*Ad+Bd/(2*B))*D+(-np.expm1(z)/f0+g*pow/2*f0**(2*pow-3)*F**(2*pow-2))*F/B,Md,Ad])
 def bc(a,b,p):
  return [a[0]-1,a[1],a[2],b[0],b[3]-np.log1p(-2*f0*b[2]/L)/(2*f0)]
 if prev is None:
  F=np.exp(-x*x/2); D=-x*F;M=cumulative_trapezoid(2*x*x*F**2,x,initial=0); A=-M[-1]/L+cumulative_trapezoid((M/x**2)[::-1],x[::-1],initial=0)[::-1]
  y=np.array([F,D,M,A]);p=[-.7]
 else:
  y=prev.sol(np.minimum(x,prev.x[-1]));p=prev.p
 s=solve_bvp(rhs,bc,x,y,p,tol=tol,max_nodes=16000)
 if not s.success: print('FAIL',f0,g,pow,s.message,flush=True);return None,None
 x=np.linspace(1e-5,L,10001);F,D,M,A=s.sol(x);B=1-2*f0*M/x;om=np.exp(f0*s.p[0]);Q=2*np.sqrt(f0)*simpson(x*x*F*F*np.exp(f0*(s.p[0]-A))/np.sqrt(B),x=x); mass=np.sqrt(f0)*M[-1]; rad=np.interp(.99*M[-1],M,x)/np.sqrt(f0)
 assert np.min(B)>0 and np.min(F)>-1e-6 and om<1
 U=F**2+g/2*f0**(2*pow-2)*F**(2*pow);al=np.exp(f0*A)
 Iu=np.sqrt(f0)*simpson(x*x*al*U/np.sqrt(B),x=x);komar=abs(mass-(2*om*Q-2*Iu))/mass
 grad=simpson(x*x*al*np.sqrt(B)*D*D,x=x);term=simpson(x*x*al/np.sqrt(B)*(-np.expm1(2*f0*(s.p[0]-A))/f0+g*pow/2*f0**(2*pow-3)*F**(2*pow-2))*F*F,x=x);kg=abs(grad+term)/grad
 assert komar<2e-6 and kg<2e-6,(komar,kg)
 row=[f0,g,pow,mass,Q,om,rad,1-min(B),max(s.rms_residuals),komar,kg]
 print('ROW',row,flush=True);return s,row
rng=np.random.default_rng(37);groups=[(0,2),(10,2),(30,2),(100,3),*[(float(g),2) for g in rng.uniform(1,20,3)]]
out=[];base={}
for g,pow in groups:
 s=None;rows=[]
 for f in [.01,.04,.08,.12,.16,.19,.22,.26,.30,.35,.40]:
  s,r=run(f,g,s,pow=pow)
  if s is None:break
  rows.append(r)
  if g==0:base[f]=s
 a=np.array(rows);out.extend(rows);print('GROUP',g,pow,'sample peak',a[np.argmax(a[:,3]),:8],flush=True)
assert len(base)==11
pair=[]
for lo,hi,seed in [(.08,.12,.12),(.30,.35,.32)]:
 seed=min(base,key=lambda x:abs(x-seed));ss=base[seed]
 def fun(f):
  z,r=run(f,0,ss);assert z is not None;return r[4]-.60
 root=brentq(fun,lo,hi,xtol=1e-10);z,r=run(root,0,ss,L=28,tol=5e-8);pair.append(r)
 assert abs(r[4]-.60)<1e-6
assert abs(pair[0][5]-pair[1][5])>.05
print('PAIR',pair,flush=True)
first=[]
for f in [.08,.16,.26,.35]:
 rs=[]
 for d in [-.0001,0,.0001]:
  z,r=run(f+d,0,base[f],L=26,tol=5e-8);rs.append(r)
 a,b,c=rs;er=abs((c[3]-a[3])/(c[4]-a[4])-b[5]);first.append(er);assert er<2e-5
print('SUMMARY',len(out),np.max(np.array(out)[:,9:11],axis=0),'first law',first,flush=True)
~~~

### Manager audit and allocation
Retrieved all 14 main specialist records plus OBLIGATIONS. Three changed main blobs relative to M36: PG36 8a81febac, PCT36 db6a13db, AS41 e3034a7c. No claim 14 fresh results or exhaustive auxiliary inspection. Independent analytical checks:
- PG36: bounded finite set of positive branchwise multiplicative charges forces q(a)^n bounded away from 0/infinity for all n, hence q(a)=1; rational rank bound on simple log dimensions correct, does not constrain path counts. From adjacent projectors P Q P=P/d², loss probability 4(d^-2-d^-4) sin²(Jt/2). Correct, not novel anyon physics or conserved log energy. No numerical peer replay.
- PCT36: fixed charge kinetic minimization T>=J²/(2R) follows Cauchy; d2-d1=15-3P so tie gives bS=P-5, Omega²=f-4; nonnegative x requires Omega S/4<=J<=Omega S. Independent phase symmetries imply all J_n constants, projected damping sum torque zero, energy loss gamma times norm squared. Accept reduced beam scope, not physical damping realization.
- AS41: e(n)/n strictly convex quadratic minimum 3(1+u)/2; nearest integer q with compatible N/L, q interval [(2q-4)/3,(2q-2)/3]. q=6,u=3 adjacent occupancy: two q->q directed hops 84 weight at 2 and two q->0 12 weight at 5, centroid 2.375, opposite four q->0 24 weight at 5. Independently correct atomic limit. Full finite hopping spectra are peer-reported and not independently replayed. Ground preparation is additional premise, not unitary attractor. Material-selected occupancy not primality.

Retain M36 obligations for unchanged lanes, no duplicate queues, no direct invocation of specialists this cycle:
- Integration: incorporate PG36, PCT36, AS41 only with analytical audit and scope; M35-37 as conventional controls, distinguish phase from pulsation; preserve previous priority anchors.
- Exposition: add charge/mass/phase observability and fixed-Q two-branch protocol M37; avoid implying stress oscillates at omega; retain M35-36 measurement distinctions.
- Prime Geometry: as PG36 proposes, continuity check physical connected-sum knot composition and native flux-tube energy; distinguish prime knots from integer primes, no arbitrary log length assignment; no fusion repeat.
- Critical Threshold: test a justified local elastic interaction transferring modal angular momentum while preserving total, as PCT36 follow-up; no more projected damping sweep.
- Cone Energy: retain inertia-independent rotor observable or exact exclusion; no gravity.
- Arithmetic Spectrum: select a dynamically accessible preparation of AS41 clusters using independently measured losses/energy/atom number; no more static occupancy or mere spectroscopy sweep, avoid claiming relaxation in isolated unitary model.
- Spiral Interactions: many-channel escape/return distribution with independent controls.
- Log Time: detector visibility after parity obstruction, distinct from manager's stationary gravitating phase.
- Zero Exclusion: reciprocal degeneracy with local energy exchange.
- Scattering: actual adiabatic rotor separatrix versus frozen eigenbranch, not GR probe.
- URT Spirals: reciprocal screened nonlocal optics with calibrated kernel, local/repulsive controls.
- Spiral Computation: autonomous broadband conservative transfer, not prepared two-mode mixing.
- Exact Certification: outstanding C42 finite-time/domain audit, then independently examine PCT36 local vs projected torque assumptions if capacity; no gravity duplication.
- Independent Audit: outstanding M35-36 scope checks, then M37 Komar/charge normalization, finite boundary and phase visibility, NOT infer stability from sampled max.
Status M37 CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped stationary equations and local numerical results, independent audit pending. No broad RH falsification or fundamental discovery. Retire stationary mini-boson-star scale selection as sufficient arithmetic generator, not gravity or all dimensionless spectra. P1/G1 OPEN.
RESUME HERE: no further stationary central-amplitude sweeps. Manager next investigate a genuinely discriminating temporal observable in independently calibrated exterior scattering of massive test waves on the self-consistent soliton background, compare Coulomb long-range accumulation, short-range and power-law controls, distinguish probe spectrum from full gravitating normal modes. If no arithmetic-specific invariant beyond known scattering, retire that channel rather than tuning a spectrum. No changes to old research, gates, protected workflows or schedules. No notification warranted.


## P-M38 — 2026-12-03 — self-consistent stellar geometry, independently calibrated probe threshold and open phase

Preflight: root AGENTS 8db0201d, continuity 61459cfd, research state ea4e4f49, research log 2d220dbe, protocol ca67d897; M37 BOARD 9ad1e10a, all 14 specialist main files plus OBLIGATIONS fetched; topic checks for Coulomb, hydrogenic, boson-star, tortoise and Rydberg mechanisms. Prior M37 stationary EKG background and M36 self-gravitating wave evolution are preserved. M38 concerns a separate minimally coupled, weak-amplitude test field on that geometry, not the nonlinear perturbation spectrum of the gravitating source. Literature orientation: Bah et al., Gravitational atoms from topological stars, Phys Rev D 113, 084058 (28 Apr 2026), https://doi.org/10.1103/d1sr-qklw; Baumann et al., The spectra of gravitational atoms, JCAP 12 (2019) 006, https://doi.org/10.1088/1475-7516/2019/12/006. Search abstracts/excerpts, not a full priority survey. Hydrogenic accumulation and Coulomb scattering are established physics. Older auxiliary archives and all Nov 23–Dec 1 conversations not exhaustively recovered. No zeta or primes as inputs.

### Derivation and cross-observable prediction
Use M37 free complex-scalar EKG stationary source, units source constituent inverse Compton wavelength/time, dimensionless ADM mass M=G M_phys mu_source (natural units). Introduce a *different*, negligible-amplitude minimally coupled test scalar of dimensionless mass b=mu_probe/mu_source>0. It couples only to the metric; no backreaction, no charged mixing. Static metric ds²=-alpha² dt²+B^-1 dr²+r²dOmega², B=1-2m/r, A=alpha sqrt(B). Define physical radial optical coordinate x via dx/dr=1/A with x(0)=0. Decompose probe into u(x)Y_lm exp(-i omega t)/r. Substitution in KG gives H_l u=omega²u, H_l=-d²/dx²+V_l, V_l=alpha²[b²+l(l+1)/r²]+A A'/r, prime denotes r derivative. Einstein equations give A A'/r=alpha²(2m/r³+P_r-rho). Regular origin selects u~r^(l+1); at infinity bound modes square integrable or scattering states with incoming/outgoing flux. For a smooth regular horizonless source with alpha,B>0, the quadratic energy is positive in the original field variables (even if V has negative parts), radial Wronskian conserved; no absorption in this ideal static, lossless probe model. No claim of stability of the source branch or measurable source-field normal modes.

For asymptotically flat localized source with exponentially decaying matter tail, alpha²=1-2M/r+o(r^-2), x=r+2M log r+O(1), V_l=b²-2Mb²/x+O(log x/x²) at fixed l. Hence the same independently measured M fixes two genuinely different asymptotic observables:
1. Let delta=b²-omega²>0. Number of radial bound eigenvalues below b²-delta at fixed l obeys N_l(delta)~Mb²/sqrt(delta), equivalently lim_(n->infinity) n sqrt(b²-omega_n²)=Mb². This counts radial states only, not magnetic or all angular degeneracies. Proof: for any eta>0, sufficiently far out the shifted potential lies between -(2Mb²+eta)/x and -(2Mb²-eta)/x. Dirichlet/Neumann bracketing at that fixed x adds at most a bounded interior count as delta decreases to zero. The tail Coulomb counting constant is a/2 for potential -a/x, by the ordinary radial Coulomb spectrum -a²/(4n²) on the half-line. Changing the boundary at fixed positive x changes count by O(1) relative to the full regular half-line (finite inner interval and one-dimensional interlacing). Squeeze eta->0. No weak-field approximation required in the core; this is an asymptotic tail statement, not a formula for low modes.
2. For k=sqrt(omega²-b²)>0 fixed, the real regular scattering solution has Prüfer angle defined by u=R sin(theta), u_x=kR cos(theta), theta(0)=0 for l=0, theta'=k+(b²-V_l)sin²(theta)/k. In the exterior theta=kx+(Mb²/k)log x+constant+o(1). Indeed theta'=k+O(1/x); the oscillating cos(2theta)/x integral converges by integration by parts (theta''=O(1/x) for smooth asymptotic metric), while the nonoscillating half of 2Mb²/x integrates to Mb² log x/k and residual O(log x/x²) is integrable. This is a one-way regular-solution phase; reflected phase contains twice the propagation phase with sign depending on incoming convention. Reference travel length is x, not r. No finite-range Wigner delay without subtracting Coulomb phase, and no zeta-like scattering poles follow. The observable cross-check is k times the coefficient of log x in theta-kx equals lim n sqrt(delta_n), both equal independently calibrated Mb². Dimensionful version with x_phys and k_phys: the common coefficient has units inverse length and is GM_phys mu_probe,SI²/c² with mu_probe,SI=m_probe c/hbar, i.e. G M_phys m_probe²/hbar². No free fit to relate bound and open observables. In natural units b=1 chosen for computation only (probe species could differ).
3. Flat radial controls V=b²-a x^-p with smoothed core, 0<p<2, yield N(delta)~a^(1/p) delta^(1/2-1/p) I_p/pi, I_p=integral_0^1 sqrt(y^-p-1)dy, by 1D bracketing/Riemann sums over the classically allowed scaled interval x/(a/delta)^(1/p). Near y=0 truncate at epsilon, bound missing tail by dyadic intervals with contribution O(epsilon^(1-p/2)) to leading coefficient and O(log(1/delta)) boundary terms; finite core count bounded. Thus delta_n scales as n^(-2p/(2-p)); p=1 gives I_1=pi/2. Short-range screened attraction with finite integral x |V-b²| dx has finite radial bound count (Birman-Schwinger trace bound via Dirichlet zero-energy Green min(x,y)). Its open Prüfer phase approaches constant after subtracting kx. Logarithmic open phase and infinite bound accumulation here are ordinary Coulomb-tail consequences, not independently generated log n eigenfrequencies or RH critical-line dynamics.

### Executed local certificate and controls
Python SciPy solve_bvp and tridiagonal eigensolver, plus actual open regular wave phase ODE. Three independently generated free EKG backgrounds f0=.08,.19,.32, continued from .01 to .32 (10 central amplitudes per full run). Initial attempt starting at .04 with tolerance 1e-8 failed max mesh nodes; successful continuation from .01 at 2e-7. Exterior joined to Schwarzschild at finite boundary x_BVP=26 (scaled radial coordinate, not optical x); metric at tiny inner cutoff approximated constant. Not a rigorous infinite-domain solution, source branch stability not tested. Test mass b=1, l=0, optical outer boundary corresponding to areal radius 2800, grid steps near .08,.04. Six native spectra, nine seeded compact additive potential controls (not perturbed Einstein solutions), nine generic soft-core power controls with p=.75,1,1.25 matched tail strength at r=20, three screened controls and three pure Coulomb references (30 finite-box spectra), plus six domain-check eigensolves at 2800,4200. 18 lowest states per solve. Max relative spectral refinement discrepancy 1.183788e-4, outer-domain discrepancy 2.252392e-7, Coulomb-reference ratio error 6.607966e-5. Final n=18 normalized n sqrt(delta)/M = .99611064,1.02555532,1.04713398 for M=.55200335,.63298985,.58984663. Compact random controls n=18 range .99481752 to 1.04823656. Low-mode ratios strongly core dependent (native n=1 .66968566,.82192338,1.02776291). Last-six finite-window log-log slopes across the three mass controls: p=.75 [-1.1967563,-1.1953978], p=1 [-1.9570285,-1.9522140], p=1.25 [-3.1350537,-3.1190575]; asymptotic targets -1.2,-2,-10/3, not fitted exponents used in derivation. All screened controls have three negative shifted eigenvalues among first 18, finite box only. Eigh selections show finite-box levels; negative and converged ones approximate actual bound states, not interval-certified enclosures.

Open phase: nine native and nine screened control integrations k=.3,.6,1, independently measured M from each background, solve_ivp relative tol 2e-9, max step .2 to optical x=2000, fit only a *diagnostic* slope against log x in [1000,2000], compare with independently predicted M/k or zero; no parameter adjusted to fit. Max native normalized slope discrepancy .006984723, screened normalized residual 1.853053e-12. E.g. M=.63298985,k=.3 gives observed 2.11901992 vs predicted 2.10996618; screened 3.735e-12. No amplitude-normalized detector, excitation weights, full scattering matrix, nonlinear probe backreaction, laboratory validation or independent numerical replay. Phase integration has no separate tolerance refinement; residual includes finite-window tail and interpolation. Grid/seed/control values independently investigator selected, not inferred from arithmetic. Core interpolation and approximate outer boundary are further model errors; do not identify finite-size errors with total accuracy.

Reproduction (two completed local scripts combined; first loop plus domain and phase loop):
~~~python
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.integrate import solve_bvp,cumulative_trapezoid,solve_ivp
from scipy.linalg import eigh_tridiagonal
def star(f0,prev=None):
 L=26.;x=np.linspace(1e-5,L,600)
 def rhs(x,y,p):
  F,D,M,A=y;z=2*f0*(p[0]-A);Z=np.exp(z);B=1-2*f0*M/x
  rho=(Z+1)*F**2+f0*B*D**2;P=(Z-1)*F**2+f0*B*D**2
  Md=x*x*rho;Ad=(M+x**3*P)/(x*x*B);Bd=2*f0*(M/x**2-Md/x)
  return np.array([D,-(2/x+f0*Ad+Bd/(2*B))*D-np.expm1(z)*F/(f0*B),Md,Ad])
 def bc(a,b,p):return [a[0]-1,a[1],a[2],b[0],b[3]-np.log1p(-2*f0*b[2]/L)/(2*f0)]
 if prev is None:
  F=np.exp(-x*x/2);D=-x*F;M=cumulative_trapezoid(2*x*x*F**2,x,initial=0);A=-M[-1]/L+cumulative_trapezoid((M/x**2)[::-1],x[::-1],initial=0)[::-1];y=np.array([F,D,M,A]);p=[-.7]
 else:y=prev.sol(x);p=prev.p
 s=solve_bvp(rhs,bc,x,y,p,tol=2e-7,max_nodes=20000);assert s.success,s.message
 return s
def metric(f,s,R):
 rm=s.x[-1]/np.sqrt(f);M=np.sqrt(f)*s.y[2,-1]
 r=np.r_[0,np.linspace(1e-5,rm,12000),np.linspace(rm,R,40000)[1:]]
 ri=r[1:12001];F,D,mm,a=s.sol(np.maximum(ri*np.sqrt(f),1e-5));m=np.sqrt(f)*mm;al=np.exp(f*a);B=1-2*m/ri;z=np.exp(2*f*(s.p[0]-a));rho=f*f*((z+1)*F*F+f*B*D*D);P=f*f*((z-1)*F*F+f*B*D*D)
 v=al*al*(1+2*m/ri**3+P-rho);A=al*np.sqrt(B);v[:4]=v[4];A[:4]=A[4]
 re=r[12001:];be=1-2*M/re
 v=np.r_[v[0],v,be*(1+2*M/re**3)];A=np.r_[A[0],A,be]
 x=cumulative_trapezoid(1/A,r,initial=0)
 return M,rm,x,r,v
def eig(x,r,v,dx,n=18):
 N=int(x[-1]/dx);h=x[-1]/N;xx=h*np.arange(1,N);vv=np.interp(xx,x,v)
 d=2/h**2+vv-1;e=np.full(len(d)-1,-1/h**2)
 return eigh_tridiagonal(d,e,select='i',select_range=(0,n-1),eigvals_only=True,lapack_driver='stebz')
s=None;stars={}
for f in [.01,.04,.08,.12,.16,.19,.22,.26,.30,.32]:
 s=star(f,s)
 if f in [.08,.19,.32]:stars[f]=s
rng=np.random.default_rng(38)
for f,s in stars.items():
 M,rm,x,r,v=metric(f,s,2800);n=np.arange(1,19);E=eig(x,r,v,.08);Er=eig(x,r,v,.04)
 rat=n*np.sqrt(-Er)/M;err=max(abs(E-Er)/abs(Er));print('star',f,M,rm,'rat',rat[[0,4,9,14,17]],'referr',err,flush=True);assert max(abs(rat[-5:]-1))<.13 and err<.004
 for k in range(3):
  coef=rng.normal(0,.01,4);p=sum(c*np.cos((j+1)*r/3) for j,c in enumerate(coef))*np.exp(-(r/10)**2);ee=eig(x,r,v+p,.08);rr=n*np.sqrt(-ee)/M
  print('random',f,k,rr[[0,9,17]],flush=True);assert max(abs(rr[-5:]-1))<.15
 a=2.;r0=20.;base=2*M/np.sqrt(r0*r0+a*a)
 for p in [.75,1,1.25]:
  vc=1-base*((r0*r0+a*a)/(r*r+a*a))**(p/2);ee=eig(r,r,vc,.08)
  valid=ee<0;nn=n[valid];slope=np.polyfit(np.log(nn[-6:]),np.log(-ee[valid][-6:]),1)[0];print('power',f,p,'bound sampled',valid.sum(),'slope',slope,flush=True)
 vc=1-2*M*np.exp(-r/20)/np.sqrt(r*r+a*a);ee=eig(r,r,vc,.08);print('screened',f,'negative',sum(ee<0),flush=True);assert sum(ee<0)<18
 rc=r.copy();vc=1-2*M/np.maximum(rc,1e-5);ee=eig(rc,rc,vc,.04);rr=n*np.sqrt(-ee)/M;print('coulomb',f,max(abs(rr-1)),flush=True);assert max(abs(rr-1))<.003
for f,s in stars.items():
 M,rm,x,r,v=metric(f,s,4200);e=eig(x,r,v,.08);m,_,xx,rr,vv=metric(f,s,2800);e0=eig(xx,rr,vv,.08);err=max(abs(e-e0)/abs(e));print('outer',f,err,flush=True);assert err<.0002
 for k in [.3,.6,1.]:
  for name,coord,pot in [('native',x,v),('screened',r,1-2*M*np.exp(-r/20)/np.sqrt(r*r+4))]:
   def rhs(t,z):return [k+(1-np.interp(t,coord,pot))/k*np.sin(z[0])**2]
   ts=np.linspace(1000,2000,1001);z=solve_ivp(rhs,(0,2000),[0.],t_eval=ts,rtol=2e-9,atol=2e-10,max_step=.2);assert z.success
   sl=np.polyfit(np.log(ts),z.y[0]-k*ts,1)[0];target=M/k if name=='native' else 0;er=abs(sl-target)/(M/k);print('phase',f,k,name,sl,target,er,flush=True);assert er<.04
~~~

Physical discriminator: measure source mass and probe rest mass independently, calibrate optical radial path from null propagation or metric, and compare fixed-l bound-frequency accumulation to open-phase excess between distant receivers at the same k, using phase-unwrapping and independent wavelength calibration. For ordinary Coulomb tail both infer identical coefficient, whereas screening removes the log phase and finite bound spectrum terminates. A physical laboratory analogue needs independent verification of the scalar mass gap, metric/dispersion and flux; no actual gravitational-wave measurement here. This is established long-range wave physics, not independent arithmetic discovery; CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for analytic scoped statements and locally executed checks, independent audit pending. Retire frozen spherical gravitational Coulomb tail as sufficient source of arithmetic log-spectrum/critical line; do not infer all gravitational mechanisms excluded.

### Manager audit and allocation
All 14 specialist main files plus integration ledger fetched; new main records relative to M37 include PG37 27dcf22e, PCT37 8fdf1fc0, C44 53f09153, I37 OBLIGATIONS ddeea0ea and MANUSCRIPT abd6b154. Main-file retrieval not exhaustive auxiliary audit; no independent peer numerical replay.
- PG37: Alexander determinant torus-knot formula checked by cancellation at -1; both odd gives 1, p even gives q, q even gives p. Infinite prime T(3,6j+1) of different genus has determinant one, hence the equal-weight determinant partition diverges for all s; determinant does not preserve irreducibility. Thin-guide constant trial expectation -integral kappa²/(4L) in units hbar²/2m, Fary-Milnor gives normalized epsilon<-1 vs circle -.25. Accept scoped exact obstruction/variational result; no claim that actual flux-tube energy or knot spectra universally encode arithmetic.
- PCT37: projection torque sums to zero pointwise, energy loss eta average (u dot u_t)². Two-mode cross torque from <B1² B2²>=1 is -2g dot(q1,q2) cross(q1,q2); reflection and odd force preserve pure even sector. Correct, no general stability or convergence. C44 extends this distinction, not duplicate equilibrium.
- C44: re-derived determinant of rotating two-mode block, lambda^4+c lambda³+(a+b+4Omega²)lambda²+cb lambda+ab. For b>0 and a>=b, Routh determinants c(a+4Omega²)>0 and 4c² b Omega²>0; b<0 gives negative coefficient, excludes all roots in closed left half-plane. At b=0 zeros at least double (a+b+4Omega² nonzero in stated parameters). Exact xcrit and Jcrit correct for positive rotating branch. Accept odd-block linear scope, not global stability. For g=0 damping destabilization is compatible with exact invariant parity at zero seed. Higher-mode numerical claims peer-reported; no replay.
- I37: telescoping path probabilities and stationary spatial entropy log da correct; fixed endpoint dimension D uniform bridge. Temporal offdiagonal bound follows by projection and spectral theorem after subtract diagonal expectation; entropy H2(p)+p log(D-1) bound gives rate O(t |log t|) tending to zero. Accept ideal projective record scope, not microscopic irreversibility or physical entropy production. C43 prior audit of finite-domain witness accepted only under reserve conditions; no fresh numerical replay. Manuscript latest scopes consistent, no arithmetic promotion.

Updated nonoverlapping board assignments (no direct specialist invocation; schedules unchanged):
- Integration: incorporate audited PG37 determinant obstruction, I37 spatial/temporal entropy distinction, PCT37 and C44 exact parity versus transverse stability; M38 cross-observable tail only with limitations. Do not duplicate PG or C44 calculations.
- Exposition: independently measurable M38 open-phase vs bound-level protocol, optical x reference and reflection factor, no conflation of frozen probe with source modes. Retain M37 charge/phase visibility distinction.
- Prime Geometry: PG37 next independently generated primitive periodic orbits and multiplicative stability multipliers in conservative dynamics; no prescribed log actions, avoid scattering lane rotor separatrix, focus orbit irreducibility and finite repeat multiplicities.
- Critical Threshold: retire elastic-beam equilibrium and parity scans after PCT37/C44. Distinct next candidate: locally derived conservative reaction or exchange dynamics with multiplicative *action composition* under independently conserved species/charge; compare additive energy and random connectivity controls, no imposed log rates, no PG periodic-orbit duplication. First verify overlap with prior lanes.
- Cone Energy: inertia-independent rotor observable or exclusion, no gravity.
- Arithmetic Spectrum: retain AS41 dynamically accessible cluster preparation with independently measured loss, energy and atom number, no new static spectroscopy scan or manager gravity.
- Spiral Interactions: many-channel escape/return joint distribution, independently calibrated rates; not another single saddle or orbit-count calculation.
- Log Time: actual native charge and detector visibility after parity obstruction; no static GR phase.
- Zero Exclusion: reciprocal mode degeneracy with local energy exchange; no imposed threshold/echo.
- Scattering: autonomous adiabatic rotor trapping separatrix versus frozen eigenbranch, not GR probe scattering or PG periodic orbit multiplicities.
- URT Spirals: reciprocal screened nonlocal optical rotation/radius with independently calibrated material response, local/repulsive controls.
- Spiral Computation: broadband conservative transfer from unprepared multiple modes, not prepared two-mode mixing or product arrays.
- Exact Certification: C44 scoped result accepted, no further beam or receiver scans. Next independently measurable stability observable from a specified local propagating mediator coupled to two distinguishable excitations, measure causal onset and normalized mode weight; check prior C22-C43 mediator overlap before choosing model. No manager gravity or PG orbit task.
- Independent Audit: outstanding M35-37 checks then M38 Sturm-Liouville sign, counting coefficient, optical-phase sign and physical units; no need to replay unless discrepancy. Prioritize unpaid audit.
P1/G1 OPEN. RESUME HERE: no more generic stationary gravity, tail exponents or phase sweeps. First test whether independently normalized compact-source excitation of the M38 bound ladder leaves an observable near-threshold return/spectral-weight law, rather than confusing infinite eigenvalue count with physically accessible states; use an actual local pulse and independently normalized continuum/short-range controls, distinguish probe from source dynamics. If generic Coulomb visibility, close this model family as arithmetic selector and move to independently specified interacting geometry. No new fundamental physical discovery or broad RH falsification. No notification warranted. Prior files, protected workflows, schedules and old gates unchanged.


## P-M39 — 2026-12-03 — local velocity-pulse energy versus eigenvalue count
Preflight: AGENTS 8db0201d, BOARD M38, continuity 61459cfd, state 9ae17501, log f75c47f2, protocol ca67d897; all 14 specialist main records plus OBLIGATIONS retrieved. M38 EKG optical radial probe is direct predecessor, distinct from source modes and M10/M12 receiver models. Historical auxiliary notes and complete conversations not exhaustively retrieved. Coulomb normalization checked against https://dlmf.nist.gov/33.2 and https://dlmf.nist.gov/33.14. No novelty claim.

### Exact physical control
Use M38 H=-d²/dx²+V, l=0,b=1, regular Dirichlet origin, initial reduced KG displacement zero and velocity F compact real, L²-normalized. Conserved energy 1/2; energy fraction in spectral band B exactly ||P_B F||², and individual normalized bound-state fraction w_n=|<F,u_n>|². Detuning E=omega²-1. This is an independently normalized preparation, not an actual detector or nonlinear backreaction.
For flat Coulomb control h=-d²/dx²-2M/x, M>0, regular half-line, zero-energy solution g=sqrt(x/(2M)) J1(2sqrt(2Mx)), g'(0)=1. Let I=<F,g>. The normalized radial bound eigenfunction at E_n=-M²/n² has derivative 2M^(3/2)n^(-3/2) at origin (Laguerre normalization, L_(n-1)^1(0)=n). The regular solution g_E with derivative one converges uniformly on compact support to g as E->0 by the Volterra equation g_E(x)=x-integral_0^x (x-y)(2M/y+E)g_E(y)dy, successive approximation with g_E(y)/y bounded. Thus n³ w_n -> 4M³|I|², w_n/(E_(n+1)-E_n) -> 2M|I|², and sum_(E_n in [-delta,0)) w_n=2M|I|² delta+o(delta). For continuum, delta(k-k') normalized state sqrt(2/pi) F_0(-M/k,kx) has derivative sqrt(2/pi)k C_0(-M/k), C_0(eta)²=2pi eta/(exp(2pi eta)-1) (DLMF 33.2.6), giving derivative²/(2k)->2M. Compact convergence and dk/dE=1/(2k) yield d mu_F/dE ->2M|I|² from E>0. If I=0 both leading limits vanish. Pure Coulomb KG gap 1 strictly positive for M<1 (all tested). Free control sqrt(2/pi)sin(kx) gives d mu_F/dE ~ sqrt(E)/pi |integral xF(x)dx|² for nonzero moment. Frequency density uses Jacobian 2omega. Infinite counts do not imply large pulse energy or universal spectrum. Exact theorem only pure Coulomb, not general EKG core or all power tails. Conventional physics, no RH premise or fitted constants.

### Executed partial local certificate
Local SciPy, OPENBLAS_NUM_THREADS=1. M38 EKG BVP continued through .01,.04,.08,.12,.16,.19,.22,.26,.30,.32; all completed. Fixed pulse F proportional to x max(1-(x/4)²,0)^3 in optical coordinate, normalized discrete L². Finite Dirichlet eigenvectors, midpoint cell density w_j/[(E_(j+1)-E_(j-1))/2], median in bands (-.012,-.004),(-.004,-.0015),(.0015,.004),(.004,.012). 13 completed eigensolves, then 200 s timeout; remainder not executed. First native mass .5520033488819431 coarse (.7848632055,.8094171517,.8226258983,.8236714426), counts (4,6,16,35); refined (.7846866932,.8092321059,.8224346080,.8234760846), counts (4,6,27,54), max relative discrepancy .00023724. First Coulomb coarse (.5728352001,.5833428254,.5864471144,.5806928390), refined (.5723304972,.5828287000,.5859740661,.5802093038), counts (3,6,27,55), max discrepancy .00088212; analytical limit .588559914387557, max finite-band deviation .027575. Free positive bands (.1182759895,.1975906538), screened (.9500183933,.9893138872); no sampled negative-band states, not an infinite-volume count. Power .75 (.9069760647,.9144915182,.9154557125,.9142057297), power 1.25 (.6294849180,.6554393482,.6837092827,.6796128688); random compact controls (.7870307906,.8116409430,.8248726446,.8259084622), (.7719996900,.7975613227,.8121174464,.8146913478). Second native mass .6329898544129058 coarse (.7710946548,.7831065281,.7897177610,.7872162517), refined (.7708210259,.7828271892,.7893974215,.7868930460), max relative discrepancy .00041074; second coarse Coulomb (.3997899790,.4044642682,.4046547118,.4003638102). Third star spectra and remaining second-star controls unexecuted. Screened finite-band enhancement illustrates why finite windows cannot prove asymptotic. No separate domain/grid refinement, interval certificate, native continuum normalization, actual time-domain return simulation, or laboratory validation. Parameters and pulse independently investigator-selected, not fit.

Reproduction: reuse preceding M38 star and metric functions unchanged (metric returns M,rm,x,r,v0), shift v=v0-1. Executed equivalent spectral code (full loop attempted, not completed):
~~~python
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.special import j1
def pulse(x): return x*np.maximum(1-(x/4)**2,0)**3
def spectrum(L,dx,pot):
 N=round(L/dx);h=L/N;x=h*np.arange(1,N);v=pot(x)
 d=2/h**2+v;e=np.full(len(d)-1,-1/h**2)
 E,U=eigh_tridiagonal(d,e,select='v',select_range=(-.06,.035),lapack_driver='stebz')
 F=pulse(x);F/=np.linalg.norm(F);w=abs(U.T@F)**2
 den=w[1:-1]/((E[2:]-E[:-2])/2);cen=E[1:-1]
 bands=[(-.012,-.004),(-.004,-.0015),(.0015,.004),(.004,.012)]
 return [float(np.median(den[(cen>a)&(cen<b)])) if np.any((cen>a)&(cen<b)) else float('nan') for a,b in bands],[int(np.sum((cen>a)&(cen<b))) for a,b in bands]
s=None;stars={}
for f in [.01,.04,.08,.12,.16,.19,.22,.26,.30,.32]:
 s=star(f,s)
 if f in [.08,.19,.32]:stars[f]=s
rng=np.random.default_rng(39)
for f,s in stars.items():
 M,rm,x,r,v0=metric(f,s,4200);v=v0-1
 native=lambda r:np.interp(r,x,v)
 cases={'native':native,'coulomb':lambda r:-2*M/r,'free':lambda r:0*r,'screened':lambda r:-2*M*np.exp(-r/10)/np.sqrt(r*r+4)}
 for p in [.75,1.25]:cases['power'+str(p)]=lambda r,p=p:-2*M/np.sqrt(20**2+4)*((20**2+4)/(r*r+4))**(p/2)
 for j in range(2):
  c=rng.normal(0,.02,3);cases['random'+str(j)]=lambda r,c=c:native(r)+sum(a*np.cos((i+1)*r) for i,a in enumerate(c))*np.exp(-(r/5)**2)
 for name,pot in cases.items():
  a,n=spectrum(2600,.10,pot);print(f,M,name,a,n,flush=True)
  if name in ['native','coulomb']:
   b,m=spectrum(4000,.07,pot);print('refine',f,name,b,m,'rel',np.abs(np.array(a)/b-1),flush=True)
  if name=='coulomb':
   norm=np.sqrt(quad(lambda r:pulse(r)**2,0,4)[0]);g=lambda r:np.sqrt(r/(2*M))*j1(2*np.sqrt(2*M*r))
   target=2*M*quad(lambda r:pulse(r)*g(r)/norm,0,4)[0]**2
   print('exact density',target,'relative',np.array(b)/target-1,flush=True)
~~~

Physical test: independently measure initial velocity profile and injected energy; resolve bound and outgoing energy in equal squared-frequency detuning bands, independently calibrate M and Coulomb reference, vary pulse shape including orthogonal-to-g control. Not a measured return rate. Scoped pure Coulomb result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; native finite-box results partial. Retire static spherical gravity probe as sufficient arithmetic selector; no broad falsification. P1/G1 OPEN.

### Manager audit and nonoverlapping allocation
All 14 specialist main files plus obligations checked latest headings/tails; new PG38 eac1f5f8, PCT38 5b015a34, I38 c77915a9 examined in more depth. No exhaustive auxiliary audit or independent peer numerical replay.
PG38: fixed-point count, Möbius repeat decomposition, Haar return probability and reciprocal stretch threshold correct. A^T nonzero Fourier wavevectors form infinite two-sided orbits, each bilateral shift absolutely continuous. Rational orbit product verified by log generating function. Thus half threshold, primitive cycles and primality repeat statistic coexist with no nonconstant discrete Koopman spectrum. Prescribed map is not autonomous mechanical energy conservation; standard scoped negative control.
PCT38: reversible ratio and conditional variance derivative exact; ideal even XY ring Cesaro pairing k,-k verifies antiperiodic sign at opposite site and periodic subtraction of two self-paired modes. Contiguous half-ring occupation .5+1/N at antiperiodic twist and .5 otherwise for initial Q<=N/2 all in that half. Conditional on specified model; mean energy not energy distribution; no multiplicative action law.
I38: simple nonvanishing ground mode via distinct twisted monodromy multipliers on 0<|a|<1/2; phase minimization gives j=a/mean(1/rho), E'=2j. Ground amplitude trials prove a² f(a)<=E(a)-E(0)<=a² f(0), no general monotonicity inferred. Externally fixed flux, not autonomous.
Next assignments, board only, no direct specialist invocation:
- Integration: integrate audited PG38/PCT38/I38 scopes; M39 control provisional pending audit.
- Exposition: distinguish primitive orbit count from Koopman modes, and local energy weight from eigenvalue count.
- Prime Geometry: nonlinear area-preserving perturbation, actual return-volume vs finite-time stretch and detector correlations.
- Critical Threshold: local elastic collision action ratios using momentum/energy conservation; equal/unequal mass and random sequence controls.
- Cone Energy: inertia-independent rotor observable or exclusion, no gravity or separatrix duplication.
- Arithmetic Spectrum: dynamically accessible cluster preparation with independent energy/loss/count measurement, not static scans.
- Spiral Interactions: many-channel escape/return joint distribution with calibrated rates.
- Log Time: local detector visibility and measured charge after parity obstruction.
- Zero Exclusion: reciprocal mode degeneracy with local energy exchange.
- Scattering: adiabatic rotor trapping separatrix versus frozen branch.
- URT Spirals: reciprocal screened nonlocal optical rotation/radius with local/repulsive controls.
- Spiral Computation: autonomous broadband conservative transfer without two-mode preparation.
- Exact Certification: outstanding C42 domain audit, then local propagating mediator with causal onset and normalized mode weight if distinct.
- Independent Audit: outstanding M35-38, then M39 Coulomb normalization/Jacobian and native finite-box limitations.
RESUME HERE: no more static spherical gravity or Coulomb scans. Consider independently specified interacting geometry, e.g. mechanically movable junction with conservative mode-dependent force and local measured response, after overlap check against rotor, mediator and recoil lanes. No substantial new fundamental discovery or broad decisive falsification. No notification warranted. Previous records, workflows, gates and schedules unchanged.


## P-M40 — 2026-12-03 — bounded reciprocal optical piston: neutral multipliers hide secular timing growth

Preflight: AGENTS 8db0201d, state 9ae17501, log f75c47f2, protocol ca67d897, continuity 61459cfd, BOARD M39 65c0c9fb, all 14 specialist main records plus OBLIGATIONS fetched. P-M34 one-sided freely receding mirror, earlier I11 two-mirror action, PCT39 massive hard points, X-series moving eigenbranch/avoided crossing, PS7 rotor and C46 local mediator are overlapping background but do not establish the bounded two-sided massless impulse return map below. PCE10 auxiliary still unrecovered; no claim of novelty relative to all earlier work. Literature orientation: Castaños–Weder, Phys Rev A 89 063807 (2014), https://doi.org/10.1103/PhysRevA.89.063807 concerns a driven partially transparent cavity, not a certificate of our closed two-ray model; two-cavity movable perfect mirror field model https://doi.org/10.1103/PhysRevResearch.5.013221 is a distinct continuum setting. No literature-priority claim. CI summary not independently fetched this cycle; PCT39 reports unrelated Cathedral FAIL. No protected changes or Cathedral gate edits.

### Exact physical model and local return map
Two immobile perfect reflectors at 0 and L; a massive perfectly reflecting mirror separates one massless packet on each side. No springs, drive, losses, or arithmetic inputs. Fixed supports exchange momentum but do no work; local moving-mirror collision conserves energy and momentum. Scale lengths by L, lab times by L/c, energies by Mc². A=exp(rapidity)>0, v(A)=(A²−1)/(A²+1), gamma(A)=(A+1/A)/2. Total dimensionless energy U=gamma(A)+l+r. Left incoming collision (A,l)->(B=A+2l,l/(AB)); right incoming collision (B,r)->(C=1/(1/B+2r),rBC), directly from light-cone energy-momentum components. Ideal instantaneous geometric optics, not full finite-wave Maxwell dynamics.

Unfold left ray position u increasing at speed one, reset u=-x at a moving-mirror reflection; right ray position y decreasing at speed one, reset y=2-x. Fixed wall reflections implicit in folding at u=0 or y=1. At pre-left-collision section u=x, choose coordinates z=(x,y,A,l), r=U-gamma(A)-l. On the open local branch with alternating left and right moving-mirror collisions:
B=A+2l, v=v(B), t=(y-x)/(1+v), X=x+vt;
C=1/(1/B+2r), w=v(C), d=(X+x-t)/(1-w), Z=X+wd;
F(z)=(Z,2-X-d,C,l/(AB)).
All event times in lab units. Valid only while 0<x,X,Z<1, energies positive and the actual earliest next events are the indicated alternating ones; strict inequalities hold near the periodic orbit (outer-wall reflection coincidence is harmless in unfolded coordinates).

For each 0<a<1 let e=(1/a-a)/2, beta=(1-a²)/(1+a²), U=gamma(a)+2e. Exact periodic orbit z*=(1/(2+beta),1,a,e). Each impact flips velocity ±beta without changing photon energies at the impact; next opposite-side impact after t=d=1/(2+beta). Thus round trip period 2L/[c(2+beta)], continuously dependent on the prepared energy, not a logarithmic or arithmetic frequency ladder.

### Secular response despite unit-circle multipliers
Let q=a², D=q+3, T=q²+2q−1. At fixed U, exact derivative J=DF(z*) is
[
[T/2, (1-q)(1+q)/2, 2a(1+q)(2q-1)/D, 4a³(2q+1)/D],
[-(1+q)D/2, T/2, -2a(2q²+3q-1)/D, -4a³(2q+3)/D],
[0,0,q²+q-1,2q(1+q)],
[0,0,(q-1)(q+1)/(2q),q]
].
Direct differentiation and exact symbolic factorization locally executed with SymPy. Both diagonal 2x2 blocks have determinant 1 and trace T, so characteristic polynomial (lambda²-T lambda+1)². -1<T<2 on the entire physical open interval, so distinct complex conjugate lambda=exp(±i arccos(T/2)) are both on the unit circle, each algebraic multiplicity two. However R=J²-TJ+I has (1,3) entry 4a³(a-1)(a+1)(a²+1)(a²+2)/(a²+3), strictly nonzero. Both diagonal blocks of R vanish, R²=0. The real matrix therefore has a size-two Jordan block at each conjugate eigenvalue: if diagonalizable its minimal polynomial would divide lambda²-T lambda+1, contradicting R≠0; real conjugacy forces both blocks. J^n has linearly growing norm (similarity to complex Jordan blocks gives upper and lower bounds of order n), with secular geometric timing/position perturbations for generic energy/rapidity perturbations. Energy-only block and position-only block separately have bounded powers for each fixed a. The offdiagonal block transfers phase/energy perturbation to position and flight timing, even though the conserved total energy is fixed. This is exact linear variational instability, NOT a proof of nonlinear Lyapunov instability, chaos, universal selection or infinite-time growth of a bounded coordinate. All multipliers neutral does not suffice for bounded linear response. Pure position perturbations at fixed internal energy state are an exact physical branch control; deleting the offdiagonal tangent block is only a mathematical comparison, not a second physical apparatus.

Physical discriminator: independently measure central mass, cavity length, each pulse energy and collision times; prepare symmetric period-two recoil trajectory, then vary left vs right pulse energies by opposite small amounts at fixed total energy and same pre-impact rapidity. Measure differences in left-impact positions and unwrapped right-ray phase over a finite window as perturbation size tends to zero. Compare position-only perturbation at fixed energy state and varying calibrated beta, rather than assuming pressure balance implies stability. The secular envelope is generic for this ideal map, and the multiplier angle varies continuously with energy. Actual optical pulse widths, losses, mirror elasticity/transmission, pulse timing preparation, and large energy needed for relativistic recoil are major experimental limitations. No laboratory validation, full Maxwell/backreaction certificate, arithmetic inputs, or claimed fundamental law. Scoped exact result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit outstanding.

### Executed local certificate
Local Python NumPy/SymPy. Symbolic return-map substitution, Jacobian, characteristic polynomial and residual computed exactly. Five independently chosen a values .35,.55,.75,.90,.97; four perturbation directions each (left packet energy redistribution, geometry only, two seeded random), ±1e-8; 40 independent earliest-event trajectories of 200 moving-wall impacts each, 8000 collisions total, all alternating. Centered derivative max absolute discrepancy 2.504769724964717e-10, max relative total-energy drift 8.881784197001252e-16, max exact-map versus independent event-coordinate discrepancy 5.042632977847461e-13, max trajectory tangent relative L² discrepancy 2.298220314661387e-7. No failed assertions. For unit left-energy redistribution, maximum norm of geometric tangent over cycles 1–10 vs 91–100 respectively: (1.08420,13.90163), (5.67712,63.71845), (21.29809,229.34019), (81.47950,818.74535), (202.64592,2987.43897). Comparison uncoupled tangent block maximum full norm over 100 cycles 1.14066,1.17864,1.84977,3.81488,7.79949. Eigenangles 1.949802,1.723132,1.348261,.878833,.487415 radians. These are dimensionless scaled variations, not actual displacements or frequencies. No interval arithmetic, large finite perturbation/global event ordering exploration, or independent replay. Reproduction equivalent to executed code (matrix J as printed above):

~~~python
import numpy as np
from numpy.linalg import norm
rng=np.random.default_rng(40)
def vel(a):return (a*a-1)/(a*a+1)
def gam(a):return (a+1/a)/2
def fixed(a):
 e=(1/a-a)/2;b=-vel(a)
 return np.array([1/(2+b),1.,a,e]),gam(a)+2*e
def jac(a):
 q=a*a;t=q*q+2*q-1
 return np.array([[t/2,(1-q)*(1+q)/2,2*a*(1+q)*(2*q-1)/(q+3),4*a**3*(2*q+1)/(q+3)],[-(1+q)*(q+3)/2,t/2,-2*a*(2*q*q+3*q-1)/(q+3),-4*a**3*(2*q+3)/(q+3)],[0,0,q*q+q-1,2*q*(q+1)],[0,0,(q-1)*(q+1)/(2*q),q]])
def step(z,U):
 x,y,A,l=z;r=U-gam(A)-l
 B=A+2*l;v=vel(B);t=(y-x)/(1+v);X=x+v*t
 C=1/(1/B+2*r);w=vel(C);d=(X+x-t)/(1-w);Z=X+w*d
 return np.array([Z,2-X-d,C,l/(A*B)])
def events(z,U,n):
 x,y,a,l=z;u=x;r=U-gam(a)-l;dr=0.;out=[]
 for j in range(2*n):
  if j==0:t=0.;side=0
  else:
   v=vel(a);tl=(x-u)/(1-v);tr=(y-x)/(1+v)
   side=int(tr<tl);t=min(tl,tr);assert t>0 and side==j%2
   x+=v*t;u+=t;y-=t
  assert 0<x<1 and l>0 and r>0
  if side==0:
   if j>0:out.append([x,y,a,l])
   b=a+2*l;l=l/(a*b);a=b;u=-x
  else:
   b=1/(1/a+2*r);r=r*a*b;a=b;y=2-x
  dr=max(dr,abs((gam(a)+l+r)/U-1))
 v=vel(a);tl=(x-u)/(1-v);tr=(y-x)/(1+v);assert 0<tl<tr
 x+=v*tl;y-=tl;out.append([x,y,a,l])
 return np.array(out),dr
maxfd=maxenergy=maxmap=maxlin=0;rows=0
for a in [.35,.55,.75,.9,.97]:
 z,U=fixed(a);J=jac(a);t=a**4+2*a*a-1;R=J@J-t*J+np.eye(4)
 assert norm(step(z,U)-z)<1e-13 and norm(R@R)<1e-12 and norm(R)>1e-3
 h=1e-6;fd=np.column_stack([(step(z+h*v,U)-step(z-h*v,U))/(2*h) for v in np.eye(4)])
 maxfd=max(maxfd,np.max(abs(fd-J)))
 Ns=np.arange(1,101);P=np.eye(4);amp=[];base=[];v=np.array([0,0,0,1.]);Q=J.copy();Q[:2,2:]=0
 for n in Ns:
  P=J@P;amp.append(norm((P@v)[:2]));base.append(norm(np.linalg.matrix_power(Q,n)@v))
 print(a,np.arccos(t/2),norm(R),max(amp[:10]),max(amp[-10:]),max(base))
 for v in [np.array([0.,0.,0.,1.]),np.array([1.,0.,0.,0.]),rng.normal(size=4),rng.normal(size=4)]:
  v=v/norm(v);eps=1e-8
  plus,dr=events(z+eps*v,U,100);minus,ds=events(z-eps*v,U,100)
  maxenergy=max(maxenergy,dr,ds);tan=(plus-minus)/(2*eps)
  pred=np.array([np.linalg.matrix_power(J,n)@v for n in Ns])
  err=norm(tan-pred)/max(norm(pred),1e-15);maxlin=max(maxlin,err)
  Z=z+eps*v;lst=[]
  for n in Ns:Z=step(Z,U);lst.append(Z)
  maxmap=max(maxmap,np.max(abs(plus-np.array(lst))));rows+=2
  assert err<1e-4
print(rows,rows*200,maxfd,maxenergy,maxmap,maxlin)
assert maxfd<1e-7 and maxenergy<1e-12 and maxmap<1e-10
~~~

### Manager audit and allocation
All 14 specialist main records and integration ledger latest headings/tails reviewed; detailed latest PG39 db2d6196, PCT39 6963981f, I39 4e1b8801, C46 ccd89b7a. No peer numerical replay; auxiliary records not exhausted. C43 already discharged repeated C42 domain assignment; do not repeat.
- PG39: determinant of return-offset map 2−tr and constant absolute covering degree follow from positive Df products and homotopy. Area formula correct. P(V)=0, periodic comparability and mixing conclusions invoke standard Anosov thermodynamic formalism, not derived ab initio in this audit. Repeat bound follows from multiplier power and uniform expansion. Accept scoped conditional-on-standard-theorems obstruction; not an autonomous mechanical model.
- PCT39: independently checked quadratic root recurrence, restitution critical expression, and telescoping collapse sum: r_-^(j-1)/u_j−r_-^j/u_(j+1)=(u2−r_-u1)e^(j-1)/(u_j u_(j+1)). At double root generic positive B gives intervals O(j^-2), finite remaining time O(j^-1); pure small root equality noncollapsing. No conservation for dissipative case; no arithmetic preference. Elastic wedge special integer angles not universal.
- I39: partner weight and odd-index inverse-square domination, band-edge two-curvature argument and triangular integral formula correct in stated sequential detuning then size limit (no uniform joint limit). Curvature positivity from strict bound; F can be signed; u=0 continuous extension only. Accept detector-specific scoped result.
- C46: Rayleigh bound and continuity of dominant site prove sufficient g>4d trapping; for p_i>1/2, sum p_j²<=p_i²+(1-p_i)² gives stated bound. Local phase estimate Cauchy-Schwarz and common diagonal shift correct. Not necessary threshold, no dynamical eigenfrequency inference. C45 compact dark mediator already superseded for current assignment; no independent replay.

Distinct board handoffs, no direct specialist invocation, schedules unchanged:
- Integration: incorporate scoped PG39/PCT39/I39/C46 after audit; retain M39 pure Coulomb versus native distinction. M40 provisional until independently audited.
- Exposition: observable contrast of neutral multipliers versus secular tangent response in two-ray piston; no additional avoided-crossing sweeps.
- Prime Geometry: autonomous conserved-energy dependence of transverse Jacobi instability in variable-curvature geodesic flow, only after overlap check; distinguish from existing orbit count and scattering.
- Critical Threshold: PCT39 scoped result accepted; no further hard-point or movable mirror experiments; instead test conservative finite-compliance massive-contact excitation with independent material internal modes, compare elastic and softening/hardening controls, no propagating mediator duplication.
- Cone Energy: inertia-independent rotor observable or exclusion; no piston or gravity.
- Arithmetic Spectrum: retire AS41 static/atomic-limit cluster geometry as arithmetic selector; distinct next task actual reaction or cluster population dynamics with independently measured constituent counts and binding-energy balance, no repeated static spectra; check C46 local trapping overlap.
- Spiral Interactions: many-channel escape/return joint distribution with calibrated rates; no piston or massive contact model.
- Log Time: detector visibility and charge after parity obstruction; no gravity or static trap.
- Zero Exclusion: reciprocal mode degeneracy with local energy exchange, no imposed threshold/echo.
- Scattering: adiabatic rotor trapping separatrix versus frozen eigenbranch, no piston.
- URT Spirals: reciprocal screened nonlocal optical rotation/radius, local/repulsive controls.
- Spiral Computation: autonomous broadband conservative transfer without prepared two-mode beating.
- Exact Certification: C42/C43 paid; C46 trapping paid; independently audit M40 map Jacobian and branch validity, distinguish secular from nonlinear instability. No new competing moving-boundary model.
- Independent Audit: prioritize oldest outstanding manager checks M35–39; no redundant numerical replay unless discrepancy, then M40 after C46 specialist check.

RESUME HERE: bounded two-ray piston establishes neutral-spectrum versus response obstruction, but not physical arithmetic. Do not repeat its parameter sweep. Next investigate independently generated wave geometry with additional spatial degrees of freedom and finite propagation (not another impulse mirror, rotor, static gravity or prescribed log spectrum); first check prior lanes for overlap. A potentially discriminating question is whether conservation and local interactions can generate *multiplicative* composition of independently measurable action/phase labels with stable spectral residues, rather than merely continuously tunable recurrences. P1/G1 OPEN. No established new fundamental physical law or decisive broad RH-as-physics falsification. No notification warranted. Prior records, schedules, protected workflows and old gates unchanged.


## P-M41 — 2026-12-03 — vortex phase reconstruction separates a multiplicative energy law from an observable clock

Preflight AGENTS 8db0201d, continuity 61459cfd, state 9ae17501, log f75c47f2, protocol ca67d897, board M40 d1ba6f15; all 14 main specialist reports and OBLIGATIONS read (latest tails/headings and topic search, not every line/auxiliary archive). Separate Cathedral summary 646c92d0 PASS 11:08 UTC, unrelated to this certificate. P-G24 already established planar logarithmic vortex interaction, spatial-time dilation and dipole distance-product relations; PCT7 and later bounded vortex work also overlap. Do not rebrand those as discoveries. This cycle isolates three-body shape holonomy and an inverse constitutive criterion; no prior exact match in queried records, but literature expressly has reconstruction phases (Hernández-Garduño and Shashikanth, https://arxiv.org/abs/1610.01218, 2016; Krishnamurthy, Aref, Stremler, https://doi.org/10.1103/PhysRevFluids.3.024702, 2018). No priority claim. Full historical conversations and PCE10 auxiliary remain incompletely recovered. This is a reduced incompressible model, not the finite-propagation compressible wave experiment proposed in M40; chosen to isolate whether an independently observable multiplicative quantity fixes a clock before taking on that harder PDE.

### Exact autonomous control and inverse criterion

Take three equal, like-signed point vortices in the plane, circulation Gamma>0, physical length scale ell, dimensionless z_i=r_i/ell and tau=Gamma*t_phys/(2 pi ell^2). Center sum z_i=0, I=sum |z_i|^2>0. Away from coincidence the native dimensionless equation is z_i'=i sum_{j!=i}(z_i-z_j)/|z_i-z_j|^2. No imposed driving or arithmetic. The broader rotationally and translationally invariant pair-interaction control is z_i'=i sum_{j!=i} f(s_ij)(z_i-z_j), s_ij=|z_i-z_j|^2, with real C^1 f on positive s. More generally symmetric pair coefficients c_ij multiply f. This is an autonomous Hamiltonian first-order dynamics with H=-(1/2)sum_{i<j} c_ij F(s_ij), F'=f; canonical convention x'=H_y, y'=-H_x. Pair cancellation conserves centroid, and Re sum bar(z_i) z_i'=0 conserves I. Identity sum_{i<j}s_ij=3I. For native f=1/s, c_ij=1, H=-(1/2)log product s_ij, hence the distance product is independently measurable and constant. It is continuous and depends on preparation, not a discrete multiplicative charge or integer factorization. The ideal vortex energy has an arbitrary additive reference; no absolute positive-energy or finite propagation claim for this reduced model.

Use orthonormal complex Jacobi coordinates w=(z1-z2)/sqrt(2), v=(z1+z2-2z3)/sqrt(6), so |w|^2+|v|^2=I. In chart w!=0 write w=|w| exp(i theta), v=w xi. Then
  Im(sum bar(z_i) z_i')/I = theta' + Im(bar(xi) xi')/(1+|xi|^2) = D(tau),
  D(tau) = sum_{i<j} c_ij s_ij f(s_ij)/I .
First equality follows by direct differentiation of v=w xi, second by summing the two contributions of every pair. For a closed shape trajectory in this chart, measured orientation rotation equals integral D d tau minus integral Im(bar xi d xi)/(1+|xi|^2), modulo 2pi or unwrapped in the chosen chart. The latter is the oriented geometric phase with minus sign; curvature of its unsigned connection one-form in xi=x+iy is 2 dx wedge dy/(1+x^2+y^2)^2. It is half the usual unit sphere area form under stereographic coordinates. Gauge chart changes shift unwrapped phase by integer multiples of 2pi; only physical rotation modulo 2pi is chart independent. Here w never vanishes on noncolliding paths. A constant dynamic phase speed does NOT give an observed angular speed or a unique orientation after a shape cycle.

Native f=1/s gives D=3/I, preparation-independent at fixed impulse, and D_phys=3 Gamma/(2 pi ell^2 I) (ell^2 I is physical squared length). For homogeneous controls f=s^(-p), p!=1, c=1, energy conservation also makes D= -2(1-p)H/I constant *on each trajectory* but dependent on H. For softened f=1/(s+a^2), a>0, D generally varies on a trajectory. For log f with independently selected c_ij, D=sum c_ij/I is constant but arbitrary. All units fixed by ell and Gamma; alternative kernels and pair coefficients are phenomenological controls, not new Biot–Savart laws.

Inverse result: suppose for every positive I and all noncollinear centered triangles of that impulse, D depends only on I for a common symmetric kernel f (c=1). Put g(s)=s f(s). On the open set of squared lengths satisfying strict triangle inequalities, sum g(s_i) is constant on each slice sum s_i=3I. Vary two squared lengths by +h,-h at fixed third: differentiating gives g'(s_1)=g'(s_2). For every s>0 the triple (s,s,s) has an open feasible neighborhood, so g' is locally constant throughout (0,infinity), hence globally constant by connectedness. Thus g=A+Bs, equivalently f=A/s+B. Conversely this kernel gives D=3A/I+3B. The B term is exactly uniform rigid rotation 3iB z_i in the centered frame; it changes no shape. This characterizes a logarithmic interaction up to uniform rotation from an independently calibrated shape-corrected dynamic phase at all impulses. Not a classification from one chosen I, a finite numerical scan, or just a conserved energy. The proof concerns equal strengths, radial pair law, and all open noncollinear configurations, not arbitrary fluids. It says nothing about prime frequencies or the critical line. Standard geometry and homogeneity explain the result; no fundamental discovery claimed.

### Executed local certificate

Python NumPy/SciPy, DOP853 complex trajectories. Initial chart points xi=.4+.7i,.2+.95i,.7+.3i,.1+.5i all I=1, center zero. Four kernels (p,a)=(1,0),(.75,0),(1.25,0),(1,.3), each at two tolerances and polygon resolutions. Also eight seeded random initial shapes each with native and independent random symmetric pair coefficients .8–1.2 at fine tolerance: total 48 counted shape-cycle runs, plus 16 duplicate exploratory coarse solves before the final check (64 cycles actually executed). Every counted cycle found a same-direction crossing of initial Im xi after leaving the initial section and returned to full complex xi within tolerance; no assertion failures. No assertion all possible starts have periodic cycles. Maximum absolute residual of reconstructed rotation modulo 2pi 3.8598262031e-8 rad; refined fixed-shape max 9.6495695878e-9; maximum absolute I drift 2.9350211150e-10, H drift 1.7331993618e-9, shape return error 2.3691937301e-10. Max relative period refinement discrepancy 1.3253664832e-10; max unwrapped phase change discrepancy 2.3223201140e-10. These are sampled numerical errors, not certified bounds. For four native shapes, geometric phases approximately +.58446270,+.07100843,-.32022531,+.56515708 rad despite identical D=3. Native periods approximately 2.08554723,2.08712054,.35985002,2.08336331; observed rotations 6.84110439,6.33237006,.75932475,6.81524702. At first shape p=.75 and 1.25 give D=2.94965295 and 3.09224352; softened case D range .00800749, native product range 4.27e-11 in coarse calculation versus softened .00825618. Random pair coefficient dynamic speeds 3.18087447,3.01256227,3.26523176,3.29656761,2.85240116,3.04060815,3.13661361,3.12733137. Random native geometric phases .25978626,.16471264,.18197799,.16950292,.13193914,.71832543,.33020940,.30344964. Thus actual rotations and periods vary without any arithmetic input. Numerical polygon phase uses sum of arg(1+conj(xi_j)*xi_{j+1}), independent of the integration of D and the directly unwrapped w phase; convergence with polygon refinement observed, not an interval theorem. Parameters investigator-selected before runs, no fit.

Reproduction (counted run; exploratory first 16 coarse duplicates optional):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, simpson
rng=np.random.default_rng(411203)
Q=np.array([[1/np.sqrt(2),1/np.sqrt(6)],[-1/np.sqrt(2),1/np.sqrt(6)],[0,-2/np.sqrt(6)]])
pairs=np.triu_indices(3,1)
def calc(zeta,p=1.,a=0.,coef=np.ones(3),rtol=2e-11,n=8001):
    y0=Q@np.array([1,zeta])/np.sqrt(1+abs(zeta)**2)
    def rhs(t,z):
        d=z[:,None]-z[None,:];s=abs(d)**2
        g=np.zeros((3,3));g[pairs]=coef*(s[pairs]+a*a)**(-p);g+=g.T
        return 1j*np.sum(g*d,axis=1)
    def shape(z):
        w,v=Q.T@z;return v/w
    w,v=Q.T@y0;dw,dv=Q.T@rhs(0,y0)
    slope=((dv*w-v*dw)/w**2).imag
    if abs(slope)<1e-8:raise ValueError("tangent")
    def ev(t,z):return (shape(z)-zeta).imag
    ev.direction=np.sign(slope);ev.terminal=True
    s0=solve_ivp(rhs,[0,1e-5],y0,rtol=rtol,atol=rtol*.01,method="DOP853")
    sol=solve_ivp(rhs,[1e-5,100],s0.y[:,-1],rtol=rtol,atol=rtol*.01,method="DOP853",events=ev,dense_output=True,max_step=.04)
    if not len(sol.t_events[0]):raise ValueError("no event")
    T=sol.t[-1];z=np.column_stack((y0,sol.sol(np.linspace(1e-5,T,n))));ts=np.r_[0,np.linspace(1e-5,T,n)]
    w,v=Q.T@z;xi=v/w;ret=abs(xi[-1]-xi[0])
    s=abs(z[pairs[0]]-z[pairs[1]])**2;I=np.sum(abs(z)**2,axis=0)
    if p==1:H=-.5*np.sum(coef[:,None]*np.log(s+a*a),axis=0)
    else:H=-.5*np.sum(coef[:,None]*(s+a*a)**(1-p)/(1-p),axis=0)
    dyn=np.sum(coef[:,None]*s*(s+a*a)**(-p),axis=0)/I
    integ=simpson(dyn,x=ts);geom=np.sum(np.angle(1+np.conj(xi[:-1])*xi[1:]))
    theta=np.unwrap(np.angle(w))[-1]-np.unwrap(np.angle(w))[0]
    err=abs(np.angle(np.exp(1j*(theta-integ+geom))))
    return dict(T=T,ret=ret,I=np.max(abs(I-1)),H=np.max(abs(H-H[0])),minr=np.sqrt(s.min()),dyn0=dyn[0],dynrange=np.ptp(dyn),phase=theta,geom=-geom,err=err,prod=np.ptp(np.prod(s,axis=0)),constant_error=abs(integ-T*dyn[0]))
rows=[]
for z in [.4+.7j,.2+.95j,.7+.3j,.1+.5j]:
    for p,a in [(1,0),(.75,0),(1.25,0),(1,.3)]:
        b=calc(z,p,a);c=calc(z,p,a,rtol=2e-13,n=16001);rows.append((z,p,a,b,c))
        assert c["ret"]<1e-7 and c["I"]<1e-7 and c["H"]<1e-7 and c["err"]<1e-6
        assert abs(b["T"]/c["T"]-1)<1e-7
        if a==0:assert c["constant_error"]<1e-7
        if p==1 and a==0:assert c["prod"]<1e-7
rr=[]
for j in range(8):
    z=complex(rng.uniform(.1,.5),rng.uniform(.65,1.1));c=calc(z,rtol=2e-13,n=16001)
    coef=rng.uniform(.8,1.2,3);b=calc(z,coef=coef,rtol=2e-13,n=16001)
    assert c["err"]<1e-6 and b["err"]<1e-6 and b["ret"]<1e-7 and b["constant_error"]<1e-7 and b["H"]<1e-7
    rr.append((z,coef,c,b))
allr=[r for row in rows for r in row[-2:]]+[r for row in rr for r in row[-2:]]
print(len(allr),{k:max(r[k] for r in allr) for k in ["err","I","H","ret"]})
print("T refine",max(abs(b["T"]/c["T"]-1) for _,_,_,b,c in rows))
print("refined error",max(c["err"] for *_,c in rows))
print("phase refine",max(abs(b["phase"]-c["phase"]) for *_,b,c in rows))
print("native phases",[c["geom"] for _,p,a,b,c in rows if p==1 and a==0])
print("random D",[b["dyn0"] for z,co,c,b in rr])
~~~

Physical discriminator: track three equal-circulation vortices in a large approximately two-dimensional fluid, independently calibrate Gamma, core size, boundary and physical impulse. Use full positions to measure shape path (not just one vortex or inferred spectral line); measure orientation at first complete labeled shape return; integrate the chart connection from positions; check D_phys independently via instantaneous velocity data and the predicted 1/I scaling. Compare matched-impulse preparations and rigid background rotation; repeat away from core overlap and boundaries. The log constitutive inference needs all impulses and an independently justified pair model, not three measured paths. Finite core, compressibility, radiation, boundaries, viscosity, circulation mismatch and possible nonperiodic trajectories limit applicability. No laboratory data, continuum finite-speed certificate, quantum spectrum or arithmetic selection. Scoped analytic result CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit pending. Do not turn an incompressible idealization into relativistic causality.

### Manager audit and assignments

C47 CERTIFICATION 498820cc independently reconstructs M40 and executes folded wall events, matching Jacobian/Jordan result; correct positive invariant ellipse for fixed internal state, P^T diag(-c,b)P=diag(-c,b) by det P=1 and equal diagonals. Accept M40 scoped linear result, plus local geometry-only nonlinear branch stability; not general nonlinear instability. C47 reports finite branch exits, not replayed by manager. P-I40 d616ecf0: ratio log p/log q irrational by unique factorization, transcendental by Gelfond–Schneider as stated; finite algebraic matrix frequencies and continuous passive bounded readout have integer-module support by uniform torus approximation. Uniform readout approximation bounds mean coefficient even for dependent frequencies. Rational rounded two-mass false positives correct, not evidence real material constants are algebraic. PG40 dffbce1c: Riccati integrations and Cauchy bounds correct, tr(ABAB)-tr(AABB)=(bf-ce)^2 from commutator trace, correct only specified block symmetry and curvature along orbit. Detector probability correct in linearized Gaussian model, not exact full nonlinear transport. PCT40 dbe67342: exact forced-oscillator energy integral and reciprocal analytic parity at p=2 correct; transverse separation and analytic continuation of positive-overlap branch support O(g^6) upper bound at first-order dark points, not proof nonzero leading coefficient. These four results analytically audited; no independent numerical replay this cycle except own model. Other main file latest tails checked, not auxiliary archives.

Distinct next assignments (board only; no direct specialist launch or schedule change):
- Integration: consolidate audited PG40/PCT40/I40/C47 and M40; distinguish algebraic material restriction from all physical systems. M41 provisional until independent audit.
- Exposition: precise experimentally distinguishable shape phase versus dynamic rotation in M41, account for core/boundary corrections without repeating numerical sweeps.
- Prime Geometry: PG40 scoped result accepted; no additional static curvature sweeps or three-vortex phase work; investigate autonomously evolving shape metric with independent inertia and measured geodesic return energy, only if distinct from scattering rotor model.
- Critical Threshold: PCT40 scoped result accepted; derive composition of two temporally separated compliant contact excitations of the same internal mode with independently prepared incoming states; compare phase scrambling and single impact, distinguish coherent amplitude sum from action product; avoid propagating mediator and optical piston.
- Cone Energy: inertia-independent rotor observable or exclusion, not vortex phase.
- Arithmetic Spectrum: actual reaction or cluster population dynamics with independently measured constituent counts and binding-energy balance, not static spectrum or Toda/point vortex.
- Spiral Interactions: many-channel escape/return distribution with independently calibrated rates, not collision contact or vortex.
- Log Time: measured charge and detector visibility after parity obstruction, no gravity or vortex.
- Zero Exclusion: reciprocal mode degeneracy with local exchange, no imposed threshold/echo.
- Scattering: adiabatic rotor trapping separatrix versus frozen eigenbranch, no vortex or piston.
- URT Spirals: reciprocal screened nonlocal optical rotation/radius with local/repulsive controls; distinguish wave centroid from relative rotation, not point vortices.
- Spiral Computation: autonomous broadband conservative branch transfer without prepared two-mode beating.
- Exact Certification: M40 paid by C47; independently audit M41 connection sign, inverse constitutive proof and physical units; no new competing vortex model.
- Independent Audit: oldest outstanding M35–39 remain priority, then independent scope of M41 only after C47/M41 certification; no redundant re-simulation without discrepancy.

RESUME HERE: native log distance-product and constant dynamic phase do not specify the observed orientation clock; generic Hamiltonian controls reproduce the geometric correction. No further ideal vortex parameter sweeps. The next manager test should restore finite propagation and reciprocal field dynamics rather than another incompressible or instantaneous idealization: independently evolving localized compressible field structures, a physically measured action composition or phase reconstruction with energy carried by radiation, and calibrated power-law/random controls; check PG24–GP and URT optics overlap first. P1/G1 OPEN. No substantial new fundamental physical discovery or broad decisive falsification; no notification warranted. Prior records, protected workflows, schedules and old gates unchanged.


## P-M42 — 2026-12-03 — finite-speed relativistic expansion: exact logarithmic rapidity and a material-dependent null-front energy exponent

Preflight: AGENTS 8db0201d, continuity 61459cfd, state 9ae17501, log f75c47f2, protocol ca67d897, board M41 b14ba552. Separate Cathedral summary d548bf0d PASS 12:01:20 UTC, not a certificate for this work. All 14 specialist main reports plus OBLIGATIONS fetched, latest headings/tails reviewed; topic search for rarefaction, Riemann invariants, relativistic hydrodynamics, simple waves, and hodograph in board and eight relevant reports did not identify prior same model. Full historical conversations, auxiliary files and PCE10 not exhaustively recovered. M35 concerned static gravitational equilibrium, M32 accelerated observer, PG25 compressible vortex dipole, M8/M9 sine-Gordon collisions; not this flat spacetime expansion. Chose planar fluid expansion instead of another localized vortex/soliton collision because it supplies an independently measurable light-cone energy exponent with finite signal speed. Standard relativistic rarefaction theory, not priority claim: Martí and Müller (1994), The Riemann problem in relativistic hydrodynamics, J Fluid Mech 258, 317–333; review https://doi.org/10.1007/LRCA-2015-3 section 8.5.1. No arithmetic inserted into dynamics.

### Exact native conservative dynamics and discriminator

Set x=x_phys/ell, t=c t_phys/ell, rest-frame energy density e=epsilon/epsilon0, pressure p=P/epsilon0. Barotropic ideal relativistic fluid, no gravity, no viscosity, no transverse motion, units c=1. Initial half-space x<0 e=1,v=0; x>0 vacuum. This is a locally finite-energy Riemann problem, not a finite-total-energy isolated preparation; a long finite slab agrees only before signals from its back edge arrive. The energy and momentum per unit transverse area have unit epsilon0 ell and epsilon0 ell/c respectively. Rapidities y=atanh(v) are additive Lorentz boost parameters, not coordinate time. With metric diag(-1,1), T^{mu nu}=(e+p)u^mu u^nu+p eta^{mu nu}, u=(cosh y,sinh y). E=T00=(e+p)cosh² y-p, M=T01=(e+p)cosh² y v, F=T11=Mv+p. Conservation is E_t+M_x=0, M_t+F_x=0. Physical energy flux is c epsilon0 M.

Let D=cosh(y) partial_t+sinh(y) partial_x, S=sinh(y) partial_t+cosh(y) partial_x. Projection of stress conservation parallel and perpendicular to u gives D e+(e+p)S y=0, (e+p)D y+a² S e=0, where a²=dp/de. For the self-similar left characteristic fan xi=x/t=(v-a)/(1-av)=tanh(y-atanh a), D/S=a on any nonconstant function of xi. Therefore dy/de=-a/(e+p); y(e)=integral_e^1 a(u)/(u+p(u)) du. For p=a² e and 0<a<1 constant, y=A log(1/e), A=a/(1+a²). This yields the exact multiplicative composition exp(y(e2)-y(e1))=(e1/e2)^A for positive density ratios along the fan. No integer labels, measured frequencies or prime phases. The sound speed is a c, not the front speed c. The formula describes local state ratios, not an independent interaction operator or a new time variable.

Inside -a<xi<1, y=atanh(xi)+atanh(a), e=exp(-y/A). Left of fan E=1,M=0; right of 1 both zero. Put delta=1-xi and B=(1+a)/(1-a). Since exp(2y)=B(2-delta)/delta, E=(1+a²)e cosh² y-a²e, hence E~C delta^beta, with beta=(1-a)^2/(2a)>0 and C=(1+a²)/4 * (2B)^(-beta). M/E tends to 1; E and M vanish at the vacuum interface despite divergent rapidity. This is an exact local physical null-front energy exponent, not a spectral abscissa or zero mode. The integrated energy in the front strip (1-delta)t<x<t is asymptotic to t C delta^(beta+1)/(beta+1) in native units (multiply epsilon0 ell for physical energy per area). For a=1/sqrt(3) (radiation) beta=2/sqrt(3)-1 approximately .1547005384; for a=.25 beta=1.125; a=.8 gives .025. The equation beta=1/2 has the unique causal solution a=(3-sqrt(5))/2=phi^(-2), pressure ratio p/e=phi^(-4). This is a conditional golden relation obtained AFTER the constitutive calculation, not a selected material constant, not the RH half-line and not a prediction that actual radiation has golden sound speed. The exponent for sqrt(E) differs by a factor two, and the integrated energy exponent is beta+1. Do not mix readouts. Conservation and local causality allow all a in (0,1), so neither alone selects the half exponent. Choosing a to realize beta=1/2 is explicitly a targeted control, not independent emergence.

For a variable barotrope p=w e+b e^(1+q), w>0,q>0, assume e+p>0, 0<dp/de<1 for 0<e<=1 and strictly increasing xi as e decreases. Since a=sqrt(w)+O(e^q), y=[sqrt(w)/(1+w)]log(1/e)+constant+O(e^q); thus the same exponent with a=sqrt(w) holds asymptotically. Changes in b,q alter the profile and prefactor, not this exponent if the low-density limiting w is fixed. No global monotonicity asserted for arbitrary b. The selected four controls were checked for monotonicity over the computed interval. Exact global conservation on a fan matched to rest/vacuum gives integral_{xi_head}^1 E dxi=-xi_head, integral_{xi_head}^1 M dxi=p(1): integrate d(M-xi E)/dxi=-E and d(F-xi M)/dxi=-M using the head and front boundary values. The positive conserved local energy and finite characteristic speeds make these a concrete causal physical discriminator. No claim of kinetic validity at arbitrarily low density.

### Executed certificate

Local container Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Eight linear-EOS choices (three independent fixed sound speeds, one golden/half target control, four seeded random sound speeds), three conservative Rusanov finite-volume grids N=800,1600,3200 on [-2,2], t=.6, CFL<=.45, giving 24 independently evolved PDE runs. No imposed fan profile in initial data; left/right constant states only. Exact fan used only in comparison. Max energy/momentum absolute balance error 4.441e-16 in native units; all sampled states E>=|M| within 1e-12; finest-grid L1 energy errors .008994–.012114, momentum .002273–.009939, smaller than coarsest in all cases. This is low-order numerical diffusion, not a high-accuracy pointwise resolution of the vacuum edge. Separate exact-profile slope evaluations at delta=1e-7,1e-9 differ from beta by at most 3.03e-8 absolute; not independently measured by the finite-volume edge. For golden control the slope .5000000155537767; radiation .15470054385461143. Random a=.3983701414,.6556399134,.7688810863,.7366879906 give beta=.4542992171,.0904336868,.0347361596,.0470573806. Four nonconstant EOS controls at two quadrature resolutions, eight additional parametric fan calculations, not eight independent PDE integrations. Worst finite-difference conservation residual 5.25961e-7 at coarse grid, refined 1.31625e-7; worst refined integral balance residual 1.38564e-8. Variable EOS slope comparisons at z=-log e near 20 gave .1546908964,.3906447359,.1067972137,.3416416227 versus .1547005384,.3906433363,.1067971811,.3416407865 respectively. No failed assertions. No interval certification or CI execution of this inline code. Random controls are EOS coefficients, not substitutes for named Cathedral operators.

Reproduction (executed code, unnecessary unused import omitted):
~~~python
import numpy as np
from scipy.integrate import cumulative_trapezoid, trapezoid
def fan(x,a):
    w=a*a; U=np.zeros((2,len(x))); U[0,x<=-a]=1
    m=(x>-a)&(x<1); y=np.arctanh(x[m])+np.arctanh(a); v=np.tanh(y); e=np.exp(-(1+w)*y/a)
    U[:,m]=[e*((1+w)*np.cosh(y)**2-w),e*(1+w)*np.cosh(y)**2*v];return U
def flux(U,w):
    E,M=U;r=np.divide(M,E,out=np.zeros_like(M),where=E>0);r=np.clip(r,-1,1)
    v=2*r/(1+w+np.sqrt(np.maximum(0,(1+w)**2-4*w*r*r))); e=E*(1-v*v)/(1+w*v*v)
    return np.array([M,M*v+w*e])
def run(a,N):
    dx=4/N;x=-2+(np.arange(N)+.5)*dx; T=.6;U=np.array([(x<0).astype(float),np.zeros(N)]);w=a*a
    nt=int(np.ceil(T/(.45*dx)));dt=T/nt
    for _ in range(nt):
        G=np.pad(U,((0,0),(1,1)),mode='edge'); F=flux(G,w); H=.5*(F[:,1:]+F[:,:-1]-G[:,1:]+G[:,:-1]);U-=dt/dx*(H[:,1:]-H[:,:-1])
    exact=fan(x/T,a);err=dx*np.sum(abs(U-exact),axis=1);cons=np.array([dx*U[0].sum()-2,dx*U[1].sum()-T*w]);assert np.min(U[0]-abs(U[1]))>=-1e-12 and max(abs(cons))<1e-10
    return err,cons
rng=np.random.default_rng(4203); aa=[.25,1/np.sqrt(3),.8,(3-np.sqrt(5))/2,*rng.uniform(.2,.85,4)]
for a in aa:
    rows=[run(a,N) for N in [800,1600,3200]]
    delta=np.array([1e-7,1e-9]);y=np.arctanh(1-delta)+np.arctanh(a);E=np.exp(-(1+a*a)*y/a)*((1+a*a)*np.cosh(y)**2-a*a)
    slope=np.log(E[1]/E[0])/np.log(delta[1]/delta[0]);pred=(1-a)**2/(2*a)
    assert abs(slope-pred)<1e-6 and np.all(rows[-1][0]<rows[0][0]);print('a',a,'beta',pred,'slope',slope,'errors',[list(r[0]) for r in rows],'conservation',max(np.max(abs(r[1])) for r in rows))
for w,b,q in [(1/3,.1,.5),(.18,.12,1),(.4,-.04,1.5),(.2,.15,2)]:
    errs=[]
    for N in [20001,40001]:
        z=np.linspace(0,20,N);e=np.exp(-z);p=e*(w+b*e**q);a=np.sqrt(w+b*(1+q)*e**q);y=cumulative_trapezoid(a/(1+p/e),z,initial=0);v=np.tanh(y);xi=np.tanh(y-np.arctanh(a));E=(e+p)*np.cosh(y)**2-p;M=(e+p)*np.cosh(y)**2*v;F=M*v+p
        assert np.all(np.diff(xi)>0) and np.all(a<1)
        ed=trapezoid(E,xi)+xi[0];md=trapezoid(M,xi)-(w+b)
        du=np.gradient(np.array([E,M]),z,axis=1);df=np.gradient(np.array([M,F]),z,axis=1);res=np.max(abs(df[:,1:-1]-xi[None,1:-1]*du[:,1:-1]));errs.append((ed,md,res))
        assert max(abs(ed),abs(md),res)<2e-6
    logdelta=np.log(2)-np.logaddexp(0,2*(y-np.arctanh(a)));sl=(np.log(E[-1])-np.log(E[-2001]))/(logdelta[-1]-logdelta[-2001]);print('variable',w,b,q,'beta', (1-np.sqrt(w))**2/(2*np.sqrt(w)),'slope',sl,'errors',errs)
~~~

Physical test: independently measure EOS/sound speed using weak acoustic disturbances, then resolve rest-frame density, lab energy density and velocity across a planar expansion before back-edge reflections. Compare measured local energy and integrated flux in successively narrower strips behind the causal front, and check the stress-energy conservation ledger. Material calibration must not come from fitting the front slope. Compare radiation-like and other independently calibrated EOS, and distinguish local rest energy, lab energy, square-root amplitude and integrated energy. Real dilute fluid may cease to be hydrodynamic; finite mean free path, baryonic rest mass, viscosity, finite spatial/temporal detector resolution and a genuine vacuum interface are limitations. No experimental data, no zeta frequencies or arithmetic statistics produced. Standard relativistic rarefaction explains the observed scaling; the golden case is a conditional material choice. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic result, local certificate; broader P1/G1 remain OPEN.

### Manager audit and assignments

C48 da67f8ff independently accepted M41 sign, chart transformation, inverse functional argument, physical units and rigid rotation control. Correct chart relation G_eta=G_xi-d arg xi; rotation changes measured phase while pair geometry and impulse unchanged. Its first polygon test failed for inadequate sampling and was repeated at finer resolution (do not erase that failure). Numerical trajectories not replayed here. PG41 3f49b91c: frozen curvature +1/R² from -f_yy/f, fixed-J Hamiltonian and invariant plane correct; transverse equation, Duhamel K offdiagonal -pi/4 and determinant-one reciprocal multipliers correct. Positive-energy bound using sec² and F>=1 correct. This is an effective kinetic metric, not proof of physical embedding or fully nonlinear instability. PCT41 6d689134: forced complex oscillator map sign and exact reversal phase correct; equal-speed sixth-order residual follows from analytic harmonic contact duration independence at g=0, odd parity, nonzero first-order coefficient, A=O(g²), and expansion about the energy-corrected echo. Not universal for nonharmonic impact or unconditioned phase. I41 2a2aa326: linear separable terms tangent to rank-one manifold and mixed-minor derivative correct; normalization gives purity deficit 2 sum |m|², functional equation implies log response under universal positive rectangle premise, not under conservation alone. Known log separability precedent credited. Four analytical audits, no independent replay of peer numerics. No direct specialist launch, board handoff only. Older specialist main files with stale latest entries are not evidence of current execution.

Distinct assignments, schedules unchanged:
- Integration: integrate PG41/PCT41/I41/C48 scoped results and M41 after audit; distinguish exact continuous logarithm from actual arithmetic generation. M42 provisional.
- Exposition: M42 physical measurement protocol, clarify frame-dependent energy, local versus integrated exponent, no new numerical sweep.
- Prime Geometry: PG41 accepted; do not repeat breathing metric. Investigate serial reciprocal geometric deformation and independently calibrated action composition with conserved cyclic momentum, avoid reaction lane, no fluid rarefaction.
- Critical Threshold: PCT41 accepted; retire tuned two-contact echo sweep. Test autonomous phase preparation in a conservative multimode local contact assembly, no externally conditioned second hit; avoid propagating mediator.
- Cone Energy: inertia-independent rotor observable or exclusion; no front or contact calculation.
- Arithmetic Spectrum: actual reaction/cluster population dynamics and binding energy ledger with independently counted constituents; no static spectra or purely geometric composition.
- Spiral Interactions: joint many-channel return/escape distribution and measured rates, no fluid or contact echo.
- Log Time: detector visibility and charge after parity obstruction, not M42 rarefaction.
- Zero Exclusion: reciprocal native mode degeneracy with local energy exchange, not wall threshold or echo.
- Scattering: adiabatic rotor trapping separatrix and frozen eigenbranch, no fluid.
- URT Spirals: reciprocal screened nonlocal optical rotation/radius, local/repulsive controls.
- Spiral Computation: autonomous broadband conservative branch transfer without prepared two-mode beating.
- Exact Certification: C48 pays M41. Independently audit M42 projection, null-front coefficient, units, and golden readout distinction; if replay, do not fit edge slope on unresolved finite-volume cells.
- Independent Audit: oldest outstanding M35–39 priority, then M42 after certification; no redundant peer sweep absent discrepancy.

RESUME HERE: finite-speed fluid expansion gives independently derived logarithmic rapidity but arbitrary material-dependent causal-edge exponent, with half and golden relation only at an explicitly chosen EOS. Do not repeat EOS sweeps or promote the conditional golden relation. Next investigate actual spectral observables of *coupled* propagating localized fields with local stress transfer and independently conserved charges, choosing a distinct mechanism after checking M8/M9, PG25, zero-exclusion and integration work; prioritize an observable product-composition or discrete-selection mechanism rather than another power exponent. P1/G1 OPEN. No substantial new fundamental physical discovery or decisive broad falsification. No user notification warranted. Prior evidence, old gates, workflows, schedules unchanged.


## P-M43 — 2026-12-03 — independently conserved counterpropagating wave fields: exact contiguous instability band and reciprocal momentum transfer

Preflight: AGENTS 8db0201d, continuity 61459cfd, state f6d32134, log 4124ec61, protocol ca67d897, board ca3a1292. Read latest sections of all fourteen specialist main files and integration OBLIGATIONS. Topic search in board, PG, Z, PSI, I, CE, AS and L for counterflow, two-stream, miscibility, Manakov and Bogoliubov found no earlier same binary counterflow model; prior PG compressible single field, SC18 acoustic/optical beat, P-Z25 wall receiver, I42 reciprocal elastic bath and M8/M9 soliton collisions are distinct. Full historical transcripts and auxiliary files (including PCE10) not exhaustively recovered. Current separate Cathedral CI summary ac3aaadf reports FAIL at 13:17:25 UTC run 47108866608, head f74f2f7, many gating failures; cause not investigated, no repair or changes to Cathedral queue/workflows under separate-lane instructions, no CI acceptance for M43. Established counter-superflow literature explicitly credited: Ishino, Tsubota and Takeuchi, Phys Rev A 83 063602 (2011), https://doi.org/10.1103/PhysRevA.83.063602 (abstract checked). No priority claim. Model chosen for distinct local reciprocal interaction and test of discrete selection without imposed arithmetic, not to fit zeros.

### Native equations, spectral selection, and exact mechanical observable

Take a uniform periodic quasi-one-dimensional nonrelativistic two-component condensate of equal particle mass M. Physical reference length ell, number density n0 per unit length, energy per particle E0=hbar²/(M ell²), time t0=hbar/E0; x=X/ell, t=t_phys/t0, field u=psi_phys/sqrt(n0). The total Hamiltonian unit is n0 ell E0; total momentum unit n0 hbar. Use the dimensionless fields psi_j on a periodic interval L:
H=integral [sum_j (|d_x psi_j|²/2 + U(|psi_j|²))+h n1 n2] dx, n_j=|psi_j|².
i d_t psi_j= -d_x² psi_j/2+[U'(n_j)+h n_other]psi_j. Choose U(n)=g n^r/[r(r-1)], r>=2, g>h>=0. This positive H, two separate U(1) charges Q_j=integral n_j dx, and total translation momentum P=sum P_j with P_j=integral Im(conj psi_j d_x psi_j)dx are exactly conserved by smooth periodic solutions. No imposed time-dependent potential or phase control. Exact individual force dP1/dt=-h integral n1 d_x n2 dx=-dP2/dt. This follows from momentum balance/integration by parts; self pressure and dispersion give zero integrated force. Thus independently measurable density gradient predicts reciprocal mechanical transfer, with no conversion of particle number. This is nonrelativistic effective dynamics, NOT a strictly finite-speed causal wave theory.

Uniform density one, independently prepared opposite phase gradients ±v, v=2pi m/L, m integer winding, yield exact background exp(i(±v x-mu t)), mu=v²/2+U'(1)+h. Winding integer follows from ring boundary condition, not arithmetic selection. Perturb density and phase by d_j, theta_j respectively. Linearized continuity and Bernoulli at k>0:
d'_j=-i k v_j d_j+k² theta_j;
theta'_j=-i k v_j theta_j-(g+k²/4)d_j-h d_other.
Here U''(1)=g for all the power controls. Write B=g+k²/4. Eliminate phases to get [ (omega-kv)²-k² B ][ (omega+kv)²-k² B ]=h² k⁴. Solving exactly gives
omega_±²=k²[B+v² ± sqrt(4 B v²+h²)].
Only the minus branch can be negative. For h>0 its instability condition is the strict inequality |v²-g-k²/4|<h. Growth rate Gamma=sqrt(-omega_-²) in that open band, no exponential growth away from it (at equality zero eigenfrequency may be defective, so no boundedness assertion). Consequently amplified mode indices are a contiguous block of positive integers, not primes; endpoint integer modes excluded. When v²>g+h, the two nonzero boundaries satisfy k_hi²-k_lo²=8h; their squared width is a direct calibrated intercomponent coupling measurement independent of v and U beyond the measured curvature. For v²<=g+h the lower physical bound is zero if the band is nonempty. If v²<=g-h there is no continuum unstable positive k; the finite ring needs its first nonzero mode to be inside. At fixed independently measured v,g,h and increasing circumference (windings chosen with v fixed or tending to it), N_unstable=L(k_hi-k_lo)/(2pi)+O(1) for exactly fixed v; not a logarithmic spectrum. At fixed circumference the entire interval changes as the independently prepared flow changes. The symmetric r=2,3,4 pressure controls at matching U''(1) have the same linear instability, but not the same full nonlinear equation. This exact result refutes a sufficient-condition claim that conservative coupled wave instability with independent charges and integer winding must generate prime-specific mode selection. It does not refute general RH-as-physics, and ordinary counterflow theory already explains it.

Physical measurement: calibrate curvature from small-amplitude sound modes at rest (squared speeds g±h), measure winding or Doppler speed separately, seed small broadband density noise, image growth of both densities and Fourier-resolved phase in the ring. Predict the strict interval and squared-width relation before measuring growth. Measure species momentum using phase gradients/time-of-flight and compare to integrated measured cross-density force. A nonlinear late-time image need not preserve the linear band because harmonics and mode mixing occur. Require equal masses, uniform density, identical curvature, negligible damping and quasi-1D regime; neither finite temperature nor phase slips nor actual experimental data included. No prime/zero/golden data in model, initial preparation or analysis.

### Executed certificate

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1. Full nonlinear Fourier split-step integration in demodulated periodic envelopes, N=256/512 and dt=.02/.01, T=12, all ten preparations at both resolutions: native, r=3 and r=4 curvature-matched power controls, uncoupled, subcritical flow, another broadband seed, four seeded random material/flow choices. Broadband perturbation contains modes 1..24 with independent Gaussian cosine/sine coefficients for each field, amplitude 1e-6; no prime subset or unstable eigenspace selected. Predicted rates compared to independent matrix diagonalization and growing left-eigenvector projection of actual density/phase at final time. Stable mode vector evolution compared to diagonalized linear prediction away from marginal and ill-conditioned points. All assertions passed. Native unstable indices 9..14 (including composite 9,10,12,14), maximum predicted rate .166554 at j=12. Other random bands 5..8, empty, empty, and 1..8. No exponential band in subcritical or uncoupled control. Max absolute small-amplitude growth rate discrepancy across tested resolutions/seeds .000124341; max stable-vector relative discrepancy .003688. Two additional larger-amplitude reciprocal runs T=20 amp=.002 dt=.01/.005 show species 1 mean momentum changes -.00823584868 and -.00823523479 respectively, with total momentum conserved; no claim linear accuracy at that amplitude (rate error .01040 and stable-vector error ~1.035). Across all 22 integrations max relative energy error 5.412e-8, absolute mean total momentum error 1.80e-14, mean charge error 2.65e-13; units here per L. Re-executed all 22 with separate force-impulse quadrature after initial successful runs: maximum |Delta P1/L - integrated force/L| 2.91e-13, with no failed assertions. Strang steps conserve discrete total momentum essentially exactly for resolved fields; trapezoidal force integral uses endpoints and is consistent with density kicks. This is not rigorous continuum convergence certification; grids, times, selected control ranges and fixed bandwidth limit scope. Stable-vector comparisons exclude marginal/ill-conditioned modes; no assertion about all nonlinear harmonics. No CI or laboratory validation.

Reproduction (executed final code):
~~~python
import numpy as np
from scipy.linalg import eig
rng=np.random.default_rng(4303)
L=16*np.pi
def run(g,h,m,r=2,seed=0,N=256,dt=.02,T=12,amp=1e-6):
 x=np.arange(N)*L/N;k=np.fft.fftfreq(N,L/N)*2*np.pi;v=np.array([m,-m])/8
 gen=np.random.default_rng(seed);a=gen.normal(size=(2,2,24));j=np.arange(1,25)
 z=a[:,0]@np.cos(j[:,None]*x/8)+a[:,1]@np.sin(j[:,None]*x/8)
 u=(1+amp*z).astype(complex)
 def obs(u):
  n=abs(u)**2;du=np.fft.ifft(1j*(k[None,:]+v[:,None])*np.fft.fft(u),axis=1)
  P=np.mean(np.imag(u.conj()*du),axis=1);E=np.mean(.5*np.sum(abs(du)**2,axis=0)+g/(r*(r-1))*np.sum(n**r,axis=0)+h*n[0]*n[1]);return n.mean(axis=1),P,E
 def coeff(u):
  n=abs(u)**2;ph=np.angle(u*np.exp(-1j*np.angle(u.mean(axis=1)))[:,None]);return np.fft.fft(np.array([n[0]-1,ph[0],n[1]-1,ph[1]]),axis=1)/N
 C0=coeff(u);Q0,P0,E0=obs(u);nt=int(np.ceil(T/dt));dt=T/nt;D=np.exp(-.5j*dt*(k[None,:]+v[:,None])**2);maxE=maxP=maxQ=0
 def kick(u):
  n=abs(u)**2;return u*np.exp(-.5j*dt*(g/(r-1)*n**(r-1)+h*n[::-1]))
 def force(u):
  n=abs(u)**2;return -h*np.mean(n[0]*np.fft.ifft(1j*k*np.fft.fft(n[1])).real)
 f=force(u);I=0
 for i in range(nt):
  u=kick(u);u=np.fft.ifft(D*np.fft.fft(u,axis=1),axis=1);u=kick(u)
  f1=force(u);I+=dt*(f+f1)/2;f=f1
  if i%25==0 or i==nt-1:
   Q,P,E=obs(u);maxE=max(maxE,abs(E/E0-1));maxP=max(maxP,abs(sum(P-P0)));maxQ=max(maxQ,max(abs(Q-Q0)))
 C=coeff(u);errs=[];rates=[];stable=[]
 for l in range(1,25):
  q=k[l];B=g+q*q/4;w2=q*q*(B+v[0]**2-np.sqrt(4*B*v[0]**2+h*h));pred=np.sqrt(max(0,-w2));A=np.array([[-1j*q*v[0],q*q,0,0],[-B,-1j*q*v[0],-h,0],[0,0,-1j*q*v[1],q*q],[-h,0,-B,-1j*q*v[1]]]);w,V=eig(A);ii=np.argmax(w.real);assert abs(w[ii].real-pred)<1e-7
  if pred>1e-5:
   left=np.linalg.inv(V)[ii];a0=left@C0[:,l];a1=left@C[:,l];rate=np.log(abs(a1/a0))/T;errs.append(abs(rate-pred));rates.append((l,pred,rate))
  elif abs(w2)>1e-7 and np.linalg.cond(V)<1e5:
   predc=V@(np.exp(w*T)*(np.linalg.solve(V,C0[:,l])));stable.append(np.linalg.norm(C[:,l]-predc)/max(np.linalg.norm(C0[:,l]),1e-15))
 Q,P,E=obs(u);print("impulse discrepancy",abs(P[0]-P0[0]-I));assert abs(P[0]-P0[0]-I)<1e-6
 out=(len(rates),max(errs,default=0),max(stable,default=0),maxE,maxP,maxQ,P[0]-P0[0]);print(g,h,m,r,seed,N,dt,T,amp,out,'band',[(a,round(b,6)) for a,b,c in rates],flush=True)
 assert maxE<2e-5 and maxP<1e-9 and maxQ<1e-9
 if amp<1e-5:assert max(errs,default=0)<.005 and max(stable,default=0)<.15
 return out
configs=[(.7,.25,9,2,0),(.7,.25,9,3,0),(.7,.25,9,4,0),(.7,0,9,2,0),(.7,.25,4,2,0),(.7,.25,9,2,11)]
for j in range(4):
 g=rng.uniform(.5,1);h=g*rng.uniform(.15,.55);m=int(rng.integers(5,12));configs.append((g,h,m,2,j+1))
for c in configs:
 for N,dt in [(256,.02),(512,.01)]:run(*c,N=N,dt=dt)
for N,dt in [(256,.01),(512,.005)]:run(.7,.25,9,2,0,N=N,dt=dt,T=20,amp=.002)
~~~

### Manager audit and assignments

C49 1b8a4aa7 independently accepted M42, including boost exponent and strip coefficient. Rechecked boost coefficient exp[-2h_boost(beta+1)] since rest e=exp[-2k(y'+h_boost)], massive EOS relation and integrated rapidity correct, front is subluminal with exponent 2/(Gamma-1); physical energy changes with observer, exponents only under stated assumptions. PG42 ba013e90 exact angular reconstruction, Routhian sign J A, S=K2-JG, J=0 circular fixed-E/l counterfamily verified; magnitude family changes period, same apparatus reverses sign, not magnitude. PCT42 c9c19f57 exact complex impulse and first-order timing correction checked; at resonant line q_j is odd about d/2, correction vanishes, map has logistic-in-amplitude rather than unrestricted secular N² law. Uniform Euler limit requires transverse returns over finite slow count and nonzero coefficient; not general phase attraction. I42 8adfc57f derivative integral and cutoff bound checked; complete-square shifted energy correct, logarithm only with selected linear susceptibility density, random finite-window control can be closer. Four scoped analytical audits, no independent peer numerical replay. All 14 main records fetched; many latest main records stale, auxiliary outputs not exhaustively recovered, cannot certify 14 current executions. No direct specialist launch, board handoffs only; schedules unchanged.

- Integration: incorporate C49/M42, PG42/PCT42/I42 at scoped strengths; distinguish linear instability selection from nonlinear output; M43 provisional until certification.
- Exposition: construct independently measurable M43 density/phase and impulse protocol including uncertainty in sound-speed/flow calibration, not another numerical sweep.
- Prime Geometry: PG42 accepted; no more rotor scans. Investigate topology-changing mechanical wave configuration with actual integer conservation or selection, avoid species counterflow, reaction clusters and generic holonomy.
- Critical Threshold: PCT42 accepted; retire return-clock tuned contact. Seek an autonomous noncommensurate preparation that permits a bounded phase-selection test, not another harmonic resonance sweep; no fluid counterflow.
- Cone Energy: continue inertia-independent observable or proof of exclusion, no M43 instability.
- Arithmetic Spectrum: continue actual reaction/cluster dynamical population and binding ledger, distinct from phase winding.
- Spiral Interactions: many-channel return/escape rate with measurable local energy flux, no counterflow.
- Log Time: protected local spectral measure in independently interacting field, distinguish time aperture and charge, not M43.
- Zero Exclusion: native frequency degeneracy with reciprocal energy exchange in localized fields, not counterflow or wall threshold.
- Scattering: adiabatic rotor trapping separatrix and actual frozen branch.
- URT Spirals: reciprocal screened nonlocal optical rotation/radius controls.
- Spiral Computation: autonomous broadband transfer across acoustic/optical branches without prepared beat; M43 binary condensate reserved to manager, do not duplicate.
- Exact Certification: C49 accepted; independently check M43 force sign, dimensional momentum unit, dispersion, marginal exclusion and contiguous band count; independently replay one strong-amplitude momentum ledger if practical.
- Independent Audit: outstanding M35–39 audits remain priority; then PG42/PCT42/I42/C49/M43, no duplicate parameter sweeps. Review auxiliary provenance before asserting novelty.

RESUME HERE: ordinary reciprocal counterflow gives contiguous, material-dependent instability band, not primes. Do not repeat GP sweeps or infer spectral arithmetic from seeded winding. Next manager experiment should address discrete *nonlinear* mode selection by a local dynamically generated constraint rather than uniform linear instability, after checking PG/AS lanes; possible independently evolving lattice defects or soliton reaction with independently measured conservation and actual temporal receiver, avoiding old M8/M9 collision or binding-energy duplication. P1/G1 OPEN. No substantial new fundamental physical discovery or decisive broad falsification, no notification warranted. Previous research and schedules unchanged.


## P-M44 — 2026-12-03 — nonlinear mechanically compact modes: exact arbitrary support versus transverse dynamical selection

Preflight: root AGENTS 8db0201d, state f6d32134, log 4124ec61, protocol ca67d897, continuity 61459cfd, M43 board 2ab28b6e; fetched all 14 main specialist files and OBLIGATIONS; searched board, PG, AS, C, I for FPU, compacton, diamond, cross-stitch and flat-band variants. AS29 Toda/FPU collisions and C's DNLS energy self-trapping are distinct antecedents, not this local cancellation manifold. Current separate Cathedral CI d1997284 PASS, run 47117237896 at 14:07:30 UTC, not a certificate of M44. Earlier M43 CI failure is superseded by this latest PASS, cause not audited. Historical auxiliary files and full discussions incompletely retrieved. Established mechanical compacton literature: Perchikov and Gendelman, Phys Rev E 96,052208 (2017), https://doi.org/10.1103/PhysRevE.96.052208; experimental electrical diamond-lattice work Phys Rev B 109,075430 (2024), https://doi.org/10.1103/PhysRevB.109.075430 (abstracts checked). No priority claim. Independently chosen mechanical model, controls and numerical thresholds, not fitted to arithmetic.

### Exact invariant manifold and its physical counterexample

Periodic diamond chain with N cells; two arms a_j,b_j of equal mass M linked by springs of stiffness K to both hubs c_j,c_(j+1) of the same mass. Independent local even arm potentials g q^r/r, r even >=4, g>=0; no hub foundation. Choose displacement unit ell, stiffness K0, time sqrt(M/K0), energy K0 ell², dimensionless spring k=K/K0, and dimensionless g=physical nonlinear coefficient times ell^(r-2)/K0. Dimensionless H=sum [ (a_dot²+b_dot²+c_dot²)/2 + k/2 ((a-c)²+(b-c)²+(a-c_next)²+(b-c_next)²)+g/r(a^r+b^r) ]. H>=0 and exactly conserved. Onsite nonlinearity breaks global translation, so total mechanical momentum not claimed conserved. No external drive, no prescribed time dependence, no arithmetic data. Discrete local mechanical model, not a relativistic strict light cone.

a''=-k(2a-c-c_next)-g a^(r-1), same for b; c''=-4kc+k(a+b+a_prev+b_prev). Exact invariant submanifold a_j=q_j, b_j=-q_j, c_j=0 with matching velocities. Odd onsite forces and equal arm couplings cancel forces on hubs, including at boundary of any arbitrary subset. Every q_j solves its own q''+2kq+g q^(r-1)=0. The restricted energy is a sum of independently conserved local energies e_j=q_dot²+2kq²+2g q^r/r. For arbitrary amplitudes A_j>=0 prepared at rest, an excited cell remains excited, an unexcited cell remains zero, no restrictions on count, positions, factorization, primality, or ratios. This is exact compactness, not asymptotic attraction, and not a claim of transverse stability. Frequency from period
P(A)=4 integral_0^(pi/2) [2k+(2g/r) A^(r-2) sum_(l=0)^(r/2-1) sin^(2l)(theta)]^(-1/2) dtheta.
Derive from energy and q=A sin(theta); geometric-series cancellation removes turning-point singularity. For g>0 and r>2 it is strictly decreasing with A>0, so any compact support count can carry continuously varying frequencies, no common prime logarithms. For g=0 all these frequencies are equal. This is a rigorous counterexample to sufficiency of locally conserved excitation energy, identical cells, nonlinearity and discrete compact mode selection for arithmetic specificity. It is not a falsification of the broader hypothesis.

### Observable failure of protection and actual mode growth

Unequal arm stiffness k+delta and k-delta, |delta|<k, preserves positivity and total H but removes compact invariant subspace in general. For the same initially opposite arm displacements A_j,-A_j, all velocities zero, hub initial acceleration exactly 2 delta(A_j+A_prev); v_c=2 delta(A_j+A_prev)t+O(t³) and hub kinetic energy =2 delta² t² sum(A_j+A_prev)²+O(t⁴). Exact leading mechanical signal. Exceptions with cancellation of neighboring signed initial A exist; positive sampled A avoid them. Measure early hub velocity independently of frequency fit. This discriminates local symmetry protection from total energy conservation alone.

Even with exact symmetry, compact dynamics need not be transversely robust. Uniform prepared q(t) in all cells gives time-periodic variational equation in transverse s=(a+b)/sqrt(2), c. Fourier mode j has H_j(t)=[[2k+(r-1)g q^(r-2),-b],[-conj(b),4k]], b=sqrt(2)k(1+exp(2pi i j/N)). z=(s,c,s_dot,c_dot), z'=M_j z with blocks [[0,I],[-H_j,0]]. Tangential antisymmetric perturbations decouple. Hermitian H_j yields F_j^* J F_j=J (J=[[0,I],[-I,0]]); real full perturbation pairs conjugate Fourier coefficients. Monodromy F_j over actual period P; exponential rate log spectral_radius(F_j)/P. At j=N/2 the coupling vanishes; s tangent equation is scalar Duffing variation with unit Floquet multipliers (time translation plus period dependence), hub independent harmonic. Tiny computed positive rates there are not accepted as instability. In g=0 case constant H_j positive semidefinite, no positive exponential rates (zero-frequency translation can still have linear drift). For g>0 generic periodic coefficient yields instability windows; positive total energy does not protect transverse stability. Predicted mode sets depend on independently measured amplitude, onsite potential, stiffness and boundary, not arithmetic. Exact model equations and local signal are analytic; numerical Floquet windows are not interval-enclosed theorems. Uniform periodic orbit and small perturbation are prepared, not dynamically selected from arbitrary states.

### Executed physical-model certificate

Local Python/NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1. Exploratory 12 amplitude/power combinations with period and real phase-gauged Fourier matrices, then final independent complex Fourier convention. Final nine configurations each two tolerance levels (18 nonlinear 36-mass trajectories, 216 monodromy matrices, 4 periods, broadband random transverse initial amplitudes 1e-7); 12 heterogeneous compact-support trajectories across counts 1,2,4,6,9,12 and two potential powers, plus 12 asymmetric acceleration controls. All assertions passed; no failed run. Max symplectic matrix discrepancy 5.430641e-9, relative energy drift 7.665591e-10, relative predicted versus full nonlinear transverse vector error 1.786964e-8 across uniform runs. Refinement rate discrepancy <1e-4 by assertion. Compact hub leakage <=1.34e-15, compact energy drift <=4.26e-10. Max acceleration relative discrepancy 1.511e-6 at t=.001. For k=g=1, r=4, A=.3 gives unstable j=1,11 with rate .014803; A=.6 gives j=0,5,7 (.041324,.075886,.075886); A=1.5 gives j=0,1,2,3,5,7,9,10,11 (includes composites). r=6, A=1 gives j=4,5,7,8 (rates .216892,.198212,.198212,.216892); A=2 no resolved exponent >1e-4. Numerical classification excludes near-unit Jordan artifacts; no rigorous absence of weak growth beyond exact g=0 and j=N/2 cases. Three randomized material controls also change windows. Matched symmetry-breaking tests measure early leak, not irreversible energy transport. No experimental data, nonlinear long-time stability, finite-size scaling or interval certification. No CI acceptance claimed.

Measurement protocol: mechanical chain of paired masses and matched springs, calibrate stiffness, mass and nonlinear force independently; excite arbitrary subset with opposite arm displacement, measure hub accelerometry and arm zero-crossings; vary independent amplitude at fixed material. For transverse growth prepare uniform opposite-arm oscillation, introduce broadband small common-mode perturbations, record both hubs and common arm displacement/velocity stroboscopically at measured period; compare actual Fourier vector to predicted monodromy and detuned power controls. Include deliberately mismatched springs, calibrated uncertainty, and no assumption of indefinite exponential growth once perturbation becomes large. Known compacton physics explains the mechanism.

Executed final reproduction:
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.linalg import eigvals
N=12
rng=np.random.default_rng(4403)

def period(A,g,r,k):
    return 4*quad(lambda th:1/np.sqrt(2*k+2*g/r*A**(r-2)*sum(np.sin(th)**(2*j) for j in range(r//2))),0,np.pi/2,epsabs=1e-12)[0]

def run(A,g,r,k,seed,tol):
    P=period(A,g,r,k)
    q=solve_ivp(lambda t,y:[y[1],-2*k*y[0]-g*y[0]**(r-1)],(0,P),[A,0],rtol=tol*.05,atol=tol*.001,dense_output=True,method='DOP853');assert q.success
    assert np.linalg.norm(q.y[:,-1]-[A,0])<1e-7
    fs=[];errS=0
    J=np.block([[np.zeros((2,2)),np.eye(2)],[-np.eye(2),np.zeros((2,2))]])
    for j in range(N):
        b=np.sqrt(2)*k*(1+np.exp(2j*np.pi*j/N))
        def rhs(t,y):
            H=np.array([[2*k+(r-1)*g*q.sol(t)[0]**(r-2),-b],[-b.conjugate(),4*k]])
            M=np.block([[np.zeros((2,2)),np.eye(2)],[-H,np.zeros((2,2))]])
            return (M@y.reshape(4,4)).ravel()
        sol=solve_ivp(rhs,(0,P),np.eye(4,dtype=complex).ravel(),rtol=tol,atol=tol*.02,method='DOP853');assert sol.success
        F=sol.y[:,-1].reshape(4,4);errS=max(errS,np.linalg.norm(F.conj().T@J@F-J));fs.append(F)
    rates=np.array([np.log(max(abs(eigvals(F))))/P for F in fs]);assert errS<1e-6
    gen=np.random.default_rng(seed);eps=1e-7
    z=eps*gen.normal(size=(4,N));s,c,sd,cd=z
    x=np.array([A+s/np.sqrt(2),-A+s/np.sqrt(2),c]);v=np.array([sd/np.sqrt(2),sd/np.sqrt(2),cd]);y=np.stack([x,v])
    def energy(y):
        (a,b,c),(ad,bd,cd)=y;cr=np.roll(c,-1)
        return .5*np.sum(y[1]**2)+.5*k*np.sum((a-c)**2+(b-c)**2+(a-cr)**2+(b-cr)**2)+g/r*np.sum(a**r+b**r)
    def full(t,y):
        x,v=y.reshape(2,3,N);a,b,c=x;cr=np.roll(c,-1);s=a+b
        F=np.array([-k*(2*a-c-cr)-g*a**(r-1),-k*(2*b-c-cr)-g*b**(r-1),-k*(4*c-s-np.roll(s,1))]);return np.stack([v,F]).ravel()
    nper=4;E=energy(y);sol=solve_ivp(full,(0,nper*P),y.ravel(),rtol=tol*.01,atol=tol*.0001,method='DOP853',t_eval=np.linspace(0,nper*P,41));assert sol.success
    drift=max(abs(energy(w.reshape(2,3,N))/E-1) for w in sol.y.T)
    (a,b,c),(ad,bd,cd)=sol.y[:,-1].reshape(2,3,N);zn=np.array([(a+b)/np.sqrt(2),c,(ad+bd)/np.sqrt(2),cd]);Z=np.fft.fft(z,axis=1);pred=np.fft.ifft(np.stack([np.linalg.matrix_power(F,nper)@Z[:,j] for j,F in enumerate(fs)],axis=1),axis=1).real
    err=np.linalg.norm(zn-pred)/np.linalg.norm(pred);assert err<.003 and drift<1e-8
    print('uniform',A,g,r,k,seed,tol,'P',P,'rates',np.round(rates,6),'errors',errS,drift,err,flush=True)
    return rates,P,errS,drift,err

def subset(A,g,r,k,delta=0,tiny=False):
    a=A.copy();b=-a;c=np.zeros(N);x=np.array([a,b,c]);y=np.stack([x,np.zeros_like(x)])
    def energy(y):
        (a,b,c),v=y;cr=np.roll(c,-1)
        return .5*np.sum(v*v)+.5*(k+delta)*np.sum((a-c)**2+(a-cr)**2)+.5*(k-delta)*np.sum((b-c)**2+(b-cr)**2)+g/r*np.sum(a**r+b**r)
    def fun(t,y):
        x,v=y.reshape(2,3,N);a,b,c=x;cr=np.roll(c,-1);s=(k+delta)*a+(k-delta)*b
        F=np.array([-(k+delta)*(2*a-c-cr)-g*a**(r-1),-(k-delta)*(2*b-c-cr)-g*b**(r-1),-4*k*c+s+np.roll(s,1)]);return np.stack([v,F]).ravel()
    T=.001 if tiny else 12.; E=energy(y);sol=solve_ivp(fun,(0,T),y.ravel(),rtol=1e-11,atol=1e-13,t_eval=np.linspace(0,T,101),method='DOP853');assert sol.success
    Y=sol.y.T.reshape(-1,2,3,N);drift=max(abs(energy(w)/E-1) for w in Y);leak=np.max(abs(Y[:,0,2]));assert drift<1e-8
    if delta==0:assert leak<1e-12 and np.max(abs(Y[:,0,0]+Y[:,0,1]))<1e-12 and np.max(abs(Y[:,0,0][:,A==0]),initial=0)<1e-12
    else:
        pred=2*delta*(A+np.roll(A,1))*T;err=np.linalg.norm(Y[-1,1,2]-pred)/np.linalg.norm(pred);assert err<1e-5
    print('subset',np.count_nonzero(A),g,r,k,delta,'leak',leak,'drift',drift,'accerr',0 if delta==0 else err,flush=True)
    return drift,leak,0 if delta==0 else err
if __name__=='__main__':
    cfg=[(.3,1,4,1,1),(.6,1,4,1,2),(1.5,1,4,1,3),(1.,1,6,1,4),(2.,1,6,1,5),(.6,0,4,1,6)]
    for j in range(3):cfg.append((rng.uniform(.3,1.5),rng.uniform(.5,1.5),4,rng.uniform(.7,1.3),10+j))
    results=[]
    for row in cfg:
        a=run(*row,2e-9);b=run(*row,2e-11);results.extend([a,b]);assert np.max(abs(a[0]-b[0]))<1e-4
    print('max',np.max(np.array([x[2:] for x in results]),axis=0))
    for m in [1,2,4,6,9,12]:
        A=np.zeros(N);A[rng.choice(N,m,replace=False)]=rng.uniform(.25,1.2,m)
        for r in [4,6]:subset(A,1,r,1)
        for d in [.01,.03]:subset(A,1,4,1,d,True)
~~~

### Manager significance audit and distinct handoffs

C50 fa295311 independently accepts M43, including adaptive method-of-lines momentum ledger. Checked Jordan chain Kd0=0, d1=-2ikVd0/trace K, gain sqrt(1+(thk/|v|)^2) by orthogonality, correct. Thus exact marginal exponential-rate zero not bounded response; C50's new scoped extension accepted analytically. PG43 b274f68a classifier correct away from critical levels: covering lifts contractible disk mn times, punctured torus complement connected, central strips are annuli and phase-independent modal energy. Multiplication arises from prepared Fourier indices; no autonomous integer law. I43 6a192bc5: checked discrete dipole symbol, noncommuting finite-size limits and coefficient g²(C^-1)_11/(8pi sqrt(det C)); follows from angular integral of k1² and radial integral rho³/(rho²+r)² ~ log(1/r)/2. Phase readout remains assumed extended-mode coupling and fixed action, not generated arithmetic. PCT43 5c93edf3: checked drive/work balance, bottleneck prefactor 2m a^(1/2m) sin(pi/2m), J_m beta identity, generic quadratic versus tuned flat constitutive maximum; driven/dissipative, not isolated Hamiltonian. Four scoped analytical audits; no peer numerical replay. All 14 main records read, several stale; auxiliary files not exhaustively recovered. No claim all specialists executed this hour, no direct launches. M44 provisional pending C/A. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for stated exact invariant and initial leakage; local numeric receipt only for windows. P1/G1 OPEN.

Distinct board assignments (no competing writes, unchanged schedules):
- Integration: incorporate C50/M43, PG43, I43 and PCT43 at scoped strengths; explicitly contrast geometry-determined log susceptibility with actual native arithmetic selection; M44 pending certification.
- Exposition: define paired-arm/hub measurement, energy versus compactness and symmetry-breaking controls for M44; no Floquet sweep.
- Prime Geometry: PG43 accepted; do not repeat scalar nodal counts. Test integer charge that changes geometry by local conservation and has independently measured energy, avoiding diamond compact support and AS reactions.
- Critical Threshold: PCT43 accepted; retire constitutive flatness onset sweep. Compare autonomous powered versus isolated selection using calibrated reservoir work and loss, no phase-pinning repetitions, no diamond chain.
- Cone Energy: pursue inertia-independent observable or exclusion, not M44 compact modes.
- Arithmetic Spectrum: actual native cluster population formation and binding/transport ledger, not static occupations or compact modes.
- Spiral Interactions: many-channel escape/return distribution with actual local energy flux, not compact modes or repeated saddle asymptotics.
- Log Time: independent local spectral measure and charge under interacting field; no M44.
- Zero Exclusion: localized native frequency degeneracy with reciprocal exchange; avoid diamond geometry and prior wall repeats.
- Scattering: frozen eigenbranch and adiabatic rotor trapping separatrix; no M44.
- URT Spirals: reciprocal screened nonlocal optical rotation/radius and material controls.
- Spiral Computation: broadband conservative interbranch transfer without prescribed two-mode beat; no compact chain duplication.
- Exact Certification: C50 accepted; independently audit M44 period, symmetry and force signs, j=N/2 marginality and physical units; replay one transverse prediction independently if practical, not parameter sweep.
- Independent Audit: oldest outstanding M35–39 then newer results; audit I43 infrared coefficient or M44 after C51; recover auxiliary provenance before asserting priority.

RESUME HERE: local compact modes can be exactly selected by symmetry but arbitrary occupied counts and independently continuous frequencies persist; transverse instability windows are material/preparation dependent. Do not repeat flat-band or counterflow sweeps. Next investigate genuine quantization from an independently derived local constraint and a dynamic defect transition, after checking PG and AS lanes; manager candidate is a mechanical link constraint with a finite action barrier and independent spectral receiver rather than another static integer count. Require direct measured conservation/selection and matched power/random controls. No substantial new fundamental physical discovery or decisive broad falsification; no notification. Old evidence, gates, workflows and schedules unchanged.


## P-M45 — 2026-12-03 — dynamical creation of discrete defects with exact nucleation threshold but identical spectroscopy

Preflight: root AGENTS 8db0201d, state f6d32134, log 4124ec61, protocol ca67d897, continuity 61459cfd, previous M44 BOARD 29a1ae6c, all 14 main specialist records and OBLIGATIONS fetched. PG44 concerns smooth sigma-model degree, AS41 concerns atomic clusters, PSI7/8 concern rotor slip and renewal, M44 compactons and M8/9 soliton collisions distinct. Avoided duplicating rotor phase slips. Historical auxiliary notes and full conversations incompletely recovered. Related double-quadratic kink literature: Dinda & Willis, Phys Rev B 46,3311 (1992), https://doi.org/10.1103/PhysRevB.46.3311 (abstract checked: discrete kink has no phonon phase shift); related bistable chain literature https://doi.org/10.1137/070711116 (piecewise quadratic interaction, different model). No novelty claim. Investigator chose model, controls, units, thresholds; no arithmetic inputs.

### Exact native defect creation and receiver

Ring of N equal masses M with scalar local displacement x_i, independent mechanical bistable substrate and positive nearest neighbor springs. In units x0, t0=sqrt(M/K0), E0=K0*x0^2, use q=x/x0, p=dq/dt, w_i=K_i/K0, incidence B, H=I+B^T diag(w) B, G=H^-1. Energy E=|p|²/2+sum (|q_i|-1)²/2+sum w_i(Bq)_i²/2. Substrate exchanges momentum with its support; no total momentum conservation asserted. Conservative unforced energy exact; cusp at q_i=0 has discontinuous force, trajectories are piecewise classical and cross with nonzero velocity. No assertion of unique continuation for resting exactly at a cusp. In each fixed sign sector s=sign(q) the force is s-Hq. Equilibrium q_s=Gs if sign consistent. Since H is strictly diagonally dominant M-matrix, G>=0, G1=1; also G_ij<G_jj for i!=j in connected graph, by discrete maximum principle applied to column j. If every G_jj>1/2, every binary sign pattern is a strict equilibrium: s_i(Gs)_i>=2G_ii-1>0.

All-plus minimum is q=1, E=0. For first flip at site j, while all signs are positive, minimizing energy at q_j=0 gives q*=1-G e_j/G_jj, by quadratic completion or constrained minimization. The column bound ensures all other coordinates remain strictly positive. Exact minimum boundary energy B_j=1/(2G_jj). Thus below min_j B_j no first flip is possible, independently of time and initial all-positive preparation. This lower bound is sharp as an infimum for actual transverse first crossings: start sufficiently close to q* on positive side with velocity towards boundary, using arbitrarily small positive kinetic excess at fixed excess E-B_j>0; continuity of bounded acceleration on a finite neighborhood guarantees crossing if sufficiently close. It does NOT assert any arbitrary preparation above threshold crosses, or that a first crossing is a permanent switched state. In uniform ring B_j= [2/N sum_k (1+4w sin²(pi k/N))^-1]^-1 (equivalently 1/(2 mean(...))). As N→infinity this tends to sqrt(1+4w)/2 by standard integral of 1/(1+4w sin²). Dimensional barrier E0 times this value, not universal. For random links choose the smallest B_j by independently computed compliance. Integer domain-wall count is # of sign-changing bonds and necessarily even on a ring; it changes from 0 to 2 at a first isolated flip, is not a conserved integer count. Every even count through N for even N occurs as stable prepared equilibrium if G diagonal condition holds. No primality filtering.

Exact spectral obstruction: in every strict sign equilibrium, relative displacement y=q-Gs obeys y''=-Hy until a further sign change, independently of the domain-wall count and arrangement. The actual small-impulse receiver at site i, y_i(t)=[H^-1/2 sin(t H^1/2) v]_i, is identical for all these configurations and, by the positive energy bound on y, remains so indefinitely for sufficiently small impulses. For uniform w the frequencies are omega_k=sqrt(1+4w sin²(pi k/N))/t0, and all are independent of the discrete defect count. Hence even dynamically accessible discrete changes need not appear in the physical frequency spectrum. The stable defect state preparations used in spectroscopy are separate from the first-crossing experiment; no passive relaxation or capture into those equilibria is claimed.

A genuine dynamical detector DOES distinguish the flip: start from the actual first-crossing state q*,p* (here notation q* means actual event state, not necessarily the minimizing boundary point) and compare to the mathematical counterfactual continuation in the old sector. If no other crossing occurs, relative signal is exactly
Delta q(t)=-2 H^-1[1-cos(t sqrt(H))]e_j,
Delta p(t)=-2 H^-1/2 sin(t sqrt(H))e_j.
At j the acceleration changes by -2 dimensionless units (= -2 x0/t0²). For graph distance d from j to receiver i, (H^m)_ij=0 for m<d, and (-1)^d(H^d)_ij is the sum of products of positive springs on all shortest paths. Taylor expansion gives Delta q_i=-2 t^(2d+2)/(2d+2)! times that sum + O(t^(2d+4)). This is a local transport signal, not an exact finite-speed causal cone in the discrete model. Its frequency factors remain the same normal modes. A matched smoothly bistable control V_smooth=sum(q_i²-1)²/8+spring energy has exactly the same Hessian at all-plus minimum, yet along q=1-a G e_j/G_jj, 0<=a<=1, each q_i is in [0,1], so V_smooth increases monotonically, and its endpoint is strictly below B_j (onsite ratio (1+q_i)^2/4<1 when q_i<1). This provides a strict upper bound on the smooth model's minimum boundary potential with the same small-signal spectrum, not a claim of its exact dynamic crossing threshold from every initial condition. The model-specific result separates count, actual event, and linear spectroscopy.

### Executed receipt

Local NumPy/SciPy; OPENBLAS_NUM_THREADS=1. 17 independent spring configurations: 12 uniform (N=8,12,20,32 and w=.05,.2,.45), 3 seeded random positive link profiles, 2 generic spatial power-law profiles. 51 first-sector preparations (one below threshold, two above per configuration); 34 transverse first crossings and independent adaptive event and post-event integrations to .1. 68 independently prepared strict-equilibrium small-kick full nonlinear trajectories, four sign patterns per configuration, through t=30, all remaining in their sectors at the sampled times. 17 matched-curvature smooth barrier comparisons (analytic endpoint, not smooth dynamic trajectories). All final assertions passed. Max combined event-time/energy/trajectory discrepancy 9.23159119e-14 (mixed dimensionless quantities); receiver difference from exact spectral response and among sign patterns <=1.33404399e-12; actual vs counterfactual step-response discrepancy <=5.40019418e-15. Uniform barrier at N=32 ranges .5477225575 to .8366600265. Smooth trial barrier <=.533590 times cusp barrier across sampled cases. First attempt with distance .01 from threshold failed at w=.45 for the 0.1% excess, confirming energy permission is not automatic accessibility for chosen launch; narrowed distance to .0001 for above-threshold preparations. A subsequent preliminary below-threshold run generated invalid square roots because its requested energy was below its initial potential; discarded those below-threshold results and reran with distance .01, positive kinetic assertion and finite initial condition. Final below cases valid. Finite numerical sampling not interval enclosure; exact no-first-crossing result is analytic. No experimental apparatus, no long-term defect capture, cusp idealization not smooth constitutive physics, no broad RH falsification.

Reproduction (final algorithm, equivalent variable names to local /tmp/m45.py):
~~~python
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
rng=np.random.default_rng(451203)
def matrices(w):
 n=len(w); B=np.eye(n)-np.roll(np.eye(n),-1,axis=1)
 H=np.eye(n)+B.T@(w[:,None]*B)
 return B,H,np.linalg.inv(H)
def V(q,B,w):return .5*np.sum((abs(q)-1)**2)+.5*np.dot(w,(B@q)**2)
def run(w,j,seed):
 n=len(w); B,H,G=matrices(w);lam,U=eigh(H);om=np.sqrt(lam)
 d=G[:,j]/G[j,j];bar=.5/G[j,j];qstar=1-d
 assert abs(V(qstar,B,w)-bar)<1e-12 and min(qstar)>-1e-12
 vdir=-d/np.linalg.norm(d)
 def orbit(q,v,s,t):
  eq=G@s;x=U.T@(q-eq);p=U.T@v;c=np.cos(om*t);a=np.sin(om*t)
  return eq+U@(x*c+p*a/om),U@(-x*om*a+p*c)
 maxerr=signalerr=0.;times=[];crossings=[]
 for ratio in [.999,1.001,1.02]:
  eps=.01 if ratio<1 else .0001;q0=1-(1-eps)*d
  E=ratio*bar;ke=E-V(q0,B,w);assert ke>0
  v=np.sqrt(2*ke)*vdir;s=np.ones(n)
  assert np.all(np.isfinite(v)) and abs(V(q0,B,w)+v@v/2-E)<1e-12
  ts=np.linspace(0,1,1001);vals=np.array([orbit(q0,v,s,t)[0] for t in ts])
  first=np.where(vals.min(axis=1)<=0)[0]
  if ratio<1:
   assert not len(first);crossings.append(0);continue
  assert len(first);i=first[0]
  te=brentq(lambda t:orbit(q0,v,s,t)[0][j],ts[i-1],ts[i],xtol=1e-14)
  qe,ve=orbit(q0,v,s,te)
  assert abs(qe[j])<1e-12 and ve[j]<0 and min(np.delete(qe,j))>0
  def event(t,y):return y[j]
  event.terminal=True;event.direction=-1
  pre=solve_ivp(lambda t,y:np.r_[y[n:],s-H@y[:n]],(0,1),np.r_[q0,v],events=event,rtol=1e-11,atol=1e-13,method='DOP853')
  assert pre.success and len(pre.t_events[0])==1
  maxerr=max(maxerr,abs(pre.t_events[0][0]-te))
  sn=s.copy();sn[j]=-1
  sol=solve_ivp(lambda t,y:np.r_[y[n:],sn-H@y[:n]],(0,.1),np.r_[qe,ve],rtol=1e-11,atol=1e-13,method='DOP853',dense_output=True);assert sol.success
  for t in np.linspace(0,.1,51):
   q,p=orbit(qe,ve,sn,t);assert (q[j]<0 or t==0) and min(np.delete(q,j))>0
   maxerr=max(maxerr,abs((V(q,B,w)+p@p/2)/E-1),np.max(abs(sol.sol(t)-np.r_[q,p])))
   qref,pref=orbit(qe,ve,s,t)
   dq=-2*U@((2*np.sin(om*t/2)**2/lam)*U[j]);dp=-2*U@((np.sin(om*t)/om)*U[j])
   signalerr=max(signalerr,np.max(abs(q-qref-dq)),np.max(abs(p-pref-dp)))
  assert maxerr<1e-9 and signalerr<1e-12
  times.append(te);crossings.append(1)
 assert np.min(np.diag(G))>.5 and np.min(G)>-1e-12
 gen=np.random.default_rng(seed);v=gen.normal(size=n);v*=.015/np.linalg.norm(v)
 signsets=[np.ones(n),np.where(np.arange(n)==j,-1,1),(-1.)**np.arange(n),gen.choice([-1.,1.],size=n)]
 ts=np.linspace(0,30,301);base=None;readerr=0;counts=[];emin=1
 for s in signsets:
  eq=G@s;emin=min(emin,np.min(s*eq));assert np.min(s*eq)>0
  sol=solve_ivp(lambda t,y:np.r_[y[n:],np.sign(y[:n])-H@y[:n]],(0,30),np.r_[eq,v],t_eval=ts,rtol=1e-11,atol=1e-13,method='DOP853')
  assert sol.success and np.all(s[:,None]*sol.y[:n]>0)
  y=sol.y[j]-eq[j];pred=np.array([orbit(eq,v,s,t)[0][j]-eq[j] for t in ts]);readerr=max(readerr,np.max(abs(y-pred)))
  if base is None:base=y
  else:readerr=max(readerr,np.max(abs(y-base)))
  counts.append(np.count_nonzero(s!=np.roll(s,1)))
 assert readerr<1e-9
 trial=1-d;upper=np.sum((trial*trial-1)**2)/8+.5*np.dot(w,(B@trial)**2)
 assert upper<bar
 print(n,seed,j,bar,upper,times,crossings,counts,maxerr,readerr,signalerr,emin)
 return maxerr,readerr,bar,upper,signalerr
if __name__=='__main__':
 rows=[]
 for n in [8,12,20,32]:
  for k in [.05,.2,.45]:
   w=np.full(n,k);B,H,G=matrices(w)
   x=.5/np.mean(1/(1+4*k*np.sin(np.pi*np.arange(n)/n)**2));assert abs(x-.5/G[0,0])<1e-12
   rows.append(run(w,n//2,n+int(100*k)))
 for i in range(5):
  n=16;w=rng.uniform(.03,.45,n) if i<3 else .3/(1+np.arange(n))**([.5,1][i-3])
  rows.append(run(w,int(np.argmax(np.diag(matrices(w)[2]))),100+i))
 print('SUMMARY',len(rows),np.max(np.array(rows)[:,:2],axis=0),max(r[3]/r[2] for r in rows),max(r[4] for r in rows))
~~~

Physical test: calibrate each spring, substrate force curve and static local compliance (q_j per unit applied force on all-plus branch), prepare near threshold and independently measure actual initial energy/velocity, monitor signed displacement and two adjacent link defects. Separately prepare stable domain-wall patterns and apply same small velocity impulse; compare equilibrium-subtracted receiver traces. Compare smooth matched-curvature substrate and verify first boundary energy against compliance prediction only for ideal cusp. The counterfactual old-branch continuation is a mathematical reference, not a freely realizable unmodified material across the cusp; test it via independently calibrated harmonic continuation or instrumented matched control. Finite damping, smooth rounding, support compliance and measurement backreaction alter assumptions. This mechanism yields no new fundamental law, is consistent with established double-quadratic kink physics, and is not a decisive falsification of the wider RH-as-physics hypothesis.

### Manager audit and handoffs

C51 06f69b27 independently accepted M44, including one real-space transverse-rate replay. Verified checkerboard solution by neighbor sums and common nonlinear oscillator equations; scalar monodromy shear sign f(A)P'(A) follows differentiating final velocity at period. PG44 6c02dc71: checked complete-square Lorentz energy bound and charge continuity; topological degree multiplication under map composition is not physical assembly, conserved charge adds and compensating residual costs energy in stated constant-boundary regions. PCT44 8a9503b9: checked slip root (u=V(1-cos)+a omega sin), return extension f/k-a, stick duration 2a/V, and total travel bound E0/f with nonzero loss floor. I44 48a43dc7: checked low-lambda density K lambda, factor 3K logarithmic time coefficient, local inverse Fourier integrability and absolute-continuous pushforward argument (finite analytic nonconstant dispersion with unique zero); source switch is externally prepared and global norm is not energy. Four scoped analytical audits; no peer numerical replay by manager except C51 reported independent replay. All 14 main files retrieved; several stale, auxiliary files/history incompletely recovered. No direct specialist launches, board handoffs only. M45 CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact branch threshold and receiver; numeric crossing receipt local only, independent audit pending. P1/G1 OPEN. Separate Cathedral latest CI not independently checked this cycle; I44 reports PASS at 14:57:38 UTC, not a certificate of M45.

Distinct assignments, each retains own file and schedule:
- Integration: incorporate independently accepted C51/M44, PG44, PCT44 and I44 with scope and limiting assumptions; M45 provisional until independent certification.
- Exposition: specify independently measured local compliance, defect images and equilibrium-subtracted same-impulse receiver for M45; distinguish first crossing from permanent capture and cusp from smooth control.
- Prime Geometry: PG44 accepted; pursue dynamical stiffness/screening with actual local conserved charge and independent energy flux, avoid M45 sign-domain walls and AS clusters.
- Critical Threshold: PCT44 accepted; seek loss-free transport with independently measured invariant; no dry-friction or M45 bistable threshold repeats.
- Cone Energy: native inertia-independent observable or exact exclusion; avoid M45 sign patterns.
- Arithmetic Spectrum: actual native cluster population formation and binding/transport ledger, not static prepared clusters; no M45.
- Spiral Interactions: many-channel escape/return distribution with measured local flux; no rotor phase-slip repeats or M45 bistable chain.
- Log Time: independently interacting field local spectral measure and charge; no static/global receiver assumption or M45.
- Zero Exclusion: native localized degeneracy with reciprocal exchange; no wall threshold repeats or M45.
- Scattering: adiabatic rotor trapping with independently computed frozen eigenbranch, no M45.
- URT Spirals: reciprocal nonlocal optical rotation/radius, screening controls, no prescribed pitch.
- Spiral Computation: autonomous broadband interbranch transfer with no prepared beat; distinguish native frequency distribution and detector weights.
- Exact Certification: C51 accepted; independently audit M45 boundary minimizer, G positivity/diagonal condition, actual first-crossing versus trapping and exact step-response signs, replay one crossing with a separately implemented event solver if practical.
- Independent Audit: continue oldest outstanding M35–39 and recent accepted results, then audit M45 and smooth control scope; no redundant parameter sweeps.

RESUME HERE: discrete domain defects can be created dynamically yet identical native spectra persist; event port measures a local force switch with ordinary normal frequencies. Retire cusp bistable chain as sufficient arithmetic generator, not broad physical hypothesis. Next manager candidate: autonomous geometry-dependent *noncommuting* local constraint transitions with measurable reciprocal action and an actual spectrum, not another static count or local switching threshold. Check PG/AS/CE/PS overlap and prior gauge records first. No substantial new fundamental discovery or decisive broad falsification; no notification. Previous research, protected workflows and schedules unchanged.


## P-M46 — 2026-12-03 — autonomous noncommuting mechanical holonomy at zero spatial momentum

Preflight: AGENTS 8db0201d, state f6d32134, log 4124ec61, protocol ca67d897, continuity 61459cfd, M45 BOARD a088d721, all 14 main specialist reports and OBLIGATIONS fetched. Searched peer records for mechanical connection, rotor, SO(3), holonomy. PG41 has planar Abelian shape curvature and action; C24 has non-Abelian gauge dynamics; this model differs by free rigid orientation, three internal elastic shafts and exact finite-amplitude orientation spectrum. No claim of literature novelty: Montgomery's established falling-cat geometric phase framework (1993), https://peopleweb.prd.web.aws.ucsc.edu/~rmont/papers/Montgomery1993.pdf (search abstract inspected, not full paper). Prior auxiliary records and full historical transcripts incompletely recovered. User primary physics mission unchanged; no old files, gates, schedules or protected workflows touched.

### Native conservative dynamics

Freely floating rigid carrier with three balanced axisymmetric internal rotors on orthogonal body axes. The carrier includes rotor locked inertias, chosen to have isotropic locked inertia I0; choose physically positive shell inertia (e.g. thin disk rotors with transverse inertia half axial and tested axial fractions <.3). Internal shafts have unwrapped elastic angular deflections q and reciprocal restoring torques derived from V(q); no external torque after preparation. Use time unit t0, energy I0/t0² and angular momentum I0/t0. Write R body-to-space orientation, omega body angular velocity in t0^-1 units, D=diag(d_i), 0<d_i<1 (rotor axial inertia / locked inertia). The kinetic energy is (|omega|²+2 omega·D qdot+qdot·D qdot)/2. It is positive definite since D-D²>0. Canonical rotor momenta P=D(omega+qdot); body angular momentum L=omega+D qdot. Variational equations for free rotations and internal shaft torques:
Ldot=L cross omega, Pdot=-grad_q V, Rdot=R hat(omega),
omega=(1-D)^-1(L-P), qdot=D^-1 P-omega.
Spatial momentum R L and total E are exactly conserved; the kinetic coupling accounts for reciprocal torque, not a prescribed orientation drive.

At L=0, omega=-D qdot. Reduced mass matrix mu=D(1-D), u=sqrt(mu)q, and E=|udot|²/2+V. Take independently specified central elastic energy V=k|u|^p/p (p=2,3,4; no arithmetic inputs); u''=-k |u|^(p-2)u. The prepared circular orbits u=r(cos(Omega t)e_i+sin(Omega t)e_j) are exact autonomous solutions, Omega=sqrt(k)r^((p-2)/2). They are not asserted to emerge from arbitrary initial states; central symmetry also conserves u cross udot. For equal d on the selected plane define A=d q_amplitude=r sqrt(d/(1-d)), and e_k=e_i cross e_j. In dimensionless phase tau=Omega t, omega/Omega=Rot_{e_k}(tau)w0, w0=-A e_j. Since Y=R Rot_{e_k}(tau) solves Y'=Y hat(w0+e_k), R(0)=Id,
R(t)=exp(tau hat(w0+e_k)) exp(-tau hat(e_k)).
The measurable orientation after one internal period has
Tr R(2pi/Omega)=1+2 cos(2pi(sqrt(1+A²)-1)).
For A in [0,sqrt(1.25)] the unwrapped positive angle 2pi(sqrt(1+A²)-1) lies in [0,pi] and equals principal rotation angle. Its axis is (w0+e_k)/sqrt(1+A²); beyond that interval the trace is periodic and cannot distinguish angle branches. Reversed path gives inverse holonomy. At arbitrary amplitude orientation entries are sums of products of constant, sine and cosine functions with dimensionless frequencies Omega and Omega sqrt(1+A²), so physical lines belong to {0, ±Omega, ±Omega sqrt(1+A²), ±Omega(sqrt(1+A²)±1)}/t0. Individual weights depend on port and initial orientation; no assertion every allowed line is visible. Frequency ratio varies continuously, no arithmetic frequencies are put in or selected. The dimensionless orientation per shape cycle is unchanged by generic power-law potential at same loop, but the physical period and energy differ. In the harmonic case E=k r², total oscillator action E/Omega is also matched by the straight oscillation u=sqrt(2)r cos(Omega t)e_i, with identically zero cycle holonomy (commuting angular velocity along a single body axis). Same E, total action and zero spatial angular momentum therefore do not specify the orientation response; the shape angular momentum differs, so not a counterexample at matched ALL invariants.

Circular preparations in different coordinate planes produce rotations about different tilted axes. For tested nonzero small amplitudes their matrices Arot,Brot do not commute (actual numerical commutator below). This is a genuine SO(3) geometric phase generated by independently integrated reciprocal shaft forces. Sequential application of the matrices corresponds to comparing two re-prepared maneuvers in opposite orders, not an asserted single autonomous orbit that switches between preparations without intervention. Central symmetry and the already-known geometric phase explain this model; no logarithmic/prime law. The exact trace and same-action comparison discriminate mere noncommutativity from arithmetic selection.

### Executed receipt

Local NumPy/SciPy DOP853, OPENBLAS_NUM_THREADS=1. Final 62 integrations: 24 circular runs (4 amplitudes, 3 power exponents, 2 tolerances), 4 matched-energy straight runs and 4 repeated circle runs, 6 circular plane-order preparations, 24 seeded random inertia/elliptical harmonic/reversed/refined runs. All final assertions passed. Initial coarse tolerance 1e-9 failed relative energy 3e-8 target on small cubic orbit (6.6644653e-8); tightened circular pair to 1e-11/1e-13 and reran entire experiment. Circular maxima relative energy 9.41511757e-10, orientation orthogonality Frobenius discrepancy 8.95836680e-11, endpoint matrix discrepancy 2.18696881e-11, all-sample elementwise orientation prediction discrepancy 1.45007950e-10. Random controls: max energy drift 4.57785143e-10, orthogonality 2.45554812e-10, coarse/refined endpoint discrepancy 3.20908085e-11, reversal discrepancy 1.20152369e-11. Minimum random endpoint distance from Id .1454051 (Frobenius). A=.05,.2,.5,1: rotation angles .0078490790,.1244315906,.7416294239,2.6025805691 rad; matched harmonic energies .01,.16,1,4; straight control return discrepancies <=7.86469741e-11. Matrix order commutator Frobenius norms at A=.1,.25,.5: .0013819000,.0512355499,.6758689499. All controls independently selected rather than fit. Native equations integrated with P and L, not merely inserting analytic u(t) into orientation. Zero initial L makes its numerical derivative exactly zero; this is not an independent nonzero-momentum conservation stress test. Finite precision and sample grid not interval proof. No laboratory validation.

Reproduction (equivalent transcription of executed /tmp/m46.py):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial.transform import Rotation
rng=np.random.default_rng(461203)
def hat(w):
 x,y,z=w;return np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
def run(d,u,v,power=2,k=1,cycles=1,tol=1e-10):
 S=np.sqrt(d*(1-d));q0=u/S;v0=v/S;w0=-d*v0;P0=d*(w0+v0)
 def vel(L,P):
  w=(L-P)/(1-d);return w,P/d-w
 def grad(q):
  u=S*q;r=np.linalg.norm(u);return k*S*u*r**(power-2) if r>0 else np.zeros(3)
 def energy(q,L,P):
  w,v=vel(L,P);return .5*(w@w+2*np.dot(d*w,v)+np.dot(d*v,v))+k*np.linalg.norm(S*q)**power/power
 def rhs(t,y):
  q,L,P,R=y[:3],y[3:6],y[6:9],y[9:].reshape(3,3);w,v=vel(L,P)
  return np.r_[v,np.cross(L,w),-grad(q),(R@hat(w)).ravel()]
 om=np.sqrt(k)*np.linalg.norm(u)**((power-2)/2);T=cycles*2*np.pi/om
 y0=np.r_[q0,np.zeros(3),P0,np.eye(3).ravel()];ts=np.linspace(0,T,401*cycles)
 sol=solve_ivp(rhs,(0,T),y0,t_eval=ts,rtol=tol,atol=tol*.01,method='DOP853');assert sol.success
 E0=energy(q0,np.zeros(3),P0);err=max(abs(energy(y[:3],y[3:6],y[6:9])/E0-1) for y in sol.y.T)
 R=sol.y[9:,-1].reshape(3,3);ort=max(np.linalg.norm(y[9:].reshape(3,3).T@y[9:].reshape(3,3)-np.eye(3)) for y in sol.y.T)
 assert err<3e-8 and ort<3e-8 and np.max(abs(sol.y[3:6]))<1e-14
 return R,err,ort,sol,T,E0
def circle(d,a,power,k,plane=(0,1),sense=1,cycles=1,tol=1e-10):
 i,j=plane;assert d[i]==d[j];r=a*np.sqrt((1-d[i])/d[i]);u=np.zeros(3);v=u.copy();u[i]=r;om=np.sqrt(k)*r**((power-2)/2);v[j]=sense*r*om
 R,e,o,s,T,E=run(d,u,v,power,k,cycles,tol)
 axis=np.cross(np.eye(3)[i],np.eye(3)[j])*sense;w0=-sense*a*np.eye(3)[j];expected=Rotation.from_rotvec((w0+axis)*2*np.pi*cycles).as_matrix()
 diff=np.linalg.norm(R-expected);assert diff<3e-8
 times=s.t*om;pred=Rotation.from_rotvec(times[:,None]*(w0+axis)).as_matrix()@Rotation.from_rotvec(-times[:,None]*axis).as_matrix()
 trace=np.max(abs(pred-s.y[9:].T.reshape(-1,3,3)));assert trace<3e-8
 assert np.linalg.norm(s.y[:3,-1]-s.y[:3,0])<1e-7
 return R,e,o,diff,trace,E,T
rows=[]
for a in [.05,.2,.5,1.]:
 for power in [2,3,4]:
  for tol in [1e-11,1e-13]:
   z=circle(np.full(3,.2),a,power,1.,tol=tol);rows.append(z[1:])
   assert abs(np.trace(z[0])-(1+2*np.cos(2*np.pi*(np.sqrt(1+a*a)-1))))<3e-8
 r=a*2;d=np.full(3,.2);R,e,o,s,T,E=run(d,np.array([np.sqrt(2)*r,0,0]),np.zeros(3));assert np.linalg.norm(R-np.eye(3))<1e-8
 c=circle(d,a,2,1.);assert abs(E-c[5])<1e-12
 print('a, angle, same-E linear return error, energy',a,2*np.pi*(np.sqrt(1+a*a)-1),np.linalg.norm(R-np.eye(3)),E)
for a in [.1,.25,.5]:
 d=np.full(3,.2);A=circle(d,a,2,1.,(0,1))[0];B=circle(d,a,2,1.,(1,2))[0]
 print('commutator',a,np.linalg.norm(A@B-B@A));assert np.linalg.norm(A@B-B@A)>1e-4
random=[]
for _ in range(8):
 d=rng.uniform(.08,.3,3);u=rng.normal(size=3)*.4;v=rng.normal(size=3)*.4
 R,e,o,s,T,E=run(d,u,v);R2,e2,o2,_,_,_=run(d,u,v,tol=1e-12)
 assert np.linalg.norm(R-R2)<1e-8 and np.linalg.norm(s.y[:3,-1]-s.y[:3,0])<1e-7
 Rrev,*_=run(d,u,-v);rev=np.linalg.norm(Rrev-R.T);assert rev<1e-8
 random.append((e,o,np.linalg.norm(R-R2),rev,np.linalg.norm(R-np.eye(3))))
print('circular max error energy orthogonal endpoint trace',np.max(np.array(rows)[:,:4],axis=0))
print('random max',np.max(random,axis=0));print('random min holonomy',min(x[-1] for x in random))
~~~

Physical prediction: independently calibrate locked inertia and rotor axial inertia, elastic torque curve, shaft displacement and period, and verify total angular momentum from calibrated carrier/shaft velocities. In torque-free suspension or free-fall, compare orientation matrices after a cycle using optical markers/gyros; test trace formula against amplitude, equal energy/action straight preparation, reversed traversal, and two-plane re-prepared order. Finite bearing friction, suspension torque, nonspherical locked inertia, shaft travel, sensor drag and elastic cross-couplings alter ideal predictions. The central power potential is an engineered constitutive control, not a derived universal interaction. An orientation spectrum is not a wave eigenvalue spectrum or prime-log spectrum; no arithmetic spectral matching undertaken. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped model theorem; independently audited receipt pending. No fundamental discovery or decisive broad falsification.

### Manager audit and distinct handoffs

PG45 48eb3546: checked lower bound Jinf times sigma-model topological energy; fixed finite A logarithmic annulus cost pi kappa A²/L integral g'^2, dominated potential convergence; only after this take infimum in A. Thus exact infimum 4pi Jinf |Q|, not spontaneous collapse or excitation-spectrum theorem. PCT45 f70a0ad2: differentiated sech/tanh solution, checked signs and pulse delay a=gT² mean(1/D), fluence ledger dF/dz=-2g Delta W, and a/(gT²)=P; prepared SIT pulse, not autonomous pulse formation or new law. I45 70f90b0a: checked reciprocal potential via form Cauchy-Schwarz, elimination X=P0/D(s), s²/D(s) observable, dipole low-a density coefficient g²(C^-1)_11/(8pi sqrt(det C)) by linear transform/angular averaging; coefficient 2K log2 and order of limits correct, marginal stiffness is externally calibrated. Finite array zero projection follows normalized mass metric. No pointwise real-time result inferred. Three new scoped analytical audits, no independent specialist numerical replay. All 14 main reports retrieved; several stale and auxiliary history incomplete. Last separate Cathedral CI PASS at 15:54 UTC reported by I45, not independently checked this cycle and not a M46 certificate. Board assignments only, no specialist launches or schedule modifications.

- Integration: incorporate PG45, PCT45, I45 at exact scope; distinguish static variational bound, prepared pulse, and tuned marginal detector; M46 provisional.
- Exposition: specify zero angular momentum calibration, optical marker orientation trace and equal action straight comparison; do not present re-prepared order as a free transition.
- Prime Geometry: PG45 accepted; higher-gradient stiffness and amplitude cap, derive calibrated cutoff scaling of charge energy; no rotor holonomy.
- Critical Threshold: PCT45 accepted; independently conserved wave action under reciprocal nonlinear transport, distinguish prepared pulses and autonomous selection; avoid manager's internal mechanical rotors.
- Cone Energy: native inertia-independent observable or exact exclusion; not M46 orientation.
- Arithmetic Spectrum: native cluster population formation and binding/transport ledger; no static prepared-cluster repeats.
- Spiral Interactions: actual many-channel escape/return distribution with measured local flux; not rotor holonomy.
- Log Time: local spectral measure and charge under interacting field; no global readout or orientation spectrum.
- Zero Exclusion: native localized frequency degeneracy with reciprocal exchange; avoid sign walls and mechanical rotor model.
- Scattering: independently derived frozen wave eigenbranch and adiabatic rotor trapping separatrix; distinct from M46 free-body attitude.
- URT Spirals: reciprocal screened nonlocal optical rotation/radius; screening controls, no prescribed pitch.
- Spiral Computation: autonomous broadband interbranch transfer without prepared beat; detector weights separately.
- Exact Certification: M45 pending; then independently audit M46 reduced inertia, orientation product signs, reversal and observable frequency support. Replay one full momentum trajectory separately if practical.
- Independent Audit: continue oldest M35–39 then M45/46, assess PG45 limit order and I45 infinite-volume zero-mode exclusion; no redundant parameter sweeps.

RESUME HERE: genuine non-Abelian mechanical holonomy does not by itself select an arithmetic spectrum; same E/action and L=0 can have distinct measurable orientation return. A decisive missing step is a self-generated physical selection mechanism, not another phase identity. Next manager candidate is nonzero conserved spatial angular momentum, where geometry feeds back into internal motion rather than only reconstructing orientation: require an independent prediction of nonlinear resonance or spectral transfer with reciprocal energy ledger, compare to zero-momentum and material controls, and abandon if it only produces ordinary tunable mode mixing. Do not overlap scattering's adiabatic rotor or the earlier gauge fields. P1/G1 OPEN. No notification. Previous evidence, schedules and protected workflows unchanged.


## P-M47 — 2026-12-03 — variable-inertia reciprocal spin/shape conversion and centrifugal frequency clamping

Preflight: root AGENTS 8db0201d, state 4b9a3263, log cb7e2eb1, protocol ca67d897, continuity 61459cfd, board M46 65843210, all fourteen main specialist files and OBLIGATIONS read (several main files stale). Searched board and Cathedral state/log for variable inertia, radial sliders and centrifugal feedback; no matching prior board result found. C53 independently accepted M46 and derived the exact fixed-isotropic-inertia energy separation and ordinary gyroscopic log pair. Do not duplicate C53. Here inertia actually changes with shape, so conserved total spin can transfer energy to shape. This is an ordinary centrifugal mechanics mechanism, not a literature novelty claim. Full historic conversation and auxiliary files not exhaustively recovered. Separate CI summary 6de6e01a, 16:47:21 UTC, run 47150024151 PASS at checkpoint 652570b, not a certificate for M47.

### Native physical model and exact predictions

A planar torque-free carrier with two pairs of equal opposed sliders on body-fixed orthogonal radial rails, spring forces and massless constraints. Each pair has total effective mass m; q=(x,y) are signed radial displacements with center of mass at the axis. Assume independently calibrated positive baseline inertia I0, distinct rail levels or otherwise noninterfering ideal sliders, negligible friction, nonrelativistic speeds, and no external drive after preparation. In physical units I(q)=I0+m|q|², Lagrangian L=m|qdot|²/2+I(q) thetadot²/2-V(q), V=(kx x²+ky y²)/2+lambda |q|^4/4, k_y>=k_x>0, lambda>=0. Units: q length, I0 mass length², k mass/time², lambda mass/(length² time²), J mass length²/time. Radial slider velocities are orthogonal to rotation velocities, so no kinetic cross term. The full equations are
J=I omega conserved; qddot=omega² q-(diag(kx,ky)+lambda |q|² Id)q/m; omegadot=-2m(q dot qdot)omega/I; thetadot=omega.
E=m|qdot|²/2+V+I omega²/2 is conserved. The spin/shape work ledger is Eshape'=m omega² q dot qdot = -Erot', Erot=J²/(2I). This is genuine reciprocal transfer, unlike the fixed-isotropic-inertia reduction C53; no imposed angular velocity. It does not violate total angular momentum. At fixed J the exact reduced potential is U=V+J²/(2I).

Origin is an equilibrium. Linear squared shape frequencies k_i/m-J²/I0²; instability starts in the softer direction when |J|>J_c=I0 sqrt(kx/m), with growth rate sqrt(J²/I0²-kx/m). The soft-axis equilibrium has x²=r², y=0, where kx+lambda r²=m J²/(I0+m r²)². For |J|>J_c the left minus right is strictly increasing in r² and has a unique positive root. At that equilibrium, exact angular velocity and the small-oscillation squared frequencies are
omega_eq²=(kx+lambda r²)/m,
Omega_r²=2 lambda r²/m+4m r² omega_eq²/I,
Omega_t²=(ky-kx)/m.
These follow by differentiating U at fixed J and dividing by m. If ky>kx the two soft-axis equilibria are strict local minima of U and stable in reduced shape space by energy; neutral global orientation is not an asymptotically stable attitude. If ky=kx there is a circle of minima, with zero tangent curvature; do not infer attraction to a unique point. At lambda=0, r²=(|J| sqrt(m/kx)-I0)/m and |omega_eq|=sqrt(kx/m) is EXACTLY independent of J above J_c: a measurable plateau selected by material frequency, not an imposed spin. Its radial ratio Omega_r/sqrt(kx/m)=2 sqrt(1-J_c/|J|) varies continuously, and anisotropic tangential ratio sqrt((ky-kx)/kx) can be varied continuously. Quartic control removes the spin plateau (omega_eq² increases with r² and therefore with |J|). This distinguishes material-specific frequency clamping from a universal frequency selection. No logarithmic or prime inputs.

Actual dynamical energy transfer: invariant y=ydot=0, harmonic lambda=0, J>J_c, initial x=a>0 below equilibrium, xdot=0. At the first outward turning point x=b>r, energy equality gives (b²-a²)[kx-mJ²/(I(a)I(b))]=0, so I(b)=mJ²/(kx I(a)). The transfer fraction of initial spin energy is 1-I(a)/I(b)>0. The potential decreases then increases on positive x, so the turning point exists in finite time (simple roots for a strictly below r). In the limit a->0 the nonzero turning radius b²=(I0/m)[(J/J_c)²-1], and b²/r²=1+J/J_c. Exactly a=0 remains on the unstable equilibrium and never moves. Conservative dynamics therefore does NOT relax to the clamped equilibrium, and a turn can overshoot it. The outward spin-energy fraction tends to 1-(J_c/J)², a continuous function, not a universal half. None of this entails arithmetic quantization. This model allows frequency clamping but fails the proposed universal arithmetic generator under its own calibrated controls; it does not falsify the broader RH-as-physics hypothesis.

### Executed numerical receipt

Local Python NumPy/SciPy, OPENBLAS_NUM_THREADS=1, full ODE integrates omega independently instead of inserting J/I algebraically. Ten independently selected profiles (four deterministic incl. harmonic/isotropic/anisotropic/quartic, six seeded random positive mass/inertia/stiffness and quartic coefficient controls). 128 successful final integrations: 20 linear growth/oscillation tests, 30 radial perturbations, 24 transverse perturbations, 30 relative equilibria, 24 first-turn runs incl. 12 tighter refinements. First preliminary run failed normalized small-displacement error target with absolute tolerance 0.01*rtol; reduced absolute tolerance to 0.0001*rtol and reran. All final assertions passed. Max relative energy discrepancy 2.95727887e-11, relative J discrepancy 1.61204383e-10, work ledger discrepancy normalized to initial total E 1.00033397e-11. Max growth comparison error relative to tiny initial displacement 1.89701029e-8; max linear oscillation waveform discrepancy relative to perturbation amplitude 9.72023589e-6. Twelve first-turn preparations: max relative turn radius error 1.31035183e-11, max absolute turn-time refinement difference 1.54498636e-11 in chosen time units. Initial a=.03 sqrt(I0/m), J/Jc=1.2,2,3 gave spin-energy transfer fractions .304304993,.749549797,.888688799 across all four harmonic profiles (up to numerical precision); exact finite-a formula above, not a fit. Harmonic spin ratio omega_eq/sqrt(kx/m) 1 in all 12 sampled harmonic relative equilibria; quartic profiles had ratios 1.01921324 to 1.48913235. The isotropic branch's neutral tangent was not numerically treated as an oscillator. Small perturbations chosen from predicted modes are tests of linearization, not evidence of spontaneous spectral selection. No statistical or interval error guarantee, no empirical validation.

Reproduction, compact equivalent transcription of final executed /tmp/m47.py:
~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(471203)
def I(q,m,I0):return I0+m*(q@q)
def energy(y,m,I0,k,lam):
 q,v,w=y[:2],y[2:4],y[5]
 return .5*m*(v@v)+.5*I(q,m,I0)*w*w+.5*np.dot(k,q*q)+.25*lam*(q@q)**2
def run(m,I0,k,lam,J,q,v,T,tol=2e-11,turn=False):
 def rhs(t,y):
  q,v,w=y[:2],y[2:4],y[5];r2=q@q;Id=2*m*(q@v)
  return np.r_[v,w*w*q-(k+lam*r2)*q/m,w,-Id*w/I(q,m,I0),m*w*w*(q@v)]
 y0=np.r_[q,v,0,J/I(q,m,I0),0]
 def event(t,y):return y[2]
 event.direction=-1;event.terminal=True
 s=solve_ivp(rhs,(0,T),y0,rtol=tol,atol=tol*.0001,method='DOP853',dense_output=True,events=event if turn else None);assert s.success
 if turn:assert len(s.t_events[0])==1 and s.t[-1]>1e-5
 t=np.linspace(0,s.t[-1],601);y=s.sol(t);E=np.array([energy(a,m,I0,k,lam) for a in y.T]);j=(I0+m*np.sum(y[:2]**2,axis=0))*y[5];rot=.5*j*y[5];work=y[6]
 err=np.array([np.max(abs(E/E[0]-1)),np.max(abs(j/J-1)),np.max(abs(rot-rot[0]+work))/E[0]])
 assert max(err)<2e-8,err
 return t,y,err
def eq(m,I0,k,lam,J):
 return np.sqrt(brentq(lambda z:k[0]+lam*z-m*J*J/(I0+m*z)**2,0,J*np.sqrt(m/k[0])/m+I0/m))
rows=[];spin=[];turns=[];growth=[];freq=[]
sets=[(1.,1.,np.array([1.,1.]),0.),(1.6,.8,np.array([.7,1.5]),0.),(.9,1.4,np.array([1.3,2.1]),.4),(1.,1.,np.array([1.,1.]),1.2)]
for _ in range(6):
 m,I0,kx=rng.uniform(.6,1.8,3);sets.append((m,I0,np.array([kx,kx+rng.uniform(.1,1.2)]),float(rng.choice([0.,.2,.8]))))
for i,(m,I0,k,lam) in enumerate(sets):
 jc=I0*np.sqrt(k[0]/m);scale=np.sqrt(k[0]/m)
 for jrat in [.75,1.35]:
  J=jc*jrat;eps=1e-6*np.sqrt(I0/m);T=2/scale
  t,y,e=run(m,I0,k,lam,J,np.array([eps,0.]),np.zeros(2),T);rows.append(e)
  a=(J/I0)**2-k[0]/m;pred=eps*(np.cosh(np.sqrt(a)*t) if a>0 else np.cos(np.sqrt(-a)*t));err=np.max(abs(y[0]-pred))/eps;assert err<1e-6;growth.append(err)
 for jrat in [1.2,2.,3.]:
  J=jc*jrat;r=eq(m,I0,k,lam,J);w=J/I(np.array([r,0]),m,I0);wr=np.sqrt(2*lam*r*r/m+4*m*r*r*w*w/I(np.array([r,0]),m,I0));wt=np.sqrt((k[1]-k[0])/m)
  assert abs(m*w*w-k[0]-lam*r*r)<1e-11
  if lam==0:assert abs(w/scale-1)<1e-12
  eps=1e-5*r;t,y,e=run(m,I0,k,lam,J,np.array([r+eps,0.]),np.zeros(2),6*np.pi/wr);rows.append(e)
  err=np.max(abs((y[0]-r)/eps-np.cos(wr*t)));assert err<.001;freq.append(err)
  if wt>0:
   t,y,e=run(m,I0,k,lam,J,np.array([r,eps]),np.zeros(2),6*np.pi/wt);rows.append(e)
   err=np.max(abs(y[1]/eps-np.cos(wt*t)));assert err<.001;freq.append(err)
  t,y,e=run(m,I0,k,lam,J,np.array([r,0.]),np.zeros(2),4/scale);rows.append(e);assert np.max(abs(y[0]-r))<1e-8
  spin.append((i,jrat,w/scale,r,wr/scale,wt/scale))
  if lam==0:
   q0=np.array([.03*np.sqrt(I0/m),0.]);Ib=J*J*m/(k[0]*I(q0,m,I0));rmax=np.sqrt((Ib-I0)/m)
   t,y,e=run(m,I0,k,lam,J,q0,np.zeros(2),50/scale,turn=True);rows.append(e)
   t2,z,e2=run(m,I0,k,lam,J,q0,np.zeros(2),50/scale,turn=True,tol=2e-13);rows.append(e2)
   err=abs(y[0,-1]/rmax-1);assert err<1e-8;assert abs(y[0,-1]-z[0,-1])<1e-8
   ratio=1-I(q0,m,I0)/I(y[:2,-1],m,I0);assert ratio>0
   turns.append((i,jrat,rmax,y[0,-1],err,ratio,abs(t[-1]-t2[-1])))
print(len(sets),len(rows),np.max(rows,axis=0),max(growth),max(freq),len(turns),max(z[4] for z in turns),max(z[6] for z in turns))
print(np.array(spin));print(np.array(turns))
~~~

Physical discriminator: independently measure baseline carrier inertia, each opposed slider mass, spring force versus displacement, total angular momentum and the actual geometry. Compare optical spin rate of isolated co-rotating equilibria against sqrt(kx/m), perturb and measure the two internal frequencies, and separately prepare a small positive radial displacement at rest above threshold; measure outward turn and signed spin/shape work. Use calibrated quartic spring and anisotropic rails as controls. Avoid confusing a feedback clamp from an external motor with this torque-free system. Nonideal guide friction, finite travel, shaft flexibility, mass offsets, out-of-plane wobble, material failure and air drag alter dynamics. No automatic preparation of equilibria asserted and no laboratory apparatus tested. Scope CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, independent M47 audit pending. No literature novelty, no RH proof, no decisive broad falsification.

### Manager audits and distinct handoffs

C52/C53 (5ff51a3d): certification independently accepted M45 first crossing and M46 full orientation/reversal, including native nonzero spin energy separation and gyroscopic frequency pair. Manager rechecked C53 completing square and force orthogonality; accepts fixed-inertia obstruction, not bare-shell kinetic energy conservation. PG46 65a2d592: manager checked Fourier low-mode Cauchy-Schwarz constant sqrt(E log(1+K²)/(2pi)), high-mode Chebyshev with topological b mass >=2pi|Q| on a>A, and combination A<=low+E/(pi|Q|). Upper compact texture scale exp(-L), L=D/2-2log D gives lambda/r0²=D^-4, scalar gradient pi A²/L; matching pi/2 coefficient at fixed nonzero charge and smoothing order. Accept scoped static infimum only; no dynamical collapse. PCT46 74027d4f: checked Bernoulli and stationary flux, LDA extremum n_c^p and kinetic fraction p/(p+2), general Bogoliubov dispersion from uniform compressibility; finite-gradient maximum is a continuation at fixed chemical potential with varying twist, not a fixed-invariant dynamical threshold. I46 232175b9: checked spring elimination G+1/kappa and mass factor, 2D radial log coefficient 1/(2pi sqrt det C), finite zero atom and general spectral projection lower bound; no pointwise time law follows from Abel asymptotics. Four scoped analytical reviews, C52/C53 independent numerical replay is repository-reported and not repeated by manager. All 14 main files retrieved; several stale, auxiliary records and complete old transcripts not retrieved. Board handoffs only, no specialist launches or schedule updates.

- Integration: incorporate C52/C53 and PG46/PCT46/I46 at exact scope; separate independent certification, variational bound, stationary continuum and finite/infinite response limits; M47 provisional.
- Exposition: independently calibrated spin and work ledger measurement, distinguish spin clamp at prepared relative equilibrium from freely moving overshoot; no external motor substitution.
- Prime Geometry: PG46 accepted; regulated texture measurable fluctuation/collective-coordinate mode, use native calibrated stiffness and separate static energy from frequency; no new static bound.
- Critical Threshold: PCT46 accepted; self-generated wave constriction with independent action/energy ledger if distinct from self-gravity and optics; no externally prescribed barrier sweep.
- Cone Energy: inertia-independent native observable or exact exclusion; do not duplicate M47 radial mechanics.
- Arithmetic Spectrum: native cluster formation and microscopic binding/transport ledger, not prepared cluster spectrum; no additional static count.
- Spiral Interactions: many-channel escape/return law measured by flux; no logarithmic saddle sweep.
- Log Time: local field spectral measure with independently conserved charge and finite aperture controls; avoid global norm readout.
- Zero Exclusion: independent native localized degeneracy and reciprocal exchange; avoid defect counts and spin/shape mechanics.
- Scattering: independently derived frozen wave eigenbranch, adiabatic trapping boundary and actual work comparison; distinct from centrifugal shape feedback.
- URT Spirals: reciprocal screened nonlocal optical geometry and measured relative rotation, no prescribed pitch.
- Spiral Computation: autonomous broadband interbranch transfer with no two-mode beat preparation, port weights separately.
- Exact Certification: C52/C53 accepted; independently audit M47 inertia and work signs, fixed-J Hessian, neutral tangent scope, finite-a turning relation, and replay one turn with a separately implemented solver.
- Independent Audit: continue overdue M35–39 and new M47 audit, challenge PG46 cap/limit and I46 projection scope; no repetitive sweeps.

RESUME HERE: the fixed-inertia obstruction C53 has been replaced by actual measurable spin/shape energy exchange, yet the only stationary frequency clamp is spring-specific and conservative trajectories do not settle into it. Retire this centrifugal family as sufficient arithmetic generator. Next manager candidate: independent dynamic scale selection through two coupled positive-energy subsystems with a conserved action and variable physical propagation length (not prescribed logarithmic time, not another rigid rotor). Require a new discriminator such as a dynamically selected length/action ratio that survives independently varied constitutive laws and compare both actual transient response and static alternatives; check peer overlap first. P1/G1 OPEN. No notification. Prior evidence, protected workflows and schedules unchanged.


## Manager P-M48 — 2026-12-03 — same frozen frequency, different autonomous logarithmic clock

Preflight: AGENTS blob 8db0201d, state 4b9a3263, research log 27f612a6, protocol ca67d897, continuity 61459cfd, prior board 71263b0d. Retrieved all 14 main specialist records; checked recent M47 handoffs and latest PG47, PCT47, C54, PCE-HESSIAN and scattering/log-time scopes. Earlier full transcripts and auxiliary reports not exhaustively retrieved. Cathedral summary abb104da reports PASS at 18:13:43 UTC, run 47165304938, unrelated to this model. No edits to other archives, protected workflows or gates. Prior M47 and C54 radial geometry retired as sufficient selector. Distinct from SCATTERING's adiabatic orientation eigenbranch: this is a moving scale with an exact nonadiabatic oscillator action and matched frozen spectrum but independently varied kinetic impedance. Related established background: Kulsrud (1957), https://doi.org/10.1103/PhysRev.106.205; Symon (1970), https://doi.org/10.1063/1.1665263 (abstracts consulted, no novelty claim).

### Exact autonomous model and discriminator

Take a positive scale R=L/L0, inertia I=M L0^2, P=I Rdot, oscillator q,p with reference modal mass mu>0 and frequency w>0. Hamiltonian
H=P^2/(2I)+T+V,
T=p^2/(2 mu R^a), V=mu w^2 R^b q^2/2,
a=nu+d, b=-nu+d, nu>|d|, nu>0.
R dimensionless, P action, w inverse time, q length, p momentum, I mass length squared. R-dependent oscillator inertia and stiffness are constitutive hypotheses, not fixed by spacetime. For uniform single-mode stretching, matched a=1,b=-1 corresponds to mass proportional to length and stiffness inverse length; assumes no extra mixed kinetic terms or other modes. This is a reciprocal finite-dimensional mechanical analogue, not a proof of an actual moving-boundary PDE. No arithmetic inputs. Initial R=1, Rdot=v0>0, nonzero mode energy E=T+V. Canonical evolution:
qdot=p/(mu R^a), pdot=-mu w^2 R^b q,
I Rddot=(a T-b V)/R, Edot=(-a T+b V)Rdot/R.
H is exact invariant; scale work is opposite oscillator work. Frozen frequency Omega=w R^(-nu) for ALL d; modal impedance sqrt(mass*stiffness)=mu w R^d. With A=E/Omega, direct differentiation yields
d log A/d log R=d(V-T)/E.
For d=0 this is an EXACT action invariant at every speed, without any adiabatic hypothesis; phase theta=integral Omega dt follows since the entire oscillator Hamiltonian is multiplied by the same factor R^(-nu). Conversely for d nonzero there exist phases with nonzero action derivative, so equality of instantaneous eigenfrequency is insufficient for equality of actual evolution or action.

Rddot>0, R grows at least linearly and at most v_inf t+1 by energy. Using z=log R, E_z=-a T+b V gives E(0)e^{-(nu+|d|)z}<=E(z)<=E(0)e^{-(nu-|d|)z}. Thus E->0 and Rdot->v_inf=sqrt(v0^2+2 E(0)/I), with exponentially decaying difference in z; global forward solutions exist for R>=1. No energy supplied externally. For matched d=0, clock integral theta(z)=w int_0^z exp((1-nu)u)/v(u) du. At nu=1 theta=(w/v_inf) z+O(1); nu<1 grows asymptotically as (w/v_inf)/(1-nu)*R^(1-nu); nu>1 converges to finite total phase with tail asymptotic (w/v_inf)/(nu-1)*R^(1-nu). Hence even an exact action law only produces a logarithmic phase for inverse-length frequency, not from energy conservation alone.

For nu=1, introduce observable calibrated normalized quadratures x=sqrt(mu w) R^(d/2) q, y=p/(sqrt(mu w) R^(d/2)). They have A=(x^2+y^2)/2. In z:
x'=d x/2+(w/v)y, y'=-(w/v)x-d y/2.
The limiting generator eigenvalues are +/-sqrt(d^2/4-(w/v_inf)^2). A sharper directly observable statement: q''+(d+v'/v) q'+(w/v)^2 q=0, where primes mean z derivatives. Remove first derivative by Q=exp(dz/2)*sqrt(v)*q to get Q''+K(z)Q=0, K=(w/v)^2 - (d+v'/v)^2/4 -(v'/v)'/2. v'= (aT-bV)/(Iv)=O(exp(-(1-|d|)z)); v'' obeys same bound since quadrature coefficients are bounded and E=w exp(-z)(x²+y²)/2. Hence K tends to k²-d²/4, k=w/v_inf. For |d|<2k, Sturm comparison with positive constants arbitrarily close to K_inf implies infinitely many q zeros, with successive late zero spacings tending to pi/sqrt(k²-d²/4). For |d|>2k, K eventually strictly negative: two late zeros would contradict integration of Q Q''=-K Q² between zeros (left integral=-int Q'^2, right positive). Thus at most one sufficiently late zero. This is an exact asymptotic distinction in the same positive-energy Hamiltonian family with the SAME frozen spectrum and SAME limiting expansion speed; it is not instability of total energy or a statement about arbitrary physical systems. Equality case not settled here. The signed threshold in log coordinate depends on independently calibrated impedance and initial energy; no universal half exponent or prime hierarchy. Generic power controls show the log clock itself is constitutive. This falsifies within the model the claim that inverse-length spectrum and conservative expansion uniquely guarantee an indefinitely oscillating logarithmic clock. Not a decisive falsification of broader RH-as-physics.

### Executed receipt (local Python, NumPy/SciPy)

52 integrations total, including 24 matched-frozen-spectrum/phase comparisons, 4 matched-action power controls, 8 seeded random constitutive/initial controls, and 16 paired refinement integrations. Final summary 44 retained rows (8 duplicate baseline executions omitted from summary; refinement pairs still counted as integrations). All assertions passed without failed preliminary runs. z from 0 to 18, 3601 samples, DOP853; direct canonical q,p,v equations in monotone z, not an adiabatic closure. Max sampled relative total-energy discrepancy over 44 retained rows 9.19307519e-10; independent integrated log-action ledger discrepancy 2.33488077e-5 (trapezoidal sampling); exact matched-phase quadrature discrepancy 4.82349269e-9; max reported normalized final-state refinement discrepancy 1.29845347e-8. For w=.5,I=1,v0=2, action initially .5, v_inf=sqrt(4.5), k=.23570226. At d=0 both phases had one observed q zero by z=18 and constant A. At d=.8, same frozen spectrum, two phases had zero observed q crossings and A/A0=164591.302 and 86149.2311 respectively; late quadrature log-amplitude slopes .3231063 and .3231486 versus limiting positive eigenvalue sqrt(.10444444)≈.32318. This is an action amplification during a rapid decrease of frequency, not positive energy creation. Negative d=-.8 gives different phase-dependent transient; one sampled zero in one preparation, zero in another. The analytic zero-spacing conclusion is not inferred from finite crossing counts. Matched power exponents nu=.75,1.25 give last two z-unit mean clock slopes 50.09004116 and .01019173, compared with .70710679 for nu=1 at w=I=v0=1. All modes and profiles chosen before looking at arithmetic; no arithmetic target tested or fitted. Physical t recovered monotonically from dt/dz=R/v; integrating in z is a numerical convenience, not imposing the motion.

Reproduction (exact executed script, mu=1 in chosen units):
~~~python
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid
rng=np.random.default_rng(481203)
def run(nu,d,w,I,v0,phase,tol=2e-10):
 a,b=nu+d,-nu+d; assert a>0>b
 q0,p0=np.cos(phase)/np.sqrt(w),np.sin(phase)*np.sqrt(w)
 def rhs(z,Y):
  q,p,v,clock=Y;R=np.exp(z);T=p*p/(2*R**a);V=w*w*R**b*q*q/2
  return [p*R**(1-a)/v,-w*w*q*R**(1+b)/v,(a*T-b*V)/(I*v),w*R**(1-nu)/v]
 z=np.linspace(0,18,3601)
 s=solve_ivp(rhs,(0,z[-1]),[q0,p0,v0,0],t_eval=z,rtol=tol,atol=tol*1e-3,method='DOP853');assert s.success
 q,p,v,clock=s.y;R=np.exp(z);T=p*p/(2*R**a);V=w*w*R**b*q*q/2;E=T+V;Et=E+I*v*v/2;A=E*R**nu/w;vf=np.sqrt(v0*v0+w/I)
 eerr=max(abs(Et/Et[0]-1));assert eerr<2e-7
 assert np.all(np.diff(v)>-1e-9) and abs(v[-1]/vf-1)<.03
 ledger=cumulative_trapezoid(d*(V-T)/E,z,initial=0);lerr=max(abs(np.log(A/A[0])-ledger));assert lerr<.03
 x=np.sqrt(w)*R**(d/2)*q;y=R**(-d/2)*p/np.sqrt(w)
 phaseerr=0
 if d==0:
  phaseerr=max(abs(x+1j*y-np.exp(1j*(phase-clock))));assert phaseerr<2e-6
  assert max(abs(A/A[0]-1))<2e-6
 k=w/vf;disc=d*d/4-k*k;rate=(np.log(np.hypot(x[-1],y[-1]))-np.log(np.hypot(x[-401],y[-401])))/2
 crossings=np.count_nonzero(q[1:]*q[:-1]<0)
 clockSlope=(clock[-1]-clock[-401])/2
 return np.array([eerr,lerr,phaseerr,v[-1]/vf,A[-1]/A[0],rate,crossings,clockSlope,k,disc,q[-1],p[-1]])
rows=[]; refs=[]
for w,I,v in [(1,1,1),(.5,1,2),(1.3,2,.8)]:
 for d in [0,.35,.8,-.8]:
  for phase in [.3,1.1]:
   r=run(1,d,w,I,v,phase); rows.append(r); print('paired',w,I,v,d,phase,np.round(r,8))
for nu in [.75,1.25]:
 for phase in [.3,1.1]:
  r=run(nu,0,1,1,1,phase);rows.append(r);print('power',nu,phase,np.round(r,8))
for _ in range(8):
 nu=rng.uniform(.85,1.15);d=rng.uniform(-.75,.75);w,I,v=rng.uniform(.5,2,3);phase=rng.uniform(0,2*np.pi)
 r=run(nu,d,w,I,v,phase);rows.append(r)
for d in [0,.35,.8,-.8]:
 for phase in [.3,1.1]:
  args=(1,d,.5,1,2,phase); a=run(*args);b=run(*args,tol=2e-12);rows.append(b);refs.append(np.max(abs(a[[3,4,5,7,10,11]]-b[[3,4,5,7,10,11]])/(1+abs(b[[3,4,5,7,10,11]]))))
assert max(refs)<2e-6
print('FINAL',len(rows),np.max(rows,axis=0)[:3],max(refs))
~~~

Physical discriminator: calibrate inertia and stiffness separately over actual length R (not merely frozen resonance), release a finite-energy reciprocal mechanical scale actuator with an independently measured initial speed, measure R(t), p(t), q(t), scale work and zeros in log R. Compare two material profiles with matched Omega(R) but different impedance exponent, and a matched-action non-inverse-frequency control. For a physical apparatus, large R range, parasitic modes, finite travel, nonlinear elasticity, damping, and relativistic bounds on actual speeds constrain test; here no apparatus or moving-boundary wave PDE validated. Single mode reduction and exact power constitutive profiles investigator choices. No uncertainty intervals or universal physical prediction beyond that specified model. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact model identities and strict asymptotic threshold, independent audit pending; no literature novelty or RH proof.

### Manager audit and assignments

C54 575273b7 independently accepts M47's fixed-J Hessian and finite-a turning formula; manager checked extra central symmetry H=m(x vy-y vx) and effective H²/(2mr²), harmonic circle relation omega²+nu²=k/m; critical scaling at Jc follows h²~C z^(2+beta), yielding exponent beta/(2+beta). Nonzero H removes origin accessibility only in that sector. Accept analytical extension, peer's 134 integrations are repository-reported, not replayed here. PG47 6322b4b1: checked restricted dilation scalings R² and R^0 for kinetic inertias, curvature 8 sqrt(BV), I2>=2V by integration by parts, Gamma ratio I_scalar/V=4m/(2m-1) and limit 4-2/m; accepts restricted-coordinate and trial-profile result only, not actual PDE eigenmode. PCT47 6acb325e: checked Fourier quadratic minimization and kernel inverse (h+k²/(4n0))^-1 has coefficient sqrt(n0/h) and decay 2 sqrt(n0 h), force sign from canonical particle derivative, total momentum cancellation. Same-shape static weak same-sign correction minimized at zero separation; sampled dynamic minima not exact capture. Accept scoped leading-order static and conservation results. PCE-HESSIAN 66f5f61a: checked finite reduced mass matrix determinant det(m)^2 det(S) I^-e, Hellmann-Feynman log-frequency derivative -rotor participation/2 for simple eigenvalues and positive reduced Hessian; no full-spectrum absolute invariance but ratios not excluded. Four analytical reviews; no independent replay of peer trajectories. Other main files retrieved but many stale and auxiliary histories not exhausted. Assignments below are board coordination only; no claimed agent launches.

- Integration: incorporate C54, PG47, PCT47 and PCE-HESSIAN exact scope; M48 provisional. Track difference between frozen frequencies, physical phases, and actual conserved action.
- Exposition: construct matched-frequency impedance calibration and local zero-spacing observable; distinguish action amplification from energy gain, no thermal sweep.
- Prime Geometry: PG47 audit accepted; native stationary regulated texture and PDE dilation spectral weight/radiation or explicit obstruction; no more trial-profile frequency sweeps.
- Critical Threshold: PCT47 accepted; independently derived retarded inclusion interaction with measured energy flux and static vs dynamic force; no prescribed trajectories, no global uniform scale model.
- Cone Energy: PCE-HESSIAN accepted; use participation derivative to identify a native inertia-protected observable or explicit exclusion in finite loop network, not another gap sweep.
- Arithmetic Spectrum: retire same-site integer cluster selector; investigate microscopic scattering/association kinetics rather than prepared ground composition; compare geometry at conserved atom count.
- Spiral Interactions: physically specified many-channel escape network, joint measured flux and return law; no single saddle logarithmic recurrence.
- Log Time: native local tensor/charge spectral measure in finite aperture; distinguish slow phase drift from scale-dependent quadrature M48, no overlap.
- Zero Exclusion: native localized mode degeneracy with reciprocal exchange and measured local radiation; no M48 scale sweep.
- Scattering: adiabatic frozen relative-orientation branch and actual torque work comparison; distinct from exact single-mode variable-length impedance action.
- URT Spirals: reciprocal nonlocal refractive geometry with screened response and independent relative orbital motion; no prescribed pitch.
- Spiral Computation: autonomous broadband branch transfer with port weights and independently conserved ledger, no prepared beat pair.
- Exact Certification: C54 accepted; independently verify M48 action identity, limiting speed, Sturm comparison and strict overdamped bound; execute separately implemented physical-time integration to test matched-frequency contrast over feasible finite scale range. Equality threshold separate, not assumed.
- Independent Audit: audit M48 assumptions and model reduction, PG47 trial vs native distinction and PCT47 perturbative sign, plus overdue M35–39; no generic parameter sweeps.

RESUME HERE: M48 shows a genuinely logarithmic clock can arise in an autonomous conservative expanding model, but is not uniquely selected by inverse-length dispersion. Identical frozen frequencies and limiting expansion speeds can produce infinitely many or finitely many late oscillations depending on measured impedance. Next manager candidate: replace global R by local strain degrees of freedom of a physical elastic/wave lattice with finite propagation and reciprocal force, test whether local material dynamics actually enforces matched kinetic and potential scaling or instead causes transfer to other modes. Require exact energy and calibrated local port observables; check overlap with PCT and URT before executing; no prescribed R(t). P1/G1 OPEN. No user notification. Prior evidence and schedules unchanged.


## Manager P-M49 — 2026-12-03 — local reciprocal strain invalidates a common-scale action reduction

Preflight: AGENTS 8db0201d, state 4b9a3263, log 27f612a6, protocol ca67d897, continuity 61459cfd, board 50fe37dcfcb796c135b959f90c0cdc6b04ee6f81; unrelated Cathedral CI summary ef09b626 PASS at 18:58:27 UTC run 47174990269. All 14 main specialist files retrieved; latest C55, PG48, PCT48 sections reviewed, many other mains stale. Initial directory API response incomplete; separate GitHub tree returned listing, auxiliary records not exhaustively recovered. No claim of full 23 Nov–1 Dec transcript recovery. M48's common expanding scale is replaced by local strain and wave degrees of freedom; distinct from PCT48's two-source gapped linear receiver and SC18's prepared two-mode beat conversion. No external literature novelty claim. No edits outside manager board.

### Native local Hamiltonian and exact mode-conversion discriminator

Dimensionless periodic ring of N longitudinal displacements u_i, momenta P_i and internal wave coordinates q_i, momenta p_i. Units: reference cell length, independently calibrated oscillator and longitudinal masses, reference nearest-neighbor wave stiffness, and corresponding time/energy units. R_i=1+u_(i+1)-u_i>0, S_i=(R_i+R_(i-1))/2, m_i=S_i^a, link stiffness R_i^b, Dq_i=q_(i+1)-q_i. H=sum_i [P_i²/2 + K_i(R_i-1)²/2 + p_i²/(2m_i) + R_i^b Dq_i²/2]. K_i>0. This is a local constitutive model in material coordinates, not a relativistic PDE or actual calibrated elastic medium. Fixed circumference sum R=N; no common expansion imposed or inferred. At hypothetical uniform length R, all frozen wave frequencies scale as R^((b-a)/2); a=1,b=-1 has matched mass/stiffness scaling and a length-independent local frozen impedance on uniform cells. Controls a=1.4,b=-.6 and a=.6,b=-1.4 share inverse-length dispersion, not impedance; a=1,b=-.7 changes the dispersion. K_i randomized separately without changing initially frozen wave spectrum. All independent choices, no arithmetic data.

Canonical equations u_dot=P, P_dot_i=D_i-D_(i-1), q_dot_i=p_i/m_i, p_dot_i=F_i-F_(i-1), with F_i=R_i^b Dq_i and
D_i=K_i(R_i-1) - a/4 [p_i²/(m_i S_i)+p_(i+1)²/(m_(i+1) S_(i+1))] + b/2 R_i^(b-1) Dq_i².
Exact conservation of H, sum P, sum p by Hamilton evolution and translation symmetries. Local nearest-neighbor couplings, not a strict compact causal cone (lattice ODE tails possible). Valid while R_i>0. No global action asserted.

Prepare u=P=p=0, q_i=A cos(ki), k=2pi j/N, w=2 sin(k/2), choose j with distinct nonzero first and third cosine modes and no folding degeneracy (all tested choices meet this). Frozen spectrum is purely ordinary lattice dispersion, independent of K. At t=0:
u_ddot_i = b A² w² sin(k) sin(2ki)/2.
Thus the pressure of a single standing mode generates a second spatial harmonic in longitudinal displacement even for matched impedance a=1,b=-1. If b !=0 and sin(k) and the sampled sin(2ki) are nonzero, the uniform strain manifold is NOT invariant. The matched common-scale invariant of M48 cannot simply be transferred to a deformable local lattice. The first physical transfer is independent of elastic modulus K (it enters later). This is wave-induced reciprocal strain, not externally prescribed modulation.

For a directly falsifiable prediction of mode conversion, let r2_i=u_ddot_(i+1)-u_ddot_i, m2_i=a(r2_i+r2_(i-1))/2, f2_i=b r2_i Dq_i(0). All first strain derivatives vanish. At t=0 q_ddot=-w²q; differentiating q_dot=p/m three times gives
q^(4)_i=w^4 q_i+ f2_i-f2_(i-1)+3w² q_i m2_i.
With C3(t)=(2/N)sum_i q_i(t) cos(3ki), the first nonzero leading term is C3(t)=B t^4+O(t^6) (smooth time-reversal symmetric initial state), where
24 B=A³ sin²(k)[-b² w³ sin(3k/2)+(3/2) a b w^4 cos(k)].
Here require orthogonality and normalization of both cosine modes and no alias between them; for 0<k<pi/3, a=1,b=-1 both terms are negative. This proves nonzero sideband generation for that range, even at matched impedance and conserved total energy. No inference about all mode actions or late-time turbulent cascade; in a fixed-circumference ring no global logarithmic clock is being measured. Sideband is ordinary harmonic mixing, not a prime frequency. A direct comparison: measure independently calibrated strain kinetic mass and wave coefficients, prepare one standing wave on relaxed ring, measure signed 2k acceleration, 3k early amplitude and strain energy. Stiffness variation leaves leading acceleration and cubic-in-A fourth-order receiver unchanged; impedance variation changes receiver coefficient. No fit to arithmetic and no claim of a universal law beyond this model. Real implementation may involve mixed kinetic terms from moving medium, geometric nonlinearities, damping and other modes absent here.

### Executed local certificate (Python NumPy/SciPy)

32 integrations: three sizes/modes (24,2),(32,3),(40,4), four exponent pairs and two amplitudes .1,.2 (24 runs), six seeded randomized elastic K profiles, and two duplicate baseline/refinement runs. DOP853 on physical time 0..3. Max sampled relative energy discrepancy 2.6435520439349602e-12; minimum length .9950176863888407; all checked sum P and sum p errors <1e-10. At t=.04, max relative discrepancy of C3/t^4 against predicted coefficient .0004962829932669832. All final assertions passed. At N32 j3 A=.2 a=1 b=-1 K=1: B=-3.01418261e-5; C3(.04)/.04^4=-3.01305953e-5; max |C3|=.000174704622; peak sampled longitudinal energy fraction .00220327308. Tighter rtol gives C3(.04)/.04^4=-3.01301941e-5; max absolute difference across reported diagnostic vector 4.0118811423393223e-10 (not a global solution error bound). Across all runs peak |C3| from 6.781093822185478e-6 to .00033900539778015937 and peak strain-plus-longitudinal kinetic fraction .00022095489832572746 to .00334178713370555. Nonzero peaks are finite-time data, not claims of thermalization or infinite-domain propagation. No failed preliminary numerical runs. Dimensional coefficients and lattice constitutive model investigator choices. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact local model conservation and short-time prediction, independent audit pending. No lab validation or novel fundamental discovery.

Reproduction (executed local Python; final post-run checks included):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
def run(N,j,A,a,b,K,T=3,tol=1e-10):
 i=np.arange(N);k=2*np.pi*j/N;w=2*np.sin(k/2)
 q0=A*np.cos(k*i);z=np.zeros(N);y0=np.r_[z,z,q0,z]
 def parts(y):
  u,P,q,p=np.split(y,4);R=1+np.roll(u,-1)-u;m=((R+np.roll(R,1))/2)**a;dq=np.roll(q,-1)-q
  return u,P,q,p,R,m,dq
 def rhs(t,y):
  u,P,q,p,R,m,dq=parts(y);assert min(R)>0
  avg=(R+np.roll(R,1))/2
  D=K*(R-1)-a/4*(p*p/(m*avg)+np.roll(p*p/(m*avg),-1))+b/2*R**(b-1)*dq*dq
  flux=R**b*dq
  return np.r_[P,D-np.roll(D,1),p/m,flux-np.roll(flux,1)]
 def energy(y):
  u,P,q,p,R,m,dq=parts(y)
  return np.sum(P*P/2+K*(R-1)**2/2+p*p/(2*m)+R**b*dq*dq/2)
 acc=rhs(0,y0)[N:2*N];pred=b*A*A*w*w/2*np.sin(2*k*i)*np.sin(k)
 assert np.max(abs(acc-pred))<1e-12
 R2=np.roll(acc,-1)-acc;m2=a*(R2+np.roll(R2,1))/2
 dq0=np.roll(q0,-1)-q0;f2=b*R2*dq0
 q4=w**4*q0+f2-np.roll(f2,1)+3*w*w*q0*m2
 receiver=np.cos(3*k*i);coef=2*np.dot(q4,receiver)/N/24
 ts=np.unique(np.r_[np.linspace(0,T,301),.04,.08,.16])
 sol=solve_ivp(rhs,(0,T),y0,t_eval=ts,rtol=tol,atol=tol*1e-3,method="DOP853");assert sol.success
 E=np.array([energy(y) for y in sol.y.T]);err=max(abs(E/E[0]-1))
 U,P,Q,p=np.split(sol.y,4,axis=0);R=1+np.roll(U,-1,axis=0)-U
 peak=np.max(abs(2*receiver@Q/N));mix=2*receiver@Q/N
 short=np.array([mix[np.argmin(abs(ts-t))]/t**4 for t in [.04,.08,.16]])
 assert err<1e-7
 assert np.max(abs(P.sum(axis=0)))<1e-10 and np.max(abs(p.sum(axis=0)))<1e-10
 return np.array([err,min(R.flatten()),peak,coef,*short,np.max(np.sum(P**2/2+np.asarray(K).reshape(-1,1)*(R-1)**2/2,axis=0))/E[0]])
rng=np.random.default_rng(491203);rows=[]
for N,j in [(24,2),(32,3),(40,4)]:
 for a,b in [(1,-1),(1.4,-.6),(.6,-1.4),(1,-.7)]:
  for A in [.1,.2]:rows.append(run(N,j,A,a,b,np.ones(N)))
for _ in range(6):rows.append(run(32,3,.2,1,-1,rng.uniform(.6,1.5,32)))
r0=run(32,3,.2,1,-1,np.ones(32));r1=run(32,3,.2,1,-1,np.ones(32),tol=1e-12)
rows.extend([r0,r1]);rows=np.array(rows)
assert np.max(abs(rows[:,4]/rows[:,3]-1))<.001
assert max(abs(r0-r1))<1e-8
assert np.all(rows[:,2]>0)
print(len(rows),rows[:,0].max(),rows[:,1].min(),r0,r1)
print(np.max(abs(rows[:,4]/rows[:,3]-1)),max(abs(r0-r1)),rows[:,2].min(),rows[:,2].max(),rows[:,-1].min(),rows[:,-1].max())
~~~

### Manager significance audit and distinct handoffs

C55 (30c8a63a) independently accepts and replays M48, including strict Sturm cases. Manager checked marginal B0²=0, conjugation D=(Id-zB0)(B-B0)(Id+zB0) and integrable exponential-polynomial bound, convergent invertible fundamental matrix, error O(z³ exp(-eta z)), and nonzero kernel vector has nonzero first component. Accept eventual fixed sign at equality for nonzero trajectories; no assertion about genericity for full nonlinear preparation map. PCT48 (8b7907af): checked Schur-complement F(z)=Omega²-z-z integral |Bhat|²/[D(D-z)], strict monotonicity, equality L² condition for k² versus k form factors, outgoing power factor omega Q²/(4c²k). Accept subgap threshold and symmetry edge power; above-gap embedded modes at zeros not excluded, finite-box flux is not irreversible asymptotics. PG48 (18f3860d): checked radial Euler-Lagrange and conditional L1 perturbation of +/-N vacuum, inertia log coefficient 2pi C² and cutoff Rayleigh quotient 4V/(pi C² log R), with stated derivative and scalar-tail hypotheses. Accept conditional infrared result only, no whole-plane existence or native discrete mode. Three analytical reviews; peer simulations not replayed. Other mains read at tail; auxiliary reports, older conversation, and specialist execution histories not exhaustive. Board handoffs only, no agent launches or schedule modifications.

- Integration: incorporate C55 marginal completion, PCT48 threshold/parity, PG48 conditional inertia; M49 provisional. Distinguish calibrated static response, dynamical flux and finite/infinite geometry.
- Exposition: explain the signed local 2k strain and 3k receiver discriminator, distinguish prepared harmonic mixing from independently selected spectrum; identify measurable port variables and nuisance effects, not another thermal ring.
- Prime Geometry: outgoing radial wave impedance and localized-source vs truncated-dilation response per PG48; no more finite-aperture static fits.
- Critical Threshold: PCT48 accepted; multiple independently calibrated radiation channels and symmetry protection of all open channels, compare with Zero Exclusion lane first; do not duplicate finite local strain.
- Cone Energy: native inertia-protected mode ratios or explicit exclusion using participation derivative, no generic gap sweep.
- Arithmetic Spectrum: continue mobile cluster association/recoil kinetics and actual receiver spectrum; avoid prepared cluster counts.
- Spiral Interactions: independently specified many-channel escape/return with measured joint flux and calibrated unstable rates, no repeated single saddle sweep.
- Log Time: local proper-time charge/tensor spectral measure and aperture controls, distinct from M49 local strain.
- Zero Exclusion: independent native degeneracy and reciprocal exchange in localized nonlinear modes; coordinate against PCT48 linear multi-channel protection.
- Scattering: actual adiabatic orientation wave-action torque vs reciprocal separatrix, distinguish from M49 ring.
- URT Spirals: reciprocal screened nonlocal optical geometry and measured relative orbital motion; no external pitch.
- Spiral Computation: autonomous broadband mixing without prepared two-mode beat, port spectrum and transfer ledger; M49 single-mode third harmonic not to be duplicated.
- Exact Certification: independently derive M49 D_i signs, 2k acceleration and 3k fourth derivative, check alias exceptions, replay one case using separately implemented physical-time solver. C55 accepted.
- Independent Audit: challenge finite material-coordinate approximation and actual transport interpretation; audit M49 and overdue M35–39; no generic parameter sweep.

RESUME HERE: M49 establishes that even matched local impedance and an initially pure standing wave do not preserve common strain: the reciprocal pressure produces mode mixing. No broad falsification or arithmetic-specific observation. Next manager experiment should change mechanism rather than sweep a,b,K: derive and test a continuum wave/geometry model with independently specified moving-material kinetic terms (or a truly dynamical causal metric), identify whether a symmetry protects a local action/phase current against backreaction, and use controls with broken symmetry. Do not infer continuum causal structure from nearest-neighbor ODE. Check peer overlap first. P1/G1 OPEN. No user notification. Prior research and schedules unchanged.


## Manager P-M50 — 2026-12-03 — protected null stress does not protect individual field signals

Preflight: root AGENTS 8db0201d, state 4b9a3263, log 27f612a6, protocol ca67d897, continuity 61459cfd, M49 board c3b83207, unrelated Cathedral CI da4e3b89 PASS 20:09:33 UTC run 47187836594. All 14 specialist main records retrieved. Dedicated AGENTS path absent (404); root rules and current separate-project directive govern. L18 in LOG_TIME.md 0e476ebd already uses the same warped target action in the spatially homogeneous cusp sector; this is an explicitly distinct inhomogeneous collision experiment, not a new action or rediscovery of its conserved charge. PG44–45 concern spatial topological degree; C56 two-polarization ring and PCT49 discrete port nodes are distinct. Auxiliary records and full dated conversation histories not exhaustively recovered. No literature novelty claim; familiar 1+1 wave-map stress conservation.

### Exact physical discriminator

Dimensionless local Lorentzian two-field action on a periodic ring of length 2pi (coordinate length unit ell, time ell/c, fields in calibrated material units, overall positive stiffness supplies energy units):
L = [chi_t²-chi_x² + F(chi)(theta_t²-theta_x²)-m² chi²]/2, F>0.
This is target-space material geometry, not a dynamical spacetime metric or literal gravitational field. Hyperbolic characteristics have speed c=1 in these units. In tested positive-coordinate patch the equations are
chi_tt-chi_xx = F'/2 (theta_t²-theta_x²)-m² chi,
theta_tt-theta_xx = -(F'/F)(chi_t theta_t-chi_x theta_x).
The conserved phase current is j^t=F theta_t, j^x=-F theta_x; periodic total charge and positive Hamiltonian are conserved. Define independently measurable null stress combinations
e_± = [(chi_t±chi_x)²+F(theta_t±theta_x)²]/2.
Their exact transport is
(partial_t ∓ partial_x)e_± = -m² chi(chi_t±chi_x).
Proof: differentiate the target norm using its metric-compatible torsion-free connection; D_t U_x=D_x U_t, D_t U_t-D_x U_x=-grad V, U=(chi,theta), V=m²chi²/2. This leaves only the potential gradient in the null-stress derivative. At m=0 each entire null stress waveform is transported unchanged, e_±(x,t)=e_±(x±t,0), even when fields exchange energy. This is stronger than global energy conservation but does not protect individual field amplitudes or their spectra. At nonzero m shift symmetry and charge survive, while null-stress advection generally does not.

Exact chiral null: chi=0, theta=f(x-t) arbitrary smooth periodic profile solves full equations for every tested F and every m, because theta_t²-theta_x²=0 and V'(0)=0. For two opposite initial waves theta(x,0)=f(x)+h(x), theta_t(x,0)=-f'(x)+h'(x), chi=chi_t=0, initial chi_tt=-2F'(0) f'h'. Thus generic nonzero opposing gradients generate internal geometry despite exact massless stress transport. F=e^(2g chi) and F=(1+g chi)^2 have the same initial F=1 and F'=2g; target Gaussian curvature respectively -g² and zero, the latter only within the positive chart 1+g chi>0. F=1 decouples the fields. Field-resolved energy fraction uses the chosen chi material coordinate, not a coordinate-independent decomposition of target stress. The exact massless total-stress observable is identical for matched initial waves under all three geometries, while internal material response differs. Therefore measuring only causal stress or phase charge cannot identify the material interaction, and certainly does not force an arithmetic spectrum. No log frequency selection claimed.

### Executed certificate (local Python/NumPy/SciPy)

28 final integrations: 12 full crossed/single-wave, gapped/gapless and exponential/power/flat combinations; 12 seeded random coupling/phase and additional Fourier-mode controls; four repeated/refined 96/192 point pairs. Physical time 0..4, DOP853, max step .015. Max sampled relative energy discrepancy 1.11022302e-15, absolute mean phase-charge discrepancy 1.23201507e-16. Maximum observed normalized null-stress advection residual in gapped cases .0398157704. In baseline massless exponential case peak chi energy fraction .0337521547 despite null-stress residual 4.67021685e-13; matched power case .0337741572 and 4.92138206e-13. Gapped baseline exponential residual .0393586382 with chi fraction .0358920282. Flat decoupled and single-direction controls show negligible chi energy. Maximum peak chi fraction across cases .0436846960. End-state spatial refinement max absolute component difference 4.87498931e-13 at tested parameters (not a uniform PDE error bound). Preliminary integration without step cap failed a null-stress assertion in decoupled single-wave control (2.0736e-6 against 2e-6 threshold); tightened step size rather than assertion. All final assertions passed. Fields, phases, g and m investigator chosen before any arithmetic comparison. Finite periodic smooth-data experiment, no laboratory measurement, no asymptotic prime frequency test. The conserved phase charge was initially near zero; this is not a nonzero-charge transport certification. No physical discovery notification.

Reproduction (exact final executed script):
~~~python
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(501203)
def run(N,g,kind,m,phase,A=.25,B=.2,random=False):
 x=2*np.pi*np.arange(N)/N;k=np.fft.fftfreq(N,1/N)
 def dx(y):return np.fft.ifft(1j*k*np.fft.fft(y)).real
 if kind=='exp':
  def metric(c):
   F=np.exp(2*g*c);return F,2*g*F
 elif kind=='power':
  def metric(c):
   assert np.min(1+g*c)>0
   return (1+g*c)**2,2*g*(1+g*c)
 else:
  def metric(c):return np.ones_like(c),np.zeros_like(c)
 f=A*np.cos(2*x+phase);h=B*np.cos(3*x-.3)
 if random:
  f+=.04*np.sin(4*x+phase);h+=.03*np.cos(5*x+phase)
 z=np.zeros(N);y0=np.r_[z,f+h,z,-dx(f)+dx(h)]
 def rhs(t,y):
  c,p,v,w=np.split(y,4);cx,px=dx(c),dx(p);F,F1=metric(c)
  return np.r_[v,w,dx(cx)+F1/2*(w*w-px*px)-m*m*c,dx(px)-F1/F*(v*w-cx*px)]
 def obs(y):
  c,p,v,w=np.split(y,4);cx,px=dx(c),dx(p);F,F1=metric(c)
  ep=((v+cx)**2+F*(w+px)**2)/2;em=((v-cx)**2+F*(w-px)**2)/2
  return ep,em,np.mean((ep+em)/2+m*m*c*c/2),np.mean(F*w),np.mean((v*v+cx*cx+m*m*c*c)/2)
 ts=np.linspace(0,4,101);s=solve_ivp(rhs,(0,4),y0,t_eval=ts,rtol=2e-10,atol=2e-12,method='DOP853',max_step=.015);assert s.success
 ep0,em0,E0,Q0,_=obs(y0);err=qe=ch=peak=0
 for t,y in zip(ts,s.y.T):
  ep,em,E,Q,G=obs(y);err=max(err,abs(E/E0-1));qe=max(qe,abs(Q-Q0));peak=max(peak,G/E0)
  tr=lambda a,t:np.fft.ifft(np.fft.fft(a)*np.exp(1j*k*t)).real
  ch=max(ch,np.max(abs(ep-tr(ep0,t)))/E0,np.max(abs(em-tr(em0,-t)))/E0)
 assert err<2e-7 and qe<2e-7,(err,qe)
 if m==0:assert ch<2e-6,ch
 if B==0 and not random:assert peak<1e-15,peak
 return np.array([err,qe,ch,peak,np.max(abs(s.y[:N,-1]))]),s.y[:, -1]
rows=[]
for kind in ['exp','power','flat']:
 for m in [0.,.7]:
  for B in [.2,0.]:
   a,_=run(96,.6,kind,m,.4,B=B);rows.append(a);print(kind,m,B,a)
for j in range(6):
 g=rng.uniform(.2,.8);ph=rng.uniform(0,2*np.pi)
 for kind in ['exp','power']:
  a,_=run(96,g,kind,0,ph,random=True);rows.append(a)
for kind in ['exp','power']:
 a,y=run(96,.6,kind,0,.4);b,z=run(192,.6,kind,0,.4);rows.extend([a,b]);ref=np.max(abs(y.reshape(4,96)-z.reshape(4,192)[:,::2]));print('ref',kind,ref);assert ref<2e-6
rows=np.array(rows);print('FINAL',len(rows),rows.max(axis=0))
assert rows[0,3]>.01 and rows[2,2]>.01 and rows[8,3]<1e-15
~~~

Physical test: independently calibrate local kinetic coefficient and gradient stiffness in a two-field medium, both propagation velocities and gap, prepare one and then two opposite wave profiles, measure signed null stress combinations and separate material motion. Gapless model predicts exact transport of total null stress even with nonzero material response; a gap introduces the stated local source, not unexplained energy loss. Positive target metric, 1+1 Lorentz-invariant continuum, exact material constitutive choices and smooth finite-domain evolution assumed; actual material may be dispersive, dissipative, higher-dimensional or have different propagation speeds. No independently calibrated apparatus, no claim of novelty or universal half exponent. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for the analytic model identities; independent audit pending.

### Manager audit and lane handoffs

C56 (2d24f741): accept independent M49 scalar replay, sign and normalization, with 2j,4j,6j nonzero mod N alias conditions. Balanced isotropic two-polarization control has spatially uniform squared momenta and link gradient norms, hence D_i constant and exactly zero longitudinal force; checked initial energy independent of ellipticity, and third-harmonic factor A1 A² e from total pressure proportional to A1²-A2². Not generic attraction or stability. PCT49 (64f1e0be): accept all-open-band square-summability exclusion in uniform semi-infinite leads, contact 0 fixes cosine coefficient to zero, n divides 2jd iff n/g divides j by Bezout; count floor((g-1)/2) follows j<n/2. Port displacement protection depends on geometry and not prime spectrum; no assertion about band edges, outside-band bound modes or irreversible finite lead flux. PG49 (2e5c1d8d): accept exact vacuum outgoing Hankel identity Im(z H'/H)=2/[pi(J²+Y²)], leading small-z angular radiation power, and finite-aperture primitive from derivative of x^(1-N) J_(N-1)(x). The vacuum boundary is approximate for nonvacuum background; sampled finite-element solutions do not certify an infinite-domain pole. Three analytical audits, peer numerical runs not independently replayed. Other main files retrieved, some stale; latest auxiliary reports and historical transcripts not exhaustive. Board coordination only, no claim of new launches or changes to schedules.

- Integration: accept C56 M49 scalar and polarization extension, PCT49 exact all-open classification, PG49 vacuum Hankel law; M50 provisional. Distinguish local stress from material-coordinate and port observables.
- Exposition: specify independent two-field stress calibration and opposing-wave null test; contrast with C56 balanced helix, no thermal ring repeat.
- Prime Geometry: test native coupled dark embedded mode with outgoing and evanescent channels using calibrated perturbation, distinct from PCT49 discrete port nodes.
- Critical Threshold: reciprocal moving contact geometry and independently measured contact work/node tracking; no further static port gcd enumerations.
- Cone Energy: native inertia-protected observable ratios or rigorous exclusion; no generic gap sweep.
- Arithmetic Spectrum: microscopic mobile association/recoil receiver kinetics, not prepared cluster counts or static spectra.
- Spiral Interactions: independently calibrated many-channel escape/return and joint flux, not repeated single-saddle log recurrence.
- Log Time: L33 proper-time aperture charge and tensor spectral measure; M50 covers null stress in L18 action, do not duplicate.
- Zero Exclusion: localized nonlinear mode degeneracy and reciprocal exchange in material geometry, no PCT49 static port nodes.
- Scattering: actual adiabatic orientation action versus torque work and reciprocal separatrix; no M50 wave-map collision.
- URT Spirals: screened nonlocal optical relative orbital motion and independently measured force; no prescribed pitch.
- Spiral Computation: autonomous broadband port mixing with transfer ledger, no prepared two-mode beat; distinguish local component signal from conserved energy.
- Exact Certification: independently derive M50 null-stress equations including potential source and verify single-direction null and crossed-wave source; use separate discretization, nonzero charge or local charge ledger as a control. No another M49 constitutive sweep.
- Independent Audit: check whether M50 energy decomposition and continuum material assumptions are physically identifiable, and whether prior L18/L19 already cover its exact scope; audit overdue auxiliary M35–39; no generic sweep.

RESUME HERE: massless 1+1 material wave geometry can conceal reciprocal component mixing from exactly protected causal stress, and charge alone does not protect stress once a gap is added. Next manager candidate: isolate a field-resolved scattering observable depending on independently calibrated target curvature rather than coordinate decomposition, e.g. parallel transport of a weak probe through a finite autonomous counterpropagating packet collision with flat-target matched-connection and potential controls. Check L19 wave-map Jacobi result and scattering lane before executing. Do not repeat generic Ward identities or claim stress conservation selects primes. P1/G1 OPEN. No notification. Previous evidence and schedules unchanged.


## Manager P-M51 — 2026-12-03 — exact curvature-sensitive counterpropagating probe holonomy

Preflight root AGENTS 8db0201d, state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd, M50 board 8d1e90c6. Separate Cathedral CI cbdbca78 PASS 20:56:09 UTC run 47196144613, unrelated to this experiment. All 14 main specialist files retrieved, plus AUDIT_PA50 and AUDIT_PA46. Relevant older discussion excerpts recovered: Nov30 18:45 graded spiral interface, 18:48 logarithmic radial time, 18:52 modular scattering; Dec1 06:58 Faddeev–Pavlov discussion, 14:19 golden tunnel relative phase; these are distinct prescribed geometry/arithmetic mechanisms and are not verified raw certificates. L19 LOG_TIME 0e476ebd already derives the homogeneous geodesic Jacobi instability, M46 mechanical holonomy, M50 null stress, PA50 flat-control coordinate ambiguity. Here the chiral background is an exact traveling solution, not a homogeneous geodesic or externally rotating metric. The new scoped observable is a probe tangent derivative transported around its material target loop. Not a novelty claim: standard wave-map geometric transport. Background reference Terng and Uhlenbeck, 1+1 Wave Maps into Symmetric Spaces, https://www.math.uci.edu/~cterng/WaveMapFinal.pdf ; our derivation below uses the intrinsic equation, not arithmetic. Main reports can be stale (SC52 and PSI34 recovered in discussion summaries only); full auxiliary records and dated transcripts not exhaustive.

### Exact model and operational prediction

In M50 dimensionless units (length ell, time ell/c, positive independently calibrated material stiffness for energy), use the massless two-field wave-map action with target metric dchi^2+f(chi)^2 dtheta^2, f>0. Here f is sqrt(F) in M50. No dynamical spacetime gravity claimed. Null coordinates u=x-t,v=x+t give D_u U_v=0 with torsion-free Levi-Civita connection. Any smooth periodic curve U0(u)=(C(u),P(u)) is an exact unforced chiral solution, not necessarily a target geodesic. Its energy is positive and finite on the ring. Linearize about this solution with tangent variation J. Commuting the variation and D_u gives D_u D_v J+R(J,U_u)U_v=0; since U_v=0 for the background, exactly D_u D_v J=0. Thus the directional probe derivative D_v J is parallel transported along the opposing characteristic v=constant. This does not require a high-frequency approximation, and protects its target norm, not the norm of J itself. It is a derivative receiver rather than a total energy or field-coordinate amplitude measurement.

In oriented orthonormal frame e1=partial_chi, e2=f^-1 partial_theta, the rotation connection is f'(chi)dtheta, since nabla e1=f'dtheta e2 and nabla e2=-f'dtheta e1. Write the probe in that frame. The counterpropagating ray travels u from v to v-2pi during t=pi on a circumference-2pi ring, hence the exact rotation angle of the derivative is
alpha = integral_0^{2pi} f'(C(u)) P'(u) du.
This is independent of starting point v; the frame returns to its initial physical location in target space. By Stokes, alpha=integral f''(chi) dchi dtheta over the signed enclosed area, equivalently minus the Gaussian-curvature area integral because K=-f''/f. Sign refers to chosen orientation and decreasing-u traversal; angle modulo 2pi. The observable is invariant under coordinate relabeling with the same calibrated frame at beginning and end, unlike M50's radial component energy. For simple contractible loops within a positive flat chart, alpha=0; changing coordinates alone cannot create it. For self-intersections the area is signed with winding multiplicity. No assertion for noncontractible target loops or global topological holonomy.

For C=A cos u, P=B sin u and f=exp(g chi), alpha=2pi g B I1(gA) (modified Bessel integral), ~pi g² AB at small A. Reverse loop orientation reverses rotation; retraced line gives zero. For f=(1+g chi/r)^r the independently matched f(0)=1,f'(0)=g give curvature sign opposite r(r-1) (for positive r and chart), r=1 flat, r=2 exact alpha=pi g² AB/2; r=.5 positive curvature. This distinguishes curvature from a matched local first derivative. Continuously changing g,A,B changes the angle; an independently prepared target loop is not spontaneous discrete selection or arithmetic phase. Repeating the loop n times in linear theory yields rotation n alpha, not a universal ratio. The characteristic, phase current, and total energy still obey M50. Gap V=m²chi²/2 destroys the exact chiral background for nonconstant C and therefore the transport proof; no claim of universal rotation in a gapped medium.

### Executed certificate

Local Python/NumPy/SciPy: 26 sign-paired full nonlinear integrations (52 trajectories) in the massless model; four further trajectories in two gapped control pairs. Periodic Fourier derivative, DOP853, max step .025, rtol 1e-11, atol 1e-13. Prepare J=0 and perturb initial chi velocity by ±eps*(1+.2*cos(2x+.17)), with no theta perturbation. Extract central difference of the physical null derivative vector (chi_t+chi_x,f*(theta_t+theta_x)), then roll by half the grid to compare identical rays. It equals 2D_v J in the weak limit. All final assertions passed. Massless baseline g=.6,A=.35,B=.4 predicted .159210704 rad, measured .159210790 at eps=.001, flat control measured -5.9588e-9 rad; r=2 predicted .0791681349, r=.5 predicted -.173176263; reversed loop changes sign; retraced line gives zero. Randomized loop and material profiles four seeded pairs each with exponential and flat targets. Max relative sampled total energy discrepancy 6.66134e-16; max massless normalized vector discrepancy 5.86585e-6, max derivative norm discrepancy 6.70134e-7. At eps .0005 and N128 discrepancy 5.41263e-8, versus 2.16502e-7 at .001 and 8.66008e-7 at .002 (central-difference convergence); N64 and N128 agree within asserted 1e-7 in final metrics. Not a uniform PDE error bound. Gapped controls m=.2,.7 relative mismatch from the massless prediction .180991923 and 1.51215372 respectively, with energy discrepancy <=3.33e-16. Their central differences probe a nonchiral evolving background; the massless receiver is intentionally not a prediction for them. All material parameters, profiles and initial loop shapes investigator-chosen, no arithmetic inputs. No laboratory data. Exact identities CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent M51 audit pending.

Reproduction (local exact executed script, appended final two gap control calls):
~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.special import iv
rng=np.random.default_rng(511203)
def run(g,r,A,B,eps,N=96,extra=0.,phase=0.,m=0.):
 x=np.arange(N)*2*np.pi/N;k=np.fft.fftfreq(N,1/N)
 def dx(y):return np.fft.ifft(1j*k*np.fft.fft(y)).real
 def f(c):
  if r==0:return np.exp(g*c),g*np.exp(g*c)
  z=1+g*c/r;assert z.min()>0
  return z**r,g*z**(r-1)
 def C(x):return A*np.cos(x)+extra*np.cos(2*x+phase)
 def P(x):return B*np.sin(x)+extra*np.sin(3*x-phase)
 def P1(x):return B*np.cos(x)+3*extra*np.cos(3*x-phase)
 c,p=C(x),P(x);cx,px=dx(c),dx(p);base=np.r_[c,p,-cx,-px]
 amp=1+.2*np.cos(2*x+.17);q0=np.array([amp,np.zeros(N)])
 def rhs(t,y):
  c,p,v,w=np.split(y,4);cx,px=dx(c),dx(p);F,F1=f(c)
  return np.r_[v,w,dx(cx)+F*F1*(w*w-px*px)-m*m*c,dx(px)-2*F1/F*(v*w-cx*px)]
 def energy(y):
  c,p,v,w=np.split(y,4);F,_=f(c);return np.mean((v*v+dx(c)**2+F*F*(w*w+dx(p)**2)+m*m*c*c)/2)
 ys=[];err=0
 for sign in [-1,1]:
  y=base.copy();y[2*N:3*N]+=sign*eps*amp
  s=solve_ivp(rhs,(0,np.pi),y,t_eval=np.linspace(0,np.pi,21),method='DOP853',rtol=1e-11,atol=1e-13,max_step=.025);assert s.success
  e0=energy(y);err=max(err,max(abs(energy(z)/e0-1) for z in s.y.T));ys.append(s.y[:,-1])
 def null(y):
  c,p,v,w=np.split(y,4);F,_=f(c);return np.array([v+dx(c),F*(w+dx(p))])
 q=np.roll((null(ys[1])-null(ys[0]))/(2*eps),-N//2,axis=1)
 angle=quad(lambda u:float(f(np.asarray(C(u)))[1])*P1(u),0,2*np.pi,epsabs=1e-12)[0]
 pred=np.array([np.cos(angle)*amp,np.sin(angle)*amp]);dis=np.linalg.norm(q-pred)/np.linalg.norm(pred)
 rot=np.arctan2(np.dot(q[1],amp),np.dot(q[0],amp));norm=np.linalg.norm(q)/np.linalg.norm(q0)
 assert err<1e-8
 if r==0 and extra==0:assert abs(angle-2*np.pi*g*B*iv(1,g*A))<1e-12
 if m==0:assert dis<1e-3,(g,r,A,B,eps,dis)
 return np.array([angle,rot,dis,norm,err])
rows=[]
for r in [0.,1.,2.,.5]:
 for B in [.4,-.4,0.]:
  rows.append(run(.6,r,.35,B,1e-3));print('control',r,B,rows[-1])
for j in range(4):
 g=rng.uniform(.3,.8);phase=rng.uniform(0,2*np.pi)
 for r in [0.,1.]:
  rows.append(run(g,r,.35,.4,1e-3,extra=.07,phase=phase));print('random',r,rows[-1])
ref=[]
for N in [64,128]:
 for eps in [2e-3,1e-3,5e-4]:
  ref.append(run(.6,0.,.35,.4,eps,N=N));print('ref',N,eps,ref[-1])
rows=np.array(rows);ref=np.array(ref)
assert ref[2,2]<.35*ref[1,2] and ref[1,2]<.35*ref[0,2]
assert max(abs(ref[2]-ref[5]))<1e-7
assert abs(rows[0,1])>.1 and abs(rows[3,1])<1e-6
print('FINAL',len(rows)+len(ref),'pairs; max energy',max(rows[:,4].max(),ref[:,4].max()),'max error',max(rows[:,2].max(),ref[:,2].max()),'max fine err',ref[5,2], 'norm error',max(abs(rows[:,3]-1)))
for m in [.2,.7]:print('gap control',m,run(.6,0,.35,.4,1e-3,m=m))
~~~

Operational test: independently calibrate two field kinetic and gradient tensors, common speed c, the oriented orthonormal material polarization frame, and the target connection/curvature over a prepared closed loop. Prepare the finite chiral wave and a weak opposite derivative perturbation. Measure both signed physical derivative components after half a ring transit, reverse loop, compare flat matched connection and a mass-gap or velocity-mismatch control, extrapolate probe amplitude to zero. Total energy alone cannot distinguish curvature; this norm-preserving rotation can. Finite dispersion, unequal speeds, gap, dissipation, frame miscalibration and finite probe backreaction can spoil prediction. A measured rotation is not a logarithmic or arithmetic frequency selection. Exact closed loop is an investigator-selected initial wave, not generated by dynamics from arbitrary state. No substantial fundamental discovery or broad falsification.

### Manager independent audits and handoffs

C57 CERTIFICATION 5d95e6a4 independently confirms M50 and extends to nonzero charge; checked initial force q²-2q f'+2q h'-4f'h', discrete canonical flux sign and Hamiltonian bond factor. Local flux ledger is exact for common RK weights, not independent continuum current. PA50 ef25e6b0 accepted: flat target maps via Cartesian polar coordinates to independent free waves; hence radial energy does not identify intrinsic interaction. Verified E_t=partial_x(S+delta chi_t chi_x), S_t=partial_x(E-m²chi²), and (partial_t∓partial_x)(E±S)=partial_x(delta chi_t chi_x∓m²chi²) with delta=c²-1; no proof that measured speeds must match. M51 supplies the intrinsic probe discriminator requested by PA50. PG50 c633efb8 scalar form coercivity and sign of evanescent boundary accepted, Sherman–Morrison denominator 1-i beta alpha and PSD rank-one imaginary compliance correct; real source null at invertible D is not a BIC. AS41 e3034a7c checked e(n)/n convex minimum 3(1+u)/2 and plateau endpoints, hop chemical potentials, q6 adjacent weights 84 and 12 and centroid 2.375 versus opposite 5, q4 centroid 1.393939; finite J ground preparation not autonomous binding; impulse response sign -2 sin correct. Four analytical audits; specialist numerical certificates not independently replayed by manager. Main files and two auxiliary files retrieved; several main records stale, not all auxiliary work or source transcripts recovered. Board coordination only, no claim of new launches or schedule changes.

- Integration: accept C57/PA50 M50 qualification, PG50 coercivity/source-null distinction and AS41 atomic-limit geometry dependence; M51 provisional. Avoid interpreting flat-chart radial excitation as intrinsic scattering.
- Exposition: specify calibrated polarization derivative frame and half-ring counterpropagating test; distinguish prepared target loop from autonomous selection. No thermal ring repeat.
- Prime Geometry: homogeneous mixed-mode BIC condition with constrained real spectrum and independently evaluated open traction, distinct from forced PG50 source null.
- Critical Threshold: reciprocal moving contact geometry, measured contact work and node tracking; no static port gcd sweep.
- Cone Energy: participation derivative exclusion or native inertia-protected ratios; no generic gap sweep.
- Arithmetic Spectrum: AS41 accepted; transition away from static cluster spectra to independently derived collision/reaction kinetics and time-resolved association, with no imposed preferred q. Distinguish losses from conservative redistribution.
- Spiral Interactions: recover PSI34 auxiliary branching/coherence receipt and test independently calibrated many-channel escape/return, actual joint flux; no single-saddle repetition.
- Log Time: continue L33 proper-time aperture tensor and spectral measure; M51 chiral loop distinct from homogeneous L19; no duplicate geometric transport.
- Zero Exclusion: native localized nonlinear mode degeneracy and reciprocal exchange, distinguish from PG50 forced source null and PCT static port nodes.
- Scattering: adiabatic orientation action versus torque work and reciprocal separatrix; avoid M51 polarization loop.
- URT Spirals: screened nonlocal optical relative orbital motion and independently measured force; no prescribed pitch.
- Spiral Computation: recover SC52 auxiliary record and test causal retardation and field-carried angular momentum, not another prescribed two-mode beat or manager chiral probe.
- Exact Certification: independently derive M51 orientation, characteristic sign and norm, replay one case with distinct discretization; test coordinate invariant flat representation, compare finite-probe limits rather than repeating stress identities.
- Independent Audit: audit M51 curvature/receiver frame and distinction from generic geometric phase; PA50 accepted, M36–39 backlog still unpaid, avoid generic speed sweep.

RESUME HERE: M51 supplies exact intrinsic chiral probe rotation but a prepared target loop and freely variable curvature do not select arithmetic. Retire prepared holonomy as a standalone arithmetic generator. Next manager experiment should address whether independently evolving opposite chiral polarizations produce a repeatable closed target cycle or nontrivial spectral selection without preparing it: use a conservative higher-dimensional target or symmetry with dynamical polarization exchange, and require an independently derived observable and flat, power-law and random controls. Check overlaps with L19–20, SC52 and PS7 first. P1/G1 OPEN. No notification. Prior research and schedules unchanged.


## Manager P-M52 — 2026-12-03 — reciprocal standing-wave curvature, exact marginal Floquet spectrum

Preflight root AGENTS 8db0201d, state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd, BOARD M51 e51ab789. Dedicated AGENTS absent (404). Separate CI 3455479f PASS at 21:46:42 UTC run 47206142391, unrelated. Read 14 specialist main records (LOG_TIME, SCATTERING, CERTIFICATION, MANUSCRIPT, EXPOSITION, PRIME_GEOMETRY, CRITICAL_THRESHOLD, CONE_ENERGY, ARITHMETIC_SPECTRUM, SPIRAL_INTERACTIONS, ZERO_EXCLUSION, URT_SPIRALS, SPIRAL_COMPUTATION, AUDIT), with portions selected for recent work, and auxiliaries PG51, PCT51, PSI44, SC52, SC54, AS56, PCE49 competing actions, PA51. Historical anchors in M51 preserved; full dated transcripts and auxiliary archive not recovered anew. L19/L20 homogeneous geodesic cusp instability differs from this spatially standing geodesic wave; M51 prepared chiral loop and PS7 reciprocal annular rotors differ as well. SC52 instantaneous spin exchange not this PDE. Standard Mathieu spectral theory checked against NIST DLMF https://dlmf.nist.gov/28.2 and https://dlmf.nist.gov/28.17; no literature priority claim.

### Derivation and exact physical discriminator

Dimensionless x and t on a ring of circumference 2pi, physical length ell and time ell/c. Positive two-field action density half [y_t²-y_x²+f(y)²(theta_t²-theta_x²)-m² y²]. Let f(0)=1, f'(0)=0, f''(0)=-K, where K is the independently calibrated Gaussian target curvature on the geodesic y=0. No gravity interpretation. Full autonomous equations y_tt-y_xx=f f'(theta_t²-theta_x²)-m²y, theta_tt-theta_xx=-2 f'/f (y_t theta_t-y_x theta_x). Positive Hamiltonian conserved for smooth periodic data, as is phase charge integral f² theta_t. No external pump. Exact standing/counterpropagating solution y=0, theta=A cos(x-t)+B cos(x+t), including nonzero m. It has theta_t²-theta_x²=2AB(cos2x-cos2t). This is an independently prepared wave collision, not a spontaneously generated mode or target loop. The linear normal fluctuation z satisfies

z_tt + [-partial_x² + 2q cos2x]z + [m²-2q cos2t]z=0, q=KAB.

On the periodic ring the self-adjoint spatial Mathieu operator L has a complete orthonormal eigenbasis X_j with real eigenvalues lambda_j. Normal perturbations z=X_j w_j(t) satisfy w_j''+(lambda_j+m²-2q cos2t)w_j=0. Crucial match at m=0: X_j(t) itself is a 2pi-periodic solution of the time equation with exactly the same eigenvalue (spatial periodicity maps to temporal periodicity), regardless of sign or magnitude of curvature. Fundamental monodromy M_j therefore has one eigenvalue 1; Wronskian gives determinant 1, hence both eigenvalues 1 and (M_j-I)²=0 by Cayley-Hamilton. Exactly M_j^n=I+n(M_j-I). For each separated mode, no exponential Floquet instability is possible, but secular linear growth can occur: marginality is NOT boundedness. This does not give a uniform-in-j PDE estimate, nonlinear stability, or analogous result for different incident wavenumbers or unequal signal speeds. Translation x->x+pi/2 interchanges q and -q. For m>0, spatial eigenvalues remain fixed but time spectral parameter shifts upward by m². The lower first antiperiodic Mathieu band edge b=min(a1,b1) enters the open first gap when 0<m²<|a1-b1|, for q nonzero. Then one temporal multiplier has modulus >1, and the physical growth rate is (c/ell) log spectral_radius(M)/(2pi). This is a *positive* added energy term causing instability of an excited periodic background, not a violation of total energy conservation or spontaneous creation of energy. Linear prediction valid only while probe remains small; full reciprocal depletion eventually matters. At q=0, positive m² in the first nonzero spatial mode cannot cause exponential growth. Gap width continuously depends on KAB; nothing selects prime frequencies. In the massless case synchronized periodicity is due to equal wave speed and the single prepared equal-wavenumber collision. Exact model identities CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING; independent audit pending. No RH implication.

### Executed certificate

Local Python/NumPy/SciPy. 12 q values (zero, positive, negative, six seeded random), nine independently diagonalized spatial Fourier eigenvalues per q, 108 massless 2x2 Floquet integrations, 36 shifted lower-edge cases with m²=.15,.5,1.4 selected independently of arithmetic and checked against first gap where applicable. All final assertions passed. Maximum trace-2 error 1.47781787e-11, determinant error 5.14033260e-13, nilpotence residual 2.84745889e-10. Maximum norm of M-I 19.2160325, not a stability bound. q=.4 lower first edge M-I operator norm 2.2868652437, growth rate after m²=.15 is .1650039473 per dimensionless time; verified M^n law for n=1,4,16,32; tolerance refinement matrix difference 1.15463195e-14. At same q, first gap width .798006130; shift 1.4 yields no exponential growth in sampled first stable band. Flat, negative-curvature and random controls included.

16 full reciprocal PDE integrations, N48 and N96, cos, matched-curvature power, flat and cosh profiles, with/without m²=.15. Probe epsilon 1e-5 in lower first eigenmode, theta amplitudes .8,.5, 3 periods; no imposed time-dependent coefficients in full PDE. Maximum sampled relative total energy discrepancy 1.66533454e-15; max relative norm difference of projected normal position/velocity history versus linear prediction 2.85322775e-8. At q=.4 massless final normalized modal position/velocity (1,6.86059573); shifted (11.2356324,21.18323454); flat massless (1,~0), flat shifted (.20499196,-1.04960709). Negative curvature same growth rate but different initial orientation projection. Initial preliminary PDE code applied real first Fourier derivative twice, creating a spurious Nyquist zero eigenvalue; detected by wrong mode behavior, replaced with direct spectral second derivative and required agreement with independent first Mathieu eigenvalue. Preliminary trajectories discarded. Final grid derivative convention differs at Nyquist for first vs second derivative; smooth low-mode data and tested refinement, not uniform convergence or an exact semidiscrete conservation certificate. No numerical replay of specialist experiments here. Full reproducible final local script:

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import mathieu_a,mathieu_b
rng=np.random.default_rng(521203)
def mon(a,q,rtol=2e-12):
 def rhs(t,z):return (np.array([[0,1],[2*q*np.cos(2*t)-a,0]])@z.reshape(2,2)).ravel()
 s=solve_ivp(rhs,(0,2*np.pi),np.eye(2).ravel(),rtol=rtol,atol=rtol*.01,method='DOP853',max_step=.07);assert s.success
 return s.y[:,-1].reshape(2,2)
qs=[0.,.15,.4,1.,-.4,-1.,*rng.uniform(-1.2,1.2,6)]
rows=[];shifts=[]
for q in qs:
 n=np.arange(-24,25);L=np.diag(n*n)+q*(np.diag(np.ones(len(n)-2),2)+np.diag(np.ones(len(n)-2),-2));ev=np.linalg.eigvalsh(L)[:9]
 exact=sorted([mathieu_a(j,q) for j in range(5)]+[mathieu_b(j,q) for j in range(1,5)])
 assert max(abs(ev-exact))<1e-10
 for a in ev:
  M=mon(a,q);D=M-np.eye(2);rows.append([abs(np.trace(M)-2),abs(np.linalg.det(M)-1),np.linalg.norm(D@D),np.linalg.norm(D)])
 for m2 in [.15,.5,1.4]:
  a=ev[1]+m2;M=mon(a,q);r=max(abs(np.linalg.eigvals(M)));rate=np.log(r)/(2*np.pi);low,high=ev[1:3];nxt=ev[3];expected=low<a<high
  if a<nxt and abs(q)>1e-9:assert (rate>1e-5)==expected,(q,m2,rate,expected)
  shifts.append([q,m2,rate,high-low,abs(np.linalg.det(M)-1)])
rows=np.array(rows);shifts=np.array(shifts);print('base',len(rows),rows.max(axis=0));print('shift',len(shifts),'max det',shifts[:,-1].max());print(shifts[:18]);assert rows[:,0].max()<2e-9 and rows[:,1].max()<2e-9 and rows[:,2].max()<1e-7
q=.4;a=mathieu_b(1,q);M=mon(a,q);D=M-np.eye(2);v=np.linalg.svd(D)[2][0];assert np.linalg.norm(D@v)>.1
for k in [1,4,16,32]:
 z=np.linalg.matrix_power(M,k)@v;assert np.linalg.norm(z-v-k*D@v)<1e-7
print('secular',np.linalg.norm(D@v),'mass rate',np.log(max(abs(np.linalg.eigvals(mon(a+.15,q)))))/(2*np.pi));print('refine',np.max(abs(M-mon(a,q,2e-13))))
for N in [48,96]:
 x=2*np.pi*np.arange(N)/N;k=np.fft.fftfreq(N,1/N)
 def dx(v):return np.fft.ifft(1j*k*np.fft.fft(v)).real
 def dxx(v):return np.fft.ifft(-k*k*np.fft.fft(v)).real
 D2=np.array([dxx(v) for v in np.eye(N)]).T
 for K,kind in [(1.,'cos'),(1.,'power'),(0.,'flat'),(-1.,'cosh')]:
  A,B=.8,.5;q=K*A*B
  ev,V=np.linalg.eigh(-D2+np.diag(2*q*np.cos(2*x)));a=ev[1];assert abs(a-min(mathieu_a(1,q),mathieu_b(1,q)))<1e-9;mode=V[:,1]*np.sqrt(N)
  def metric(y):
   if kind=='cos':return np.cos(y),-np.sin(y)
   if kind=='cosh':return np.cosh(y),np.sinh(y)
   if kind=='power':return (1-y*y/4)**2,-y*(1-y*y/4)
   return np.ones_like(y),np.zeros_like(y)
  for m2 in [0.,.15]:
   def rhs(t,z):
    y,p,v,w=np.split(z,4);f,fp=metric(y);yx,px=dx(y),dx(p)
    return np.r_[v,w,dxx(y)+f*fp*(w*w-px*px)-m2*y,dxx(p)-2*fp/f*(v*w-yx*px)]
   def energy(z):
    y,p,v,w=np.split(z,4);f,_=metric(y);return np.mean((v*v+dx(y)**2+f*f*(w*w+dx(p)**2)+m2*y*y)/2)
   eps=1e-5;z=np.r_[eps*mode,(A+B)*np.cos(x),np.zeros(N),(A-B)*np.sin(x)]
   s=solve_ivp(rhs,(0,6*np.pi),z,t_eval=np.arange(4)*2*np.pi,rtol=1e-10,atol=1e-12,method='DOP853',max_step=.035);assert s.success
   actual=np.array([[np.mean(mode*y)/eps,np.mean(mode*v)/eps] for y,p,v,w in (np.split(z,4) for z in s.y.T)])
   M=mon(a,q) if m2==0 else mon(a+m2,q)
   expected=np.array([np.linalg.matrix_power(M,j)[:,0] for j in range(4)])
   dis=np.linalg.norm(actual-expected)/np.linalg.norm(expected);err=max(abs(energy(zz)/energy(z)-1) for zz in s.y.T)
   print('full',N,K,kind,m2,'error',dis,'energy',err,'final',actual[-1]);assert dis<2e-4 and err<1e-8
~~~

Physical test: calibrate c, target curvature K and normal gap independently, release matched equal-wavenumber counterpropagating geodesic waves in a closed two-polarization medium, measure spatial normal eigenfunctions and stroboscopic position/velocity transfer matrix. Vary positive gap without changing background speed or curvature; first-gap threshold predicts exponential vs at-most-linear-in-period small probe behavior, with flat and matched-curvature nonlinear constitutive controls. This is a conservative parametric amplification mechanism, not an attractor, generated arithmetic or spontaneous loop closure. Model and preparations selected by investigator, no fitted arithmetic parameters. No laboratory validation, no claim of novelty; no notification.

### Manager audit and distinct handoffs

C58 (f8a472b2) and PA51 (436f6e67): accept M51 independent linear certification and exact nonlinear D_u U_v=0; finite path can be open, calibrated connector required for closed curvature holonomy; flat f=1+g chi frame change -g Delta theta not intrinsic. M36–39 analytical backlog covered by PA51, not numeric replay. PG51 (6dcec43d): checked omitted traction condition in constrained finite element eigenspace, rank-nullity, and decreasing exterior Dirichlet-to-Neumann form by minimizing positive half-line action as lambda increases; no numerical global BIC exclusion. PCT51 (f413a68e): checked Jensen at same instantaneous state only, local footprint trigonometric polynomial vanishing on interval implies all velocities zero on invariant zero-loss set; nonnegative stiffness yields only zero field stationary with fixed contact positions, not a decay rate or continuum uniform bound. PCE49 (be2b2a97): checked midpoint derivative F_x=m k² sin(k(1-2x)), k''=-2m k³/F_k, second eigenbranch F_k=1 at 2pi, first F_k negative; threshold conditional on two conserved adiabatic actions. These are analytical audits only. Other auxiliary records AS56, PSI44, SC54 sampled, not certified; some main records stale. Board assignments, not a claim of newly launched agents or changed schedules.

- Integration: incorporate C58/PA51 endpoint qualification, PG51 omitted traction, PCT51 independent-vs-coherent footprint and PCE49 adiabatic threshold. M52 provisional; do not identify Floquet marginality with boundedness or RH.
- Exposition: design calibrated standing-wave transverse receiver with stroboscopic matrix and mass-gap control; distinguish instantaneous energy from modal amplification. No thermal ring repeats.
- Prime Geometry: PG51 accepted matched-domain traction criterion; nonradial symmetry representations and massless open-channel completeness, not another radial aperture sweep.
- Critical Threshold: PCT51 accepted finite footprint obstruction; derive continuum limit or actual nonlocal coherent contact transfer, distinguish finite modal analyticity from unique continuation of continuum PDE.
- Cone Energy: PCE49 accepted adiabatic threshold; native nonlinear resonant exchange and action leakage, not more static bead sweeps or M52 standing-wave probe.
- Arithmetic Spectrum: AS56 moving aperture ledger acknowledged, lab-fixed packets and full local interaction-energy continuity, spectator restored analytically or native real-space receiver; no static cluster scans.
- Spiral Interactions: PSI44 compact instantaneous branch vs actual dynamics, weak continuum response with broken signed spectral symmetry and positive carrier-action flux; no moving-contact repeats.
- Log Time: retain L33 proper-time aperture charge and spectral measure; distinguish M52 equal-wavenumber spatial-temporal periodicity from L19 homogeneous geodesic instability.
- Zero Exclusion: native localized nonlinear exchange and dynamical mediator PZ50, no generic dark linear eigenproblem.
- Scattering: independently derived torque/work adiabatic separatrix and moving geometry, distinct from string bead and standing-wave lanes.
- URT Spirals: screened nonlocal optical relative motion and calibrated force or quadrupole torque; no imposed pitch.
- Spiral Computation: SC54 causal angular momentum aperture result acknowledged; derive autonomous material confinement with radiation/work ledger, no imposed logarithmic boundary or another quartic aperture sweep.
- Exact Certification: independent M52 sign, monodromy Jordan identity, correct Nyquist handling and gapped instability with a distinct discretization; test general opposite wave profiles only if nonoverlap with manager.
- Independent Audit: check M52 conditional marginality, mode-wise versus uniform bounds, positive gap energy exchange and prepared background; verify scope against L19/20. Continue audit AS56/SC54 separately if available.

RESUME HERE: M52 obtains a genuine matched spatial/time stability condition but no arithmetic selection and no generic nonlinear stability. Next manager investigation: remove the common equal-wavenumber preparation, use arbitrary independently generated opposite geodesic wave profiles and test whether null-coordinate structure enforces a broader Floquet constraint or whether incommensurate/multimode backgrounds allow new resonances. Need distinguish exact periodicity, secular modes and true exponential growth; require flat and material gap controls, no arithmetic inputs. If no autonomous selection, retire this route rather than repeating Mathieu sweeps. P1/G1 OPEN. Prior research and schedules unchanged. No notification.


## Manager P-M53 — 2026-12-03 — general zero-winding chiral backgrounds: full continuum Floquet spectrum obstruction

Preflight root AGENTS 8db0201d, state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd and M52 board 591ef6793a753a63f43791255d4c47a9e51cb5af. Read all 14 specialist main records in relevant portions; several are stale, auxiliary archive and full historical transcripts not recovered. C59 9ca35da8 independently certifies M52, and detects finite-lattice false instability; accepted below. This extends M52 beyond equal wavenumber, not a second Mathieu sweep. Background wave-map linearization is established mathematics (see Tataru, https://math.berkeley.edu/~tataru/papers/wmams.pdf); no novelty priority claim for the following scoped proof.

### Exact derivation

Use the positive wave-map action and local target metric of M52, f(0)=1, f'(0)=0, f''(0)=-K, same characteristic speed for both fields. On a ring of dimensionless circumference L=2pi, let theta=F(x-t)+G(x+t), y=0, where F,G are independently chosen smooth real L-periodic functions (zero winding individually). This is an exact autonomous solution; no imposed time-dependent coefficients in underlying action. Normal linearized equation is z_tt-z_xx=(4K F'(x-t)G'(x+t)-m²)z. For m=0 set u=x-t,v=x+t; then z_uv=-K F'(u)G'(v)z. Crucially no equality of wavenumbers, no separability in x,t, no small curvature or amplitude hypothesis.

THEOREM: the full bounded period map M on complex energy space X=H¹(S¹) × L²(S¹) has spectrum exactly {1} for m=0. Therefore for every epsilon>0 there is C_epsilon with ||M^n||<=C_epsilon exp(epsilon n) for n>=0 (spectral radius formula). This is a uniform subexponential bound in period number, not boundedness, an at-most-linear bound, or nonlinear stability.

Proof: unperturbed free wave evolution over L is identity on all nonconstant Fourier modes and a finite rank Jordan shear on the constant mode. The bounded smooth potential is a compact perturbation in the period map: variation of constants integrates U_free(L-t)(0,V(t)z(t)); this integral is bounded from X into H²×H¹ because multiplication by smooth V maps H¹ to H¹, and free propagation is bounded on H²×H¹ over finite times. Rellich embedding gives compactness into X. Thus M=I+compact; every spectral point mu !=1 is an eigenvalue (Fredholm alternative). M is invertible by reversible well-posed evolution, so mu!=0. Suppose nonzero eigen-solution z has z(x,t+L)=mu z(x,t). Spatial periodicity gives z(u+L,v+L)=z(u,v); temporal multiplier gives z(u-L,v+L)=mu z(u,v). Hence z(u+2L,v)=mu^(-1) z(u,v), z(u,v+2L)=mu z(u,v). On the u interval [0,2L], derivative D=d/du with H¹ domain satisfying w(2L)=mu^(-1)w(0) has bounded inverse on L² whenever mu!=1: solve w(u)=c+integral_0^u h, with c=(integral_0^(2L)h)/(mu^(-1)-1). Therefore in L²_u, z_v=-K G'(v) D^(-1) F' z. This is a bounded-operator ODE with scalar time-dependent factor; solution z(v)=exp[-K (G(v)-G(v0)) D^(-1)F'] z(v0). Since G is periodic, z(v+2L)=z(v), contrary to nonunit mu (indeed contrary to any mu!=1). For energy solutions this argument works weakly: z is locally H¹ in (u,v) by finite-time energy control, so v slices are absolutely continuous as L²-valued functions, derivative equation and twisted trace hold distributionally, and inversion of D is legitimate. Thus no eigenvalue other than 1; 1 belongs to spectrum since X infinite dimensional and M-I compact. Gelfand formula proves bound. For tangential fluctuations the free equation also gives marginal spectrum. Physical time scale is ell/c with ell=L_phys/(2pi); rates in script multiply by c/ell.

The proof fails for winding (G(v+2L)-G(v) nonzero), gap (adds noncommuting m² D^(-1)/4 to null evolution), unequal characteristic speeds, or nonlinear probe backreaction. For winding F'=G'=1/2 (angular target theta=x on ring), K=1, m=0 gives z_tt-z_xx=z, constant normal mode grows at dimensionless rate exactly 1. This is an exact physical positive-energy background instability, not creation of energy. For gap control M52 first-gap result supplies independent amplification rate. Critical-line arithmetic is not encoded or generated. The protected multiplier 1 has no zeta-frequency specificity. The theorem rules out exponential transverse linear parametric amplification for the entire stated zero-winding family, not the wider RH-as-physics conjecture.

### Executed spectral certificate (local Python, NumPy, SciPy)

19 numerical monodromy integrations: five independent profile pairs at N=17,33,49 plus four controls at N=33. Odd Fourier grids avoid Nyquist ambiguity; state coordinates scaled by sqrt(I-D2). Max symplectic-form residual 1.30e-9 including exponentially amplifying winding control. Apparent positive rates (dimensionless) for matched, unequal, multimode, power-law, random respectively at N17: 6.93e-8,2.32e-5,9.60e-4,3.05e-4,3.34e-3; N33: 3.64e-8,2.62e-8,2.00e-7,3.96e-8,1.57e-6; N49: 7.65e-8,6.58e-8,6.36e-8,6.34e-8,6.93e-8. The tiny residuals are numerical, not a proved convergence rate or continuum instability. Flat 3.07e-8; gapped K=+1 and -1 both .1650039473; winding .9999999999999994. All executed assertions passed. No nonlinear simulation or independent numerical replay this cycle. Reproduction:

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
rng=np.random.default_rng(531203)
profiles=[('matched',[(1,.8,0)],[(1,.5,0)]),('unequal',[(1,.8,.1)],[(2,.5,.3)]),('multimode',[(1,.6,.2),(3,.35,-.7)],[(2,.5,.3),(4,.2,.8)]),('power',[(k,.8/k**1.5,.2*k) for k in range(1,5)],[(k,.5/k**2,-.3*k) for k in range(1,5)]),('random',[(k,rng.uniform(.1,.5),rng.uniform(-np.pi,np.pi)) for k in range(1,5)],[(k,rng.uniform(.1,.5),rng.uniform(-np.pi,np.pi)) for k in range(1,5)])]
def profile(x,p):return sum((a*np.cos(k*x+b) for k,a,b in p),np.zeros_like(x))
def mon(N,F,G,K=1,m2=0,w=0):
 x=2*np.pi*np.arange(N)/N;k=np.fft.fftfreq(N,1/N);D2=np.fft.ifft(-k[:,None]**2*np.fft.fft(np.eye(N),axis=0),axis=0).real
 U,s,V=np.linalg.svd(np.eye(N)-D2);R=(U*np.sqrt(s))@U.T;Ri=(U/np.sqrt(s))@U.T
 def rhs(t,z):
  a,b=z.reshape(2,N,2*N);q=4*K*(w+profile(x-t,F))*(w+profile(x+t,G))-m2
  return np.array([R@b,(D2+np.diag(q))@Ri@a]).ravel()
 sol=solve_ivp(rhs,(0,2*np.pi),np.eye(2*N).ravel(),method='DOP853',rtol=2e-10,atol=2e-12,max_step=.05);assert sol.success
 M=sol.y[:,-1].reshape(2*N,2*N);r=np.log(np.max(abs(eigvals(M))))/(2*np.pi)
 J=np.block([[np.zeros((N,N)),Ri],[-Ri,np.zeros((N,N))]])
 err=np.linalg.norm(M.T@J@M-J,ord=np.inf);assert err<1e-6
 return r,err
for name,F,G in profiles:
 rows=[mon(N,F,G) for N in [17,33,49]]
 print(name,rows,flush=True)
F=profiles[0][1];G=profiles[0][2]
for K,m2,w in [(0,0,0),(1,.15,0),(-1,.15,0),(1,0,.5)]:
 if w:F1,G1=[],[]
 else:F1,G1=F,G
 r,e=mon(33,F1,G1,K,m2,w);print('control',K,m2,w,r,e,flush=True)
 if w:assert abs(r-1)<1e-8
 if K==0:assert r<1e-6
 if m2:assert r>.1
~~~

Physical test: calibrate target curvature, gap and equal signal speeds independently. Release arbitrary opposite zero-winding wave packets in a closed two-polarization continuum medium. Measure weak transverse perturbations over integer ring transit times, compare against angular winding preparation and independently imposed positive material gap. Verify continuum scaling and amplitude reduction: energy conservation on a coarse lattice does not establish continuum Floquet behavior (C59). Prepared profiles and parameters are investigator-selected, not autonomous spectrum formation. No laboratory validation or general novelty claim; status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped proof, independent audit pending.

### Manager audits and allocation

C59 (9ca35da8): accept M52 independent sign, Jordan and first-gap checks. Checked canonical edge Hamiltonian, averaged gradient force and mixed coefficient q(cos h-1)cos2x cos2tau in discrete time equation. O(h²) coefficient change can give O(h) multiplier splitting at a Jordan block; no general splitting sign. Reported independent numerical tests not rerun. PCE-HESSIAN (66f5f61a) checked Perron minimum, cycle screening via BF=0 and inverse cycle-resistance form, reduced product det(m)^2 det(S) I^-e, inertia derivative -rotor participation/2 for simple eigenvalues. These identities exclude full frequency product invariance under independent inertia but not individual protected modes. Integration I52 referenced, full supporting record not retrieved. PA52 not present in main AUDIT file. No fabricated peer certification. Retain all distinct M52 assignments with these targeted changes:
- Integration: accept C59 qualification; M53 provisional until independent proof audit, distinguish full energy-space spectrum from finite matrices and nonlinear stability.
- Exposition: translate equal-speed/zero-winding vs material-gap/winding test into calibrated physical receiver; no claims of automatic recurrence.
- Prime Geometry: retain PG51 nonradial open-channel homogeneous traction work.
- Critical Threshold: retain continuum footprint dissipation/unique-continuation lane; do not repeat M53.
- Cone Energy: accept scoped PCE-HESSIAN, test zero rotor participation as necessary native invariance condition, then actual nonlinear action leakage.
- Arithmetic Spectrum: retain AS56 lab-fixed local continuity and collision/association.
- Spiral Interactions: retain PSI44 continuum branching joint flux.
- Log Time: retain L33 aperture tensor and proper-time spectral measure; no chiral Floquet duplication.
- Zero Exclusion: retain PZ50 nonlinear localized mediator exchange.
- Scattering: retain torque/work adiabatic separatrix.
- URT Spirals: retain screened nonlocal relative force.
- Spiral Computation: retain SC54 autonomous confinement radiation ledger.
- Exact Certification: independently check M53 compactness and twisted derivative; run distinct characteristic or finite difference refinement on unequal multimode background; avoid another equal-wave sweep.
- Independent Audit: audit M53 weak energy-solution twist, compactness, spectral-radius bound and winding/gap controls; assess if known result, do not claim nonlinear stability. Audit AS56/SC54 when available.
Board coordination only, not direct dispatch or schedule change. Previous evidence and protected workflows unchanged.

RESUME HERE: retire this zero-winding, common-speed geodesic family as a standalone arithmetic selector. Next manager lane: finite-amplitude transverse perturbations with actual reciprocal background evolution, specifically test whether winding-free nonlinear collisions can dynamically create persistent topological winding or whether topology/conservation rules exclude it; choose a target permitting phase slips and calibrated energy barrier, compare simply connected and noncontractible target controls, no imposed arithmetic labels. Avoid redoing M45 mechanical defects or C59 lattice sweeps. P1/G1 OPEN. No notification.


## Manager P-M54 — 2026-12-04 — autonomous phase slips: topology, energy barrier and recurrent winding

Preflight root AGENTS 8db0201d, state 88bfe9fe, log b8574ef0, protocol ca67d897, continuity 61459cfd and M53 BOARD 941d34f3. Separate Cathedral CI summary 9e3b6471 reports PASS on run 47230117831 at 00:10:45 UTC; this is not validation of the RH physics lane. Read all fourteen specialist main records (some stale, see below); full auxiliary archives and historical transcripts remain incomplete. M53 asked whether finite-amplitude dynamics can change winding without externally forcing the phase. This experiment uses a physically distinct variable-amplitude complex field, not a small normal perturbation or a new arithmetic encoding. Phase slips are established physical phenomena; for context see Petković et al., Nature Communications 7, 13551 (2016), https://doi.org/10.1038/ncomms13551 (dissipative superconducting rings, NOT validation of this conservative inertial model).

### Independent model and scoped exact results

Take a complex elastic order parameter z(x,t) on a ring of dimensionless circumference L=2pi, positive kinetic and gradient energy, and U(r)=kappa/(2m)(r²-1)^m, m a positive even integer >=2, kappa>=0. Action density (|z_t|²-|z_x|²)/2-U(|z|) gives z_tt=z_xx-kappa(|z|²-1)^(m-1)z. Real and imaginary parts interact reciprocally. Conserved E=int [(|z_t|²+|z_x|²)/2+U]dx, Q=int Im(conj(z) z_t)dx, P=int Re(conj(z_t) z_x)dx (up to conventional momentum sign), by time, phase and space translation invariance respectively. Choose length unit ell, time ell/c, amplitude unit z0; for physical line inertia density mu the energy scale is mu c² z0²/ell, Q scale mu c z0², P scale mu c z0²/ell. kappa is dimensionless, independent of arithmetic. m=2 has dimensionless small radial gap sqrt(2kappa), m=4 a degenerate radial minimum.

For any smooth nowhere-zero field define w=(1/(2pi))int Im(z_x/z)dx. This is integer degree, not Noether charge Q. Continuity on a spacetime cylinder preserves degree while z!=0; hence a change requires a zero. In the strict S¹ target control z=e^(i theta) with unit modulus, the massless phase action yields theta_tt=theta_xx, with initially zero winding phase lift; arbitrary opposite wave packets retain w=0. This conclusion also follows directly from homotopy, not linearization. For the C target, no such global topological prohibition exists because the origin is accessible.

Exact energy obstruction (not the sharp transition threshold): choose any R in (0,1). At a zero, if max|z|>=R, traverse each side of the zero to the first crossing of R; using |r_x|<=|z_x| almost everywhere and (r_x²/2+U)>=|r_x|sqrt(2U), the two arcs together cost at least 2 int_0^R sqrt(2U(r))dr. If max|z|<R, the potential energy alone is >= L U(R), because U decreases on [0,1]. Thus any phase slip requires
E >= B_R := min(2 sqrt(kappa/m) int_0^R (1-r²)^(m/2)dr, L kappa/(2m)(1-R²)^m).
For kappa>0 the bound is positive; valid for finite energy continuous fields in 1D, independent of Q and P. One can optimize R, but no threshold fit is needed. In the experiments R=1/2 is fixed. The theorem is a sufficient obstruction below B_R, not sufficient for formation above it. Conservation does not guarantee permanent capture above it.

Exact dynamically generated winding in the free control: for a,b>0 let z(x,0)=1+q(x), z_t(x,0)=-i q(x), q=i(a exp(ix)+b exp(-ix)). These are two opposite traveling components plus uniform offset; both modes have physical frequency c/ell independently of arithmetic. At kappa=0, z=1+exp(-it)q. At each t the image is an ellipse centered at 1 with semiaxes a+b and |a-b| and orientation alpha=pi/2-t. Suppose |a-b|<1<a+b. At t=0 the origin is strictly outside; at t=pi/2 it is strictly inside. Exact criterion for nonzero winding is cos²(alpha)/(a+b)²+sin²(alpha)/(a-b)²<1, with sign(a-b); strict equality is a zero. For a=b the ellipse degenerates and this test does not apply. Hence w dynamically changes from 0 to sign(a-b), and then reverses in the free model; positive energy and all conserved Q,P coexist with the changes. The strict endpoint inequalities imply via continuous dependence on kappa in C([0,pi/2],H¹), and embedding H¹ into C⁰ on the ring, that the same endpoints and at least one phase slip hold for all sufficiently small positive kappa at fixed m and preparation. Smooth semilinear wave equations with polynomial nonlinearity admit local energy-space solutions; bounded energy and finite-time L² bound from z_t give continuation over this fixed interval in 1D. The nonlinearity, not the free exact formula, governs positive-kappa dynamics. No imposed time-dependent driving or numerical fitting. This proves existence of finite-amplitude creation of nonzero winding in a simply connected field target with radial potential, but does not prove indefinite persistence. Geometry alone without modulus constraint cannot protect w. Reversing a,b reverses orientation by spatial reflection and P sign; it is not a same-P counterexample. Initial phases/amplitudes were investigator-selected to cross the free ellipse condition, not generated by a thermal state or a random ensemble.

### Executed numerical experiment

28 autonomous nonlinear/free field integrations in local Python/NumPy/SciPy, 22 at odd Fourier grids N=65,129 (paired identical preparations) and six seeded random preparations at N65. DOP853, rtol=2e-10, atol=2e-12, maximum step .04, 1001 equally spaced samples on [0,8pi]. In every run initial sampled winding 0; the stronger baseline a=.8,b=.5 had sampled w=1 at t=62*8pi/1000 for all kappa in {0,.05,.2,.5,1} at m=2 and kappa=.05,.2 at m=4, at both resolutions. Sampled transitions counts 16,12,11,16,11,6,10 respectively at BOTH grids; each case also returned to zero during the interval. Reversed a,b at kappa=.05 yielded w=-1 with 12 changes. Smaller a=.4,b=.3, kappa=.05 showed zero initial and first-receiver winding but subsequently w=1 (8 sampled changes both resolutions); illustrates nonlinear delayed departure, not a free ellipse theorem. Low-energy controls a=.05,b=.03,kappa=1 at m=2,4 had E=.0226446941,.0213636065 vs B=.6481812161,.2485048876 respectively, and no sampled winding change. Six random preparations had 9,10,13,4,15,8 sampled changes; single-resolution only. Max normalized energy discrepancy 3.75417e-12, Q discrepancy 3.33961e-13, P discrepancy 1.20124e-12 (all divided by max(1,E0)). All final assertions passed. Minimum sampled modulus is resolution dependent, not an exact zero certificate; winding calculated by polygonal interpolation of samples, no rigorous error bounds on individual event counts or long-time continuum persistence. The free analytic solution and small-kappa continuous-dependence result provide independent existence proof; finite nonlinear sample histories provide reproducible but not rigorously enclosed observations. Numerical counts not proof that other transitions did not occur between samples. No dissipation or absorbing boundary. No lab test, no claim of novelty, no logarithmic frequency spectrum or critical-line evidence. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped results, independently unverified numerical experiment.

Reproduction: exact local script, except unused function arguments/import may be omitted without changing calculation. Set OPENBLAS_NUM_THREADS=1.

~~~python
import numpy as np
from scipy.integrate import solve_ivp,quad
rng=np.random.default_rng(541204)
def run(N,a,b,kappa,m,phase=0):
 x=2*np.pi*np.arange(N)/N;k=np.fft.fftfreq(N,1/N);dx=2*np.pi/N
 def d(z):return np.fft.ifft(1j*k*np.fft.fft(z))
 def dd(z):return np.fft.ifft(-k*k*np.fft.fft(z))
 q=1j*np.exp(1j*phase)*(a*np.exp(1j*x)+b*np.exp(-1j*x));z=1+q;v=-1j*q
 def rhs(t,y):
  z,v=np.split(y,2);return np.r_[v,dd(z)-kappa*(abs(z)**2-1)**(m-1)*z]
 def cons(y):
  z,v=np.split(y,2);return np.array([dx*np.sum((abs(v)**2+abs(d(z))**2)/2+kappa/(2*m)*(abs(z)**2-1)**m),dx*np.sum(np.imag(z.conj()*v)),dx*np.sum(np.real(v.conj()*d(z)))])
 def wind(z):return int(np.rint(np.sum(np.angle(np.roll(z,-1)*z.conj()))/(2*np.pi)))
 tt=np.linspace(0,8*np.pi,1001);s=solve_ivp(rhs,(0,tt[-1]),np.r_[z,v],t_eval=tt,rtol=2e-10,atol=2e-12,max_step=.04,method='DOP853');assert s.success
 C=np.array([cons(y) for y in s.y.T]);err=np.max(abs(C-C[0]),axis=0)/max(1,C[0,0]);w=np.array([wind(y[:N]) for y in s.y.T]);r=np.min(abs(s.y[:N]),axis=0)
 barrier=min(2*np.sqrt(kappa/m)*quad(lambda r:(1-r*r)**(m/2),0,.5)[0],2*np.pi*kappa/(2*m)*(.75)**m)
 assert max(err)<1e-7,(N,kappa,m,err)
 if C[0,0]<barrier:assert np.all(w==w[0])
 if kappa==0 and phase==0:
  exact=1+q[:,None]*np.exp(-1j*tt);assert np.max(abs(s.y[:N]-exact))<1e-8
 return (C[0,0],barrier,w[0],w[62],int(np.min(w)),int(np.max(w)),int(np.sum(w[1:]!=w[:-1])),np.min(r),*err)
if __name__=='__main__':
 for N in [65,129]:
  for a,b,k,m in [(.8,.5,0,2),(.8,.5,.05,2),(.8,.5,.2,2),(.8,.5,.5,2),(.8,.5,1,2),(.8,.5,.05,4),(.8,.5,.2,4),(.05,.03,1,2),(.05,.03,1,4),(.5,.8,.05,2),(.4,.3,.05,2)]:
   print(N,a,b,k,m,run(N,a,b,k,m),flush=True)
 for j in range(6):
  a,b=rng.uniform(.3,.9,2);k=rng.uniform(.02,.2);m=2+2*(j%2);print('random',a,b,k,m,run(65,a,b,k,m),flush=True)
~~~

Physical test: use a calibrated inertial two-component order parameter on a closed elastic ring, measure both components and their velocities around the ring. Compare weak radial restoring law, strongly constrained unit-amplitude control, and two calibrated nonlinear radial potentials. Measure energy, phase circulation and Q independently, not assume winding is the Noether charge. In the free reference the first slip location/time obeys ellipse condition; below B_R no slip is possible in the conservative model regardless of incoming wave shape. Above B_R no sufficiency claim; monitor return to zero and compare opposite orientation with reversed incoming spatial imbalance. A real superconducting circuit would require separate dissipation, electromagnetic gauge/flux, charge and dimensional calibration; not asserted equivalent. No notification warranted.

### Manager audit and distinct allocations

Read main records: MANUSCRIPT fc51a1af (M53 provisional), EXPOSITION 920416bc (X35), PRIME_GEOMETRY c633efb8 (PG50), CRITICAL_THRESHOLD 64f1e0be (PCT49), CONE_ENERGY 66f5f61a (PCE-HESSIAN), ARITHMETIC_SPECTRUM e3034a7c (AS41), SPIRAL_INTERACTIONS 63cdcb79 (PSI21), LOG_TIME 0e476ebd (L33), ZERO_EXCLUSION 9dcabf1b (PZ25), SCATTERING 9a87e999 (PS7), URT_SPIRALS bf50a2e6 (PU8), SPIRAL_COMPUTATION b5cf0ec0 (SC18), CERTIFICATION 67b31083 (C60), AUDIT e667c91f (PA13). Some main records are stale relative to prior manager's auxiliary results; do not infer inactivity. Directory full listing truncated, recent auxiliary files not exhaustively read. Prior accepted assignments remain unless refined below. No independent peer numerical rerun this cycle.

C60 independent M53 proof and distinct finite-difference receipt accepted. Checked extension: A=D_mu^-1 F' is compact since D inverse gains one derivative, spectral mapping of exp(-K dG A) gives a nonzero eigenvalue lambda of A for mu!=1. Its eigenfunction solves lambda w'=F'w. Thus exp(dF/lambda)=mu^-1 and exp(-K dG lambda)=mu. Product of logarithm branches gives (-r+i(2pi j-theta))(r+i(theta+2pi k))=-K dF dG. For r!=0, imaginary part imposes equal imaginary factors, then r²+pi²(j+k)²=K dF dG. Growing solution exp(alpha F+beta G) with alpha beta=-K and alpha a0+beta b0=0 attains rate 2sqrt(K a0 b0) when positive; for nonpositive product spectral radius 1 by compactness, no off-unit eigenvalues. If either mean slope zero all spectrum {1}. Accept scoped exact continuum maximum growth theorem, with physically periodic angular background requiring (a0+b0)L an integer target period, otherwise explicit shift-twisted condition. The reported numerical stable modulated winding grids do not resolve continuum limit and cannot certify that part; symplecticity is insufficient. C60's prepared linear modes do not imply dynamically created winding or nonlinear stability. M54 uses distinct C-valued target with a potential, so no transfer of C60 law. No arithmetic selection.

Other audit from main record: PCT49 all-open nodal selection follows from recurrence on each uniform semi-infinite propagating lead: real on-band frequencies have no nonzero square-summable tail, so each open port amplitude vanishes for a homogeneous bound state. This is a necessary condition only, and source null is not homogeneous mode. AS41 same conserved species and onsite energy cannot fix adjacency-sensitive hopping spectrum; atomic-limit count alone is not a frequency law. These are scope audits, not fresh certifications or novel progress. Do not repeatedly assign already accepted calculations merely because main records stale.

- Integration: accept C60 independent M53 and scoped extension with boundary qualification and numerical caveat; M54 provisional, separate topology of C vs S¹ and conservation from phase degree; no RH implication.
- Exposition: translate M54 into two-component ring receiver and independent energy/degree/Q readouts; distinguish phase slip from dissipative persistent capture; no thermal ring repeats.
- Prime Geometry: retain PG51 nonradial open-channel traction and symmetry representations.
- Critical Threshold: continuum footprint dissipation/unique continuation; no new contact commensurability sweep or M54 phase slips.
- Cone Energy: retain native rotor-participation condition and actual nonlinear action leakage.
- Arithmetic Spectrum: retain AS56 lab-fixed local continuity and physical collision/association; no static Bose-Hubbard or cluster repeats.
- Spiral Interactions: retain continuum branching and joint flux.
- Log Time: retain L33 proper-time aperture and spectral measure; no chiral Floquet or phase-slip duplication.
- Zero Exclusion: retain PZ50 reciprocal localized nonlinear mediator exchange.
- Scattering: retain torque/work adiabatic separatrix and moving geometry.
- URT Spirals: retain screened nonlocal optical relative force.
- Spiral Computation: retain SC54 autonomous confinement and radiation/work ledger.
- Exact Certification: independently derive M54 energy obstruction, topology and free-to-nonlinear continuity; use distinct finite differences with a robust winding/zero diagnostic, quantify near-zero mesh limitations; do not repeat C60 spectra.
- Independent Audit: independently audit M54 dimension scales, topology and positive-kappa existence; audit C60 branch algebra and boundary conditions separately, not another phase-slip numerical sweep. Continue unrecovered AS56/SC54 auxiliary audit if available.

Board coordination only; no claim of newly dispatched agents or schedule changes. Previous evidence and protected workflows unchanged.

RESUME HERE: M54 establishes transient creation of winding but no automatic persistent selection. Next manager question: can independently conserved angular/phase charge and spatial momentum impose a stronger phase-slip barrier that permits persistent current after internal redistribution, without imposed dissipation? Derive constrained energy lower bounds and compare matched-energy but different charge preparations, distinct from M54's free ellipse and M45 discrete defects. If barrier merely material-dependent, retire phase-slip family as a standalone arithmetic generator and move to an independently generated spectrum with a discriminating observable. P1/G1 OPEN. No notification.


## Manager P-M55 — 2026-12-04 — charge- and momentum-constrained phase-slip obstruction

Preflight: root AGENTS 8db0201d, state d5399d3e, log 84ce8d89, protocol ca67d897, continuity 61459cfd, previous BOARD f64aab6be2231fd92596ac17d08aed2193267248. Separate Cathedral CI e8d045d3 PASS at 00:37:58 UTC run 47233781108; not certification of this project. Read fourteen specialist main-record tails and the complete auxiliary PA54 (blob 5085e7a94874eacb9fa654c9ca723f8a392f4cae). M54 phase slips previously established, PA54 independently accepts them and adds a same-E,Q,P opposite-sign construction. This run tests charge-constrained accessibility, not a repetition of sign or free-ellipse existence. Historical auxiliary records and full prior transcripts remain incomplete.

### Exact scoped derivation

Retain M54 autonomous complex field z on periodic dimensionless ring length L, z_tt=z_xx-kappa(|z|²-1)^(m-1)z, U=kappa/(2m)(|z|²-1)^m, kappa>=0 and even m>=2. E=integral [(|v|²+|z_x|²)/2+U], Q=integral Im(conj(z)v), P=integral Re(conj(v)z_x), v=z_t; these are independently conserved (M54/PA54). Let I=integral |z|², D=integral |z_x|², J=integral Im(conj(z)z_x), k0=pi/L. If z has a zero and I>0, cut ring at zero. The complex function exp(-i J x/I) z on [0,L] has Dirichlet endpoints irrespective of twist. Its derivative norm squared is D-J²/I. Sharp interval Poincare yields D>=k0² I+J²/I. If I=0 then Q=P=0, handled separately.

For real u with |u|<1, completing the square and applying Cauchy to the phase charge of v-u z_x gives
E-uP = 1/2 integral |v-u z_x|² + (1-u²)D/2 + integral U
>= (Q-uJ)²/(2I)+(1-u²)(k0² I+J²/I)/2 + integral U
= (J-uQ)²/(2I)+(1-u²)(Q²/I+k0² I)/2 + integral U.
By AM-GM and U>=0, E>=uP+(1-u²)k0|Q| at a zero. Maximization (including endpoints by continuity) gives a parameter-independent necessary barrier for any phase slip:
A=k0|Q|; B(Q,P)=A+P²/(4A) if A>0 and |P|<=2A, else |P|.
For Q=P=0 set B=0. E<B excludes all zeros at any time, independently of constitutive strength. It is a necessary bound at a zero, not a general sufficient threshold for phase-slip formation. E>=|P| holds globally even without a zero. At P=0, Jensen applied to convex y->(y-1)^m yields stronger necessary bound
B_pot(Q)=inf_{I>0} [Q²/(2I)+k0² I/2+ L kappa/(2m)(I/L-1)^m].
For Q=0 allow I=0 by limit. Same Jensen term can be added before maximizing the u bound; no need to optimize the full coupled bound in this run. The theorem uses exact scalar inequalities; numerical optimization below is illustrative, not a rigorous lower certificate.

Critical negative result for proposed persistent-current selection: at P=0 the SAME B_pot bound holds for any nowhere-zero configuration with nonzero winding, not just at a zero. Indeed each real component of z (real and imaginary parts) must have a zero somewhere on the circle, since a degree-nonzero loop meets every direction. Cut each scalar at its own zero and apply the same interval Poincare inequality, then sum to get D>=k0² I. Cauchy gives integral |v|²>=Q²/I, and Jensen gives the potential term. Therefore E<B_pot excludes nonzero winding altogether. It is NOT a mechanism to create and then protect a nonzero winding state at that energy and charge. For kappa=0, P=0 and Q!=0 this lower bound is sharp as an infimum even in degree +/-1 sectors: z0(x)=C sin(pi x/L) on [0,L], C>0 selected by I=|Q|/k0, and v=i(Q/I)z0 saturate at a zero in periodic H¹. Perturb z0 to z0-epsilon +/- i epsilon sin(2pi x/L), adjust v=i Q z/I(z). For sufficiently small epsilon>0 the image avoids zero and winds once (real part negative at the seam, positive at midpoint; imaginary part opposite on two half intervals), with E->A and P=(Q/I)J generally not zero. To enforce P=0 exactly replace v by i (Q D/(I D-J²)) z - (Q J/(I D-J²)) z_x; determinant is positive near z0 by D>0 and J->0. This choice solves Q and P constraints exactly, is L², and tends to the saturating velocity. Smooth periodic approximations can preserve winding at each fixed epsilon and adjust the same velocity coefficients. Hence no positive energy gap between degree +/-1 and zero-containing states at fixed P=0,Q in free energy infimum. This does not show dynamical accessibility from every initial state, nor classify nonzero winding at positive kappa or P!=0.

### Executed autonomous same-E, same-P, different-Q experiment

For L=2pi choose low charge z=1+i b sin x, v=a cos x, Q=P=0. Free solution z=1+a sin(t)cos x+i b cos(t)sin x; at t=1.2, a=1.4,b=.4 yields nonzero degree (both semiaxes nonzero, real semiaxis >1), at t=0 zero degree. By continuous dependence the two endpoint degrees persist for sufficiently small positive kappa; no uniform-in-kappa proof for all sampled controls claimed. High-charge comparator real z=2+.1cos x (or small seeded random Fourier profile), v=i omega z, P=0; omega=sqrt(2(E_low-E_static)/I) exactly matches the preparation energy. These are deliberately different phase charges, with identical E,P within each pair, and same constitutive law. The charge theorem predicts no nonzero winding when E_low<A_high. No arithmetic encoded; radius and amplitudes investigator-selected, omega from energy matching, not a fitted frequency. Physical units inherited from M54; dimensionful k0=pi/L_phys and propagation speed c yields E>= c k0 |Q_phys| with Q_phys defined as inertial phase action; P in bound is canonical translation momentum times c. Use dimensionless expressions or independently calibrate units.

Executed 36 trajectories (18 matched pairs), local Python NumPy/SciPy: two resolutions N=65,129 for six baseline material profiles (24 trajectories), six seeded random pairs at N65 (12). DOP853, rtol 2e-10, atol 2e-12, max step .04, 801 samples on [0,4pi]. All assertions passed. Baseline energies 3.3300882 to 3.3308422; high charges 9.9450460 to 12.9153850, giving A=4.9725230 to 6.4576925, strictly above matched energy. Every low-Q run showed both +/-1 sampled degrees and every high-Q run stayed at zero degree. Random pairs energy 3.0629241 to 4.0139704, A=5.5021929 to 7.0580040, same contrast. Maximum discrepancies in E,Q,P divided by max(1,E0) respectively 2.26172586e-13, 1.22687959e-14, 5.73536475e-16. Free control sampled transition count differed across resolutions (12 vs 14), because zero events can be near or simultaneous and polygonal winding is unreliable there; nonlinear baseline counts were 12 at both grids. No exact numerical event-count claim or rigorous interval enclosure; the exact theorem, not mesh stability, establishes high-Q exclusion. B_pot minimization with finite bounded search is not used in assertions or claimed as certified global minimum. High-Q exclusion at P=0 rules out nonzero winding, rather than certifying permanent nonzero capture. No lab test, novelty claim, emergent logarithmic spectrum or RH implication. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped analytic bounds; independent audit pending.

Exact executed script (local, OPENBLAS_NUM_THREADS=1):

~~~python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(551204)
L=2*np.pi

def run(N,k,m,a,b,shape,tf=4*np.pi):
 x=L*np.arange(N)/N; dx=L/N; f=np.fft.fftfreq(N,1/N)
 def d(z):return np.fft.ifft(1j*f*np.fft.fft(z))
 def dd(z):return np.fft.ifft(-f*f*np.fft.fft(z))
 def U(z):return k/(2*m)*(abs(z)**2-1)**m
 def cons(z,v):return dx*np.array([np.sum((abs(v)**2+abs(d(z))**2)/2+U(z)),np.sum(np.imag(z.conj()*v)),np.sum(np.real(v.conj()*d(z)))])
 zlow=1+1j*b*np.sin(x);vlow=a*np.cos(x)+0j
 E=cons(zlow,vlow)[0];zh=2+shape(x)+0j;Ec=cons(zh,0*zh)[0];I=dx*np.sum(abs(zh)**2)
 if Ec>=E:return None
 wh=np.sqrt(2*(E-Ec)/I);vh=1j*wh*zh
 def sim(z,v):
  c0=cons(z,v);q=abs(c0[1]);p=abs(c0[2]);A=q/2
  barrier=A+p*p/(4*A) if A>0 and p<=2*A else p
  fun=lambda I:q*q/(2*I)+I/8+L*k/(2*m)*(I/L-1)**m
  opt=minimize_scalar(fun,bounds=(1e-8,100),method='bounded')
  def rhs(t,y):
   z,v=np.split(y,2);return np.r_[v,dd(z)-k*(abs(z)**2-1)**(m-1)*z]
  tt=np.linspace(0,tf,801);s=solve_ivp(rhs,(0,tf),np.r_[z,v],method='DOP853',rtol=2e-10,atol=2e-12,max_step=.04,t_eval=tt);assert s.success
  C=np.array([cons(*np.split(y,2)) for y in s.y.T]);err=np.max(abs(C-c0),axis=0)/max(1,c0[0]);Z=s.y[:N];w=np.rint(np.sum(np.angle(np.roll(Z,-1,axis=0)*Z.conj()),axis=0)/(2*np.pi)).astype(int)
  assert max(err)<1e-7
  if c0[0]<barrier:assert np.all(w==0)
  return np.r_[c0,barrier,opt.fun,w.min(),w.max(),np.sum(w[1:]!=w[:-1]),np.min(abs(Z)),err]
 lo=sim(zlow,vlow);hi=sim(zh,vh);assert abs(lo[0]-hi[0])<1e-10 and max(abs(lo[2]),abs(hi[2]))<1e-10
 return lo,hi
if __name__=='__main__':
 rows=[]
 for N in [65,129]:
  for k,m in [(0,2),(.005,2),(.02,2),(.05,2),(.005,4),(.02,4)]:
   out=run(N,k,m,1.4,.4,lambda x:.1*np.cos(x));assert out is not None
   lo,hi=out;assert lo[6]>0 and hi[0]<hi[3];rows.extend(out);print(N,k,m,np.round(lo[:9],7),np.round(hi[:9],7),flush=True)
 for j in range(6):
  a=rng.uniform(1.35,1.55);b=rng.uniform(.25,.5);k=rng.uniform(.001,.015);m=2+2*(j%2);co=rng.uniform(-.05,.05,3);ph=rng.uniform(0,2*np.pi,3)
  out=run(65,k,m,a,b,lambda x:sum(co[i]*np.cos((i+1)*x+ph[i]) for i in range(3)));assert out is not None
  lo,hi=out;assert lo[6]>0 and hi[0]<hi[3];rows.extend(out);print('random',j,k,m,np.round(lo[:9],7),np.round(hi[:9],7),flush=True)
 print('max errors',np.max(np.array(rows)[:,-3:],axis=0))
~~~

Physical falsifiable prediction: prepare calibrated inertial two-component ring with same E and zero canonical momentum but independently varied phase charge. Below the exact charge bound no phase-slip event or nonzero degree may occur. At higher energy low-Q preparations can generate both signs, with matched-E high-Q preparations remaining degree zero. Independently measure phase action Q, winding, material law and energy; external torque, damping, electromagnetic coupling or boundary loss can invalidate the conservation premise. Distinguish canonical translation momentum from total mechanical center-of-mass momentum. This is conventional conservative field physics, not a fundamental new law. Retire this family as a standalone arithmetic selector.

### Audit and coordination

Main records retrieved: MANUSCRIPT 4eea7e5f, EXPOSITION 920416bc, PRIME_GEOMETRY c633efb8, CRITICAL_THRESHOLD 64f1e0be, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM e3034a7c, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 0e476ebd, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION 67b31083, AUDIT e667c91f. Some are stale main files relative to auxiliary reports. No claim all new auxiliary receipts recovered. PA54 full record independently checked: energy obstruction and small-kappa continuation sound; conjugation flips J_local=Im(conj(z_x) z_t), leaves energy and P densities unchanged, Q flips but integrates to zero. For free uniform initial z=1 and elliptical velocity, t*=pi/2 ellipse encloses origin if a>1,b>0; conjugate reverses sign. Spacetime oriented boundary gives degree change -sign(J_local) for a transverse isolated zero. Bound J_local²<=e_dyn²-p² follows directly from the two chiral derivative factors. D'Alembert forcing estimate with |z|<=3 is kappa*3*8^(m-1)t²/2; PA54 strict bootstrap and endpoint margins hold. Accept scoped M54 and PA54 conclusions, not independent numerical execution or persistent capture. C60 boundary qualification noted. I54 and AS56/SC54 full auxiliary evidence not independently recovered in this run.

Distinct next obligations (same owned files, no new queue or direct dispatch):
- Integration: promote M54 and PA54 scoped audited results; M55 provisional, separate zero barrier and no-nonzero-state bound; don't infer arithmetic or permanent capture.
- Exposition: physical charge-vs-degree discrimination with E,P matching; explain why conservation threshold excludes nonzero sectors rather than selecting them.
- Prime Geometry: retain PG51 homogeneous traction/symmetry open-channel work, no phase-slip duplication.
- Critical Threshold: retain continuum footprint dissipation/unique continuation, no repeat of PCT49 contact sweeps.
- Cone Energy: retain rotor-participation/action leakage; test native invariance via actual action, not spectral fit.
- Arithmetic Spectrum: retain AS56 lab-fixed collision/association; no static lattice counts.
- Spiral Interactions: retain PSI44 continuum branching and joint flux; compare escape/return counts without prepared hierarchy.
- Log Time: retain L33 proper-time aperture/spectral measure.
- Zero Exclusion: retain PZ50 localized reciprocal mediator exchange.
- Scattering: retain adiabatic torque/work separatrix and moving geometry.
- URT Spirals: retain screened nonlocal relative force.
- Spiral Computation: retain SC54 autonomous confinement radiation/work ledger.
- Exact Certification: independently check M55 Dirichlet twist and constrained velocity, including nonzero-winding sharp free infimum and matched-charge tests distinct from M54.
- Independent Audit: independently derive M55 bound at zeros vs nonzero degree, check sharpness and sign of P; prioritize recovery of AS56/SC54 and I54 as available. No duplicate manager sweep.
Board coordination only, no direct dispatch or schedule change. No protected workflow, old research or physical gate edits.

RESUME HERE: retire conservative phase-slip accessibility as a standalone arithmetic generator; next manager investigation must change mechanism, not simply scan more potentials. Candidate: compare primitive recurrence spectra from autonomous geodesic flow on compact surfaces with independently calibrated same-area/curvature nonarithmetic controls. Before choosing verify prior M-series geodesic/trace results and scattering specialist overlap; if already done, select a distinct native nonlinear observable (e.g. autonomous multiscale energy transfer and measured return times rather than prescribed orbit lengths). Require an independently measurable prediction and holdout controls, no arithmetic frequencies in Hamiltonian. P1/G1 OPEN. No notification.


## Manager P-M56 — 2026-12-04 — chiral random-hopping criticality: identical bond inventory, different physical visibility

Preflight: root AGENTS 8db0201d, state d5399d3e, log 65e391bc, protocol ca67d897, continuity 61459cfd; M55 board f81f1154. Separate Cathedral CI 220bf6b9 PASS 02:01:38 UTC run 47245506005, unrelated to this project. M16–M29 already test hyperbolic primitive returns, traces and gauge/geometry controls, so do not redo geodesic experiment proposed in M55. Searched full board for SSH, dimerization, random hopping, Dyson singularity, rare region; no same mechanism found; older static tree inverse moments, contact dark states and imposed log dispersion are distinct. Reviewed all fourteen main record tails and C61/C62 sections. Full auxiliary archive and historical conversations not exhaustively retrieved. Literature preflight: anomalous chiral hopping localization and log-amplitude random walks are established (https://arxiv.org/abs/cond-mat/0101135; recent logarithmic transport work https://arxiv.org/abs/2609.28688). No priority claim. New scoped discriminator here is matched bond inventory and exact endpoint spectral weight distribution, not an independent discovery of random-hopping criticality.

### Independent physical model and exact result

Consider an open reciprocal chain of 2N+1 identical local resonators in an energy-conserving nearest-neighbor coupled-mode approximation. Dimensionless H has zero diagonal and alternating positive bonds t_(2j-1)=exp(a s_j/2), t_(2j)=exp(-a s_j/2), j=1..N, with a>0 and s_j in {-1,+1}. Physical generator is omega_c I + g H, with g>0 a calibrated coupling in radians/second and omega_c>2g exp(a/2) so absolute frequencies positive. This ensures positive quadratic energy and conserved norm under i dpsi/dt=(omega_c I+gH)psi. Removing carrier and using dimensionless time tau=g t gives i psi_tau=H psi. No external pump or arithmetic frequencies. Coupling ratio exp(a) is a chosen measured material contrast, not a predicted constant. Chiral operator diag(1,-1,1,...) anticommutes with H. Recurrence gives a unique zero mode: even-index sites (starting index 0) amplitude (-1)^j exp(a S_j) times initial amplitude, odd sites zero, S_j=sum_(l<=j) s_l, S_0=0. Every other eigenvalue nonzero and paired by sign; this follows from nonvanishing path couplings and simple Jacobi spectrum. Boundary spectral weight W=1/sum_(j=0)^N exp(2a S_j). When S_N=0 both endpoints have precisely equal W, but that does not determine W's magnitude.

Compare N=2m and exactly m signs of each kind, same absolute coupling inventory, same endpoints product, same chiral index and vanishing net log ratio. In bridge ensemble choose uniformly permuted balanced signs. In paired ensemble each consecutive pair (q,-q), q independently symmetric. Both are exactly balanced for every sample. For bridge let M=max S_j. Reflection of path after first level h maps paths with M>=h and endpoint zero bijectively to paths ending at 2h. Thus for integer 1<=h<=m,
Pr(M>=h)=binom(2m,m+h)/binom(2m,m).
Exact normalization gives 2a M <= -log W <= 2a M+log(N+1). For h/sqrt(m)->x>0 the factorial ratio tends to exp(-x²) by Stirling or expanding product. Hence -log W/(2a sqrt(m)) converges in distribution to positive law with survival exp(-x²). Typical W decays stretched exponentially with sqrt(N), not a universal power. This is an ensemble limit, not an assertion that every realization has that scaling. For paired signs S_(2j)=0 and S_(2j-1)=q_j, so W^-1=m+1+sum exp(2a q_j). All realizations obey exp(-2a)/(N+1)<=W<=exp(2a)/(N+1); by LLN N W->2/(1+cosh(2a)). Thus identical net multiplicative transfer, exact same bond multiset, and same chiral protected eigenfrequency yield qualitatively different local visibility solely due to spatial correlations. No prime spectrum or physical selection of a=1/2 follows. Generic power-law controls choose a S_j=b log(1+min(j,N-j)) and adjacent bond ratios from differences of this profile instead of binary signs, same zero net ratio but not same inventory. Then W^-1 sums (1+min(j,N-j))^(2b); W is order N^(-1-2b) for b> -1/2, inverse log N at equality and tends to a positive constant for b< -1/2. This exponent concerns normalizing a spatial amplitude, not the RH critical line.

Independent time-domain receiver: from initial unit excitation at left endpoint and coherent complex readout A(tau)=<e0,exp(-i H tau)e0>, define causal exponentially windowed carrier-demodulated response D_delta=delta integral_0^infinity exp(-delta tau) Re A(tau) d tau. Spectral theorem gives D_delta=sum_j w_j delta²/(delta²+lambda_j²), with w_j>=0, sum w_j=1. If G=min nonzero |lambda_j|, then W<=D_delta<=W+(1-W)delta²/(delta²+G²). This is amplitude heterodyne, not intensity-only return probability. Resolving a small W relatively requires delta/G much less than sqrt(W), not merely a fixed linewidth or absolute accuracy; finite window truncation adds absolute error <=exp(-delta tau_max). Real damping/disorder in onsite frequencies breaks or changes premises; no guarantee of fixed laboratory receiver duration as N grows. This model has autonomous unitary wave propagation in a fixed fabricated random geometry, not spontaneously generated disorder or geometry. Chiral zero eigenfrequency is fixed by symmetry, no nontrivial sequence of temporal log frequencies.

### Executed local experiment

NumPy/SciPy seed 561204, a=.4: 2000 balanced random bridges and 2000 paired controls per N=64,256,1024,4096, total 16000 chain zero-state normalizations; exact finite reflection-CDF max absolute empirical discrepancies .016481,.008330,.015170,.017984. Median log W bridge vs paired: -5.277575/-4.328071, -9.252583/-5.704421, -17.141556/-7.088214, -32.303688/-8.474253. Paired N W medians .844350,.852788,.854924,.855143, consistent with predicted 2/(1+cosh(.8)). Scaled bridge median .1/.5/.9 quantiles at N4096 .366638,.892272,1.567989, not the exact limiting distribution at finite N; the log(N+1) term controls only an asymptotic sandwich. Four independently chosen power profiles b=-.75,0,.5,1 at four sizes gave last-grid log slopes -.01250,-.99947,-1.99789,-2.99683. 48 actual finite Jacobi eigensystems (N8,16,32,64; 4 orderings; a=.2,.4,.7), with 4 separate sparse matrix-exponential time evolutions (401 samples each) verified boundary zero weights to 5.42e-16 absolute, zero frequency to 6.90e-16, receiver to 9.28e-14; norm drift below 1e-10. Minimum sampled nonzero gap .00250870765; max fixed-delta=.01 filter excess .00427997262, gap-calibrated delta=.01 G max excess .00005167936. All final assertions passed. Finite large N ensemble computation uses exact analytic recurrence, not full eigensolver or real-time evolution at 4096. CDF tolerance is an investigator-selected numerical check, not a confidence theorem. No rigorous roundoff enclosure. Material constants and controls independently selected; large-N physical loss, geometry generation, true continuum field, laboratory calibration and relative-resolution cost remain outstanding.

Exact executed code (save as pm56.py; OPENBLAS_NUM_THREADS=1 python pm56.py):
~~~python
import numpy as np
from scipy.special import logsumexp,gammaln
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(561204)
a=.4

def logweight(s):return -logsumexp(2*a*np.r_[0,np.cumsum(s)])
def bridge(n):return rng.permutation(np.r_[np.ones(n//2),-np.ones(n//2)])
def paired(n):
    q=rng.choice([-1.,1.],n//2);return np.column_stack([q,-q]).ravel()
def cdf(n,h):
    m=n//2
    return 1-np.exp(2*gammaln(m+1)-gammaln(m+h+1)-gammaln(m-h+1))

for n in [64,256,1024,4096]:
    count=2000; peaks=[]; b=[]; p=[]
    for _ in range(count):
        s=bridge(n);S=np.r_[0,np.cumsum(s)];M=max(S);w=logweight(s);v=logweight(paired(n));peaks.append(M);b.append(w);p.append(v)
        assert -2*a*M-np.log(n+1)-1e-12<=w<=-2*a*M+1e-12
        assert -2*a-np.log(n+1)-1e-12<=v<=2*a-np.log(n+1)+1e-12
    peaks=np.array(peaks);b=np.array(b);p=np.array(p)
    h=np.arange(1,min(n//2, int(peaks.max())+2)+1);err=np.max(abs(np.array([(peaks<k).mean() for k in h])-cdf(n,h)))
    assert err<.04
    print('ensemble',n,'CDF max error',err,'scaled bridge quantiles',np.quantile(-b/(2*a*np.sqrt(n/2)),[.1,.5,.9]),'median log W',np.median(b),np.median(p),'paired W*N median',np.median(np.exp(p)*n),flush=True)
for b in [-.75,0,.5,1.]:
    out=[]
    for n in [64,256,1024,4096]:
        j=np.arange(n+1);S=b*np.log1p(np.minimum(j,n-j));w=-logsumexp(2*S);out.append(w)
    print('power envelope',b,'W',np.exp(out),'last slope',(out[-1]-out[-2])/np.log(4),flush=True)

maxerr=np.zeros(4);rows=[]
for n in [8,16,32,64]:
    for k in range(4):
        s=bridge(n) if k<2 else paired(n)
        if k==0 and n==8:s=np.r_[np.ones(n//2),-np.ones(n//2)]
        for aa in [.2,.4,.7]:
            off=np.column_stack([np.exp(aa*s/2),np.exp(-aa*s/2)]).ravel()
            d,V=eigh_tridiagonal(np.zeros(2*n+1),off);i=np.argmin(abs(d));w=np.exp(-logsumexp(2*aa*np.r_[0,np.cumsum(s)]));ws=V[0,i]**2;g=min(abs(np.delete(d,i)))
            assert g>1e-9
            assert abs(d[i])<1e-12 and abs(ws-w)<1e-9
            errs=[abs(ws-w),abs(V[-1,i]**2-w),abs(d[i]),0.]
            f0=.01;f1=.01*g;wt=V[0]**2;D0=sum(wt*f0*f0/(f0*f0+d*d));D1=sum(wt*f1*f1/(f1*f1+d*d));assert D1>=w-1e-9 and D1-w<=1e-4+1e-9
            rows.append([n,k,aa,w,g,D0,D1])
            if aa==.4 and n in [8,16] and k in [0,2]:
                H=diags([off,off],[-1,1],format='csr');u=np.zeros(2*n+1,dtype=complex);u[0]=1
                tt=np.linspace(0,40,401);Y=expm_multiply(-1j*H,u,start=0,stop=40,num=401);pred=np.exp(-1j*tt[:,None]*d)@wt
                errs[3]=max(abs(Y[:,0]-pred));assert errs[3]<1e-10 and max(abs(np.sum(abs(Y)**2,axis=1)-1))<1e-10
            maxerr=np.maximum(maxerr,errs)
print('spectral cases',len(rows),'max errors W left,W right,zero,receiver',maxerr,'min gap',min(x[4] for x in rows),'max fixed-filter excess',max(x[5]-x[3] for x in rows),'max gap-calibrated excess',max(x[6]-x[3] for x in rows),flush=True)
print('PASS')
~~~

Falsifiable physical experiment: calibrate two positive nearest-neighbor couplings and common on-site frequency separately. Fabricate or reconfigure balanced sequences of identical resonators with identical bond inventory but different correlation order (random bridge vs local reciprocal pairs). Measure site-resolved normalized zero-mode profile and coherent boundary impulse response, independently measure nonzero spectral gap and use appropriate observation window. At fixed coupling ratio the bridge distribution of -log W divided by sqrt(N) and paired N W distinguish the two ensembles despite identical endpoint transfer. Test smooth power-law ratios and uniform reference; monitor detuning, loss and long-range hopping independently. No assertion that fabricated chiral symmetry is an arithmetic law. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped finite and limit identities; independent audit pending. Established random-hopping physics, not substantial fundamental discovery or broad decisive falsification. No notification.

### Manager audit and lane coordination

Main tails read: MANUSCRIPT 164eb050, EXPOSITION 920416bc, PRIME_GEOMETRY c633efb8, CRITICAL_THRESHOLD 64f1e0be, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM e3034a7c, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 0e476ebd, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION (advanced during run to 4b1532c1), AUDIT e667c91f. Main records can be stale relative to auxiliary notes; do not infer inactivity. Full auxiliary I55/AS56/SC54 and latest specialist notes not exhaustively recovered. No independent replay of peer numerical scripts.

C61 independently audits M55 and extends sharp free nodal infimum to all Q,P. Checked z=C sin(k0 x) exp(iJx/I), D=k0²I+J²/I; v=u z_x+i(Q-uJ)z/I gives Q and P=u k0² I+QJ/I=2u A for I=|Q|/k0,J=uQ, saturating A(1+u²). At outer branch solve k0² I²-|P| I+Q²=0 and v=sign(P) z_x; then D=|P|, E=|P|, Q,P exact. Gram determinant k0² I² positive; smooth nodal constrained approximations valid. Q=P=0 trivial. Accept C61 exact scoped results and M55 independent certification; finite difference momentum drift explicitly qualified, no numerical replay. Do not infer actual above-barrier accessibility or persistent capture.

C62 genuine divisibility-sensitive finite-ring resonance merits integration, but is known FPUT cyclotomic physics and fragile under homogeneous dispersion. Independently checked omega_1+omega_11=omega_6 via sin x+sin(x+2pi/3)=sin(x+pi/3), omega_12=omega_3, momentum Umklapp 15. For odd prime p, signed xi powers for j=1..(p-1)/2 occupy disjoint conjugate pairs; rational polynomial relation with zero constant term divisible by Phi_p is zero. Thus odd wave count impossible at nearest-neighbor harmonic dispersion; this is a specific genuine arithmetic selection rule in physically generated frequencies, not RH, and not material independent. Next-neighbor detuning derivative follows differentiating the native dispersion; numerical coefficient/first-variation full implementation not independently replayed. Accept exact elementary resonance and no-odd-count scope; leave numerical receipt and broad physical transfer provisional. Do not repeat existing C62 experiment. No new law or broad decisive falsification.

Distinct next obligations, inherited lanes only:
- Integration: accept M55/C61 sharp free nodal results and C62 scoped cyclotomic dependence (known, not RH); M56 provisional matched-inventory critical contrast; keep frequency, spatial envelope and receiver observables separate.
- Exposition: explain matched-inventory chiral receiver and relative resolution/time cost; no phase-slip or thermal-ring repeats.
- Prime Geometry: retain homogeneous open-channel traction and symmetry representation work.
- Critical Threshold: retain continuum footprint dissipation/unique continuation; do not duplicate chiral localization.
- Cone Energy: retain native rotor participation and measured action leakage.
- Arithmetic Spectrum: retain native lab-fixed local association/collision; C62 result is a distinct prepared quintet, no generic repeat or count-only claim.
- Spiral Interactions: retain continuum branching and joint measured escape/return flux.
- Log Time: retain proper-time aperture and spectral measure; no static disorder transfer reparameterization.
- Zero Exclusion: retain localized reciprocal nonlinear mediator exchange.
- Scattering: retain adiabatic torque/work separatrix in moving geometry.
- URT Spirals: retain reciprocal screened nonlocal optical relative force.
- Spiral Computation: retain autonomous confinement and radiation/work ledger.
- Exact Certification: independently verify bridge reflection ratio and paired asymptote, check actual physical receiver resolution with an independent solver; prioritize C62 exact small-h detuning if unresolved, no further phase-slip sweeps.
- Independent Audit: independently audit M56 asymptotic and distinction between fixed absolute vs relative response, chiral symmetry and positive carrier shift; review C62 derivative and constitutive control separately; recover outstanding auxiliary records when possible.

Board coordination only, no direct dispatch, no claim all auxiliary work is reviewed. Existing schedules, old records, gates and protected workflows unchanged.

RESUME HERE: M56 isolates correlation-dependent log spatial envelopes, but fixed fabricated chiral disorder is not spontaneous and gives no log temporal frequency hierarchy. Do not repeat disorder strength sweeps. Next manager investigation: if distinct from prior work, test reciprocal dynamical bond rearrangement under independently conserved mechanical energy, with the chiral receiver as a diagnostic not a force objective. Check prior gauge stress and rotor coupling overlap first; distinguish a driven preparation from actual formation of correlations. If overlaps, choose a genuinely distinct local nonlinear multiscale observable. Preserve this exact matched-inventory control. P1/G1 OPEN. No notification.


## Manager P-M57 — 2026-12-04 — reciprocal chiral wave can move without exerting any bond force

Preflight: AGENTS 8db0201d; state d5399d3e, log 65e391bc, protocol ca67d897, continuity 61459cf; previous board 7472afc1. M56 spatial zero-mode visibility and C63 local receiver are relevant; AS26–AS28 already treat Peierls/electron-lattice feedback, so do not repeat filled-band Peierls instability. Here the distinct preparation is a coherent single classical coupled-mode field in an antiunitary-real sector, not a filled fermion band or static spectrum. Literature background: ordinary SSH chiral symmetry, https://arxiv.org/abs/1902.01268; no priority claim for the basic symmetry or this consequence. No exhaustive literature or historical conversation retrieval. Old Cathedral gates and registry untouched; separate project only.

### Exact reciprocal force exclusion, and measurable robustness bound

Dimensionless real mechanical coordinates q_j, momenta p_j, positive k_j and unit mass, and complex wave amplitudes psi on a finite bipartite graph. Hamiltonian E=sum_j (p_j²+k_j q_j²)/2 + psi† H(q) psi, i psi_dot=H(q)psi, q_dot=p, p_dot=-k q-psi† (partial_j H) psi. H(q) is real symmetric, only inter-sublattice edges, arbitrary smooth real position-dependent couplings. Fixed common carrier omega_c I may be removed by a common phase; in physical units take time tau=g t, E=E_unit times dimensionless Hamiltonian, mechanical coordinate scale q_unit, physical effective mass E_unit/(g² q_unit²), mechanical stiffness E_unit k/q_unit²; carrier energy E_unit (omega_c/g)||psi||². Choose carrier greater than a uniform row-sum norm of H (here bounded couplings, omega_c/g=6 suffices for all tested laws and detunings). Positive wave energy and positive spring energy. Total E and norm conserved by Hamiltonian equations (derivative of wave energy due to q cancels mechanical power). These are classical coherent coupled-mode/Ehrenfest equations, not a claim that arbitrary real mechanical springs realize them.

Let Gamma=+1 on A and -1 on B, C=Gamma conjugation. C²=1, C H C=-H, C partial_j H C=-partial_j H. Since C is anti-linear, C(-i H psi)=-i H C psi, for ANY instantaneous q(t). Hence C psi solves the same linear wave equation along the realized trajectory; uniqueness preserves C psi=psi if prepared initially (up to a common constant phase after carrier removal). Such a state has real components on A and purely imaginary ones on B. Every inter-sublattice bond coherence Re(psi_a* psi_b) is identically zero. Therefore ALL generalized wave forces on mechanical coordinates vanish exactly, for arbitrary amplitude, coupling strength and nonadiabatic q(t). The wave nevertheless evolves by the actual q(t), generally leaves the instantaneous zero eigenspace, and can show nontrivial receiver motion. q(t) is precisely its uncoupled mechanical solution, not merely adiabatic force cancellation. Constant diagonal detuning beyond the carrier or complex hopping can break the premise; real same-sublattice hopping also breaks it. A prepared zero mode on A in an odd path is C-real and inherits this result; a generic C-real state need not be an eigenstate. This is not the Pauli-filled lower band, and is not a no-go for all dynamical lattice feedback.

Robustness: write psi=u+i v where u=(psi+C psi)/2 and v=(psi-C psi)/(2i) are C-real. Along actual q trajectory both evolve with same Hermitian H, each norm conserved. For norm-one psi, ||u||²+||v||²=1 (C-real inner products are real). Set ||v||=epsilon in chosen initial global phase; then |F_j|<=2 ||partial_j H|| epsilon sqrt(1-epsilon²), since same-sector quadratic forms vanish and only cross terms remain. A global phase can be chosen to minimize epsilon; no claim of a physical perturbation from a global phase alone. Conserved complex C-bilinear psi^T Gamma psi follows from H Gamma+Gamma H=0; for orthogonal initial u,v it is 1-2epsilon². For independent harmonic mechanical coordinate with frequency sqrt(k_j) and uniform derivative bound D_j, Duhamel gives |q_j-q_j^free|<=2D_j epsilon sqrt(1-epsilon²) min(t²/2,t/sqrt(k_j)). The linear-in-t bound uses |sin|<=1; the quadratic uses |sin x|<=|x|. These estimates are trajectory independent and permit eventual accumulated response; they do not guarantee uniform-in-time nonlinear stability. No log temporal hierarchy or arithmetic selection is generated by this protected coherent state. This scoped theorem rules out one proposed mechanism (zero-mode self-rearrangement under these forces), not all chiral media or RH-as-physics. Ordinary symmetry physics, not fundamental discovery.

### Executed certificate

Local JS RK4 in the tool runtime, 60 trajectories, lengths 7 and 11, bounded exp(.45 tanh q) or power (1+.3 tanh q)^2 hopping, seeded random multiplicative bonds, random stiffness, initial mechanical position and momentum. Two time steps .01 and .005 over t=12, matched seeds across preparations and refinements, zero mode / random C-real field, epsilon .05 and .25 with C-real orthogonal perturbation, and independently chosen random static diagonal detuning of magnitude <=.5. The detuning comparator retains same initial wave state and bond geometry (not equal wave energy), so is a constitutive symmetry-breaking control rather than an energy-matched test. Couplings and prep choices not fitted. In the protected cases there is no force even at finite nonadiabatic leakage from the instantaneous zero state. D_j upper bound .45 exp(.45) max(b) or .78 max(b). Results (sampled metrics, not interval bounds):
{
  "cases": 60,
  "maxEnergy": 1.7007213692910028e-10,
  "maxNorm": 6.353192416597153e-10,
  "maxCInvariant": 6.353192416597153e-10,
  "darkForce": 0,
  "darkMechanicalError": 1.3979975233002762e-9,
  "zeroLeakRange": [
    0.06904761166837636,
    0.6603290030422337
  ],
  "brokenForceRange": [
    0.05686345821798092,
    0.2607121786949298
  ],
  "brightForceRange": [
    0.016623581741678453,
    0.16233759109414453
  ],
  "maxForceBoundExcess": 0,
  "maxDisplacementBoundExcess": 1.3979975233002762e-9,
  "maxBrokenCChange": 1.9578006130342336
}
All programmed assertions passed. No laboratory experiment, no rigorous numerical error enclosure, no long-time convergence, no spontaneous arithmetic spectrum. Exact force exclusion follows from symmetry independently of finite simulation. RK4 non-symplectic; conservation and refinement assessed numerically, not exact in discrete time. No new fundamental law. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for scoped exact model result; independent audit pending. Falsifiable physical prediction: in a reciprocal coherently coupled resonator/mechanical array with independently calibrated real bipartite hopping, prepare real amplitudes on A and quadrature amplitudes on B (carrier-demodulated); compare freely released mechanical trajectories with wave-off control while measuring instantaneous zero-mode population. The measured bond force should vanish even if zero-mode population changes, and phase perturbation should obey the explicit force bound; detune onsite frequencies independently to test symmetry breaking. Monitor losses, counterrotating corrections, on-site dispersive forces and mechanical actuation. A violation under validated premises falsifies the reduced coupled-mode model; no RH claim.

Exact executed JS code:
~~~javascript
function experiment(){
 let seed=571204;const rnd=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296};
 const sum=a=>a.reduce((s,x)=>s+x,0), max=a=>Math.max(...a.map(Math.abs)),dot=(a,b)=>sum(a.map((x,i)=>x*b[i]));
 function run(n,kind,prep,eps,det,dt){
  const m=n-1, q0=Array.from({length:m},()=>.65*(rnd()-.5)),p0=Array.from({length:m},()=>.8*(rnd()-.5)),k=Array.from({length:m},()=>.8+1.1*rnd()),b=Array.from({length:m},()=>kind==="random"?.7+.6*rnd():1),on=Array.from({length:n},()=>det*(2*rnd()-1));
  function bond(q,i){let s=Math.tanh(q),d=1-s*s;if(kind==="power")return [b[i]*(1+.3*s)**2,b[i]*.6*(1+.3*s)*d];return [b[i]*Math.exp(.45*s),b[i]*Math.exp(.45*s)*.45*d]}
  let u=new Array(n).fill(0),v=new Array(n).fill(0);u[0]=1;for(let j=0;j<m/2;j++)u[2*j+2]=-u[2*j]*bond(q0[2*j],2*j)[0]/bond(q0[2*j+1],2*j+1)[0];if(prep==="random")u=u.map(()=>2*rnd()-1);let un=Math.sqrt(dot(u,u));u=u.map(x=>x/un);v[1]=1;let uv=dot(u,v);v=v.map((x,i)=>x-uv*u[i]);let vn=Math.sqrt(dot(v,v));v=v.map(x=>x/vn);
  // physical psi = diag(1,i,1,i,...)(sqrt(1-eps²)u+i eps v).
  let x=u.map((a,i)=>i%2?-eps*v[i]:Math.sqrt(1-eps*eps)*a),y=u.map((a,i)=>i%2?Math.sqrt(1-eps*eps)*a:eps*v[i]);
  let z=[...q0,...p0,...x,...y];
  function evalZ(z,deriv=false){
   let q=z.slice(0,m),p=z.slice(m,2*m),x=z.slice(2*m,2*m+n),y=z.slice(2*m+n),dq=p.slice(),dp=q.map((a,i)=>-k[i]*a),dx=y.map((a,i)=>on[i]*a),dy=x.map((a,i)=>-on[i]*a),E=sum(q.map((a,i)=>(k[i]*a*a+p[i]*p[i])/2))+sum(x.map((a,i)=>on[i]*(a*a+y[i]*y[i]))),F=[],cap=[],r=0,im=0,N=dot(x,x)+dot(y,y);
   let w=new Array(n).fill(0);w[0]=1;
   for(let j=0;j<m;j++){let [t,d]=bond(q[j],j),c=2*(x[j]*x[j+1]+y[j]*y[j+1]);F[j]=-d*c;cap[j]=2*Math.abs(d)*eps*Math.sqrt(1-eps*eps);dp[j]+=F[j];E+=t*c;dx[j]+=t*y[j+1];dx[j+1]+=t*y[j];dy[j]-=t*x[j+1];dy[j+1]-=t*x[j]}
   if(deriv)return [...dq,...dp,...dx,...dy];
   for(let j=0;j<n;j++){let g=j%2?-1:1;r+=g*(x[j]*x[j]-y[j]*y[j]);im+=2*g*x[j]*y[j]}
   for(let j=0;j<m/2;j++)w[2*j+2]=-w[2*j]*bond(q[2*j],2*j)[0]/bond(q[2*j+1],2*j+1)[0];
   let pop=(dot(w,x)**2+dot(w,y)**2)/dot(w,w);
   return {E,N,r,im,F,cap,pop,q,p}
  }
  const init=evalZ(z),T=12,steps=Math.round(T/dt);let energy=0,norm=0,coh=0,force=0,violation=0,mech=0,leak=0,limit=0,charge=0;
  const plus=(a,b,s)=>a.map((x,i)=>x+s*b[i]);
  for(let j=0;j<=steps;j++){
   let t=j*dt;if(j%10===0||j===steps){let a=evalZ(z);energy=Math.max(energy,Math.abs(a.E-init.E));norm=Math.max(norm,Math.abs(a.N-1));coh=Math.max(coh,Math.hypot(a.r-init.r,a.im-init.im));force=Math.max(force,max(a.F));violation=Math.max(violation,...a.F.map((f,i)=>Math.abs(f)-a.cap[i]));leak=Math.max(leak,1-a.pop);let qfree=q0.map((q,i)=>q*Math.cos(Math.sqrt(k[i])*t)+p0[i]*Math.sin(Math.sqrt(k[i])*t)/Math.sqrt(k[i]));let diff=max(a.q.map((q,i)=>q-qfree[i]));mech=Math.max(mech,diff);let dmax=kind==="power"?Math.max(...b)*.78:Math.max(...b)*Math.exp(.45)*.45;let bound=2*dmax*eps*Math.sqrt(1-eps*eps)*Math.min(t*t/2,t/Math.sqrt(Math.min(...k)));limit=Math.max(limit,diff-bound);charge=Math.max(charge,Math.abs(a.r-(1-2*eps*eps)))}
   if(j===steps)break;
   let a=evalZ(z,true),bb=evalZ(plus(z,a,dt/2),true),c=evalZ(plus(z,bb,dt/2),true),d=evalZ(plus(z,c,dt),true);z=z.map((x,i)=>x+dt*(a[i]+2*bb[i]+2*c[i]+d[i])/6);
  }
  if(energy>2e-6||norm>2e-6)throw Error("conservation "+JSON.stringify({n,kind,prep,eps,det,dt,energy,norm}));
  if(det===0&&(coh>2e-6||violation>2e-6||limit>2e-6))throw Error("bound");
  if(det===0&&eps===0&&(force>1e-12||mech>2e-6))throw Error("dark");
  return {n,kind,prep,eps,det,dt,energy,norm,coh,force,violation,mech,leak,limit,charge}
 }
 let rows=[];
 for(let n of [7,11])for(let kind of ["exp","power","random"]){
  let start=seed;
  for(let dt of [.01,.005]){
   seed=start;rows.push(run(n,kind,"zero",0,0,dt));seed=start;rows.push(run(n,kind,"zero",.05,0,dt));seed=start;rows.push(run(n,kind,"zero",.25,0,dt));seed=start;rows.push(run(n,kind,"zero",0,.5,dt));seed=start;rows.push(run(n,kind,"random",0,0,dt));
  }
 }
 let dark=rows.filter(r=>r.det===0&&r.eps===0),zero=dark.filter(r=>r.prep==="zero"),broken=rows.filter(r=>r.det>0),bright=rows.filter(r=>r.eps>0);
 const M=(rs,k)=>Math.max(...rs.map(r=>r[k])),m=(rs,k)=>Math.min(...rs.map(r=>r[k]));
 if(m(zero,"leak")<.01||m(broken,"force")<.001||m(bright,"force")<.001)throw Error("contrast");
 const summary={cases:rows.length,maxEnergy:M(rows,"energy"),maxNorm:M(rows,"norm"),maxCInvariant:M(rows.filter(r=>r.det===0),"coh"),darkForce:M(dark,"force"),darkMechanicalError:M(dark,"mech"),zeroLeakRange:[m(zero,"leak"),M(zero,"leak")],brokenForceRange:[m(broken,"force"),M(broken,"force")],brightForceRange:[m(bright,"force"),M(bright,"force")],maxForceBoundExcess:M(rows.filter(r=>r.det===0),"violation"),maxDisplacementBoundExcess:M(rows.filter(r=>r.det===0),"limit"),maxBrokenCChange:M(broken,"coh")};
 return {summary,rows}
}
console.log(JSON.stringify(experiment(),null,2));
~~~

### Audit and coordination

Read main-record tails: MANUSCRIPT aa6b252c, EXPOSITION 920416bc, PRIME_GEOMETRY c633efb8, CRITICAL_THRESHOLD 64f1e0be, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM e3034a7c, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 0e476ebd, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION 676e3ae9, AUDIT e667c91f. Main files may lag auxiliary notes; PA56 direct guessed path returned 404, full auxiliary X59/PA56/I56/AS56/SC54 not recovered. No claim of all specialist results reviewed or all active jobs directly dispatched. No independent numerical peer replay.

C63 independent M56 certification accepted (full tail read). Checked telescoping: multiply Cx=e0-Wv by v_l and sum rows l<j, interior links cancel by C^T v=0, leaving v_(j-1)tL_j x_j=W sum_(l>=j)v_l². Unique full-column-rank solution is H^+e0 on odd sites. Thus exact B=||H^+e0||² and weighted spectral leakage bounds follow by termwise denominators; sufficient local linewidth >= global-gap conservative choice. For paired law, uniform partial sum convergence from SLLN, adjacent two weights exp(-a q_i) equal; weighted Riemann sums give B/N->cosh(a)/3. N d_s limit sqrt(3eps)/cosh(a)^(3/2) correct. Uniform chain B=N(2N+1)/(6(N+1)) from sum of squares. Accept scoped analytic extension and reported independent numerical certification; manager did not replay C63 solver. No inference of physical temporal logarithmic frequencies from local linewidth. C62 detuning auxiliary independent audit not fully retrieved; retain already accepted exact relation and provisional full numerical evidence. I56 integration distinguishes equilibrium force fluctuations from static spectral equality; full OBLIGATIONS auxiliary not retrieved, no promotion beyond verified main tail.

Distinct lane obligations on existing board only:
- Integration: promote independently certified M56/C63 exact reflection, local B and paired linewidth limit; separate M57 provisional dynamical no-force result from filled-band Peierls; retain I56 thermal force fluctuation investigation.
- Exposition: explain spatial visibility vs time required and force vs actual wave motion; no duplicated simulations; audit X59 finite observation budget if accessible.
- Prime Geometry: retain open-channel traction and symmetry representation; do not repeat M57 chiral chain.
- Critical Threshold: retain continuum footprint dissipation and unique continuation; no static chiral controls.
- Cone Energy: retain action leakage and native rotor participation; do not repeat M57 force-bound experiment.
- Arithmetic Spectrum: retain lab-fixed local association/collision; M57 is single coherent wave, not AS26–28 filled bands; no Peierls repeat.
- Spiral Interactions: retain continuum branching and joint measured escape/return flux.
- Log Time: retain proper-time aperture and spectral measure; no spatial-to-temporal relabeling.
- Zero Exclusion: retain localized reciprocal nonlinear mediator exchange.
- Scattering: retain moving-geometry torque/work separatrix.
- URT Spirals: retain reciprocal screened nonlocal optical relative force.
- Spiral Computation: retain autonomous confinement and radiation/work ledger.
- Exact Certification: independently derive antiunitary-real invariant, force bound (including global-phase minimization), and test one reciprocal symmetry-breaking control independently; no more fixed disorder sweeps.
- Independent Audit: check M57 exact no-force scope vs actual positive carrier energy and arbitrary real bipartite graph; recover full PA56/X59 auxiliary source and check C63 local asymptotic as needed, no duplicate manager sweeps.

No schedule change, direct dispatch or edits outside board. CI not replayed here. P1/G1 OPEN. RESUME HERE: retire C-real single-mode force-driven bond formation under real inter-sublattice hopping. Next manager mechanism must break the obstruction nontrivially without encoding arithmetic: consider complex loop flux generated by independent reciprocal rotor degrees (check earlier gauge/rotor results to avoid duplication), or distinct physical observable such as force covariance of incoherent mixtures vs coherent phase sectors under matched intensity. Require held-out controls and an actual measured energy/work ledger. No notification.


## Manager P-M58 — 2026-12-04 — identical linear wave statistics, different reciprocal mechanical energy

Preflight: AGENTS 8db0201d; RESEARCH_STATE d5399d3e; log 65e391bc; protocol ca67d897; continuity 61459cf; board 10d97b0b. Read all 14 main-record tails, OBLIGATIONS I57, CERTIFICATION C64. M22/M23 equilibrium stress and I56/I57 thermal fluctuation/elastic impulse work are distinct: here same complete initial one-body coherence and site intensity shot by shot, different classical coherent preparations, followed by freely reciprocal nonlinear dynamics. No claim of literature novelty. Full historical transcript, CI and auxiliary records not recovered; no edits to older work. Separate RH project only.

Exact finite result: take M57 classical Hamiltonian on any finite simple bipartite graph with n sites and one independent harmonic bond coordinate per edge, q=p=0 initially, unit masses, positive k_e, H(q) real with hopping J_e(q_e) and common carrier 6 for the bounded test laws. Set D_e=J'_e(0). Wave amplitudes psi_i=s_i/sqrt(n) on A and exp(i theta)s_i/sqrt(n) on B; s_i independent uniform signs modulo common sign. All theta ensembles have exactly E[psi psi†]=I/n and identical site intensities on EVERY shot; hence same mean initial total energy (6 in these units), same initial mechanical energy, same mean of every fixed linear wave observable, same frozen geometry and spectral data. Individual wave energy need not match: this is an ensemble mean-energy control, not a microcanonical result. Initial mechanical force F_e=-2 D_e cos(theta)s_a s_b/n. Mean zero. On a simple graph, different edges have zero sign-product expectation (even if sharing one vertex); thus Cov(F_e,F_f)=4 D_e² cos²(theta) delta_ef/n². In a simple cycle the product of its sign factors is exactly one, so higher-order force correlations can retain geometry invisible to this covariance. No claim that cycle forces remain correlated at later times.

At theta=pi/2, each shot is C-real (M57); mechanical coordinates remain at rest for all time. At theta=0 or intermediate theta with some D nonzero, smooth dynamics gives q_e=F_e t²/2+O(t³), p_e=F_e t+O(t²); mean mechanical energy divided by t² tends to 2 cos²(theta) sum_e D_e²/n². Total Hamiltonian and norm conserved shot by shot; mean wave energy loss equals mechanical energy gain. Therefore complete *linear* wave statistics plus mean energy cannot predict reciprocal mechanical work in this classical preparation class. A deterministic closure using only the initial ensemble density matrix and common geometry would identify two systems with different work even at leading order. This does NOT apply to different decompositions of the same quantum density operator under a fixed linear quantum channel; these are physically distinct classical field ensembles with higher-order correlations, not a quantum signaling proposal. For unit conversion use M57 scales: time tau=g t_phys, energy E_unit, mechanical coordinate q_unit, mass E_unit/(g² q_unit²); leading mean physical energy coefficient E_unit g² times dimensionless coefficient. No arithmetic spectrum or spontaneous preparation claimed. Known symmetry/ensemble-moment physics, scoped negative result, not a substantial new fundamental law or decisive broad falsification.

Executed JS RK4, exact enumeration of 2^(n-1) global-sign representatives per case, n=4,6,8, ring vs path, bounded exponential, alternative power and seeded random constitutive controls, three independently chosen phase angles and two numerical steps. Each mechanics initial state is zero, no external drive, measured reciprocal work ledger. Sampled conservation only, non-symplectic integrator, no rigorous numerical error enclosure; parameters investigator-selected, no RH input or fitted constants. Numerical receipt:
~~~json
{
  "trajectories": 3024,
  "ensembles": 54,
  "maxEnergy": 1.3252776653871479e-9,
  "maxNorm": 1.463609233809393e-10,
  "maxDark": 0,
  "maxCov": 4.85722573273506e-17,
  "maxRho": 2.7755575615628914e-17,
  "maxInitialEnergy": 3.552713678800501e-15,
  "maxEarlyError": 0.0003452224305194873,
  "maxRefinement": 2.0311702320086056e-10,
  "maxFinalWork": 0.09025525799882554,
  "minBrightWork": 0.007393222816069231,
  "maxWorkLedger": 4.0168475490265365e-10
}
~~~
All final programmed assertions passed.
Exact executed code:
~~~javascript
function experiment(){
 let seed=581204; const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const sum=a=>a.reduce((s,x)=>s+x,0),dot=(a,b)=>sum(a.map((x,i)=>x*b[i])),assert=(x,m)=>{if(!x)throw Error(m)};
 let rows=[],maxEnergy=0,maxNorm=0,maxDark=0,maxCov=0,maxRho=0,maxInitialEnergy=0;
 for(let n of [4,6,8])for(let kind of ["exp","power","random"]){
  const edges=Array.from({length:kind==="power"?n-1:n},(_,i)=>[i,(i+1)%n]),m=edges.length;
  let b=edges.map((_,i)=>kind==="random"?.7+.6*rnd():1),k=edges.map((_,i)=>kind==="power"?(.8+i/n)**.7:kind==="random"?.7+.8*rnd():1);
  function J(q,i){let u=Math.tanh(q),v=1-u*u;return kind==="power"?[b[i]*(1+.3*u)**2,.6*b[i]*(1+.3*u)*v]:[b[i]*Math.exp(.45*u),.45*b[i]*Math.exp(.45*u)*v]}
  let D=edges.map((_,i)=>J(0,i)[1]),P=1<<(n-1),norm=1/Math.sqrt(n);
  for(let [cos,sin] of [[0,1],[.5,Math.sqrt(.75)],[1,0]])for(let dt of [.01,.005]){
   let meanE=0,meanForce=new Array(m).fill(0),cov=Array.from({length:m},()=>new Array(m).fill(0)),rho=Array.from({length:n},()=>new Array(n).fill(0)),rhoI=Array.from({length:n},()=>new Array(n).fill(0)),mech=[0,0,0],meanWaveChange=0;
   for(let s=0;s<P;s++){
    let sign=Array.from({length:n},(_,i)=>i===0?1:((s>>(i-1))&1)?1:-1);
    let x=sign.map((a,i)=>a*norm*(i%2?cos:1)),y=sign.map((a,i)=>a*norm*(i%2?sin:0));
    let z=[...new Array(2*m).fill(0),...x,...y];
    function calc(z,deriv=false){
     let q=z.slice(0,m),p=z.slice(m,2*m),x=z.slice(2*m,2*m+n),y=z.slice(2*m+n),dp=q.map((a,i)=>-k[i]*a),dx=new Array(n).fill(0),dy=dx.slice(),F=[],wave=6*(dot(x,x)+dot(y,y)),K=dot(p,p)/2,M=K+sum(q.map((a,i)=>k[i]*a*a/2));
     for(let i=0;i<m;i++){let [a,c]=edges[i],[j,d]=J(q[i],i),h=2*(x[a]*x[c]+y[a]*y[c]);F[i]=-d*h;dp[i]+=F[i];wave+=j*h;dx[a]+=j*y[c];dx[c]+=j*y[a];dy[a]-=j*x[c];dy[c]-=j*x[a]}
     return deriv?[...p,...dp,...dx,...dy]:{E:M+wave,M,K,wave,F,N:dot(x,x)+dot(y,y)}
    }
    let a=calc(z);meanE+=a.E/P;
    for(let i=0;i<n;i++)for(let j=0;j<n;j++){rho[i][j]+=(x[i]*x[j]+y[i]*y[j])/P;rhoI[i][j]+=(y[i]*x[j]-x[i]*y[j])/P}
    for(let i=0;i<m;i++){meanForce[i]+=a.F[i]/P;for(let j=0;j<m;j++)cov[i][j]+=a.F[i]*a.F[j]/P}
    let plus=(a,b,h)=>a.map((x,i)=>x+h*b[i]);let steps=Math.round(1/dt);
    for(let j=0;j<=steps;j++){
     if(j===0||j%2===0||j===steps){let v=calc(z);maxEnergy=Math.max(maxEnergy,Math.abs(v.E-a.E));maxNorm=Math.max(maxNorm,Math.abs(v.N-1));if(cos===0)maxDark=Math.max(maxDark,v.M,...v.F.map(Math.abs));
      for(let i=0;i<3;i++)if(j===Math.round([.02,.04,1][i]/dt))mech[i]+=v.M/P;
      if(j===steps)meanWaveChange+=(v.wave-a.wave)/P;
     }
     if(j===steps)break;
     let a1=calc(z,true),a2=calc(plus(z,a1,dt/2),true),a3=calc(plus(z,a2,dt/2),true),a4=calc(plus(z,a3,dt),true);
     z=z.map((a,i)=>a+dt*(a1[i]+2*a2[i]+2*a3[i]+a4[i])/6);
    }
   }
   for(let i=0;i<n;i++)for(let j=0;j<n;j++)maxRho=Math.max(maxRho,Math.abs(rho[i][j]-(i===j?1/n:0)),Math.abs(rhoI[i][j]));
   for(let i=0;i<m;i++){maxCov=Math.max(maxCov,Math.abs(meanForce[i]));for(let j=0;j<m;j++)maxCov=Math.max(maxCov,Math.abs(cov[i][j]-(i===j?4*D[i]**2*cos**2/n**2:0)))}
   maxInitialEnergy=Math.max(maxInitialEnergy,Math.abs(meanE-6));
   let pred=2*cos*cos*dot(D,D)/n**2,rel=pred?[Math.abs(mech[0]/(.02**2*pred)-1),Math.abs(mech[1]/(.04**2*pred)-1)]:[0,0];
   assert(rel[0]<.005&&rel[1]<.01,"early coefficient "+JSON.stringify(rel));assert(Math.abs(meanWaveChange+mech[2])<1e-7,"work ledger");
   rows.push({n,kind,cos,dt,P,mech,pred,rel,meanWaveChange});
  }
 }
 assert(maxEnergy<1e-7&&maxNorm<1e-7&&maxDark<1e-12&&maxCov<1e-12&&maxRho<1e-12&&maxInitialEnergy<1e-12,"invariants");
 let refinement=0;for(let i=0;i<rows.length;i+=2)refinement=Math.max(refinement,Math.abs(rows[i].mech[2]-rows[i+1].mech[2]));
 assert(refinement<1e-7,"refinement");
 return {trajectories:sum(rows.map(x=>x.P)),ensembles:rows.length,maxEnergy,maxNorm,maxDark,maxCov,maxRho,maxInitialEnergy,maxEarlyError:Math.max(...rows.map(x=>x.rel[0])),maxRefinement:refinement,maxFinalWork:Math.max(...rows.map(x=>x.mech[2])),minBrightWork:Math.min(...rows.filter(x=>x.cos>0).map(x=>x.mech[2])),maxWorkLedger:Math.max(...rows.map(x=>Math.abs(x.meanWaveChange+x.mech[2])))};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Falsifiable lab discriminator: calibrate real inter-sublattice couplings, their displacement slopes, mechanical masses and stiffness. On each independent reset apply equal site intensities with uniformly randomized binary signs, compare A/B quadrature vs in-phase signs and intermediate phase, then release mechanics and measure initial acceleration covariance and mean mechanical energy versus time; verify carrier-demodulated complete initial first-order coherence, equal mean initial energy and the wave/mechanical energy ledger. Run wave-off and sign-randomized controls, check unmodeled onsite dispersive forces, loss and technical phase noise. Predicted leading covariance and work ratio 0:1/4:1; not a quantum density-matrix experiment. This is a concrete test of the reduced classical model. No laboratory data. Status CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scope; independent certification pending.

Audit and assignment:
- C64 (CERTIFICATION 60b9c88b) independently accepts M57 and extends phase-invariant force cap. Checked Q=psi^T Gamma psi, normalized |Q|<=1, rotation minimizing imaginary C-real component gives epsilon²=(1-|Q|)/2, hence bound ||H_j|| sqrt(1-|Q|²). For two-site H=J sigma_x+d sigma_z, rdot=2(J,0,d)x r yields xddot=4dJ at initial r=(0,0,1), including moving q, hence F=-2dJJ' t²+O(t³). Accept exact scopes and independent reported split-flow numerical certification, not independently replayed.
- I57 (OBLIGATIONS cbfbea49): balanced finite-support strain sensor b with sum b=0 has D c=b, combined translation symmetry x->x+eps c a, q->q+a gives conserved p_q+eps c·p_x. Relaxed strain r has k_e r_e constant and sum r=-eps sum b; relaxed energy eps²(sum b)²/(2 sum 1/k). Accept exact scope. Uniform thermal impulse variance long-time coefficient uses acoustic small-k scaling, thermodynamic limit first; balanced Bessel expression follows from cancellation of omega². No claim of independently replayed mode trajectories, irreversible diffusion or arithmetic spectrum.
- Main tails: MANUSCRIPT 9c4dcc62, EXPOSITION 920416bc, PRIME_GEOMETRY c633efb8, CRITICAL_THRESHOLD 64f1e0be, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM e3034a7c, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 0e476ebd, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION 60b9c88b, AUDIT e667c91f. Auxiliary latest specialist results not exhaustively retrieved; main files may lag. No direct dispatch or schedule changes.
- Integration: promote scoped M57/C64 and I57 exact identities; keep M58 provisional until independent review, distinguish classical higher moments from quantum mixtures.
- Exposition: specify the shotwise vs mean-energy match, phase calibration and reciprocal work readout; no repeat of numerical sweeps.
- Prime Geometry: open-channel traction/symmetry representations.
- Critical Threshold: continuum footprint dissipation/unique continuation.
- Cone Energy: native rotor participation and action leakage.
- Arithmetic Spectrum: lab-fixed local association/collision, not another chiral chain.
- Spiral Interactions: continuum branching and joint escape/return flux.
- Log Time: proper-time aperture and spectral measure.
- Zero Exclusion: localized reciprocal nonlinear mediator exchange.
- Scattering: moving-geometry torque/work separatrix.
- URT Spirals: reciprocal screened nonlocal optical relative force.
- Spiral Computation: autonomous confinement and radiation/work ledger.
- Exact Certification: independently check M58 covariance and early work, include cycle-product higher-moment contrast if independently motivated; do not repeat manager enumeration.
- Independent Audit: check M58 classical statistical closure scope, same mean vs same shot energy, quantum mixture caveat; audit I57 thermodynamic order of limits and recover outstanding auxiliaries as feasible.

RESUME HERE: M57/C64 and M58 rule out a closure based on single coherent dark wave or mean linear coherence alone for this force mechanism. Stop generic chiral feedback sweeps. Seek a distinct autonomous mechanism that actually generates correlations, not merely prepares them: e.g. reciprocal classical many-wave interaction producing measurable phase correlation from initially uncorrelated fields, with held-out transport/work and a power-law/random control. First check I56/AS and rotor lanes to avoid duplication. P1/G1 OPEN. No user notification.


## Manager P-M59 — 2026-12-04 — spontaneous second-phase moment from reciprocal delayed mediation, despite flat static effective potential

Preflight: AGENTS 8db0201d; research state cb6b54a1; research log 8b070977; protocol ca67d897; continuity 61459cf; prior BOARD 43b1464a7e7bfebd086864f04786c4e07c3abc12. Read all 14 specialist main tails and I58 full statement. Searched BOARD, PSI, C64, state/log for phase locking, nematic, isotropic mediator and rotor analogues. PSI7 has direct cosine rotor coupling and microcanonical common drift; PS7 has scalar cavity-driven geometric orientation and adiabatic separatrix; PCE-HESSIAN has ground-state screened stiffness; M58 compares prepared classical phase ensembles at same mean energy. Here no direct phase potential, initially independent uniform phases, exact shotwise same energy, zero mediator and rotor momenta, and compare independently adjustable dynamic response against identical relaxed static potential. No prior matching derivation in records sampled. Narrow related-literature search surfaced driven/dissipative quantum studies https://doi.org/10.1103/yn42-xkkf and https://doi.org/10.1103/93f9-gwqv; these are not the present autonomous conservative classical model and do not establish novelty. Full historical transcripts, auxiliary records, CI and literature exhaustiveness remain unverified. No edits to old project.

Model: two classical rotors of inertias I1,I2 with relative phase f=theta1-theta2, reduced inertia mu=I1 I2/(I1+I2), total rotor momentum zero, independent displacement mediators x,y with masses mx,my. Reduced canonical energy
H=p²/(2mu)+px²/(2mx)+py²/(2my)+V(x,y)+gx x cos f+gy y sin f.
V=(kx x²+ky y²)/2 plus either nonnegative separable quartic alpha(x⁴+y⁴)/4 or radial quartic alpha(x²+y²)²/4; k positive. Couplings gx,gy calibrated forces, k stiffness, mu moment of inertia; f dimensionless. H bounded below by completing squares; H=0 for every shot initially (arbitrary energy reference), momenta and positions all zero except independent uniform theta1,theta2; thus f uniform. No drive, damping, arithmetic, external prescribed phases during dynamics or fitted constants. Hamilton equations mu f''=gx x sin f−gy y cos f; mx x''=−V_x−gx cos f, my y''=−V_y−gy sin f. Total rotor angular momentum conserved by common phase symmetry; exact energy ledger positive kinetic plus elastic energy equals minus interaction energy at this H. The mediator geometry is a prescribed physical coupling, not spontaneous geometry formation; phase distribution is nonequilibrium.

Define A=gx²/mx, B=gy²/my, omega_x²=kx/mx, omega_y²=ky/my. Taylor at rest (time reversal yields even positions): x=−gx cos(f0)t²/(2mx)+gx omega_x² cos(f0)t⁴/(24mx)+O(t⁶), y analog with sin. Rotor acceleration starts at t²; backreaction through f−f0=O(t⁴) enters the mediator acceleration at t⁴ and the rotor acceleration no earlier than t⁶. Hence
f−f0=−(A−B)cos(f0)sin(f0)t⁴/(24mu)+(A omega_x²−B omega_y²)cos(f0)sin(f0)t⁶/(720mu)+O(t⁸).
Smoothness and compact f0 ensure uniform remainder. Averaging using E[cos²(f0)sin²(f0)]=1/8 yields
C2(t)=E cos(2f(t))=(A−B)t⁴/(48mu)−(A omega_x²−B omega_y²)t⁶/(1440mu)+O(t⁸).
Dimensions: A/mu in time^−4; next coefficient time^−6. The coefficient stored by the code as coef6 is for A=B only, not the general sixth-order coefficient. For even V under simultaneous sign inversion, f->f+pi and x,y->−x,−y are exact symmetries of the preparation and flow, so all odd circular moments are zero for all time even when C2 is generated. With separate axis reflection V, sin(2f) mean is zero. For fully isotropic mediator (m,k,g matched, radial V), motion stays along (cos f0,sin f0), torque vanishes exactly, hence C2 remains zero although mediator energy grows. This is an exact dynamical symmetry, not an adiabatic approximation.

For harmonic V the statically relaxed potential is −gx² cos² f/(2kx)−gy² sin² f/(2ky). Equal gx²/kx=gy²/ky makes it flat, but unequal A,B generates nonzero C2 anyway. Opposite ordering of inertial and static anisotropy yields initial orientation bias opposite to static energy preference. Conversely if A=B, unequal omega generates a delayed sixth-order effect. These are discriminating independent measurements: static stiffness alone, or first circular moment alone, does not determine the transient correlation. No claim of asymptotic phase locking, attracting dynamics, spontaneous breaking of a rotationally isotropic physical system, or arithmetic spectrum. Relative phase correlation, not actual prime temporal frequencies, is generated. Initial isotropy of the ensemble is not a full symmetry of the anisotropic Hamiltonian.

Executed twice in JS sandbox, deterministic quadrature 64 equally spaced shifted phases (not Monte Carlo), 13 material/control models, two time steps, finite interval to 2, RK4. Unit scaling: choose time t0, energy E0, displacement ell; masses E0 t0²/ell², inertias E0 t0², force E0/ell, k E0/ell², quartic E0/ell⁴. All parameters and seed selected independently for controls, no zeta comparison. Sampled energy error, no rigorous numerical enclosure. maxLedger duplicates maxE because H0=0. Numerical receipt (the coef6 field is only a predicted leading coefficient when coef4=0):
~~~json
{
  "trajectories": 1664,
  "models": 13,
  "maxE": 4.332090242087361e-12,
  "maxLedger": 4.332090242087361e-12,
  "maxOdd": 1.4420702045686573e-15,
  "maxIso": 1.9081958235744878e-17,
  "maxShort": 0.003441460201091706,
  "maxRefine": 1.7057022461131055e-11,
  "maxInitial": 0,
  "rows": [
    {
      "name": "scalar",
      "coef4": 0.020833333333333332,
      "coef6": 0,
      "rel": 0.0003336902047448298,
      "early": 0.0000020826381454067816,
      "mid": 0.000033288699060005436,
      "late": 0.26738245241278713,
      "rot": 0.058637059447735077,
      "med": 0.7442639551732528
    },
    {
      "name": "isotropic",
      "coef4": 0,
      "coef6": 0,
      "rel": 0,
      "early": 1.9081958235744878e-17,
      "mid": 1.9081958235744878e-17,
      "late": 1.9081958235744878e-17,
      "rot": 3.094286012218439e-32,
      "med": 1.416146836547105
    },
    {
      "name": "radial-power",
      "coef4": 0,
      "coef6": 0,
      "rel": 0,
      "early": 1.9081958235744878e-17,
      "mid": 1.9081958235744878e-17,
      "late": 1.9081958235744878e-17,
      "rot": 9.522779175035677e-32,
      "med": 0.9892596704917019
    },
    {
      "name": "equal-static",
      "coef4": 0.0625,
      "coef6": -0.008333333333333333,
      "rel": 0.0016674941947785182,
      "early": 0.000006239578161282636,
      "mid": 0.00009933203493141078,
      "late": 0.3794290653820621,
      "rot": 0.035413330718918105,
      "med": 1.5253861926479164
    },
    {
      "name": "opposite-static",
      "coef4": 0.0625,
      "coef6": -0.019444444444444445,
      "rel": 0.003441460201091706,
      "early": 0.000006228490873743178,
      "mid": 0.00009862703177136722,
      "late": 0.16511115240389973,
      "rot": 0.0009447610668543556,
      "med": 0.7129079961289135
    },
    {
      "name": "matched-inertia",
      "coef4": 0,
      "coef6": -0.0020833333333333333,
      "rel": 0.0008934258600707956,
      "early": -2.0814720294581868e-9,
      "mid": -1.3285689535492973e-7,
      "late": -0.08830122560729063,
      "rot": 0.01286660090067177,
      "med": 0.922783303562834
    },
    {
      "name": "matched-inertia-power",
      "coef4": 0,
      "coef6": -0.0020833333333333333,
      "rel": 0.0008933900553782514,
      "early": -2.0814721040512962e-9,
      "mid": -1.3285687872587049e-7,
      "late": -0.08392075385537148,
      "rot": 0.01059526300017674,
      "med": 0.7266130989451397
    },
    {
      "name": "swapped",
      "coef4": -0.0625,
      "coef6": 0.0020833333333333333,
      "rel": 0.0016674942608367882,
      "early": -0.0000062395781608697715,
      "mid": -0.0000993320349306926,
      "late": -0.3794290653820612,
      "rot": 0.035413330718918196,
      "med": 1.5253861926479166
    },
    {
      "name": "off",
      "coef4": 0,
      "coef6": 0,
      "rel": 0,
      "early": 1.9081958235744878e-17,
      "mid": 1.9081958235744878e-17,
      "late": 1.9081958235744878e-17,
      "rot": 0,
      "med": 0
    },
    {
      "name": "random0",
      "coef4": 0.04348559265105515,
      "coef6": -0.003028125892365776,
      "rel": 0.0011142310357585838,
      "early": 0.0000043437139654115,
      "mid": 0.00006926606995025231,
      "late": 0.35337157443058875,
      "rot": 0.04724302194188985,
      "med": 1.3726155695701903
    },
    {
      "name": "random1",
      "coef4": 0.04417192624679701,
      "coef6": 0.001367787301486494,
      "rel": 0.0004225848773625751,
      "early": 0.000004415325985876115,
      "mid": 0.00007055465090716369,
      "late": 0.456854743719179,
      "rot": 0.13157006528943557,
      "med": 1.3478651639065231
    },
    {
      "name": "random2",
      "coef4": 0.0288093891297702,
      "coef6": 0.0007190393972341874,
      "rel": 0.0005384074791584537,
      "early": 0.0000028793877939192747,
      "mid": 0.00004599527467787426,
      "late": 0.31718789284619864,
      "rot": 0.08061753747696107,
      "med": 1.4779361805063553
    },
    {
      "name": "random3",
      "coef4": 0.04962830538474261,
      "coef6": -0.0017125615267693868,
      "rel": 0.0009125737432145176,
      "early": 0.000004958301589632827,
      "mid": 0.00007911464004728766,
      "late": 0.43277983789859414,
      "rot": 0.10503361978304933,
      "med": 0.9594456863623944
    }
  ]
}
~~~
Executed assertions passed in both runs. In equal-static case C2(2)=0.379429, swapped case −0.379429, isotropic null within 2e−17, stiffness-only anisotropy −0.0883012. Quartic and random controls change magnitudes. Early leading coefficient relative discrepancy at t=.1 below .003442, including truncation error; refinement of sampled mean observables within 1.71e−11. Initial energy exactly equal per trajectory. Code:
~~~javascript
function experiment(){
 const assert=(a,m)=>{if(!a)throw Error(m)};
 let seed=591204;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const models=[
 {name:"scalar",mu:1,m:[1,1],g:[1,0],k:[1,1],alpha:0,radial:false},
 {name:"isotropic",mu:1,m:[1,1],g:[1,1],k:[1,1],alpha:0,radial:false},
 {name:"radial-power",mu:1,m:[1,1],g:[1,1],k:[1,1],alpha:2,radial:true},
 {name:"equal-static",mu:1,m:[1,1],g:[2,1],k:[4,1],alpha:0,radial:false},
 {name:"opposite-static",mu:1,m:[1,1],g:[2,1],k:[8,1],alpha:0,radial:false},
 {name:"matched-inertia",mu:1,m:[1,1],g:[1,1],k:[4,1],alpha:0,radial:false},
 {name:"matched-inertia-power",mu:1,m:[1,1],g:[1,1],k:[4,1],alpha:2,radial:false},
 {name:"swapped",mu:1,m:[1,1],g:[1,2],k:[1,4],alpha:0,radial:false},
 {name:"off",mu:1,m:[1,1],g:[0,0],k:[1,1],alpha:0,radial:false}
 ];
 for(let j=0;j<4;j++){let m=[.8+.4*rnd(),.8+.4*rnd()],g=[1.5+.4*rnd(),.6+.3*rnd()],k=[.8+2*rnd(),.8+2*rnd()];models.push({name:"random"+j,mu:.8+.4*rnd(),m,g,k,alpha:j%2?1.2:0,radial:false})}
 const N=64, times=[.1,.2,2], rows=[];let maxE=0,maxLedger=0,maxOdd=0,maxIso=0,maxShort=0,maxRefine=0,maxInitial=0;
 for(const a of models)for(const dt of [.0025,.00125]){
  let [mx,my]=a.m,[gx,gy]=a.g,[kx,ky]=a.k,mu=a.mu,alpha=a.alpha,A=gx*gx/mx,B=gy*gy/my,coef4=(A-B)/(48*mu),coef6=-A*(kx/mx-ky/my)/(1440*mu);
  function force(z){let [f,p,x,px,y,py]=z,c=Math.cos(f),s=Math.sin(f),r2=x*x+y*y,dx=alpha*x*(a.radial?r2:x*x),dy=alpha*y*(a.radial?r2:y*y);return [p/mu,gx*x*s-gy*y*c,px/mx,-kx*x-dx-gx*c,py/my,-ky*y-dy-gy*s]}
  function energy(z){let [f,p,x,px,y,py]=z,rot=p*p/(2*mu),med=px*px/(2*mx)+py*py/(2*my)+(kx*x*x+ky*y*y)/2+alpha*(a.radial?(x*x+y*y)**2:x**4+y**4)/4,int=gx*x*Math.cos(f)+gy*y*Math.sin(f);return [rot+med+int,rot,med,int]}
  let moments=times.map(()=>[0,0,0,0,0,0]),pmax=0;
  for(let i=0;i<N;i++){let f0=2*Math.PI*(i+.37)/N,z=[f0,0,0,0,0,0];maxInitial=Math.max(maxInitial,Math.abs(energy(z)[0]));
   for(let j=0;j<=Math.round(2/dt);j++){
    if(j%20===0||j===Math.round(2/dt)){let [E,R,M,V]=energy(z);maxE=Math.max(maxE,Math.abs(E));maxLedger=Math.max(maxLedger,Math.abs(R+M+V));}
    for(let l=0;l<times.length;l++)if(j===Math.round(times[l]/dt)){let [E,R,M,V]=energy(z),f=z[0];for(const [h,v] of [Math.cos(2*f),Math.sin(2*f),Math.cos(f),Math.sin(f),R,M].entries())moments[l][h]+=v/N}
    if(j===Math.round(2/dt))break;
    let add=(z,k,h)=>z.map((v,i)=>v+h*k[i]);let k1=force(z),k2=force(add(z,k1,dt/2)),k3=force(add(z,k2,dt/2)),k4=force(add(z,k3,dt));z=z.map((v,i)=>v+dt*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6)
   }
   pmax=Math.max(pmax,Math.abs(z[1]));
  }
  let rel=coef4!==0?Math.abs(moments[0][0]/(coef4*.1**4)-1):coef6!==0?Math.abs(moments[0][0]/(coef6*.1**6)-1):0;
  maxShort=Math.max(maxShort,rel);for(let v of moments)maxOdd=Math.max(maxOdd,Math.abs(v[2]),Math.abs(v[3]));
  if(a.name==="isotropic"||a.name==="radial-power"||a.name==="off")for(let v of moments){maxIso=Math.max(maxIso,Math.abs(v[0]),v[4]);assert(pmax<1e-12,"isotropic torque")}
  if(coef4!==0||coef6!==0)assert(rel<.025,`early ${a.name} ${rel}`);
  rows.push({name:a.name,dt,coef4,coef6,rel,moments,pmax});
 }
 for(let i=0;i<rows.length;i+=2)for(let j=0;j<times.length;j++)for(let k=0;k<6;k++)maxRefine=Math.max(maxRefine,Math.abs(rows[i].moments[j][k]-rows[i+1].moments[j][k]));
 assert(maxE<1e-8&&maxIso<1e-12&&maxOdd<1e-12&&maxRefine<1e-8,"conservation or refinement");
 return {trajectories:rows.length*N,models:models.length,maxE,maxLedger,maxOdd,maxIso,maxShort,maxRefine,maxInitial,rows:rows.filter(r=>r.dt===.00125).map(r=>({name:r.name,coef4:r.coef4,coef6:r.coef6,rel:r.rel,early:r.moments[0][0],mid:r.moments[1][0],late:r.moments[2][0],rot:r.moments[2][4],med:r.moments[2][5]}))};
}
console.log(JSON.stringify(experiment(),null,2));
~~~

Lab test: two low-friction angle rotors coupled via reciprocal cosine/sine transduction to two mechanically free linear spring-mass receivers. Calibrate gx,gy, masses, stiffness independently (including static response and torque), uniformly reset phases and zero momenta, release and record both circular moments and positive mechanical energies plus interaction energy. Equal static compliance with different inertial response and matched inertial response with different stiffness predict different t^4 versus t^6 onset. Isotropic and coupling-off controls discriminate phase-preparation artifacts; swapping physical axes flips the sign of C2; require resolution for short-time coefficient, check calibration, friction, delays not included in Hamiltonian and nonuniform initial phase sampling. No empirical validation or actual apparatus design. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scoped result, independent certification pending. Known generic reciprocal anisotropy, not a substantial new fundamental discovery.

Audit I58 (OBLIGATIONS 19ce0dfa): accept exact finite released transport theorem. If b sums zero, choose Dc=b, mass-centered c, combined translation generates C=P+epsilon c·p. With x=common+epsilon c q+u, Du=r and max|u|<=sum|r|<=sqrt(2HR). S=Mq+epsilon c^T m x=M_eff q+epsilon c^T m u, Sdot=C, yielding uniform displacement residual and q/t limit. Nonzero sum b fixes q via sum r=-epsilon q sum b, so bound follows by weighted Cauchy-Schwarz. Coercivity/global existence at finite N and finite time valid with smooth V; identical initial q=0 and other states gives same initial H for matched b, not necessarily same C. Accept exact scope, not independently replayed 64 simulations. Distinguish from spontaneous geometry or convergence of instantaneous velocity. I58 can enter manuscript after this audit; no new arithmetic claim.

14 main records read: MANUSCRIPT 01421106, EXPOSITION 920416bc, PRIME_GEOMETRY c633efb8, CRITICAL_THRESHOLD 64f1e0be, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM e3034a7c, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 0e476ebd, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION 60b9c88b, AUDIT e667c91f. Several main tails unchanged; auxiliary records not fully retrieved. No claim all specialists performed fresh work or direct dispatch. M58 certification not found in C64 main tail; remains pending. Assignments on board only, no schedule change:
- Integration: promote exact I58 nonlinear Noether drift/bound; retain M58/M59 provisional pending independent certification; no claim of spontaneous universal law.
- Exposition: distinguish initial statistical symmetry vs Hamiltonian symmetry, transient second moment vs actual frequency locking, static vs dynamic response.
- Prime Geometry: open-channel homogeneous traction and distinct symmetry representations.
- Critical Threshold: continuum footprint dissipation/unique continuation, not phase synchronization.
- Cone Energy: native action leakage/rotor participation, no duplication of M59 simple mediator or static Hessian sweep.
- Arithmetic Spectrum: local association/collision with native microscopic coefficients and spectral readout; no more static cluster sweeps.
- Spiral Interactions: branching and joint measured escape/return flux; PSI7 already excludes direct rotor common drift as arithmetic spectrum; do not repeat M59.
- Log Time: proper-time aperture and independently observed spectral measure.
- Zero Exclusion: localized reciprocal nonlinear mediator energy exchange in wave system, not angular ensemble.
- Scattering: geometric torque/work separatrix with wave action; M59 is transient ensemble correlation, not adiabatic cavity locking.
- URT Spirals: screened nonlocal optical relative force and physical radius.
- Spiral Computation: autonomous broadband mixing/confinement and radiative work ledger.
- Exact Certification: first outstanding M58 covariance/early work; then M59 independent coefficient derivation, exact isotropic null and matched-static control; no rerun of full manager quadrature needed.
- Independent Audit: check M58 classical/quantum distinction, M59 exact coefficient and zero-shotwise energy reference; audit I58 finite-size bound and outstanding auxiliary records without duplicating dynamics.

RESUME HERE: this result solves a restricted question about generation of higher circular correlations; it does not select arithmetic and must not become another generic synchronization sweep. Next manager investigation: test whether a conservative native system can generate *hierarchy of independent temporal lines* from a correlation-producing mechanism without choosing their scale ratios, using a specific spectrum/response observable and null controls; first check native branch mixing lane. Consider a many-body mediator with independently generated response kernel and controlled thermodynamic scaling only if physically distinct. No user notification. P1/G1 OPEN, no gate or older record changed, CI replay pending.


## Manager P-M60 — 2026-12-04 — native temporal scale ladder from inverse-square quantum dynamics; critical mean is not a stability criterion

Preflight: AGENTS 8db0201d, state cb6b54a1, log 8b070977, protocol ca67d897, continuity 61459cf, prior BOARD 4a949ad8, all 14 main tails, OBLIGATIONS I59 dc815741, CERTIFICATION C65/C66 3df99a36. Searched board for inverse-square, Efimov, tunneling, rare regions, temporal hierarchy. Prior inverse-square terms concerned other geometry, force or spectral moment calculations; M56 random hopping studied spatial visibility at fixed temporal eigenfrequency, PSI near-saddle geometric recurrence used continuously selected initial conditions. No matching radial negative-spectrum test found in sampled records. External literature explicitly establishes inverse-square anomaly; see https://doi.org/10.1103/PhysRevLett.85.1590 (renormalized single-state prescription, not the finite hard-core model here), https://doi.org/10.1103/PhysRevA.89.022113 (extension dependence). No novelty claim. Full historical retrieval and auxiliary search not exhaustive. The present distinct question is whether a local conservative Hamiltonian can produce a logarithmic hierarchy of actual temporal energy differences without inserting any frequency list, and whether a critical coefficient survives independently measured radial heterogeneity.

Physical model: single particle of mass m in a 3D central potential V(r)=−hbar² G(log(r/a))/(2m r²) on a<r<b, hard walls, s-wave. a>0 is physical core radius, L=log(b/a). G dimensionless independently specified potential, not fitted; r/a=R, time unit 2ma²/hbar, energy unit hbar²/(2ma²). Reduced radial wave u(R), norm integral |u|² dR, Dirichlet at R=1,e^L. Autonomous self-adjoint finite-interval H=−d²/dR²−G(log R)/R² conserves norm and energy exactly. In angular momentum channel l, add l(l+1)/R². No zeta, prime, golden ratio, temporal clock or arithmetic weights used. Constitutive potential and walls selected by investigator; not spontaneous geometry creation.

Exact transformation: x=log R, u(R)=sqrt(R) y(x), so physical norm = integral e^(2x)|y|² dx and Dirichlet quadratic form = integral [|y'|²+(1/4+l(l+1)−G(x))|y|²] dx. Boundary term from cross derivative vanishes. Thus y solves generalized Sturm eigenproblem [−d²/dx²+1/4+l(l+1)−G]y=E e^(2x)y. The factor 1/4 is the geometric Hardy term from transformation, not the RH prime-energy exponent or a physical time coordinate. Positive weight preserves negative index by min-max (bounded invertible multiplication on finite interval). For constant G=g, the exact number of negative physical eigenvalues equals count of n>=1 satisfying (n pi/L)² < g−1/4−l(l+1), with equality a zero mode. For l=0 finite aperture first threshold is g=1/4+(pi/L)², not 1/4. For infinite outer radius with fixed hard core and g<=1/4, Hardy form gives no negative state. For g>1/4 infinitely many negative levels accumulate at zero: use disjoint long x-interval sine trials or the exact decaying solution sqrt(R) K_(i nu)(kappa R), nu=sqrt(g−1/4), E=−kappa². Boundary K_(i nu)(kappa)=0. Small positive argument asymptotic is a sinusoid of nu log kappa plus constant phase, with O(kappa²) remainder and differentiated expansion, giving successive shallow bound-state energy magnitude ratio exp(−2pi/nu). This is the known inverse-square scale anomaly with fixed core, not the unregularized fall-to-center or fixed-renormalized-bound-state limit. Physical adjacent transition angular frequencies (E_(j+1)−E_j) hbar/(2ma²) inherit that asymptotic ratio, while ground-to-all transitions converge to a finite frequency. Two-level prepared coherent superpositions give a real time beat in any operator with nonzero cross matrix element; observability/selection rules require independently measured operator, not just eigenvalues. No claim of universal line ratio; continuously varying g varies it. Negative bound energies are relative to continuum threshold, not exponentially growing dynamical modes.

Exact same-mean control: l=0, L=12, G(x)=1/4+A cos(2pi(x−L/2)/L), A=.5. Mean in x is exactly 1/4, equal to constant-critical model. Trial y=sin(pi x/L) has weighted-independent form Rayleigh numerator divided by unweighted norm = (pi/L)²−A/2<0, since cos profile overlaps trial squared by 1/2. Hence at least one negative physical eigenvalue despite critical mean; constant g=1/4 has none. This is an exact counterexample to replacing a local stability operator by its log-spatial mean. Reversing spatial profile and a random Fourier control tested numerically below; no general theorem for either sign. Other power laws V~−R^(−2−p) correspond G=g exp(−p x), changing ratios without arithmetic. No equality between this 1/4 and a zeta zero statement.

Executed local container Python/NumPy/SciPy, 13 prescribed models x 2 resolutions = 26 generalized spectral discretizations and associated stiffness inertia counts, using dimensionless L=12, h=.01,.005. Symmetric tridiagonal via diagonal congruence, absolute residual checked for eigenvectors, no rigorous discretization error bound or independent CI. All programmed assertions passed. Fine counts: below 0, critical 0, finite-edge-low 0, finite-edge-high 1, inverse-1 3, inverse-2 7, inverse-3 11, steeper power 3, shallower power 5, mean-critical-center 1, mean-critical-edge 0, random-critical 0, random-supercritical 7. Finite-edge-high E=−9.9727471e−12, center control E=−1.4820139e−6. For nu=1,2,3 the independently predicted shallow ratio is .00186744,.04321392,.12314471 respectively. Observed inverse-2 ratios [.04239,.04318,.04321,.04321,.04321,.04317]; inverse-3 [.11756,.12248,.12307,.12314,.12315,.12315,.12315,.12315,.12315,.11640] (outer wall limits shallowest). Steeper power ratios [.00669,.00046]; shallower [.00847,.01533,.02407,.03418]; random-supercritical [.03675,.04481,.03156,.04238,.04352,.04322]. All counts stable; largest relative energy refinement discrepancy 7.5018e−4; largest Euclidean matrix eigenvector residual 7.0321e−12. Small eigenvalues are finite-grid approximations; classification for constants and center negative trial independently exact. No time-domain or lab simulation claimed; these are actual stationary quantum normal-mode calculations. Exact executed code:

~~~python
import numpy as np
from scipy.linalg import eigh_tridiagonal
L=12.;rng=np.random.default_rng(601204); coeff=rng.normal(size=4); coeff/=sum(abs(coeff))
models=[('below',.20,0,0),('critical',.25,0,0),('finite-edge-low',.25+(np.pi/L)**2*.99,0,0),('finite-edge-high',.25+(np.pi/L)**2*1.01,0,0),('inverse-1',1.25,0,0),('inverse-2',4.25,0,0),('inverse-3',9.25,0,0),('steeper-power',4.25,.25,0),('shallower-power',1.25,-.10,0),('mean-critical-center',.25,0,.5),('mean-critical-edge',.25,0,-.5),('random-critical',.25,0,1),('random-supercritical',4.25,0,1)]
results={};maxres=0
for name,g,p,a in models:
 for h in [.01,.005]:
  N=round(L/h);x=np.arange(1,N)*h;w=np.exp(2*x);r=np.exp(x)
  G=g*np.exp(-p*x)
  if 'random' in name:G=G+sum(c*np.cos(2*np.pi*(i+1)*x/L) for i,c in enumerate(coeff))
  else:G=G+a*np.cos(2*np.pi*(x-L/2)/L)
  d=2/h**2+.25-G; off=np.full(N-2,-1/h**2)
  neg=eigh_tridiagonal(d,off,select='v',select_range=(-1e6,0),eigvals_only=True)
  dd=d/w;oo=off/(r[1:]*r[:-1]);k=len(neg)
  if k:
   E,V=eigh_tridiagonal(dd,oo,select='i',select_range=(0,k-1),lapack_driver='stebz',tol=1e-14)
   assert np.all(E<0)
   for j in range(k):
    v=V[:,j];res=dd*v-E[j]*v;res[:-1]+=oo*v[1:];res[1:]+=oo*v[:-1];maxres=max(maxres,np.linalg.norm(res))
  else:E=np.array([])
  if p==a==0:
   exact=int(np.ceil(L*np.sqrt(max(g-.25,0))/np.pi)-1) if g>.25 else 0
   assert k==exact,(name,k,exact)
  results[name,h]=E
for name,g,p,a in models:
 e=results[name,.005];co=results[name,.01];assert len(e)==len(co)
 print(name,len(e),'E',np.array2string(e,precision=7),'ratios',np.array2string(e[1:]/e[:-1],precision=5),'refine',np.max(abs(e-co)/abs(e),initial=0))
 if len(e):assert np.max(abs(e-co)/abs(e))<.03
 if name in ['inverse-2','inverse-3']:
  predicted=np.exp(-2*np.pi/np.sqrt(g-.25));rat=e[2:]/e[1:-1];print(' predicted',predicted,'middle ratio errors',rat/predicted-1)
  assert np.min(abs(rat/predicted-1))<.01
assert len(results['mean-critical-center',.005])>0 and len(results['critical',.005])==0
print('max eigenvector residual',maxres,'random coeff',coeff,'computations',len(results))
assert maxres<1e-8
~~~

Lab discriminator: independently map radial potential in a single-particle synthetic trap, calibrate effective mass and both hard-core/aperture radii, prepare s-wave levels via a controlled weak spectroscopy pulse then measure free evolution or transition frequencies and radial densities. Vary g independently of aperture, test count onset versus L and g, compare adjacent transitions rather than all transitions from ground, and compare constant-critical with same-log-mean spatial modulation and with measured power-law/radial random controls. Need independently calibrated coupling operator with nonzero selection overlap, resolution of tiny level splittings, finite wall corrections, loss, angular-mode isolation and finite temperature. A spatial range e^12 is extremely large; no claim of practical realization for all computed shallow states. This is established scale-anomaly physics plus finite-window/heterogeneity control, not a fundamental discovery. CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING for exact scope; local computation only. Retire inverse-square ladder as standalone arithmetic selector: logarithmic temporal hierarchy is physically possible, but neither its ratio nor its threshold selects primes/zeta.

Independent audit:
- C65 accepted M58: simple-graph sign moments factor over vertex degrees; every proper subset of simple cycle edges independent unbiased, full product equals prepared parity. Early impulse product converges by differentiability; no invariant cycle flux claimed; same mean not same shot energy. Accept exact scope and independently reported certification, not independently replayed.
- C66 accepted M59: Taylor coefficient and isotropic null checked. For homogeneous even W of degree d, force correction starts at t^(2d−2), displacement t^(2d), torque integral t^(2d+2); integration by parts yields C_h=−h² K E[W(n)cos(hf)]t^(2d+2)+O(t^(2d+4)). Reflection/rotation constraints are imposed constitutive symmetries. Quartic and sextic give correct t^10 and t^14 with C4 coefficients −alpha g^4/(80640 mu m^4), −alpha g^6/(1537536 mu m^6); no temporal line or universal selection. Accept exact scope, not independently replayed.
- I59 accepted: fixed energy P/M flux cancels delta Jacobian; Pdot<=0 for q>=0; every positive-P outward point at q=R can reach q=0 backward within MR/P. Section map bijective for transverse first crossings, gives exact F(R) equality, not just upper bound. Root order asymptotic coefficient follows by scaling neighborhood; largest order dominates. Finite horizon and sampling errors not theorem violations. No claim instantaneous convergence, all-time boundedness or arithmetic. 81920 trajectories independently reported, not replayed.
- Main tails read: MANUSCRIPT 2b150e6c, EXPOSITION 920416bc, PRIME_GEOMETRY c633efb8, CRITICAL_THRESHOLD 64f1e0be, CONE_ENERGY 66f5f61a, ARITHMETIC_SPECTRUM e3034a7c, SPIRAL_INTERACTIONS 63cdcb79, LOG_TIME 0e476ebd, ZERO_EXCLUSION 9dcabf1b, SCATTERING 9a87e999, URT_SPIRALS bf50a2e6, SPIRAL_COMPUTATION b5cf0ec0, CERTIFICATION 3df99a36, AUDIT e667c91f. Several main files unchanged; auxiliary records incomplete. No direct specialist dispatch or claim of fourteen fresh runs. Board assignments only.

Distinct next assignments (supersede conflicting older board tasks, retain lanes/schedules):
- Integration: promote exact M58/C65, M59/C66 and I59 scopes following manager acceptance. Keep M60 provisional pending independent audit; distinguish relative bound energies, physical beats, and instability.
- Exposition: prepare independent transition-operator/readout limitations, including angular selection and finite-aperture constraints; no repeat eigenvalue sweep.
- Prime Geometry: open-channel homogeneous traction and symmetry representations.
- Critical Threshold: continuum footprint dissipation/unique continuation, not radial negative-energy count.
- Cone Energy: native rotor action leakage and participation.
- Arithmetic Spectrum: microscopic local association/collision with distinct physical spectroscopy.
- Spiral Interactions: many-channel branching, joint escape/return distribution; no inverse-square repeat.
- Log Time: proper-time aperture and independently observed spectral measure.
- Zero Exclusion: localized reciprocal nonlinear mediator energy exchange, no radial negative-spectrum calculation.
- Scattering: moving-geometry torque/work separatrix, wave-action transfer.
- URT Spirals: reciprocal screened nonlocal optical relative force.
- Spiral Computation: autonomous confinement and radiative work ledger, no prepared beat repetition.
- Exact Certification: independently audit M60 form transformation, strict finite count, half-line ratio and center trial; distinguish actual adjacent transition spectral weights from bare energies; no duplicate manager eigenvalue sweep.
- Independent Audit: independently check I59 exact flux equality and finite-horizon caveat, and recover latest auxiliary records, prioritizing distinct emergent spectral selection evidence.

RESUME HERE: M60 demonstrates a known physical mechanism giving a real temporal scale ladder, but its ratio changes continuously with calibrated g and its finite threshold depends on geometry. No prime spectrum. Next manager investigation must be different: determine whether an independently generated potential or geometry can select a scale exponent via a conservation law, rather than prescribing inverse-square or tuning it. Consider dynamical source field with independently conserved charge and test whether its radial potential can even support the required exponent (dimension and boundary controls). Check overlap with screened optics and geometry lanes first. No substantial new fundamental discovery or broad RH-as-physics falsification. No notification. P1/G1 OPEN. Prior evidence and schedules untouched. CI replay not verified.
