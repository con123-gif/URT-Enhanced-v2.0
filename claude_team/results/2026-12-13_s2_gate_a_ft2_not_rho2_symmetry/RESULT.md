# Why does the record base lie in FT₂? Not by a ρ²-symmetry of the conditioning. FT₂ means "the twirl group contains the two-step digit rotation", and the square of the selected lift σ₁ is a symmetry of the twirled chronology on exactly record orbits 1, 3 and 5

- Problem: P2.2 (the base slot of M). This answers the open question of `s2.gate_a_moduli_space` and s2 RESUME
  item 1 of 2026-12-13: is B ⊂ FT₂ structural?
- Lane: s2
- Type: OBSTRUCTION (Part A), with one LEMMA (Part B) and two exact CLASSIFICATIONS (Parts E and F)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-13, `certificate.py`: exit 0, 57 checks in 39.2 s, of which 14.4 s re-runs the archived
  Q65 certificate unmodified. Exact throughout: integer S_D from the engine, Fractions, integer combinatorics, ℚ(√5)
  for the icosahedron.
- Team CI:
  - Parts A–E: run 49141646943 (commit 1f1efa7) PASS; this check pass in 43.21 s.
  - Part F was added in the follow-up commit; its CI run is recorded in the s2 notebook.
- Check: `s2.gate_a_ft2_not_rho2_symmetry`

## Reading of the task

The lane's RESUME item 1 asked whether the four recorded conditioning premises are invariant under the two-step digit
rotation acting on dictionaries, D ↦ D∘ρ², with (D∘ρ)[j] = D[j+1]. That is tested exactly (Part A). The test came out
negative, so I also tested the signed form of the same rotation, the one the URT lifts themselves induce (Part E). The
Lead had not confirmed or vetoed item 1 by 17:20. The 13:21 session claimed it and stopped without output. This session
finishes it as one bounded check, in line with the anti-grind directive (no new premise is tested).

Notation as in `s2.gate_a_moduli_space`:
- D is a signed dictionary: digit j goes to axis D[j] div 2 with sign D[j] mod 2. There are 768 proper-A5 classes and
  96 Q24 orbits.
- T_D is the pulled-back frame total.
- ρ: j ↦ j + 1 is the digit rotation. FT means ρT_D = T_D, and FT₂ means ρ²T_D = T_D.
- B = {1, 3, 5, X} are the four recorded base orbits (Q64 and Q65).
- S_D = Σ_{g∈A5} τ_g^T Q₂ τ_g is the twirled chronology in history coordinates, where τ_g = D⁻¹gD.
- G_D = {τ_g} is the twirl group, acting on histories by signed digit permutations.

## Statement

**Part A (OBSTRUCTION).** B ⊂ FT₂ is not a consequence of a ρ²-symmetry of the record's conditioning.
1. Take any of the recorded premises: the Q64 one-step likelihood, the Q65 uniform-marginal bridge, the one-step Bayes
   marginal and mode, the n-step admissibility conditioning for n = 3..11 or n = 12..30, the Doob limit, and
   admissibility treated as data. Its unique maximising Q24 orbit (strict, as Q65's certificate asserts and executes)
   is **not ρ²-stable**. So no recorded objective is invariant under D ↦ D∘ρ².
2. Every base orbit's ρ²-image is disjoint from it, split 4 + 4 over two other Q24 orbits.
3. The exact invariance counts, f(D∘ρ²) = f(D) on the 768 classes, are:
   - 24 for the likelihood L₁, for the whole tuple (L₁, …, L₃₀), and for P(admissible);
   - 128 for the evidence.

   The likelihood is ρ²-invariant exactly on the 24 ρ²-fixed classes.
4. D ↦ D∘ρ² does not even preserve the Q24 partition, while D ↦ D∘ρ³ does.
5. The objectives are not invariant under the signed rotation σ₁² of Part E either. The counts are the same: 24, 24,
   24 and 128.

**Part B (LEMMA).** For all 768 classes, the digit action of the twirl group G_D is exactly Stab_{A₆}(T_D), a
transitive A5 of order 60.
- ρ² and ρ⁴ are even permutations. ρ, ρ³ and ρ⁵ are odd.
- Hence **FT₂ ⟺ ρ² (equivalently ρ⁴) is the digit action of an element of G_D**.
- FT, "ρ permutes the frames", is **never** realised by an element of any twirl group.
- So FT₂ is the strongest frame-time condition that can be a symmetry of the twirled chronology. FT can only be a
  postulate, which agrees with the agreed clause of `s2.gate_a_ft_native_six_cycle`.

**Part C (REDUCTION).** The digit reversal R = (05)(14)(23) acts on the six totals as one transposition. S₆'s outer
automorphism sends type 2³ to type 2·1⁴.
- R fixes T₀, T_a, T_b and one total T_c of ρ's 3-orbit.
- The totals met by a Q24 orbit are {T_D, RT_D}. So the 96 orbits are 64 single-total orbits (16 on each R-fixed
  total) and 32 mixed orbits (4 + 4 on the R-swapped pair).
- **FT₂ is exactly the 48 single-total orbits on T₀, T_a and T_b.** The 48 orbits outside it are the 32 mixed orbits
  and the 16 orbits on T_c.

**Part D (dead end).** The URT-edge mass m(D) = Σ_{h,b} S_D[h, 2h+b] does not explain B ⊂ FT₂.
- On B it is 520 (orbit 1), 800 (orbit 3), 848 (orbit 5, the global maximum) and 480 (orbit X).
- Classes outside FT₂ reach 656.

**Part E (CLASSIFICATION, the structural answer for three of the four orbits).** These are exact on all 768 classes.
1. **The lifts as signed digit rotations.** D∘σ₀ = D∘ρ. D∘σ₁ = (D∘ρ) with the wrapped digit's sign flipped (ε = 32).
   D∘σ₁² = (D∘ρ²) with ε = 48.
2. **The lifts that are chronology symmetries.**
   - σ₀ and σ₁ are symmetries of no S_D.
   - σ₀² (plain ρ²) is a symmetry of S_D on exactly 24 classes. These are the 24 ρ²-fixed classes: three Q24 orbits,
     all in FT₂, none in B.
   - **σ₁² is a symmetry of S_D, S_D[σ₁²h, σ₁²k] = S_D[h, k], on exactly 24 classes. These are exactly the record
     orbits 1, 3 and 5. X is not among them.**
3. As maps of classes, σ₁ stabilises orbit 1 only, σ₁² stabilises orbits 1, 3 and 5, and plain ρ² stabilises none.
4. The signed two-step rotation (ρ², ε) that fixes every class of an orbit is as follows:
   - ε = 15 on orbits 1, 3 and 5. This is σ₁²'s pattern 48 composed with the global complement I.
   - ε = 54 on X. This lies in the ⟨I, S⟩-coset {54, 9, 28, 35}, which avoids both squares 0 and 48 of the two uniform
     lifts.

**Part F (CLASSIFICATION on B, each orbit's own lift).** Every Q65 premise maximises over lifts through raw(D, σ),
and the bridge uses the same lift (Q65 result 1). Take the per-class maximising lifts:
- On every class of orbits 1, 3 and 5 the maximising lift is unique and equals σ₁. σ₁ is not a symmetry of S_D;
  **σ₁² is**.
- On every class of X there are 16 tied maximising lifts, none of them σ₁. **Neither any of them nor its square is a
  symmetry of S_D.**

So "the chronology is symmetric under the square of its own selected lift" holds exactly on orbits 1, 3 and 5. It fails
on X for every tied lift.

**Consequence.**
- For orbits 1, 3 and 5, B ⊂ FT₂ is structural. Each is a σ₁²-stable orbit with one total, so ρ² fixes its total.
  Moreover, these three are exactly the classes on which the selected lift's square is a symmetry of the twirled
  chronology.
- For X, FT₂ holds through a two-step symmetry that is not the square of σ₀ or σ₁, nor of any of X's own 16 tied
  maximising lifts (Part F). So X's FT₂ has no lift reason at all among the lifts the record selects.

What is **not** proved: why the four conditioning objectives pick σ₁²-symmetric orbits. They are not σ₁²-invariant
(Part A.5), so the link is a fact about where their maxima fall, not a symmetry consequence.

## Proof

`certificate.py`, run from this folder:

- **Totals and T_D.** These are rebuilt as in `s2.gate_a_moduli_space` Part B: engine icosahedron, bisectors and
  orthogonal frames, and the pull-back through D[j] div 2.
- **Part A.**
  - The archived Q65 certificate is executed unmodified. This gives O1, O3, O5, X and every strictness assertion.
  - The class maps D ↦ class_of(D∘ρᵏ) are checked to be bijections, and so is T_{D∘ρ²} = ρ⁻²T_D.
  - The certificate tests whether ρ² maps base orbits into themselves and whether it preserves the Q24 partition.
  - L_n (n = 1..30), P(admissible) and the evidence are recomputed from the engine's integer S_D with the Q64/Q65
    formulas. The certificate checks that they reproduce Q65's maximisers. Then it counts f(D∘ρ²) = f(D).
  - The logic of item 1: if f were ρ²-invariant, its maximiser set would be ρ²-stable. Q65 proves that set is one
    orbit exactly, and Part A shows that orbit is not ρ²-stable.
- **Part B.** The certificate enumerates A₆, computes each total's stabiliser (order 60), and computes the digit action
  of G_D = D⁻¹A5D from the engine's 60 signed axis actions. It checks equality with Stab_{A₆}(T_D) for all 768 classes,
  then the parities of the powers of ρ.
- **Part C.** R's action on the six totals; the totals per Q24 orbit; counts.
- **Part D.** URT-edge sums of S_D.
- **Part E.**
  - It solves index(h, D′) = index(σ(h), D) for a signed dictionary D′ and compares D′ with the stated signed
    rotations.
  - It tests S_D[σh, σk] = S_D[h, k] for σ ∈ {σ₀, σ₀², σ₁, σ₁²} on all classes, exactly as integer matrices.
  - It computes the stabilisation, the pointwise sign patterns and the invariance counts.
- **Part F.** For each class in B the certificate enumerates every maximising lift: the raw argmax with all tie
  resolutions. It tests that lift and its square as symmetries of S_D, exactly as integer matrices.
- **Remark (text proof).** A lift σ_β acts as a signed digit map only if β is constant. Bits 1..5 of σ_β(h) are
  h₀..h₄, so bit 0 must be h₅ ⊕ c for one constant c. So σ₀ and σ₁ are the only lifts that are signed digit
  rotations, and X's two-step symmetry (ε = 54) is the square of neither.

## Scope (the hypotheses this holds under)

- The dictionary action is precomposition with a digit permutation, unsigned (Part A) or signed (Part E), on the 768
  engine classes. Other actions on dictionaries are not tested. In particular, these are untested: actions through the
  Hopf carrier, and permutations of histories that are not signed digit maps.
- "The objectives" are the record's: Q64, and Q65's horizon n = 1..30, Doob limit, one-step Bayes, admissibility as
  data and bridge.
  - For the bridge and the Doob limit, non-invariance follows from Q65's strict unique maximiser alone. Their values
    are not recomputed here.
  - Finite horizons n > 30 are not covered. Q65 certifies only n ≤ 30 and the limit.
- Part E is a statement about S_D and the two uniform lifts. It does not prove that any conditioning must prefer
  σ₁²-symmetric chronologies.
- No measured value enters, nothing is fitted, and δ⋆ and δ_cl do not enter. FT stays a postulate (Con's decision
  list).

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s2.gate_a_moduli_space` (2026-12-13) | T_D on 768 classes; FT = 16 orbits; B ⊂ FT₂ (384 classes) | pending review | its Part B construction re-built here; not re-run |
| Q65 (`research_archive/2026-11-13_q65_horizon_conditioned_selection/`) | base B, strict maximisers for every premise | archived; re-executed by the established ledger | executed unmodified here |
| Q64 (`research_archive/2026-11-12_q64_conditioned_selection/`) | the likelihood, orbit 1, σ₁ | archived | through Q65 |
| Q61 (inverse limit, lifts fixed by C3 ⊂ A5; X not exceptional) | lift symmetry | archived (established-ledger row) | not re-run; context. The link between Q61's "exceptional" and Part E's σ₁²-symmetry is not tested |
| `s2.gate_a_frame_rule`, `s2.gate_a_base_slot_obstruction` | FR, FT, the Hopf W commutant | pending | context only |
| `s2.gate_a_ft_native_six_cycle` | native isometries act on axes by A | partial; Th 1 agreed | cited for the FT-postulate remark only |

I searched `claude_team/`, `research_archive/` and `docs/` with grep for "rho^2", "ρ²", "FT2", "FT₂", "sigma_1^2",
"σ₁²", "two-step", "digit rotation" and "twirl group".
- The relevant hits are `s2.gate_a_moduli_space` (which poses the question), `s2.gate_a_frame_rule` and
  `s2.gate_a_ft_native_six_cycle` (FT, FR, the six-cycle).
- The "σ₁²" and "sigma_1^2" hits in Q104, the shared log and Q161BV are the 24th power (P_σ₁²⁴ = I). Q104 also records
  σ₁⁶ = complement and σ₁¹² = id. That agrees with Part E.1: σ₁ is a signed digit rotation whose sixth power flips
  every digit. Q161BV records σ₁'s cycle type on histories (five 12-cycles, one 4-cycle).
- The other "rho^2" and "FT2" hits use other meanings: Q46's ρ, bot replays, an archive patch.
- "twirl group" has no hits.

No archived result relates the lift's square to the twirl group, or classifies the lift-symmetric chronologies.

## What stays open

- **Why the conditionings pick σ₁²-symmetric orbits.** None of the objectives is σ₁²-invariant, so the reason is not
  a symmetry. Which premise lands where is already fixed by Q65: three premises land in the σ₁²-symmetric orbits, the
  long-horizon and Doob premises in X. What is open is a mechanism. For example: does every element g of G_D that
  maps many URT edges to URT edges have digit action ρ^{±2} with σ₁'s sign pattern? Part D shows that total URT mass
  alone is not that mechanism.
- **X's two-step symmetry** (ρ², ε = 54) is the square of no uniform lift and of none of X's 16 tied lifts (Part F,
  answered here, negative). X's FT₂ therefore needs a non-lift explanation, or it is incidental.
- The relation to Q61's "exceptional" orbits (a C3 ⊂ A5 fixes a lift) is untested.
