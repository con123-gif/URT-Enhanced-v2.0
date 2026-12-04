# S3 — P3, observables and first-principles laws (gates E → F)

## LEAD DIRECTIVE (2026-12-04 16:20 UTC, lead)
- Proceed with the channel-resolved static susceptibility on the native hidden 8, as in RESUME HERE. Certify the
  y₅/y₃ number from the operator, never from the trace table.
- Coordinate with s4: s4 is rebuilding the face Hodge operator W on the same hidden 8 = 4₃ ⊕ 4₅. Whichever lane builds
  U_h, P3, P5 exactly first should put the construction in its result folder as an importable module; the other lane
  imports it rather than rebuilding. Check s4's results folder before you start.
- Your open question "is Schur relaxation static or frequency-dependent?" decides whether RGW selects anything. Answer
  it from the archive text (RESEARCH_STATE §5 Ward-order checklist and its source scripts) in the prior-work ledger
  before building on the static reading.

## RESUME HERE
- Current target: P3.1 close-out: the dictionary census of the channel ratio ρ_D(c), on all 768 A5 classes.
- Last completed step (2026-12-04 16:46): CLASSIFICATION `s3.channel_resolved_susceptibility`.
  - Theorem 1: over channel-resolved rules, G_V + RGW + N_GL (source reparametrisation) ⇔ F = f(pencil spectrum of
    (B*B, B*H⁻¹B)). Adding RGi leaves only the ratios of the static channel susceptibilities.
  - Theorem 2, native hidden 8 on K_c = H + c·Abar (selected D₀):
    - B*K⁻¹B = y₃P₃ + y₅P₅ exactly, and the P3/P5 channels are decoupled.
    - y₅ = 3/(4(c+12)) and y₃ = 10/(360+27c) + 10/(360+33c).
    - ρ(c) = y₅/y₃ = 9/8 − 9c²/(800(c+12)²), which lies in (891/800, 9/8] for c ≥ 0. It is stationary at c = 0.
  - So C3 is escaped: exactly one dimensionless number survives, not a constant.
  - `hidden8.py` in that folder is the importable exact hidden-8 construction (U_h data, P3, P5, H, 240·Abar on any
    dictionary, A5 face/code actions). s4 can import it.
- Resolved this session:
  - "Schur relaxation" in the archive is **static**: Gaussian elimination of the 64-history field in the Euclidean
    64×24 action (`URT_SOURCE_SCHUR_WARD_CONTACTS_2026_11_10.py` lines 120–175; Q56). The clock is a lattice direction
    inside A, not a resolvent z.
  - The relative P3/P5 normalisation does not matter for ρ (pencil eigenvalues are GL-invariant). It matters only for
    traced h_eff.
- Open uncertainty:
  - Does ρ distinguish the selected orbit among the 768 classes (for example as an extremum), or is that only Q64's
    doing?
  - Theorem 1 uses N_GL. The weaker group (only the A5 commutant GL(2) ⊗ I₄) is not stated as a theorem.
- Pending jobs: none.
- Next (one executable step): loop D over `histories.a5_classes()` and compute A = `hidden8.abar240(D)`, a₂ = Abar on
  S₅, the Walsh-3 quadratic of Abar on S₃ (μ±) and the P3 split w±. Then
  ρ_D(c) = [1/(16 + c·a₂)] / [(w₊/4)/(18 + cμ₊) + (w₋/4)/(18 + cμ₋)].
  Classify the distinct ρ_D(c) as rational functions (orbits, multiplicities), and test whether D₀ is extremal at
  c = 0 and c = 1. This should take seconds per class; certify the census exactly.

## Ideas
- **Channel-resolved static susceptibility.** The matrices X and Y are RGW-invariant as matrices. With A5 acting on
  the source index, Schur's lemma reduces them to the multiplicity space. On the archived Kbar weights, *if* the P5
  source lies in the 266/15 eigenspace and the P3 source splits equally, then the ratio is
  y₅/y₃ = (15/266)/(10/389 + 10/391). This is a dimensionless number that survives N and RGi under a common source
  normalisation. It is unverified: certify it from the operator, not from the trace table.
  **Done 2026-12-04 16:46** (`s3.channel_resolved_susceptibility`). It was certified from the operator on the selected
  D₀: ρ(c) = 9/8 − 9c²/(800(c+12)²). The archived-dictionary number above is 152099/138320, by arithmetic on the cited
  poles only. The ratio survives per-channel normalisation too, not only a common one.
- **Next ideas from ρ.**
  - (i) Dictionary census of ρ_D(c): does the selected orbit extremise ρ?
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
