# Claude team CI — ❌ FAIL

2026-12-04T16:21:55Z · [run 47374925940](https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/47374925940) · `754919c` · push · checkpoint #27

16 checks · 1 run now · 15 passing · 1 gating not passing · 0 registry problems · ↻ = status carried from an earlier run

| Lane | Check | Problem | Claim | Gating | Status | Passing runs | Wall |
|---|---|---|---|---|---|---|---|
| infra | `infra.team_structure` | infra | regression | yes | ❌ fail | 25 | 0.04s |
| redteam | `redteam.omega_m_look_elsewhere` | P5.1 | classification | yes | ✅ pass ↻ | 2 | 0.15s |
| redteam | `redteam.review_s4_gl4_colour_closure` | P4.1 | review | yes | ✅ pass ↻ | 2 | 4.88s |
| s1 | `s1.map_spec` | P1.1 | lemma | yes | ✅ pass ↻ | 2 | 39.76s |
| s1 | `s1.v61_link_dressed_deformations` | P1.2b | classification | yes | ✅ pass ↻ | 2 | 33.69s |
| s1 | `s1.v61_site_matter_factor` | P1.2 | classification | yes | ✅ pass ↻ | 3 | 8.0s |
| s1 | `s1.v61_t_tie_holonomy_pole` | P1.3 | classification | yes | ✅ pass ↻ | 1 | 20.36s |
| s1 | `s1.v61_wilson_family_pole` | P1.3 | classification | yes | ✅ pass ↻ | 3 | 23.46s |
| s2 | `s2.gate_a_c_fibre` | P2.2 | classification | yes | ✅ pass ↻ | 3 | 48.44s |
| s2 | `s2.gate_a_fix_first_dictionary` | P2.2 | classification | yes | ✅ pass ↻ | 2 | 50.78s |
| s2 | `s2.gate_a_ledger` | P2.1 | classification | yes | ✅ pass ↻ | 5 | 47.22s |
| s2 | `s2.gate_a_lift_fibre` | P2.2 | classification | yes | ✅ pass ↻ | 3 | 27.6s |
| s3 | `s3.observable_axiom_classification` | P3.1 | classification | yes | ✅ pass ↻ | 2 | 5.02s |
| s4 | `s4.a5_brackets_jacobi` | P4.2 | classification | yes | ✅ pass ↻ | 3 | 30.94s |
| s4 | `s4.face_circulation_lie_algebras` | P4.3 | classification | yes | ✅ pass ↻ | 3 | 0.92s |
| s4 | `s4.gl4_colour_closure` | P4.1 | classification | yes | ✅ pass ↻ | 3 | 2.06s |

## Failures

### `infra.team_structure` — fail (exit 1, run 47374925940)

```
VIOLATION: lanes/s1/NOTEBOOK.md: missing '- Current target:'
team structure: 8 lanes, 16 checks, 1 jobs, 1 violations
```
