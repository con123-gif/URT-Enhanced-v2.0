# The su(2)-selection table: eleven principles tested on the face space give f₁ (GI), f₁₃ ((VC), (N3) and the group form (Z_W), which are one mechanism), f₃ only through the typing, all three (I_h, native face algebra), or none ((N4), irreducible stabiliser on C, centralisers, generation). The su(2) is principle-dependent; the choice is Con's.

- Problem: P4.3 (acceptance (c)), the su(2) factor; LEAD DIRECTIVE 2026-12-14 08:08 (one session, the consolidated su(2)-selection
  CLASSIFICATION; no new computation beyond re-running the cited checks; then stand down)
- Lane: s4
- Type: CLASSIFICATION (consolidation: principle → candidate over the finite candidate set), with one written argument (row Z_W)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-14 (exit 0, 71.6 s, 51 named checks) and `team_ci.py run --only` (pass, 69.04 s). The
  certificate re-executes six cited certificates in their own folders, exactly as team CI does, and through them four more
  chained ones. Team CI: see the s4 notebook entry.
- Check: `s4.su2_selection_table`

## Setting (chained notation)

- Face space ℝ²⁰, A5 = the 60 face rotations, P = the face permutation of −I, W = the Q101 face Hodge operator.
  ℝ²⁰ = 1 ⊕ K ⊕ ι₃ ⊕ H, with K = 3′ ⊕ 5 (colour carrier), ι₃ = the face 3, and H = the hidden 8 (A5-character 2χ₄).
  J = W/√15 on H. C := ι₃ ⊕ H (dim 11) is the joint carrier of the su(2) candidates.
- The u(1) is ℝW and the su(3) is 𝔤₃′; both are fixed by native data (`s4.p43_generation_consolidated`, items 1–3).
- **The candidate set** (`s4.centraliser_w_colour_3form` Th 2; re-asserted by `s4.p43_generation_consolidated` Part S):
  inside 𝔷_S(W) the A5-stable u(1) ⊕ su(2) ⊕ su(3) are exactly four, ℝW ⊕ s ⊕ 𝔤₃′. The su(2) s is one of
  - f₁ = so(ι₃), typed 3;
  - f₃ ⊂ u(4)_J on H, typed 3;
  - the Lie diagonal f₁₃ = μ₃f₁ + μ₁f₃ (the unique diagonal subalgebra ray of the pencil a f₁ + c f₃), typed 3;
  - f₄ = conj f₃ ⊂ u(4)_J, typed 3′. This one is off the registry typing.

  With the registry typing (1; 3; 3′⊕5) the su(2) is one of **{f₁, f₃, f₁₃}**. In `s4.ih_selection_face_su2` these are
  the three b = 0 algebras among the 7 registry-typed su(2)'s of 𝔷 = z(ℝW ⊕ 𝔤₃′).

## 1. Statement: the table

**Classification (principle → candidate).** Each row is a named principle. The column "selects" gives what it selects among
{f₁, f₃, f₁₃}. Every row except Z_W rests on certificates re-executed by this result's certificate; the certificate keys
each row to the exact lines those certificates print. "Pending" means team review pending; nothing pending is cited as
established.

| # | Principle | Selects | Exact scope | Certificate | Review state |
|---|---|---|---|---|---|
| GI | (GI) the su(2) ideal of Lie{native 3-typed face family} | **f₁**, but τ-dependent | Lie{N_P} = Lie{N_Q} = so(9) ⊕ f₁ ⊕ g₂ (53), only su(2) ideal f₁. On the pencil N_τ = N_P + τN_Q: f₁ for every τ outside a finite set F (Th 5 there, executed inputs); none at τ = −φ (so(9) ⊕ g₂, 50); two ideals at 1/φ (f₁, su(2)_O); two at −1/φ (su(2)_A, 𝔡), and f₁ ∉ Lie{N_τ} there. F = {−φ, −1/φ, 1/φ, τ±} modulo a good-reduction caveat. At τ± the O₇ block is the principal so(3) of g₂ and dim ≤ 42; (GI) there is not classified | `s4.vc_full_family_stabiliser` Th 4; `s4.pencil_jump_algebras` Th 3, Cor 4, Th 5 | pending; pending |
| VC | (VC) the 𝔷-projected native family is a vector operator for the su(2) | **f₁₃** | the 7 registry-typed su(2)'s of 𝔷; N_P, N_Q projected onto 𝔷 (proj N_P = −2f₁ + f₃ up to orientation). On the full families (VC) has no solution in all of so(20) | `s4.ih_selection_face_su2` Th 6; `s4.vc_full_family_stabiliser` Th 1 | Th 6 agreed (Lead, partial review); pending |
| Z_W | (Z_W) the 3-typed su(2) ideal of the minimal connected overgroup of A5's image on C inside the centraliser of W | **f₁₃**, = (VC) at the group level (§2) | C = ι₃ ⊕ H; overgroups inside Z_{SO(C)}(W) = SO(ι₃) × U(4)_J. Without W, (Z) is not single-valued (§2(f)) | written argument (§2), **not executed** | pending (new) |
| N3 | (N3) the su(2) preserves the native 3-forms on C | **f₁₃** (and the 3′-typed f₄) | 21 A5-orbit 3-forms, reaching all of (Λ³C*)^{A5} (dim 4). f₁ and f₃ preserve only ℝ·vol_ι₃; in a f₁ + c f₃ only the Lie diagonal preserves them | `s4.su2_3forms_joint_carrier` Th 2–3 | pending |
| N4 | (N4) the su(2) preserves the native 4-forms on C; also (N≤k), k ≥ 4 | **none** | 96 A5-orbit 4-forms. All have a nonzero part on the odd block ι₃ ⊗ Λ³H (rank 2), moved by f₁, f₃, f₄ and f₁₃ | `s4.su2_4forms_hidden8` Th 5 | pending |
| IS_H | (IS on H) the su(2) ideal of an irreducible stabiliser of an A5-invariant form on H | **f₃ only by the typing** (or declared √5 weights) | Preservation can never separate f₃ from f₄, in any degree ((ΛᵏH*)^{A5} = (ΛᵏH*)^{f₃⊕f₄}). Native orbit 4-forms have stabiliser so(4)_V (90; reducible; f₃ and f₄ both ideals) or u(4)_J (4; irreducible; no su(2) ideal). Ω_{f₃} is a ℚ(√5)-combination of native forms, not a multiple of a rational one, and σ(√5 ↦ −√5) sends it to Ω_{f₄}. Not covered: weights ±2, ±4 outside Π₀ = ker W | `s4.su2_4forms_hidden8` Th 1–4 | pending |
| IS_C | (IS on C) an irreducible stabiliser of an A5-invariant form on C | **none** | Every stabiliser in so(C) is reducible: executed for the native 3-forms (block diagonal, dims 9 and 12). In general it follows from χ_C ≠ any spin-5 pull-back plus the cited list of 11-dim irreducibles | `s4.su2_3forms_joint_carrier` Th 4 | pending |
| I_h | (I_h) I_h-stability | **all three**, {f₁, f₃, f₁₃} | exactly 3 of the 7 registry-typed su(2)'s are I_h-stable (b = 0); the other 4 are two su(2)_L ↔ su(2)_R pairs swapped by P | `s4.ih_selection_face_su2` Th 2(c) | agreed (Lead) |
| NA | (NA) contained in the native face algebra Lie{O1_k} = Lie{O2_k} = so(1^⊥) | **all three**, the same set as I_h | Th 4(c) there: the two unrelated conditions cut out the same three | `s4.ih_selection_face_su2` Th 4 | agreed (Lead) |
| CZ | (CZ) the gauge algebra is a centraliser, or a double centraliser | **none** | Every centraliser in so(20) or in S that contains W and 𝔤₃′ contains all of so(K) (28-dim) | `s4.centraliser_w_colour_3form` Th 3 (re-executed, chained) | pending |
| Gen | (Gen) generated by a listed native operator set | **none** | No listed native set generates a 12-dim algebra (so(11), so(8)/su(4)/u(4), so(19), 53, 50, 20, 42, S = 123) | `s4.p43_generation_consolidated` (generation obstruction) | pending |

**Tally.**
- **f₁**: (GI), and only off the finite set F.
- **f₁₃**: (VC), (Z_W) and (N3). These are one mechanism, not three independent votes (§2(e) and §3).
- **f₃**: no principle gives it from rational native data. It is reached only through the typing 3 vs 3′, or through
  declared √5 weights.
- **All three**: (I_h), (NA).
- **None**: (N4), (IS on C), (CZ), (Gen).

**Corollary (the su(2) after the table).** No principle tested on the face space is at the same time
- native: no declared weights, no choice of pencil member, no projection;
- stable: under raising the degree, and along the native pencil;
- single-valued.

The su(2) is therefore **not decided by the native data tested so far**. It depends on the principle:
- **f₁** under (GI);
- **f₁₃** under the W-centraliser group principle (Z_W), whose infinitesimal and degree-3 forms are (VC) and (N3).

The team does not choose between them. This is the open "Decision for Con" for P4 in `PROGRAMME.md`.

## 2. The minimal-connected-overgroup row (Z_W): a written argument, not executed

The 04:12 RESUME proposed "the Zariski closure of A5's image in SO(C)". That phrasing is wrong, and plainly so: a finite group is
Zariski-closed, so its Zariski closure is itself. The meaningful object is a **minimal connected (closed) overgroup** of the
image Γ := ρ_C(A5) ⊂ SO(C). The principle is:

> **(Z_W)** The su(2) is the 3-typed simple ideal of Lie(G), where G is a minimal connected subgroup of the centraliser
> Z_{SO(C)}(W) containing Γ.

Below, "standard" marks textbook facts that are cited, not executed. Nothing in this section is executed by the certificate.

- **(a) The hidden 8 as V ⊗ ℝ².**
  - End_{A5}(H) = M₂(ℝ) (established, `s4.face_hodge_complex_structure`), so H ≅ V ⊗ ℝ², where V is the real 4 and A5
    acts trivially on ℝ². J is 1 ⊗ j, with j² = −1.
  - so(H) = Λ²V ⊗ S²ℝ² ⊕ S²V ⊗ Λ²ℝ². By the established P4.1 facts this is (3 ⊕ 3′) ⊗ S²ℝ² ⊕ (1 ⊕ 4 ⊕ 5) ⊗ Λ²ℝ².
    So the 3-typed elements are L(x) ⊗ s and the 3′-typed elements are R(x) ⊗ s, with s ∈ S²ℝ² and so(V) = su(2)_L ⊕ su(2)_R.
  - f₃ and f₄ lie in u(4)_J (chained), so they commute with 1 ⊗ j. The only symmetric s commuting with j are the scalars.
    Hence f₃ = su(2)_L ⊗ 1 and f₄ = su(2)_R ⊗ 1, and so(4)_V = f₃ ⊕ f₄ = so(V) ⊗ 1.
  - By the double commutant theorem, ρ_H(A5) ⊂ End(V) ⊗ 1. A5 is perfect, so ρ_H(A5) ⊂ SO(V) ⊗ 1 = exp(f₃ ⊕ f₄) =: SO(4)_V.
- **(b) The centraliser of W.** W = 0 ⊕ √15 J on C, so Z_{SO(C)}(W) = SO(ι₃) × U(4)_J.
- **(c) In U(4)_J the minimal connected overgroup of ρ_H(A5) is unique, and it is SO(4)_V.**
  - A5 acts irreducibly on (H, J) ≅ V ⊗ ℂ, because 4 is absolutely irreducible. Let G be a connected overgroup. A5 is perfect,
    so ρ_H(A5) ⊂ [G, G], which is a connected semisimple irreducible subgroup of SU(4).
  - Up to conjugacy that subgroup is SU(4), Sp(2), SU(2) ⊗ SU(2) = SO(4), or SU(2) in spin 3/2 (standard).
  - Sp(2) is excluded: 4 is of real type, so there is no A5-invariant symplectic form.
  - Spin 3/2 is excluded: it is faithful on SU(2), and A5 does not embed in SU(2), whose only involution is −1.
  - An SO(4) containing ρ_H(A5) is SO of an A5-stable real form of V ⊗ ℂ. Those real forms are e^{iθ}V, because the
    equivariant complex-linear maps are scalars. So it is SO(4)_V.
  - SU(4) contains SO(4)_V. Hence every connected overgroup contains SO(4)_V.
- **(d) Goursat in SO(ι₃) × U(4)_J.**
  - Let G be minimal and N₁ = G ∩ (SO(ι₃) × 1). N₁ is normal in SO(3), so N₁ = 1 or SO(3). If N₁ = SO(3), then
    G ⊇ SO(ι₃) × SO(4)_V, which has dimension 9 and contains the 6-dim G₁ below, so G is not minimal.
  - So G is the graph of a surjection φ from p₂(G) onto SO(ι₃). Its part over SO(4)_V is already a connected overgroup,
    so by minimality p₂(G) = SO(4)_V and ker φ is SU(2)_L or SU(2)_R (mod ±1).
  - Through π_R this is impossible: A5 acts on f₄ as 3′ and on ι₃ as 3.
  - Through π_L it is unique: φ = ψ ∘ π_L, where ψ ∈ SO(3) intertwines the two 3's. ψ exists, and it is unique because the
    centraliser of an irreducible 3 in SO(3) is trivial.
  - Hence G = G₁ := {(ψπ_L(b), b) : b ∈ SO(4)_V}. Lie(G₁) is the graph of the A5-equivariant Lie isomorphism f₃ → f₁,
    plus f₄. That is **Lie(G₁) = f₁₃ ⊕ f₄**, since f₁₃ is the unique diagonal ray (`s4.su2_3forms_joint_carrier` Th 3,
    `s4.ih_selection_face_su2` Th 5).
  - **(Z_W) selects f₁₃, uniquely.**
- **(e) Is it (VC) restated? Yes, on the candidate set.**
  - G₁ acts on f₁ ⊕ f₃ ≅ 3 ⊗ ℝ² by Ad as SO(3) ⊗ 1. So every A5-equivariant family M(x) = a f₁(x) + c f₃(x) is
    G₁-equivariant: Ad(γ)M(x) = M(R(γ)x). Differentiating gives [f₁₃(y), M(x)] = M(y × x) in the vector-operator
    normalisation, which is (VC).
  - Conversely, (VC) on a single M with ac ≠ 0 forces the diagonal ray [μ₃ : μ₁]. The native projections have ac ≠ 0:
    −2f₁ + f₃ and (1 − √5)f₁ + (23/4 + 11√5/4)f₃ (executed, `s4.ih_selection_face_su2` Th 5–6).
  - So (VC)∘proj_𝔷 is the derivative of (Z_W). The two select f₁₃ for the same reason, and (Z_W) is **not an independent
    vote**.
  - What (Z_W) changes is the premise. It needs no native family and no projection onto 𝔷: only the A5 action on C, and
    W. That removes the "why project onto 𝔷 first" gap of (VC) (`s4.ih_selection_face_su2`, What stays open 3). It
    replaces it with two declared choices: the carrier C, and "minimal connected overgroup". It is still a named postulate.
- **(f) W is essential.**
  - Along the 3′ frame, spin 3 restricts to A5 as 3 ⊕ 4 (standard branching L = 3 → 3′ ⊕ 4 along the 3 frame). Take any
    orthogonal splitting ℝ² = ℓ₁ ⊕ ℓ₂. Then G′_ℓ := {(spin3(π_R h), h) : h ∈ SO(V ⊗ ℓ₂)} acts on
    (ι₃ ⊕ V⊗ℓ₁) ⊕ V⊗ℓ₂. It is a 6-dim connected overgroup of Γ, and it is minimal.
  - Its 3-typed ideal is su(2)_L on V ⊗ ℓ₂ alone, which does not commute with W. So without the W-centraliser condition,
    (Z) is not single-valued: there is a circle of extra answers, none of them a candidate.
  - The W-condition is the one that already defines the candidates, since 𝔷 = z(ℝW ⊕ 𝔤₃′). So (Z_W) adds no premise
    beyond the candidate definition, the carrier and minimality.

## 3. Why the f₁₃ votes coincide, and why (N3) does not survive degree 4 (argued, partly executed)

- **Degree 3.** (N3) is executed: f₁₃ ⊕ f₄ = Lie(G₁) preserves all four A5-invariant 3-forms on C. So
  (Λ³C*)^{A5} ⊆ (Λ³C*)^{G₁}, and Γ ⊂ G₁ (§2) gives equality. (N3) selects exactly the su(2) ideals of Lie(G₁), namely f₁₃
  and f₄, which is the executed answer.
- **Degree 4.**
  - G₁ contains ε = (1 on ι₃, −1 on H), the image of −1 ∈ SU(2)_L. ε is not in Γ, because ρ_C(A5) ≅ A5 has trivial centre.
  - ε acts by −1 on ι₃ ⊗ Λ³H. So the two A5-invariants in that odd block (executed, rank 2) are not G₁-invariant, and f₁₃
    moves them. That is the executed (N4) = none.
  - "Preserves the native k-forms" agrees with (Z_W) exactly while (ΛᵏC*)^{A5} = (ΛᵏC*)^{G₁}. That holds at k = 3 and
    fails at k = 4.
- **(GI).** (GI) is the only selecting row computed in an algebra without W. Lie{N_τ} is generated by P-even families,
  and W is P-odd (`s4.ih_selection_face_su2` Th 1(a)). Every f₁₃ row is evaluated inside the W-centraliser. This is a
  description of where the rows differ, not a theorem about why.

## Proof (of the table)

Each row other than Z_W is the cited theorem, quoted at its own scope. The certificate re-executes these certificates (each
in its own folder; exit 0; its PASS line; no FAIL line):

| Certificate | Its result's review state |
|---|---|
| `s4.ih_selection_face_su2` | partial |
| `s4.vc_full_family_stabiliser` | pending |
| `s4.pencil_jump_algebras` | pending |
| `s4.su2_3forms_joint_carrier` | pending |
| `s4.su2_4forms_hidden8` | pending |
| `s4.p43_generation_consolidated` | pending |

Through them it also re-executes `s4.centraliser_w_colour_3form` (three times), `s4.pencil_generation_with_w`,
`s4.native_3forms_colour_pencil` and the established `s4.a5_stable_su3_census`.

It then requires, for each row, the exact lines its claim rests on, for example:
- "only su(2) ideal f1, so (GI) selects f1 there" (GI);
- "vector operators for exactly one of the 7 (the diagonal f1 + f3/mu), the full families for none." (VC);
- "'(N4) preserves the native 4-forms on C' selects none" (N4).

It also requires the I_h counts "I_h-STABLE" × 3 and "swapped by P" × 4. 51 named checks. Row Z_W is the written argument
of §2. It is printed as "not executed" and has no check.

## Scope (the hypotheses this holds under)

- Face space ℝ²⁰ with the face metric, A5 = the 60 face rotations, W, P, the hidden 8 H, ι₃, C, and the candidate set
  of `s4.centraliser_w_colour_3form` Th 2, all as chained.
- Each row holds at the scope stated in its own result and repeated in the table, and no further. Examples: (GI) at τ± is
  not classified; (IS on H) outside Π₀ is not covered; (Gen) covers only the listed native sets.
- "Native" means built from oriented incidence, W, P and the pentagon/pentagram operators, with rational weights. Forms
  with √5 weights are declared combinations.
- Not covered: larger carriers (H64, the Q55 2I/Hopf carrier), and any principle not in the table.

## Prior-work ledger

| Source | Scope | Status | Executed here? |
|---|---|---|---|
| `claude_team/results/2026-12-06_s4_ih_selection_face_su2/` | 7 registry-typed su(2)'s; I_h → 3; native face algebra so(1^⊥); (VC) on projections → diagonal | partial (Lead: Th 1(a), 2(a)–(c), 4, 5, 6 agreed) | re-executed (rows VC, I_h, NA) |
| `claude_team/results/2026-12-06_s4_vc_full_family_stabiliser/` | full families: (VC) unsolvable in so(20); Lie{N_P} = Lie{N_Q} = so(9) ⊕ f₁ ⊕ g₂ | pending | re-executed (rows GI, VC) |
| `claude_team/results/2026-12-06_s4_pencil_stabiliser/` | exact jump set of the pencil stabiliser | pending | chained only (through the pencil chain) |
| `claude_team/results/2026-12-07_s4_pencil_jump_algebras/` | Lie{N_τ} at the jumps; (GI) τ-dependent; cofinite generic statement | pending | re-executed (row GI) |
| `claude_team/results/2026-12-07_s4_pencil_generation_with_w/` | Th 6: τ± ∈ F; F modulo good reduction | pending | re-executed (chained) |
| `claude_team/results/2026-12-13_s4_centraliser_w_colour_3form/` | the four candidates in 𝔷_S(W); no centraliser principle | pending | re-executed (chained ×3; rows CAND, CZ) |
| `claude_team/results/2026-12-13_s4_p43_generation_consolidated/` | generation obstruction; the su(2) one of three | pending | re-executed (rows CAND, Gen) |
| `claude_team/results/2026-12-13_s4_su2_3forms_joint_carrier/` | (N3) → f₁₃, f₄; (IS on C) empty | pending | re-executed (rows N3, IS_C) |
| `claude_team/results/2026-12-14_s4_su2_4forms_hidden8/` | (N4) → none; (IS on H) → f₃ by typing only; Th 1 every degree | pending | re-executed (rows N4, IS_H) |
| `claude_team/results/2026-12-04_s4_face_hodge_complex_structure/` | End_{A5}(H) = M₂(ℝ), J = W/√15 | established | cited in §2(a); not re-run |
| `claude_team/results/2026-12-04_s4_gl4_colour_closure/` (P4.1) | Λ²4 = 3 ⊕ 3′, Sym²4 = 1 ⊕ 4 ⊕ 5 | established | cited in §2(a); not re-run |
| `claude_team/literature/a5_in_su3.md` (scout) | 3′ ⊕ 5 = classical SU(3) adjoint branching along A5 ⊂ SO(3) | literature | cited for the branching convention in §2(f) |
| `PROGRAMME.md` "Decisions for Con" | P4: which principle picks the su(2) | open (Con) | this table is the input to that decision |
| Archive search (`docs/RESEARCH_STATE.md`, `research_archive/**`, `RESEARCH_LOG.md`, `claude_team/**`) for "minimal connected", "overgroup", "Zariski", "su(2) selection", "weak su(2)" | No prior treatment of an su(2)-selection principle on the face space. Hits: Q161 (`research_archive/2026-11-17_q161_full_ew_source_covariance/`) is a conditional electroweak SU(2)_L × U(1)_Y covariance construction on the Q125/Q96 carrier, a declared structure on another carrier. "Zariski" occurs only in unrelated matrix lemmas (`research_archive/2026-11-27_left_to_solve/`, the RH swarm). Q23 is the registry typing itself (an A5-natural T₃ is a dead end) | conditional / unrelated | searched; nothing to run |

## What stays open

1. **Row Z_W executed.** The one check §2 rests on that is not yet executed:
   - [f₃ ⊕ f₄, End_{A5}(H)] = 0 (six 8 × 8 matrices against four), and ρ_C(a), ρ_C(b) ∈ G₁ for the two generators.
   - The second follows from the first plus the chained A5-equivariance of f₁ and f₃ on the same ℝ³.
   - This is a short exact computation for the red team's review, or for a later s4 session if the Lead asks. It was not run
     here, per the directive.
2. **Con's decision.** Which principle, if any, the programme adopts for the su(2): (GI) → f₁, (Z_W) (≡ (VC), and (N3)
   at degree 3) → f₁₃, or the typing → f₃. Until then s4 stands down on the su(2), per the directive.
3. **Larger carriers.** Whether the su(2) is decided at all on the face space, or only on a larger carrier (H64, Q55), is
   untouched. So is (GI) at τ±, and (IS on H) outside Π₀ (weights ±2, ±4).

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
