# Both native C₊₄ lines (section product, face product) carry all three J-weights, with real coordinates and |c₊| > |c₋| > 0. So the J-reading of C3′ sends both to the same C₊₄ line. It does not remove the section product's L = 12 leak

- Problem: P1.4b (Hopf route; LEAD DIRECTIVE 2026-12-06 08:20; RESUME HERE of 12:25)
- Lane: s1
- Type: LEMMA (executed; Corollary 3 is proved in text from Lemma 2 and P1.4a)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06 (exit 0, 56 checks, 3.9 s); `team_ci.py run --only` pass (4.15 s); team CI: see notebook
- Check: `s1.hopf_c4_native_lines_j_weights`

## Setting and coordinates

This is the setting of P1.4a (`results/2026-12-06_s1_hopf_eigen15_a5_type/`). H8 = 4₃ ⊕ 4₅ lives on the 20 Hopf faces. The target
V₄¹⁵ is the A5 irrep 4, and Hom_A5(Sym²H8, V₄¹⁵) ≅ Sym²M\* ≅ ℂ³. X is the rational antisymmetric A5-commutant on H8, with
X² = −15P_h, and **J := X/√15**. Here X is P_h(O − Oᵀ)P_h for the first antisymmetric face orbital in the archived face
order; see Scope for the orientation. The two native quadratic maps of the explorer's proposal were rebuilt independently,
as symmetric bilinear maps over ℚ(ζ₁₀), ζ = e^{2πi/10}:

- **map1** (section product): C₁(y, y′) = E₁₅[(P₂F′y)·(P₂F′y′)]. This is the lift to the charge-2 sheet, then the pointwise
  product on 2I, then the projection onto L = 15.
- **map2** (face product, Q162D on the Hopf faces): C₂(y, y′) = P₄F′P_h(y ⊙ y′).

Every C in the space is κ ⊗ q, with q a complex quadratic form on the 2-dimensional multiplicity space M (P1.4a Lemma 2). Let
κ := C₂ on 4₃ × 4₃, and take a, a′ ∈ 4₃. Then three scalars fix C:

  C(a, a′) = A·κ(a, a′),  C(Xa, Xa′) = B·κ(a, a′),  C(a, Xa′) = D·κ(a, a′).

In the J-adapted basis (e₃, e₅ = Je₃) of M, q₃₃ = A, q₅₅ = B/15 and q₃₅ = D/√15. Put s = i√15. The J-weight coordinates are:
- weight 0: **c₀ = A + B/15**, the coefficient of C∘(π¹⁰⊗π⁰¹ + π⁰¹⊗π¹⁰) on 4₃×4₃, which is c₀/2;
- weight ±4: **c± = (A − B/15) ∓ (2s/15)D**, where the coefficient of C∘(π¹⁰⊗π¹⁰) on 4₃×4₃ is c₊/4 and π¹⁰ = (1 − sX/15)/2.

For a map defined over ℚ(ζ₁₀), c₊ and c₋ are Galois conjugates under s ↦ −s, because √−15 ∉ ℚ(ζ₁₀). So a ℚ(ζ₁₀)-map is either
pure weight 0, or has **both** ±4 parts non-zero. The test C(X·, X·) = +15C means pure weight 0 (B = 15A and D = 0), and
C(X·, X·) = −15C means no weight-0 part (B = −15A). The RESUME's second test, "C(X·,·) + C(·,X·) = 0 iff the ±4 parts are
equal", is in fact equivalent to the first one (it forces C(X·,X·) = 15C). It was replaced by the coordinates (A, B, D).

## Statement

Throughout, t := tan(π/5) = √(5 − 2√5).

**Lemma 1 (explorer's T5, re-derived independently; exact).** Each block of map1 and map2 on 4₃×4₃, X4₃×X4₃ and 4₃×X4₃ is an
exact ℚ(ζ₁₀)-multiple of κ. This was checked at all 16 basis pairs and all 120 points. The ratios are
(A₁/A₂, B₁/B₂, D₁/D₂) = σ·(1/√5, 2 − √5, 1/3), with one common σ (σ = 150 in this normalisation). This is exactly the
explorer's map1 = (1/√5, 2 − √5, 1/3) in map2's block basis. Here √5 = 1 + 2ζ² − 2ζ³, which is +√5 under ζ = e^{2πi/10}.

**Lemma 2 (J-placement of the two native lines; exact, signs rigorous by arb).**

| | (A, B, D) | c₀ | c± | \|c₊\|/\|c₋\| | \|c₀\|/\|c₊\| |
|---|---|---|---|---|---|
| map2 (face product) | (1, 5, 3it) | 4/3 | 2/3 ± (2√15/5)t | 3.9056… | 0.74396… |
| map1 (section product) | (30√5, 750(2 − √5), 150it) | 100 − 20√5 | 80√5 − 100 ± 20√15·t | 5.9786… | 0.40898… |

1. Neither map is pure weight 0 (C(X·,X·) ≠ +15C), and neither lacks a weight-0 part (C(X·,X·) ≠ −15C).
2. Both have **non-zero weight +4 and weight −4 parts** (c₊c₋ ≠ 0, exact). The weight +4 part was also evaluated directly:
   C(π¹⁰a_i, π¹⁰a_j) = (c₊/4)κ(a_i, a_j) over ℚ(ζ₁₀)(s), for all 16 pairs.
3. **Reality.** For both maps, A and B are real and D is purely imaginary (exact). So c₊, c₀ and c₋ are all **real** in the
   κ-frame: the two native lines lie in one real form ℝ³ ⊂ ℂ³ of the space.
4. With J = +X/√15, **|c₊| > |c₋| > 0** for both maps (arb balls). Both native constructions are mostly J-holomorphic.
5. map1 and map2 are different lines (the c₊ ratio differs from the c₀ ratio). c₊(map1)/c₊(map2) is not in ℚ(ζ₁₀): it has
   a non-zero s-part, and its numerical value is 75.4166….

**Corollary 3 (what the J-reading of C3′ does to the two native lines; proof in text).** Suppose the clock U(1) acts on the
real hidden 8 through the native complex structure, y ↦ cos 2α·y + sin 2α·Jy. This is the J-reading of C3′, adopted in Q161da
and conditional (P1.4a Cor. 5). Then the linear constraint C3 (charge matching) keeps exactly the weight +4 part C₊ =
C∘(π¹⁰⊗π¹⁰), and the space of such parts is 1-dimensional (P1.4a Lemma 3). By Lemma 2.2, **map1 and map2 both have non-zero
C₊**, so under the J-reading they define **the same C₊₄ line**, with relative scale c₊(map1)/c₊(map2). The explorer's
two-line ambiguity is exactly their weight-0 and weight −4 content. The J-reading assigns that content clock charges 0 and −4
against Hopf charge +4, and C3 discards it. Since map1∘(π¹⁰⊗π¹⁰) = E₁₅μ(T₂π¹⁰·, T₂π¹⁰·), the J-selected C₊₄ is the section
product of the J-selected charge-2 lift T₂π¹⁰. So the explorer's on-site covariance principle and the J-reading are
consistent. With the opposite orientation (J = −X/√15), C3 keeps c₋ instead. That is still non-zero for both maps, so the
corollary holds for either orientation; only the relative magnitudes change.

**Lemma 4 (the J-reading does not remove the section product's leak; exact).** Every unprojected product (T₂y)(T₂y′) is
charge 4. Its non-15 part 15(1 − E₁₅)μ lies in V₄ at L = 12, the A5-type 5 of V₄ = 3′ ⊕ 4 ⊕ 5 (explorer's T4). In the
analogous frame κ₅ := 15(1 − E₁₅)μ(T₂·, T₂·) on 4₃×4₃, the leak has coordinates (A, B, D) = (1, 10√5 − 25, i√5·t), with
c₀ = 2(√5 − 1)/3 and c± = (8 − 2√5)/3 ± 2t/√3. All three are non-zero, which was also checked by direct evaluation of
15(1 − E₁₅)μ(T₂π¹⁰a_i, T₂π¹⁰a_j) over ℚ(ζ₁₀)(s). So **the J-holomorphic section product μ(T₂π¹⁰y, T₂π¹⁰y) still leaves
the 15 sector.** Projecting onto L = 15 or keeping the type-5 part remains a separate choice, which the J-reading does not
make.

## Proof / construction

`certificate.py`, Parts A–F. Everything is exact: integers, `Fraction`, and ℚ(ζ₁₀) as 4-vectors on (1, ζ, ζ², ζ³) with
the Φ₁₀ reduction. Signs come from python-flint `arb`/`acb` balls.
- **A. Anchor**, as in P1.4a. The archived `hopf_charged_carrier.py` gives exact 2I (14 400 products), ⟨z⟩, the faces q⟨w⟩,
  and an A5-invariant dodecahedral adjF. The exact P3 and P5 equal the archived floats. X = P_h(O − Oᵀ)P_h, with X² = −15P_h,
  X antisymmetric, X swapping 4₃ and 4₅, and X commuting with A5.
- **B. Sheets on functions on 2I.** 10P_n f(q) = Σ_t ζ^{nt}f(qz^t), and L = 12 − A_right. C_φ is a conjugacy class (checked),
  so A_right preserves every sheet. 15E₁₅ = (L − 12)(L² − 20L + 80) on V₄. Every lift, product and output is checked to lie
  in its sheet and, where claimed, in L = 15 (96 evaluations), with E₁₅ idempotent on them.
- **C.** The blocks and the Schur ratios (all pairs, all points). This gives Lemma 1.
- **D.** The weight tests, c₊c₋, the direct π¹⁰ evaluation, reality, and the arb magnitudes. This gives Lemma 2.
- **E.** The leak: L = 12 membership, its κ₅-coordinates and weights, and the direct π¹⁰ evaluation. This gives Lemma 4.
- **F.** The closed forms: d² and the c-values as identities in ℚ(√5) ⊂ ℚ(ζ₁₀), and the sign of Im D by arb.

## Scope (the hypotheses this holds under)

- This is the archived 2I/600-cell Hopf carrier (Q55), with A5 acting by left multiplication, and the two maps exactly as
  defined above: map1 projected by E₁₅, map2 = P₄F′P_h(y⊙y′). Nothing here concerns the v61 route.
- **Orientation.** J = +X/√15, with X from the first antisymmetric face orbital in the archived face order. The sign of J
  relative to Q161da's W, and to the Hopf charge orientation (ζ = e^{+2πi/10}), was **not** fixed here. The opposite sign swaps
  c₊ ↔ c₋ throughout. Every non-vanishing statement holds for both signs. The inequality |c₊| > |c₋| is stated for +X.
- "Real" in Lemma 2.3 means relative to the κ-frame (map2's 4₃×4₃ block). Whether that real form is the fixed set of a native
  real structure on V₄¹⁵ (for example f ↦ conj f(·j), with j inverting the fibre) was not tested.
- Corollary 3 is conditional on the J-reading of C3′. That premise was adopted in Q161da, but it is **not derived**.

## Prior-work ledger

| Source | Scope | Status | Executed here? |
|---|---|---|---|
| `claude_team/proposals/2026-12-06_hopf_section_product.md` + `_test.py` (explorer) | T4: the section product leaks into L = 12 (type 5); T5: map1 = (1/√5, 2 − √5, 1/3) in map2's block basis | PROPOSAL, sandbox | T5 re-derived independently (Lemma 1: agrees, σ = 150); the T4 leak re-derived and refined to J-weights (Lemma 4) |
| `claude_team/results/2026-12-06_s1_hopf_eigen15_a5_type/` (P1.4a) | V_n¹⁵ = 4; Hom = Sym²M\* (1 per J-weight); X² = −15P_h; no T_n J-pure; Cor. 5: the J-reading selects a line, and neither native map is on it | CI green, review pending | its anchor was re-executed here; Cor. 5's untested proviso ("provided the projection is non-zero") is now discharged for both maps |
| `research_archive/2026-11-20_q162d_h64_charge_doubling/` (Q162D) | face product Q(u) = P_h(u⊙u), "modelling identification" | THEOREM for that operation | not re-run; its Hopf-face form is map2 |
| `research_archive/2026-11-21_q161_hidden_complex_chiral_bridge/` (Q161da) | J = W/√15 on the geometric icosahedron labelling; the J-reading of the source | THEOREM (conditional source typing) | read, not re-run; its orientation was not matched to X |
| `research_archive/2026-11-13_q60_charge_tensor_ward/` | asks for an A5-equivariant C₊₄ built from the original operators | CONDITIONAL THEOREM | under the J-reading the line is now unique, and both native constructions reach it |

Search terms: J-weight, J-holomorphic, π^{1,0}, weight +4, section product, Sym²H8, C₊₄. The only RESEARCH_STATE hit ("J-weighted
720 links", Q144b) is an unrelated J. No archived J-weight decomposition of either native doubling was found. No
shared-Queue item was taken.

## What stays open

- **For the Lead (one linear constraint):** adopting the J-reading of C3′ for the Hopf route fixes C₊₄ up to scale (P1.4a
  Cor. 5). By Corollary 3 it agrees with both native constructions. It leaves two things open: its orientation (±J), and the
  L = 15 projection vs keeping the type-5 leak (Lemma 4). Either way, it is a premise to be adopted or rejected, not derived.
- Orientation: relate X to Q161da's W and to the Hopf fibre orientation. This needs an explicit A5-equivariant identification
  of the 20 Hopf cosets with the geometric faces.
- The weight-0 and weight −4 content of the native maps is not zero. Under any reading other than J it stays in play.
- The joined Hopf action and its Ward, Schur and pole tests (C7, C8, C10 and C13 proper) remain to be done.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
