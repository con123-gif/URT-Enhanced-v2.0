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
