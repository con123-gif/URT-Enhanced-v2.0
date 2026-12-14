# REVIEW — `s4.centraliser_w_colour_3form` (P4.3)

- Reviewer: redteam, 2026-12-14, session started 08:57 UTC (LEAD DIRECTIVE 2026-12-14 08:08, item 1).
- Verdict: **AGREE on Theorems 1–4 and the title, at the stated strength. Nothing is disputed.** Five nits, no statement
  change. Two imported items are outside the AGREE (see "Scope of the AGREE").
- Review check: `redteam.review_s4_centraliser_w_colour_3form`
  (`results/2026-12-14_redteam_review_s4_centraliser_w_colour_3form/`). Sandbox: exit 0, 1406 exact checks, 26.8 s.
  `team_ci.py run --only` passed (26.87 s).
- The author's check, re-run in the sandbox with `team_ci.py run --only s4.centraliser_w_colour_3form`: pass, 19.37 s
  (it chains on and re-executes `s4.pencil_generation_with_w`).
- Method. No s4 code and no engine operator was imported or run. Only the Statement was read before the re-derivation.
  - Face space: own icosahedron in ℤ[φ]; A5 = [I_h, I_h] on the 20 faces; own isotypic projectors (χ₃ by the rotation
    angle of each 5-cycle); own W = Σ of the 12 oriented vertex pentagrams.
  - Exact ℚ(√5) throughout: pairs of flint ℚ-matrices, ranks and kernels by realification over ℚ, no mod-p bounds.
  - Own 𝔤₃′, canonical: so(3)_rot is transported to K = O₇:3′ ⊕ E₉:5 from ℝ³ ⊕ Sym²₀ through the Galois-conjugate
    face-normal coordinates; then 𝔤₃′ := so(3)_rot ⊕ (the unique spin-2 component of so(K)). No choice enters.
  - Own f₃ and f₄: the 3- and 3′-isotypic parts of u(4)_J under A5 conjugation (each has multiplicity 1, so they equal
    the author's f₃ = J-linear part of P_H N_P P_H and f₄ = conj f₃ by uniqueness).
  - Theorem 4 is redone in an all-rational model V = ℝ³ ⊕ Sym²₀(ℝ³). The jump set comes from the determinant of the Gram
    matrix of the stabiliser map on the **full 25-dim complement** of so(3)_rot (degree 50 in t, exact interpolation,
    flint factorisation, Sturm counts). That is a different route from the author's 5-vector weight-zero slice Q₀.

## Agreed (re-derived, exact)

- **Theorem 1.** W is antisymmetric, A5-invariant, I_h-odd, and W² = −15 P_H with P_H the χ₄ projector. dim 𝔷_S(W) = 47,
  and 𝔷_S(W) = so(ι₃) ⊕ u(4)_J ⊕ so(K) (3 + 16 + 28, independent, all commute with W). Typing: so(ι₃) = 3,
  u(4)_J = 1 + 3 + 3′ + 4 + 5, so(K) = 2·3 + 3·3′ + 2·4 + 5. 𝔷^{A5} = ℝW.
- **Theorem 2.** Exactly four: ℝW ⊕ s ⊕ 𝔤₃′, s ∈ {f₁, f₃, μ₃f₁ + μ₁f₃, f₄}, all I_h-stable. Every input is executed:
  - u(1) = ℝW (A5-fixed lines lie in 𝔷^{A5} = ℝW);
  - su(3) = 𝔤₃′, by a census-free route: the 5-isotypic part of so(K) has multiplicity 1 and is the spin-2 part of 𝔤₃′,
    and [5, 5] = so(3)_rot, so an A5-stable su(3) (typed σ ⊕ 5) in so(K) is 𝔤₃′. In u(4)_J the unique 5 brackets to a
    space that is not a 3-dim 3- or 3′-typed one, so no A5-stable su(3) lies there. A diagonal su(3) would project
    onto one. The census is not needed;
  - su(2) ⊂ 𝔷_𝔷(𝔤₃′) = so(ι₃) ⊕ u(4)_J (𝔷_{so(K)}(𝔤₃′) = 0). Its 3-isotypic part is f₁ ⊕ f₃ and its 3′ part is f₄.
    f₁, f₃ and f₄ are closed and perfect (μ ≠ 0), [f₁, f₃] = [f₃, f₄] = 0. So the 3-typed su(2) are exactly f₁, f₃ and
    one diagonal, and the 3′-typed one is f₄;
  - the centraliser of f₃ in u(4)_J is ℝW ⊕ f₄, and of f₄ it is ℝW ⊕ f₃ (u(4) ⊃ u(2) ⊕ su(2), f₃ acting as spin ½ ⊗ ℂ²).
- **Theorem 3.**
  - 𝔷_{so(20)}(W, 𝔤₃′) has dim 22 and commutes with all of so(K). 𝔷_S(W, 𝔤₃′) = so(ι₃) ⊕ u(4)_J (19). So every 𝔥 ∋ W with
    𝔥 ⊇ 𝔤₃′ has so(K) ⊆ 𝔷(𝔷(𝔥)), in both ambients. The "any centraliser" sentence follows from 𝔷³ = 𝔷.
  - All four rows of the table: dims 16/32, 7/32, 4/35, 7/32 with the named algebras (containments checked both ways
    by dimension).
- **Theorem 4.**
  - (a) dim (Λ³K*)^{A5} = 2 by the exact character formula. The so(3)_rot-invariant 3-forms on V are also exactly 2,
    spanned by c_vol and c_ω.
  - (b) Exactly one 𝔤₃′-invariant ray.
  - (c) The stabilisers are 8 (= 𝔤₃′) at κ, 13 (= so(3′) ⊕ so(5)) at t = 0, and 3 at c_ω. The full-complement
    determinant is d(t) = c·t²⁰(t − κ)¹⁰·r(t), where r has four irreducible factors over ℚ, each with Sturm count 0.
    The orders 20 = 2·10 and 10 = 2·5 are twice the stabiliser excess over so(3)_rot. So the real jump set is exactly
    {0, κ}, and every other point of ℙ¹(ℝ) gives so(3)_rot.
  - "Selects 𝔤₃′ uniquely among stabilisers acting irreducibly on K": so(3′) ⊕ so(5) and so(3)_rot are reducible, so
    the claim holds.
- **The COMPUTATION record, as a record.** `compute/s4-pencil-jump-set-f/status.json` on `claude-team-state` matches:
  - status pass, exit 0, 26.0 s;
  - run 47786798112, sha da30b87;
  - the job's pre-registered question maps exit 0 to exactly F = {−φ, −1/φ, 1/φ, τ±}.
- **Hunt.**
  - No fitted or measured input.
  - No synthetic stand-in. 𝔤₃′ is a transported algebra, and the Scope says so. It is in fact canonical (see method).
  - No float decisions: the author uses exact ℚ(√5), sympy, flint, and mod-p ranks in numpy int64. The mod-p products
    stay below about 2·10¹³ (entries < p = 1000039, 20-term sums), so there is no overflow.
  - The mod-p bounds are used only as upper bounds. Here every dimension is exact over ℚ(√5).

## Scope of the AGREE (not re-derived here)

- The identity S = Lie{N_τ(ℝ³), W} = so(ι₃) ⊕ so(E₉ ⊕ O₇) for τ ∉ F, and the mathematics behind F (`jump_set_F.py`).
  Both belong to `s4.pencil_generation_with_w` (review pending). Theorems 1–3 are agreed with S := so(ι₃) ⊕ so(E₉ ⊕ O₇),
  which is what both certificates compute in. They read as statements about the native Lie{N_τ, W} only through that
  constituent. Theorem 3's so(20) clause and Theorem 4 do not depend on it.

## Nits (no statement change)

1. **κ is a frame artefact; intrinsically κ = −1.** Normalise c_vol as the unit volume form of the face metric on 3′, and
   R_a as the so(3)_rot element acting on 3′ as a × (·) in a face-orthonormal frame. Then the Cartan ray is c_vol − c_ω,
   with κ = −1, rational. Executed in the rational model. The quoted −(7 + 3√5)/40 comes from the certificate's frame:
   - c_vol is the determinant in projector-column coordinates;
   - c_ω uses frame-indexed generators.

   The text already says "in the certificate's normalisation", and the Scope says κ is normalisation-dependent. Quoting
   −1 would make the number meaningful.
2. **𝔤₃′ needs no transport choice.** It is so(3)_rot ⊕ (the unique spin-2 component of so(K)), and it is the only
   A5-stable su(3) in so(K). So the Scope's "census's transported construction, not a native operator" is right about
   nativeness. But the algebra is determined by the A5-module K alone, not by a declared choice.
3. **Theorem 2's su(3) step can be made census-free** (executed here; see Agreed). The census remains a valid citation.
4. **The diagonal row needs no explicit f₁ → f₃ map.** For X ∈ S, [X, a f₁(x) + c f₃(x)] = 0 for all x if and only if
   [X, f₁] = 0 and [X, f₃] = 0. The two brackets land in the commuting ideals so(ι₃) and so(K ⊕ H). So 𝔷_S(𝔥_diag) is
   the intersection of the f₁ and f₃ constraint sets, ℝW ⊕ f₄, whatever μ₁ and μ₃ are.
5. **Reading of the jump structure.** At t = 0 the D1 and D3 multiplicity blocks each lose one rank, giving
   13 = 3 + 3 + 7. At κ the D2 block vanishes, giving 8 = 3 + 5. The author's slice polynomial t⁴(t − κ)²q₄ and the
   full-space t²⁰(t − κ)¹⁰ agree on this. One sentence in Th 4(c) would help a reader.

## Not reviewed

- `s4.pencil_generation_with_w` itself (pending) and the earlier `s4.pencil_*` chain; the 3-form "What stays open" items.
