# Link-dressed nearest-neighbour deformations of the v61 hop terms: under the verified symmetry group they are four-dimensional for every tie, and for χ = 1 exactly the four native hop coefficients

- Problem: P1.2b (v61 route, neutral (1,1) class, next matter class after P1.2a: link-dressed nearest-neighbour operators)
- Lane: s1
- Type: CLASSIFICATION
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact, for the archived operator and under Hypothesis L)
- Review: agreed (redteam 2026-12-07, `REVIEW.md`, check `redteam.review_s1_v61_chain`, one review for the s1 v61 chain; nits, no statement change)
- Executed: sandbox 2026-12-04 (exit 0; 100 reported checks plus 40,473 inner assertions; 33.2 s; stdlib + numpy);
  `team_ci.py run --only s1.v61_link_dressed_deformations` pass; team CI: see the lane notebook
- Check: `s1.v61_link_dressed_deformations`

## Setting

h(θ) = (1⊗γ₅)(D_W(e^{iθ}) − M) is the archived v61 Hermitian kernel (192×192, 48 sites = 6 slices × 2³, 528 links),
built from `Newton_Cathedral_Full_v61.py` (imported, unmodified R_EXACT and M_EXACT). The exact term model, 𝒢, the four
ties π and Hypothesis L are those of `2026-12-04_s1_v61_site_matter_factor/RESULT.md` (P1.2a). The 8 temporal directions
are t → t+1 with every spatial offset s ∈ (ℤ/2)³, so each site hops to all 8 sites of the next slice (certified).

**The class.** A link-dressed nearest-neighbour deformation is

  δh(θ) = Σ_l [ e^{iθ_l} γ₅Γ_l at block (x_l, y_l) + e^{−iθ_l} (γ₅Γ_l)† at block (y_l, x_l) ],  Γ_l ∈ M₄(ℂ) arbitrary.

This is the general Hermitian operator linear in the link variables U_l = e^{iθ_l} with constant 4×4 dressing:
528 × 32 = 16 896 real dimensions. Every element is gauge covariant (C4) and Hermitian. Γ_l is in D-language
(δD_W has e^{iθ_l}Γ_l on link l). The archived hop terms are the point Γ_l = s_l·fwd(d_l), with s_l the archived
antiperiodic sign.

**Condition (Hypothesis L).** ρ δh(θ) ρ⁻¹ = ε(g) χ(g) δh(θ′) for every generator g = (ρ, ε) with its exact link map
θ → θ′. Here χ = 1, det R, s₀ or ε, for the four rows: R-even sources under any tie (and R-odd untied); R-odd tied to
spatial inversion; tied to time reversal; tied to every antisymmetry.

## Statement

**Theorem (P1.2b).**

**(i) Slice translations are symmetries outside 𝒢₀.** Let S₀(e_k) translate only the t = 0 slice by e_k (spinor
factor 1). Each S₀(e_k) maps every one of the 1056 link terms exactly to a link term (ε = +1, no phases), so it lies in
𝒢. It is not in 𝒢₀: the temporal Wilson piece restricted to one Hamming class of offsets is fixed by 𝒢₀ but not by
S₀(e_k) (certified for each class). Put 𝒢₁ = ⟨𝒢₀, S₀(e₁), S₀(e₂), S₀(e₃)⟩ ⊂ 𝒢. Its link orbits are the 144 spatial
links and all 384 temporal links. 𝒢₀ has five link orbits: spatial (144), and temporal by the Hamming weight w of the
offset, w = 0, 1, 2, 3 (48, 144, 144, 48).

**(ii) Under 𝒢₀ (the target as posed).** For each of the four ties the twisted-fixed space is **10-dimensional**:
2 on the spatial links, plus 2 on each of the four temporal Hamming classes.

**(iii) Under 𝒢₁.** For each of the four ties the twisted-fixed space is **4-dimensional**: 2 spatial plus 2 temporal.
Every basis vector has the form Γ_l = s_l F(d_l): site-uniform up to the archived antiperiodic sign, and the same for all
8 temporal offsets. Real coefficients, overall sign of each basis element immaterial:

| tie, χ | sources | spatial link along e_k: F | temporal link: F |
|---|---|---|---|
| 1 | R-even (|P₃y|², |P₅y|²), any tie; R-odd untied | 1, γ_k | 1, γ₀ |
| det R | R-odd (ȳXy, ȳiYy) tied to spatial inversion | γ₅γ₀, γ₅γ₀γ_k | iγ₅, γ₅γ₀ |
| s₀ | R-odd tied to time reversal | iγ₀, γ₀γ_k | i·1, iγ₀ |
| ε | R-odd tied to every antisymmetry | γ₅, iγ₅γ_k | γ₅, iγ₅γ₀ |

Each tied row is the P1.2a on-site insertion of that tie (γ₅γ₀, iγ₀, γ₅) times the χ = 1 row, up to factors of i. This
is an observation from the table, not a separate theorem.

**(iv) χ = 1 is exactly the native hop structure.** The χ = 1 space under 𝒢₁ equals span{K_s, W_s, K_t, W_t}, where
K_s: Γ_l = γ_k/2 and W_s: Γ_l = −1/2 on spatial links, and K_t: Γ_l = s_lγ₀/16 and W_t: Γ_l = −s_l/16 on temporal links.
These four are independent, and K_s + R·W_s + K_t + W_t reproduces every archived forward hop term exactly. Because
𝒢₁ ⊂ 𝒢 and χ = 1 is a character of 𝒢, the χ = 1 fixed space of the **full** 𝒢 is contained in this span. The same
containment holds for χ = ε, which is also a character of 𝒢. The P- and T-tie rows are stated for 𝒢₁ only.

**Corollary 1 (range ≤ 1, χ = 1: renormalisation only).** P1.2a proved the on-site factor for χ = 1 over the full 𝒢:
the mass term only. Together with (iv), every Hypothesis-L join in the neutral (1,1) class with matter of range ≤ 1
(on-site, plus link-dressed operators linear in U) and χ = 1 has the form

  h(θ) + Σ_α s_α(y)[a_α·mass + b_α K_s + c_α W_s + d_α K_t + e_α W_t].

This is the archived Wilson structure with its five coefficients (M; spatial kinetic 1 and Wilson R; temporal kinetic
1 and Wilson 1) shifted by source-dependent amounts. It adds no new operator structure. In the **untied** case this
covers the whole (1,1) class at range ≤ 1. New operator structure in the (1,1) class at range ≤ 1 needs an R-odd source
with a tie (P, T or ε). This confirms the P1.2b guess in the notebook, as an upper bound valid for the full 𝒢.

**Corollary 2 (𝒢₀ was too small at link level).** Under 𝒢₀ alone the χ = 1 space has 6 directions beyond the native
pieces: separate temporal kinetic and Wilson coefficients for each Hamming class (2 × 4 − 2). The verified slice
translations remove exactly these. The P1.2a on-site results are unchanged: slice translations have spinor factor 1,
ε = +1 and (s₀, det R) = (+1, +1), so they fix every site-uniform insertion.

**Corollary 3 (the time-reversal tie carries the temporal holonomy).** A uniform shift θ_l → θ_l + φ of every temporal
link phase has derivative Γ_l = i s_l (γ₀ − 1)/16 (exact). This is a constant temporal U(1) background. Its
gauge-invariant content is the winding holonomy e^{6iφ}, an imaginary-chemical-potential direction. It lies in the
χ = s₀ space and in no other tie's space. The uniform spatial phase directions (a constant spatial vector potential
along e_k) lie in no tie's space. So at range ≤ 1, an R-odd source tied to time reversal can enter as a source-dependent
temporal holonomy, and this is the only uniform U(1)-background channel among the four ties.

## Proof

(i), (ii), (iii) are executed exactly by the certificate. Each generator is verified term by term over ℚ(i) on all 1056
link terms (Part B), with a floating-point check of ρh(θ)ρ⁻¹ = εh(θ′) on the archived `wilson_operator_from_links` at the
deterministic non-flat links of Q53. The largest residual is 1.1·10⁻¹⁶. The deformation condition is derived term by
term. If the forward term of l maps to the forward term of l′ with phase i^q, then Γ_{l′} = χ i^{−q} UΓ_lU⁻¹. If it maps
to the backward term of l′, then Γ_{l′} = χ i^{q} γ₅(UΓ_lU⁻¹)†γ₅. On the real basis {e_l ⊗ B_a, e_l ⊗ iB_a} (B_a the 16
Hermitian Clifford elements) each generator then acts by a signed permutation (checked for all 11 generators and all
4 ties). A fixed vector is constant up to sign on each orbit of this action. An orbit contributes one dimension exactly
when its signs are consistent; an inconsistent orbit forces zero. So the dimension is the number of consistent orbits,
and their disjoint supports give a basis (Part C).

**Independent count (Part D1).** For every link orbit and tie the dimension is recomputed by Frobenius reciprocity. The
Schreier generators of the stabiliser of a base link act on its 32-dimensional slot; they generate a group of order 32
(spatial; temporal w = 1, 2 under 𝒢₀) or 96 (temporal w = 0, 3 under 𝒢₀; all temporal under 𝒢₁). Its Burnside average
of traces equals the signed-orbit count in all 28 cases.

**Floating-point rebuild (Part D2).** All 16 basis vectors of (iii) are rebuilt as 192×192 operators and checked against
ρδh(θ)ρ⁻¹ = εχ δh(θ′) for all 11 generators at non-flat links; the largest residual is 6·10⁻¹⁶. A negative control (a
single-link deformation) fails the test as it must.

(iv) The four native pieces are fixed by all 11 generators with χ = 1 (exact). They have disjoint supports, so they are
independent. The space has dimension 4, so they span it. The containment for 𝒢 follows from 𝒢₁ ⊂ 𝒢. Corollary 3 is an
exact span test. ∎

## Scope (the hypotheses this holds under)

- It covers the archived v61 kernel with the archived R and M. The symmetry identities are verified for those values.
- The class is nearest-neighbour, **linear in the link variables**, with constant 4×4 dressing. Plaquette-dressed terms,
  terms of higher degree in U, and longer-range hops are **not** covered.
- **Hypothesis L is a premise, not a derivation.** The tie π is a discrete choice. All four ties are classified, and
  none is selected.
- 𝒢₁ ⊂ 𝒢 is an explicit verified subgroup. No claim is made that 𝒢₁ is all of 𝒢 (modulo gauge transformations). The
  χ = 1 and χ = ε statements bound the full 𝒢 from above. The P- and T-tie rows hold for 𝒢₁, on which (s₀, det R) is
  well-defined.
- The nonlinear constraints C10–C13 (normalisation, coupling, pole and residue) are not imposed here; that is P1.3.
- "Native coefficients" means the five coefficients of the archived Wilson structure. Only R and M are free parameters
  of v61; the kinetic normalisations and the temporal Wilson coefficient are fixed numbers there.
- No gate is closed and no physical identification is made. δ⋆, δ_cl and Δ are untouched.

## Prior-work ledger

Searched `docs/`, `research_archive/**/*.md`, `RESEARCH_LOG.md` and `claude_team/**` for: link-dressed, slice
translation, slice-wise, hop deformation, Hamming weight or class, Polyakov, imaginary chemical potential, and
Wilson/hop/kinetic near renormalisation.

| Source | Scope | Status | Executed? |
|---|---|---|---|
| P1.2a `claude_team/results/2026-12-04_s1_v61_site_matter_factor/` | 𝒢₀, the term model, the ties, the on-site factor | CLASSIFICATION, team CI pass, review pending | executed; term model and 𝒢₀ rebuilt here and extended |
| Q53 `research_archive/2026-11-12_gate_b_v61_internal_symmetry/` | A5 acts trivially on v61; spatial-parity relation | CI-executed | used through P1.2a |
| MAP_SPEC `claude_team/results/2026-12-04_s1_map_spec/MAP_SPEC.md` l. 42 | names link-dressed bilinears as members of 𝒪 | LEMMA | this result classifies that class |
| Q59 C1–C2 `research_archive/2026-11-12_q59_time_generator/` | on the 24-clock operator, the only gauge-invariant antisymmetric datum is the holonomy (imaginary chemical potential) | archived, CI-executed there | not used; an analogous phenomenon on a different operator, cited for context of Cor. 3 |
| Q105–Q111, Q159 (`docs/RESEARCH_STATE.md`) | declared charged joins, Berry bands, Bloch kernels on v61 | conditional constructions | not executed here; none classifies covariant link deformations |

No archived file classifies the lattice-covariant link deformations of v61 or uses slice translations.

## What stays open

1. **P1.3 on the range-≤1 class.** For χ = 1 it is the five-coefficient Wilson family, so C11–C13 become statements
   about the spectrum of h(θ; M, κ_s, r_s, κ_t, r_t) as the coefficients move with y.
2. **The tied sectors.** Is the T-tie holonomy direction (Cor. 3) the channel the native source action selects? The tie
   is still a premise.
3. Whether 𝒢₁ is all of 𝒢 modulo gauge, and whether the P/T rows extend to 𝒢.
4. Next matter classes: plaquette-dressed or range-2 terms, and the charged class (2,1), which needs a declared site
   localisation (MAP_SPEC §4.2).

## Final comparison

None. No measured value is used or compared.
