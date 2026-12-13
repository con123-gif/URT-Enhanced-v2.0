# Lift covariance on the whole lift slot: of all 2³² URT lifts, none is a symmetry of any twirled chronology S_D, and a lift's square is one exactly for σ₁ on record orbits 1, 3, 5 and σ₀ on the three ρ²-fixed orbits (never on X). With D's own maximising lift the joint premise holds on 5 Q24 orbits, not 3, and FT added to it still leaves two orbits with two different lifts

- Problem: P2.2, the coupled dictionary–lift block of M. This settles s2 RESUME item 1 (the URT-edge profile of the twirl
  group on B) and the open lift question of `s2.gate_a_ft2_not_rho2_symmetry` (Parts E, F), at full strength
- Lane: s2
- Type: CLASSIFICATION (all 768 classes × all 2³² lifts, exhaustive), with one structural LEMMA (Part A)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-13, `certificate.py`: exit 0, 49 checks in 14.8 s, about 12.7 s of which re-runs the
  archived Q65 certificate unmodified. The exhaustive symmetry searches over all 768 classes take 0.8 s. Exact
  throughout: the engine's integer S_D, integer combinatorics, the engine's ℚ(√5) for the frames. `--negative-control`
  smuggles σ₁ into Λ(D) on orbit X and exits 1 at check B3. `team_ci.py run --only` passes (15.2 s). Team CI: see the
  notebook entry.
- Check: `s2.gate_a_lift_covariance_all_lifts`

## Reading of the task

The previous result (`s2.gate_a_ft2_not_rho2_symmetry`, review pending) found that σ₁² is a symmetry of S_D on exactly
record orbits 1, 3 and 5, and the lane's Ideas list proposed "lift covariance" (P_σ² S_D P_σ²ᵀ = S_D) as a candidate joint
premise that "would cut D to three orbits and pair them with σ₁". That was tested only for σ₀, σ₁ and X's 16 tied lifts.
Here it is decided for **every** lift σ_β, β ∈ {0,1}³², on every class, with no new premise. The method is a structural
reduction (Part A) that turns 2³² cases into two small exhaustive searches. RESUME item 1 (which elements of the twirl
group map the most URT edges to URT edges) is answered in Part C. No Lead run since 12:10 confirmed or vetoed item 1;
this session reads it as part of the coupled D–σ block of M, not as a new FT candidate.

Notation: σ_β(h) = (2h mod 64) + (h₅ ⊕ β_{h mod 32}), the engine's `sigma_lift`. "g is a symmetry of S_D" means
S_D[g h, g k] = S_D[h, k] for all 64 × 64 entries. A k-step successor permutation is a permutation g of the 64 histories
with g(h) ∈ 2ᵏh + {0, …, 2ᵏ − 1} (mod 64) for every h. Signed digit maps are written (π, s): bit π(i) of g(h) is
h_i ⊕ s_{π(i)}. Orbit names 1, 3, 5, X are Q65's; other Q24 orbits are named by the engine's index (orbits sorted by
their minimal class).

## Statement

**Part A (LEMMA, successor permutations).**
1. The 1-step successor permutations are exactly the 2³² lifts σ_β, and β ↦ σ_β is injective. (h and h + 32 share
   their successor pair, so a bijection must split it; σ_β(x) = 2x + β_x.)
2. Every lift square σ_β² is a 2-step successor permutation. On the block {y, y+16, y+32, y+48} → {4y, …, 4y+3} it
   depends only on β_y, β_{y+16}, β_{2y}, β_{2y+1}. It realises 16 of the 24 block bijections on 14 blocks, and 8 on
   y = 0 and y = 15, where a β bit repeats.
3. Of the 46,080 signed digit permutations, exactly 2 are 1-step successor maps, σ₀ and σ₁ (Q62 C2). Exactly 8 are
   2-step successor maps: ρ² and the twisted map (h₄ → bit 1, h₅ → bit 0), each with any signs on bits 0, 1. Exactly 2
   of the 8 are lift squares, σ₀² = (ρ², 0) and σ₁² = (ρ², 3), and each is the square of exactly one lift.

**Part B (CLASSIFICATION, all 768 classes, all 2³² lifts).**
1. **No lift σ_β, of all 2³², is a symmetry of any S_D.**
2. The 2-step successor permutations that are symmetries of S_D: exactly one on each of 48 classes, none on the other
   720. Each is a signed digit map: (ρ², 0) = σ₀² on 24 classes, (ρ², 3) = σ₁² on 24 classes. Every one is a lift square.
3. Λ(D) = {β : σ_β² is a symmetry of S_D} is therefore always ∅, {σ₀} or {σ₁}:
   - **Λ(D) = {σ₁} exactly on the 24 classes of record orbits 1, 3 and 5;**
   - Λ(D) = {σ₀} exactly on the 24 ρ²-fixed classes (engine orbits 1, 42, 61);
   - **on X, Λ(D) = ∅: no lift of the 2³² has its square as a symmetry of S_X.**

   So "lift covariance" holds on exactly 48 classes, six whole Q24 orbits. It does not cut D to the record base.
4. The joint premise **"S_D is symmetric under the square of one of D's own maximising lifts"** (the lift that every
   Q64/Q65 premise maximises over, the raw argmax) holds on exactly **40 classes = 5 Q24 orbits**:
   - record orbits 1, 3, 5, where the maximising lift is unique and equals σ₁;
   - **and engine orbits 1 and 61 (ρ²-fixed), where the maximising lift is unique and equals σ₀.**

   On the third ρ²-fixed orbit (engine 42) the maximising lift is unique and is neither σ₀ nor σ₁. On X the premise
   fails. So the Ideas entry's "it would cut D to three orbits" is **false**: over all 768 classes it leaves five, with two
   different lifts.

**Part C (the URT-edge profile on B; RESUME item 1).** For a symmetry g of S_D let N(g) be the number of the 128 URT
edges (h, 2h + b) that g maps to URT edges. The symmetry group checked is G_D × ⟨I⟩: G_D, the 60 twirl elements, and
the complement I, which is a symmetry of S_D and is not in G_D. The profile is constant on each base orbit.
- N(id) = N(I) = 128: the complement maps every URT edge to a URT edge, whatever D is.
- **On orbits 1, 3 and 5 the top non-trivial count is 64, attained by exactly four elements: σ₁² = (ρ², 3),
  σ₁⁻² = (ρ⁴, 48) and their complements (ρ², 60), (ρ⁴, 15).** The next count is 8 on orbit 1 and 32 on orbits 3 and 5.
- **On X the top non-trivial count is 32**, attained by one complement pair with digit map (1 3)(2 4), signs 30 and 33.
  That is not a rotation. The next count is 16.
- The 64 is structural: σ₁² commutes with σ₁, so it maps the 64-edge graph of σ₁ onto itself, and it maps every edge
  of the complementary graph of σ₀ off the URT edges.

So the answer to RESUME item 1 is yes: on orbits 1, 3 and 5 the most URT-compatible non-trivial twirl symmetries are
exactly the signed ρ^{±2} with σ₁'s sign pattern (and their complements), and on X they are something else.

**Part D (frame totals).** All six lift-covariant orbits lie in FT₂. FT (T_D = T₀) holds on record orbit 1 and on
engine orbit 61, and on none of the other four. Hence **FT together with the joint premise of B4 leaves exactly two Q24
orbits with two different lifts: (record orbit 1, σ₁) and (engine orbit 61, σ₀).** The Q64 likelihood separates
them, because orbit 1 is its strict maximiser, but then the conditioning premise is doing the cutting.

**Consequence for M.** Lift covariance, alone or with the record's own lift, or with FT added, is **not** a cut of the
D–σ block to a point. It cannot replace a conditioning premise, and it never reaches X. X's two-step symmetry is the
square of no lift at all (B3), so X's FT₂ has no lift explanation of any kind.

Minimal classes: record base 1 (0,2,4,6,10,9), 3 (0,2,5,7,8,11), 5 (0,2,5,10,7,8), X (0,2,4,7,9,10); ρ²-fixed engine
orbits 1 (0,2,4,6,8,11), 42 (0,2,4,11,7,8), 61 (0,2,5,7,10,9).

## Proof / construction

`certificate.py`, run from this folder:
- **Part A.** The block structure is checked directly. Lift squares are computed blockwise from four β bits and
  compared with the full square on five β. The 16/8 block counts are enumerated. All 46,080 signed digit maps are
  tested for the 1- and 2-step successor property. For each of the 8 two-step maps, every β with σ_β² equal to it is
  solved exactly: per block, all assignments of its β bits; then a consistent global assignment by backtracking. The
  solver recovers two generic lifts uniquely from their squares.
- **Part B.** For each class, `successor_symmetries(S_D, k)`, for k = 1, 2, enumerates **every** k-step successor
  permutation that is a symmetry of S_D. Per block it tries all bijections onto the block's targets. It prunes only by
  necessary conditions: equal sorted rows and columns, equal diagonal, equal within-block entries. Then it backtracks
  over blocks with the cross-block entries. The search is exhaustive, and every hit is re-verified on the full
  64 × 64 matrix. Λ(D) comes from solving σ_β² = g for each hit g (Part A's solver). The maximising lifts are the raw
  argmax of Q64/Q65, raw(x, b) = S[x, 2x+b]·S[x+32, 2x+1−b], with ties listed.
- **Part C.** G_D in history coordinates is h ↦ idx⁻¹(p(idx(h))) for the engine's 60 code rotations p. The certificate
  checks that all 60 and I are symmetries of S_D for one class per base orbit. The profile is constant on each orbit.
- **Part D.** The frames and the pulled-back total are rebuilt from the engine icosahedron, as in
  `s2.gate_a_moduli_space` Part B.
- The record base B is read from the archived Q65 certificate, executed unmodified.

## Scope (the hypotheses this holds under)

- "Symmetry" means a permutation symmetry of the engine's integer S_D (the A5-twirled chronology of the original
  transfer Q2 under dictionary D), entry by entry. Other chronologies (K_c, the bridge kernels B_D) are not tested.
- "Lift" means the 2³² support-respecting permutation lifts σ_β of Q59 H3. Unitary dilations (U(32), Q127) are not
  permutations and are outside this classification.
- Part C's group is G_D × ⟨I⟩. The full automorphism group of S_D is not computed. Parts B1–B3 do not need it,
  because they search all successor permutations directly.
- B4 uses the raw argmax that every Q64/Q65 premise maximises over (Q65 result 1). It is a statement about where that
  lift's square is a symmetry, not a new selection principle. Lift covariance is a premise, not a derived principle,
  and this result gives it no native reason.
- No measured value enters; δ⋆ and δ_cl do not enter.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s2.gate_a_ft2_not_rho2_symmetry` Parts E, F (2026-12-13 17:38) | σ₀, σ₁, σ₀², σ₁² and X's 16 tied lifts as symmetries of S_D | pending review | not re-run; B1 and B3 contain its Part E counts (24 classes each) and extend them from 18 lifts to all 2³² |
| Q62 C2 (`research_archive/2026-11-12_q62_lift_carrier/`) | the lifts that are signed bit permutations are σ₀, σ₁; no lift preserves P13 | archived, record | re-derived here (Part A3) for the successor property alone |
| Q62 C1 | the full S₆₄ automorphism group of P13 is signed A5 × ⟨I⟩ (120) | archived, record | not used: P13 is a different operator |
| Q59 H3, Q61, Q65 | the 2³² lifts; no A5-invariant lift; the base B and the raw-argmax lifts | archived, record | Q65 executed unmodified |
| `s2.gate_a_moduli_space` (P2.2) | the slot table of M; FT on 16 orbits, FT₂ on B | pending review | frames rebuilt the same way (Part D) |
| `s2.gate_a_lift_criterion` | s3's base criterion over all 2³² lifts (620 classes stationary for some lift) | pending review | not used; a different question |

I searched `claude_team/`, `research_archive/` and `docs/` for "lift covariance", "successor permutation", "Aut(S_D)",
"symmetries of S_D" and "permutation automorphism". Only Q62 C1 (on P13) and the previous s2 result are on point. No
record classifies the lift squares that are chronology symmetries over all lifts.

## What stays open

- **Lift covariance is not a cut.** It holds on six orbits, five with the record's own lift, and two even with FT added.
  A cut of the D–σ block still needs one of the four recorded conditioning premises. That choice is Con's, together
  with FT as a postulate or not.
- **Why the conditionings land on σ₁²-symmetric orbits** remains open as a mechanism. Part C shows that on those orbits
  σ₁^{±2} are the most URT-compatible non-trivial symmetries, at 64 of 128 edges. Part B4 shows that the same property
  also holds with σ₀ on two orbits the record never selects. A mechanism must explain why σ₁ wins there, and the Q64
  likelihood does.
- **X** has no lift-square symmetry at all. Its FT₂ is incidental to the lifts, or it needs a non-lift explanation.
- The full permutation automorphism group of S_D (beyond G_D × ⟨I⟩) is not computed. One finite check would settle it.

## Final comparison (measured values, if any; never used upstream)

None. No measured value is used or compared.
