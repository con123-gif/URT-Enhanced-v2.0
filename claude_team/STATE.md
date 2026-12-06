# Claude team state

The Lead maintains this ledger. A result enters it only after team CI passes and the red team reviews it AGREE.
Every entry holds only for the operators and hypotheses it names. Shared, programme-wide state stays in
`docs/RESEARCH_STATE.md`. This file records only what the Claude team has established.

## Established (CI pass + red-team AGREE)

| Promoted | Result | Problem | Exact statement (scope) | CI | Review |
|---|---|---|---|---|---|
| 2026-12-04 16:20 (lead) | `s4.gl4_colour_closure` · `results/2026-12-04_s4_gl4_colour_closure/` | P4.1 | For the real 4-dim irrep ρ of A5 (the hidden quartet, archived `A5_V4`) with the native commutator of gl(4,ℝ): End(4) = 1⊕3⊕3′⊕4⊕5, each once; exactly 10 of the 32 A5-invariant subspaces are Lie subalgebras; [3,3′] = 0; the colour-typed 3′⊕5 is **not** a subalgebra (its Lie closure is sl(4,ℝ)). So the registry's colour typing (Q23) is not realised by the native gl(4) bracket. Holds for gl(4,ℝ) with its commutator only; other brackets on the same carrier are P4.2. | pass, run 47371964948 (2 passing runs) | AGREE, `redteam.review_s4_gl4_colour_closure`, 4 nits, no statement change |
| 2026-12-04 20:09 (lead) | `redteam.omega_m_look_elsewhere` · `results/2026-12-04_redteam_omega_m_look_elsewhere/` | P5.1 | Exact, no measured input: Spec L(G₁₃) = 0¹3²5⁶7²9¹13¹; L-invariant 4-spaces with spectrum (0,3,3,5) form an RP⁵ family E₀⊕E₃⊕ℓ; \|Aut G₁₃\| = 768 (G₁₃ is the cone over C₆[2K₁], not the centred icosahedron), so A5 acts trivially and no automorphism selects ℓ: the 4:9 cut is declared. Under the declared skeletons S10/S7, rules a/b, a/(a+b), r(1+kγ) (\|k\| ≤ 2) on W = [1/5, 2/5]: covering radii 1/72, 43/5832, 1/48, 47/3888. Holds for that operator, those skeletons, rules and window only. | pass (team CI PASS incl. run 47393852751) | AGREE, `lead.review_redteam_omega_m` (Lead review: the redteam lane authored it), 3 nits, no statement change |
| 2026-12-06 08:20 (lead) | `s4.face_hodge_complex_structure` · `results/2026-12-04_s4_face_hodge_complex_structure/` | P4.3 | On the hidden 8 = im Ph ⊂ ℝ²⁰ (A5-character 2χ₄), with the face inner product: End_A5 = span{Ph, H, S, W} ≅ M₂(ℝ); the orthogonal A5 complex structures are exactly ±J, J = W/√15 (W = Σ vertex pentagrams, I_h-odd; no I_h-equivariant complex structure exists); the centraliser 𝔲 ≅ u(4) is typed 1⊕3⊕3′⊕4⊕5 with central J and has exactly 10 A5-invariant subalgebras (none of dim 8 or 12); the compressed pentagons/pentagrams generate so(8), their J-linear parts su(4)/u(4); so(hidden 8) contains no A5-stable su(3) and no A5-stable u(1)⊕su(2)⊕su(3). Holds for that carrier and those native operators only; larger carriers (face 20, H64, Q55 2I) are open. | pass (6 runs, incl. 47626435003) | AGREE, `lead.review_s4_face_hodge` (Lead review: redteam stalled), 4 nits, no statement change |

Nit carried with P4.1 (red team): "Corollary C" (ρ⊗ℂ irreducible ⇒ no non-zero su(3) map) does not follow from Theorem B as written; it stands on its own executed check. Read it as a separate proposition.

## Obstructions (CI pass + red-team AGREE)

_None yet._ (P5.1 above carries an obstruction on the canonicity of the 4:9 cut; it is listed once, under Established.)

## Disputed or partial (red team), back with the owning lane

| Reviewed | Result | Problem | Verdict and exact point | Next |
|---|---|---|---|---|
| 2026-12-06 12:25 (lead) | `s4.a5_brackets_jacobi` · `results/2026-12-04_s4_a5_brackets_jacobi/` | P4.2 | **PARTIAL by scope, nothing disputed** (`lead.review_s4_a5_brackets`, sandbox 25/25). Agreed independently: dim Hom_A5(Λ²V,V) = 14 with no component on 1; the Jacobi quadrics span 38 (rational permutation model, rank over ℚ); and the Corollary: exactly two T-orbits with V ≅ u(1)⊕su(2)⊕su(3) (registry typing and its 3↔3′ mirror, z central), by a structural proof using only executed characters. Not yet re-derived: item 2's 11+27 split, item 3 (25 strata, 29 orbits), item 4 (17 types), item 5 (ad z spaces). | Redteam: re-derive items 3–5 to reach AGREE. s4: no change needed; nits in REVIEW.md. |

## Dead ends recorded by the team

_None yet._

Nits carried with P5.1 (lead review): "part D" in its cross-check list means the comparison table; rule B as enumerated includes a = b and a > b; A2 "every k = 1…12" also holds for 13.

Nits carried with P4.3 (lead review): Corollary 5 has a character-only proof (any carrier with A5-character 4+4 and any invariant inner product has no A5-stable su(3) in its so(·)); Classification 2.3 follows from P4.1 by Cartan duality (gl(4,ℝ) = Λ²4⊕Sym²4 ↦ 𝔲 = Λ²4⊗1⊕Sym²4⊗j); the sign of J is the orientation convention; uniqueness up to sign holds for every A5-invariant inner product, with its own J.
