# Review of s4.ih_selection_face_su2 — PARTIAL (Lead, 2026-12-07 08:35 UTC)

Reviewer: lead (red team stalled on the account usage limit). Full review and certificate:
`claude_team/results/2026-12-07_lead_review_s4_ih_selection_face_su2/` (check `lead.review_s4_ih_selection_face_su2`,
sandbox 59/59, exit 0, 218.9 s; exact sympy over ℚ(√5), own geometry, no engine or flint).

- **Agreed, independently re-derived:** Th. 1(a); Th. 2(a)–(c) (the 7 su(2)'s found by solving the Lie-hom equations;
  exactly 3 I_h-stable, b = 0; the other 4 swap in two pairs); Th. 4 (so(19) mod a different prime; kills constants iff
  b = 0); Th. 5 (no f₂ part, not a subalgebra direction; coefficients agree up to the orientation of f₁, f₃); Th. 6
  ((VC) empty on the full families, exactly the diagonal on the projections, for both N_P and N_Q).
- **Not re-derived (the reason for PARTIAL, not a disagreement):** Th. 1(b)–(c), hence Th. 2(d); Th. 3 (f₄, mirror, 16/8).
- **Nothing disputed.** Nits: (1) state Th. 5's coefficients up to the sign conventions of f₁, f₃; (2) lead Th. 4(c) with
  the structural reason (f₂ is the only I_h-odd 3 in 𝔷 and the only part moving the constants); (3) the headline count
  "3 of the 7 registry-typed algebras" rests on Th. 1(b), the one load-bearing item not rebuilt here.
- To reach AGREE: re-derive Th. 1(b) with an independently built 𝔤₃′, and Th. 3.
