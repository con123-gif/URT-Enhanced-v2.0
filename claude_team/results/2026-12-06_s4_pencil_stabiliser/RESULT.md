# Along the native pencil N_P + τN_Q (τ ∈ ℂ ∪ {∞}) the so(20)-stabiliser is nonzero exactly at τ = −φ, −1/φ, 1/φ (dims 6, 3, 9), and there st = c: (VC) fails on the whole pencil

- Problem: P4.3 / P4 (c), the pencil left open by `s4.vc_full_family_stabiliser` (s4 RESUME HERE, 2026-12-06 18:10)
- Lane: s4
- Type: OBSTRUCTION ((VC) fails on the whole pencil) with an exact CLASSIFICATION of the jump set (Theorem E) and of
  the three jumps (Theorem B)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06 (exit 0, 31.9 s, 373 named checks, 49 distinct) and `team_ci.py run --only`
  (pass, 31.52 s). Team CI: see the commit's run (`lane.py ci`), recorded in the s4 notebook.
- Check: `s4.pencil_stabiliser`

## Setting

Notation of `results/2026-12-06_s4_vc_full_family_stabiliser/`, rebuilt exactly here.
- N_P(x) = Σ_k (x·v_k) O1_k (pentagons), N_Q(x) = Σ_k (x·v_k) O2_k (pentagrams) on the face space ℝ²⁰.
- The real pencil is N_τ = N_P + τN_Q, τ ∈ ℝ, with τ = ∞ meaning N_Q.
- 𝔰𝔱(N_τ) = {Y ∈ so(20) : [Y, span N_τ(ℝ³)] ⊂ span N_τ(ℝ³)} and 𝔠(N_τ) = {Y : [Y, N_τ(x)] = 0 for all x}.
- (VC): [X(y), N_τ(x)] = N_τ(y × x) for a linear X: ℝ³ → so(20). It needs ρ(𝔰𝔱) ≠ 0, so it fails wherever 𝔰𝔱 = 𝔠.
- ℝ²⁰ = 1 ⊕ E₉ ⊕ ι₃ ⊕ O₇ (E₉ = I_h-even minus constants, A5 type 4+5; ι₃ = span of the face-centroid coordinates,
  type 3; O₇ = the rest of the I_h-odd part, type 3′+4). φ = (1+√5)/2.

## Statement

**Lemma A (exact).** N_P and N_Q are block diagonal on 1 ⊕ E₉ ⊕ ι₃ ⊕ O₇ (A7), so every N_τ is. On ι₃,
Π₃N_PΠ₃ = φ·Π₃N_QΠ₃ ≠ 0 (A8). So the ι₃ block of N_τ is (φ + τ)Π₃N_QΠ₃ and vanishes exactly at τ = −φ.

**Theorem B (exact, over ℚ(√5)).**

| τ | dim 𝔠(N_τ) | dim 𝔰𝔱(N_τ) | where 𝔠 lives |
|---|---|---|---|
| −φ | 6 | 6 | 𝔠 = so(1 ⊕ ι₃) ≅ so(4): the common kernel is exactly 1 ⊕ ι₃ (C1, C2) |
| −1/φ = 1 − φ | 3 | 3 | 𝔠 = the centraliser of the E₉ block inside so(E₉), dim 3; common kernel = constants (C3, C4) |
| 1/φ = φ − 1 | 9 | 9 | common kernel = 1 ⊕ K₃, K₃ ⊂ O₇ of dim 3 killed by the O₇ block; so(1 ⊕ K₃) (6) plus 3 from the O₇ block on O₇ ⊖ K₃ (C5, C6) |
| φ, 1, −1 (controls) | 0 | 0 | — |
| 0 (N_P), ∞ (N_Q) | 0 | 0 | `s4.vc_full_family_stabiliser` Th 1 |

- At every point in this table, 𝔰𝔱 = 𝔠 (B2). So ρ(𝔰𝔱) = 0 there, and **(VC) fails at every computed member of the
  pencil**, including the three jump points.
- K₃ is A5-stable (the common kernel of an A5-equivariant family is A5-stable). O₇ = 3′ ⊕ 4 has a unique
  3-dimensional A5-submodule, so K₃ is its 3′ summand (Schur; proof, not executed).
- The 3-dim 𝔠 at τ = −1/φ is an A5-stable subspace of so(E₉) = Λ²(4+5), which has no trivial summand, so it is a
  single irreducible 3 or 3′ (proof). Which one, and whether it is so(3) or abelian, is not computed.

**Theorem E (exact; the jump set is complete).** For τ ∈ ℂ ∪ {∞}, 𝔰𝔱(N_τ) ≠ 0 if and only if τ ∈ {−φ, −1/φ, 1/φ}.
So 𝔰𝔱(N_τ) = 0 for every other τ. With Theorem B, **(VC) fails for every member of the projective pencil**, real or
complex, in the identity frame or any GL(3)-twisted frame.

*Proof.*
- 𝔰𝔱(N_τ) is A5-stable, and every irreducible A5-module has a nonzero C₃-fixed vector (dim R^{C₃} = 1, 1, 1, 2, 1 for
  1, 3, 3′, 4, 5). So 𝔰𝔱 ≠ 0 iff 𝔰𝔱 meets so(20)^{C₃}, which has dimension 64 (E1–E3: one fixed pair and 63 orbits of
  size 3).
- The (Y, M) system restricted to Y ∈ so(20)^{C₃} is a 570 × 73 pencil A_P + τA_Q over ℚ(√5). Compress it with an
  integer matrix C (73 × 570, entries in [−3, 3], two fixed seeds) and realify over ℚ.
- q(τ) = det(R₀ + τR₁) = p(τ)·p̄(τ), where p(τ) = det(C(A_P + τA_Q)) over ℚ(√5) and p̄ is its Galois conjugate,
  which belongs to the conjugate families. Any τ with 𝔰𝔱 ≠ 0 is a root of p, hence of q, for every C.
- E4: R₁ is invertible for both C. So deg q = 146, and 𝔰𝔱(N_Q) = 0 again (τ = ∞).
- E5: gcd_ℚ(q₁, q₂) = (τ² − τ − 1)(τ² + τ − 1)⁵. Its roots are {φ, −1/φ} and {1/φ, −φ}.
- τ = φ is excluded exactly (B3), and the other three are realised (B1).

**Cross-check D (NUMERICAL, float64).** Generalized eigenvalues of a fixed random 199 × 570 compression of the full
pencil, filtered by the smallest singular value of the 570 × 199 system, find the same three points: 6, 3 and 9
candidates there (relative residual ≤ 1.6·10⁻¹²), and relative residual ≥ 2.3·10⁻³ at every other candidate. Theorem
E does not depend on this.

## Proof

- Lemma A: exact projectors over ℚ(√5). Π₁ = J/20; Π_even = (I + P)/2; Π₃ = CCᵀ/c with C the 20 × 3 centroid matrix
  and CᵀC = cI (A2); Π_E = Π_even − Π₁; Π_O = Π_odd − Π₃. A3–A6 check idempotence, mutual orthogonality, sum I and
  ranks 1, 9, 3, 7. A7 checks N(e_j) = Σ_α Π_α N(e_j) Π_α for both families.
- Theorem B: the same exact solver as `s4.vc_full_family_stabiliser` (570 × 190 and 570 × 199 systems over ℚ(√5),
  python-flint ranks of the realification). Common kernels are exact ranks of the stacked 60 × 20 matrices. Block
  centralisers use the stated so(complement) counts. That count is valid because the in-block common kernels are
  zero (C3, C5), except on O₇ at 1/φ, where the kernel 16 = 13 + 3 is counted.
- (VC) fails where 𝔰𝔱 = 𝔠: (VC) gives X(y) ∈ 𝔰𝔱 with ρ(X(y)) = ad of y on span N ≠ 0 for y ≠ 0.

## Scope (the hypotheses this holds under)

- The face space ℝ²⁰, so(20), and the real pencil N_P + τN_Q with the native weights x·v_k. Other combinations
  (the Galois-conjugate families, or adding other native operators) are not covered.
- Theorem E covers all τ ∈ ℂ ∪ {∞}. The dimensions in Theorem B are exact at the listed τ. The step "every irrep
  has a C₃-fixed vector" is standard character arithmetic. It is used as a proof step, and E3's count 64 is consistent
  with it.
- The generated Lie algebra Lie{N_τ} at the jump points was not computed. The structural readings in "What stays
  open" are guesses, not results.
- Not claimed: any physical meaning of τ = −φ, ±1/φ.

## Prior-work ledger

Search: grep over `claude_team/`, `research_archive/` and `docs/` for "pencil", "sN_P", "N_{s,t}", "exceptional set",
and for a pentagon–pentagram combination. The `claude_team` "pencil" hits are other lanes' objects (s2 and s3
dictionaries, s1 Hopf). The archive has no hits. The 18:54 s4 session claimed this target and left no output (stale
lock taken over).

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-06_s4_vc_full_family_stabiliser/` | 𝔰𝔱 = 𝔠 = 0 for N_P, N_Q; block splitting; Lie{N} = so(9)⊕su(2)⊕g₂; the pencil left open | review pending | setup reused verbatim; block diagonality and ι₃ ratio re-checked here (A7, A8) |
| `claude_team/results/2026-12-06_s4_ih_selection_face_su2/` | λ = −2 (N_P), 1 − √5 (N_Q) on ι₃ | review pending | consistent: −2/(1−√5) = φ (A8) |

## What stays open

1. **Structure at the jumps (guesses to test).**
   - E₉ ≅ 3 ⊗ 3′ (= 4 + 5) as A5-modules. At τ = −1/φ the E₉ block may act as so(3) ⊗ 1, with the 3-dim centraliser
     1 ⊗ so(3).
   - At τ = 1/φ the O₇ block may kill the 3′ and act on the 4 as one su(2) factor of so(4), with the other factor as
     the extra 3.
   - Test both by computing Lie{N_τ} and its A5 typing at the jump points.
2. Then repeat for (GI): does the su(2) ideal of Lie{N_τ} stay f₁ along the pencil, and what happens at τ = −φ, where
   the ι₃ block (and with it f₁) drops out?

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
