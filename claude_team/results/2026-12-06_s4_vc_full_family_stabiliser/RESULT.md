# The full native face families have no continuous symmetry: the ad-stabiliser of span N(ℝ³) in so(20) is zero, so (VC) on the full pentagon or pentagram family has no solution anywhere in so(20); the Lie algebra each family generates is exactly so(9) ⊕ su(2) ⊕ g₂ (dim 53), and its only su(2) ideal is f₁(ℝ³)

- Problem: P4.3 / P4 (c), from (VC) to a derivation (s4 RESUME HERE, 2026-12-06 13:05)
- Lane: s4
- Type: OBSTRUCTION (Theorem 1, Corollary 2), with a CLASSIFICATION of the generated algebra (Theorem 4)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06 (exit 0, 21.2 s, 818 named checks) and `team_ci.py run --only` (pass, 21.46 s).
  Team CI run 47683702031 on commit 45152ae: PASS (this check 25.23 s).
- Check: `s4.vc_full_family_stabiliser`

## Setting

Notation is that of `results/2026-12-06_s4_ih_selection_face_su2/`, rebuilt exactly here.
- The face space is ℝ²⁰ with the permutation inner product; A5 = the 60 proper rotations; P = the face inversion.
- N_P(x) = Σ_k (x·v_k) O1_k (pentagons) and N_Q(x) = Σ_k (x·v_k) O2_k (pentagrams), x ∈ ℝ³. Both are A5-equivariant,
  typed 3 and I_h-even.
- 𝒩 = span N(ℝ³) ⊂ so(20). Its **stabiliser** is 𝔰𝔱(𝒩) = {Y ∈ so(20) : [Y, 𝒩] ⊂ 𝒩} and its **centraliser** is
  𝔠(𝒩) = {Y ∈ so(20) : [Y, N(x)] = 0 for all x}. The map ρ: 𝔰𝔱(𝒩) → gl(𝒩) is Y ↦ ad_Y restricted to 𝒩.
- **(VC)** for an su(2) given as a linear X: ℝ³ → so(20) means [X(y), N(x)] = N(y × x) for all x, y.
- f₁(x) = ι₃[x]_×ι₃⁺ (the rotations of the face 3-summand ι₃) and f₃ (the J-linear hidden 3) are as in the census;
  μ = 2 − (2/3)√5.

## Statement

**Lemma 0 (dichotomy; proof, with the hypothesis executed).** ρ(𝔰𝔱(𝒩)) is either 0 or all of so(3).
- ad_Y is antisymmetric for the Frobenius form when Y ∈ so(20).
- The Frobenius Gram matrix on N(e₁), N(e₂), N(e₃) is scalar: 80 for N_P and 100 + 20√5 for N_Q (A5, executed).
- So ρ takes values in so(3), and ρ(𝔰𝔱) is an A5-stable subalgebra of so(3) = 3, hence 0 or so(3).

**Theorem 1 (OBSTRUCTION; exact, executed twice).** For N = N_P and for N = N_Q:
- 𝔠(𝒩) = 0 and 𝔰𝔱(𝒩) = 0.
- No nonzero element of so(20) maps span N(ℝ³) into itself under ad.
- The same holds for the Galois-conjugate (3′-typed) families Σ_k (x·v̄_k) O_k.

**Corollary 2 (proof from Theorem 1; (a) also executed directly).**
- (a) No linear X: ℝ³ → so(20) satisfies (VC). The full native families are vector operators for **no su(2) in
  so(20)**, not only for none of the 7 in 𝔷 (`s4.ih_selection_face_su2`, Theorem 6(a)).
- (b) More generally, no nonzero Lie subalgebra of so(20) leaves 𝒩 invariant. This covers:
  - every su(2), A5-stable or not, with any typing;
  - every identification of 𝒩 with the adjoint, that is, the twisted form [X(y), N(Ax)] = N(A(y × x)) for any
    A ∈ GL(3);
  - every u(1).
- (c) The group {g ∈ O(20) : g𝒩gᵀ = 𝒩} is a closed subgroup with Lie algebra 𝔰𝔱(𝒩) = 0. It is therefore finite,
  and it contains the face action of I_h (A2 and A3).

**Theorem 3 (positive controls; exact, executed with the same solver).** In each of these, (VC) is solvable and ρ(𝔰𝔱) = so(3).

| Family | dim 𝔠 | dim 𝔰𝔱 |
|---|---|---|
| f₁ | 136 = dim so(17) | 139 |
| proj_𝔷 N_P = −2f₁ + f₃ | 46 | 49 |
| proj_𝔷 N_Q = (1 − √5)f₁ + (23/4 + 11/4·√5)f₃ | 46 | 49 |
| the diagonal f₁ + f₃/μ | 46 | 49 |

- The common kernel of the last family has dimension 9, so so(9) supplies 36 of the 46.
- So the projection onto 𝔷 turns a family with **zero** stabiliser into one with a **49-dimensional** stabiliser.

**Theorem 4 (the generated algebra; exact, plus a mod-p lower bound matched by an exact upper bound).**
- ℝ²⁰ = 1 ⊕ E₉ ⊕ ι₃ ⊕ O₇ orthogonally (H0, H0b):
  - E₉ is the I_h-even part minus the constants, with A5 content 4 + 5;
  - ι₃ is the face 3;
  - O₇ is the rest of the I_h-odd part, with A5 content 3′ + 4.
- For both families, every N(x) is block diagonal for this splitting (H2).
- On ι₃, N(x) = λf₁(x), with λ = −2 for N_P and λ = 1 − √5 for N_Q (H3). These are exactly the f₁-coefficients of the
  𝔷-projections.
- **Lie{N(e₁), N(e₂), N(e₃)} = so(E₉) ⊕ f₁(ℝ³) ⊕ 𝔤₇, of dimension 36 + 3 + 14 = 53.** Here 𝔤₇ ⊂ so(O₇) is
  14-dimensional and perfect, and it fixes exactly a line of 3-forms on O₇ (H4–H8).
- **𝔤₇ ≅ g₂.** So for both native families the generated algebra is so(9) ⊕ su(2) ⊕ g₂.

**Corollary 5 (proof).**
- (a) The only su(2) ideal of Lie{N(ℝ³)} is f₁(ℝ³), for both families. f₁ is one of the three I_h-stable su(2)'s of
  the 7, and it lies in the native face algebra.
- (b) Lie{N(ℝ³)} contains neither ℝW nor any A5-stable su(3). So it realises the su(2) factor and not the u(1) or the
  colour factor of the registry algebra.

## Proof

*Lemma 0.* For Y ∈ so(20), ⟨[Y, A], B⟩ = −⟨A, [Y, B]⟩ for the Frobenius form.
- If [Y, N(e_j)] = Σ_i M_ij N(e_i) and the Gram matrix is gI (A5, executed), then M is antisymmetric.
- ρ is A5-equivariant: ρ(P_g Y P_gᵀ) = R_g ρ(Y) R_gᵀ, because N(R_g x) = P_g N(x) P_gᵀ (A2).
- An A5-stable subspace of so(3) ≅ 3 is 0 or everything.

*Theorem 1.* Write Y = Σ_{a<b} y_ab (E_ab − E_ba) (190 unknowns) and add the 9 unknowns M_ij. The equations
[Y, N(e_j)] = Σ_i M_ij N(e_i) give 570 equations over ℚ(√5), using the upper-triangular entries.
- C1 and C2: the K-rank is 190 without M and 199 with it (python-flint, realified to ℚ). So both kernels are zero.
- D3 and D4 repeat this in a different field and different code. All entries lie in ℤ[φ] (D2). Reduction modulo the
  prime ideal (p, √5 − s), with p = 1000039 and s² ≡ 5 (mod p), is a ring map. numpy elimination over F_p gives full
  column rank, 190 and 199.
  - A minor that is nonzero modulo the ideal is nonzero in ℚ(√5), so the kernels are zero over ℚ(√5).
  - The system has coefficients in ℚ(√5), so the kernels are zero over ℝ as well.
- G1 and G2: the same computation, executed for the Galois conjugates.

*Corollary 2.*
- (a) If X satisfies (VC), then X(y) ∈ 𝔰𝔱(𝒩) = 0 for every y. That forces N(y × x) = 0, contradicting A4.
  E1 executes it directly: for each e_i, the target column (N(e_i × e_j))_j raises the rank.
- (b) Any subalgebra leaving 𝒩 invariant lies in 𝔰𝔱(𝒩). In the twisted form, X(y) ∈ 𝔰𝔱(𝒩) again.
- (c) The Lie algebra of the stabiliser of a subspace under a linear action is the infinitesimal stabiliser. A compact
  Lie group with zero Lie algebra is finite. (Standard; not executed.)

*Theorem 3.* F1 and F2 run the same functions as Theorem 1. F0a, F0b and F0c re-check the inputs: f₁ is a Lie hom,
[f₃x, f₃y] = μf₃(x × y), and the 𝔷-projection coefficients are orthogonal residuals on f₁ and f₃. F3 checks that the
common kernel has dimension 9.

*Theorem 4.*
- The splitting: H0 checks the projectors, and H0b gives the A5 content from projector characters.
- Block diagonality is H2. On ι₃, H3 gives Π₃N(x)Π₃ = λf₁(x) with λ ≠ 0, so the ι₃-block algebra is f₁(ℝ³).
- On E₉ the block generates at least 36 dimensions modulo the prime ideal (H4), which is at most dim so(9) = 36.
- On O₇, the exact closure over ℚ(√5) has dimension 14 (H5). It is perfect (H6), and its space of invariant 3-forms
  is 1-dimensional (H7).
- Upper bound: for block-diagonal generators, Lie{N} lies in the direct sum of the three block algebras, of dimension
  36 + 3 + 14 = 53.
- Lower bound: modulo the prime ideal, Lie{N} has dimension 53 (H8).
- So Lie{N} equals that direct sum, with so(E₉) as its first summand.

*𝔤₇ ≅ g₂.* This step is a proof, not executed.
- 𝔤₇ lies in so(7), so it is compact. It is perfect, so it is semisimple.
- The compact semisimple Lie algebras of dimension 14 are g₂ and su(3) ⊕ su(2) ⊕ su(2). The simple dimensions are
  3, 8, 10, 14, 15, 21, …, and 14 = 14 = 8 + 3 + 3 are the only decompositions.
- A faithful real representation of su(3) ⊕ su(2) ⊕ su(2) has dimension at least 10: at least 6 for su(3), plus at
  least 4 for su(2) ⊕ su(2), or at least 12 for a tensor product. 𝔤₇ acts faithfully on ℝ⁷, so 𝔤₇ ≅ g₂.
- H7 is consistent with this: G₂ is the stabiliser of a generic 3-form on ℝ⁷.

*Corollary 5.*
- (a) so(9), su(2) and g₂ are simple, and the ideals of a direct sum of simple algebras are the sub-sums. The only
  3-dimensional one is the ι₃ summand, f₁(ℝ³).
- (b) P N(x) P = N(x) (A3), so every element of Lie{N} is P-even. W is P-odd (I5).
  - By census Theorem 3 (review pending), the only A5-stable su(3)'s in so(20) are 𝔤₃ and 𝔤₃′.
  - Both have P-odd generators: P negates their five symmetric generators (`s4.ih_selection_face_su2` II2). So
    neither lies in Lie{N}.

## Scope (the hypotheses this holds under)

- The face space ℝ²⁰ with the permutation inner product, so(20) as the ambient algebra, and the two named families with
  weights x·v_k (and their Galois conjugates).
- Theorem 1 is **per family**. For a combination sN_P + tN_Q, the stabiliser is not covered.
  - 𝔰𝔱 ≠ 0 is a Zariski-closed condition on (s : t), and it fails at (1 : 0) and (0 : 1). So the exceptional (s : t),
    if any, form a finite set. That set has not been computed.
- "Vector operator" means (VC) with the identity frame or any GL(3)-twisted frame (Corollary 2(b)). Operators outside
  so(20), such as non-orthogonal Y ∈ gl(20), were not tested.
- Theorem 4's identification 𝔤₇ ≅ g₂ rests on the classification of compact simple Lie algebras and their minimal
  faithful representations, which was not executed. The executed facts are dim 14, perfect, inside so(7), and a
  1-dimensional space of invariant 3-forms.
- Corollary 5(b) uses the census (review pending) and II2 of `s4.ih_selection_face_su2` (review pending).
- **Not claimed:**
  - that the su(2) ideal of Lie{N} is the physical weak su(2);
  - that g₂ has a physical role;
  - anything about 3 versus 3′.

## Prior-work ledger

Search: grep over `research_archive/`, `docs/` and `claude_team/` for "G2 / g₂ / G₂ / exceptional Lie / octonion",
"normaliser / stabiliser of span / vector operator" and "Lie algebra generated by the pentagon family".
- No prior use of g₂ as a Lie algebra. The hits are labels: the G_1, G_2 functions in Q86 and s1's Hopf operators G_n.
- No prior stabiliser or normaliser computation for face families. The hits are in the RH-spiral archive and the
  signed-dictionary K2 theorem, which concern other objects.

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-06_s4_ih_selection_face_su2/` | Th 4: Lie{O1_k} = so(1^⊥) for all 12 pentagons; Th 5: 𝔷-projections; Th 6: (VC) on the 7 su(2)'s of 𝔷 | review pending | Th 5 coefficients re-checked on f₁, f₃ (F0c); Th 6(a) strengthened from "none of the 7" to "no su(2) in so(20)" |
| `claude_team/results/2026-12-06_s4_a5_stable_su3_census/` | the only A5-stable su(3)'s in so(20) are 𝔤₃, 𝔤₃′; f₁, f₃, μ | review pending | used, proof-only, in Cor 5(b); μ re-checked (F0b) |
| `claude_team/results/2026-12-04_s4_face_hodge_complex_structure/` | W, Ph; compressed face operators generate so(8) on the hidden 8 | established | consistent: here the hidden 8 splits by I_h into the 4 in E₉ and the 4 in O₇ (H0b) |
| `research_archive/2026-11-11_hidden_parity/` | hidden 4₃ I_h-odd, 4₅ I_h-even; W parity-odd | archived | consistent with H0b and I5 |

## What stays open

1. **Two named principles now disagree.**
   - (VC) applied after projecting onto 𝔷 selects the diagonal f₁ + f₃/μ (`s4.ih_selection_face_su2`, Th 6).
   - **(GI)**, "the su(2) is an su(2) ideal of the Lie algebra generated by a native 3-typed family", selects
     **f₁(ℝ³)** for both families (Corollary 5(a)). It needs no projection and no choice of normalisation.
   - Both are still principles we chose, not derivations. (VC) on the full families is dead (Corollary 2).
2. **The pencil sN_P + tN_Q.** Compute the finite exceptional set of (s : t) with 𝔰𝔱 ≠ 0 through Hom_A5(R, so(20)), for
   R = 1, 3, 3′, 4, 5 (dimensions 1, 12, 12, 13, 13, from B2):
   - each R gives a small linear pencil;
   - only R = 3 can carry ρ ≠ 0 (Lemma 0);
   - the rank drops at the real roots of a determinant of degree at most 26.
   Also: is the generated algebra so(9) ⊕ su(2) ⊕ g₂ for every member of the pencil, or does it jump?
3. **g₂ on O₇ = 3′ ⊕ 4.** Its A5 typing, its relation to W and to the hidden 8 (one of whose 4's lies in O₇), and
   whether other native families generate it. None of this is computed.
4. The registry u(1) and colour su(3) are outside Lie{N} (Corollary 5(b)). Any native generation of them needs a
   P-odd generator, such as W.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
