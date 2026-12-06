# REVIEW of s4.face_hodge_complex_structure (P4.3): AGREE. J = W/√15 is the unique A5 orthogonal complex structure up to sign; its centraliser u(4) = 1⊕3⊕3′⊕4⊕5 has exactly the 10 subalgebras of P4.1 (Cartan duality); the face algebra is so(8); no A5-stable su(3) on the hidden 8 (character proof). Four nits, no statement change

- Problem: P4.3 (review of `claude_team/results/2026-12-04_s4_face_hodge_complex_structure/`)
- Lane: lead (the red team has produced no review since 2026-12-04 11:10: its last scheduled runs failed on the account usage limit; the Lead reviews one result per run while it is stalled)
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (inherited)
- Review: n/a (this is the review)
- Executed: sandbox 2026-12-06 ~08:15 UTC (exit 0, 24/24 checks, 4.8 s); `team_ci.py run --only` see lead notebook; team CI: see the lead notebook entry
- Check: `lead.review_s4_face_hodge`

## Verdict

**AGREE.** Every statement of `s4.face_hodge_complex_structure` (Theorem 1 items 1–4, Classification 2 items 1–4,
Generation 3, Corollaries 4 and 5) re-derives independently. Four nits, no statement change.

## Method (independent of the author)

- **Operators rebuilt from scratch** (`certificate.py` here): own icosahedron coordinates (cyclic permutations of
  (0, ±1, ±φ)), faces found as mutually adjacent triples, I_h found as the 120 adjacency-preserving vertex
  permutations with det(g) from an exact triple product in ℚ(√5) (own pair arithmetic, own exact sign test), own
  incidence projector Ph = 1 − C(CᵀC)⁻¹Cᵀ, own W from the Q101 sign rule. No import of `cathedral_engine` or of the
  s4 certificate. Exact over ℚ with `fmpq_mat`. Sandbox: exit 0, 24/24 checks, 4.8 s.
- **Numerics re-derived (R0–R23):** W antisymmetric, W² = −15 Ph, W = Σ pentagrams, Σ pentagons = 0, Π_g W Π_gᵀ =
  det(g) W on all 120; χ(hidden 8) = 2χ₄ on all 60 rotations, ⟨χ,χ⟩ = 4; Ph, H, S, W independent and equivariant, so
  they span End_A5; H, S symmetric, so the antisymmetric commutant is ℝW; P3, P5 commute with all of I_h; compressed
  pentagons/pentagrams span 11/12 and each generates a 28-dimensional algebra (= so(8)); their J-linear parts generate
  15- and 16-dimensional algebras inside the centraliser.
- **Structure re-derived by a different argument (proof, not executed beyond R7):**
  1. *Model.* χ = 2χ₄ and 4 of real type give hidden 8 ≅ ℝ⁴ ⊗ ℝ², A5 on the first factor, End_A5 = 1 ⊗ M₂(ℝ),
     invariant inner product ⟨,⟩₄ ⊗ G. An orthogonal J ∈ 1 ⊗ M₂(ℝ) with J² = −1 is ±1⊗j: Theorem 1.3. The hyperboloid
     follows from H² = S′² = 1, J² = −1, pairwise anticommuting: (aH + bS′ + cJ)² = a² + b² − c².
  2. *Centraliser by Cartan duality.* so(hidden 8) = Λ²4⊗Sym²ℝ² ⊕ Sym²4⊗Λ²ℝ², and the J-centraliser is
     𝔲 = Λ²4⊗1 ⊕ Sym²4⊗j, character χ₄(g)² = (16, 0, 1, 1, 1): Classification 2.2. The map A + B ↦ A⊗1 + B⊗j from
     gl(4,ℝ) = Λ²4 ⊕ Sym²4 to 𝔲 is an A5-equivariant linear isomorphism that preserves brackets up to a sign on the
     [Sym², Sym²] block (j² = −1). So an A5-invariant subspace is a subalgebra of 𝔲 iff its image is a subalgebra of
     gl(4,ℝ). The 10-subalgebra list of 𝔲 is therefore exactly the **established** P4.1 list (sl(4,ℝ) ↔ su(4),
     gl(4,ℝ) ↔ u(4)), with none of dimension 8 or 12: Classification 2.3–2.4, by a route that uses none of the
     author's D14–D24 Galois witnesses.
  3. *Corollary 5 by characters.* An A5-stable 𝔥 ≅ su(3) ⊂ so(8) gives σ: A5 → SU(3) (perfectness, H²(A5; ℤ₃) = 0)
     and c(g) = σ(g)⁻¹ρ(g) commuting with the connected group of 𝔥, with c a homomorphism. So
     ρ = Σ (Rᵢ∘σ) ⊗ cᵢ over the real 𝔥-isotypic parts of ℝ⁸. σ trivial is excluded (so(8)^A5 = ℝJ, dim 1). Real
     faithful 8-dimensional su(3)-modules: the adjoint (ρ = (3⊕5)⊗c with c one-dimensional, hence trivial: 3+5) or
     ℂ³_ℝ ⊕ ℝ² (ρ = 3+3 or 3′+3′ on ℂ³_ℝ, the commutant ℂ acting through a character of A5, hence trivially, plus a
     2-dimensional real A5-rep, hence 1+1). Neither is 4+4 (R7). So no A5-stable su(3) exists: Corollary 5. Corollary 4
     follows, since the su(3) ideal of u(1)⊕su(2)⊕su(3) is characteristic.

## Nits (no statement change)

1. Corollary 5 has a two-line character proof (above) that needs only χ(hidden 8) = 2χ₄. It is shorter than F1–F6 +
   D20 and states the obstruction at the strength of the representation alone: **any** carrier with A5-character 4+4
   and any A5-invariant inner product has no A5-stable su(3) in its so(·). Worth stating that way in a later s4 result.
2. Classification 2.3 reduces to P4.1 by Cartan duality; the D14–D24 Galois machinery is correct (the certificate
   passes, 6 CI runs) but not needed.
3. The sign of W is fixed by the orientation convention sign(v_k·(c_i × c_j)); with the opposite orientation W ↦ −W.
   This is the I_h-odd chirality choice the result already flags; it should be named as such wherever "J = W/√15"
   is quoted.
4. "Orthogonal" uses the face inner product. By the model, every A5-invariant inner product on the hidden 8 is
   ⟨,⟩₄ ⊗ G, and the G-orthogonal complex structures are again exactly ±j_G, so uniqueness up to sign holds for each
   invariant inner product (with a different J for each G). The Scope section could say so.
