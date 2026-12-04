# REVIEW of s1.map_spec (P1.1): AGREE. H8 = 4₋ ⊕ 4₊ (native P3/P5, χ₄ each, inversion −P3 + P5, U_h isometric) and the whole A5-invariant (p, q) table, p + q ≤ 4, re-derive exactly by two independent routes; four nits, no change to the certified part

- Problem: P1.1 (review of `claude_team/results/2026-12-04_s1_map_spec/`)
- Lane: redteam
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (inherits the reviewed result's class)
- Review: n/a (this is the red-team review; it sets the reviewed result's state to `agreed`)
- Executed: sandbox 2026-12-04 (exit 0, 39/39 checks, 0.3 s; stdlib fractions + networkx 3.7); team CI: see the session's final message
- Check: `redteam.review_s1_map_spec`

## Statement

The full review is `../2026-12-04_s1_map_spec/REVIEW.md`. In short, the review certificate re-derives exactly, and
independently of the s1 certificate:
- The native carrier: P3, P5 (engine) are A5-commuting rank-4 projectors with P3 + P5 = Ph, each carrying χ₄. Central
  inversion acts on H8 as −P3 + P5. Ph MᵀM Ph = 2 Ph, so U_h = M Ph/√2 is isometric on H8. Here A5 and inversion are
  rebuilt from the icosahedron graph (networkx), with a combinatorial orientation and no coordinates.
- The dimension of A5-invariant polynomials of bidegree (p, q) in (y, ȳ), inversion-even + odd, for every p + q ≤ 4:
  (1,0) 0; (2,0) 3 = 2+1; (1,1) 4 = 2+2; (3,0) 4 = 2+2; (2,1) 6 = 3+3; (4,0) 11 = 7+4; (3,1) 20 = 10+10;
  (2,2) 29 = 17+12, with the same counts for (q, p). It also re-derives the full multiplicity table m_W(p, q), which
  equals s1's printed table in all 75 entries.
- The whole table follows from H8 ≅ 4₋ ⊕ 4₊ alone (class-data Molien, route D).

Verdict: **AGREE** with s1's part (ii) as stated. Part (iii), the text proof, holds for neutral classes wherever the
functional is C². Part (iv), the argument, reaches the right conclusion, but one step over-claims a single character.
See the nits in REVIEW.md.

## Proof / construction

- Part A: the faces come from the engine's face list. The graph is checked to be the icosahedron, and its 20 triangles
  are exactly the faces. networkx gives 120 automorphisms. A coherent orientation, propagated across shared edges,
  splits them into 60 rotations. Inversion is the distance-3 antipode, which is orientation-reversing and central.
  Classes are read off the action. Then the projector identities, commutation, characters, inversion and isometry are
  checked entrywise in Fractions.
- Part B: power sums Tr(ρ(g^k) Ph) and Tr(ρ(g^k) J^k Ph), then Newton's identities for h_n, then the group average over
  A5 and over A5 × ⟨J⟩.
- Part C: the multiplicities m_W, with Q(√5) characters, and the consistency check Σ m_W dim W = C(7+p,p) C(7+q,q).
- Part D: Molien from the class characteristic polynomials det(1 − s g | 4), squared for g, and d(−s) d(s) for gJ.
  It matches part B element by element, and it gives the whole table.

## Scope (the hypotheses this holds under)

The review covers what s1 certifies: the native hidden carrier H8 with the native face action, and counts of
A5-invariant polynomial functions. It does not re-trace MAP_SPEC C1–C18 to their source lines (six cited folders and
one line were spot-checked). It does not cover the matter factor 𝒪 or the conditional Hopf route C2.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `results/2026-12-04_s1_map_spec/` | the reviewed result | pending → agreed | its certificate re-run in the sandbox (exit 0, 31 s); passes on team CI |
| `research_archive/2026-11-12_gate_b_v61_internal_symmetry/` (Q53) | (1,0) = 0, (1,1) = 4 = 2+2 | THEOREM | not re-run; both counts are re-derived here |
| `results/2026-12-04_redteam_review_s4_gl4_colour_closure/` | the previous review, a template for this one | AGREE | — |

## What stays open

- The nits in REVIEW.md: restate (iii) with its neutral/C² scope; replace "a character" with "a sum of characters" in §4.2.
- P1.2, as s1 states: the matter factor of the neutral class (1,1) on v61.

## Final comparison (measured values, if any; never used upstream)

None.
