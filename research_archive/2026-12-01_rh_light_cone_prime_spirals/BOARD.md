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
