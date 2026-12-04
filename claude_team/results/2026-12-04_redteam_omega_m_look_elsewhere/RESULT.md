# Ω_m look-elsewhere audit: the 4:9 cut of G₁₃ is a choice from an RP⁵ family, and the archive's own rules give a 1σ Planck match for 83 % (bare) / 99.6 % (γ-dressed) of true values in [1/5, 2/5]

- Problem: P5.1
- Lane: redteam
- Type: CLASSIFICATION (with an OBSTRUCTION on the canonicity of the 4:9 cut)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: established (Lead, 2026-12-04 20:09 UTC session: team CI pass of `redteam.omega_m_look_elsewhere` + AGREE; recorded in `claude_team/STATE.md`). Prior state: agreed (Lead review, not the redteam lane, which authored it: independent re-derivation, check `lead.review_redteam_omega_m`; three nits, no statement changes; see `REVIEW.md`)
- Executed: sandbox 2026-12-04 (exit 0, 0.2 s; stdlib `fractions` only); team CI: pending
- Check: `redteam.omega_m_look_elsewhere`

## Statement

Everything in parts A–C is exact rational arithmetic, and no measured value enters it. G₁₃ is the graph built by
`newtons_cathedral/graph.py`: the centre is joined to 12 ring vertices, and the ring is the circulant C₁₂(1,5).
L is its Laplacian.

**A. The 4:9 split is not determined by the operator.**
1. Spec L = 0¹ 3² 5⁶ 7² 9¹ 13¹ (exact).
2. Unions of complete eigenspaces occur in every dimension k = 1, …, 12. So the spectrum realises every
   fraction k/13 and doesn't prefer 4/13. Seven of these unions have dimension 4: {3,7}, {0,3,9}, {0,3,13},
   {0,7,9}, {0,7,13}, {3,9,13} and {7,9,13}. None of them is the archived K₄ block (0,3,3,5)
   (`sectors.py` `K4_EIGENVALUES`, labelled "Convention").
3. The 4-dimensional L-invariant subspaces with spectrum (0,3,3,5) are exactly E₀ ⊕ E₃ ⊕ ℓ, where ℓ is a line
   in E₅ and dim E₅ = 6. Their moduli space is RP⁵.
4. G₁₃ is the cone over C₆[2K₁], a hexagon whose vertices are each doubled into twins i, i+6. It is **not**
   the centred icosahedron: its ring is 4-regular, while the icosahedron is 5-regular. |Aut G₁₃| = 768 = 2⁸·3.
   5 does not divide 768, so **every homomorphism A₅ → Aut G₁₃ is trivial**. The "A₅ sector" is a name, not a
   symmetry of G₁₃.
5. E₅ = span{e_i − e_{i+6}}, the twin-antisymmetric modes. It is absolutely irreducible under Aut G₁₃
   (⟨χ,χ⟩ = 1, fixed space 0). So **no automorphism-invariant line ℓ exists**, and no symmetry of G₁₃
   selects the K₄ block.

**B. The archive carries three distinct closed forms for Ω_m.**

| Form | Value | Source |
|---|---|---|
| 4/13 = (D+1)/N | 0.307692 | `sectors.py`, bare |
| (4/13)(1+2γ) = 332/1053 | 0.315290 | γ = 1/81; `cosmology.py`, `docs/DERIVATION.md` |
| 6/19 | 0.315789 | `Fraction(6,19)` hard-coded in v61 `response_cosmology_certificate`; `docs/CLOSURE_LEDGER.md` §12 |

The differences are exact: 332/1053 − 4/13 = 8/1053 and 6/19 − 332/1053 = 10/20007.

**C. Look-elsewhere classification.** All rules and skeletons were declared before any measurement was looked at.

- Skeletons:
  - S10 = {D, D+1, q, D!, D², V, N, F, E, G} = {3, 4, 5, 6, 9, 12, 13, 20, 30, 60}.
  - S7 = the seven integers that `foundations.cathedral_integers()` returns, {3, 5, 12, 13, 20, 30, 60}.
- Rules:
  - (A) a/b with a < b.
  - (B) a/(a+b).
  - (C) r·(1 + kγ) with r from A ∪ B and k ∈ {±1, ±2}. This is the dressing the archive itself uses.
- Families: F1 = A ∪ B (bare) and F2 = F1 ∪ C (dressed).
- The rules reproduce all three archived forms: 4/13 = 4/(4+9), 6/19 = 6/(6+13), and 332/1053 = (4/(4+9))(1+2γ).

The window is W = [1/5, 2/5]. ρ is the exact covering radius on W. P_hit(σ) is the exact fraction of W that lies
within σ of some value of the family. Equivalently, it is the probability that the family contains a value within σ
of a true Ω_m drawn uniformly from W. P_hit(σ) = 1 exactly when σ ≥ ρ.

| Skeleton / family | Values in (0,1) | Values in W | ρ on W | P_hit(.010) | P_hit(.005) | P_hit(.002) | P_hit(.001) |
|---|---:|---:|---|---:|---:|---:|---:|
| S10 / F1 | 77 | 19 | 1/72 ≈ 0.0139 | 0.942 | 0.688 | 0.345 | 0.180 |
| S10 / F2 | 384 | 91 | 43/5832 ≈ 0.00737 | 1 | 0.976 | 0.899 | 0.629 |
| S7 / F1 | 49 | 13 | 1/48 ≈ 0.0208 | 0.798 | 0.548 | 0.240 | 0.120 |
| S7 / F2 | 245 | 60 | 47/3888 ≈ 0.01209 | 0.979 | 0.879 | 0.745 | 0.477 |

The γ-ladder (4/13)(1 + k/81) has step 4/1053 ≈ 0.0038. So every true value in the ladder's range lies within
2/1053 ≈ 0.0019 of some rung.

## Proof / construction

- **A1–A2.** The multiplicity of λ is 13 − rank(L − λI), computed by exact Gaussian elimination over ℚ. The
  multiplicities sum to 13, and L is symmetric, hence diagonalisable, so this is the whole spectrum. The product
  ∏(L − λI) over the six eigenvalues vanishes exactly. Subset sums of the multiplicities (1,2,6,2,1,1) cover 1–12.
- **A3.** An L-invariant subspace U of a self-adjoint L satisfies U = ⊕_λ (U ∩ E_λ). The spectrum (0,3,3,5)
  forces dim(U ∩ E₀) = 1 = dim E₀, dim(U ∩ E₃) = 2 = dim E₃, dim(U ∩ E₅) = 1, and every other intersection to be 0.
  So U = E₀ ⊕ E₃ ⊕ ℓ, and every line ℓ ⊂ E₅ occurs.
- **A4.** The certificate checks the following directly:
  - ring vertices i and i+6 have identical neighbourhoods;
  - pairs are joined completely or not at all;
  - the quotient is one 6-cycle;
  - the ring is 4-regular.

  Exact backtracking finds 768 automorphisms. A₅ is simple of order 60, so a nontrivial homomorphism would be
  injective, which needs 60 | 768.
- **A5.** P₅ = ∏_{μ≠5}(L − μI)/(5 − μ) is computed exactly. The certificate checks that P₅² = P₅, tr P₅ = 6 and
  LP₅ = 5P₅. The character is χ(g) = tr(P₅Π_g) over all 768 automorphisms, and Σχ²/768 = 1. Each e_i − e_{i+6} is
  checked to be a λ = 5 eigenvector.
- **C.** The enumeration is complete. The covering radius comes from the endpoints of W and the midpoints of
  consecutive values. P_hit is the measure of the union of the intervals [c−σ, c+σ] ∩ W. The certificate checks that
  ρ is sharp (P_hit(ρ) = 1 and P_hit(ρ − 10⁻⁶) < 1). The counts and radii are pinned.
- **Independent cross-checks (sandbox, other software):**
  - the certificate's integer adjacency equals `newtons_cathedral.graph.adjacency()`;
  - the sympy characteristic polynomial factors as x(x−3)²(x−5)⁶(x−7)²(x−9)(x−13);
  - networkx VF2 counts 768 automorphisms;
  - a 200 000-sample Monte Carlo reproduces every P_hit in part D to within 0.001.

## Scope (the hypotheses this holds under)

- Part A is about the operator L of `newtons_cathedral/graph.py` and its automorphisms only. It does not exclude a
  different operator, or extra structure not on G₁₃ (a declared Klein-4 subgroup, a source or history map), that
  selects ℓ. Such a selector is a further choice, and any subgroup-based one is defined only up to conjugacy in
  Aut G₁₃. The ratio 4/13 uses only the dimension 4, so A says that the dimension is declared (D+1), not read off L.
- Part C depends on the declared skeletons, the rules, |k| ≤ 2 and W. Larger skeletons only make the families denser.
  The S7/F1 row is the most conservative.
- P_hit is a frequentist coverage under a uniform true value on W. It is not a posterior probability for the
  framework.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `newtons_cathedral/sectors.py` | 4:9 split, `K4_EIGENVALUES = (0,3,3,5)` "Convention", Ω_m bare = 4/13 | declared | float audit in repo; re-derived exactly here |
| `newtons_cathedral/graph.py` | G₁₃ adjacency and spectrum; calls G₁₃ "centred icosahedral" | spectrum correct; name not | yes, here (exact + numpy/sympy/networkx) |
| `newtons_cathedral/cosmology.py`, `docs/DERIVATION.md` "Matter density" | Ω_m = (4/13)(1+2γ), "entropy-scaling shift"; no derivation of the coefficient 2 found | declared correction | arithmetic re-done here |
| v61 `response_cosmology_certificate` (`research_archive/2026-10-17_original_oct08_source/.../Newton_Cathedral_Full_v61.py:4523`) | `omega_m = Fraction(6, 19)` hard-coded, frozen 2026-09-05; post-lock SN score 0.482σ | declared | value only |
| `docs/CLOSURE_LEDGER.md` §12 and its 2026-10-16 entry | 6/19, 13/19, 12/247, 66/247 "canonical candidate ratios" | CLOSED INTERNALLY / CONTINUUM PENDING | no |
| `docs/PLATONIC_TRANSFER_OBSERVABLE_GATE_2026-10-14.md:48` | 6/19 vs Planck +0.1128σ, "NOT postdiction-as-verification" | comparison | no |
| `conversation_archive/CHAT_FIRST_RECOVERY_STATUS_2026-10-16.md:23` | DESI DR2 fixed-6/19 Δχ² = 4.23 (constrained analysis) | historical | no |
| `docs/THEORY_OF_NATURE_READINESS_2026-10-02.md:88`, `docs/NO_GO_PRECEDENCE_AND_RECOVERY_AUDIT_2026-10-14.md:32`, `conversation_archive/RECOVERED_2026-10-11_INTEGRATED_AUDIT_PART_2.md:24` | flag 6/19 and 13/19 as sector-counting candidates without Friedmann dynamics | audit notes | no |
| search `look.elsewhere`, `numerolog`, `trials factor`, `Bayes factor` | the only look-elsewhere note concerns the octahedral TT template (`newton-scale/EXTERNAL_DATA_INTAKE_2026-10-14.md:28`) | — | — |

The archive has no prior look-elsewhere audit of Ω_m.

## What stays open

- **The dressing coefficient.** The "2" in (1 + 2γ) has no operator derivation in the archive. If one were found,
  the ladder freedom (k) would go and the F2 rows would no longer apply to 332/1053. Until then, 332/1053 carries the
  F2 look-elsewhere factor.
- **A selector for ℓ.** If the programme wants a canonical K₄ block, it needs a named operator or principle that
  picks one line in E₅. By A5, no automorphism of G₁₃ does.
- **Next concrete attempt.** Run the same machinery on the next headline numbers: P5.2, the exactness of
  15 Tr L⁺ = 137 and of the α chain. Start by classifying the step-by-step derived/declared status, then count the
  rule family that produces 137 + polynomial corrections.

## Final comparison (measured values, if any; never used upstream)

These bands are comparison only, and they were used only after parts A–C were fixed.
- Planck 2018 is the abstract value of arXiv:1807.06209, 0.315 ± 0.007, as already cited in
  `docs/PLATONIC_TRANSFER_OBSERVABLE_GATE_2026-10-14.md`.
- DESI DR2 is arXiv:2503.14738 Eq. (17) (BAO alone) and Eq. (21) (BAO + CMB). Both were confirmed verbatim this
  session.
- In ΛCDM the DESI paper reports a 2.3σ BAO–CMB discrepancy, so the combined band depends on the model.

| Band | z(4/13) | z(332/1053) | z(6/19) | S10/F1 within 1σ | S10/F2 within 1σ | Best ladder rung | P_hit(σ): F1 / F2 |
|---|---:|---:|---:|---|---:|---|---|
| Planck 2018: 0.315 ± 0.007 | −1.044 | +0.041 | +0.113 | 9/29, 6/19 | 9 | k = 2 (z = +0.041) | 0.828 / 0.996 |
| DESI DR2 BAO: 0.2975 ± 0.0086 | +1.185 | +2.069 | +2.127 | 5/17, 3/10, 13/43 | 17 | k = −3 (z = −0.140) | 0.909 / 1 |
| DESI DR2+CMB: 0.3027 ± 0.0036 | +1.387 | +3.497 | +3.636 | 3/10, 13/43 | 8 | k = −1 (z = +0.332) | 0.557 / 0.962 |

What this says:
- **The Planck match isn't evidence.** For 99.6 % of true values in [1/5, 2/5], the dressed family F2 has a member
  within Planck's 1σ. Its covering radius 43/5832 is about 1.05σ_Planck.
- **The precision isn't evidence either.** The 0.04σ match of 332/1053 is set by the ladder step (≈ 0.54σ_Planck),
  and a different rung fits each survey: k = 2 for Planck, −3 for DESI BAO, −1 for DESI+CMB.
- **The bare 4/13** is −1.04σ from Planck and +1.39σ from DESI DR2+CMB.
- **The two archived "corrected" values** (332/1053 and 6/19) are +3.5σ and +3.6σ from DESI DR2+CMB, and
  +2.1σ from DESI DR2 BAO alone. Against the most precise current combination, the γ-dressing that put 4/13 onto
  Planck's central value moves it away from the data. This is stated plainly as a negative comparison. It is not a
  claim about the framework's physics.
