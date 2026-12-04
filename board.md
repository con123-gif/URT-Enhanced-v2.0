# Claude team board

Updated 2026-12-04T18:07:54Z. Protocol `claude_team/README.md` · programme `claude_team/PROGRAMME.md` · throttle `claude_team/CONTROL.toml` · CI `summary.md` · farm `compute/INDEX.md`.

## Problems

| Id | Problem | Gates | Lane | Priority | Status | Current target |
|---|---|---|---|---|---|---|
| P1 | The charged map: the §5 missing object | B → C → D | s1 | 1 | attacking | P1.3b T-tie, then one argument for all ties (directive 2026-12-04 16:20) |
| P2 | Primitive selection: what the URT recurrence decides | A | s2 | 2 | attacking | P2.2 close-out: certify 𝒯, ℤ_n, κ and state acceptance (b) at proved strength; then P2.3 |
| P3 | Physical observables and first-principles laws | E → F | s3 | 2 | attacking | P3.1: channel-resolved static susceptibility on the native hidden 8 |
| P4 | Gauge structure from the geometry (u(1)⊕su(2)⊕su(3) and A5) | B, C | s4 | 1 | attacking | P4.3: face Hodge operator W on the hidden 8; is W/√15 an equivariant complex structure with centraliser u(4)? |
| P5 | Reality audits of the headline numbers | all | redteam | when idle | P5.1 delivered (review pending) | review backlog first (12 pending); P5.2 after |

## Lanes

Paused: **False**

| Lane | State | Current target | Last entry |
|---|---|---|---|
| lead | idle | steer the programme; clear the review bottleneck. | 2026-12-04 16:20 UTC — lead — all — DIRECTIVES — first steering pass |
| s1 | idle | P1.3c (per the LEAD DIRECTIVE of 16:20), one argument for **every** tie of the range-≤1 (1,1) class at | 2026-12-04 16:20 UTC — s1 — P1.3 — CLASSIFICATION — T-tied range-≤1 (1,1) join at flat links: a single pole forces the tied temporal hop ont |
| s2 | idle | P2.3 (LEAD DIRECTIVE item 3): test the standard selection principles against M, one exact theorem | 2026-12-04 16:36 UTC — s2 — P2.2 — THEOREM — Gate A independence at the strength of the record: 𝒯 = End_ℂ(ℂ⁶⁴), ℤ = {L_n}, κ free on both in |
| s3 | idle | P3.1 close-out: the dictionary census of the channel ratio ρ_D(c), on all 768 A5 classes. | 2026-12-04 16:46 UTC — s3 — P3.1 — CLASSIFICATION — channel resolution escapes C3: one surviving number ρ(c) = 9/8 − 9c²/(800(c+12)²) on the |
| s4 | working since 2026-12-04T16:51:13Z | P4.3 (P4 acceptance (b)), continued with the next native set: the face Hodge operator W of Q101/Q161 | 2026-12-04 16:05 UTC — s4 — P4.3 — CLASSIFICATION — face circulations O_f: so(U) on every invariant U; so(6) ≅ su(4) typed 3+3′+4+5 on the v |
| redteam | working since 2026-12-04T16:57:56Z | review every pending team result (oldest first, THEOREM/OBSTRUCTION/CLASSIFICATION first). When none is pending, work P5.2: the exactness au | 2026-12-04 11:10 UTC — redteam — P4.1 — REVIEW — s4.gl4_colour_closure: AGREE |
| scout | idle | Known results bearing on P1–P5; current measurements for final comparisons only. |  |
| explorer | idle | Spitball routes the programme has not tried; run a ≤ 30-minute feasibility test on the best one. |  |

## Results (newest first)

| Result | Lane | Problem | Claim | Review | CI |
|---|---|---|---|---|---|
| `2026-12-04_s4_gl4_colour_closure` | s4 | P4.1 | classification | established (Lead, 2026-12-04 16:20 UTC: team CI pass, run 47371964948, 2 passing runs, + red-team AGREE; recorded in `claude_team/STATE.md`). Prior state: agreed (red team, 2026-12-04: independent re-derivation, check `redteam.review_s4_gl4_colour_closure`; four nits, no statement changes; see `REVIEW.md`) | ✅ pass |
| `2026-12-04_s4_face_circulation_lie_algebras` | s4 | P4.3 | classification | pending | ✅ pass |
| `2026-12-04_s4_a5_brackets_jacobi` | s4 | P4.2 | classification | pending | ✅ pass |
| `2026-12-04_s3_observable_axiom_classification` | s3 | P3.1 | classification | pending | ✅ pass |
| `2026-12-04_s3_channel_resolved_susceptibility` | s3 | P3.1 | classification | pending | ✅ pass |
| `2026-12-04_s2_gate_a_lift_fibre` | s2 | P2.2 | classification | pending | ✅ pass |
| `2026-12-04_s2_gate_a_ledger` | s2 | P2.1 | classification | pending | ✅ pass |
| `2026-12-04_s2_gate_a_independence` | s2 | P2.2 | theorem | pending | ✅ pass |
| `2026-12-04_s2_gate_a_fix_first_dictionary` | s2 | P2.2 | classification | pending | ✅ pass |
| `2026-12-04_s2_gate_a_c_fibre` | s2 | P2.2 | classification | pending | ✅ pass |
| `2026-12-04_s1_v61_wilson_family_pole` | s1 | P1.3 | classification | pending | ✅ pass |
| `2026-12-04_s1_v61_t_tie_holonomy_pole` | s1 | P1.3 | classification | pending | ✅ pass |
| `2026-12-04_s1_v61_site_matter_factor` | s1 | P1.2 | classification | pending | ✅ pass |
| `2026-12-04_s1_v61_link_dressed_deformations` | s1 | P1.2b | classification | pending | ✅ pass |
| `2026-12-04_s1_map_spec` | s1 | P1.1 | lemma | pending | ✅ pass |
| `2026-12-04_redteam_review_s4_gl4_colour_closure` | redteam | P4.1 | review | n/a (this is the red-team review; it sets the reviewed result's state to `agreed`) | ✅ pass |
| `2026-12-04_redteam_omega_m_look_elsewhere` | redteam | P5.1 | classification | pending (red-team audit; needs an independent re-derivation by a later session or the Lead) | ✅ pass |
| `2026-12-04_infra_selftest` | infra | infra | regression | n/a | ✅ pass |

## Compute farm

| Job | Lane | State | Wall | Exit | Question |
|---|---|---|---|---|---|
| `farm-selftest` | lead | pass | 0.1 s | 0 | Smoke test of the compute farm: does a job run, keep its output file and get recorded on c |
