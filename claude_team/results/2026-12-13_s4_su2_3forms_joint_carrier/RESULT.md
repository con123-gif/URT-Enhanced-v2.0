# The su(2) on the joint carrier C = ι₃ ⊕ H: the native 3-forms reach all 4 invariant 3-forms on C. Among the registry-typed candidates, exactly the Lie diagonal μ₃f₁ + μ₁f₃ preserves them (f₁ and f₃ preserve only vol_ι₃). The irreducible-stabiliser principle that selects the colour su(3) has no solution on C.

- Problem: P4.3 (acceptance (c)), item 1 of "What stays open" in `s4.p43_generation_consolidated`: the su(2)
- Lane: s4
- Type: CLASSIFICATION + OBSTRUCTION
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-13 (exit 0, 25.5 s, 125 named checks, 25 distinct). It chains on the full re-execution of
  `s4.centraliser_w_colour_3form` (82 checks), which chains `s4.pencil_generation_with_w` → `s4.pencil_jump_algebras`.
  Team CI: see the s4 notebook entry.
- Check: `s4.su2_3forms_joint_carrier`

## Setting

- The face space ℝ²⁰ = 1 ⊕ K ⊕ ι₃ ⊕ H, with the face metric. A5 is the 60 face rotations.
  - K = O₇:3′ ⊕ E₉:5 is the colour carrier.
  - ι₃ is the face 3 (P-odd).
  - H = E₉:4 ⊕ O₇:4 is the hidden 8 (A5-character 2χ₄, complex structure J = W/√15).
- The su(2) candidates are those of the chained Th 2 (`s4.centraliser_w_colour_3form`): the A5-stable su(2) in
  ℝW ⊕ s ⊕ 𝔤₃′ ⊂ 𝔷_S(W).
  - Registry-typed (type 3): f₁ = so(ι₃) on ι₃, f₃ ⊂ u(4)_J on H, and the Lie diagonal f₁₃ = μ₃f₁ + μ₁f₃.
  - 3′-typed: f₄ = conj f₃ on H.
- **Joint carrier** C := ι₃ ⊕ H (dim 11) = (1 ⊕ K)^⊥.
  - It is the smallest subspace that holds every candidate: f₁ acts on ι₃ only, f₃ and f₄ on H only, and all four
    kill 1 ⊕ K (A3–A4).
- **Native 3-forms** are the 21 A5-orbit forms on ℝ²⁰, a basis of all A5-invariant 3-forms
  (`s4.native_3forms_colour_pencil` Th 1, rebuilt here, C1). r(T) := T|_C.

## Statement

**Theorem 1 (invariant 3-forms on C; exact characters, B1).** dim (Λ³C*)^{A5} = 4. By blocks:

| Block | Dimension |
|---|---|
| Λ³ι₃ (vol_ι₃) | 1 |
| Λ²ι₃ ⊗ H | 0 |
| ι₃ ⊗ Λ²H | 3 |
| Λ³H | 0 |

In particular there is no A5-invariant 3-form on H alone, the carrier of f₃. Recorded for the next question (B2):
dim (Λ⁴C*)^{A5} = 11 and dim (Λ⁴H*)^{A5} = 6.

**Theorem 2 (the native forms reach everything; C2–C4).**
- r maps the 21 orbit forms onto all of (Λ³C*)^{A5}: exact rank 4.
- Every restriction has zero Λ²ι₃⊗H and Λ³H parts.
- All 21 have a nonzero mixed part (ι₃ ⊗ Λ²H). 18 have a vol_ι₃ part, and none restricts to 0.
- vol_ι₃ is itself the restriction of a native 3-form (a combination of orbit forms).

**Theorem 3 (3-form invariance selects the diagonal; D1–D4).** Let N_C = r((Λ³ℝ²⁰*)^{A5}) = (Λ³C*)^{A5}. Then:

| Candidate | Type | Native forms on C it preserves |
|---|---|---|
| f₁ | 3 | exactly ℝ·vol_ι₃ (1 of 4) |
| f₃ | 3 | exactly ℝ·vol_ι₃ (1 of 4) |
| f₁₃ = μ₃f₁ + μ₁f₃ | 3 | all of N_C (4 of 4) |
| f₄ = conj f₃ | 3′ | all of N_C (4 of 4) |

- In the pencil a f₁ + c f₃ (matched equivariant bases), exactly the Lie ratio [a:c] = [μ₃:μ₁] preserves N_C.
  - The condition is linear in (a, c).
  - f₁ alone fails (D1), and an off-Lie ratio fails (D4).
- Every one of the 21 orbit forms has a nonzero mixed part (Th 2), so f₁ and f₃ preserve none of them individually. f₁₃
  and f₄ preserve each of them.
- So the principle **(N3), "the su(2) preserves the native 3-forms on its joint carrier"**, selects the diagonal
  μ₃f₁ + μ₁f₃ among the registry-typed candidates. That is the candidate (VC) selects, and not the one (GI) selects
  (f₁). Among all four candidates it leaves f₁₃ and the 3′-typed f₄. The registry typing removes f₄.

**Theorem 4 (no irreducible stabiliser on C; obstruction).** For every nonzero A5-invariant k-form ω on C (1 ≤ k ≤ 10),
stab_{so(C)}(ω) acts **reducibly** on C. So the principle that selects the colour su(3) (an irreducible stabiliser of a
native form, `s4.p43_generation_consolidated` item 3) has no solution on the su(2)'s joint carrier.

- Executed for every native orbit form and a generic native combination (E2): stab_{so(C)} equals its block-diagonal
  part in so(ι₃) ⊕ so(H), so it preserves ι₃.
  - Dimensions: 9 for 17 orbit forms and for the generic combination Σ(o+1)T_o; 12 for orbit forms 4, 5, 19, 20
    (0-based numbering of the chained `s4.native_3forms_colour_pencil`, same construction).
  - Each contains f₁₃ ⊕ f₄ (E3, D3).
- Proof for all ω. stab(ω) is normalised by ρ(A5), because ρ(g) preserves ω and the metric.
  - Suppose it is irreducible on C. The real dimension 11 is odd, so the representation is of real type and the algebra
    is simple.
  - The compact simple Lie algebras with an 11-dimensional irreducible representation are su(2) (spin 5) and so(11)
    (vector). This is the standard list from the Weyl dimension formula: **cited, not executed**.
  - so(11) is excluded, because (Λᵏℝ¹¹)^{so(11)} = 0 for 1 ≤ k ≤ 10.
  - For a spin-5 su(2): its normaliser in O(11) is ±σ(SO(3)), and det∘ρ is trivial (A5 is perfect). So ρ = σ∘h for a
    homomorphism h: A5 → SO(3), and χ_C = χ_{L=5}∘h.
  - That character takes the value −1 (h an embedding) or 11 (h trivial) at the 20 rotations of order 3. But χ_C = 2
    there (B3–B6, exact). Contradiction.

**Corollary (the su(2) tally after this result).**

| Principle | Selects |
|---|---|
| (GI), the su(2) ideal of a generic native pencil algebra | f₁ |
| (VC), the 𝔷-projected native family is a vector operator | the diagonal f₁₃ |
| (N3), preserves the native 3-forms on C (new) | the diagonal f₁₃ |
| I_h, centralisers, commutants (chained) | nothing |
| irreducible stabiliser of a native form on C (new) | nothing (empty) |

The su(2) is still not selected by a single agreed principle: (GI) dissents. But two independent native principles,
one of them form-theoretic like the colour selection, now agree on μ₃f₁ + μ₁f₃.

## Proof and where each step is executed

- Part A, executed (A1–A5).
  - Exact frames of ι₃ (3 columns) and H (8 columns) from the chained projectors. Π_C = Π_ι₃ + Π_H has rank 11, and
    1 + K + C = ℝ²⁰.
  - Each candidate kills 1 + K, and its matrix M on C satisfies X·B_C = B_C·M exactly.
- Part B, executed.
  - The characters χ_ι₃(gᵏ) and χ_H(gᵏ) (k = 1..4) are exact traces of permutation × projector over ℚ(√5) on all 60
    rotations.
  - The Λ², Λ³ and Λ⁴ characters use Newton's identities. The block characters are products.
  - The spin-5 values come from residue counts of m ∈ [−5, 5] modulo the order. They are independent of the angle,
    since every nonzero residue occurs equally often.
- Part C, executed.
  - The 21 orbits are rebuilt from the face permutations (same construction as the chained Part A).
  - Restriction is an exact contraction with B_C. Each form is stored as 11 matrices T_k[i,j] = T(b_i, b_j, b_k).
  - Ranks are exact (realified over ℚ).
- Part D, executed.
  - The action is (X·T)(u,v,w) = −T(Xu,v,w) − T(u,Xv,w) − T(u,v,Xw), in C-coordinates.
  - For each candidate, the exact rank of c ↦ (X_j·r(T_c))_{j=1..3} over the 21 orbit forms. The dimension of
    preserved native forms is 4 minus that rank: 4 − 3 = 1 for f₁ and f₃, 4 − 0 = 4 for f₁₃ and f₄.
  - D2 checks that f₁ and f₃ kill vol_ι₃ directly.
- Part E, executed.
  - so(C) uses the 55 exact elements ab^T − ba^T (a, b basis of C). The block part uses 31 of them (3 + 28).
  - dim stab is 55 minus the exact rank of {X·ω}. The block dimension is computed the same way. Equality means the
    stabiliser lies in the block part.
- Theorem 4's general proof uses B3–B6 (executed) and the cited list of 11-dimensional irreducible compact simple Lie
  algebras.

## Scope (the hypotheses this holds under)

- Carrier: the face space ℝ²⁰ with its metric. The candidates are the four of the chained Th 2 (inside 𝔷_S(W)).
  Larger carriers (H64, Q55) are not covered.
- "Native" means the A5-invariant 3-forms on ℝ²⁰ (all of them; the orbit basis). 4-forms are not classified here. Only
  their invariant dimensions are recorded.
- (N3) is a **named postulate**, like (GI) and (VC). It is not derived from the URT primitives.
  - It is stated on the joint carrier C.
  - On each candidate's own support it does not select. f₁ preserves vol_ι₃ on ι₃. On H there are no invariant 3-forms
    (Th 1), so f₃'s condition is vacuous there.
  - Whether the joint carrier is the right domain is part of the postulate.
- Theorem 3 compares only the four candidates. It does not claim that f₁₃ and f₄ are the only su(2)'s in so(C)
  preserving N_C.
- The interpretation of the stabiliser dimensions 9 and 12 is not executed. An argued reading, untested: f₁₃ ⊕
  sp(1)_R ⊗ (two lines) generically, and a rank-one mixed part for orbits 4, 5, 19, 20. Only the dimensions and block
  diagonality are certified.
- Theorem 4's "for all ω" step cites the list of 11-dim irreducible compact simple Lie algebras (not executed). Its
  native instances (E2) are executed.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `s4.centraliser_w_colour_3form` (2026-12-13) | the 4 candidates in 𝔷_S(W); no centraliser principle | review pending | re-executed here (chained, 82 checks) |
| `s4.native_3forms_colour_pencil` (2026-12-13) | 21 orbit forms = basis; restriction to K | review pending | its orbit construction is rebuilt here (C1) |
| `s4.p43_generation_consolidated` (2026-12-13) | irreducible stabiliser selects 𝔤₃′ on K; su(2) open with (GI) ≠ (VC) | review pending | cited; this result answers its "What stays open" item 1 |
| `s4.pencil_jump_algebras` Cor 4 | (GI) gives f₁ off the jumps | review pending | re-executed (chain) |
| `s4.ih_selection_face_su2` Th 6 | (VC) on projections gives the diagonal | Lead PARTIAL (Th 6 agreed) | cited |
| The 18:53 s4 session (lock 7a7d04c9, same target) | left no output (stale lock taken over) | — | — |
| Archive grep (`docs/**`, `research_archive/**`, `claude_team/**`: "joint carrier", "ι₃ ⊕ H", "quaternionic Kähler", "irreducible stabili", "su(2) … 3-form", "spin 5") | only the s4 chain and unrelated bot reports (v116 l. 286 is the colour carrier) | — | — |

## What stays open

1. **4-forms on H.** dim (Λ⁴H*)^{A5} = 6 (B2). The quaternionic-Kähler 4-form Ω_s = Σ_a ω_a ∧ ω_a of an su(2) s ⊂ so(H)
   acting as 2 × (spin ½) is A5-invariant whenever s is A5-stable. Its stabiliser sp(1) ⊕ sp(2) acts irreducibly on H
   (standard; not executed here), with s as its sp(1) ideal.
   - So on H an irreducible-stabiliser reading exists for f₃ (and for f₄).
   - Next concrete attempt: restrict the native 4-forms (A5-orbit 4-forms on ℝ²⁰) to H. Is Ω_{f₃} (or Ω_{f₄}) in
     their image, and what are the stabilisers of the native 4-forms on H?
   - If Ω_{f₃} is native, (IS) on H points to f₃, a third answer. If not, (N3) and (VC) stand together.
2. Whether (N3) also holds on H64 or the Q55 carrier, where a generated 12-dim algebra might exist.
3. P4.4 (4_g) is untouched.

## Final comparison

None. No measured value is used or compared.
