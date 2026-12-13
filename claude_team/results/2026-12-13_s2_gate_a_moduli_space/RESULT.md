# Gate A moduli space M at proved strength: nine slots, each with its moduli, the grade of its proof and its minimal cut. The record selects nothing unconditionally, couples only dictionary, lift and chronology, and never selects c or the transport even conditionally. The frame-time rule FT holds on 16 of the 96 Q24 orbits; inside the recorded base B it holds on orbit 1 only, while its square (ρ² permutes the frames) holds on all of B

- Problem: P2.2 (acceptance (b)), LEAD DIRECTIVE 2026-12-13 12:10: one CLASSIFICATION of M, each slot with its
  certified moduli at proved strength (established and agreed-partial results only as proofs, never pending ones) and
  the minimal postulate or external number that cuts it
- Lane: s2
- Type: CLASSIFICATION (the slot structure of M, audited), with one new exact CLASSIFICATION inside it (the frame
  totals of all 768 classes, Part B)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-13, `certificate.py`: exit 0, 123 checks in 12.3 s, about 11.6 s of which re-runs the
  archived Q65 certificate unmodified. Exact throughout: ℚ(√5) from the engine for the icosahedron, integer
  combinatorics for totals and orbits, sympy for the symbolic identities. `--negative-control` cites the pending
  `s2.gate_a_lift_fibre` as a proof support and exits 1 in the grade audit. Team CI: run 49109984141 (commit
  1a7fc2a), PASS; this check pass in 13.89 s.
- Check: `s2.gate_a_moduli_space`

## How to read the grades

Every proof support of every slot carries one grade, and the certificate's Part G enforces it by reading `STATE.md`:

- **E**: established. Only `s2.gate_a_ledger` (P2.1) is established for Gate A.
- **P**: an agreed clause of a partially reviewed result. These are `s2.gate_a_c_obstruction` (Lemma 1, Theorem 2,
  Classification 3) and `s2.gate_a_ft_native_six_cycle` (native isometries act on the axes by A only). Corollary 4 of
  the c obstruction is not used.
- **R**: record. An archived certificate cited by a row of the established ledger. All 66 of those were re-executed,
  exit 0, by the red-team farm job `redteam-rerun66-gate-a-ledger`.
- **H**: executed here (Parts B, L, N, T and M).

Fourteen pending s2 results appear only as context. The certificate checks that none of them is a proof support, and
it prints each one's current review state. A later promotion does not fail the check: a P support that becomes
established still passes.

## Statement

**Theorem (CLASSIFICATION of M at proved strength).**

**1. The slots.** The eight data of the established ledger map onto nine slots of M and two functions on M:

| ledger datum | goes to |
|---|---|
| dictionary | slot D |
| lift | slot σ |
| coefficient_c | slot c |
| transport | slot T |
| clock | slot m |
| time_generator | slots n, ℛ, a and dt |
| source_weights | a function of D: (4,2,2,0) on orbit 1 only (ledger) |
| chronology | a function of (D, σ, c) in the K_c construction. In Q68's bridge construction the Q₂-supported doubly stochastic kernels form [0,1]³²; Q72 cuts that family to B_D, a function of D, only by the joint premise (time reversal, bridge) |

So M = ⊔_D ({D} × Σ_D) × C × 𝒯 × ℤ/24 × ℤ × ℛ × A × Δ, read slot by slot from the table below.

| slot | moduli at proved strength | grade | recorded cuts (conditional) | minimal cut |
|---|---|---|---|---|
| **D** dictionary class (the base slot) | 768 proper-A5 classes = 96 Q24 orbits. The record base B = {1, 3, 5, X} is four orbits, one per conditioning premise | H (768, 96), E + R (Q11–Q12, Q64, Q65, Q72, Q73, Q77) | one-step likelihood (Q64) or uniform bridge (Q65) → 1; n-step admissibility conditioning, n = 3..11 → 3; n = 12..30 and the Doob limit → X; admissibility treated as data → 5 (all Q65). Inside orbit 1, bridge + clock compatibility narrows to the 4-class half {D0, I D0, RS D0, SR D0} (Q73). Q77 identifies that half as the forward chronology, under time reversal + clock compatibility | one conditioning premise, a choice among four incompatible recorded ones. FT is not a cut on its own (Part B) |
| **σ** lift | 2³² URT lifts (32 predecessor blocks {y, y+32}). 64 ⟨I,R,S⟩-fixed, none A5-invariant (Q61); 16 tied on X (Q65) | H, E + R | every recorded selection is σ₁, jointly with D | the premise that cuts D, except over X, where no recorded single principle breaks the 16-way tie |
| **c** in K_c = H + c·Abar_D | (0, ∞) on every base orbit. A spectral principle sees c only through finitely many affine lines | P (Lemma 1, Theorem 2, Classification 3), E | none: c is never selected, even conditionally (E) | a postulate naming one crossing value (36, 36, 27 or 39 candidates on orbits 1, 3, 5, X), or a number from outside Gate A, such as P1's gauge-invariant pole. Monotone and single-ratio principles select nothing (P) |
| **T** transport in y_{t+1} − e^{2iθ}T y_t | End_ℂ(ℂ⁶⁴), the clock-gauge covariant real-linear maps; unitary URT transports U(2)³² (Q127) | H (covariance ⟺ B = 0), R (Q104: gauge, periodicity and vacuum bounds hold for every linear T) | none: never selected, even conditionally (E) | a named transport postulate: T = I, Q, P_σ or T_H |
| **m** 24-clock mode | ℤ/24: the 24 modes ψ_m = 2θ − 2πm/24 are pairwise distinct mod 2π, and none is 0 mod 2π, so the golden-holonomy exclusion removes none | H, R (Q92) | m = 9 is Q57's fixed-norm minimum, which needs the energy and scale premises together | a scale (unit-norm) postulate with the energy premise (Q57); otherwise free |
| **n** branch of the time generator | ℤ: the real logarithms of M = (π/e)R(θ) are exactly L_n = (ln π − 1)I + (θ + 2πn)J, with θ = 2π/φ² | H (re-derived), R (Q59) | none (free under golden arithmetic, E) | minimal Frobenius norm gives n = 0 uniquely (H) |
| **ℛ** time reading | at least 2 points: Euclidean time vs Hamiltonian flow. This is a lower bound, not a classification | R (Q59 C4) | none | reflection positivity / Wick rotation → A; the complex structure → B |
| **a** contact scale (Q119) | (0, ∞). The 60 minimisers are scale-blind; the gap is a(√5 − 1) | R (Q119) | none | unit contact gap → a = φ/2, a normalisation postulate |
| **dt** heat-bath step (Q126) | every 0 < dt ≤ 1/13 is valid. The exact fibre (0, 1/r_max] is pending (context) | R (Q126) | none | a normalisation postulate: the largest stochastic step, or the archived dt = 1/13 as a declaration |

**2. Coupling.** In the established ledger the only data selected or narrowed jointly (in one row, under one premise
set) are dictionary, lift and chronology (Q64, Q65, Q72, Q73). Every other conditional selection is a single-datum
cell: source weights (Q82, pole data), clock (Q57, energy + scale). c, the transport and the time generator are never
selected, even conditionally. No recorded premise is unconditional: 0 of 80 cells select.

**3. Minimal cuts.**
- At the strength of the record, a postulate set cuts M to a point only if it constrains each of the nine slots. The
  coupled block D–σ–chronology counts once, except over X.
- Two slots have no recorded cut at all: c and T. For these the minimal cut is a new named postulate. For c it can
  instead be a number from outside Gate A (P1's pole), as the agreed clauses of the c obstruction state.
- The n-cut (principal branch) is computed here. The a- and dt-cuts are normalisations.
- The D-cut is a choice among four recorded premises that select four different orbits.

**4. The base slot and FT (new, exact; Part B).** Here are the facts on all 768 classes.
- The 15 bisectors of the axis pairs form five orthogonal frames, the A5-invariant synthematic total. Pull it back to
  the digits through π(j) = D[j] div 2. Each of the 6 synthematic totals of the digits then occurs on exactly 128
  classes.
- The digit rotation ρ: j ↦ j + 1 acts on the 6 totals with orbits of sizes 1, 2 and 3. It fixes only
  T₀ = 01|23|45 02|14|35 03|15|24 04|13|25 05|12|34.
- (i) **FT**, "ρ permutes the frames" (T_D = T₀), holds on exactly 128 classes, a union of **16 of the 96 Q24
  orbits**. So FT alone leaves 16 orbits.
- (ii) Inside B, FT holds on **orbit 1 only**.
  - Orbits 3 and X pull back the same total T_a.
  - Orbit 5 pulls back T_b = ρT_a.
  - {T_a, T_b} is ρ's 2-cycle. Each of T_a and T_b holds on 16 Q24 orbits.
- (iii) Hence **FT₂, "ρ² permutes the frames", holds on all of B**: 384 classes in all, the three totals T₀, T_a, T_b.
  On B, the ρ-stabiliser of the pulled-back frames is ⟨ρ⟩ on orbit 1 and ⟨ρ²⟩ on orbits 3, 5 and X.
- So FT is a base cut only relative to B. With B it is equivalent to "orbit 1".
- FT is itself a postulate. The agreed clause of `s2.gate_a_ft_native_six_cycle` shows that all 14400 isometries of
  the 600-cell act on the axes by A only, so no native symmetry tested supplies FT's six-cycle.

## Proof / construction

`certificate.py`, run from this folder:

- **Part E** reads the established `ledger.toml`: 39 rows, 80 cells, verdict counts and selections. It maps every
  datum and computes the jointly selected data row by row.
- **Part G** parses `STATE.md`, extracting the established ids and the partial rows with their agreed clauses. It
  requires every proof support of every slot to grade E, P, R (a ledger row with checks) or H. It requires that no
  context id is a proof support, and it prints each context id's review state.
- **Part B** uses the engine's icosahedron in exact ℚ(√5):
  - The edge relation is dot = φ.
  - The bisector of axes a, b is v_a + v_b over the adjacent antipode. Frames are the sets of mutually orthogonal
    bisectors.
  - The A5 invariance of the total is checked for all 60 rotations.
  - The 6 totals are enumerated on 6 points, and ρ acts on them.
  - T_D is computed for all 768 engine classes, and the 96 engine Q24 orbits are tested against it.
  - B comes from the archived Q65 certificate, executed unmodified (`O1`, `O3`, `O5`, `X`).
- **Part L** checks the predecessor blocks and that σ₀ and σ₁ are lifts.
- **Part N** (sympy):
  - θ/π = 3 − √5, which is irrational and lies in (0, 1).
  - The commutant of R(θ) is span{I, J}, and exp(aI + bJ) = e^a R(b).
  - The determinant forces a = ln π − 1, and b ∈ θ + 2πℤ.
  - The Frobenius norm is minimised only at n = 0 (2π − θ > θ).
- **Part T** (sympy): T(e^{iα}y) − e^{iα}Ty = (e^{−iα} − e^{iα})Bȳ. At α = π/2 and y = e_j this is −2i·B e_j, so
  covariance for every α holds iff B = 0.
- **Part M** (sympy): ψ_m/π = 2(3 − √5) − m/12 is irrational, and (ψ_m − ψ_m′)/π = (m′ − m)/12 ∉ 2ℤ for m ≠ m′ in 0..23.
- **Part P** asserts the nine-slot table.

## Scope (the hypotheses this holds under)

- "Moduli at proved strength" means at the strength of the grades above. Slots graded R hold at the record's strength:
  the archived statements, whose certificates were re-executed by the established ledger. ℛ is a lower bound only.
- The "minimal cut" column names the weakest recorded or computed premise that cuts each slot. It does not prove that
  no other native principle could cut it. This is an independence statement for the record, not a proof that Gate A
  cannot be closed.
- Within an orbit, D keeps 8 classes, related by I, R and S. The record narrows them only under clock compatibility
  (Q73, Q77).
- C (the K_c family, 2026-11-10) and 𝒯 (the clock term, Q104) are coordinates of two different archived
  constructions. A postulate that identifies them would merge the two slots, and it would count as a postulate in its
  own right.
- The genuine-modulus witnesses of the pending `s2.gate_a_independence` (T4 parity masses, K2 exact step fibre) are
  **not** used. Each slot here is non-singleton by its own graded support: D (768), σ (2³²), c (Lemma 1, Theorem 2),
  T (End_ℂ), m (24), n (ℤ), ℛ (≥ 2), a ((0, ∞)), dt ((0, 1/13]).
- FT and FT₂ are statements about the pulled-back frame total. Its signs (the frame rule FR) are in the pending
  `s2.gate_a_frame_rule` and are not used. No measured value enters, and δ⋆ and δ_cl do not enter.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s2.gate_a_ledger` (P2.1) | the 80-cell record Q58–Q127 + adjacent rows | established (red-team AGREE) | read here (Part E); its 66 certificates re-run by the farm job |
| `s2.gate_a_c_obstruction` | c: lines, crossings, (M1)/(M2)/(O) | partial, nothing disputed; Lemma 1, Theorem 2, Classification 3 agreed | cited at the agreed clauses; not re-run (64 s) |
| `s2.gate_a_ft_native_six_cycle` | FT from native isometries and the 24-clock | partial, nothing disputed; Theorem 1 agreed | cited at the agreed clause |
| `s2.gate_a_independence` (2026-12-04) | the first M: 7 slots, T1, N2, K1, K2 | pending | not used as proof; T1 and N2 re-derived here independently; slot m added; grades attached |
| `s2.gate_a_frame_rule`, `s2.gate_a_base_slot_obstruction` | FR, FT, the W commutant | pending | context only; Part B re-derives the totals from the coordinates independently |
| Q65 (`research_archive/2026-11-13_q65_horizon_conditioned_selection/`) | the base B = {1, 3, 5, X} | archived, record | executed unmodified (Part B) |
| Q57, Q59, Q61, Q64, Q68, Q72, Q73, Q77, Q92, Q104, Q119, Q126, Q127 | the cells listed in the table | archived, record | through the established ledger's re-run |

I searched `claude_team/` and the archive for "moduli", "independence", "synthematic", "total", "ρ²" and "FT2". The
pulled-back totals appear only in `s2.gate_a_frame_rule` (pending). That result has 128 classes per total, but it does
not record the ρ-orbit sizes, that orbits 3 and X share a total, or that ρ² preserves the frames on all of B. No
earlier M carries the clock mode m or a proof grade per slot.

## What stays open

- **c** waits on P1's gauge-invariant pole. When it arrives, pose "c from the pole" as one exact equation on the line
  table of `s2.gate_a_c_obstruction`.
- **FT** waits on Con, as postulate or not. FT₂ holding on all of B is an exact fact. It is a structural reason to ask
  whether the record's four conditioning premises all respect a two-step frame time. That is one finite check per
  premise. It is not a new FT candidate.
- **T** and **ℛ** have no recorded cut. ℛ is a lower bound. Classifying the conservative real-time generators would
  make it exact.
- **Reviews.** The constituents graded only as context (fourteen pending s2 results) would raise the strength of
  several rows once agreed.
