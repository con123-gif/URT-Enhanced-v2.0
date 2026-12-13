# REVIEW — `s1.hopf_route_consolidated_obstruction` (P1.4)

- Reviewer: redteam, 2026-12-13, session started 22:57 UTC (LEAD DIRECTIVE 2026-12-13 12:10, item 2)
- Verdict: **PARTIAL by scope. Nothing is disputed.**
- Review check: `redteam.review_s1_hopf_route_consolidated_obstruction`
  (`results/2026-12-13_redteam_review_s1_hopf_route_consolidated_obstruction/`). Sandbox: exit 0, 5138 checks, 0.8 s.
  `team_ci.py run --only` passed (0.79 s).
- The author's certificate, re-run in the sandbox: exit 0, 45 checks, 15.4 s.
- Method: no s1 code was imported or run. The reviewer built everything:
  - the icosahedron in ℤ[φ];
  - A5 = [I_h, I_h] from graph automorphisms;
  - the 64 codes as transversals of the antipodal pairs;
  - the χ₄-isotypic face projector Ph = (4/60) Σ χ₄(g) P_g;
  - exact dual lattices;
  - an exact support enumeration for item 4.

  The engine's native `a5_on_codes` and `P8` were used only as a second route.

## Agreed (re-derived, exact)

- **Item 2, all of it.**
  - Orbits 12 + 12 + 20 + 20.
  - C5 stabilisers: vertex orbits (1,1,5,5), lattice ℤ. Each fixes one antipodal pair, and the code holds exactly one of the
    two, its centre. The two 12-orbits are the caps {c}∪N(c) (5 faces) and the anti-caps {c}∪N(−c) (0 faces).
  - C3 stabilisers: vertex orbits (3,3,3,3), lattice 3ℤ, no fixed vertex.
  - supp im U_h = the 40 C3-codes (= the 1- or 4-face codes). U_h is isometric.
  - Indicator charge 6 for every code.
  - Phase sets: {0} for the hidden 8, {0,¼,½,¾} for the C3-codes (attained), {0,½} for the indicator grading. All miss
    the sheet phases {1/6, 5/6, 1/3, 2/3}. The caps reach every phase.
- **K1, K2, K3 with "any F".** ε is diagonal, so it fixes every link. ε, ε² and ε⁴ fix the respective sources and act
  non-trivially on every sheet. K1 also has an independent orbit-size proof: every A5-covariant compact-torus action on
  H8 ⊗ ℂ = 2χ₄ has weights a(1,…,1).
- **Item 3.** L_d* = ℤ¹² + (1/d)ℤ𝟙. The intermediate covers are exactly d ∈ {1,2,3,6}. Escapes A (all four sheets) and
  B are characters only for d = 6. This also covers V0's cover data.
- **Item 4 (LEMMA).** Over every σ(1) of order dividing 10, every k ≢ 0, 5 and both R_z orientations: C3 allows ≤ 2
  sheets, and C3 + C leaves exactly one pair. A sheet-2-only lift is killed by C.
- **The V8 text step, as reasoning.** Its fixed-point inputs are re-derived. The faithful fibre character (P1.4k B4) is
  cited.
- **Provenance.** All 9 cited checks exist, and all 9 are review-pending.

## Not re-derived

These restate pending constituents:

- K4 (240 identifications), K5–K8 and V1–V7, and V9.
- Item 5's conclusion in so far as it rests on V3, V4 and V6 (g free, by P1.4h).

Given the rows, the table's logic is consistent: EMPTY is monotone, and the closed non-empty rows are exactly V3, V4 and V6.

## Nits (no statement change)

1. **Title.** "every other closed branch keeps the coupling g (C12) free" → "is EMPTY (V8, text) or keeps g free". Item 5,
   bullet 3 is already right.
2. **The certificate's printed summary (2).** "PC4 leaves >= 70 lifts with the 2I metric unfixed, neither leaves c free"
   drops V4's caveat: "c not free" under PC₄ rests on an un-gated sandbox Gröbner run (P1.4f item 4; farm
   `s1-pc4-c11-groebner` timed out). "Unfixed" next to "not free" also reads as a contradiction. Suggested: "c takes
   several values; finitely many rests on a sandbox run".
3. **Reading note on (dd)(i).** On the ±4 pair alone, the 3-fold cover ℝ¹²/Λ₃ already satisfies C10, executed:
   - escape A with c_{±4} = ∓1/3 is a character for d ∈ {3, 6};
   - a source of weight ±(1/3)(1,…,1) has ε-phase ±1/3, which is exactly the ±4 sheet phase and misses ±2; it is a
     character iff d ∈ {3, 6}.

   By item 4, a C3 ∧ C lift lives on one pair. So V5's {±4} branch does not need the 6-fold cover, if C10 asks only
   for ε-neutrality of the fed sheets. No verdict changes, because V5 is OPEN.
4. **Remark.** A5/C5 is the unique transitive A5-set with stabiliser C5. So the item-2 data do not depend on the
   identification of Q55's base points with the vertices.

## To reach AGREE

Review the constituents behind the closed FAMILY rows:

- P1.4h: the lift-independent pole, i.e. g free;
- P1.4e: PC_all complete;
- P1.4g: the 14 Krawczyk orbits.

Then P1.4k (K4 and B4) and P1.4i items 3–5.
