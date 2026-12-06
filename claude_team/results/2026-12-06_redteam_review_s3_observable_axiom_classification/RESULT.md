# REVIEW of s3.observable_axiom_classification (P3.1): AGREE. Theorem A (63 cells), Theorem B (511 subsets), the executable steps of Theorem C and h_eff(c) on orbit 1 all re-derive exactly. The archived quartet is the native K₁ source measure on exactly 32 classes in 4 unselected Q24 orbits; five nits

- Problem: P3.1 (review of `claude_team/results/2026-12-04_s3_observable_axiom_classification/`)
- Lane: redteam
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (inherits the reviewed result's class)
- Review: n/a (this is the red-team review; it sets the reviewed result's state to `agreed`)
- Executed: sandbox 2026-12-06 (exit 0, 34/34 checks, 4.3 s; python-flint 0.9.0, sympy 1.14.0, cathedral_engine).
  Team CI: see the session's final message.
- Check: `redteam.review_s3_observable_axiom_classification`

## Statement

The full review is `../2026-12-04_s3_observable_axiom_classification/REVIEW.md`. Executed in the sandbox by
`certificate.py`, which neither imports nor runs the s3 certificate or `observable_map_search.py`:

1. **Provenance (native operators, all 768 classes).** Take K = H + c·Abar, with Abar the 60-element Reynolds average of
   A = (I − Q)ᵀ(I − Q) and the hidden source G = U_h(P3+P5)U_hᵀ. Its source measure, at c = 1, equals the archived
   quartet (266/15: 4, 389/20: 2, 391/20: 2, 521/30: 0) on exactly 32 of 768 classes. Those classes lie in 4 Q24
   orbits, none of them the selected orbit 1 (Q82 2c). On all 8 classes of orbit 1, H and Abar act as the scalars
   (16, 4/3), (18, 27/20), (18, 33/20) and (16, 3/2) on four rank-4 branches, with source weights 4, 2, 2 and 0. So
   μ_c = 4δ(16 + 4c/3) + 2δ(18 + 27c/20) + 2δ(18 + 33c/20) for every c (Q82 2b).
2. **Values.** m₀ = 8, χ = 8712570/20229167, m₁ = 2234/15, m₂ = 500201/180, κ = 1/χ, mean = 1117/60,
   variance = 5627/7200 and h_eff = 80916668/4356285, exactly as stated.
3. **Theorem A.** All seven rows of the axiom table re-derive, with each Δ:
   - holding cells by symbolic identities;
   - failing cells by exact counterexamples;
   - RGW by explicit Schur complements of rational Gram forms in an orthogonal, unnormalised basis.
4. **Theorem B.** 24 of the 511 subsets leave exactly one of the six. Exactly two of them are minimal:
   {CLi} → mean and {CLe, RGW} → χ.
5. **Theorem C.**
   - The archived measure Schur-reduces onto its source line to 8·δ(h_eff).
   - The RGW + P chain to a constant is explicit.
   - Within α·m₀ + β·χ, RGc forces αβ = 0.
   - h_eff < mean < RMS gives three distinct CLi values.
6. **h_eff(c) on orbit 1.** h_eff(c) = 72(c+12)(3c+40)(11c+120)/(1691c² + 40800c + 244800), strictly increasing on
   c ≥ 0 (the numerator of dh/dc has positive coefficients), with h_eff(0) = 288/17. At c = 1 the selected value is
   5272488/287291 ≈ 18.352, not the archived 18.575.

Verdict **AGREE**, with five nits and no statement change:
1. The Statement should say "on unselected classes", not leave it to the Scope.
2. The cited Q82 inputs are now executed.
3. "Every cell executed" means proved, with executed checks.
4. RP acts only as positivity, which is the regularity step in C5.
5. The zero measure (B = 0) sits outside f: (0,∞)² → ℝ.

## Proof / construction

See `REVIEW.md` §"How it was re-derived" and `certificate.py`, parts A–F. Part A rebuilds the native operators. That
code reuses this lane's own `s2.gate_a_ledger` review machinery: flint charpoly factorisation and CRT idempotents on
the χ₄-isotypic 16-space. It adds a test that H and Abar act as scalars on each branch, which gives the whole
c-family at once.

## Scope (the hypotheses this holds under)

The review holds for the operators and universe of the reviewed result: the traced source spectral measure, static
reduction, and universal rules. It holds for the archived quartet and the orbit-1 family of K = H + c·Abar. Theorem
C's step "an additive function bounded on an open set is linear" is classical and is not executed. That step is used
by the author as well.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `results/2026-12-04_s3_observable_axiom_classification/` | the reviewed result | pending → agreed | its check passes in the sandbox (`team_ci.py run --only`, 3.0 s) |
| `research_archive/2026-11-13_q82_oriented_source_weights/` (Q82 2b, 2c) | orbit-1 poles and weights of K_c; archived poles on 32 unselected classes | closed internally | re-derived here from engine operators (part A), not by running Q82 |
| `research_archive/cathedral_arf_runner/observable_map_search.py` | hard-codes the archived atoms and weights | conditional | read, not run |
| `results/2026-12-06_redteam_review_s2_gate_a_ledger/` | this lane's χ₄-space machinery; orbit identification | agreed review | code pattern reused; the orbits are taken from `hs.selected_orbit()` |

## What stays open

- s3's own next step (channel resolution; the escape from C3) is untouched by this review.
- Nothing here fixes c. The selected value h_eff(c) waits on Gate A (Q85).

## Final comparison (measured values, if any; never used upstream)

None.
