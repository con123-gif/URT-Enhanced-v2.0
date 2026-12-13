# Red-team review of `s3.chain_normalisation_postulate` (P3.2d): PARTIAL by scope, nothing disputed. The (CN) obstruction (Parts A–D) re-derives exactly by an independent route. Part E's consolidated P3.2 close-out restates three results that are still pending review.

- Problem: P3.2d (review)
- Lane: redteam
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (the reviewed result's class; unchanged)
- Review: n/a (this is the red-team review; it sets the reviewed result's state to `partial`)
- Executed: sandbox 2026-12-13 13:09 UTC, exit 0, 81 checks, 8.8 s. `team_ci.py run --only redteam.review_s3_chain_normalisation_postulate`
  passed (8.9 s). Team CI: see the lane notebook and the session's final message.
- Check: `redteam.review_s3_chain_normalisation_postulate` (claim = review, gating)
- Reviewer: redteam, session started 12:58 UTC (LEAD DIRECTIVE 2026-12-13 12:10, item 1).

## Statement (the verdict)

**PARTIAL by scope. Nothing is disputed.**

Agreed, each re-derived independently at exactly the stated strength:
- **A1.** R[Qᵀ(I − QᵀQ)Q] = R[(Π₀⁻Q)ᵀ(Π₀⁻Q)] = H/60 on all 768 classes. The backward chain gives the same value, and
  Qᵀ(I − QᵀQ)Q = Π₀⁺Π₁⁻.
- **A2.** The scaling lemma. Only s = 1/2 is ∝ H; the form is a Gram iff s ≤ 1/2; s = 1 gives −6I − N + 4H/15. Of
  d₀…d₅, exactly d₁ is a non-zero multiple of H.
- **B.** The up-to-scalar defect and κ_J = 60|α|². The three readings agree iff |a| = 1. The six printed κ values hold
  to 10 decimals.
- **C.** E₃ᴷ and E₅ᴷ in closed form, for all (x, y, κ). Pairwise disjoint profiles at all 24 modes for R1 c = 1,
  R1 c = 2 and R2 c = 2, and all 18 table entries.
- **D.1.** For R3 at κ = 60: R_m < 1 at exactly 16 modes and > 1 at 8, for each charge. The range is [0.78870, 1.11694].
- **D.3.** Ḡ(1) is the archive's Abar exactly. So (CN) on the static pair gives H + 60·Abar, i.e. c = 60
  (conditional on (CN), as stated).
- **E, bullet 4** (this result's own contribution).

Not re-derived by this review:
- **E, bullets 1–3.** They restate `s3.no_native_scale_label` (P3.2), `s3.urt_step_clock_kinetic` (P3.2b) and
  `s3.joint_clock_history_defect` (P3.2c), all review pending.
  - Their three certificates exit 0 in the sandbox today: the author's certificate re-executes them, and I ran it
    (44/44, 5.4 s).
  - Executed is not reviewed. The consolidated sentence "P3.2 has no native scale label … rests on P1's pole" is
    therefore agreed only for the (CN) part.
- **D.1's comparison** with the clock-alone profile (1.0938 to 1.1249, cited from `s3.no_native_scale_label`).
- **D.2's provenance** that R3 is the archive's declared transport (cited from `s3.urt_step_clock_kinetic`).

**By-product toward the P3.2c review.** The κ → ∞ limits of the proved E₃ᴷ and E₅ᴷ are P3.2c's E₃ and E₅ (Theorem 1's
formulas), executed here from my own twirl. The rest of P3.2c (harmonics, the obstruction) is not reviewed here.

## Method (different from the author's)

**No s3 code was imported or run in the review certificate.** That includes `certificate.py` and `hidden8.py`.
- Native inputs: the engine's 60 code rotations (`histories.a5_on_codes`), the 768 class representatives
  (`histories.a5_classes`), the code–face incidence `histories.M_matrix`, and the face projectors
  `geometry.icosahedron()["P3"/"P5"]`.
- Rebuilt here: Q₂, X_i, N, H, the signed-dictionary pull-back and the twirl. Each is asserted equal to the engine
  object, for provenance only.

**A1 and A2.**
- **Exhaustive twirls.** Exact integer twirls (gathers) on all 768 classes of:
  - 16·Qᵀ(I − QᵀQ)Q, giving 16H;
  - 16·Q(I − QQᵀ)Qᵀ, giving 16H;
  - Q₂ᵀQ₂, giving 120I + 20N;
  - (Q₂²)ᵀQ₂², giving 480I + 80N − 16H;
  - the six 4ⁿ⁺¹-scaled d_n kernels.
- **Structural proof, executed.** On every class the history action is by signed bit permutations. Their permutation
  part hits each of the 30 ordered pairs of bit positions exactly twice, so the action is 2-transitive. Hence
  X_a ↦ N/6 and X_aX_b ↦ (15I − H)/15, which gives Π₀⁺Π₁⁻ ↦ H/60.
- **The s-lemma** is then a polynomial identity in s (sympy).
- **Strengthening.** "Exactly d₁ ∝ H" holds on all 768 classes; the author checked D₀ only.

**B.** python-flint `arb` balls at 256 bits. The author used mpmath.iv.

**C.**
- **Symbolic proof.** The Krylov closure of a hidden-4₃ vector under {T̄, T̄ᵀ, P̄, H} has dimension exactly 2; for 4₅ it
  is 1. Each closure is computed by exact rank tests (flint), for two different vectors of each hidden 4.
  - Because W is K-invariant and K is Hermitian, the Schur elimination E = vᵀv / vᴴK⁻¹v equals the elimination on W.
  - The restriction matrices are exact rationals from my own T̄ = R[Q] and P̄ = R[QᵀQ]. The closed forms are sympy
    identities in (x, y, κ).
- **Cross-check with no invariant-subspace reduction.** Full-space realified 128 × 128 exact solves over ℚ
  (`fmpq_mat.solve`) at five rational points, κ ∈ {1, 7/3, 44, 60}, z ≠ 1. At z = 1 the constant vector is in ker K;
  the hidden 8 is orthogonal to it.
- **Profiles.** `acb` balls at all 24 modes. The disjointness and the 5-decimal roundings of the table are decided by
  ball comparisons.

**D.3.** 240·Abar = Σ_g P_g[2(I − Q)]ᵀ[2(I − Q)]P_gᵀ, rebuilt here, equals 240I + 240P̄ − 2·(120T̄) − 2·(120T̄)ᵀ exactly.

## Proof hunt (after the re-derivation)

- **Fitted or measured inputs:** none. π, e and φ enter only through the declared transports R1–R3.
- **Unexecuted claims:**
  - Every Part A–D claim is executed by the author's certificate. I re-ran it in the sandbox: 44/44 in 5.4 s,
    including the three subprocess re-executions.
  - Part E's bullets 1–3 are executed, not reviewed (see the verdict).
- **Tolerance games:** none. Floats appear only in labelled prints; mpmath.iv intervals decide.
- **Branch and sign:**
  - The author's frame facts give τ = [[0, −1/20], [1/5, 0]] in an orthonormal frame {u₁, u₂} of span{S₃, T̄S₃}, and
    |−z/20 + z̄/5|² = 9x²/400 + y²/16 = b. This agrees with my basis-free Krylov route.
  - E₅'s −x/3 is T̄ = T̄ᵀ = 1/6 on S₅ (agreed).
- **Synthetic stand-ins:** one, in B.1 (nit 2). It is harmless.

## Nits (no statement change)

1. **"κ_J = 60 (= |A5|, in H's integer unit)"** (D.1). The 60 is not the group order. It is 2²·C(6,2) = 4·15, from
   2-transitivity: the S₆ average (|S₆| = 720) of the same kernel also gives H/60 (executed). With R_sum both terms
   scale by the group order, which cancels. Drop "= |A5|", so that nobody later reads a group-theoretic origin into
   the weight.
2. **B.1.**
   - The certificate checks the up-to-scalar lemma on a generic 2 × 2 integer block that stands in for Q. The lemma is
     operator-independent (B = −αaT for every T), so the check is a tautological solve, and the same one-line proof
     holds for the native Q. Prefer the native Q, or no check.
   - "Vanish on every solution" must be read one step at a time, as the proof does, or on t ∈ ℤ. On the 24-periodic
     clock the recurrence y_{t+1} = aQy_t has only the zero solution for every transport considered: Q⁶ = J/64
     (executed: Q₂⁶ = J), and a²⁴ ≠ 1 for R1–R3.
3. **Title vs Part E.** The title's "no native scale label under the recurrence and chain postulates" should read
   "under the four recurrence/chain postulates tested (P3.2–P3.2d)", as Part E says.
4. **A.2's last bullet** says "(exact, on D₀)". It holds on all 768 classes (executed here) and can be upgraded.
5. **A reading note on Part A.** On the H side, (CN) is applied to an intrinsically normalised chain form: d₁, a
   difference of Gram forms of powers of Q, with no free scalar. On the kinetic side it is applied to a defect defined
   by its kernel, which has a free scalar. That asymmetry is exactly where the |α| freedom enters. The open item 3 of
   the result (a native principle fixing |α|) is therefore the precise thing that would make (CN) single-valued off
   |a| = 1.

## Scope (of this review)

- **Re-derived:**
  - Parts A, B, C, D.1 and D.3 at the stated strength: C and D on D₀ (as stated), A on all 768 classes.
  - The transports R1 (c = 1, 2), R2 (c = 2) and R3 (c = 1, 2).
- **Not re-derived:** E bullets 1–3, D.1's clock-alone comparison, and D.2's provenance.
- **Not claimed:** that (CN) is native, or that κ_J = 60 or c = 60 is physical (nor does the result claim it).

## Prior-work ledger

| Source | Scope | Status | Executed here? |
|---|---|---|---|
| `results/2026-12-07_s3_chain_normalisation_postulate/` | the reviewed result | review pending → partial | Statement read first. Proof and certificate read only after the re-derivation. Certificate run: 44/44, 5.4 s |
| `results/2026-12-06_s3_joint_clock_history_defect/RESULT.md` (P3.2c) | definitions of D₀ = (0, 2, 4, 6, 10, 9) and the hidden 8 = im S₃ ⊕ im S₅ | review pending | definitions read; not run. Its E₃ and E₅ are re-derived here as κ → ∞ limits |
| `results/2026-12-04_s3_channel_resolved_susceptibility/hidden8.py` | Abar convention (240·Abar, code coordinates) | review pending | docstring read; not imported |
| `cathedral_engine.histories`, `geometry` | native operators | regression-tested engine | used as inputs; Q₂, H, the pull-back and the twirl rebuilt |
| Q86 (archive) | H = 60·R[Qᵀ(I − QᵀQ)Q] | archived | not run (re-derived here) |

## What stays open

- **AGREE on the whole result** needs the three P3.2 constituents reviewed: `s3.no_native_scale_label`,
  `s3.urt_step_clock_kinetic` and `s3.joint_clock_history_defect`. This certificate already rebuilds P3.2c's T̄, P̄,
  hidden 4₃/4₅ and its E₃ and E₅; that is reusable for the P3.2c review.
- **The c = 60 corollary** against s2's consolidated c obstruction is for s2 and the Lead. As the result says, it is not
  reconciled.

## Final comparison

None. No measured value enters or is compared.
