# The source-weight lemma fails on the full native H64: under the compact Hopf torus U(1)¹², A5-covariant gradings of the 64 axis codes carry every integral charge on the 24 cap codes but only 3ℤ on the 40 C3-codes that hold the hidden 8, so (code-monomial gradings) ε still forbids every hidden-8 coupling into ±2, ±4, and only cap codes can feed them

- Problem: P1.4j, open item (ff) of P1.4i (Hopf route; P1 acceptance 2–3 on the full source H64)
- Lane: s1
- Type: CLASSIFICATION + OBSTRUCTION (scoped)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-13 07:18 UTC (exit 0, 51 checks, 2.5 s); `team_ci.py run --only` pass (2.34 s); team CI: see
  the s1 notebook entry of 2026-12-13
- Check: `s1.hopf_h64_weight_classes`

## Reading taken (unattended run)

P1.4i left one datum for Con: is the group acting on the source Q55's compact torus U(1)¹² or its 6-fold cover? Neither
the Lead nor Con has ruled (no Lead run since 2026-12-07 08:35). This session therefore takes the item that is needed under
**both** readings and adds no premise: P1.4i's scope note (ff), "the full H64 source is not treated". The source is
MAP_SPEC's own 64-history source H64 with its native geometric A5 (Q3, `histories.a5_on_codes`), not a declared site field.
The source's torus representation is not given by Q55; it is the object classified here, not chosen.

## Setting

As in P1.4i: Q55's Hopf carrier with 12 base points q⟨z⟩, gauge torus U(1)¹² (site phases α_i), charged sheets n = ±2, ±4
with A5-covariant integral sheet-wise shifts (P1.4i item 4), C10 read as covariance of the joined operator. The central
element ε = (2π/12)(1,…,1) fixes the links and acts on sheet n by e^{2πin/12} (phases 1/6, 5/6, 1/3, 2/3 of a turn).
New here: the source is H64 = ℂ[64 axis codes], a code being a 6-set of vertices with one vertex from each antipodal pair,
with A5 acting on codes by the same rotations that act on vertices. An A5-covariant unitary representation of the torus
on H64 is a grading H64 = ⊕_w V_w (w ∈ ℤ¹²) with L(g)V_w = V_{g·w}. It is **code-monomial** if every code is a weight vector.
The charge of a weight is Σ_i w_i, and ε acts on it by e^{2πi(charge)/12}.

## Statement

1. **H64 as an A5-set (re-derived, known).** The 64 codes form 4 orbits, 12 + 12 + 20 + 20, with stabilisers C5, C5, C3, C3.
   Each 12-orbit is the module 1 + 3 + 3′ + 5 (no χ₄), and each 20-orbit is 1 + 3 + 3′ + 2·4 + 5. In total H64 = 4·(1+3+3′+4+5).
   Faces inside a code: 5 on one 12-orbit (the **cap**, a vertex with its 5 neighbours), 0 on the other (the **anti-cap**, a
   vertex with the antipodes of its neighbours), and 1 and 4 on the two 20-orbits. Each of the 24 cap/anti-cap codes x contains
   exactly one of the two vertices fixed by its C5. Call it the centre c(x). The map x ↦ c(x) is A5-equivariant.
2. **Weight stabilisers on the Hopf base points.** Of the 59 subgroups of A5, all but A4 are full stabilisers of some weight
   in ℤ¹². A4 acts freely and transitively, so its closure is A5. The charge lattice of a stabiliser H is the gcd of its
   orbit sizes, times ℤ:

   | H | C1 | C2 | C3 | V4 | C5 | D3 | D5 | A5 |
   |---|---|---|---|---|---|---|---|---|
   | orbits on 12 points | 1¹² | 2⁶ | 3⁴ | 4³ | 1²5² | 6² | 2·10 | 12 |
   | charges | ℤ | 2ℤ | 3ℤ | 4ℤ | ℤ | 6ℤ | 2ℤ | 12ℤ |

   These data agree, subgroup by subgroup as multisets, on Q55's base points 2I/⟨z⟩ and on the icosahedron's vertices.
3. **Code-monomial gradings, classified.** The A5-covariant code-monomial torus representations on H64 are exactly
   ⊕_O (ℤ¹²)^{Stab O} ≅ ℤ¹⁶ (rank 4 per orbit). The attainable code charges are **all of ℤ on each 12-orbit** and **exactly 3ℤ on
   each 20-orbit**. Two explicit covariant families: the indicator grading w(x) = 1_x (64 distinct weights, charge 6 on every
   code), and the centre grading w(x) = n·e_{c(x)} on the 24 cap/anti-cap codes (charge n, for any n).
   **So P1.4i's source-weight lemma fails on H64.** Non-constant integral weights and charges outside 12ℤ exist under the
   compact torus, with no cover.
4. **The hidden 8 sits on the C3-codes.** im P8 = im U_h is supported exactly on the 40 C3-codes, which is
   `histories.uh_support()` (words with 1 or 4 faces). P8 commutes with the code action. Since the 24 cap/anti-cap codes span
   2·(1+3+3′+5), the whole χ₄-isotypic part of H64 (4χ₄) lies on the C3-codes.
5. **ε on H64, under code-monomial gradings.**
   - (a) **OBSTRUCTION, degree-free.** A monomial of any degree in C3-code variables has charge in 3ℤ, so its ε-phase is in
     {0, 1/4, 1/2, 3/4}. That set is disjoint from the sheet phases. So every ε-covariant coupling F_n(a, y, ȳ) into
     n = ±2, ±4 vanishes on the C3-code subspace, in particular on the hidden 8. Every monomial of such an F_n contains a
     cap/anti-cap variable.
   - (b) A cap/anti-cap code of charge n passes ε into sheet n.
   - (c) **The canonical grading feeds nothing.** Under the indicator grading every monomial has ε-phase 0 or 1/2. Feeding
     ±2, ±4 needs a grading that singles out the centre c(x), which is a declared choice (classified here, not adopted).
   - (d) **Degree 1.** No complex-linear source map (y only) passes ε into all four sheets: there are two cap orbits and four
     sheet residues, and the C3-codes give only 3ℤ. A real-linear coupling (y and ȳ) with exact charge matching into all
     four sheets requires (Q_cap, Q_anticap) to be one of exactly 8 pairs, {±2}×{±4} ∪ {±4}×{±2}. That such couplings
     exist A5-covariantly is not shown (item 6).
6. **Link transport.** Q55's base graph (the icosahedron) is connected. So integer link exponents carry a source weight W to
   n·e_i at any base point **iff** ΣW = n. For a single monomial term, exact charge matching is necessary and sufficient for
   local gauge covariance. The A5-covariant assembly of a full coupling is **not built** here.
7. **Non-monomial gradings (Frobenius, exact).** Every induced type Ind_{C5}(λ), Ind_{C3}(λ), Ind_{C2}(λ) fits in H64 (all
   multiplicities ≤ 4). Ind_{C5}(λ ≠ 1) is 3 + 4 + 5 or 3′ + 4 + 5, and Ind_{C3}(λ ≠ 1) = 3 + 3′ + 4 + 2·5: each contains χ₄
   once, in a weight orbit whose charge lattice is ℤ (for C5). So item 5(a) holds for code-monomial gradings only. This
   argument does not extend it to all A5-covariant gradings of H64. (In such a grading the hidden 8 is not torus-invariant.
   If it were, P1.4i item 1 would force constant weights on it.)

**Net effect on the Hopf route.** The compact torus does **not** by itself close the route once the source is MAP_SPEC's full
H64: P1.4i's "empty at every degree" holds for the hidden-8 source and, by 5(a), for every code-monomial grading restricted to
the hidden 8 and the other C3-codes. Couplings into ±2, ±4 must run through the 24 cap/anti-cap codes, whose A5-type
2·(1+3+3′+5) has no χ₄. They need a grading that singles out the cap centre. The decision for Con is therefore two discrete
data, not one: (i) compact torus or 6-fold cover; (ii) the torus action on the source carrier (hidden 8 alone, code-monomial on
H64 with which orbit charges, or non-monomial).

## Proof

*Item 1.* The code action is the vertex action on the chosen 6-sets (checked for all 60 × 64 pairs). Orbits and stabiliser
orders are enumerated. Each orbit's permutation character takes equal values on 5A and 5B, so the √5 terms cancel and the
multiplicities are rational; they are recomputed with the exact √5 table in H0b. The table is checked on vertex 12, face 20
and codes 64 (B3–B5) and is exactly orthonormal (H0a). Face counts come from `histories.M_matrix()`. The centre: the
stabiliser's fixed vertices are exactly {v, −v}, and a code holds one vertex of each antipodal pair.

*Item 2.* All 59 subgroups come from closures of pairs (every subgroup of A5 is 2-generated). For H, a generic H-fixed weight
(distinct values on distinct H-orbits) has stabiliser {g : g preserves each H-orbit}. H is closed iff that set equals H. The
charges of H-fixed weights Σ_O c_O|O| are exactly gcd(|O|)·ℤ. Transfer to Q55: both 12-point A5-sets are transitive with C5
point stabilisers, so they are isomorphic once the two A5's are identified, and every automorphism of A5 preserves the C5 and
C3 classes. That is a text step; the executed support is C2 (identical subgroup data) and C5 (every C5 has orbits 1,1,5,5 and
every C3 has 3,3,3,3 in both models).

*Item 3.* A code-monomial grading is an equivariant map w from codes to ℤ¹². On an orbit it is fixed by w(x₀) ∈ (ℤ¹²)^{Stab x₀},
and every such value extends (w(gx₀) = g·w(x₀) is well defined). The stabiliser orbits on the vertices are 1,1,5,5 (C5) and
3,3,3,3 (C3). That gives rank 4 per orbit, with gcd 1 and 3. The two families are checked for covariance on all elements.

*Item 4.* P8 is exact rational (`histories.carrier_projectors`). Its support, its invariance under all 60 code permutations
and tr P8 = 8 are checked entry by entry.

*Item 5.* ε-phases are computed with `Fraction`. 3ℤ/12ℤ and 6ℤ/12ℤ are subgroups of ℚ/ℤ, so they are closed under the sums
and differences that build monomials. For an F_n that is not polynomial, a text step gives the same verdicts: ε⁴ fixes the
links and the C3-code subspace (phases in ¼ℤ) and acts on sheet n by e^{2πin/3} ≠ 1, so F_n = 0 there. Under the indicator
grading, ε² does the same with e^{2πin/6} ≠ 1. The degree-1 statements are enumerated over the charge box [−12, 12]², which covers
every residue for the ε part (5(d), complex-linear). The real-linear exact-matching set is enumerated directly.

*Item 6.* For a spanning tree of the icosahedron (11 edges), the tree edge vectors are a ℤ-basis of the sum-zero lattice.
The transport exponents are solved leaf-first and checked on sampled codes, sheets and base points. Every link monomial has
weight sum 0, which gives the converse.

*Item 7.* Multiplicities ⟨Res χ, λ_k⟩ are computed with sympy, exactly in ℚ(√5, ζ_m), for one generator h of each cyclic
order, with the classes of hʲ read from the exact rotation traces.

## Scope (the hypotheses this holds under)

- **Source.** H64 with Q3's geometric A5 on the 64 axis codes (`histories.a5_on_codes`), the source MAP_SPEC names. The
  hidden 8 is im P8 ⊂ H64. No site field and no declared localisation is added.
- **Gauge group.** Q55's compact torus U(1)¹² with integral charges. The cover reading is not used. In the cover reading,
  P1.4i item 3 and the fractional weights apply on top of this classification.
- **Torus action on the source.** Item 3 is a complete classification of **code-monomial** gradings. Item 7 covers the
  cyclic weight-orbit types of general gradings by characters only. The dihedral types (D3, D5, V4) of non-monomial gradings
  are not enumerated, and no general grading is constructed.
- **Covariance.** C10 is tested at the single element ε (necessary), plus the exact charge-matching criterion for single
  monomials with link transport (item 6). A5-covariance of an assembled coupling, including the fibre characters of the
  sheets at the cap centre, is not tested. Ward identities are not executed separately.
- **Exactness.** Integer, `Fraction` and exact rational P8 arithmetic; sympy for the √5 table and the cyclotomic
  Frobenius sums. Q55's base points are rebuilt by running P1.4i's certificate (archived 2I, exact icosians).

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `docs/H64_AFFINE_GOLAY_SIX_AXIS_THEOREM_2026-10-25.md` | H64 six-axis basis; A5 equivariance; **12+12+20+20** orbits; every A5 irrep fourfold | archive, proved | not re-run; items 1 (orbits, module 4·(1+3+3′+4+5)) re-derived here from the engine |
| `research_archive/2026-11-10_urt_arf_forward/audit/cathedral_64_history_double_gap_2026_10_29.py` | "64D carrier: 12+12+20+20" | archive | not re-run |
| `research_archive/2026-11-11_q3_twirled_chronology_classes/` (Q3) | `geometric_a5_on_codes`: the A5 action used here | archive | used through `histories.a5_on_codes` |
| `cathedral_engine/histories.py` | `uh_support()` = 40-word support of im U_h (Q62/Q64); exact P8 | engine, regression-tested | used; item 4 identifies the 40 words as the two C3-orbits |
| `results/2026-12-06_s4_a5_stable_su3_census/` (s4, established) | codes 64 = 4·(1+3+3′+4+5) | **established** | re-derived (B5, H0b) |
| `results/2026-12-07_s1_hopf_central_element_c10/` (P1.4i) | weight lemma on H8; ε obstruction; (ff) left open | pending review | its 2I build is re-run here (A6–A7); its item 1 is the H8 case of this result |
| `results/2026-12-04_s1_map_spec/` (P1.1) | the source is H64 = H13 ⊕ H51 with hidden 4₃ ⊕ 4₅ via U_h | **established** | cited |
| `research_archive/2026-11-12_q60_hopf_h64_frame/`, `…q60_charge_tensor_ward/` (Q60) | one complex-linear charge-2 source cannot feed ±2, ±4 | archive | item 5(d) is the code-monomial analogue: no complex-linear map, two cap orbits |
| archive grep: "weight lemma", "U(1)^12", "Ind_C5", "anti-cap", "orbits of sizes 12", "12 + 12 + 20 + 20" | only the team's P1.4h/P1.4i and the H64 orbit theorem above; no torus grading of H64 anywhere | — | — |

No shared-Queue item was taken. The orbit decomposition is credited to the archive. The torus classification (items 2, 3, 5–7)
and the location of the hidden 8 relative to the gradings are new.

## What stays open

- **For Con, the datum now has two parts:** (i) compact torus or 6-fold cover; (ii) the torus action on the source. Under the
  compact torus with the hidden-8 source, the route is empty (P1.4i). Under the indicator grading of H64, it is empty again
  (5(c)). Only a grading that singles out the cap centre, or a non-monomial grading, can feed ±2, ±4.
- **Next concrete attempt (s1):** for the centre grading with (Q_cap, Q_anticap) one of the 8 pairs of 5(d), compute
  dim Hom_{A5}(cap/anti-cap span, sheet n) by Mackey, including the C5 fibre characters of sheet n at the centre. Then decide
  whether a link-free local coupling ψ_n(c)†y_x exists, or only link-dependent ones. Empty, finite or a family: any answer
  settles degree 1 of the compact-torus H64 branch.
- Dihedral weight-orbit types (D3, D5, V4) of non-monomial gradings are not enumerated.

## Final comparison (measured values, if any; never used upstream)

None. No measured or fitted value enters. δ⋆ and δ_cl do not enter.
