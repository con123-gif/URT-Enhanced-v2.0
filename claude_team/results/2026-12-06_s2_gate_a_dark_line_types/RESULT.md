# The c-slot on the bridge orbit: every line of K_c has an exact A5 type. Ten lines are rigid (the same subspace for every dictionary) and are named by native objects; the four walls with a soft partner are named by none of the tested sources. Named collisions leave 10 values of c. The A5-invariant sector of the face count crosses exactly once, at c = 48.

- Problem: P2.3 (the c-slot). This answers RESUME HERE step 1 of `s2.gate_a_c_structure`: does a native operator name
  one of the 14 dark lines on the bridge orbit?
- Lane: s2
- Type: CLASSIFICATION (A5 types of all 18 lines, and the rigid/soft structure on all 768 classes). It comes with a
  native-name table, an OBSTRUCTION (named collisions do not select c) and one conditional selection theorem.
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06, `certificate.py`: exit 0, 44 checks in 12.1 s. Arithmetic is exact throughout:
  int64 with an overflow guard, `fractions`, `python-flint` `fmpq_mat`, sympy factorisation over ℚ, and the engine's
  ℚ(√5). `--negative-control` exits 1. Locally, `team_ci.py run --only s2.gate_a_dark_line_types` passes (13.1 s), and
  so does `infra.team_structure`. Team CI: see the commit's run.
- Check: `s2.gate_a_dark_line_types`

## Setting

K_c = H + c·Abar_D is the Q chronology (Q = Q₂/2, pulled through the dictionary D and A5-twirled). It is the same
object as in `s2.gate_a_c_structure`, and everything is in code coordinates. H = 2k(6−k) on Walsh block k. A5 acts on
the 64 hemisphere codes by the signed axis permutations (`histories.a5_on_codes`). It commutes with H, and with every
Abar_D by the twirl.

The observed lines are parity (0, 1), P5 (16, 4/3), P3₋ (18, 27/20) and P3₊ (18, 33/20). Every other line is dark. The
bridge orbit is the Q64 selection, the 8 classes of D₀ = (0,2,4,6,10,9).

## Statement

**Lemma 0 (the invariant functions are the face count; exact).**
- A5 has exactly 4 orbits on the 64 codes, of sizes 12, 12, 20 and 20.
- The face count n_F = M·1 (the number of icosahedron faces inside the hemisphere word) is constant on each orbit, with
  values 0 and 5 on the 12-orbits and 1 and 4 on the 20-orbits. So it separates the orbits, and every A5-invariant
  function of a code is a function of n_F.
- The parity character is w₆₃ = (−1)^{n_F}.
- The U_h support (the 40 words carrying 1 or 4 faces) is the union of the two 20-orbits.

**Classification 1 (the Walsh × A5 structure of the code space; exact, independent of D).**

| Walsh k | h | A5 content |
|---|---|---|
| 0 | 0 | 1 |
| 1 | 10 | 3 + 3′ |
| 2 | 16 | 1 + 4 + 2·5 |
| 3 | 18 | 2·3 + 2·3′ + 2·4 |
| 4 | 16 | 1 + 4 + 2·5 |
| 5 | 10 | 3 + 3′ |
| 6 | 0 | 1 |

- There are ten components of multiplicity 1. Call them **rigid**: W0·1, W1·3, W1·3′, W2·1, W2·4, W4·1, W4·4, W5·3,
  W5·3′ and W6·1.
- There are five components of multiplicity 2. Call them **soft**: W2·5, W3·3, W3·3′, W3·4 and W4·5.
- The four singlets (W0, W2, W4, W6) match the four orbits (Burnside).

**Theorem 2 (rigidity; exact, all 768 classes).** Every Abar_D acts as a scalar on each rigid component. For the six
rational components this is checked directly. On Walsh 1 and Walsh 5 the compression lies in span{I, Z}, the commutant
of A5 on 3 + 3′, where Z is the 5A-minus-5B class sum.

So the ten rigid components are eigenspaces of K_c for every dictionary class and every c. They are fixed by H and A5
alone, which makes them canonically named. Only the slopes depend on D. Inside a soft component, the eigenvectors of
Abar_D depend on D.

**Classification 3 (A5 types of the 18 lines on the bridge orbit; exact).**

| Walsh | line (h, λ) | mult | A5 type | rigid / soft | role |
|---|---|---|---|---|---|
| 0 | (0, 0) | 1 | 1 | rigid | constant history |
| 1 | (10, 11/6 + √5/15) | 3 | 3 | rigid | dark (walls 9.244, 12.650, 24.067) |
| 1 | (10, 11/6 − √5/15) | 3 | 3′ | rigid | dark (walls 17.098, 23.933, 233.494) |
| 2 | (16, 3) | 1 | 1 | rigid | dark (walls 40/33, 40/27) |
| 2 | (16, 4/3) | 4 | 4 | rigid | **P5** |
| 2 | (16, 7/5) | 5 | 5 | soft | dark (wall 40) |
| 2 | (16, 29/15) | 5 | 5 | soft | dark (walls 24/7, 120/17) |
| 3 | (18, 33/20) | 4 | 4 | soft | **P3₊** |
| 3 | (18, 27/20) | 4 | 4 | soft | **P3₋** |
| 3 | (18, 47/30) | 6 | 3 + 3′ | soft | dark (no wall at c > 0) |
| 3 | (18, 43/30) | 6 | 3 + 3′ | soft | dark (no wall at c > 0) |
| 4 | (16, 2/3) | 1 | 1 | rigid | dark (the gap wall 48) |
| 4 | (16, 3/2) | 4 | 4 | rigid | dark, Q85's "dark quartet" (wall 40/3) |
| 4 | (16, 6/5) | 5 | 5 | soft | dark (no wall at c > 0) |
| 4 | (16, 22/15) | 5 | 5 | soft | dark (wall 120/7) |
| 5 | (10, 7/6 + √5/15) | 3 | 3 | rigid | dark (no wall at c > 0) |
| 5 | (10, 7/6 − √5/15) | 3 | 3′ | rigid | dark (no wall at c > 0) |
| 6 | (0, 1) | 1 | 1 | rigid | **parity** |

Every eigenspace is a single isotypic piece, except the two 6-dim Walsh-3 lines, which are each 3 + 3′: on D₀, Abar has
the same pair of eigenvalues 47/30 and 43/30 on W3·3 and on W3·3′. The earlier claim that the Walsh-4 bottom (16, 2/3)
is an A5 singlet is now certified, and so is the claim that the dark quartet is an A5 irrep 4.

**Theorem 4 (native names; exact, on D₀).**

| Native object | Lines it has weight on | Names a dark line? |
|---|---|---|
| S5 = d·M·P5 (U_h, P5 channel) | P5 only | (observed) |
| S3 = d·M·P3 (U_h, P3 channel) | P3₊ and P3₋ | (observed; soft, spread over both) |
| w₆₃ = (−1)^{n_F} | parity only | (observed) |
| face count n_F = M·1 | (0,0) with weight 400; (16, 3) with weight 240 | **yes: n_F − 5/2 spans (16, 3)** |
| U_h-support indicator 1_supp | (0,0); (16, 2/3) | **yes: 1_supp − 5/8 spans (16, 2/3)** |
| parity twist w₆₃·S5 | (16, 3/2) only | **yes: it spans the dark quartet** |
| vertex dipole Σ_{v chosen} P_v (ℚ(√5)) | (10, 11/6 + √5/15) only | **yes: the 3 line** |
| its Galois conjugate (great-icosahedron embedding) | (10, 11/6 − √5/15) only | yes: the 3′ line (nativeness of the embedding not claimed) |
| P13's Walsh-2 part V5 (the native quadrupole) | (16, 7/5) with Tr = 25/8; (16, 29/15) with Tr = 15/8 | **no: it is not an eigenspace** |
| face 5 through M (M·e₅) | (16, 7/5) with weight 30; (16, 29/15) with weight 10 | **no** |
| face incidence M (64 × 20) | Walsh ≤ 3 only: W0, both W1 lines, all four W2 lines, all four W3 lines | no single line |

The two native 5-sources in Walsh 2 split 3 : 1 and 5 : 3, so they are different copies of 5. Neither is an
eigenvector of Abar_{D₀}.

Two exact identities stand behind the table:

- 8·1_supp − 5 = (−1)^{n_F}(2n_F − 5). So the Walsh-4 singlet is the parity twist of the Walsh-2 singlet.
- Abar_{D₀} acts on these vectors with eigenvalues 3, 2/3 and 3/2 respectively: on n_F − 5/2, on 1_supp − 5/8 and on
  w₆₃·S5. Each is checked by a direct matrix product.

**Theorem 5 (walls, typed; exact, bridge orbit).** These are the 14 observed-dark walls of `s2.gate_a_c_structure`.
- **10 have a rigid partner**: 40/33, 40/27, 40/3, 48 and the six ℚ(√5) walls (9.244, 12.650, 17.098, 23.933, 24.067,
  233.494).
- **4 have a soft partner**: 24/7, 120/17 and 40 (W2·5), and 120/7 (W4·5).

Corollary (OBSTRUCTION, non-uniqueness). Consider the principle "c is where an observed pole meets a canonically
named dark pole". On the bridge orbit it has 10 solutions, so it selects nothing until it also names which observed line
and which dark line. Restricted to A5-invariant (face-count) dark poles, it has 3 solutions: 40/33, 40/27 (P3∓ meets
n_F − 5/2) and 48. The 4 soft walls are named by none of the native 5-sources tested.

**Theorem 6 (conditional selection; exact).** Postulate (Σ): "c is a level crossing inside the A5-invariant sector of
K_c". By Lemma 0 this sector is exactly the four lines carried by functions of the face count.

- On the bridge orbit the sector is (0,0), parity (0,1), (16,3) and (16,2/3). It has exactly one crossing at c > 0:
  **c = 48**, where the parity pole meets the U_h-support pole. So (Σ) selects c = 48 there.
- Class-wide, by rigidity, the sector is (0,0), (0,1), (16, λ₂(D)) and (16, λ₄(D)). It crosses at c = 16/(1 − λ) for
  each singlet slope λ < 1.
  - On 48 classes λ₄ = 2/3, and c = 48 (the bridge orbit is among them).
  - On 80 classes λ₂ = 13/15, and c = 120.
  - On 640 classes there is no crossing at any c > 0.
  - λ₂ and λ₄ are never both below 1.

The two values 48 and 120 are the gap-wall values that `s2.gate_a_c_fibre` records on the base (48 on orbits 1 and X,
120 on orbit 3, none on orbit 5). The 48- and 80-class sets are larger than those orbits, which have 16 and 8 classes. Matching
the classes to the orbit labels 3, 5 and X is not executed here, because those labels come from the archived Q65 run.

**Reading (not a principle).** On the bridge orbit, the recorded gap wall c = 48 has two equivalent descriptions:
- the end of the regime in which c is the spectral gap (Q85);
- the unique degeneracy among the A5-invariant (face-count) modes.

Its dark partner is the non-constant part of the U_h-support indicator. (Σ) is a named postulate, and nothing here
derives it.

## Proof / construction

`certificate.py`, run from this folder:

- **Part 0.** Provenance: D₀ is in the Q64 selection, and the twirl equals s3's `hidden8.abar240`. All 60 code
  rotations commute with Abar_{D₀} and H. Class labels come from the engine's exact rotation traces. The 4 orbits, n_F on
  them, w₆₃ = (−1)^{n_F}, and the U_h support as the two 20-orbits.
- **Part 1.** Characters of the signed code action on each Walsh block: integer traces of the compressed permutation
  matrices, decomposed by `geometry.decompose_character`, which asserts integrality. Rigid and soft counts, and the
  Burnside check.
- **Part 2.** For all 768 classes:
  - the six rational rigid projectors (Walsh projector × (60/dim)·isotypic class sum, integers) are idempotent;
  - E·Abar_D·E is proportional to E, checked exactly;
  - on Walsh 1 and 5, the compression equals αI + βZ entrywise.
- **Part 3.** On D₀, for each Walsh block:
  - flint characteristic polynomial, sympy factorisation over ℚ, and the minimal polynomial checked to annihilate the
    block;
  - rational spectral projectors E_f = (t·g)(C) from the Bézout identity s·f + t·g = 1 (idempotent, commuting, with
    the right trace);
  - characters: for a rational root, Tr(P_g E_f); for a quadratic factor with roots λ, λ′ ∈ ℚ(√5),
    (Tr(P_g E_f C) − λ′ Tr(P_g E_f))/(λ − λ′);
  - the multiplicities, asserted against the table above.
- **Part 4.** Exact weights Tr(Xᵀ E X) for each source and each line, with ℚ(√5) sources split into rational and √5
  parts, and direct eigenvector checks. P13 is the engine's `histories.P13_projector()`. The face isotypic projector is
  built from s3's `hidden8.face_permutations()`, whose order is checked to match.
- **Part 5.** All crossings of an observed line with a dark line at c > 0, typed rigid or soft. The A5-invariant
  sector's crossings, on D₀ and on all 768 classes, use the class-wide singlet slopes from Part 2.
- **Negative control.** `--negative-control` asserts that the soft line (16, 29/15) is rigid, which is false, and exits
  1.

## Scope (the hypotheses this holds under)

- **Chronology.** Only the Q chronology K_c = H + c·Abar_Q(D), as in `s2.gate_a_c_structure`. Not covered:
  - the n-step forms;
  - P_σ₁ or the URT segment in place of Q;
  - the Q72 bridge and the clock bridges;
  - the clock-mode laws K(ψ).
- **What is class-wide.** Classification 1 and Theorem 2 hold on all 768 classes, and so does the singlet census in
  Theorem 6. Classification 3, Theorem 4 and Theorem 5 are computed on D₀. Since D₀'s lines are those of the whole
  bridge orbit (`s2.gate_a_c_fibre`), they hold on that orbit.
- **What "native" means here.** Only these objects:
  - the U_h channels S3 and S5;
  - the face incidence M and its A5-isotypic parts;
  - the face count n_F = M·1 and the U_h support;
  - the parity character w₆₃;
  - the vertex dipole, built from `histories.chosen` and the engine's vertex coordinates;
  - the engine's P13.

  Two items are constructions that are not archived operators. The pointwise product w₆₃·S5 is native only in the
  sense that w₆₃ = (−1)^{n_F} is a function of the face count. The Galois-conjugate dipole is listed as a fact, and its
  nativeness is not claimed. Other candidate sources are not tested: edge incidences, higher face products, the 190
  Hodge–Dirac cochains carried to codes, and the 24-clock.
- **"Names" means** that the source's weight is supported on exactly that dark line, apart from the constant mode and
  observed lines. For soft lines, only the two native 5-sources in Walsh 2 are tested. No native 5-source in Walsh 4 is
  tested.
- **Theorem 6 is conditional.** (Σ) is a postulate, and nothing here derives it. It is one named principle, and the
  Corollary shows that weaker named-collision principles leave 3 or 10 values.
- **Not claimed.** No value of c is derived. Gate A is not closed. No physical identification is made.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| Q85 (`research_archive/2026-11-13_q85_chronology_coefficient/`) | eigenprojectors c-blind on the A5 quartet isotypic for every A5- and C-commuting A′; on orbit 1, gap = c for c ≤ 48, "the bottom of Walsh 4 meets the parity mode at c = 48"; 40/3 and 48 the only two special values | OBSTRUCTION | Not re-run. Here the Walsh-4 bottom is certified to be the A5 singlet, spanned by 1_supp − 5/8, and the 40/3 partner to be the rigid W4·4, spanned by w₆₃·S5. Theorem 2 is a different statement from Q85's: Q85 gives c-independence for one A′, this gives D-independence for each rigid component. |
| `s2.gate_a_c_fibre` | Walsh-block spectra on orbits 1, 3, 5, X; gap walls 48, 48, 120, none | CLASSIFICATION, review pending | Not re-run. Its gap-wall values are matched by Theorem 6's class-wide census (orbit-label matching not executed). |
| `s2.gate_a_c_structure` | 18 lines, 14 observed-dark walls on the bridge orbit; "A5 irrep types not certified" | OBSTRUCTION + CLASSIFICATION, review pending | Its walls and lines are recomputed independently in Parts 3 and 5. This result certifies the types. |
| Q62 / `histories.P13_projector` | H13 = Walsh 0, 6, 1 + V5 | construction | P13 is executed from the engine (Part 4). |
| Q64 / `histories.uh_support` | the 40-word U_h support | construction | Executed (Part 0). |
| `s3.rho_dictionary_census`, `hidden8.py` | exact hidden-8 sources and twirl | CLASSIFICATION, review pending | `hidden8.py` is reused unmodified. |

Searched: the shared log, `docs/RESEARCH_STATE.md`, `research_archive/**` and `claude_team/**`, for "face count",
"Walsh-4 bottom", "dark quartet", "gap wall", "c = 48", "isotypic", "U_h support", "uh_support" and "parity twist".
- None of the hits computes the A5 types of the K_c lines, the rigid/soft structure, the identities n_F − 5/2 ∈ (16, 3)
  or 8·1_supp − 5 = (−1)^{n_F}(2n_F − 5), or the singlet-sector census.
- The face-count hits outside the team are unrelated: Q161x axis geometry, spiral notes and docs/DERIVATION.

## What stays open

- **The soft walls.** 24/7, 120/17 and 40 (W2·5) and 120/7 (W4·5) are named by none of the tested sources. Is there a
  native 5-source in Walsh 2 or Walsh 4 that is an eigenvector of Abar on the bridge orbit? Candidates are the edge
  incidence's three 5's and the Hodge–Dirac cochains carried to codes. If none exists, the soft lines are named only by
  the chronology itself.
- **(Σ) as a principle.** Is "a degeneracy in the face-count sector" derivable, for example as level repulsion or
  a KMS-type crossing inside the A5-invariant subalgebra? Or is it a postulate? On 640 classes it has no solution, and
  on the bridge orbit it gives 48.
- **Orbit labels.** Match the 48/80/640 census to orbits 1, X, 3 and 5 (a one-line join with `s2.gate_a_c_fibre`'s
  orbit list).
- **The two Walsh-3 lines.** Each is 3 + 3′ with equal eigenvalues on W3·3 and W3·3′ on D₀. Is this an exact symmetry
  (a Galois-type swap commuting with Abar_{D₀}) or a coincidence of D₀?

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters, and no physical identification is made.
