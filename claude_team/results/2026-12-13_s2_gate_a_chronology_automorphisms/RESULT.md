# The full symmetry group of the twirled chronology: on all 768 classes Aut_S64(S_D) = G_D × ⟨I⟩ (order 120), and S_D sees the dictionary only up to a group of order 4. There are 192 distinct chronologies, each on exactly 4 classes {D, I·D, γ·D, I·γ·D}, with γ outer on the axes

- Problem: P2.2, the coupled dictionary–lift block of M (s2 RESUME Next 1, left open by `s2.gate_a_lift_covariance_all_lifts`)
- Lane: s2
- Type: CLASSIFICATION (all 768 classes, exhaustive): the full permutation symmetry group of S_D (Parts A–C), and the
  fibres of D ↦ S_D (Part D)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-13, `certificate.py`.
  - exit 0, 35 checks in 63.6 s. About 11.5 s of that re-runs the archived Q65 certificate unmodified.
  - The orbit–stabiliser count on all 768 classes takes about 19 s. The complete enumeration on 56 classes takes
    about 13.5 s, and VF2 about 7 s.
  - Exact throughout: the engine's integer S_D, integer colour refinement, and every automorphism re-verified on all
    4096 entries.
  - `--negative-control` smuggles the lift σ₁ into K_D on one class, and the run exits 1 at the first Part A check.
  - `team_ci.py run --only s2.gate_a_chronology_automorphisms` passes (64.3 s).
  - Team CI: see the notebook entry.
- Check: `s2.gate_a_chronology_automorphisms`

## Reading of the task

RESUME Next 1 of 18:35 asked: "Compute Aut_S64(S_D) for the 4 base orbits and engine orbits 1, 42, 61. Does it equal
G_D × ⟨I⟩ (order 120)?" It was marked "Lead to decide". No Lead run since 12:10 decided it, so this session reads it as
the one finite check that closes the symmetry line of the D–σ block. The previous two results tested lifts and lift
squares case by case. The whole symmetry group replaces that case analysis (README §7).

- The check runs on all 768 classes, because that is cheap.
- The certificate showed that Aut(S_D) is shared by exactly four classes. That raised a second finite question: which
  classes share S_D? It is answered in Part D, because it bounds what any principle that reads D through S_D can
  select.
- No new premise enters.

Notation:
- S_D is the engine's `twirled_chronology(D)`: the integer 64 × 64 matrix in history coordinates (Q64's S_hist).
- G_D = {idx_D⁻¹ ∘ p ∘ idx_D : p one of the 60 rotations on codes} is the twirl group in history coordinates. I is the
  complement h ↦ h ⊕ 63. K_D = G_D × ⟨I⟩.
- Aut(S_D) = {g ∈ S₆₄ : S_D[gh, gk] = S_D[h, k] for all h, k}.
- Signed digit maps are written (π, s), with bit π(i) of g(h) equal to h_i ⊕ s_{π(i)}. ρ is the digit rotation j ↦ j+1.
- Orbit names 1, 3, 5, X are Q65's. Other Q24 orbits go by the engine's index: record base 1, 3, 5, X = engine 5, 57,
  82, 10; the ρ²-fixed orbits are engine 1, 42, 61.

## Statement

**Part A (CLASSIFICATION, all 768 classes).** For every class D:

  **Aut(S_D) = G_D × ⟨I⟩, of order 120.**

- The inclusion ⊇ is the definition of the twirl. S_D = Σ_{g∈G_D} P_gᵀ Q2 P_g, which the certificate checks entry by
  entry. I commutes with G_D and preserves Q2, since succ(h ⊕ 63) = succ(h) ⊕ 63. The certificate checks K_D as 120
  distinct symmetries on every class.
- Equality is computed by orbit–stabiliser. Take v1, the first point of the smallest refined colour cell. On every class:
  - Aut·v1 = K_D·v1, with 12 points;
  - the stabiliser Aut_{v1}, enumerated exhaustively, has 10 elements;
  - so |Aut| = 120.
- On 32 classes (engine Q24 orbits 5, 14, 21, 30; engine 5 is record orbit 1), colour refinement leaves v1's cell at 24
  points. Exhaustive existence searches show that the 12 points outside K_D·v1 are images of v1 under no automorphism.

**Part B (two independent re-derivations).**
1. On the 56 classes of the seven named Q24 orbits (record base 1, 3, 5, X and the three ρ²-fixed orbits), the complete
   individualisation–refinement search does not use K_D. It returns exactly 120 automorphisms, equal to G_D × ⟨I⟩ as a
   set.
2. networkx VF2 (`DiGraphMatcher`, with edge weights and self-loop weights as attributes) counts exactly 120
   automorphisms on each of the seven minimal classes.
3. The URT digraph Q2 (h → 2h, 2h+1 mod 64) has Aut(Q2) = {1, I}, by both methods.

**Part C (structure of the symmetry group, all 768 classes).**
1. Every permutation symmetry of S_D is a signed digit map. Its digit action has kernel ⟨I⟩. Its image is a transitive
   A5 ≅ PSL(2,5) ⊂ A6, with cycle types 1⁶ (1), 2²1² (15), 3² (20) and 5·1 (24), and no 6-cycle.
2. Aut(S_D) ∩ Aut(Q2) = ⟨I⟩. This is checked element by element on all 768 classes. The complement is the only
   symmetry that the chronology shares with the bare URT graph.
3. **No symmetry of any S_D is a 1-step successor permutation, so no lift of the 2³² is one.** The structural reason:
   Aut(S_D) ⊂ B6, the only lifts in B6 are σ₀ and σ₁ (Q62 C2), and both act on the digits as the 6-cycle ρ, which
   PSL(2,5) does not contain.
4. The 2-step successor symmetries are exactly σ₀² = (ρ², 0), on the 24 ρ²-fixed classes, and σ₁² = (ρ², 3), on record
   orbits 1, 3 and 5. There is at most one per class, and X has none.
   - ρ² lies in the digit image on exactly 384 classes (FT₂), always with the two sign masks s and s ⊕ 63.
   - Those 384 classes contain B and both lift-covariant sets.
   - This re-derives Parts B1–B3 of `s2.gate_a_lift_covariance_all_lifts` as group membership, without its successor
     search.
   - That result's Part C URT-edge profile, computed over G_D × ⟨I⟩, is now known to be the profile of the full
     symmetry group.

**Part D (CLASSIFICATION of the fibres of D ↦ S_D).**
1. **S_D takes exactly 192 distinct values on the 768 classes, each on exactly 4 classes.**
2. The fibres are exactly the orbits of N/A5. Here N is the set of signed axis permutations that normalise the A5 code
   action:
   - |N| = 240;
   - its axis parts are all 120 elements of PGL(2,5), each with exactly 2 sign masks;
   - the 120 elements of N whose axis part lies in the outer coset PGL(2,5) ∖ PSL(2,5) supply γ.

   So fibre(D) = {D, I·D, γ·D, I·γ·D}, and there is no other coincidence. The reason: idx_{qD} = q ∘ idx_D, so
   G_{qD} = idx_D⁻¹ (q⁻¹ A5 q) idx_D = G_D and S_{qD} = S_D. The certificate also checks S_{qD} = S_D directly on
   transformed dictionaries, with the engine's own `twirled_chronology`.
3. Aut(S_D) is a complete invariant of S_D. It is constant on each fibre and distinct across fibres: 192 distinct
   subgroups of S₆₄.
4. **16 Q24 orbits are unions of two fibres.** They include all of B = {1, 3, 5, X} and the three ρ²-fixed orbits. They
   are engine 1, 5, 10, 14, 21, 30, 33, 42, 50, 54, 57, 61, 70, 77, 82, 89. **The other 80 Q24 orbits pair up into 40
   pairs with identical sets of chronologies.**

## Consequence for M

- **The symmetry line of the D–σ block is closed.** Every permutation symmetry of the chronology is a twirl element or
  the complement. Lift covariance, FT₂ and the URT-edge profile are all statements about which elements of this one
  group of order 120 are successor maps. No hidden permutation symmetry exists that could supply a mechanism for σ₁
  over σ₀. That mechanism must come from the values of S_D, such as the Q64 likelihood, or from another object.
- **S_D sees the dictionary slot only modulo {1, I, γ, Iγ}.** Take any principle that reads D only through S_D, as
  Q64's `conditioned_likelihood(S)` and the lift tests of the last two s2 results do. Its selections are unions of
  fibres of 4 classes, and on 80 of the 96 Q24 orbits it cannot tell an orbit from its partner. So for such principles
  the 768-class D slot of M has at most 192 distinguishable points. Each base orbit is two fibres, which matches
  Q77's two distinct chronologies on orbit 1.
- γ acts on the axes by the outer class of A5. The base-slot obstruction found that this class lives on the Hopf carrier
  only in the Galois twin W′. Here the outer class acts on dictionaries as an **exact invariance** of S_D: no function
  of S_D distinguishes D from γ·D. Whether this bears on FT's outer involution is not decided here.

## Proof / construction

`certificate.py`, run from this folder:

- **Search.** The colour refinement is canonical. New colours are indices into the sorted table of distinct signatures:
  each signature is a vertex's own colour together with its sorted out- and in-(weight, colour) multisets. So
  refinement commutes with isomorphisms, and two colourings can be matched only if their traces agree.
  - The domain path of individualised points is fixed. The image side branches over the whole matching cell, pruned
    only by trace equality, which is a necessary condition.
  - Every automorphism g therefore survives along the path (g v1, g v2, …). Every leaf is a candidate permutation,
    verified on all 4096 entries.
  - `search(S)` lists Aut(S) completely. `first_images` restricts the image of v1, for the stabiliser and the existence
    tests.
- **Part A.** For each class: build K_D and verify it. Take v1 and its refined cell. Run an existence search for each
  cell point outside K_D·v1 (none succeeds), then enumerate Aut_{v1}. |Aut| = |Aut·v1|·|Aut_{v1}|.
- **Part B.** The complete search on the 56 named classes is compared with K_D as sets. VF2 on the seven minimal
  classes and on Q2.
- **Part C.** Each element is decoded as a signed digit map. The digit image, kernel and cycle types are read off. The
  1- and 2-step successor properties are tested element by element. The record base B is read from the archived Q65
  certificate, executed unmodified.
- **Part D.** The 46,080-element group B6 is reduced to the 720 axis permutations, of which 120 normalise A5's axis
  image, and then to the sign masks that normalise the full code action: 240. The fibres of D ↦ S_D, as byte-equal
  matrices, are compared with the N-orbits of classes.

## Scope (the hypotheses this holds under)

- "Symmetry" means a permutation symmetry: simultaneous row and column permutation of the engine's integer S_D in
  history coordinates. The following are not classified here:
  - monomial, signed or general linear maps, and antiunitary maps;
  - K_c and the bridge kernels B_D;
  - the code-coordinate operator S_code. Q40's review counts 372 distinct twirled operators on 384 inversion classes
    in that different frame. That count is not compared with Part D's.
- Part D concerns S_D only. A principle that reads D through another object (the hidden carrier, the frames, the
  dictionary-indexed sources) can separate fibre mates. This result does not claim that Q65's four conditionings read D
  only through S_D.
- The classification does not rely on colour refinement being complete. Where it is not (32 classes), existence
  searches settle the orbit.
- No measured value enters. δ⋆ and δ_cl do not enter.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| Q62 C1 (`research_archive/2026-11-12_q62_lift_carrier/`) | Aut_S64(P13) = signed A5 × ⟨I⟩ (120) | archived, record | not used: P13 is a different operator; same kind of statement |
| Q62 C2 | the lifts that are signed bit permutations are σ₀, σ₁ (digit 6-cycles) | archived, record | used in Part C3's structural reason; the computed check is direct |
| Q40 review (`research_archive/2026-11-11_q40_review_operator_equality/`) | 372 distinct twirled operators on 384 inversion classes (code coordinates); orbital lemma | archived | not re-run; a different frame from S_hist |
| Q77 (`research_archive/2026-11-13_q77_exact_clock_split/`) | S_{RS D₀} = S_{D₀} exactly; two distinct chronologies on orbit 1 | archived, record | consistent with Part D (orbit 1 = two fibres); the identity of D₀'s mates not re-checked |
| `s2.gate_a_lift_covariance_all_lifts` (12-13 18:35) | B1–B3 by successor search; the full group left open | pending review | its B1–B3 re-derived here as group membership (Part C3–C4) |
| `s2.gate_a_ft2_not_rho2_symmetry`, `s2.gate_a_moduli_space` | FT₂ ⟺ ρ² in the twirl group's digit action; B ⊂ FT₂ (384 classes) | pending review | context only; Part C4 recounts 384 directly |
| `s2.gate_a_ledger` (established) | the record base B | established | B read from Q65, executed unmodified |

I searched `claude_team/`, `research_archive/` and `docs/` for "Aut(S_D)", "automorphism group of the twirled", "permutation
automorphism", "distinct twirled", "distinct chronologies", "same twirled", "S_D coincide" and "4-to-1". Only Q62 C1, the
Q40 review and Q77 are on point. No record computes the full symmetry group of S_hist, or the 192-value fibre map in
history coordinates.

## What stays open

- **Which of Q65's four conditionings read D only through S_D?** For those, the result is automatically a union of
  fibres, and each base orbit is two fibres. One finite audit of the Q65 code would settle it.
- **σ₁ over σ₀** has no symmetry explanation: the full group is known and contains neither preference. A mechanism must
  use the values of S_D, as Q64's likelihood does, or another object.
- **The 40 orbit pairs.** Paired Q24 orbits carry identical chronologies. A Gate A selection that names a Q24 orbit is
  meaningful against S_D only on the 16 self-paired orbits, and B lies among them. Whether "B is self-paired" is
  structural is open: 16 of 96 orbits are, so it is not automatic.

## Final comparison (measured values, if any; never used upstream)

None. No measured value is used or compared.
