# J = W/√15 is, up to sign, the only A5-equivariant orthogonal complex structure on the hidden 8. Its centraliser u(4) has the registry typing 1⊕3⊕3′⊕4⊕5 with a native central 1, but exactly 10 A5-invariant subalgebras. The native face algebra so(8) contains no A5-stable su(3) at all, so colour has no A5-equivariant home on the hidden 8

- Problem: P4.3 (P4 acceptance (b)). Native operator set: the Q101 face Hodge operator W, with the oriented vertex pentagons and pentagrams on the 20 faces.
- Lane: s4
- Type: CLASSIFICATION (with a THEOREM on uniqueness and OBSTRUCTION corollaries 4 and 5)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: established (Lead, 2026-12-06 08:20 UTC: team CI pass, 6 passing runs incl. run 47626435003, + AGREE; recorded in `claude_team/STATE.md`). Prior state: agreed (Lead review, 2026-12-06: independent re-derivation, check `lead.review_s4_face_hodge`; four nits, no statement change; see `REVIEW.md`)
- Executed: sandbox 2026-12-04 (exit 0, 1.5 s; 2158 assertions in 67 named checks; also through `team_ci.py run --only`, pass, 1.50 s); team CI: pending (see the lane notebook)
- Check: `s4.face_hodge_complex_structure`

## Statement

**Native objects.** All are rebuilt exactly with `cathedral_engine.geometry`: vertices in ℚ(√5), the 20 faces, all 120 elements
of I_h acting on faces by permutation, and Ph, P3, P5 and the face Laplacian L as exact rationals.

- **W** is defined as in Q101 (`research_archive/2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py`):
  W[i,j] = sign(Σ_{k ∈ f_i ∩ f_j} v_k·(c_i × c_j)), with c_f = Σ_{k∈f} v_k.
- **O1_k, O2_k.** For each vertex k there are two oriented circulations on the five faces around k:
  - the pentagon O1_k, on edge-adjacent pairs;
  - the pentagram O2_k, on pairs that share only k.
  Both use the same sign rule, sign(v_k·(c_i × c_j)).
- **The hidden 8** is im Ph = 4₃ ⊕ 4₅. As an A5-module it is two copies of the real 4.

**Theorem 1: the complex structure is forced (exact).**

1. W is an integer matrix with these properties:
   - Wᵀ = −W, W² = −15 Ph, LW + WL = 8W and W = Ph W Ph.
   - P3 W = W P5, so W exchanges 4₃ and 4₅.
   - Each row has exactly 6 nonzero entries, all at faces that share a single vertex. On edge-adjacent pairs the two vertex
     terms cancel exactly.
   - **W = Σ_k O2_k**: W is the sum of the 12 oriented vertex pentagrams. By contrast, Σ_k O1_k = 0.
2. Π_g W Π_gᵀ = det(g)·W for all 120 g ∈ I_h. So W is A5-invariant and odd under the inversion and under every improper
   element. The families {O1_k} and {O2_k} are permuted the same way: Π_g O_k Π_gᵀ = det(g)·O_{g k}.
3. **End_A5(hidden 8) = span{Ph, H, S, W}** (dimension 4), with H = P3 − P5 and S = WH. These satisfy:
   - H² = Ph, S² = 15 Ph and W² = −15 Ph;
   - H, S and W pairwise anticommute (split quaternions, ≅ M₂(ℝ));
   - H and S are symmetric, and W is antisymmetric.

   Consequences:
   - The A5-equivariant complex structures on the hidden 8 are exactly aH + bS/√15 + cW/√15 with c² = 1 + a² + b². This
     is a two-sheeted hyperboloid.
   - **The orthogonal ones are exactly ±J, J = W/√15.**
   - The antisymmetric A5-commutant is the line ℝW.
4. End_{I_h}(hidden 8) = span{P3, P5} ≅ ℝ ⊕ ℝ, because 4₃ and 4₅ have opposite parity. So **no I_h-equivariant complex
   structure exists** on the hidden 8, orthogonal or not. Every improper element of I_h is J-antilinear (it anticommutes
   with J).

So the complex structure that Q161da *declared* is forced by A5 and orthogonality, up to its sign. The sign is the
orientation of ℝ³, an I_h-odd (pseudoscalar) choice.

**Classification 2: the centraliser (exact).** Let 𝔲 = {X ∈ so(hidden 8) : [X, J] = 0}.

1. dim 𝔲 = 16, its centre is exactly ℝJ, and dim [𝔲,𝔲] = 15. The trace form is negative definite on 𝔲, so 𝔲 is compact.
   Being the centraliser of an orthogonal complex structure on ℝ⁸, 𝔲 ≅ u(4) and [𝔲,𝔲] ≅ su(4) (standard fact; the
   dimensions, centre and compactness above are executed).
2. The A5 character of 𝔲 on the classes (1, 2, 3, 5A, 5B) is (16, 0, 1, 1, 1). So **𝔲 = 1 ⊕ 3 ⊕ 3′ ⊕ 4 ⊕ 5**,
   multiplicity-free. This is exactly the Q23 registry typing of End(4) (1_Y, 3_W, (3′⊕5)_C, 4_g), and here the **1 is
   the native J, central**. For comparison, so(hidden 8) = 1 ⊕ 3·3 ⊕ 3·3′ ⊕ 4 ⊕ 5.
3. **Exactly 10 of the 32 A5-invariant subspaces of 𝔲 are subalgebras:** 0, 1, 3, 3′, 1⊕3, 1⊕3′, 3⊕3′, 1⊕3⊕3′,
   su(4) = 3⊕3′⊕4⊕5, and 𝔲.
   - [3,3′] = 0, so 1⊕3 ≅ u(1)⊕su(2) and 1⊕3⊕3′ ≅ u(1)⊕su(2)⊕su(2) are A5-stable, with the native J as the u(1).
   - The colour-typed 3′⊕5 is not closed. Its Lie closure is su(4) (so is that of 3⊕5), and the 5 alone generates su(4).
4. **Obstruction.** No A5-stable subalgebra of 𝔲 has dimension 8 or 12. So 𝔲 contains no A5-stable su(3) and no A5-stable
   u(1)⊕su(2)⊕su(3), with any typing.

**Generation 3: the native face operators on the hidden 8 (exact).**

1. The compressions Ph O1_k Ph span 11 dimensions, and the compressions Ph O2_k Ph span 12. None of them commutes with J
   (their sum Σ_k Ph O2_k Ph = W does). The Lie algebra generated by either family, or by both, is **all of
   so(hidden 8) ≅ so(8)** (dim 28). So the native face algebra is not J-linear, and it is not u(4).
2. Their J-linear parts (X − JXJ)/2 lie in 𝔲:
   - For the pentagons they span exactly 3⊕3′⊕5 (11 dimensions: no 1, no 4) and generate **su(4) = [𝔲,𝔲]**. The 4
     appears only in brackets.
   - For the pentagrams, which contain J, they generate **all of 𝔲 = u(4)**.

**Corollary 4: obstruction in the whole native face algebra (proof from executed checks D10, B1 and D24).**
so(hidden 8) contains no A5-stable subalgebra 𝔥 ≅ u(1)⊕su(2)⊕su(3), with any typing.
- The centre of such an 𝔥 is a 1-dimensional A5-stable line.
- A5 is perfect, so it acts trivially on that line.
- The A5-fixed subspace of so(hidden 8) is ℝJ: the multiplicity of 1 is 1 (D10), and J is fixed (B1). So the centre is ℝJ.
- Then 𝔥 lies in the centraliser 𝔲 of J, and 𝔥 is 12-dimensional. D24 excludes that.

**Corollary 5: no A5-stable su(3) in so(hidden 8) (proof from executed checks F1–F6, D10, D20, C8).**
so(hidden 8), the whole Lie algebra the native face operators generate (Generation 3), contains no A5-stable subalgebra
isomorphic to su(3), with any typing. Corollary 4 follows again: the su(3) ideal of a u(1)⊕su(2)⊕su(3) is characteristic.

Answer to the binary question of the LEAD DIRECTIVE:
- **Yes**: J = W/√15 is an A5-equivariant complex structure, and the unique orthogonal one up to sign.
- **No**: the algebra the compressed face operators generate is so(8), not the centraliser u(4).
- Projecting the generators to their J-linear parts gives u(4) (pentagrams) and su(4) (pentagons) exactly.

## Proof / construction

**Coordinates.** Let B be the 8 pivot columns of Ph and Gm = BᵀB. Every operator supported on the hidden 8 is X = B m Bᵀ
for a unique m. Under this correspondence:
- X is antisymmetric if and only if m is;
- products become XY ↔ m Gm n, so the bracket is [m, n]_G = m Gm n − n Gm m;
- symmetries act by Π_g X Π_gᵀ ↔ r_g m r_gᵀ, with r_g = Gm⁻¹ Bᵀ Π_g B (C2 checks that Π_g B = B r_g);
- the trace form is tr(XY) = tr(m Gm n Gm).

For an operator not supported on the hidden 8, the same formula gives its compression Ph X Ph. All of this is exact over ℚ
(python-flint `fmpq_mat`). The orientation signs are exact signs in ℚ(√5) (`cathedral_engine.fields.Q5`).

**Theorem 1.**
- Items 1–2 are direct exact identities (checks A1–A10, B1–B2).
- For item 3, the commutant is the exact nullspace of the 3840 × 64 system r_g m r_gᵀ = m over all 60 rotations (C3).
  The relations are checked exactly (C7, C8). The parametrisation follows from those relations: (d·1 + aH + bS′ + cJ)² =
  −1 forces d = 0 and a² + b² − c² = −1, where S′ = S/√15. Such an element is antisymmetric if and only if a = b = 0.
- An orthogonal J with J² = −1 satisfies Jᵀ = J⁻¹ = −J. It therefore lies in the antisymmetric commutant ℝW (C4), and
  J² = −Ph forces J = ±W/√15 (C6).
- For item 4 (C5, C9), the 120-element commutant is span{P3, P5}. That algebra is commutative and split, so j² = −1 has no
  solution in it.

**Classification 2.**
- 𝔲 is the exact kernel of ad_W on so(hidden 8) (D1). Its centre is ℝJ (D4), the derived algebra is 15-dimensional (D5),
  and every leading principal minor of −tr(XY) is positive (D6).
- The A5 action on 𝔲 has a rational class-function character (D7–D9). The rational isotypic projectors p_1, p_(3+3′), p_4
  and p_5 have ranks 1, 6, 4, 5 (D12, D13).
- The 3/3′ split is not defined over ℚ. It is controlled by the central element z = Σ_{5A} g − Σ_{5B} g, which satisfies
  z² = 80 p_(3+3′) and kills 1, 4 and 5 (D14). z acts as +4√5 on 3, the geometric type (χ₃(5A) = φ), and as −4√5 on 3′.
- Two exact rational identities on 3⊕3′:
  - (I1) [zx, y] = [x, zy]. This gives [3,3′] = 0: for x ∈ 3 and y ∈ 3′ the two sides are √80[x,y] and −√80[x,y].
  - (I2) z[zx, y] = 80[x, y]. This gives [3,3] ⊂ 3, [3′,3′] ⊂ 3′, and the closure of 3⊕3′.
- Brackets never have a 1-component (D17), and J is central (D16).
- These give the upper bounds on bracket supports. The 10 listed subspaces are closed.
- The lower bounds come from exact rational nonzero witnesses (D20):
  - p_(3+3′)[4,4] ≠ 0 and p_(3+3′)[5,5] ≠ 0;
  - p_5[3⊕3′, 4] ≠ 0 and p_4[3⊕3′, 5] ≠ 0.
- **Galois argument.** A5 acts by rational matrices, so Galois conjugation √5 ↦ −√5 maps 3 to 3′ and fixes every rational
  vector. Consequences:
  - A nonzero rational v ∈ 3⊕3′ has nonzero 3- and 3′-components. If v₊ = 0, then zv = −√80·v with zv and v rational,
    which forces v = 0.
  - p_5[x₊, y] = 0 if and only if p_5[x₋, y] = 0 for rational y ∈ 4, since one is the conjugate of the other. Likewise for
    p_4 with y ∈ 5.

  So [4,4] and [5,5] have nonzero 3- and 3′-parts, [3,4] and [3′,4] have 5-parts, and [3,5] and [3′,5] have 4-parts.
- With these bounds, each of the 32 subspaces is decided exactly once: closed by the upper bounds, or opened by a witness
  (D21). Exactly 10 are closed (D22, D23), and none has dimension 8 or 12 (D24).
- The colour closure 3′⊕5 → +3 (from [5,5]) → +4 (from [3,5]) is su(4) (D25). It is confirmed by exact rational closures:
  Lie(5) has dimension 15 (D26), and 3⊕3′ has dimension 6 (D27).

**Corollary 5.**

*Executed ingredients:*
- F1: 3⊕3′ ⊂ 𝔲 commutes with H and S.
- F2: 1⊕4⊕5 ⊂ 𝔲 anticommutes with H and S.
- F3, F4: so(hidden 8) = (3⊕3′)·span{1, H, S′} ⊕ (1⊕4⊕5), where S′ = S/√15. The first summand has dimension 18, and the
  product map (3⊕3′) ⊗ span{1, H, S′} → so(8) is injective. So the 3′-isotypic part is 3′·span{1, H, S′}.
- F5: the unique 1, 4 and 5 of so(hidden 8) lie in 𝔲.
- F6: [3′,3′] = 3′ ≠ 0.
- C8: H² = S′² = 1, HS′ = −S′H.
- D20 with the Galois argument: [3′,5] has a nonzero 4-part.

In the model hidden 8 = ℝ⁴ ⊗ ℝ², these say J = 1⊗j, H = 1⊗σ_z, S′ = 1⊗jσ_z, 3⊕3′ = Λ²ℝ⁴⊗1 and 1⊕4⊕5 = Sym²ℝ⁴⊗j.

*Proof.*
1. **Typing.** A5 acts on an A5-stable 𝔥 ≅ su(3) by automorphisms. A5 is perfect, so the image lies in Int = PSU(3).
   H²(A5; ℤ₃) = 0 (the Schur multiplier is ℤ₂), so the action lifts to A5 → SU(3). That lift is 3, 3′ or trivial, so 𝔥 is
   typed 3⊕5, 3′⊕5 or 8·1.
2. **The trivial type is impossible.** The A5-fixed part of so(8) is ℝJ (D10, B1).
3. **The 3′⊕5 type.**
   - By F4 and Schur, the 3′-part of 𝔥 is 3′·s for one fixed s = α + βH + γS′ ≠ 0, and its 5-part is the unique 5 ⊂ 𝔲
     (F5).
   - For A ∈ 3′ and B ∈ 5, F1 and F2 give [As, B] = α[A,B] − {A,B}t, with t = βH + γS′.
   - {A,B} is symmetric, commutes with J and anticommutes with H and S′. In the model it is Y⊗j with Y ∈ Λ²ℝ⁴, so {A,B}t
     lies in (3⊕3′)·span{H, S′} and has no 4-part.
   - The 4-part of [As, B] is therefore α[A,B]₄. 𝔥 has no 4, and some [A,B]₄ ≠ 0 (D20), so α = 0.
   - Then s² = (β² + γ²)·1 (C8), so [As, A′s] = (β² + γ²)[A,A′] ∈ 3′·1. The product map is injective (F4), so
     3′·1 ∩ 𝔥 = 0. Closure then forces [3′,3′] = 0, contradicting F6.
4. **The 3⊕5 type** is identical, with 3 in place of 3′.

∎ The group-theory step (1) and the model identification are proof, not executed.

**Generation 3.**
- Exact rational Lie closures under [·,·]_G give dimension 28. The structural upper bound is dim so(8) = 28 (E1–E3).
- The J-linear parts are (m − W m W/15)/2 in the twisted product, which is rational. Their membership in 𝔲 (E4), their
  closures (E5, E6) and the isotypic content of the pentagon span (E5b, E5c) are all checked exactly.

## Scope (the hypotheses this holds under)

- A5 means the 60 rotations of the icosahedron, acting on the 20 faces by permutation. I_h means all 120 symmetries, with the
  improper ones acting with sign det(g) on oriented operators.
- "Orthogonal" refers to the standard inner product on the face space ℝ²⁰, the one for which Ph, P3 and P5 are orthogonal
  projectors. Non-orthogonal A5-equivariant complex structures exist: they form the hyperboloid of Theorem 1.3.
- 𝔲 is the centraliser of J inside so(hidden 8), the orthogonal convention. Abstract A5-equivariant brackets on the
  12-dimensional carrier are P4.2 (`s4.a5_brackets_jacobi`). The registry su(3) exists there, but not as a subalgebra of 𝔲
  or of so(hidden 8) together with a u(1).
- Corollaries 4 and 5 concern A5-stable subalgebras of so(hidden 8), the orthogonal convention on the hidden 8 with the
  face inner product. They say nothing about:
  - su(3)s that are not A5-stable (A5-equivariance is the P4 requirement);
  - unitary or u(8)-type conventions on the complexified hidden 8 beyond 𝔲;
  - larger carriers (the 20-dimensional face space, H64 via U_h, the Q55 2I/Hopf carrier).
- 𝔲 ≅ u(4) and [𝔲,𝔲] ≅ su(4) use the standard fact that the centraliser of an orthogonal complex structure on ℝ²ⁿ is u(n).
  The executed checks (dimensions 16 and 15, centre ℝJ, negative-definite trace form) are consistent with it. No root
  system was computed.
- Native operator sets covered: W, the 12 vertex pentagons O1_k and the 12 vertex pentagrams O2_k, compressed to the hidden
  8. Not covered: U_h-transported H64 operators, the 2I/Hopf operators of Q55, and the 24-clock.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `research_archive/2026-11-14_q101_moving_arf/MOVING_ARF_DERIVATION.py` (Q101) | defines W; checks Wᵀ = −W, W² = −15Ph, LW + WL = 8W | archived construction | yes (archive, sympy) |
| `research_archive/2026-11-21_q161_hidden_complex_chiral_bridge/` (Q161da) | uses J = W/√15 as a **declared** premise; A = √(2/3)T(P3 − iJP5) | THEOREM (conditional source typing) | yes (archive, float) |
| RESEARCH_LOG 2026-11-11, Q53 (Claude) | End_A5(4₃⊕4₅) dim 4; Hom_A5(4₃,4₅) dim 1; R-odd quadratic source | THEOREM | yes (archive) |
| RESEARCH_LOG 2026-11-13 "next question" | asks whether W gives a canonical A5-equivariant complex structure | open question, answered here | — |
| `claude_team/results/2026-12-04_s4_gl4_colour_closure/` (P4.1) | gl(4,ℝ): 10 of 32 invariant subspaces closed; colour 3′⊕5 not closed | established (CI + AGREE) | team CI |
| `claude_team/results/2026-12-04_s4_face_circulation_lie_algebras/` (P4.3, vertex O_f) | so(U) on vertex levels; Λ²(vertex space) has no 1, so no centre | review pending | team CI |
| `claude_team/results/2026-12-04_s3_channel_resolved_susceptibility/hidden8.py` | exact hidden-8 build (Ph, P3, P5 from `geometry.icosahedron()`) | review pending | team CI |

Note on the LEAD DIRECTIVE ("import, don't rebuild"):
- `hidden8.py` takes Ph, P3 and P5 from the same `geometry.icosahedron()` call used here, so nothing is rebuilt twice.
- Its key `"W"` is the 64 × 64 **Walsh** matrix, not the face Hodge operator.
- The face W is therefore built here, from the Q101 formula, in exact ℚ(√5).

No fitted constants or measured values are used. δ⋆ and δ_cl do not enter.

## What stays open

- **Colour on a larger native carrier.** Corollary 5 closes colour on the hidden 8. What remains: an A5-stable su(3) in
  so(20) on the whole face space (typed 1+3+3′+4+4+5, so the 4 has multiplicity 2), or on H64 = 4·(1+3+3′+4+5). The
  structural lever should be the same as here: the 4-part of [3,5] has to be cancelled by a multiplicity space.
- **The sign of J.** J is I_h-odd, so its sign is a chirality (orientation) choice, which no rotation-invariant principle
  fixes.
- **The 4_g.** Inside 𝔲 the 4 is the i·Sym²₀ part that appears only in brackets [3⊕3′, 5] (E5c). Its coupling is P4.4.
- **Other native sets for P4(b):** the U_h-transported operators on H64, and the Q55 2I/Hopf operators.

## Final comparison (measured values, if any; never used upstream)

None. This is a structural result, and no measured value enters or is compared.
