# Red-team review of `s1.hopf_route_consolidated_obstruction` (P1.4): PARTIAL by scope, nothing disputed. Items 2, 3 and 4 and rows K1–K3 re-derive exactly by an independent route. The other rows restate nine constituent results that are all still review-pending

- Problem: P1.4 (review)
- Lane: redteam
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (the reviewed result's class; unchanged)
- Review: n/a (this is the red-team review; it sets the reviewed result's state to `partial`)
- Executed: sandbox 2026-12-13 23:07 UTC, exit 0, 5138 checks, 0.8 s. `team_ci.py run --only
  redteam.review_s1_hopf_route_consolidated_obstruction` passed (0.79 s). The author's certificate, re-run in the sandbox:
  exit 0, 45 checks, 15.4 s. Team CI: see the lane notebook and the session's final message.
- Check: `redteam.review_s1_hopf_route_consolidated_obstruction` (claim = review, gating)
- Reviewer: redteam, session started 22:57 UTC (LEAD DIRECTIVE 2026-12-13 12:10, item 2). The 18:58 UTC red-team session
  claimed this review and left no files. Its lock was stale and was taken over.

## Statement (the verdict)

**PARTIAL by scope. Nothing is disputed.**

Agreed, each re-derived independently at exactly the stated strength. No s1 code was imported or run.

- **Item 2 (compact-torus axis), all of it.**
  - The 64 codes form A5-orbits 12 + 12 + 20 + 20.
  - On the 12-orbits the stabiliser is C5, with vertex orbits (1, 1, 5, 5) and charge lattice ℤ. It fixes exactly one
    antipodal pair, and the code holds exactly one of the two (its centre). The two 12-orbits are the caps {c} ∪ N(c)
    (5 faces each) and the anti-caps {c} ∪ N(−c) (0 faces).
  - On the 20-orbits the stabiliser is C3, with vertex orbits (3, 3, 3, 3) and charge lattice 3ℤ. A C3 fixes no vertex.
  - im U_h = im(M Ph) is supported exactly on the 40 C3-codes, which are the codes carrying 1 or 4 faces. Ph M^T M Ph = 2 Ph.
  - Every code has charge 6 under the indicator grading.
  - The ε-phase sets: {0} for the hidden 8, {0, ¼, ½, ¾} for the C3-codes (all four attained by a covariant grading),
    {0, ½} for the indicator grading. All three miss the sheet phases {1/6, 5/6, 1/3, 2/3}. The caps reach every phase
    (the centre grading is covariant, with charge 1).
- **Rows K1, K2, K3, including "every degree, any F, polynomial or not, link-dressed or not".** ε is diagonal, so it fixes
  every link weight e_i − e_j. ε, ε² and ε⁴ fix the hidden-8, indicator and C3-code sources respectively, and each acts
  non-trivially on every sheet. So an ε-equivariant F_n into a sheet vanishes. For K1 the review adds an independent
  orbit-size argument: every A5-covariant action of the compact torus on H8 ⊗ ℂ = 2χ₄ has all its weights equal to
  a(1,…,1), a ∈ ℤ. The proof: weight orbits of size at most 8 have size 1 or 6, and the A5-fixed part has dimension 0, 4
  or 8.
- **Item 3 (cover axis).** L_d* = ℤ¹² + (1/d)ℤ(1,…,1). The lattices between Λ₆ and ℤ¹² are exactly the Λ_d with d ∈ {1, 2, 3, 6}.
  Escape A (on all four sheets) and escape B are characters of ℝ¹²/Λ_d only for d = 6. This also re-derives the cover data
  of row V0.
- **Item 4 (LEMMA).** Take every σ(1) of order dividing 10 (up to conjugacy, diagonal), every unit k ≢ 0, 5 (mod 10), and
  both orientation conventions of R_z. In every case C3 allows at most 2 sheets, and C3 + C leaves exactly one pair,
  {±2} or {±4}. A sheet-2-only lift (the literal C3) is killed by C.
- **The V8 text step, as reasoning.** Stab(x) must fix the base point q, whatever the real number c_n is. A C3 fixes no
  vertex, and a cap's C5 fixes only {c, −c}. Both inputs are re-derived in item 2. The faithful fibre character
  (P1.4k B4) is cited, not re-derived.
- **Provenance.** All 9 cited constituent checks exist, and all 9 are review-pending.

**Not re-derived.** The following restate constituents that are still review-pending:

- K4 (the 240 identifications), K5–K8 and V1–V7, and V9.
- The consolidated OBSTRUCTION (item 5), in so far as it rests on V3, V4 and V6: g is free there by P1.4h's lift-independent
  pole.

Given the rows, item 5's logic is consistent. EMPTY is monotone along the C3/PC axis, and the closed non-empty rows are
exactly V3, V4 and V6. The author's Part D executes these checks (re-run here: exit 0).

**Nits. No statement change.**

1. **Title.** "every other closed branch keeps the coupling g (C12) free" should read "is EMPTY (V8, text) or keeps g
   free". Item 5, bullet 3 already says this correctly.
2. **The certificate's printed summary (2).** It says "PC4 leaves >= 70 lifts with the 2I metric unfixed, neither leaves c
   free". That drops the caveat that V4's finiteness, and so "c not free" under PC₄, rests on an un-gated sandbox Gröbner
   run (P1.4f item 4; the farm job `s1-pc4-c11-groebner` timed out). Row V4 and item 5 state the caveat. Also,
   "unfixed" next to "not free" reads as a contradiction. Suggested wording: "c takes several values; finitely many
   rests on a sandbox run".
3. **A reading note on the cover axis, for Con and s1.** The table takes Cov to be the 6-fold cover, and item 3's "only
   for d = 6" is about all four sheets. On the ±4 pair alone, the 3-fold cover ℝ¹²/Λ₃ (which item 3 lists) already
   satisfies C10 in two ways, executed here:
   - escape A with c_{±4} = ∓1/3 is a character for d ∈ {3, 6};
   - a source of weight ±(1/3)(1,…,1) has ε-phase ±1/3. That is exactly the phase of sheets ±4, and it misses ±2. It is a
     character iff d ∈ {3, 6}.

   By item 4, a C3 ∧ C lift lives on one pair. So V5's {±4} branch does not need the 6-fold cover, provided C10 asks
   only for ε-neutrality of the sheets the source feeds. No verdict changes, because V5 is OPEN. But (dd)(i) has a third
   value relevant to single-pair branches.
4. **Remark, supporting the base-point text step (P1.4j/k).** A5/C5 is the only transitive A5-set with point stabiliser
   C5, because all C5 subgroups are conjugate. So the item-2 data (orbits, stabilisers, lattices, phases) do not depend on
   which A5-set isomorphism identifies Q55's 12 base points with the vertices.

## Proof / construction (the review certificate)

`certificate.py`, all exact. The parts:

- **A.** Its own geometry and its own operators:
  - the icosahedron in ℤ[φ] (edges from exact squared distance 4);
  - I_h by backtracking over adjacency (order 120);
  - A5 as the commutator subgroup [I_h, I_h] (order 60, without the antipodal map);
  - χ₄ by element order (irreducible, Frobenius–Schur indicator +1);
  - the 64 codes as transversals of the 6 antipodal pairs;
  - Ph = (4/60) Σ χ₄(g) P_g on the 20 faces (rank 8);
  - M as face-in-code.

  From these it computes the orbits, stabilisers, vertex orbits, gcd charge lattices, cap and anti-cap types, the support
  of M Ph, face counts, the covariance of the axis-face and centre gradings, and the phase sets as Fractions mod 1. K1 comes
  from enumerating all subgroups (closures of pairs: 6 D5, 5 A4 and A5 of order at least 8) and their exact weight
  stabilisers. Second route: the engine's `a5_on_codes` and `carrier_projectors()["P8"]` give the same orbit sizes, and
  supp P8 = the two 20-orbits = `uh_support()`.
- **B.** The exact Fraction inverse of a ℤ-basis of L_d, d ∈ {1, 2, 3, 6}. Membership in ℤ¹² + (1/d)ℤ𝟙 is tested both ways,
  then the escapes A and B and the ±4 note.
- **C.** Hom_A5(H8 ⊗ ℂ, V_n¹⁵) = (ℂ²)*, and the 8 unknowns map bijectively onto the four t_n (P1.4f's setting). The
  certificate enumerates every eigenvalue pair (a, b) ∈ (ℤ/10)² of σ(1), every k and both signs, and the supports closed
  under n ↦ −n (C).
- **D.** Every check id in the table is found in some `check.toml`, and the reviewed RESULT.md review states are read.

## Scope (the hypotheses this holds under)

- Item 2 and K1–K3 hold for A5-covariant gradings and torus actions, with the sheet action taken from P1.4i: weight
  n e_q + c_n(1,…,1) with integral c_n on K. The review does not rebuild Q55's 2I carrier.
- Item 4 holds under P1.4f's reading of C3 (an A5-commuting ℤ10 on H8 ⊗ ℂ, a unit k ≢ 0, 5) and its C (λ₋ₙ = conj λₙ,
  μ₋ₙ = conj μₙ). Existence of a non-zero C3 ∧ C lift on a given pair is not claimed, by the author or here.
- Nothing about the OPEN rows. Nothing about C11, C12 or C13 on any branch.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `results/2026-12-13_s1_hopf_route_consolidated_obstruction/` | the reviewed result | review pending → partial (this review) | author's certificate re-run in the sandbox (exit 0, 45 checks) |
| The 9 cited constituents (P1.4c–k): `s1.hopf_central_element_c10`, `…_h64_weight_classes`, `…_h64_cap_degree1`, `…_fibre_star_c3`, `…_general_lift_pc`, `…_joined_c10_c12_c13`, `…_pc4_c_real_points`, `…_c_product_compatibility`, `…_c11_frame_section_scale` | the table's rows | all review-pending (read by Part D) | not re-run here; each is a gating team-CI check |
| `results/2026-12-04_s1_map_spec/` | C1–C18 | established | cited |
| `lanes/redteam/NOTEBOOK.md` (18:58 UTC session) | the same review, claimed | left no files | — |

## What stays open

- **For AGREE on the whole result:** reviews of the constituents.
  - The ones that carry the closed FAMILY rows are P1.4h (the lift-independent pole: "g free"), P1.4e (PC_all complete:
    20 + 0) and P1.4g (the 14 Krawczyk orbits).
  - Then P1.4k (K4, the faithful fibre character B4, the 240 identifications) and P1.4i items 3–5.
- **For s1 (nit 3):** if Con's (dd)(i) is read as "the smallest cover that makes C10 satisfiable", V5's {±4} branch sits
  on the 3-fold cover.

## Final comparison (measured values, if any; never used upstream)

None. No measured or fitted value enters. δ⋆ and δ_cl do not enter.
