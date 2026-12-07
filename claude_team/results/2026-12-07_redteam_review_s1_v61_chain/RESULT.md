# REVIEW of the s1 v61 chain (P1.2a → P1.2b → P1.3a → P1.3b → P1.3c): AGREE on all five. The symmetry group, the site and link classifications, the flat-link spectra, the Hankel/reduced-norm single-pole criterion and Corollary 1 of every tie re-derive by a different method from the archived operator; seven nits, no statement change

- Problem: P1.2 / P1.3 (review of five s1 results on the archived v61 Wilson operator, one review per the LEAD DIRECTIVE of 2026-12-07 04:30/08:35)
- Lane: redteam
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (inherits the reviewed results' class)
- Review: n/a (this is the red-team review; it sets the five reviewed results' state to `agreed`)
- Executed: sandbox 2026-12-07 (exit 0, 38 299 checks, 4.8 s; numpy, sympy 1.14.0, python-flint 0.9.0). Team CI: see the session's final message.
- Check: `redteam.review_s1_v61_chain`

## Per-result verdicts

| Result | Verdict | What re-derived (by this review's own construction) |
|---|---|---|
| `s1.v61_site_matter_factor` (P1.2a) | **AGREE** | (i) all 8 generators exact covariances on all 1056 half-terms; 96 signed permutations (B₃ × ℤ₂); translations transitive. (ii) the 1-dim table for all four χ. (iii) for χ ∈ {1, ε}. (iv) and Cor. 1–3 follow (dim (1,1) = 4 from the established `s1.map_spec`). |
| `s1.v61_link_dressed_deformations` (P1.2b) | **AGREE** | (i) S₀(e_k) ∈ 𝒢 (exact), ∉ 𝒢₀ (merges 𝒢₀ link orbits); 𝒢₀ orbits 144/48/144/144/48, 𝒢₁ orbits 144/384. (ii) dim 10, (iii) dim 4 for every tie; the table's F's span each space, site-uniform up to s_l. (iv) χ = 1 space = span{K_s, W_s, K_t, W_t}. Cor. 3: the temporal holonomy direction lies in the χ = s₀ space only; uniform spatial phases in none. |
| `s1.v61_wilson_family_pole` (P1.3a) | **AGREE** | (i) all four flat-link identities exact. (iii) det X(c) closed form exact over ℚ at two random rational points; spectrum and 96/96 sea. (iv) the Hankel identity symbolically; αβ = 0 ⇒ one exponential. (v) c₀ ∈ 𝒞₀, E₀ = −ln(1 − M) by arb. Cor. 1 algebra exact (C7). |
| `s1.v61_t_tie_holonomy_pole` (P1.3b) | **AGREE** | (i) flat-link forms, (ii) holonomy identity ∂_φK_t = TB, ∂_φW_t = −TA, exact. (iv) ring coefficients a′, α′, β′ from the exact p = 0 projection; ring det = D₆ symbolically. (v) and Cor. 1 via N(B) = α′₊·conj(β′₊) and c₂, c₄. Cor. 2: z₀ = β′/a′. |
| `s1.v61_all_ties_reduced_norm` (P1.3c) | **AGREE** | (i) uniform flat-link forms for all ties. (ii) p = 0 ring A⊗1 − B⊗T − C⊗T⁻¹ for all 20 pieces; C = γ₅B†γ₅; 2B per tie. (iii) det₄ = N² on 𝒜; N(B) table per tie; the criterion against exact finite-ring block-Hankel ranks and ℂ* root counts at 8 points (both Cor. 4 points included). Cor. 1 (c₂, c₄ per tie) and Cor. 2 (z + 1/z for P and ε; z₀ for T) exact. |

## How it was re-derived (the method differs from the author's)

No s1 certificate is imported or run by the review certificate. The only archived input is `Newton_Cathedral_Full_v61.py`
(R_EXACT, M_EXACT, SITES, DIRECTIONS, `gamma_matrices`, `wilson_operator_from_links`), imported unmodified.

- **A (P1.2a).** The operator is rebuilt as 1056 half-terms in D-language with r kept as a separate coordinate, so all
  arithmetic is exact (dyadic) and matches the archived builder at random links. The 8 generators (and the 3 slice
  translations) are built from scratch with unnormalised spinor factors. ε is *derived* from the mass term
  (Sγ₅S† = det σ·γ₅). Each half-term is matched to a unique unit-phase image, both halves of a link going to one link
  with conjugate phases. The covariance ρh(θ)ρ† = εh(θ′) is then confirmed on the archived float builder. The site
  problem is reduced by translation transitivity (S = 1, all characters +1) to Herm(4), and solved by an exact sympy
  nullspace.
- **B (P1.2b).** Orbit/Schreier computation. Transport maps along link orbits and Schreier constraints at each orbit
  representative, in the real Clifford monomial basis {γ_A, iγ_A}, where every generator acts by a signed permutation.
  The fixed-space dimension is an exact rank. The author's route (per the RESULT) is a direct solve on the 16 896-dim
  space.
- **C (P1.3a–c).** Exact flat-link operator identities. Exact ℚ determinants (python-flint, 192 × 192). The 6-ring
  Hankel identity and D₆ as sympy polynomial identities. An exact p = 0 projection of every piece. The single-pole
  criterion is tested against the exact finite-ring propagator: the block-Hankel rank (flint over ℚ, realified) and
  the direct ℂ* root count of z⁴det₄(A − zB − C/z), computed without using N.

## Proof hunt (after the re-derivation)

- **Inputs.** No fitted or measured inputs: R and M are the archived exact fractions, unmodified. No random or
  synthetic stand-ins: every operator is the archived one or a piece defined from its term structure. The five s1
  checks pass in the sandbox via `team_ci.py run --only` (4.0 s, 17.3 s, 16.1 s, 14.2 s, 1.3 s).
- **Tolerances.** The s1 float tolerances (1e-11 … 1e-15) appear only in cross-checks against the float archived
  builder and in numerical spectra. The claims themselves rest on exact steps. No tolerance games.
- **Scope.** The Scope sections are accurate:
  - Hypothesis L and the tie are premises.
  - Flat links only.
  - C13 is a stated reading (vacuum, one pair of exponentials).
  - P- and T-rows are 𝒢₁/𝒢₀ statements.
  - No gate closed, no physical identification.

## Nits (no statement change)

1. **P1.3c (iii).** The bold "C13 ⟺ N(B) = 0" needs "and ⟨A,C⟩ ≠ 0" (stated in the sentence before it). With
   ⟨A,C⟩ = 0 the ring is static, and has no pole.
2. **P1.2b table, ε row.** The two temporal F's are listed as (γ₅, iγ₅γ₀), which is (TB, TA) in P1.3c's labels. For P
   and T the order is (TA, TB). As a basis this is immaterial (the review certifies equality of the pairs as sets).
3. **P1.3a (iv) / P1.3b Cor. 2 orientation.** With the archived forward hop at block (t, t+1) (T[t,t+1] = 1):
   - α = 0 gives g(t) = βᵗa⁵⁻ᵗ/(a⁶ + β⁶), P1.3b's form;
   - β = 0 gives a geometric g(1..5) with ratio a/α.

   Both cases are one exponential, as stated.
4. **P1.2a (iii).** It holds because the diagonal blocks of h(θ) are m·γ₅ for every θ: no link joins a site to itself
   (checked), and m ≠ 0. The proof could say this in one line.
5. **P1.3a (iii).** The det closed form is re-derived here from (i) by Fourier block-diagonalisation (text). It is
   checked exactly at two rational points, which is not a symbolic proof. The spectrum is checked in floating point at
   one point.
6. **Not executed by this review** (the author's checks pass in the sandbox):
   - P1.3a Cor. 2's 16-pair cone grid;
   - P1.3a Cor. 3's κ_s shift of 0.76 at the Q53 links;
   - P1.3b Cor. 2's O(t⁴) expansion of E (checked by hand from the exact E formula);
   - P1.3c Cor. 2's 0/192 sea at e_on = 3.
7. **Precision of "single simple pole".** On the finite antiperiodic ring this means one pair {z₀, 1/z̄₀}: complex
   rank 4 of the 4 × 4-block Hankel of g(1..5), against 8 for two pairs. This is how the review executed it, and it is
   consistent with all three statements.

## What stays open (unchanged by this review)

- Whether 𝒢₁ is all of 𝒢 modulo gauge. It would decide whether the P- and T-rows hold for the full group; they can
  only shrink.
- Non-flat links (κ_s, SG act). The photon-pole reading of C13. C12 (normalisation) in every tie.
