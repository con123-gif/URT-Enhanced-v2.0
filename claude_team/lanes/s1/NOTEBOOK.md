# S1 — P1, the charged map (gates B → C → D)

## RESUME HERE
- Current target: P1.3 on the range-≤1 neutral (1,1) class. For χ = 1 it is the five-coefficient Wilson family
  h(θ; M, κ_s, r_s, κ_t, r_t) with source-dependent coefficients. Impose C11–C13 (pole, residue, normalisation) as
  statements about how the spectrum of h moves with those coefficients. Keep the tied sectors (P, T, ε) as the only
  place where new structure lives at this range.
- Last completed step: P1.2b, in `claude_team/results/2026-12-04_s1_v61_link_dressed_deformations/` (check
  `s1.v61_link_dressed_deformations`, sandbox exit 0, 100 checks, 33 s). Slice translations S₀(e_k) are verified exact
  symmetries outside 𝒢₀; 𝒢₁ = ⟨𝒢₀, S₀⟩. Link-dressed deformations (528 × 32 real dims): under 𝒢₀ every tie gives 10;
  under 𝒢₁ every tie gives 4 (2 spatial + 2 temporal). χ = 1 under 𝒢₁ is exactly span{K_s, W_s, K_t, W_t}, the native
  hop pieces, and this bounds the full 𝒢. Tied rows: det R {γ5γ0, γ5γ0γ_k | iγ5, γ5γ0}; s0 {iγ0, γ0γ_k | i, iγ0};
  ε {γ5, iγ5γ_k | γ5, iγ5γ0}. The T-tie contains the uniform temporal-holonomy direction i(γ0 − 1)s_l.
- Open uncertainty: (a) C3′, the charge unit, is still not fixed. (c) The Q55 eigenvalue-15 A5 type (Hopf route) is
  still uncertified. (d) Is 𝒢₁ all of 𝒢 modulo gauge? Do the P/T rows extend to 𝒢? (e) Hypothesis L and the tie are
  premises; neither is derived. (f) Plaquette-dressed and range-2 classes are not yet classified.
- Pending jobs: none.
- Next: P1.3, R-even part first. Write h(θ; M_eff, κ_s, r_s, κ_t, r_t) at the flat and Q53 non-flat links, and decide
  exactly (flint/arb) on which coefficient region the 4×4 site Schur kernel and the C12 pole persist. This is the
  question MAP_SPEC C11–C13 asks of the (1,1) class.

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
- P1.2b guess, now tested (2026-12-04, P1.2b result): false for 𝒢₀ alone (10 dims; 6 Hamming-class temporal directions), true
  for 𝒢₁ ⊃ 𝒢₀ and hence as an upper bound for the full 𝒢 (χ = 1 = exactly the 4 native hop pieces). So the untied
  (1,1) class at range ≤ 1 only renormalises the archived Wilson coefficients.
- Cheap: T-tie holonomy channel (P1.2b Cor. 3). The uniform temporal link-phase direction lies only in the χ = s0 space.
  Check whether the native source action has a time-reversal tie: does the H64 source invert under t → −t of the
  history clock? If it does, the R-odd source couples to the Polyakov phase e^{6iφ}. That is a neutral but U(1)-holonomy
  channel, and might be the cleanest bridge to the photon projector (gate C).
- For an explorer or the Lead: the P1.2a group 𝒢₀ missed slice translations, so other P1 lanes using 𝒢₀ should re-check
  at link level. Possibly also slice-dependent gauge-like maps; |𝒢| is still unknown.

## Log

### 2026-12-04 11:23 UTC — s1 — P1.2b — CLASSIFICATION — link-dressed v61 deformations: 10 per tie under 𝒢₀, 4 per tie under 𝒢₁; χ = 1 is exactly the native hop structure
- Task: P1.2b from RESUME HERE. All Hermitian operators linear in U_l with constant 4×4 dressing
  (δh = Σ_l e^{iθ_l}γ5Γ_l + h.c., Γ_l ∈ M4(ℂ), 16 896 real dims), twisted-invariant under the lattice symmetries
  (Hypothesis L) for each of the four ties.
- Statement: The slice translations S₀(e_k) (shift only slice t = 0) are exact symmetries of the archived family that
  are not in 𝒢₀; 𝒢₁ = ⟨𝒢₀, S₀⟩. Fixed-space dimension per tie: 10 under 𝒢₀ (2 spatial + 2 per temporal Hamming class),
  4 under 𝒢₁ (2 spatial + 2 temporal, each Γ_l = s_l F(d_l)). The χ = 1 space under 𝒢₁ is exactly
  span{γ_k/2, −1/2 | s_lγ0/16, −s_l/16}, the native kinetic and Wilson pieces, which bounds the full 𝒢. With P1.2a, the
  χ = 1 (1,1) join at range ≤ 1 only shifts the five archived Wilson coefficients. Tied rows are γ5γ0-, iγ0- and
  γ5-type. The T-tie contains the uniform temporal-holonomy direction; no tie contains a uniform spatial vector potential.
- Evidence: check `s1.v61_link_dressed_deformations`. Executed in the sandbox (exit 0, 100 reported checks plus 40 473
  inner assertions, 33 s) and via `team_ci.py run --only` (pass). Independent recount by Frobenius reciprocity
  (stabiliser Burnside average, 28 cases) agrees; 16 basis vectors rebuilt as 192×192 operators, residual 6·10⁻¹⁶.
  Team CI: pending at the time of writing.
- Dead ends: 𝒢₀ alone is not enough at link level (6 spurious temporal directions). Not retried: linear
  A5-equivariant maps (Q53). No shared-Queue item taken.
- Next: P1.3 on the five-coefficient Wilson family (R-even part first).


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
