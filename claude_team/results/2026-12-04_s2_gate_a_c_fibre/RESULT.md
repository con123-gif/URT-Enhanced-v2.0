# Gate A moduli space, coefficient fibre: four recorded dictionary branches (orbits 1, 3, 5, X), not three. Over each, the c-line (0, ∞) carries an exact, branch-specific wall set. The bridge branch (orbit 1) is the only one with no collision of source-carrying poles at any c > 0.

- Problem: P2.2
- Lane: s2
- Type: CLASSIFICATION (the coefficient fibre over each recorded dictionary branch, and the base itself) + a correction to P2.1
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Conditional only on the archived constructions it
  reads: K_c = H + c·Abar_Q(D) (the 2026-11-10 construction, as in Q82/Q85), the native sources G_s = U_h P_s U_hᵀ, and
  the Q64/Q65 orbit selections.
- Review: pending
- Executed: sandbox 2026-12-04, `certificate.py` exit 0 in 37 s (Part A executes the archived Q65 certificate, which
  re-executes Q64, and the archived Q82 certificate, all unmodified); team CI: pending
- Check: `s2.gate_a_c_fibre`

## Statement

**(0) The object (M_SPEC).** P2.2 asks for the moduli space M of Gate A choices. Read from the P2.1 ledger, M fibres over
the dictionary branch:

  M = ⊔_{b ∈ B} {b} × Σ_b × C_b × 𝒯 × ℤ_n × ℝ_{>0,κ}

| Factor | What it is | Status here |
|---|---|---|
| B | the dictionary orbits that some recorded premise selects | **certified (Part A)**: B = {1, 3, 5, X}, each one Q24 ⟨I,R,S⟩ orbit of 8 A5 classes |
| Σ_b | the lift over branch b | cited here: σ₁ on orbits 1 and 3 (Q64, Q65); 16 tied lifts on X (Q65); on orbit 5 "admissibility as data" selects no lift, the raw likelihood gives σ₁, the linear Q3 overlap gives two non-C3 lifts (Q64). **Since certified** in `results/2026-12-04_s2_gate_a_lift_fibre/` (`s2.gate_a_lift_fibre`) |
| C_b | the coefficient c ∈ (0, ∞) of K_c = H + c·Abar_Q(D) over branch b | **certified (Parts C, D)**: exact spectrum as lines in c, gap, walls, weights |
| 𝒯 | the clock transport T | cited: never selected (P2.1 ledger: gauge covariance, 24-periodicity, Q56 bounds, unitary connection) |
| ℤ_n | the branch n of the base time generator L_n | cited: free (Q59; Q has no logarithm) |
| ℝ_{>0,κ} | the kinetic scale | cited: free (P2.1 ledger) |

This session certifies B and every fibre C_b. The other factors are cited at the strength of the P2.1 ledger. They are
not re-derived here, and acceptance (b), every point of M satisfying every native constraint, is not claimed.

**(i) The base has four branches (correction to P2.1).** Executing the archived certificates, these premises each
select exactly one Q24 orbit:

| Orbit | Selected by (archived, executed in Part A) |
|---|---|
| 1 | Q64 conditioned likelihood; Q65 horizon n = 1, 2; Q65 one-step Bayes marginal and mode; Q65 uniform-marginal bridge |
| 3 | Q65 n-step admissibility conditioning, n = 3..11 |
| 5 | Q65 admissibility treated as data (P(one step admissible), P(admissible and reversible)); Q64 unconditioned linear Q3 overlap |
| X | Q65 n = 12..30 and the Doob limit |

Q64's unconditioned raw likelihood ties orbits 3 and 5. The log records the two Q64 orbit-5 maxima as non-selections
("do not retry them as the principle"). It states the Q65 orbit-5 maximum as a result. The P2.1 ledger lists only
orbits 1, 3 and X, so it is missing the Q65 orbit-5 cell (see the erratum below).

**(ii) The parity mass is class-independent (prior work, re-derived).** On every one of the 768 classes,
K_c w₆₃ = c·w₆₃: Q w₆₃ = Qᵀ w₆₃ = 0 because the URT successors 2h, 2h+1 (and the predecessors h, h+32) have opposite
parity, every dictionary class and every A5 code permutation maps w₆₃ to ±w₆₃, and H w₆₃ = 0. This is Q86 Part 3 at
n = 1. It is re-checked here, step by step and directly on all 768 classes, because the fibre is built on it. So
"c = parity-history mass" holds in every dictionary and cannot distinguish the branches.

**(iii) The exact spectrum on each branch (new for orbits 3, 5 and X).** Abar_Q(D) preserves every Walsh block, and H is
the scalar 2k(6−k) on Walsh block k. So the spectrum of K_c is the union of the lines 2k(6−k) + c·λ over the eigenvalues
λ of Abar on each block. The characteristic polynomials are exact, factor over ℚ into factors of degree ≤ 2, and are
constant on each orbit (32 classes computed):

| Walsh k (dim, H) | orbit 1 | orbit 3 | orbit 5 | orbit X |
|---|---|---|---|---|
| 0 (1, 0) | 0 | 0 | 0 | 0 |
| 1 (6, 10) | (180x²−660x+601)³ | (36x²−132x+101)³ | (36x²−132x+101)³ | (180x²−660x+601)³ |
| 2 (15, 16) | 3, (4/3)⁴, (29/15)⁵, (7/5)⁵ | 29/15, (21/10)⁴, (9/5)⁵, (17/15)⁵ | 29/15, (73/30)⁴, (23/15)⁵, (17/15)⁵ | 7/5, (47/30)⁴, (9/5)⁵, (5/3)⁵ |
| 3 (20, 18) | (33/20)⁴, (27/20)⁴, (47/30)⁶, (43/30)⁶ | (400x²−1200x+863)⁴, (900x²−2700x+1973)⁶ | same as orbit 3 | (400x²−1200x+871)⁴, (47/30)⁶, (43/30)⁶ |
| 4 (15, 16) | 2/3, (3/2)⁴, (22/15)⁵, (6/5)⁵ | 6/5, (13/15)⁴, (8/5)⁵, (22/15)⁵ | (8/5)⁵, (6/5)¹⁰ | 2/3, 1⁴, (8/5)⁵, (22/15)⁵ |
| 5 (6, 10) | (180x²−420x+241)³ | same | same | same |
| 6 (1, 0) | 1 | 1 | 1 | 1 |

**(iv) The coefficient fibre C_b (new for orbits 3, 5 and X; orbit 1 reproduces Q85 Part 4).**

| | orbit 1 | orbit 3 | orbit 5 | orbit X |
|---|---|---|---|---|
| min Abar on Walsh 4 | 2/3 | 13/15 | 6/5 | 2/3 |
| gap(K_c) | c for c ≤ 48; 16 + 2c/3 beyond | c for c ≤ 120; 16 + 13c/15 beyond | **c for every c > 0** | c for c ≤ 48; 16 + 2c/3 beyond |
| quartet poles P5 · P3± · dark | 16 + 4c/3 · 18 + (27/20, 33/20)c · 16 + 3c/2 | 16 + 21c/10 · 18 + (3/2 ± √37/20)c · 16 + 13c/15 | 16 + 73c/30 · 18 + (3/2 ± √37/20)c · 16 + 6c/5 | 16 + 47c/30 · 18 + (3/2 ± √29/20)c · 16 + c |
| collisions of source-carrying poles (double pole of G₃ + G₅) | **none** | P5 = P3∓ at c = 40/(12 ± √37) ≈ 2.2121, 6.7599 | P5 = P3∓ at c = 120/(56 ± 3√37) ≈ 1.6162, 3.1787 | P5 = P3− at c = 120/(4 + 3√29) ≈ 5.9537 |
| dark-branch collisions (no source weight) | P3− = dark at c = 40/3 | none | P3− = dark at c = 240 + 40√37 ≈ 483.31 | none |
| source weights (c-blind) | (4, 2, 2, 0) on 8/8 | (4, 2 ± 12/√37, 2 ∓ 12/√37, 0) | (4, 2 ± 12/√37, 2 ∓ 12/√37, 0) | (4, 2 ± 4/√29, 2 ∓ 4/√29, 0) |
| sign of the P3 split under ⟨I,R,S⟩ | no split | S, RS, SR, IS swap the two P3 weights; e, I, R, IR keep them | same | same |

In every row, the gap wall is where the bottom of Walsh 4 meets the parity line. On every branch, every other block lies
strictly above 1, so its line never meets the parity line c. The four quartet lines are the only spectrum either
archived source sees: G₅ lies in the rank-4 Walsh-2 quartet block, where Abar is the scalar a₂, and G₃ lies in the rank-8
Walsh-3 block, whose 2 × 2 multiplicity matrix has eigenvalues μ± (Q82). The certificate checks every pole slope against
the independently computed block spectra.

**(v) What the fibre says.**
1. **c is the parity-history mass on every branch**, exactly, for c up to the branch's gap wall: 48 on orbits 1 and X,
   120 on orbit 3, and every c > 0 on orbit 5. The interpretation holds on every branch; its range does not.
2. **The distinguished values of c are branch-specific.** The wall sets are W₁ = {40/3, 48},
   W₃ = {40/(12+√37), 40/(12−√37), 120}, W₅ = {120/(56+3√37), 120/(56−3√37), 240+40√37} and W_X = {120/(4+3√29), 48}.
   The only value two branches share is the gap wall 48 (orbits 1 and X). No value is shared by all four branches.
3. **On the bridge branch, no source-pole collision can fix c.** On orbit 1 the P5 line stays below the lower P3 line for
   every c > 0 (4/3 < 27/20), and the archived crossing at 40/3 involves the dark branch, which neither source sees. So a
   principle of the form "c sits where two source-carrying poles collide" has no solution on orbit 1. It has two on
   orbits 3 and 5 and one on orbit X, and those values are irrational.
4. **The 4 + 4 split of the P3 weights on orbits 3, 5 and X is the S-character of ⟨I,R,S⟩, not R.** Forward and reverse
   chronology carry the same weights. This settles the open item left by P2.1.

## Erratum to P2.1 (`2026-12-04_s2_gate_a_ledger`, review pending)

1. The ledger's Q65 row lacks the cell "dictionary × likelihood (admissibility treated as data) → orbit 5", which the
   Q65 log entry states: "treating admissibility as data peaks on orbit 5". P2.1 (iv)3 should therefore read: the
   dictionary gets **four** incompatible conditional values, orbits 1, 3, 5 and X. The other P2.1 statements are
   unaffected. The coverage counts don't change, because dictionary × likelihood was already a tested cell.
2. Two of Q64's maxima are recorded in its log entry as dead ends ("do not select"), and the ledger has no cells for
   them. The unconditioned linear Q3 overlap peaks on orbit 5 with the non-C3 lifts 0xffee77ff / 0xbbffffdd. The raw
   likelihood ties orbits 3 and 5 under σ₁. If a reader counts the first as a conditional selection, P2.1's "every
   conditional selection of the lift is σ₁" holds only with that exception.

The P2.1 certificate still describes its ledger as written (79 cells). Updating `ledger.toml` and its asserted counts
is the next step recorded in the s2 notebook. This erratum is also noted at the top of the P2.1 `RESULT.md`.

## Proof / construction

`certificate.py`, run from this folder:

- **Part A (base).** Runs the archived Q65 certificate unmodified through `runpy` (it re-executes Q64, whose own checks
  include "linear Q3 overlap: orbit 5" and "unconditioned likelihood: tie between orbits 3 and 5"), and the archived Q82
  certificate. It then re-reads from their own objects that the four orbits are disjoint, each one Q24 orbit of 8
  classes, with orbit 1 = Q82's selected orbit. It also re-reads each selection: the horizon winners, `top(adm)` and
  `top(ev)` = orbit 5, `top(Z)` and `top(P)` = orbit 1, Q64's `Wl` = orbit 5, and Q64's `Wr` = orbits 3 ∪ 5.
- **Part B (Q86 Part 3, n = 1, re-derived).** Integer checks: Q2·w₆₃ = Q2ᵀ·w₆₃ = 0; each of the 768 classes shifts
  parity by a constant; each of the 60 A5 permutations maps w₆₃ to ±w₆₃; H·w₆₃ = 0; and directly
  240·Abar_Q(D)·w₆₃ = 240·w₆₃ on all 768 classes.
- **Part C (block spectra).** For each of the 32 classes: Abar = A240(code(Q2, D))/240 from Q82's own functions; a check
  that it commutes with every Walsh projector; the exact compression Wₖᵀ·Abar·Wₖ/64 on each block; the characteristic
  polynomial with `python-flint` `fmpq_mat`; and factorisation over ℤ. The certificate asserts that the factorisation is
  constant on each orbit and equals the table above.
- **Part D (fibre).** Exact arithmetic in ℚ(√d), with an exact cross-field sign test for comparing roots from ℚ(√37) and
  ℚ(√13). Block minima are confirmed exactly. The certificate also checks:
  - every block other than Walsh 4 lies strictly above 1;
  - the gap wall is 16/(1 − λ₄);
  - every pole slope appears as a 4-fold block eigenvalue;
  - every positive-c collision of the four quartet lines is found by exact solution;
  - the weights are 2 ± (t − 2s)/√(2q − s²) from Q82's exact data;
  - the sign of t − 2s under each of the eight ⟨I,R,S⟩ operations.

  Every number in (iii)–(v) is asserted, and the certificate exits non-zero if any changes.

## Scope (the hypotheses this holds under)

- The fibre is that of the Q chronology: K_c = H + c·Abar_Q(D), with the primitive two-successor Q pulled through the
  dictionary and A5-twirled, exactly as in Q82 and Q85. Other chronologies give other fibres, and none is covered here:
  the Q72 bridge (c-blind, loses (4,2,2,0), Q85 Part 2) and the clock bridge B^J (c-dependent weights, Q85 Part 3).
- "Wall" means a positive-c collision among the four quartet branches, plus the gap wall. Level crossings among the
  other 48 modes are not listed. Neither archived source sees them, because both sources lie in the quartet isotypic.
- The base B is the set of orbits that a recorded premise selects. A premise outside the record could select another
  orbit. The two Q64 orbit-5 maxima are counted in B's provenance only as the log records them.
- Σ_b, 𝒯, ℤ_n and κ are cited, not certified. No value of c is claimed, and nothing here bears on whether Gate A is open.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| Q85 Part 4 (`research_archive/2026-11-13_q85_chronology_coefficient/`) | orbit 1: Abar > I on Walsh 1, 2, 3, 5; min 2/3 on Walsh 4; gap = c for c ≤ 48; the only crossing is 40/3 | OBSTRUCTION (scoped), exact part | Not re-run separately. Its orbit-1 numbers are reproduced independently in Parts C and D. |
| Q86 Part 3 (`research_archive/2026-11-14_q86_parity_history_energy/`) | Qⁿw₆₃ = 0 = (Qⁿ)ᵀw₆₃; energy 1 for every twirled n-step Dirichlet form, all 768 classes | OBSTRUCTION | Not re-run. Re-derived at n = 1 in Part B. |
| Q82 2a–2c | c-blind weights on all classes; (4,2,2,0) on 272/768 classes; Walsh-block preservation on all classes | THEOREM | yes, executed unmodified (Part A) |
| Q64, Q65 | the orbit selections in (i) | THEOREM under stated principles + OBSTRUCTION | yes, executed unmodified (Part A) |
| P2.1 (`claude_team/results/2026-12-04_s2_gate_a_ledger/`) | Gate A record; source weights on orbits 1, 3, X | pending review | yes. Its Part E table is extended here to orbit 5. |

I searched the log, the state document and the archive for "gap(K", "40/3", "parity-history mass", "orbit 3" and
"orbit 5" together with gap, pole and weight terms. Every gap or crossing computation found is on orbit 1 (Q85, and the
Q86 queue line that quotes it). Nothing computes the spectrum of K_c, its gap or its pole collisions on orbits 3, 5 or X.

## What stays open

- **Fibres Σ_b, 𝒯, ℤ_n and κ.** Certify them the way C_b is certified here, then state acceptance (b): every point of M
  satisfies every native constraint in the ledger.
- **P2.1 ledger update.** Add the Q65 orbit-5 cell (erratum 1), decide how to ledger the two Q64 dead-end maxima
  (erratum 2), and re-assert the counts.
- **P2.3 on M.** With B and C_b explicit, these are now cheap exact tests:
  - "c at a source-pole collision" (no solution on orbit 1, from (v)3);
  - the gap/mass principle (no selection, from (v)1);
  - maximum entropy rate and KMS (notebook Ideas).
- **The orbit-5 lift.** Σ₅ has three different archived answers (no lift, σ₁, two non-C3 lifts). Classifying the lifts
  over orbit 5 is the open piece of the base.
