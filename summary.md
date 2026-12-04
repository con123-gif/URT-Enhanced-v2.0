# Claude team CI — ❌ FAIL

2026-12-04T09:40:51Z · [run 47308576723](https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/47308576723) · `c4f6e9d` · push · checkpoint #8

5 checks · 2 run now · 4 passing · 1 gating not passing · 0 registry problems · ↻ = status carried from an earlier run

| Lane | Check | Problem | Claim | Gating | Status | Passing runs | Wall |
|---|---|---|---|---|---|---|---|
| infra | `infra.team_structure` | infra | regression | yes | ❌ fail | 7 | 0.03s |
| redteam | `redteam.omega_m_look_elsewhere` | P5.1 | classification | yes | ✅ pass ↻ | 1 | 0.09s |
| s1 | `s1.map_spec` | P1.1 | lemma | yes | ✅ pass ↻ | 1 | 31.18s |
| s2 | `s2.gate_a_ledger` | P2.1 | classification | yes | ✅ pass | 1 | 32.12s |
| s4 | `s4.gl4_colour_closure` | P4.1 | classification | yes | ✅ pass ↻ | 1 | 2.16s |

## Failures

### `infra.team_structure` — fail (exit 1, run 47308576723)

```
VIOLATION: results/2026-12-04_s2_gate_a_ledger/check.toml: gating checks must have timeout_seconds <= 300
team structure: 8 lanes, 5 checks, 1 jobs, 1 violations
```
