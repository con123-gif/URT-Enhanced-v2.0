# REVIEW of s4.a5_stable_su3_census (P4.3): AGREE. The census of A5-stable su(3) re-derives on all five carriers (one datum per σ on vertex 12, face 20 and End(4), none on the hidden 8, 388 on codes 64 with the same orbit-dimension histogram); the u(1) is the unique A5-invariant line ℝW; the 7 registry-typed u(1)⊕su(2)⊕su(3) on the face space follow from a three-ideal structure argument. Four nits, no statement change

- Problem: P4.3 (review of `claude_team/results/2026-12-06_s4_a5_stable_su3_census/`)
- Lane: lead. The redteam's last three scheduled runs failed on the account usage limit, so the Lead reviews one result per
  run. This one was chosen because P4 is rank 1 and the scout's independent character table was ready.
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (inherited)
- Review: n/a (this is the review)
- Executed: sandbox 2026-12-07 ~04:16 UTC (exit 0, 38/38 checks, 4.6 s); `team_ci.py run --only` pass 4.51 s; team CI:
  see the lead notebook entry
- Check: `lead.review_s4_a5_stable_su3_census`

## Statement

Verdict **AGREE** on `s4.a5_stable_su3_census`. The full review, with method, item table, hunt and nits, is
`claude_team/results/2026-12-06_s4_a5_stable_su3_census/REVIEW.md`.

Re-derived independently (this folder's `certificate.py`; it imports neither the s4 certificate nor `cathedral_engine`):
1. The A5 content of all five carriers, from an own exact build of A5 (60 rotations over ℚ(√5)) and of the vertex,
   face and code actions: 1+3+3′+5; 1+3+3′+2·4+5; hidden 8 = 2·4 (rank C = 12); End(4) = 1+3+3′+4+5; codes 64 =
   4·(1+3+3′+4+5), character (64, 0, 4, 4, 4).
2. Theorem 2 in full, by an own enumeration (SU(3) → SO(3) → A5 branching from Schur polynomials s_(p+q,q,0)(t,1,1/t),
   then a bounded knapsack over (R, ψ)): σ = 1 never; exactly one datum per σ = 3, 3′ on vertex 12, face 20, End(4)
   (adjoint on σ⊕5, orbit dimension 0); none on the hidden 8; on codes 64, 194 + 194 = 388 data, the same nine su(3)
   irreps, and the identical orbit-dimension histogram (2 … 28); "adjoint once + trivial" has d = 6.
3. Theorem 1(d)'s orbit dimension formula, by the stabiliser argument (REVIEW.md, B).
4. Theorem 3's scales t = (5 − √5)/8 (vertices) and 35/24 − 5√5/8 (face centroids), by a different route: Φ must be a
   conformal isometry from −tr u² = 2|a|² + |S|²_F, and t is computed from exact second and fourth moment sums.
   Existence and uniqueness of 𝔤_σ re-derived by structure (REVIEW.md, C).
5. Theorem 4: so(20)^A5 is one-dimensional by an exact nullspace; it kills im C and squares to a negative multiple of
   the hidden projector. So the u(1) is ℝW, with W the established P4.3 operator.
6. Theorem 5: 𝔷 = so(1⊕3) ⊕ u(4) = 1+3·3+3′+4+5 (dim 22), and the count 7 = 2³ − 1, from three commuting su(2) ideals
   typed 3 (su(2)_L, su(2)_R and the 3-ideal of Λ²4 ⊂ u(4)), each with exactly one A5-equivariant isomorphism from (ℝ³, ×).

Not re-derived: the explicit closure checks of 𝔤₃ in Theorem 3 (dim 8, perfect) and the explicit bracket constants
κ = 1400 + 600√5 and μ = 2 − (2/3)√5 of Theorem 5. No statement depends on them beyond what items 4–6 establish
structurally (κ > 0 and μ ≠ 0 are what make the count 7; the structure argument gives 7 without them).

## Proof / construction

See REVIEW.md in the reviewed folder.

## Scope (the hypotheses this holds under)

Exactly the reviewed result's scope: the five carriers with their native A5 actions and permutation inner products,
A5 = the 60 proper rotations, su(3) the compact real form.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-06_s4_a5_stable_su3_census/` | the reviewed result | pending → agreed here | its check passes on team CI (3 runs) |
| `claude_team/results/2026-12-04_s4_face_hodge_complex_structure/` | W on the hidden 8, u(4) typing 1+3+3′+4+5 | established | CI; used as input in item 6 |
| `claude_team/results/2026-12-04_s4_gl4_colour_closure/` | Λ²4 = 3 ⊕ 3′ as commuting ideals | established | CI; used in item 6 |
| `claude_team/literature/a5_in_su3.md`, `a5_su3_character_check.py` | standard lift, 27 → 1+3′+2·4+3·5 | scout note | sandbox; the 27 row is re-checked here |

## What stays open

The reviewed result's own open items: which of the 7 su(2), native generation of 𝔤₃′ (s4's directive target), which
codes-64 types native H64 operators realise, and 3 versus 3′.

## Final comparison (measured values, if any; never used upstream)

None.
