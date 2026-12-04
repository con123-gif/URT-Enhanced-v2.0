# Channel resolution escapes C3. On the native hidden 8, static Schur RG, source reparametrisation and scale invariance leave exactly one number: ρ(c) = y₅/y₃ = 9/8 − 9c²/(800(c+12)²), which lies in (891/800, 9/8] for every c ≥ 0.

- Problem: P3.1 (continued; the escape named by `s3.observable_axiom_classification`)
- Lane: s3
- Type: CLASSIFICATION (a general theorem plus the exact native instance)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-04 16:46 UTC. Exit 0, 45 exact checks in 1.1 s, using integers, `fractions` and sympy. No
  floating point enters any check. The local team-CI runner (`team_ci.py run --only`) reported `pass 1.81s`.
  Team CI: see the commit's run.
- Check: `s3.channel_resolved_susceptibility`
- Importable construction: `hidden8.py` in this folder. It holds U_h data, P3, P5, H and 240·Abar on any dictionary,
  plus the A5 face and code actions, all built from `cathedral_engine`. s4 can import it, per the LEAD DIRECTIVE.

## Statement

**Setting.** A *channel-resolved configuration* is a pair (H, B). H is positive definite on a finite-dimensional real
inner-product space V, and B: ℝʳ → V is injective. Its **static pencil** is (X, Y) = (BᵀB, BᵀH⁻¹B). The pencil
spectrum ν(H, B) is the multiset of the r eigenvalues of X⁻¹Y. Equivalently, it is the spectrum of the compression of
H⁻¹ to ran B. These r numbers are the static channel susceptibilities. The *channel-resolved universe* 𝒰_ch is the set
of rules F that assign a real number to every configuration, for every r and V. It contains the traced universe of the
previous result, whose rules see only μ = Σ_λ tr(BᵀP_λB)δ_λ.

**Axioms.**

| key | exact condition on F |
|---|---|
| G_V | F(UHUᵀ, UB) = F(H, B) for every isometric isomorphism U: V → V′ |
| RGW | F(H, B) = F(H/H_hh, B) for every orthogonal split V = V_s ⊕ V_h with ran B ⊂ V_s. Here H/H_hh is the static Schur complement, i.e. Gaussian elimination of V_h |
| N_GL | F(H, BT) = F(H, B) for every T ∈ GL(r): reparametrising the source channels changes nothing. This contains the scalar N of the traced result (T = √t·I) and independent per-channel normalisation |
| RGi | F(sH, B) = F(H, B) for every s > 0 |

**Theorem 1 (classification over 𝒰_ch).** F satisfies G_V, RGW and N_GL **if and only if** F(H, B) = f_r(ν(H, B))
for symmetric functions f_r of r positive numbers. F also satisfies RGi if and only if every f_r is invariant under a
common rescaling, i.e. F depends only on the **ratios** of the static channel susceptibilities.

**Theorem 2 (the native hidden source).** Take the following native objects:
- U_h = M·Ph/√2, the archived isometry from faces to codes, restricted to the hidden 8 = im P3 ⊕ im P5. Call this B, with r = 8.
- K_c = H + c·Abar. Here H = 15I − Σ_{i<j}X_iX_j, and Abar is the A5 Reynolds average of (I − Q)ᵀ(I − Q). Q is the
  URT two-successor transfer, pulled through the Q64-selected dictionary D₀ = (0,2,4,6,10,9).

Then for every c ≥ 0:

- (a) **Valid configuration.** V = Walsh 2 ⊕ Walsh 3 (dimension 35) is K_c-invariant and contains ran B. K_c|_V is
  positive definite, and B is an isometry (X = I₈). So (K_c|_V, B) is a configuration in the sense of Theorem 1.
  Note that K_c itself is singular on the constant history, which the source does not see (checked).
- (b) **Exact susceptibility operator.** BᵀK_c|_V⁻¹B = y₃(c)·P₃ + y₅(c)·P₅, where

  y₅(c) = 3/(4(c+12)) and y₃(c) = 10/(360+27c) + 10/(360+33c).

  The intertwiner block P₃(BᵀK⁻¹B)P₅ is **exactly zero**. The two channels decouple even though A5 alone would allow
  mixing them, since 4₃ ≅ 4₅.
- (c) **One number survives.** The pencil spectrum is {y₅ ×4, y₃ ×4}. By Theorem 1, every rule satisfying G_V, RGW,
  N_GL and RGi takes a value on this source that is a function of

  **ρ(c) = y₅/y₃ = 27(3c+40)(11c+120) / (800(c+12)²) = 9/8 − 9c²/(800(c+12)²),**

  and ρ itself is such a value (F = max ν / min ν is admissible).
- (d) **Shape in c.** ρ′(c) = −27c/(100(c+12)³). So ρ is stationary at c = 0, strictly decreasing for c > 0, and
  ρ(0) = 9/8 with ρ → 891/800 as c → ∞. Hence **891/800 < ρ(c) ≤ 9/8 for every c ≥ 0.** The underived chronology
  coefficient c moves ρ by less than 9/800, i.e. by less than 0.8 %.
- (e) **Values.** ρ(1) = 152091/135200 ≈ 1.1249334. Other exactly inverted points: ρ(3) = 22491/20000 and
  ρ(7/2) = 864459/768800.

**Corollaries.**
- C1. **The traced obstruction C3 does not extend to 𝒰_ch.** In the traced universe, RGW, N and RGi together leave only
  constants. In the channel-resolved universe, G_V, RGW, N_GL and RGi leave exactly one non-trivial dimensionless,
  normalisation-free, static-RG-invariant number on the native source.
- C2. **ρ is not traced data.** The isotropic configuration ((288/17)·I₈, I₈) has the same traced (m₀, m₋₁) = (8, 17/36)
  as the native source at c = 0, but it has ρ = 1, not 9/8.
- C3. **Relative channel normalisation is irrelevant to ρ.** This answers the previous open uncertainty. Rescaling the
  P3 and P5 channels independently, by (2, 1/3), changes the traced h_eff but leaves both pencil eigenvalues
  unchanged. This is checked on the exact c = 1 operator.
- C4. **Consistency.** The traced survivor of the previous result, h_eff = m₀/m₋₁ = 2/(y₅ + y₃), reproduces exactly its
  certified h_eff(c) = 72(c+12)(3c+40)(11c+120)/(1691c² + 40800c + 244800).

## Proof

**Theorem 1.**
- (⇐)
  - G_V: X and Y are unchanged.
  - RGW: by the block-inverse identity (H⁻¹)_ss = (H/H_hh)⁻¹ with ran B ⊂ V_s, both X and Y are unchanged *as
    matrices*. The certificate checks this symbolically on the generic symmetric 3×3 matrix for both splits, and on an
    exact 5×5 instance with a rank-2 source.
  - N_GL: (TᵀXT)⁻¹(TᵀYT) = T⁻¹(X⁻¹Y)T, a similarity, so the spectrum is unchanged. This is checked on the instance
    together with an exact Cayley orthogonal U.
  - RGi sends ν to ν/s.
- (⇒)
  - Put V_s = ran B. The reduced operator H_s = H/H_hh is positive definite on V_s, which has dimension r, and
    B: ℝʳ → V_s is invertible.
  - Then X⁻¹Y = B⁻¹H_s⁻¹B, so ν = spec(H_s⁻¹).
  - Choose an orthonormal eigenbasis (e_i) of H_s with H_s e_i = e_i/ν_i. Let E map the standard basis to (e_i), and
    put T = B⁻¹E. Then BT = E is an isometry, and EᵀH_sE = diag(1/ν_i).
  - So F(H, B) = F(H_s, B) by RGW, = F(H_s, E) by N_GL, = F(diag(1/ν), I_r) by G_V. This is a function of ν alone.
  - f_r is symmetric because a permutation of the basis is both orthogonal and in GL(r).
  - With RGi, f_r(ν/s) = f_r(ν).
  - This direction is a written proof. It needs no computation beyond the identities checked for (⇐).

**Theorem 2.** Every relation below is an exact integer-matrix identity in the certificate (Parts 0–2).
- **Provenance.**
  - D₀ is one of the 8 classes that `histories.selected_orbit()` recomputes (the Q64 selection).
  - P3 and P5 are orthogonal rank-4 projectors.
  - On both images the 60 face rotations have character (4, 0, 1, −1, −1). So the hidden 8 is 4 ⊗ ℝ², and its A5
    multiplicity space is 2-dimensional.
  - M, H and Abar commute with all 60 rotations, taken in the same order on codes and on faces.
- **Walsh structure.** H = 2k(6−k) on Walsh block k, and Abar preserves every Walsh block. So V = Walsh 2 ⊕ 3 is
  K_c-invariant. On V, K_c ≥ 16·I for c ≥ 0, because H ≥ 16 there and Abar is an average of Gram matrices. The certificate
  also confirms positive definiteness by exact LDLᵀ pivots at c = 0, 1, 3 and 7/2.
- **Source relations.** Write S_s = M·P_s, so that U_hP_s = S_s/√2. The certificate checks:
  - S_sᵀS_{s′} = 2δ_{ss′}P_s, so U_h is isometric on the hidden 8.
  - S₅ lies in Walsh 2 and S₃ in Walsh 3.
  - H·S₅ = 16·S₅ and H·S₃ = 18·S₃.
  - Abar·S₅ = (4/3)·S₅.
  - (Abar − 27/20)(Abar − 33/20)·S₃ = 0, while S₃ itself is not an Abar eigenvector.
  - S₃ᵀ·Abar·S₃ = (3/2)·S₃ᵀS₃. This is the equal 2 + 2 split.
  - S₅ᵀS₃ = 0 and S₅ᵀ·Abar·S₃ = 0.
- **Closed forms.**
  - K_c⁻¹S₅ = S₅/(16 + 4c/3).
  - span{S₃, Abar·S₃} is K_c-invariant. On it, K_c⁻¹S₃ = αS₃ + β·Abar·S₃, where (18 + ct)(α + βt) ≡ 1 modulo
    t² − 3t + 891/400. sympy solves this for α and β.
  - Then (1/2)S₃ᵀK⁻¹S₃ = (α + 3β/2)·P₃ = y₃·P₃.
  - The cross term is α·S₅ᵀS₃ + β·S₅ᵀ·Abar·S₃ = 0.
  - sympy verifies the closed forms of y₃, ρ and ρ′, the limit, and ρ − 891/800 = 27(c+6)/(100(c+12)²) > 0.
- **Independent route (Part 3).** For c = 0, 1, 3 and 7/2, the certificate transforms K_c to the Walsh basis, inverts
  its 35×35 restriction to V exactly with Fractions, and forms (1/2)P₈MᵀK_V⁺MP₈. It equals y₃(c)P₃ + y₅(c)P₅ entry by
  entry, as a 20×20 rational matrix. This route does not use the Krylov algebra.
- **Corollaries.**
  - C2 is exact arithmetic.
  - C3 rescales the exact c = 1 operator by T = 2P₃ + (1/3)P₅. It checks that (TYT − y₃TXT)P₃ = 0 and
    (TYT − y₅TXT)P₅ = 0, and that the traced h_eff moves.
  - C4 is a sympy identity.

## Scope (the hypotheses this holds under)

- **Channel resolution is the premise.** Rules may depend on the pencil (X, Y), not only on the traced measure μ. This
  is exactly the premise that `s3.observable_axiom_classification` named as escaping its obstruction C3. C3 itself is
  untouched: it still holds in the traced universe.
- **N_GL is a hypothesis.** It is stronger than the traced N: it allows any invertible reparametrisation of the source
  channels. Theorem 1 is stated and proved only with N_GL. Weaker invariance groups (for example orthogonal source
  rotations only, or only the A5 commutant GL(2) ⊗ I₄) are not claimed in the general theorem.
- **Injective sources.** B is required to be injective. A rank-deficient B could carry the number of null channels as
  extra data. The native B is an isometry.
- **Static scheme.** ρ is a ratio of z = 0 susceptibilities. It is **not** a pole, a residue or an on-shell quantity.
  The quartet response still has no pole at z = 0.
- **The archive's "Schur relaxation" is static** (the LEAD DIRECTIVE question, answered from the archive text).
  - In `URT_SOURCE_SCHUR_WARD_CONTACTS_2026_11_10.py` (lines 120–175), the 64-history field is eliminated by exact
    Gaussian integration of the Euclidean 64×24 action, giving the energy V = −½h*A⁻¹h with A = A_clock(θ, E).
  - The second-order Ward "relaxation" term is −⟨δh − A′y, A⁻¹(δh − A′y)⟩.
  - Q56 describes the same operation as "the exact Schur elimination of the 64-history Gaussian fields".
  - The 24-clock enters as a lattice direction inside A, with Fourier symbol E + r²(2 − 2cos δ). It is not a resolvent
    frequency z.
  - So RGW (static Schur complement) is the archive's own operation. The frequency-dependent reduction S(z), under which
    RG invariance would select nothing, is not what the archive uses.
  - The script was read, not re-executed.
- **Dictionary.** Theorem 2 is proved on the Q64-selected class D₀. All 8 orbit-1 classes give identical quartet data
  (Q82), but that equality is cited, not re-checked here. On the archived unselected dictionary at c = 1, the cited
  poles 266/15 (P5) and 389/20, 391/20 (P3, equal split) give ρ_arch = 152099/138320 ≈ 1.0996168. That is arithmetic on
  cited poles, not a re-derivation. Other classes have unequal Walsh-3 splits (Q82), so ρ depends on the dictionary.
- **c is underived** (Q85). ρ is pinned only to the window (891/800, 9/8] until c is derived.
- **No physics claim.** ρ is a source-level ratio of the static susceptibilities of the two hidden quartet channels of
  the conditional chronology operator. It is not a charged pole, a coupling or α, and none of the four historical ARFs
  is used or matched. No measured value or fitted constant enters. δ⋆ and δ_cl do not enter.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-04_s3_observable_axiom_classification/` | traced universe: RGW ⇔ f(m₀, χ); C3 obstruction; names channel resolution as the escape | review pending | its h_eff(c) reproduced exactly here (C4) |
| `research_archive/2026-11-13_q82_oriented_source_weights/` (Q82) | K_c branch values on D₀ (4/3; 27/20, 33/20; dark 3/2); weights (4,2,2,0); c-independence of the projectors; archived poles lie on unselected classes | closed internally | the D₀ relations re-derived independently from `cathedral_engine`, with no Q73 re-run (Part 1); they match |
| `research_archive/2026-11-10_urt_arf_forward/new_gate/URT_NATIVE_QUARTET_SOURCE_WEIGHTS_2026_11_10.md` | archived Kbar poles and the equal P3 split (unselected dictionary) | source-level, NumPy | cited; used only for ρ_arch arithmetic |
| `research_archive/2026-11-10_urt_arf_forward/new_gate/URT_SOURCE_SCHUR_WARD_CONTACTS_2026_11_10.py` | defines the Schur energy and the second-order Ward relaxation term | conditional | read, not re-executed: shows Schur relaxation is static (Scope) |
| `research_archive/2026-11-12_q56_nonlinear_stationary/Q56_STATIONARY_CLOCK_THEOREM.md` | "exact Schur elimination of the 64-history Gaussian fields" | theorem + obstruction | read |
| `RESEARCH_LOG.md` 24-clock entry: "Native Schur susceptibility ratio 1.09375324868–1.12492013914", with E3(m) − E5(m) = 2 for all modes | by my reading, the ratio E3/E5 = (18 + x_m)/(16 + x_m), x_m = r²(2 − 2cos δ_m), over the 24 clock modes: H alone, no chronology, clock-dressed, transcendental r = π/e | — | read, not re-executed. A different object; it agrees with this result at the common point x = 0, c = 0, where both are 18/16 = 9/8 |
| `research_archive/2026-11-15_q154_physical_photon_response/` | v61 Wilson electromagnetic response | conditional | read; a different object (no hidden-source pencil) |
| `claude_team/results/2026-12-04_s4_*` | no importable hidden-8 module existed (checked 16:37 UTC) | — | `hidden8.py` here fills that gap |

Search terms: Schur relaxation, susceptibility ratio, generalised/generalized eigenvalue, channel-resolved, pencil,
266/15, 27/20, 33/20, Walsh-3, y5/y3. The hits under `2026-12-01_rh_light_cone_prime_spirals/` and the RH swarm belong
to the unrelated RH track.

## What stays open

1. **Dictionary census (next, cheap).** Compute ρ_D(c) on all 768 A5 classes with `hidden8.abar240(D)`, using the
   branch values a₂, μ± and the P3 split w±. Decide whether the selected orbit is distinguished by ρ, for example as an
   extremum, or only by Q64. Run it as one batch; this is not a slab grind.
2. **A selection inside "functions of ρ".** Theorem 1 selects the *number* ρ, not a functional form. Any extra axiom
   that fixed the form (for example additivity of log ρ under decoupled unions) would be a new hypothesis and must be
   named.
3. **c.** ρ is stationary at c = 0, and c is otherwise free (Q85). Whether a native principle fixes c, or whether ρ's
   c-robustness makes the question moot for this observable, is for Con and lane s2.
4. **Physical identification.** It requires gates B–D (the charged map). ρ is dimensionless, so it needs no scale label
   (P3.2 does not arise for it), but it is a static-scheme ratio.

## Final comparison (measured values, if any; never used upstream)

None. No measured value is compared or used.
