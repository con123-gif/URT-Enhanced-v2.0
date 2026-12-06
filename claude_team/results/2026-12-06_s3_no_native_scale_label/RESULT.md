# No native scale label in the static channel-resolved universe. Admissible observables of dilation weight w are Λ^(−w) × (ratios). The native static constraints cut out a cone whose radius nothing native fixes: the unit of H is H, H/2 or H/15 depending on the integrality or Laplacian rule, and π/e and the 24-clock do not enter. The clock-dressed extension runs only through κ = r²/s_H, and r = π/e is declared there.

- Problem: P3.2
- Lane: s3
- Type: OBSTRUCTION, with a classification of the weight-w admissible observables
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06 12:43 UTC, exit 0, 48 checks in 0.5 s.
  - Exact integers, `fractions` and sympy throughout.
  - The transcendental clock values (π/e, cos of irrational angles) use only `mpmath.iv`, i.e. rigorous intervals.
  - No floating-point number decides any check, except the tolerance used to compare with the archive's printed
    decimals (Theorem 5d).
  - The local team-CI runner (`team_ci.py run --only`) reported `pass 0.82s`. Team CI: see the commit's run.
- Check: `s3.no_native_scale_label`
- Imports: `hidden8.py` from `2026-12-04_s3_channel_resolved_susceptibility/`, and `cathedral_engine.histories`.

## Statement

**Setting.** This is the channel-resolved universe 𝒰_ch of `s3.channel_resolved_susceptibility`:
- configurations (K, B), with K > 0 on V and B injective;
- pencil spectrum ν = spec(X⁻¹Y), where X = BᵀB and Y = BᵀK⁻¹B;
- axioms G_V (isometry), RGW (static Schur elimination) and N_GL (source reparametrisation). A rule satisfying all
  three is *admissible*.

The native configuration is K_c = H + c·Abar on V = Walsh 2 ⊕ Walsh 3, with B = U_h on the hidden 8 and the
Q64-selected dictionary D₀. Its pencil spectrum is {y₅⁴, y₃⁴}, where:
- y₅ = 3/(4(c+12));
- y₃ = 10/(360+27c) + 10/(360+33c);
- ρ = y₅/y₃.

**Definition (scale label).**
- The *native dilation* is δ_s: (K, B) ↦ (sK, B), for s > 0.
- A rule F has *weight w* if F∘δ_s = s^w·F for every s. Weight 0 is RGi: the observable is dimensionless.
- A native observable *carries a scale label* if two things hold: it has weight w ≠ 0, and the native data fix its
  value. Equivalently, the native data fix the dilation, i.e. they supply a native unit.
- A dimensionless number does not by itself say at what scale it applies; a weight-w number does once a unit is
  fixed. This is the static-universe form of the precision-scope note in RESEARCH_STATE §6: "a geometric theory must
  state the scale its α applies at."

**Theorem 1 (weights: classification).**
- An admissible F has weight w **if and only if** F = f_r(ν), with every f_r symmetric and homogeneous of degree −w.
- Equivalently, F = Λ^(−w)·F₀, where:
  - Λ = (ν₁⋯ν_r)^(1/r) is admissible of weight −1;
  - F₀ = Λ^w·F is admissible of weight 0.
- So the whole scale content of 𝒰_ch is one positive number per configuration. Everything else is ratios.
- On the native source, every admissible weight −1 observable equals y₅(c)·g(ρ(c)) for a function g that F fixes.
  Examples (certified):

  | F | g(ρ) |
  |---|---|
  | arithmetic mean | (ρ+1)/(2ρ) |
  | harmonic mean | 2/(ρ+1) |
  | geometric mean | ρ^(−1/2) |
  | max | 1 |
  | min | 1/ρ |
  | power mean, p = 2 | √(2ρ²+2)/(2ρ) |

**Theorem 2 (the native static constraint set is a cone).** Consider these constraints:
- (k1) symmetric;
- (k2) commutes with the 60 code rotations;
- (k3) preserves Walsh 2 and Walsh 3;
- (k4) annihilates the constant history;
- (k5) ≥ 0, and > 0 on V;
- (k6) S₅ is an eigenvector;
- (k7) span{S₃, K S₃} is invariant, with the equal 2+2 split;
- (k8) S₅ᵀ K S₃ = 0.

Each holds for H and for Abar separately:
- For Abar, (k5) is certified exactly. 240·Abar is the sum of 60 Gram matrices G_gᵀG_g, re-executed, so Abar ≥ 0.
- For H, (k5) follows from H = W·diag(2k(6−k))·W/64.

Each constraint is linear in K or a cone condition. So all of them hold on the whole cone
𝒦 = {aH + b·Abar : a > 0, b ≥ 0}. On 𝒦:
- y₅ = 1/(16a + 4b/3);
- y₃ = ½[1/(18a + 27b/20) + 1/(18a + 33b/20)].

These reduce to the certified y₅(c) and y₃(c) at (a, b) = (1, c). The cone has two coordinates:
- the angle b/a = c, which is Q85's free chronology coefficient;
- the radius, which is the dilation: y_s ↦ y_s/s, with ρ unchanged.

The only numbers in the native static data that carry weight are the eigenvalues 16 and 18 (H), 4/3, 27/20 and 33/20
(Abar), and c. All of them are set by the coefficient convention.

**Theorem 3 (the unit of the pair-flip generator is not fixed).** H = Σ_{i<j}(I − X_iX_j) = 15I − A_pair, where
A_pair is the 0/1 adjacency of a 15-regular graph on the 64 histories.
- (a) The same generator has three standard normalisations:
  - **H** = D − A, the combinatorial Laplacian. Its entries are integers {15, −1, 0} with gcd 1.
  - **H/2** = Σ_{i<j} Π⁻_ij, the sum of the 15 pair-odd orthogonal projectors Π⁻_ij = (I − X_iX_j)/2. Its spectrum is
    {0, 5, 8, 9}, which is primitive.
  - **H/15** = I − A_pair/15, the random-walk Laplacian. A_pair/15 is row-stochastic.
- (b) **The integrality rules disagree.**
  - {s > 0 : sH has integer entries} = ℤ>0, so the primitive choice is s = 1.
  - {s > 0 : spec(sH) ⊂ ℤ} = ½ℤ>0, so the primitive choice is s = ½. This is because gcd(10, 16, 18) = 2: for
    s = p/q in lowest terms, s·e ∈ ℤ ⇔ q | e.
  - In the Walsh basis H is diagonal, so the entry rule becomes the spectrum rule there. Integrality depends on the
    basis.
- (c) **Native weight −1 values move with the convention.** At c = 0, y₅ = 1/16, 1/8 and 15/16 under H, H/2 and H/15.
  ρ(0) = 9/8 in all three.

**Theorem 4 (no modulus and no clock in the static configuration).**
- Q₂[h, h′] = 1 exactly when h′ ≡ 2h + b (mod 64) with b ∈ {0, 1}. This is the 6-bit window shift of the doubling
  map, and Q₂⁶ = J.
- H and 240·Abar are 64×64 integer matrices, so K_c ∈ (1/240)ℤ^(64×64)[c].
- So the static configuration (K_c, U_h) has no input for the URT modulus π/e (nor for the rotation φ⁻²; Q58) and no
  clock factor. Its observables are functions of c and the dictionary only. They are the same for every modulus.

**Theorem 5 (the clock-dressed extension).** Take the archived G = s_H·H ⊗ I₂₄ + r²·I₆₄ ⊗ L₂₄⁽²⁾(θ), with r = π/e,
θ = 2π/φ² and s_H = 1 in the archive. Its hidden-channel ratio at Fourier track m is
R_m = (18s_H + r²ℓ_m)/(16s_H + r²ℓ_m), where ℓ_m = 2 − 2cos(2θ − 2πm/24).
- (a) R depends on (s_H, r²) only through **κ = r²/s_H**.
- (b) 2/φ² = 3 − √5 is irrational, so ℓ_m > 0 at all 24 modes. The interval bound is min ℓ_m > 7.657 × 10⁻³.
- (c) ∂R/∂s_H = 2r²ℓ/(16s_H + r²ℓ)² > 0. With r = π/e held fixed, the conventions H, H/2 and H/15 therefore give three
  pairwise disjoint 24-mode profiles. This is interval-certified at every m: R_m(H/15) < R_m(H/2) < R_m(H).
- (d) At s_H = 1 the archive's range is reproduced:
  - the minimum is R₆ = 1.09375324868301572…;
  - the maximum is R₁₈ = 1.12492013913953492…;
  - against the archived 1.0937532486830157 and 1.124920139139535.
- (e) R_m < 9/8 = R(ℓ = 0) = ρ(0) at every mode, in every convention. The zero-momentum endpoint is the only
  convention-free value of the clock family, and no clock mode reaches it.

**Corollary (the obstruction).** Take the static channel-resolved universe on the native hidden source.
1. The values fixed by the native static data are exactly the weight-0 values, i.e. the functions of ρ(c).
   - If F has weight w ≠ 0 and F ≠ 0 at the native point, then F takes the value s^w·F along the dilation orbit.
   - Every point of that orbit satisfies (k1)–(k8) (Theorem 2).
   - Adding either integrality rule still leaves at least two admissible s (Theorem 3).
2. No native datum of the static configuration fixes the dilation:
   - integrality does not (Theorem 3b);
   - the pair-flip graph does not, since it has three standard Laplacians (Theorem 3a);
   - the URT modulus and the 24-clock do not enter (Theorem 4).
3. Hence **no native observable of the static channel-resolved universe carries a scale label.**
4. The one scale-like label anywhere in the native Gaussian sector is the 24-clock Fourier mode m of the clock-dressed
   extension. The values it labels depend on κ = r²/s_H (Theorem 5). The archive introduces κ's numerator by
   declaration (r = π/e "as the readout velocity"), and its denominator is the unfixed unit of H.
5. The minimal extra datum that would give a native scale label is a derivation of κ, i.e. the clock stiffness in
   units of the pair-flip generator. A native pole with a residue would also do (see "What stays open").

## Proof

Every numbered relation is an exact check in `certificate.py`, Parts A–E.

**Theorem 1.**
- For any configuration, X⁻¹·Bᵀ(sK)⁻¹B = (X⁻¹Y)/s, so ν(sK, B) = ν(K, B)/s.
  - The certificate checks this identity with symbolic s on an exact positive definite 4×4 instance with a rank-2
    source.
  - It also holds by the one-line algebra (sK)⁻¹ = K⁻¹/s.
- By Theorem 1 of `s3.channel_resolved_susceptibility`, an admissible F is f_r(ν). Then F∘δ_s = s^w·F ⇔
  f_r(ν/s) = s^w·f_r(ν) for every ν and s, i.e. f_r is homogeneous of degree −w.
- Λ is symmetric and homogeneous of degree 1 in ν, so it has weight −1 (checked symbolically). Λ^w·F then has weight
  0, and it is admissible because products of admissible rules are admissible.
- On {y₅⁴, y₃⁴} put y₃ = y₅/ρ. A degree-1 homogeneous symmetric f_8 gives f_8 = y₅·f_8(1,1,1,1,1/ρ,1/ρ,1/ρ,1/ρ). The
  certificate checks, for the six listed rules, that F/y₅ has no y₅-dependence.

**Theorem 2.**
- (k1)–(k4) and (k8) are checked for H and for 240·Abar as exact integer-matrix identities.
- (k6) and (k7) are checked as exact relations:
  - H S₅ = 16 S₅ and H S₃ = 18 S₃;
  - 240·Abar·S₅ = 320 S₅;
  - (240Abar)²S₃ − 720(240Abar)S₃ + 128304 S₃ = 0, i.e. (Abar − 27/20)(Abar − 33/20)S₃ = 0;
  - S₃ᵀ(240Abar)S₃ = 360 S₃ᵀS₃.
- (k5): W² = 64I and WHW = 64·diag(2k(6−k)), with H|_V ≥ 16. For Abar, 240·Abar = Σ_g (Y₂P_gᵀ)ᵀ(Y₂P_gᵀ) with
  Y₂ = 2(I − Q) in code coordinates (60 Gram terms, re-executed), so Abar ≥ 0. Hence aH + bAbar ≥ 16a > 0 on V.
- Linear and cone conditions are preserved under a > 0, b ≥ 0 combinations.
- The cone formulas for y₅ and y₃ follow from the eigen and Krylov relations exactly as in
  `s3.channel_resolved_susceptibility`. sympy checks their reduction at (1, c) and their dilation behaviour.

**Theorem 3.**
- The 15 pair-flip permutation matrices are built independently from bit operations. Each is a symmetric involution.
- Σ(I − X_iX_j) = H, and (I − X_iX_j)² = 2(I − X_iX_j).
- A_pair = 15I − H is 0/1, symmetric, with row sums 15.
- The spectrum of H comes from the exact Walsh diagonalisation. The two integrality sets follow from gcd(spec) = 2 and
  gcd(entries) = 1, with the lowest-terms argument above. The certificate cross-checks the denominators q ≤ 49.
- The three c = 0 values use y_s = 1/(s·E_s) with E₅ = 16 and E₃ = 18 (Theorem 2's relations).

**Theorem 4.**
- Every entry of Q₂ is compared with the window-shift rule, and Q₂⁶ = J is computed exactly.
- The dtype of H and every entry of 240·Abar are checked to be integers.
- The construction takes no real parameter: `histories.Q2()`, `hbits()` and `a5_on_codes()` have no arguments.

**Theorem 5.**
- (a) and (c) are sympy identities.
- (b): sympy gives 2/φ² = 3 − √5, which is not rational. If 2θ − 2πm/24 ∈ 2πℤ, then 2/φ² ∈ ℚ, a contradiction. The
  positive lower bound for all 24 modes is an `mpmath.iv` interval computation at 40 digits.
- (c), (d) and (e) are interval comparisons. The archive decimals are float prints, so they are compared within
  10⁻¹⁵ and 10⁻¹⁴. That is a cross-check of the archive's numbers, not an exactness claim.

## Scope (the hypotheses this holds under)

- **𝒰_ch premise.** These are the premises of `s3.channel_resolved_susceptibility`: channel resolution, N_GL, injective
  sources, and the static scheme (z = 0).
- **"Native static data"** means:
  - H, Abar_{D₀}, c, U_h (as B), P3, P5, the A5 code action, the Walsh grading and the Q64 selection;
  - the constraint list (k1)–(k8) and the two integrality rules.
  - A new native datum outside this list is not covered. Examples: a derived κ, a pole with residue from the charged
    map, a frequency variable fixed in native units.
- **Dictionary.**
  - Theorems 3 and 4 are dictionary-free (H and Q₂ do not depend on D).
  - Theorem 2 is checked on D₀ only. That Abar_D preserves Walsh 2 and 3 for every class was certified in
    `s3.rho_dictionary_census`, not re-checked here.
- **Theorem 5** concerns only the archived additive generator G = s_H H ⊗ I + r² I ⊗ L₂₄⁽²⁾(θ):
  - with the charge-two link and golden θ;
  - through the hidden-channel diagonal ratio.
  - Other link fields, holonomies or interacting generators are not covered.
  - That the archive introduces r = π/e by declaration was **read** (sources below), not re-executed. The ratio range
    was re-executed.
- **No physics claim.**
  - ρ(0) = 9/8 and the R_m are source-level static ratios, not poles, couplings or α.
  - No measured value or fitted constant enters. δ⋆ and δ_cl do not enter.
  - None of the four historical ARFs is used or matched.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-04_s3_channel_resolved_susceptibility/` | 𝒰_ch; G_V + RGW + N_GL ⇔ f(ν); y₃, y₅, ρ on the native hidden 8 | review pending | `hidden8.py` imported; the source relations (k6)–(k8) re-verified here |
| `claude_team/results/2026-12-04_s3_observable_axiom_classification/` | traced universe; RGW + N + RGi ⇒ constant (C3) | review pending | not re-run; consistent (weight 0 = RGi) |
| `claude_team/results/2026-12-04_s3_rho_dictionary_census/` | ρ_D(c) on all 768 classes; ρ_D(0) = 9/8 for every D | review pending | not re-run; 9/8 = R(ℓ = 0) here |
| `research_archive/2026-11-12_native_clock_rate/CLOCK_RATE_AND_FLUX_QUADRATURE.md`, Theorem 1 | G = Hbits⊗I₂₄ + r²I₆₄⊗L₂₄, r = π/e, θ = 2π/φ²; E₃(m) − E₅(m) = 2 at every m; "no kinematic clock-rate dilation is derived"; response ratio range 1.0937532486830157–1.124920139139535 | exact theorem + numerics | range re-executed with intervals (Theorem 5d). The κ-dependence and convention dependence (5a, c, e) are new |
| `research_archive/2026-11-08_native_h64_diffusion/CATHEDRAL_NATIVE_H64_GREEN_KUBO_SPATIAL_EMERGENCE_2026-11-08.md`, line 84 | "Use the **frozen primitive radial factor** r = π/e as the readout velocity"; D = r²/5 | declaration inside a theorem | read |
| `research_archive/2026-11-10_urt_arf_forward/new_gate/URT_NATIVE_24_HOLONOMY_SOURCE_POLE_NO_GO_2026_11_10.md`, `URT_NATIVE_CLOCK_A5_NO_GO_THEOREM_2026_11_10.md` | A_E = E·I₂₄ + (π/e)²L, E = 18 (4₃), 16 (4₅) | conditional | read |
| `docs/RESEARCH_STATE.md` §6, precision-scope note | "a geometric theory must state the scale its α applies at" | recorded note | read; this result answers it for the static universe |
| Q58 (PROGRAMME P2 frontier) | affine conjugacy; φ⁻² drops out of the symbolic law | closed | Q₂'s window-shift form re-verified (Theorem 4) |
| Q85 (PROGRAMME P2 frontier) | every centrally symmetric chronology leaves c free | closed | cited: the angle of the cone 𝒦 |
| `cathedral_engine.histories` | Q2, hbits, a5_on_codes, dictionary_index | regression-tested | used |

Search terms: scale label, renormalisation scale, native unit, dilation weight, lattice spacing, anisotropy, π/e,
pi/e, clock rate, readout velocity. The hits under `research_archive/2026-12-01_rh_light_cone_prime_spirals/` belong
to the unrelated RH track.

## What stays open

1. **κ (next).** Derive κ = r²/s_H from a primitive datum, or prove that the URT recurrence plus the 24-clock cannot
   fix it. First test: write the recurrence z_{t+1} = (π/e)e^{2πi/φ²}·(…) as a Gaussian clock kinetic term and decide
   exactly whether it gives a *uniform* stiffness r²L₂ on the 24-cycle. The rescaling y_t = λ^t u_t that would remove
   |λ| is not 24-periodic, since λ²⁴ ≠ 1.
2. **c and κ are both relative stiffnesses.** c is the chronology direction relative to the pair-flip generator; κ is
   the clock relative to the pair-flip generator. They have the form of anisotropy coefficients. A condition that
   fixes them would need a dimension-carrying native reference, e.g. a pole. This is an idea, not a claim.
3. **Frequency dependence.** In a reduction S(z), z has weight 1. A z-dependent native observable then gets a scale
   label only if z is fixed in native units, which is the same question. This is not proved here.
4. **A pole with a residue** from the charged map (gates B–D) would supply a native weight-1 reference, so ratios such
   as μ/m would be native. This is P1's object, not P3's.

## Final comparison (measured values, if any; never used upstream)

None. No measured value is compared or used.
