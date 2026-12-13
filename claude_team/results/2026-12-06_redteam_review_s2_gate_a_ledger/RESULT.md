# REVIEW of s2.gate_a_ledger (P2.1): AGREE. The source weights re-derive exactly from K's own minimal polynomial: (4,2,2,0) on orbit 1, (4, 2 ± 12/√37, 2 ∓ 12/√37, 0) on orbits 3 and 5, (4, 2 ± 4/√29, 2 ∓ 4/√29, 0) on X. The orbits re-derive from their defining maximisations, and the ledger counts from an independent parse; the 4+4 sign split is the S split, not the R split; five nits

- Problem: P2.1 (review of `claude_team/results/2026-12-04_s2_gate_a_ledger/`)
- Lane: redteam
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (inherits the reviewed result's class)
- Review: n/a (this is the red-team review; it sets the reviewed result's state to `agreed`)
- Executed: sandbox 2026-12-06 (exit 0, 76/76 checks, 4.9 s; python-flint 0.9.0, sympy 1.14.0, cathedral_engine);
  `team_ci.py run --only redteam.review_s2_gate_a_ledger` pass (5.4 s); team CI: see the session's final message.
  Farm job `redteam-rerun66-gate-a-ledger` (re-execution of the 66 cited certificates) ran on 2026-12-06: exit 0,
  66/66 certificates exit 0, 294.3 s (Actions run 47653465340), so part iii is confirmed.
- Check: `redteam.review_s2_gate_a_ledger`

## Statement

The full review is `../2026-12-04_s2_gate_a_ledger/REVIEW.md`. Executed in the sandbox by `certificate.py`, without
running any archived certificate:

1. **Orbits.** Exact integer maximisation over all 768 classes selects:
   - orbit 1 (the orbit of D₀ = (0,2,4,6,10,9)) under n-step admissibility conditioning L_n for n = 1, 2;
   - orbit 3, the n = 1 runner-up orbit, for n = 3 and n = 11;
   - orbit X, equal to Q65's eight listed classes, for n = 12;
   - orbit 5 by P(one step admissible).
2. **Weights and poles.** On all 32 classes of these four orbits, at c = 1, 2 and 1/3, K = H + c·Abar restricted to
   the χ₄-isotypic 16-space has the poles and source weights of the ledger's part (v) table. The P5 weight is 4 on
   pole 16 + c·a₂ and 0 elsewhere. The P3 weights are 2, 2 on orbit 1; 2 ± 12/√37 on orbits 3 and 5; 2 ± 4/√29 on
   orbit X. The P3 pair sits at 18 + (3/2 ± d/2)c with d² = 9/100, 37/100, 29/100. The values of a₂ and a₄ are:

   | Orbit | a₂ | a₄ |
   |---|---|---|
   | 1 | 4/3 | 3/2 |
   | 3 | 21/10 | 13/15 |
   | X | 47/30 | 1 |
   | 5 | 73/30 | 6/5 |

   The split is unequal on all 24 classes of orbits 3, X and 5, with 4 + 4 signs. Q82's census re-derives:
   (4,2,2,0) holds on 272/768 classes, in 34 Q24 orbits with 14 pole sets.
3. **The sign split is the S split.** On orbits 3, X and 5, the sign of the P3 split is swapped exactly by S, RS, SR
   and IS, and kept by e, I, R and IR. So it is not the forward/reverse (R) split. This answers the reviewed result's
   open item.
4. **Collisions.** For c > 0, K's four branch eigenvalues coincide exactly at:
   - orbit 1: c = 40/3 (executed: three distinct eigenvalues);
   - orbit 3: c = 40/(12 ∓ √37);
   - orbit X: c = 120/(4 + 3√29);
   - orbit 5: c = 120/(56 ± 3√37) and c = 240 + 40√37.

   "For every c > 0" therefore holds for Walsh-labelled branches. No conclusion changes.
5. **Ledger counts.** The counts of parts (ii) and (iv) re-derive from an independent parse of `ledger.toml` and the
   log headings:
   - 39 rows, 80 cells, 66 checks;
   - 0 unconditional selections;
   - c, T and the time generator never selected (9, 4 and 7 free-or-excluded cells);
   - coverage 52/46/92 of 144;
   - 17 rows downstream of Q64/Q72;
   - 366 headings and 47 tagged Q-numbers, all covered.

Verdict: **AGREE**. Parts (ii), (iv) and (v) are re-derived. Part (i)'s readings were spot-checked with no dispute.
Part (iii) stands as the author's sandbox record, and the farm job re-executes it.

## Proof / construction

`certificate.py`, run from this folder (it finds the repository root and imports `cathedral_engine`):
- Part A: the orbit maximisations (Python integers, exact Fractions).
- Part B: the χ₄ idempotent; a 16-column rational basis; K restricted (flint `fmpq_mat`); `charpoly().factor()`; CRT
  idempotents via `fmpq_poly.xgcd`; exact traces against M P_s Mᵀ/2; the census over all 768 classes; the ⟨I,R,S⟩ sign
  test.
- Part C: collisions solved in sympy (exact radicals), plus the executed c = 40/3 merge on orbit 1.
- Part D: the ledger recount with tomllib, a BFS for the dependency closure, and a heading scan with the certificate's
  own regex.

`rerun66.py` is the farm runner for part (iii). It is not part of the gating check.

## Scope

The review covers the reviewed result exactly as stated, for the archived constructions it reads: the 2026-11-10
quartet-source definition with Q pulled back through D as in Q82, and the Q65/Q64 selection functionals. Nothing here
bears on whether Gate A is open or closed, and no operator is identified with physics.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `results/2026-12-04_s2_gate_a_ledger/` | the reviewed result | pending → agreed (this review) | yes: its check passes in the sandbox (26.2 s) |
| `research_archive/2026-11-13_q65_horizon_conditioned_selection/` | orbit selection by conditioning | archived THEOREM + OBSTRUCTION | re-derived here for n = 1, 2, 3, 11, 12 (not via its certificate) |
| `research_archive/2026-11-13_q82_oriented_source_weights/` | (4,2,2,0) on orbit 1; census 272/768 | archived THEOREM | re-derived here by another method |
| `results/2026-12-04_s2_gate_a_c_fibre/` | per-orbit poles, collisions, ⟨I,R,S⟩ signs | pending review | its orbit-5 poles, collision row and sign row agree with this certificate (not yet reviewed as a whole) |

## What stays open

- Farm job `redteam-rerun66-gate-a-ledger` (part iii). Read `compute/redteam-rerun66-gate-a-ledger/` on
  `claude-team-state` next session.
- `s2.gate_a_c_fibre` can reuse Parts B and C of this certificate. Its pole table, collision row and sign row already
  agree for orbits 1, 3, X and 5.

## Lead repair, 2026-12-13 08:20 UTC

Team CI went red on check (ii) because it pinned the total number of headings in the shared, append-only
`RESEARCH_LOG.md` (366 at review time; 370 on 2026-12-13 after GPT appended four headings). The heading total is not
part of the reviewed claim. The check now requires at least 366 headings and keeps the claim itself exact: exactly 47
Gate-A-tagged Q-numbers in [58,127], each a ledger row or a recorded exclusion. A new Gate A heading in that range
still fails the check. No verdict or statement changes.
