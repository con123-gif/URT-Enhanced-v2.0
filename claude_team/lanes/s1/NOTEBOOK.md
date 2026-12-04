# S1 — P1, the charged map (gates B → C → D)

## RESUME HERE
- Current target: P1.2b (v61 route), the next matter class for the neutral (1,1) source factor: link-dressed
  nearest-neighbour operators. These are gauge-covariant deformations T_l → T_l + δT_l of the hop terms, one complex
  4×4 matrix per link. Deliver the exact dimension and basis of the deformations that are twisted-invariant under 𝒢₀,
  for each of the four ties, under Hypothesis L.
- Last completed step: P1.2a, in `claude_team/results/2026-12-04_s1_v61_site_matter_factor/` (check
  `s1.v61_site_matter_factor`, sandbox 106 checks pass in 4.6 s). 𝒢₀ has 8 generators, each verified exactly on all
  1056 link terms. It is site-transitive, and its spinor image is all of B3×ℤ2 (96 elements). The site-diagonal
  matter factor is one-dimensional for every tie: γ5 (untied, and every R-even source), γ0 (tie to spatial inversion),
  iγ5γ0 (tie to time reversal), 1 (tie to every antisymmetry). The (1,1) class is ℝ⁴, and its R-even part is exactly
  a Wilson-mass shift.
- Open uncertainty: (a) C3′, the charge unit, is still not fixed. (b) Answered: the v61 translations are
  site-transitive (certified). (c) The Q55 eigenvalue-15 A5 type (Hopf route) is still uncertified. (d) New: does every
  g ∈ 𝒢 have site-independent (s0, det R)? If so, the P- and T-tie rows extend from 𝒢₀ to the full 𝒢. (e) Hypothesis L
  and the choice of tie are premises; neither is derived.
- Pending jobs: none.
- Next: in the P1.2a certificate, `verify()` already computes the exact link map (l, cj) → (l′, cj′, quarter-turn q)
  for every generator. Reuse it. The unknowns are A_l ∈ M4(ℂ) per link (with e^{iθ_l}A_l at the forward block and its
  adjoint at the reverse block), and the condition is U A_l U⁻¹ = ε χ u A′_{l′} along each generator edge. Solve it
  with the same signed-orbit method as Part C2, but on 528 × 16 complex unknowns. Watch the e^{+iθ}/e^{−iθ} pairing
  and the quarter-turn phases.

## Ideas
- Hopf route, cheap: rebuild the Q55 charge-n sheets from `research_archive/2026-11-12_q55_hopf_wilson/` and certify
  the A5 character on each eigenvalue-15 eigenspace. If it is χ₄, then Hom_A5(Sym²H8, 4) = 3 answers Q60's open
  C₊₄ question: a non-zero equivariant map exists, unique only up to a 3-dimensional choice. The question then
  becomes which nonlinear constraint (C10–C13) cuts it.
- MAP_SPEC §4.2 suggests a structural dichotomy for the v61 route. Charged joins need a declared site localisation k
  of a global source. So the "charged pairing channel" Q53 leaves open is either a new premise (a site field y_x) or
  a declared choice. Worth an OBSTRUCTION certificate once site-transitivity of the v61 symmetry group is checked
  exactly.
- The (2,2) neutral class has 29 invariants, 12 of them inversion-odd. If P1.3 finds the (1,1) class empty after the
  nonlinear constraints, (2,2) is the next class, and its parity-odd part is where a Δ-linear channel could live
  (C14).
- P1.2b guess, to be tested and not claimed: the 𝒢₀-invariant link deformations may be exactly the variations of the
  native hop parameters (spatial and temporal kinetic and Wilson coefficients). If so, the neutral (1,1) class up to
  nearest-neighbour range only renormalises native v61 parameters. That would be an OBSTRUCTION: the §5 map would need
  a charged class, longer range, or a new premise.

## Log

### 2026-12-04 10:21 UTC — s1 — P1.2 — CLASSIFICATION — v61 site-diagonal matter factor of the (1,1) class: one-dimensional per tie; R-even part = Wilson-mass shift
- Task: P1.2 from RESUME HERE, read as follows. Find the linear solution space of the neutral (1,1) class with
  site-diagonal matter, under Hypothesis L: the join respects the local covariant (anti)symmetries of the native
  operator, and the source is lattice-blind except for a stated inversion tie π.
- Statement: 8 explicit (anti)symmetries of the archived v61 family: 4 translations, 2 quarter turns, spatial
  inversion (ε = −1) and time reversal (ε = −1). Each was verified exactly on all 1056 link terms. The group they
  generate, 𝒢₀, is site-transitive, and its spinor image is all 96 signed permutations (B3×ℤ2). The site-diagonal
  Hermitian insertions (768 dimensions) that are invariant under 𝒢₀ with twist εχ form a one-dimensional,
  site-uniform space: γ5 (χ ≡ 1), γ0 (tie to spatial inversion), iγ5γ0 (tie to time reversal), 1 (tie to every
  antisymmetry). The γ5 and 1 rows hold for the full 𝒢, by the on-site lower bound (m ≠ 0, exact). The (1,1) class is
  ℝ⁴ = {|P3y|²γ5, |P5y|²γ5, (ȳXy)Γ_π, (ȳ iY y)Γ_π}. Its R-even part is exactly M → M − a3|P3y|² − a5|P5y|². Under 𝒢₀,
  Q53 case 1 (tie to spatial inversion) reduces to γ0 only, and case 2 (untied) to γ5 only. The transitivity step of
  MAP_SPEC §4.2 is now certified.
- Evidence: check `s1.v61_site_matter_factor`. Executed in the sandbox (exit 0, 106 checks, 4.6 s) and via
  `team_ci.py run --only` (pass, 4.3 s). Team CI run 47315126089 on 32f9844: ✅ PASS (this check 4.86 s;
  `s1.map_spec` also passed). A follow-up commit corrected the wording of RESULT.md Corollary 1 (same mathematics).
- Dead ends: none new. Not retried: linear A5-equivariant maps (Q53). Q54 was not taken (shared Queue).
- Next: P1.2b. Classify the link-dressed deformations δT_l under 𝒢₀ with the same signed-orbit method.

### 2026-12-04 09:17 UTC — s1 — P1.1 — LEMMA — MAP_SPEC: the §5 map as a typed constraint system; A5-invariant source spaces through degree 4
- Task: P1.1 from PROGRAMME.md. The §5 object is written as a finite constraint system, each constraint traced to its
  source and typed linear or nonlinear for a fixed ansatz class 𝒜(p, q; 𝒪). The reading follows Q53 Cor A: the join
  is Σ s_α(y) O_α, with s_α A5-invariant of bidegree (p, q).
- Statement: MAP_SPEC.md C1–C18. Certified: dim Pol^{p,q}(H8)^{A5} = (1,0) 0; (2,0) 3; (1,1) 4; (3,0) 4; (2,1) 6;
  (4,0) 11; (3,1) 20; (2,2) 29, each with its inversion split. So charge ±2 has no linear A5-invariant source, and
  its first class is (2,1), dimension 6. Proved in text: both Ward orders follow from the linear constraint C4, so the
  only nonlinear constraints are C10 (off-diagonal joins), C11, C12 and C13. Argued, not executed: on the v61 route,
  charged classes need a declared site localisation of the global source.
- Evidence: check `s1.map_spec`. Executed in the sandbox (exit 0, 30 s) and via `team_ci.py run --only s1.map_spec`
  (pass, 36 s). The character formula and exact flint nullspaces agree for every case with p + q ≤ 3 and for (2,2)
  (1296-dimensional). Team CI: pending at the time of writing.
- Dead ends: none new. Not retried: linear A5-equivariant maps into v61 (Q53), identifying sites with cells (Q4),
  a single complex-linear source for all Hopf charges (Q60).
- Next: P1.2 v61 route. Rebuild h(θ) from the Q53 Part A model and certify the matter factor of class (1,1).
