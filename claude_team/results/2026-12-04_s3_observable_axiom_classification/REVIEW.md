# Red-team review of `s3.observable_axiom_classification` (P3.1)

- Reviewer: redteam, 2026-12-06, session started 22:57 UTC.
- Verdict: **AGREE**. Every claim of the Statement re-derives exactly by a different method:
  - the six archived values and h_eff;
  - all 63 cells of Theorem A, including each Δ;
  - Theorem B, by enumerating all 511 subsets;
  - every executable step of Theorem C;
  - the orbit-1 family h_eff(c), its monotonicity and h_eff(0) = 288/17.

  The review also executes two inputs the author only cited, both from native operators: the orbit-1 poles and
  weights of K_c (Q82 2b), and the location of the archived quartet on 32 unselected classes (Q82 2c). Five nits
  follow. None changes a statement.
- Review certificate: `claude_team/results/2026-12-06_redteam_review_s3_observable_axiom_classification/certificate.py`,
  check `redteam.review_s3_observable_axiom_classification` (claim = review). Executed in the sandbox: exit 0, 34/34
  checks, 4.3 s. Team-CI verdict: see the session's final message and `lane.py status`.
- The s3 check itself (`s3.observable_axiom_classification`) passes in the sandbox through `team_ci.py run --only`
  (3.0 s). It has no floats and no tolerances. The archived script it calls hard-codes the atoms (it does not build
  them), so the author's A1–A3 confirm transcription, not provenance.

## How it was re-derived (the method differs from the author's)

The author takes the archived atoms (266/15, 389/20, 391/20, 521/30; weights 4, 2, 2, 0) as given. The author also
cites the orbit-1 poles of K_c from Q82 and decides the axiom cells on a fixed battery. The review certificate
neither imports nor runs the s3 certificate or `observable_map_search.py`.

**A. Provenance, from native operators.** The certificate takes H_bits, U_h(P3+P5)U_hᵀ, Q2, the dictionary index and
the code-frame A5 action from `cathedral_engine`. It forms 240·Abar as the 60-element Reynolds average of 4A, with
A = (I − Q)ᵀ(I − Q), for every one of the 768 proper-A5 classes. For each class it then computes the source measure
μ = Σ_λ tr(P_λ G) δ_λ of K = H + c·Abar on the χ₄-isotypic 16-space. The method is a python-flint charpoly
factorisation followed by CRT spectral idempotents; G lies in that space, so nothing outside it is seen.
- **The archived quartet sits on unselected classes.** At c = 1 (the 2026-11-10 Kbar), the archived quartet (266/15: 4,
  389/20: 2, 391/20: 2, 521/30: 0) is the source measure on exactly 32 of 768 classes. Those classes lie in 4 Q24 orbits,
  none of them the selected orbit 1. This re-derives Q82 2c.
- **Orbit 1, for every c at once.** On all 8 classes, K₁ has four rank-4 branches. On each branch H and Abar act as
  scalars:

  | (h, a) | source weight |
  |---|---|
  | (16, 4/3) | 4 |
  | (18, 27/20) | 2 |
  | (18, 33/20) | 2 |
  | (16, 3/2) | 0 |

  Hence K_c = h + c·a on that branch for every c, and μ_c = 4δ(16 + 4c/3) + 2δ(18 + 27c/20) + 2δ(18 + 33c/20) exactly.
  A direct recomputation at c = 2 and c = 1/3 agrees. This re-derives Q82 2b, which the author cites.

**B. Values.** From the rebuilt measure (Fractions):
- m₀ = 8, χ = 8712570/20229167, m₁ = 2234/15, m₂ = 500201/180;
- κ = 1/χ, mean = 1117/60, variance = 5627/7200;
- h_eff = 80916668/4356285.

All are exactly as stated.

**C. Theorem A.** Each holding cell is decided by a symbolic identity on generic two-atom measures (sympy) for CLe, N
and RGc (with Δ = −1, 1, 2, 1, 1, 2, 1). Each failing cell is refuted by an exact rational counterexample. These differ from
the author's battery except in RGW and P, where both use the simplest examples. The other columns are decided as
follows.
- **G.** The moments m₋₁, m₀, m₁, m₂ are unchanged by a rational Cayley orthogonal on a 5-dimensional V with a rank-2
  source.
- **RP.** The variance passes by the Lagrange identity (symbolic, 3 atoms). As a sanity check, all seven rows are ≥ 0 on
  300 deterministic positive rational measures.
- **CLi.** The mean and h_eff pass because each is a ratio of two additive moments. The variance fails on δ₁ + δ₃ and
  δ₅ + δ₇ (variance 1 each, union 5).
- **RGW.** The Schur complements are computed in an orthogonal, unnormalised basis, from the rational Gram form
  M = QᵀHQ. This avoids the inverse-block identity, which is checked separately (symbolic 3×3, dim V_s = 2). There are
  three instances: the archived measure with a rank-1 source, a 3-of-5-dimensional split with a rank-2 source, and
  [[2,1],[1,2]]. On all three, m₀ and m₋₁ survive and the other moments do not.
- **P.** Every row fails: δ₁ + δ₂ and δ₁ + δ₃ share their lowest pole and residue, but each row differs between them.

All seven rows equal the stated table.

**D. Theorem B.** Of the 511 non-empty subsets, 24 leave exactly one of the six. Exactly two of those are minimal:
{CLi} leaves the mean and {CLe, RGW} leaves χ. No other single axiom leaves exactly one. No row of the six satisfies
RGi, P, or both RGW and N.

**E. Theorem C.**
- **C1.** The archived measure, realised with r = 1 (H = diag(266/15, 389/20, 389/20, 391/20, 391/20, 521/30),
  b = (2,1,1,1,1,0)), Schur-reduces onto ℝb to 8·δ(h_eff).
- **C4.** The chain is explicit. δ₁ + 9δ_{27/7} and 3δ₂ + 7δ_{42/11} carry the pole data of δ₁ and 3δ₂, and both have
  (m₀, m₋₁) = (10, 10/3), the pair of 10δ₃. The general parametrisation was checked symbolically. The author's
  construction (M₁ = max(w/a, w′/a′) + 1, M₀ = max(a, a′)(M₁ + 1)) was also checked by hand: v > 0, b > a and
  M₁ > w/a all hold.
- **C5.** With RGc, α·m₀ + β·χ reduces to α·m₀ (Δ = 0) or β·χ (Δ = −1); this was solved exactly for Δ ∈ {−1, 0, 1, 2}.
  The author's boundedness step was also checked by hand: additivity and f ≥ 0 give f(x, y) ≤ f(2, 2) on the ball of
  radius 1/2 about (1, 1).
- **C6.** h_eff < mean < RMS (RMS² = 500201/1440) are three different values on the archived data.

**F. h_eff(c).** On orbit 1 the measure of part A gives h_eff(c) = 72(c+12)(3c+40)(11c+120)/(1691c² + 40800c + 244800)
identically. The numerator of dh/dc is 4017816c⁴ + 193881600c³ + 3505075200c² + 28134604800c + 84602880000, which has
positive coefficients, so h_eff is strictly increasing on c ≥ 0. Also h_eff(0) = 288/17.

## Hunt (after reading the proof)

- Fitted or measured inputs: none. δ⋆ and δ_cl do not enter. No measurement is compared.
- Synthetic stand-ins: none. The archived quartet is a native K₁ measure (part A). The test matrices in Theorem C are
  generic instances of a universal statement, not stand-ins for a named operator.
- Branch or sign errors: none. The author's counterexample arithmetic was checked: CLe on δ₁ + δ₂ gives 2/3 vs 3, 3/2
  vs 3, 1/4 vs 0 and 4/3 vs 3. CLi on δ₁ + δ₂ ∪ δ₃ + δ₄ gives 1/4, 1/4 → 5/4.
- Tolerance games: none. Everything is exact, in both certificates.
- Unexecuted claims: the classical step in C5 (an additive function bounded on an open set is linear) is cited, not
  executed. That is correct and is stated as classical. The Q82 inputs that were cited are now executed (part A).
- Scope: stated carefully. The Scope section limits the result to the traced universe, static reduction and universal
  rules, and it names channel resolution as the escape from C3.

## Nits (no statement changes)

1. **Say "unselected" in the Statement, not only in the Scope.** The Statement says the archived instance "comes from
   the conditional chronology operator Kbar = H + Abar with the native hidden P3/P5 source". It is that, but only on
   32 classes in 4 Q24 orbits, none of them the selected orbit 1. The Scope says so. A reader of the Statement or of
   Theorem A's table alone would take 18.575 for the selected value. On the selected orbit at the same c = 1,
   h_eff = 5272488/287291 ≈ 18.352 (executed here). Theorems A–C are universal, so nothing changes.
2. **The cited inputs are now executed.** The Scope's "orbit-1 poles and weights of K_c are cited from Q82, not
   re-derived here" and the ledger's "(4,2,2,0) … cited, not re-executed" are now covered by this review's part A.
   That part was executed from `cathedral_engine` operators. The author's A1–A3 parse and run a script that
   hard-codes the atoms, so they check transcription, not provenance.
3. **"Every cell executed exactly" (Theorem A) slightly overstates.** The holding cells of G and RGW are proved by
   general arguments: cyclicity of the trace, and the block-inverse identity. They are executed only at fixed sizes
   (symbolic 3×3) and on instances. Read it as "every cell proved, with an executed check".
4. **RP is a positivity label.** The axiom used is F ≥ 0 on positive measures. It holds for all seven rows, so it never
   discriminates in Theorems A and B. In C5 its only role is as the regularity condition that excludes the
   non-measurable Cauchy solutions. Boundedness below on an open set would do; positivity then gives α, β ≥ 0. The
   name does not add the Osterwalder–Schrader content it suggests.
5. **The zero source.** Under the Statement's definition, the zero measure (B = 0) is a finite positive atomic measure.
   F(0) is then a free extra value outside C1's f: (0,∞)² → ℝ, and C3 and C4 give "constant on non-zero measures".
   In C5, CLe forces F(0) = 0. Read 𝒰 as rules on non-zero measures.

## Review state

Set to `agreed` in `RESULT.md`. The Lead may promote once team CI passes.
