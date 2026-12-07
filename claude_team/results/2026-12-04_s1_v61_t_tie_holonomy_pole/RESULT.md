# The time-reversal-tied range-≤1 (1,1) join on v61 at flat links: a single pole forces the tied temporal hop onto the uniform U(1)-holonomy direction, and the source then acts as an imaginary chemical potential

- Problem: P1.3 (P1.3b: MAP_SPEC C13, and the gap, imposed on the T-tied sector χ = s₀ of the neutral (1,1) class at range ≤ 1)
- Lane: s1
- Type: CLASSIFICATION
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact, archived v61 lattice, flat and pure-gauge links, under Hypothesis L, the T-tie and the reading of C13 below)
- Review: agreed (redteam 2026-12-07, `REVIEW.md`, check `redteam.review_s1_v61_chain`, one review for the s1 v61 chain; nits, no statement change)
- Executed: sandbox 2026-12-04 (exit 0, 109 checks, 27 s; numpy + sympy + python-flint); `team_ci.py run --only s1.v61_t_tie_holonomy_pole` pass (23.9 s); team CI run 47374685128 on 4bb472b: pass (20.4 s)
- Check: `s1.v61_t_tie_holonomy_pole`

## Setting

P1.2a and P1.2b classified the neutral (1,1) class at range ≤ 1 under Hypothesis L. Under the **T-tie** (the R-odd invariants
t_β ∈ {ȳXy, ȳiYy} are tied to time reversal, character χ = s₀), the joined operator is

  X(y) = X(c(y)) + Σ_β t_β(y) [ε₀ ON + ε₁ SI + ε₂ SG + ε₃ TA + ε₄ TB]_β,  h = (1⊗γ₅) X,

where X(c) = m + κ_s K_s + r_s W_s + κ_t K_t + r_t W_t is the χ = 1 Wilson family of P1.3a (R-even sources |P₃y|², |P₅y|²
only, since the R-odd ones are tied), and the five s₀ pieces are, in D-language with backward block γ₅Γ†γ₅:

| piece | where | Γ | source of the row |
|---|---|---|---|
| ON | on-site | iγ₀ (h-form iγ₅γ₀) | P1.2a, T-tie on-site insertion (𝒢₀, unchanged under 𝒢₁) |
| SI | spatial links | iγ₀/2 | P1.2b table, row s₀ (𝒢₁) |
| SG | spatial links along e_k | γ₀γ_k/2 | P1.2b table, row s₀ (𝒢₁) |
| TA | temporal links | s_l·i/16 | P1.2b table, row s₀ (𝒢₁) |
| TB | temporal links | s_l·iγ₀/16 | P1.2b table, row s₀ (𝒢₁) |

The T-tie space itself is cited from those two results (CI-registered checks `s1.v61_site_matter_factor` and
`s1.v61_link_dressed_deformations`), not re-derived here. At a fixed source the tied coefficients are real numbers
e_X = Σ_β t_β ε_X,β; we write (e_on, e_si, e_sg, e_ta, e_tb). As in P1.3a, a = m − 3r_s and μ_j = a + 2jr_s.

**Reading of C13 (as in P1.3a).** At the vacuum (flat links and their gauge orbit), the propagator of the propagating sector
has a single simple pole (one exponential in Euclidean time, now allowed to be complex) with non-zero residue. The
photon-pole reading of gate C is not addressed.

## Statement

**Theorem (P1.3b).** On the archived 6 × 2³ lattice (antiperiodic time, N_s = 2):

**(i) Flat-link forms (exact).** SG(0) = 0: the spatial γ₀γ_k piece cancels at flat links, like K_s. SI(0) = iΣ_k S_k ⊗ γ₀,
ON = i·1 ⊗ γ₀, TA(0) = P₀(T − T⁻¹)/2 ⊗ i and TB(0) = P₀(T + T⁻¹)/2 ⊗ iγ₀. TA and TB annihilate every spatial momentum
p ≠ 0.

**(ii) Holonomy identity (exact, every link field).** Shifting every temporal link phase by φ gives
∂_φ K_t = TB and ∂_φ W_t = −TA. So the uniform temporal U(1) background acts on X(c) as κ_t TB − r_t TA, which is
r_t(TB − TA) when κ_t = r_t. This is the temporal-holonomy (imaginary chemical potential) direction of P1.2b Cor. 3.

**(iii) Static sectors stay static.** On the seven sectors p ≠ 0, X = μ_j + i e_j γ₀ with e_j = e_on + (3 − 2j)e_si
(j = number of π components). There is no temporal hop and so no pole. |eigenvalues of h| = √(μ_j² + e_j²): the T-tie can
open a static wall (μ_j = 0, e_j ≠ 0), never close one.

**(iv) Closed-form spectrum and determinant.** On γ₀ = σ the p = 0 sector is the complex 6 × 6 ring operator
X_σ = a′_σ − α′_σ T − β′_σ T⁻¹ (extracted exactly from the 192 × 192 operator), with

  a′_σ = a + iσ(e_on + 3e_si),  α′_σ = (r_t − σκ_t − i(e_ta + σe_tb))/2,  β′_σ = (r_t + σκ_t + i(e_ta − σe_tb))/2.

Then a′_−, α′_−, β′_− are the complex conjugates of a′_+, β′_+, α′_+, and

  spec h = {±√(μ_j² + e_j²), 12·C(3,j) times each} ∪ {±|a′_+ − α′_+e^{ip₀} − β′_+e^{−ip₀}|, twice each, p₀ = (2n+1)π/6},
  det X = Π_j (μ_j² + e_j²)^{12·C(3,j)} · |D₆(a′_+, α′_+, β′_+)|⁴,
  D₆(a, α, β) = (a² + (α − β)²)(a⁴ − a²(α² + 4αβ + β²) + (α² + αβ + β²)²).

So det X ≥ 0 on the whole T-tied family, and the spectrum is symmetric: when gapped, the sea is always 96/96. The spatial
γ₀γ_k coefficient e_sg and κ_s never enter.

**(v) Single-pole criterion.** The Hankel identity g(t)g(t+2) − g(t+1)² = −α^{4−t}β^t/det X_σ (P1.3a) is a rational identity
and holds over ℂ. So the propagating sector has a single simple pole (in both γ₀ sectors at once, since
α′_−β′_− is the conjugate of α′_+β′_+) **iff α′_+β′_+ = 0**, that is iff

  [r_t = κ_t and e_ta = −e_tb]  or  [r_t = −κ_t and e_ta = e_tb].

**Corollary 1 (C13 on an open set of sources selects the holonomy direction).** Suppose the joined operator has a single
simple pole for every y in some non-empty open set. Then, for every R-even invariant α and every T-tied invariant β,

  δκ_t,α = δr_t,α  and  ε₃,β = −ε₄,β.

So the tied temporal deformation must be ε₄,β(TB − TA): the uniform temporal U(1)-holonomy direction of (ii). The other
temporal T-tie direction (TA + TB, Γ = i(1 + γ₀)/16) is excluded. Conversely, on this subspace α′_+β′_+ ≡ 0 for every y, so
the single pole holds wherever X is invertible and a′β′ ≠ 0. *Proof.* α′_+β′_+ is a polynomial in y that vanishes on an open
set, so it vanishes identically. ℂ[y] is an integral domain and β′_+ = 1 at y = 0, so α′_+ ≡ 0. Now
2α′_+ = Σ_α s_α(δr_t − δκ_t)_α − iΣ_β t_β(ε₃ + ε₄)_β, and s₃, s₅, t_X, t_Y are linearly independent (`s1.map_spec`, dim
(1,1) = 4). So each real and each imaginary coefficient vanishes. The second branch of (v), r_t = −κ_t, cannot hold on an
open set, because it would need β′_+ ≡ 0. ∎ After C13 the T-tied class has dimension 8 (4 per tied invariant: ε₀, ε₁, ε₂,
ε₄), and together with the R-even part (P1.3a Cor. 1) the whole range-≤1 T-tied join has dimension 16.

**Corollary 2 (after C13 the tied source is an imaginary chemical potential, plus a modulus change).** Put w = e_tb and
e₀ = e_on + 3e_si. With C13, α′_+ = 0, β′_+ = r_t − iw and a′_+ = a + ie₀, and exactly:

- g(t) = a′^{5−t} β′^t / (a′⁶ + β′⁶) (t = 0, …, 5) on γ₀ = +1: **one complex exponential**, ratio β′/a′.
- The p = 0 spectrum is the archived one with (a, r_t) → (A, B) = (|a′|, |β′|) and **p₀ → p₀ + θ**, θ = arg a′ − arg β′
  (for a, r_t > 0, θ = arctan(e₀/a) + arctan(w/r_t)). This is exactly what an imaginary chemical potential θ does. The
  certificate checks the exact U(1) holonomy φ on c₀ the same way: p₀ → p₀ + φ with the moduli unchanged.
- The pole energy E = (1/2) ln((r_t² + w²)/(a² + e₀²)) is **even** in the tied source, so its first-order shift is 0, and
  E = ln(r_t/a) + (w²/(2r_t²) − e₀²/(2a²)) + O(t⁴). The phase θ is odd, of first order.
- So the linear join is **not** a pure holonomy. Since r_t − iw = √(r_t² + w²)·e^{−i arctan(w/r_t)}, it is a holonomy
  arctan(w/r_t) composed with the rescaling r_t → √(r_t² + w²), and the on-site/SI part adds the phase arctan(e₀/a) and the
  rescaling a → √(a² + e₀²).

**Corollary 3 (what stays free).** No flat-link condition fixes ε₂ (SG ≡ 0 at flat links) or κ_s. C13 fixes neither the
coupling ε₄ nor e₀, so C12 (normalisation) is not decided. After C13 the T-tied range-≤1 class is **a family with named
moduli**: the R-even moduli of P1.3a, plus (ε₀, ε₁, ε₄) visible at flat links and ε₂ invisible, per tied invariant. It is
neither empty nor a finite set.

## Proof

All parts are executed by `certificate.py`.

- (i), (ii) Part A. The ten pieces are built from the archived lattice functions as Gaussian-integer matrices (×16). The
  backward rule γ₅Γ†γ₅ reproduces the archived χ = 1 backward blocks exactly. The archived point reproduces
  `v61.wilson_operator_from_links` − M at flat links (difference 0) and at the deterministic non-flat links. γ₅·piece is
  Hermitian for all ten pieces at non-flat links. The flat-link forms are integer matrix identities. The holonomy identity
  is checked exactly at block level on all 8 temporal directions, and by a central difference on the full operator at
  non-flat links (max difference 1.1·10⁻¹¹, step 10⁻⁶).
- (iii), (iv) The flat-link forms make X(0) = [m − r_sΣS_k + i(e_on + e_siΣS_k)γ₀] + P₀ ⊗ (temporal ring part). At p = 0 every
  piece acts on spinors through 1 and γ₀ only. So in each Matsubara mode X(p₀) = diag(x_σ(p₀)) in a γ₀ eigenbasis, with
  x_−(p₀) the complex conjugate of x_+(p₀). h = γ₅X anticommutes with γ₀, and h² = X†X = |x_+(p₀)|². So the eigenvalues are
  ±|x_+(p₀)|, twice each. The static sectors follow in the same way. The certificate checks the closed form against
  `eigvalsh` at 5 coefficient points, on flat and on deterministic pure-gauge links (max difference 1.2·10⁻¹⁴, sea 96/96
  every time). It checks the determinant **exactly** with python-flint, as the determinant of the 384 × 384 integer real
  form (= (16D)³⁸⁴|det X|²), at 4 points: a generic T-tie, c₀ with a C13-compatible T-tie, a wall with det = 0, and the same
  wall opened by the T-tie.
- (iv), (v) Part C. X_σ is extracted exactly (complex Fractions) from the 192 × 192 operator at 3 points × 2 σ, with exact
  invariance of the sector. D₆ and the Hankel identities are symbolic in complex (a, α, β). The single-pole criterion is
  checked exactly at 5 Gaussian-rational points × 2 σ: three single-pole points, one of them the second branch, and two
  points with no single pole.
- Corollary 1, Part D: the coefficient extraction and the solution of the coefficient equations are symbolic (sympy). An
  exact sweep at 3 sources: the compatible direction keeps one pole, and the incompatible direction (ε₃ = +ε₄) never does.
- Corollary 2, Part E: the exact g(t) at 2 points, the spectral equivalence (float, 2 points plus the exact-holonomy
  control), and the parity and second-order expansion of E (symbolic). ∎

## Scope (the hypotheses this holds under)

- The archived v61 lattice and its hop structure. R and M enter only through c₀.
- **Flat links and their gauge orbit only.** At generic links the sectors mix, SG and κ_s act, and nothing here is claimed.
- **Hypothesis L and the T-tie are premises.** The T-tie row holds for 𝒢₁ (P1.2b states the P- and T-rows for 𝒢₁ only).
  Whether 𝒢₁ is all of 𝒢 modulo gauge is open, so the T-tied space could be smaller for the full group. It cannot be larger.
- The reading of C13 (vacuum propagator, one exponential, complex allowed) is a reading. Corollary 1 uses only that reading
  on an open set of sources, plus the linear independence of the four (1,1) invariants (`s1.map_spec`).
- "Imaginary chemical potential" names the exact spectral action p₀ → p₀ + θ on this lattice. No physical identification
  (photon, A₀, charge) is made, and no gate is closed. δ⋆, δ_cl and Δ are untouched, and no measured value is used.
- The "every source" chamber question (gap and a massive pole for all y ∈ H8) is **not** treated for the T-tie. It needs the
  joint range of the R-odd invariants, which is not computed here.

## Prior-work ledger

Searched `docs/`, `research_archive/**/*.md`, `RESEARCH_LOG.md` and `claude_team/**` for: imaginary chemical potential,
chemical potential, holonomy, Polyakov, time-reversal tie, T-tie, tied to time reversal.

| Source | Scope | Status | Executed? |
|---|---|---|---|
| P1.2a `claude_team/results/2026-12-04_s1_v61_site_matter_factor/` | on-site T-tie insertion iγ₅γ₀ (h-form) | CLASSIFICATION, CI pass, review pending | cited; the piece is rebuilt here |
| P1.2b `claude_team/results/2026-12-04_s1_v61_link_dressed_deformations/` | s₀ row {iγ₀, γ₀γ_k \| i, iγ₀}; Cor. 3: the temporal holonomy direction lies in χ = s₀ only | CLASSIFICATION, CI pass, review pending | cited; pieces rebuilt from the row and the holonomy identity re-checked exactly |
| P1.3a `claude_team/results/2026-12-04_s1_v61_wilson_family_pole/` | χ = 1 family at flat links; Hankel criterion over ℝ | CLASSIFICATION, CI pass, review pending | method extended here to complex coefficients; Hankel identity re-executed symbolically |
| Q59 C1–C2 `research_archive/2026-11-12_q59_time_generator/` | 24-clock operator: the only gauge-invariant antisymmetric datum is the holonomy | archived, CI-executed there | not used; an analogous phenomenon on a different operator, cited for context only |
| `research_archive/Cathedral_Live_State_v46.md` (l. 3521–3621) | grand-canonical fugacity of the full Fock history space | archived | not related (Fock chemical potential, not a link holonomy of the v61 join); listed so it is not mistaken for prior work |
| `research_archive/2026-11-21_urt_zpe_*` | "no fitted chemical potential" in ZPE energetics | archived | not related |

No archived file treats a time-reversal-tied source join on v61, its pole structure, or a source-dependent temporal
holonomy. That an imaginary chemical potential on the lattice enters through the temporal links e^{±iφ} is classical in
lattice field theory. It is cited only as context; nothing here depends on it.

## What stays open

1. The P-tie (χ = det R) and the ε-tie. Their rows contain γ₅, which anticommutes with γ₀, so the two γ₀ sectors of the
   p = 0 ring couple into a 2 × 2 block-ring operator. The same Hankel method applies to its determinant and adjugate.
2. The every-source chamber for the T-tie. When is |a′(y)| < |β′(y)| (gap plus a massive pole) for all y? That needs the
   joint range of (ȳXy, ȳiYy) against (|P₃y|², |P₅y|²).
3. Non-flat links: whether the single pole persists near the flat connection when SG and κ_s act.
4. C12: the holonomy coupling ε₄ and the on-site phase e₀ are free moduli. A native normalisation principle is still missing.
5. Whether TB − TA, as the tied coupling, is the coupling to the conserved U(1) link current of the joined operator (by (ii)
   it is ∂_φ X/r_t, the derivative along the uniform temporal background). That is a natural bridge to the photon projector
   (gate C). It is stated here only as an exact operator identity; the current reading is not claimed.

## Final comparison

None. No measured value is used or compared.
