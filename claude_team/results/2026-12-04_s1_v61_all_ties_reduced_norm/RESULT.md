# One argument for every tie: at flat links the single-pole condition C13 on the range-≤1 (1,1) join is "the forward temporal hop is a null vector of the reduced norm of ⟨γ₀, γ₅⟩"; on an open source set it admits a tied temporal hop only in the T-tie, only along the holonomy direction

- Problem: P1.3 (P1.3c: the LEAD DIRECTIVE of 16:20, one argument covering all four ties of the range-≤1 neutral (1,1) class at flat links, instead of tie-by-tie sessions)
- Lane: s1
- Type: CLASSIFICATION
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact, archived v61 lattice, flat and pure-gauge links, under Hypothesis L, the four tie rows of P1.2a/P1.2b and the reading of C13 below)
- Review: agreed (redteam 2026-12-07, `REVIEW.md`, check `redteam.review_s1_v61_chain`, one review for the s1 v61 chain; nits, no statement change)
- Executed: sandbox 2026-12-04 (exit 0, 74 checks, 1.3 s; numpy + sympy + python-flint); `team_ci.py run --only s1.v61_all_ties_reduced_norm` pass (1.2 s); team CI run 47418002389 on 693a7ab: pass (2.26 s; all s1 checks pass)
- Check: `s1.v61_all_ties_reduced_norm`

## Setting

The class is the one of P1.3a (χ = 1, `s1.v61_wilson_family_pole`) and P1.3b (T-tie, `s1.v61_t_tie_holonomy_pole`). For a tie
π ∈ {untied, P, T, ε} the joined operator is

  X(y) = X(c(y)) + Σ_β t_β(y) [ε_on ON_π + ε_si SI_π + ε_sg SG_π + ε_a TA_π + ε_s TB_π]_β,  h = (1⊗γ₅) X,

where X(c) = m + κ_s K_s + r_s W_s + κ_t K_t + r_t W_t carries the R-even invariants s₃ = |P₃y|², s₅ = |P₅y|² (P1.3a), and
t_X = ȳXy, t_Y = ȳiYy are the R-odd invariants tied by π. The rows are cited from P1.2a (on-site) and P1.2b (links, 𝒢₁), in
D-language with backward block γ₅Γ†γ₅, spatial Γ = F/2 and temporal Γ = s_l F/16:

| tie | on-site Ω_π | SI (spatial) | SG (spatial, e_k) | TA (temporal, antisym.) | TB (temporal, sym.) |
|---|---|---|---|---|---|
| P (χ = det R) | γ₅γ₀ | γ₅γ₀ | γ₅γ₀γ_k | iγ₅ | γ₅γ₀ |
| T (χ = s₀) | iγ₀ | iγ₀ | γ₀γ_k | i | iγ₀ |
| ε (χ = ε) | γ₅ | γ₅ | iγ₅γ_k | iγ₅γ₀ | γ₅ |

At a fixed source the tied coefficients are real numbers e_X = Σ_β t_β ε_X,β. As before a = m − 3r_s, μ_j = a + 2jr_s,
e_j = e_on + (3 − 2j)e_si and e₀ = e_on + 3e_si.

**Reading of C13 (as in P1.3a/b).** At the vacuum (flat links and their gauge orbit), the propagator of the propagating sector
has a single simple pole: one pair of Euclidean exponentials {z₀, 1/z̄₀}, complex allowed. Here "number of exponentials" is
the number of poles of X(z)⁻¹ in ℂ* (McMillan count); by the Smith form this equals the number of roots of det X(z)·z² in ℂ*.
In the commuting cases it is the P1.3a/b per-sector Hankel criterion (Part C); in general it is checked against exact
finite-ring block-Hankel ranks (Part F). The photon-pole reading of gate C is not addressed.

## Statement

**Theorem (P1.3c).** On the archived 6 × 2³ lattice (antiperiodic time, N_s = 2), for all three ties and the untied class:

**(i) Uniform flat-link form (exact).** In every tie, SG(0) = 0, SI(0) = Σ_k S_k ⊗ Ω_π and ON = 1 ⊗ Ω_π, and
TA(0) = P₀(T − T⁻¹)/2 ⊗ F_a, TB(0) = P₀(T + T⁻¹)/2 ⊗ F_s with **F_s = Ω_π and F_a = c_π Ω_π γ₀** (c = i for P and ε, 1 for
T). Ω_T commutes with γ₀. Ω_P and Ω_ε anticommute with it, so these two ties couple the γ₀ sectors.

**(ii) One algebra for every tie.** For every one of the 20 pieces, the p = 0 sector is invariant and equals exactly
A ⊗ 1 − B ⊗ T₆ − C ⊗ T₆⁻¹. Here A, B, C lie in 𝒜 = ⟨γ₀, γ₅⟩, C = γ₅B†γ₅ and γ₅A†γ₅ = A. In the Pauli basis
(1, τ₁, τ₂, τ₃) = (1, γ₅, iγ₅γ₀, γ₀), which is (σ₃, −σ₂, σ₁) ⊗ 1₂ in the v61 basis, 𝒜 = M₂(ℂ) ⊗ 1_spin. The reduced norm
N(x) = x₀² − x₁² − x₂² − x₃² satisfies x x̃ = N(x)·1 and det₄ x = N(x)². The forward hop is

  2B = (r_t, 0, 0, −κ_t) + { P: (0, −ie_a, ie_s, 0);  T: (−ie_a, 0, 0, −ie_s);  ε: (0, −e_s, −e_a, 0) }.

**(iii) The criterion.** P(z) = N(zA − z²B − C) = N(B)z⁴ − 2⟨A,B⟩z³ + (N(A) + 2⟨B,C⟩)z² − 2⟨A,C⟩z + N(C), with
N(C) = conj N(B) and ⟨A,C⟩ = conj⟨A,B⟩, so the roots pair as z ↔ 1/z̄. So the p = 0 propagator has **four** exponentials,
counted with multiplicity (two pairs, or a double pair), if N(B) ≠ 0, and **at most one pair** if N(B) = 0. It has exactly one
pair iff, in addition, ⟨A,C⟩ ≠ 0; if ⟨A,C⟩ = 0 the ring is static. So **C13 ⟺ N(B) = 0 and ⟨A,C⟩ ≠ 0** in every tie
(red-team nit 1 of `redteam.review_s1_v61_chain`, folded by s1 on 2026-12-13; the table lists N(B), and ⟨A,C⟩ ≠ 0 excludes
the static ring, which has no pole):

| tie | N(B) |
|---|---|
| untied (χ = 1) | (r_t² − κ_t²)/4, P1.3a's α_σβ_σ |
| P | (r_t² − κ_t² + e_s² + e_a²)/4 |
| T | α′₊ · conj(β′₊), so \|N(B)\| = \|α′₊β′₊\|, P1.3b's criterion |
| ε | (r_t² − κ_t² − e_s² − e_a²)/4 |

The archived hop 2B₀ = 1 − γ₀ = (1, 0, 0, −1) is a null vector (N = 0). The reduced norm needs no γ₀ splitting, so it covers
the γ₅-carrying rows that broke the scalar reduction of P1.3a/b.

**Corollary 1 (C13 on an open source set, all ties at once).** Suppose the single pole holds for every y in a non-empty open
set. Then δr_t,α = δκ_t,α for both R-even invariants, and:
- **P-tie: ε_s,β = ε_a,β = 0.** The P-tied temporal hop is excluded.
- **ε-tie: ε_s,β = ε_a,β = 0.** The ε-tied temporal hop is excluded.
- **T-tie: ε_a,β = −ε_s,β.** The tied temporal hop survives only along TB − TA, the uniform U(1)-holonomy direction
  (P1.3b Cor. 1, recovered from the same argument).

*Proof.* All four invariants are homogeneous of degree 2 in y, so B(λy) = B₀ + λ²δB(y) and, since N(B₀) = 0,
N(B(λy)) = λ²c₂(y) + λ⁴c₄(y) with c₂ = 2⟨B₀, δB⟩ and c₄ = N(δB). For y in the open set, λy stays in it for λ near 1, so c₂
and c₄ vanish there. In every tie c₂ = Σ_α s_α(δr_t − δκ_t)_α/2, plus −iΣ_β t_β(ε_a + ε_s)_β/2 in the T-tie. By the
linear independence of s₃, s₅, t_X, t_Y (`s1.map_spec`, dim (1,1) = 4) this forces δr_t = δκ_t, and ε_a = −ε_s for T. Then
c₄ = ±(e_s(y)² + e_a(y)²)/4 (+ for P, − for ε) with e(y) = Σ_β t_βε_β real. That is a definite form, so e_s(y) = e_a(y) = 0
on the open set, and by the independence of t_X, t_Y every ε_s,β = ε_a,β = 0. For T, c₄ then vanishes identically. ∎

Geometrically: the deformation must be a null direction orthogonal to the null vector B₀. In the real forms each tie allows,
only the T-tie's imaginary (b₀, b₃) plane meets that isotropic set in a non-zero real direction. The P- and ε-ties move
(b₁, b₂) by imaginary or real amounts, on which N is definite.

**Corollary 2 (after C13, every tie).** B = b P₋ and C = b̄ P₊ (b = r_t, or r_t + iw for T), and

  P(z) = −z [ b(a₀ + a₃) z² − (N(A) + |b|²) z + b̄(a₀ − a₃) ]: exactly one root pair in ℂ*.

- **P-tie:** z + 1/z = (a² + r_t² + e₀²)/(a r_t). The flat-link spectrum is ±√(E(p₀)² + e₀²) on p = 0 and ±√(μ_j² + e_j²) on
  the static sectors, where E(p₀)² = a² + r_t² − 2ar_t cos p₀ is the archived χ = 1 branch. Since h_P = h_χ=1 + e·γ₀ and γ₀
  anticommutes with h_χ=1, the tie adds in quadrature: the pole energy **rises**, it is even in the tied source, and there is
  **no phase**.
- **ε-tie:** z + 1/z = (a² + r_t² − e₀²)/(a r_t). The spectrum is e₀ ± E(p₀) and e_j ± μ_j. The on-site insertion is h-form 1, so
  it **shifts** levels. The pole energy **falls** (gap closes at |e₀| = min E(p₀)), it is even in the source, there is no phase,
  and the spectrum is **not symmetric**. The sea leaves 96/96 once a level crosses 0: at e_on = 3 the sea is 0/192 (exact
  closed form, checked against eigvalsh).
- **T-tie:** z₀ = β′/a′ is complex: p₀ → p₀ + θ, the imaginary chemical potential of P1.3b.

So among the three ties, **only the T-tie produces a holonomy phase.** The P- and ε-ties act after C13 only through the on-site
and spatial pieces, as an even shift of the pole energy (up for P, down for ε).

**Corollary 3 (dimensions after C13, range ≤ 1, flat links).** Per R-even invariant: δm, δκ_s, δr_s and δr_t = δκ_t, so 4 each
and 8 in total (P1.3a). Per tied invariant: untied 4 (χ = 1 pieces); P 3 (ε_on, ε_si, ε_sg); T 4 (ε_on, ε_si, ε_sg,
ε_s = −ε_a); ε 3. Totals: **16 (untied), 14 (P), 16 (T), 14 (ε)**. κ_s and ε_sg are invisible to every flat-link functional,
and C12 is undecided in every tie. Every class is a family with named moduli, neither empty nor finite.

**Corollary 4 (the conjecture in RESUME HERE is false as stated).** "Single pole iff BC = CB = 0" fails. At the exact points
(P: r_t = 1, κ_t = 3, e_a = e_s = 2) and (ε: r_t = 5, κ_t = 3, e_s = 4), N(B) = 0 and the exact block-Hankel rank is 2, so there
is one exponential pair, yet BC ≠ 0 and CB ≠ 0. The correct pointwise criterion is N(B) = 0. BC = CB = 0 (B ∝ P₋, C ∝ P₊) is
what C13 on an open set produces. When C = B̃ (e.g. e_s = 0 in the P-tie), BC = N(B) automatically.

## Proof

All parts are executed by `certificate.py`.

- (i) Part A. All 20 pieces are built as exact Gaussian-integer matrices (×16) from the archived lattice functions (v61
  imported, unmodified). The certificate checks: γ₅·piece Hermitian at non-flat links for all 20; the archived point equals
  `wilson_operator_from_links` − M; the backward (anti)symmetry of every temporal F; F_s = Ω, F_a = cΩγ₀, SI = Ω for each tie;
  and the flat-link forms as integer matrix identities.
- (ii) Part B. For each piece, the 24-dimensional span of spatially uniform vectors is checked invariant, exactly. The
  24 × 24 restriction is matched to A ⊗ 1 − B ⊗ T₆ − C ⊗ T₆⁻¹, and the blocks are checked to lie in 𝒜 and satisfy the
  γ₅-relations. The Pauli coordinates of every block are printed. The Clifford relations of τ and the tensor form are exact.
- (iii) Part C. x x̃ = N(x)·1 and det₄ x = N(x)² for symbolic complex x. The coefficients of P(z) are symbolic. N(C) = conj N(B)
  and ⟨γ₅A†γ₅, γ₅B†γ₅⟩ = conj⟨A,B⟩ are coordinate identities. The root count follows from the coefficients: if N(B) ≠ 0, then
  deg P = 4 and P(0) ≠ 0; if N(B) = 0, then P = z(p₁ + p₂z + p₃z²) with p₃ = conj p₁. N(B) is computed symbolically for each
  tie from the extracted blocks.
- Corollary 1, Part D: symbolic, with all four invariants and per-invariant coefficients.
- Corollary 2, Part E: P(z) after C13 is symbolic. For P and ε the closed-form spectra are checked against `eigvalsh` of the
  192 × 192 h on flat and deterministic pure-gauge links (max difference 1.0·10⁻¹⁴). At generic (non-C13) points the spectrum
  is checked against the static closed form plus the exact p = 0 ring blocks. The ε sea shift is checked at e_on = 3.
- Part F (independent cross-check of (iii) on the finite ring). The 2 × 2-reduced 12 × 12 ring operator is inverted exactly
  (python-flint, real form over ℚ) at 8 points: P, ε, T, each with and without N(B) = 0, plus the two off-family N(B) = 0
  points. The block-Hankel ranks of G(t) = X₀⁻¹[t, 0] on windows t = 1…5 are 2 exactly when N(B) = 0 and 4 otherwise. BC and
  CB are evaluated exactly at the two counterexample points. ∎

## Scope (the hypotheses this holds under)

- The archived v61 lattice and its hop structure. R and M enter only through c₀.
- **Flat links and their gauge orbit only.** At generic links the sectors mix, SG and κ_s act, and nothing is claimed.
- **Hypothesis L and the ties are premises.** The P- and T-rows are the 𝒢₁ rows of P1.2b. Whether 𝒢₁ is all of 𝒢 modulo
  gauge is open, so those spaces could be smaller for the full group, never larger. The χ = 1 and ε rows bound the full 𝒢 from
  above. The pieces are rebuilt from the cited rows, and their twisted invariance is not re-derived here.
- The reading of C13 (one pair of exponentials, complex allowed) is a reading. Corollary 1 uses it on an open set of sources,
  plus the linear independence of the four (1,1) invariants. It does not need algebraic independence.
- "Holonomy", "imaginary chemical potential" and "shift" name exact spectral actions on this lattice. No physical
  identification (photon, A₀, charge) is made and no gate is closed. δ⋆, δ_cl and Δ are untouched. No measured value is used.

## Prior-work ledger

Searched `docs/`, `research_archive/**/*.md` and `claude_team/**` for: reduced norm, P-tie, ε-tie/eps-tie, transfer matrix,
matrix/block Hankel, McMillan, Lüscher.

| Source | Scope | Status | Executed? |
|---|---|---|---|
| P1.3a `claude_team/results/2026-12-04_s1_v61_wilson_family_pole/` | χ = 1 family; scalar Hankel criterion α_σβ_σ = 0 | CLASSIFICATION, CI pass, review pending | recovered here as N(B) = (r_t² − κ_t²)/4 |
| P1.3b `claude_team/results/2026-12-04_s1_v61_t_tie_holonomy_pole/` | T-tie; α′₊β′₊ = 0; holonomy direction | CLASSIFICATION, CI pass, review pending | recovered here: N(B) = α′₊ conj β′₊; Cor. 1 re-derived by the uniform argument; G1/G2 points re-used in Part F |
| P1.2b `claude_team/results/2026-12-04_s1_v61_link_dressed_deformations/` | the four tie rows under 𝒢₁ | CLASSIFICATION, CI pass, review pending | cited; rows rebuilt as operators here |
| P1.2a `claude_team/results/2026-12-04_s1_v61_site_matter_factor/` | on-site insertions Γ_π | CLASSIFICATION, CI pass, review pending | cited |
| `s1.map_spec` | dim Pol^{1,1}(H8)^{A5} = 4 (linear independence of s₃, s₅, t_X, t_Y) | LEMMA, CI pass, review pending | cited (Corollary 1) |
| v61 l. 2724 | cites Lüscher 1977 (positive transfer matrix of r = 1 Wilson fermions) | archived | context only: the archived B₀ = P₋, C₀ = P₊ is that structure |
| `research_archive/2026-12-01_rh_light_cone_prime_spirals/*`, `2026-11-24_lean_rh_translation_swarm/*` | "reduced", "transfer matrix", "P-tie" hits | RH lines | unrelated operators; listed so they are not mistaken for prior work |

No archived file treats the P- or ε-tied v61 join, or a single-pole criterion for a γ₀-mixing hop.

## What stays open

1. **C12 in every tie.** The surviving moduli (Cor. 3) are not fixed by any flat-link condition. The next native candidate is
   the "reflection positivity + single vacuum pole" idea (v61 l. 2373–2388, P1.3a Ideas).
2. **The every-source chamber.** For which y are the gap and a massive pole kept? For the ε-tie this is now sharper: the sea
   leaves 96/96 when |e_j(y)| crosses |μ_j(y)|, so the chamber is bounded by the joint range of (t_X, t_Y) against (s₃, s₅).
3. Non-flat links: whether N(B) = 0 persists near the flat connection when SG and κ_s act (the p = 0 reduction is lost).
4. Whether 𝒢₁ = 𝒢 modulo gauge; if 𝒢 is larger, the P- and T-rows can only shrink.
5. The ε-tie's spectral asymmetry (h-form 1) is a candidate for an η-type (index) observable that the other ties cannot
   produce. Stated as an exact spectral fact only.

## Final comparison

None. No measured value is used or compared.
