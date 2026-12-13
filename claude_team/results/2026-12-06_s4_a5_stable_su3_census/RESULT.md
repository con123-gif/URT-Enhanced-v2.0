# Every A5-stable su(3) in so(V) for the native carriers: vertex 12, face 20 and End(4) each carry exactly two (the adjoint on σ⊕5, σ = 3, 3′), each unique; the hidden 8 carries none; codes 64 carry 388 orbit types; on the face space the A5-stable u(1)⊕su(2)⊕su(3) with registry typing are exactly 7, all with u(1) = ℝW and the unique su(3) 𝔤₃′

- Problem: P4.3 / P4 (c)
- Lane: s4
- Type: CLASSIFICATION
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: established (Lead, 2026-12-07 04:30 UTC: team CI pass, 3 passing runs incl. 47746880814, + AGREE; recorded in `claude_team/STATE.md`). Prior state: agreed (Lead review, 2026-12-07: independent re-derivation, check `lead.review_s4_a5_stable_su3_census`; four nits, no statement change; see `REVIEW.md`)
- Executed: sandbox 2026-12-06 (exit 0, 10.2 s, 1025 named checks) and `team_ci.py run --only` (pass, 10.8 s); team
  CI: see the s4 notebook entry of 2026-12-06
- Check: `s4.a5_stable_su3_census`

## Statement

Throughout, A5 is the group of the 60 proper icosahedral rotations (`cathedral_engine.geometry.a5_rotations`). Each
carrier V is a real orthogonal A5-module. An **A5-stable su(3)** is a Lie subalgebra 𝔤 ⊂ so(V), isomorphic to su(3),
with ρ(g) 𝔤 ρ(g)⁻¹ = 𝔤 for all g. The carriers are:

| Carrier | Native action | A5 content (executed) |
|---|---|---|
| vertex 12 | permutation of the icosahedron vertices | 1+3+3′+5 |
| face 20 | permutation of the 20 faces | 1+3+3′+2·4+5 |
| hidden 8 | (im C)^⊥ ⊂ face 20, C the face–vertex incidence (Q79–Q83) | 2·4 |
| End(4) | conjugation on the hidden quartet's End(4) (character χ₄²) | 1+3+3′+4+5 |
| codes 64 | Q3 geometric A5 on the 64 axis codes (H64 in code coordinates) | 4·(1+3+3′+4+5) |

**Theorem 1 (criterion and orbit structure; proof below).** Let 𝔤 ⊂ so(V) be an A5-stable su(3).
- (a) There is a unique homomorphism σ: A5 → SU(3) with Ad ρ(g)|𝔤 = Ad σ(g). Up to conjugacy, σ is the trivial
  representation, 3 or 3′. There is also a homomorphism τ: A5 → O(V), commuting with the integrated SU(3), with
  ρ(g) = π(σ(g)) τ(g).
- (b) V = ⊕_R R ⊗_{D_R} M_R over the real irreps R of su(3). Its A5 character is
  χ_V = Σ_R b_R^σ · χ_{c_R}, with at least one R nontrivial.
  - For R of real type V(p,p): b_R^σ = χ_{R∘σ}, and the multiplicity space M_R = c_R is a real A5-module.
  - For R = V(p,q)_ℝ, p ≠ q, of complex type: b_R^σ = 2χ_{V(p,q)∘σ}, and M_R = c_R ⊗ ℂ.
- (c) Conversely, every such datum (σ, {c_R}) is realised by some A5-stable su(3) in so(V).
- (d) Two A5-stable su(3) with the same datum are conjugate under the orthogonal A5-commutant C = O(V)^{A5}.
  - For σ ≠ 1, those with a given datum form one C-orbit, of dimension
    d = dim so(V)^{A5} − dim z(𝔤)^{A5} = Σ_ψ n_ψ(n_ψ−1)/2 − Σ_{R real} Σ_ψ m_{R,ψ}(m_{R,ψ}−1)/2 − Σ_{R complex} Σ_ψ m_{R,ψ}².
  - Here n_ψ and m_{R,ψ} are the multiplicities of the A5-irrep ψ in V and in c_R, and the trivial R is included
    with c₁ = the remainder.

**Theorem 2 (census; exact, executed).** The complete list of data (σ, {c_R}) is:

| Carrier | Data | Orbit dimension |
|---|---|---|
| vertex 12 | σ = 3: 𝔰𝔲(3)_adj ⊗ 1 ⊕ 1 ⊗ (1+3′); σ = 3′: 𝔰𝔲(3)_adj ⊗ 1 ⊕ 1 ⊗ (1+3) | 0, 0 |
| face 20 | σ = 3: adj ⊗ 1 ⊕ 1 ⊗ (1+3′+2·4); σ = 3′: adj ⊗ 1 ⊕ 1 ⊗ (1+3+2·4) | 0, 0 |
| End(4) | σ = 3: adj ⊗ 1 ⊕ 1 ⊗ (1+3′+4); σ = 3′: adj ⊗ 1 ⊕ 1 ⊗ (1+3+4) | 0, 0 |
| hidden 8 | **none** | — |
| codes 64 | **388** data, 194 with σ = 3 and 194 with σ = 3′ (mirror images) | d from 2 to 28 |

Further details of the census:
- σ = 1 never occurs, because it needs some A5-multiplicity ≥ 6.
- In every datum on vertex 12, face 20 and End(4), the su(3) acts by its adjoint on the σ ⊕ 5 summand and by zero on
  the rest.
- On codes 64 the su(3) irreps that occur are ℂ³, 8, Sym²ℂ³, V(2,1), 27, Sym³ℂ³, V(3,1), Sym⁴ℂ³ and Sym⁵ℂ³ (the last
  two only in the codes census; V(3,3) and Sym⁶ℂ³ never fit). The orbit-dimension distribution is printed by the
  certificate.
  `python certificate.py --list64` lists all 388 data; the sorted list has sha256 prefix `a7b4d0f731c69ceb`.
- On codes 64, the datum "adjoint once ⊕ trivial" has d = 6: a line in the ℝ⁴ multiplicity space of σ and one in
  that of 5.

**Theorem 3 (explicit and unique on the vertex and face spaces; exact, executed).** For V = vertex 12 and V = face 20,
let ι₃(x) = (⟨x, p_i⟩)_i and ι₅(S) = (p_iᵀ S p_i)_i. The p_i are the vertices, or the face centroids
c_f = Σ_{v∈f} v. Let 𝔰 = so(3) ⊕ Sym²₀(ℝ³) be su(3) with A5 acting through the geometric rotations (σ = 3).
- Then 𝔤₃ = {Φ ad_X Φ⁺ : X ∈ 𝔰}, with Φ = [ι₃, λι₅] and λ² = t, is an A5-stable su(3) in so(V).
  - t = (5 − √5)/8 on the vertices; t = 35/24 − 5√5/8 on the faces. t is fixed by antisymmetry and is positive.
- 𝔤₃′ = its entrywise Galois conjugate √5 ↦ −√5 is the σ = 3′ one.
- Each is the **only** A5-stable su(3) of its σ in so(V). It acts on σ⊕5 and kills the constants, the other triplet
  and (face space) the hidden 8.
- Checked exactly:
  - antisymmetry; dim 8; [𝔤,𝔤] ⊂ 𝔤 and [𝔤,𝔤] = 𝔤 (so compact semisimple of dim 8, i.e. su(3));
  - stability under two generators of the 60 rotations;
  - D𝔤D = 𝔤 for D = I − 2P₅, the Cartan involution, which with d = 0 and the support makes the C-orbit one point;
  - 𝔤₃ ≠ 𝔤₃′.

**Theorem 4 (face space: the u(1) is W; exact, executed).**
- dim so(12)^{A5} = 0, dim so(20)^{A5} = 1 and dim so(64)^{A5} = 30.
- On the face space, so(20)^{A5} = ℝW, where W is the Q101 face Hodge operator, rebuilt here. W is antisymmetric,
  nonzero and invariant under all 60 rotations.
- XW = WX = 0 for every X ∈ 𝔤₃ ∪ 𝔤₃′.
- Hence the A5-stable subalgebras of so(face 20) isomorphic to u(1) ⊕ su(3) are **exactly** ℝW ⊕ 𝔤₃ and ℝW ⊕ 𝔤₃′.
  - With the registry typing (u(1) typed 1, su(3) typed 3′⊕5), the subalgebra is ℝW ⊕ 𝔤₃′, and it is unique.
  - Reason: the centre of an A5-stable u(1)⊕su(3) is an A5-stable line, which A5, being perfect, fixes pointwise. So it
    lies in so(20)^{A5} = ℝW, and the derived algebra is one of the 𝔤_σ.

**Theorem 5 (face space: the su(2) factor; exact, executed).** Let 𝔷 be the centraliser of ℝW ⊕ 𝔤₃′ in so(face 20).
- dim 𝔷 = 22 (exact linear solve). As an A5-module 𝔷 = so(1⊕3) ⊕ u(4) = 1 + 3·3 + 3′ + 4 + 5, so
  Hom_A5(3, 𝔷) is 3-dimensional.
- Its basis f₁, f₂, f₃ is executed: each is A5-equivariant, valued in 𝔷, and the three are independent.
  - f₁(x) = ι₃[x]_×ι₃⁺ rotates the face 3-summand.
  - f₂(x) = ι₃(x)𝟙ᵀ − 𝟙ι₃(x)ᵀ is the boost between the constants and the 3.
  - f₃(x) = J-linear part of Ph(Σ_k (x·v_k) O1_k)Ph. The O1_k are the vertex pentagons, and the J-linear part of Z is
    (Z − WZW/15)/2. It is the 3 ⊂ u(4) on the hidden 8.
- Brackets, all exact:
  - [f₁x, f₁y] = f₁(x×y) and [f₁x, f₂y] = f₂(x×y);
  - [f₂x, f₂y] = κ f₁(x×y), with κ = 20α = 1400 + 600√5 > 0;
  - [f₃x, f₃y] = μ f₃(x×y), with μ = 2 − (2/3)√5 ≠ 0;
  - f₃ commutes with f₁ and f₂.
- Hence f = af₁ + bf₂ + cf₃ is a Lie homomorphism (ℝ³, ×) → 𝔷 iff a = a² + κb², b = 2ab and c = μc². The real
  solutions are (a, b) ∈ {(0,0), (1,0), (½, ±1/(2√κ))} and c ∈ {0, 1/μ}: 7 nonzero ones.
  - (½, ±1/(2√κ)) are su(2)_L and su(2)_R of so(1⊕3).
- Distinct homomorphisms have distinct images. The only A5-equivariant automorphism of (ℝ³, ×) is the identity, and
  every A5-stable su(2) typed 3 is such an image, since two type-3 actions are conjugate in SO(3).
- **So the A5-stable subalgebras of so(face 20) isomorphic to u(1)⊕su(2)⊕su(3) with the registry typing
  (1; 3; 3′⊕5) are exactly 7**, namely ℝW ⊕ 𝔨 ⊕ 𝔤₃′ for the 7 su(2)'s 𝔨. The u(1) and the su(3) are the same in all
  seven. The mirror typing (1; 3′; 3⊕5) gives 7 more.

## Proof

*Theorem 1 (a).*
- A5 acts on 𝔤 ≅ su(3) by automorphisms. Aut(su(3))/Inn = ℤ/2, and A5 is perfect, so the action lands in
  Inn = PSU(3) = SU(3)/ℤ₃.
- The lift to SU(3) exists because H²(A5; ℤ/3) = Hom(H₂(A5), ℤ/3) ⊕ Ext(H₁(A5), ℤ/3) = Hom(ℤ/2, ℤ/3) = 0. It is
  unique because Hom(A5, ℤ/3) = 0. Call it σ.
  - This lift is standard (scout note 2026-12-07, `claude_team/literature/a5_in_su3.md`; folded 2026-12-13 as carried
    nit). Out(su(3)) = ℤ/2 and A5 is perfect, so the action is inner. The Schur multiplier of A5 is ℤ/2 (ATLAS), so
    H²(A5; ℤ/3) = 0.
  - The resulting typing σ ⊕ 5 of the adjoint is the classical branching 8 → (L = 1) + (L = 2) of SU(3) along
    A5 ⊂ SO(3) ⊂ SU(3), with the triplet σ. What is new here is only the census of which native carriers realise it.
- The 3-dimensional complex representations of A5 are 3, 3′ and 3·1, all with determinant 1, so σ ∈ {1, 3, 3′} up to
  conjugacy.
- Let π: SU(3) → SO(V) integrate 𝔤 ⊂ so(V) (SU(3) is simply connected). Then ρ(g)π(h)ρ(g)⁻¹ and π(σ(g)hσ(g)⁻¹) are
  homomorphisms of the connected group SU(3) with the same differential, so they are equal.
- Then τ(g) := π(σ(g))⁻¹ρ(g) commutes with π(SU(3)), and a two-line computation shows it is a homomorphism.

*(b).*
- Decompose V under π(SU(3)) × τ(A5). Every self-conjugate SU(3) irrep V(p,p) is of real type: it is the Cartan
  component of Sym^p(su(3)_ℂ), with multiplicity one in the complexification of a real module, and a quaternionic irrep
  would occur there with even multiplicity. The others occur as realifications V(p,q)_ℝ ≅ V(q,p)_ℝ, with commutant ℂ.
- All A5-irreps are of real type, so a complex multiplicity space is c ⊗ ℂ for a real A5-module c.
- χ_{V(p,q)∘σ}(g) = s_λ(z, 1, z⁻¹) at z = e^{iθ_g}, which is real because s_λ is symmetric and {z, 1, z⁻¹} is closed
  under inversion. So the realified block has character 2χ_{V(p,q)∘σ}·χ_c.
- If every R were trivial, 𝔤 would act by zero, which is impossible.

*(c).*
- Build V′ = ⊕ R ⊗ M_R with an SU(3) × A5-invariant inner product. V′ and V are A5-modules with equal characters, hence
  orthogonally equivalent (polar part of an intertwiner). Transport 𝔤.

*(d).*
- Conjugate σ₂ to σ₁ inside SU(3). The two SU(3) × A5 structures are then isomorphic orthogonal modules, and the
  intertwiner U satisfies Uρ(g)U⁻¹ = ρ(g), so U ∈ C, and U𝔤₁U⁻¹ = 𝔤₂.
- Lie(N_C(𝔤)) = {X ∈ so(V)^{A5} : [X, 𝔤] ⊂ 𝔤} = (𝔤 ⊕ z(𝔤))^{A5}. This is because derivations of 𝔤 are inner, and
  𝔤 ∩ z(𝔤) = 0.
- 𝔤^{A5} = (σ ⊕ 5)^{A5} = 0 for σ ≠ 1.
- z(𝔤) = ⊕_R so(M_R) or u(M_R). A5 acts on it through τ, giving the stated count. so(V)^{A5} = ⊕_ψ so(n_ψ).

*Theorem 2* is the exhaustive enumeration in Part A of the certificate, fully exact.
- Characters of the carriers come from the native permutation actions. C is checked equivariant and injective, so the
  hidden 8 has character face − vertex.
- b_R^σ is computed for all 11 nontrivial real su(3) irreps of dimension ≤ 64. The list is complete because dim V(p,q)
  increases in p and q. The method is the Jacobi–Trudi Laurent polynomial s_λ(z, 1, z⁻¹), evaluated by the Chebyshev
  recursion at t = χ_σ(g) − 1 = 2cos θ_g, so no angle is typed in.
- Each Laurent polynomial is checked for Weyl dimension, z ↔ 1/z symmetry and non-negative spin multiplicities.
- Then all multiplicity vectors c_R are enumerated with Σ_R b_R ⊗ c_R ≤ V componentwise. The trivial R takes the rest.

*Theorems 3–5*: Parts B, C and C2 of the certificate. Typing of 𝔤₃: P_g ι₃ = ι₃ R_g is checked for all 60 rotations,
and ι₅ is equivariant by construction. So 𝔤₃ is the image of the A5-module 𝔰 = 3 ⊕ 5 under an injective equivariant
map.

## Scope (the hypotheses this holds under)

- The five carriers with their native A5 actions and the standard (permutation) inner products. End(4) is covered
  only through its character χ₄²; no explicit su(3) on End(4) was built. Its uniqueness is by the Cartan-involution
  argument of Theorem 3, proof only.
- A5-stability means under the 60 proper rotations. I_h is not imposed, and W is I_h-odd (prior result).
- "su(3)" means the real Lie algebra su(3). sl(3,ℝ) cannot occur inside so(V).
- **Not claimed:** that 𝔤_σ is *generated* by a native operator set. 𝔤_σ lies inside the native Lie{O_f} = so(11) on
  the vertex space (P4.3a), but it is singled out there by A5-stability, not by a native generator. The census does
  not select 3 versus 3′: it is symmetric under the outer automorphism, consistent with the P4.2 dead end.
- Theorem 5 identifies 𝔷 = so(1⊕3) ⊕ u(4), and its A5-character, by proof. If X commutes with W, it preserves
  ker W = 1⊕3 and im W = hidden 8, and z_{so(8)}(W) = u(4) ≅ Herm(4⊗ℂ) = Sym²4 ⊕ Λ²4. That identification is
  corroborated by the executed dim 𝔷 = 22. The mirror count of 7 is by the Galois symmetry, not executed separately.
- **Not claimed:** that any of the 7 su(2) is selected. A5 alone leaves exactly these 7, plus the 3/3′ choice.

## Prior-work ledger

Search: grep over `research_archive/`, `docs/`, `claude_team/` for "A5-stable su(3)", "stable su(3)", "Valentiner",
"A5 → SU(3)", "character criterion", and su(3) with A5/icosahedral. There is no prior census of A5-stable su(3).

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `research_archive/2026-11-11_q23_photon_gauge_typing/` | registry typing 16 = 4_g ⊕ 1 ⊕ 3 ⊕ (3′⊕5); "colour has no natural A5 parent" | archived (GPT) | not re-run |
| `research_archive/2026-10-17_original_oct08_source/combined_source_work/gauge/charged_gauge_join.py` | colour su(3) = 3′⊕5 through the 3′ frame (declared) | archived | not re-run |
| `claude_team/results/2026-12-04_s4_gl4_colour_closure/` (P4.1) | gl(4) commutator does not close 3′⊕5; every su(3) → gl(4,ℝ) is zero | established | CI |
| `claude_team/results/2026-12-04_s4_a5_brackets_jacobi/` (P4.2) | abstract A5 brackets on 1⊕3⊕3′⊕5; su(3) via the 3′ frame at two orbits | review pending | CI |
| `claude_team/results/2026-12-04_s4_face_circulation_lie_algebras/` (P4.3a) | Lie{O_f} = so(11); no A5-stable u(1)⊕su(2)⊕su(3) in so(12) | review pending | CI; agrees with W3 here |
| `claude_team/results/2026-12-04_s4_face_hodge_complex_structure/` (P4.3) | Corollary 5: no A5-stable su(3) in so(hidden 8), by brackets; W/√15 the unique A5 complex structure | review pending | CI; Corollary 5 re-derived here by characters (C3) |
| `research_archive/2026-11-14_q101_moving_arf/` | definition of W (sign rule) | archived | W rebuilt here (W1, W2) |
| `research_archive/2026-11-11_q43_character_criterion/` | name collision only: a Gate A middle-flip Walsh criterion | archived | unrelated |

## What stays open

1. **Which of the 7?** Find a native principle or operator that selects one su(2) among the seven. The candidates
   are: the diagonal so(3) on the face 3-summand (f₁), su(2)_L or su(2)_R (involving the constants), the 3 ⊂ u(4) on
   the hidden 8 (f₃), and their diagonal sums. One test is I_h: W is I_h-odd, so which of the seven are compatible with
   an I_h-covariant completion? Another is the native generated algebras.
2. **Native generation of 𝔤₃′.** Does any native operator set (pentagons, pentagrams, U_h-transported hidden operators,
   2I/Hopf) generate 𝔤₃′, or 𝔤₃′ ⊕ ℝW, rather than merely contain it?
3. **Codes 64.** Which of the 388 orbit types, if any, is realised by native H64 operators (U_h, the 24-clock, Q55)?
4. **Weak versus colour.** No selection of 3 versus 3′ is possible from A5 alone (the census is mirror-symmetric).

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
