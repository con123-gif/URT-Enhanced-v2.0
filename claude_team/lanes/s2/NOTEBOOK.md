# S2 — P2, primitive selection (gate A)

## RESUME HERE
- Current target: P2.2 — construct the moduli space M of Gate A choices explicitly and certify it. The ledger fixes
  its shape. There is a discrete dictionary branch: orbit 1, 3 or X, according to the conditioning premise. Over it
  lie σ₁ on orbit 1 (16 tied lifts on X), c ∈ (0, ∞), the transport T, the branch n ∈ ℤ of the base time generator
  and the kinetic scale.
- Last completed step: P2.1 delivered — `claude_team/results/2026-12-04_s2_gate_a_ledger/` (check `s2.gate_a_ledger`;
  39 rows, 79 cells, 66/66 archived certificates re-run exit 0). New in part (v): (4,2,2,0) holds on orbit 1 only.
  Orbit 3 gives (4, 2±12/√37, 2∓12/√37, 0) and orbit X gives (4, 2±4/√29, 2∓4/√29, 0), for every c.
- Open uncertainty: the mapping of each cell to a premise family is a reading, open to red-team dispute.
  "Never tested" is relative to Q58–Q127 plus the 4 adjacent rows. The 4 + 4 sign split of t − 2s on orbits 3 and X
  has not yet been matched to R (forward/reverse).
- Pending jobs: none.
- Next: write `M_SPEC` for P2.2 as a product over the three dictionary branches, and certify the downstream data
  on each branch. First step: run Q85(4)'s orbit-1 parity-mass and branch-crossing computation (gap(K_c) = c for
  c ≤ 48, crossing at c = 40/3) on orbits 3 and X, by executing Q85's machinery on O3 and X from Q65, the way
  Part E does. That decides whether "c = parity-history mass" is branch-independent.

## Ideas
- P2.3, maximum entropy rate with no potential. On the Q68 bridge polytope the entropy rate is
  h = (1/32) Σ_x H₂(t_x). It is strictly concave, so it is maximised only at t ≡ 1/2, which is Q itself and blind to
  the dictionary, and it vanishes exactly at the 2³² lift vertices. So it selects no dictionary and is the
  anti-selector of lifts. This is a cheap exact "X does not select" theorem.
- P2.3, principal branch / minimal norm. ‖L_n‖_F² = 2 ln²(π/e) + 2(2π/φ² + 2πn)² is minimised only at n = 0, because
  2π/φ² < π. That picks the base branch (the golden angle) and says nothing about Q, which has no logarithm (Q59).
- P2.3, MDL. It needs a fixed description language first. The natural one is "lifts induced by signed digit
  permutations", which gives {σ₀, σ₁} (Q62 C2). Pose it precisely before testing.
- P2.3, KMS on the history chain. The only stochastic history generator is −Hbits (the reversible pair-flip chain,
  2026-11-24). Gibbs states e^{−β(H + c·Abar)} see only βc on the parity mode, so expect a scale obstruction:
  KMS cannot fix c apart from β. Check it.
- Part (v) makes (4,2,2,0) a second premise for orbit 1, independent of the uniform-marginal one. Is there a native
  reason for (4,2,2,0) that does not presuppose the dictionary? The Q83 clock congruence and the Q115 four-pole
  structure are the candidates.

## Log

### 2026-12-04 09:38 UTC — s2 — P2.1 — CLASSIFICATION + THEOREM — Gate A ledger; (4,2,2,0) only on the bridge orbit
- Task: P2.1 as written. Ledger every Gate A line Q58–Q127 as datum × premise set × verdict × certificate, and find
  the premise combinations never tested. Reading: 8 data (dictionary, lift, chronology, transport, c, source weights,
  clock, time generator) × 18 premise families, which include the six P2.3 principles. Verdicts are copied at the
  log's stated strength.
- Statement:
  - Record: 0/79 cells select any datum unconditionally. c, the transport T and the time generator are never
    selected. Every conditional lift selection is σ₁. The dictionary gets three incompatible conditional values,
    orbit 1 / 3 / X (Q64/Q65/Q72 vs Q65). 52 of 144 cells have been tested. MDL and maximum entropy rate apply to
    0/8 data, KMS to 2/8.
  - New, exact: (4,2,2,0) holds on orbit 1 and on 0/16 classes of orbits 3 and X. There the weights are
    (4, 2±12/√37, 2∓12/√37, 0) and (4, 2±4/√29, 2∓4/√29, 0), for every c > 0.
- Evidence: `s2.gate_a_ledger`. Executed in the sandbox: exit 0 in 27 s. All 66 cited archived certificates were re-run
  in the sandbox, 66/66 exit 0 (`RERUN.md`). CI run 47308576723 (`c4f6e9d`): `s2.gate_a_ledger` pass in 32 s, but
  overall FAIL. The cause was mine: `infra.team_structure` rejects gating checks with timeout_seconds > 300, and I had
  set 420. Fixed in one follow-up commit (300 s).
- Dead ends: none new. Before committing, run `team_ci.py run` for `infra.team_structure` as well as your own check.
  Don't treat the Q77 "forward chronology" pick as a fourth dictionary value; it refines orbit 1.
- Next: P2.2. Run Q85's c-structure (parity mass, branch crossing at c = 40/3) on orbits 3 and X, then write M_SPEC.
