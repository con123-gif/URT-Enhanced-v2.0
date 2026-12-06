# On the Hopf route, the C11-Q60 frame identity fixes the face product's scale but not the section product's. map1 = E₁₅[(T₂y)(T₂y′)] keeps the free metric c on 2I (HS² ∝ 1/c). Among per-sheet lifts, the frame solutions form a segment, and charge conjugation picks its centre

- Problem: P1.4c (Hopf route, scale only; RESUME HERE of 17:20, after the P1.3f Corollary)
- Lane: s1
- Type: OBSTRUCTION (headline). It includes an exact CLASSIFICATION of the per-sheet frame solutions and a LEMMA on map2.
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06 (exit 0, 50 checks, 17.7 s); `team_ci.py run --only` pass (17.58 s); team CI run
  47684572597 on 8ebef07: ✅ PASS (27.67 s)
- Check: `s1.hopf_c11_frame_section_scale`

## Setting and the readings used

This is the setting of P1.4a/P1.4b (`results/2026-12-06_s1_hopf_eigen15_a5_type/`,
`results/2026-12-06_s1_hopf_c4_native_lines_j_weights/`): the archived 2I/600-cell Hopf carrier of Q55, with H8 = 4₃ ⊕ 4₅ on
the 20 Hopf faces and X the rational antisymmetric A5-commutant (X² = −15P_h).

- **F′** is the pullback of face functions to 2I, u ↦ u∘fof. **P_n** is the charge-n sheet projector. **V_n¹⁵** is the
  L = 15 eigenspace in sheet n (the A5 irrep 4, P1.4a). **G′_n := F′ᵀP_nF′** is computed with the counting measure on both sides.
- **Metrics.** The metrics are site-diagonal and invariant under left multiplication by 2I: c·(counting) on 2I and
  d·(counting) on the faces. Left invariance forces a site-diagonal metric to be uniform, so c and d are its only freedom.
  The face metric is d = 1: it is the H64 metric pulled back through Q60's partial isometry U_hJ† (U_h†U_h = P_h^old, J a
  permutation). That step is **cited** from Q60 and not re-executed here. Nothing on the H64 side fixes c.
- **Lifts.** T_n := λ_n P_nF′P_h, n = ±2, ±4. These are A5 × U(1)-equivariant into V_n¹⁵ (Q55 Thm 2, re-checked here).
  Q55/Q60's own choice is λ_n = 1/√6 with c = d = 1 (F = F′/√6; B_n† only changes the coordinates unitarily).
- **C11-Q60** is the frame identity Σ_n T_n†T_n = P_h, with adjoints taken in the (c, d) metrics. It is equivalent to
  Q60's M†M = P8 after U_hJ†. Put **w_n := 6c|λ_n|²/d**. Then C11-Q60 ⟺ Σ_n w_n P_hG′_nP_h = 6P_h.
- **The two native C₊₄ maps** (explorer proposal; P1.4b):
  map1 = E₁₅[(T₂y)(T₂y′)] = λ₂²·map1_raw, with map1_raw := E₁₅[(P₂F′y)(P₂F′y′)] (section product on 2I);
  map2 = P₄(λ₄F′)P_h(y ⊙ y′) = λ₄·map2_raw, with map2_raw := P₄F′P_h(y ⊙ y′) (lift of the face product).
  Both products are the algebra products of C(2I) and C(faces) with coefficient 1. Call this premise **AP**.
- **Scale** means the Hilbert–Schmidt norm of the bilinear map in the (c, d) metrics. Any norm of a bilinear map scales the
  same way under (c, d, λ), so the conclusions do not depend on this choice.

## Statement

**1. Frame identity, rebuilt exactly (re-derives Q55 Thm 2 and Q60's M†M = P8 on the faces).** Σ_{n=0}^{9} G′_n = 6·I₂₀.
Every G′_n is Hermitian, and G′₋ₙ = conj G′_n. P_hG′_nP_h = 0 for n = 0 and for every odd n. Finally,
P_h(G′₂ + G′₋₂ + G′₄ + G′₋₄)P_h = 6P_h. So T_n = P_nF′P_h/√6 satisfies Σ T_n†T_n = P_h in the counting metrics. All 32
lifts of the basis of H8 lie in their sheet and at L = 15.

**2. Classification of the per-sheet frame solutions (exact).** On H8,
P_hG′_{±2}P_h = α₂P3 + α′₂P5 ± γ₂X and P_hG′_{±4}P_h = α₄P3 + α′₄P5 ± γ₄X, with

  α₂ = 3(5 + √5)/10, α′₂ = (3 − √5)/2, α₄ = 3(5 − √5)/10, α′₄ = (3 + √5)/2, γ₄ = (2i/5)·sin(2π/5), γ₂ = −γ₄/φ.

There is no component along the symmetric commutant S = X(P3 − P5). The even system is non-degenerate
(α₂α′₄ − α₄α′₂ = 12√5/5). So the non-negative weights that solve C11-Q60 are **exactly the segment**

  (w₂, w₋₂, w₄, w₋₄) = (1 + tφ, 1 − tφ, 1 + t, 1 − t),  |t| ≤ 1/φ,

and the phases of the λ_n stay free (U(1)⁴). At t = ±1/φ one charge-2 sheet is switched off, and the frame identity still holds
exactly. A control point off the kernel fails. **Charge conjugation** (T₋ₙy = conj T_ny, i.e. |λ₋ₙ| = |λ_n|) selects t = 0,
the Q55/Q60 point. Without it, C11-Q60 does not fix even the per-sheet normalisations.

**3. Hilbert–Schmidt norms (exact, counting metrics, λ = 1).** HS²(map1_raw) = 4(23 − 3√5)/225 ≈ 0.289632, and
HS²(map2_raw) = 4(105 − √5)/225 ≈ 1.826914. As a cross-check, their ratio equals the one predicted by P1.4b's certified
coordinates (A, B, D): HS²(κ⊗q) = (|A|² + |B|²/225 + 2|D|²/15)·K, with K = HS²(κ) = 20(3 + √5).

**4. Scaling law (proof in text; executed at four metric pairs).** The maps are defined on functions, so for metrics
(c, d), HS² = c·|λ-factor|²·HS²_count/d². With the frame weights this gives

  HS²(map1) = w₂²·HS²(map1_raw)/(36c),  HS²(map2) = w₄·HS²(map2_raw)/(6d).

The formulas were evaluated exactly at d = 1 with c = 1, 1/6 and 1/120, using the exact HS² values of item 3. As an
independent check, HS² was recomputed from scratch with Haar metrics on both sides, (c, d) = (1/120, 1/20), where λ = 1,
using a different Gram inverse and inner product. It agrees with the formulas.

**5. Obstruction (the answer to P1.4c).** At the C-symmetric frame point (t = 0), under AP:
- **map2 (face product):** HS² = 2(105 − √5)/(675·d). This is **fixed by the face metric alone**, and that metric is native
  (d = 1 via U_h). The 2I metric c drops out, because map2 contains one C11-normalised lift.
- **map1 (section product):** HS² = (23 − 3√5)/(2025·c). This **depends on the metric c of the 2I carrier**, which C11-Q60
  does not fix. The frame identity fixes only c|λ₂|², while the section product scales as |λ₂|²·√c, a different combination.
  The pointwise product on a carrier with measure c has operator constant ∝ c^{−1/2}. Three natural readings give HS² in the
  ratio **1 : 6 : 120**:
  - c = 1 (lattice sites orthonormal; Q55/Q60's own frame): HS²(map1) = (23 − 3√5)/2025;
  - c = 1/6 (the lift is the bare pullback, a unital algebra map: λ = 1 forces c = d/6): 2(23 − 3√5)/675;
  - c = 1/120 (Haar state, ‖1‖ = 1): 8(23 − 3√5)/135.

Along the segment of item 2, at fixed (c, d), map1 scales as w₂² and map2 as w₄ (×4 and ×φ at t = 1/φ). So **without charge
conjugation, neither scale is fixed.**

**The expectation recorded in RESUME HERE ("map1 yes, map2 no") is reversed.** map1 does not inherit a C11-fixed scale, and
map2 does (given AP and the U_h metric).

**Corollary 6 (C12 on the Hopf route; proof in text).** Suppose AP and charge conjugation are accepted. Then C11-Q60 fixes
the coupling of the face-product line, and the section-product line needs exactly one more datum: the metric scale c of the
2I carrier. Equivalently, a premise relating λ to the identity map: λ = 1, the algebra-map lift, gives c = d/6. Without AP,
both couplings are free. AP is a normalisation premise, not a constraint of P1.3f's types E or I, and no MAP_SPEC constraint
of those types fixes it.

## Proof / construction

`certificate.py`, Parts A–F, exact throughout: integers, `Fraction`, and ℚ(ζ₁₀) as 4-vectors on (1, ζ, ζ², ζ³). Parts A–B
are P1.4b's anchor, re-executed: the archived `hopf_charged_carrier.py` gives the exact 2I (14 400 products), the fibre, the
faces, exact P3/P5 equal to the archived floats, and X.
- **C.** G′_n for all 10 sheets (20 lifts × 10 projections), and the identities of item 1.
- **D.** Trace-orthogonal decomposition of P_hG′_nP_h on {P3, P5, X, S}, with zero residual. Then the even determinant, the
  odd kernel γ₄/γ₂ = −φ, the exact frame identity at t = 0 and t = ±1/φ, and the control point.
- **E.** The 64 outputs of each map on the basis (a_i, Xa_i), all checked to lie in sheet 4 at L = 15. Then
  HS² = Σ G⁻¹_{ik}G⁻¹_{jl}⟨C(b_i,b_j), C(b_k,b_l)⟩, the exact Gram inverse, the closed forms, and the cross-check with P1.4b.
- **F.** The three readings of c, the independent Haar–Haar recomputation, the pullback's multiplicativity
  (F′(uv) = F′u·F′v, F′1 = 1), and the segment endpoint.

The scaling law in item 4 is homogeneity. For a bilinear map defined on functions, an orthonormal basis of metric d is
u/√d, which gives 1/d², and the output norm² carries c. Substituting |λ_n|² = w_n d/(6c) gives the formulas.

## Scope (the hypotheses this holds under)

- This uses the archived 2I/Q55 carrier and the two maps exactly as defined above (map1 projected by E₁₅). The v61 route is
  P1.3f.
- **Metrics.** The metrics are site-diagonal and left-invariant (c, d). Remark, proved in text and not executed: with
  independent invariant scales c_n on the sheets (allowed by A5 × U(1) without site-diagonality), HS²(map2) = w₄H₂/(6d) is
  unchanged, while HS²(map1) = w₂²c₄H₁/(36c₂²) depends on c₄/c₂². The conclusion is the same.
- **d = 1** is cited from Q60's U_h and J (U_h†U_h = P_h^old). U_h and J were not rebuilt here.
- **AP** (coefficient-1 algebra products) is a premise. Without it, the couplings of both lines are free, as in the P1.3f
  lemma.
- Only lifts of the form λ_nP_nF′P_h are classified in item 2 (one scale per sheet). General A5-equivariant
  T_n ∈ Hom(H8, V_n¹⁵) ≅ ℂ² (P1.4a) give a larger family. It was not classified here.
- Nothing here selects the C₊₄ line (P1.4a/b). This result is about scale only.

## Prior-work ledger

| Source | Scope | Status | Executed here? |
|---|---|---|---|
| `research_archive/2026-11-12_q55_hopf_wilson/` (Q55) | F(q, f(q)) = 1/√6, T_n = B_n†FP_h, ΣG_n = P_h, L_nT_n = 15T_n | THEOREM | rebuilt exactly (Part C); the archived verifier was not re-run |
| `research_archive/2026-11-12_q60_hopf_h64_frame/` (Q60) | M_n = T_nJU_h†, M†M = P8, M†L_chM = 15P8 | THEOREM (fixed frame) | its face form re-derived; U_h, J cited, not re-run |
| `claude_team/results/2026-12-06_s1_hopf_eigen15_a5_type/` (P1.4a) | V_n¹⁵ = 4; G₂ + G₋₂ = 2a₂P3 + 2b₂P5 | CI green, review pending | anchor re-executed; here a₂ = α₂/6 and b₂ = α′₂/6 in closed form |
| `claude_team/results/2026-12-06_s1_hopf_c4_native_lines_j_weights/` (P1.4b) | (A, B, D) of map1 and map2 | CI green, review pending | cross-checked through the HS ratio (Part E) |
| `claude_team/results/2026-12-06_s1_v61_c11_source_scale/` (P1.3f) | v61: C11 does not fix C12; Cor.: the Hopf linear sheet carries a scale | CI green, review pending | its Corollary is sharpened here: the linear sheet carries one, but the section product loses it again through c |
| `claude_team/proposals/2026-12-06_hopf_section_product.md` (explorer) | "the overall scale is not fixed" (F′ normalisation); §7 Kempf–Ness idea for C11/C12 | PROPOSAL | the scale statement is now exact and located (c); the frame segment of item 2 is the level set its §7 asks about |

Search terms: Haar, counting measure, algebra homomorphism, pullback, frame identity, M†M = P8, section product
normalisation. The only hits outside Q55/Q60 are in RH-line files, which concern unrelated operators. No archived
normalisation of the Hopf section product was found. No shared-Queue item was taken.

## What stays open

- **The 2I metric c.** It is the single datum the section-product line still needs. The candidate that seems least arbitrary
  is the algebra-map lift (λ = 1 ⟺ c = d/6). It is the only normalisation under which the lift is multiplicative,
  F′(uv) = F′u·F′v. Under it, map1 can be compared with map2 at all: P₄[(F′y)(F′y′)] = P₄F′(y ⊙ y′) splits into the section
  product, two cross-sheet terms (n, m) = (−2, −4), (−4, −2), and a non-hidden face part. Next step: compute that split
  exactly and decide whether a native constraint forces it.
- Charge conjugation is used to reach t = 0. It is a natural symmetry of the carrier (complex conjugation swaps sheets n and
  −n), but it is not one of MAP_SPEC's C1–C18 as recorded.
- The general (non-per-sheet) lifts in Hom(H8, V_n¹⁵) ≅ ℂ² are not classified under C11-Q60.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
