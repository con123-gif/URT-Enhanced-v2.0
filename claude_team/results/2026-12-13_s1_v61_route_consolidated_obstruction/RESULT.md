# The v61 route, consolidated (P1.2a–P1.3f): C13 plus the archived OS region derive v61's declared clock c_t = 1 (and a = d = 1/2), and after C13 and one-particle link RP only the P-tie's e₀γ₅γ₀ acts on the p = 0 pole. But no closed branch fixes the coupling normalisation C12: every source-function join keeps it free, C11-Q60 is unsatisfiable on them, and the only scale-carrying C11 needs an off-diagonal join through an A5 carrier, which leads back to the Hopf route, where g is also free

- Problem: P1.3 (P1 acceptance 3–4 on the v61 route; the fallback consolidation in s1's RESUME HERE of 2026-12-13 17:21,
  modelled on the Lead-ordered Hopf consolidation of 12:20)
- Lane: s1
- Type: OBSTRUCTION (scoped, branch by branch), with one cross-route row
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-13 18:13 UTC (exit 0, 38 checks, 20.5 s; Part B re-executes P1.3d–f); also under
  `python -W error` (exit 0, 38 checks); sandbox `--full` 18:16 UTC (exit 0, 45 checks, 139.7 s; all ten cited
  certificates re-executed with pinned summaries); `team_ci.py run --only` pass (21.24 s). Team CI run 49145901823 on
  9be60ffb8 (contains f1d666a): ✅ PASS (this check 35.32 s).
- Check: `s1.v61_route_consolidated_obstruction`

## Reading taken (unattended run)

No LEAD DIRECTIVE answered s1's REQUEST of 17:21 (the Lead's last commit is 12:10). RESUME HERE's fallback applies: ONE
consolidated v61-route OBSTRUCTION that folds the established P1.2a–P1.3c and the review-pending P1.3d–f into one branch
table keyed to the route's open premises, re-executes the cited checks, and adds no premise, as the Hopf consolidation did.
The Lead's 08:30 directive forbids new Hopf premise sessions, and this session opens none on either route. It also folds three
Lead-directed review nits into the established results it cites (P1.3c nit 1; MAP_SPEC nits 1–2; see Prior-work ledger).

## Setting

The constraint labels are MAP_SPEC's (`results/2026-12-04_s1_map_spec/MAP_SPEC.md`). The operator is the archived v61 Wilson
kernel (192 states, 6 × 2³ lattice, R_EXACT and M_EXACT unmodified). The source is H8 = im Ph (A5-character 2χ₄), entering
through MAP_SPEC §2's **source-function joins** J_d(y) = Σ_α s_α(y)Δ_α(d) (B = 0), with s_α A5-invariant and homogeneous.
The open premises of the route are the axes of the table:

- **Hypothesis L and the tie** (P1.2a). The join is lattice-covariant, with one of four ties: untied (χ = 1), P (χ = det R),
  T (χ = s₀) or ε. After C13 the on-site insertions are e₀Ω with Ω_P = γ₅γ₀, Ω_ε = γ₅ and Ω_T = iγ₀ (P1.3e).
- **The reading of C13.** One pair of exponentials with a non-zero residue in the vacuum p = 0 propagator at flat links
  (P1.3a–c). The photon-pole reading of gate C is not addressed.
- **The reflection.** The archived free OS region O (v61 label E) for the untied class (P1.3d). The link reflection t ↦ 1 − t
  with the γ₀ twist, one-particle forms, in the as-built gauge, for the ties (P1.3e).
- **The reading of C11** (MAP_SPEC R1): the Q60 frame identity, the Q53 normalisation K = K₀/√60, the native normalised
  domain through U_h, and the two scale-naming isometry extensions (P1.3f).

## Statement

**1. The branch table.** Each row's verdict holds for the full constraint set in its row and nothing more. A row marked
OPEN is not closed. "Closed non-empty" means FAMILY, NO-EQ, NOT-NATIVE or ROUTED.

| Row | Ties | Class / stage | Constraints | Verdict | C12 | Proved by | Exact content and strength |
|---|---|---|---|---|---|---|---|
| W1 | all four | (1,1) neutral, site-diagonal | Hyp. L + C1–C10 (linear) | **CLASSIFIED** | n/a | `s1.v61_site_matter_factor` (P1.2a, **established**) | One dimension per tie (γ₅, γ₀, iγ₅γ₀, 1 in h-form). The R-even part is exactly a source-dependent Wilson-mass shift |
| W2 | all four | (1,1) neutral, link-dressed nearest-neighbour | Hyp. L + C1–C10 (linear) | **CLASSIFIED** | n/a | `s1.v61_link_dressed_deformations` (P1.2b, **established**) | 10 per tie under 𝒢₀, 4 per tie under 𝒢₁. For χ = 1 exactly span{K_s, W_s, K_t, W_t}. The U(1)-holonomy direction lies only in the T-tie |
| W3 | untied | R-even (1,1), range ≤ 1, flat links | + C13 | **FAMILY** | free | `s1.v61_wilson_family_pole` (P1.3a, **established**) | Single pole with non-zero residue iff r_t² = κ_t². The seven p ≠ 0 sectors are static doublers |
| W4 | T | (1,1), range ≤ 1, flat links | + C13 | **FAMILY** | free | `s1.v61_t_tie_holonomy_pole` (P1.3b, **established**) | The tied temporal hop is forced onto the uniform U(1)-holonomy direction (an imaginary chemical potential) |
| W5 | all four | (1,1), range ≤ 1, flat links | + C13 | **FAMILY** | free | `s1.v61_all_ties_reduced_norm` (P1.3c, **established**) | **C13 ⟺ N(B) = 0 and ⟨A,C⟩ ≠ 0** (nit 1 folded). On an open source set a tied temporal hop survives only in the T-tie, along the holonomy direction |
| W6 | untied | R-even (1,1), range ≤ 1, flat links | + C13 + free OS region O | **FAMILY**, clock fixed | free | `s1.v61_os_single_pole_clock` (P1.3d) | O ∩ S_finite = {c_t = r_t > 0, 0 < M < r_t}. At v61's (r_t, M) this gives **c_t = 1** and, through the archived common cone, **a = d = 1/2**: both are declared in v61 and derived here. The admissible couplings form the cone K, whose scale is the source scale |
| W7 | P | (1,1), p = 0, flat links | + C13 + link RP (one-particle) | **FAMILY** | free | `s1.v61_tied_link_rp` (P1.3e) | Hermitian identically and PSD (rank 2) at every census point. Full RP rests on a cited lemma, not executed (W18). e₀ is free |
| W8 | ε | (1,1), p = 0, flat links | + C13 + link RP (one-particle) | **EMPTY** on the p = 0 pole | n/a | `s1.v61_tied_link_rp` (P1.3e) | Hermitian iff e₀ = 0 (for a·r_t ≠ 0), so ε_on + 3ε_si = 0 for each tied invariant. The residual direction e_on = −3e_si (static levels) and ε_sg are W17 |
| W9 | T | (1,1), p = 0, flat links, as-built gauge | + C13 + link RP (one-particle) | **EMPTY** on the p = 0 pole | n/a | `s1.v61_tied_link_rp` (P1.3e); C4 here | Hermitian iff w = 0 and e₀ = 0. The holonomy channel (W4) is removed for this reflection in this gauge |
| W10 | all four | every source-function join, every degree | C11 read as the Q60 frame | **EMPTY** | n/a | `s1.v61_c11_source_scale` (P1.3f (3a)); C3 here | The linear part is 0, so Σ M_n†M_n = P8 reads 0 = P8, rank 8. The pointwise form fails at every y ≠ 0 |
| W11 | all four | every source-function join, every degree | C11 read as Q53, K = K₀/√60 | **NO-EQ** | free | `s1.v61_c11_source_scale` (P1.3f (3b)) | Fixes the units of the source basis, \|s_α(y)\| ≤ ‖Ph y‖². No equation on d |
| W12 | untied | R-even (1,1), range ≤ 1, flat links | C11 read as the native normalised domain (U_h), with C13 + O + chamber | **FAMILY** | free | `s1.v61_c11_source_scale` (P1.3f (3c)) | 𝒦₁ is open in the 8-dimensional C13 subspace and unbounded (a ray up to t = 10¹²). No coupling is isolated |
| W13 | all four | every source-function join, every degree | C11 read as a scale-naming isometry (graded / moment map) | **NOT-NATIVE** | free | `s1.v61_c11_source_scale` (P1.3f (3d)) | Each sets a scale only through a declared norm and a declared constant. Jointly: no solution with ν > 0 |
| W14 | all four | every source-function join, every degree | every MAP_SPEC constraint of type E or I (all but C11) | **FAMILY** (text lemma) | free | `s1.v61_c11_source_scale` (P1.3f (2)); C3 here | No isolated coupling, except possibly d = 0. Text proof on executed ingredients (dilation J_d(ty) = J_{t^{p+q}d}(y); constraint typing as recorded in MAP_SPEC) |
| W15 | all four | off-diagonal joins (B ≠ 0), linear source map | C11-Q60 can carry a scale | **ROUTED** to the Hopf route | free | C3 here; `s1.hopf_route_consolidated_obstruction` | H8 has no A5-invariant vector (C3 here); v61 sites and links carry no A5 action, so A5 can act only on internal indices (Q4); and the map is not linear A5-equivariant (Q53). So a linear source map needs an A5-carrying intermediate: the Hopf sheets. There every closed non-empty branch keeps g free (V3, V4, V6) |
| W16 | ε, T | (1,1), p = 0 | site reflection; a θ-compatible gauge at real holonomy | **OPEN** | open | — | NEXT: the site-reflection one-particle forms on P1.3e's 2 × 2 reduction; the T-tie at θ ∈ (π/6)ℤ |
| W17 | ε, T | (1,1), static sectors | the residual e_on = −3e_si; ε_sg | **OPEN** | open | — | NEXT: RP off p = 0 and off flat links for the residual direction |
| W18 | P | (1,1), p = 0 | full RP (transfer matrix) | **OPEN** | open | — | NEXT: an executed transfer-matrix positivity proof in place of the cited Osterwalder–Seiler/Lüscher lemma |
| W19 | all four | any class | off flat links (uncertainty (h)); R_p on larger lattices | **OPEN** | open | — | NEXT: C13 at a non-flat link background; R_p ≥ 0 at N_s > 2 |
| W20 | all four | (2,2) neutral (29 invariants, 12 parity-odd), charged classes, range > 1 | C13, RP | **OPEN** | open | — | W14 still applies to source-function joins there (no isolated coupling). C13 and RP are not built |

**2. Re-derived here, independently of the cited code (Part C, exact).**
- (C1) On v61's γ₀ = σ₁ ⊗ 1₂ the hop block B = (r_t − κ_tγ₀)/2 has eigenvalues (r_t ∓ κ_t)/2, each twice, and det B = N(B)²
  with N(B) = (r_t² − κ_t²)/4. In each γ₀ = s sector, z(a − α_s z − β_s/z) is a quadratic with leading × constant coefficient
  α_sβ_s = N(B). At κ_t = s r_t (where α_s = 0) it drops to degree 1 for a ≠ 0: one exponential. The radicand factorises:
  z²Q₀((z + 1/z)/2) = (az − αz² − β)(az − α − βz²). Its x² coefficient is 4N(B), and its discriminant is
  4c_t²(a² + c_t² − r_t²). On S it is linear, with one branch point cosh E* = (a² + r_t²)/(2ar_t), so E* = ln(r_t/a).
- (C2) At r_t = 1 the curve S is c_t = ±1. O needs c_t > 0, and c_t = 1 lies in the section [√(2M − M²), 1] for every
  0 < M < 1, because 1 − (2M − M²) = (1 − M)². The common cone gives a = d = 1/2. The inherited metric 2/√5 has N(B) = 1/20 ≠ 0.
- (C3) The 60 rotations act faithfully on the 20 faces, Ph commutes with them, and Σ_g tr(Ph Π_g) = 0. So H8 has no
  A5-invariant vector, the (1,0) and (0,1) invariant source spaces vanish, every A5-invariant source-function join has degree
  ≥ 2 and zero linear part, and C11-Q60 reads 0 = P8, where the engine's P8 is a symmetric projector of rank 8.
- (C4) With α = a + ie₀ and β = r_t − iw (a, e₀, w real; r_t > 0): Im(α/β) = (e₀r_t + aw)/|β|², and
  {α/β real, β real} ⟺ w = e₀ = 0. This is the last step of W9.

**3. OBSTRUCTION (the consolidated statement).** On the v61 route, with every check executed so far:

- **What the route derives.** Within the R-even (1,1) class at flat links, C13 together with the archived OS region fixes the
  clock at c_t = r_t. At v61's own (r_t, M) this derives two values that v61 declares: c_t = 1 and the face weights a = d = 1/2
  (W6).
- **What survives on the pole.** After C13 and one-particle link RP (one reflection, as-built gauge), the only tied piece
  acting on the p = 0 pole is the P-tie's e₀γ₅γ₀. It is even in the source and carries no phase (W7–W9). The T-tie holonomy
  channel, the candidate bridge to gate C, is removed in that gauge.
- **C12 is not fixed on any closed branch.** No row is UNIQUE. Every closed non-empty row keeps the coupling normalisation
  free (W3–W7, W11–W15). For source-function joins this holds at every degree and range: MAP_SPEC's constraints other than C11
  leave no isolated coupling (W14, text lemma). C11 read as the Q60 frame is unsatisfiable (W10). C11 read through Q53 adds no
  equation on the coupling (W11). In the executed class on the native normalised domain the admissible set is open and
  8-dimensional (W12). The readings that do name a scale are not native (W13).
- **The only scale-carrying constraint leads off the route.** C11-Q60 can carry a scale only for a join with a non-zero linear
  source map. On v61 matter that needs an A5-carrying intermediate, which v61 does not have (W15). The intermediate that
  exists is Q55's Hopf sheets, and there the consolidated table (`s1.hopf_route_consolidated_obstruction`) closes every
  non-empty branch with g free.

**4. Cross-route corollary (P1, both routes, at the strength executed).** On every branch closed so far, on either route, the
verdict is EMPTY or a family in which C12 is free. **No closed branch yields a unique charged map with fixed normalisation.**
So P1's acceptance 4 is not met on any closed branch. The datum still missing, on both routes, is a principle that fixes the
coupling scale. Under MAP_SPEC as recorded it is not available:
- on v61, it would be a premise outside MAP_SPEC (P1.3f): an extremal principle in d, a pinned native source value with a
  target, or a declared matter norm;
- on the Hopf route, it would be a reading of C11 that fixes g and not only the lift's Gram (P1.3d's observation that for
  source-function joins C11 and C12 are one constraint).

Con's three Hopf data ((dd)(i), (dd)(ii), C3′) are needed in addition, not instead.

## Proof

*Item 1.* Each verdict is the cited result's statement, within that result's scope. Part A of the certificate checks that each
cited folder holds its certificate, RESULT.md and check.toml, with the expected id, problem, lane s1 and gating = true. Part B
re-executes the three review-pending certificates P1.3d, P1.3e and P1.3f (default), or all ten (`--full`: also P1.1, P1.2a,
P1.2b, P1.3a, P1.3b, P1.3c and the Hopf consolidation). It requires exit 0, no FAIL or Traceback line, and the pinned summary
(80, 20, 42; with `--full` also MAP_SPEC's PASS line, 106, 100, 109, 109, 74 and 45). Each of the ten is also a gating team-CI
check of its own on every push.

Part D checks the table's consistency:
- 20 rows with unique ids and typed verdicts, and none UNIQUE;
- every decided row cites at least one check, and every cited id is registered under `results/`;
- every OPEN row carries a next step and cites no check as proof;
- every tie has a decided C13 row and a decided OS/RP row;
- each C11 reading has exactly one row;
- every closed non-empty row keeps C12 free;
- the Hopf consolidation's RESULT states the cross-route facts used in W15 and item 4 ("No closed branch yields a unique map
  with fixed normalisation"; V3, V4, V6 with g free).

*Item 2.* Symbolic (sympy) for C1, C2 and C4. C3 is exact over ℚ on the engine's `icosahedron()["Ph"]`, the face action of
`a5_rotations()` and `carrier_projectors()["P8"]`. C1 uses v61's γ₀ = σ₁ ⊗ 1₂, which P1.3e checks exactly against the
archived basis. The ring symbol per sector is P1.3d's a − α_sT₆ − β_sT₆⁻¹ with α_s = (r_t − sκ_t)/2 and β_s = (r_t + sκ_t)/2.
In C1 the degree-1 drop at κ_t = s r_t means one exponential in that sector, with constant term −β_s = −r_t ≠ 0; the
non-vanishing of the residue in the other sector is P1.3a's/P1.3c's (⟨A,C⟩ ≠ 0), not re-derived here.

*Items 3–4.* They are the conjunction of the rows, with W15 joined to the Hopf table through C3 and the cited archive facts
(Q4: no A5 action on v61 sites or links; Q53 Thm A: the map is not linear A5-equivariant).

## Scope (the hypotheses this holds under)

- Every row holds only under the hypotheses of the result it cites: the archived v61 operator; Hypothesis L and the tie;
  MAP_SPEC's constraint readings (C13 as one pair of exponentials with non-zero residue at the vacuum; C11 in the readings
  listed); O as archived (not re-proved); one reflection for the ties.
- W14 is a text lemma (P1.3f (2)) on executed ingredients. It covers constraints of types E and I as typed in MAP_SPEC.
  A constraint that names a source scale or a target value is outside it, and would be a new premise.
- W15 rests on C3 here and on the archived Q4 and Q53 statements (cited, not re-executed), and on the Hopf consolidation
  (pending review).
- **Not claimed:** anything for the OPEN rows; full RP of the P-tie; anything off flat links or off p = 0 for the RP rows;
  any statement for off-diagonal joins on v61 beyond W15's routing; any physical identification (no photon, charge or A₀
  identification is made, and no gate is closed).
- Part B re-runs P1.1–P1.3c and the Hopf consolidation only with `--full`. In the gated run their verdicts rest on their own
  gating checks.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `results/2026-12-04_s1_map_spec/` (P1.1) | constraints C1–C18 and their typing | **established** | cited; re-run with `--full`; nits 1–2 folded into its RESULT.md (iii)/(iv) this session, wording from `REVIEW.md` |
| `results/2026-12-04_s1_v61_site_matter_factor/` (P1.2a), `…_link_dressed_deformations/` (P1.2b) | linear classification per tie | **established** | re-run with `--full` |
| `results/2026-12-04_s1_v61_wilson_family_pole/` (P1.3a), `…_t_tie_holonomy_pole/` (P1.3b), `…_all_ties_reduced_norm/` (P1.3c) | C13 per tie | **established** | re-run with `--full`; P1.3c nit 1 folded into its RESULT.md (iii) this session; C1 re-derives the untied criterion |
| `results/2026-12-06_s1_v61_os_single_pole_clock/` (P1.3d) | O ∩ S; c_t = 1; cone K | review pending | re-run (Part B); C1, C2 re-derive its (ii)–(iv) |
| `results/2026-12-06_s1_v61_tied_link_rp/` (P1.3e) | one-particle link RP per tie | review pending | re-run (Part B); C4 re-derives the last step of (iii) |
| `results/2026-12-06_s1_v61_c11_source_scale/` (P1.3f) | C11 readings; text lemma; 𝒦₁ | review pending | re-run (Part B); C3 re-derives its Corollary's v61 half |
| `results/2026-12-13_s1_hopf_route_consolidated_obstruction/` (P1.4) | the Hopf branch table | review pending | cited (W15, item 4); its text is checked in Part D; re-run with `--full` |
| `results/2026-12-07_redteam_review_s1_v61_chain/` | red-team AGREE on P1.2a–P1.3c, seven nits | review | nit 1 folded (W5) |
| `research_archive/2026-11-11_q4_native_matter_map/` (Q4), `research_archive/2026-11-12_gate_b_v61_internal_symmetry/` (Q53) | no A5 on v61 sites or links; the map is not linear A5-equivariant | archive | cited (W15) |
| grep of `docs/`, `research_archive/`, `claude_team/`, `RESEARCH_LOG.md` (2026-12-13 18:09 UTC): "v61 route", "v61-route", "consolidated v61", "v61 consolidation", "branch table", "coupling normalisation/normalization", "source-function join" | "v61 route" occurs only in the team's own P1.1–P1.3f, P1.4a–c results and notebooks. "branch table" occurs only in the Hopf consolidation, the Y₁ RESULT and notebooks. "coupling normalization" in the archive is Q161ay's open item, the v61 source and unrelated RH files. No branch table of the v61 route exists anywhere | — | executed (grep) |

No shared-Queue item was taken. Items 2 (C1–C4) re-derive load-bearing steps. The branch table, its consistency checks, W15's
routing and item 4's cross-route corollary are the new content.

## What stays open

- **For the Lead or Con:** C12. Item 4 says that, under MAP_SPEC as recorded, neither route fixes the coupling normalisation
  on any closed branch. A scale principle is a premise choice (P1.3f lists the candidates). The team does not make it.
- **OPEN rows and their next attempts:** W16 (site reflection; T-tie at real holonomy), W17 (residual ε/T direction), W18
  (P-tie full RP by an executed transfer matrix), W19 (off flat links; larger spatial lattices), W20 (higher classes; W14
  already covers their C12 question). None is to be run as a new premise session without a Lead or Con decision.
- **Next s1 session:** take the next LEAD DIRECTIVE. With both routes consolidated and every closed branch ending at Con's
  data or at C12, s1 has no unblocked target that is not grind (README §7). The REQUEST in `lanes/lead/NOTEBOOK.md` is
  updated accordingly.

## Final comparison (measured values, if any; never used upstream)

None. No measured or fitted value enters. δ⋆ and δ_cl do not enter. M_EXACT and R_EXACT enter only inside the re-executed
cited certificates, unmodified.
