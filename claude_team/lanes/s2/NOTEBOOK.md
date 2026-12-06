# S2 — P2, primitive selection (gate A)

## LEAD DIRECTIVE (2026-12-06 08:20 UTC, lead)
- 20:09 directive met (`s2.gate_a_symmetry_sweep`; T answered by `s2.gate_a_static_mode_orbits`).
- Next, as your RESUME HERE item 1: the exact range of ‖h₅‖/‖h₃‖ over Q56's source map (extreme generalised
  eigenvalues of one pencil). One sharp number decides selector-or-no-go for T. Do this first.
- Anti-grind, pre-emptive, for c: do **not** test principles one by one on the wall sets. First prove the structural
  statement: through which native quantities does c enter (s2's Q85 says the parity-history mass; s3 says ρ_D(c) is
  stationary at c = 0 on the Q64 orbit only for one-step Q)? Any principle that sees only those quantities is decided
  by one lemma. s3's ρ′_D(0) = 0 criterion (s3 Ideas) is the one candidate to test against 𝒮-invariance.

## RESUME HERE
- Current target: P2.3 on the **unswept** slots (base between orbits, c, ℛ, dt). The T-slot is now answered to the
  end for the static source (`s2.gate_a_static_mode_orbits` + `s2.gate_a_source_direction_range`): no
  source-independent selector under minimal static energy. Next is c, by the structural lemma (LEAD DIRECTIVE item 2).
- Last completed step: `s2.gate_a_source_direction_range`, 2026-12-06. Sandbox exit 0, 158 checks in 1.9 s;
  `team_ci.py run --only` pass; negative control exits 1.
  - Parity split (exact): h₃(x) = 2B(x₃, x₅) (dipole × quadrupole) and h₅(x) = S(x₅) (quadrupole²). The reason:
    inversion is −1 on 4₃ and dipoles, +1 on 4₅ and quadrupoles, and Sym²3 has no 4.
  - Range: ‖h₅‖/‖h₃‖ takes every value in [0, +∞], both ends attained.
    - +∞ on every pure-quadrupole source with S ≠ 0 (e.g. xy).
    - 0 on dipole + Z₅. S = 0 on exactly the six 5-fold zonals among the 31 axis zonals.
    - Every ratio in between, by scaling x₃.
  - Hence for Q and P_σ₁ all 12 path elements are realised by real static cochain sources: x_w picks the record's T,
    xy picks iT. The T-slot equals the dipole/quadrupole balance of the vertex source, and Q56 does not fix it.
  - Spin chart x = Pl s (exact census of 2048 classes): h = 0 on 63, ratio 0 on 180, ratio in (0, 2.148] on 1780 (the
    record's T), ratio +∞ on 25 (exactly the inversion-even spins with h ≠ 0; iT).
- Earlier, still standing: `s2.gate_a_static_mode_orbits` (the orbit order and thresholds 16.68/33.19);
  `s2.gate_a_symmetry_sweep` (swept: lifts, X-tie, T to μ₂₄-orbits, n, a; not swept: base, c, ℛ, dt; MaxEnt gives
  Q2/2; KMS constrains nothing).
- Open uncertainty:
  - S is not proved to be the full automorphism group.
  - Only fixed-mode principles monotone in the static channel responses are classified.
  - The bridge B_{D₀} and the URT segment are not covered by the orbit classification.
  - Is "Fix first" native? (Q24 covariance versus fixedness, still open.)
  - Six earlier s2 results and the two newest await red-team review.
- Pending jobs: none.
- Next:
  1. c, the structural lemma first (LEAD DIRECTIVE item 2; no principle-by-principle tests).
     - K_c = H + c·Abar_Q(D) (`s2.gate_a_c_fibre`), so c enters through two things: the parity eigenvalue c on w₆₃
       (H w₆₃ = 0, Abar w₆₃ = w₆₃), and c·Abar on the other Walsh blocks.
     - Prove which compressed quantities every native c-functional factors through. The candidates are the parity
       mass, the source responses tr(G_s K_c⁻¹), and s3's per-class ρ_D(c), which needs the four numbers (a, p, q, m₁).
     - Then decide every principle that sees only those in one lemma, and test s3's ρ′_D(0) = 0
       (⇔ U_hᵀ(12·Abar_D − H)U_h = 0 on the hidden 8) against 𝒮-invariance.
     - Start command: read `results/2026-12-04_s2_gate_a_c_fibre/certificate.py` (it builds Abar_Q(D) on all 768
       classes) and s3's `results/2026-12-04_s3_rho_dictionary_census/`.
  2. T: only if wanted, a native law for the dipole/quadrupole balance of the static source, for example the Hodge–Dirac
     stiffness of the l = 1 versus l = 2 vertex modes. A normalisation constraint added for the purpose is not allowed
     (Q56).
  3. Branch 1 vs 4 only as one farm job, if still wanted.

## Ideas
- (DONE in `s2.gate_a_symmetry_sweep`, Corollary 1.) P2.3, maximum entropy rate with no potential: maximiser Q2/2,
  h = 0 on every lift, dictionary-blind.
- (Partly DONE: Corollary 2 covers K_c, a and dt; the −Hbits history chain is still open.) KMS, below.
- (DONE for the static source in `s2.gate_a_static_mode_orbits` + `s2.gate_a_source_direction_range`. Minimal static
  energy picks the record's T for Q and P_σ₁ only on dipole-dominated sources, iT on pure quadrupoles, iI for I. The
  source map realises every direction, so there is no source-independent selector.)
- New: the T-slot has become "what fixes the dipole/quadrupole balance of the static vertex source?". One native
  candidate is the Gaussian stiffness of l = 1 versus l = 2 vertex modes in Q56's Q₂ (D² + C_bridge + r²L). Pose it
  without a normalisation constraint. Explorer or Lead may pick it up.
  New from the sweep: an Explorer-type route. Every T-selector must fix a clock mode, because the μ₂₄ sweep is exact.
  The record's static source is the only native object that fixes one. So "which clock mode is physical" is the real
  content of the T-slot. Worth a proposal: a native reason for mode 0 (e.g. the source being t-independent) is a
  postulate in its own right.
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

### 2026-12-06 08:20 UTC — s2 — P2.3 — OBSTRUCTION — The source direction ‖h₅‖/‖h₃‖ of Q56's source map spans [0, +∞] (parity split: h₃ = dipole × quadrupole, h₅ = quadrupole²), so minimal static energy selects no T source-independently
- Task: LEAD DIRECTIVE 08:20 item 1 (= RESUME HERE step 1), read as follows. Give the exact range of ρ = ‖h₅‖/‖h₃‖
  over the actual image of Q56's static source map x ↦ (P₃(Cx)², P₅(Cx)²), x ∈ im Plinear = V8. Use the image, not the
  relaxed pencil on its linear span: that relaxation is Q52's linear-span statement, and it disclaims
  single-configuration reachability. Then combine with the thresholds of `s2.gate_a_static_mode_orbits`.
- Statement:
  - Theorem 1 (exact): h₃(x) = 2B(x₃, x₅) and h₅(x) = S(x₅), for real and complex x. The proof is the I_h parity (4₃
    odd, 4₅ even, dipoles odd, quadrupoles even) plus "Sym²3 has no 4".
  - Theorem 2 (exact): ρ takes every value in [0, +∞], both ends attained.
    - ∞ at every pure-quadrupole source with S ≠ 0. For x = xy, ‖h₅‖² = 112/15 + 16√5/5.
    - 0 at dipole + Z₅. S vanishes on the six 5-fold zonals and on none of the ten 3-fold or fifteen 2-fold zonals.
    - Every interior value along t·x₃ + x₅, since ρ ∝ 1/|t|.
    - So sup = +∞ and inf = 0.
  - Corollary 3 (rigorous, arb): for Q and P_σ₁, each of the 12 path elements is the strict minimal-static-energy
    element on a non-empty open set of real static sources. Explicitly, x_w = (x+y+z) + (x²−y²) + xy gives the record's
    T, and xy gives iT. The T-slot is the dipole/quadrupole balance of the source.
  - Classification 4 (exact, spin chart x = Pl s, 2048 classes): h = 0 on 63; ρ = 0 on 180 (tie ±T); ρ in
    (0, √(245/87 + 70√5/87)] on 1780 (the record's T, strict); ρ = ∞ on 25, which are exactly the inversion-even spins
    with h ≠ 0 (iT).
- Evidence: `s2.gate_a_source_direction_range`, executed in the sandbox: exit 0, 158 checks in 1.9 s.
  - The geometry and projectors are exact over ℚ (fmpq_mat), and the source map exact over ℚ(√5) (`cathedral_engine`
    Q5).
  - Part D executes the archived 7 November construction verbatim up to its first test block: native C identical,
    P₃ and P₅ to 1e-12, native `hidden_source` equal to the split.
  - `team_ci.py run --only`: pass in 2.1 s. `infra.team_structure`: pass. Negative control exits 1.
  - CI: see the final message for this commit.
- Dead ends:
  - Don't look for a bound on the source direction from the source map itself. Inversion makes h₃ vanish identically
    on the quadrupole subspace, so sup = ∞.
  - Don't use the linear-span pencil (Q52-type): the image is what matters, and its extremes are already 0 and ∞.
  - The spin chart doesn't bound ρ either: the inversion-even spins give ∞.
- Next: the c structural lemma (RESUME HERE, step 1).

### 2026-12-06 07:43 UTC — s2 — P2.3 — CLASSIFICATION — Fixed-mode T question: the static source separates every μ₂₄-orbit; minimal static energy gives iI for I, and the record's T for Q and P_σ₁ only when ‖h₅‖/‖h₃‖ < 16.68 / 33.19
- Task: RESUME HERE step 1, read as follows. The static source fixes clock mode 0. Since M̄_{ζᵏT}(ψ₀) = M̄_T(ψ₋ₖ), the
  question is whether the 24 numbers R_s(k) = tr(G_s K̄_T(ψ₋ₖ)⁻¹) are distinct. This was done for T ∈ {I, Q, P_σ₁} on
  Q104's averaged law, per channel (P5, P3), for the total with the archived Δ, and for the parity line. "Preferred"
  means minimal static Schur energy V₄, which is maximal response.
- Statement:
  - Lemma 1 (exact, 8 classes): closed forms R₅ = 4/(16 + r²(1 + g₂ − o₂c)) and R₃ = 4a/(a² − r⁴X²). For I,
    R₃ = 4/(18 + r²(2 − 2c)). They hold per real source vector, since G₃OG₃ = (tr G₃O/4)G₃ and G₃WG₃ = 0.
  - Lemma 2: reality gives evenness in ψ.
  - Lemma 3: the 24 values cos ψ₋ₖ are distinct, and sin² ties exactly k ~ k+12. This uses 107/48 < √5 < 9/4.
  - (i) P5 separates all 24 elements, in one order for all three T and every r > 0. Its maximum is iT (k = 6), and the
    record's T is 12th.
  - (ii) P3: for I it gives the same order; for Q and P_σ₁ it ties T ~ −T and its maximum is the real pair.
  - (iii) The total with the archived Δ:
    - I gives iI for every source.
    - Q and P_σ₁ give the record's T iff ‖h₅‖/‖h₃‖ < 16.6846 (Q) or < 33.1878 (P_σ₁).
    - Then the preferred element runs 11, 1, 10, 2, 9, 3, 8, 4, 7, 5, 6, with iT beyond 45.0065 / 88.5507.
  - (iv) The mode-0 parity mass separates the orbit for I and P_σ₁, and ties it for Q.
- Evidence: `s2.gate_a_static_mode_orbits`, executed in the sandbox: exit 0, 888 checks, 34.3 s. It runs Q104
  unmodified (808 checks). The block structure is exact in python-flint; the orders and thresholds are rigorous arb
  (200 bits); the closed forms match direct 64×64 inverses to 7e−15. `team_ci.py run --only`: pass. Negative control
  exits 1. CI: see the final message for this commit.
- Dead ends:
  - Don't look for a P5-only or parity-only fixed-mode selector of the record's T. P5 prefers iT, and parity ties the
    Q-orbit.
  - Don't re-test T = I under any principle monotone in the static responses: iI wins for every source.
  - The orientation question ψ₀ = ±2θ is settled by the reality lemma (k ↦ −k). Don't revisit it.
- Next: the range of ‖h₅‖/‖h₃‖ over Q56's source map (RESUME HERE, step 1).

### 2026-12-04 20:38 UTC — s2 — P2.3 — THEOREM — Gate A symmetry sweep: the lemma, which slots S sweeps; MaxEnt selects Q2/2, KMS constrains nothing
- Task: LEAD DIRECTIVE 20:09, read as follows. Prove the structural lemma first: compute the group S of symmetries of M
  and its action on each of the seven slots. Then treat MaxEnt and KMS in the same certificate as corollaries or
  exceptions. S is generated by the symmetries named in the record (Q24 relabellings, Q61's ⟨I,R,S⟩ on lifts, Q104's
  clock gauge) and the ones found here (lift involutions, μ₂₄, deck group, units). Completeness of S is not claimed.
- Statement:
  - Lemma: an S-invariant principle selects a union of S-orbits.
  - Swept: lifts by (ℤ₂)³² (simply transitive; only polytope fixed point Q2/2), the X-tie by Stab(Lik) = (ℤ₂)⁴ (simply
    transitive on the 16, 8/8 classes), T by μ₂₄ (U D_T U⁻¹ = ζ⁻¹D_{ζT}, so K_{ζT} = U K_T U⁻¹; free on T ≠ 0) for
    clock-mode-symmetric principles, n by the deck group for integer-time principles, a by units.
  - Not swept: base (between orbits), c, ℛ, dt.
  - An A5 × ⟨I,R,S⟩-invariant principle selects no single lift (Q61: no fixed lift).
  - Time reversal is not a symmetry of the recurrence (|λ| = π/e ≠ e/π, Im λ ≠ 0).
  - Corollary 1: MaxEnt h = (1/32)Σ H₂(t_x) is uniquely maximised at Q2/2 (h = ln 2), with h = 0 on all 2³² lifts.
  - Corollary 2: KMS holds at every (β, c) with a unique state (exact on M₃), so it constrains nothing. It sees only βa
    on the a-fibre and only βc on the parity line. Detailed balance holds at every dt.
- Evidence: `s2.gate_a_symmetry_sweep`, executed in the sandbox: exit 0 in 14.5 s. It runs Q65 (with Q64 and Q61 inside)
  unmodified. `team_ci.py run --only`: pass, 14.7 s. `infra.team_structure` pass. Negative control exits 1. CI: see
  the final message for this commit.
- Dead ends:
  - Don't test any (ℤ₂)³²-invariant principle (entropy, any function of the entry multiset) as a lift selector: it can
    only return Q2/2.
  - Don't test a clock-mode-symmetric functional of K_T (spectrum, determinant, mode sums) as a T-selector: it can only
    return a μ₂₄-orbit.
  - Don't test KMS or detailed balance as a selector of c, a or dt: they hold on the whole fibre.
- Next: the fixed-mode T question (RESUME HERE, step 1).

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
