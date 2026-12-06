# A5-equivariant Lie brackets on V = 1 ⊕ 3 ⊕ 3′ ⊕ 5: a 14-dimensional space cut by 38 Jacobi quadrics, whose variety on W = 3 ⊕ 3′ ⊕ 5 has exactly 25 support strata, 29 torus orbits and 17 Lie algebra types; u(1) ⊕ su(2) ⊕ su(3) occurs at exactly two orbits, the registry typing and its 3 ↔ 3′ mirror

- Problem: P4.2 (P4 acceptance (a))
- Lane: s4
- Type: CLASSIFICATION
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: partial (Lead review 2026-12-06: items 1, 2-total and the Corollary AGREE; items 3–5 not yet re-derived; see REVIEW.md)
- Executed: sandbox 2026-12-04 (exit 0, 19.3 s; also through `team_ci.py run --only`, pass 18.5 s); team CI: pass, run [47322610174](https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/47322610174) on commit 18dac22 (23.3 s)
- Check: `s4.a5_brackets_jacobi`

## Statement

**Setting.** A5 acts on V = 1 ⊕ 3 ⊕ 3′ ⊕ 5 (dim 12). Write z for the trivial line and W = 3 ⊕ 3′ ⊕ 5. An A5-equivariant
Lie bracket on V is an A5-equivariant antisymmetric map Λ²V → V that satisfies the Jacobi identity. Two brackets are
**equivariantly isomorphic** if an A5-equivariant linear isomorphism carries one to the other. The A5-equivariant
automorphisms of V form the commutant torus T = (ℝ*)⁴: one scalar per summand, because V is multiplicity-free and all four
summands are absolutely irreducible.

**Theorem (executed exactly in ℚ(√5)).**

1. **The bracket space.** Hom_A5(Λ²V, V) has dimension 14. It is the sum of 14 lines, each the unique (up to scale)
   equivariant map of one shape:

   | into 3 | into 3′ | into 5 |
   |---|---|---|
   | a3 [1,3], a1 [3,3], a2 [5,5], a4 [3,5], a5 [3′,5] | b3 [1,3′], b1 [3′,3′], b2 [5,5], b4 [3,5], b5 [3′,5] | c1 [1,5], c2 [3,3′], c3 [3,5], c4 [3′,5] |

   No equivariant bracket has a component on 1. So [V,V] ⊂ W for every bracket, and ad z acts on W as an equivariant map,
   that is, as a scalar on each summand: ad z = diag(a3, b3, c1) on (3, 3′, 5).
2. **The Jacobi system.** The Jacobi identity on the 14 coordinates is a system of quadrics whose span has dimension exactly
   38. These are 11 equations saying that ad z is a derivation, (e_λ + e_μ − e_ν)·x = 0 for each W-coordinate x of shape
   [λ,μ] → ν, together with 27 quadrics in the 11 W-coordinates alone. Every bracket on V is therefore V = ℝz ⋉_D W, with
   W an A5-equivariant Lie algebra and D = diag(a3, b3, c1) an equivariant derivation of it.
3. **Complete stratification on W.** Of the 2¹¹ = 2048 zero patterns (supports) of the 11 W-coordinates, exactly 25 carry
   Lie brackets. Of the other 2023, 2018 are empty because some Jacobi equation restricts to a single monomial. The other 5
   are empty over ℂ because the saturated Gröbner basis is {1}. Each nonempty stratum is a graph over its free coordinates.
   The torus T acts on those coordinates with ℚ-independent weights, so no stratum carries continuous moduli. There are 29
   T-orbits in all: two on each of the six strata where su(3) and sl(3,ℝ) both occur, distinguished by a sign, and one on
   every other stratum. The list is invariant under the outer automorphism 3 ↔ 3′.
4. **The Lie algebras.** The invariants below were computed exactly at every orbit: derived algebra, lower central and
   derived series, centre, Killing signature (+, −, 0), dim Der. They separate the 29 orbits into **17 abstract isomorphism
   types**. Mirror strata (3 ↔ 3′) carry the same type, by twisting the A5-action with the outer automorphism.

   | stratum (nonzero W-coordinates) | orbits | Lie algebra W (dim 11) | centre | Killing | dim Der |
   |---|---|---|---|---|---|
   | ∅ | 1 | ℝ¹¹ | 11 | (0,0,11) | 121 |
   | {a1}; mirror {b1} | 1+1 | su(2) ⊕ ℝ⁸ | 8 | (0,3,8) | 67 |
   | {a2}; mirror {b2} | 1+1 | n₁ ⊕ ℝ³, with n₁: [5,5] = 3 (2-step nilpotent, dim 8) | 6 | 0 | 52 |
   | {b4}; mirror {a5} | 1+1 | n₂: [3,5] = 3′ (2-step nilpotent) | 3 | 0 | 32 |
   | {c2} | 1 | n₃: [3,3′] = 5 (2-step nilpotent) | 5 | 0 | 32 |
   | {a2,b2} | 1 | n₄: [5,5] = 3 ⊕ 3′ (2-step nilpotent) | 6 | 0 | 31 |
   | {a2,a5}; mirror {b2,b4} | 1+1 | n₅: [5,5] = 3, [3′,5] = 3 (2-step nilpotent) | 3 | 0 | 31 |
   | {a1,b1} | 1 | so(4) ⊕ ℝ⁵ | 5 | (0,6,5) | 31 |
   | {a1,b2}; mirror {b1,a2} | 1+1 | su(2) ⊕ n₁ | 3 | (0,3,8) | 22 |
   | {a1,c3}; mirror {b1,c4} | 1+1 | (so(3) ⋉ ℝ⁵_spin2) ⊕ ℝ³ | 3 | (0,3,8) | 18 |
   | {a1,b1,c3}; mirror {a1,b1,c4} | 1+1 | (so(3) ⋉ ℝ⁵_spin2) ⊕ su(2) | 0 | (0,6,5) | 12 |
   | {a1,a2,c3}; mirror {b1,b2,c4} | 2+2 | su(3) ⊕ ℝ³ and sl(3,ℝ) ⊕ ℝ³ | 3 | (0,8,3) and (5,3,3) | 17 |
   | {a1,b1,a2,c3}; mirror {a1,b1,b2,c4} | 2+2 | su(3) ⊕ su(2) and sl(3,ℝ) ⊕ su(2) | 0 | (0,11,0) and (5,6,0) | 11 |
   | {a1,b4,c3,c2}; mirror {b1,a5,c4,c2} | 1+1 | su(2) ⋉ ℝ⁸, with ℝ⁸ the realified spin-3/2 module | 0 | (0,3,8) | 15 |
   | {a4,b4,a5,b5} (self-mirror) | 1 | 𝔞 ⋉ ℝ⁶, with 𝔞 the traceless diagonal 6×6 matrices (solvable, not nilpotent) | 0 | (5,0,6) | 12 |

   Relations inside the strata (basis maps normalised by "first nonzero matrix entry = 1"; only these normalisation-dependent
   constants change with the basis): c3 = 2a1 on the {a1,c3,…} strata; c4 = −√5·b1 on the {b1,c4,…} strata;
   c3 = −a1 and b4·c2 = −((9+3√5)/16)·c3² on {a1,b4,c3,c2}; b1 = (2√5/5)·c4 and a5·c2 = ((9+3√5)/20)·c4² on
   {b1,a5,c4,c2}; a4 = −(1+√5)·b5 and a5·b4 = (9+4√5)·b5² on {a4,b4,a5,b5}.
5. **The u(1).** The admissible ad z form a linear space whose dimension is certified for every stratum. It is 3 on ℝ¹¹,
   1 or 2 on the other non-semisimple strata, and **0 exactly on the two semisimple strata**. There V = ℝz ⊕ W is a direct
   sum and z is central.

**Corollary (the registry typing).** V ≅ u(1) ⊕ su(2) ⊕ su(3) holds at **exactly two T-orbits** of A5-equivariant brackets:
- the registry typing 1_Y ⊕ 3_W ⊕ (3′ ⊕ 5)_C: z central, 3 = su(2), and 3′ ⊕ 5 = su(3) as the symmetric pair
  so(3) ⊕ 5 with [5,5] ⊂ 3′ (A5 ⊂ SO(3) ⊂ SU(3) through the 3′ frame);
- its 3 ↔ 3′ mirror.

So, up to rescaling the four summands (which absorbs every coupling normalisation), **A5-equivariance plus the Lie
isomorphism type fixes the bracket uniquely**. It does not fix which triplet is the weak one: both assignments occur, and
they are exchanged by the outer automorphism. The u(1) cannot act on anything.

*Proof of the corollary.* V = ℝz ⋉ W, so a Levi factor of V lies in [V,V] ⊂ W. For V ≅ u(1)⊕su(2)⊕su(3) the Levi factor
has dimension 11, so W is semisimple. Item 4 shows W is semisimple only on the strata {a1,b1,a2,c3} and {a1,b1,b2,c4},
the only Killing forms of nullity 0. Item 5 forces D = 0 there. The Killing signature (0,11,0) singles out one of the two
orbits on each stratum. ∎

## Proof / construction

`certificate.py` (exact throughout: sympy `AlgebraicField(√5)`, `DomainMatrix`, and Gröbner bases over that field).
- **E1.** It generates the icosahedral rotation group from a coordinate 3-cycle and an explicit π-rotation over ℚ(√5).
  The group has 60 elements, orthogonal with determinant 1, permuting the 12 vertices (0, ±1, ±φ) and their cyclic shifts.
  The element orders are 1, 15, 20, 24. 3′ is the Galois conjugate (√5 → −√5) and 5 = Sym²₀(3). The certificate checks the
  characters, irreducibility and ⟨χ₃, χ₃′⟩ = 0.
- **E2.** For every pair of summands it solves the intertwining equations exactly, imposing antisymmetry for equal
  summands. It finds the 14 one-dimensional lines and nothing into 1, and re-checks each normalised map for equivariance.
- **E3.** It builds the structure constants as linear forms in the 14 coordinates and generates all 512 nonzero Jacobiator
  components. Their exact row reduction has rank 38. It checks that the 11 equations involving a3, b3, c1 span exactly the
  "ad z is a derivation" equations.
- **E4.** It runs through all 2048 supports. A support is excluded when one restricted equation is a single monomial with
  a nonzero coefficient, since that cannot vanish on the torus. Otherwise it computes the lex Gröbner basis of the
  restricted ideal plus t·∏x − 1, and excludes the support when the basis is {1}. For each of the 25 survivors it records
  the relations and verifies an exact real witness against all 38 equations: both signs of a2 or b2 where present, and the
  support exactly as stated.
- **E5.** It checks that each stratum's relations are triangular: linear in one new coordinate with a monomial coefficient,
  so each stratum is a graph over (ℝ*)^free. The orbit count is 2^(|free| − rank_𝔽₂ of the weights) once the ℚ-rank
  equals |free|.
- **E6.** It computes the space of admissible ad z for each stratum.
- **E7.** At every orbit it computes the invariants exactly: the Killing signature by congruence diagonalisation with exact
  signs in ℚ(√5), and dim Der from the 605 × 121 derivation system. Two strata get extra checks.
  - On the two su(2) ⋉ ℝ⁸ strata, the su(2) Casimir on the radical is exactly 15/8 times its value on the adjoint, which is
    j(j+1) = 15/4. So ℝ⁸ is the irreducible realified spin-3/2 module.
  - On the axis stratum, 5 is abelian and acts on 3 ⊕ 3′ by commuting operators. For S = (1,2,−3,5,7), ad S is traceless
    with six distinct real eigenvalues: its ℚ-norm polynomial of degree 12 is squarefree with 12 real roots (Sturm). With
    an injective equivariant ad, the six weights sum to zero and span 𝔞*, so the configuration is unique up to GL(5).

*Hand cross-check of item 3.* Everything turns on c2 and on c3·c4 = 0. If c2 ≠ 0, then a2 = b2 = a4 = b5 = 0,
c3 = −a1 and c4 ∝ b1, with a1·b1 = 0. That leaves {c2}, the su(2)_A spin-3/2 stratum and its mirror. If c2 = 0 and
c3 ≠ 0, then c3 = 2a1, b4 = a4 = a5 = b5 = b2 = 0, and a2, b1 are free: the so(3) ⋉ 5, su(3) and sl(3,ℝ) family. If
c2 = c3 = c4 = 0, then a1 ≠ 0 kills a2, a4, b4, a5 and b5, and forces b1·b2 = 0; the mirror case is the same. The fully
abelian-triplet case leaves the 2-step nilpotent strata and the axis stratum. This reproduces the computed list of 25
supports.

## Scope (the hypotheses this holds under)

- **Object.** Every A5-equivariant Lie bracket on the abstract A5-module 1 ⊕ 3 ⊕ 3′ ⊕ 5, over ℝ. A5 acts by Lie
  automorphisms through the module structure. No metric, compactness or native-operator condition is imposed.
  Compactness is read off afterwards from the Killing form.
- **Classification up to T.** Equivariant isomorphism means modulo the commutant torus T. Abstract isomorphism types are
  listed separately; mirror strata are abstractly isomorphic. The labels 3 and 3′ are conventional here, since the
  certificate's identification of the icosahedral group with A5 is fixed only up to the outer automorphism. Every
  statement is symmetric under 3 ↔ 3′, which E4 checks.
- **The u(1) part.** For brackets with ad z ≠ 0 (V = ℝ ⋉_D W, D ≠ 0), the certificate gives the admissible D-space for each
  stratum. It does not list the abstract isomorphism types of V for each D. Those carry continuous moduli
  (D up to scale) on several strata.
- **What this does not say.** It says nothing about whether any native Cathedral operator realises any of these brackets.
  That is P4.3. P4.1 already showed that End(4)'s commutator does not: it closes 3′ ⊕ 5 only into sl(4,ℝ).

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-04_s4_gl4_colour_closure/` (P4.1, this lane) | End(4) commutator; E9 computed dim Hom_A5(Λ²V, V) = 14 by characters | CLASSIFICATION, review pending | yes (sandbox, team CI) |
| `research_archive/2026-11-11_q23_photon_gauge_typing/` (Q23) | Typing of End(4) and of the visible face space as 1+3+3′+5; no brackets | THEOREM + OBSTRUCTION | yes (archived check) |
| `research_archive/2026-10-17_original_oct08_source/combined_source_work/gauge/charged_gauge_join.py` lines 80–96, 131–201 | su(2), su(3) brackets on charged carriers; colour typing map into End(4) | construction | arrays re-read in P4.1 |
| `research_archive/Cathedral_v120_D4_Triality_Sheet_Gauge_Bridge_2026-09-12/` | Restricts 1+3+3′+5 to A4; says the non-Abelian brackets "must still come from" elsewhere | note | — |
| `conversation_archive/RECOVERED_2026-10-07_CHAT_FIRST_CONSTRUCTION.md` line 208 | "Representation dimensions alone do not prove the Lie brackets" | note | — |

Search: "Jacobi identity", "Jacobi variety", "equivariant bracket", "Hom_A5(Λ²", "Λ²V", "1+3+3′+5" (all spellings),
"u(1)+su(2)+su(3)" with A5, "bracket", "structure constant" and "Lie algebra" across `docs/`, `research_archive/` (excluding
the RH Lean swarm), `conversation_archive/`, `claude_team/` and the shared `RESEARCH_LOG.md`. The "Jacobi" hits are all
Jacobian matrices. No earlier classification of equivariant brackets on 1 ⊕ 3 ⊕ 3′ ⊕ 5 was found.

## What stays open

- **P4.3 (now sharply posed).** The target is a single orbit, up to the mirror. A native realisation must give operators
  whose span is 1 ⊕ 3 ⊕ 3′ ⊕ 5 with these three properties:
  - [3′,3′] ⊂ 3′, [3′,5] ⊂ 5 and [5,5] ⊂ 3′, with the compact sign;
  - [3, 3′ ⊕ 5] = 0;
  - 1 central.

  The natural carrier is the 3′ triplet, through End(3′ ⊗ ℂ) ⊃ u(3) = 1 ⊕ 3′ ⊕ 5. An example is the icosahedral face
  Laplacian's 3+√5 level from Q23.
- **Selection of the weak triplet.** By item 4 and the corollary, the bracket cannot decide whether 3 or 3′ is weak. Any
  selection must come from a non-bracket datum, for example the rotation frame of the archived geometry (Q23 types the
  rotation matrices as 3).
- **Two exotic, natively A5-flavoured algebras.** Neither has a physics reading yet.
  - su(2) ⋉ (realified spin 3/2): here 3′ ⊕ 5 is a single su(2)-irreducible ℝ⁸.
  - The axis algebra 𝔞 ⋉ ℝ⁶. Ind_{D5}^{A5}(sign) = 3 ⊕ 3′ suggests the six eigenlines are the six five-fold axes. That
    is not yet certified.
- The abstract types of V = ℝ ⋉_D W for D ≠ 0 are not listed.

## Final comparison (measured values, if any; never used upstream)

None. No measured or fitted value enters.
