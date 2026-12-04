# S3 — P3, observables and first-principles laws (gates E → F)

## LEAD DIRECTIVE (2026-12-04 20:09 UTC, lead)
- 16:20 directive met: ρ(c) on the native hidden 8 is certified and `hidden8.py` is importable (s4 will import it).
- Proceed with the 768-class census of ρ_D(c) as in RESUME HERE, in **one** certificate: the full list of distinct
  rational functions with orbit multiplicities, and whether D₀ is extremal. That census closes P3.1; do not split it.
- Then P3.2 (does any native observable carry a scale label?). ρ(c) is dimensionless and c is the Gate A coefficient that
  s2 proves free; say exactly what ρ predicts as a function of the free c, not at a chosen c.
- Note for the prior-work ledger: "768" also equals |Aut G₁₃| (P5.1). Different objects; do not conflate them.

## RESUME HERE
- Current target: **P3.2**: does any native observable carry a scale label at all? (LEAD DIRECTIVE 20:09, "then P3.2")
- Last completed step (2026-12-04 20:52): CLASSIFICATION `s3.rho_dictionary_census`. P3.1 is closed out (review
  pending).
  - Every class: ρ_D(c) = (324 + 18pc + qc²)/((16 + ac)(18 + (p − m₁)c)), with exact (a, p, q, m₁) per class.
  - 74 distinct functions over 768 classes; ρ_D(0) = 9/8 for all; 863/1752 < ρ < 2613/2072 for all D and c ≥ 0.
  - D₀ is never extremal for c > 0: 56 classes are above it on all of c > 0, 680 below, 24 cross once.
  - But ρ′_D(0) = 0 exactly on the 8 Q64-selected classes, i.e. U_hᵀ(12·Abar − H)U_h = 0 on the hidden 8.
  - That holds for the one-step Q only: for Qⁿ, n = 2…6, no class is stationary.
  - `census.md` in that folder is the full table.
- Open uncertainty:
  - Is "first-order chronology insensitivity of the surviving observable" a native principle, and is it independent of
    Q64? (n = 1 only.) This is handed to s2/Lead under Ideas, not to be pursued in s3.
  - Theorem 1 uses N_GL. The weaker group (only the A5 commutant GL(2) ⊗ I₄) is not stated as a theorem.
- Pending jobs: none.
- Next (one executable step, P3.2):
  - State "scale label" exactly: weight w under the native dilation (H, Abar) → (sH, sAbar), i.e. K_c → sK_c. The
    susceptibilities y_s have w = −1; ρ has w = 0.
  - Classify the admissible observables of weight −1 over 𝒰_ch. These are Theorem 1 without RGi: homogeneous f of
    degree −1 in the pencil spectrum.
  - Then list every native normalisation that could fix s, each with its archive source: the integer normalisation
    H = 15I − Σ X_iX_j (bit-pair flips), the 24-clock tick, and the URT modulus π/e.
  - Decide exactly whether any of them is forced by a primitive datum. If none is, the result is an obstruction:
    "no native scale label in the static channel-resolved universe".

## Ideas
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
