# Gate A moduli space, lift fibre: on orbits 1, 3 and 5 every archived lift principle that names one lift names σ₁, except Q64's dead-end linear overlap on orbit 5. On orbit X no intersection of archived principles names one lift: a 2⁴ tie sits on four rank-1 blocks. "Symmetry first, then likelihood", which is not in the record, names exactly one lift on every branch.

- Problem: P2.2
- Lane: s2
- Type: CLASSIFICATION (the lift fibre Σ_b over each branch b ∈ B = {1, 3, 5, X}, under five archived lift principles,
  all 31 of their conjunctions and six constrained composites), with a THEOREM (where likelihood ties come from)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING. Conditional only on the archived constructions
  it reads: the Q3 twirl S_D of the primitive Q2 (Q64), the lift set and its I, R, S actions (Q61), and the im U_h
  support (Q62/Q64).
- Review: pending
- Executed: sandbox 2026-12-04, `certificate.py` exit 0 in 19 s. Part A executes the archived Q65 certificate
  unmodified, and Q65 re-executes Q64, which re-executes Q61. `team_ci.py run --only s2.gate_a_lift_fibre`: pass,
  18.6 s. Team CI: run 47326860525 (`39ae716`), `s2.gate_a_lift_fibre` pass in 15.5 s, overall PASS
  (https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/47326860525).
- Check: `s2.gate_a_lift_fibre`

## Statement

**(0) Setup.** A lift of Q is σ_β, with β ∈ {0,1}³². Bit x sends history x to 2x + β_x and history x+32 to
2x + 1 − β_x (Q61). So bit x decides only the 2 × 2 block of the twirled chronology S_D on rows {x, x+32} and columns
{2x, 2x+1}, with a = S[x,2x], b = S[x,2x+1], c = S[x+32,2x], d = S[x+32,2x+1]. All 128 of these weights are
positive (Q65). The archive has five lift principles:

| Name | Principle (source) | Per block |
|---|---|---|
| Lik | the likelihood family: Q64 conditioned and raw likelihood; Q65 L_n for every n and the Doob limit; the Q65 uniform-marginal bridge; the Q65 one-step Bayes conditional mode; and the posterior mode P(σ \| D, admissible ∧ bijective) of Q65's "admissibility as data", the reading that selects orbit 5 | bit 0 iff ad > bc; tie iff ad = bc |
| Lin | Q64's unconditioned linear overlap Tr(S_D X_σᵀ) (a dead end in the Q64 log) | bit 0 iff a + d > b + c |
| C3 | Q61: the unique lift commuting with a C3 ⊂ ρ_D(A5) (exists on the 48 exceptional classes only) | not per block |
| Fix | Q61: the 64 lifts fixed by the induced I, R, S actions (an F₂-subspace of dimension 6) | not per block |
| U | Q62 C3: lifts that preserve the 40-word support of im U_h in dictionary coordinates | allowed bits per block |

**(i) Per-block reduction (re-derived; mostly prior work).** The Lik rows are Q64/Q65 facts: raw = cond argmax on
all 768 classes, the bridge lift = the raw lift, and L_n depends on σ only through raw. The certificate re-checks them
block by block against Q64's own `optimise`. One reduction is new. The "admissibility as data" reading selects orbit 5
only as a marginal over σ. Its posterior given D is P(σ | D, adm ∧ bij) = raw(D,σ) / Σ_σ′ raw(D,σ′), so its lift
completion is Lik.

**(ii) CLASSIFICATION: Σ_b under each principle and every conjunction.** Every size is exact, the same on all 8 classes
of the branch, and asserted for all 31 non-empty conjunctions of {Lik, Lin, C3, Fix, U}.

| | Lik | Lin | C3 | Fix | U | the other 26 conjunctions |
|---|---|---|---|---|---|---|
| orbit 1 | {σ₁} | {σ₁} | {σ₁} | 64 ∋ σ₁ | 2¹² ∋ σ₁ | {σ₁}, except Fix ∧ U = {σ₁, 0x7fdffbfe} |
| orbit 3 | {σ₁} | {σ₁} | {σ₁} | 64 ∋ σ₁ | ∅ | {σ₁}, or ∅ when U is included |
| orbit 5 | {σ₁} | {λ_D}, λ_D ∈ {0xffee77ff, 0xbbffffdd} (4 + 4 classes) | {σ₁} | 64 ∋ σ₁, ∌ λ_D | ∅ | {σ₁} without Lin and U; {λ_D} for Lin alone; ∅ when Lin meets Lik, C3 or Fix, or when U is included |
| orbit X | 16 (4 free bits) | the same 16 | ∅ (not exceptional) | 64, disjoint from the 16 | 2¹², disjoint from the 16 | Lik ∧ Lin = the 16; every other one ∅ (Fix ∧ U = ∅) |

The sets Lik, Lin (all four branches) and U (orbits 1, X) are carried onto each other by the I, R, S operations,
(D, σ) ↦ (op D, op σ). λ_D has cycle type (4, 12, 12, 36); σ₁ has (4, 12⁵).

**(iii) Theorem: Lik ties are rank-1 blocks.** On every one of the 768 classes, a Lik tie at block x happens
exactly when the block has rank 1 (ad = bc), so the Lik-argmax has 2^(number of rank-1 blocks) lifts. Rank-1 blocks
per class: 0 on 88 classes, 2 on 136, 4 on 240, 6 on 160, 8 on 80, 10 on 48, 12 on 16. Of the 3504 rank-1 blocks,
2064 have identical rows, 944 identical columns, and 496 are proportional. The Lik lift is unique on only those 88
classes: σ₁ on exactly orbits 1, 3 and 5 (24 classes), σ₀ on 16, and other lifts on the remaining 48.

On orbits 1, 3 and 5 there is no rank-1 block. On each class of orbit X there are exactly four, at bits {7, 9, 22, 24}
or {3, 13, 18, 28}. They are closed under x ↦ 31 − x, their entries are {2, 2, 5, 5}, and two have identical rows and
two identical columns. In both kinds the two matchings carry the same pair of weights: {a, d} = {b, c}. So **every
per-block functional F(w_x, w_{x+32}) of S_D that is symmetric in the two histories x, x+32 ties on these four blocks**,
not only Lik and Lin. This is why Lik = Lin on X. The 2⁴ non-uniqueness on X can only be broken by a principle that
couples blocks.

The 16 tied lifts on X have 9 cycle types. No cycle-type extreme picks one of them: the fewest cycles (5) is shared
by 2 lifts, the most cycles (8) by 2, the longest cycle (40) by 2, and the smallest longest cycle (20) by 4.

**(iv) Constrained composites F|C = argmax over C of F.**

| | Lik\|U = Lin\|U | Lik\|Fix = Lin\|Fix | Lik\|(Fix ∧ U) |
|---|---|---|---|
| orbit 1 | σ₁ | σ₁ (margin 3⁸/2⁸ over the runner-up in Fix) | σ₁ |
| orbit 3 | ∅ (U empty) | σ₁ (margin 81/16) | ∅ |
| orbit 5 | ∅ | σ₁ (margin 3¹⁰/2¹⁰) | ∅ |
| orbit X | 16 lifts inside U, disjoint from the unconstrained 16, tied on the same four rank-1 blocks | **0x66999966 on all 8 classes**, margin 36/25 over a unique runner-up | ∅ |

- Lik|U is Q73 Part 4's carrier-pinched bridge. Q73 used it only to pick the dictionary (orbit 1). Applied class by
  class, it **does not break the tie on X**.
- Lik|Fix ("symmetry first, then likelihood") is not in the record. It gives **one lift on every branch**: σ₁ on
  orbits 1, 3 and 5, where σ₁ is also the unconstrained maximum, and λ_X = 0x66999966 on X. λ_X is ⟨I,R,S⟩-fixed, so
  covariance forces the same β on all 8 classes. Its cycle type is (1, 1, 2, 3, 3, 4³, 6, 12³). On X the constraint
  binds: Lik(λ_X) is exactly 1/400 of the unconstrained maximum, and Lin(λ_X) = 296 against an unconstrained 312.
  The reverse order, "likelihood first, then symmetry" (Lik ∧ Fix), is empty on X. The order is part of the principle.

**(v) What this says about the lift factor of M.**
1. **Σ₁ and Σ₃.** σ₁ under every archived principle that names a finite set. On orbit 3 the U_h-support principle
   is empty, because no lift preserves the support there (Q62 C3).
2. **Σ₅: the three archived answers are answers to three different questions.** The evidence that selects orbit 5
   marginalises over σ, so it names no lift. Its posterior completion is Lik, which gives σ₁, and C3 and Lik|Fix also
   give σ₁. Only Lin, Q64's recorded dead end, dissents. It gives one lift per class, not ⟨I,R,S⟩-fixed and disjoint
   from every other answer. So Σ₅ = {σ₁} under every archived principle except Lin.
3. **Σ_X has no archived point.** It is 16 lifts under Lik, Lin, their conjunction and the carrier-pinched bridge,
   and empty under every other conjunction. The minimal cut found is one new composite postulate, "restrict to the
   ⟨I,R,S⟩-fixed lifts, then maximise Lik (or Lin)". It gives 0x66999966.
4. **For acceptance (b).** Every lift satisfies every native constraint: a lift is by definition a bijection
   compatible with Q, and Q61 shows that no native constraint singles one out. The postulates that cut Σ_b to a point
   are: any one of Lik, Lin or C3 on orbits 1 and 3; Lik or C3 on orbit 5, where Lin conflicts; and, on X, none of the
   archived principles or their intersections. The new composite Fix-then-Lik cuts all four branches to a point.

## Proof / construction

`certificate.py`, run from this folder:

- **Part A.** Runs the archived Q65 certificate unmodified through `runpy` (it re-executes Q64 and Q61). Checks the four
  branches are disjoint with 8 classes each, that orbit 1 is Q64's maximiser, and that orbits 1, 3, 5 are exceptional
  and X is not.
- **Part B.** On each of the 32 classes and 32 blocks, checks that Q64's `raw`, `cond` and `lin` factors equal
  ad | bc, ad/((a+b)(c+d)) | bc/((a+b)(c+d)) and a+d | b+c, and that the posterior factor has the order of raw.
  Q64's `optimise` reproduces each cube's tie count and tie-broken representative. The per-block U condition agrees
  with whole-lift support preservation on test lifts.
- **Part C.** All 31 conjunctions on all 32 classes, by exact enumeration: finite sets (C3, Fix) are filtered through the
  cubes, and cubes are intersected bit by bit. A rule-based expected table is asserted entry by entry, with the members
  of every size-1 set. Then the ⟨I,R,S⟩ covariance of Lik, Lin and U is checked.
- **Part D.** Over all 768 classes, ties = rank-1 blocks, with the distributions above. The four tied blocks on each X
  class are checked for x ↦ 31 − x closure, entries {2,2,5,5}, the row/column kinds and {a,d} = {b,c}, and the
  cycle-type census of the 16 lifts.
- **Part E.** Each constrained argmax is computed exactly: per block for U, and by enumerating the 64 lifts of Fix.
  Then the exact margins, the 1/400 ratio and λ_X's invariants.

Every number in (ii)–(iv) is asserted, and the certificate exits non-zero if any changes.

## Scope (the hypotheses this holds under)

- Lifts of the primitive Q only (the 2³² σ_β) and the Q3-twirled chronology S_D. Other chronologies (the Q72 bridge,
  the clock bridge B^J of Q73/Q77) have their own lift maximisers and are not classified here. Q73's own maximiser is
  σ₁ on orbit 1.
- The principle list is the five archived ones plus six constrained composites. Fix-then-Lik and Fix-then-Lin are
  composites I name and test. They are **not derived**, not in the record, and not claimed as the native principle.
  The cycle-type extremes are tested on X's 16 lifts only.
- Fix is Q61's D-independent set of ⟨I,R,S⟩-fixed lifts. The per-class stabiliser condition (commuting with ρ_D(A5)) is
  C3, and it exists only on exceptional classes.
- Every class of each branch carries the same answer up to the ⟨I,R,S⟩ transport, which is checked. Nothing here
  bears on whether Gate A is open, and nothing is a physical identification.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| Q61 (`research_archive/2026-11-12_q61_inverse_limit_lifts/`) | Fix = 64 lifts; the C3 lift on 48 exceptional classes (β ∈ {0, 1}); no A5-commuting lift | THEOREM | yes, unmodified (via Q65 → Q64 → Q61) |
| Q62 C3 (`research_archive/2026-11-12_q62_lift_carrier/`) | U ≠ ∅ on exactly 48 classes (6 Q24 orbits), 2¹² lifts each; orbit 1 is the only exceptional one; no lift preserves im U_h itself | OBSTRUCTION | not re-run separately. Its census on B is reproduced in Part C (U = 2¹² on orbits 1, X; ∅ on 3, 5). New: X is one of its five non-exceptional support-feasible orbits |
| Q64 | Lik on orbit 1 = σ₁ unique; the Lin maximum on orbit 5 has non-C3 lifts; the raw maximum ties orbits 3, 5 with σ₁ | THEOREM + dead ends | yes, unmodified |
| Q65 | raw = cond argmax (768 classes); bridge lift = raw lift; L_n is σ-dependent only through raw; X has 16 tied lifts; the evidence selects orbit 5 | THEOREM + OBSTRUCTION | yes, unmodified |
| Q73 Part 4 (`research_archive/2026-11-13_q73_joint_clock_bridge/`) | carrier-pinched bridge: the maximiser over classes is orbit 1, σ₁ | THEOREM (conditional) | not re-run; its per-class composite Lik\|U is recomputed on B in Part E |
| P2.1, c-fibre (`claude_team/results/2026-12-04_s2_gate_a_{ledger,c_fibre}/`) | base B; Σ_b cited | pending review | — |

I searched `docs/`, `research_archive/` and `claude_team/` for "16 tied", "tied lifts", "tied bit", "rank-1 block",
"0xffee77ff", "0x7fdffbfe", "0x66999966", "44999922", "66118866", "U_h support" and "lift fibre". Q62 (the U
census), Q64/Q65 (the ties on X, the Lin lifts) and Q72/Q73 (tie checks on their own maximisers) are the only hits. None
classifies the lifts on orbits 3, 5 and X under every principle, explains the tie on X, or tests a Fix-constrained
maximum. 0x66999966 appears nowhere in the record.

## What stays open

- **Does symmetry-first likelihood also pick the dictionary?** Maximise max_{σ ∈ Fix} Lik(D, σ) over all 768 classes,
  with the cond, bridge and evidence normalisations of Q64/Q65. It is cheap and exact. If one orbit wins under every
  normalisation, Fix-then-Lik is a single principle that fixes the (D, σ) pair. If not, record the split.
- **A native reason for "Fix first".** Q24 says A5 × ⟨I,R,S⟩ is the exact symmetry group of the action. Whether that
  forces the lift itself to be ⟨I,R,S⟩-fixed, rather than only covariant, is the question.
- The fibres 𝒯, ℤ_n and κ are still cited, not certified. Acceptance (b) is not yet stated.
