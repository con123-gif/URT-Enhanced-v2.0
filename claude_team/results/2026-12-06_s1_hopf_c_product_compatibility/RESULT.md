# On the Hopf route, no recorded constraint fixes the 2I metric c; the product-compatibility premise PC does, and its solutions are exactly the five fibre translates of the bare pullback (c = d/6). The section product of the full pullback is the face-product lift: map1 + umklapp = map2

- Problem: P1.4d (Hopf route, scale; RESUME HERE of 18:20, after P1.4c)
- Lane: s1
- Type: OBSTRUCTION (headline: C1–C18 and C leave c free), with an exact CLASSIFICATION (the PC-compatible per-sheet lifts)
  and a LEMMA (the split identity with its umklapp term)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06 (exit 0, 38 checks, 11.3 s); `team_ci.py run --only` pass (11.49 s); team CI run
  47709290507 on a97772b: ✅ PASS (19.08 s)
- Check: `s1.hopf_c_product_compatibility`

## Setting and the readings used

This is the setting of P1.4a–c (`results/2026-12-06_s1_hopf_eigen15_a5_type/`, `…_hopf_c4_native_lines_j_weights/`,
`…_hopf_c11_frame_section_scale/`): the archived 2I/600-cell Hopf carrier of Q55, with H8 = 4₃ ⊕ 4₅ on the 20 Hopf faces.

- **F′** is the pullback u ↦ u∘fof, a unital algebra map. **P_n** is the projector onto sheet n of the fibre group
  ℤ10 = ⟨z⟩ (f(qz) = ζ^{−n}f(q), ζ = e^{2πi/10}); charges are therefore defined mod 10. **E₁₅** is the L = 15 projector on
  the sheets ±2, ±4, where V_n¹⁵ is the A5 irrep 4 (P1.4a). **R_k** is the right translation (R_kf)(q) = f(qz^k).
- **Per-sheet lifts** T_n = λ_nP_nF′P_h (n = ±2, ±4), and **T = Σ_n T_n**. **Metrics** c·(counting) on 2I and d·(counting)
  on the faces, as in P1.4c. **C11-Q60** is Σ_n T_n†T_n = P_h in the (c, d) metrics. **C** is charge conjugation
  (λ₋ₙ = conj λ_n). **AP** (P1.4c): both products are the coefficient-1 pointwise products.
- The three bilinear maps H8 × H8 → V₄¹⁵:
  map1_raw(y, y′) = E₁₅[(P₂F′y)(P₂F′y′)] (section product of the charge-2 sheet; P1.4b/c's map1 is λ₂² map1_raw);
  **U**(y, y′) = E₁₅[(P₋₂F′y)(P₋₄F′y′) + (P₋₄F′y)(P₋₂F′y′)] (umklapp: (−2) + (−4) = −6 ≡ 4 mod 10);
  map2_raw(y, y′) = P₄F′P_h(y ⊙ y′) (lift of the face product; P1.4b/c's map2 is λ₄ map2_raw).
- **PC (product compatibility on the charge ±4 channels)** is the premise
  E₁₅P_k[(Ty)(Ty′)] = T_k(y ⊙ y′) for all y, y′ ∈ H8 and k = ±4.
  It states that the lift intertwines the face product with the 2I product on the two channels a C₊₄ join uses. It is
  **not** one of MAP_SPEC's C1–C18.

## Statement

**1. Leak-free lift (exact operator identity).** For n = ±2, ±4, E₁₅P_nF′ = P_nF′P_h as operators C(faces) → C(2I). It
was checked on all 20 face deltas. So E₁₅P_nF′(1 − P_h) = 0: the non-hidden face functions (A5 types 1, 3, 3′, 5) never
reach the irrep 4 at L = 15, as Schur's lemma requires. Also F′y = Σ_{n=±2,±4} P_nF′y exactly for y ∈ H8.

**2. Split identity (LEMMA, exact on all 36 basis pairs).** Charges add mod 10, so P₄[(F′y)(F′y′)] is the sum over the
pairs (2, 2), (−2, −4) and (−4, −2). Because F′ is multiplicative, item 1 gives

  E₁₅P₄[(F′y)(F′y′)] = map1_raw(y, y′) + U(y, y′) = map2_raw(y, y′).

The charge −4 channel satisfies the same identity and is the complex conjugate of the charge 4 channel. So the section product of
the **full** pullback, projected to V₄¹⁵, **is** the lift of the face product. P1.4b's map1 is its umklapp-free part.

**3. Coordinates (exact; consistent with P1.4b).** Take κ := map2_raw on 4₃ × 4₃. On the blocks 4₃ × 4₃, X4₃ × X4₃ and
4₃ × X4₃, each map is (A, B, D)·κ, with t = tan(π/5) and it = (ζ − ζ⁹)/(ζ + ζ⁹):

| map | A | B | D | c₀ = A + B/15 |
|---|---|---|---|---|
| map1_raw | √5/5 | 10 − 5√5 | it | (10 − 2√5)/15 |
| U (umklapp) | 1 − √5/5 | 5√5 − 5 | 2it | (10 + 2√5)/15 |
| map2_raw | 1 | 5 | 3it | 4/3 |

The map1_raw and map2_raw rows equal P1.4b's certified coordinates after its normalisations (×10/1500 and ×1). The U row is
new. Finally, det_(A,B)(map1_raw, U) = det_(A,B)(map1_raw, map2_raw) = 6√5 − 10 ≠ 0, so the three maps span a plane and any
two of them are independent.

**4. Classification of PC among per-sheet lifts (exact).** By items 2–3, PC on channel 4 reads
(λ₂² − λ₄)·map1_raw + (λ₋₂λ₋₄ − λ₄)·U = 0. Independence turns this into λ₄ = λ₂² = λ₋₂λ₋₄. Channel −4 gives
λ₋₄ = λ₋₂² = λ₂λ₄. These four equations imply λ₋₄ = λ₂³, then λ₋₂ = 1/λ₂ (or λ ≡ 0), then λ₂⁵ = 1. Hence

  **PC ⟺ λ ≡ 0, or λ_n = ζ^{na} for one a ∈ ℤ/5.**

The five non-zero solutions are T_a = R_{−a}F′P_h, the pullback along the fibre-translated Hopf map q ↦ fof(qz^{−a}). This
was checked exactly on the basis for a = 0, …, 4, and R₅F′ = F′. At a = 1, PC was also checked directly on channel 4 and on
the pure-umklapp channel k = 2, which has the pairs (4, −2), (−2, 4) and (−4, −4). Every solution has |λ_n| = 1 and satisfies
C. The solutions form one orbit of the fibre ℤ10 action, which is C3's symmetry. Up to that symmetry, **PC has the
unique non-zero solution λ = 1, the bare pullback.**

The umklapp-free version of PC, E₁₅[(T₂y)(T₂y′)] = T₄(y ⊙ y′), reads λ₂²·map1_raw = λ₄·map2_raw. Its only solution is
λ₂ = λ₄ = 0, so it is **unsatisfiable** together with C11-Q60. Product compatibility therefore needs the umklapp channel of
the finite fibre.

**5. What PC and C11-Q60 force (exact).** Each PC solution satisfies ⟨T_ay, T_ay′⟩_count(2I) = 6⟨y, y′⟩_count(faces). This
was checked for a = 0, 1, 3. So in the (c, d) metrics ⟨T_ay, T_ay′⟩_c = (6c/d)⟨y, y′⟩_d, and

  **PC ∧ C11-Q60 ⟺ λ_n = ζ^{na} (a ∈ ℤ/5) and c = d/6.**

On P1.4c's frame segment w = (1 + tφ, 1 − tφ, 1 + t, 1 − t), PC makes w uniform, which forces t = 0. So PC also gives what
P1.4c needed C for. With d = 1 (Q60's U_h, cited), c = 1/6, and P1.4c's formulas give HS²(map1) = 2(23 − 3√5)/675.

**6. Obstruction (the answer to P1.4d; proof in text, family instances executed).** Consider the one-parameter family
(c, λ_n) = (d/(6s²), s), s > 0, of per-sheet lifts. Every member satisfies C11-Q60 (w_n = 1), C, and every MAP_SPEC
constraint C1–C10, C14 and C18 that applies on the Hopf route. Proof: those constraints are (i) gradings or equivariance
conditions (C1, C2, C3/C9 under any reading, C14, C18), (ii) linear and homogeneous in the join (C4, hence C7, C8 by MAP_SPEC
§4.1; C5, C6), or covariance conditions on an operator that scales by a positive factor (C10: it equals C4 for
source-function joins, and for off-diagonal joins it is a covariance condition on BG_sB†, which along the family is only multiplied
by a positive scalar), or (iii) C. A uniform scalar metric c on 2I changes no adjoint of an operator
on C(2I) and no unitarity of a diagonal gauge transformation, so none of them involves c. None involves the absolute scale of
λ either. C12 is the open normalisation datum itself. C13 sees the joined operator only through g·λ², with the coupling g
free (P1.3f; P1.4c Corollary 6). Along the family, HS²(map1) = s²·HS²(map1_raw)/(6d) moves with s, while HS²(map2) does
not. PC holds only at s = 1. The family was executed at s² = 1/6 (Q55/Q60's own point: c = d, λ = 1/√6; **not** PC),
s² = 1 (PC) and s² = 20 (c = d/120).

**Answer.** Neither C3 (charge matching under the fibre ℤ10), nor the C4 Ward identities, nor C forces the multiplicative
lift. **c is a free premise under the recorded constraints.** The weakest premise found that fixes it is PC, which is not
recorded. On the per-sheet lifts, PC gives λ = 1 up to the fibre symmetry, together with c = d/6 and t = 0. In words: the
2I measure pushes forward to the face measure, and F′ is an isometry.

## Proof / construction

`certificate.py`, Parts A–G, exact throughout: integers, `Fraction`, and ℚ(ζ₁₀) as 4-vectors on (1, ζ, ζ², ζ³). Parts A–B
re-execute P1.4c's anchor: the archived `hopf_charged_carrier.py`, exact 2I with 14 400 products, the faces, P3, P5 and X.
- **C**: all 80 sheet projections of the 8 basis lifts; the operator identity on the 20 face deltas for each of the 4 sheets.
- **D**: for the 36 pairs (i ≤ j), the products (F′b_i)(F′b_j), their sheet-±4 parts against the explicit pair sums, the three maps
  in each of the two channels (216 outputs, all in V_{±4}¹⁵), the split and the conjugation relation.
- **E**: block ratios against κ at one reference point, then a check that each whole block equals that scalar times κ on all
  16 entries; the closed forms; the determinant.
- **F**: E1–E4 at λ_n = ζ^{na} for a = 0, …, 9 (5 distinct); T_a = R_{−a}F′P_h on the basis; PC computed directly at a = 1 on
  channels 4 and 2; |λ| = 1 and C; the umklapp-free determinant.
- **G**: the Gram identity for a = 0, 1, 3; φ ≠ 1 (uniform w ⟹ t = 0); the family at three values of s².

The "only if" half of item 4 is the algebra in the statement, applied to the executed independence of item 3. The
obstruction in item 6 is a homogeneity argument, proved in text.

## Scope (the hypotheses this holds under)

- This holds for the archived 2I/Q55 carrier, for the per-sheet lifts λ_nP_nF′P_h of P1.4c, and for site-diagonal,
  left-invariant metrics (c, d). General lifts in Hom_A5(H8, V_n¹⁵) ≅ ℂ² (P1.4a) are not classified under PC.
- PC is imposed on the charge ±4 channels only. At the solutions it also holds on channel 2, which was checked directly at a = 1.
- PC presupposes AP (coefficient-1 products). With product coefficients μ on the faces and ν on 2I, PC gives λ = μ/ν
  (algebra in text, not executed), so it fixes c relative to those coefficients.
- d = 1 is cited from Q60's U_h and J, which were not rebuilt here (as in P1.4c).
- Item 6 covers the constraints as recorded in MAP_SPEC §3 (C1–C18) plus C. It is not a statement about principles not yet
  written down.
- PC is a premise, not a derivation. This result does not claim PC is native. It locates exactly what PC decides.
- Nothing here selects a C₊₄ line among the three J-weights (P1.4a/b). Item 2 shows only that PC ties the "full section
  product" to map2.

## Prior-work ledger

| Source | Scope | Status | Executed here? |
|---|---|---|---|
| `research_archive/2026-11-12_q55_hopf_wilson/` (Q55) | F(q, f(q)) = 1/√6; T_n = B_n†FP_h; L_nT_n = 15T_n | THEOREM | sheet content and L = 15 re-checked on the basis (Part C) |
| `research_archive/2026-11-12_q60_hopf_h64_frame/` (Q60) | M†M = P8 via U_h, J | THEOREM (fixed frame) | U_h, J cited (d = 1), not re-run |
| `claude_team/results/2026-12-06_s1_hopf_eigen15_a5_type/` (P1.4a) | V_n¹⁵ = 4; Hom(Sym²H8, V¹⁵) = 3 | CI green, review pending | used: the block form of item 3 rests on Hom_A5(Sym²4, 4) = 1 and Hom_A5(Λ²4, 4) = 0 |
| `claude_team/results/2026-12-06_s1_hopf_c4_native_lines_j_weights/` (P1.4b) | (A, B, D) of map1 and map2 | CI green, review pending | reproduced exactly by a different extraction (Part E) |
| `claude_team/results/2026-12-06_s1_hopf_c11_frame_section_scale/` (P1.4c) | frame segment; HS²(map1) ∝ 1/c; AP | CI green, review pending | its anchor code re-executed; its segment and HS formulas cited |
| `claude_team/proposals/2026-12-06_hopf_section_product_test.py` T6 (explorer) | the fibre is ℤ10; section-product charges add mod 10 (4 + 4 → −2, 2 + 4 → −4) | PROPOSAL test, executed by the explorer | the general fact is re-checked here for the ±4 channels; the identity map1 + U = map2 and the role of U in PC are new |
| `claude_team/results/2026-12-04_s1_map_spec/MAP_SPEC.md` | C1–C18 | LEMMA | read; item 6 goes through the list |

Search terms: umklapp, product compatibility, multiplicative lift, algebra homomorphism, pushforward, push-forward, section
product. Other hits are in the RH-line files (unrelated operators), in Q161cv (an S² density flow, unrelated) and in the
team's own Hopf notes listed above. No archived product-compatibility condition for the Hopf lift was found. No
shared-Queue item was taken.

## What stays open

- **Is PC native?** It is the statement "the lift is an algebra map on the C±4 channels". Nothing in MAP_SPEC records it. A
  case for it would have to come from the meaning of the joined operator, for example the Hopf charged field as a section of
  the bundle 2I → faces with its algebra structure. A new premise would need to be named for that.
- **General lifts.** Classify PC on Hom_A5(H8, V_n¹⁵) ≅ ℂ² per sheet (P1.4c's open item (s)). The per-sheet answer here is
  discrete, but the general one might not be.
- **Line selection.** Under PC the full section product is map2, while P1.4b's J-reading keeps a single J-weight line.
  Whether PC and the J-reading are compatible is the next question for the Lead's decision (REQUEST of 13:20). U carries
  c₀ = (10 + 2√5)/15. Its c± were not computed here (they need √−15).

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
