# On the general A5-equivariant Hopf lifts, product compatibility on all four charged channels holds exactly for T = 0 and the 20 pullbacks along the A5-maps q ↦ fof(qg) (complete, exact), and all 20 give c = d/6; on the ±4 channels alone (P1.4d's PC) the solutions open into smooth 2-dimensional families

- Problem: P1.4e (Hopf route; RESUME HERE of 22:20, after P1.4d)
- Lane: s1
- Type: CLASSIFICATION (the complete solution set of PC_all on the 8-dim space of all A5-lifts), with an OBSTRUCTION (PC on
  ±4 only is not discrete on general lifts)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06 (exit 0, 34 checks, 86.5 s); `team_ci.py run --only` pass (85.27 s); team CI: see the s1
  notebook entry. Farm job `s1-pc4-groebner-dim` queued (global dimension of PC₄).
- Check: `s1.hopf_general_lift_pc`

## Setting and the readings used

This is the setting of P1.4a–d (`results/2026-12-06_s1_hopf_eigen15_a5_type/` … `…_hopf_c_product_compatibility/`): the
archived 2I/600-cell Hopf carrier of Q55, H8 = 4₃ ⊕ 4₅ on the 20 Hopf faces, F′ = pullback along fof, P_n = the charge-n
sheet of the fibre ℤ10 = ⟨z⟩, E₁₅ = the L = 15 projector, X = the rational antisymmetric A5-commutant on H8 (X² = −15P_h).

- **General lift** (P1.4c open item (s)): T = Σ_{n=±2,±4} T_n with T_n = λ_nP_nF′P_h + μ_nP_nF′XP_h, 8 complex unknowns.
- **PC_k** (P1.4d's premise, channel k): E₁₅P_k[(Ty)(Ty′)] = T_k(P_h(y ⊙ y′)) for all y, y′ ∈ H8.
  **PC₄** = PC on k = ±4 (P1.4d's definition). **PC_all** = PC on all four charged channels k = ±2, ±4. P1.4d found PC on
  channel 2 at its solutions, which is why both are classified.
- **R_g** (g ∈ 2I) is right translation, (R_gf)(q) = f(qg). R_gF′ is the pullback along q ↦ fof(qg).
- Metrics c·(counting) on 2I and d·(counting) on faces; **C11-Q60** is Σ_n T_n†T_n = P_h; **C** is charge conjugation.

## Statement

**1. The lift space (exact).** {P_nF′P_h, P_nF′XP_h} (n = ±2, ±4) are 8 independent A5-maps H8 → V_n¹⁵. The irrep 4 occurs 4
times in C(2I) (regular representation), once in each of the sheets ±2, ±4 (P1.4a). So these 8 maps form a basis of
**Hom_A5(H8, C(2I))**, which has dimension 8: "general lift" here means *every* A5-equivariant linear lift of the hidden 8.

**2. Coordinates and the PC system (exact).** Take every ordered sheet pair (n, m) with n, m ∈ {±2, ±4} and
n + m ≡ k ∈ {±2, ±4} (mod 10), and p, q ∈ {0, 1}. The block E₁₅[(P_nF′X^p a_i)(P_mF′X^q a_j)] (a_i ∈ 4₃) is ψ_{n,m}(p, q)·κ_k,
with ψ ∈ ℚ(ζ₁₀) and κ_k = P_kF′P_h(a_i ⊙ a_j) ≠ 0. The face-product lifts are ρ_k^p(s, t)·κ_k. The data checked are 4 channels ×
3 pairs × 4 (p, q) and 4 × 8 lifts, on 10 entries each, plus pair symmetry and the split identity (P1.4d item 2, now also
k = ±2). PC_k is **3 quadratic equations per channel** (Hom_A5(Sym²H8, 4) = 3): 6 for PC₄ and 12 for PC_all, in 8 unknowns. The
certificate prints them. The fibre acts covariantly: (λ_n, μ_n) ↦ ζ^n(λ_n, μ_n) maps PC_k to ζ^kPC_k.

**3. The 20 pullbacks solve PC_all (THEOREM; proof in text; every case executed).** For each g ∈ 2I, T_g := R_gF′P_h is a
general lift that satisfies PC_k for every k = ±2, ±4.
*Proof.* R_gF′ is a unital algebra map C(faces) → C(2I). It commutes with the left A5 action and with L (L uses right
multiplication by a conjugacy class). So E₁₅P_k[(R_gF′y)(R_gF′y′)] = E₁₅P_kR_gF′(y ⊙ y′). The image R_gF′(1 − P_h)(y ⊙ y′)
has A5 types 1, 3, 3′, 5 only, and E₁₅P_k is the projector onto the 4-isotypic part of sheet k, so that part vanishes.
What remains is P_kR_gF′P_h(y ⊙ y′) = (T_g)_k(P_h(y ⊙ y′)). ∎
T_g depends only on the coset g⟨w⟩, so there are **20 maps**, one per face. Executed for all 20 cosets: R_gF′b_i lies in the
sheets ±2, ±4, with exact coordinates (λ_n, μ_n) on all 8 basis vectors. The 20 are pairwise distinct, and each satisfies all
12 PC_all equations by exact substitution over ℚ(ζ₁₀).
- **5 are per-sheet** (μ = 0): λ_n = ζ^{na}, g ∈ ⟨z⟩⟨w⟩. These are exactly P1.4d's solutions.
- **15 are not per-sheet** (μ ≠ 0). They form 3 further free ℤ5-orbits. The representatives with real λ (faces 0, 19, 2) have
  (λ_{±2}, λ_{±4}) = ((3 + √5)/4, (3 − √5)/4), ((√5 − 3)/4, −(3 + √5)/4), ((1 − 3√5)/4, (1 + 3√5)/4). Their μ ≠ 0 lie in
  ℚ(ζ₁₀) and are printed by the certificate.
- All 20 satisfy **C**, since R_gF′ is real. All 20 satisfy ⟨T_gy, T_gy′⟩_count(2I) = 6⟨y, y′⟩_count(faces), since R_g permutes
  2I. So **PC_all ∧ C11-Q60 ⟹ c = d/6 on every one of them.**

**4. These are all (complete classification; exact).** The 12 × 8 Jacobian of PC_all has rank 8 over ℚ(ζ₁₀) at a representative
of each orbit and at T = 0; fibre covariance carries the rank along the orbits. So the 21 points are isolated and simple. The
reduced Gröbner basis of PC_all over K = ℚ(ζ₁₀) (grevlex) is zero-dimensional with **dim_K K[λ, μ]/I = 21**: exactly 21
complex solutions counted with multiplicity. Hence

  **PC_all ⟺ T = 0, or T = R_gF′P_h for one of the 20 cosets g⟨w⟩,**

i.e. a non-zero A5-lift is product-compatible on every charged channel **iff it is the hidden part of the pullback along an
A5-equivariant map 2I → faces** (all such maps are q ↦ fof(qg)). Every such lift has c = d/6 under C11-Q60 and satisfies C.

**5. PC₄ is not discrete on general lifts (OBSTRUCTION; exact).** PC₄ is 6 equations in 𝔸⁸, so by Krull's height theorem every
irreducible component of its zero set has dimension ≥ 2. Its 6 × 8 Jacobian has rank 6 at all 20 pullbacks. So **through each
of P1.4d's five solutions T_a, and through each of the other 15, passes a smooth 2-dimensional complex family of PC₄
solutions.** P1.4d's "unique up to the fibre symmetry" holds only on the per-sheet slice μ = 0. On general lifts, PC needs the
±2 channels to become rigid.

**Answer to P1.4e.** Under PC₄ the solution set opens into 2-dimensional families, so PC₄ does not force c on general lifts.
Under PC_all it is exactly {0} ∪ {R_gF′P_h : g ∈ 2I/⟨w⟩}. That is **not** just the ℤ5 orbit of the bare pullback: there are three
more orbits. But every member is a pullback along an equivariant map 2I → faces, and **c = d/6 is forced on all of them**.
A sandbox numerical census (1500 Gauss–Newton starts, not used in any proof) found the same 21 points.

## Proof / construction

`certificate.py`, Parts A–G, exact throughout: integers, `Fraction`, ℚ(ζ₁₀) as 4-vectors on (1, ζ, ζ², ζ³), and sympy/flint for
the polynomial algebra. Parts A–B re-execute P1.4c/d's anchor: the archived `hopf_charged_carrier.py`, exact 2I with 14 400
products, the faces, P3, P5 and X.
- **C**: the 32 sheet functions lie in sheet n with L = 15; an exact ratio test for independence.
- **D**: 480 E₁₅ projections and 320 face-product lifts, each a scalar multiple of κ_k on 10 entries; pair symmetry; the split
  identity on all four channels.
- **E**: the 12 polynomials; the (0,1) ≡ (1,0) identity; fibre covariance; the 20 pullbacks' coordinates on all 8 basis
  vectors; PC_all by substitution; distinctness; the per-sheet five; the 4 orbits; C.
- **F**: Jacobian ranks over ℚ(ζ₁₀) through the regular representation (ℚ-rank = 4 × K-rank, exact flint); the Gram identity
  for all 20.
- **G**: the reduced Gröbner basis of PC_all over the algebraic field ℚ(ζ₁₀) (sympy), with ζ = e^{iπ/5}, the certificate's
  embedding; zero-dimensionality (pure powers in every variable); 21 standard monomials.
- `groebner_pc4.py` (farm job `s1-pc4-groebner-dim`): the Krull dimension of PC₄ (it did not finish in 2 min in the sandbox).

## Scope (the hypotheses this holds under)

- This holds for the archived 2I/Q55 carrier, for linear A5-equivariant lifts H8 → C(2I) (all of them, item 1), and for PC as
  defined: E₁₅-projected products, with T_k applied after P_h.
- Items 3–4 are global and complete for PC_all. Item 5 is local at the 20 points, plus Krull's lower bound. The global
  dimension of PC₄ is on the farm.
- The PC₄ families were shown to exist (dimension exactly 2 near the 20 points), not parametrised. Whether C and C11-Q60 cut
  them to finitely many points, and which c they allow, is not computed here.
- d = 1 is cited from Q60's U_h (as in P1.4c/d). PC presupposes AP (coefficient-1 products).
- PC is a premise, not a derivation (as in P1.4d). This result locates what PC_all decides. It does not claim PC is native.

## Prior-work ledger

| Source | Scope | Status | Executed here? |
|---|---|---|---|
| `research_archive/2026-11-12_q55_hopf_wilson/` (Q55) | T_n = B_n†FP_h; L = 15 | THEOREM | sheet content and L = 15 re-checked (Part C) |
| `research_archive/2026-11-12_q60_hopf_h64_frame/` (Q60) | M†M = P8; one charge-2 map cannot intertwine all charges | THEOREM / obstruction | cited (d = 1); not re-run |
| `claude_team/results/2026-12-06_s1_hopf_eigen15_a5_type/` (P1.4a) | V_n¹⁵ = 4; Hom(H8, V¹⁵) = 2; Hom(Sym²H8, V¹⁵) = 3 | CI green, review pending | used for the dimension counts |
| `claude_team/results/2026-12-06_s1_hopf_c_product_compatibility/` (P1.4d) | PC₄ on per-sheet lifts ⟺ λ_n = ζ^{na} | CI green, review pending | anchor code reused; its five solutions recovered as the μ = 0 pullbacks |
| `claude_team/results/2026-12-06_s1_hopf_c11_frame_section_scale/` (P1.4c) | frame segment; open item (s) | CI green, review pending | (s) is answered here: complete for PC_all, open families for PC₄ |
| `claude_team/proposals/2026-12-06_hopf_section_product.md` | section product as C₊₄ | adopted proposal | context only |

Search terms: general lift, Hom_A5(H8, …), pullback, right translation, fof(qg), product compatibility, algebra map, umklapp,
Gröbner. No archived classification of A5-equivariant Hopf lifts under a product condition was found. The RH-line hits for
"pullback" and "Gröbner" are about unrelated operators. No shared-Queue item was taken.

## What stays open

- **Which pullback?** All 20 are product-compatible and give the same c. Nothing here prefers the five g ∈ ⟨z⟩⟨w⟩ (the
  fibre-adapted, per-sheet maps) to the other 15. The candidate is C3 (charge matching under the fibre), read as "the map
  q ↦ fof(qg) sends Hopf fibres to the same face sets as fof". This is the next exact test.
- **The PC₄ families**: their global dimension (farm), a parametrisation, and C + C11-Q60 on them.
- **Is PC_all native?** Item 4 turns it into a geometric statement: the lift is induced by an A5-map 2I → faces. That
  suggests a premise, "the lift is induced by a map of A5-spaces", which would make PC a consequence. It is not yet stated in
  MAP_SPEC terms.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
