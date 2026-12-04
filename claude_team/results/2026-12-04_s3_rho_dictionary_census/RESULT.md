# The channel ratio ρ_D(c) on all 768 dictionary classes: 74 distinct rational functions, all equal to 9/8 at c = 0. The selected orbit is never extremal for c > 0, but it is exactly the set of classes on which ρ_D is stationary at c = 0, equivalently U_hᵀ(12·Abar − H)U_h = 0 on the hidden 8. This holds for the one-step Q only: for Qⁿ, n = 2…6, no class is stationary.

- Problem: P3.1 close-out (LEAD DIRECTIVE 2026-12-04 20:09: the 768-class census of ρ_D(c) in one certificate)
- Lane: s3
- Type: CLASSIFICATION (the complete census of a precisely posed finite problem, plus one exact characterisation)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-04 20:52 UTC. Exit 0, 49 exact checks in 7.7 s, using integers, `fractions` and sympy
  (Sturm counts via `Poly.count_roots`). No floating point enters any check. The local team-CI runner
  (`team_ci.py run --only s3.rho_dictionary_census`) reported `pass 8.47s`. Team CI: see the commit's run.
- Check: `s3.rho_dictionary_census`
- Companion file: `census.md`, the full table of the 74 functions. The certificate regenerates it and fails on any
  difference (`python certificate.py --write` rewrites it).
- Builds on: `s3.channel_resolved_susceptibility` (review pending). It reuses `hidden8.py` from there, and its Theorem 1
  for the reading of ρ as the surviving observable.

## Statement

**Setting.** For a signed history dictionary D, let K_c(D) = H + c·Abar_D. Here H = 15I − Σ_{i<j}X_iX_j. Abar_D is the
A5 Reynolds average of (I − Q)ᵀ(I − Q), with Q = Q₂/2 the URT two-successor transfer pulled to code coordinates through D.
The source is the native hidden 8: U_h = M·Ph/√2 on im P3 ⊕ im P5 (two copies of the A5 irrep 4), and it does not depend
on D. The channel susceptibilities are y₃, y₅ in U_hᵀK_c⁺U_h = y₃P3 + y₅P5, and ρ_D(c) = y₅/y₃. All numbers a, p, q, m₁
below are in Abar units (the certificate works with 240·Abar).

**Theorem A (closed form, every dictionary, every c ≥ 0).** For each of the 768 proper-A5 classes there are rationals
(a, p, q, m₁) such that, exactly:
- Abar_D S5 = a·S5. The P5 channel has one pole, 16 + a c.
- Abar_D² S3 = p·Abar_D S3 − q·S3, and S3ᵀAbar_D S3 = m₁·S3ᵀS3 as 20×20 matrices. The P3 channel has two poles
  18 + μ±c, with μ±² − pμ± + q = 0.
- a, p, q > 0 and p² > 4q, so the poles are real and distinct and K_c is positive definite on the source for c ≥ 0.
  The P3 source is never an Abar eigenvector (no class is degenerate).
- Hence U_hᵀK_c⁺U_h = y₃P3 + y₅P5 with y₅ = 1/(16 + a c), y₃ = (18 + (p − m₁)c)/(324 + 18pc + qc²), and

  **ρ_D(c) = (324 + 18p c + q c²) / ((16 + a c)(18 + (p − m₁)c)).**

Abar_D depends only on the class of D: for all 46,080 signed dictionaries D′ = g·D, the dictionary index of D′ is the
code rotation g composed with that of D. So ρ is well defined on classes, and the census covers every signed dictionary.

**Theorem B (classification).**
1. Exactly **74 distinct** rational functions ρ_D occur. Each is reduced of degree (2, 2) (no cancellation).
   Multiplicities (classes per function, with the number of such functions): 48¹ 40¹ 32¹ 16¹⁶ 12¹² 8¹⁹ 4²⁴
   (74 functions, 768 classes). The full list is `census.md`.
2. ρ_D is invariant under the history complement I and the reversal R, and **not** under the alternating flip S
   (`histories._Sd`; this is the Q24 generator, not s2's symmetry group 𝒮). ρ_D is constant on 20 of the 96 Q24 orbits.
   The stationary set of item 4 is nonetheless a whole Q24 orbit.
3. **ρ_D(0) = 9/8 for every class.** At c = 0 the dictionary drops out.
4. ρ′_D(0) = m₁/16 − 9a/128 = (9/8)(m₁/18 − a/16). It is **zero on exactly the 8 Q64-selected classes** (one Q24 orbit,
   containing D₀ = (0,2,4,6,10,9)). It is positive on 60 classes (7 functions) and negative on 700 (66 functions).
5. Equivalently, the **selected orbit is exactly the set of classes on which U_hᵀAbar_D U_h is proportional to
   U_hᵀH U_h** on the hidden 8. These compressions are a·P5 + m₁·P3 and 16·P5 + 18·P3, and on the selected orbit
   U_hᵀ(12·Abar − H)U_h = 0. Also a = 4/3 (the P5 pole 16 + 4c/3) occurs on exactly those 8 classes.
6. **D₀ is never extremal for c > 0.** The exact sign of ρ_D − ρ_D₀ on all of (0, ∞) (Sturm counts) is:

   | Relation to ρ_D₀ on c > 0 | Functions | Classes |
   |---|---|---|
   | above for every c > 0 | 6 | 56 |
   | below for every c > 0 | 64 | 680 |
   | crosses exactly once, from above | 1 | 4 |
   | crosses exactly once, from below | 2 | 20 |
   | equal (the selected orbit) | 1 | 8 |

7. **Range.** ρ_D(∞) = q/(a(p − m₁)). For every class and every c ≥ 0, **863/1752 < ρ_D(c) < 2613/2072**. Both bounds
   are c → ∞ limits of single functions, each carried by 4 classes: minimal representative (0,3,5,11,7,9) for the
   lower one and (0,2,4,10,6,9) for the upper one. So both are sharp and neither is attained. 72 of the 74 functions
   are strictly monotone on c > 0; 2 have one interior critical point each.
8. **The characterisation is specific to the one-step chronology (negative result).** Take the n-step Dirichlet forms
   Abar⁽ⁿ⁾ = Reynolds[(I − Qⁿ)ᵀ(I − Qⁿ)] (Q86) for n = 2, …, 6. On all 768 classes the Walsh blocks stay invariant,
   S5 stays an eigenvector and the first-moment Schur form holds, so ρ′⁽ⁿ⁾_D(0) = m₁/16 − 9a/128 still applies (only
   first moments enter). But **no class is stationary for any n = 2…6, D₀ included**. Two examples on D₀:
   (a, m₁) = (11/10, 6/5) at n = 2, and (1, 1) at n = 5, 6. Item 4 is a property of the two-successor Q itself, not of
   the Dirichlet-form family.

**Corollary (what ρ predicts as a function of the free c).** c is not fixed by Gate A (s2). So ρ predicts a band, not
a number:
- on the selected orbit, ρ(c) = 9/8 − 9c²/(800(c+12)²) ∈ (891/800, 9/8] for every c ≥ 0. Its deviation from 9/8 is
  second order in c (Theorem B4).
- over all dictionaries and all c ≥ 0, ρ ∈ (863/1752, 2613/2072).

The value 9/8 at c = 0 is the ratio of the H-eigenvalues 18/16 on Walsh 3 and Walsh 2. It is dictionary-blind and
chronology-free.

**Archive consistency (independent recomputation).**
- The equal 2+2 P3 split (Q82's (4,2,2,0) pattern) occurs on exactly 272 classes, 34 Q24 orbits and 14 pole sets, as
  Q82 §2c reports.
- The archived Kbar poles 266/15, 389/20 and 391/20 (2026-11-10 note, c = 1) are the tuple (26/15, 3, 899/400, 3/2).
  That tuple occurs on exactly 32 classes, none of them selected, as Q82 reports.
- The archived-dictionary ratio ρ_arch(1) = 152099/138320 was obtained last session by arithmetic on cited poles only.
  It is now computed from the operator.

## Proof / construction

All steps are executed in `certificate.py`; the step numbers follow its Parts.

0. **Provenance and well-definedness.** The int64 Reynolds twirl equals `hidden8.abar240` (object-exact) on D₀ and on
   the first class. Every entry is bounded by 60·max|Y|, and every product passes an explicit overflow guard, so int64
   is exact here. The 60 code rotations form a group.

   For all 46,080 pairs (class representative, rotation): idx_{g·D} = π_g ∘ idx_D, with π_g the code action of g. Hence
   A_{g·D} = P_g A_D P_gᵀ and the twirl is unchanged.

   The source is D-independent and fixed once: S5 = d·M·P5 lies in Walsh 2 and S3 = d·M·P3 in Walsh 3, with d = 30.
   H = 16 on Walsh 2 and 18 on Walsh 3, and S_sᵀS_s′ = 2d²δ_ss′P_s.
1. **Per class (768).** Abar_D is symmetric and commutes with the Walsh-2 and Walsh-3 projectors, so Walsh 2 ⊕ 3 is
   K_c-invariant and K_c⁺ acts there as the inverse. The eigen-relation on S5, the Krylov relation on S3 (all 20
   columns) and the first-moment Schur identity (the full 20×20 matrix) are checked by integer cross-multiplication.
   Then non-degeneracy and positivity are checked.

   Abar_D is positive semidefinite by construction (a sum of Gram matrices) and H ≥ 16 on Walsh 2 ⊕ 3, so K_c > 0 there
   for every c ≥ 0.
2. **Closed form.** This is a symbolic identity, proved once. Modulo t² − pt + q, (h + ct)⁻¹ = α + βt with
   α = (h + pc)/Δ, β = −c/Δ and Δ = h² + hpc + qc². The relations of step 1 make every A^jS3 a scalar combination of
   S3 and AS3, and make S3ᵀAS3 = m₁S3ᵀS3. Hence S3ᵀ(h + cAbar)⁻¹S3 = (α + βm₁)S3ᵀS3, and y₃ = α + βm₁ at h = 18.

   **Independent check.** Exact 35×35 Gauss–Jordan inversion of K_1 on Walsh 2 ⊕ 3 was run for three non-selected
   classes: the max and the min of ρ at c = 1, (0,2,10,6,8,5) and (0,3,5,11,7,9), and one with ρ′(0) > 0,
   (0,2,4,8,7,10). All LDLᵀ pivots are positive. The result equals y₃P3 + y₅P5 from the closed form, entry by entry.
3. **Classification.** Canonical reduced forms are counted, with the denominator normalised to constant term 1. The
   multiplicity spectrum, the I/R/S invariance, ρ_D(0), the symbolic derivative at 0, the stationary set and the
   a = 4/3 set are checked over all classes.
4. **Order and range.** For each function k ≠ k₀, the numerator of ρ_k − ρ₀ (the denominators are positive) vanishes
   at c = 0. After dividing by c, the positive real roots are counted exactly. The band 863/1752 < ρ < 2613/2072 is
   proved for every function by Sturm counts of HI·Den − Num and Num − LO·Den on [0, ∞), both positive at 0. The
   critical points are counted from the numerator of ρ′.
5. **Archive cross-checks**, as listed above. Then `census.md` is regenerated and compared.

## Scope (the hypotheses this holds under)

- **Operator.** K_c = H + c·Abar_D with the archived H, the two-successor Q = Q₂/2, and the A5 Reynolds average over the
  60 code rotations. The full census (Theorems A and B1–B7) covers this chronology only. For the n-step forms (n ≤ 6)
  only the first-order statement B8 is computed. P_σ₁ in place of Q merges the P3 poles (Q82 §2d). The Q72 bridge and
  other C-symmetric chronologies (Q85) are not included.
- **Source.** The native hidden 8, U_h on im P3 ⊕ im P5, with the L-labels P3 and P5 from the face Laplacian.
- **Range of c.** c ≥ 0. For c < 0, K_c can lose positivity and the statements are not claimed.
- **Order statements.** These hold on the open half-line c > 0. At c = 0 all classes tie at 9/8.
- **Reading ρ as the observable.** That ρ is the unique surviving observable is Theorem 1 of
  `s3.channel_resolved_susceptibility` (review pending): axioms G_V, RGW, N_GL and RGi. Those rules see the unordered
  pencil spectrum, so they are functions of max(ρ, 1/ρ). Because ρ_D(0) = 9/8 > 1 for every class, near c = 0 this is
  ρ itself. So the stationarity characterisation (B4) holds for **every** admissible observable F = f(ρ) with
  f′(9/8) ≠ 0, not only for ρ. The census numbers themselves (Theorems A and B) do not depend on Theorem 1.
- **What B4 and B5 are, and are not.** They are exact characterisations of the Q64-selected orbit by a criterion
  different from Q64's conditioned likelihood. Two different criteria pick out the same 8 classes. That is a fact, not
  a derivation.
  - The condition "the surviving observable is stationary when the chronology is switched on" was found by computing,
    not posited beforehand. Calling it a selection principle would need a native reason for it, which is not given here.
  - It is a first-order condition at c = 0 only. ρ_D₀ still varies at second order, so no class has a c-independent ρ.
  - It does not survive replacing Q by Qⁿ for any n = 2…6 (B8): the stationary set becomes empty. Any principle built on
    it must therefore also say why the one-step transfer is the chronology.
- **No measured value** enters anywhere. No ARF, coupling or physical pole is identified.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-04_s3_channel_resolved_susceptibility/` | Theorem 1: the axioms ⇒ F = f(pencil spectrum), ratios only. Theorem 2: ρ(c) on D₀ only. `hidden8.py` | CLASSIFICATION, review pending | yes: sandbox and team CI |
| `research_archive/2026-11-13_q82_oriented_source_weights/` §2a–2c | Walsh-block invariance of Abar for every D; branch poles and source weights over all 768 classes; (4,2,2,0) on 272 classes; archived poles on 32 classes. Some unequal splits are given only in float. The channel ratio was never formed | THEOREM / CLOSED INTERNALLY | yes (`research.q82_oriented_source_weights`, ~18 s) |
| `research_archive/2026-11-13_q85_chronology_coefficient/` | c is blind for weights, projectors and residues for every A5- and C-commuting chronology; complement maps to complement on all 768 classes. Consistent with I-invariance here | THEOREM / CLOSED INTERNALLY | yes |
| `research_archive/2026-11-14_q86_parity_history_energy/` | H_bits is a native chronology form on all 768 classes; w₆₃ energy is 1 | THEOREM | yes |
| `research_archive/2026-11-13_q90_source_clock_energies/` | Census over 768 classes of σ₁-clock Fourier energies of the source (5 spectra), a different decomposition (clock modes, not A5 branches of K_c) | THEOREM | yes |
| `research_archive/2026-11-12_q64_conditioned_selection/`, `cathedral_engine.histories.selected_orbit` | the conditioned-likelihood principle selecting the 8 classes | conditional selection | yes (recomputed in this certificate) |
| `claude_team/results/2026-12-04_s2_gate_a_c_fibre/`, `…_s2_gate_a_symmetry_sweep/` | c is free on the record; S-invariant principles select only S-fixed points | THEOREM, review pending | yes (team CI) |
| `claude_team/results/2026-12-04_redteam_omega_m_look_elsewhere/` | \|Aut G₁₃\| = 768: a different object from the 768 dictionary classes (LEAD note) | established | yes |

No archived or team result forms ρ_D, or classifies it over dictionaries. This census is new; its inputs reproduce Q82.

## What stays open

- **Is first-order chronology-insensitivity a principle?** ρ′_D(0) = 0, equivalently U_hᵀ(12·Abar − H)U_h = 0, holds
  exactly on the Q64-selected orbit, for the one-step Q only (B8).
  - A native reason for it would turn this characterisation into a Gate A selection with no likelihood input.
  - The candidate reading: the one observable that survives static RG, normalisation and scale freedom should not move,
    at first order, when the undetermined chronology is switched on.
  - Whether it is a corollary of Q64's principle (which also uses only the one-step Q₂) or independent of it is not
    known. This is P2.3 territory (s2). It is noted for the Lead and s2 in the s3 notebook, not asserted here.
- Why 1/12: on the selected orbit the hidden-8 compressions satisfy U_hᵀAbar U_h = (1/12)·U_hᵀH U_h. No structural
  account of the constant is given.
- Theorem 1 uses N_GL. The weaker group (only the A5 commutant GL(2) ⊗ I₄) is still not stated as a theorem.
- P3.2: does any native observable carry a scale label? ρ is dimensionless, and every pole here is static
  (no z = 0 pole), so a static scheme label is the most this construction can carry.

## Final comparison (measured values, if any; never used upstream)

None. ρ is a ratio of static susceptibilities of the hidden source. No physical identification is made, so there is
nothing to compare.
