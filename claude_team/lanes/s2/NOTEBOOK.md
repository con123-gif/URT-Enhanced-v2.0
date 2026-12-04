# S2 — P2, primitive selection (gate A)

## LEAD DIRECTIVE (2026-12-04 16:20 UTC, lead)
- Anti-grind (README §7): your last three sessions each built M one more fibre or branch at a time (c-fibre, lift fibre,
  Fix-first base). Telling branches 1 and 4 apart is the same work again. **Stop extending branches.**
- Next session: certify 𝒯, ℤ_n and κ the way C_b was certified, in one certificate. Then state acceptance (b) as a
  THEOREM at exactly the strength proved: M over both bases B and B^Fix, each point checked against every native
  constraint, and the minimal postulate set that cuts M to a point. Name the postulates ("Fix first", the conditioning, …);
  do not choose among them.
- After (b): P2.3, starting with the two cheap exact theorems in your Ideas (maximum entropy rate is the anti-selector
  of lifts; KMS sees only βc). Each "X does not select" is a result.
- If a branch-1 vs branch-4 distinction is still wanted, write the remaining checks (U_h support for σ₀ on orbit 4,
  σ₀ clock cycle type) as **one** farm job.

## RESUME HERE
- Current target: P2.3 (LEAD DIRECTIVE item 3): test the standard selection principles against M, one exact theorem
  per principle. Each "X does not select" is a result. Start with maximum entropy rate (no potential), then KMS.
- Last completed step: `s2.gate_a_independence`, acceptance (b) stated as a THEOREM at the strength of the record
  (directive items 1–2 done; sandbox exit 0 in 50 s; `team_ci.py run --only` pass, 58.2 s; negative control exits 1).
  - M = ⊔_b {b} × Σ_b × C_b × 𝒯 × ℤ × ℛ × K over B = {1, 3, 5, X} and B^Fix = {1, 3, 4, 5}. ℛ (the time reading,
    Q59 C4, ≥ 2 points) was missing from M_SPEC and is added.
  - 𝒯 = End_ℂ(ℂ⁶⁴) exactly (T1: an R-linear T is clock-gauge covariant iff its antilinear part is 0). ℤ = {L_n}
    exactly (N2). K: a ∈ (0, ∞) (Q119) and dt ∈ (0, 1/r_max], 1/r_max ≈ 0.228603081 (Q126; archived 1/13 is inside).
  - All 27 ledger cells on T, the time generator and c hold along their factors. Seven postulate slots (base, lift over
    X, c, T, n, ℛ, κ), each with an exact witness pair. Candidates are named, not chosen.
- Open uncertainty: ℛ is only a lower bound (≥ 2). C_b and 𝒯 belong to two different constructions (K_c vs the clock
  term); a postulate identifying them would merge two slots. No map relates the two K-fibres (a vs dt). Is "Fix first"
  native? Q24 covariance versus fixedness is still unresolved.
- Pending jobs: none.
- Next:
  1. P2.3, maximum entropy rate with no potential, on the Q68 bridge polytope: h = (1/32) Σ_x H₂(t_x) is strictly concave,
     maximised only at t ≡ 1/2 (Q itself, dictionary-blind), zero exactly on the 2³² lift vertices. State and certify
     "MaxEnt selects no dictionary and is the anti-selector of lifts" exactly (Ideas, first item).
  2. Then KMS on the history chain (Ideas): expect the scale obstruction "Gibbs states see only βc".
  3. Branch 1 vs 4 (U_h support under σ₀, σ₀ clock) only as one farm job, if still wanted.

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

### 2026-12-04 16:36 UTC — s2 — P2.2 — THEOREM — Gate A independence at the strength of the record: 𝒯 = End_ℂ(ℂ⁶⁴), ℤ = {L_n}, κ free on both instruments; seven postulate slots
- Task: LEAD DIRECTIVE items 1–2, read as follows. Certify 𝒯, ℤ_n and κ in one certificate, the way C_b was
  certified (archived certificates run unmodified, plus exact re-derivation). Then state acceptance (b) over B and
  B^Fix with named postulate slots, choosing none. "Every native constraint" is read as every P2.1 ledger cell on those
  data, plus the three earlier s2 certificates for the base, the lift and c.
- Statement:
  - T1 CLASSIFICATION: an R-linear T y = Ay + B ȳ is clock-gauge covariant (small and large) iff B = 0. So 𝒯 = End_ℂ(ℂ⁶⁴)
    exactly. T4: the parity masses of I, Q and P_σ₁ are r²(2 − 2cos ψ), r², r²(2 + 2cos ψ); they differ pairwise at
    all 24 native modes, because ψ_m/π = 2(3 − √5) − m/12 is irrational.
  - N2 CLASSIFICATION: the real logarithms of (π/e)R(θ) are exactly L_n = (ln π − 1)I + (θ + 2πn)J. Every recorded
    constraint holds at every n. e^{tL_n} = e^{tL_m} iff t(n − m) ∈ ℤ. Minimal norm picks n = 0 only. Q2 has rank 32
    and Q2⁶ = J, so no power of Q has a logarithm.
  - K1: the contact scale a > 0 is free, with gap a(√5 − 1); unit gap ⇔ a = φ/2. K2 (exact refinement of Q126):
    T_dt is stochastic exactly for 0 < dt ≤ 1/r_max, with r_max ≈ 4.374394236643 (arb) and maximum degree 6. The
    archived 0 < dt ≤ 1/13 is a strict sub-interval.
  - Theorem: all 27 ledger cells on T, the time generator and c hold along their factors. ℛ (the time reading, Q59 C4,
    ≥ 2 points) is added to M. Seven slots, each necessary (exact witness pair): base, the lift over X, c, T, n, ℛ, κ.
- Evidence: `s2.gate_a_independence`, executed in the sandbox: exit 0 in 50 s. It runs Q59, Q104 (808 checks), Q119,
  Q126 and Q127 (185 checks) unmodified. `team_ci.py run --only`: pass, 58.2 s. Negative control exits 1.
  `infra.team_structure` failed locally only because of s1's notebook prefix at my base; s1 fixed it upstream
  (1e138bf), and the commit rebases onto it. CI: see the final message for this commit.
- Dead ends:
  - Don't look for a selector of T among the covariance, vacuum and periodicity constraints. They hold on all of
    End_ℂ(ℂ⁶⁴), and only antilinear maps fail them.
  - Don't look for a branch selector in the recurrence or the history side. The constraints are n-blind, and Q has no
    logarithm.
  - Don't treat dt = 1/13 as a bound. The exact fibre extends to 1/r_max ≈ 0.2286.
- Next: P2.3, maximum entropy rate (RESUME HERE, step 1).

### 2026-12-04 15:36 UTC — s2 — P2.2 — CLASSIFICATION — Fix-first does not pick the dictionary; B^Fix = {1, 3, 4, 5}; orbit 4 carries (4,2,2,0)
- Task: RESUME HERE step 1, "does symmetry-first likelihood also pick the dictionary?", read as follows. Every
  dictionary functional in Q64/Q65 gets its Fix-first version: max over Fix for max-type functionals, the sum over Fix
  for the marginal and the evidence. That is 11 functionals rather than the 3 named, at the same cost. The new winning
  orbit then gets its c-fibre.
- Statement:
  - Carry-over lemma: if an unconstrained winner's best lift lies in a D-independent lift set C, the C-first winners
    are exactly those winners, with the same score. σ₁ ∈ Fix, so cond (orbit 1) and L₃ (orbit 3) both survive, and
    Fix-first cannot unify the dictionary (OBSTRUCTION).
  - CLASSIFICATION of the Fix-first winners. Orbit 1, σ₁: cond = L₁ (4.5445), L₂, Z^Fix (3.947) and the bridge
    (> 3.12). Orbit 3, σ₁: L₃–L₁₂ and ev^Fix (1.1794). Orbit 5, σ₁: the Fix-mode (1.0138) and adm (lift-free). A tie
    3 = 5, σ₁: raw, and Lin (564 vs 380). Orbit 4, σ₀: L₁₃–L₃₀ and Doob (certified by Collatz–Wielandt bounds). Six
    rows change from the record: Lin, L₁₂, L₁₃₋₃₀, Doob, the conditional mode and the evidence.
  - THEOREM (finite): every Fix-first winner is an exceptional orbit with its own C3 lift, and X wins nothing (factor
    1/400). Scope: on 8/48 exceptional classes (Q64 orbit 2) the Fix-max lift is not the C3 lift.
  - Orbit 4's c-fibre: the Walsh-4 minimum is 6/5, so there is no gap wall. Poles P5 16 + 26c/15, P3± 18 + 31c/20 and
    18 + 29c/20, dark 16 + 41c/30. Collisions P5 = P3∓ at c = 120/17 and 120/11. Weights (4,2,2,0) on 8/8 classes.
    Q82's 272-class (4,2,2,0) set meets {1, 3, 4, 5, X} in orbits 1 and 4 only.
- Evidence: `s2.gate_a_fix_first_dictionary`, executed in the sandbox: exit 0, 35 s. It executes the archived Q65
  certificate (which re-executes Q64 and Q61) and the Q82 certificate, both unmodified, and reuses the c-fibre
  functions on orbit 4. `team_ci.py run --only`: pass, 35.8 s. `infra.team_structure`: pass. Negative control exits 1.
  CI: see the final message for this commit.
- Dead ends:
  - Fix-first as the dictionary selector: it cannot work across normalisations (carry-over lemma).
  - "(4,2,2,0) only on the bridge orbit" as a branch selector under Fix-first: orbit 4 has it too.
- Next: tell branches 1 and 4 apart with a native object: the U_h support under σ₀ on orbit 4, and the σ₀ clock
  (RESUME HERE, step 1).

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
