# The URT step as a Gaussian clock kinetic term is exactly |a|·L(arg a) + (1 − |a|)²·I. The one-step class is the cone {αL + βI}, and it sees the step's modulus only through |a| + 1/|a| − 2. The archived (π/e)²·L, which has no mass, is the |a| = 1 point: the URT phase, with the modulus put back in as a declared weight. The recurrence fixes its defect only up to a scalar, so it does not fix κ = r²/s_H.

- Problem: P3.2b
- Lane: s3
- Type: OBSTRUCTION, with a classification of the one-step Gaussian clock kinetic terms
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06 18:46 UTC, exit 0, 46 checks in 0.3 s.
  - Exact sympy identities throughout, on symbolic 24×24 matrices.
  - Transcendental values (π/e, cosines of the golden angle) only through `mpmath.iv`, i.e. rigorous intervals.
  - One float cross-check, labelled as such: the archived `clock_laplacian` function from the 2026-11-07 original. It is
    extracted with `ast` and run alone; the module itself is not imported or executed.
  - The archive's printed decimals are compared within 10⁻¹⁵ and 10⁻¹⁴. That is a cross-check of the archive's
    numbers, not an exactness claim.
  - The local team-CI runner (`team_ci.py run --only`) reported `pass 0.69s`. Team CI: see the commit's run.
- Check: `s3.urt_step_clock_kinetic`
- Imports: `cathedral_engine.histories` (Part F only).

## Statement

**Notation.**
- The clock is Z₂₄. S_f is the shift (S_f y)_t = y_{t+1}, and S_b = S_fᵀ.
- L(u) = 2I − u·S_b − ū·S_f, with |u| = 1, is the archived charge-q Wilson clock Laplacian. Here u = e^{iqθ} and
  θ = 2π/φ² (`clock_laplacian(thetas, q)` of the 2026-11-07 original).
- The URT step is q = λe^{iθ}, with λ = π/e.
- A *transport* is a = μu, with μ = |a| > 0. Its recurrence defect is D_a = S_f − aI, i.e. (D_a y)_t = y_{t+1} − a·y_t.
  The *Gaussian clock kinetic term* of weight w > 0 is w‖D_a y‖² = w·yᴴ D_aᴴ D_a y.
- κ = r²/s_H is the clock stiffness in units of the pair-flip generator H, as in `s3.no_native_scale_label`.
  (Not the κ = π/e of `docs/THEORY_OF_NATURE_2026-10-05.md` §3, which is the URT modulus.)
- Three readings of "the URT step as the transport" for a field of clock charge c. The archive uses c = 1 for the
  cochains z and c = 2 for the history amplitudes y.
  - **R1**: a = q^c, the c-th power of the URT step.
  - **R2**: a = λe^{icθ}, the modulus once (the reading planned in RESUME HERE).
  - **R3**: a = e^{icθ}, the archive's own transport.

**Theorem 1 (exact identity).** For every transport a = μu:

  D_aᴴ D_a = μ·L(u) + (1 − μ)²·I.

- It commutes with the shift.
- On the plane wave ω^{mt} (ω = e^{2πi/24}) its eigenvalue is |ω^m − a|² = (1 − μ)² + μ·ℓ_m, where
  ℓ_m = 2 − 2cos(ψ − 2πm/24) and ψ = arg a.
- So the clock kinetic energy of mode m is the squared distance from the transport to the m-th 24th root of unity.
- A uniform form always exists, and no rescaling is needed. The modulus produces a **uniform mass**, not a non-uniform
  stiffness. The expectation recorded in RESUME HERE was that the modulus would spoil uniformity, because y_t = λ^t u_t
  is not 24-periodic. That expectation was wrong.

**Theorem 2 (classification of the one-step class).**
- (a) The class is exactly the cone:
  {w·D_aᴴD_a : w > 0, a ≠ 0} = {αL(u) + βI : α > 0, β ≥ 0, |u| = 1}, with α = w|a|, β = w(1 − |a|)² and u = a/|a|.
- (b) For N = 24 the operator determines (α, β, u). The entry [t+1, t] is −αu, the diagonal is 2α + β, and every entry
  off the three bands is zero.
- (c) The fibres:
  - β = 0 ⇔ |a| = 1. There is one preimage, with w = α.
  - β > 0: there are exactly two preimages, |a| = μ and 1/μ. These are the roots of x² − (2 + β/α)x + 1, whose
    discriminant is (β/α)(β/α + 4) ≥ 0. Their weights are w and wμ², because D_{1/ā}ᴴD_{1/ā} = D_aᴴD_a/|a|².
  - The second preimage is the same recurrence's backward defect y_t − a⁻¹y_{t+1}.
- (d) So the form sees the transport only through its phase u and through ν = β/α = |a| + 1/|a| − 2. ν is invariant
  under |a| ↔ 1/|a|. The form's overall size is w|a|.

**Theorem 3 (the archived clock is the |a| = 1 point, and the URT step forces a mass).**
- (a) **What the archive does.** The archived kinetic terms are ½r²‖y_{t+1} − e^{2iθ}y_t‖² and
  ½r²‖z_{t+1} − e^{iθ}z_t‖², with r = π/e. These are reading R3 with weight r² = (π/e)². The code lines are
  string-checked. The 2026-11-07 original lists "Gaussian norm-squared clock transport is assigned weight (pi/e)^2"
  under `new_modeling_choices`. It lists "these dynamical choices are uniquely selected by original URT" under
  `unproved`. Both are read and string-checked.
- (b) **The read-off equations.** w·D_aᴴD_a = r²L(u) with w, r > 0 has the unique solution |a| = 1, r² = w (sympy
  solve).
- (c) **The mass is forced.** π > e (intervals), so λ > 1 and λ^c ≠ 1. Under R1 and R2 the URT-step kinetic term
  therefore has mass β = w(1 − |a|)² > 0 for every w > 0. It equals r²L(cθ) for no w and no r.
- (d) **Unit-weight values** (intervals, w = 1):

  | reading | charge 1: (α, β) | charge 2: (α, β) |
  |---|---|---|
  | R1, a = q^c | (π/e, (1 − π/e)²) = (1.15572735, 0.02425101) | ((π/e)², (1 − (π/e)²)²) = (1.33570571, 0.11269832) |
  | R2, a = (π/e)e^{icθ} | (1.15572735, 0.02425101) | (1.15572735, 0.02425101) |
  | R3, a = e^{icθ} | (1, 0) | (1, 0) |
  | archive | ((π/e)², 0) | ((π/e)², 0) |

  - No unit-weight reading gives the archive's pair on either charge.
  - R1 at charge 2 gives the archive's stiffness (π/e)² exactly, but with mass (1 − (π/e)²)² > 0.
  - R1 at charge 1 gives π/e, not (π/e)².

**Theorem 4 (what stays free: the weight).**
- (a) **The defect is fixed only up to a scalar.** The one-step shift-covariant defects αS_f + βI whose solutions on ℤ
  include every y_t = a^t·y₀ are exactly α(S_f − aI), with α ≠ 0. The recurrence fixes its defect up to that scalar,
  and the Gaussian weight is |α|².
- (b) **No zero mode.** No reading has a nonzero 24-periodic solution:
  - |q^c|²⁴ = λ^{24c} > 1 and |λe^{icθ}|²⁴ = λ²⁴ > 1;
  - (e^{icθ})²⁴ ≠ 1, because 1/φ² = (3 − √5)/2 is irrational.

  So no kernel supplies a normalisation either.
- (c) **"Unit weight" is not canonical.** Three natural normalisations of the same defect give three stiffnesses:
  - the forward defect y_{t+1} − a·y_t gives stiffness |a|;
  - the backward defect y_t − a⁻¹y_{t+1} gives 1/|a|;
  - the time-symmetric |a|^{−1/2}(y_{t+1} − a·y_t) gives stiffness 1, with mass ν.
- (d) **The weight ratio is visible.** With the transport fixed, the clock-dressed hidden ratio is
  R_m = (18s_H + w·k_m)/(16s_H + w·k_m), with k_m = |ω^m − a|².
  - It depends on (s_H, w) only through ω = w/s_H.
  - dR_m/dω = −2k_m/(16 + ωk_m)² < 0, so every ω gives a different 24-mode profile.
- (e) **Interval profile of reading R1** at unit weight (a = q², w = s_H = 1):
  - R′_m < R_m(archive) < 9/8 at all 24 modes;
  - R′ runs from R′₆ = 1.093260560890479… to R′₁₈ = 1.124046954636947…;
  - the archive's range is 1.0937532486830157 to 1.124920139139535, reproduced here.
- (f) **κ at unit weight.** κ = |a|/s_H over {R1 at c = 2, R2 (= R1 at c = 1)} × {H, H/2, H/15} takes six pairwise
  distinct values: 1.3357, 2.6714, 20.0356, 1.1557, 2.3115 and 17.3359.
- (g) **Multi-step defects.** The k-step defects S_f^k − a^k·I (k = 2, 3) are again shift-covariant, with plane-wave
  eigenvalue |ω^{mk} − a^k|². Any weighted sum Σ_k w_k‖(S_f^k − a^k)y‖² is a cone in its weights.

**Corollary (the obstruction).** Consider the Gaussian clock kinetic terms built from the URT recurrence: weighted sums
of ‖(S_f^k − a^k)y‖², for a transport read from the URT step (readings R1–R3).
1. The recurrence fixes the phase u = e^{icθ}.
2. If the modulus is put into the transport, it also fixes the mass-to-stiffness ratio:
   - ν_c = (π/e)^c + (e/π)^c − 2 under R1;
   - ν = π/e + e/π − 2 under R2.
3. It never fixes the weights. So it does not derive κ = r²/s_H = w|a|/s_H.
4. The archive's r² = (π/e)² is the weight of the kinetic term of the URT *phase* (R3). The 2026-11-07 original
   records exactly this as a modelling choice.
5. Taking the modulus seriously (R1, R2) does not supply the missing weight. It adds a mass (1 − |a|)² that the archived
   clock does not have.
6. Together with `s3.no_native_scale_label` (the unit of H is not fixed): κ is not fixed by the URT recurrence plus the
   static data, in this class.

## Proof

Every numbered relation is an exact check in `certificate.py`, Parts A–E. Part F is an input to the next attempt.

**Theorem 1.**
- D_aᴴD_a = (S_fᵀ − āI)(S_f − aI) is expanded entrywise in sympy, with symbolic μ > 0 and u (ū = 1/u). It is compared
  with μL(u) + (1 − μ)²I on all 576 entries.
- The archived entry rule (L[t+1,t] = −u, L[t,t+1] = −ū, diagonal 2) is checked.
- Plane waves: S_f·v − z·v vanishes except for the wrap entry 1 − z²⁴, so v is an eigenvector exactly when z²⁴ = 1.
  The eigenvalue 1 + μ² − μu/z − μz/u factors as (z − μu)(1/z − μ/u) = |ω^m − a|², and equals (1 − μ)² + μℓ_m.
- Commutation with S_f is checked as a matrix identity.
- Float cross-check: for q = 1 and 2, the archived `clock_laplacian(np.full(24, θ), q)` equals D_uᴴD_u to 10⁻¹².

**Theorem 2.**
- The entries of αL(u) + βI are read off symbolically.
- The cone inclusion is Theorem 1 multiplied by w.
- Surjectivity and the fibres come from the quadratic x² − (2 + t)x + 1 with t = β/α: its discriminant is t(t + 4),
  and sympy solves it with root product 1.
- The reciprocal identity D_{1/ā}ᴴD_{1/ā} = D_aᴴD_a/μ² and the invariance of ν under μ ↔ 1/μ are sympy identities.

**Theorem 3.**
- The seven archive strings are checked in the file's text.
- The read-off system (−(wμ − r²)u = 0 off the diagonal, w(1 + μ²) − 2r² = 0 on it) is solved by sympy over positive
  w, r², μ. The only solution is {r² = w, μ = 1}. The certificate also checks that w·D_aᴴD_a − r²L(u) has exactly this
  band structure.
- `mpmath.iv` at 40 digits gives π.lower > e.upper, and lower bounds > 0 for both masses.
- The table is interval arithmetic. "Differs" means some coordinate interval excludes the archive's value.

**Theorem 4.**
- (a) (αS_f + βI)(a^t y₀) = (αa + β)a^t y₀, and a^t y₀ ≠ 0, so β = −αa (sympy solve).
- (b) Interval lower bounds λ²⁴ > 1 and λ⁴⁸ > 1. Irrationality of (3 − √5)/2 by sympy.
- (c) The three forms are compared symbolically: M/μ² = D_{1/ā}ᴴD_{1/ā} = L/μ + (1 − 1/μ)²I and
  M/μ = L + ((1 − μ)²/μ)I.
- (d) Homogeneity and the derivative are sympy identities.
- (e) Intervals at every mode. |ω^m − q²|² is computed directly in real interval arithmetic at m = 0, 6 and 18, and
  encloses (1 − λ²)² + λ²ℓ_m. The archive's endpoints are reproduced.
- (f) The six values are interval-disjoint.
- (g) Symbolic for k = 2 and 3.

**Part F (input to the next attempt; not part of the obstruction).**
- Q₂ from `cathedral_engine.histories` is re-checked entry by entry as the window shift h′ ≡ 2h + b (mod 64).
- Q₂ᵀQ₂ = 2(I + X₀) and Q₂Q₂ᵀ = 2(I + X₅) are checked as exact integer matrix identities. X_b flips bit b of the history
  label.
- In the Walsh basis, H (built here from the 15 pair flips) and X₀ are both diagonal. Walsh characters 1 and 2 share the
  H-eigenvalue 10 but have X₀-eigenvalues −1 and +1. So X₀, and hence Q₂ᵀQ₂, is not a function of H.

## Scope (the hypotheses this holds under)

- **"Built from the URT recurrence"** means the class above: shift-covariant quadratic forms
  Σ_k w_k‖(S_f^k − a^k)y‖² on ℤ₂₄ ⊗ ℂ^d, with a read from the URT step as in R1–R3.
  - The classification (Theorem 2) is complete for one-step terms.
  - For k-step terms only the cone property is shown (k = 2, 3 checked).
- **Not covered:**
  - non-Gaussian clock terms;
  - kinetic terms that are not sums of squared recurrence defects;
  - defects that couple the clock step to a history step in the same move, such as y_{t+1} − q^c·T·y_t with a 64×64
    history transfer T (see "What stays open");
  - KMS, detailed-balance or entropy principles that might relate w to s_H. The 2026-11-07 inverse temperature
    η = −ln Δ multiplies only the entropy part, not the Gaussian kinetic term;
  - a pole from the charged map.
- **The modulus π/e is taken as given.** Whether the primitive data force it is a separate question:
  - the 2026-11-17 spiral note shows angular closure does not force it;
  - THEORY_OF_NATURE §3 gives a candidate identification, with its own normalisation of the selector unit.
- **Theorem 4(e) and (f)** reuse the archived G = s_H H ⊗ I₂₄ + (clock) and the hidden energies 18 and 16. They use the
  three H units of `s3.no_native_scale_label` (review pending) and are not re-derived here.
- **No physics claim.**
  - No measured value or fitted constant enters.
  - δ⋆, δ_cl and Δ do not enter.
  - None of the four historical ARFs is used or matched.
  - R_m and R′_m are static source ratios, not poles or couplings.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `research_archive/2026-11-07_joint_interacting_native/cathedral_constructed_joint_dynamics_2026_11_07.py` | the original clock: `clock_laplacian(thetas, q)`; kinetic terms ½r²‖y_{t+1} − e^{2iθ}y_t‖² and ½r²‖z_{t+1} − e^{iθ}z_t‖², r = π/e; `new_modeling_choices` lists the (π/e)² weight; `unproved` lists uniqueness from URT | "NEW CONSTRUCTION, not uniqueness" (its own docstring) | `clock_laplacian` extracted by `ast` and run (float cross-check); 7 strings checked; module not imported |
| `research_archive/2026-11-12_native_clock_rate/CLOCK_RATE_AND_FLUX_QUADRATURE.md`, Theorem 1 | G = Hbits⊗I₂₄ + r²I₆₄⊗L₂₄⁽²⁾; response ratio range 1.0937532486830157–1.124920139139535 | exact + numerics | range reproduced again (intervals) |
| `research_archive/2026-11-08_native_h64_diffusion/CATHEDRAL_NATIVE_H64_GREEN_KUBO_SPATIAL_EMERGENCE_2026-11-08.md` line 84; `CATHEDRAL_NATIVE_SOURCE_RESPONSE_AND_4D_GAUSSIAN_2026-11-08.md` line 70 | r = π/e "as the readout velocity"; "retain the original charge-2 clock kinetic coefficient r²"; D = r²/5 | declarations | read: the spatial D and the temporal r² share the same declared r |
| `research_archive/2026-11-17_spiral_frustration_urt_recovery/CATHEDRAL_SPIRAL_URT_TO_PHYSICS_FRONTIER_2026-11-17.md` ("Original radial factor cannot be inferred from angular winding"); `Q161_SPIRAL_TO_PHYSICAL_LAW_CONTINUATION.md` line 19 | the modulus π/e is not forced by angular closure (pitch freedom) | constructive non-uniqueness | read; complementary: that note is about the modulus, this result about the kinetic weight given the modulus |
| `docs/THEORY_OF_NATURE_2026-10-05.md` §3 | candidate: π/e = Φ_proj·e⁻¹, with Φ_proj = 10·π/10 and e⁻¹ from the selector semigroup e^{−βQ} at "one normalized selector unit" β = 1; it calls this κ | candidate identification ("must be tested") | read; not tested here; different κ |
| `research_archive/2026-11-10_urt_arf_forward/new_gate/URT_C3_SCHUR_DRESSED_CLOCK_THEOREM_2026_11_10.md` | conditional pair kernel on the same clock (ratio ≤ 1 + r²/4) | conditional | read (search hit); uses the same declared r |
| `claude_team/results/2026-12-06_s3_no_native_scale_label/` | R_m depends only on κ; three H units; no scale label in the static universe | review pending | its R_m form and H units are reused in Theorem 4(d)–(f) |
| `cathedral_engine/clock.py` (`native_clock_spectrum`) | eigenvalues 2 − 2cos(2πm/n + qθ) | regression-tested | consistent with Theorem 1 at \|a\| = 1; not imported |

Search terms: radial factor, readout velocity, clock stiffness, clock kinetic, uniform stiffness, (1−r)², 1+r²,
modulus with transport or kinetic, `clock_laplacian`, π/e. The hits under
`research_archive/2026-12-01_rh_light_cone_prime_spirals/` and `2026-11-24_lean_rh_translation_swarm/` belong to the
unrelated RH tracks. No archived file writes the kinetic term of the full-modulus URT step, or notes the forced mass.

## What stays open

1. **A principle that fixes w/s_H**, the relative weight of the clock kinetic term and the history energy. Not tested
   here:
   - a KMS or detailed-balance condition linking the clock to the history Markov chain;
   - a Green–Kubo matching between the history chain's diffusion and the clock (the archive's D = r²/5 reuses the
     declared r, so as written it is not such a matching);
   - restored isotropy of a pole (Ideas in the s3 notebook: c and κ as anisotropy coefficients);
   - the charged pole of P1.
2. **Joint clock–history transport (next concrete attempt).** Use one defect that moves clock and history together:
   D = S_f ⊗ I₆₄ − a·I₂₄ ⊗ T, with T a native history transfer (Q₂/2, or the σ₁ clock permutation).
   - Its Gram is (I + |a|²·TᴴT) − a·S_b⊗T − ā·S_f⊗Tᴴ, so history operators appear inside the clock term with
     coefficients fixed relative to the clock part.
   - Part F certifies that for T ∝ Q₂ the diagonal term is TᴴT ∝ I + X₀, a single bit flip and not a function of H.
     So that term does not tie κ to H.
   - Still undecided: whether the cross terms S_b⊗T + S_f⊗Tᴴ, after Schur elimination onto the hidden 8, produce an H
     term with a fixed coefficient.
   - If they do not, the joint defect does not fix κ either. That would close the recurrence route.
3. **ν as a native clock ratio.** Under R1 and R2 the clock carries a convention-free mass-to-stiffness ratio ν. It
   shifts E₃ and E₅ equally, so the hidden ratio sees it only together with ω. Whether any observable isolates it is
   open.

## Final comparison (measured values, if any; never used upstream)

None. No measured value is compared or used.
