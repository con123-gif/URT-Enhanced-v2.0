# The six archived observables obey different named axioms, and none is both normalisation-free and scale-free. Over every rule on the traced source spectrum, static Wilsonian (Schur) RG invariance leaves exactly the functions of (m₀, χ). Adding source-normalisation and scale invariance leaves only constants.

- Problem: P3.1
- Lane: s3
- Type: CLASSIFICATION (with an OBSTRUCTION as corollary)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: established (Lead, 2026-12-07 04:30 UTC: team CI pass, 11 passing runs incl. run 47746880814, + red-team AGREE; recorded in `claude_team/STATE.md`). Prior state: agreed (redteam 2026-12-06, `REVIEW.md`, check `redteam.review_s3_observable_axiom_classification`; 5 nits, no statement change; the Q82 inputs cited here were executed by the review from `cathedral_engine` operators)
- Executed: sandbox 2026-12-04 (exit 0, 3.2 s, 30 exact checks; `fractions` + sympy, no floats). The local team-CI runner reported `pass 3.11s`. Team CI: pending.
- Check: `s3.observable_axiom_classification`

## Statement

**Setting.** A source configuration is a pair (H, B). H is positive definite on a finite-dimensional inner-product
space V. B: ℂʳ → V is the source, with r ≥ 1 components. Its **traced source spectral measure** is
μ = Σ_λ tr(B*P_λB) δ_λ, a finite positive atomic measure on (0, ∞). Its source response is
G(z) = tr B*(z − H)⁻¹B = ∫ dμ(λ)/(z − λ), and its moments are m_k = tr(B*H^kB) = ∫ λ^k dμ for k ∈ ℤ.

The archived Cathedral instance (`observable_map_search.py`) is μ = 4δ(266/15) + 2δ(389/20) + 2δ(391/20) + 0·δ(521/30). It comes
from the conditional chronology operator Kbar = H + Abar with the native hidden P3/P5 source (2026-11-10 notes).

The **observable universe** 𝒰 is the set of rules F that assign a real number to every finite positive atomic measure on
(0, ∞). Equivalently, F is a rule on every source response G. This is the archive's own universe ("derived from G"),
and each of the six archived candidates is such a rule.

**The six, as explicit functionals** (each value matches a live run of the archived script exactly; check A3):

| archived name | functional of μ | of (H, B) | bidegree (t, Δ) | archived value |
|---|---|---|---|---|
| static_compliance χ | m₋₁ = −G(0) | tr B*H⁻¹B | (1, −1) | 8712570/20229167 |
| first_spectral_moment | m₁ | tr B*HB | (1, 1) | 2234/15 |
| second_spectral_moment | m₂ | tr B*H²B | (1, 2) | 500201/180 |
| static_stiffness κ | 1/m₋₁ | 1/tr B*H⁻¹B | (−1, 1) | 20229167/8712570 |
| normalized_mean_eigenvalue | m₁/m₀ | tr B*HB / tr B*B | (0, 1) | 1117/60 |
| normalized_spectral_variance | m₂/m₀ − (m₁/m₀)² | ‖(H − mean)B‖²/‖B‖² | (0, 2) | 5627/7200 |

Here t is the weight under source rescaling B → √t·B (μ → tμ), and Δ is the scale dimension under H → sH. Also m₀ = 8.

**The axioms, made exact.**

| key | name | exact condition on F |
|---|---|---|
| G | gauge (unitary) invariance | F(UHU*, UBW) = F(H, B) for all unitaries U on V and W on the source space |
| RP | reflection positivity | F ≥ 0 on the reflection-positive cone. The correlators C(τ) = tr B*e^{−τH}B are reflection positive exactly when μ ≥ 0 (Bernstein–Widder), so the cone is every finite positive measure on (0, ∞) |
| CLe | cluster property, extensive | F(μ₁ + μ₂) = F(μ₁) + F(μ₂). A decoupled union H₁ ⊕ H₂, B₁ ⊕ B₂ has μ = μ₁ + μ₂ |
| CLi | cluster property, intensive | F(μ₁) = F(μ₂) = c implies F(μ₁ + μ₂) = c |
| N | source-normalisation invariance | F(tμ) = F(μ) for all t > 0 |
| RGc | RG (scale) covariance | F(D_sμ) = s^Δ F(μ) for one fixed Δ and all s > 0, where D_s is the rescaling H → sH |
| RGi | scale invariance | RGc with Δ = 0 |
| RGW | static Wilsonian RG invariance | for every (H, B) and every orthogonal splitting V = V_s ⊕ V_h with ran B ⊂ V_s, F(μ_{H,B}) = F(μ_{H/H_hh, B}). Here H/H_hh = H_ss − H_sh H_hh⁻¹ H_hs is the static Schur complement, i.e. Gaussian integration over V_h at zero frequency |
| P | LSZ pole axiom | F(μ) depends only on the lowest atom of positive weight and on that weight (the pole and its residue) |

**Theorem A (axiom table; every cell executed exactly).** P means the axiom holds and – means it fails. The last row,
h_eff* = m₀/m₋₁, is not one of the six. It is the survivor of Theorem C.

| observable | G | RP | CLe | CLi | N | RGc | RGi | RGW | P |
|---|---|---|---|---|---|---|---|---|---|
| χ = m₋₁ | P | P | P | – | – | P (Δ=−1) | – | P | – |
| m₁ | P | P | P | – | – | P (Δ=1) | – | – | – |
| m₂ | P | P | P | – | – | P (Δ=2) | – | – | – |
| κ = 1/m₋₁ | P | P | – | – | – | P (Δ=1) | – | P | – |
| m₁/m₀ | P | P | – | P | P | P (Δ=1) | – | – | – |
| variance | P | P | – | – | P | P (Δ=2) | – | – | – |
| h_eff* = m₀/m₋₁ | P | P | – | P | P | P (Δ=1) | – | P | – |

**Theorem B (selection among the six).** Over all 2⁹ − 1 non-empty subsets of the nine axioms, exactly two minimal
subsets leave exactly one of the six. They leave **different** observables:
- {CLi} leaves the normalised mean m₁/m₀;
- {CLe, RGW} leaves the static compliance χ.

No other single axiom leaves exactly one. None of the six satisfies RGi or P, and none satisfies both RGW and N.

**Theorem C (classification over all of 𝒰).**
1. F satisfies RGW **if and only if** F(μ) = f(m₀(μ), m₋₁(μ)) for some function f: (0,∞)² → ℝ.
2. F satisfies RGW and N if and only if F = ĝ(h_eff), where h_eff := m₀/m₋₁ = m₀/χ. This is the normalised static
   Schur stiffness, i.e. the source-weighted harmonic mean of the poles. If F also satisfies RGc, then F = C·h_eff^Δ.
3. **Obstruction.** If F satisfies RGW, N and RGi, then F is constant.
4. **Obstruction.** If F satisfies RGW and P, then F is constant.
5. F satisfies RGW, CLe and RP if and only if F = α·m₀ + β·χ with α, β ≥ 0. If F also satisfies RGc and depends on H,
   then F = β·χ with β > 0. So the static susceptibility is the unique selection, up to a positive factor. Its value
   has source weight 1 and scale dimension −1.
6. CLi alone selects nothing in 𝒰. The normalised mean, h_eff (the p = −1 power mean) and the RMS power mean (p = 2)
   all satisfy it, and they take three different values on the archived data. Theorem B's selection of the mean by
   CLi is therefore an artefact of the six-element sample.

**Values.**
- Archived data: h_eff = 80916668/4356285 ≈ 18.575. This lies between the lowest and highest visible poles.
- Q82 selected-orbit family K_c (closed forms cited from Q82):
  h_eff(c) = 72(c+12)(3c+40)(11c+120)/(1691c² + 40800c + 244800). This is strictly increasing for c ≥ 0, with
  h_eff(0) = 288/17. Its value is fixed only once the chronology coefficient c is, and c is underived (Q85).

## Proof

**Theorem A**, cell by cell. Each passing cell is proved symbolically; each failing cell has an exact counterexample
from a fixed battery. The certificate aborts if a cell is decided by neither.
- **G (all pass).** Every m_k = tr(B*H^kB) is invariant under (H, B) → (UHU*, UBW), by cyclicity of the trace. Each
  row is a function of the m_k. Instance check: the archived measure, realised by the exact rational rank-2 source
  (diag(poles), [[2,0],[1,1],[1,−1],[0,0]]) (check B0), conjugated by exact rational Cayley orthogonals (B0′).
- **RP (all pass).** Every m_k is positive for μ ≥ 0 on (0, ∞). For the variance, use the Lagrange identity
  m₀m₂ − m₁² = ½ Σᵢⱼ wᵢwⱼ(aᵢ − aⱼ)² ≥ 0 (symbolic), which is the 2×2 Hankel minor of reflection positivity.
- **CLe.** χ, m₁ and m₂ are linear in μ (symbolic). The other rows fail on δ₁ + δ₂: κ gives 2/3 ≠ 3, the mean gives
  3/2 ≠ 3, the variance gives 1/4 ≠ 0, and h_eff gives 4/3 ≠ 3.
- **CLi.** The mean and h_eff pass by algebra: m₁ = c·m₀ on both parts gives m₁ = c·m₀ on the union, and likewise
  m₋₁ = m₀/c. The rows χ, m₁, m₂ and κ fail on μ₁ = μ₂ = δ₁, where the union doubles or halves the value. The
  variance fails on δ₁ + δ₂ and δ₃ + δ₄: each has variance 1/4, but the union has 5/4.
- **N, RGc, RGi.** The exact bidegrees are computed symbolically on a generic 3-atom measure. Every row is
  homogeneous, and no row has Δ = 0.
- **RGW.** χ, κ and h_eff are functions of (m₀, m₋₁) (symbolic dependence test), so the C1 identity below proves
  them invariant. The rows m₁, m₂, mean and variance fail on H = [[2,1],[1,2]] with b = e₁, whose static reduction is
  h = 3/2. There (m₁, m₂) goes from (2, 5) to (3/2, 9/4) and the variance from 1 to 0. They also fail on an exact 5×5
  instance with a rank-2 source.
- **P (all fail).** δ₁ + δ₂ and δ₁ + δ₃ have the same lowest pole and residue (1, 1), but every row differs between them.

**Theorem B.** Read off the table by enumerating all 511 subsets (check B3).

**Theorem C.**
1. (⇐) The block-inverse identity (H⁻¹)_ss = (H/H_hh)⁻¹ holds. It is checked symbolically on the generic symmetric 3×3
   matrix for both splits (check C1) and on exact instances (C2). With ran B ⊂ V_s it gives
   tr B*H⁻¹B = tr B_s*(H/H_hh)⁻¹B_s, so m₋₁ is preserved. m₀ = tr B*B does not involve H, so it is preserved too.
   (⇒) Realise any μ = Σ wᵢδ(aᵢ) as the rank-1 source (diag(aᵢ), b) with bᵢ = √wᵢ, and take V_s = ℝb. The static
   reduction is the 1-dimensional system h = 1/⟨b̂, H⁻¹b̂⟩ = m₀/m₋₁ with source norm² m₀, whose measure is
   m₀·δ(m₀/m₋₁). RGW gives F(μ) = F(m₀·δ(m₀/m₋₁)) =: f(m₀, m₋₁). Check C3 illustrates this: among m_k for k = −3…3,
   exactly m₋₁ and m₀ survive one explicit reduction.
2. N gives f(t·m₀, t·m₋₁) = f(m₀, m₋₁). Taking t = 1/m₀ shows that F depends on m₋₁/m₀ alone. RGc gives
   ĝ(s·h) = s^Δ ĝ(h), so ĝ(h) = ĝ(1)·h^Δ.
3. The scalings act on (m₀, m₋₁) by (t, s)·(m₀, m₋₁) = (t·m₀, t·m₋₁/s). This action is transitive on (0,∞)² (check C5
   solves for (t, s) explicitly), and every point of (0,∞)² is realised by a one-atom measure. So N and RGi together
   make f constant.
4. Take any two pole data (a, w) and (a′, w′). Set M₁ = max(w/a, w′/a′) + 1 and M₀ = max(a, a′)(M₁ + 1). The measures
   w·δ(a) + v·δ(b) with v = M₀ − w and b = v/(M₁ − w/a) > a, and the analogous measure for (a′, w′), have the same
   (m₀, m₋₁) = (M₀, M₁) and lowest-pole data (a, w) and (a′, w′) respectively (check C6, including (266/15, 4) against
   (1, 1)). RGW makes F equal on the two measures, and P then forces p(a, w) = p(a′, w′).
5. By part 1, F = f(m₀, m₋₁). CLe makes f additive on the open quadrant, since every point is realised and unions add
   moments. RP gives f ≥ 0. Then f is monotone in the cone order and bounded on the open ball of radius 1/2 about
   (1, 1), where 0 ≤ f ≤ f(2, 2). Its additive extension to ℝ² is bounded on an open set, so it is ℝ-linear (classical:
   an additive function bounded on an open set is continuous). Hence f = α·m₀ + β·m₋₁, and positivity gives α, β ≥ 0.
   Under RGc, α·m₀ + β·m₋₁ is homogeneous of a single degree only if α = 0 (Δ = −1) or β = 0 (Δ = 0). Dependence on H
   rules out β = 0.
6. Power means M_p = (m_p/m₀)^{1/p} satisfy CLi: m_p = c^p·m₀ on both parts gives the same on the union. Check C9
   gives the explicit p = 2 algebra and verifies that the three values differ on the archived data. The p = −1 and
   mean cases are proved in Theorem A.

## Scope (the hypotheses this holds under)

- **Traced universe.** Theorem C, and the obstruction C3 in particular, hold only for rules on the **traced** source
  spectral measure, which is the archive's universe. They are not claimed for observables that see the
  channel-resolved data. Both the r×r static susceptibility Y = B*H⁻¹B and the source Gram matrix X = B*B are
  RGW-invariant as matrices (C1 is a matrix identity). When the symmetry acting on the source space is smaller than
  U(r), the joint invariants of (X, Y) include dimensionless, normalisation-free numbers, such as ratios of
  generalised eigenvalues. **Channel resolution is the named premise that escapes C3.**
- **Static reduction.** RGW uses static (zero-frequency) reduction. Exact frequency-dependent reduction,
  S(z) = Schur complement of z − H, preserves all of G, so that version of RG invariance selects nothing. I have not
  checked whether the archive's "Schur relaxation" (Ward-order checklist) is static.
- **Universal rules.** RGW is imposed as a property of a universal rule, required on every configuration. A rule
  that is only required to be invariant on the Cathedral operator family is a weaker hypothesis and is not covered.
- **Native status of N and RGi.** N and RGi are hypotheses whose native status is exactly what remains open. The
  archive itself asserts N (`normalization_obstruction`). RGi encodes the absence of a native unit for the Hessian,
  which is P3.2.
- **Pole data.** P uses the lowest positive-residue pole. The quartet response has **no pole at z = 0** (check A5), so
  no on-shell (massless-pole) charge can be read from it, and the static scheme (z = 0) and the on-shell scheme
  (z = pole) are different schemes here.
- **Data.** The archived quartet comes from the conditional chronology Kbar. By Q82 it belongs to 32 unselected
  classes, not orbit 1. The orbit-1 poles and weights of K_c are cited from Q82, not re-derived here. The weight table
  (4, 2, 2, 0) is cited from the 2026-11-10 NumPy note.
- **Gauge invariance.** "Gauge invariance" here means unitary invariance in V and in the source space. The U(1)/A5
  structure of the charged map (gate B) is not involved.
- **No physics claim.** No measured value, fitted constant or historical ARF is used anywhere. δ⋆ and δ_cl do not
  enter.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `research_archive/cathedral_arf_runner/observable_map_search.py` (check `conditional.observable_nonuniqueness`, gate E evidence) | six functions of the quartet spectrum; non-uniqueness and source-normalisation obstruction | conditional | yes: re-run here (sandbox and inside the certificate), all six values matched exactly |
| `research_archive/2026-11-10_urt_arf_forward/new_gate/URT_NATIVE_SOURCE_RESOLVENT_EXACT_2026_11_10.md` | closed form of G(z); G(0) = −8712570/20229167 | conditional chronology | G(0) re-derived (A4); the rest cited |
| `research_archive/2026-11-10_urt_arf_forward/new_gate/URT_NATIVE_QUARTET_SOURCE_WEIGHTS_2026_11_10.md` | source weights (4,2,2,0) on the Kbar quartet; the 521/30 branch is dark | source-level, NumPy | cited, not re-executed |
| `research_archive/2026-11-13_q82_oriented_source_weights/` (Q82) | orbit-1 poles of K_c; archived poles on unselected classes | closed internally | cited, not re-executed |
| Q85 (`docs/RESEARCH_STATE.md` §3) | the coefficient c is not fixed by symmetric chronologies | obstruction | cited |
| `research_archive/2026-11-11_hidden_parity/` | no native Δ-linear term | obstruction | cited, not used |
| `RESEARCH_LOG.md` (24-clock entry: "Native Schur susceptibility ratio 1.09375–1.12492") | a numerical susceptibility ratio across 24-clock modes; a different object | — | not re-executed; not the same question |
| `claude_team/**` | no earlier P3 result (the 11:36 S3 session left no output) | — | searched |

Search terms: observable_nonuniqueness, observable_map_search, 266/15, 521/30, static susceptibility/compliance,
Schur relaxation, decimation, selection theorem, harmonic mean.

## What stays open

1. **Escape from C3 by channel resolution (next attempt).** Rebuild the native hidden source (U_h, P3, P5) and Kbar or
   K_c with `cathedral_engine`. Compute the A5-reduced static susceptibility on the multiplicity space of the 4 in
   4₃ ⊕ 4₅. Then decide: (i) whether the native embedding fixes the *relative* normalisation of the P3 and P5
   channels; (ii) the dimensionless invariant(s) of (X, Y) there; (iii) whether that invariant satisfies RGW, N and
   RGi. The likely survivor is a ratio of the P5 and P3 channel susceptibilities. It is not computed here.
2. **P3.2.** Is there a native unit for h_eff (dimension 1 in Hessian units)? Without one, h_eff is a number only in
   declared units.
3. **Dependence on c.** The orbit-1 value h_eff(c) waits on the chronology coefficient c (Gate A, lane s2).

## Final comparison (measured values, if any; never used upstream)

None. No measured value is compared or used.
