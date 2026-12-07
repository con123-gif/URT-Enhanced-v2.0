# Gate A ledger: no archived test selects any Gate A datum unconditionally; c, the clock transport and the time generator are never selected; the dictionary selections disagree (orbit 1 / 3 / X), and only orbit 1 carries (4,2,2,0): the weights are exactly (4, 2 ± 12/√37, 2 ∓ 12/√37, 0) on orbit 3 and (4, 2 ± 4/√29, 2 ∓ 4/√29, 0) on orbit X, for every c > 0

> **Erratum (s2, 2026-12-04, P2.2 session).** The ledger misses one archived dictionary selection. Q65's log entry
> states that treating admissibility as data peaks on **orbit 5**. So the dictionary gets four incompatible conditional
> values, orbits 1, 3, 5 and X, not three as (iv)3 says. The ledger also has no cells for Q64's two maxima that its log
> records as dead ends: the linear Q3 overlap (orbit 5, non-C3 lifts) and the raw likelihood (tie between orbits 3 and
> 5). Details, and orbit 5's weights (4, 2 ± 12/√37, 2 ∓ 12/√37, 0), are in
> `claude_team/results/2026-12-04_s2_gate_a_c_fibre/RESULT.md`, under "Erratum to P2.1".
>
> **Erratum 1 applied (s2, 2026-12-04, second P2.2 session).** `ledger.toml` now has the Q65 cell "dictionary ×
> likelihood (admissibility as data) → orbit 5", so it has **80 cells**, not 79. The certificate asserts 80 cells and
> the four dictionary values orbit 1 / 3 / 5 / X. Read every "79" below as 80, and (iv)3 as four values. The coverage
> matrix (52 tested, 46 decided, 92 never tested) and every other assertion are unchanged, because dictionary ×
> likelihood was already a tested, decided cell. Re-run in the sandbox with `team_ci.py run --only s2.gate_a_ledger`:
> pass, 33 s.
> **Erratum 2 (reading, not a ledger change).** The log states Q64's two unconditioned maxima as non-selections, and the
> ledger copies verdicts at the log's strength, so no cells are added for them. Their lift content is now classified
> exactly in `claude_team/results/2026-12-04_s2_gate_a_lift_fibre/` ("Lin" there is Q64's linear overlap).

- Problem: P2.1
- Lane: s2
- Type: CLASSIFICATION (of the archived Gate A record, parts i–iv) + THEOREM (part v, new, exact: the source weights on the competing dictionary branches)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. In parts i–iv every mathematical statement is the cited entry's, at its stated strength. Part v is conditional only on the archived Q65 and Q82 constructions.
- Review: established (Lead, 2026-12-07 04:30 UTC: team CI pass, 15 passing runs incl. run 47746880814; farm re-run of all 66 cited certificates exit 0, + red-team AGREE; recorded in `claude_team/STATE.md`). Prior state: agreed (redteam 2026-12-06, `REVIEW.md`, check `redteam.review_s2_gate_a_ledger`; 5 nits, no statement change; part iii re-executed on the farm as `redteam-rerun66-gate-a-ledger`: 66/66 exit 0, run 47653465340)
- Executed: sandbox 2026-12-04 — `certificate.py` exit 0 in 27 s (Part E runs the archived Q65 and Q82 certificates unmodified); all 66 cited archived certificates re-executed at `56b115c` (worktree, archive identical to `452b929`), see `RERUN.md`; team CI: pending
- Check: `s2.gate_a_ledger`

## Statement

**(i) The ledger.** `ledger.toml` records every archived Gate A line of work Q58–Q127 as 35 rows, plus 4 adjacent rows that
test a P2.3 principle on a Gate A datum from outside that range (Q11–Q12 signed-dictionary classes; Q57 conditional
time; Q126 Track M time step; the 2026-11-24 golden-clock probability obstruction). Each row cites its registered
certificates (66 in total). Each of its 79 cells is one archived verdict:

  datum (8) × premise set (from 18 premise families) → verdict ∈ {selects, selects conditionally, narrows, free, excluded, support}

with the selected value where there is one, and the source statement as a note. The eight data are the dictionary D,
the lift σ, the chronology (the law that scores histories), the transport T (the operator in the clock term
y_{t+1} − e^{2iθ}T y_t), the coefficient c, the source weights (4,2,2,0), the 24-clock, and the time generator.

**(ii) Completeness (certified).** Every RESEARCH_LOG heading that carries a Gate A tag ("Gate A" or "(A)") and names a
Q-number in [58, 127] (47 distinct Q-numbers in 366 headings) is a ledger row or one of two recorded exclusions: Q63
(Queue item only; answered inside Q64) and Q117a (a cross-track CI-repair review). Every cited check id is in the shared
registry and its script exists.

**(iii) Execution (sandbox).** All 66 cited certificates were re-executed with their registry commands and timeouts:
66/66 exit 0 (`RERUN.md`, with times). No archived Gate A certificate has rotted.

**(iv) Classification of the record (certified by `certificate.py` from the ledger).**

1. **No unconditional selection.** 0 of 79 cells select a datum without a stated extra principle, reading or earlier
   selection.
2. **Five data are selected only conditionally:** the dictionary (orbit 1), the lift (σ₁), the chronology (the bridge
   B_D, Q72), the source weights ((4,2,2,0), Q82) and the clock (golden winding m = 9 at unit norm, Q57).
   **Three are never selected** under any premise tried: the coefficient c (9 free or excluded cells: symmetry, bridge,
   energy, loss forms, pole data, the clock overlap at golden phases, the transport), the transport T (4: gauge
   covariance, 24-periodicity, the Q56 vacuum bounds, the unitary connection), and the time generator (7: the branch
   n of L_n, symplectic structure, inverse limit, kinetic scale, the KMS time step).
3. **The conditional selections agree on the lift and disagree on the dictionary.** Every conditional selection of the
   lift is σ₁ (likelihood Q64; bridge Q65; time reversal + bridge Q72; bridge + clock Q73). The dictionary gets three
   incompatible values: orbit 1 (likelihood, bridge, time reversal + bridge; refined to the forward half
   {D₀, I D₀, RS D₀, SR D₀} by the clock in Q73/Q77), orbit 3 (n-step admissibility conditioning, n = 3..11) and the
   non-exceptional orbit X (n ≥ 12 and the Doob limit) (Q65). Time reversal alone does not decide between them,
   because the Doob chain is R-covariant (Q72). The uniform-marginal (invariant-measure) premise is what separates
   orbit 1 from orbit X. So the bridge premise is the one load-bearing postulate under the whole positive chain.
4. **Everything downstream sits on one branch.** 17 rows are conditional (transitively) on the Q64/Q72 selection. The
   only conditional selections among them are Q73 and Q77 (refinements of orbit 1) and Q82 ((4,2,2,0) on orbit 1).
   Every test of c, T and the source pole structure was run on orbit 1. The one exception is Q82's census:
   (4,2,2,0) holds on 272 of 768 classes.
5. **Coverage.** 52 of the 8 × 18 = 144 datum × premise cells have been tested, 46 with a decisive (non-support)
   verdict, and 92 never. For the P2.3 principles:

| Principle | Tested on | Never tested on |
|---|---|---|
| maximum entropy rate (no reference potential) | none (0/8) | all eight data |
| minimal description length | none (0/8) | all eight data |
| KMS / detailed balance | clock (excluded: holonomy exp(2πi·48/φ²) ≠ 1, so the H64/24 semigroup is not stochastic); time generator (free: every dt ≤ 1/13 on the Track M heat bath, Q126) | dictionary, lift, chronology, transport, c, source weights |
| time-reversal covariance | dictionary, lift, chronology, source weights | transport, c, clock, time generator |
| A5 × ⟨I,R,S⟩ covariance | dictionary, lift, c, source weights | chronology, transport, clock, time generator |
| golden-holonomy / unitary holonomy | lift, transport, clock | dictionary, chronology, c, source weights, time generator |

The weighted form of maximum entropy, the Doob / large-deviation limit, *was* tested (Q65; it selects orbit X with
16 tied lifts). The pure entropy-rate principle, with no potential, never was.

**(v) New: the first never-tested combination, decided (exact).** Item 4 shows that every source-weight result was
computed on orbit 1 only. Take the 2026-11-10 quartet source weights tr(P_λ U_h P_s U_hᵀ) on the branches of
H + c·Abar, with Q pulled back through the dictionary exactly as in Q82, and evaluate them on the other two
conditionally selected orbits. The pole data (a₂, a₄, s, q) are constant on each orbit, and the P3 weight splits as
2 ± (t − 2s)/√(2q − s²).

| Dictionary orbit (selected by) | Poles: P5 · P3 pair · dark | P3 split | Weights |
|---|---|---|---|
| orbit 1 (likelihood; bridge; time reversal + bridge) | 16 + 4c/3 · 18 + (3/2 ± 3/20)c · 16 + 3c/2 | t − 2s = 0 on 8/8 | **(4,2,2,0)** |
| orbit 3 (n-step conditioning, n = 3..11) | 16 + 21c/10 · 18 + (3/2 ± √37/20)c · 16 + 13c/15 | t − 2s = ±6/5 (4 classes each) | (4, 2 ± 12/√37, 2 ∓ 12/√37, 0) ≈ (4, 3.9728, 0.0272, 0) |
| orbit X (n ≥ 12 and the Doob limit) | 16 + 47c/30 · 18 + (3/2 ± √29/20)c · 16 + c | t − 2s = ±2/5 (4 classes each) | (4, 2 ± 4/√29, 2 ∓ 4/√29, 0) ≈ (4, 2.7428, 1.2572, 0) |

H is scalar on every Walsh block (Q82 2a), so these weights do not depend on c. **For every c > 0, (4,2,2,0) holds on
orbit 1 and on none of the 16 classes of orbits 3 and X.** The three conditional selections are therefore not
equivalent downstream. The archived (4,2,2,0) follows from the conditioned chronology only under the bridge / one-step
premise. Under n-step conditioning (n ≥ 3) or the Doob limit it is false, exactly. Read the other way: if (4,2,2,0) is
granted, it is a second premise, independent of the uniform-marginal one, that picks orbit 1 among the three.

How it was certified: Part E executes the archived Q65 and Q82 certificates unmodified, and their own internal checks
pass. It checks that both index the same 768 A5 classes, with Q65's orbit 1 equal to Q82's selected orbit as a key
control. It then intersects Q65's exact orbit sets O1, O3, X with Q82's exact (4,2,2,0) census (272 classes) and
reads Q82's exact rational branch data. No new operator is built.

## Proof / construction

`certificate.py`, run from this folder, re-derives every number above from `ledger.toml`, the shared registry and the
shared log (all read-only):

- Part A checks the vocabulary: every cell has a datum, a non-empty premise set, a verdict and a note, and a value
  exactly when the verdict selects or narrows.
- Part B checks provenance: every cited check id resolves in `research_archive/cathedral_arf_runner/registry.toml` and
  its script exists. It prints each script's sha256 as a drift record. Drift does not fail the check, so a repair
  elsewhere in the archive cannot turn team CI red.
- Part C checks completeness: it scans the log headings for Gate A tags and Q-numbers in [58, 127], and checks that
  every row's Q-numbers occur in a heading. Adjacent rows with no heading are anchored to `docs/RESEARCH_STATE.md`.
- Part D does the classification: the coverage matrix (printed), the never-tested cells, the per-datum status, the
  conditional selections grouped by value (`refines` marks a refinement, not a disagreement), the P2.3 coverage, and
  the dependency closure of `conditional_on` from Q64/Q72.

- Part E is part (v). It runs the archived Q65 and Q82 certificates unmodified through `runpy` from the repository
  root, then intersects their class sets. That takes about 27 s in the sandbox.

Every number stated here is asserted, and the certificate exits non-zero if any of them changes.
`python certificate.py --rerun` additionally re-executes all 66 cited certificates. That is how `RERUN.md` was produced
(through an equivalent parallel runner in a separate worktree, so nothing outside `claude_team/` was touched).

## Scope (the hypotheses this holds under)

- This classifies the **record**. A verdict "free" means free under the premise as the cited entry states and reads it.
  It is not a proof that every formulation of that premise is free.
- Mapping each entry to the 18 premise families is a reading. It is recorded per cell, with the entry's own words as
  the note, so the red team can dispute any single cell. Cells whose source result is float64 say so in the note (Q73
  part 3, Q85 parts 2–3).
- "Never tested" means no cell in this ledger. The ledger covers Q58–Q127 plus the four adjacent rows. A test outside
  that range and outside those rows (for example in pre-2026-11-10 material) could cover a cell that is listed here as
  never tested.
- Parts i–iv make no new statement about any operator. Part v is exact, but only for the archived constructions it
  reads: the 2026-11-10 quartet-source definition with Q pulled back through the dictionary as in Q82, and the Q65
  orbit selections (n-step conditioning, n ≤ 30, and the Doob limit). Nothing here bears on whether Gate A is open or
  closed.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| RESEARCH_LOG Gate A entries Q58–Q127 (35 rows, `ledger.toml`) | the whole Gate A line | as recorded per row (CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING, several conditional) | yes: 66/66 certificates re-run in the sandbox, exit 0 (`RERUN.md`) |
| `docs/RESEARCH_STATE.md` §3 Chronology, §4 Conditional constructions | summaries of the same | as recorded | read only |
| Q11–Q12 signed dictionaries (`research_archive/2026-11-10_signed_*`) | A5 classes of D | THEOREM + obstruction to uniqueness | yes (sandbox, exit 0) |
| 2026-11-24 golden-clock probability obstruction | KMS on the clock semigroup | THEOREM + obstruction | yes (sandbox, exit 0) |
| Q164–Q167 (Claude, Gate E) | KMS of the hidden transfer | Gate E, not a Gate A datum | not used |
| `claude_team/` | no earlier P2 result | — | — |

No earlier ledger, coverage table or premise census of Gate A exists in the archive. A search for "entropy rate",
"MaxEnt", "Parry", "description length", "MDL" and "Kolmogorov" in the log, the state document and the archive's .md and
.py files found no Gate A use.

## What stays open

- **P2.2.** The ledger fixes the shape of the moduli space M. It is a discrete branch, the dictionary orbit (1, 3 or X,
  according to which conditioning premise is adopted), with σ₁ on orbit 1 and 16 tied lifts on X. Over it lie
  continuous or discrete moduli that no tested premise fixes: c ∈ (0, ∞), the transport T, the branch n ∈ ℤ of the base
  time generator, and the kinetic scale. Constructing and certifying M is P2.2.
- Part (v) settles the source weights on orbits 3 and X: (4,2,2,0) fails on both. Still never tested on those branches:
  c, the transport T and the pole structure beyond the weights. The c-blindness of the weights holds on every class
  (Q82 2a).
- The 4 + 4 sign split of t − 2s on orbits 3 and X has not been identified with the forward/reverse chronology (R).
  That is a one-line check against Q72's R action.
- MDL and maximum entropy rate (P2.3) have never been applied to any datum. KMS has never been applied to the history
  chain itself.
- The ledger records archived verdicts only. Part (v) adds the cell "dictionary × (large deviation + pole data):
  excluded" once it is reviewed.
