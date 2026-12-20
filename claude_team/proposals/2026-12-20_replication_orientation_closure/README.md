# Supporting files: replication with exact relations (2026-12-20)

Scripts, logs and result files for `../2026-12-20_replication_orientation_closure.md`. Every number in the
proposal comes from a log or JSON file in this folder. Everything was executed in the Claude sandbox
(2 CPUs) on 2026-12-20; nothing here is registered with team CI (a proposal is not a result).

| Script | What it computes | Output | Runtime |
|---|---|---|---|
| `e1_replication_growth.py` | the unchanged growth rule R1–R3 (copy of this morning's sandbox script) | — | — |
| `copy_rules_lattice.py` | exact Bloch spectra of the four copy rules on triangular, square, simple cubic, BCC, FCC | `lattice.log`, `lattice_results.json` | ~3 min |
| `copy_rules_cluster.py 3` | replication clusters N = 1000–8000: lowest modes, bulk gap from the core density of states (Chebyshev/KPM) | `cluster_stage1_3D.log`, `cluster_stage1_3.json`; 2D control `cluster_stage1_2D.log` | ~4 min |
| `copy_rules_sqw.py 2D`, `copy_rules_sqw.py 3D` | dynamic structure factor S(q, λ) with windowed plane waves; exact first moments | `sqw_2D.*`, `sqw_3D.*` | ~1 + 8 min |
| `relation_geometry.py` | relation counts E vs 3N − 6, chemical vs Euclidean distance, unrelated near neighbours, spectral dimension (counting) | `relation_geometry.*` | ~2 min |
| `tree_dimension.py` | heat-kernel spectral dimension; tolerance diagnostic; energy kept near a kicked site | `tree_dimension.*` | ~1 min |
| `sphere_closure.py` | the same rule R1–R3 on 3-spheres of 17 radii | `sphere_closure.*` | ~1 min |

The copy rules: the only linear maps that carry an orientation vector to the copy at unit distance using nothing but
the relation (invariant under every rotation and reflection about its axis n): I (copy), −I (point-reflect),
I − 2nn (mirror), 2nn − I (screw). Dynamics ψ'' = −Lψ with (Lψ)_a = Σ_b (ψ_a − U_ab ψ_b). Unit relation length and
unit coupling; no other parameter.

Random ±1 vectors appear only as stochastic probes for density-of-states estimates, never as an operator.
Cluster caches (`cl_*.npz`) are written next to the scripts and are git-ignored.
