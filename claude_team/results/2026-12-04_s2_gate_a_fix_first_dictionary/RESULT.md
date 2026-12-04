# Gate A, symmetry-first likelihood on the dictionary: restricting the lift to the 64 ⟨I,R,S⟩-fixed lifts does not pick the dictionary. The archived normalisations still split, now over orbits 1, 3, 5 and a new exceptional orbit 4 carrying σ₀. Orbit X drops out, and every winner is an exceptional orbit with its own C3 lift. Orbit 4 carries the source weights (4,2,2,0), so they no longer single out the bridge branch.

- Problem: P2.2 (the (dictionary, lift) part of M), RESUME HERE step 1
- Lane: s2
- Type: CLASSIFICATION (the Fix-first winner of every dictionary functional in the record, exact over all 768 A5
  classes), with an OBSTRUCTION (Fix-first cannot unify the dictionary, by a carry-over lemma) and a finite THEOREM
  (every Fix-first winner is an exceptional pair), and the exact coefficient fibre over the new branch, orbit 4
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. This is conditional only on the archived
  constructions it reads: the Q3 twirl S_D of the primitive Q2 (Q64), the lifts, Fix and the C3 lifts (Q61), the
  Q64/Q65 functionals, and Q82's K_c = H + c·Abar_Q objects.
- Review: pending
- Executed: sandbox 2026-12-04, `certificate.py` exit 0 in 35 s. Part A executes the archived Q65 certificate
  unmodified, and Q65 re-executes Q64 and Q61. Part F executes the archived Q82 certificate unmodified. A negative
  control (expected Doob winner changed to X) exits 1. Team CI: see the lane notebook entry for this commit.
- Check: `s2.gate_a_fix_first_dictionary`

## Question

The lift-fibre result (`s2.gate_a_lift_fibre`) found that "symmetry first, then likelihood" names one lift on every
branch. It restricts σ to Fix, Q61's 64 lifts fixed by the induced I, R, S actions, and then maximises. That result
left one question open: does the same composite also pick the dictionary? If one Q24 orbit won under every archived
normalisation, Fix-then-Lik would be a single principle fixing the (D, σ) pair.

Reading adopted (nobody to ask). Every dictionary-selecting functional in Q64/Q65 gets its Fix-first version. For
max-type functionals this is F^Fix(D) = max over σ in Fix of F(D, σ). For sum-type functionals (the Bayes marginal and the
evidence) it is the sum over σ in Fix. The resume note named three normalisations; I ran all eleven in the record,
because they cost the same.

## Statement

**(i) Carry-over lemma (structural, elementary).** Let F(D, σ) be any functional, W the set of classes that maximise
max_σ F(D, σ), and C any lift set that does not depend on D. Suppose some D ∈ W has a maximising lift in C. Then the
classes that maximise max over σ in C of F(D, σ) are exactly the D ∈ W that have a maximising lift in C, with the
same score. *Proof.* For every D, max over C of F(D, ·) ≤ max_σ F(D, σ) ≤ F*. Equality holds iff D ∈ W and some
maximiser lies in C. ∎

**(ii) OBSTRUCTION: Fix-first does not pick the dictionary.** σ₁ ∈ Fix (Q61). By Q64 and Q65, σ₁ is the unique best
lift of the cond winner (orbit 1) and of the L₃ winner (orbit 3). By (i), both winners survive Fix-first unchanged,
so no Fix-first principle chooses one orbit across the archived normalisations. This uses only archived facts. The
certificate checks the lemma's inputs, Fix-first score ≤ unconstrained score on all 768 classes, and which
unconstrained winners have their best lift in Fix: 8 classes (cond, orbit 1), 16 (raw, orbits 3 and 5) and 0 (lin,
orbit 5, whose lifts λ_D are not fixed).

**(iii) CLASSIFICATION: Fix-first winner of every archived functional.** Exact over all 768 classes. Every winner set
is a union of Q24 orbits, and every winner and lift below is asserted. Margins are top/runner-up ratios. They are exact
rationals, asserted to 6 d.p., except for L_n, where they are exact but only printed. The Doob row asserts strict
first place only, and the bridge margin is a rigorous lower bound.

| Functional (source) | Unconstrained winner (record) | **Fix-first winner** | Lift there | Margin |
|---|---|---|---|---|
| Q64 cond = Q65 L₁ (one-step joint posterior) | 1 | **1** | σ₁ | 4.544516 (= Q64's) |
| Q65 L₂ | 1 | **1** | σ₁ | 1.4641 |
| Q65 L₃ … L₁₁ | 3 | **3** | σ₁ | ≥ 1.6820 |
| Q65 L₁₂ | X | **3** | σ₁ | 1.1211 |
| Q65 L₁₃ … L₃₀ | X | **4** | σ₀ | 1.1062 at n = 13; ≈ 2.78 for n ≥ 17 |
| Q65 Doob limit L_∞ | X | **4** | σ₀ | strictly first, certified by Collatz–Wielandt bounds (float log-margin ≈ 1.0230) |
| Q65 uniform-marginal bridge | 1 | **1** | σ₁ | > 3.1244 (rigorous lower bound; > 3 asserted) |
| Q65 Bayes marginal Z_D (restricted to Fix) | 1 | **1** | σ₁ | 3.947000 over orbit 3 |
| Q65 Bayes conditional mode (within Fix) | 1 | **5** | σ₁ | 1.013787 over the orbit of (0,2,4,6,8,11) |
| Q65 evidence P(adm ∧ bij), "admissibility as data" (restricted to Fix) | 5 | **3** | σ₁ | 1.179441 over orbit 5 |
| Q65 P(one step admissible), lift-free | 5 | **5** (cannot move) | none | 26.561657 |
| Q64 raw likelihood | 3 = 5 tie | **3 = 5 tie** | σ₁ | 31345665.6384 |
| Q64 linear overlap Lin | 5 (568, lifts λ_D) | **3 = 5 tie** (564 each) | σ₁ | 564 / 380 |

Orbit 4 is Q64's exceptional orbit with index 4, {(0,2,5,7,10,9), (0,2,6,4,9,10), (0,2,8,11,4,6),
(0,2,11,8,7,5), (0,3,5,6,10,8), (0,3,6,5,9,11), (0,3,8,10,4,7), (0,3,11,9,7,4)}. Its C3 lift is σ₀ = 0x0, which is also its
unique unconstrained Lik lift (no rank-1 block), so Fix does not bind there. It is one of the two σ₀ orbits counted
in the lift-fibre census.

Six rows change under Fix-first: Lin goes 5 → {3, 5}; L₁₂ goes X → 3; L₁₃–L₃₀ and Doob go X → 4; the conditional mode
goes 1 → 5; the evidence goes 5 → 3. The rest carry over, as (i) predicts wherever the winner's lift is σ₁.

**(iv) THEOREM (finite, exact): under Fix-first every winner is an exceptional pair.** Every Fix-first winner in (iii)
is an exceptional orbit (1, 3, 4 or 5): a C3 ⊂ ρ_D(A5) fixes a lift there (Q61). On each, the Fix-first lift is that
orbit's own C3 lift: σ₁ on 1, 3 and 5, and σ₀ on 4. Orbit X has no C3 lift and 16 tied lifts. It loses exactly a factor
400 under Fix and wins no Fix-first functional. So on the (D, σ) part of M, Fix-first replaces the base
B = {1, 3, 5, X} by B^Fix = {1, 3, 4, 5}, with a single lift over each point.

**Scope of (iv).** This is a fact about the winners, not a property of Fix on every class. On 8 of the 48 exceptional
classes (Q64 orbit 2) the Fix-maximal raw lift is not the C3 lift. On the 720 non-exceptional classes the Fix-maximal
raw lift is σ₀ on 32, σ₁ on 16, another single lift on 512, and a 2- or 4-way tie on 144 + 16. All of this is asserted.

**(v) What this says for acceptance (b).** Fix-first removes the lift as an independent modulus: given the
dictionary branch, the lift is the C3 lift. It does not remove the conditioning. The (D, σ) moduli under Fix-first are
the four points (1, σ₁), (3, σ₁), (5, σ₁), (4, σ₀), and the remaining postulate is which conditioning is native:
- one-step and bridge give orbit 1;
- horizon 3–12 and the Fix-restricted evidence give orbit 3;
- the Fix-restricted conditional mode and the lift-free admissibility give orbit 5;
- long horizon and Doob give orbit 4.

Q65 already showed that the conditioning decides the dictionary. Fix-first makes that the only remaining choice on this
part of M, and it does not make that choice.

**(vi) The new branch: orbit 4's coefficient fibre (exact).** This is computed with the `s2.gate_a_c_fibre` machinery
on the K_c = H + c·Abar_Q(D) of the archived Q82 run. K_c depends on the dictionary class only, not on the lift.
- Abar_Q on the Walsh blocks: every factor has degree ≤ 2 and the spectrum is constant on the orbit. The
  factorisation is pinned in `EXPECT4`.
- The Walsh-4 minimum is 6/5 > 1, so gap(K_c) = c for every c > 0 and there is no gap wall. Orbit 5 behaves the same
  way; orbits 1, X (wall 48) and 3 (wall 120) do not.
- The quartet poles are all rational: P5 16 + 26c/15, P3± 18 + 31c/20 and 18 + 29c/20, dark 16 + 41c/30.
- Two pole collisions, both source-carrying and both rational: P5 = P3− at c = 120/17 and P5 = P3+ at c = 120/11.
  There is no dark collision. On orbit 1 there is no source-carrying collision at all.
- **The source weights are (4,2,2,0) on all 8 classes.** Q82's (4,2,2,0) set has 272 of the 768 classes. It meets
  the Fix-first base B^Fix = {1, 3, 4, 5} in exactly orbits 1 and 4, and misses 3, 5 and X.

So P2.1's finding, (4,2,2,0) only on the bridge orbit among the recorded branches, holds for B = {1, 3, 5, X} but not
under Fix-first. There, the long-horizon/Doob branch carries (4,2,2,0) too. The two (4,2,2,0) branches still
differ in the coefficient fibre. Orbit 1 has a gap wall at c = 48, a dark collision at 40/3 and no source-carrying
collision. Orbit 4 has no gap wall, source-carrying collisions at 120/17 and 120/11, and no dark collision.

## Proof / construction

`certificate.py`, run from this folder:

- **Part A.** Runs the archived Q65 certificate unmodified through `runpy`; it re-executes Q64 and Q61. Builds the
  four branches and orbit 4 (Q64 `orbit_of` = 4). Checks that Fix has 64 lifts, is closed under XOR, contains σ₀ and
  σ₁, and that every element is fixed by Q61's I, R and S actions.
- **Part B.** For each of the 768 classes and each of the 64 Fix lifts, computes raw = ∏ (ad | bc), cond = raw / ∏ (a+b)(c+d)
  and lin = Σ (a+d | b+c), all exact. Cross-checks the unconstrained maxima against Q64 `res` and Q65 `rawopt`, and cond
  against Q64's own `cond` factors.
- **Part C.** Checks the inputs of the carry-over lemma: Fix-first ≤ unconstrained on every class, and which
  unconstrained winners have their best lift in Fix.
- **Part D.** Finds the exact Fix-first winner of every functional. L_n is recomputed exactly for n = 1..30 with Q65's
  M_D. Doob compares MR(D)·lo_D⁶⁴ > MR(D*)·hi_D*⁶⁴ using Q65's Collatz–Wielandt bounds. The bridge uses integer-sqrt
  bounds, as in Q65.
- **Part F.** Imports the `s2.gate_a_c_fibre` certificate as a module. Only its functions are defined; its main()
  does not run. It runs the archived Q82 certificate unmodified and applies `part_c` and `part_d` to orbit 4, with
  the Walsh factorisation pinned in `EXPECT4`. Then it asserts the gap, the pole lines, the two collisions, the weights
  and the (4,2,2,0) census on {1, 3, 4, 5, X}.
- **Part E.** Asserts the Fix-first column of (iii): orbits, lifts and the 6-d.p. margins. Also asserts the
  exceptional-pair theorem (iv) and its scope census, and the factor 1/400 on X. The unconstrained column is the record's.
  The archived Q64/Q65 certificates assert it, and Part A executes them, so the six changed rows follow.

## Scope (the hypotheses this holds under)

- The chronology is the Q3 twirl S_D of the primitive Q2, with lifts of Q only. Other chronologies (the Q72 bridge,
  the clock bridge B^J of Q73/Q77) are not treated.
- "Fix-first" means Q61's D-independent ⟨I,R,S⟩-fixed set. It is a composite I name and test, not a derived
  principle, and it is not in the record. Whether Q24 forces a selected lift to be fixed rather than only covariant is
  still open.
- The functionals are the eleven in Q64/Q65. The sum-type ones are restricted to Fix in the obvious way: sum over Fix,
  or the mode within Fix. Uniform priors across orbits are Q65's stated neutral choice.
- L_n is certified for n ≤ 30 and in the Doob limit only, as in Q65.
- Nothing here bears on whether Gate A is open, and nothing is a physical identification.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| Q61 (`research_archive/2026-11-12_q61_inverse_limit_lifts/`) | Fix = 64 lifts; C3 lifts σ₀/σ₁ on the 48 exceptional classes | THEOREM | yes, unmodified (via Q65 → Q64) |
| Q64 (`research_archive/2026-11-12_q64_conditioned_selection/`) | cond → orbit 1, σ₁; raw → 3 = 5 tie; lin → orbit 5, λ_D | THEOREM + dead ends | yes, unmodified |
| Q65 (`research_archive/2026-11-13_q65_horizon_conditioned_selection/`) | L_n: 1 / 3 / X; Doob → X; Bayes → 1; evidence → 5; bridge → 1 | THEOREM + OBSTRUCTION | yes, unmodified |
| Q82 (`research_archive/2026-11-13_q82_oriented_source_weights/`) | (4,2,2,0) on exactly 272/768 classes; K_c objects | THEOREM | yes, unmodified (Part F) |
| s2 c-fibre (`claude_team/results/2026-12-04_s2_gate_a_c_fibre/`) | fibre machinery; orbits 1, 3, 5, X | pending review | its functions are reused on orbit 4 |
| Q90 (`research_archive/2026-11-13_q90_source_clock_energies/`) | lists (0,2,5,7,10,9) among 8 orbits sharing orbit 1's pure σ₁-clock spectrum; no selection | finite statement | not re-run; cited only |
| s2 lift fibre (`claude_team/results/2026-12-04_s2_gate_a_lift_fibre/`) | Fix-then-Lik names one lift per branch; X's 1/400 | pending review | its X ratio is re-asserted here |

I searched `docs/`, `research_archive/` and `claude_team/` for "symmetry first", "Fix-first", "Fix-then", "fixed
lifts … dictionary/orbit", "max over Fix", "(0,2,5,7,10,9)" and "orbit 4 … σ₀". The only hits in shared files are the
unrelated "asymmetry-first" moving track (Q98+). Q90's list contains orbit 4's representative without selecting it.
No record computes a Fix-restricted dictionary selection, and none finds orbit 4 as a winner of any functional.

## What stays open

- **Which conditioning is native** is now the whole (D, σ) question under Fix-first: four points, indexed by the
  conditioning type.
- **Telling branches 1 and 4 apart.** Both carry (4,2,2,0). They differ in the gap wall (48 vs none), in the dark
  collision (40/3 vs none) and in the source collisions (none vs 120/17, 120/11). A native operator or observable that
  sees one of these differences without presupposing a conditioning would decide between the one-step/bridge and the
  Doob readings. Nothing in the record does that yet.
- Orbit 4 with σ₀ is a new candidate history. Its clock (the σ₀ cycle structure), its im U_h support (Q62 C3) and its
  Q77/Q83 clock data are not computed here.
- A native reason for "Fix first" (Q24 covariance versus fixedness) is still open. 𝒯, ℤ_n and κ are still cited, not certified.
