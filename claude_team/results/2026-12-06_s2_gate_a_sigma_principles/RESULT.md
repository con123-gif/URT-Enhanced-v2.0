# Neither the no-crossing rule nor KMS/Gibbs on the A5-invariant sector derives postulate (Σ). Its crossing at c = 48 is protected only by conservation of the Walsh weight. Class-wide, (Σ) is the first kink of the gap wherever it has a solution, but it misses orbit 3's gap wall, which is a quartet crossing at c = 120.

- Problem: P2.3 (the c-slot). This answers RESUME HERE step 1 of `s2.gate_a_lift_criterion`: test (Σ) against a
  standard principle restricted to the A5-invariant sector. The two named candidates are KMS/Gibbs and the no-crossing
  rule. It also closes the open item "orbit labels" of `s2.gate_a_dark_line_types`.
- Lane: s2
- Type: OBSTRUCTION (neither principle derives (Σ)), with a CLASSIFICATION of the sector slopes and of (Σ) against the
  gap kink on all 768 classes.
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06, `certificate.py`: exit 0, 44 checks in 19.6 s.
  - Exact throughout: int64 with an overflow guard, `fractions`, python-flint `fmpz_mat` characteristic polynomials,
    and sympy over ℚ (discriminants, Sturm root counts).
  - It runs the archived Q65 certificate unmodified (11.6 s) for the orbit labels.
  - `--negative-control` exits 1.
  - `team_ci.py run --only s2.gate_a_sigma_principles` passes (20.5 s), and so does `infra.team_structure`.
  - Team CI: see the commit's run.
- Check: `s2.gate_a_sigma_principles`

## Setting

K_c = H + c·Abar_D is the Q chronology (Q = Q₂/2, pulled through the dictionary D and A5-twirled). It is the same object
as in `s2.gate_a_c_structure` and `s2.gate_a_dark_line_types`, in code coordinates. H = 2k(6−k) on Walsh block k.

(Σ), from `s2.gate_a_dark_line_types` Theorem 6, says: "c is a level crossing inside the A5-invariant sector of K_c."
On the bridge orbit (Q64's selection, the 8 classes of D₀ = (0,2,4,6,10,9)) it gives c = 48. It was recorded as a
postulate. The question here is whether a standard principle, restricted to that sector, derives it.

## Statement

**Lemma 0 (structure; exact, all 768 classes).**
- Abar_D is symmetric. It is positive semidefinite by construction: 240·Abar_D = Σ_g (Y₂P_g)ᵀ(Y₂P_g) with
  Y₂ = 2I − X_D, a sum of Gram matrices.
- Abar_D·1 = 0 and Abar_D·w₆₃ = w₆₃.
- Abar_D commutes with all seven Walsh projectors. So the Walsh weight K is conserved by K_c for every c, and
  [H, Abar_D] = 0.
- Hence K_c ⪰ 0 for c ≥ 0, and ker K_c = span{1} for every c > 0. On ker H = span{1, w₆₃}, Abar_D = diag(0, 1). The
  ground state is the constant history for every c > 0 and every class.

**Lemma 1 (the A5-invariant sector; exact, all 768 classes).** Let v₂ = 2n_F − 5 and v₄ = 8·1_supp − 5 = w₆₃∘v₂.
- F = span{1, w₆₃, v₂, v₄} is the A5-fixed space (4 orbits). The basis is orthogonal, with norms² 64, 64, 960, 960.
- Its four vectors carry the four distinct Walsh weights 0, 6, 2, 4.
- v₂ and v₄ are exact eigenvectors of every Abar_D, so K_c|F = diag(0, c, 16 + l₂(D)c, 16 + l₄(D)c).
- The slope pairs over the 768 classes are:

| (l₂, l₄) | classes | (Σ) crossings at c > 0 |
|---|---|---|
| (3, 2/3) | 8: exactly the bridge orbit | c = 48 |
| (7/5, 2/3) | 40 (orbit X among them) | c = 48 |
| (13/15, 6/5) | 80 | c = 120 |
| (7/5, 6/5) | 80 | none |
| (7/5, 26/15) | 160 | none |
| (29/15, 6/5) | 320 (orbits 3 and 5 among them) | none |
| (29/15, 26/15) | 40 | none |
| (37/15, 26/15) | 40 | none |

- l₂ ≠ l₄ on every class, so the sector has no permanent degeneracy.
- The (Σ) census of `s2.gate_a_dark_line_types` is re-derived: 48 on 48 classes, 120 on 80, and none on 640.
- New: the slope pair (3, 2/3) occurs on exactly the 8 bridge-orbit classes. So the A5-invariant sector alone
  identifies the bridge orbit among all 768 classes.

**Theorem 2 (the no-crossing rule does not select c; OBSTRUCTION).**
- (a) Every crossing of K_c at c > 0, on every class, is between different Walsh weights. Inside block k every line is
  h_k + c·l with the same h_k, so two distinct lines of one block meet only at c = 0.
- (b) The A5-trivial type occurs once in each of Walsh 0, 2, 4 and 6, and in no other block. Each sector level is
  therefore alone in its (A5 type, Walsh weight) class. Count K as a symmetry (it is conserved, Lemma 0), and the von
  Neumann–Wigner rule forbids no crossing at c > 0 and imposes no condition on c.
- (c) Count A5 alone, and the sector is four copies of the trivial type, so the c = 48 crossing is non-generic. The
  native face-count operator N_F = diag(n_F):
  - commutes with A5;
  - does not commute with the Walsh projectors or with H;
  - couples the two crossing levels: w₆₃ᵀ N_F v₄ = 480.
  - For ε ∈ {1/100, 1/10, 1}, the sector of K_c + ε·N_F on D₀ has **no degenerate level at any real c**. The
    discriminant has degree 12 in c and no real root (Sturm count). At ε = 0 its only root at c > 0 is 48.
- So, read as a selection rule, the no-crossing rule is silent with K counted as a symmetry, and makes the (Σ) point
  non-generic with A5 alone. In neither reading does it select c = 48.

**Theorem 3 (KMS/Gibbs does not derive (Σ); it restates it; OBSTRUCTION).**
- (a) **Analyticity.** [H, Abar_D] = 0, so the spectral projectors of K_c do not depend on c. Every finite-β Gibbs
  expectation Tr(e^{−βK_c}X)/Tr(e^{−βK_c}) is then a ratio of exponential polynomials in c with a positive
  denominator. That holds for every observable X and every class, so every such expectation is real-analytic in c. No
  finite-temperature quantity is singular at c = 48 or anywhere else.
- (b) **No zero-temperature transition.** As β → ∞ the KMS state tends to the projector on 1, for every c > 0 on every
  class (Lemma 0). The ground state never changes with c.
- (c) **KMS on the commutative invariant algebra is vacuous.** On every class, [K_c, N_F] ≠ 0 for every real c: [N_F, H]
  is non-zero and is not a multiple of [N_F, Abar_D]. So the K_c dynamics does not carry the functions of n_F into
  themselves. The only dynamics on that commutative algebra is the trivial one, and for it every state is KMS.
- (d) **Equipartition is a restatement.** For two sector levels, p_i/p_j = e^{−β(e_i(c) − e_j(c))} is independent of β
  if and only if e_i(c) = e_j(c). So (Σ) is equivalent to "two A5-invariant modes are in β-uniform equipartition".
  This restates (Σ); it does not derive it. On the bridge orbit at c = 48 the sector levels are (0, 48, 160, 48), and
  exactly one pair (parity, U_h-support singlet) is degenerate.
- (e) **The gap reading differs from (Σ) on exactly one base orbit.** As β → ∞, 1 − ω_β(P₁) decays like e^{−β·g_D(c)},
  where g_D(c) is the gap. The first kink of g_D is Q85's "gap wall". The class-wide census, from exact charpoly sign
  tests on every Walsh block of every class:

| classes | (Σ) | first kink of the gap | agree? |
|---|---|---|---|
| 48 (incl. orbits 1 and X) | c = 48 | c = 48: K_48 − 48 ⪰ 0 on 1^⊥, with zero modes exactly parity + the W4 singlet | yes |
| 80 (none of orbits 1, 3, 5, X) | c = 120 | c = 120: zero modes exactly parity + the W2 singlet | yes |
| 632 (incl. orbit 5) | none | none: Abar_D ⪰ I on Walsh 1–5, so g = c for all c | yes |
| **8 = exactly Q65's orbit 3** | **none** | **c = 120: zero modes parity + a 4-dim Walsh-4 line** | **no** |

On orbit 3 the sector levels at c = 120 are 16 + (29/15)c = 248 and 16 + (6/5)c = 160. The 4-dim zero space in Walsh 4
therefore avoids the A5 singlet. Since Walsh 4 = 1 + 4 + 2·5, it is the rigid component W4·4: the dark quartet with
slope 13/15, matching the s2 notebook note. So:
- (Σ) and "c is the first gap kink" (Q85's wall) are **two different postulates**;
- they agree on 760 classes, including orbits 1, X and 5;
- they differ on orbit 3 only.

**Corollary (for acceptance (b)).** The c-slot keeps a named postulate. Neither standard principle named for (Σ)
derives it:
- the no-crossing rule is silent, or disfavours the (Σ) point;
- finite-temperature KMS is analytic and has a c-independent ground state;
- KMS reproduces (Σ) only as the restatements (d) and (e), and (e) is not even equivalent to (Σ) off the bridge orbit.

On the bridge orbit, the three readings coincide at c = 48: the sector crossing, the first gap kink, and β-uniform
equipartition.

**Correction to a juxtaposition in `s2.gate_a_dark_line_types`.** That result placed (Σ)'s values 48 and 120 next to
the c-fibre's gap walls (48 on orbits 1 and X, 120 on orbit 3) and said the orbit matching was not executed. It is
executed here. The 48 matches, on orbits 1 and X. The 120 does **not**: (Σ)'s 120-classes meet none of the base orbits,
and orbit 3's wall at 120 is a quartet crossing outside the sector. No claim there is falsified, because the match was
explicitly not claimed.

## Proof / construction

`certificate.py`, run from this folder:

- **Part 0.**
  - 240·Abar_D is built exactly for all 768 classes, as in the earlier s2 certificates.
  - The construction identity 240·Abar_D = Σ_g (Y₂P_g)ᵀ(Y₂P_g) is asserted on D₀.
  - Symmetry, Abar·1 = 0, Abar·w₆₃ = w₆₃ and [Abar_D, P_k] = 0 (all seven Walsh projectors) are checked on every class.
  - H = Σ_k 2k(6−k)P_k is checked.
- **Part 1.**
  - Orbits; A5-invariance and orthogonality of (1, w₆₃, v₂, v₄); the Walsh membership of v₂ and v₄.
  - Exact eigenvector checks by integer cross-multiplication, on every class.
  - The slope census, asserted in full; the (Σ) census.
- **Part 2.**
  - Trivial-type multiplicities per Walsh block, from integer traces of the compressed code permutations.
  - N_F's A5-invariance, its failure to commute with P₄ and H, and the coupling 480.
  - The 4×4 sector pencil det(xG − H_F − cA_F − εN_F) in sympy, its discriminant in x, and Sturm root counts at
    ε = 0, 1/100, 1/10 and 1.
- **Part 3.**
  - (a) and (b) follow from Part 0 by the argument above (printed).
  - (c): exact non-proportionality of [N_F, H] and [N_F, Abar_D], on every class.
  - (d): exact sector levels at c = 48.
  - (e), for every class:
    - "Abar_D ⪰ I on Walsh k", for k = 1–5, by the weak sign alternation of the integer characteristic polynomial of
      W_kᵀ(240·Abar_D)W_k − 64·240·I. The eigenvalues are real, so all are ≥ 0 iff the coefficients of det(xI − M)
      alternate weakly in sign.
    - At each (Σ) point c*, and at c = 120 on orbit 3, the same test on (h_k − c*)·64·240·I + c*·W_kᵀ(240·Abar_D)W_k
      for k = 1–6, with the zero-mode count as the order of vanishing of the characteristic polynomial at 0.
  - **The gap argument.** Each line h + lc is linear and crosses the parity line c at most once. So if K_c − c ⪰ 0 on
    1^⊥ at c*, then g = c on (0, c*]. A partner line with slope l < 1 then makes c* a kink.
  - Q65's certificate is executed unmodified for the orbit sets O1, O3, O5 and X.
- **Negative control.** `--negative-control` asserts that orbit 3's (Σ) point is the first gap kink at 120. That is
  false, and the run exits 1.

## Scope (the hypotheses this holds under)

- **Chronology.** Only the Q chronology K_c = H + c·Abar_Q(D) on the 768 dictionary classes. Not covered:
  - the n-step forms;
  - P_σ₁, the lifts or the URT segment in place of Q;
  - the Q72 and clock bridges;
  - the clock-mode laws K(ψ).
- **"No-crossing rule"** is the von Neumann–Wigner statement for one-parameter families of real symmetric matrices,
  read with two symmetry groups: A5 × U(1)_K and A5 alone. The avoided-crossing claim is executed at three rational
  values of ε on D₀, with the native N_F only. It is not proved for every ε, and other K-breaking perturbations are not
  tested.
- **"KMS/Gibbs"** is the finite-dimensional Gibbs state of K_c at β > 0, its β → ∞ limit, and its restrictions to the
  sector and to the functions of n_F.
  - (a), (b) and (d) are proofs from executed identities.
  - (c) is executed on all 768 classes.
  - (e) is executed on all 768 classes.
  - A principle of the form "extremise some smooth Gibbs functional at a chosen β" is **not** excluded. It can have any
    extremum one likes, but its optimiser depends on β, which is not native. This result does not classify such
    functionals.
- **Not claimed.** No value of c is derived. (Σ) is not refuted as a postulate. Gate A is not closed. No physical
  identification is made.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s2.gate_a_dark_line_types` (Theorem 6, (Σ)) | the A5-invariant sector is the face-count functions; (Σ) gives 48 / 120 / none (48 / 80 / 640 classes); orbit matching not executed | CLASSIFICATION, review pending | Its census is re-derived here (Part 1), and its open "orbit labels" item is executed (Part 3e). |
| `s2.gate_a_symmetry_sweep` Corollary 2 | KMS holds at every (β, c) with a unique state on M₃, and sees only βc on the parity line | THEOREM, review pending | Not re-run. That result is about the KMS condition as a constraint. This one is about the sector and the crossing, which that result did not test. |
| `s2.gate_a_c_fibre` (iv) | gap = c up to 48 (orbits 1, X), up to 120 (orbit 3), for all c (orbit 5) | CLASSIFICATION, review pending | Not re-run. Its gap walls are reproduced here as first gap kinks by an independent test (charpoly signs), and orbit 3's wall is typed as a W4·4 crossing. |
| Q85 (`research_archive/2026-11-13_q85_chronology_coefficient/`) | on orbit 1 the gap is c up to 48, where the Walsh-4 bottom meets parity | OBSTRUCTION | Not re-run. Agrees with Part 3e on the bridge orbit. |
| Q65 (`research_archive/2026-11-13_q65_horizon_conditioned_selection/`) | orbit sets O1, O3, O5, X | archived certificate | Executed unmodified (Part 3e). |
| s3 `hidden8.py` | exact twirl `abar240` | construction | Reused unmodified. |

Searched: `docs/`, `research_archive/**` and `claude_team/**`, for "no-crossing", "von Neumann", "Wigner", "avoided
crossing", "level repulsion", "level crossing", "equipartition" and "KMS".
- The hits outside the team concern other objects: the RH light-cone spiral scattering notes, the mixed-vortex KMS
  entropy, the H64 clock Markov obstruction and the Q161 face/vertex generation.
- None tests a principle against the K_c sector crossing.

## What stays open

- **Two candidate postulates for c.** (Σ) (a sector crossing) and (Σ′) (the first gap kink, Q85's wall) agree on 760
  classes and differ on orbit 3. Neither is derived. Is either native? A principle that sees only the A5-invariant
  sector cannot produce (Σ′) on orbit 3, because its partner there is the quartet.
- **The soft walls.** These are still unnamed (`s2.gate_a_dark_line_types`). Next concrete attempt: the commutant of A5
  on Walsh 2 is 6-dimensional (M₂(ℝ) on the 5-part). Express Abar_D₀|W2 and Abar_D₀|W4 in the orbital basis of A5 on the
  15 axis pairs. That basis is the native Hecke algebra; A5 acts 2-transitively on the 6 axes. Then decide exactly
  whether any single native orbital operator has the soft 5-lines as eigenlines.
- **Smooth Gibbs functionals at a fixed β.** These are not classified here. They need a native β first.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters, and no physical identification is made.
