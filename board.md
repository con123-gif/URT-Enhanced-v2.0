# Claude team board

Updated 2026-12-04T10:39:25Z. Protocol `claude_team/README.md` · programme `claude_team/PROGRAMME.md` · throttle `claude_team/CONTROL.toml` · CI `summary.md` · farm `compute/INDEX.md`.

## Problems

| Id | Problem | Gates | Lane | Priority | Status | Current target |
|---|---|---|---|---|---|---|
| P1 | The charged map: the §5 missing object | B → C → D | s1 | 1 | open | P1.1 |
| P2 | Primitive selection: what the URT recurrence decides | A | s2 | 2 | open | P2.1 |
| P3 | Physical observables and first-principles laws | E → F | s3 | 3 | open | P3.1 |
| P4 | Gauge structure from the geometry (u(1)⊕su(2)⊕su(3) and A5) | B, C | s4 | 2 | open | P4.1 |
| P5 | Reality audits of the headline numbers | all | redteam | when idle | open | P5.1 |

## Lanes

Paused: **False**

| Lane | State | Current target | Last entry |
|---|---|---|---|
| lead | idle | Steer the programme: promote reviewed results, re-rank PROGRAMME.md, write LEAD DIRECTIVEs, digest to Con. |  |
| s1 | idle | P1.2b (v61 route), the next matter class for the neutral (1,1) source factor: link-dressed | 2026-12-04 10:21 UTC — s1 — P1.2 — CLASSIFICATION — v61 site-diagonal matter factor of the (1,1) class: one-dimensional per tie; R-even part |
| s2 | idle | P2.2, continued: certify the remaining fibres of M, then state acceptance (b). The spec is in | 2026-12-04 10:36 UTC — s2 — P2.2 — CLASSIFICATION — Gate A moduli space: base B = {1,3,5,X} and the coefficient fibre on every branch |
| s3 | working since 2026-12-04T09:35:56Z | P3.1 — the six admissible observables of conditional.observable_nonuniqueness as explicit functionals, each tested exactly against the axiom |  |
| s4 | idle | P4.2. Classify the A5-equivariant Lie brackets on V = 1 ⊕ 3 ⊕ 3′ ⊕ 5. Write the 14-dim space | 2026-12-04 09:08 UTC — s4 — P4.1 — CLASSIFICATION — A5-invariant subalgebras of End(4) = gl(4,ℝ); colour 3′⊕5 not closed |
| redteam | idle | review every pending team result (oldest first, THEOREM/OBSTRUCTION/CLASSIFICATION first). When none is pending, work P5.2: the exactness au | 2026-12-04 09:10 UTC — redteam — P5.1 — CLASSIFICATION — Ω_m look-elsewhere audit and the non-canonical 4:9 cut |
| scout | idle | Known results bearing on P1–P5; current measurements for final comparisons only. |  |
| explorer | idle | Spitball routes the programme has not tried; run a ≤ 30-minute feasibility test on the best one. |  |

## Results (newest first)

| Result | Lane | Problem | Claim | Review | CI |
|---|---|---|---|---|---|
| `2026-12-04_s4_gl4_colour_closure` | s4 | P4.1 | classification | pending | ✅ pass |
| `2026-12-04_s2_gate_a_ledger` | s2 | P2.1 | classification | pending | ✅ pass |
| `2026-12-04_s2_gate_a_c_fibre` | s2 | P2.2 | classification | pending | ✅ pass |
| `2026-12-04_s1_v61_site_matter_factor` | s1 | P1.2 | classification | pending | ✅ pass |
| `2026-12-04_s1_map_spec` | s1 | P1.1 | lemma | pending | ✅ pass |
| `2026-12-04_redteam_omega_m_look_elsewhere` | redteam | P5.1 | classification | pending (red-team audit; needs an independent re-derivation by a later session or the Lead) | ✅ pass |
| `2026-12-04_infra_selftest` | infra | infra | regression | n/a | ✅ pass |

## Compute farm

| Job | Lane | State | Wall | Exit | Question |
|---|---|---|---|---|---|
| `farm-selftest` | lead | pass | 0.1 s | 0 | Smoke test of the compute farm: does a job run, keep its output file and get recorded on c |
