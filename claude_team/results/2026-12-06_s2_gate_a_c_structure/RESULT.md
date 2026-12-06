# The c structural lemma: on the native observed data, c enters only through four lines (c, 16 + a c, 18 + μ± c). On the bridge orbit no extremal, single-ratio, observed-collision or ρ-stationarity principle selects c > 0. A collision that fixes c there must name a dark mode, and there are exactly 14 such walls. s3's ρ′(0) = 0 criterion survives Q24-symmetrisation, but it selects the base, not c.

- Problem: P2.3 (the c-slot). LEAD DIRECTIVE 2026-12-06 08:20, item 2: prove the structural statement first, then decide
  every principle that sees only those quantities in one lemma, and test s3's ρ′_D(0) = 0 against 𝒮-invariance.
- Lane: s2
- Type: OBSTRUCTION (scoped no-go for c-selection), with a factorisation LEMMA and a CLASSIFICATION of the walls on the
  bridge orbit
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06, `certificate.py`: exit 0, 58 checks in 4.2 s. Arithmetic is exact throughout: int64
  with an overflow guard, `fractions`, sympy over ℚ and ℚ(√5), and `python-flint` `fmpq_mat` characteristic polynomials.
  `--negative-control` exits 1. Locally, `team_ci.py run --only s2.gate_a_c_structure` passes (4.8 s), and so does
  `infra.team_structure`. Team CI: see the commit's run.
- Check: `s2.gate_a_c_structure`

## Setting

K_c = H + c·Abar_D is the Q chronology. Q = Q₂/2 is the two-successor transfer, pulled through the dictionary D and
A5-twirled (Q82, Q85; `s2.gate_a_c_fibre`; `s3.rho_dictionary_census`). There are 768 proper-A5 classes. H = 2k(6−k)
on Walsh block k. The **observed carriers** are the native objects that the Gate A record attaches to c:

- the parity history w₆₃, whose eigenvalue is Q85/Q86's parity mass;
- the hidden-8 sources S5 = d·M·P5 (Walsh 2) and S3 = d·M·P3 (Walsh 3) of U_h.

The per-class numbers (a, p, q, m₁), in Abar units, are s3's: Abar S5 = a S5, Abar² S3 = p Abar S3 − q S3,
S3ᵀAbar S3 = m₁ S3ᵀS3. Here μ± are the roots of μ² − pμ + q, and w± = ±(m₁ − μ∓)/(μ+ − μ−). The **bridge orbit** is
orbit 1: the Q64 selection, the 8 classes of D₀ = (0,2,4,6,10,9).

## Statement

**Lemma 1 (factorisation; exact, all 768 classes).** H and Abar_D commute, and Abar_D commutes with all seven Walsh
projectors. So f(K_c) = Σ_j f(h_j + cλ_j) E_j, with joint projectors E_j that do not depend on c. On the observed
carriers, for every function f and every c > 0:

- w₆₃ᵀ f(K_c) w₆₃ = 64·f(c);
- S5ᵀ f(K_c) S5 = f(16 + a c)·G5;
- S3ᵀ f(K_c) S3 = [w₊ f(18 + μ₊c) + w₋ f(18 + μ₋c)]·G3;
- every cross term between the three carriers vanishes.

So every native c-functional built from K_c by functional calculus and paired with these carriers sees c only through
the four **observed lines** c, 16 + ac and 18 + μ±c. Their weights 1, 1, w± do not depend on c. In other words, it
sees c only through the class tuple (a, p, q, m₁). With f = 1/x this reproduces s3's closed form for y₃.

**Lemma 2 (signs; exact, all 768 classes).**
- a > 0 and μ₊ > μ₋ > 0, so every observed slope is positive.
- m₁² − pm₁ + q < 0, so 0 < w± < 1: both P3 lines always carry weight.
- m₁ > 0 and p − m₁ > 0.
- Moreover a > 1 and μ₋ > 1 on every class.

**Theorem 3 (one lemma decides four types of principle on the observed pencil).** Let c ∈ (0, ∞).

- **(a) Monotone principles.** Every observed pole is strictly increasing in c. The responses are strictly decreasing:
  y₅′ = −a/(16 + ac)² < 0, and y₃′ has numerator −324m₁ − 36qc − q(p − m₁)c² < 0. So any principle that extremises a
  function of the observed data that is monotone in each argument, in the same direction, selects no c ∈ (0, ∞). It is
  pushed to c → 0⁺ or c → ∞, on every class. Examples: static energy or total response, log det, heat or Gibbs traces on
  the source, the parity mass. On the bridge orbit this extends to the **whole spectrum**: every mode except the
  constant history w₀ (line (0, 0)) has slope > 0. So a monotone functional of all 64 eigenvalues, the gap included,
  selects nothing either.
- **(b) Single-ratio (κ-invariant) principles.** On no class are two observed lines proportional:
  - parity (0, 1) is proportional to no line with h > 0;
  - μ₊ ≠ μ₋;
  - (9a/8)² − p(9a/8) + q ≠ 0, so 18a ≠ 16μ±.

  So each ratio of two observed poles is a strictly monotone Möbius function of c. Its derivative has sign
  sign(λ_i h_j − λ_j h_i). A principle that makes one such ratio extremal or stationary selects nothing. A principle that
  sets a ratio equal to r gives c as a Möbius function of r, so c is exactly as free as the declared r.

  Census of sign(18a − 16μ±): 9a/8 lies above both μ± on 632 classes, between them on 120, and below both on 16.
- **(c) Collisions of observed lines.** The parity line meets no observed line at any c > 0 on any class, because a > 1
  and μ₋ > 1. P5 meets P3± at c = 2/(a − μ±) when a > μ±:
  - both P3 lines on 408 classes (a > μ₊);
  - only P3₋ on 280 classes (μ₋ < a < μ₊);
  - neither on 80 classes (a < μ₋).

  The bridge orbit is among the 80 collision-free classes (a = 4/3 < μ₋ = 27/20).
- **(d) ρ = y₅/y₃ (s3's surviving observable).** The numerator of ρ′ has degree ≤ 2. An interior critical point on
  c > 0 exists for exactly 2 of the 74 functions (one each), carried by 20 classes. This re-derives s3 B7; the class list
  is printed by the certificate. None of the 20 is on the bridge orbit. There, exactly:
  - ρ(c) = 9/8 − 9c²/(800(c + 12)²);
  - ρ′(c) = −27c/(100(c + 12)³) < 0, so there is no stationary or extremal c > 0;
  - ρ > 891/800 > 1, so channel balance ρ = 1 has no solution.

**Corollary (the OBSTRUCTION).** On the bridge branch, no principle of types (a) to (d) on the observed pencil selects
a value c ∈ (0, ∞). Two kinds of principle remain:
- one that brings its own number (a target ratio r, or a declared c);
- one that sees modes the native sources and the parity vector do not see.

**Classification 4 (every level crossing of K_c on the bridge orbit; exact, all 64 modes).**
- The spectrum consists of 18 distinct lines h + cλ.
- They cross at 38 values of c > 0: 0 between two observed lines, 14 between an observed and a dark line, 24 between two
  dark lines.
- The parity line meets exactly one line, the Walsh-4 bottom (16, 2/3), at c = 48 (the gap wall).

The 14 observed-dark walls (dark line (h, λ), with its multiplicity):

| c | ≈ | observed line | dark line |
|---|---|---|---|
| 40/33 | 1.2121 | P3₋ | (16, 3) ×1 (Walsh 2) |
| 40/27 | 1.4815 | P3₊ | (16, 3) ×1 |
| 24/7 | 3.4286 | P3₋ | (16, 29/15) ×5 (Walsh 2) |
| 120/17 | 7.0588 | P3₊ | (16, 29/15) ×5 |
| 6/(1/2 + √5/15) | 9.2440 | P5 | (10, 11/6 + √5/15) ×3 (Walsh 1) |
| 8/(29/60 + √5/15) | 12.6501 | P3₋ | (10, 11/6 + √5/15) ×3 |
| 40/3 | 13.3333 | P3₋ | (16, 3/2) ×4 (Walsh 4, the "dark quartet") |
| 6/(1/2 − √5/15) | 17.0975 | P5 | (10, 11/6 − √5/15) ×3 (Walsh 1) |
| 120/7 | 17.1429 | P3₋ | (16, 22/15) ×5 (Walsh 4) |
| 8/(29/60 − √5/15) | 23.9333 | P3₋ | (10, 11/6 − √5/15) ×3 |
| 8/(11/60 + √5/15) | 24.0671 | P3₊ | (10, 11/6 + √5/15) ×3 |
| 40 | 40 | P3₋ | (16, 7/5) ×5 (Walsh 2) |
| 48 | 48 | parity | (16, 2/3) ×1 (Walsh 4, the gap wall) |
| 8/(11/60 − √5/15) | 233.4939 | P3₊ | (10, 11/6 − √5/15) ×3 |

So a collision principle that involves an observed line has 14 candidate values on the bridge orbit, not the two
recorded so far (Q85's 40/3 and the gap wall 48). To pick one, it must name the dark mode. The multiplicities are
reported as computed; their A5 irrep types are not certified here.

**Part E (s3's criterion against the Q24 part of 𝒮; exact, all 768 classes).**
- I and R fix the whole tuple (a, p, q, m₁) on every class.
- S fixes a on every class. S fixes the P3 lines (p, q) on exactly 432 classes, which form 54 whole Q24 orbits; there it
  swaps the P3 weights (m₁ ↦ p − m₁). On the other 336 classes (42 orbits) S moves the P3 lines, so the observed pencil
  is **not** Q24-invariant in general.
- The bridge orbit lies in the S-fixed part.
- s3's stationary set Z = {ρ′_D(0) = 0} = {m₁/18 = a/16} is exactly the bridge orbit. It lies in the 272-class
  equal-weight set, which is Q82's (4,2,2,0) count.
- **The Q24-orbit average of ρ′_D(0) vanishes on exactly one orbit, the bridge orbit.** The unweighted form
  4p = 9a, i.e. a/16 = (μ₊ + μ₋)/36, also holds on exactly the bridge orbit.

So s3's criterion passes the 𝒮-orbit test of `s2.gate_a_symmetry_sweep`: its Q24-symmetrisation selects the same
8 classes. It is a candidate **base** selector (the unswept "base between orbits" slot). It is **not** a c-selector,
because it is evaluated at c = 0, and on the selected orbit ρ is strictly monotone for c > 0 (Theorem 3(d)).

**Reading (exact identity, not a principle).** On Z, a = 16/12 and m₁ = 18/12. So
U_hᵀ K_c U_h = (1 + c/12)·U_hᵀ H U_h exactly, for every c. On the first moment of the hidden source, switching on c is
a kinetic rescaling, κ = 1 + c/12. The c-dependence of ρ on Z comes only from the second moment, the Krylov partner
of S3, at order c². So s3's criterion says: on the selected orbit, the c-slot and the κ-slot are first-order
indistinguishable on the observed source.

## Proof / construction

`certificate.py`, run from this folder:

- **Part 0 (provenance).** It rebuilds s3's hidden-8 source with `hidden8.build()`, reused unmodified. It confirms that
  its own int64 twirl equals `hidden8.abar240` on D₀. It checks:
  - w₆₃ = W[:, 63] is the parity character, and H w₆₃ = 0;
  - S5 lies in Walsh 2 and S3 in Walsh 3;
  - H = 2k(6−k) on Walsh block k;
  - the three carriers are pairwise orthogonal.
- **Part 1 (Lemma 1 ingredients, all 768 classes, exact integers).** On every class:
  - Abar_D is symmetric;
  - [H, Abar_D] = 0;
  - Abar_D commutes with all seven Walsh projectors;
  - Abar_D w₆₃ = w₆₃ and Abar S5 = a S5;
  - the Krylov relation Abar² S3 = p Abar S3 − q S3 holds on all 20 columns;
  - S3ᵀ Abar S3 = m₁ G3 holds as a 20×20 matrix;
  - D₀ gives s3's tuple (4/3, 3, 891/400, 3/2).
- **Part 2 (Lemma 1, symbolic).** f(h + cA) acts on the Krylov space of each S3 column as α_f + β_f A, with
  α_f + β_f μ± = f(h + cμ±). Solving gives α_f + β_f m₁ = w₊f₊ + w₋f₋ (Lagrange interpolation at the two nodes). This is
  checked symbolically for arbitrary values f₊, f₋. The f = 1/x case is checked against s3's closed form.
- **Part 3 (Lemma 2).** Exact rational sign tests over the 74 distinct tuples.
- **Part 4 (Theorem 3).**
  - (a) The symbolic numerator of y₃′, plus sign checks.
  - (b) Proportionality tests and the sign census.
  - (c) The collision census, by exact sign logic on (a − μ₊)(a − μ₋) = a² − pa + q and (1 − μ₊)(1 − μ₋) = 1 − p + q.
  - (d) For each of the 74 functions: the numerator of ρ′, whose degree is asserted ≤ 2 for all 74 functions, and its
    positive real roots, counted exactly with `sympy.real_roots`. Then the closed forms of ρ and ρ′ on the bridge
    orbit.
- **Part 5 (Part E).** The I, R and S images of every class are taken through `histories.class_of`. Then the S-fixed
  set, the weight swap, Z, the equal-weight set, the Q24-orbit average of ρ′(0), and {4p = 9a}.
- **Part 6 (Classification 4).** For D₀:
  - the compression of Abar to each Walsh block in the orthonormal Walsh basis;
  - its characteristic polynomial (`flint.fmpq_mat.charpoly`) and exact roots (all in ℚ or ℚ(√5));
  - the 18 lines and every pairwise crossing c* = (h₂ − h₁)/(λ₁ − λ₂) > 0, each typed by how many of its two lines are
    observed;
  - the 14 observed-dark values, asserted against the closed forms above, and the multiplicities of the dark lines
    in the table;
  - that the parity line has a single crossing, and that every slope is positive except the constant mode's.
- **Negative control.** `--negative-control` asserts an observed-line collision on the bridge orbit, which is false,
  and exits 1.

## Scope (the hypotheses this holds under)

- **Chronology.** Only the Q chronology K_c = H + c·Abar_Q(D), with Q = Q₂/2 one-step. This result does not cover:
  - the n-step forms (s3 B8);
  - P_σ₁ or the URT segment in place of Q (Q82 §2d, Q104);
  - the Q72 bridge and the clock bridge B^J (Q85, Q87, Q91);
  - the clock-mode laws K(ψ) of Q92/Q104, where r² plays c's role at fixed ψ.
- **Observed carriers.** w₆₃, S5 and S3 only. Lemma 1 also gives the general form for any carrier: c enters through
  that carrier's own lines, with c-blind projectors. Theorem 3 is stated for the observed pencil, except (a) on the
  bridge orbit, which covers the whole spectrum.
- **Principle classes.** These are as defined in Theorem 3. A principle outside them is not covered: for example, a
  non-monotone combination of several responses, or a target number supplied from outside. Theorem 3(b) and the table
  show what such a principle must add: a number, or a named dark mode.
- **Classification 4** is computed on the bridge orbit (D₀'s class) only. Its lines are those of the s2 c-fibre table,
  orbit 1, which is constant on the orbit. The walls of orbits 3, 5 and X are not recomputed here.
- **Part E** tests only the Q24 part of 𝒮 (⟨I,R,S⟩ on dictionary classes). The other generators of 𝒮 (lift
  involutions, μ₂₄, deck, units) are not tested on the criterion. It is evaluated at Q = Q₂/2, which is the unique
  (ℤ₂)³²-fixed point of the lift polytope (`s2.gate_a_symmetry_sweep`), but no lift-covariance statement is made here.
- **Not claimed.** No value of c is derived. "Base selector" means only that the criterion's Q24-symmetrisation selects
  the bridge orbit. A native reason for the criterion is still missing (s3, "What stays open"). Gate A is not closed.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| Q85 (`research_archive/2026-11-13_q85_chronology_coefficient/`) | weights, projectors and residues c-blind for every A5- and C-commuting chronology; on orbit 1, gap = c for c ≤ 48, quartet crossing 40/3 | OBSTRUCTION | Not re-run. Its orbit-1 walls 40/3 and 48 reappear here as 2 of the 14 observed-dark walls. |
| Q86 (`…/2026-11-14_q86_parity_history_energy/`) | no listed operator fixes c; c/60 is the weight of the one-step Dirichlet form against the second-step variance loss; the clock determinant is monotone in the mass | OBSTRUCTION + identity | Not re-run. This result generalises its monotonicity remark to every monotone functional (Theorem 3(a)). |
| Q87 (GPT), Q87b–d | bridge-chronology (B^J) purity of G5; not the Q chronology | THEOREM (conditional reduction) | Not used. Out of scope. |
| Q91 (`…/2026-11-14_q91_bridge_loss_sequence/`) | loss-sequence weightings give c = 0; c is carried only by the one-step overlap | OBSTRUCTION + THEOREM | Not re-run. Consistent: Abar_Q is the only c-carrier here. |
| Q92 (`…/2026-11-14_q92_clock_overlap_reading/`) | the clock overlap fixes c = (π/e)² only at the forbidden phase ψ = 0 | conditional THEOREM + OBSTRUCTION | Not re-run. A "brings its own number" case, outside Theorem 3's classes. |
| `s2.gate_a_c_fibre` | Walsh-block spectra on orbits 1, 3, 5, X; quartet walls; gap walls | CLASSIFICATION, review pending | Its orbit-1 table is reproduced independently in Part 6. That result scoped out the "other 48 modes", which Part 6 now covers. |
| `s2.gate_a_symmetry_sweep` | 𝒮-orbit lemma; c not swept; KMS sees only βc | THEOREM, review pending | Cited for the 𝒮-orbit test. |
| `s3.rho_dictionary_census` | the closed form of ρ_D; 74 functions; stationary set = Q64 orbit; B7 critical points | CLASSIFICATION, review pending | `hidden8.py` is reused. (a, p, q, m₁), the 74 count, Z and the B7 count are re-derived by this certificate's own per-class code. |

Searched: the shared log, `docs/RESEARCH_STATE.md`, the archive and `claude_team/**`, for "level crossing", "40/33",
"Möbius", "kinetic rescal", "c/12", "first-order chronology", "chronology coefficient", "parity-history mass", K_c and
Kbar. Nothing found:
- computes the full level-crossing set of K_c, the class-wide signs w± ∈ (0, 1) or μ₋ > 1, or the observed-collision
  census over all 768 classes;
- tests s3's criterion against Q24-symmetrisation;
- records the κ = 1 + c/12 identity.

## What stays open

- **c on the bridge orbit.** By the Corollary, a c-selector must either bring a number or name a dark mode. The next
  concrete question is whether any **native** operator singles out one of the 14 dark lines in the table. For example:
  does a native source or readout see the Walsh-2 singlet (16, 3) or the Walsh-4 bottom (16, 2/3)?
- **Base selection.** s3's criterion is now an 𝒮(Q24)-stable base selector with no likelihood input. Still open:
  whether it follows from Q64's principle, a native reason for it, and its behaviour under the lift involutions
  (evaluate it at the lifts P_σ instead of Q₂/2).
- **The κ ≡ c reading.** On the bridge orbit c acts on the source's first moment as κ = 1 + c/12. Is this the content of
  "c and κ are not independent slots" on the bridge branch? A two-slot statement (c, κ) ↦ (κ(1 + c/12), second-moment
  residue) has not been posed.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters, and no physical identification is made.
