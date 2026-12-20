# Proposal: replication with exact relations. R3 as stated builds a 3D random close packing; read as 4D Euclidean spacetime, the mirror copy is a Proca field (corrected 2026-12-20)

| | |
|---|---|
| Date / lane | 2026-12-20 ~16:00–18:15 UTC · explorer (interactive session with Con) |
| Problem | Outside P1–P5: the central question of Con's December 2026 handover. Does recursive replication constrained by geometry produce frustration, energy localisation and inertial mass? It bears on P3, since a mass needs a propagating gapped mode, and on frontier item 3 of `research_archive/2026-11-26_quantum_chaos_information_geometry/RESEARCH_FRONTIER.md` (spectral dimension). |
| Type | **PROPOSAL**, not a result. Feasibility tests executed. |
| Directive | Con, interactive: "look for a breakthrough", "save it to GitHub", "find a way, try harder", then "yes" to this correction. The explorer's open LEAD DIRECTIVE of 2026-12-14 04:08 (the Kähler/GIT test for C12) is untouched and still open. |
| Test | `2026-12-20_replication_orientation_closure_test.py`: **46 checks, exit 0 (107 s from scratch, 20 s with cached clusters). Executed in the sandbox only.** Not registered with team CI (a proposal is not a result). Full runs and their logs and JSON are in `2026-12-20_replication_orientation_closure/`; `run_faithful_all.sh` reruns everything the correction added (~15 min). |
| Inputs | Growth rule R1–R3: a copy sits at the unit separation from the point it copies, nothing closer, placed where it keeps the most relations, ties nearest the seed. A relation is an exact unit separation (\|d − 1\| < 10⁻⁹ in growth, 10⁻⁷ in counting). Four copy rules, defined in §1. No fitted or measured value. δ⋆, δ_cl and the native Cathedral operators do not enter: this is the replication model of the handover, not a Cathedral operator. Random ±1 vectors appear only as stochastic probes for density-of-states estimates. |
| Status of the executed statements | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, each at the strength and scope stated below. As a programme direction: OPEN, for the Lead to adopt or reject. |
| Suits | The Lead decides: a new problem (replication geometry), or record it as a closed exploration. |

## Correction (same session, ~17:50 UTC)

The first version of this proposal said that flat-space replication builds a tree of tetrahedra with spectral dimension ≈ 1.2 (first-version T5, T6 and the "Space" line of §3). **That holds only for the restricted candidate set of `e1_replication_growth.py`**, which places a copy only over D points that are already mutually related. R1–R3 do not ask for that: a position at unit distance from any D existing points keeps D relations.

With every such position as a candidate (`faithful_growth.py`, called "R3 as stated" below), the medium is a 3D random close packing (T8). Statements by scope:

- **Do not depend on the candidate set:** T1–T2.
- **Restricted rule:** T3–T7, as before.
- **R3 as stated:** T8–T10. T10 re-runs the 3-sphere test (T7) with this rule.
- **Copy rules in general, and the Euclidean-spacetime reading:** T11–T12.

## 0. Starting point

This morning's sandbox work (2026-12-20) is not in the repository. It ran tests A–E of the handover on
`cathedral_core` at `e0b9ce1`, on the restricted rule. Findings: frustration is forced for D ≥ 3 (the dihedral angle
arccos(1/D) never closes around a face, by Niven); the relation graph keeps a local kick (trapping); no gap and no
momentum response, so no mass; the engine's z-field is a flat band that leaks. It named the missing ingredient as an
orientation-inheritance law U_ab. This proposal tests that law.

## 1. Copy rules: the complete parameter-free class (DERIVED)

A copy carries an orientation vector. A linear map that moves it to the copy at unit distance, using nothing but the
relation, must commute with every rotation and reflection about the relation's axis n. That leaves exactly four
isometries:

- I (copy)
- −I (point-reflect)
- R = I − 2nnᵀ (mirror)
- −R = 2nnᵀ − I (screw)

Each is an involution with U(n) = U(−n), so U_ba = U_ab⁻¹ holds automatically. Dropping isometry gives the family
a·nnᵀ + b·(I − nnᵀ) (T11). Dynamics with an external clock: ψ'' = −Lψ with (Lψ)_a = Σ_b (ψ_a − U_ab ψ_b).

## 2. First-version tests (scopes stated)

**T1 Perfect lattices: exact Bloch spectra** (`copy_rules_lattice.py`, `lattice.log`)
- Square and simple cubic: every rule is gapless.
- Triangular (z = 6, c₀² = 3/2):
  - −I has gap 3 at K, with isotropic c² = 3/4 = c₀²/2.
  - Mirror and screw have gap 2 at M, with c² from 0.75 to 1.25 depending on direction.
  - With 3-component orientations, the mirror rule is gapless (the out-of-plane part is never reflected).
- BCC: −I is gapless. Mirror and screw have gap 8/3, because bond lines at 70.53° frustrate even loops.
- FCC (z = 12, c₀² = 2):
  - −I has gap 8 with a line-degenerate minimum.
  - Mirror has gap 4 at L, not at k = 0 (where the value is 8), with c² from 0.67 to 1.67 depending on direction.
  - Screw has gap 7.

**T2 Isotropic medium, dimension D, coordination z** (DERIVED; checked exactly in the test)
- Mirror: k = 0 value m² = 2z/D; c_T²/c₀² = D/(D+2); c_L²/c₀² = (D−4)/(D+2).
- Screw: k = 0 value m² = 2z(D−1)/D; both speed ratios with opposite sign.
- −I: λ(q) = 2z − c₀²q² near q = 0, which is a maximum.
- In 3D the ratios are +3/5 and −1/5, so the massive and massless modes have different limiting speeds.

**T3 Restricted rule, 3D clusters N = 1000–8000** (`copy_rules_cluster.py`, `cluster_stage1_3D.log`)
- Bulk gaps from the core density of states:
  - −I: 2.101–2.115
  - mirror: 0.942–1.028
  - screw: 1.641–1.699
- The lowest modes of a finite cluster sit on its surface.
- 2D control: 3.006, 2.008 and 2.009, against the lattice values 3, 2 and 2.

**T4 Structure factor, restricted rule** (`copy_rules_sqw.py`, `sqw_2D.log`, `sqw_3D.log`)
- No sharp branch on the 3D restricted cluster. The 2D control has sharp branches matching the lattice.
- Exact first moments follow T2: mirror c_T²/c₀² = 0.598, 0.596, 0.592 and c_L²/c₀² = −0.197, −0.192, −0.184 at q = 0.6, 0.9, 1.2.

**T5 The restricted rule's relations never close** (`relation_geometry.py`, `relation_geometry.log`)
- E = 3N − 6 exactly at N = 1000, 2000, 4000 and 8000.
- Because every placement completes a simplex, the graph is a stacked 3-tree, i.e. a tree of tetrahedra. This is consistent with Świerczkowski (1959).
- **Scope:** E = 3N − 6 also holds for R3 as stated (T8). There, though, the three relations join points that are not related to each other, and the graph is not a tree.

**T6 Spectral dimension, restricted rule** (`tree_dimension.py`, `tree_dimension.log`)
- Heat kernel: 1.217 and 1.244 (2D control: 1.932 and 1.908).
- Tolerance diagnostic, τ = 0.02 to 0.20: d_s = 1.90 to 3.22.
- Trapping: a kick keeps 0.585 of its energy at the central site.

**T7 Closure on 3-spheres, restricted rule** (`sphere_closure.py`, `sphere_closure.log`)

| ρ | Copies | Relations | Degree | Polytope |
|---|---|---|---|---|
| √(2/5) | 5 | 10 | 4 | 5-cell |
| 1/√2 | 8 | 24 | 6 | 16-cell |
| φ | 120 | 720 | 12 | 600-cell |

The 14 other radii tested give E = 3N − 6. T10 repeats this with R3 as stated.

## 3. Tests added by the correction

**T8 R3 as stated builds a 3D random close packing** (`faithful_growth.py`, `faithful_density.py`, `faithful_space.py`, `faithful_sqw.py`)
- **Relations:** E = 3N − 6 exactly at N = 2000, 4000 and 8000, so every copy keeps exactly 3. In 2D the rule gives the triangular lattice again (E = 1715 at N = 600, core degree 6).
- **Density (N = 8000):**
  - Packing fraction inside radius 5, 6 and 7 of the centre: 0.639, 0.638 and 0.632.
  - 6.87 relations per core copy. E = 3N − 6 makes the bulk mean exactly 6 = 2D, the rigidity (isostatic) count.
  - 0.91 near-contacts per core copy in (1, 1.05].
- **Space:**
  - Heat-kernel spectral dimension 3.127 and 2.967 (t 2–20, N = 2000 and 4000). The restricted rule gives 1.244 and 1.217.
  - Lowest Laplacian eigenvalue falls from 0.0793 to 0.0490 between N = 2000 and 4000. The ratio 1.62 is close to 1.59 for a 3D ball; the restricted rule gives 2.22.
  - The path length along relations is 1.28 times the Euclidean distance at every distance.
- **Waves (N = 8000):** the structure-factor peak of the massless copy rule moves with q: 0.267, 0.646, 1.357 and 2.504 at q = 0.6, 0.9, 1.2 and 1.5. On the restricted medium it stays at 0.081 up to q = 1.2.

**T9 Trapping survives on that medium** (`trapping_faithful.py`)
- Share of a kick's energy kept within one relation of the kicked site (mean of the 20 most central sites):
  - R3 as stated: 0.175, 0.172 and 0.171 at N = 2000, 4000 and 8000.
  - Restricted rule: 0.165 (N = 4000).
  - 2D control: 0.004.
- The median mode participation is 0.19 here, against 0.003 for the restricted rule. Most modes are extended, yet a fixed share of a kick stays local.

**T10 Closure on 3-spheres with R3 as stated** (`sphere_closure_faithful.py`)
- The 5-cell (radius √(2/5)), the 16-cell (1/√2) and the 600-cell (φ: 120 copies, 720 relations, degree 12) still form and close.
- At radii 1.0, 1.4 and 1.6 a few extra relations appear (11, 4 and 4), with no complete closure. Radii 1.62, 1.65 and 2.0 show none.

**T11 With an external clock, no copy rule gives a relativistic mass** (`copy_rule_nogo.py`; DERIVED, checked exactly)
- These are the most general relation-only rules: for vectors U = a·nnᵀ + b·(I − nnᵀ) with any real a and b; for spinors U = exp(iθσ·n/2).
- **Vectors:**
  - m² = z[(1−a)+(D−1)(1−b)]/D
  - c_T²/c₀² = (b(D+1)+a)/(D+2)
  - c_L²/c₀² = (b(D−1)+3a)/(D+2)
  - Maximum deviation over 400 random (a, b): 1.1·10⁻¹⁴. Requiring c_T = c_L = c₀ forces a = b = 1, which is massless.
- **Spinors:** a gap needs cos(θ/2) < 1. That brings a term ±sin(θ/2)(z/D)|k|, so the spectrum is never ω² = m² + c²k².

**T12 Read as Euclidean spacetime, the mirror copy is a Proca field, exactly and only in 4D** (`euclidean_copy.py`, `d4_line.py`, `faithful_growth_nd.py`, `maxwell_check.py`)
- **The reading:**
  - The replication space is Euclidean spacetime: time is one of its directions, not an outside clock.
  - S = ½ Σ_rel |ψ_a − U_ab ψ_b|² is a Euclidean action, and particles are its poles.
  - Real-time physics comes from Wick rotation (Osterwalder–Schrader).
  - Every mode then shares one light speed.
- **Long-wavelength operator** of the mirror rule on an isotropic medium: L = m² + α k² P_T + α_L k² P_L, with α_L/α = (D−4)/D. Exact results on stars whose rank-4 moments are isotropic:

| D | star (z) | m² | α_T/c₀² | α_L/c₀² | particles |
|---|---|---|---|---|---|
| 2 | hexagon (6) | 6 | +1/2 | −1/2 | longitudinal branch curves down: no rest frame |
| 3 | icosahedron (12) | 8 | +3/5 | −1/5 | longitudinal branch curves down: no rest frame |
| 4 | 24-cell (24) | 12 | +2/3 | 0 | pure spin-1: Maxwell's kinetic term plus a mass (Proca), m²/α = 6 |
| 8 | E8 roots (240) | 60 | +4/5 | +2/5 | spin-1 (m² = 5) plus spin-0 (m² = 10) |

- **Screw rule:** unhealthy in every D, because its transverse curvature is negative.
- **D4 lattice** (its shortest vectors form the 24-cell):
  - The k = 0 value 12 is the global band minimum.
  - The longitudinal k² coefficient is at most 1.3·10⁻¹⁰ in magnitude, and its k⁴ coefficient lies in 0.015–0.054.
  - Along one direction the longitudinal branch is exactly flat at 12, while the transverse branch follows 12 + 2k² (12.0985 against 12.0987 at |k| = 0.222).
- **E8 lattice:** the k = 0 value 60 is the global band minimum.
- **The 4D medium that R3 as stated actually builds (N = 3000):**
  - Mean relation count 8.001 (isostatic, 2D), with 11 extra relations beyond 4N − 10.
  - Heat-kernel spectral dimension ≈ 4.5 (t 1–8; small cluster).
  - Mirror coefficients from exact first moments: α_L/c₀² = +0.006 and +0.010 (Maxwell needs 0); α_T/c₀² = 0.692 and 0.638 (theory 2/3).
  - The same measurement in 3D (N = 8000) gives −0.198 and −0.194 (theory −1/5) and 0.565 and 0.582 (theory 3/5).
- **Strength:** the Proca form holds at long wavelength. The mass sits at the relation scale: m·a = √6 in the isotropic limit, a Compton wavelength of about 0.4 relation lengths. At that scale the quadratic expansion is not controlled.

## 4. What it means, at the strength shown

- **Space:** R3 as stated builds a 3D random close packing at the isostatic count, with spectral dimension 3 and waves that propagate. The tree came from the restricted rule only.
- **Localisation:** a fixed share of a kick (about 17%) stays within one relation, on both media.
- **Mass with one light speed:**
  - With an external clock, no relation-only copy rule gives it (T11).
  - With the replication space read as Euclidean spacetime, every mode shares one light speed, and the mirror copy gives a massive vector boson that is pure spin-1 only in D = 4 (T12). Its mass sits at the relation scale.
- **Closed universes:** the only complete closures are the 5-cell, the 16-cell and the 600-cell, under both candidate sets.

## 5. Prior-work ledger

| Source | Scope | Status | Executed? | Relation to this proposal |
|---|---|---|---|---|
| Repository grep of `*.md`, `*.py`, `*.txt` (2026-12-20) for Świerczkowski, polytetrahedral, tetrahelix/Boerdijk, 3-tree/stacked | whole repo | — | — | no hits |
| `claude_team/cathedral_bots/physical_observables/runs/20261214T030100Z/REPORT.md` | Q124 charge connection: an exact connection Laplacian on the native 30-word graph, integer flux 7 | bot report | yes (that run) | a different object (native word graph, spinor links), not the copy rules |
| `claude_team/cathedral_bots/geometric_transfer/runs/*/REPORT.md` | regular 600-cell incidence used as a candidate tetra/ico geometry | bot reports | yes | does not derive the 600-cell from replication; T7 and T10 do, for R1–R3 |
| `proposals/2026-12-13_mckay_quiver.md`, Q55 Hopf source | 600-cell adjacency (L₆₀₀ = 12 − A) as native | proposal / archive | yes | consistent: the only large closure of R1–R3 is exactly this graph |
| `research_archive/2026-11-26_quantum_chaos_information_geometry/RESEARCH_FRONTIER.md`, item 3 | asks for a heat-trace spectral-dimension plateau ≈ 3 without tuning | open frontier item | no | the restricted rule fails it (T6); R3 as stated gives ≈ 3 (T8) |
| `newtons_cathedral/lorentz.py` | Lorentzian signature from the K₄ sector of G₁₃ | archive | — | a different question: signature, not equal limiting speeds |
| Q161 documents (e.g. `research_archive/2026-11-17_q161_direct_face_vertex_generation/`) | "frustrated" means spin-frustrated ground words of the 190-cochain source | archive | — | a different sense of frustration |
| This morning's sandbox tests A–E (not in the repository) | handover tests on `cathedral_core` `e0b9ce1`, restricted rule | sandbox | yes | starting point, §0. T9 shows the trapping is not an artefact of the restricted rule |
| Świerczkowski, Colloq. Math. 7 (1959) 9–10; Elgersma & Wagon, arXiv:1610.00280 | face-to-face chains of regular tetrahedra never close; the face reflections generate Z₂∗Z₂∗Z₂∗Z₂ | published theorem | — | explains T5 (restricted rule): known |
| Sadoc & Mosseri; Nelson (1983); Mosseri & Sadoc, C. R. Physique 15 (2014) 90–99 | the ideal tetrahedral packing lives on S³ as {3,3,5}; flat structures are that template plus disclination lines | published | — | T7, T10: known |
| Bennett, J. Appl. Phys. 43, 2727 (1972); Jullien et al. (1992), as cited in arXiv:1409.2379 | sequential packings, each sphere placed against three others: mean contact number 6, packing fractions about 0.545–0.61 | published | — | T8 belongs to this class; its 0.63–0.64 is above the published sequential values and needs checking |
| Donev, Torquato & Stillinger, cond-mat/0408550 | jammed disordered packings are exactly isostatic, with many near contacts | published | — | matches T8 |
| Proca or Maxwell kinetic term from bond-reflection copying | web search, 2026-12-20 | — | — | no prior statement found |

**Comparison:**
- **Already established:** non-closure for face-stacked tetrahedra; the 600-cell as the curved-space ideal; sequential three-contact packings with mean contact number 6.
- **Potentially new:** the copy-rule speed laws; the general no-go T11; the D = 4 Proca selection T12; the denser-than-published packing fraction of T8; the consequences for the handover model.
- **Unverified:** whether the Proca form survives at the mass scale; whether anything in the rule separates the mass from the relation scale.

## 6. Cost to pursue and next concrete attempt

- **Scale separation (the open problem, 2+ sessions).** Every mass from copy rules sits at the relation scale. A light particle needs a mechanism that separates scales without a parameter. Untested candidates: the near-contacts of the isostatic packing (0.91 per copy within 5%), or nonlinear trapped configurations of the exactly copied field.
- **The 4D medium at scale (1 session plus a farm job).** Grow the faithful 4D medium to N ≥ 20 000 and measure the mirror field's Euclidean correlator directly, to see how far the long-wavelength Proca form holds towards the mass scale.
- **The packing fraction (1 session).** Measure T8's density with an unbiased estimator (radial profile, Voronoi volumes) and compare with Bennett's global algorithm on the same seed.
- **Dropped:** the restricted-rule tree as a statement about R1–R3, and further work on copy-rule masses with an external clock.
