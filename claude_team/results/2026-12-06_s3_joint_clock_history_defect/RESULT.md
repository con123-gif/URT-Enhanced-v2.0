# The joint clock–history defect S_f⊗I − a·I⊗(Q₂/2) does not tie κ to H. On the hidden 8 its per-mode Gram, Schur-eliminated, is E₅ = 1 + 2|z|²/3 − Re z/3 and E₃ = (100|z|⁴ + 391x² + 375y² + 400)/(200(|z|² + 2)), with z = aω⁻ᵐ = x + iy. E₃ is even in z and E₅ is not, so E₃ − E₅ changes between clock modes m and m + 12 for every transport a ≠ 0: the defect carries no H term with a fixed coefficient. Its weight relative to H stays free.

- Problem: P3.2c
- Lane: s3
- Type: OBSTRUCTION, with the exact hidden-channel response of the joint defect for every transport a
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06 22:46 UTC, exit 0, 41 checks in 1.2 s.
  - Exact integers, `fractions`, sympy and python-flint (`fmpq_mat`) throughout. No float decides any check.
  - The local team-CI runner (`team_ci.py run --only`) reported `pass 1.61s`. Team CI: see the commit's run.
- Check: `s3.joint_clock_history_defect`
- Imports: `hidden8.py` from `2026-12-04_s3_channel_resolved_susceptibility/`; `cathedral_engine.histories` (`Q2`,
  `twirled_chronology_code`, `a5_on_codes`, `dictionary_index`).

**Relation to Q92 (read this first).** At |a| = 1 this joint defect is the clock-overlap reading of Q92 (Claude,
2026-11-14, `research_archive/2026-11-14_q92_clock_overlap_reading/`). Q92 computed its poles on V with the declared
weight r² = (π/e)². This result:
- re-derives Q92's P5 pole and P3 pair independently (engine twirl, `hidden8.py`, a 2×2 block reduction, and a full
  64-dimensional exact solve; Q92's code is not imported or run);
- extends the computation to transports with a modulus, |a| ≠ 1 (readings R1 and R2 of `s3.urt_step_clock_kinetic`);
- computes the Schur-eliminated hidden response E₃ (the harmonic combination of Q92's 2+2 pair);
- decides the P3.2c question, which Q92 did not ask: does the defect fix its own weight relative to H?

## Statement

**Notation.**
- Clock ℤ₂₄, (S_f y)_t = y_{t+1}, ω = e^{2πi/24}. Histories ℂ⁶⁴ in code coordinates through the Q64-selected dictionary
  D₀ = (0, 2, 4, 6, 10, 9).
- T = Q₂/2, the window-shift transfer h ↦ 2h + b (mod 64), row-stochastic.
- The **joint defect** is D_a = S_f ⊗ I₆₄ − a·I₂₄ ⊗ T, i.e. (D_a y)_t = y_{t+1} − a·T y_t, for any a ≠ 0. This covers
  R1 a = q^c, R2 a = (π/e)e^{icθ} and R3 a = e^{icθ} (q = (π/e)e^{iθ}, θ = 2π/φ²).
- Its Gram is averaged over the 60 code rotations, as the archive averages A into Abar: Gbar = Reynolds[D_aᴴD_a]. The
  kinetic term is w·yᴴGbar y with weight w > 0.
- Tbar = Reynolds[T] and Pbar = Reynolds[TᵀT].
- The hidden 8 is im S₃ ⊕ im S₅ (S_s = M·P_s; U_h up to the factor 1/√2). The H-eigenvalues there are h₃ = 18 and
  h₅ = 16.
- E_s(z) is the static Schur elimination of Gbar(z) onto the hidden 4_s: E_s = vᵀv / vᴴGbar(z)⁻¹v for nonzero
  v ∈ im S_s. Theorem 2 shows it does not depend on v.

**Theorem 1 (structure; reading-free; D₀).**
- (a) Pbar = (6 − k)/6 on Walsh weight k. (In history coordinates TᵀT = (I + X₀)/2 is a projector.)
- (b) Tbar preserves every Walsh weight and commutes with H and with all 60 code rotations. It is not symmetric.
- (c) **Abar = I + Pbar − Tbar − Tbarᵀ.** The archive's chronology Abar is therefore the joint Gram at a = 1 on the
  static clock mode m = 0. (At |a| = 1 this is Q92 Part 4: K(0) = H + r²·Abar₁, c = r².)
- (d) The plane waves block-diagonalise the Gram: D_aᴴD_a = I + |a|²·I⊗TᵀT − a·S_b⊗T − ā·S_f⊗Tᵀ, and clock mode m
  carries Gbar(z) = I + |z|²·Pbar − z·Tbar − z̄·Tbarᵀ with z = aω⁻ᵐ.

**Theorem 2 (the hidden channels, for every transport).**
- (a) **4₅ (Walsh 2).** Tbar = Tbarᵀ = 1/6 and Pbar = 2/3 on im S₅. So im S₅ is invariant, and
  E₅(z) = 1 + (2/3)|z|² − (1/3)Re z.
- (b) **4₃ (Walsh 3).** im S₃ ⊕ Tbar(im S₃) is an 8-dimensional invariant block: two copies of the A5 quartet.
  - In the orthonormal frame u₁ ∈ im S₃, u₂ = 5·Tbar u₁: Tbar = [[0, −1/20], [1/5, 0]], so Tbar² = −1/100 with zero
    diagonal; Pbar = 1/2; H = 18.
  - The Schur elimination onto im S₃ is
    **E₃(z) = (100|z|⁴ + 391x² + 375y² + 400) / (200(|z|² + 2))**, with z = x + iy.
- (c) **Cross-checks.**
  - E₃(1) = 297/200 = 1/(10/27 + 10/33) (the archive's 2+2 split of Abar, eigenvalues 27/20 and 33/20). E₅(1) = 4/3.
  - E₃(1)/E₅(1) = 891/800 = lim_{c→∞} ρ(c) of `s3.channel_resolved_susceptibility`.
  - At |z| = 1 the block eigenvalues are 3/2 ∓ √(9 + 16 sin²ψ)/20 and E₅ = (5 − cos ψ)/3. These are Q92's P3 pair
    and P5 pole, in units of r².
  - An independent exact solve of the full 64×64 Gbar(z), as a 128×128 real system in `fmpq_mat`, at
    z = 1/2 + i/3, 3/2 − 2i/5 and −7/4 + 5i/2, reproduces E₃ and E₅. The response is real.
- (d) **Harmonics.** E₃(−z) = E₃(z): the hidden 4₃ sees only the second clock harmonic, so modes m and m + 12 alias.
  E₅(z) − E₅(−z) = −(2/3)Re z: the hidden 4₅ sees the first harmonic.

**Theorem 3 (the obstruction).**
- (a) **No H term with a fixed coefficient.** For every a ≠ 0 there is no constant σ and no function f with
  E_s(m) = f(m) + σ·h_s for both s = 3, 5 at all 24 modes.
  - Proof: (E₃ − E₅)(m) − (E₃ − E₅)(m + 12) = (2/3)Re(aω⁻ᵐ). The phases arg a − 2πm/24 are distinct mod 2π, so at most
    two of the 24 modes have Re(aω⁻ᵐ) = 0. A constant split would need zero at all of them.
- (b) **The same with the history energy added.** For K = s_H·H⊗I + w·Gbar:
  (E₃ᴷ − E₅ᴷ)(m) − (E₃ᴷ − E₅ᴷ)(m + 12) = (2/3)·w·Re(aω⁻ᵐ).
  - So the joint term is not "clock + σH" on the hidden 8.
  - Adding it to s_H·H does not give the archived additive form s_H·H⊗I + r²·I⊗L either: that form splits the two
    channels by 2s_H at every mode.
- (c) **The weight is free.**
  - The hidden values are homogeneous of degree 1 in (s_H, w). Every hidden ratio therefore depends only on
    κ_J = w/s_H.
  - The one-step defects αS_f⊗I + I⊗B that vanish on every solution y_t = (aT)^t·y₀ are exactly α·D_a. So the recurrence
    fixes the joint defect only up to a scalar, and κ_J is not fixed. This is Theorem 4(a) of
    `s3.urt_step_clock_kinetic`, carried over to the joint defect.
- (d) **Backward transfer.** For T = Q₂ᵀ/2, Tbar′ = Tbarᵀ and Pbar′ = Pbar. So Gbar′(z) = Gbar(z)ᵀ, and every hidden
  response is the same.

**Corollary (the obstruction).**
- The joint clock–history defect with the window-shift transfer, in either direction, does not tie κ to H on the
  native hidden 8.
- It makes the chronology coefficient c and the clock weight one parameter (Theorem 1c, as in Q92). It fixes neither.
- Together with `s3.urt_step_clock_kinetic` (clock-only defects): no Gaussian kinetic term built from the URT
  recurrence, in these classes, fixes κ = r²/s_H. The recurrence route to κ is closed under these hypotheses.
- The structural reason is general: a recurrence fixes its defect only up to a scalar (Theorem 3c), whatever the
  transfer T. A further case analysis over T cannot fix κ. It needs a datum that relates the defect's weight to H's.

## Proof

Every numbered relation is an exact check in `certificate.py`, Parts A–F.

**Theorem 1.**
- 120·Tbar is `histories.twirled_chronology_code(D₀)`. It is cross-checked against an independent twirl of Q₂ through
  `hidden8.code_kernel` over the 60 rotations.
- Q₂ᵀQ₂ = 2(I + X₀) is checked in history coordinates.
- 240·Pbar is the twirl of (2T)ᵀ(2T). Its Walsh conjugate is diagonal with entries (6 − k)/6.
- 240·Abar = 240I + 240Pbar − 2(120Tbar) − 2(120Tbar)ᵀ is an integer matrix identity against `hidden8`'s A240.
- Weight preservation, [H, Tbar] = 0 and the 60 commutations are integer identities.
- (d): the Kronecker identity is checked in sympy on ℤ₂₄ ⊗ ℂ² with symbolic a and ā and a non-normal integer block (it
  is bilinear, so the block size does not matter). Plane waves: (S_f v)_t = ω^{m((t+1) mod 24)} = ω^m·v_t, by an exact
  exponent congruence for all 24 modes. The mode block (ω^m − aT)ᴴ(ω^m − aT) = I + |z|²TᵀT − zT − z̄Tᵀ is a sympy
  identity with ω̄^m = ω^{−m}. Averaging is linear, which gives Gbar(z).

**Theorem 2.**
- (a): Tbar S₅ = Tbarᵀ S₅ = S₅/6 and Pbar S₅ = (2/3)S₅ are integer identities on all 20 columns. So im S₅ is
  Gbar(z)-invariant for every z, the Schur elimination is the restriction, and
  E₅ = 1 + (2/3)|z|² − (z + z̄)/6.
- (b): on the 20 columns of S₃:
  - S₃ᵀ·Tbar·S₃ = 0;
  - Tbar²S₃ = −S₃/100;
  - Tbarᵀ S₃ = −(1/4)·Tbar S₃;
  - TbarᵀTbar S₃ = S₃/25;
  - |Tbar v|² = |v|²/25;
  - Pbar = 1/2 and H = 18 on both S₃ and Tbar S₃;
  - rank[S₃, Tbar S₃] = 8.
  These relations fix the 2×2 frame matrices exactly: Tbar u₁ = u₂/5, Tbar u₂ = −u₁/20, Tbarᵀ = transpose.
  Then E₃ = det G₃/(G₃)₂₂, with G₃(z) = (1 + |z|²/2)I − zτ − z̄τᵀ, is a sympy identity.
- (c):
  - the 891/800 limit is a sympy limit of ρ(c) = 27(3c+40)(11c+120)/(800(c+12)²);
  - the |z| = 1 characteristic polynomial is compared with (λ − 3/2)² − (9 + 16 sin²ψ)/400;
  - the full solve is the real form [[A, −B], [B, A]], with A = Re Gbar(z) and B = Im Gbar(z), on exact Fractions in
    `fmpq_mat`; it agrees on one column each of S₃ and S₅, and vᵀ·Im(Gbar⁻¹v) = 0.
- (d): sympy identities under z ↦ −z, z̄ ↦ −z̄. The structural reason is that the frame matrix of Tbar has zero
  diagonal, so conjugating by diag(1, −1) sends Gbar(z) to Gbar(−z) and fixes u₁.

**Theorem 3.**
- (a) and (b) are sympy identities for the mode-(m, m+12) difference, plus the counting argument above. (b) eliminates
  u₂ from 18s_H + w·G₃(z) exactly.
- (c): homogeneity is a sympy identity under (s_H, w) ↦ (s·s_H, s·w). The defect statement is
  (αS_f⊗I + I⊗B)(aT)^t y₀ = (αaT + B)(aT)^t y₀; at t = 0, with y₀ arbitrary, B = −αaT (sympy solve on a generic block).
- (d): the twirl of Q₂ᵀ equals the transpose of the twirl of Q₂, and the twirl of Q₂Q₂ᵀ equals the twirl of Q₂ᵀQ₂
  (integer identities). Gbar(z)ᵀ is the entrywise conjugate of the Hermitian Gbar(z), and v is real, so the responses
  agree.

## Scope (the hypotheses this holds under)

- **Transfer.** T = Q₂/2 or Q₂ᵀ/2 only. Not covered: the σ₁ clock permutation P_σ₁, the Q72 bridge B_D₀, the URT
  segment (1 − λ)Q + λP_σ₁ of Q104, and history-metric-weighted defects (I⊗C)·D_a.
- **Dictionary.** D₀ only (the Q64-selected class). The other 767 classes are not computed.
- **Averaging.** The Gram is A5-averaged, as the archive's Abar. The unaveraged single-dictionary Gram is not
  A5-equivariant and is not treated.
- **Observable.** The static Schur elimination onto the hidden 8, mode by mode. The defect is shift-covariant, so the
  clock modes decouple exactly. Theorem 3(a) uses only the pair of modes m and m + 12.
- **"H term with a fixed coefficient"** means E_s(m) = f(m) + σ·h_s with σ independent of m. With σ allowed to depend
  on m the statement would be empty, since any two numbers can be written that way.
- **The modulus π/e and the phase θ are taken as given.** No reading of the transport is selected. Theorems 2 and 3
  hold for every a ≠ 0.
- **No physics claim.**
  - E₃ and E₅ are static source-level energies, not poles or couplings.
  - No measured value or fitted constant enters. δ⋆, δ_cl and Δ do not enter.
  - None of the four historical ARFs is used or matched.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `research_archive/2026-11-14_q92_clock_overlap_reading/` (Claude) | reading y_{t+1} − e^{2iθ}Qy_t, A5-averaged, declared weight r² = (π/e)²; poles on V; (4,2,2,0) at every ψ; K(ψ) in the K_c family iff ψ = 0, then c = r²; W = Reynolds[Q − Qᵀ] lives only in the Walsh-3 quartet | conditional THEOREM + OBSTRUCTION | docstring read; not imported or run. Its P5 pole and P3 pair are re-derived independently here (Theorem 2c). New here: \|a\| ≠ 1, the Schur-eliminated E₃, the harmonic split, and the weight question |
| `research_archive/2026-11-15_q104_clock_transport/` | y_{t+1} − e^{2iθ}Ty_t is not fixed by gauge covariance, the Q56 vacuum or 24-periodicity; T = I, Q, P_σ₁, B_D₀ give four laws | obstruction | read (its `docs/RESEARCH_STATE.md` summary). Complementary: Q104 says T is not fixed; this says the weight is not fixed for T = Q |
| `research_archive/2026-11-14_q86_parity_history_energy/` | H_bits = 60·Reynolds[Qᵀ(I − QᵀQ)Q]; c/60 is the unfixed relative weight of the one-step Dirichlet form against that loss | OBSTRUCTION + THEOREM | read (RESEARCH_STATE summary); not re-run. See "What stays open" 3 |
| `research_archive/2026-11-13_q85_chronology_coefficient/` | c is free under every centrally symmetric chronology | obstruction | cited (Corollary: c and the clock weight become one free parameter) |
| `research_archive/2026-11-18_q161bv_native_history_clock_charge/` | declared joint clock–history difference with σ₁; charged zero-mode exclusion | conditional THEOREM | read; different transfer (σ₁) and a different question (zero modes, not weights) |
| `claude_team/results/2026-12-06_s3_urt_step_clock_kinetic/` | clock-only defects: one-step class, forced mass, free weight; Part F: Q₂ᵀQ₂ = 2(I + X₀) | review pending | Part F identity re-checked; Theorem 4(a) carried over (Theorem 3c) |
| `claude_team/results/2026-12-06_s3_no_native_scale_label/` | R_m depends only on κ; three units of H | review pending | cited |
| `claude_team/results/2026-12-04_s3_channel_resolved_susceptibility/` | `hidden8.py`; ρ(c) | review pending | `hidden8` imported; the limit 891/800 is a cross-check |
| `cathedral_engine.histories` | `Q2`, `twirled_chronology_code`, `a5_on_codes`, `dictionary_index` | regression-tested | used; the twirl is cross-checked against an independent route |

Search terms: joint clock, clock–history transport, clock–history defect, covariant difference with Q, S_f⊗, twisted
chronology, clock overlap, `kron` with Q2. The hits under `research_archive/2026-12-01_rh_light_cone_prime_spirals/`
belong to the unrelated RH track.

## What stays open

1. **Other transfers and dictionaries.** P_σ₁ (unitary, so TᵀT = I and Pbar does not split the channels), B_D₀, the
   Q104 segment, and the other 767 classes. By Theorem 3(c) none of them can fix the weight. They could only change the
   harmonic structure.
2. **A datum fixing w/s_H.** Unchanged from P3.2b: a KMS or detailed-balance condition linking the clock to the
   history chain; a Green–Kubo matching; restored isotropy of a pole; the charged pole of P1.
3. **A normalisation rule for chain-built forms (idea, not tested).** Q86 writes H itself as a Reynolds average of a
   Gram built from Q, and Abar is one too (Theorem 1c). A rule giving every URT-chain Gram the same weight would fix
   κ_J. But `s3.urt_step_clock_kinetic` shows "unit weight" is not canonical (three meanings), so such a rule would be a
   new postulate. It would need to be stated and tested exactly.
4. **The harmonic split.** The joint defect lets the hidden 4₃ see the clock only at the second harmonic and the 4₅ at
   the first. Q53 records a related aliasing of m and m + 12 for charge-two currents. Whether this has a role is open.
   It is not claimed.

## Final comparison (measured values, if any; never used upstream)

None. No measured value is compared or used.
