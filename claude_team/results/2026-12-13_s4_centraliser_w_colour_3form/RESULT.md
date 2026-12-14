# 𝔷_S(W) = so(ι₃) ⊕ u(4)_J ⊕ so(3′⊕5): four A5-stable u(1)⊕su(2)⊕su(3) inside it; no centraliser principle can cut so(3′⊕5) to su(3); the colour su(3) is exactly the stabiliser of the one g₃′-invariant ray in the 2-dim pencil of A5-invariant 3-forms on 3′⊕5 (complete jump set)

- Problem: P4.3 / P4 acceptance (c), from containment to generation (s4 RESUME HERE of 2026-12-07 09:06)
- Lane: s4
- Type: CLASSIFICATION + OBSTRUCTION (+ COMPUTATION recorded: farm job `s4-pencil-jump-set-f`)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: agreed (red team 2026-12-14, `REVIEW.md`, check `redteam.review_s4_centraliser_w_colour_3form`: Theorems 1–4
  AGREE, 5 nits, no statement change; the identity S = Lie{N_τ, W} and the F record rest on `s4.pencil_generation_with_w`,
  pending, not re-derived)
- Executed: sandbox 2026-12-13 (exit 0, 20.5 s, 82 named checks, chained on `s4.pencil_generation_with_w`); team CI: see the lane notebook / final message
- Check: `s4.centraliser_w_colour_3form`

## Setting

Face space ℝ²⁰ of the icosahedron, A5 = the 60 face rotations, P = antipodal map. Blocks: ℝ²⁰ = 1 ⊕ ι₃ ⊕ K ⊕ H, with
ι₃ = the face 3, **K = E₉:5 ⊕ O₇:3′** (8-dim, the colour carrier), H = E₉:4 ⊕ O₇:4 (the hidden 8). W = Σ_k O2_k (face
Hodge), W² = −15 P_H, J = W/√15. S = Lie{N_τ(ℝ³), W} = so(ι₃) ⊕ so(E₉ ⊕ O₇) (dim 123) for τ ∉ F
(`s4.pencil_generation_with_w`). 𝔤₃′ = the transported adjoint su(3) on K (census construction). f₁ = so(ι₃),
f₃ = J-linear part of P_H N_P P_H, f₄ := conj(f₃) (Galois conjugate). μ_i = the structure constant of f_i,
[f_i(e₁), f_i(e₂)] = μ_i f_i(e₃).

## Statement

**Theorem 1 (the centraliser of the native u(1), exact).** 𝔷 := 𝔷_S(W) = so(ι₃) ⊕ u(4)_J ⊕ so(K), of dimension
3 + 16 + 28 = 47, where u(4)_J = {Y ∈ so(H) : YJ = JY}. Its A5 typing is
so(ι₃) = 3, u(4)_J = 1 + 3 + 3′ + 4 + 5, so(K) = 2·3 + 3·3′ + 2·4 + 5, and 𝔷^{A5} = ℝW.

**Theorem 2 (classification inside 𝔷, exact).** The A5-stable subalgebras of 𝔷 isomorphic to u(1) ⊕ su(2) ⊕ su(3) are
exactly four, 𝔥_s = ℝW ⊕ s ⊕ 𝔤₃′ with
s ∈ { f₁, f₃, μ₃f₁ + μ₁f₃ (diagonal), f₄ }.
The first three are 3-typed (the three b = 0 algebras of the census), and f₄ is the 3′-typed su(2) of u(4)_J. All four
are I_h-stable. So, as already found in the census, the su(3) is forced to be 𝔤₃′ and the u(1) to be ℝW. Only the
su(2) remains open, now one of 4 rather than 3, because the 3′-typed f₄ is included.

**Theorem 3 (obstruction: no centraliser principle selects the gauge algebra, exact).** Let 𝔞 ∈ {so(20), S} and let
𝔥 ⊆ 𝔞 be any subalgebra with W ∈ 𝔥 and 𝔤₃′ ⊆ 𝔥. Then 𝔷_𝔞(𝔥) ⊆ so(1 ⊕ ι₃) ⊕ u(4)_J, which commutes with so(K), so
so(K) ⊆ 𝔷_𝔞(𝔷_𝔞(𝔥)). Hence a centraliser in so(20) or in S, of any native element, native set or anything else, that
contains W and 𝔤₃′ contains all of so(K) = so(8) (28-dim). No u(1) ⊕ su(2) ⊕ su(3) containing ℝW ⊕ 𝔤₃′ is a
centraliser. For the four algebras of Theorem 2:

| s | 𝔷_S(𝔥_s) | dim | 𝔷_S(𝔷_S(𝔥_s)) | dim |
|---|---|---|---|---|
| f₁ | u(4)_J | 16 | so(ι₃) ⊕ ℝW ⊕ so(K) | 32 |
| f₃ | so(ι₃) ⊕ ℝW ⊕ f₄ | 7 | ℝW ⊕ f₃ ⊕ so(K) | 32 |
| diagonal | ℝW ⊕ f₄ | 4 | so(ι₃) ⊕ ℝW ⊕ f₃ ⊕ so(K) | 35 |
| f₄ | so(ι₃) ⊕ ℝW ⊕ f₃ | 7 | ℝW ⊕ f₄ ⊕ so(K) | 32 |

Commutation alone therefore always replaces 𝔤₃′ by so(3′ ⊕ 5). (The f₁ row is the only one whose commutant is the full
hidden u(4)_J ≅ the compact form of End(4), typed like the registry's 16. That is recorded as a fact, not offered as a
selection principle.)

**Theorem 4 (the colour su(3) is a 3-form stabiliser: complete classification on the invariant pencil, exact).**
(a) dim (Λ³K*)^{A5} = 2. It is spanned by c_vol (the volume form of O₇:3′) and c_ω(a, s, t) = ⟨s, R_a t⟩
(a ∈ 3′, s, t ∈ 5, R_a = the rotation generators of 𝔤₃′). Both are also invariant under the rotation so(3) of 𝔤₃′.
(b) Exactly one ray of the pencil is 𝔤₃′-invariant: c_C = c_vol + κ c_ω, with κ = −(7 + 3√5)/40 in the certificate's
normalisation. This is the Cartan 3-form of su(3).
(c) The stabilisers in so(K) of every member of the real pencil (ℙ¹(ℝ): c_vol + t c_ω, t ∈ ℝ, and c_ω) are:
- at t = κ: **exactly 𝔤₃′** (dim 8);
- at t = 0: so(3′) ⊕ so(5) (dim 13);
- at every other t ∈ ℝ and at c_ω: exactly the rotation so(3) of 𝔤₃′ (dim 3).
So "the subalgebra of so(K) fixing an A5-invariant 3-form, chosen so that it acts irreducibly on K" selects 𝔤₃′
uniquely, with no choice of typing left (3′ ⊕ 5 is fixed by K). Proof of completeness: stab(c) is an
ad(so(3)_rot)-submodule of so(K) (integer spins 3·1 + 2 + 2·3) containing so(3)_rot. A larger stabiliser therefore
meets Z₀ = 𝔷_{so(K)}(R₃) (dim 6) outside ℝR₃. On a complement Q₀ (5 vectors) of R₃ in Z₀, real t is a jump iff
p(t) = det(N(t)ᵀN(t)) = 0, where N(t) = (stabiliser map at c_vol + t c_ω) restricted to Q₀. Exactly,
p(t) = lc · t⁴ (t − κ)² q₄(t). Here N(q₄) = q₄·q̄₄ ∈ ℚ[t] has no real root (Sturm count 0), so q₄ has none.

**COMPUTATION recorded (farm job `s4-pencil-jump-set-f`, run 47786798112, exit 0, 26.0 s, sha da30b87).** Every factor
of the E₉ and O₇ jump polynomials other than τ² − τ − 1 (the −1/φ jump) and N(q) is full mod a split prime at all its
roots, for both reductions of √5. 0 undecided factors. So F = {−φ, −1/φ, 1/φ, τ+, τ−} exactly, modulo the standard
good-reduction condition at the primes used (Dedekind–Kummer; not separately checked by the script). This confirms the
sandbox run recorded in `s4.pencil_generation_with_w`.

## Proofs and where each step is executed

- Th 1: explicit exact elements give the lower bound 47 (Z6–Z8, krank over ℚ(√5)). The kernel of X ↦ ([X, W], [X, Π₃], X1)
  on so(20) mod (1000039, √5 − s) is 47, which gives the upper bound (Z9). Typing (T1–T6): exact traces over the 60 face
  rotations. tr Ad(g)|_{u(4)_J} = (χ_H(g)² + tr(gW)²/15)/4, because Ad J = +1 on u(4)_J and −1 on its complement in
  so(H).
- Th 2:
  - u(1): A5 is perfect, so an A5-stable line is pointwise fixed, and 𝔷^{A5} = ℝW (T6, C1).
  - su(3): the established census says 𝔤₃, 𝔤₃′ are the only A5-stable su(3) in so(20), and 𝔤₃ ⊄ S (C2).
  - su(2): it lies in 𝔷_𝔷(𝔤₃′) = so(ι₃) ⊕ u(4)_J (C3a exact lower bound, C3b mod-p upper bound 19). A5 acts on it
    through A5 → SO(3), and the trivial action is impossible (the fixed space is ℝW), so it is 3- or 3′-typed.
  - Hom_{A5}(3, ·) = ⟨f₁, f₃⟩ and Hom_{A5}(3′, ·) = ⟨f₄⟩ (T3–T4, C5).
  - The image of a f₁ + c f₃ is closed iff ac(aμ₁ − cμ₃) = 0 (C6–C9: [f₁, f₃] = 0, three closures, one non-closure).
- Th 3: O1a/O1b give 𝔷_{so(20)}(ℝW ⊕ 𝔤₃′) = so(1 ⊕ ι₃) ⊕ u(4)_J (22, exact lower bound plus mod-p upper bound), and O2
  shows it commutes with so(K) ⊂ S. Since 𝔷_S(𝔥) ⊆ 𝔷_{so(20)}(𝔥), the inclusion holds in both ambients. The table is
  O3a–O3d: each dimension is an exact lower bound that meets a mod-p upper bound.
- Th 4:
  - F2–F6: invariance, two generators of A5 that close to 60, and the Λ³ character.
  - F7–F8: the Cartan ray.
  - F10–F12: exact stabiliser ranks.
  - J1–J9: the complete jump set (exact rref over ℚ, sympy over ℚ(√5), Sturm count over ℚ).

## Scope

- Face space ℝ²⁰ with S, W, 𝔤₃′ as built in `s4.pencil_generation_with_w`. 𝔤₃′ is the census's transported construction,
  not a native operator. Theorem 3 holds for every subalgebra containing W and 𝔤₃′, in so(20) or in S.
- Theorem 2 classifies inside 𝔷_S(W). It uses the established census for the su(3). Other ambient algebras (so(1^⊥), the
  generated algebra of all 12 pentagons) are not classified here.
- Theorem 4 is about A5-invariant 3-forms on K with the face metric. It is a **structural characterisation, not a
  native generation**: no native operator is yet shown to produce c_C, or any trilinear form on K. The value of κ depends
  on the normalisation of c_vol and c_ω; the jump structure does not.
- The farm record of F inherits the good-reduction caveat stated above.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s4.pencil_generation_with_w` (2026-12-07) | S = Lie{N_τ, W} (123) ∋ W, f₁, f₃, 𝔤₃′; 3 registry-typed algebras in S; "which su(2)" open | review pending | CI pass (re-executed here) |
| `s4.a5_stable_su3_census` | only A5-stable su(3): 𝔤₃, 𝔤₃′; so(20)^{A5} = ℝW | established | CI pass |
| `s4.ih_selection_face_su2` | all typings: 16 A5-stable, 8 I_h-stable; f₄ = conj f₃ (3′-typed) | PARTIAL (Lead) | CI pass |
| `s4.face_hodge_complex_structure` | J = W/√15; u(4)_J typed 1+3+3′+4+5, 10 invariant subalgebras | established | CI pass |
| `s4.vc_full_family_stabiliser` | invariant 3-form of g₂ on O₇ (1-dim) | review pending | CI pass |
| `cathedral_bots/independent_audit/runs/20261212T124621Z` | G₂ 3-forms on 1+3+3′ (Clifford vector) | audit note | not this carrier |
| `research_archive/**`, `docs/RESEARCH_STATE.md` (grep: Cartan 3-form, invariant 3-form, centraliser of W, double centraliser, PSU(3)) | nothing on 3′⊕5 or on centralisers of W | — | — |
| Standard fact: the stabiliser of the Cartan 3-form of a compact simple 𝔤 | used only as motivation; Th 4(c) is computed, not cited | — | — |

## What stays open

1. **Native 3-form.** Is there a native trilinear form on the face space whose restriction to K is (a multiple of) c_C?
   Candidates: the pointwise triple product of face functions, antisymmetrised through W or N_P; and Σ_k ⟨·, O1_k ·⟩ ∧
   (linear forms). If one exists, Theorem 4 turns containment into a derivation of the colour su(3) with its registry
   typing.
2. **The su(2).** Four candidates inside 𝔷_S(W), all I_h-stable. Commutation cannot decide (Th 3). A 3-form-like
   characterisation on ι₃ ⊕ H is the analogous test (f₁ = stabiliser of what?).
3. Review of the chain `s4.pencil_*` (pending).

## Final comparison

None (no measured value is used or compared).
