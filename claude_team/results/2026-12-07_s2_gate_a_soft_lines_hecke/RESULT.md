# The soft 5-lines of K_c are natively named. On Walsh 2 and Walsh 4 the A5 orbital (Hecke) algebra of the 15 axis pairs acts on the multiplicity space of 5 as S3. On the bridge orbit Abar has equal 36° and 72° weights, so its four soft lines are exactly the eigenlines of the single orbital A60, and the 7/5 line is the vertex quadrupole carried through the edges. All 14 observed-dark walls now have a native partner. Within the base B, the frame rule picks orbit 1.

- Problem: P2.3 (the c-slot soft walls, and a conditional base reading). This answers RESUME HERE step 1 of the s2
  notebook (2026-12-06 22:36) and the first "What stays open" item of `s2.gate_a_dark_line_types`.
- Lane: s2
- Type: CLASSIFICATION, with a naming THEOREM, a strengthened OBSTRUCTION (named collisions) and a conditional base
  selection. It covers the commutant of A5 on Walsh 2 and Walsh 4 and the census of which orbital names the soft lines
  on all 768 classes.
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-07, `certificate.py`: exit 0, 55 checks in 12.7 s. This includes the archived Q65
  certificate, run unmodified (11.3 s). Arithmetic is exact throughout: int64 with an overflow guard, `fractions`,
  `python-flint` `fmpz_mat` ranks, and the engine's ℚ(√5). `--negative-control` exits 1. Locally,
  `team_ci.py run --only s2.gate_a_soft_lines_hecke` passes. Team CI: see the commit's run.
- Check: `s2.gate_a_soft_lines_hecke`

## Setting

K_c = H + c·Abar_D is the Q chronology (Q = Q₂/2, pulled through the dictionary D and A5-twirled), in code
coordinates, as in `s2.gate_a_c_structure` and `s2.gate_a_dark_line_types`. The code bit i selects a vertex of axis i.
The Walsh function χ_P, for an axis pair P = {i, j}, spans Walsh 2. Walsh 4 is spanned by χ_{P^c} = w₆₃·χ_P.

On both blocks Abar_D commutes with A5. The A5 content of each block is 1 + 4 + 2·5. The two soft lines on each block
are the eigenvectors of Abar inside the 10-dim 5-isotypic part. On the bridge orbit they are (16, 7/5) and (16, 29/15)
on Walsh 2, and (16, 22/15) and (16, 6/5) on Walsh 4. The question was whether any native operator has them as
eigenlines. The earlier result showed that the native 5-sources tested there do not.

## Statement

**Lemma 1 (Seidel conjugation; exact).**
- The six axes are equiangular. For each axis pair, exactly two of the four vertex pairings are icosahedron edges, and
  both carry the same sign s_P.
- With S = diag(s_P), every signed code rotation on Walsh 2 becomes a 0/1 permutation matrix. The permutation is the
  rotation's action on the 15 unordered axis pairs, which are the 15 two-fold axes. So Walsh 2 ≅ ℝ[15 pairs].
- Walsh 4 carries the identical 60 matrices, because w₆₃ is A5-invariant.
- The Walsh-2 part of each of the 30 edge indicators is s_P χ_P / 4, on its own axis pair. So the edge incidence factors
  through the 15 pairs, and e_P = s_P χ_P is the edge basis of Walsh 2.

**Classification 2 (the orbital algebra; exact).** A5 has exactly 6 orbitals on the 15 axis pairs. Each orbital is
labelled by the angle between its two two-fold axes; the cos² values are exact in ℚ(√5).

| Orbital | Angle | cos² | Valency | Combinatorics |
|---|---|---|---|---|
| I | 0° | 1 | 1 | same pair |
| F₊, F₋ = F₊ᵀ | 90° | 0 | 1 each | the other two pairs of P's octahedral frame, in the two cyclic orders |
| A60 | 60° | 1/4 | 4 | disjoint, other frame |
| A36 | 36° | (3+√5)/8 | 4 | share one axis |
| A72 | 72° | (3−√5)/8 | 4 | share one axis |

- A36 + A72 is "share exactly one axis", the triangular graph T(6). A60 + F₊ + F₋ is "disjoint".
- (1/60) Σ tr(π_g)² = 6, so the six orbital matrices are a basis of End_A5(Walsh 2) = End_A5(Walsh 4) ≅ ℝ ⊕ ℝ ⊕ M₂(ℝ).

**Theorem 3 (the multiplicity space of 5 carries S3; exact).** Let K = Stab(axis 0), the D5 of order 10. K has three
orbits of 5 on the pairs.
- On the 3-dim K-fixed space (basis: the orbit sums), F₊ and F₋ are the two 3-cycles. A36 = 2(τ₀₁ + τ₁₂),
  A72 = 2(τ₀₂ + τ₁₂) and A60 = 2(τ₀₁ + τ₀₂). This is the permutation representation of S3.
- So on the 5-isotypic part, which is the standard representation of S3, the following hold. These are checked
  basis-free with the rational 15×15 isotypic idempotent:
  - A36 + A72 + A60 = 0 and F₊ + F₋ = −1;
  - A36 = −2τ₀₂, A72 = −2τ₀₁, A60 = −2τ₁₂, three reflections with eigenvalues ±2;
  - F₊² + F₊ + 1 = 0, so F₊ has no real eigenline;
  - no two of A36, A72, A60 commute there.
- **The orbital-named lines in the projective multiplicity line are exactly the three mirror pairs**, one pair each for
  A36, A72 and A60.
- **Lemma (criterion).** A symmetric commutant element x₀I + x₃₆A36 + x₇₂A72 + x₆₀A60 + x_F(F₊ + F₋) has the 5-eigenlines
  of A60 iff x₃₆ = x₇₂. Cyclically, it has those of A36 iff x₇₂ = x₆₀, and those of A72 iff x₃₆ = x₆₀. It is a scalar
  on the 5-part iff all three are equal. The reason: −2(x₃₆τ₀₂ + x₇₂τ₀₁ + x₆₀τ₁₂) is a weighted sum of three
  reflections whose doubled mirror angles are 120° apart.

**Theorem 4 (the bridge orbit; exact).** In the Seidel (edge) basis:

    Abar_{D₀}|W2 = (5/3) I + (1/15)(A36 + A72) + (1/5) A60
    Abar_{D₀}|W4 = (4/3) I − (1/30)(A36 + A72) − (1/10) A60

Neither block has a 90° component. Since x₃₆ = x₇₂ on both blocks, Abar_{D₀} commutes with the native orbital A60 on
all of Walsh 2 and Walsh 4. It commutes with none of A36, A72 or F₊.

On the 5-part, Abar|W2 = 5/3 + (2/15)A60 and Abar|W4 = 4/3 − (1/15)A60. So the soft lines are:

| Soft line | = | Walls (from `s2.gate_a_dark_line_types`) |
|---|---|---|
| (16, 7/5) | W2·5 ∩ ker(A60 + 2) = the T(6)-eigenvalue-2 ("star") copy | 40 (P3₋) |
| (16, 29/15) | W2·5 ∩ ker(A60 − 2) | 24/7 (P3₋), 120/17 (P3₊) |
| (16, 22/15) | W4·5 ∩ ker(A60 + 2) = w₆₃ · star | 120/7 (P3₋) |
| (16, 6/5) | W4·5 ∩ ker(A60 − 2) | none at c > 0 |

On the 5-part T(6) = A36 + A72 = −A60. On all of Walsh 2, the T(6)-eigenvalue-2 eigenspace in the edge basis is 5-dim,
lies inside W2·5, and is exactly the line (16, 7/5) (checked). So the soft lines are also the [5,1]/[4,2] split of the
triangular graph ("share one axis") in the edge basis. As an unsigned operator that graph is S6-invariant on the
pairs; the edge basis needs only the edge signs.

**Theorem 5 (a native source on the 7/5 line; exact).** Let f be a function on the six axes with Σf = 0. These are the
even vertex functions with zero sum, the 5 of A5; it contains the vertex quadrupoles x² − y² and xy, both checked over
ℚ(√5).
- Carried to the codes through the edge incidence, f gives the code function Σ_{edges uv ⊂ word} (f(u) + f(v)).
- Its Walsh-2 part is v_f / 2, where v_f = Σ_P (f(i) + f(j)) s_P χ_P.
- Abar_{D₀} v_f = (7/5) v_f, and Abar_{D₀}(w₆₃ v_f) = (22/15)(w₆₃ v_f).
- The five basis functions give independent v_f, so the vertex quadrupole through the edges spans the whole line
  (16, 7/5), and its parity twist spans (16, 22/15).
- The other two soft lines are their orthogonal complements inside W2·5 and W4·5, which are the A60 = +2 eigenspaces.

**Corollary 6 (OBSTRUCTION, strengthened: named collisions do not select c).** The 4 soft walls 24/7, 120/17, 40 and
120/7 now have natively named partners (the A60 eigenlines). The 10 rigid walls of `s2.gate_a_dark_line_types` already
did. So on the bridge orbit **all 14 observed-dark walls** have a native dark partner, and the principle "c is where an
observed pole meets a natively named dark pole" has 14 solutions. Earlier, with 4 walls unnamed, the count was 10.
Restricted to A5-invariant (face-count) names it still has 3: 40/33, 40/27 and 48.

**Classification 7 (class-wide census; exact, all 768 classes).**
- Every Abar_D|W2 and every Abar_D|W4 is a combination of the six orbitals with equal F₊ and F₋ coefficients.
- The criterion of Theorem 3 agrees with direct 15×15 commutators on all 768 × 2 blocks. The census of the single
  orbital that names the soft lines:

| Block | A60 | A36 | A72 | none | 5-part scalar |
|---|---|---|---|---|---|
| Walsh 2 | 264 | 120 | 120 | 240 | 24 |
| Walsh 4 | 272 | 96 | 96 | 192 | 112 |

- The joint (W2, W4) tag is constant on each of the 96 A5 × ⟨I,R,S⟩ orbits.
- (A60, A60) holds on 200 classes, which are 25 Q24 orbits. All four base orbits 1, 3, 5 and X are among them. Their
  labels come from the archived Q65 run, executed unmodified. **So the naming does not discriminate the base.**

**Theorem 8 (conditional base selection; exact).** Postulate the frame rule (FR): ⟨χ_P, Abar_D χ_Q⟩ = 0 whenever
P ≠ Q are axis pairs of the same octahedral frame, so their two-fold axes are perpendicular. Equivalently, the F₊ (= F₋)
coefficient vanishes. FR is independent of the Seidel signs, since those only flip signs of entries.
- The 90° coefficients (W2, W4) on the base orbits are: orbit 1: (0, 0); orbit 3: (1/5, −1/5); orbit 5: (1/3, −1/15);
  orbit X: (−1/15, −1/5).
- Class-wide, FR holds on Walsh 2 for 192 classes, which are 24 whole Q24 orbits. On Walsh 4 it holds for 256 classes,
  which include all 192.
- **Within the recorded base B = {1, 3, 5, X}, FR holds exactly on orbit 1 (the bridge orbit),** on Walsh 2 alone and on
  Walsh 4 alone.
- FR and A60-naming on both blocks hold together on 40 classes (5 Q24 orbits), with the bridge orbit among them.

FR is a postulate, and nothing here derives it. Class-wide it holds on 24 Q24 orbits, so it is not a selector on its
own. It is a new native reading of "why orbit 1 among B": the bridge chronology has no transition between perpendicular
two-fold axes on Walsh 2 or Walsh 4.

## Proof / construction

`certificate.py`, run from this folder:

- **Part 0.** Provenance. D₀ is in the Q64 selection, and the twirl equals s3's `hidden8.abar240`.
- **Part 1.** Seidel signs come from the engine's vertex adjacency and antipodal pairs.
  - Compressed code rotations are computed on Walsh 2 and Walsh 4. Their Seidel conjugates are 0/1 permutation matrices,
    checked against the inverse of `histories.a5_axis_actions` (the code matrices act on functions by pull-back).
  - Walsh 4 carries the identical matrices.
  - The Walsh-2 coefficients of all 30 edge indicators are computed.
- **Part 2.** Orbitals are computed by closing each ordered pair under the 60 permutations. The cos² of the angle between
  the two-fold axes (normals a_i × a_j) is exact in ℚ(√5).
  - Also checked: the valencies, transposition pairing, the share-one and disjoint unions, commutation with all 60, and
    (1/60) Σ tr(π_g)² = 6.
  - Rational isotypic idempotents (60/dim)·e_r = Σ χ_r(g) π_g are formed for r = 1, 4, 5. They satisfy
    e₁ + e₄ + e₅ = I and have ranks 1, 4, 10.
- **Part 3.** The K-orbit sums give integer 3×3 matrices, compared entrywise with the S3 permutation matrices. On the
  5-part, the identities are checked as 15×15 integer matrix identities after multiplying by 12·e₅.
- **Part 4.** The orbital coefficients of 64·240·Abar on each block are read off as the constant value on each orbital
  support. Constancy is itself the membership check. Commutators are exact integer products. The eigenvalues on
  ker(A60 ± 2) ∩ 5-part are checked as C·P = λ·P with P = 12e₅(2I ∓ A60), whose ranks are exact (flint).
- **Part 5.** v_f, the edge push and its exact Walsh-2 part, and Abar_{D₀} applied in ℚ(√5).
- **Part 6.** The census over all 768 classes, with direct commutators.
- **Part 7.** The soft walls, recomputed from the slopes.
- **Part 8.** The archived Q65 certificate is executed unmodified, as in `s2.gate_a_sigma_principles`, to get orbits 1,
  3, 5 and X. Then the joint tags, the base-orbit 90° coefficients, the FR census and its Q24 structure.
- **Negative control.** `--negative-control` asserts that A36 names the soft Walsh-2 lines of Abar_{D₀}. That is false,
  so the run exits 1.

## Scope (the hypotheses this holds under)

- **Chronology.** Only the Q chronology K_c = H + c·Abar_Q(D). Not covered: P_σ₁ or the lifts in place of Q, the n-step
  forms, the Q72 and clock bridges, and the clock-mode laws.
- **Blocks.** Only Walsh 2 and Walsh 4, the blocks that carry the 5-type soft components. The Walsh-3 soft components
  are not treated here: W3·3, W3·3′ and W3·4. W3·4 holds the observed P3± lines.
- **"Native" means** the following.
  - The orbitals of the rotation group on the 15 axis pairs, with the Seidel (edge) signs from the icosahedron's edges.
    These are choice-free constructions from the geometry and the code action.
  - The edge push of even vertex functions, built here from the engine's vertices, edges and `histories.chosen`. It is
    not an archived operator.
  - The quadrupole identification is checked only for x² − y² and xy.
- **Class-wide vs bridge.** Lemma 1, Classification 2, Theorem 3 and Classification 7 hold on all 768 classes.
  Theorems 4 and 5 and Corollary 6 are computed on D₀. All 8 classes of the bridge orbit have exactly D₀'s orbital
  coefficients on both blocks (checked in Part 6), so they hold on that orbit.
- **Corollary 6** uses the 10 rigid walls of `s2.gate_a_dark_line_types` (review pending) and recomputes only the 4 soft
  walls.
- **Theorem 8 is conditional.** FR is a postulate. It selects orbit 1 only inside B, and B is itself a recorded premise
  set (`s2.gate_a_c_fibre`). It is not claimed that FR is derived, that it is the right principle, or that it extends
  beyond B.
- **Not claimed.** No value of c is derived. Gate A is not closed. No physical identification is made.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s2.gate_a_dark_line_types` | A5 types of the 18 lines; rigid/soft; the soft lines named by none of P13's V5 or the face 5 | CLASSIFICATION, review pending | Not re-run. The 5-lines, slopes and soft walls are recomputed here (Parts 4 and 7). This result answers its first open item. The earlier sources (P13's V5, the face 5) weigh on both A60 eigenlines (25/8 : 15/8 and 30 : 10), so neither is an A60 eigenline; whether either is an A36 or A72 eigenline is not checked. |
| `s2.gate_a_sigma_principles` | (Σ) vs gap kink; Q65 orbit labels | OBSTRUCTION, review pending | Its Q65 invocation is reused, and Q65 is executed unmodified (Part 8). |
| `s2.gate_a_c_fibre` | base B = {1, 3, 5, X} | CLASSIFICATION, review pending | Not re-run. B is taken as the recorded premise set. |
| `research_archive/2026-11-10_urt_arf_forward/forward/URT_A5_PAIR_WALK_FROM_SIX_BITS_2026-11-09.py` | A5 is transitive on the 15 axis pairs; the equal-weight pair-flip operator | exact, construction | Not re-run. Transitivity is a consequence of Part 2 (one orbit of pairs, 6 orbitals on pairs × pairs). That file does not compute the orbitals or the commutant. |
| `research_archive/urt_icosahedral_seed_uniqueness.py` | the six axes are equiangular (squared inner product 1/5) | exact | Not re-run. Equiangularity is re-derived combinatorially in Part 1 (two edges per axis pair). |
| Q61 (`research_archive/2026-11-12_q61_inverse_limit_lifts/`) | the signed six-axis action | construction | Used through `histories.a5_axis_actions`. |

Searched: `docs/RESEARCH_STATE.md`, `research_archive/**` (including the shared log) and `claude_team/**`, for "orbital",
"Hecke", "Seidel", "two-graph", "equiangular", "triangular graph", "Johnson scheme", "axis pairs", "same frame",
"octahedral frame", "golden rectangle", "soft wall" and "soft line".
- The "Hecke" hits are all in the RH swarm (number-theoretic Hecke operators) and are unrelated.
- "Seidel" and "equiangular" appear only in the seed-uniqueness note.
- No hit computes the A5 orbital algebra on the axis pairs, its S3 action on the multiplicity of 5, the naming of the
  soft lines, or the frame rule.

## What stays open

- **Walsh 3.** The soft components W3·3, W3·3′ and W3·4 are not treated here, and W3·4 carries the observed P3± lines.
  A5 acts on the 20 axis triples, which are the 10 face triples and the 10 other triples.
  Does the orbital algebra there name the P3± split, the S-character of ⟨I,R,S⟩? This is the same method one block up.
- **FR as a principle.** Which dictionaries satisfy FR (192 classes, 24 Q24 orbits)? Is there a structural
  characterisation of FR in terms of D and the shift structure of Q₂, for example "D never places two same-frame pairs
  at Q-adjacent history bits"? Does FR hold at the lifts σ₀, σ₁, or only for the branching Q?
- **c.** The soft walls are now named, so the named-collision route is closed at 14 values. The c-slot still reduces to
  the choice between (Σ) and (Σ′) (`s2.gate_a_sigma_principles`).

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters, and no physical identification is made.
