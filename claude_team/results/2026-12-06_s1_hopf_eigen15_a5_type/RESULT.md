# Q55's eigenvalue-15 Hopf targets are the A5 irrep 4. C₊₄ ranges over Sym²M* ≅ ℂ³ (one dimension per J-weight), and no reading of C10–C13 in MAP_SPEC selects a line in it

- Problem: P1.4a (Hopf route; LEAD DIRECTIVE 2026-12-06 08:20, explorer proposal `2026-12-06_hopf_section_product` adopted)
- Lane: s1
- Type: LEMMA (Lemmas 1–3 executed; Proposition 4 and Corollary 5 proved in text from them)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06 (exit 0, 76 checks, 1.0 s); `team_ci.py run --only` pass (1.18 s); team CI: see notebook
- Check: `s1.hopf_eigen15_a5_type`

## Statement

Notation. 2I is the binary icosahedral group, and z is its order-10 Hopf fibre generator (Re z = φ/2). V_n ⊂ ℂ¹²⁰ is the
charge-n sheet, and V_n¹⁵ is its L₆₀₀ = 15 eigenspace. A5 = 2I/{±1} acts by left multiplication. H8 = 4₃ ⊕ 4₅ is the hidden
quartet pair on the 20 Hopf faces (cosets q⟨w⟩). T_n = B_n†F P_h is Q55's hidden lift.

**Lemma 1 (A5 type of the Q55 targets; exact, executed).** Take the data of the archived original
`research_archive/2026-11-12_hopf_charged_carrier/hopf_charged_carrier.py`, made exact (Part A), and work in Q55's own
12-dimensional coset frame B_n, over ℚ(ζ₁₀). Then for each n ∈ {+2, −2, +4, −4}:
1. L_n satisfies (x − 12)(x − 15)(x² − 20x + 80) = 0. E₁₅ = (L_n − 12)(L_n² − 20L_n + 80)/15 is idempotent of rank 4,
   and the L = 12 eigenspace has rank 5.
2. The left action ρ_n is monomial in the frame, with entries that are powers of ζ₁₀. It is a representation of 2I
   (checked on all 14 400 pairs) and commutes with L_n. **tr(ρ_n(g)E₁₅) = χ₄(g) for all 120 g ∈ 2I.** So V_n¹⁵ is the A5
   irrep 4. The full sheets are V_{±2} = 3 ⊕ 4 ⊕ 5 and V_{±4} = 3′ ⊕ 4 ⊕ 5, where 3 is the rotation representation
   (χ = φ at angle 2π/5).
3. Q55 Theorem 2 also holds exactly: L_nT_n = 15T_n; T_n has rank 4 on 4₃, on 4₅ and on H8 (it is injective on each
   quartet and maps onto V_n¹⁵); G₂ + G₋₂ = 2a₂P3 + 2b₂P5 and G₄ + G₋₄ = 2a₄P3 + 2b₄P5 with a₂, b₂, a₄, b₄ as in Q55;
   and Σ_n G_n = P_h.

**Lemma 2 (Hom spaces; exact, from the certified characters).** χ(4₃) = χ(4₅) = χ₄ on all of 2I. So H8 ≅ 4 ⊗ M, with
M = Hom_A5(4, H8) the 2-dimensional multiplicity space. Then:

| Hom_A5(H8, V_n¹⁵) | Hom_A5(Sym²H8, V_n¹⁵) | Hom_A5(Λ²H8, V_n¹⁵) | Hom_A5(Sym²4, 4) | Hom_A5(Λ²4, 4) | Hom_A5(Sym²V₂¹⁵, V₄¹⁵) | End_A5(V₄¹⁵) |
|---|---|---|---|---|---|---|
| 2 | 3 | 1 | 1 | 0 | 1 | ℂ |

Since Sym²(4 ⊗ M) = Sym²4 ⊗ Sym²M ⊕ Λ²4 ⊗ Λ²M, we get **Hom_A5(Sym²H8, V₄¹⁵) ≅ Sym²M\***, the quadratic forms on M. The
three blocks 33, 55 and 35 are its coordinates in the face-Laplacian basis (e₃, e₅) of M.

**Lemma 3 (the native complex structure; exact, executed).** Work in End(ℝ²⁰) with the face inner product. The
antisymmetric A5-commutant on H8 is 1-dimensional. It is spanned by a rational X, built from the 8 A5-orbitals on pairs
of faces, with **X² = −15 P_h**. X maps 4₃ isomorphically onto 4₅ and back. So the orthogonal A5 complex structures on
H8 are J = ±X/√15. This is the established P4.3 normalisation J = W/√15, reached here by a different construction. For
every n, ker T_n is not X-invariant (rank[T_n; T_nX] = 8 over ℚ(ζ)). So **Q55's T_n is neither J-linear nor
J-antilinear**. Under J, Sym²(H8 ⊗ ℂ) splits into weights +4, 0 and −4. Hom into V₄¹⁵ is 1-dimensional in each weight
(Hom_A5(Sym²4, 4) = 1, Hom_A5(4 ⊗ 4, 4) = 1).

**Proposition 4 (posing C₊₄ against C10–C13; proof in text from Lemmas 1–3).** Let C range over
Hom_A5(Sym²H8, V₄¹⁵) ≅ ℂ³, with y ∈ H8 ⊗ ℂ carrying charge 2 by the external phase y ↦ e^{2iα}y. This is MAP_SPEC's
reading, and under it all of Sym²H8 has charge 4. Take the readings of C10–C13 recorded in MAP_SPEC §3:
- (a) **C11, R1 as a joint isometry**: Σ_n‖Φ_n(y)‖² = ‖y‖² for all y, where Φ = (linear ±2 sheets, C(y, y), C̃(ȳ, ȳ)).
  This **forces C = C̃ = 0**. Replacing y by λy, the |λ|⁴ coefficient is ‖C(y,y)‖² + ‖C̃(ȳ,ȳ)‖², which must vanish for
  every y. The squares y ⊗ y span Sym²ℂ⁸ (rank 36, executed), so C = 0.
- (b) **C11, graded**: ‖C(y,y)‖² = κ‖y‖⁴ for all y, with κ > 0. This has **no solution**. Polarisation turns it into
  C†C = κ·Id on Sym²ℂ⁸ (rank 36), but rank C†C ≤ dim V₄¹⁵ = 4.
- (c) **Any constraint that sees C only through one Hermitian form c†Hc with H > 0** selects no line. Examples are the
  averaged or Hilbert–Schmidt reading of C11, and C12 (one overall normalisation). The solution set of c†Hc = κ is
  invariant under U(3, H), which is transitive on lines.
- (d) **C13.** Suppose C enters linearly in the charge-4 field, as the current ψ̄₄C(y,y) + h.c. Then the Hessian in ψ is
  L₄(a), whatever C is, so no pole or residue depends on C. Suppose instead C enters as the image state (the Q60 reading).
  On the target L₄ = 15 (executed), so the sheet kinetic is 15‖C(y,y)‖², and the constraint reduces to (b) or (c).
- (e) **C10**, Schur relaxation over an A5-invariant Gaussian source, at second order in C. The induced charge-4
  self-energy on V₄¹⁵ is A5-equivariant. End_A5(V₄¹⁵) = ℂ (executed), so the self-energy is σ(c)·1 with
  σ(c) = c†Sc, which is case (c).

So, in the recorded readings, C10–C13 either annihilate the space (C11 as R1, both pointwise forms) or see C only
through Hermitian forms. **None of them selects a line of the 3-dimensional space.**

**Corollary 5 (what does select a line).** Read the clock U(1) as acting on the *real* hidden 8 through the native
complex structure, y ↦ cos 2α·y + sin 2α·Jy. Q161da (`research_archive/2026-11-21_q161_hidden_complex_chiral_bridge/`)
already adopted this reading for its source map, so it is a C3′ datum rather than a choice made here. Under it, the
**linear** constraint C3 alone cuts Hom_A5(Sym²H8, V₄¹⁵) from 3 to **1**: the charge +4 quadratics are
Sym²H^{1,0}, and Hom_A5(Sym²H^{1,0}, V₄¹⁵) = 1 (Lemma 3). The same reading cuts the charge-2 linear maps from 2 to 1. By
Lemma 3 this reading is **not** the one built into Q55's lifts, because no T_n is J-pure. The J-selected charge-2 map
is T₂∘π^{1,0} up to scale, with π^{1,0} = (1 − iJ)/2 = (1 − iX/√15)/2. The J-selected C₊₄ is C∘(π^{1,0} ⊗ π^{1,0}) for
any C whose weight +4 part is non-zero. Neither has a non-zero multiple defined over ℚ(ζ₁₀). Such a multiple S would
satisfy SX = i√15·S with X rational, so i√15 = √−15 would lie in ℚ(ζ₁₀). But the only quadratic subfield of ℚ(ζ₁₀)
is ℚ(√5). In particular, the explorer's map1 (section product) and map2 (face product) are built over ℚ(ζ₁₀), so
**neither is the J-selected line**. The J-line is the weight +4 projection of either one, provided that projection is
non-zero, which is not tested here.

## Proof / construction

`certificate.py`, Parts A–F, all exact (integers, ℤ[√5]/4, ℚ(ζ₁₀) as 4 × 4 companion blocks, flint `fmpz_mat`/`fmpq_mat`):
- **A. Anchor.** The archived float icosians match exact ℤ[√5]/4 points. The archived table equals the exact product
  (14 400 entries). zi = ⟨z⟩. fof is the partition into right cosets q⟨w⟩. adjF is 2I-invariant and satisfies the
  dodecahedral minimal polynomial. The exact P3, P5 (polynomials in adjF) equal the archived float P3, P5 to < 10⁻¹².
  Fm = F′/√6.
- **B and C.** The coset representatives are chosen exactly as Q55's verifier chooses them. 10L_n = 120 − B′†AB′ is a
  12 × 12 matrix over ℤ[ζ₁₀]. For g q_j = q_{π(j)} z^m, ρ_n(g) has entry ζ^{nm} at (π(j), j). The character is
  tr(ρ_n(g)E₁₅) = Σ_j ζ^{nm_j}(E₁₅)_{j,π(j)}, compared with χ₄ as an element of ℚ(ζ₁₀). This is not the explorer's
  method: the explorer traced the 120-dim left-regular action against the fibre projector.
- **D.** T′_n = √60·T_n is realified. Then L_nT′_n = 15T′_n, the ranks are checked, and Σ_n G_n = P_h, all exactly.
- **E and E′.** Character inner products in `Fraction`. Orbitals of A5 on face pairs; X = P_h(O − Oᵀ)P_h; rank tests.
- **F.** The spanning of squares (rank 36), and L₄ = 15 on the target.

## Scope (the hypotheses this holds under)

- The 2I/600-cell Hopf carrier exactly as archived (`hopf_charged_carrier.py`, Q55). A5 acts by left multiplication.
  This lemma says nothing about the v61 route, where Q53 makes A5 act trivially on matter.
- "3" means the rotation representation. 3 and 3′ are exchanged by the Galois automorphism √5 ↦ −√5.
- Proposition 4 covers only the readings of C10–C13 stated in (a)–(e). In (e) the source is Gaussian with an A5-invariant
  covariance, and the statement is at second order in C. Another reading (for example, matching the full quartic
  ‖C(y,y)‖² to a named native quartic, or an extremal principle on the pencil of two Hermitian forms) can select a line.
  Each such reading would be a new named premise.
- Corollary 5 is conditional on the J-reading of C3′. That premise was adopted in Q161da, but it is **not derived**.

## Prior-work ledger

| Source | Scope | Status | Executed here? |
|---|---|---|---|
| `claude_team/proposals/2026-12-06_hopf_section_product.md` + `_test.py` (explorer) | T2/T3: same A5 types and Hom counts, via the 120-dim regular trace; T5: map1 = (1/√5, 2 − √5, 1/3) vs map2 = (1, 1, 1) | PROPOSAL, sandbox | re-run in sandbox (exit 0, 0.8 s); T2/T3 re-derived independently here; T5 not re-derived |
| `research_archive/2026-11-12_q55_hopf_wilson/` (Q55) | L_n, spectra, hidden images in 15, completeness (float residuals) | THEOREM, CLOSED INTERNALLY | Thm 2 re-certified exactly (Lemma 1.3) |
| `research_archive/2026-11-12_hopf_charged_carrier/hopf_charged_carrier.py` | archived 2I data; sheet contents (float) | WIP certificate | executed as the anchor; its sheet table agrees (Lemma 1.2) |
| `research_archive/2026-11-12_q60_hopf_h64_frame/` (Q60) | M_n = T_nJU_h†, M†M = P8 | THEOREM (fixed frame) | not re-run |
| `research_archive/2026-11-13_q60_charge_tensor_ward/` | asks for an A5-equivariant C₊₄ | CONDITIONAL THEOREM | existence answered: non-zero, 3-dim space |
| `research_archive/2026-11-21_q161_hidden_complex_chiral_bridge/` (Q161da) | J = W/√15 on the real source, J P3 = P5 J, complex-structure-preserving A | THEOREM (conditional source typing) | not re-run; its J agrees with Lemma 3 (X² = −15P_h, X swaps 4₃ and 4₅) |
| `claude_team/results/2026-12-04_s4_face_hodge_complex_structure/` (P4.3) | ±J the only orthogonal A5 complex structures on the hidden 8 | **established** | agrees; reached here from orbitals |
| `claude_team/results/2026-12-04_s1_map_spec/` | C2 Hopf counts 2, 2, 3, 3, conditional on the target type | CI green, review pending | the condition is now discharged |

Search terms: eigenvalue 15, χ₄, C₊₄, C_{+4}, symmetric square, complex structure, J-linear, Hopf. No archived
certificate of the A5 character of V_n¹⁵, and none of J-purity of T_n, was found. No shared-Queue item was taken.

## What stays open

- Whether the J-reading of C3′ should be adopted for the Hopf route. If it is, the next step is to build the
  J-selected C₊₄ (and the J-selected charge-2 map) over ℚ(ζ₁₀, √−15). Then test whether it equals E₁₅∘μ∘(π^{1,0}T₂ ⊗ π^{1,0}T₂),
  the explorer's section product made J-pure.
- The explorer's two native lines (map1, map2), which are T5 of the proposal, have not been re-derived here.
  Their weight decomposition under J is unknown.
- The joined Hopf action (current or state reading) and its Ward, Schur and pole tests: C7, C8, C10 and C13 proper.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
