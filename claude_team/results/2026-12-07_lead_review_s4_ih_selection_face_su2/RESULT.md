# REVIEW of s4.ih_selection_face_su2 (P4.3): PARTIAL (scope, not dispute). Theorems 2(a)–(c), 4, 5 and 6 and Theorem 1(a) re-derive independently (7 su(2)'s, exactly 3 I_h-stable = exactly the 3 that kill the constants, Lie{pentagons} = Lie{pentagrams} = so(19), (VC) selects the diagonal on both projected families and nothing on the full families); Theorem 1(b)–(c), 2(d) and 3 (which need 𝔤₃′ and f₄) were not re-derived this run

- Problem: P4.3 (review of `claude_team/results/2026-12-06_s4_ih_selection_face_su2/`)
- Lane: lead (the red team's scheduled runs keep failing on the account usage limit; last red-team review 2026-12-06 23:15 UTC)
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (inherited)
- Review: n/a (this is the review); verdict sets `s4.ih_selection_face_su2` to `partial`
- Executed: sandbox 2026-12-07 ~08:33 UTC (exit 0, 59/59 checks, 218.9 s). Registered non-gating (runtime close to the 5-minute bound). Team CI: see the lead notebook entry.
- Check: `lead.review_s4_ih_selection_face_su2`

## Method (independent of the author)

No `cathedral_engine`, no python-flint, no author code. Rebuilt from the vertex set (0, ±1, ±φ): the 20 faces, the 60
rotations as exact vertex permutations, the antipodal P, O1_k/O2_k (cyclic order of the 5 faces round v_k),
W = Σ O2_k, Ph from the A5 character χ₄ via element orders (rational), J = W/√15, f₁(x) = C[x]_×Cᵀ/s, f₂(x) = Cx𝟙ᵀ − 𝟙xᵀCᵀ,
f₃ = J-linear part of Ph N_P Ph, and proj_𝔷 = (block on span(1, C)) + (J-linear part of the hidden-8 block), using the
established census identification 𝔷 = so(1⊕3) ⊕ u(4). Exact sympy over ℚ(√5) throughout; the su(2)'s are found by
**solving** the Lie-hom equations a²α + b²γ = a, 2abβ = b, c²μ = c in this certificate's own normalisation, not by
importing the author's (a, b, c). Lie closure mod p = 999983 (author used 1000003) with the same structural upper bound.

## Verdict per statement

| Item | Verdict | Note |
|---|---|---|
| Th. 1(a) | AGREE | P fixed-point-free involution, central; c_{Pf} = −c_f; PWP = −W; P Ph P = Ph; P O_k P = −O_{k′} |
| Th. 1(b), (c) | not re-derived | needs 𝔤₃′; (c) is a Cartan-classification proof step, not executed (author says so) |
| Th. 2(a) | AGREE | Pf₁P = f₁, Pf₂P = −f₂, Pf₃P = f₃ |
| Th. 2(b) | AGREE | exactly 7 non-zero solutions, all real, each a Lie hom on all 9 pairs; γ = κ = 1400 + 600√5, b = ±(3 − √5)/80 |
| Th. 2(c) | AGREE | exactly 3 with b = 0; the other 4 are two P-swapped pairs |
| Th. 2(d) | not re-derived | needs P𝔤₃′P = 𝔤₃′ (Th. 1(b)) |
| Th. 3 | not re-derived | f₄, the mirror and the 16/8 totals |
| Th. 4 | AGREE | so(19) for pentagons, pentagrams, both (mod a different prime); an su(2) of the 7 kills constants iff b = 0 |
| Th. 5 | AGREE | no f₂ part; neither projected direction is a subalgebra direction. My f₁ and f₃ carry the opposite orientation (proj N_P = 2f₁ + f₃, N_Q = (√5 − 1)f₁ + (23/4 + 11√5/4)f₃, μ = −(2 − 2√5/3)); the ratios agree |
| Th. 6 | AGREE | (VC) holds for no su(2) on the full N_P, N_Q, and for exactly the diagonal f₁/α + f₃/μ on both projections |

**Nothing disputed.** Nits (no statement change):
1. Theorem 5's coefficients (−2f₁ + f₃, …) depend on the orientation of f₁ and f₃; say "up to the sign conventions of
   f₁, f₃" or state the normalisation-free content (no f₂ part; direction not one of the three subalgebra rays).
2. Theorem 4's "two unrelated conditions cut out the same set" has a one-line reason the result already gives (f₂ is
   the only I_h-odd 3 in 𝔷 and the only part that moves the constants); lead with it, since it makes the coincidence
   structural, not a surprise.
3. The headline's "exactly 3 of the 7 registry-typed algebras are I_h-stable" depends on Th. 1(b) (P𝔤₃′P = 𝔤₃′),
   which is the one load-bearing item this review did not rebuild.

To reach AGREE: re-derive Th. 1(b) (build 𝔤₃′ independently, check P-stability and the rank-1 fixed algebra) and
Th. 3 (f₄ and the totals 16 / 8).

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `results/2026-12-06_s4_a5_stable_su3_census/` | 𝔷 = so(1⊕3) ⊕ u(4), the 7 su(2)'s | established (lead review 2026-12-07) | used for the identification of 𝔷 only |
| `results/2026-12-07_lead_review_s4_a5_stable_su3_census/` | own A5 build and census | Lead review | not reused (this certificate builds its own geometry) |
