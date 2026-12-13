# Review: s2.gate_a_c_obstruction (P2.3, the c slot)

- Reviewer: lead (2026-12-13 12:10 UTC). The red team has not run since 2026-12-07 09:23; this was item 1 of its directive order.
- Verdict: **PARTIAL by scope, nothing disputed.** The obstruction's own content (Lemma 1, Theorem 2, Classification 3,
  Observation 5) is AGREED; Corollary 4's clauses that cite the four constituents are not re-derived here.
- Check: `lead.review_s2_gate_a_c_obstruction` (`results/2026-12-13_lead_review_s2_gate_a_c_obstruction/`), sandbox,
  50 checks, exit 0, about 30 s. No s2 code imported or run.

## Method (independent of the author's)

Read the Statement only, then rebuilt: 240·Abar_D by expanding the Gram matrix, 240·I − 2S − 2Sᵀ + Σ_g P_g XᵀX P_gᵀ, with S
the engine's `twirled_chronology_code` (the author loops over Y = (2I − X)ᵀ(2I − X)); checked equal to s3's `abar240` on D₀.
Own Walsh matrix and compressions; characteristic polynomials by sympy (Berkowitz) instead of python-flint; lines as sympy
radicals; crossing values deduplicated by mpmath at 60 digits plus `minimal_polynomial(a − b) = x` (no arb); observed flags
by the Krylov criterion (a line is seen by v iff its factor divides the v-relative minimal polynomial) instead of
g_i(B)v ≠ 0. Base orbits from Q65's archived certificate (executed unmodified), as in the result's Setting.

## Agreed (executed here)

- Lemma 1 on all 768 classes: every Abar_D symmetric and commuting with the seven Walsh projectors; the record's H is
  2k(6 − k) on block k. Positivity: structural (twirled Gram), numerically sane on D₀.
- Classification 3, every number in the table: lines 18/18/16/18; observed lines exactly as listed; crossing pairs
  38 (0/14/24), 36 (2/13/21), 27 (2/11/14), 43 (1/14/28); distinct values 36/36/27/39; proportional pairs 2/0/0/0; gap
  kinks 48/120/none/48; charpolys constant on each orbit; every factor of degree ≤ 2.
- The c_structure nit: 38 pairs on the bridge orbit fall at 36 values, the two doubled values being 6/(1/2 ± √5/15).
  Orbit X's four coincidences 60/7, 60, 180 ∓ 72√5 are dark–dark, two pairs each.
- Observed–observed crossings: 40/(12 ± √37) (orbit 3), 120/(56 ± 3√37) (orbit 5), 120/(4 + 3√29) (orbit X); none on orbit 1.
- Named values 40/3, 48 ∈ C₁; 48 ∈ C_X; 120 ∈ C₃. Observation 5's two 9/8 identities and their dark Walsh-4 partners.
- Theorem 2's three arguments are correct as one-line proofs given these inputs (slopes ≥ 0 with λ = 0 only on (0, 0);
  ratios of two affine lines are Möbius; differences of distinct lines are affine and non-zero).

## Not re-derived

- Corollary 4 (i) (c_structure Th 3 (a)–(d)), (ii) (the 14 walls' partner names: dark_line_types Th 5, soft_lines_hecke
  Cor 6), (iii) (no-crossing and KMS/Gibbs: sigma_principles Th 2, 3). These four constituents are themselves pending review.
  The parts of (i) and (iii) that are crossing counts (0 obs–obs on the bridge orbit; (Σ) = 48 on orbits 1 and X) are
  re-derived above.

## Nits (no statement change)

1. (M2) as stated is for **line-labelled** ratios. A ratio of order-indexed poles (say lowest over second-lowest) is
   piecewise Möbius with breaks at crossings, so it can have an isolated extremum, but only at a crossing value. The
   conclusion "every isolated selected value lies in C_b" still holds; the sentence "never an isolated value" should read
   "for line-labelled ratios".
2. The "multiplicities sum to 64" bookkeeping depends on counting a quadratic factor's two roots each with the factor's
   exponent; fine, but worth one comment line in the certificate.
3. Corollary 4's sentence "no principle of type (M1), (M2) or (O) ... selects c" is slightly stronger than Theorem 2, which
   says (O) **can** select crossing values. The bold line is right only with the next sentence ("needs a postulate that
   names one crossing"); read them together.
