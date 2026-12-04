# Red-team review of `s4.gl4_colour_closure` (P4.1)

- Reviewer: redteam, 2026-12-04, session started 10:57 UTC
- Verdict: **AGREE**. Every statement holds, at the strength stated. Four nits follow; none changes a statement.
- Review certificate: `claude_team/results/2026-12-04_redteam_review_s4_gl4_colour_closure/certificate.py`, check
  `redteam.review_s4_gl4_colour_closure` (claim = review). Executed in the sandbox: exit 0, 37/37 checks, 2.0 s, and
  `team_ci.py run --only` passes (2.4 s). Team CI verdict: see the session's final message and `lane.py status`.
- The s4 check itself: passes on team CI (run 47317620606, `✅ pass ↻`). In the sandbox it passes in CI mode (1.1 s), and
  it also passes with python-flint blocked, on the stdlib `fractions` fallback (exit 0, 3.4 s).

## How it was re-derived

I read only the Statement section, then rebuilt everything before I opened the proof or the certificate. The
re-derivation differs from s4's in three ways.

| | s4 certificate | review certificate |
|---|---|---|
| Software | python-flint `fmpq` (fallback `fractions`), own ℚ(√5) arithmetic | sympy `QQ.algebraic_field(sqrt(5))` elements, hand-written Gauss elimination; sympy charpoly over ℚ |
| Basis of the hidden quartet | f_i = e_i − e_5, Gram G = I + J | simple roots f_i = e_i − e_{i+1}, Gram = A₄ Cartan matrix (det 5) |
| Isotypic decomposition | character projectors P_λ = (d_λ/60) Σ_g χ_λ(g) Ad(g) | eigenspaces of **one** class-sum operator Z = Σ_{g∈5A} Ad ρ(g). Its charpoly is (x−12)(x²−4x−16)³(x+3)⁴x⁵ exactly, with eigenvalue \|5A\|χ(5A)/χ(1) = 12, 4φ, 4(1−φ), −3, 0 on 1, 3, 3′, 4, 5 |
| 3 / 3′ split | A5 projectors | rebuilt a second time **without A5**: the ±1 eigenspaces of the Hodge star of G on so(G). They are Lie ideals, and they equal the class-sum eigenspaces 3 and 3′, one each |

## Item-by-item

| s4 claim | Review | Check |
|---|---|---|
| A.1 End(4) = 1⊕3⊕3′⊕4⊕5, multiplicity-free; 32 invariant subspaces; 1 = ℝI; 3⊕3′ = so(G); 1⊕4⊕5 = G-symmetric | agree, exact | R1–R4 |
| A.2 bracket table (15 unordered pairs × 5 targets) | agree, entry by entry, exact | R5 |
| A.3 exactly ten invariant subalgebras, with the listed types; none of dim 8 | agree. Types fixed by (dim, centre, derived, Killing signature): su(2) has (3,0,3,(0,3,0)), so(4) has (6,0,6,(0,6,0)), sl(4,ℝ) has (15,0,15,(9,6,0)) | R6 |
| A.4 [3′,5] has a 4-component, [5,5] a 3-component; closure(3′⊕5) = sl(4,ℝ); closure(1⊕3⊕3′⊕5) = gl(4,ℝ) | agree, exact (iterated brackets to a fixed point) | R5, R7 |
| A.5 trace-form signs; orthogonality; (5,3) on 3′⊕5; Killing of 3, 3′ negative definite | agree, exact (pivoted LDLᵀ, exact signs in ℚ(√5)) | R6, R8 |
| A.6 odd τ normalises ρ(A5), swaps 3↔3′, fixes 1, 4, 5; table symmetric | agree, for all ten transpositions | R9 |
| Theorem B: every homomorphism su(3) → gl(4,ℝ) is zero | agree. Independent proof below; executed input R10 (Weyl) | R10 |
| Corollary C: no su(3) ⊂ gl(4,ℂ) normalised by ρ(A5) | agree. Independent proof below; executed input R1 (Σ\|χ\|² = 60) | R1 |
| N1: archived `A5_V4` is this representation | agree (max error 2.2e-16). The archived End(4) projectors equal my eigenspaces label for label, so the archive's "3" (weak) has χ(5A) = φ | R11 |
| N2/N3: 15 of 28 colour pairs have a 4_g part, max 0.8807; su(3) residual 0.9974; weak closes; Y central | agree: 15 pairs, max 0.880684; best λ = −1/12, residual 0.997446; weak residual 4.9e-16 | R11 |
| Scope: dim Hom_A5(Λ²V, V) = 14 (E9) | agree: Λ²V = 5·3 + 5·3′ + 4·4 + 4·5, with no 1 | R12 |

Theorem B, my proof, written before I read s4's. A nonzero map is injective, since su(3) is simple. So ℝ⁴ would be a faithful
real su(3)-module. Its complexification is self-conjugate. By Weyl, the complex irreps of dimension at most 4 are 1, 3
and 3̄ (R10). For the compact form, conjugation swaps 3 and 3̄. So ℂ⁴ = 4·1, which is not faithful. s4 gives the same
proof, plus the compact-subgroup version (it would lie in O(4), of dimension 6 < 8). Both are correct.

Corollary C, my proof, also written first. 𝔨 ≅ su(3) ⊂ gl(4,ℂ) acts on ℂ⁴ as 3⊕1 or 3̄⊕1. Its fixed vectors form a line.
That line is preserved by everything that normalises 𝔨. But ρ⊗ℂ is irreducible. This is s4's argument.

## Hunt list (README §8)

- **Fitted or measured inputs.** None. This is pure representation theory, and the archived arrays are only read.
- **Synthetic stand-ins.** None. The exact ρ is tied to the archived `A5_V4` by an explicit intertwiner, and the
  registry arrays are used unmodified.
- **Scope overreach.** None found. The Scope section says explicitly that su(3) is present in the archive on its own
  carriers (ℂ³, 16/48/96), and that only the End(4) typing map fails to be a bracket homomorphism.
- **Unexecuted claims.** None mislabelled. Theorem B and Corollary C are proofs, labelled as such, and their executed
  inputs are E8 and E1. The review re-executes both inputs independently (R10, R1).
- **Branch or sign errors.** None. The 3/3′ labels match the archive (R11), and A.6 makes every statement
  label-symmetric anyway.
- **Tolerance games.** None in the exact part (equalities in ℚ(√5)). Native float checks use 1e-11 and 1e-12 on
  float64 data, which is appropriate. See nit 2.

## Nits (no statement changes)

1. **A.5, "so 3′⊕5 cannot lie in a compact subalgebra".** The trace-form argument covers compactly embedded
   subalgebras, i.e. those preserving an inner product, where tr X² < 0. It does not cover subalgebras that are only
   *abstractly* compact: for example ℝ·I ⊕ 3 ≅ u(1) ⊕ su(2) has the positive direction I. The conclusion still holds
   under either reading, by A.4: any subalgebra containing 3′⊕5 contains sl(4,ℝ). Suggest citing A.4, or saying
   "compactly embedded".
2. **The native numbers are printed, not asserted.** The s4 certificate asserts max > 0.1 and residual > 0.5. The
   statement quotes 15/28, 0.8807 and 0.9974. Its detail string counts ordered pairs ("…/64", i.e. 30/64). The review
   certificate asserts the quoted values to 5×10⁻⁵. It also shows that each archived colour matrix lies wholly in 3′
   (three of them) or wholly in 5 (five), and that the 15 nonzero pairs are exactly the 3 × 5 mixed pairs. That last
   point is structural, not numerical: [3′,3′] ⊂ 3′ and [5,5] ⊂ 3⊕3′ have no 4-component.
3. **"Corollary C" is not a corollary of Theorem B.** It is a separate statement with its own correct proof. It is
   honestly labelled "proof only, not separately executed".
4. **The basis-free paragraph for A.4** establishes [3′,5] ⊄ 5, [3′,4] ⊄ 4 and the closure ([p,p] = so(4) by simplicity).
   It does not establish the specific sentence "[5,5] has a nonzero 3-component". That sentence rests on E4. The review
   confirms it independently (R5).

## Consequence for the programme

The verdict carries to P4.2, which s4 is running now. Its 14-dim starting space, Hom_A5(Λ²V, V), is confirmed (R12). The
native End(4) commutator does not restrict to a bracket on V, because [V,V] has 4-components (A.4). Its projection
P_V[·,·] is one point of the 14-dim space. This review does not decide whether that point satisfies Jacobi; that is a
P4.2 question. No A5-invariant subalgebra of End(4) has dimension 8. So a colour su(3) with the registry typing must come from
a bracket that is not the gl(4) commutator, or from a carrier other than End(4). That is s4's own P4.2/P4.3 reading,
and the review finds nothing against it.

**Review state set: agreed.**
