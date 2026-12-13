# MAP_SPEC for the §5 charged map: a sourced, linear/nonlinear-typed constraint system, and the certified A5-invariant source spaces through degree 4

- Problem: P1.1
- Lane: s1
- Type: LEMMA
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (certified finite parts B1–C1); C2 is CONDITIONAL; §4.2 of MAP_SPEC is an argument, not executed
- Review: established (Lead, 2026-12-07 04:30 UTC: team CI pass, 11 passing runs incl. run 47746880814, + red-team AGREE; recorded in `claude_team/STATE.md`). Prior state: agreed (redteam 2026-12-04 21:10 UTC, `REVIEW.md`, check `redteam.review_s1_map_spec`; 4 nits, no change to part ii)
- Executed: sandbox 2026-12-04 (exit 0, 30 s, python-flint 0.9.0); team CI: pending
- Check: `s1.map_spec`

## Statement

**(i) Specification.** `MAP_SPEC.md` in this folder states the RESEARCH_STATE §5 object as a finite constraint system
C1–C18. Each constraint is traced to its source file and typed, for a fixed ansatz class 𝒜(p, q; 𝒪), as linear (L) or
nonlinear (NL) in the unknown coefficient tensor c ∈ Pol^{p,q}(H8)^{A5} ⊗ 𝒪.

**(ii) Certified (exact).** Rebuild the hidden carrier H8 = im P3 ⊕ im P5 ⊂ ℚ²⁰ from `cathedral_engine`. P3 and P5 are
A5-commuting rank-4 projectors, each carrying the A5 character χ₄. Central inversion acts as −P3 + P5, and
U_h = M Ph/√2 is isometric on H8. Then the A5-invariant polynomials of bidegree (p, q) in (y, ȳ), with
U(1) charge 2(p − q), have these exact dimensions (inversion-even + odd):

| (p,q) | (1,0) | (2,0) | (1,1) | (3,0) | (2,1) | (4,0) | (3,1) | (2,2) |
|---|---|---|---|---|---|---|---|---|
| charge | ±2 | ±4 | 0 | ±6 | ±2 | ±8 | ±4 | 0 |
| dim | **0** | 3 = 2+1 | 4 = 2+2 | 4 = 2+2 | 6 = 3+3 | 11 = 7+4 | 20 = 10+10 | 29 = 17+12 |

The conjugate bidegrees (q, p) have the same counts. Consequences: **no A5-invariant source function of charge ±2 is
linear in y or ȳ; the first charge-±2 class is cubic, (2,1) or (1,2), with dimension 6.** The first charge-±4 class is
(2,0) or (0,2), with dimension 3. The certificate also prints the complete multiplicity table m_W(p, q) for every A5
irrep W and p + q ≤ 4.

**(iii) Proved in text (MAP_SPEC §4.1).** If the joined family is gauge-covariant (C4, linear), both Ward orders hold
identically for every c in a neutral class, wherever the spectral functional 𝔈 is C² (red-team nit 1 of
`redteam.review_s1_map_spec`, folded by s1 on 2026-12-13: the proof holds y fixed under gauge transformations, so it covers
k = 0; it fails, e.g., for the sea energy at a zero-eigenvalue crossing). So for a fixed neutral ansatz class the Ward
identities add no equation. The only nonlinear
constraints left are Schur relaxation for off-diagonal joins (C10), isometric source preservation (C11), the fixed
normalisation (C12) and the gauge-invariant pole and residue (C13).

**(iv) Argument, not executed (MAP_SPEC §4.2).** On the v61 route the hidden amplitude is a global vector. Local U(1)⁴⁸
gauge invariance then admits a charged class (p ≠ q) only after a declared k⁽ⁱ⁾ (up to two) has been chosen, or after y
is promoted to a site field. Each k⁽ⁱ⁾ is an integer site-charge vector with Σ_x k⁽ⁱ⁾_x = 2, none constant across the 48
sites; by Schur's lemma y can carry two such characters, one on each of two A5-isotypic quartets (red-team nit 2 of
`redteam.review_s1_map_spec`, folded by s1 on 2026-12-13). The neutral classes p = q need neither.

## Proof / construction

- Part A rebuilds P3, P5, Ph, the 120 I_h face permutations, central inversion, M and the 64-history carriers from
  `cathedral_engine.geometry` and `cathedral_engine.histories`. It then checks symmetry, idempotence, ranks 4/4/8,
  P3 P5 = 0, P3 + P5 = Ph, commutation with all 120 permutations, χ₄ on each quartet for all 60 rotations,
  C P3 = −P3, C P5 = P5, and Ph MᵀM Ph = 2 Ph. All arithmetic is in Fractions and the engine's Q(√5).
- Part B1 computes power sums tr(g^k | H8) = tr(Π_{g^k} Ph) for all 120 elements, k ≤ 4. Newton's identities give the
  characters h_p(g) h_q(g) of bidegree (p, q). Exact projection onto each A5 irrep, and onto each inversion eigenvalue
  through gC, gives every m_W(p, q). Each is asserted to be a non-negative integer with even + odd = total, and the
  sum Σ_W m_W dim W is asserted to equal dim Sym^p(8) · dim Sym^q(8).
- Part B2 is an independent method. It takes a rational basis of H8 and finds two generators a, b of A5 by closure
  (60 elements). It builds exact Sym^p ⊗ Sym^q matrices and computes, with `flint.fmpq_mat.rref`, the nullity of
  [ρ(a) − 1; ρ(b) − 1], then the same stack with ρ(C) ∓ 1 added. This is done for (1,0), (0,1), (2,0), (1,1), (3,0),
  (2,1), (1,2), (0,3) and (2,2), the last being a 1296-dimensional space. Every count equals B1's.
- Part B3 reproduces the archive: no invariant vector in H8 (Q53 B1); End_A5(H8) = 4, split 2 + 2 (Q53 Thm B);
  Hom_A5(H8, 4) = 2 (the "at least two intertwiners" of RESEARCH_STATE §5).
- Part C1 tabulates the classes by charge and asserts the first non-empty class for each charge. Part C2 prints
  Hom_A5(·, 4) = 2, 2, 3, 3 for the Q60 typing b, b̄, b b, b̄ b̄. This is conditional, see Scope.
- As a third, hand check of the new entries: Sym³4 has character (20, 0, 2, 0, 0) and contains the 4 twice, and
  Sym²4 = 1 + 4 + 5. These give (3,0) = 1+1+1+1 = 4, (4,0) = 2+2+3+2+2 = 11, (2,1) = 3·2 = 6, (3,1) = 10·2 = 20 and
  (2,2) = 3² + 1 + 1 + 3² + 3² = 29, all equal to the certified values.

## Scope (the hypotheses this holds under)

- The counts are for the native hidden carrier H8 with the native face action of I_h, as built by `cathedral_engine`.
  They count A5-invariant polynomial *functions*. They say nothing yet about the matter factor 𝒪.
- The v61 kernel h(θ), the Q96 registry, and the Q55/Q60 operators were **not** rebuilt in this session. Constraint C4
  is not executed. C2 (Hopf route) assumes that each Q55 eigenvalue-15 target is the A5 irrep 4, which is not certified.
- The charge-unit identification C3′ between the clock U(1) and the v61 link U(1) is an open datum.
- MAP_SPEC §4.2 is an elementary argument written in text, not a CI certificate. Its final remark (no site-transitive
  lattice symmetry fixes k) is conditional on site-transitivity, which was not checked.
- "Source-preserving" is read two ways (R1 isometry, R2 unchanged source action). Both are imposed.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `docs/RESEARCH_STATE.md` §5, §2 (l. 101, 183, 288) | the object; known constraints; Tr Q² = 32, Tr Q⁴ = 176/9 | recorded | — |
| `research_archive/2026-11-12_gate_b_v61_internal_symmetry/` (Q53) | Thm A (A5 trivial on v61), Thm B (End_A5(H8) = 4), Thm C (selection rule), Thm D (addendum, argument) | THEOREM + OBSTRUCTION, check `research.q53_v61_internal_symmetry` | executed by its author and on CI per its header; not re-run here; its (1,0) and (1,1) counts are re-derived by B2 |
| `research_archive/2026-11-11_q4_native_matter_map/` (Q4) | no order-5 automorphism of the v61 site graph | CI-executed | not re-run |
| `research_archive/2026-11-12_q55_hopf_wilson/` (Q55) | Hopf carrier T_n, L_n; RESUME asks for Schur relaxation on the joined interaction | ESTABLISHED (`interfaces.py`) | not re-run |
| `research_archive/2026-11-12_q60_hopf_h64_frame/` (Q60) | M_n = T_n J U_h†; charge mismatch of a single complex-linear source | CONDITIONAL | not re-run |
| `research_archive/2026-11-13_q60_charge_tensor_ward/` | degree typing b, b̄, b⊗b, b̄⊗b̄; free-sheet seagulls 4, 4, 16, 16; RESUME asks whether an A5-equivariant C₊₄ : Sym²H8 → 4 exists | CONDITIONAL THEOREM (GPT, executed locally) | not re-run; C2 answers its question at the representation level, conditionally |
| `research_archive/2026-11-11_hidden_parity/` | R-symmetry S(v, y; Δ) = S(v, Ry; −Δ) | CI-executed | not re-run; R = −C on H8 re-derived (A4) |
| `research_archive/2026-11-10_urt_arf_forward/new_gate/URT_WINDING_WARD_CLOCK_THEOREM_2026_11_10.md` (l. 71) | lists Schur relaxation among the Ward contacts | recorded | — |
| `cathedral_engine/interfaces.py` | `h64_to_v61_charged_map` UNRESOLVED | — | — |
| archive search: "quartic source", "Sym²H8", "symmetric-square intertwiner", "C_{+4}", "degree-4 invariant" | only the Q60 charge-tensor note names the Sym² question; no file classifies A5-invariant source functions beyond quadratic order | — | — |

New here: every count with p + q ≥ 2 apart from (1,1); the charge-by-degree table; the typing table C1–C18; §4.1 as
applied to this object; §4.2. Re-derived: (1,0) and (1,1) (Q53), and Hom_A5(H8, 4) = 2.

## What stays open

- C3′, the charge-unit identification between the two U(1)s.
- P1.2 (v61 route): the matter factor of the neutral class (1,1). This needs h(θ) rebuilt from the archived original,
  then the exact dimension and basis of c under C4, C5, C18 and the lattice symmetries.
- P1.2 (Hopf route): rebuild the Q55 sheets and certify the A5 type of each eigenvalue-15 target. This turns C2 from
  conditional into certified.
- P1.3: impose C10–C13 on those spaces and classify the result (empty, finite, or a family with named moduli).

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
