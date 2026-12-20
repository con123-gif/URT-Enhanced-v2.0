# Supporting files: replication with exact relations (2026-12-20, corrected the same day)

Scripts, logs and result files for `../2026-12-20_replication_orientation_closure.md`. Every number in the
proposal comes from a log or JSON file in this folder. Everything was executed in the Claude sandbox
(2 CPUs) on 2026-12-20. Nothing here is registered with team CI, because a proposal is not a result.

**Two candidate sets.** `e1_replication_growth.py`, `copy_rules_cluster.py` (`cluster()`) and `sphere_closure.py` use
the RESTRICTED rule: a copy is placed only over D points that are already mutually related. `faithful_growth.py`,
`faithful_growth_nd.py` and `sphere_closure_faithful.py` use R3 AS STATED: a copy may be placed over any D existing
points. The correction in the proposal explains why this matters.

## First version (restricted rule unless noted)

| Script | What it computes | Output | Runtime |
|---|---|---|---|
| `e1_replication_growth.py` | the growth rule with the restricted candidate set (copy of this morning's sandbox script) | — | — |
| `copy_rules_lattice.py` | exact Bloch spectra of the four copy rules on triangular, square, simple cubic, BCC and FCC lattices (no growth rule involved) | `lattice.log`, `lattice_results.json` | ~3 min |
| `copy_rules_cluster.py 3` | restricted clusters, N = 1000–8000: lowest modes; bulk gap from the core density of states (Chebyshev/KPM) | `cluster_stage1_3D.log`, `cluster_stage1_3.json`; 2D control `cluster_stage1_2D.log` | ~4 min |
| `copy_rules_sqw.py 2D` and `copy_rules_sqw.py 3D` | dynamic structure factor S(q, λ) with windowed plane waves; exact first moments | `sqw_2D.*`, `sqw_3D.*` | ~1 min + ~8 min |
| `relation_geometry.py` | relation count E against 3N − 6, chemical against Euclidean distance, unrelated near neighbours, spectral dimension (counting) | `relation_geometry.*` | ~2 min |
| `tree_dimension.py` | heat-kernel spectral dimension; tolerance diagnostic; share of a kick kept at one site | `tree_dimension.*` | ~1 min |
| `sphere_closure.py` | the restricted rule on 3-spheres of 17 radii | `sphere_closure.*` | ~1 min |

## Correction (R3 as stated)

`run_faithful_all.sh` reruns all of these in order (~15 min).

| Script | What it computes | Output | Runtime |
|---|---|---|---|
| `faithful_growth.py D N` | growth with R3 as stated in 2D or 3D: relation count, core degree, core packing fraction | `faithful_growth.log` | 37 s for N = 8000 |
| `faithful_growth_nd.py D N` | the same in any dimension (run with D = 4) | `faithful_growth_4d.log` | ~50 s for N = 3000 |
| `faithful_density.py` | packing fraction inside radius r; relations and near-contacts per core copy | `faithful_density.log` | seconds |
| `faithful_space.py` | heat-kernel spectral dimension, lowest eigenvalue, path length and plane-wave moments, comparing both rules | `faithful_space.log` | ~2 min |
| `faithful_sqw.py` | structure factor of the massless copy rule on both media (does the wave move?) | `faithful_sqw.log` | ~1 min |
| `trapping_faithful.py` | share of a kick kept within one relation, on both media and the 2D control | `trapping_faithful.log` | ~3 min |
| `sphere_closure_faithful.py` | R3 as stated on 3-spheres | `sphere_closure_faithful.*` | ~1 min |
| `copy_rule_nogo.py` | the general relation-only copy rules (vectors a·nn + b·(I − nn); spinors exp(iθσ·n/2)) with an external clock | `copy_rule_nogo.log` | seconds |
| `euclidean_copy.py` | copy rules read as Euclidean actions, D = 2, 3, 4, 8 (isotropic stars); global band minimum on the D4 and E8 lattices | `euclidean_copy.log` | ~3 min |
| `d4_line.py` | D4 lattice: the flat longitudinal direction and the transverse branch 12 + 2k² | `d4_line.log` | seconds |
| `maxwell_check.py` | mirror-copy coefficients from exact first moments on the media R3 builds in 3D and 4D | `maxwell_check.log` | ~1 min |

The copy rules are the only linear maps that carry an orientation vector to the copy at unit distance using nothing but
the relation, i.e. that are invariant under every rotation and reflection about its axis n:

- I (copy)
- −I (point-reflect)
- I − 2nn (mirror)
- 2nn − I (screw)

There are two readings of the dynamics:

- **External clock:** ψ'' = −Lψ, with (Lψ)_a = Σ_b (ψ_a − U_ab ψ_b).
- **Euclidean spacetime:** S = ½ Σ |ψ_a − U_ab ψ_b|² is the action, with Wick rotation to real time.

Random ±1 vectors appear only as stochastic probes for density-of-states estimates, never as an operator.
Cluster caches (`*.npz`) are written next to the scripts and are git-ignored.
