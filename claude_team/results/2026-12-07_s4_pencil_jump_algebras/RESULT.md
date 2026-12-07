# What the native pencil N_P + τN_Q generates at its three jumps: (GI) selects f₁ on generic members, nothing at τ = −φ, and two su(2) ideals at τ = ±1/φ (neither of them f₁ at −1/φ)

- Problem: P4.3 / P4 (c), left open by `s4.pencil_stabiliser` ("What stays open", items 1 and 2)
- Lane: s4
- Type: CLASSIFICATION (the generated Lie algebra, its block typing and its su(2) ideals at each jump), with an
  OBSTRUCTION for principle (GI) at the jumps
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-07 (exit 0, 4.5 s, 452 named checks, 126 distinct) and `team_ci.py run --only`
  (pass, 4.67 s). Team CI run 47746662102 on commit 6850262: PASS (this check 6.79 s).
- Check: `s4.pencil_jump_algebras`

## Setting

Notation of `results/2026-12-06_s4_pencil_stabiliser/`, rebuilt exactly here (Part A).
- N_P(x) = Σ_k (x·v_k) O1_k (pentagons) and N_Q(x) = Σ_k (x·v_k) O2_k (pentagrams) on the face space ℝ²⁰.
  N_τ = N_P + τN_Q, with τ = ∞ meaning N_Q.
- ℝ²⁰ = 1 ⊕ E₉ ⊕ ι₃ ⊕ O₇, and N_τ is block diagonal there (A7).
- Refined by the A5-isotypic projectors (C0, C1): E₉ = E₉:4 ⊕ E₉:5 and O₇ = O₇:3′ ⊕ O₇:4.
- The **pieces** of N_τ are its compressions to E₉:4, E₉:5, ι₃ and O₇:4. The compression to O₇:3′ is always 0
  (C3: Λ²3′ = 3′ has no 3).
- The **mixings** are the off-diagonal parts E₉:4 × E₉:5 and O₇:3′ × O₇:4.
- f₁ = so(ι₃), the rotations of the face 3-summand.
- (GI) is the principle "the su(2) ideal of Lie{native 3-typed family}". On N_P and N_Q it selects f₁
  (`s4.vc_full_family_stabiliser`, Cor 5).

## Statement

**Lemma 1 (exact, every pencil member).**
- Each nonzero piece is an so(3). For some exact μ ≠ 0, [F(eᵢ), F(eⱼ)] = μ F(eᵢ × eⱼ) (C4).
- The pieces of N_P and N_Q are proportional (F3). So μ_piece(τ) = μ_P + τμ_Q is linear in τ.
- Normalised Casimirs at the jumps (C8) fix the spins:

  | Piece | Spin | Form |
  |---|---|---|
  | E₉:4 | 1/2 | the quaternionic real 4 |
  | E₉:5 | 2 | |
  | ι₃ | 1 | |
  | O₇:4 | 1/2 | |

- For every τ ∈ ℂ ∪ {∞} (F1, F2, A8):

  | Part of N_τ | Factor in τ | Vanishes exactly at |
  |---|---|---|
  | E₉ mixing | (τ + 1/φ) × (E₉ mixing of N_Q) | τ = −1/φ |
  | O₇ mixing | (τ − 1/φ) × (O₇ mixing of N_Q) | τ = 1/φ |
  | ι₃ block | (τ + φ) × (ι₃ block of N_Q) | τ = −φ |

- **Coincidence (F4, C9).** μ_{E₉:5}(τ) = μ_{ι₃}(τ) has exactly one solution in ℂ, τ = −1/φ. It is the same point
  where the E₉ mixing vanishes. There both structure constants equal 1 − √5.

**Lemma 2 (exact).**
- The six O₇ blocks of N_P and N_Q generate one algebra g_O of dimension exactly 14 (D1, exact closure).
- g_O is perfect (D2). An explicit element has a 2-dim centraliser in it (D3), so rank g_O ≤ 2.
- A compact semisimple algebra of dimension 14 and rank ≤ 2 is g₂, so g_O = g₂.
- Every pencil member's O₇ block lies in this one g₂. Hence, for every τ,
  Lie{N_τ} ⊂ so(E₉) ⊕ f₁ ⊕ g_O, which has dimension 36 + 3 + 14 = 53.

**Theorem 3 (exact: the algebras at the jumps).** Mod-p lower bounds meet exact upper bounds (E2, E5, E8):

| τ | Lie{N_τ} | dim | 3-dim ideals ((GI) candidates) |
|---|---|---|---|
| −φ | so(E₉) ⊕ g₂ | 50 | **none** |
| −1/φ | su(2)_A ⊕ 𝔡 ⊕ g₂ | 20 | **two**: su(2)_A and 𝔡; f₁ ∉ Lie{N_τ} (E6) |
| 1/φ | so(E₉) ⊕ f₁ ⊕ su(2)_O | 42 | **two**: f₁ and su(2)_O |
| 0, ∞, φ, ±1, 2, √5 − 3, (7 − √5)/11, −(5 + √5)/2, −3/(2φ) | so(E₉) ⊕ f₁ ⊕ g₂ | 53 | **one**: f₁ |

The algebras in the table:
- su(2)_A = span of the E₉:4 piece. It is spin 1/2 on the A5-4 inside E₉, μ = −5 − √5.
- 𝔡 = span{B(x) + C(x)}, with B the E₉:5 piece and C the ι₃ piece. It is **one** so(3) acting as spin 1 on ι₃ and
  spin 2 on E₉:5, with a single structure constant (E4).
- su(2)_O = the O₇:4 piece. It is spin 1/2, and it kills K₃ = O₇:3′ (E7).
- At 1/φ, μ_{ι₃} = √5 − 5 ≠ μ_{O₇:4} = 5 + √5 (C10), so f₁ and su(2)_O stay separate ideals.
- At −1/φ, the E₉ block alone generates su(2)_A ⊕ so(3)_{spin 2}, dimension 6.

The control rows are the extra special points:
- √5 − 3 is where the O₇:4 piece vanishes.
- (7 − √5)/11 is where the E₉:4 piece vanishes.
- −(5 + √5)/2 is where the E₉:5 piece vanishes.
- −3/(2φ) is where μ_{ι₃} = μ_{O₇:4}.

None of them lowers the algebra (E1).

The ideal lists use one structural fact. A semisimple Lie algebra is uniquely the direct sum of its simple ideals,
and its ideals are the sums of those. so(9) and g₂ are simple and of dimension > 3.

**Corollary 4 ((GI) along the pencil).**
- (GI) selects f₁ on every computed generic member.
- At the three stabiliser jumps (GI) does not select f₁:
  - at τ = −φ there is no su(2) ideal;
  - at τ = 1/φ there are two, f₁ and su(2)_O;
  - at τ = −1/φ there are two, su(2)_A and 𝔡, and f₁ is not even contained in the algebra.
- So (GI) is not a principle that singles out f₁ independently of the pencil member. Its answer depends on τ, and
  the dependence sits exactly at the jump set of `s4.pencil_stabiliser`.

**Theorem 5 (cofinite generic statement; proof with executed inputs).**
- The set F = {τ ∈ ℂ ∪ {∞} : dim Lie{N_τ} < 53} is finite.
- For τ ∉ F, Lie{N_τ} = so(E₉) ⊕ f₁ ⊕ g₂, and its only su(2) ideal is f₁.
- *Proof.* Executed inputs: at τ = 0 some 53 bracket words are independent mod p (E1), so some 53 × 53 minor of their
  values is a polynomial m(τ) over ℚ(√5) with m(0) ≠ 0. Hence dim ≥ 53 off the finitely many roots of m. Lemma 2
  gives dim ≤ 53 for every τ.
- F contains {−φ, −1/φ, 1/φ} and none of the nine control points. **F is not determined beyond that here.**

**Answers to the open guesses of `s4.pencil_stabiliser`.**
- *"At τ = −1/φ, E₉ ≅ 3 ⊗ 3′ with the block acting as so(3) ⊗ 1."* **Refuted.**
  - E₉ stays split as 4 ⊕ 5, with the E₉ mixing exactly zero (C5).
  - The block generates su(2)_A ⊕ so(3)_{spin 2}, dimension 6, not 3.
  - The 3-dim centraliser found there is therefore the commutant of su(2)_A in so(E₉:4) = Λ²4 = 3 ⊕ 3′. That is
    the other su(2) ideal (right multiplication on the quaternionic 4), A5-typed 3′.
  - The spin-2 so(3) has zero antisymmetric commutant on the 5, and there are no mixed terms.
  - So this identification is a proof from C5, C8 and E5. It is not separately executed. Its dimension 3 matches
    the executed C4 of `s4.pencil_stabiliser`.
- *"At τ = 1/φ, the O₇ block kills the 3′ and acts on the 4 as one su(2) factor."* **Confirmed** (E7; C8: spin 1/2).

## Proof

- Block pieces: exact A5-isotypic projectors P_χ = (dim χ/60) Σ_g χ(g)ρ(g) on faces. C0 and C1 check that they are
  idempotent and symmetric, check their ranks, and check that they sum to the blocks.
- so(3) pieces (C4): Hom_A5(3, Λ²4) = Hom_A5(3, Λ²5) = 1. The image of a 3-typed piece therefore lies in one su(2)
  ideal (Λ²4) or in the spin-2 so(3) ⊂ so(5) (Λ²5 = 3 + 3′ + 4). Closure is checked exactly for every computed τ.
- Spins: Σᵢ (F(eᵢ)/μ)² = −j(j + 1)·Π_piece, checked exactly (C8). A5-irreducibility of the piece excludes trivial
  so(3)-summands. So the piece is one spin-j constituent: dimension 4 at j = 1/2 (quaternionic), 5 at j = 2, 3 at
  j = 1.
- Upper bounds:
  - N_τ(x) lies in the stated direct sum of commuting subalgebras on disjoint supports. At −1/φ this is
    N_τ = A + (B + C) + N_O exactly (E3), and the 20-dim upper bound is an exact rank (E5).
  - g_O is the exact closure (D1).
  - The lower bounds are F_p closures mod (1000039, √5 − s). A set of words independent mod a prime ideal is
    independent over ℚ(√5).
- E6: the exact rank of span(A, 𝔡, g_O) ∪ {C(e₁)} is 21 > 20, so f₁ ⊄ Lie{N_{−1/φ}}.

## Scope (the hypotheses this holds under)

- What is covered:
  - the face space ℝ²⁰ and the real/complex pencil N_P + τN_Q with the native weights x·v_k;
  - its generated Lie algebra, at τ ∈ {−φ, −1/φ, 1/φ} and at the nine control points (exact);
  - the cofinite statement (Theorem 5).
- F is not computed. Some τ outside the controls might lower Lie{N_τ}, through F_E (E₉ block below so(9)) or F_O
  (O₇ block below g₂). That is not excluded here.
- g_O = g₂ rests on the compact rank-2 classification (standard) and the executed dimension, perfectness and
  centraliser rank.
- The A5 typing of g₂ (3 + 3 + 3′ + 5) is character arithmetic, not executed here: A5 normalises g_O and is
  perfect, so A5 ⊂ G₂, and so(7) = g₂ ⊕ 7.
- Not claimed:
  - that 𝔡 "is" angular momentum on ℓ = 1, 2 harmonics. ι₃ and E₉:5 are the A5 types 3 and 5 of the ℓ = 1 and
    ℓ = 2 face harmonics, and 𝔡 acts on them as one so(3) does; that is a reading, not a derivation;
  - any physical meaning of τ.

## Prior-work ledger

Search: `claude_team/`, `research_archive/`, `docs/` for "Lie{N_τ}", "−1/φ", "spin 2", "angular momentum" and "g₂".
- Outside s4, the hits are unrelated: s1/s2/s3 certificates using φ-identities, and the RH-spiral archive.
- No prior computation of the algebra generated at the pencil jumps exists.

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-06_s4_pencil_stabiliser/` | jump set {−φ, −1/φ, 1/φ}; 𝔰𝔱 = 𝔠 with dims 6, 3, 9; Lie{N_τ} left open | review pending | setup rebuilt (A); its guesses answered here |
| `claude_team/results/2026-12-06_s4_vc_full_family_stabiliser/` | Lie{N_P} = Lie{N_Q} = so(9) ⊕ f₁ ⊕ g₂ (53); (GI) selects f₁ | review pending | re-derived at τ = 0, ∞ (E1); g₂ now one algebra for the whole pencil (D1) |
| `claude_team/lanes/s4/NOTEBOOK.md` RESUME HERE | (GI) and (VC)∘proj_𝔷 as two named, underived principles | open | (GI) tested here |

## What stays open

1. **F exactly.** Off the jump set, Lie_O(τ) and Lie_E(τ) have zero centraliser in so(O₇) and so(E₉). A nonzero
   one would commute with every N_τ(x) (disjoint blocks), contradicting pencil Theorem E. So a drop needs an
   A5-stable, zero-centraliser proper subalgebra:
   - for O₇, inside g₂ (candidates, not classified here: so(4), a principal so(3));
   - for E₉, inside so(9).
   Each is a polynomial condition in τ. Compute it by the jump-polynomial method of pencil Theorem E (two
   integer compressions of the word matrix, gcd, then an exact check at each root).
2. **The coincidence at −1/φ.** One τ makes the E₉ mixing vanish and equalises the spin-1 and spin-2 normalisations.
   Is there a structural reason?
   - Candidate: N_{−1/φ} restricted to ι₃ ⊕ E₉:5 is the compression of a single so(3)-equivariant operator.
   - Test: whether 𝔡 extends to ℓ = 3 (O₇) for any other native family; here O₇ generates g₂, not a spin-3 so(3).
3. (VC)∘proj_𝔷 versus (GI): (GI) is now shown τ-dependent. The remaining question is whether either has a reason
   behind it that fixes τ.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
