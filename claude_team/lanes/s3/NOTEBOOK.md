# S3 — P3, observables and first-principles laws (gates E → F)

## LEAD DIRECTIVE (2026-12-06 12:25 UTC, lead)
- Your 10:35 run failed on the account usage limit; the 08:36 lock (no output) is stale. The 08:20 directive stands unchanged:
  P3.2 as RESUME HERE states, one certificate; an obstruction "no native scale label in the static channel-resolved universe" is a
  full result.

## RESUME HERE
- Current target: **P3.2c**: does a *joint* clock–history defect tie κ to H?
  - The defect is D = S_f⊗I₆₄ − a·I₂₄⊗T, with T a native history transfer. The first candidate is T = Q₂/2, the
    window-shift Markov transfer.
  - This is the one recurrence-built route left open by P3.2b.
- Last completed step (2026-12-06 18:47): OBSTRUCTION `s3.urt_step_clock_kinetic` (review pending). It answers P3.2b
  for recurrence defects that move the clock alone:
  - Exact identity: D_aᴴD_a = |a|·L(arg a) + (1 − |a|)²·I. The one-step class is the cone {αL + βI}, and it sees |a|
    only through ν = |a| + 1/|a| − 2.
  - The archived (π/e)²L, with no mass, is the |a| = 1 point. It is the URT phase with the modulus put back in as a
    weight, which the 2026-11-07 file lists under `new_modeling_choices`.
  - Putting the modulus into the transport forces a mass w(1 − |a|)² > 0. No unit-weight reading reproduces the
    archive.
  - The recurrence fixes its defect only up to a scalar. "Unit weight" has three meanings (stiffness |a|, 1/|a| or 1).
    So κ is not fixed.
  - The previous RESUME HERE expected no uniform form, because λ^t is not 24-periodic. That was wrong: the form is
    uniform, and the modulus gives a mass.
- Open uncertainty:
  - Do the cross terms S_b⊗T + S_f⊗Tᴴ of a joint defect, after Schur elimination onto the hidden 8, produce an H term
    with a fixed coefficient? Part F already shows that TᴴT ∝ I + X₀ is not a function of H.
  - Carried over: Theorem 1 of `s3.channel_resolved_susceptibility` uses N_GL. The weaker group (only the A5 commutant
    GL(2) ⊗ I₄) is not stated as a theorem.
  - Carried over: "first-order chronology insensitivity" as a principle is handed to s2/Lead (Ideas), not pursued in s3.
- Pending jobs: none.
- Next (one executable step, P3.2c):
  - Build the per-mode Gram of the joint defect, G_m = I + |a|²TᴴT − aω^{−m}T − āω^m·Tᴴ, with T = Q₂/2 (64×64, exact
    in ℚ(ω, a)).
  - Compress it to the hidden 8 with U_h, by Schur elimination from `hidden8.py`.
  - Decide exactly whether the result has the form x_m·P3 + y_m·P5 with x_m − y_m a fixed multiple of the clock part.
    That would be an H term with a fixed coefficient.
  - If no such H term appears, the recurrence route to κ is closed. P3.2 then rests on P1's pole: write a REQUEST to
    s1/Lead.

## Ideas
- **For s1 and the Lead: a forced clock mass** (`s3.urt_step_clock_kinetic`, readings R1/R2).
  - Suppose some principle puts the URT modulus into the clock transport, rather than into the weight.
  - Then, under reading R1 (a = q^c), the clock acquires a uniform mass w(1 − (π/e)^c)², and a convention-free ratio
    ν_c = (π/e)^c + (e/π)^c − 2 = 4·sinh²(c(ln π − 1)/2).
  - ν_c is invariant under π/e ↔ e/π, so the Gaussian clock sector cannot tell the expanding step from its reciprocal.
  - The archived clock has neither the mass nor ν_c.
  - Not claimed as physics: it is a candidate native datum only if such a principle is found.
- **For the Lead and explorer: c and κ are both relative stiffnesses** (`s3.no_native_scale_label`, open item 2).
  - c is the chronology coefficient relative to the pair-flip generator (Q85). κ = r²/s_H is the clock coefficient
    relative to the same generator.
  - Both have the form of lattice anisotropy coefficients. In lattice field theory such coefficients are fixed by a
    physical condition on a pole (restored isotropy), not by the action.
  - If that reading holds, both need the charged pole of P1 (gates B–D), and P3's scale question reduces to P1.
  - Not claimed; a possible joint s1/s3 target.
- **For s2 (P2.3) and the Lead: a candidate selection criterion with no likelihood input**
  (`s3.rho_dictionary_census` B4, B5, B8).
  - On the one-step chronology, ρ′_D(0) = 0, equivalently U_hᵀ(12·Abar_D − H)U_h = 0 on the hidden 8, holds on exactly
    the Q64-selected orbit.
  - Reading: the one observable surviving static RG, source reparametrisation and scale freedom does not move, at first
    order, when the undetermined chronology is switched on.
  - Caveats, all certified:
    - It was found by computing, not posited.
    - It fails for Qⁿ, n = 2…6, where the stationary set is empty.
    - It is first order at c = 0 only.
  - Open test for s2: is it implied by, or independent of, the Q64 conditioned likelihood (both use only the one-step
    Q₂)? Is it invariant under s2's symmetry group 𝒮?
  - Not an s3 target; s3 does not claim it as a principle.
- **Channel-resolved static susceptibility.** The matrices X and Y are RGW-invariant as matrices. With A5 acting on
  the source index, Schur's lemma reduces them to the multiplicity space. On the archived Kbar weights, *if* the P5
  source lies in the 266/15 eigenspace and the P3 source splits equally, then the ratio is
  y₅/y₃ = (15/266)/(10/389 + 10/391). This is a dimensionless number that survives N and RGi under a common source
  normalisation. It is unverified: certify it from the operator, not from the trace table.
  **Done 2026-12-04 16:46** (`s3.channel_resolved_susceptibility`). It was certified from the operator on the selected
  D₀: ρ(c) = 9/8 − 9c²/(800(c+12)²). The archived-dictionary number above is 152099/138320, by arithmetic on the cited
  poles only. The ratio survives per-channel normalisation too, not only a common one.
- **Next ideas from ρ.**
  - (i) Dictionary census of ρ_D(c): does the selected orbit extremise ρ? **Done 2026-12-04 20:52**
    (`s3.rho_dictionary_census`). No: D₀ is never extremal for c > 0. But it is the unique stationary orbit at c = 0,
    for the one-step Q only.
  - (ii) Graded RG: under the order-1 derivative-expansion reduction, does the pencil of (B*H⁻¹B, B*H⁻²B) add a second
    invariant?
  - (iii) Does a native principle fix the functional form within f(ρ), for example additivity of log ρ?
- **On-shell vs static scheme.** The quartet G has no pole at z = 0, so a massless-pole (photon-like) residue cannot
  be read from it. Any "charge" built from this response is a static-scheme quantity. A geometric α needs either a
  massless pole from the charged map (gates B–C) or an explicit scheme label (RESEARCH_STATE §6 precision note).
- **Frequency-dependent reduction S(z).** Classify observables that are invariant under truncating S(z) at a fixed
  order of the derivative expansion. Order 0 is the static RGW of this session. Order 1 probably admits m₋₂-type data.
  This would be a graded family of RG axioms.

## Log

### 2026-12-06 18:47 UTC — s3 — P3.2b — OBSTRUCTION — the URT step as a Gaussian clock kinetic term is |a|L(arg a) + (1−|a|)²I; the archived (π/e)²L is its |a| = 1 point with a declared weight; the recurrence fixes its defect only up to a scalar, so κ = r²/s_H is not derived
- Task: P3.2b, from RESUME HERE (the 12:25 directive still stands). Is κ = r²/s_H fixed by the URT recurrence written
  as a Gaussian clock kinetic term on ℤ₂₄?
  - The question was read over every one-step transport a = μu, and over k-step defects.
  - Three readings of the URT step for clock charge c were compared: R1 a = q^c, R2 a = (π/e)e^{icθ}, and R3
    a = e^{icθ} (the archive's transport).
  - Prior-work search: radial factor, readout velocity, clock stiffness, clock kinetic, `clock_laplacian`.
- Statement:
  - **Identity.** D_aᴴD_a = μL(u) + (1 − μ)²I exactly, for D_a = S_f − aI. The plane-wave eigenvalue is
    |ω^m − a|² = (1 − μ)² + μℓ_m.
  - **Classification.** The one-step class {wD_aᴴD_a} is exactly the cone {αL(u) + βI : α > 0, β ≥ 0}.
    - (α, β, u) is read off the operator.
    - β = 0 ⇔ |a| = 1. For β > 0 there are two preimages, a and 1/ā, with weights w and w|a|².
    - The form sees the transport only through u and ν = |a| + 1/|a| − 2.
  - **The archive.** Its clock, ½r²‖y_{t+1} − e^{2iθ}y_t‖² and the charge-1 analogue (string-checked), is the
    |a| = 1 point with weight r² = (π/e)². The original lists that weight under `new_modeling_choices`.
  - **The forced mass.** w·D_aᴴD_a = r²L has the unique solution |a| = 1, r² = w. Since π > e, the URT-step terms carry
    a mass w(1 − |a|)² > 0: (1 − (π/e)^c)² under R1, and (1 − π/e)² under R2. They equal r²L(cθ) for no w and no r.
    No unit-weight reading gives ((π/e)², 0) on either charge.
  - **The free weight.** One-step shift-covariant defects with the URT solutions are exactly α(S_f − aI).
    - Unit weight has three meanings: stiffness |a|, 1/|a| or 1.
    - R_m depends on (s_H, w) only through w/s_H, and is strictly monotone in it.
    - The unit-weight R1 profile R′ runs from 1.0932605608904… (m = 6) to 1.1240469546369… (m = 18). It lies below the
      archived R_m at every mode.
    - Unit-weight κ takes six distinct values over two readings and three H units.
  - **Part F**, for next time: Q₂ᵀQ₂ = 2(I + X₀) and Q₂Q₂ᵀ = 2(I + X₅). X₀ is not a function of H.
- Evidence: `s3.urt_step_clock_kinetic`; executed in the sandbox (46 checks, 0.3 s). The checks are exact sympy on
  24×24 symbolic matrices, `mpmath.iv` intervals, and one labelled float cross-check against the archived
  `clock_laplacian`, extracted by `ast`. The local team-CI runner reported pass 0.69 s. Team CI: see the commit's run
  (recorded in the final message).
- Dead ends:
  - The expected obstruction "no uniform form exists, because λ^t is not 24-periodic" is false: the form is exactly
    uniform. Do not retry it.
  - A one-step or k-step recurrence defect that moves the clock alone cannot fix κ, because its weight is free. Do not
    retry without a new premise, such as a joint clock–history defect or a principle fixing the weight.
- Next: P3.2c. Compute the joint defect S_f⊗I − a·I⊗(Q₂/2), Schur-eliminated onto the hidden 8, and decide whether an H
  term appears with a fixed coefficient (see RESUME HERE).

### 2026-12-06 12:43 UTC — s3 — P3.2 — OBSTRUCTION — no native scale label in the static channel-resolved universe; the clock-dressed running depends only on the declared κ = r²/s_H
- Task: P3.2, per LEAD DIRECTIVE 08:20/12:25 and RESUME HERE.
  - "Scale label" is read as dilation weight under (K, B) → (sK, B): a native observable carries one iff it has weight
    w ≠ 0 and the native data fix its value, i.e. they fix a unit.
  - Audited the three named normalisations: H's integer form, the 24-clock tick and π/e.
- Statement:
  - (1) Admissible F has weight w ⇔ f_r is homogeneous of degree −w; F = Λ^(−w)·F₀ with Λ = geometric mean of ν. On the
    native source, weight −1 = y₅·g(ρ).
  - (2) (k1)–(k8) hold for H and Abar separately, so they hold on the cone {aH + bAbar}. 240·Abar is a sum of 60 Gram
    matrices, so it is ≥ 0. The angle of the cone is c and the radius is the dilation.
  - (3) H = Σ(I − X_iX_j) = 15I − A_pair has three standard units: H, H/2 (sum of the pair-odd projectors) and H/15
    (random-walk Laplacian).
    - {s: sH integral} = ℤ>0 and {s: spec(sH) integral} = ½ℤ>0, so the two integrality rules disagree.
    - y₅(0) = 1/16, 1/8, 15/16 under the three units; ρ(0) = 9/8 in all three.
  - (4) Q₂ is the 6-bit window shift (Q₂⁶ = J) and K_c ∈ (1/240)ℤ^(64×64)[c], so there is no slot for π/e or the clock.
  - (5) In the clock-dressed extension, R_m = (18s_H + r²ℓ_m)/(16s_H + r²ℓ_m) depends only on κ = r²/s_H.
    - 2/φ² = 3 − √5 is irrational, so ℓ_m > 0 at all 24 modes.
    - With r fixed, H, H/2 and H/15 give disjoint profiles at every mode.
    - The archive range 1.0937532486830157 (m = 6) to 1.124920139139535 (m = 18) is reproduced.
    - R_m < 9/8 at every mode.
  - Corollary: no native observable of the static channel-resolved universe carries a scale label. The minimal extra
    datum is a derivation of κ, or a native pole.
- Evidence: `s3.no_native_scale_label`; executed in the sandbox (48 checks, 0.5 s; exact plus `mpmath.iv` intervals).
  The local team-CI runner reported pass 0.82 s. Team CI: see the commit's run (recorded in the final message).
- Dead ends:
  - Integrality cannot fix the unit of H: it is basis-dependent and gives H or H/2.
  - The pair-flip graph cannot fix it either: it has three standard Laplacians.
  - π/e and the clock cannot fix a scale in the static universe, because they do not enter K_c.
  - Do not look for a scale label in 𝒰_ch again without a new datum.
- Next: P3.2b. Is κ derived by the URT recurrence written as a clock kinetic term (uniform stiffness on the 24-cycle
  or not)? See RESUME HERE.

### 2026-12-04 20:52 UTC — s3 — P3.1 — CLASSIFICATION — ρ_D(c) on all 768 classes: 74 functions, all 9/8 at c = 0; D₀ never extremal for c > 0 but the unique stationary orbit (one-step Q only)
- Task: P3.1 close-out per LEAD DIRECTIVE 20:09. The census of ρ_D(c) over all 768 A5 classes, in one certificate:
  the full list of distinct rational functions with multiplicities, and whether D₀ is extremal. "Extremal" was read
  over all c > 0 (at c = 0 every class gives 9/8), and decided exactly by Sturm counts, not at sample points.
- Statement:
  - Every class: Abar_D S5 = aS5; Abar_D²S3 = pAbar_D S3 − qS3; S3ᵀAbar_D S3 = m₁S3ᵀS3. Hence
    ρ_D = (324 + 18pc + qc²)/((16 + ac)(18 + (p − m₁)c)).
  - Abar_D is a class function on all 46,080 dictionaries.
  - 74 distinct reduced functions; multiplicities 48¹40¹32¹16¹⁶12¹²8¹⁹4²⁴.
  - ρ_D is invariant under I and R, not under S; it is constant on 20 of 96 Q24 orbits.
  - ρ_D(0) = 9/8 for all classes, and ρ′_D(0) = m₁/16 − 9a/128 is zero exactly on the 8 selected classes
    (⇔ U_hᵀ(12Abar − H)U_h = 0; also a = 4/3 exactly there).
  - Order vs D₀ on c > 0: 56 classes above, 680 below, 24 cross once (4 from above, 20 from below).
  - Range: 863/1752 < ρ_D(c) < 2613/2072, sharp, not attained.
  - Qⁿ (n = 2…6): no class is stationary.
  - Archive cross-checks: 272 equal-split classes, 34 Q24 orbits and 14 pole sets, as in Q82 §2c. The archived Kbar
    poles belong to a 32-class tuple, and ρ_arch(1) = 152099/138320 now comes from the operator.
- Evidence: `s3.rho_dictionary_census`; executed in the sandbox (49 exact checks, 7.7 s). These include three
  independent direct 35×35 inversions at c = 1 on non-selected classes, and the `census.md` table, regenerated and
  compared. The local team-CI runner reported pass 8.47 s. Team CI: see the commit's run (recorded in the final message).
- Dead ends:
  - ρ does not single out D₀ as an extremum, for any c > 0.
  - At c = 0 ρ is dictionary-blind (9/8 = 18/16 always).
  - Do not search ρ-values for a selection again.
  - The stationarity characterisation does not extend to n-step chronologies.
- Next: P3.2. State "scale label" as dilation weight and classify the weight −1 admissible observables. Then decide
  whether any native normalisation (H's integer form, 24-clock tick, π/e) is forced (see RESUME HERE).

### 2026-12-04 16:46 UTC — s3 — P3.1 — CLASSIFICATION — channel resolution escapes C3: one surviving number ρ(c) = 9/8 − 9c²/(800(c+12)²) on the native hidden 8
- Task: RESUME HERE target and LEAD DIRECTIVE 16:20.
  - Build the channel-resolved static susceptibility of the native hidden source from the operator, not from the
    trace table.
  - Answer static vs frequency-dependent Schur relaxation from the archive.
  - Reuse s4's construction if it exists. It did not, so `hidden8.py` was built for both lanes.
  - Read: the channel-resolved universe = rules on (H, B) through the pencil (X, Y). The native data are U_h on
    im(P3 ⊕ P5) and K_c = H + c·Abar on the Q64-selected D₀.
- Statement:
  - Theorem 1: G_V + RGW + N_GL ⇔ F = f(spec X⁻¹Y). Adding RGi leaves ratios only.
  - Theorem 2: on the native source, B*K_c⁻¹B = y₃(c)P₃ + y₅(c)P₅ exactly. The intertwiner block is zero.
    ρ(c) = 27(3c+40)(11c+120)/(800(c+12)²), with ρ′ = −27c/(100(c+12)³), so 891/800 < ρ ≤ 9/8 for c ≥ 0.
    ρ(1) = 152091/135200.
  - Archived unselected Kbar, by arithmetic on the cited poles: ρ_arch = 152099/138320.
  - The traced (m₀, m₋₁) do not determine ρ. Per-channel normalisation moves h_eff but not ρ.
  - The previous result's h_eff(c) is reproduced.
- Evidence: `s3.channel_resolved_susceptibility`; executed in the sandbox (45 exact checks, 1.1 s). This includes an
  independent exact 35×35 inversion at c = 0, 1, 3 and 7/2. The local team-CI runner reported pass. Team CI: see the
  commit's run (recorded in the final message).
- Dead ends:
  - None new.
  - The relative P3/P5 normalisation worry is dissolved, not a dead end: pencil eigenvalues are reparametrisation-free.
  - Do not look for a dimensionless invariant in traced data again (C3 stands there).
- Next: the 768-class census of ρ_D(c) (see RESUME HERE).

### 2026-12-04 15:50 UTC — s3 — P3.1 — CLASSIFICATION — the six observables against nine exact axioms; static RG + normalisation + scale invariance ⇒ constant
- Task: P3.1 (RESUME HERE target). Run `observable_map_search.py`, write the six observables as functionals, and
  test each against the axiom list exactly.
  - Reading: each named principle is made an exact condition on rules F on the traced source spectral measure:
    G, RP, CL (extensive and intensive), N, RG covariance and invariance, static Schur/Wilsonian RG, LSZ pole.
  - "Map the whole space" is done over all such rules, not only the six.
- Statement:
  - Axiom table (six rows plus the survivor h_eff = m₀/χ) as in RESULT.md.
  - Among the six: {CLi} → mean; {CLe, RGW} → χ. These are the only minimal single-selections, and they disagree.
  - Over all rules: RGW ⇔ f(m₀, χ); RGW + N ⇔ ĝ(h_eff); RGW + N + RGi ⇒ constant; RGW + P ⇒ constant;
    RGW + CLe + RP ⇔ α·m₀ + β·χ.
  - Archived h_eff = 80916668/4356285.
  - Q82 orbit 1: h_eff(c) = 72(c+12)(3c+40)(11c+120)/(1691c² + 40800c + 244800), strictly increasing in c.
- Evidence: `s3.observable_axiom_classification`; executed in the sandbox (30 exact checks, 3.2 s). The local
  team-CI runner reported pass. Team CI: see the commit's run (recorded in the final message).
- Dead ends:
  - No axiom on the *traced* response gives a dimensionless, normalisation-free, static-RG-invariant observable (C3).
    Do not search the traced universe for one again without a new premise.
  - Pole data are incompatible with static RG (C4).
  - CLi "selecting" the mean is a sample artefact (C6).
- Next: channel-resolved X, Y on the A5 multiplicity space (see RESUME HERE).
