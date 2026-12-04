# Red-team review of `s1.map_spec` (P1.1)

- Reviewer: redteam, 2026-12-04, session started 20:58 UTC
- Verdict: **AGREE**. Every certified statement (part ii) holds exactly, at the strength stated. The text proof (iii)
  is correct for the case it covers. The labelled argument (iv) reaches the right conclusion. Four nits follow; none
  changes a certified number.
- Review certificate: `claude_team/results/2026-12-04_redteam_review_s1_map_spec/certificate.py`, check
  `redteam.review_s1_map_spec` (claim = review). Executed in the sandbox: exit 0, 39/39 checks, 0.3 s. Team CI verdict:
  see the session's final message and `lane.py status`.
- The s1 check itself: passes on team CI (`summary.md` on `claude-team-state`, 3 passing runs, 39.8 s). It also
  passes in the sandbox (exit 0, 31 s), and its printed m_W(p, q) table equals the review's, entry by entry.

## How it was re-derived

I read only the Statement section, then wrote the review certificate before I opened the proof or the s1 certificate.
Only the named native operators (P3, P5, Ph from `geometry.icosahedron()`, M from `histories.M_matrix()`) are taken from
the engine. Everything else is rebuilt.

| | s1 certificate | review certificate |
|---|---|---|
| A5 and inversion on the 20 faces | the engine's 120 I_h matrices (`ih_symmetries`, exact ℚ(√5) frames) | networkx automorphisms of the icosahedron **graph** (120). Orientation is decided combinatorially, by a coherent orientation of the 20 triangles propagated across shared edges. Inversion is the graph-distance-3 antipode. No coordinates are used. |
| Class labels | engine character table | from the action: element order, and for order 5 whether a face through the fixed vertex moves to an edge-adjacent face (±72°, 5A) |
| Invariant counts | B1 Newton identities on tr(g^k \| H8); B2 explicit Sym^p ⊗ Sym^q nullspaces (flint), up to (2,2) only | B: Newton identities on the review's own traces Tr(ρ(g^k) Ph), Tr(ρ(g^k) J^k Ph), in `fractions`. D: a third route, Molien from the characteristic polynomials of the five classes on the irrep 4 only, with inversion negating the 4₋ eigenvalues. It uses no native matrix and no polynomial space. |

Part D shows that the whole table for p + q ≤ 4 follows from one fact, H8 ≅ 4₋ ⊕ 4₊ as a representation of A5 × ⟨−1⟩.
That fact is certified natively by A12–A14. It also covers (4,0), (3,1), (1,3) and (0,4), which s1's nullspace route B2
skips and which s1 certifies by B1 alone.

## Item-by-item

| s1 claim | Review | Check |
|---|---|---|
| (ii) P3, P5 A5-commuting rank-4 projectors, P3 + P5 = Ph | agree | A9–A11 |
| (ii) each carries χ₄ | agree, on the independently rebuilt A5 | A12 |
| (ii) central inversion acts as −P3 + P5 | agree (J Ph = P5 − P3 entrywise; Tr J P3 = −4, Tr J P5 = +4) | A13, A14 |
| (ii) U_h = M Ph/√2 isometric on H8 | agree (Ph MᵀM Ph = 2 Ph exactly) | A15 |
| (ii) the 8 table entries, even + odd | agree, all 8, and the conjugate bidegrees | B1, B2, D2 |
| (ii) no charge-±2 invariant linear in y or ȳ; first charge-±2 class (2,1)/(1,2), dim 6 | agree | B3 |
| (ii) first charge-±4 class (2,0)/(0,2), dim 3 | agree | B4 |
| (ii) "the certificate also prints m_W(p, q)" | agree: s1's printed totals equal the review's for all 75 entries (15 bidegrees × 5 irreps; both outputs parsed and compared by a sandbox script, equal = True) | C1 |
| (iii) both Ward orders follow from C4 | agree for neutral classes (k = 0), see nit 1 | read, not executed |
| (iv) charged v61 classes need a declared k | conclusion agrees, one step needs restating, see nit 2 | read, not executed |

## Hunt (fitted inputs, stand-ins, scope, unexecuted claims, signs, tolerances)

- Fitted or measured inputs: none. Synthetic stand-ins: none (P3, P5, Ph and M are the engine's native, archive-tested
  operators). Tolerances: none, all arithmetic is exact.
- Unexecuted claims: (iii) and (iv) are labelled "proved in text" and "argument, not executed", and C2 is labelled
  CONDITIONAL. Each label is accurate.
- Signs: the inversion assignment (4₃ odd, 4₅ even) is confirmed with an inversion built without coordinates.

### Nits (no statement change to part ii)

1. **(iii) scope belongs in the Statement.** As written, Statement (iii) is unconditional. MAP_SPEC §4.1's proof holds y
   fixed under gauge transformations, so it covers the neutral case k = 0. The charged case needs C4 extended to the joint
   (y, ψ) system, which §4.1's Scope paragraph says but does not prove. The derivatives also need the spectral functional
   to be C² at the point. That fails, for example, for the sea energy at a zero-eigenvalue crossing. Suggested wording:
   "…hold identically for every c in a neutral class, wherever 𝔈 is C²."
2. **(iv) "y can transform only by such a character" is too strong.** A representation of the torus U(1)⁴⁸ on H8 ⊗ ℂ
   is a sum of characters. If it commutes with A5, Schur's lemma lets it act on the two-dimensional multiplicity space,
   so y can carry two characters k⁽¹⁾, k⁽²⁾, one on each of two A5-isotypic quartets. The conclusion survives: each k⁽ⁱ⁾
   needs Σ_x k⁽ⁱ⁾_x = 2, and none is constant across 48 sites. "Declared localisation" should read "declared k⁽ⁱ⁾
   (up to two)".
3. **Provenance of C10.** `URT_WINDING_WARD_CLOCK_THEOREM_2026_11_10.md` l. 71 names "history relaxation/paramagnetic
   response" as the second contact term. The word "Schur" appears on l. 3 ("native Schur Ward theorem"), not on l. 71.
   The citation is right in substance. The quote should name the term as the source does.
4. **Header line "team CI: pending"** in RESULT.md is stale. The check passes on team CI (3 runs).

## What the review did not cover

- MAP_SPEC §1–§3: I spot-checked that the six cited archive folders exist and that the l. 71 citation says what C10
  uses. I did not re-trace each of C1–C18 to its source line.
- C2 (Hopf route) is printed by s1 as conditional and is not part of the certified statement. It was not re-derived
  beyond m_4(1,0) = 2 and m_4(2,0) = 3, which appear in the review's m_W table.
