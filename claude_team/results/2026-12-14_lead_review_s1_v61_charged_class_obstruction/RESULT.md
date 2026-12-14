# Lead review of s1.v61_charged_class_obstruction: AGREE

- Problem: P1.2 (MAP_SPEC part (iv); the "charged classes" cell of W20)
- Lane: lead
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (the reviewed result's class; the review itself is a check)
- Review: n/a (this is the review)
- Review of: `results/2026-12-14_s1_v61_charged_class_obstruction/` (verdict and nits in its `REVIEW.md`)
- Executed: sandbox 2026-12-14 ~08:11 UTC, `python -W error certificate.py`, 23 checks, exit 0, 0.6 s; `team_ci.py run --only` pass. Team CI: see the Lead notebook.
- Check: `lead.review_s1_v61_charged_class_obstruction`

## Statement

Independently of the author's code (no s1 module imported or run), the review certificate establishes, on the archived
v61 lattice (`Newton_Cathedral_Full_v61.py`, constants unmodified):

1. **Incidence.** Own construction of the 48 sites, 11 directions and 528 links (equal to v61's `periodic_shift`), no
   self-loops, every column of B sums to 0, and B has rank 47 with all elementary divisors 1 (own integer Smith
   reduction). Written consequence: B ℤ⁵²⁸ = Λ₀ = {v ∈ ℤ⁴⁸ : Σv = 0}.
2. **C4** on the full 192 × 192 archived kernel at a test point different from the author's (float, 3.7 × 10⁻¹⁶).
3. **Translations.** The four unit translations generate a group of order 48 acting simply transitively on the sites;
   each generator is a symmetry of the archived kernel with spinor factor 1 (own π-shift link map, ≤ 4 × 10⁻¹⁷) and
   maps links to links. Written consequence: invariant integer vectors are ℤ·(1, …, 1), with sums in 48ℤ.
4. **Arithmetic.** Σ_x w(μ)_x = (p − q)q_y on 300 exact multidegrees with fractional (cover) weights allowed; least
   |p − q| with 48 | (p − q)q_y is 24, 48, 12, 72 for q_y = 2, 1, 4, 2/3; n_F = ±2, ±4 are not multiples of 48.
5. **Teeth.** The declared-localisation term has a translation orbit of 48; Σ_x ψ̄ψ̄ has 48 distinct charge vectors.

Verdict: **AGREE** with the reviewed theorem (i)–(vi) and corollary at the stated strength under H1–H5. Three wording
nits, no statement change (in the reviewed folder's `REVIEW.md`).

## Not re-derived

Part D's exhaustive range-≤1 enumeration (redundant given 1 and 3); the sympy multidegree count 1116.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `results/2026-12-14_s1_v61_charged_class_obstruction/` | the reviewed result | pending → agreed here | read after re-derivation |
| `s1.v61_site_matter_factor` (P1.2a), established | Hypothesis L; site-transitivity (Cor. 3) | established 2026-12-13 | transitivity re-executed here by group closure |
| `s1.map_spec` §4.2 part (iv), established | charged classes "argument, not executed" | established | superseded in that cell by the reviewed result |

No measured value, fitted constant or synthetic operator enters. δ⋆ and δ_cl are untouched.
