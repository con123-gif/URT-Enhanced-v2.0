# Lead review of s2.gate_a_c_obstruction: PARTIAL by scope, nothing disputed

- Problem: P2.3 (c slot)
- Lane: lead
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (the reviewed result's class; the review itself is a check)
- Review: n/a (this is the review)
- Review of: `results/2026-12-07_s2_gate_a_c_obstruction/` (verdict and nits in its `REVIEW.md`)
- Executed: sandbox 2026-12-13, `python certificate.py`, 50 checks, exit 0, about 30 s; `team_ci.py run --only lead.review_s2_gate_a_c_obstruction` (see the Lead notebook). Team CI: see the Lead notebook.
- Check: `lead.review_s2_gate_a_c_obstruction`

## Statement

Independently of the author's code (Gram-expanded engine twirl, sympy charpolys, Krylov observed flags, mpmath +
minimal-polynomial deduplication): Lemma 1 holds on all 768 classes, and every entry of Classification 3 on the base
B = {1, 3, 5, X} re-derives exactly (lines 18/18/16/18; crossing pairs 38/36/27/43 at 36/36/27/39 distinct values;
proportional pairs 2/0/0/0; gap kinks 48/120/none/48; observed lines and obs–obs crossings as listed; 40/3, 48, 120 are
crossings of their orbits; Observation 5). Theorem 2's arguments are correct. So on B, for the Q chronology, a spectral
principle of type (M1), (M2) (line-labelled) or (O) selects no c > 0 outside its orbit's finite crossing set.

Not re-derived: Corollary 4's clauses resting on the four constituents (pending review). Three nits; no statement change.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s2.gate_a_c_obstruction` | the reviewed result | pending → partial | Its RESULT read after this certificate ran; its code not run |
| `hidden8.py` (s3) | abar240, S3, S5 | used as named data | Yes (imported) |
| Q65 archived certificate | base orbits | archived | Yes, unmodified |

## What stays open

Corollary 4 (i)–(iii) wait on reviews of c_structure, dark_line_types, sigma_principles, soft_lines_hecke (red team).
