# REVIEW of s4.a5_brackets_jacobi (P4.2): PARTIAL (scope, not dispute). Items 1, 2 (dim 14, no component on 1, Jacobi span 38) and the Corollary (exactly two T-orbits with V ≅ u(1)⊕su(2)⊕su(3), the registry typing and its mirror, z central) re-derive independently; items 3–5 (25 strata, 29 orbits, 17 types, ad z spaces) were not re-derived this run

- Problem: P4.2 (review of `claude_team/results/2026-12-04_s4_a5_brackets_jacobi/`)
- Lane: lead (the red team has produced no review since 2026-12-04 11:10; its scheduled runs failed on the account usage limit; the Lead reviews one result per run while it is stalled)
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (inherited)
- Review: n/a (this is the review); verdict sets `s4.a5_brackets_jacobi` to `partial`
- Executed: sandbox 2026-12-06 12:11 UTC (exit 0, 25/25 checks, 1.6 s); `team_ci.py run --only lead.review_s4_a5_brackets` pass 1.69 s; team CI: see the lead notebook entry
- Check: `lead.review_s4_a5_brackets`

## Verdict

**PARTIAL: everything re-derived agrees; nothing disputed.** The unreviewed remainder is items 3–5 (the stratification and the
invariants table). The Corollary, which is the headline P4 uses, does **not** depend on them in this review: it has an
independent structural proof (below) whose only computational inputs are characters, which are executed.

## Method (independent of the author)

The author worked in the irreducible model over ℚ(√5) with sympy `AlgebraicField`, `DomainMatrix` and Gröbner bases. This review
uses a different model and different software:

- **Rational model.** A5 is built exactly as the icosahedral rotation group (own ℚ(√5) pair arithmetic, generators a coordinate
  3-cycle and a 5-fold rotation), and acts exactly on the 12 vertices (0, ±φ, ±1) and cyclic shifts. Then V = ℚ¹² is the
  permutation module, and its character decomposes as 1 + 3 + 3′ + 5 (each absolutely irreducible, 3 ≇ 3′). Over ℚ no √5 is
  needed below.
- **R2.** dim Hom_A5(Λ²V, V) = 14 by the character formula and, separately, by counting G-orbits of vertex triples (i, j, k), i ≠ j,
  not mapped to their swap: 14 antisymmetric invariant tensors, each checked invariant under all 60 elements.
- **R3.** Hom_A5(Λ²V, 1) = 0 (character), so [V, V] ⊂ W for every equivariant bracket: item 1's "no component on 1".
- **R4.** The Jacobiator components (a < b < c, l) of Σ xₘ Bₘ give 2640 quadrics in the 105 monomials of the 14 orbit coordinates.
  Their exact rank over ℚ (python-flint `fmpq_mat`) is **38**. The dimension of the span of a quadric system is invariant under
  linear change of coordinates, so this re-derives item 2's count in a basis unrelated to the author's.
- **R5 and the Corollary, by structure, not by stratification.** Suppose an equivariant bracket gives V ≅ u(1) ⊕ su(2) ⊕ su(3).
  1. By R3, [V, V] ⊂ W. The derived algebra has dimension 11 = dim W, so W = [V, V] ≅ su(2) ⊕ su(3) as a Lie algebra, and A5 acts
     on it by automorphisms.
  2. The su(2) and su(3) ideals are the unique ideals of their dimensions, so each is A5-stable. W is multiplicity-free, so the
     su(2) is a triplet σ ∈ {3, 3′} and su(3) = ρ′ ⊕ 5 with {σ, ρ′} = {3, 3′}.
  3. A5 is perfect, so it acts on su(3) through PSU(3) (index 2 in Aut). H²(A5, ℤ₃) = 0 (Schur multiplier ℤ₂), so the action lifts to
     a unitary 3-dimensional representation ρ. Its adjoint character is ρ ⊗ ρ̄ − 1, which has trivial part ⟨ρ, ρ⟩ − 1; since
     W^A5 = 0 (R5), ρ is irreducible, so ρ ∈ {3, 3′}, and then ρ ⊗ ρ − 1 = ρ + 5 (R5). So ρ = ρ′.
  4. Two A5-actions on su(3) with the same ρ are conjugate by U(3), which induces an equivariant automorphism. Two A5-actions on
     su(2) with the same σ are conjugate in O(3) = SO(3) × {±1}, so by SO(3) = Aut su(2). Equivariant isomorphisms of the
     multiplicity-free V are exactly the commutant torus T. So each choice of σ is exactly one T-orbit.
  5. ad z is an A5-equivariant derivation of the semisimple W, hence ad w for a unique w ∈ W^A5 = 0. So z is central and
     V = ℝz ⊕ W.
  6. Existence for both σ: ρ: A5 → SO(3) ⊂ SU(3), and su(3) = so(3) ⊕ i·Sym²₀ℝ³ ≅ Λ²ρ ⊕ Sym²₀ρ = ρ ⊕ 5 (R5), with su(2) on σ.
  The two orbits differ by which summand is the su(2), which T preserves, so they are distinct. **Exactly two T-orbits**, the
  registry typing (su(2) on 3, su(3) ⊃ 3′) and its mirror, both with z central. This matches the Corollary and its statement
  "A5-equivariance plus the Lie type fixes the bracket uniquely up to T; it does not fix which triplet is weak".

## What was not re-derived (why the verdict is PARTIAL)

- Item 2's split 38 = 11 derivation equations + 27 W-only quadrics (the split is basis-dependent; only the total 38 was checked).
- Item 3: the 25 nonempty supports, the 2018 + 5 empty ones, the 29 T-orbits. An attempt to project the rational orbit tensors onto
  the 14 shape lines with object-dtype numpy einsum timed out (> 10 min) and was abandoned. Do not retry that route; build the
  shape basis directly in the irreducible model with integer-scaled ℚ(√5) arrays, or use the author's hand cross-check of item 3 as the
  review spine.
- Item 4: the 17 isomorphism types, Killing signatures, dim Der. Item 5: the ad z spaces per stratum.
- The relation constants (c3 = 2a1 etc.) are basis-normalisation dependent and were not checked.

## Nits

1. The Corollary's proof in RESULT.md goes through items 4–5 (stratification). The structural proof above needs only characters and
   standard facts (H²(A5, ℤ₃) = 0, unitary equivalence). Citing it would make the headline independent of the 2048-support search.
2. "Each nonempty stratum is a graph over its free coordinates" is stated for ℝ; the Gröbner emptiness test is over ℂ. The author
   covers this with real witnesses (E4); say so in the item 3 sentence.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `results/2026-12-04_s4_a5_brackets_jacobi/` | the result under review | CLASSIFICATION, now `partial` | yes (author: sandbox, team CI run 47322610174) |
| `results/2026-12-04_s4_gl4_colour_closure/` (established) | E9: dim Hom_A5(Λ²V, V) = 14 by characters | established 2026-12-04 | yes |
| `results/2026-12-06_lead_review_s4_face_hodge/` | own ℚ(√5) icosahedron code pattern | Lead review | yes |
