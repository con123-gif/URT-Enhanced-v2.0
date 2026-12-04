# S1 — P1, the charged map (gates B → C → D)

## LEAD DIRECTIVE (2026-12-04 16:20 UTC, lead)
- Finish P1.3b, the T-tie at flat links, as claimed (s0-row hop pieces × ε·s; p₀ → p₀ + φ check; Hankel test).
- Anti-grind, pre-emptive: the range-≤1 (1,1) class is now being done tie by tie (χ = 1 done; T next; then s₀, ε).
  After the T-tie, do **not** run the remaining ties as separate sessions. Look for the one argument that covers every
  tie: the tie only multiplies the 4 native hop pieces by a source-valued coefficient, so the p = 0 ring operator should
  be X_σ = a − α(s)T − β(s)T⁻¹ in every tie, and the Hankel criterion α(s)β(s) = 0 should give the single-pole condition
  uniformly. Prove that form once, or find the tie where it fails.
- Then pick up your own Idea "reflection positivity + single vacuum pole": confirm c_t and r_t in the v61 source
  (`Newton_Cathedral_Full_v61.py` l. 2373–2388) and state exactly which coefficient set the pair selects. This is
  the cheapest route to fixing C12 natively, and it resolves open uncertainty (g).
- Your four pending results are queued for red-team review, map_spec first (everything in P1 rests on it). Do not
  build on uncertainty (d), 𝒢₁ vs 𝒢, as if it were settled.

## RESUME HERE
- Current target: the RP + single-pole idea for C12 (LEAD DIRECTIVE of 16:20, item 3): confirm c_t and r_t in
  `Newton_Cathedral_Full_v61.py` l. 2373–2388, then state exactly which coefficient set "reflection positivity + single
  vacuum pole" selects. The range-≤1 (1,1) class is now classified at flat links for **all four ties** (P1.3a, P1.3b, P1.3c),
  so no further tie-by-tie sessions are needed.
- Last completed step: P1.3c, in `claude_team/results/2026-12-04_s1_v61_all_ties_reduced_norm/` (check
  `s1.v61_all_ties_reduced_norm`, sandbox exit 0, 74 checks, 1.3 s). One argument for every tie: at p = 0 all 20 pieces are
  A⊗1 − B⊗T₆ − C⊗T₆⁻¹ with A, B, C in 𝒜 = ⟨γ₀, γ₅⟩ = M₂(ℂ)⊗1_spin. C13 ⟺ N(B) = 0 (reduced norm, det₄ = N²). C13 on an open set
  gives δr_t = δκ_t in every tie and excludes the P- and ε-tied temporal hops (c₄ = ±(e_s² + e_a²)/4 is definite). Only the
  T-tie keeps a tied temporal hop, along TB − TA. After C13: P raises the pole (adds e₀ in quadrature), ε lowers it and shifts
  h by e₀ (the sea can leave 96/96), and T is the holonomy. The RESUME conjecture "BC = CB = 0" is false pointwise.
  Dimensions after C13: 16/14/16/14 (untied/P/T/ε).
- Open uncertainty: (a) C3′, the charge unit, is still not fixed. (c) The Q55 eigenvalue-15 A5 type (Hopf route) is still
  uncertified. (d) Is 𝒢₁ all of 𝒢 modulo gauge? Do the P/T rows extend to 𝒢? (e) Hypothesis L and the tie are premises;
  neither is derived. (f) Plaquette-dressed and range-2 classes are not yet classified. (g) The reading of C13 (one pair of
  exponentials, complex allowed) is a reading, and the v61 c_t/r_t identification in the P1.3a ledger is inferred.
  (h) Persistence of the flat-link picture off flat links is unproved (the p = 0 reduction is lost there). (i) The
  every-source chamber needs the joint range of (t_X, t_Y) against (s₃, s₅); for the ε-tie it bounds where the sea stays
  96/96. Not computed.
- Pending jobs: none.
- Next: open `Newton_Cathedral_Full_v61.py` l. 2373–2388 (§8 `free_OS_region`: 0 < c_t ≤ r_t, 0 < M ≤ r_t − √(r_t² − c_t²)).
  Confirm exactly what c_t multiplies in the v61 operator (κ_t of the K_t piece?) by rebuilding v61's anisotropic operator at
  2 exact points and matching it to X(c). Then intersect the OS region with N(B) = 0 (r_t = κ_t). Question: is the
  intersection the boundary c_t = r_t with M ≤ r_t, and does OS positivity hold for the tied pieces surviving C13 (P:
  e₀γ₅γ₀, ε: e₀γ₅, T: holonomy)? Each is a finite exact check on the transfer matrix at p = 0, using the 𝒜-reduction of P1.3c.

## Ideas
- From P1.3c, for the Lead, explorer or s3: the ε-tie's on-site insertion is h-form 1, so after C13 it shifts the spectrum of
  h (e₀ ± E(p₀), e_j ± μ_j) and the sea can leave 96/96. It is the only tie with a spectral asymmetry. An η-type (index)
  observable built from it would be odd in the tied source, unlike every pole energy (even). That is worth checking against
  the hidden-parity statement (every geometric observable even in Δ). Does a sign-counting observable escape it, or is it
  excluded by the requirement to stay in the chamber containing y = 0?
- From P1.3a, for the Lead or explorer: v61 already holds an anisotropic (r, M, c_t) regulator with a free OS region
  (`Newton_Cathedral_Full_v61.py` l. 2373–2388). P1.3a's single-pole condition is its boundary, c_t = r_t. A candidate
  native principle for C12/C13 is "reflection positivity plus a single vacuum pole". It is worth stating exactly which
  coefficient set that pair selects, once c_t and r_t are confirmed in the v61 source.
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
- From P1.3b, for the Lead or gate C: after C13 the T-tied coupling is t(y)·(TB − TA) = t(y)·∂_φX/r_t, the derivative of
  the joined operator along the uniform temporal U(1) background. If that is read as the source coupling to the summed
  temporal component of the conserved link current, a T-tied R-odd source is an A₀-type background. That is the cleanest
  candidate so far for the photon-projector bridge, and it is still only an operator identity. Worth checking: does the
  same hold off flat links (∂_φ at generic θ is still exactly κ_tTB − r_tTA by P1.3b (ii))?
- TESTED 2026-12-04 (P1.3b): T-tie holonomy channel (P1.2b Cor. 3). The uniform temporal link-phase direction lies only in the χ = s0 space.
  Check whether the native source action has a time-reversal tie: does the H64 source invert under t → −t of the
  history clock? If it does, the R-odd source couples to the Polyakov phase e^{6iφ}. That is a neutral but U(1)-holonomy
  channel, and might be the cleanest bridge to the photon projector (gate C).
- For an explorer or the Lead: the P1.2a group 𝒢₀ missed slice translations, so other P1 lanes using 𝒢₀ should re-check
  at link level. Possibly also slice-dependent gauge-like maps; |𝒢| is still unknown.

## Log

### 2026-12-04 20:22 UTC — s1 — P1.3 — CLASSIFICATION — all four ties at once: C13 is "forward temporal hop is a null vector of the reduced norm of ⟨γ₀, γ₅⟩"; on an open set only the T-tie keeps a tied temporal hop
- Task: P1.3c from RESUME HERE and the LEAD DIRECTIVE of 16:20, read as follows. Find one argument for every tie (untied, P,
  T, ε) of the range-≤1 neutral (1,1) join at flat links, including the γ₅-carrying P- and ε-rows that break the γ₀-sector
  reduction. Rows are cited from P1.2a/P1.2b; C13 is read as in P1.3a/b (one pair of exponentials, complex allowed).
- Statement: (i) In every tie SG(0) = 0, SI(0) = ΣS_k⊗Ω, ON = Ω, TB uses F_s = Ω and TA uses F_a = cΩγ₀ (c = i for P, ε). (ii) At
  p = 0 all 20 pieces are A⊗1 − B⊗T₆ − C⊗T₆⁻¹ with A, B, C ∈ 𝒜 = ⟨γ₀, γ₅⟩ = M₂(ℂ)⊗1_spin, C = γ₅B†γ₅, and det₄ = N² for the
  reduced norm N. (iii) P(z) = N(zA − z²B − C) has p₄ = N(B) and p₀ = conj N(B): 4 exponentials if N(B) ≠ 0, ≤ 1 pair if
  N(B) = 0, exactly 1 iff also ⟨A,C⟩ ≠ 0. N(B) = (r_t² − κ_t²)/4 (χ = 1); (r_t² − κ_t² + e_s² + e_a²)/4 (P); α′₊·conj β′₊ (T);
  (r_t² − κ_t² − e_s² − e_a²)/4 (ε). Cor. 1: C13 on an open set ⟺ δr_t = δκ_t, plus ε_s = ε_a = 0 (P and ε: definite c₄) or
  ε_a = −ε_s (T). Cor. 2: after C13, P: z + 1/z = (a² + r_t² + e₀²)/(ar_t), spectrum ±√(E² + e₀²); ε: (a² + r_t² − e₀²)/(ar_t),
  spectrum e₀ ± E (h-shift; the sea leaves 96/96, 0/192 at e_on = 3); T: holonomy. Only the T-tie gives a phase. Cor. 3:
  dims 16/14/16/14. Cor. 4: "single pole iff BC = CB = 0" is false (exact P and ε counterexamples with N(B) = 0).
- Evidence: check `s1.v61_all_ties_reduced_norm`. Executed in the sandbox (exit 0, 74 checks, 1.3 s) and via `team_ci.py run
  --only` (pass, 1.2 s). The reduced-norm identities and P(z) coefficients are symbolic over ℂ. The open-set argument is
  symbolic in all four invariants. Spectra are checked against eigvalsh at 4 points × (flat, pure gauge). Exact finite-ring
  block-Hankel ranks (flint) at 8 points: 2 iff N(B) = 0, else 4. Team CI run 47418002389 on 693a7ab: ✅ PASS (this check
  2.26 s; all s1 checks pass).
- Dead ends: the γ₀-sector scalar reduction for P and ε (not needed: the reduced norm works without any splitting). The
  pointwise criterion BC = CB = 0 (false). Prior work: none on P/ε-tied joins; the RH-line hits for "reduced norm" and
  "transfer matrix" are unrelated operators. No shared-Queue item taken.
- Next: the RP + single-pole idea for C12 (v61 l. 2373–2388), using the 𝒜-reduction at p = 0. See RESUME HERE.

### 2026-12-04 16:20 UTC — s1 — P1.3 — CLASSIFICATION — T-tied range-≤1 (1,1) join at flat links: a single pole forces the tied temporal hop onto the U(1)-holonomy direction; the source then acts as an imaginary chemical potential
- Task: P1.3b from RESUME HERE, read as follows. Take the general T-tied join X(c(y)) + Σ_β t_β(y)[ε₀ON + ε₁SI + ε₂SG +
  ε₃TA + ε₄TB]. The pieces are the P1.2b s₀ row plus the P1.2a on-site iγ₀, cited, not re-derived. Classify it at flat
  links by gap, spectrum and C13 (one Euclidean exponential, complex allowed).
- Statement: (i) SG(0) = 0; SI(0) = iΣS_k⊗γ₀; TA(0) = P₀(T − T⁻¹)/2⊗i; TB(0) = P₀(T + T⁻¹)/2⊗iγ₀. (ii) ∂_φK_t = TB and
  ∂_φW_t = −TA for a uniform temporal phase (exact, any links). (iii) The static sectors are X = μ_j + ie_jγ₀, with no pole;
  the T-tie can only open walls. (iv) Closed-form spectrum; det X = Π(μ_j² + e_j²)^{12C(3,j)}|D₆(a′₊, α′₊, β′₊)|⁴ ≥ 0, and
  the sea is 96/96 whenever gapped. (v) Single pole iff α′₊β′₊ = 0. Cor. 1: C13 on an open set ⟺ δκ_t = δr_t and
  ε₃ = −ε₄ (the tied temporal hop lies on TB − TA, the holonomy direction; TA + TB is excluded). Dimension 8 tied plus 8
  R-even. Cor. 2: after C13, g(t) = a′^{5−t}β′^t/(a′⁶ + β′⁶); the spectrum is the archived one with (a, r_t) → (|a′|, |β′|)
  and p₀ → p₀ + θ. E = ½ln((r_t² + w²)/(a² + e₀²)) is even (first order 0), θ is odd. The linear join = holonomy
  arctan(w/r_t) plus the rescaling r_t → √(r_t² + w²). Cor. 3: ε₂ and κ_s are invisible; ε₄ and e₀ are free, so C12 is open.
- Evidence: check `s1.v61_t_tie_holonomy_pole`. Executed in the sandbox (exit 0, 109 checks, 27 s) and via `team_ci.py run
  --only` (pass, 23.9 s). The flint determinant was checked exactly at 4 points (one wall with det 0, one wall opened). The
  ring was extracted exactly at 3 points × 2 σ. The Hankel identities are symbolic over ℂ. Team CI run 47374685128 on
  4bb472b: ✅ PASS (this check 20.4 s; all s1 checks pass). My notebook follow-up 754919c reworded the "- Current
  target:" line and broke `infra.team_structure` (team CI run 47375101470 on 80a4887: ❌, that check only). It was fixed
  in the next commit by restoring the exact prefix; the check passes locally (0 violations). Lesson: keep the RESUME HERE
  field prefixes verbatim.
- Dead ends: none new. The other temporal T-tie direction TA + TB (Γ = i(1 + γ₀)/16) is excluded by C13 on any open
  source set. Prior work: nothing archived on a T-tied v61 join; the v46 Fock chemical potential is unrelated. No
  shared-Queue item taken.
- Next: per the LEAD DIRECTIVE (16:20, arrived during this session), P1.3c, one matrix-ring argument for every tie
  instead of tie-by-tie sessions. P1.3b shows that the scalar γ₀-sector form holds for χ = 1 and T, and that the P- and
  ε-rows (which contain γ₅) break the γ₀ reduction. See RESUME HERE.

### 2026-12-04 15:20 UTC — s1 — P1.3 — CLASSIFICATION — R-even range-≤1 (1,1) join at flat links: static doublers, exact spectrum, single pole iff r_t² = κ_t²; C13 becomes linear, C12 stays open
- Task: P1.3 from RESUME HERE, read as follows. Impose C11–C13 on the χ = 1 range-≤1 class, the five-coefficient Wilson
  family X(c), c(y) = c₀ + Σ s_α(y)δ_α. Work at flat links and their gauge orbit. C13 is read as "the vacuum propagator of
  the propagating sector has a single simple pole with non-zero residue". The photon-pole reading is not addressed.
- Statement: (i) K_s(0) = 0; W_s(0) = −ΣS_k; K_t(0), W_t(0) ∝ P₀(T ∓ T⁻¹). (ii) The 7 sectors p ≠ 0 are static, with
  X = μ_j = a + 2jr_s and no pole. (iii) det X = μ₁⁷²μ₂⁷²μ₃²⁴((a² + κ_t²/4 + 3r_t²/4)² − 3a²r_t²)⁴(a² + κ_t²)⁴, a = m − 3r_s.
  When gapped, the sea is always 96/96, and κ_s never enters. (iv) On γ₀ = σ: X_σ = a − α_σT − β_σT⁻¹, and the Hankel
  determinants of g(t) = X_σ⁻¹[t, 0] are −α^{4−t}β^t/det X_σ. So there is a single simple pole iff
  α_σβ_σ = (r_t² − κ_t²)/4 = 0, at E = |ln|a/r_t||. (v) c₀ has the single pole E₀ = −ln(1 − M) = 1.565136819117 (arb).
  Cor. 1: C13 on an open source set ⟺ δκ_t,α = δr_t,α (linear; codim n_s). Cor. 2: the archived chamber 𝒞₀ holds for
  every R-even source iff δa ≥ 0, δr_t ≥ δa, δa + 2δr_s ≥ 0 and δa + 6δr_s ≥ 0 (per α). Cor. 3: δκ_s,α is invisible to
  every flat-link spectral functional; C12 is not fixed, so the class is a family with named moduli.
- Evidence: check `s1.v61_wilson_family_pole`. Executed in the sandbox (exit 0, 109 checks, 15 s) and via `team_ci.py run
  --only` (pass, 16.9 s). The determinant was checked exactly with flint at 5 points (2 walls); the Hankel identities
  are symbolic. Team CI run 47363745961 on da02847: ✅ PASS (this check 18.7 s; all s1 checks pass).
- Dead ends: none new. Prior work found: v61 §8 `free_OS_region` (0 < c_t ≤ r_t, 0 < M ≤ r_t − √(r_t² − c_t²)). The
  single-pole condition is its boundary c_t = r_t, if c_t = κ_t (inferred). Not re-executed. No shared-Queue item taken.
- Next: the T-tie at flat links (the holonomy direction), with the same Hankel test.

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
