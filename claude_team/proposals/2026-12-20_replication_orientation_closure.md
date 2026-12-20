# Proposal: replication with exact relations. Inherited orientation gives gaps, not particles; in flat 3D the relations never close

| | |
|---|---|
| Date / lane | 2026-12-20 ~16:00–17:00 UTC · explorer (interactive session with Con) |
| Problem | Outside P1–P5: the central question of Con's December 2026 handover. Does recursive replication constrained by 3D geometry produce frustration, energy localisation and inertial mass? It bears on P3, since a mass needs a propagating gapped mode, and on frontier item 3 of `research_archive/2026-11-26_quantum_chaos_information_geometry/RESEARCH_FRONTIER.md` (spectral dimension) |
| Type | **PROPOSAL**, not a result. Feasibility tests executed. |
| Directive | Con, interactive: "look for a breakthrough", then "save it to GitHub". The explorer's open LEAD DIRECTIVE of 2026-12-14 04:08 (the Kähler/GIT test for C12) is untouched and still open. |
| Test | `2026-12-20_replication_orientation_closure_test.py`: **30 checks, exit 0, 40.9 s. Executed in the sandbox only.** Not registered with team CI (a proposal is not a result). The full runs, ~20 min in total, are in `2026-12-20_replication_orientation_closure/` with their logs and JSON. |
| Inputs | Growth rule R1–R3: a copy sits at the unit separation from the point it copies, nothing closer, placed where it keeps the most relations, ties nearest the seed. A relation is an exact unit separation (\|d − 1\| < 10⁻⁹). Four copy rules, defined below. No fitted or measured value. δ⋆, δ_cl and the native Cathedral operators do not enter: this is the replication model of the handover, not a Cathedral operator. Random ±1 vectors appear only as stochastic probes for density-of-states estimates. |
| Status of the executed statements | CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, each at the strength and scope stated below. As a programme direction: OPEN, for the Lead to adopt or reject. |
| Suits | The Lead decides: a new problem (replication geometry), or record it as a closed exploration. |

## 0. Starting point

This morning's sandbox work (2026-12-20) is not in the repository. It ran tests A–E of the handover on
`cathedral_core` at `e0b9ce1`. Findings: frustration is forced for D ≥ 3 (the dihedral angle arccos(1/D) never closes
around a face, by Niven); the relation graph of the grown cluster keeps a local kick (trapping); no gap and no momentum
response, so no mass; the engine's z-field is a flat band that leaks. It named the missing ingredient as an
orientation-inheritance law U_ab. This proposal tests that law.

## 1. Copy rules: the complete parameter-free class (DERIVED)

A copy carries an orientation vector. A linear map that moves it to the copy at unit distance, using nothing but the
relation, must commute with every rotation and reflection about the relation's axis n. That leaves exactly four maps:

- I (copy)
- −I (point-reflect)
- R = I − 2nnᵀ (mirror)
- −R = 2nnᵀ − I (screw)

Each is an involution with U(n) = U(−n), so U_ba = U_ab⁻¹ holds automatically. Allowing a handedness choice adds a
screw angle, which is a parameter and is excluded. The dynamics is ψ'' = −Lψ with (Lψ)_a = Σ_b (ψ_a − U_ab ψ_b).

## 2. Executed tests and outcomes

**T1 Perfect lattices: exact Bloch spectra** (`copy_rules_lattice.py`, `lattice.log`)
- Square and simple cubic: every rule is gapless.
- Triangular (z = 6, c₀² = 3/2):
  - −I has gap 3 at K, isotropic c² = 3/4 = c₀²/2.
  - Mirror and screw have gap 2 at M, with c² between 0.75 and 1.25 depending on direction.
  - With 3-component orientations, the mirror rule is gapless: the out-of-plane part is never reflected.
- BCC: −I is gapless (bipartite). Mirror and screw have gap 8/3: bond lines at 70.53° make even loops frustrated.
- FCC (z = 12, c₀² = 2):
  - −I has gap 8, with a line-degenerate minimum (a flat direction).
  - Mirror has gap 4 at L, not at k = 0 (where the value is 8), with c² between 0.67 and 1.67 by direction.
  - Screw has gap 7.

So a gap appears whenever loops are odd, or even with non-right angles. But the minimum sits at nonzero momentum, in
several valleys, with direction-dependent speed.

**T2 Isotropic medium, dimension D, coordination z** (DERIVED; checked exactly in the test)
- Mirror rule: k = 0 value m² = 2z/D, c_T²/c₀² = D/(D+2), c_L²/c₀² = (D−4)/(D+2).
- Screw rule: k = 0 value m² = 2z(D−1)/D, with both speed ratios of opposite sign.
- −I rule: λ(q) = 2z − c₀²q² near q = 0, which is a maximum.
- In 3D: +3/5 and −1/5. The negative branch gets lighter as it starts to move, so no rest-frame minimum exists.
- For every finite D, c_T ≠ c₀: the massive and massless modes have different limiting speeds.
- The test checks this exactly on stars whose rank-4 moments are isotropic (icosahedron, hexagon); maximum deviation 3·10⁻¹⁶.

**T3 Replication cluster, 3D, N = 1000–8000** (`copy_rules_cluster.py`, `cluster_stage1_3D.log`)
- Bulk gaps from the core local density of states (0.1 % edge):
  - −I: 2.107, 2.111, 2.115, 2.101.
  - Mirror: 1.023, 1.028, 1.025, 0.942.
  - Screw: 1.691, 1.699, 1.653, 1.641.
- The lowest modes of the finite clusters sit on the surface.
- 2D control (N = 4000) reproduces the triangular gaps: 3.006, 2.008, 2.009.

**T4 Dynamic structure factor** (`copy_rules_sqw.py`, `sqw_2D.log`, `sqw_3D.log`)
- On the 3D cluster (N = 8000) no rule shows a sharp branch, the massless copy rule included. Line widths are
  comparable to the frequencies: for example, scalar at q = 0.6 has centroid 0.546 and rms width 1.10; mirror at
  q = 0 has 4.665 and 2.25.
- The 2D control shows sharp branches that match the lattice exactly: mirror at q = 0.3 gives 6.068 and 5.932,
  against 6 ± 0.75q².
- The exact first moments still follow T2. At q = 0.6, 0.9, 1.2:
  - Mirror c_T²/c₀² = 0.598, 0.596, 0.592.
  - Mirror c_L²/c₀² = −0.197, −0.192, −0.184.
  - The screw values are the exact negatives.

**T5 The 3D relations never close** (`relation_geometry.py`, `relation_geometry.log`)
- E = 3N − 6 exactly at N = 1000, 2000, 4000, 8000: every copy brings exactly 3 relations and none ever closes.
- The relation graph is therefore a stacked 3-tree, a tree of tetrahedra glued face to face.
- In 2D, at N = 4000, E = 11780 against the tree count 2N − 3 = 7997, so relations close.
- Path length along relations is about 1.3–1.5 times the Euclidean distance (10.59 relations at distance 8).
- At N = 4000 there are 140 pairs at separation in (1, 1.02] and 1562 in (1, 1.10] that are not relations, against
  11994 relations.
- **Strength:** executed at these N. It is consistent with Świerczkowski's theorem (below). No proof is given here
  that no extra relation ever forms at any N.

**T6 Spectral dimension** (`tree_dimension.py`, `tree_dimension.log`)
- Heat-kernel trace, N = 4000, t in 2–20 and 5–50: 3D gives 1.217 and 1.244; the 2D control gives 1.932 and 1.908.
- Counting function, 3D: 1.357, 1.314, 1.241 at N = 1000, 2000, 4000.
- Diagnostic only, since a tolerance is an inserted parameter. Counting separations up to 1 + τ as relations, for
  τ = 0.02, 0.05, 0.10, 0.20, gives d_s = 1.90, 2.40, 2.88, 3.22 (t in 5–50).
- Energy kept within one relation of a kicked central site: 0.585 at τ = 0, 0.28 at τ = 0.2, 0.0071 in 2D. The
  trapping is therefore not explained by the tree structure alone.

**T7 Closure on 3-spheres** (`sphere_closure.py`, `sphere_closure.log`). The same rule R1–R3, run on a 3-sphere of
radius ρ with unit chord separation, closes relations at three radii:

| ρ | Copies | Relations | Degree | Polytope |
|---|---|---|---|---|
| √(2/5) | 5 | 10 | 4 | 5-cell |
| 1/√2 | 8 | 24 | 6 | 16-cell |
| φ | 120 | 720 | 12 | 600-cell |

- At every one of the 14 other radii tested (0.65 to 2.5) and in flat space, E = 3N − 6 exactly and growth jams.
- **Strength:** 17 radii executed. The three closing radii are those of the regular polytopes {3,3,p}, p = 3, 4, 5.

## 3. What it means, at the strength shown

- **Mass:** the copy rules give gaps, not particles. No canonical copy rule gives a common light speed in an
  isotropic medium (T2). On the replication cluster, no branch is sharp at all (T4).
- **Space:** with exact relations and no parameter, flat-space replication builds a tree with spectral dimension
  ≈ 1.2 (T5, T6). Relations close only on a 3-sphere of radius φ (or two smaller ones), into 120 copies (T7).
  Neither is a large 3D space.
- **Escape routes,** each of which adds something:
  - a tolerance on relations (τ ≈ 0.05–0.10 gives d_s ≈ 2.4–2.9);
  - defects: the curved-space route, where the {3,3,5} template is flattened by disclination lines. Which defect
    arrangement to use is a choice.

## 4. Prior-work ledger

| Source | Scope | Status | Executed? | Relation to this proposal |
|---|---|---|---|---|
| Repository grep of `*.md`, `*.py`, `*.txt` (2026-12-20) for Świerczkowski, polytetrahedral, tetrahelix/Boerdijk, 3-tree/stacked | whole repo | — | — | no hits |
| `claude_team/cathedral_bots/physical_observables/runs/20261214T030100Z/REPORT.md` | Q124 charge connection: an exact connection Laplacian on the native 30-word graph, integer flux 7 | bot report | yes (that run) | a different object (native word graph, spinor links); not the copy rules |
| `claude_team/cathedral_bots/geometric_transfer/runs/*/REPORT.md` | regular 600-cell incidence used as a candidate tetra/ico geometry | bot reports | yes | does not derive the 600-cell from replication; T7 does, for R1–R3 |
| `proposals/2026-12-13_mckay_quiver.md`, Q55 Hopf source | 600-cell adjacency (L₆₀₀ = 12 − A) as native | proposal / archive | yes | consistent: the only large closure of R1–R3 is exactly this graph |
| `research_archive/2026-11-26_quantum_chaos_information_geometry/RESEARCH_FRONTIER.md`, item 3 | asks for a heat-trace spectral-dimension plateau ≈ 3 without tuning | open frontier item | no | T6 is a negative instance for the replication graph |
| `newtons_cathedral/lorentz.py` | Lorentzian signature from the K₄ sector of G₁₃ | archive | — | a different question: signature, not equal limiting speeds |
| Q161 documents (e.g. `research_archive/2026-11-17_q161_direct_face_vertex_generation/`) | "frustrated" means the spin-frustrated ground words of the 190-cochain source | archive | — | a different sense of frustration |
| This morning's sandbox tests A–E (not in the repository) | handover tests on `cathedral_core` `e0b9ce1` | sandbox | yes | starting point, §0. T5 shows its "closures" (apexes landing on an existing point) never create a relation |
| Świerczkowski, Colloq. Math. 7 (1959) 9–10; Elgersma & Wagon, arXiv:1610.00280 | face-to-face chains of regular tetrahedra never close; the four face reflections generate Z₂∗Z₂∗Z₂∗Z₂ | published theorem | — | explains T5: known |
| Sadoc & Mosseri; Nelson (1983); Mosseri & Sadoc, C. R. Physique 15 (2014) 90–99 | the ideal tetrahedral packing lives on S³ as {3,3,5}; flat structures are that template plus disclination lines | published | — | T7 and the defect route: known |

**Comparison:**
- Already established: non-closure in flat space; the 600-cell as the curved-space ideal; its circumradius φ.
- Potentially new: the copy-rule speed laws (elementary), and the consequences for the handover model.
- Unverified: whether a tolerance or a defect arrangement can be derived without a choice.

## 5. Cost to pursue and next concrete attempt

- **Defect route (2–4 sessions).** Grow R1–R3 on S³(φ), flatten with disclination lines, and classify the defect
  arrangements reachable by the rule. Then test whether any gives spectral dimension ≈ 3 and sharp waves. Any choice
  among arrangements must be stated as a premise for Con.
- **Derived tolerance (1 session).** Test whether the near-miss geometry (the 7.36° ring gap) fixes a tolerance without
  a choice. If it doesn't, the tolerance is a parameter and the route is closed under Con's rules.
- **Not recommended:** further work on copy-rule masses. T2 rules out a common light speed for every canonical rule in
  every finite dimension.
