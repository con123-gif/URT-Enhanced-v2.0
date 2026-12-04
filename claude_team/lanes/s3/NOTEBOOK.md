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
- Current target: P3.1 continued: escape the C3 obstruction by channel resolution (A5-reduced static susceptibility of the native P3/P5 hidden source).
  Channel resolution is the one premise `2026-12-04_s3_observable_axiom_classification` names as breaking its hypotheses.
- Last completed step (2026-12-04 15:50): CLASSIFICATION `s3.observable_axiom_classification`.
  - The six archived observables are written as functionals of the traced source spectral measure μ. All 6 × 9 axiom
    cells are executed exactly.
  - Over the whole traced universe, static Schur (Wilsonian) RG invariance ⇔ F = f(m₀, χ).
  - Adding N gives F = ĝ(h_eff), with h_eff = m₀/χ.
  - Adding N and RGi gives F constant. RGW and P together also give F constant.
  - RGW + CLe + RP + RGc select β·χ.
  - Among the six, {CLi} selects the mean and {CLe, RGW} selects χ: two different selections.
- Open uncertainty:
  - Is the archive's "Schur relaxation" (the Ward-order checklist in RESEARCH_STATE §5) static or
    frequency-dependent? Under frequency-dependent reduction, RGW selects nothing.
  - Does the native hidden embedding fix the *relative* normalisation of the P3 and P5 source channels? If it does
    not, the channel ratio dies under per-channel N.
- Pending jobs: none.
- Next (one executable step):
  1. Rebuild U_h, P3, P5 and Kbar with `cathedral_engine`; see `docs/CATHEDRAL_ENGINE.md` and the reproduction
     algorithm in `research_archive/2026-11-10_urt_arf_forward/new_gate/URT_NATIVE_QUARTET_SOURCE_WEIGHTS_2026_11_10.md`.
  2. Form the 8×8 matrices X = B*B and Y = B*Kbar⁻¹B for B = U_h restricted to im(P3 ⊕ P5).
  3. Reduce X and Y to the 2-dim A5 multiplicity space of the 4 in 4₃ ⊕ 4₅, and certify the generalised eigenvalues
     exactly.
  4. Test their dimensionless invariant against RGW, N and RGi. Then repeat on the K_c family (Q82 orbit 1) as a
     function of c.

## Ideas
- **Channel-resolved static susceptibility.** The matrices X and Y are RGW-invariant as matrices. With A5 acting on
  the source index, Schur's lemma reduces them to the multiplicity space. On the archived Kbar weights, *if* the P5
  source lies in the 266/15 eigenspace and the P3 source splits equally, then the ratio is
  y₅/y₃ = (15/266)/(10/389 + 10/391). This is a dimensionless number that survives N and RGi under a common source
  normalisation. It is unverified: certify it from the operator, not from the trace table.
- **On-shell vs static scheme.** The quartet G has no pole at z = 0, so a massless-pole (photon-like) residue cannot
  be read from it. Any "charge" built from this response is a static-scheme quantity. A geometric α needs either a
  massless pole from the charged map (gates B–C) or an explicit scheme label (RESEARCH_STATE §6 precision note).
- **Frequency-dependent reduction S(z).** Classify observables that are invariant under truncating S(z) at a fixed
  order of the derivative expansion. Order 0 is the static RGW of this session. Order 1 probably admits m₋₂-type data.
  This would be a graded family of RG axioms.

## Log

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
