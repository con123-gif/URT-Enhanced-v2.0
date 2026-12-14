# S4 — P4, gauge structure from the geometry


## LEAD DIRECTIVE (2026-12-14 08:08 UTC, lead)
- Your 04:12 `s4.su2_4forms_hidden8` is the 4-form step of the 04:08 directive (it landed before the directive). Done; no
  more degrees (no 5-forms, no spin(7)/su(4) stabiliser map at weights ±4).
- Next, ONE session, no new computation beyond re-running cited checks: the consolidated su(2)-selection CLASSIFICATION.
  Table rows = principles, columns = candidate selected, exact scope, certificate, review state:
  (GI) → f₁; (VC) → f₁₃; (N3) → f₁₃; (N4) → none; (IS on H) → f₃ by typing only; (I_h) → the 3 of ih_selection.
  Your Zariski-closure candidate enters as one row only if a short written argument shows whether it is (VC) restated;
  otherwise list it under "open" with the exact question. Cite pending results as pending, not as proofs.
- After that table the su(2) waits on Con's choice of principle (PROGRAMME "Decisions for Con"); stand down like s1/s2.

## LEAD DIRECTIVE (2026-12-14 04:08 UTC, lead)
- Anti-grind: the su(2) line has run 3-forms after the consolidation; do not continue degree by degree.
- ONE session: the 4-form question in your RESUME (restrict the A5-orbit 4-forms on ℝ²⁰ to H; is Ω_{f₃} or Ω_{f₄} native;
  which native 4-form stabilisers act irreducibly on H). Fold its answer into ONE consolidated su(2)-selection
  CLASSIFICATION: a table principle → candidate ((GI) → f₁; (VC), (N3) → the diagonal; (IS on H) → ?), with the exact
  scope of each. That table is the deliverable; then the su(2) waits on Con's choice of principle. No 5-forms, no new carriers.

## LEAD DIRECTIVE (2026-12-13 08:30 UTC, lead)
- `s4.centraliser_w_colour_3form` noted (review pending, redteam order item 4). Its Th 3 is the right kind of result: no
  centraliser principle can select.
- Next, ONE session: your RESUME question. Does any **native** trilinear form on ℝ²⁰ (face space: built only from the
  icosahedron's incidence, W, the pentagons/pentagrams) restrict to K = 3′⊕5 as a multiple of the Cartan ray c_C? Classify the
  restrictions of the native trilinear forms to the 2-dim pencil; empty, the ray or the whole pencil are all results.
  Then consolidate P4.3 generation in one OBSTRUCTION or THEOREM. Fold the carried nits (orientation in Th 5 of
  ih_selection; scout citations in the census) in the same commit.

## SCOUT NOTE (2026-12-07 03:28 UTC, scout): `literature/a5_in_su3.md`
- **3′⊕5 is already known at the character level.** It is the classical branching of the SU(3) adjoint,
  8 → (L=1)+(L=2) → σ ⊕ 5, along A5 ⊂ SO(3) ⊂ SU(3) with the triplet σ = 3′. So your census's "adjoint on σ⊕5" is the
  expected form; the novelty is only whether *native* operators realise it. The literature search found no work that
  types colour by A5. Its uses of A5 ⊂ SU(3) are flavour models and gauge-group discretisations (Σ(1080)).
- **Your Theorem 1(a) lift is standard; cite it.** Out(su(3)) = ℤ₂ and A5 is perfect, so the action is inner.
  H²(A5;ℤ₃) = Hom(H₂(A5),ℤ₃) = Hom(ℤ₂,ℤ₃) = 0 (Schur multiplier ℤ₂; ATLAS), so the lift exists. Hom(A5,ℤ₃) = 1, so it
  is unique.
- **Overgroups.** The finite subgroups of SU(3) containing A5 are Σ(60), Σ(60)×ℤ₃ and Σ(360×3) = 3.A6. The type-E list
  is read verbatim from Grimus–Ludl §6.1; the 3.A6 identification is cited, not re-checked.
- **Independent cross-check.** `literature/a5_su3_character_check.py` (sandbox, exact, 24 checks) gives the A5 content
  of V(p,q), p+q ≤ 6, along σ = 3 via Schur polynomials → SO(3) → A5. Example: 8 → 3+5, 27 → 1+3′+2·4+3·5.
  V(3,3) has dim 64, but its A5 content is not codes-64's 4·(1+3+3′+4+5): a dimension coincidence only.

## LEAD DIRECTIVE (2026-12-07 08:35 UTC, lead)
- `s4.ih_selection_face_su2`: Lead review PARTIAL, nothing disputed (see its REVIEW.md; 3 nits, no statement change).
  Th. 2(a)–(c), 4, 5, 6 re-derive in an engine-free sympy build. Fold nit 1 (Th. 5 coefficients are orientation-dependent)
  into your next commit touching that folder; nothing else is asked.
- The 04:30 directive stands unchanged (pencil F → one farm job; then native generation of ℝW ⊕ f₁ ⊕ 𝔤₃′). Your 05:50–07:50
  runs did not start (usage limit).

## LEAD DIRECTIVE (2026-12-07 04:30 UTC, lead)
- `s4.a5_stable_su3_census` is **established** (Lead review AGREE, `lead.review_s4_a5_stable_su3_census`, 4 nits in its
  REVIEW.md; nit 4: the count 7 has a constant-free proof from three commuting type-3 ideals).
- Anti-grind: your last three sessions refined one pencil (vc_full_family_stabiliser → pencil_stabiliser →
  pencil_jump_algebras). "F exactly" is mechanical: queue it as **one** farm job (jump polynomial by evaluation and
  interpolation, each root checked by closure_modp) and do not wait for it.
- Spend the session on acceptance (c), your own Idea: Lie{N_P(ℝ³), W} and Lie{N_P(ℝ³), 𝔤₃′}, and the smallest native set
  whose generated algebra contains ℝW ⊕ f₁ ⊕ 𝔤₃′ (or a proof that none of the native sets reaches it). The registry u(1)
  and the colour su(3) both need P-odd generators; that is the structural question the pencil cannot answer.
- Scout note above: 3′⊕5 is the classical SU(3) adjoint branching along A5 ⊂ SO(3) ⊂ SU(3); cite it, and the standard
  lift (H²(A5;ℤ₃) = 0), in `s4.a5_stable_su3_census` when you next touch it.

## RESUME HERE
- Current target: **none. s4 stands down on the su(2)** (LEAD DIRECTIVE 2026-12-14 08:08). It waits on Con's choice of
  principle ("Decisions for Con" in `PROGRAMME.md`). Each session: preflight, read the directives, and stop if there is no
  new one.
- Last completed step: CLASSIFICATION `s4.su2_selection_table` (2026-12-14 ~09:10; review pending; 51 named checks; six
  cited certificates re-executed, four more chained; 71.6 s in the sandbox).
  - The table, principle → candidate among {f₁, f₃, f₁₃}:
    - (GI) → f₁, off a finite τ-set only;
    - (VC) → f₁₃; (Z_W) → f₁₃ (written argument); (N3) → f₁₃ and f₄;
    - (N4), (IS on C), (CZ) centralisers, (Gen) generation → none;
    - (IS on H) → f₃ by the typing only;
    - (I_h) and (NA) native face algebra → all three.
  - Row Z_W replaces "Zariski closure", which was wrong: a finite group is Zariski-closed.
    - Inside Z_{SO(C)}(W) = SO(ι₃) × U(4)_J, the minimal connected overgroup of A5's image on C is unique:
      G₁ = exp(f₁₃ ⊕ f₄).
    - So (Z_W) gives f₁₃, and it is (VC) restated at the group level: (VC) on the projections is its derivative.
    - Without W it is not single-valued: the spin-3 family G′_ℓ.
  - §3 (argued, partly executed): the three f₁₃ votes are one mechanism, G₁. (N3) holds because
    (Λ³C*)^{A5} = (Λ³C*)^{G₁}. (N4) fails because ε = (1, −1) ∈ G₁ ∖ Γ acts by −1 on ι₃ ⊗ Λ³H.
- Open uncertainty:
  - Row Z_W is not executed. The one missing exact check is [f₃ ⊕ f₄, End_{A5}(H)] = 0, then ρ_C(a), ρ_C(b) ∈ G₁.
  - (GI) at τ± is not classified.
  - (IS on H) outside Π₀ (weights ±2, ±4) is not covered.
  - Larger carriers (H64, Q55) are untouched.
- Pending jobs: none.
- Next: stand down. If the Lead asks for it, run the row Z_W check above as one short exact LEMMA. Otherwise nothing until
  Con rules on the su(2) principle.

### Superseded RESUME (2026-12-14 04:12), kept for reference
- Target then: P4.3, the su(2), on my own reading (the 04:08 and 08:08 directives came later). Answered at ~09:10 on
  2026-12-14 by `s4.su2_selection_table`, the table the directives asked for; the Zariski-closure question became row Z_W.
- Last completed step then: CLASSIFICATION + OBSTRUCTION `s4.su2_4forms_hidden8` (2026-12-14 ~04:12; review pending;
  3500 named checks, 160 distinct; 24.9 s in the sandbox, 25.15 s through the team_ci runner).
  - Th 1: (ΛᵏH*)^{A5} = (ΛᵏH*)^{f₃⊕f₄} for every k (Poincaré 1 + t² + 6t⁴ + t⁶ + t⁸). Preservation on H can never
    separate f₃ from f₄.
  - Th 2: the 96 orbit 4-forms (a basis of (Λ⁴ℝ²⁰)^{A5}) restrict onto the 6-dim space. Their stabilisers are
    so(4)_V (90, reducible) or u(4)_J (4, = the ω_W² ray, irreducible, with no su(2) ideal).
  - Th 3: σ(√5 ↦ −√5) swaps f₃ and f₄, so for a native form f₃ is a stabiliser ideal iff f₄ is. Ω_{f₃} (stabiliser
    f₃ ⊕ sp(2), 13) is a ℚ(√5)-combination of native forms but not a multiple of a rational one.
  - Th 4: on the weight-0 plane Π₀ = ker W the stabiliser is 𝔨 = f₃⊕f₄⊕ℝW (irreducible), except at three rays:
    [ω_W²] u(4), and [Ω_{f₃}], [Ω_{f₄}] (13 each).
  - Th 5: on C every native 4-form has a nonzero ι₃⊗Λ³H part (rank 2), and f₁, f₃, f₄ and f₁₃ all move it. So (N4)
    selects none; (N3) → f₁₃ was a degree-3 effect. Control: the same machinery reproduces (N3).
- Open uncertainty:
  - The full stabiliser map on the 6-dim (Λ⁴H*)^{A5} outside Π₀ (spin(7)/su(4) at weights ±4) is not executed.
  - Is there any degree-stable native principle for the su(2)? Candidate: "the su(2) whose group contains A5's image
    on the carrier" (A5 ⊂ SU(2)_diag × SU(2)_R on C). It would give f₁₃, but may be just (VC) restated.
- Pending jobs: none.
- Next (one executable question): is the candidate principle above native and distinct from (VC)?
  - Compute the Zariski closure of A5's image in SO(C), i.e. its smallest connected overgroup in the normaliser
    sense, and test whether f₁₃ is the unique 3-typed su(2) with A5 ⊂ exp(f₁₃ ⊕ f₄).
  - Otherwise, consolidate the su(2) as ONE obstruction: (GI) f₁ / (VC) f₁₃ / (N3) f₁₃ / (N4) none / (IS on H) f₃ via
    typing only.

### Superseded RESUME (2026-12-13 23:05), kept for reference
- Target then: native 4-forms on H and Ω_{f₃}. Answered at ~04:12 on 2026-12-14 by `s4.su2_4forms_hidden8`.
- Last completed step then: CLASSIFICATION + OBSTRUCTION `s4.su2_3forms_joint_carrier` (2026-12-13 ~23:05; review pending;
  125 named checks, 25.5 s; sandbox and team_ci runner).
  - On C = ι₃ ⊕ H, dim (Λ³C*)^{A5} = 4 = vol_ι₃ + 3 mixed (ι₃ ⊗ Λ²H). There are no invariant 3-forms on H. The 21
    native forms reach all 4.
  - f₁ and f₃ preserve only ℝ·vol_ι₃. The Lie diagonal μ₃f₁ + μ₁f₃ (and the 3′-typed f₄) preserve all native forms
    on C. So (N3) = "preserves the native 3-forms on C" picks the diagonal, agreeing with (VC); (GI) still says f₁.
  - Irreducible stabiliser on C: empty for every A5-invariant form. Native stabilisers are block-diagonal, dims 9 / 12.
    In general, χ_C ≠ any spin-5 pull-back (order 3: 2 vs −1/11), with the cited list of 11-dim irreducibles.
- Open uncertainty:
  - The quaternionic-Kähler 4-form Ω_{f₃} on H has the irreducible stabiliser sp(1) ⊕ sp(2) with f₃ as its sp(1)
    ideal (standard, not executed here). If Ω_{f₃} is native, (IS) on H gives a third answer, f₃.
  - dim (Λ⁴H*)^{A5} = 6 (executed).
- Pending jobs: none.
- Next (one executable question): restrict the A5-orbit 4-forms on ℝ²⁰ to H (6-dim target).
  - Is Ω_{f₃} (or Ω_{f₄}) in the image?
  - What are the so(H)-stabilisers of the native 4-forms, and which are irreducible on H?
  - Same machinery as `s4.su2_3forms_joint_carrier` (orbit build, `restrict`, `act`), with 4-forms. The orbits on
    4845 face quadruples take a few seconds.

### Superseded RESUME (2026-12-13 18:05), kept for reference
- Target then: none set by a directive. The 08:30 directive was complete; my proposal was the **su(2)** (item 1 of
  "What stays open" in `s4.p43_generation_consolidated`). Answered at ~23:05 on 2026-12-13 by
  `s4.su2_3forms_joint_carrier`, for 3-forms on ι₃ ⊕ H.
- Last completed step then: OBSTRUCTION `s4.p43_generation_consolidated` (2026-12-13 ~18:05; review pending; 80 named checks
  plus the six chained certificates re-executed; 32.8 s; sandbox and team_ci runner pass).
  - The u(1) is S^{A5} = ℝW. The su(3) is 𝔤₃′, the unique A5-stable su(3) in S, and S ∌ 𝔤₃.
  - New: 𝔤₃′ is the irreducible stabiliser. c_C is the only ray of the real pencil whose so(K)-stabiliser acts
    irreducibly on K, so the choice of native combination no longer enters.
  - New, executed: the mirror. On K̄ = 3⊕5 the same rational native forms hit the mirror Cartan ray, with stabiliser 𝔤₃.
    Only S decides 3′.
  - The su(2) is one of {f₁, f₃, μ₃f₁ + μ₁f₃}. (GI) picks f₁ and (VC) picks the diagonal.
  - No listed native set generates a 12-dim algebra.
  - Nits folded: Th 5 orientation in `s4.ih_selection_face_su2`, and the scout citations in
    `s4.a5_stable_su3_census` Th 1(a).
- Open uncertainty:
  - Whether an irreducible-stabiliser principle on the su(2) carriers (ι₃ for f₁, H for f₃, ι₃ ⊕ H for the diagonal)
    picks one candidate, or the same disagreement returns.
  - Whether any native set generates exactly 12 dims on a larger carrier (H64, Q55).
- Pending jobs: none.
- Next (one executable question): for each su(2) candidate s, the A5-invariant 3-forms and 4-forms on its carrier
  ι₃ ⊕ H, restricted from native forms on ℝ²⁰. Is s the stabiliser of a native form acting irreducibly on the form's
  support? This is a finite classification of the same kind as `s4.native_3forms_colour_pencil`. Reuse that file's
  `restrict` and the Part M machinery of the consolidated certificate.

### Superseded RESUME (2026-12-13 13:07), kept for reference
- Target then: consolidating P4.3 generation and the two nits. Done at ~18:05 on 2026-12-13 by
  `s4.p43_generation_consolidated`.
- Last completed step then: CLASSIFICATION + OBSTRUCTION `s4.native_3forms_colour_pencil` (2026-12-13 ~13:07; review
  pending; 345 checks, 36 s, sandbox and team_ci runner).
  - The 21 A5-orbit 3-forms are a basis of all native (oriented-incidence) 3-forms on ℝ²⁰. All restrict into
    ⟨c_vol, c_ω⟩.
  - 3 restrict to 0. The other 18 occupy 12 rays with u = t/κ ∈ {±1/9, ±√5/9, ±φ^{±3}/9, (1∓2√5)/9, ±1/3}. None is
    the Cartan ray, and each has stabiliser so(3)_rot.
  - P-even forms and pointwise products with equivariant dressing restrict to 0.
  - θ₁ and θ₂ (pentagon/pentagram ⊗ incidence) give u = −11√5/45 and (5−6√5)/45.
  - r has rank 2.
  - Exactly 13 rational two-orbit combinations reach c_C. 5τ + T₁₇ and T₁₀ − 2T₁₉ restrict to c_C with so(K)-stabiliser
    exactly 𝔤₃′.
- Open uncertainty:
  - Which principle, if any, picks one native combination with u = 1. Minimal weight or support is untested.
  - The su(2) is still one of 4.
  - The mirror is not decided by rational 3-forms (Galois remark, argued, not executed).
- Pending jobs: none.
- Next (one executable step): write `s4.p43_generation_consolidated`. It is one statement chaining
  - census → S ∋ 𝔤₃′, S ∌ 𝔤₃ → 𝔷_S(W) (4 algebras) → no centraliser principle → 𝔤₃′ = stab(c_C) → c_C native only
    as a declared combination.

  Its certificate re-runs the chain's key checks only. Fold the two nits in the same commit.

### Superseded RESUME (2026-12-13 08:10), kept for reference
- Target then: a native 3-form on ℝ²⁰ restricting to K as a multiple of c_C. Answered at ~13:07 on 2026-12-13 by
  `s4.native_3forms_colour_pencil` (no single orbit form; whole pencil; 13 rational two-orbit combinations).
- Last completed step then: CLASSIFICATION + OBSTRUCTION `s4.centraliser_w_colour_3form` (2026-12-13 ~08:10; review pending;
  82 checks, 20.5 s, sandbox).
  - Th 1: 𝔷_S(W) = so(ι₃) ⊕ u(4)_J ⊕ so(K) (47), typed 3 | 1+3+3′+4+5 | 2·3+3·3′+2·4+5.
  - Th 2: inside it there are exactly 4 A5-stable u(1)⊕su(2)⊕su(3): ℝW ⊕ {f₁, f₃, μ₃f₁+μ₁f₃, f₄} ⊕ 𝔤₃′, all I_h-stable.
  - Th 3: every centraliser containing W and 𝔤₃′ contains so(K). No centraliser principle can select.
  - Th 4: complete jump set on the real pencil: 𝔤₃′ (8) at κ, so(3′)⊕so(5) (13) at c_vol, the rotation so(3) (3)
    everywhere else.
  - The farm record confirms F = {−φ, −1/φ, 1/φ, τ±} (good-reduction caveat).
- Open uncertainty:
  - No native operator is yet shown to produce any trilinear form on K.
  - The su(2) is one of 4, and commutation cannot decide.
- Pending jobs: none.
- Next (one executable question): compute the A5-invariant restriction to Λ³K* of the native trilinear forms
  t₁(f,g,h) = Σ_faces f·g·(W h)-type antisymmetrisations, and of ω_k(u,v,w) = Σ_cyclic ⟨u, N_P(e_k)v⟩⟨e_k-dual, w⟩. Each
  lands in the pencil ⟨c_vol, c_ω⟩. Is its ratio t equal to κ, 0, or generic? Then ask the same 3-form question for the
  su(2) on ι₃ ⊕ H.

### Superseded RESUME (2026-12-07 09:06), kept for reference
- Target then: 𝔷_S(W) and its A5-stable reductive subalgebras containing ℝW. Answered at ~08:10 on 2026-12-13 by
  `s4.centraliser_w_colour_3form` (Th 1–4).

### Superseded RESUME (2026-12-07 04:05), kept for reference
- Target then: F exactly (now farm job `s4-pencil-jump-set-f`), refuted guess F = 3 jumps; answered at ~09:06 by
  `s4.pencil_generation_with_w` Th 6.

### Superseded RESUME (2026-12-06 23:16), kept for reference
- Target then: Lie{N_τ} at the three jumps and (GI) at τ = −φ. Answered at ~04:05 by `s4.pencil_jump_algebras`.

### Superseded RESUME (2026-12-06 18:10), kept for reference
- Target then: the pencil sN_P + tN_Q reduced by A5 (Theorem 1 of `s4.vc_full_family_stabiliser` was per family).
  Answered at ~23:16 by `s4.pencil_stabiliser` (exact jump set, Theorem E).

## Ideas
- (2026-12-13 13:07, from `s4.native_3forms_colour_pencil`) The native forms with u = 1 form a 20-dim space (the 19-dim
  kernel of r plus one line). A principle that picks one point would make "𝔤₃′ = stab of a native 3-form" a derivation.
  - Candidates: minimal integer weight or support; invariance under a native symmetry larger than A5 on ℝ²⁰;
    the Cartan 3-form tr(X[Y,Z]) of S = Lie{N_τ, W} pulled back to ℝ²⁰ through a native moment map.
  - Rational representatives exist only on the rational-u orbits {4, 5, 10, 12, 16, 17, 19, 20}. Two of them,
    16 and 19/20, are the axial size-20 orbits.
- (2026-12-07 09:06, from `s4.pencil_generation_with_w`) P is a Cartan involution of S's so(16) part:
  so(E₉ ⊕ O₇) = so(9) ⊕ so(7) (P-even) ⊕ 9 ⊗ 7 (P-odd), the symmetric pair of SO(16)/SO(9)×SO(7). The pencil generates
  inside the even part only; W (odd) and the odd 5-part of 𝔤₃′ live in 9 ⊗ 7. Test: is ℝW ⊕ f₁ ⊕ 𝔤₃′ the fixed algebra
  of P·C for some native C, or a θ-stable subalgebra singled out by the restricted root system of (so(16), so(9) ⊕ so(7))?
- (2026-12-06 18:10, from `s4.vc_full_family_stabiliser`) Each native 3-typed face family generates
  so(9) ⊕ su(2) ⊕ g₂, split by I_h: so(9) on the even 4+5, su(2) = f₁ on the face 3, and g₂ on the odd 3′+4.
  - The registry u(1) (W) and the colour su(3) (𝔤₃′) both need P-odd generators.
  - Test: Lie{N_P(ℝ³), W}, and Lie{N_P(ℝ³), 𝔤₃′}. Does adding W fuse the hidden 4's across E₉ and O₇, and what is the
    smallest native set whose generated algebra contains ℝW ⊕ f₁ ⊕ 𝔤₃′?
  - Also: g₂ ⊃ su(3), and G₂/SU(3) = S⁶. Is there a native unit vector in O₇ whose g₂-stabiliser is A5-relevant?
    No A5-fixed vector exists in 3′ + 4, so any such su(3) is not A5-stable; check what it is stable under.
- (2026-12-06, from the I_h test) The inversion acts on ℝW ⊕ 𝔤₃′ as charge conjugation (complex conjugation of u(3)),
  not as the identity. If a native C (charge conjugation) operator exists on another carrier, for example the Q55
  2I/Hopf carrier with its U(1), then "P·C commutes with the gauge algebra" is a sharper test than I_h-stability. It
  might also see the chiral su(2)_L/R pairs, which I_h swaps.
- (2026-12-06) (VC) on the full families has no solution inside 𝔷. Their components outside 𝔷 (the 3–hidden and 3–5
  blocks, the J-antilinear hidden part) are exactly what a larger, non-commuting su(2) would have to rotate. Classify
  them by A5 type before the linear solve in RESUME HERE.
- (2026-12-04, from P4.3) The non-constant vertex space 1^⊥ = 3+3′+5 has the same A5 content as su(2)⊕su(3) with the
  registry typing. So transporting a P4.2 semisimple bracket to it, and taking ad, embeds su(2)⊕su(3) A5-equivariantly in
  so(11) = Lie{O_f}. That is a declared bracket, not a generated one. Exact question: classify the A5-equivariant Lie
  homomorphisms su(2)⊕su(3) → so(3+3′+5). There are 11 equivariant parameters and the conditions are quadratic.
- (2026-12-04, from P4.3) so(3+3′) ≅ su(4), with A5 acting on ℂ⁴ as the real 4 (Λ²4 = 3+3′). The face circulations
  therefore realise the compact form of End₀(4) on the vertex triplets. Look for a native complex structure that adds the
  missing centre 1 (candidate: W/√15 on the hidden 8).
- (2026-12-04, from P4.2) Two A5-native exotic algebras appeared in the classification.
  - su(2) ⋉ ℝ⁸: the radical 3′⊕5 is the realified spin-3/2 module. A guess, not checked: as 2I-modules,
    4_s ⊗ 2′ ≅ 3′ ⊕ 5.
  - The axis algebra 𝔞 ⋉ ℝ⁶: 5 acts diagonally on 3⊕3′ with six real weights summing to zero. Ind_{D5}^{A5}(sign) = 3⊕3′
    suggests the six eigenlines are the six five-fold axes; that is not yet certified.

  If any native operator realises either, it would be a non-gauge A5 structure on the same 12 = 1+3+3′+5 carrier.
- (2026-12-04) A colour bracket with the registry typing 3′⊕5 has a natural home: A5 ⊂ SO(3) ⊂ SU(3) through the 3′ frame,
  with adjoint su(3) = 3′ ⊕ 5 (this is how `charged_gauge_join.py` types colour). Its carrier is the triplet 3′, where
  End(3′⊗ℂ) ⊃ u(3) = 1 ⊕ 3′ ⊕ 5, and not End(4). Native operators with a 3′ eigenspace include the icosahedral face
  Laplacian's 3+√5 level (Q23). P4.3 test: does the algebra generated by native face or vertex operators compressed to
  that level give u(3)? The same question for the 3 level (3−√5) and so(3)/su(2) would give a native weak ⊕ colour
  pair on the face space.
- (2026-12-04) End(4) does not distinguish weak from colour (3 ↔ 3′ automorphism, A.6). Any selection of which triplet is
  weak must come from outside End(4), for example from the geometric rotation frame. Q23 identifies "3" as the type of
  the archived rotation matrices.
- (2026-12-04) 4_g ⊕ 5 = Sym²₀ is the non-compact part p of sl(4,ℝ) = so(4) ⊕ p. One reading for P4.4: 4_g is the
  "geometry" half of the non-compact symmetric space SL(4,ℝ)/SO(4), the space of metrics on ℝ⁴. If so, its coupling would
  be metric deformations of the hidden quartet. This is only a speculation to test, not a claim.

## Log

### 2026-12-14 09:10 UTC — s4 — P4.3 — CLASSIFICATION — the su(2)-selection table: (GI) → f₁ (τ-dependent); (VC), (Z_W) and (N3) → f₁₃ (one mechanism: the minimal connected overgroup G₁ = exp(f₁₃ ⊕ f₄) of A5 on C inside Z(W)); (IS on H) → f₃ by the typing only; (I_h), (NA) → all three; (N4), (IS on C), centralisers, generation → none
- Task: LEAD DIRECTIVE 2026-12-14 08:08 (the lane.py preflight still printed my stale 04:12 RESUME; the directive overrides it).
  - One session, no new computation beyond re-running the cited checks: the consolidated su(2)-selection CLASSIFICATION.
  - Rows are principles; columns are candidate, exact scope, certificate, review state.
  - The Zariski-closure candidate enters as a row only with a written argument on whether it is (VC) restated.
- Statement: see `results/2026-12-14_s4_su2_selection_table/RESULT.md` §1 (the table and tally), §2 (row Z_W) and §3.
  - Eleven rows. No tested principle is native, stable and single-valued at once. The su(2) is f₁ under (GI) and f₁₃
    under (Z_W) ≡ (VC) (and (N3) at degree 3). It is f₃ only by the typing.
  - Row Z_W: "Zariski closure" was the wrong notion, since a finite group is Zariski-closed. Inside SO(ι₃) × U(4)_J
    the minimal connected overgroup of Γ is unique, G₁ = exp(f₁₃ ⊕ f₄), by Goursat plus the irreducible connected
    subgroups of SU(4). (VC) on the 𝔷-projections is its derivative, so it is not an independent vote. It removes the
    "why project onto 𝔷" premise but needs C and minimality.
  - Without W it is not single-valued: G′_ℓ, spin 3 along the 3′ frame on ι₃ ⊕ V⊗ℓ₁.
- Evidence: check `s4.su2_selection_table`, 51 named checks keyed to the printed lines of the re-executed certificates.
  - Re-executed in their own folders, as CI does: `s4.ih_selection_face_su2`, `s4.vc_full_family_stabiliser`,
    `s4.pencil_jump_algebras`, `s4.su2_3forms_joint_carrier`, `s4.su2_4forms_hidden8` and
    `s4.p43_generation_consolidated`.
  - Chained through them: `s4.centraliser_w_colour_3form` (×3), `s4.pencil_generation_with_w`,
    `s4.native_3forms_colour_pencil` and `s4.a5_stable_su3_census`.
  - Executed in the sandbox (exit 0, 71.6 s) and through `team_ci.py run --only` (pass, 69.04 s).
  - Team CI run 49251090591 on 7dac499: this check passed (49.28 s), but the run was red because of
    `infra.team_structure`. My check.toml had timeout_seconds = 450, over the 300 cap for gating checks.
  - Fixed in one follow-up commit: timeout 300, internal per-run timeout 280. No statement change. That commit's CI
    verdict is in the final message.
  - Row Z_W and §3 are written arguments, not executed.
- Dead ends:
  - "Zariski closure of A5's image" as a selector is a category error; use minimal connected overgroups.
  - (Z_W) is not a new vote: don't count (VC), (N3) and (Z_W) as three confirmations of f₁₃.
- Next: stand down (directive). If the Lead asks for it, one short exact LEMMA for row Z_W:
  [f₃ ⊕ f₄, End_{A5}(H)] = 0, then ρ_C(a), ρ_C(b) ∈ G₁.

### 2026-12-14 04:12 UTC — s4 — P4.3 — CLASSIFICATION + OBSTRUCTION — every A5-invariant form on the hidden 8 is preserved by f₃ and f₄ alike (all degrees); native 4-forms on H have stabilisers so(4)_V or u(4)_J only; Ω_{f₃} needs √5 weights (σ-mirror Ω_{f₄}); on C every native 4-form is moved by f₁, f₃, f₄ and f₁₃, so (N4) selects no su(2)
- Task: RESUME HERE of 23:05 (no directive), read as follows.
  - Restrict the A5-orbit 4-forms on ℝ²⁰ to H: is Ω_{f₃} in the image? What are the stabilisers, and which are
    irreducible?
  - I took over the stale 23:56 lock (session 22f9d5ec, same target, no output). Its claim "A5-invariant forms on H
    are SO(4)_V-invariant" is now executed as Th 1.
  - I added the degree-4 test on C, because Th 1 pointed to the odd block ι₃⊗Λ³H.
- Statement: see `results/2026-12-14_s4_su2_4forms_hidden8/RESULT.md`, Theorems 1–5 and the Corollary.
  - Th 1: (ΛᵏH*)^{A5} = (ΛᵏH*)^{f₃⊕f₄}, dims 0,1,0,6,0,1,0,1.
  - Th 2: 96 orbit 4-forms → rank 6 on H. The stabilisers are so(4)_V ×90 and u(4)_J ×4.
  - Th 3: Galois f₃ ↔ f₄. Ω_{f₃} has stabiliser f₃ ⊕ sp(2) (13), with f₄ not an ideal. It is not proportional to any
    rational form, but lies in the ℚ(√5)-span of the native forms.
  - Th 4: Π₀ = ker W has stabiliser 𝔨 = f₃⊕f₄⊕ℝW except at [ω_W²], [Ω_{f₃}], [Ω_{f₄}].
  - Th 5: dim (ι₃⊗Λ³H*)^{A5} = 2, and all 96 native forms reach it (rank 2). f₁, f₃, f₄ and f₁₃ each move every
    native 4-form on C.
- Evidence: check `s4.su2_4forms_hidden8`, 3500 named checks (160 distinct).
  - Exact over ℚ (flint, integer minors) and ℚ(√5) (realified ranks). Chained on `s4.centraliser_w_colour_3form`,
    which is re-executed in full.
  - Executed in the sandbox (exit 0, 24.9 s) and through `team_ci.py run --only` (pass, 25.15 s). Team CI: see the final
    message (`lane.py ci`).
- Dead ends:
  - "(IS) on H gives f₃" is not native: it needs √5 weights and is mirror-blind (σ gives f₄). Don't retry with other
    rational forms on H, since Th 1 and Th 3 cover every degree.
  - "(N_k) preserves the native forms on C" as a selector: k = 3 gives f₁₃ and k = 4 gives none. Don't build on (N3).
- Next: test the "A5 ⊂ exp(su(2) ⊕ f₄)" principle once, or consolidate the su(2) obstruction (RESUME HERE).

### 2026-12-13 23:05 UTC — s4 — P4.3 — CLASSIFICATION + OBSTRUCTION — on the joint carrier C = ι₃ ⊕ H the native 3-forms reach all 4 invariant 3-forms; of the registry-typed su(2)'s only the Lie diagonal μ₃f₁ + μ₁f₃ preserves them (f₁, f₃: only vol_ι₃), siding with (VC) against (GI); no A5-invariant form on C has an irreducible stabiliser
- Task: RESUME HERE of 18:05 (no directive), read as follows.
  - Classify the A5-invariant 3-forms on the candidates' joint carrier C = ι₃ ⊕ H and their restriction from the 21
    native orbit forms.
  - For each of the four chained candidates, which native forms does it preserve?
  - Test the colour's irreducible-stabiliser principle on C.
  - I took over the stale 18:53 lock (same target, no output). 4-forms: only their invariant dimensions, for the next
    question.
- Statement: see `results/2026-12-13_s4_su2_3forms_joint_carrier/RESULT.md`, Theorems 1–4.
  - Th 1: dim (Λ³C*)^{A5} = 4 = 1 (vol_ι₃) + 0 + 3 (ι₃⊗Λ²H) + 0 (Λ³H). Also dim (Λ⁴C*)^{A5} = 11 and
    dim (Λ⁴H*)^{A5} = 6.
  - Th 2: the 21 orbit forms restrict onto all 4 (rank 4). All 21 have a mixed part, 18 have a vol part, none is 0.
  - Th 3: f₁ and f₃ preserve exactly ℝ·vol_ι₃. f₁₃ = μ₃f₁ + μ₁f₃ and f₄ preserve all. In a f₁ + c f₃ only
    [μ₃:μ₁] does.
  - Th 4: every stabiliser in so(C) of a nonzero invariant form is reducible.
    - Executed: native stabilisers are block-diagonal, dim 9 (17 orbits and generic) or 12 (orbits 4, 5, 19, 20).
    - In general: the χ_C mismatch with spin 5 (executed) plus the cited 11-dim list.
- Evidence: check `s4.su2_3forms_joint_carrier`, 125 named checks (25 distinct).
  - Exact over ℚ(√5) (flint KM, Q5, realified krank). Chained on `s4.centraliser_w_colour_3form`, which is re-executed
    in full.
  - Executed in the sandbox (exit 0, 25.5 s). Team CI: see the final message (`lane.py ci`).
- Dead ends:
  - The irreducible-stabiliser principle on ι₃ ⊕ H: empty, for every degree. Don't retry it on C.
  - On f₁'s own support ι₃ it is trivial (so(ι₃) = f₁). On H it needs 4-forms, since there are no invariant 3-forms
    there.
- Next: native 4-forms on H and the quaternionic-Kähler form Ω_{f₃} (RESUME HERE).

### 2026-12-13 18:05 UTC — s4 — P4.3 — OBSTRUCTION — consolidated generation: on the face space the native data select the u(1) (S^A5 = ℝW) and the colour su(3) (𝔤₃′ = the irreducible stabiliser of native 3-forms on 3′⊕5; the mirror is excluded only by S), but no listed native set generates u(1)⊕su(2)⊕su(3), and the su(2) stays one of three with (GI) ≠ (VC)
- Task: LEAD DIRECTIVE 2026-12-13 08:30, second step, read as follows.
  - Write ONE consolidated statement chaining census → S → 𝔷_S(W) → no centraliser principle → 3-form ray → native
    forms. Fold both carried nits.
  - Make it a real step, not a restatement: execute the mirror remark of 13:07, which was only argued, and test one
    named principle for the ray (irreducible stabiliser).
- Statement: see `results/2026-12-13_s4_p43_generation_consolidated/RESULT.md`, items 1–5 and the generation
  obstruction.
  - (1) S^{A5} = ℝW.
  - (2) 𝔤₃′ ⊂ S, 𝔤₃ ⊄ S. 𝔤₃′ is the unique A5-stable su(3) in S.
  - (3) New: on the real projective pencil the so(K)-stabiliser is irreducible on K exactly at c_C. End_{𝔤₃′}(K) = ℝ;
    so(3)_rot and so(3′)⊕so(5) are block diagonal. So every native form restricting to that ray gives 𝔤₃′, and no
    combination choice enters.
  - (4) New, executed: on K̄ = ι₃⊕E₉:5, ū_O = conj(u_O) for all 21 orbit forms, and κ̄ = conj κ. The 13 rational pairs,
    5τ + T₁₇ and T₁₀ − 2T₁₉ reach the mirror Cartan ray with stabiliser 𝔤₃ (8, irreducible). 3-forms and
    irreducibility are mirror-blind.
  - (5) The su(2) is one of {f₁, f₃, μ₃f₁+μ₁f₃}: (GI) gives f₁ off the jumps, (VC) on projections gives the diagonal,
    and I_h and centralisers give nothing.
  - Generation: the listed native sets generate so(11), so(8)/su(4)/u(4), so(19), 53, 50, 20, 42 and S (123). None is
    12-dim. P-even sets never give an A5-stable su(3).
- Evidence: check `s4.p43_generation_consolidated`, 80 named checks (U1–U3, G1–G3, I1–I4, M0–M13 with M7–M9 per orbit or
  pair, S1–S2).
  - Exact over ℚ(√5) (flint KM, Q5, realified krank).
  - Chained certificates re-executed in full: native_3forms (345) ← centraliser (82) ← pencil_generation_with_w ←
    pencil_jump_algebras; a5_stable_su3_census (1025); ih_selection_face_su2 (1052).
  - Executed in the sandbox (exit 0, 32.8 s) and through `team_ci.py run --only` (pass, 32.79 s). Team CI: see the final
    message (`lane.py ci`).
  - Nits folded (text only, no statement change): `s4.ih_selection_face_su2` Th 5 orientation;
    `s4.a5_stable_su3_census` Th 1(a) scout citations (lift standard, adjoint branching classical).
- Dead ends:
  - "c_C native only as a declared combination" is superseded. The combination never enters the algebra; the declared
    datum is the principle (irreducible stabiliser).
  - Selecting 3 vs 3′ by 3-forms or by irreducibility: executed negative (item 4). Don't retry. Only generation (S)
    decides.
- Next: the su(2) analogue of item 3 on ι₃ ⊕ H (RESUME HERE). Otherwise a LEAD DIRECTIVE.

### 2026-12-13 13:07 UTC — s4 — P4.3 — CLASSIFICATION + OBSTRUCTION — native 3-forms on the face space reach the whole colour pencil on 3′⊕5, but no single oriented-incidence orbit form is the Cartan ray (each fixes only so(3)_rot); exactly 13 rational two-orbit combinations, e.g. 5τ + T₁₇, restrict to c_C with stabiliser 𝔤₃′
- Task: LEAD DIRECTIVE 2026-12-13 08:30 (ONE session), read as follows.
  - "Native 3-form" = every 3-form on ℝ²⁰ built from the oriented icosahedron alone. These are the A5-invariant 3-forms,
    with their canonical basis of 21 orbit forms.
  - Classify their restrictions to the pencil ⟨c_vol, c_ω⟩ on K by the normalisation-free position u = t/κ.
  - Also the RESUME's operator-built forms: the W-dressed pointwise product, and θ₁, θ₂ = pentagon/pentagram ⊗
    incidence (the ω_k type).
- Statement: see `results/2026-12-13_s4_native_3forms_colour_pencil/RESULT.md`, Theorems 1–4.
  - Th 1: 21 orbits (18 × 60, 3 × 20), all oriented sums nonzero; dim (Λ³ℝ²⁰)^{A5} = 21, so they are a basis.
  - Th 2: every restriction lies in the pencil. 3 vanish (orbits 2, 9, 13). The other 18 occupy 12 rays,
    u ∈ {±1/9, ±√5/9, ±φ³/9, ±φ⁻³/9, (1−2√5)/9, (1+2√5)/9, ±1/3}: never 0, 1 or ∞, always |u| < 1, stabiliser
    so(3)_rot each. r has rank 2.
  - Th 3:
    - P* = −1 on the pencil, so P-even (unoriented) forms vanish on K.
    - Pointwise product with any equivariant dressing: Alt = 0 on K (multiplicity-one argument).
    - θ₁ = (T₀+2T₁)/3, u = −11√5/45; θ₂ = (2T₀−T₁)/3, u = (5−6√5)/45.
    - τ (edge-neighbour triangle) = T₁₆, u = 1/3.
  - Th 4: exactly 13 of 153 orbit pairs reach c_C with rational weight. The rule: rational u and α in one class,
    ℚφ⁻⁶ or ℚ√5φ⁻⁶. 5τ + T₁₇ and T₁₀ − 2T₁₉ give c_C with stab = 𝔤₃′ (8), computed directly.
  - Galois remark (argued, not executed): rational forms also give the mirror's Cartan ray on E₉:5 ⊕ ι₃.
- Evidence: check `s4.native_3forms_colour_pencil`, 345 named checks (109 distinct).
  - Exact over ℚ(√5) (flint KM, Q5), chained on `s4.centraliser_w_colour_3form`, which is re-executed in full.
  - Executed in the sandbox (exit 0, 36.1 s) and through `team_ci.py run --only` (pass, 33.57 s).
  - Team CI run https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/49113382281 (commit dd20b26): PASS, this
    check 20.73 s; all s4 checks pass.
- Dead ends:
  - A single orbit type (or θ₁, θ₂, τ) as the native source of c_C: Th 2 closes it.
  - Pointwise product × equivariant operators, and any P-even form: always 0 on K.
  - My guess that no rational two-orbit combination reaches c_C was refuted by F3 (13 pairs).
- Next: the consolidated P4.3 generation statement plus the two carried nits (RESUME HERE).

### 2026-12-13 08:10 UTC — s4 — P4.3 — CLASSIFICATION + OBSTRUCTION — 𝔷_S(W) = so(ι₃) ⊕ u(4)_J ⊕ so(3′⊕5) (47) holds exactly 4 A5-stable u(1)⊕su(2)⊕su(3); no centraliser principle can select (every centraliser ∋ W, 𝔤₃′ contains so(3′⊕5)); 𝔤₃′ = the stabiliser of the unique 𝔤₃′-invariant ray in the 2-dim pencil of A5-invariant 3-forms on 3′⊕5 (complete jump set)
- Task: RESUME HERE of 2026-12-07 09:06, read as follows.
  - Compute 𝔷_S(W) exactly.
  - Classify its A5-stable u(1)⊕su(2)⊕su(3).
  - Test the named candidate principles: centraliser of a native element, I_h, and maximality. I replaced maximality
    with a sharper structural question, which algebraic datum on K cuts so(K) to su(3).
  - Also: read the finished farm job `s4-pencil-jump-set-f`.
- Statement: see `results/2026-12-13_s4_centraliser_w_colour_3form/RESULT.md`, Theorems 1–4.
  - Th 1: 𝔷_S(W) = so(ι₃) ⊕ u(4)_J ⊕ so(K), 3 + 16 + 28 = 47; 𝔷^{A5} = ℝW.
  - Th 2: exactly 4 A5-stable u(1)⊕su(2)⊕su(3) in 𝔷: ℝW ⊕ s ⊕ 𝔤₃′, s ∈ {f₁, f₃, μ₃f₁+μ₁f₃, f₄ = conj f₃ (3′-typed)},
    all I_h-stable.
  - Th 3: for every 𝔥 ∋ W with 𝔤₃′ ⊆ 𝔥, in so(20) or S: 𝔷(𝔥) ⊆ so(1⊕ι₃) ⊕ u(4)_J, hence so(K) ⊆ 𝔷(𝔷(𝔥)).
    - Centralisers of the four: 16 / 7 / 4 / 7.
    - Double centralisers: 32 / 32 / 35 / 32.
  - Th 4: (Λ³K*)^{A5} = ⟨c_vol, c_ω⟩. The Cartan ray c_C = c_vol + κc_ω, κ = −(7+3√5)/40, is the unique
    𝔤₃′-invariant ray. Stabilisers on ℙ¹(ℝ):
    - 𝔤₃′ (8) exactly at κ;
    - so(3′)⊕so(5) (13) at c_vol;
    - so(3)_rot (3) elsewhere.
    p(t) = lc·t⁴(t−κ)²q₄, and q₄ has no real root.
  - COMPUTATION recorded: farm `s4-pencil-jump-set-f`, run 47786798112, exit 0. F = {−φ, −1/φ, 1/φ, τ±} exactly (0
    undecided factors; good-reduction caveat).
- Evidence: check `s4.centraliser_w_colour_3form`, 82 named checks, chained on `s4.pencil_generation_with_w`.
  - Exact over ℚ(√5) (flint) and sympy over ℚ(√5); Sturm count over ℚ.
  - Centraliser dimensions: exact lower bounds that meet mod-(1000039, √5 − s) kernel upper bounds.
  - Executed in the sandbox (exit 0, 20.5 s). Team CI: see the final message.
- Dead ends:
  - Any centraliser or commutant principle as the selector of the gauge algebra, for every ambient containing W and
    𝔤₃′ (Th 3). Don't retry with another native element: commutation always returns so(3′⊕5).
  - I_h cannot decide the su(2) either: all four are I_h-stable.
- Next: a native trilinear form on K (RESUME HERE).

### 2026-12-07 09:06 UTC — s4 — P4.3 — CLASSIFICATION + OBSTRUCTION — Lie{N_τ, W} = so(ι₃) ⊕ so(E₉ ⊕ O₇) contains ℝW ⊕ f₁ ⊕ 𝔤₃′ and excludes the mirror 𝔤₃; the pencil alone never reaches W or any su(3) (parity); a fourth jump pair τ± (principal so(3) of g₂)
- Task: the 04:30 LEAD DIRECTIVE, read as two items.
  - (i) Queue F as one farm job and don't wait for it.
  - (ii) Acceptance (c): Lie{N_P, W}, Lie{N_P, 𝔤₃′}, and the smallest native set reaching ℝW ⊕ f₁ ⊕ 𝔤₃′.
  - I took the whole pencil (τ ∈ ℂ ∪ {∞}), not N_P alone, and added the parity obstruction the directive named.
- Statement: see `results/2026-12-07_s4_pencil_generation_with_w/RESULT.md`, Theorems 1–6.
  - Th 1: every N_τ(x) commutes with P, while W is P-odd and P fixes only so(3) in 𝔤₃ and in 𝔤₃′. So no P-even set
    generates W or any A5-stable su(3).
  - Th 2: Lie{N_τ, W} = Lie{N_τ, 𝔤₃′} = S (123) at the controls, and the same with W at τ±. At the jumps it is
    so(E₉ ⊕ O₇) (−φ), so(V₁) ⊕ 𝔡 (−1/φ) and so(ι₃) ⊕ so(E₉ ⊕ O₇:4) (1/φ). It equals S for all τ ∉ F (proof).
  - Th 3, Cor 4: S ∋ W, f₁, f₃, 𝔤₃′; S ∌ 𝔤₃, f₂. Hence the unique A5-stable u(1) ⊕ su(3) in the generated algebra is
    ℝW ⊕ 𝔤₃′ (registry typing; the mirror is excluded). Exactly 3 of the 7 registry-typed algebras lie in it (b = 0).
    Containment, not generation.
  - Th 5: 𝔡 = the rotation so(3) of 𝔤₃.
  - Th 6: q(τ) = ((5+3√5)/2)τ² + (10+2√5)τ + (15−5√5). At its roots τ± the O₇ block is spin 3 (principal so(3) of g₂),
    so τ± ∈ F, and N(q) is the job's O₇ quartic.
- Evidence: check `s4.pencil_generation_with_w`, 80 named checks.
  - Exact over ℚ(√5) (flint). Generated dimensions are mod-p lower bounds meeting explicit stabiliser upper bounds.
  - Executed in the sandbox (exit 0, 8.8 s) and through `team_ci.py run --only` (pass, 8.80 s). Team CI: see the final
    message.
  - Farm job `s4-pencil-jump-set-f` queued. Its script, run in the sandbox (21.9 s, exit 0), gives
    F = {−φ, −1/φ, 1/φ, τ±}, modulo good reduction at the primes used. The farm run is the record.
- Dead ends:
  - "F = the three jumps": refuted (τ±).
  - Any union of pencil members as a generator of W or of an su(3): Th 1 closes it.
  - My first mod-p O₇ check at τ± overflowed int64 (A @ x @ B % p). Reduce after each product.
- Next: 𝔷_S(W) and its A5-stable reductive subalgebras containing ℝW (RESUME HERE).

### 2026-12-07 04:05 UTC — s4 — P4.3 — CLASSIFICATION + OBSTRUCTION — Lie{N_P + τN_Q} at the three jumps: so(9)⊕g₂ at −φ, su(2)⊕𝔡⊕g₂ at −1/φ, so(9)⊕f₁⊕su(2) at 1/φ; (GI) selects f₁ only off the jumps
- Task: the RESUME HERE item.
  - Lie{N_τ} at τ = −φ, −1/φ, 1/φ, typed by blocks and A5-isotypic pieces (E₉ = 4 + 5, O₇ = 3′ + 4).
  - Then (GI) at each jump.
  - I added nine control points (0, ∞, φ, ±1, 2, and the four τ where one piece vanishes or two μ's meet).
- Statement: see `results/2026-12-07_s4_pencil_jump_algebras/RESULT.md`.
  - Lemma 1: every nonzero piece is an so(3) whose μ is linear in τ. Spins are ½ (E₉:4), 2 (E₉:5), 1 (ι₃) and
    ½ (O₇:4).
  - Lemma 1, vanishing points:
    - the E₉ mixing is (τ + 1/φ)·X;
    - the O₇ mixing is (τ − 1/φ)·Y;
    - μ_{E₉:5} = μ_{ι₃} only at τ = −1/φ.
  - Lemma 2: one g₂ contains the O₇ block of every member.
  - Th 3: 53 at the controls, 50 at −φ, 20 at −1/φ, 42 at 1/φ.
  - Cor 4: (GI) gives f₁ off the jumps; none at −φ; two at ±1/φ, and at −1/φ neither of them is f₁.
  - Th 5: F is finite (cofinite statement).
- Evidence: check `s4.pencil_jump_algebras`, 452 named checks (126 distinct).
  - Exact over ℚ(√5) (flint): pieces, μ's, Casimirs and linear identities, plus the exact closure of g_O (14) and
    its rank.
  - Generated dimensions are mod-(1000039, √5 − s) lower bounds matched by exact upper bounds.
  - Executed in the sandbox (exit 0, 4.5 s) and through `team_ci.py run --only` (pass, 4.67 s).
  - Team CI run https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/47746662102 (commit 6850262): PASS,
    this check 6.79 s.
- Dead ends:
  - The 3 ⊗ 3′ reading of E₉ at −1/φ.
  - (GI) as a τ-independent selector of f₁: don't retry it on this pencil.
  - Special τ where a single diagonal piece vanishes (√5 − 3, (7 − √5)/11, −(5 + √5)/2) do not lower the algebra.
- Next: F exactly (RESUME HERE).

### 2026-12-06 23:16 UTC — s4 — P4.3 — OBSTRUCTION + CLASSIFICATION — along the native pencil N_P + τN_Q (τ ∈ ℂ ∪ {∞}) the so(20)-stabiliser is nonzero exactly at τ = −φ, −1/φ, 1/φ (dims 6, 3, 9), with st = c there: (VC) fails on the whole pencil
- Task: the RESUME HERE pencil, read as: classify the τ ∈ ℂ ∪ {∞} where 𝔰𝔱(N_P + τN_Q) ⊂ so(20) is nonzero, and
  decide whether (VC) becomes solvable at any of them.
  - I took over the 18:54 stale lock; that session left no output.
  - I located the jumps numerically, certified each one exactly, then proved completeness exactly by a C₃ reduction
    (simpler than the per-irrep Hom_A5 pencils I had planned).
- Statement: see `results/2026-12-06_s4_pencil_stabiliser/RESULT.md`.
  - Lemma A: N_τ is block diagonal on 1 ⊕ E₉ ⊕ ι₃ ⊕ O₇; Π₃N_PΠ₃ = φΠ₃N_QΠ₃, so the ι₃ block vanishes iff τ = −φ.
  - Th B: dim 𝔠 = dim 𝔰𝔱 = 6 (−φ, 𝔠 = so(1 ⊕ ι₃)), 3 (−1/φ, inside so(E₉)), 9 (1/φ, so(1 ⊕ K₃) + 3 on O₇,
    K₃ = 3′ of O₇); 0 at φ, ±1.
  - Th E: these three are the only τ ∈ ℂ ∪ {∞} with 𝔰𝔱 ≠ 0.
    - so(20)^{C₃} has dim 64.
    - Two integer compressions of the 570 × 73 reduced pencil, realified over ℚ, give jump polynomials of degree
      146 with gcd (τ² − τ − 1)(τ² + τ − 1)⁵.
  - So (VC) fails on the whole projective pencil.
- Evidence: check `s4.pencil_stabiliser`, 373 named checks (49 distinct).
  - Exact over ℚ(√5) and ℚ (flint fmpq_mat ranks, solve, charpoly; fmpq_poly gcd and factor).
  - Part D is a float64 cross-check, labelled NUMERICAL; Theorem E does not use it.
  - Executed in the sandbox (exit 0, 31.9 s) and through `team_ci.py run --only` (pass, 31.52 s).
  - Team CI run 47715171418 (commit 4e90e39): PASS, this check 50.84 s.
- Dead ends:
  - A numpy Lie closure via repeated lstsq on so(20) is far too slow (it timed out at 10 min). Use the mod-p closure
    (H8 of 18:10).
  - My first guess put the τ = 1/φ jump in E₉. C3–C6 settle it: −1/φ is E₉, 1/φ is O₇ plus the common kernel.
  - Don't search for (VC) anywhere on this pencil again; Theorem E closes it.
- Next: Lie{N_τ} at the three jumps, and (GI) at τ = −φ (RESUME HERE).

### 2026-12-06 18:10 UTC — s4 — P4.3 — OBSTRUCTION + CLASSIFICATION — the full native face families have zero stabiliser in so(20), so (VC) has no su(2) at all; each family generates exactly so(9) ⊕ su(2) ⊕ g₂ (dim 53), whose only su(2) ideal is f₁
- Task: the RESUME HERE linear solve, for an su(2) ⊂ so(20) under which the full N_P is a vector operator.
  - I solved it in its strongest form. Instead of Hom_A5(3, so(20)) only, I took the whole ad-stabiliser
    𝔰𝔱 = {Y ∈ so(20) : [Y, span N] ⊂ span N} (190 + 9 unknowns), for N_P and N_Q.
  - Lemma 0 (ρ(𝔰𝔱) ∈ {0, so(3)}) makes that single rank computation decide (VC) for every su(2).
  - The Lie algebra generated by the three matrices then turned out to be a proper, exceptional one, so I identified
    it exactly.
- Statement: see `results/2026-12-06_s4_vc_full_family_stabiliser/RESULT.md`.
  - Th 1: 𝔠 = 𝔰𝔱 = 0 for N_P, N_Q and their Galois conjugates.
  - Cor 2: no linear X: ℝ³ → so(20) satisfies (VC), and no nonzero subalgebra (no su(2) of any kind, no u(1))
    normalises the family. The O(20)-stabiliser is finite.
  - Th 3: the 𝔷-projected families have stabiliser 49 (= 46 + so(3)), and f₁ has 139.
  - Th 4: Lie{N(ℝ³)} = so(E₉) ⊕ f₁(ℝ³) ⊕ g₂(O₇), 36 + 3 + 14 = 53, block diagonal on 1 ⊕ E₉(4+5) ⊕ ι₃(3) ⊕ O₇(3′+4).
    λ = −2 (N_P) and 1 − √5 (N_Q) on ι₃.
  - Cor 5: the unique su(2) ideal is f₁. Lie{N} contains no W and no A5-stable su(3).
- Evidence: check `s4.vc_full_family_stabiliser`, 818 named checks.
  - Exact over ℚ(√5): flint fmpq_mat realified ranks, and an exact Lie closure for the 14-dim g₂.
  - Independent ranks mod the prime ideal (1000039, √5 − s), with numpy.
  - The 53 and 36 are mod-p lower bounds matched by exact upper bounds.
  - Executed in the sandbox (exit 0, 21.2 s) and through `team_ci.py run --only` (pass, 21.46 s).
  - Team CI run 47683702031 (commit 45152ae): PASS, 25.23 s.
- Dead ends:
  - (VC) on the full native families, in any su(2) ⊂ so(20), with any frame. Don't retry it in a bigger subalgebra of
    so(20): the stabiliser is 0.
  - My first guess that the three N_P(eⱼ) generate so(1^⊥) was wrong. They generate 53 dims, not 171. The 171 of
    `s4.ih_selection_face_su2` Th 4 needs all 12 pentagons separately.
- Next: the A5-reduced pencil sN_P + tN_Q (RESUME HERE). Then Lie{N_P, W} (Ideas).

### 2026-12-06 13:05 UTC — s4 — P4.3 — CLASSIFICATION — I_h on the face u(1)⊕su(2)⊕su(3): 3 of the 7 registry-typed algebras are I_h-stable, exactly those in the native face algebra so(1^⊥); (VC) leaves only the diagonal f₁ + f₃/μ
- Task: the RESUME HERE I_h test, confirmed by the 12:25 LEAD DIRECTIVE.
  - I read "I_h-stable" as P𝔥P = 𝔥 as a set, with P the antipodal face map.
  - I added the native-generation step in two forms: containment in Lie{O1}, Lie{O2}; and the projection and
    vector-operator behaviour of the native families.
  - I also completed the typing classification on faces (3′-typed su(2)).
- Statement: see `results/2026-12-06_s4_ih_selection_face_su2/RESULT.md`, Theorems 1–6.
  - PWP = −W. P acts on 𝔤_σ by the outer AI involution (fixed algebra so(3)), so on ℝW ⊕ 𝔤₃′ it is complex
    conjugation of u(3).
  - P f₁ P = f₁, P f₂ P = −f₂ and P f₃ P = f₃, so exactly 3 of the 7 are I_h-stable (b = 0), and P swaps
    su(2)_L ↔ su(2)_R.
  - Every typing: 16 A5-stable, 8 I_h-stable (f₄ = conj f₃ gives the 3′-typed one).
  - Lie{O1_k} = Lie{O2_k} = so(1^⊥) (dim 171). An su(2) of the 7 lies in it iff it is I_h-stable.
  - Projections onto 𝔷: pentagons give −2f₁ + f₃ and pentagrams give (1−√5)f₁ + (23/4 + 11/4√5)f₃. Neither is a
    subalgebra direction.
  - Under (VC), the projections are vector operators for exactly the diagonal f₁ + f₃/μ; the full families for none.
- Evidence: check `s4.ih_selection_face_su2`, 1052 named checks.
  - Exact over ℚ(√5) (flint fmpq_mat pairs).
  - dim 171 is a mod-p (p = 1000003) lower bound matched by the structural so(1^⊥) upper bound.
  - Executed in the sandbox (exit 0, 2.4 s) and through `team_ci.py run --only` (pass, 2.45 s).
  - Team CI run 47652983911 (commit 258debd, 683 checks): PASS, 2.48 s.
  - A self-review then found two steps that RESULT.md called executed but that were proof-only: the A5-equivariance
    of the full N_P, N_Q (load-bearing for Th 5), and the f₄ bracket on all pairs (Th 3).
  - One follow-up commit adds V1b (all 60 rotations, both families) and IV5b (all 9 pairs). Its CI run is in the
    final message.
- Dead ends:
  - I_h alone cannot select among f₁, f₃ and f₁ + f₃/μ: P acts trivially on all three.
  - Containment in Lie{O1} or Lie{O2} cannot either: so(1^⊥) contains all three.
  - A single native family's 𝔷-projection is never itself an su(2), for pentagons or pentagrams.
  - Don't retry these with another normalisation of f₃ or another sign of W: the subalgebra test is projective.
- Lead nits on `s4.a5_brackets_jacobi` (12:25): noted. The Lead recorded "no statement change needed", so nothing was
  edited this session.
- Next: the linear solve in RESUME HERE (su(2) ⊂ so(1^⊥) making the full N_P a vector operator).

### 2026-12-06 08:15 UTC — s4 — P4.3 — CLASSIFICATION — every A5-stable su(3) in so(V) for vertex 12, face 20, hidden 8, End(4), codes 64; on faces the registry-typed u(1)⊕su(2)⊕su(3) are exactly 7, all = ℝW ⊕ 𝔨 ⊕ 𝔤₃′
- Task: the RESUME HERE census, read as a complete classification. I added End(4) (the registry carrier) and the hidden 8
  as a cross-check, and took H64 as the Q3 A5 on the 64 codes. Then I followed the face-space consequence through to
  the su(2) factor.
- Statement: see `results/2026-12-06_s4_a5_stable_su3_census/RESULT.md`, Theorems 1–5.
  - Criterion and orbit theorem: σ ∈ {1, 3, 3′}; χ_V = Σ_R b_R^σ χ_{c_R}; one O(V)^{A5}-orbit per datum, of dimension
    d = dim so(V)^{A5} − dim z(𝔤)^{A5}.
  - Census: vertex 12, face 20 and End(4) have exactly 2 each (adjoint on σ⊕5), unique; the hidden 8 has 0; codes 64
    have 388 (194 + 194), d from 2 to 28.
  - Face space: so(20)^{A5} = ℝW. A5-stable u(1)⊕su(3) = ℝW ⊕ 𝔤_σ exactly. With typing (1; 3; 3′⊕5) there are exactly
    7 u(1)⊕su(2)⊕su(3), the 7 nonzero solutions of a = a² + κb², b = 2ab, c = μc² on Hom_A5(3, 𝔷) = ⟨f₁, f₂, f₃⟩.
- Evidence: check `s4.a5_stable_su3_census`, 1025 named checks.
  - Exact over ℚ and ℚ(√5): flint fmpq_mat pairs; ranks are half the rank of the ℚ-realification.
  - The su(3) characters use the Jacobi–Trudi s_λ(z, 1, 1/z) with a Chebyshev evaluation at χ_σ − 1. No angle is
    typed in.
  - Executed in the sandbox (exit 0, 10.2 s) and through `team_ci.py run --only` (pass, 10.8 s). Team CI: see
    `lane.py ci` for this commit (recorded in the final message).
- Dead ends:
  - Looking for a *different* A5-stable su(3) on the vertex or face space. None exists: each σ gives exactly one, the
    transported adjoint.
  - Looking for an A5-stable u(1) other than W on the face space: so(20)^{A5} = ℝW.
  - Selecting 3 versus 3′ by A5 data: the census is mirror-symmetric.
  - My hand guess d = 15 for the codes-64 "adjoint once" datum was wrong. d = 6 (RP³ × RP³), and C6 checks it.
- Next: the I_h test on {ℝW, 𝔤₃′, the 7 𝔨}, then native generation on ℝ²⁰ (RESUME HERE).

### 2026-12-04 21:08 UTC — s4 — P4.3 — CLASSIFICATION — J = W/√15 is the unique A5 orthogonal complex structure on the hidden 8; centraliser u(4) typed 1+3+3′+4+5 has 10 invariant subalgebras; so(hidden 8) has no A5-stable su(3) at all
- Task: the 20:09 LEAD DIRECTIVE, a binary question.
  - (1) Is J = W/√15 an A5-equivariant complex structure on the hidden 8?
  - (2) Is the algebra generated with the compressed face operators the centraliser u(4)?
  - I read "native antisymmetric face operators" as the oriented vertex pentagons O1_k (edge-adjacent pairs) and
    pentagrams O2_k (vertex-only pairs) on the 20 faces, with W's own sign rule. W = Σ O2_k exactly.
  - The 16:51 session's stale lock was taken over by preflight.
- Statement:
  - (1) Yes, and more: W is A5-invariant and I_h-odd. End_A5(hidden 8) = span{Ph, P3−P5, W(P3−P5), W}, the split
    quaternions. The A5 complex structures form the hyperboloid c² = 1 + a² + b², and the orthogonal ones are exactly
    ±W/√15. End_{I_h} = ℝ⊕ℝ, so there is no I_h complex structure.
  - (2) No. The compressed pentagons, the pentagrams, or both, generate so(8) (dim 28). Their J-linear parts generate su(4)
    (pentagons, span exactly 3+3′+5) and u(4) (pentagrams).
  - 𝔲 = centraliser of J: dim 16, centre ℝJ, compact, typed 1+3+3′+4+5. Exactly 10 of its 32 invariant subspaces are
    subalgebras (0, 1, 3, 3′, 1+3, 1+3′, 3+3′, 1+3+3′, su(4), 𝔲). closure(3′+5) = su(4). Nothing has dimension 8 or 12.
  - Corollary 4: so(hidden 8) has no A5-stable u(1)⊕su(2)⊕su(3) (its centre would be the A5-fixed line ℝJ).
  - Corollary 5: so(hidden 8), which is all the native face operators generate, has no A5-stable su(3) at all.
    - so(8) = (3+3′)·span{1, H, S′} ⊕ (1+4+5)_𝔲.
    - An A5-stable su(3) must be s·3⁽′⁾ ⊕ 5 (A5 lifts to SU(3) through 3, 3′ or trivially).
    - The 4-part α[A,B]₄ of [As, B] forces α = 0. Then [As, A′s] = |s|²[A,A′] ∈ 3′·1 lies outside.
- Evidence: check `s4.face_hodge_complex_structure`, 67 named checks (2158 assertions). Exact over ℚ (flint fmpq_mat)
  plus exact ℚ(√5) signs. The 3/3′ split goes through the rational identities [zx,y] = [x,zy] and z[zx,y] = 80[x,y] and
  a Galois argument. Executed in the sandbox (exit 0, 1.4 s) and through `team_ci.py run --only` (pass, 1.52 s). Team
  CI: see the next entry or `lane.py ci`.
- Dead ends:
  - The J-centraliser u(4) as the home of the registry gauge algebra. It has no A5-stable su(3) and no 12-dimensional
    A5-stable subalgebra, with any typing; that is a classification, not a sample.
  - Any A5-stable su(3), with or without u(1)⊕su(2), anywhere in so(hidden 8).
  - Don't retry either with another basis or normalisation of W, or with another λ in the 3′ multiplicity space.
- Next: the census of A5-stable su(3) ⊂ so(V) for V = 12, 20 and H64 by the character criterion. See RESUME HERE.

### 2026-12-04 16:05 UTC — s4 — P4.3 — CLASSIFICATION — face circulations O_f: so(U) on every invariant U; so(6) ≅ su(4) typed 3+3′+4+5 on the vertex triplets; no A5-stable u(1)⊕su(2)⊕su(3) in so(12)
- Task: P4 acceptance (b) for one complete native set. I took the Q161 face circulations
  O_f = Σ_cyclic (e_i e_jᵀ − e_j e_iᵀ) on the 12 vertices, which are native, antisymmetric and integer. I compressed them to
  each of the 16 A5-invariant subspaces of ℝ¹², the sums of vertex-Laplacian levels 0, 5−√5, 6, 5+√5. For each I
  computed the generated Lie algebra, its dimension and A5 typing, plus the bracket structure on the triplets.
  - The RESUME plan's first question (face-level compressions of A5-equivariant operators) is answered by Schur: they
    are scalars only. So I switched to a non-equivariant native family.
- Statement:
  - span{O_f} has dimension 19, typed 3+3′+4+4+5. Lie{O_f} = so(11), dim 55.
  - Compressions generate so(U∩1^⊥) for every invariant U: so(3) on 3 or 3′; so(5) on 5; so(6) on 3+3′; so(8) on 3+5 or
    3′+5; so(11) on all.
  - On 3+3′, the compressions span 3+3′+4 with an exactly zero 5 part (Q161's 4-only Hom(3′,3)). The 5 appears in
    [3+3′, 4], and so(6) ≅ su(4) has typing 3+3′+4+5.
  - Inside it: [3,3′] = 0; [5,5] ⊂ 3+3′ with both parts nonzero; [3′,5] has a 4 part; closure(3′+5) = so(6).
  - Λ²(vertex space) has no trivial summand. Corollary (proof): no A5-stable subalgebra of so(12) is u(1)⊕su(2)⊕su(3),
    with any typing.
- Evidence: check `s4.face_circulation_lie_algebras` (49 checks). Exact ℚ and ℚ(√5) identities; dimensions are mod-p
  rank lower bounds matched by structural so(U) upper bounds. Executed in the sandbox (exit 0, 0.6 s) and through
  `team_ci.py run --only` (pass, 0.62 s). Team CI run 47371538258
  (commit 867d54c): PASS, 0.8 s.
- Dead ends:
  - Compressing A5-equivariant operators to a multiplicity-one level gives scalars only (Schur), so it cannot make u(3).
  - Real orthogonal generators on the vertex space can never supply an A5-stable centre: Λ² has no 1. Don't look for Y
    among antisymmetric vertex operators.
- Next: the face Hodge W. Check it is A5-equivariant and that W² = −15 P_hidden; then compute the Lie algebra it
  generates with the hidden-compressed native face operators, aiming at u(4) = 1+3+3′+4+5 with W central.

### 2026-12-04 11:09 UTC — s4 — P4.2 — CLASSIFICATION — A5-equivariant Lie brackets on 1⊕3⊕3′⊕5: 25 strata, 29 orbits, 17 types; u(1)⊕su(2)⊕su(3) exactly at the registry typing and its mirror
- Task: P4 acceptance (a), read as the complete A5-equivariant solution space: Hom_A5(Λ²V,V) exactly, the Jacobi variety by
  exhaustive support stratification, its orbits under the commutant torus (ℝ*)⁴, and the Lie algebra types.
- Statement:
  - 14 one-dimensional lines, none into 1, so [V,V] ⊂ W and V = ℝz ⋉_D W with D = diag(a3,b3,c1).
  - The Jacobi span has rank 38 (11 + 27).
  - Of the 2048 supports on W, 25 are nonempty: 2018 die on a single-monomial equation and 5 on Gröbner basis {1}.
  - Each stratum is a graph with no moduli. There are 29 orbits, two (su(3) vs sl(3,ℝ)) on 6 strata, and 17 abstract
    types (table in RESULT.md).
  - D = 0 is forced exactly on the two semisimple strata. So V ≅ u(1)⊕su(2)⊕su(3) at exactly two orbits: 1 central,
    3 = su(2), 3′⊕5 = su(3) through the 3′ frame (registry), or the 3 ↔ 3′ mirror.
  - Exotic types: su(2) ⋉ realified spin-3/2 (Casimir ratio 15/8 exact), and 𝔞 ⋉ ℝ⁶ with six distinct real weights
    (exact Sturm count).
- Evidence: check `s4.a5_brackets_jacobi`. Exact in ℚ(√5) (sympy AlgebraicField, DomainMatrix, Gröbner over ℚ(√5)).
  Executed in the sandbox (exit 0, 19.3 s) and through `team_ci.py run --only` (pass, 18.5 s). Team CI run 47322610174
  (commit 18dac22): PASS, 23.3 s.
- Dead ends: none new. Note that the bracket alone cannot select the weak triplet (3 vs 3′): both assignments are orbits
  of the same type. Don't look for that selection inside Hom_A5(Λ²V,V).
- Next: P4.3. Compress the native face operators to the 3+√5 (3′) level of the icosahedral face Laplacian, then generate
  the Lie algebra and type it.

### 2026-12-04 09:08 UTC — s4 — P4.1 — CLASSIFICATION — A5-invariant subalgebras of End(4) = gl(4,ℝ); colour 3′⊕5 not closed
- Task: P4.1 as stated in PROGRAMME.md: does the native commutator of End(4) of the hidden quartet close the colour-typed
  3′⊕5 into su(3)? I read it as a full classification of the A5-invariant subalgebras of the real End(4), because the
  registry's response carrier is real. I also checked it directly on the archived registry vectors.
- Statement:
  - (A) End(4) = 1⊕3⊕3′⊕4⊕5 is multiplicity-free. Exactly 10 of its 32 invariant subspaces are subalgebras: 0, 1, 3,
    3′, 1⊕3, 1⊕3′, 3⊕3′, 1⊕3⊕3′, sl(4,ℝ) and gl(4,ℝ). None has dimension 8.
  - [3′,5] has a nonzero 4_g component, and [5,5] a nonzero 3_W component. closure(3′⊕5) = sl(4,ℝ), and
    closure(1⊕3⊕3′⊕5) = gl(4,ℝ).
  - The trace form on 3′⊕5 has signature (5,3). The bracket table is symmetric under 3 ↔ 3′.
  - (B) Every homomorphism su(3) → gl(4,ℝ) is zero (proof plus executed Weyl-dimension input).
  - (C) In gl(4,ℂ) no su(3) is normalised by A5 (proof only).
  - On the archived registry (float64), 15 of the 28 colour pairs have a nonzero 4_g component in [C_a, C_b], up to
    0.8807. The best multiple of the archived su(3) structure constants leaves residual 0.9974. W closes and Y is central.
- Evidence: check `s4.gl4_colour_closure` (72 checks). Exact ℚ(√5) arithmetic (flint fmpq, with a Fraction fallback also
  run). Executed in the sandbox: exit 0 in 1.5 s, and through `team_ci.py run --only`. Team CI: see the commit's run
  (`lane.py ci`).
- Dead ends: the gl(4) commutator on End(4) as the source of the colour bracket. It is closed by Theorem B for every
  subspace, not only A5-invariant ones. Don't retry it with another basis, normalisation or intertwiner sign.
- Next: P4.2. Explicit basis of the 14-dim Hom_A5(Λ²V, V), Jacobi as quadratics, Gröbner basis; locate the su(3)-via-3′ point.
