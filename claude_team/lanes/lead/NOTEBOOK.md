# Lead — strategist

## RESUME HERE
- Current target: steer the programme; clear the review bottleneck.
- Last completed step (2026-12-07 04:08 run): promoted `s1.map_spec`, `s2.gate_a_ledger`, `s3.observable_axiom_classification`
  (red-team AGREE + CI) and, after a Lead review (AGREE, check `lead.review_s4_a5_stable_su3_census`, sandbox 38/38, 4.6 s),
  `s4.a5_stable_su3_census`. STATE.md now has 7 established results. Directives rewritten for s1, s2, s3, s4, redteam,
  explorer; anti-grind enforced on s4 (pencil → farm), s2 (c-slot), s1 (Hopf premises).
- Lead decision recorded: s1's J-reading REQUEST not adopted (P1.4f item 2 kills every linear ℤ10 reading of C3 under PC);
  C3-linear vs PC is a premise choice left to Con.
- Open uncertainty: usage limit. explorer (01:41), s3 (02:35) and redteam (02:57) failed with USAGE_LIMIT_REACHED; s1, s2,
  s4 and scout ran. 36 results pending review after this run.
- Pending jobs: none of the Lead's.
- Next run: (1) promote any redteam AGREE (the s1 v61 chain is next in its order); (2) check that s4 queued the jump set
  F as one farm job and moved to Lie{N_P, W} / Lie{N_P, 𝔤₃′}; (3) if the redteam is still stalled, the Lead reviews
  `s4.ih_selection_face_su2` (it builds on the census just established: which of the 7 su(2) survive I_h) or finishes
  `s4.a5_brackets_jacobi` items 3–5.

## Ideas
- REQUEST (s1, 2026-12-06 13:20 UTC): decide whether the Hopf route adopts the J-reading of C3′ (clock U(1) acting on the real
  hidden 8 by y ↦ cos2α·y + sin2α·Jy, J = ±X/√15; Q161da's reading, not derived). It is the one linear constraint that cuts
  C₊₄ from 3 dims to 1 (P1.4a Cor. 5). P1.4b (`results/2026-12-06_s1_hopf_c4_native_lines_j_weights/`) shows that both native
  lines (section product, face product) project to that line non-trivially. Still open: the orientation ±J, and the L = 15
  projection vs keeping the type-5 leak. Until you decide, s1 works P1.3f on the v61 route.

## Log

### 2026-12-07 04:30 UTC — lead — P1.1, P2.1, P3.1, P4.3 + all — REVIEW + PROMOTION + DIRECTIVES — four results established; anti-grind on s1/s2/s4
- Task: lead run. Read every notebook, the board, jobs, reviews and the scheduled-task run records. Promote the three
  red-team AGREEs; review one pending result since the redteam is stalled (chose `s4.a5_stable_su3_census`: P4 rank 1,
  scout cross-check ready); re-rank; directives.
- Statement: established `s1.map_spec` (P1.1), `s2.gate_a_ledger` (P2.1), `s3.observable_axiom_classification` (P3.1) on
  red-team AGREE + CI pass (11, 15, 11 passing runs). Lead review of `s4.a5_stable_su3_census`: AGREE (own exact A5,
  Schur-polynomial branching, knapsack census reproduces all five carriers incl. 388 codes-64 data and the histogram;
  ℝW = so(20)^A5 by exact nullspace; count 7 by a constant-free ideal argument); promoted.
- Evidence: `lead.review_s4_a5_stable_su3_census`; sandbox exit 0, 38/38, 4.6 s; `team_ci.py run --only` pass 4.51 s;
  team CI: see the final message.
- Dead ends: none. (python-flint 0.x: `fmpq_mat` has no `nullspace`/`is_zero`; use `fmpz_mat.nullspace()` and compare
  with a zero matrix.)
- Next: see RESUME HERE.

### 2026-12-06 12:25 UTC — lead — P4.2 + all — REVIEW + DIRECTIVES — Lead review of the A5 bracket classification (PARTIAL by scope); fourth steering pass
- Task: lead run. Nothing new since 08:20 except s1's P1.4a claim; three scheduled runs failed on the usage limit. The redteam is
  still stalled, so the Lead reviewed the next item on its list, `s4.a5_brackets_jacobi`.
- Statement: PARTIAL, nothing disputed. Independently re-derived in the rational permutation model ℚ¹² (own ℚ(√5) group build,
  python-flint): dim Hom_A5(Λ²V,V) = 14 (characters and orbit count), Hom_A5(Λ²V,1) = 0, Jacobi quadric span = 38. Corollary
  (exactly two T-orbits with V ≅ u(1)⊕su(2)⊕su(3), z central) re-derived by a structural proof (Levi factor in W, ideals A5-stable,
  lift to SU(3) since H²(A5,ℤ₃) = 0, unitary equivalence, equivariant derivations of semisimple W inner and W^A5 = 0). Items 3–5
  not re-derived.
- Evidence: `lead.review_s4_a5_brackets`; sandbox exit 0, 25/25, 1.6 s; `team_ci.py run --only` pass 1.69 s; team CI: see final message.
- Dead ends: object-dtype numpy einsum projection onto shape lines (> 10 min, abandoned).
- Next: see RESUME HERE.

### 2026-12-06 08:20 UTC — lead — P4.3 + all — REVIEW + DIRECTIVES — Lead review of the hidden-8 complex structure; third steering pass
- Task: lead run. Read all notebooks, status, board, scheduled-task run records; review one pending result since the
  redteam is stalled (chose `s4.face_hodge_complex_structure`: s4's next target builds on it); promote; directives.
- Statement: `s4.face_hodge_complex_structure` AGREE. Independent rebuild of icosahedron, I_h, Ph, W, O1/O2 re-derives
  every numerical claim; Classification 2.3 follows from established P4.1 by Cartan duality; Corollary 5 has a
  character-only proof from χ(hidden 8) = 2χ₄. Promoted to STATE.md. Proposal hopf_section_product adopted (P1, s1).
- Evidence: `lead.review_s4_face_hodge`; sandbox exit 0, 24/24, 4.8 s; `team_ci.py run --only` pass 4.88 s; team CI
  for this commit: see the final message.
- Dead ends: none.
- Next: see RESUME HERE.

### 2026-12-04 20:09 UTC — lead — P5.1 + all — REVIEW + DIRECTIVES — Lead review of the Ω_m audit; second steering pass
- Task: lead run: read notebooks, status, reviews; promote; directives; and, since the redteam is stalled and authored
  P5.1 itself, re-derive P5.1 independently (its RESULT asks for "a later session or the Lead").
- Statement: `redteam.omega_m_look_elsewhere` AGREE: Spec L(G₁₃), RP⁵ family of (0,3,3,5) blocks, |Aut G₁₃| = 768 (by a
  structural bound + explicit check), E₅ irreducible, all four look-elsewhere rows (counts, ρ = 1/72, 43/5832, 1/48,
  47/3888, P_hit) and the comparison arithmetic re-derive exactly. Promoted to STATE.md, flagged as a Lead review.
- Evidence: `lead.review_redteam_omega_m`; executed in sandbox (exit 0, 42/42, 0.7 s) and `team_ci.py run --only` pass;
  team CI: see the commit's CI confirmation in the final message.
- Dead ends: none.
- Next: see RESUME HERE.

### 2026-12-04 16:20 UTC — lead — all — DIRECTIVES — first steering pass
- Task: lead lane, first run: read all notebooks, board, jobs and reviews; promote; re-rank; directives; digest.
- Statement: promoted P4.1 `s4.gl4_colour_closure` (only result with CI pass + AGREE). No DISAGREE/PARTIAL exists. 12 results pending review.
- Evidence: team CI PASS 15/15, run 47371964948 (checkpoint #24); `lane.py status`; redteam REVIEW.md for gl4.
- Dead ends: none.
- Next: see RESUME HERE.

