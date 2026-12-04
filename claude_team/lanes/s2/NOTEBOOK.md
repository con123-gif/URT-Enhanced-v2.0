# S2 — P2, primitive selection (gate A)

## RESUME HERE
- Current target: P2.2 → P2.3. Does "symmetry first, then likelihood" also pick the dictionary? Then certify 𝒯, ℤ_n
  and κ, and state acceptance (b). M = ⊔_b {b} × Σ_b × C_b × 𝒯 × ℤ_n × κ over B = {1, 3, 5, X}; B, C_b and Σ_b are
  now certified.
- Last completed step: Σ_b classified on all four branches (`s2.gate_a_lift_fibre`, sandbox exit 0 in 19 s; a negative
  control with a wrong λ_X exits 1). P2.1 erratum 1 applied (`ledger.toml` 80 cells, `s2.gate_a_ledger` pass 33 s).
  - Σ₁ = Σ₃ = {σ₁} under every archived principle that names a finite set. U_h-support is empty on orbit 3 (Q62 C3).
  - Σ₅ = {σ₁} under Lik, C3 and Fix-then-Lik. Lik includes the posterior completion of the evidence that selects
    orbit 5. Only Q64's dead-end Lin dissents: λ_D ∈ {0xffee77ff, 0xbbffffdd}, not ⟨I,R,S⟩-fixed.
  - Σ_X is 16 lifts under Lik, Lin, Lik ∧ Lin and Q73's carrier-pinched bridge, and ∅ under every other conjunction.
    The tie sits on 4 rank-1 blocks (identical rows or columns), where every symmetric per-block functional is blind.
  - Fix-then-Lik (= Fix-then-Lin) names one lift on every branch: σ₁ on 1, 3, 5 and 0x66999966 on X, at 1/400 of the
    maximum likelihood there. It is not in the record, and the order matters (Lik ∧ Fix = ∅ on X).
- Open uncertainty: "Fix first" is a named composite, not derived. Does Q24 (A5 × ⟨I,R,S⟩ is the exact symmetry
  group of the action) force the lift to be ⟨I,R,S⟩-fixed, or only covariant? B still counts recorded premises only.
- Pending jobs: none.
- Next:
  1. Over all 768 classes, compute max_{σ ∈ Fix} L(D, σ) under three normalisations: Q64 cond (rowwise), the Q65
     bridge (t² / (1−t)² per block, integer-sqrt bounds as in Q65) and the Q65 evidence. Record which Q24 orbit wins
     under each. Exact; reuse `fscore` from `results/2026-12-04_s2_gate_a_lift_fibre/certificate.py` and Q64's `SH`.
  2. Then certify 𝒯, ℤ_n and κ the way C_b was certified, and state acceptance (b).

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
- P2.3, "c at a collision of source-carrying poles". On orbit 1 this has no solution, which is exact from the c-fibre.
  It is a cheap "X does not select on the bridge branch" theorem, and off the bridge it gives irrational, branch-specific
  values.
- What sits at the gap wall differs by branch. On orbits 1 and X the parity line meets a Walsh-4 eigenvalue 2/3 of
  multiplicity 1. That is Q85's "Walsh-4 bottom", and it is an A5-singlet if A5 preserves Walsh blocks (not yet
  checked). On orbit 3 it meets the dark quartet (13/15, multiplicity 4). Find a native operator that tells the two
  apart.

## Log

### 2026-12-04 11:37 UTC — s2 — P2.2 — CLASSIFICATION — Gate A lift fibre Σ_b on B = {1, 3, 5, X}; P2.1 erratum 1 applied
- Task: P2.2, continued (RESUME HERE steps 1 and 2), read as follows. Apply erratum 1 to the ledger. Then classify Σ_b
  exactly under every archived lift principle, all their conjunctions and the constrained composites. The scope was
  widened from Σ₅ to all four branches because the per-block reduction makes it cheap.
- Statement:
  - Five archived principles: Lik (Q64 raw/cond, Q65 L_n, Doob, bridge, Bayes mode, and the admissibility-as-data
    posterior mode), Lin (Q64), C3 and Fix (Q61), U (Q62). All 31 conjunctions are exact on all 32 classes; the
    table is in RESULT.md (ii). Orbits 1 and 3 give σ₁ (or ∅ with U on orbit 3). Orbit 5 gives σ₁, except Lin, which
    gives λ_D. Orbit X gives 16 (Lik, Lin, Lik ∧ Lin) or ∅ (everything else).
  - Theorem, all 768 classes: Lik ties = rank-1 blocks. On X the four tied blocks have identical rows or columns, so
    every symmetric per-block functional ties there. The unique Lik lift exists on 88 classes, and it is σ₁ exactly on
    orbits 1, 3 and 5.
  - Composites: the carrier-pinched bridge (Q73 Part 4, per class) leaves 16 on X. Fix-then-Lik = Fix-then-Lin gives
    σ₁ on 1, 3, 5 and 0x66999966 on X (margin 36/25, likelihood 1/400 of the maximum).
- Evidence: `s2.gate_a_lift_fibre`, executed in the sandbox (exit 0, 19 s; `team_ci.py run --only` pass, 16.9 s;
  negative control exits 1). `s2.gate_a_ledger` re-run after the erratum: pass, 33 s, 80 cells. `infra.team_structure`
  pass. CI: run 47326860525 (`39ae716`), overall PASS; `s2.gate_a_lift_fibre` 15.5 s, `s2.gate_a_ledger` 26.5 s,
  `s2.gate_a_c_fibre` 27.0 s, all pass.
- Dead ends:
  - On X, don't retry intersections of archived principles (all 16 or ∅), the carrier-pinched bridge (16) or
    cycle-type extremes (2 or 4 lifts each).
  - Any symmetric per-block functional of S_D is blind on X's rank-1 blocks. A tie-breaker must couple blocks.
- Next: run symmetry-first likelihood on the dictionary (RESUME HERE, step 1).

### 2026-12-04 10:36 UTC — s2 — P2.2 — CLASSIFICATION — Gate A moduli space: base B = {1,3,5,X} and the coefficient fibre on every branch
- Task: P2.2, read as follows. Write M_SPEC, then certify every factor that can be certified this session. The base
  and the c-fibre came first, starting from RESUME HERE's step: Q85(4) on the other branches.
- Statement:
  - (i) The recorded premises select four Q24 orbits: 1, 3, 5 and X. Orbit 5 comes from Q65's "admissibility as
    data", and P2.1 missed it.
  - (ii) K_c w₆₃ = c w₆₃ on all 768 classes. This is Q86 Part 3, re-derived; it is not new.
  - (iii) Exact Walsh-block characteristic polynomials of Abar_Q on orbits 1, 3, 5 and X, with factors of degree ≤ 2,
    constant on each orbit.
  - (iv) gap(K_c) = c up to 48 (orbits 1, X), up to 120 (orbit 3), and for all c (orbit 5).
  - (iv) Quartet pole collisions. Source-carrying: none on orbit 1; 40/(12±√37) on orbit 3; 120/(56±3√37) on orbit 5;
    120/(4+3√29) on orbit X. Dark: 40/3 on orbit 1; 240+40√37 on orbit 5.
  - (iv) Weights: (4,2,2,0) on orbit 1 only. On orbit 5 they are (4, 2±12/√37, 2∓12/√37, 0).
  - (iv) The P3 split is the S-character of ⟨I,R,S⟩, not R.
- Evidence: `s2.gate_a_c_fibre`, executed in the sandbox (exit 0, 37 s; `team_ci.py run --only` pass, 38 s). It
  executes the archived Q65 (with Q64 inside) and Q82 certificates unmodified. CI: see the final message for this
  commit.
- Dead ends:
  - "c = parity-history mass" cannot select a branch. It holds on every class.
  - On the Q chronology, a source-pole collision cannot fix c on orbit 1.
  - The sign split is not R. Don't re-test R as its origin.
- Next: update the P2.1 ledger for erratum 1, then classify Σ₅ exactly (RESUME HERE).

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
