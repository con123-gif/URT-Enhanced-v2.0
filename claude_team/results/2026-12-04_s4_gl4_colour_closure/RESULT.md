# In End(4) = gl(4,ℝ) of the hidden quartet, exactly ten A5-invariant subspaces are Lie subalgebras; the colour-typed 3′⊕5 is not one (its Lie closure is sl(4,ℝ)), and su(3) has no nonzero map into gl(4,ℝ) at all

- Problem: P4.1
- Lane: s4
- Type: CLASSIFICATION (with an OBSTRUCTION as corollary)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: established (Lead, 2026-12-04 16:20 UTC: team CI pass, run 47371964948, 2 passing runs, + red-team AGREE; recorded in `claude_team/STATE.md`). Prior state: agreed (red team, 2026-12-04: independent re-derivation, check `redteam.review_s4_gl4_colour_closure`; four nits, no statement changes; see `REVIEW.md`)
- Executed: sandbox 2026-12-04 (exit 0, 1.5 s with python-flint; 3.2 s on the stdlib `fractions` fallback, 72 checks); team CI: pass (run 47371964948)
- Check: `s4.gl4_colour_closure`

## Statement

**Setting.** ρ is the real 4-dim irreducible representation of A5: the hidden quartet. The archived `A5_V4` is this
representation exactly, by check N1. End(4) = gl(4,ℝ) carries its native commutator [X,Y] = XY − YX, and A5 acts on it by
conjugation. The registry types End(4) as 1_Y ⊕ 3_W ⊕ (3′⊕5)_C ⊕ 4_g (Q23; built in
`charged_gauge_join.py`, lines 131–201).

**Theorem A (classification; executed exactly in ℚ(√5)).**
1. End(4) = 1 ⊕ 3 ⊕ 3′ ⊕ 4 ⊕ 5, each type exactly once. Hence the A5-invariant subspaces are exactly the 32 sums of
   isotypic components. 1 = ℝ·I. 3 ⊕ 3′ = so(4) (the G-antisymmetric matrices, G = I + J), with 3 and 3′ its two
   su(2) ideals. 1 ⊕ 4 ⊕ 5 = the G-symmetric matrices.
2. **Bracket table.** The entry is the rank of X⊗Y ↦ P_ν[X,Y]; every component not listed is identically zero.

   | bracket | 1 | 3 | 3′ | 4 | 5 |
   |---|---|---|---|---|---|
   | [1, anything] | 0 | 0 | 0 | 0 | 0 |
   | [3,3] | 0 | 3 | 0 | 0 | 0 |
   | [3′,3′] | 0 | 0 | 3 | 0 | 0 |
   | [3,3′] | 0 | 0 | 0 | 0 | 0 |
   | [3,4], [3,5], [3′,4], [3′,5] | 0 | 0 | 0 | 4 | 5 |
   | [4,4], [4,5], [5,5] | 0 | 3 | 3 | 0 | 0 |

3. **Exactly ten** of the 32 invariant subspaces are Lie subalgebras:

   | subalgebra | dim | isomorphism type |
   |---|---|---|
   | 0 | 0 | 0 |
   | 1 | 1 | ℝ |
   | 3 | 3 | su(2) |
   | 3′ | 3 | su(2) |
   | 1⊕3 | 4 | ℝ ⊕ su(2) |
   | 1⊕3′ | 4 | ℝ ⊕ su(2) |
   | 3⊕3′ | 6 | so(4) ≅ su(2) ⊕ su(2) |
   | 1⊕3⊕3′ | 7 | ℝ ⊕ so(4) |
   | 3⊕3′⊕4⊕5 | 15 | sl(4,ℝ) |
   | 1⊕3⊕3′⊕4⊕5 | 16 | gl(4,ℝ) |

   None has dimension 8. So no A5-invariant subalgebra of End(4) is of type A₂: not su(3), not su(2,1), not sl(3,ℝ).
4. **The colour typing is not closed.** [3′,5] has a nonzero component on the geometry-typed 4 (rank 4). [5,5] has a
   nonzero component on the weak-typed 3. The Lie closure of 3′⊕5 is sl(4,ℝ), of dimension 15. The Lie closure of the
   registry's twelve gauge-typed generators 1⊕3⊕3′⊕5 is all of gl(4,ℝ). The native commutator forces 4_g in.
5. The ad-invariant trace form tr(XY) is negative definite on 3 and 3′ and positive definite on 1, 4 and 5, and distinct
   types are orthogonal. On 3′⊕5 its signature is (5 positive, 3 negative), so 3′⊕5 cannot lie in a compact subalgebra.
   The Killing forms of the subalgebras 3 and 3′ are negative definite: both are su(2).
6. The odd permutation τ = (1 2) normalises ρ(A5). Ad(τ) is a Lie automorphism that swaps 3 and 3′ and fixes 1, 4 and 5,
   and the computed table is symmetric under 3 ↔ 3′. **The native bracket does not distinguish the weak 3 from the colour 3′.**

**Theorem B (basis-free; proof below, with the input E8 executed).** Every Lie algebra homomorphism su(3) → gl(4,ℝ) is
zero. So no 8-dim subspace of End_ℝ(4), A5-invariant or not, closes into su(3) under the native commutator, whatever
the basis or typing.

**Corollary C (proof only, not separately executed).** Pass to the complex End(4), gl(4,ℂ). No subalgebra isomorphic
to su(3) is normalised by ρ(A5).

**Native check (N1–N3, float64 on the archived registry `charged_gauge_join_operators.npz`).** The archive identifies
the eight su(3) generators with 3′⊕5 ⊂ End(4) through an A5-equivariant isometry (`charged_gauge_join.py` lines
163–173). There A5 acts on the colour adjoint through the 3′ frame in SO(3) ⊂ SU(3). That map is a **linear typing map,
not a bracket homomorphism**:
- For 15 of the 28 unordered pairs of colour matrices, [C_a, C_b] has a nonzero 4_g component (largest norm 0.8807).
- The best real multiple of the archived su(3) structure constants leaves a relative residual of 0.9974.
- The weak triplet does close on its own span (residual 5×10⁻¹⁶), and Y = I/2 is central.

## Proof / construction

*Certificate.* `certificate.py` builds ρ as integer matrices on the basis f_i = e_i − e_5 of the sum-zero hyperplane of
ℚ⁵. It works in ℚ(√5) with exact rationals throughout E1–E9: `flint.fmpq`, or `fractions.Fraction` if flint is absent.
- E1 checks that ρ is a homomorphism (all 3600 products) with character (4,0,1,−1,−1), irreducible, preserving G = I + J.
- E2 checks the character table and that End(4) is multiplicity-free.
- E3 builds the isotypic projectors P_λ = (d_λ/60) Σ_g χ_λ(g) Ad(g) from integer class sums and certifies them: ranks
  1,3,3,4,5, idempotent, pairwise annihilating, summing to the identity, commuting with Ad of two generators of A5.
- E4 computes the rank of every bracket component in the adapted basis.
- E5 computes the Lie closure of each of the 32 invariant subspaces directly: span plus commutators until stable, by
  incremental echelon reduction. It confirms that each closure is a sum of isotypic components.
- E6 computes trace-form and Killing-form signatures by exact pivoting, with exact signs in ℚ(√5).
- E7 checks the 3 ↔ 3′ automorphism.
- E8 runs the Weyl dimension formula.
- E9 computes the Λ²V character.
- N1–N3 tie the exact model to the archived arrays.

*Basis-free reason for item A.4.* so(4) = su(2)_L ⊕ su(2)_R, and the traceless symmetric matrices are Sym²₀ℝ⁴ = 3_L ⊗ 3_R.
Since 3_R is an irreducible real su(2)_R-module of real type, the su(2)_R-invariant subspaces of 3_L ⊗ 3_R are W ⊗ 3_R
with W ⊂ 3_L. They have dimensions 0, 3, 6 and 9. So neither 4 nor 5 is invariant under either ideal, and [3′,5] ⊄ 5:
its 4-component is nonzero. The same argument gives the other mixed entries. Once 4 and 5 are both present,
[p, p] = so(4) for the Cartan decomposition sl(4,ℝ) = so(4) ⊕ p brings in 3 as well. Hence closure(3′⊕5) = sl(4,ℝ).

*Why closures are sums of types.* Conjugation by ρ(g) is a Lie automorphism. So the Lie algebra generated by an
invariant subspace is invariant. In a multiplicity-free module every invariant subspace is a sum of isotypic components.
E5 checks this directly rather than relying on it.

*Proof of Theorem B.* su(3) is simple, so a nonzero homomorphism is injective and makes ℝ⁴ a faithful representation.
1. Complexify. ℂ⁴ is a representation of sl(3,ℂ). It is completely reducible (Weyl) and isomorphic to its complex
   conjugate, because the action is by real matrices.
2. By E8, the irreducible representations of dimension at most 4 are 1, 3 and 3̄. So ℂ⁴ is 4·1, 3+1 or 3̄+1.
3. For the compact form su(3), complex conjugation sends the highest weight (m,n) to (n,m), so it swaps 3 and 3̄. The
   only self-conjugate option is 4·1, the trivial representation. That is not faithful, a contradiction. ∎

(Equivalently: the image would integrate to a compact subgroup of GL(4,ℝ), which is conjugate into O(4), of dimension
6 < 8.) For the split form sl(3,ℝ) conjugation fixes 3, so sl(3,ℝ) ⊂ gl(4,ℝ) does exist, acting on ℝ³⊕ℝ. Theorem
A.3 shows that no such copy is A5-invariant.

*Proof of Corollary C.* A faithful complex 4-dim representation of su(3) is 3+1 or 3̄+1. Its space of su(3)-invariant
vectors is a line. If ρ(g) normalises the subalgebra 𝔨, then ρ(g) maps 𝔨-invariant vectors to 𝔨-invariant vectors,
because X ρ(g) v = ρ(g)(ρ(g)⁻¹ X ρ(g)) v = 0. So ρ(A5) would fix that line. But ρ ⊗ ℂ is irreducible, since
Σ|χ|² = 60 (E1). ∎

## Scope (the hypotheses this holds under)

- The bracket is the native commutator of End(4) = gl(4,ℝ) of the real hidden quartet, with A5 acting by conjugation.
  The registry's response carrier is real (its D16 and gauge basis are real arrays), so the real End(4) is the right
  object. Theorem A classifies A5-invariant subspaces. Theorem B covers every subspace. Corollary C covers su(3) in the
  complex End(4) under A5 normalisation, and not other real forms there.
- **This does not say that su(3) is absent from the archive.** The archive realises su(3) with its own brackets on the
  colour triplet ℂ³ (A5 via the 3′ frame) and on the 16/48/96 charged carriers, where `charged_SU3_brackets` is checked.
  The result says that the typing map into End(4) is not a bracket homomorphism. So End(4)'s own commutator cannot be
  the origin of the colour bracket, and the registry's (3′⊕5)_C label is a representation-type label, not a subalgebra.
- It says nothing about other Lie brackets on V = 1⊕3⊕3′⊕5. That is P4.2. E9 shows the space of A5-equivariant
  antisymmetric brackets on V has dimension 14: 5 into 3, 5 into 3′, 4 into 5 and none into 1.
- Labels: "3" is the type with χ = φ on the class of (1 2 3 4 5), matching the archive's `chars` and Q23's "geometric
  vector 3". By A.6 every statement holds verbatim with 3 and 3′ exchanged.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `research_archive/2026-11-11_q23_photon_gauge_typing/` (Q23) | Typing of End(4) = 1+3+3′+4+5 as Y / W / gluons / geometry; photon couplings; T₃ breaks A5 | THEOREM + OBSTRUCTION; no bracket check | yes, sandbox; check `research.q23_photon_gauge_typing` |
| `research_archive/2026-10-17_original_oct08_source/combined_source_work/gauge/charged_gauge_join.py` lines 131–201 | Builds the End(V4) projectors, gauge response basis and colour intertwiner (seed average plus polar normalisation) | Construction; checks equivariance and isometry only, no End(4) brackets | Its arrays re-read here (N1–N3) |
| Same file, lines 80–96 | su(2) and su(3) brackets on the charged 16/96 carriers and the parent C5 | Brackets verified there on those carriers | Archived; not re-run |
| `research_archive/2026-11-11_q4_native_matter_map/` (Q4) | No A5 action on v61 sites/links; End(4) gauge/geometry split | OBSTRUCTION | yes, sandbox |
| `docs/RECOVERED_FALSE_NOGOS_AND_NONLINEAR_PORTAL_2026-10-14.md` item 3 | Calls "no actual SU(2)×SU(3) action" overbroad: brackets were built on correct carriers | Note | — |
| `conversation_archive/RECOVERED_2026-10-07_CHAT_FIRST_CONSTRUCTION.md` line 208 | "Representation dimensions alone do not prove the Lie brackets"; 26 September actions on the 3 and 3′ frames, matrices not retrieved | Note | — |
| `research_archive/2026-10-14_recovered_H64/Cathedral_Rederivation_2026-10-08.py` line 97 | `colour_closure_residual` on its own carrier | Not this question | Not re-run |
| `docs/RESEARCH_STATE.md` line 223 | Records Q23's typing | State entry | — |

Search: su(3), su3, colour/color, gluon, 3′⊕5, End(4), gl(4), closure, bracket, commutator and subalgebra, across
`docs/`, `research_archive/` (excluding the RH Lean swarm), `conversation_archive/` and `claude_team/`. No earlier
check of the gl(4) commutator on the End(4) typing was found.

## What stays open

- **P4.2.** The Jacobi variety inside the 14-dim space Hom_A5(Λ²V, V), and the isomorphism types on it. Points to locate:
  - the su(3) structure on 3′⊕5 that comes from A5 ⊂ SO(3) ⊂ SU(3) through the 3′ frame (su(3) = so(3)_{3′} ⊕ i·Sym²₀(3′),
    with Sym²₀3′ = 5), and its 3-twin;
  - u(1) ⊕ su(2) ⊕ su(3) with the registry typing;
  - degenerate and solvable points.
- **P4.3.** The natural carrier of a colour bracket with this typing is the triplet 3′, where End(3′⊗ℂ) ⊃ u(3) = 1⊕3′⊕5,
  and not End(4). Test whether native operators with a 3′ eigenspace generate u(3) there, for example the icosahedral
  face Laplacian's 3+√5 level from Q23.
- **P4.4.** In End(4) the commutator forces 4_g: the closure of the gauge-typed 12 is 12 ⊕ 4_g = gl(4,ℝ), and 4_g ⊕ 5 is
  the non-compact part of sl(4,ℝ). Whether 4_g has a role outside End(4) is open.

## Final comparison (measured values, if any; never used upstream)

None. No measured or fitted value enters.
