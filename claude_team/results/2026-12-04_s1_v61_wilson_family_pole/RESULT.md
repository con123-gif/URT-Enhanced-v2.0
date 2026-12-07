# The R-even range-≤1 (1,1) join on v61 at flat links: closed-form spectrum, static doublers, and a single-pole condition that forces the temporal kinetic and Wilson shifts to be equal

- Problem: P1.3 (MAP_SPEC C11–C13 imposed on the χ = 1 sector of the neutral (1,1) class at range ≤ 1, R-even part first)
- Lane: s1
- Type: CLASSIFICATION
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact, archived v61 lattice, flat and pure-gauge links, under the reading of C13 below)
- Review: agreed (redteam 2026-12-07, `REVIEW.md`, check `redteam.review_s1_v61_chain`, one review for the s1 v61 chain; nits, no statement change)
- Executed: sandbox 2026-12-04 (exit 0, 109 checks, 15 s; numpy + sympy + python-flint); `team_ci.py run --only s1.v61_wilson_family_pole` pass (16.9 s); team CI run 47363745961 on da02847: pass (18.7 s)
- Check: `s1.v61_wilson_family_pole`

## Setting

P1.2a and P1.2b showed that every Hypothesis-L join in the neutral (1,1) class with matter of range ≤ 1 and character χ = 1
(R-even sources |P₃y|², |P₅y|² under any tie; R-odd sources ȳXy, ȳiYy untied) has the form X(c(y)) with

  X(c) = m·1 + κ_s K_s + r_s W_s + κ_t K_t + r_t W_t,  h(c) = (1⊗γ₅) X(c),

where K_s, W_s, K_t, W_t are the native spatial/temporal kinetic and Wilson hop pieces (P1.2b (iv)), and each coefficient
is affine in the source invariants: c(y) = c₀ + Σ_α s_α(y) δ_α, δ_α = (δm_α, δκ_s,α, δr_s,α, δκ_t,α, δr_t,α) ∈ ℝ⁵.
The archived point is c₀ = (3R + 1 − M, 1, R, 1, 1) with R_EXACT, M_EXACT unmodified. Write a = m − 3r_s and
μ_j = a + 2j r_s (j = 1, 2, 3). At c₀, a₀ = 1 − M = 52264851973219/250000000000000.

**Reading of C13 used here.** "A gauge-invariant pole with a non-zero gauge-invariant residue in the joined propagator"
is read at the vacuum (flat links, and therefore every pure-gauge link field): the propagator X(c)⁻¹ of the propagating
sector has, in Euclidean time, a single simple pole (one exponential) with non-zero residue. The photon-pole reading of
gate C (link Hessian) is a different question and is not addressed.

## Statement

**Theorem (P1.3a).** On the archived 6 × 2³ lattice (antiperiodic time, N_s = 2, 8 temporal offsets per site):

**(i) Exact operator form at flat links.** K_s(0) = 0 identically: with N_s = 2 the forward and backward spatial kinetic
hops join the same pair of sites and cancel. W_s(0) = −Σ_k S_k ⊗ 1, K_t(0) = P₀(T − T⁻¹)/2 ⊗ γ₀ and
W_t(0) = −P₀(T + T⁻¹)/2 ⊗ 1. Here S_k are the spatial shifts (involutions), T is the antiperiodic time shift (T⁶ = −1),
and P₀ = (1/8)Σ_s S^s is the projector onto spatially uniform functions. All four identities are exact.

**(ii) Static doublers.** The temporal pieces vanish on the seven spatial momenta p ∈ {0, π}³ \ {0}. On those sectors
X(c) = μ_j (j = number of π components) with **no temporal hop at all**. Their propagator is ultralocal in time, μ_j⁻¹δ_{tt′},
and carries no pole at any energy. Only the p = 0 sector (24 states) propagates.

**(iii) Closed-form spectrum and gap.** Spec h(c) is ±μ_j with multiplicity 12·C(3, j) each, together with
±√((a − r_t cos p₀)² + κ_t² sin² p₀), each twice, for p₀ = (2n+1)π/6. Exactly,

  det X(c) = μ₁⁷² μ₂⁷² μ₃²⁴ · ((a² + κ_t²/4 + 3r_t²/4)² − 3a²r_t²)⁴ · (a² + κ_t²)⁴.

So h(c) is invertible iff μ₁μ₂μ₃ ≠ 0 and not (κ_t = 0 and a ∈ {0, ±√3 r_t/2}). When it is invertible the sea is always
96/96. The spatial kinetic coefficient κ_s does not enter (i)–(iii).

**(iv) Pole structure of the propagating sector.** On γ₀ = σ the p = 0 sector is the 6 × 6 ring operator
X_σ = a − α_σT − β_σT⁻¹, with α_σ = (r_t − σκ_t)/2 and β_σ = (r_t + σκ_t)/2 (extracted exactly from the 192 × 192
operator). Let g(t) = X_σ⁻¹[t, 0]. For every a, α, β with det X_σ ≠ 0,

  g(t)g(t+2) − g(t+1)² = −α^{4−t} β^t / det X_σ  (t = 1, 2, 3).

So g(1..5) is one geometric sequence, a single simple pole with non-zero residue, **iff α_σβ_σ = 0, i.e. iff r_t² = κ_t²**
(and a ≠ 0, so the ratio is finite and non-zero). In that case the ratio is a/r_t on one γ₀-eigenspace and r_t/a on the
other: the pole sits at energy E = |ln|a/r_t||, and it alternates in sign, (−1)^t, when a/r_t < 0. If r_t² ≠ κ_t², g obeys
the three-term recurrence of X_σ with both roots present. That gives a second, temporal-doubler pole, or a double pole when
a² = 4αβ. This holds whatever the value of a. The common product α_σβ_σ = (r_t² − κ_t²)/4 is the same on both eigenspaces.

**(v) Archived point.** c₀ has r_t = κ_t = 1, a₀ > 0 and μ_j(c₀) > 0, so its propagating sector has a single simple pole at
E₀ = −ln(1 − M) ∈ [1.56513681911695 ± 5.4·10⁻¹⁵] (arb, lattice units). It lies in the chamber
𝒞₀ = {r_t = κ_t > 0, 0 < a < r_t, μ₁, μ₂, μ₃ > 0}. On 𝒞₀ the operator is gapped with the archived sea chirality on every
static sector, and it has one simple, non-alternating, massive pole with non-zero residue.

**Corollary 1 (C13 on an open set of sources is one linear equation per source invariant).** Suppose the joined operator
keeps a single simple pole for every source y in some non-empty open set. Then δκ_t,α = δr_t,α for every source invariant
s_α. Proof: (r_t − κ_t)(r_t + κ_t) is a polynomial in y that vanishes on an open set, so it vanishes identically. Its
second factor equals 2 at y = 0, so r_t − κ_t = Σ_α s_α(δr_t,α − δκ_t,α) ≡ 0. The s_α are linearly independent, by
`s1.map_spec`. The same holds for the untied R-odd invariants, which also have χ = 1. The nonlinear constraint therefore
becomes **linear** in this class. Its solution space is the codimension-n_s subspace {δκ_t,α = δr_t,α}, of dimension 8
for the R-even pair and 16 with the untied R-odd pair. Read structurally: the join must keep the temporal hop of rank 2,
proportional to γ₀ − 1 (the projector form of P1.2a), for every source.

**Corollary 2 (the archived chamber for every source, R-even part).** For s_α = |P₃y|², |P₅y|², which range independently
over [0, ∞), the joined operator stays in 𝒞₀ for **every** y ∈ H8 iff, for α = 3, 5,

  δκ_t,α = δr_t,α,  δa_α ≥ 0,  δr_t,α − δa_α ≥ 0,  δa_α + 2δr_s,α ≥ 0,  δa_α + 6δr_s,α ≥ 0,  where δa_α = δm_α − 3δr_s,α.

Each chamber inequality is affine in (s₃, s₅). It is positive on the whole quadrant iff its value at 0 is positive, which
holds at c₀, and both slopes are non-negative. μ_j is affine in j, so j = 1 and j = 3 suffice. The solution set is a
full-dimensional polyhedral cone in the 8-dimensional space of Corollary 1, times the free directions δκ_s,α. The
certificate tests 16 cone pairs on a grid up to s = 10⁶ and 5 non-cone directions, each of which leaves 𝒞₀.

**Corollary 3 (what C12 and C13 do not fix).** Every flat-link spectral functional is blind to κ_s, by (i). So no
vacuum-pole or residue condition can fix the n_s directions δκ_s,α. κ_s does act at non-flat links: the certificate
moves the spectrum by 0.76 at the deterministic Q53 links. Inside the cone, the pole energy E(y) = ln(r_t(y)/a(y)) and the
residue scale 1/r_t move freely with the source. C13 at flat links fixes no overall coupling or normalisation, so C12
is not decided in this class. After C13 the R-even range-≤1 class is **a family with named moduli**: (δm_α, δr_s,α,
δr_t,α = δκ_t,α) in the cone, and δκ_s,α free. It is neither empty nor a finite set.

**Remark (C11, C15).** C11 (reading R1, source isometry) concerns maps that carry the hidden source into matter. A
source-function join Σ s_α(y) O_α carries none, so only R2 (C6) applies, and that holds here. The C15 datum "site Schur
kernel 4×4" is the size of the site fibre. It does not depend on c, and K(z) = [((z − h)⁻¹)_xx]⁻¹ exists for every
Im z ≠ 0. It imposes nothing on this class.

## Proof

All parts are executed by `certificate.py`.

- (i) Part A. The five pieces are built from the archived lattice functions as Gaussian-integer matrices (×16). The
  archived point reproduces `v61.wilson_operator_from_links` − M at flat links (difference 0) and at the deterministic
  non-flat links (5.6·10⁻¹⁷). The four identities are integer matrix identities.
- (ii) Exact: (8 − P8)P8 = 0, and the temporal pieces annihilate the range of 1 − P₀.
- (iii) Part B. The closed form matches `eigvalsh` at 6 coefficient points, on flat and on deterministic pure-gauge links,
  with max difference 2·10⁻¹⁴, each with 96 negative eigenvalues. The determinant formula is checked **exactly**: python-flint
  computes the determinant of the 384 × 384 integer real form of 16D·X(c), which equals (16D)³⁸⁴(det X)², at 3 gapped
  points (including c₀ with its 10¹⁵ denominators) and 2 wall points where it is 0.
- (iv) Part C. X_σ is extracted exactly (Fractions) from the 192 × 192 operator at 4 points, with exact invariance of the
  sector. The determinant and the Hankel identities are symbolic in (a, α, β) (sympy). The single-sequence cases α = 0 and
  β = 0 are symbolic. The criterion is also checked exactly at 6 points × 2 σ.
- (v) Exact rational sign checks and an arb enclosure of −ln(1 − M).
- Corollaries 1–3 are proved in the text above. Part E tests the cone lemma of Corollary 2 exactly. Part D gives the
  float κ_s checks of Corollary 3. ∎

## Scope (the hypotheses this holds under)

- The archived v61 lattice and its hop structure. R and M enter only through c₀.
- **Flat links and their gauge orbit only.** At generic links the sectors mix, κ_s acts, and nothing here is claimed.
- The class is the χ = 1 sector of the (1,1) class at range ≤ 1 (P1.2a/P1.2b, under **Hypothesis L**, which is a
  premise). Corollary 2 covers the R-even pair only. With the indefinite R-odd invariants, the "every source" condition
  becomes positivity of an 8 × 8 Hermitian form. That is not executed.
- The reading of C13 (vacuum propagator, single simple pole) is a reading. Requiring the archived chamber 𝒞₀ (a massive,
  non-alternating pole, the archived doubler signs) is a further choice. Corollary 1 alone uses only "single simple pole".
- No reflection-positivity (OS) claim is made. See the ledger for how the single-pole condition relates to v61's own free
  OS region.
- The tied sectors (χ = det R, s₀, ε) are not treated here.
- No gate is closed and no physical identification is made. δ⋆, δ_cl and Δ are untouched; no measured value is used.

## Prior-work ledger

Searched `docs/`, `research_archive/**` (excluding the unrelated RH light-cone line) and `claude_team/**` for: transfer
matrix, single pole, time/temporal doubler, r_t, N_s = 2, spatially uniform, static doubler, Hankel, pole energy, ln(1 − M),
c_t.

| Source | Scope | Status | Executed? |
|---|---|---|---|
| P1.2a, P1.2b (`claude_team/results/2026-12-04_s1_v61_site_matter_factor/`, `..._link_dressed_deformations/`) | the class: χ = 1 ⇒ five-coefficient Wilson family | CLASSIFICATION, CI pass, review pending | executed there; pieces rebuilt here |
| v61 §8 `free_OS_region` (`Newton_Cathedral_Full_v61.py` l. 2384–2388) | anisotropic (r, M, c_t) regulator; free overlap OS positivity for 0 < c_t ≤ r_t and 0 < M ≤ r_t − √(r_t² − c_t²) | "E" in v61's own labels | **not re-executed**. v61 does not define c_t and r_t in the lines read. If c_t is the temporal kinetic coefficient (κ_t) and r_t the temporal Wilson coefficient, as the form of its condition suggests (an inference, not confirmed), then our single-pole condition r_t² = κ_t² is the **boundary** c_t = r_t of that region. Inside it (c_t < r_t) the propagating sector has a second pole, by (iv). Outside it (c_t > r_t) αβ < 0, and one root is negative (an alternating pole) |
| v61 clock interval c_t ∈ (√(2M − M²), 1] (l. 1852, 1878) and the c_t = 1 exact-polar OS no-go (l. 2305–2499) | gauge-action weights and the interacting overlap OS question | v61 labels E/F | not used; listed so the c_t = 1 normalisation is not re-derived blindly |
| `research_archive/urt_interacting_overlap_os_boundary_audit.py` | OS Gram of reflected Wilson/overlap fermions on the N_t = 6, N_s = 2 lattice, boundary links | "resolved false lead" (its own words) | not executed here; fixed coefficients, no coefficient-family classification |
| MAP_SPEC C11–C15 (`claude_team/results/2026-12-04_s1_map_spec/MAP_SPEC.md`) | the constraint list being imposed | LEMMA | this result imposes C11–C13 (and C15) on the χ = 1 range-≤1 class |

No archived file computes the flat-link spectrum of the coefficient family, the static-doubler structure of the 8-offset
temporal hop, or the single-pole criterion. The κ_t = r_t fact is classical in lattice field theory (Wilson's projector
hopping, r = 1). It is cited only as context; nothing here depends on it.

## What stays open

1. The tied sectors (χ = det R, s₀, ε) of the range-≤1 class. In the T-tie, the uniform temporal-holonomy direction of
   P1.2b Cor. 3 shifts p₀ → p₀ + φ in the propagating sector. The same Hankel test then decides its pole structure.
2. Non-flat links: whether 𝒞₀ (gap and single pole) persists on the Q53 links or in a neighbourhood of the flat
   connection. That needs a perturbative (arb) bound, since the sectors mix there.
3. C12: no condition in this class fixes the overall coupling. A native normalisation principle is needed. Otherwise
   the next class must be enlarged: plaquette-dressed, range 2, or (2,2), whose parity-odd part is the C14 channel.
4. The every-source cone for the untied R-odd invariants (an 8 × 8 Hermitian positivity condition).

## Final comparison

None. No measured value is used or compared.
