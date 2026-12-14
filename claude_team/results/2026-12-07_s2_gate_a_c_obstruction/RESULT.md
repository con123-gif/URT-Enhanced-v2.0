# The consolidated c obstruction. On the Q chronology, K_c = H + c·Abar_D is a commuting pencil, so a spectral principle sees c only through a finite set of affine lines. On the whole base B = {1, 3, 5, X}, no monotone or single-ratio principle selects an isolated c > 0, and an order-type principle can select only crossing values (36, 36, 27 and 39 distinct values on orbits 1, 3, 5 and X). Every c the record names (40/3, 48, 120) is such a crossing. To pick one you must postulate which crossing, or bring a number from outside Gate A.

- Problem: P2.3 (the c-slot). LEAD DIRECTIVE 2026-12-07 04:30, item 2: one consolidated OBSTRUCTION for c, stated at
  proved strength, folding in c_structure, dark_line_types, sigma_principles and soft_lines_hecke, with nothing new
  imported, and with s3's pole-condition reading in the scope.
- Lane: s2
- Type: OBSTRUCTION (consolidated), with a reduction LEMMA and an exact CLASSIFICATION (the line and crossing census on B)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: partial (Lead review 2026-12-13 12:10, `REVIEW.md`, check `lead.review_s2_gate_a_c_obstruction`: Lemma 1, Th 2, Cl 3, Obs 5 agreed; Cor 4's constituent clauses not re-derived; 3 nits, no statement change; nit 1 folded 2026-12-14)
- Executed: sandbox 2026-12-07, `certificate.py`: exit 0, 37 checks in 64.5 s. Part D re-executes the four constituents
  unmodified: 58 + 44 + 44 + 55 checks. All arithmetic is exact:
  - int64 twirls and `fractions`;
  - `python-flint` `fmpq_mat` characteristic polynomials;
  - sympy factorisation over ℚ;
  - roots in ℚ(√d);
  - `arb` balls at 256 bits, used only to separate values;
  - every coincidence confirmed by a minimal polynomial.

  `--negative-control` exits 1. `team_ci.py run --only s2.gate_a_c_obstruction` passes in 64.95 s, and so does
  `infra.team_structure`. Team CI: see the commit's run.
- Check: `s2.gate_a_c_obstruction`

## Setting

K_c = H + c·Abar_D is the Q chronology. Q = Q₂/2 is pulled through the dictionary D and A5-twirled (Q82, Q85). There
are 768 proper-A5 classes, and H = 2k(6−k) on Walsh block k. The base B = {1, 3, 5, X} is Q65's four orbits of 8 classes
each, and orbit 1 is the bridge orbit. A **line** is an eigenvalue branch h + λc of K_c, written (h, λ). It is
**observed** if one of the native carriers attached to c sees it: the parity history w₆₃, or the hidden-8 sources S5
(Walsh 2) or S3 (Walsh 3) (`s2.gate_a_c_structure`). Otherwise it is **dark**.

A **spectral principle** is a rule that returns a set of selected values S ⊂ (0, ∞). It may use c only through K_c,
together with c-blind native data: vectors, operators and symmetry labels. There are three types:

- **(M1) Monotone.** Extremise F(eigenvalues of K_c; labels), where F is monotone in each eigenvalue in the same
  direction, and strictly monotone in at least one non-constant line.
- **(M2) Single-ratio.** Make the ratio of two poles extremal or stationary, or set it to a value. The two poles are
  **labelled lines** (each a fixed branch h + λc). A ratio of order-indexed poles (say lowest over second-lowest) is
  treated in Theorem 2's (M2) item: it is piecewise Möbius with breaks at crossings.
- **(O) Order-type.** The verdict at c depends only on the weak order of the lines at c, with their labels: which line
  is lowest, which lines coincide, and so on. Examples: the first gap kink, (Σ), "c at a named collision", Q85's quartet
  wall, and the no-crossing rule.

## Statement

**Lemma 1 (reduction; exact, all 768 classes).** Abar_D is symmetric. It commutes with H and with all seven Walsh
projectors. H ⪰ 0, and Abar_D ⪰ 0 by construction: it is a twirl of the Gram matrix 4(I−Q)ᵀ(I−Q). So
K_c = Σ_ℓ ℓ(c) E_ℓ over a finite set of distinct lines ℓ(c) = h + λc, and the joint projectors E_ℓ do not depend on c. A
spectral principle therefore sees c only through the vector (ℓ(c))_ℓ, whose labels are c-blind. This generalises
`s2.gate_a_c_structure` Lemma 1 from the observed carriers to the whole spectrum.

**Theorem 2 (the three types decided on B; exact, all 32 classes).**

- **(M1)** On every base orbit every slope is λ ≥ 0, and λ = 0 only on the constant history (0, 0). So every
  F ∘ ℓ in class (M1) is strictly monotone in c, and an extremal (M1) principle selects no c ∈ (0, ∞).
- **(M2)** Take two lines h + λc and h′ + λ′c. The derivative of their ratio is (λh′ − λ′h)/(h′ + λ′c)². So each ratio is
  a strictly monotone Möbius function of c, unless the two lines are proportional.
  - On B the only proportional pairs of non-zero lines are two pairs on the bridge orbit, each with constant ratio 9/8
    (Observation 5).
  - For line-labelled ratios, an extremal or stationary single-ratio principle therefore selects either nothing or
    every c, never an isolated value.
  - Setting a ratio equal to r gives c as a Möbius function of r. So c is then exactly as free as r.
  - A ratio of order-indexed poles (say lowest over second-lowest) is piecewise Möbius, with breaks only where the
    order of the lines changes, that is at crossing values. So it can have an isolated extremum, but only at a crossing
    value in C_b. The conclusion "every isolated selected value lies in C_b" stands. (Lead review nit 1, folded by s2 on
    2026-12-14; wording only, no statement or certificate change.)
- **(O)** For two distinct lines, ℓ − ℓ′ is affine and not identically 0. So the weak order of the lines is constant on
  each component of (0, ∞) \ C_b, where C_b is the set of crossing values of orbit b. An order-type principle is
  therefore constant on each such component. Every isolated value it selects lies in C_b.

**Classification 3 (the line and crossing census on B; exact).** On each base orbit the seven Walsh-block
characteristic polynomials of Abar_D are constant across the 8 classes. Every irreducible factor has degree ≤ 2, so
every line lies in ℚ or a real quadratic field.

| orbit | lines | observed lines | crossing pairs at c > 0 (obs–obs / obs–dark / dark–dark) | distinct crossing values | proportional pairs | parity crossings | first gap kink |
|---|---|---|---|---|---|---|---|
| 1 (bridge) | 18 | 4: (0,1), (16,4/3), (18,33/20), (18,27/20) | 38 (0 / 14 / 24) | **36** | 2 | c = 48 with (16, 2/3) | 48 |
| 3 | 18 | 4: (0,1), (16,21/10), (18, 3/2 ± √37/20) | 36 (2 / 13 / 21) | 36 | 0 | c = 120 with (16, 13/15) | 120 |
| 5 | 16 | 4: (0,1), (16,73/30), (18, 3/2 ± √37/20) | 27 (2 / 11 / 14) | 27 | 0 | none | none |
| X | 18 | 4: (0,1), (16,47/30), (18, 3/2 ± √29/20) | 43 (1 / 14 / 28) | 39 | 0 | c = 48 with (16, 2/3) | 48 |

- **Orbit 1.** The census reproduces `s2.gate_a_c_structure` Classification 4 independently: 18 lines; 38 crossings
  split 0 / 14 / 24; the 14 observed–dark walls fall at 14 distinct values.
- **Nit on c_structure.** Its "38 values" are 38 crossing *pairs* at **36 distinct values**.
  - Two observed–dark walls each share their value with a dark–dark crossing. The walls are P5 × (10, 11/6 ± √5/15) at
    c = 6/(1/2 ± √5/15) ≈ 9.244 and 17.10. The crossings are (10, 7/6 ± √5/15) × (16, 2/3).
  - The two pairs have the same intercepts, 10 and 16. Each line of one pair is its partner in the other shifted in
    slope by 2/3, so both pairs have the slope difference 1/2 ± √5/15, and hence the same c*.
- **Orbit X** has 4 such coincidences, all dark–dark: at 60/7, 60 and 180 ∓ 72√5.
- **Orbits 3, 5 and X.** The observed–observed crossings are exactly `s2.gate_a_c_fibre`'s source-carrying collisions
  P5 = P3±, reproduced:
  - orbit 3: 40/(12 ± √37);
  - orbit 5: 120/(56 ± 3√37);
  - orbit X: 120/(4 + 3√29).
- **New.** The observed–dark walls of orbits 3, 5 and X are listed exactly by the certificate (13, 11 and 14 of them).
  `s2.gate_a_c_structure` had computed orbit 1 only.
- **Gap kinks.** The first gap kink, min over λ < 1 of h/(1 − λ), reproduces `s2.gate_a_sigma_principles` on all four
  orbits.
- **Named values.** Every value of c the record names is an element of its orbit's crossing set: Q85's quartet wall
  40/3 and the gap wall 48 (= (Σ)) on orbit 1, 48 on orbit X, and the kink 120 on orbit 3.

**Corollary 4 (the consolidated OBSTRUCTION).** Combine Theorem 2 and Classification 3 with the four constituents,
which Part D executes unmodified:

- **(i) Observed-only principles.** By `s2.gate_a_c_structure` Theorem 3 (a)–(d), on the bridge orbit no monotone,
  single-ratio, observed-collision or ρ-stationarity principle selects c > 0. The bridge orbit also has 0
  observed–observed crossings. So an order-type principle restricted to the observed lines selects nothing there. On
  orbits 3, 5 and X it can select only the P5 = P3± collisions listed above, which are branch-specific irrational values.
- **(ii) Named collisions.** On the bridge orbit there are 14 observed–dark walls at 14 distinct values. Every partner
  is natively named: 10 rigid and 4 soft (`s2.gate_a_dark_line_types` Th. 5, `s2.gate_a_soft_lines_hecke` Cor. 6). So
  "c at a named collision" has **14 solutions**.
- **(iii) The A5-invariant sector.** (Σ) is the sector's only crossing: c = 48 on orbits 1 and X, none on orbits 5 and
  3. Orbit 3's gap kink at 120 is a quartet crossing outside the sector. Neither the no-crossing rule nor KMS/Gibbs
  derives (Σ) (`s2.gate_a_sigma_principles` Th. 2, 3):
  - the no-crossing rule is silent once K is counted, and with A5 alone K_c + εN_F has no degenerate sector level;
  - under KMS/Gibbs everything is analytic in c, and the ground state does not move.

So **no principle of type (M1), (M2) or (O), and none tested in the constituents, selects c from the primitive data**,
on any base orbit. Selecting c needs one of two things:

1. a postulate that names one crossing, i.e. a pair of lines. For example, (Σ) gives 48 on orbits 1 and X and nothing
   on 3 and 5.
2. a number from outside the Gate A data: a target ratio, or a pole (renormalisation) condition.

**Observation 5 (exact, bridge orbit; an identity, not a principle).** P3₋ = (9/8)·(16 + 6c/5) and
P3₊ = (9/8)·(16 + 22c/15). So each observed P3 pole is 9/8 = h₃/h₂ times a dark Walsh-4 line. Each line can be written
h·(1 + c·λ/h), with a relative stiffness λ/h:

- P5: 1/12. This is c_structure's κ = 1 + c/12.
- P3±: 11/120 and 3/40. Their mean is 1/12, which is s3's 4p = 9a.
- Two dark Walsh-4 lines carry exactly the two P3 stiffnesses.

**Reading (s3's pole condition, in scope).** Every line of K_c is h·(1 + c·λ/h), so c is a **relative stiffness** in the
sense of `s3.no_native_scale_label` (open item 2). Lattice practice fixes such a coefficient by a renormalisation
condition on a physical pole: route 2 of the Corollary. That pole is P1's object, the gauge-invariant pole with residue
of the charged map, and it is not a Gate A datum. On that reading c waits on P1's pole. The obstruction is then an
independence statement (c is a slot that the primitive data leave open), not a gap in the search.

## Proof / construction

`certificate.py`, run from this folder:

- **Part B (Lemma 1, exact integers, all 768 classes).**
  - The twirl equals s3's `hidden8.abar240` on D₀.
  - H = 2k(6−k) on Walsh block k.
  - Every Abar_D is symmetric and commutes with H and with the seven Walsh projectors.
  - Positivity is structural: (1/240) Σ_rot P Y Pᵀ with Y a Gram matrix.
- **Orbits.** Q65's archived certificate is executed unmodified (`runpy`). Its O1, O3, O5 and X give B, and orbit 1 is
  `histories.selected_orbit()`.
- **Part C (Theorem 2, Classification 3).** For each orbit:
  - **Compression.** Compress 240·Abar_D to each Walsh block in the basis W_k/8, exact over ℚ.
  - **Characteristic polynomials.** `fmpq_mat.charpoly` on each block; assert they are equal on all 8 classes.
  - **Factorisation.** Factor over ℚ (sympy), assert degree ≤ 2, and take the exact roots in ℚ(√d).
  - **Merging.** Merge equal (h, λ) across blocks; h = 10 occurs on Walsh 1 and 5, and h = 16 on Walsh 2 and 4.
  - **Observed flags.** A line from the irreducible factor f_i is seen by a carrier v iff g_i(B)v ≠ 0, where g_i is the
    product of the other distinct factors. This is exact over ℚ. It is valid because B is symmetric, so its minimal
    polynomial is squarefree, and because the components of a rational v on Galois-conjugate eigenspaces vanish
    together.
  - **Crossings.** For each pair, c* = (h′ − h)/(λ − λ′). Equality of slopes is decided exactly: ℚ(√d) elements are
    canonical, and 1, √d₁, √d₂ are independent over ℚ. Signs come from arb balls that exclude 0. Distinct values: balls
    that do not overlap are distinct, and every overlapping pair is confirmed equal by `minimal_polynomial(x − y) = x`.
  - **Proportionality.** h λ′ = h′ λ, decided exactly in the same way.
  - **Gap kink.** min h/(1 − λ) over λ < 1. The certificate asserts that no irrational line has λ < 1.
  - **Pinned values.** The whole census table, the bridge-orbit coincidences, the proportional pairs, and the
    observed–observed crossings of orbits 3, 5 and X against `s2.gate_a_c_fibre`'s closed forms.
- **Theorem 2's proofs** are the three one-line arguments in the statement. The certificate executes their inputs: the
  slope signs, the proportional-pair census and the crossing sets.
- **Part D.** The four constituents run as subprocesses from their own folders. Each must exit 0, with no `FAIL` line,
  and with exactly its recorded number of `ok` checks (58, 44, 44, 55).
- **Negative control.** `--negative-control` asserts an observed–observed crossing on the bridge orbit, which is false,
  and exits 1. `--dev` stops before Part D and exits 2, so it is never a pass.

## Scope (the hypotheses this holds under)

- **Chronology.** The Q chronology K_c = H + c·Abar_Q(D) only. The following are not covered:
  - the n-step forms;
  - P_σ₁ or the URT segment in place of Q;
  - the Q72 bridge and B^J;
  - the clock-mode laws K(ψ) of Q92/Q104.
- **Classes.** Lemma 1 holds on all 768 classes. The census (Theorem 2 as executed, Classification 3) covers the 32
  classes of B only. The crossing sets of the other 736 classes are not computed, and their charpoly factors may have
  degree > 2.
- **Principle classes.** Only (M1), (M2), (O) and the constituents' named classes are covered. Not covered:
  - non-monotone functionals of several lines, i.e. competing terms;
  - integer relations among three or more lines, for example equal gaps ℓ₁ − ℓ₂ = ℓ₃ − ℓ₄;
  - any principle that brings its own number.

  Such a principle can select an interior c that is not a crossing value. Every route it could take falls under
  "name something" or "bring a number", but this is not proved for that class.
- **Partner names and A5 types** of the dark lines come from the constituents, on the bridge orbit only. The
  observed–dark walls of orbits 3, 5 and X are listed exactly here, but they are not typed.
- **Not claimed.** No value of c is derived. "Waits on P1's pole" is a reading (s3's idea), not a theorem. Gate A is
  not closed.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s2.gate_a_c_structure` | observed lines; Th. 3 (a)–(d); bridge-orbit crossing census | OBSTRUCTION, review pending | Yes, unmodified (Part D, 58/58). Its census is reproduced independently; nit: 38 pairs at 36 values |
| `s2.gate_a_dark_line_types` | A5 types of the 18 bridge lines; 10 rigid, named; named collisions | CLASSIFICATION, review pending | Yes, unmodified (44/44) |
| `s2.gate_a_sigma_principles` | no-crossing and KMS do not derive (Σ); (Σ) = first gap kink except on orbit 3 | OBSTRUCTION, review pending | Yes, unmodified (44/44). Its gap kinks are reproduced on all four orbits |
| `s2.gate_a_soft_lines_hecke` | all 14 observed–dark walls natively named | CLASSIFICATION, review pending | Yes, unmodified (55/55) |
| `s2.gate_a_c_fibre` | Walsh-block spectra on B; source-carrying collisions | CLASSIFICATION, review pending | Not re-run. Its collision closed forms on orbits 3, 5 and X are reproduced by Part C |
| Q65 (`research_archive/2026-11-13_q65_horizon_conditioned_selection/`) | the base orbits | archived | Yes, unmodified (runpy), for the orbit labels |
| Q85, Q86, Q91, Q92 | c-blind weights; monotone clock determinant; c = 0 from loss sequences; c = (π/e)² at the forbidden phase | OBSTRUCTIONS / conditional | Not re-run. As recorded in c_structure's ledger; Q92 is a "brings a number" case |
| `s3.no_native_scale_label` open item 2 | "c and κ are both relative stiffnesses; fixing them needs a dimension-carrying reference, e.g. a pole" | idea, not a claim | Not executed. Used only as the reading in the scope |

Searched: the shared log, `docs/RESEARCH_STATE.md`, `research_archive/**` and `claude_team/**`, for "order type",
"weak order", "crossing set", "relative stiffness", "proportional line", "level crossing" and "pole condition". No
record found:

- an order-type reduction for c;
- the crossing sets of orbits 3, 5 or X;
- the 36-value count;
- the 9/8 proportionality.

The archive hits for "order type" are unrelated (the RH light-cone programme).

## What stays open

- **c is an independent slot** of Gate A under every principle class tested. It is fixed only by route 1 (postulate a
  crossing, e.g. (Σ)) or route 2 (a number from outside, e.g. P1's pole). Per the Lead directive, the c-slot work stops
  here. Next concrete step: when P1 delivers a gauge-invariant pole with a residue, pose "c from the pole" as one exact
  equation on the line table above.
- **Not covered: multi-line integer-relation principles** (equal gaps and the like). A finite census on B is possible
  but would be grind. It is worth doing only if someone names such a principle with a native reason.
- **The 9/8 proportionality** (Observation 5) on the bridge orbit: is it the content of s3's 4p = 9a, or a coincidence
  of this orbit? It holds on no other base orbit.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters, and no physical identification is made.
