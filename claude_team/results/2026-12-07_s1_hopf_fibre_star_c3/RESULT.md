# Of the 20 product-compatible Hopf pullbacks, exactly the 5 per-sheet ones keep every Hopf fibre on its own vertex star; every source-charge reading of C3 confines a lift to ≤ 2 charged sheets, where PC₄ has only T = 0; and C + C11-Q60 cut the PC₄ families to finitely many points

- Problem: P1.4f (Hopf route; RESUME HERE of 2026-12-06 23:30, after P1.4e)
- Lane: s1
- Type: CLASSIFICATION (the 20 pullbacks by fibre geometry) + OBSTRUCTION (C3 against PC) + LEMMA (the C11-Q60 Gram on
  general lifts)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-07 (exit 0, 18 checks, 94.2 s, including a full re-execution of P1.4e's certificate); team CI run
  47742869985 on b661c6e: this check ✅ pass (192.46 s; timeout raised 240 → 290 s in the follow-up commit). Item 4's zero-dimensionality ran in the sandbox only (scratch script, 330 s, not in the gated check);
  farm job `s1-pc4-c11-groebner` re-executes it with a ≠ 0 and computes the possible c.
- Check: `s1.hopf_fibre_star_c3`

## Setting and the readings used

The setting of P1.4a–e: the archived 2I/600-cell carrier of Q55, H8 = 4₃ ⊕ 4₅ on the 20 faces, F′ = pullback along fof,
P_n = charge-n sheet of the fibre ⟨z⟩ (order 10), X = the rational antisymmetric A5-commutant on H8 (X² = −15P_h). General lift
T = Σ_{n=±2,±4} λ_nP_nF′P_h + μ_nP_nF′XP_h (8 unknowns; all of Hom_A5(H8, C(2I)), P1.4e item 1). T_g = R_gF′P_h is the pullback
along φ_g : q ↦ fof(qg). P1.4e proved: **PC_all ⟺ T = 0 or T = T_g** (20 cosets g⟨w⟩), and PC₄ has smooth 2-dim families.
Farm job `s1-pc4-groebner-dim` (exit 0, 1165.6 s): **dim PC₄ = 2 exactly**, with {λ₄, μ₄} a maximal independent set.

- **Hopf fibre**: q⟨z⟩. **Base point**: the coset q⟨z⟩ (12 of them). **Vertex star** of q: the face set fof(q⟨z⟩).
- **C3 on a real source** (reading used here). MAP_SPEC's C3 matches the source charge with the fibre charge. H8 is real, so a
  source charge needs an action on H8. To keep C2 it must commute with A5. So C3 is read as: there is a homomorphism
  σ : ℤ10 → Aut_A5(H8 ⊗ ℂ) and a charge unit k with **T σ(t) = R_{z^{kt}} T** for all t. This covers MAP_SPEC's literal C3 (y of
  charge 2, a linear map into sheet 2 only), the J-reading of C3′ (σ(t) = exp(2πmtJ/10)), a U(1) restricted to ℤ10, and every
  other A5-commuting ℤ10.
- **C11-Q60**: c·Gram_count(T) = d·Gram_count(faces) on H8 (metrics c on 2I, d on faces), as in P1.4c–e. **C**: λ₋ₙ = conj λₙ,
  μ₋ₙ = conj μₙ.

## Statement

**1. Fibre geometry of the 20 pullbacks (CLASSIFICATION; exact, all 20 executed).** fof maps the 12 Hopf fibres onto 12
distinct 5-face sets, the vertex stars (each face lies in exactly 3). For g ∈ 2I:

- (a) φ_g sends every Hopf fibre onto the star of **its own** base point, fof(q⟨z⟩g) = fof(q⟨z⟩) for all q, **iff g ∈ ⟨z⟩⟨w⟩**
  (30 elements, 5 cosets). These 5 are **exactly the per-sheet lifts** (μ = 0, λ_n = ζ^{na}; P1.4d's T_a).
- (b) φ_g sends every Hopf fibre onto **some** vertex star iff **g ∈ N(⟨z⟩)⟨w⟩** (60 elements, 10 cosets). N(⟨z⟩) is the binary
  dihedral group of order 20. For g ∈ N(⟨z⟩) ∖ ⟨z⟩ the induced base map q⟨z⟩ ↦ qg⟨z⟩ is a fixed-point-free involution that moves
  every star off itself: the antipodal map. The A5-equivariant self-maps of the 12 base points A5/C5 are N(C5)/C5 = ℤ2 =
  {id, antipodal}, and both occur.
- (c) The 4 free ℤ5-orbits of pullbacks (P1.4e) are exactly the 4 orbits of the left ⟨z⟩-action on faces (T_{zg} = R_zT_g):
  star(v₀) = fof(⟨z⟩) → the per-sheet 5 (base map id); star(−v₀) → 5 antipodal lifts (faces 2, 6, 8, 12, 14; real
  representative λ_{±2} = (1 − 3√5)/4); two 5-face bands that are not stars → the other 10 (representatives faces 0 and 19).

*Proof of (a), (b).* (⇐) Write g = nw^b with n ∈ N(⟨z⟩). Then q⟨z⟩g = qn⟨z⟩w^b, so fof(q⟨z⟩g) = fof(qn⟨z⟩), the star of the base
point qn⟨z⟩. That point is q⟨z⟩ when n ∈ ⟨z⟩. (⇒ for (a)) At q = 1, g⟨w⟩ ∈ fof(⟨z⟩) = {z^s⟨w⟩}, so g ∈ ⟨z⟩⟨w⟩. (⇒ for (b)) Executed
on all 20 cosets. ∎

So the property that separates the five is geometric: **the lift is the pullback along an A5-map 2I → faces that respects the Hopf
fibration with the identity base map.** "Respects the fibration" alone keeps 10, so the identity-on-the-base clause is needed.

**2. C3 against product compatibility (OBSTRUCTION; lemma proved in text, every finite step executed).**
*Lemma.* If T σ(t) = R_{z^{kt}} T as above with k ≢ 0, 5 (mod 10), then T lands in at most 2 of the 4 charged sheets.
*Proof.* ⟨χ_H8, χ_H8⟩ = 4 (executed), so End_A5(H8) = span{P3, P5, X, S} ≅ M₂(ℝ), with S = XP3 − P3X (symmetric, S² = 15P_h),
and End_A5(H8 ⊗ ℂ) = M₂(ℂ) acting on the multiplicity space. Hence σ(1) = 1₄ ⊗ s with s ∈ GL₂(ℂ) of finite order: s is
diagonalisable with at most 2 eigenvalues. T maps the λ-eigenspace of σ(1) into ker(R_{z^k} − λ). The image of every A5-lift lies in
⊕_{n=±2,±4} V_n¹⁵ (P1.4e item 1), where R_{z^k} acts by ζ^{−nk} (executed on all 8 basis lifts). These four eigenvalues are pairwise
distinct iff k ≢ 0, 5 (executed). So each eigenvalue of s reaches at most one sheet. ∎
For k ≡ 0, 5 the condition does not see the fibre charge (R_{z⁵} = R₋₁ is the identity on even sheets), so it is not a charge
matching.
*Executed.* Every one of the 20 pullbacks has (λ_n, μ_n) ≠ 0 on **all four** charged sheets. On each of the 6 two-sheet subspaces
(hence on every one-sheet subspace) a power of every coordinate lies in the PC₄ ideal (Gröbner bases over ℚ(ζ₁₀)), so **PC₄ there
has only T = 0**.
*Corollary.* **C3 (any reading above) ∧ PC₄ ⟹ T = 0, and a fortiori C3 ∧ PC_all ⟹ T = 0.** C3 does not pick the per-sheet five.
It excludes all 20, and every point of the PC₄ families. This is the product-compatibility version of Q60's addendum: no single
complex-linear charge-2 lift intertwines all Hopf charges. That addendum left open "anti-linear conjugation, nonlinear sources
or a more general coupled construction". Here the source map is still linear, but the ℤ10 on the source is arbitrary.

**3. The C11-Q60 Gram on general lifts (LEMMA; exact).** With conj λ_n written as λ₋ₙ (exact under C),
Gram_count(T)|_H8 = **a P3 + b P5 + s S**. Here a, b, s are bilinear in (λ, μ) and (λ̄, μ̄) and printed by the certificate, and
the X-component vanishes **identically**. Hence **C11-Q60 ⟺ a = b = d/c and s = 0**: two shape equations plus the value of c.
At all 20 pullbacks a = b = 6 and s = 0, which reproduces P1.4e's c = d/6.

**4. C + C11-Q60 cut the PC₄ families to finitely many points (sandbox computation, not in the gated check).** The complexified
system PC₄ (6 quadrics) + {a − b, s} in the 8 unknowns has a **zero-dimensional** reduced Gröbner basis over ℚ(ζ₁₀): 112
elements, grevlex, pure powers in every variable, **130 standard monomials**, so 130 complex solutions with multiplicity
(sandbox, 330 s). Every real solution of PC₄ ∧ C ∧ C11-Q60 is one of these, since on the C-locus the complexified a, b, s equal
the true ones. So **PC₄ ∧ C ∧ C11-Q60 is a finite set**. It contains the 20 pullbacks (c = d/6) and not T = 0 (a = 0 there).
Which other points are real, and which c they carry, is the question of farm job `s1-pc4-c11-groebner`: it saturates by a ≠ 0,
with t = c/d, and prints the norm of the characteristic polynomial of t.

**Answer to P1.4f.** (ii) C3, read as source-charge matching, does not select among the pullbacks: it kills them all, and with
PC₄ it leaves only T = 0. The five per-sheet pullbacks are selected by a different, geometric property: φ_g keeps each Hopf fibre
on its own vertex star (g ∈ ⟨z⟩⟨w⟩). (i) On the PC₄ families, C + C11-Q60 leave finitely many points (item 4). The value set of
c there is on the farm.

## Proof / construction

`certificate.py`, exact throughout:
- **Part 0** re-executes P1.4e's certificate in full (34 checks, including the Gröbner completeness of PC_all) and uses its
  namespace: anchor, ℚ(ζ₁₀) arithmetic, lifts, PC₄ polynomials, and the coordinates of the 20 pullbacks.
- **Part H** covers the stars, the normaliser, the two fibre properties on all 20 cosets, the antipodal base map, and the
  orbit correspondence.
- **Part I** covers the commutant (character inner product, independence), the R_{z^k} eigenvalues, sheet occupancy, and six
  Gröbner bases with radical membership.
- **Part J** covers the Gram blocks per sheet, the exact decomposition onto {P3, P5, X, S} (64 entries), and the values at
  the 20.

Item 4 is a scratch sandbox run of the same polynomials. Its farm version is `groebner_pc4_c11.py`.

## Scope (the hypotheses this holds under)

- The archived 2I/Q55 carrier. Linear A5-equivariant lifts H8 → C(2I) (all of them). PC as defined in P1.4d/e. C11-Q60 with
  site-diagonal left-invariant metrics, d = 1 cited from Q60's U_h.
- Item 2 covers C3 readings in which the source charge is an A5-commuting ℤ10 (or a U(1) restricted to ℤ10) on H8, intertwined
  with the fibre by a *linear* T. Antilinear matchings and nonlinear source maps are not covered.
- Item 1's property is a *candidate premise*, not a derivation: nothing recorded in MAP_SPEC yet says "the base map is the
  identity". The fibre-adapted reading is not C3.
- Item 4 is complexified and finite. Its real points other than the 20, and their c, are not computed here.

## Prior-work ledger

| Source | Scope | Status | Executed here? |
|---|---|---|---|
| `claude_team/results/2026-12-06_s1_hopf_general_lift_pc/` (P1.4e) | PC_all ⟺ 0 or the 20 pullbacks; PC₄ families | CI green, review pending | **re-executed in full** (Part 0) |
| farm `s1-pc4-groebner-dim` (`compute/` on `claude-team-state`) | dim PC₄ = 2; {λ₄, μ₄} independent | pass, exit 0 | read, cited |
| `claude_team/results/2026-12-06_s1_hopf_c_product_compatibility/` (P1.4d) | per-sheet PC₄ ⟺ λ_n = ζ^{na} | CI green, review pending | recovered as item 1(a) |
| `claude_team/results/2026-12-06_s1_hopf_c11_frame_section_scale/` (P1.4c) | C11-Q60 frame segment; C picks t = 0 | CI green, review pending | the per-sheet case of item 3 |
| `claude_team/results/2026-12-04_s1_map_spec/MAP_SPEC.md` | C3, C3′, C9 | CI green, review pending | the C3 reading is stated above |
| `research_archive/2026-11-12_q60_hopf_h64_frame/` (Q60 addendum) | one complex-linear charge-2 map cannot hit all charges | THEOREM / obstruction | cited; item 2 generalises it to every A5-commuting ℤ10 and adds PC |
| `research_archive/2026-11-12_q60_coordinate_selection/` | antipodal face parity J on P3/P5 | CLOSED INTERNALLY | context only (a different antipodal: the face involution, not the base map) |
| `research_archive/2026-11-12_q62_lift_carrier/` | "12 words that contain a vertex star of 5 faces" | CLOSED INTERNALLY | context only (another carrier) |

Search terms: vertex star, fibre star, antipodal + Hopf, normaliser, binary dihedral, charge matching. No archived result
classifies pullbacks by their fibre-to-star map or confronts C3 with a product condition. No shared-Queue item was taken.

## What stays open

- **The finite set PC₄ ∧ C ∧ C11-Q60**: its real points and their c (farm `s1-pc4-c11-groebner`). If every real point has
  c = d/6, then PC₄ + C + C11-Q60 fix the 2I metric as PC_all does.
- **Is item 1's property native?** "The lift is induced by a Hopf-compatible A5-map 2I → faces with identity base map" picks
  exactly the five. It should be tested as a reading of MAP_SPEC's R2/C6 ("source-preserving") before it is used.
- **C3 as recorded is incompatible with PC.** Either C3 must be read antilinearly or nonlinearly (outside item 2's scope), or
  PC is not the right product premise. This is a decision for the Lead and Con, not for this lane.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
