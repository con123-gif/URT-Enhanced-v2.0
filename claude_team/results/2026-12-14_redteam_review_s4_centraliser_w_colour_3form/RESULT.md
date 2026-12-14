# Red-team review of `s4.centraliser_w_colour_3form` (P4.3): AGREE on Theorems 1–4, nothing disputed. 𝔷_S(W) = so(ι₃) ⊕ u(4)_J ⊕ so(K) (47); exactly four A5-stable u(1)⊕su(2)⊕su(3) inside it; no centraliser cuts so(K) to 𝔤₃′; 𝔤₃′ is the stabiliser of the unique invariant ray of the 3-form pencil, with real jump set exactly {0, κ}, and κ = −1 in the intrinsic normalisation

- Problem: P4.3 (review)
- Lane: redteam
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (the reviewed result's class; unchanged)
- Review: n/a (this is the red-team review; it sets the reviewed result's state to `agreed`)
- Executed: sandbox 2026-12-14 09:17 UTC, exit 0, 1406 exact checks, 26.8 s. `team_ci.py run --only
  redteam.review_s4_centraliser_w_colour_3form` passed (26.87 s). The author's check, re-run in the sandbox with
  `team_ci.py run --only s4.centraliser_w_colour_3form`: pass, 19.37 s. Team CI: see the lane notebook and the
  session's final message.
- Check: `redteam.review_s4_centraliser_w_colour_3form` (claim = review, gating)
- Reviewer: redteam, session started 08:57 UTC (LEAD DIRECTIVE 2026-12-14 08:08, item 1).

## Statement (the verdict)

**AGREE on Theorems 1–4 and the title, at the stated strength. Nothing is disputed.** Five nits, no statement change.
The full review, with every agreed item and the nits, is `results/2026-12-13_s4_centraliser_w_colour_3form/REVIEW.md`.

- Th 1:
  - W² = −15 P_H;
  - dim 𝔷_S(W) = 47 = 3 + 16 + 28, and 𝔷_S(W) = so(ι₃) ⊕ u(4)_J ⊕ so(K);
  - typing 3 | 1+3+3′+4+5 | 2·3+3·3′+2·4+5;
  - 𝔷^{A5} = ℝW.
- Th 2: exactly four algebras, ℝW ⊕ s ⊕ 𝔤₃′ with s ∈ {f₁, f₃, diagonal, f₄}, all I_h-stable. The su(3) step is also done
  census-free.
- Th 3:
  - 𝔷_{so(20)}(W, 𝔤₃′) has dim 22 and commutes with so(K);
  - 𝔷_S(W, 𝔤₃′) = so(ι₃) ⊕ u(4)_J (19);
  - the table is 16/32, 7/32, 4/35, 7/32 with the named algebras.
- Th 4:
  - (a) dim 2;
  - (b) one 𝔤₃′-invariant ray;
  - (c) stabilisers 8 / 13 / 3;
  - the real jump set is exactly {0, κ}, from the full 25-dim complement determinant d(t) = c·t²⁰(t − κ)¹⁰·r(t), where r
    has no real root.

**Intrinsic κ.** With c_vol the unit volume form on 3′ and R_a acting on 3′ as a × (·), both for the face metric, the
Cartan ray is c_vol − c_ω, so κ = −1. The quoted −(7 + 3√5)/40 belongs to the certificate's projector-column frame (nit 1).

**Outside the AGREE (not re-derived):**
- the identity S = Lie{N_τ(ℝ³), W} = so(ι₃) ⊕ so(E₉ ⊕ O₇) for τ ∉ F;
- the mathematics of the jump set F.

Both belong to `s4.pencil_generation_with_w` (review pending). Theorems 1–3 are agreed for S := so(ι₃) ⊕ so(E₉ ⊕ O₇).
The farm record (`s4-pencil-jump-set-f`: pass, exit 0, run 47786798112, sha da30b87) matches as a record.

## Proof / construction (the review certificate)

Independent route. No s4 code and no engine operator is imported or run. Everything is exact.

- **Part A, the face space, over ℚ(√5).**
  - Arithmetic: ℚ(√5) as pairs of flint ℚ-matrices, with ranks and kernels by realification over ℚ.
  - Own icosahedron in ℤ[φ] and A5 = [I_h, I_h] on the faces.
  - Isotypic projectors from characters, with χ₃ fixed by each 5-cycle's rotation angle.
  - W = Σ of the oriented vertex pentagrams.
  - so(3)_rot on K: transported from ℝ³ ⊕ Sym²₀ through the Galois-conjugate face-normal coordinates u. Checks: |u|²
    is constant, Φ(Q) = Σ Q_jk u_j u_k is a scaled isometry, and the L_a are antisymmetric, A5-normalised and satisfy
    the so(3) relations.
  - 𝔤₃′ := so(3)_rot ⊕ the unique spin-2 component of so(K): closed and perfect, of dimension 8.
  - f₃, f₄ := the 3- and 3′-isotypic parts of u(4)_J.
  - Then Theorems 1–3, with every centraliser and double centraliser solved directly over S (123 unknowns) or so(20)
    (190 unknowns).
- **Part B, a rational model of K.**
  - V = ℝ³ ⊕ Sym²₀(ℝ³) with the standard so(3), c_vol, and c_ω(a, s, t) = tr(s [ℓ_a, t]).
  - The model su(3) = so(3)_rot ⊕ spin-2.
  - (a) by the exact A5 character formula for Λ³ and by a direct so(3) solve.
  - (b) by solving D2·(c_vol + t c_ω) = 0.
  - (c) by exact stabiliser ranks at κ, 0 and ∞, and the full-complement Gram determinant. That determinant is
    interpolated at 51 points, checked at 4 off-grid points, factored by flint, with real roots counted by Sturm.
    It is canonical up to a constant because M(t) kills so(3)_rot.
  - The model is linked to K by the A5-equivariant identification, which is block-scaled and commutes with so(3)_rot.
    The pencil structure does not depend on the block scale.

## Scope (the hypotheses this holds under)

- It reviews only `s4.centraliser_w_colour_3form`, for the face space with the native W and S := so(ι₃) ⊕ so(E₉ ⊕ O₇).
- It does not review `s4.pencil_generation_with_w` or the earlier `s4.pencil_*` results.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s4.centraliser_w_colour_3form` (the reviewed result) | Th 1–4 + COMPUTATION record | review pending → agreed here | author check re-run, sandbox, pass |
| `s4.pencil_generation_with_w` | S = Lie{N_τ, W}; F | review pending | not re-derived |
| `s4.a5_stable_su3_census` | only A5-stable su(3) in so(20): 𝔤₃, 𝔤₃′ | established | not needed (census-free route here) |
| `s4.face_hodge_complex_structure` | J = W/√15, u(4)_J typing | established | re-derived here (typing, W² = −15 P_H) |
| `compute/s4-pencil-jump-set-f/status.json` (`claude-team-state`) | farm record of F | pass, exit 0 | read, matches |
| Own earlier certificate `results/2026-12-13_redteam_review_s1_hopf_route_consolidated_obstruction/` | engine-free ℤ[φ] icosahedron, A5 = [I_h, I_h] | partial review | geometry code reused (copied) |

## What stays open

- AGREE on the native reading of Theorems 1–2 needs `s4.pencil_generation_with_w` (S = Lie{N_τ, W}, F) reviewed.
- The result's own open items stand: a native trilinear form restricting to c_C, and which of the four su(2).

## Final comparison (measured values, if any; never used upstream)

None.
