# The su(2) and the forms on its carriers: every A5-invariant form on the hidden 8 (any degree) is preserved by f₃ and f₄ alike; the native 4-forms on H have only the stabilisers so(4)_V and u(4)_J; Ω_{f₃} needs √5 weights and is mirrored by Ω_{f₄}; and on C = ι₃ ⊕ H every native 4-form is moved by all four su(2) candidates, so the 3-form selection of the diagonal does not survive degree 4.

- Problem: P4.3 (acceptance (c)), the su(2); RESUME question of 2026-12-13 23:05 (native 4-forms on H, Ω_{f₃})
- Lane: s4
- Type: CLASSIFICATION + OBSTRUCTION
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-14 (exit 0, 24.9 s, 3500 named checks, 160 distinct). Chains on the full re-execution of
  `s4.centraliser_w_colour_3form` (82 checks), which chains `s4.pencil_generation_with_w` → `s4.pencil_jump_algebras`.
  Team CI: see the s4 notebook entry.
- Check: `s4.su2_4forms_hidden8`

## Setting

- Face space ℝ²⁰ with the face metric; A5 = the 60 face rotations. ℝ²⁰ = 1 ⊕ K ⊕ ι₃ ⊕ H.
  - H = im Ph, the hidden 8 (A5-character 2χ₄). Ph and W are **rational** in the face basis, so H has a rational frame
    (A1–A2). J = W/√15 (W² = −15 on H, A6).
  - ι₃ is the face 3 (irrational subspace); C := ι₃ ⊕ H (dim 11), the joint carrier of the candidates.
- The su(2) candidates (chained, `s4.centraliser_w_colour_3form` Th 2): f₁ = so(ι₃), f₃ ⊂ u(4)_J (type 3),
  the Lie diagonal f₁₃ = μ₃f₁ + μ₁f₃, and f₄ = conj f₃ ⊂ u(4)_J (type 3′).
- so(4)_V := f₃ ⊕ f₄. It is rational: Re f₃ and Im f₃ (f₃ = Re + √5 Im) are 6 independent rational matrices whose
  ℚ(√5)-span is f₃ ⊕ f₄ (A7–A9). f₃ and f₄ each act on H as the imaginary quaternions: X_a² = −λ (one λ ∈ ℚ(√5),
  λ > 0) and X_aX_b = −X_bX_a (A10–A11), so H ≅ ℍ² for each.
- **Native forms**: the A5-orbit forms on ℝ²⁰ (oriented sums over an orbit of face k-subsets, weights ±1) and their
  rational combinations. Their restrictions to H are rational in the rational frame of H.

## Statement

**Theorem 1 (A5-invariant forms on H = so(4)_V-invariant forms, every degree; exact, B1–B2).** For every k = 1..8,

  (Λᵏ H*)^{A5} = (Λᵏ H*)^{f₃ ⊕ f₄},

with dimensions 0, 1, 0, 6, 0, 1, 0, 1 (k = 1..8): Poincaré polynomial 1 + t² + 6t⁴ + t⁶ + t⁸. Hence every A5-invariant
form on H, of any degree, native or not, is preserved by f₃ **and** by f₄. No preservation principle on H can separate
f₃ from f₄ (or from f₃ ⊕ f₄).

**Theorem 2 (native 4-forms on H; exact, C1–C4, E2–E3b).**
- The 96 A5-orbits on the 4845 face quadruples all have nonzero oriented sum; they are a basis of (Λ⁴ℝ²⁰)^{A5}
  (dimension 96 by the exact character).
- Restricted to H: 94 are nonzero, and they span all of (Λ⁴H*)^{A5} (rank 6).
- Their stabilisers in so(H) (dim 28) are of exactly two types:

| Type | Orbits | dim | Irreducible on H | contains W | f₃ ideal | f₄ ideal |
|---|---|---|---|---|---|---|
| so(4)_V = f₃ ⊕ f₄ | 90 | 6 | no (H = V ⊕ V) | no | yes | yes |
| u(4)_J (restriction is a multiple of ω_W²) | 4 | 16 | yes | yes | no | no |

**Theorem 3 (Galois mirror; Ω_{f₃} is not native up to scale; exact, A7, D3–D4, E2, E6–E11).**
- (a) Conjugation σ: √5 ↦ −√5 maps f₃ to f₄ in the rational frame. The stabiliser of a rational form is σ-stable, so
  for every native form on H, f₃ is an ideal of its stabiliser iff f₄ is. Executed for all 94 nonzero orbit forms (E2).
- (b) Ω_{f₃} := Σ_a ω_{X_a} ∧ ω_{X_a} (X_a the A5-equivariant basis of f₃; the quaternionic-Kähler form of the ℍ²-structure
  of f₃) is A5-invariant (D2). Its stabiliser has dimension 13 and equals f₃ ⊕ sp(2)_{f₃}, where
  sp(2)_{f₃} = z_{so(H)}(f₃) = f₄ ⊕ ℝW ⊕ f₄·Sym₀(End_{A5}H) (E6–E10; End_{A5}H has dim 4, E7–E8). f₃ is its sp(1) ideal;
  f₄ is **not** an ideal (E11). Symmetrically for Ω_{f₄} = σΩ_{f₃}.
- (c) Ω_{f₃} and Ω_{f₄} are independent over ℚ(√5) (D3), so Ω_{f₃} is not a multiple of any rational form, native or
  not. It is a ℚ(√5)-combination of native orbit forms (D4), with irrational weights.

**Theorem 4 (the weight-0 plane; exact D5–D9, E12–E16, with one argued step).**
- W² acts on the 6-dim (Λ⁴H*)^{A5} with eigenvalues 0, −60, −240, twice each (J-weights 0, 0, ±2, ±4; D9).
- Π₀ := ker W there is a rational plane containing ω_W², Ω_{f₃} and Ω_{f₄} (D6–D7); ω_W² is a rational combination of
  Re Ω_{f₃} and Im Ω_{f₃}.
- 𝔨 := f₃ ⊕ f₄ ⊕ ℝW (dim 7) acts **irreducibly** on H (so(4)_V alone does not), and kills Π₀ (E12–E14).
- Every nonzero Φ ∈ Π₀ has stab(Φ) = 𝔨, except on exactly three rays:

| Ray | Stabiliser | dim | su(2) ideals |
|---|---|---|---|
| generic (incl. every rational point except [ω_W²]) | 𝔨 = f₃ ⊕ f₄ ⊕ ℝW | 7 | f₃ and f₄ |
| [ω_W²] (rational) | u(4)_J | 16 | none |
| [Ω_{f₃}] (irrational) | f₃ ⊕ sp(2)_{f₃} | 13 | f₃ only |
| [Ω_{f₄}] (irrational) | f₄ ⊕ sp(2)_{f₄} | 13 | f₄ only |

All four stabilisers are irreducible on H.

**Theorem 5 (degree 4 on the joint carrier C; exact, F1–F9).**
- dim (ι₃ ⊗ Λ³H*)^{A5} = 2 (exact characters, F1). This is the odd block of (Λ⁴C*)^{A5} (dim 11, chained 23:05 B2).
- All 96 native orbit 4-forms have a nonzero ι₃ ⊗ Λ³H part on C, of rank 2: they reach the whole odd block (F2).
- Each of f₁, f₃, f₄ and the diagonal f₁₃ moves every one of the 96 (F3, F6). (Λ³H*)^{f₃} = (Λ³H*)^{f₄} = 0 (F4).
- Therefore **(N4) "the su(2) preserves the native 4-forms on C" selects none of the four candidates**, and neither
  does "(N≤k) preserves the native forms of every degree ≤ k on C" for any k ≥ 4.
- Control (F7–F9): the same block derivation, applied to the 21 native 3-forms on ι₃ ⊗ Λ²H, reproduces the chained
  23:05 result (f₁₃ kills every mixed part, f₁ does not). This confirms the sign conventions behind F6.

**Corollary (the su(2) after this session).**
- On H: forms cannot separate f₃ from f₄ by preservation (Th 1). "Ideal of the stabiliser" separates them only at the
  irrational rays Ω_{f₃}, Ω_{f₄} (Th 3–4). The irreducible stabilisers of single native orbit forms are u(4)_J, with
  no su(2) ideal at all (Th 2). On H the A5 typing alone (3 vs 3′) does what the forms cannot. The "third answer f₃ from
  (IS) on H" of the 23:05 RESUME exists only through a declared ℚ(√5) combination, and σ sends it to f₄.
- On C: the 23:05 selection of the diagonal by (N3) is a degree-3 phenomenon. At degree 4 the same principle selects
  nothing (Th 5).
- The su(2) stays one of {f₁, f₃, f₁₃}: (GI) gives f₁; (VC) gives f₁₃; (N3) gives f₁₃, but (N4) gives none; (IS) on H
  gives f₃ only through the typing or declared weights. No principle tested so far is both native and stable.

## Proof / construction

- Part A builds a rational frame of H from Ph's columns, coordinates by G⁻¹BᵀXB, and two generators a, b of A5
  (orders 2, 3, ab of order 5).
- Part B (Th 1): for each k it computes three exact ranks on Λᵏ: of the group block [a* − 1; b* − 1] (pullbacks by
  k×k minors), of the derivation block of so(4)_V, and of both together. Equal ranks give equal kernels.
  - Structural reason (argued, not needed for the proof): H ≅ V ⊗ ℝ² with A5 ⊂ SO(4)_V. By Cauchy,
    Λᵏ(V ⊗ ℝ²) = ⊕ S_λV ⊗ S_λ′ℝ² over λ in the 4 × 2 box.
  - Every SO(4)-constituent (j_L, j_R) of such S_λV has j_L + j_R ≤ 2. There A5 has no invariant except at (0, 0):
    spin ≤ 2 restricts irreducibly; (1,1) → 3 ⊗ 3′ = 4 ⊕ 5; (3/2,1/2) → 4_s ⊗ 2′ has no invariant.
- Part C (Th 2): orbit sums with orientation signs, and the restriction to H by exact integer 4×4 minors (2+2 Laplace,
  spot-checked against flint det, C2). Ranks are exact over ℚ.
- Part D (Th 3, 4): ω_X(u, v) = ⟨u, Xv⟩, wedge squares, ranks over ℚ(√5) by realification. The W² eigenvalues come
  from exact ranks of W² − λ on the 6-dim basis.
- Part E (Th 2–4):
  - Stabilisers are exact rational nullspaces of the 70 × 28 derivation system. Irreducibility on H ⟺ the self-adjoint
    commutant {Y : [Y, 𝔰] = 0, GY symmetric} is ℝ: a non-scalar self-adjoint Y in it has invariant eigenspaces, and an
    invariant subspace has a self-adjoint projector in it.
  - Ideal tests: [s, f] ⊂ f over ℚ(√5).
  - Th 4 "exactly": so(H) = f₃ ⊕ f₄ ⊕ ℝW ⊕ 9 ⊕ 6_L ⊕ 6_R as 𝔨-modules. The pieces are (1,0)₀, (0,1)₀, (0,0)₀, (1,1)₀,
    (1,0)_{±2} and (0,1)_{±2} (so(4)_V-type, J-weight): pairwise non-isomorphic real irreducibles (**argued**, standard).
  - A stabiliser containing 𝔨 is therefore 𝔨 plus a subset of {9, 6_L, 6_R}. A piece lies in stab(Φ) iff one nonzero
    element of it kills Φ.
  - For the representatives X₉ ∈ u(4)_J ∖ 𝔨, X_R ∈ z(f₃) ∖ 𝔨 and X_L ∈ z(f₄) ∖ 𝔨 (independent mod 𝔨, E15), the
    condition on Φ = xA₀ + yB₀ has rank 1 over ℚ(√5), and its ray is ω_W², Ω_{f₃} and Ω_{f₄} respectively (E16). The
    dimensions 16, 13 and 13 are executed (E4, E6).
- Part F (Th 5): a Laplace expansion along the ι₃ column gives the odd block T(ι_i, h_j, h_k, h_l). The candidates act
  block-diagonally: (X·T)_i = −Σ_m M_ι[m,i] T_m + D³(X_H)T_i, exactly over ℚ(√5), with the 3-form control F9.
  - Reason (argued): the connected groups of f₃, f₄ and f₁₃ contain ε = (1 on ι₃, −1 on H) (spin ½ on H, spin 1 on ι₃).
    ε acts on Λᵃι₃ ⊗ ΛᵇH by (−1)ᵇ, and f₁ = so(ι₃) has no invariant in ι₃.
  - In degree 3 the odd blocks carry no A5-invariant (chained B1), which is why (N3) could select. In degree 4,
    ι₃ ⊗ Λ³H carries two, of type (3/2, 3/2).

## Scope (the hypotheses this holds under)

- The face space ℝ²⁰ with the face metric, A5 = the 60 face rotations, the hidden 8 H and the joint carrier C as chained;
  the four candidates of `s4.centraliser_w_colour_3form` Th 2.
- "Native form" = A5-orbit forms with integer weights and their rational combinations (oriented incidence only).
  Forms built with √5 weights are "declared combinations", as in `s4.native_3forms_colour_pencil` Th 4.
- Th 1 holds for every degree on H. Th 2–4 are 4-forms on H. Th 5 is 4-forms on C (odd block).
- Not covered: the stabiliser classification on the whole 6-dim (Λ⁴H*)^{A5} outside Π₀. Spin(7)- and su(4)-type
  stabilisers are expected at the weight ±4 combinations; none was executed. Also not covered: larger carriers (H64,
  the Q55 2I/Hopf carrier).

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-13_s4_su2_3forms_joint_carrier/` | 3-forms on C; (N3) → f₁₃ (and f₄); no irreducible stabiliser on C; dim (Λ⁴H*)^{A5} = 6, (Λ⁴C*)^{A5} = 11 | review pending | not chained; its (N3) result is reproduced here as control F9 |
| `claude_team/results/2026-12-13_s4_centraliser_w_colour_3form/` | f₁, f₃, f₄, f₁₃; u(4)_J; W; the H frame | review pending | re-executed in full (chained) |
| `claude_team/results/2026-12-13_s4_p43_generation_consolidated/` | (GI) → f₁, (VC) → f₁₃; generation obstruction | review pending | not re-run |
| `claude_team/results/2026-12-04_s4_face_hodge_complex_structure/` | End_{A5}(H) = M₂(ℝ), J = W/√15 unique | established | not re-run; E7 reproduces dim End_{A5}H = 4 |
| `research_archive/urt_spin7_structural_closure_report.txt` | six-axis Hodge operator; hidden quartets as Clifford spinors; Spin(7)/KO-6 | archived | not run; a different object, with no form classification on H |
| Q106 / Q111 (`research_archive/2026-11-14_q111_global_charge_bundle/`) | "charged quaternionic band" (30 states) | archived | a different object; not run |
| s4 lock of session 22f9d5ec (2026-12-13 23:56) | claimed "A5-invariant forms on H are SO(4)_V-invariant; stabilisers contain f3+f4" | no output committed (stale lock) | this result executes that claim (Th 1) |

## What stays open

1. The stabiliser classification on the whole of (Λ⁴H*)^{A5} (weights ±2, ±4). Is there a rational Cayley form
   (stabiliser spin(7)), and does any irreducible stabiliser outside Π₀ have an su(2) ideal? This is finite: the same
   machinery with a 6-parameter pencil.
2. A principle that is native and stable under raising the degree. (N3) selects f₁₃ and (N4) selects nothing, so
   "preserves the native forms" is degree-dependent. A degree-free alternative to test: "the su(2) whose group
   contains the image of A5 on the carrier", i.e. the diagonal through which 2I acts on C (A5 ⊂ SU(2)_diag × SU(2)_R).
3. Whether the su(2) is decided at all on the face space, or only on a larger carrier (H64, Q55).

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
