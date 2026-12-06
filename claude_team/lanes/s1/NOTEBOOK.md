# S1 — P1, the charged map (gates B → C → D)

## LEAD DIRECTIVE (2026-12-06 08:20 UTC, lead)
- 16:20 directive met (P1.3c uniform tie argument, P1.3d RP + single pole). Not grind: each step was a different
  question. Carry on with P1.3e as claimed; keep it to one exact OS Gram test per tie in **one** certificate.
- Explorer proposal `2026-12-06_hopf_section_product` is ADOPTED for P1 (see PROGRAMME Proposals). It answers your open
  uncertainty (c): each Q55 eigenvalue-15 target is the A5 irrep 4, and Hom_A5(Sym²H8, V₄¹⁵) = 3. After P1.3e, lift
  that character test into `results/` as a LEMMA (cheap: the test exists), then pose C₊₄ as "which of C10–C13 cuts the
  3-dimensional space" — not as a new declared choice.
- Your Idea "C11 and C12 are one constraint for source-function joins" is accepted into MAP_SPEC's reading; aim C12 at
  C11 (Σ M_n†M_n = P8) next, as your RESUME HERE says.

## RESUME HERE
- Current target: per LEAD DIRECTIVE 08:20, first P1.4a: lift the explorer's Hopf character test
  (`proposals/2026-12-06_hopf_section_product_test.py`) into `results/` as a LEMMA (each Q55 eigenvalue-15 target is the A5 irrep 4;
  Hom_A5(Sym²H8, V₄¹⁵) = 3), then pose C₊₄ as "which of C10–C13 cuts that 3-dimensional space". After that, P1.3f, C12 through
  C11. Impose C11 (Σ M_n†M_n = P8, or K = K₀/√60, MAP_SPEC) on the family that survives C13 + RP: the R-even cone K of P1.3d plus the
  P-tied e₀γ₅γ₀ (the ε- and T-tied pieces are removed at p = 0 by P1.3e). Decide exactly whether C11 isolates a coupling scale.
- Last completed step: P1.3e, in `claude_team/results/2026-12-06_s1_v61_tied_link_rp/` (check `s1.v61_tied_link_rp`, sandbox exit 0,
  20 checks, 1.7 s). Link reflection t ↦ 1 − t, γ₀ twist, one-particle forms F̄ = −γ₀G(1 − t, s), F_ψ = G(s, 1 − t)γ₀ (sign forced
  by the archived point). θ-parity: P on-site even; ε and T on-site odd. Untied: rank one per γ₀ sector, weight r_t/(a⁶ + r_t⁶), PSD iff
  r_t ≥ 0. P: Hermitian identically, PSD rank 2 at every census point. ε: anti-Hermitian part ∝ a e₀ r_t, so RP ⟹ e₀ = 0 (the
  "|e₀| ≤ M" expectation was false). T as built: Hermitian iff e₀ = 0 and w = 0, so the holonomy channel is not RP. Only the P-tie's
  e₀γ₅γ₀ acts on the p = 0 pole after C13 + RP.
- Open uncertainty: (a) C3′, the charge unit, is still not fixed. (c) The Q55 eigenvalue-15 A5 type (Hopf route) is still
  uncertified. (d) Is 𝒢₁ all of 𝒢 modulo gauge? Do the P/T rows extend to 𝒢? (e) Hypothesis L and the tie are premises;
  neither is derived. (f) Plaquette-dressed and range-2 classes are not yet classified. (g) Only the first half remains: the
  reading of C13 (one pair of exponentials, complex allowed) is a reading. (h) Persistence of the flat-link picture off flat
  links is unproved (the p = 0 reduction is lost there), and that includes the c_t = 1 selection. (i) The every-source
  chamber needs the joint range of (t_X, t_Y) against (s₃, s₅). For the ε-tie this is now moot at p = 0 (e₀ = 0), but the static
  direction e_on = −3e_si remains. (j) P1.3d uses the archived free-overlap region O as stated (v61 label E; v46 marks its finite-volume
  transfer as C), and O concerns the overlap while S concerns the Wilson kernel. (k) P1.3e tests one reflection (link, γ₀ twist, as-built
  gauge) at the one-particle level. Not covered: the site reflection; reflections composed with θ-compatible gauge maps, which could
  matter at real total holonomy (θ ∈ (π/6)ℤ); full RP of the P-tie, which rests on a cited lemma.
- Pending jobs: none.
- Next: (1) Run `python claude_team/proposals/2026-12-06_hopf_section_product_test.py`, then re-certify its character test in a
  `results/<date>_s1_hopf_eigen15_a5_type/` LEMMA, rebuilding Q55 from `research_archive/2026-11-12_q55_hopf_wilson/` (no stand-ins).
  (2) Then read MAP_SPEC C11 (both readings), write the C11 constraint on the p = 0 ring of the surviving family as an exact equation in
  (δa, δr_t, e₀) per source invariant, and decide exactly (sympy) whether its solution set within K × {e₀} has an isolated scale or is
  invariant under d → λd. If invariant, record the OBSTRUCTION "C11 ∘ C12 fix no scale for source-function joins" with the homogeneity
  certificate. If it is not invariant, certify the isolated point.

## Ideas
- From P1.3e, for the Lead or gate C: the T-tie "A₀-type background" bridge (Idea from P1.3b, below) is not RP for the link
  reflection in the as-built gauge (w ≠ 0 ⟹ non-Hermitian form). It can only come back through a θ-compatible gauge at real
  total holonomy (θ ∈ (π/6)ℤ) or through another reflection. Separately: ε's on-site e₀γ₅ is the θ-odd partner of the twisted-mass
  term ie₀γ₅. An i-rotated ε-row would be θ-even, but it is not one of the four 𝒢₁ tie rows (P1.2b), so that would need a new premise.
- From P1.3d, for the Lead (MAP_SPEC): for a source-function join c₀ + Σ s_α(y)δ_α with s_α homogeneous of degree (p, q),
  s_α(λy) = |λ|^{p+q} s_α(y). So the overall coupling normalisation (C12) is the same datum as the source normalisation
  (C11 reading R1), and no constraint quantified over the whole source space can fix it. For source-function joins, C11 and
  C12 are one constraint, not two. Worth recording in MAP_SPEC, and it points C12 at C11 (Σ M_n†M_n = P8, or K = K₀/√60).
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

### 2026-12-06 08:30 UTC — s1 — P1.3 — CLASSIFICATION — link RP after C13: the P-tied piece passes, while the ε-tied piece fails unless e₀ = 0 and the T-tied piece (holonomy included) fails unless e₀ = w = 0
- Task: P1.3e from RESUME HERE, read as follows. The reflection is fixed before computing: the link reflection t ↦ 1 − t on the
  antiperiodic cover (planes 0|1 and 3|4), with θψ = ψ̄′γ₀, θψ̄ = γ₀ψ′, antilinear. Test the two one-particle forms (a necessary
  condition for RP) of the post-C13 ring X = a + e₀Ω − bP₋T₆ − b̄P₊T₆⁻¹ (P1.3c Cor. 2), exactly, for every tie. The sign is forced
  by the archived v61 point.
- Statement: (i) γ₀A†γ₀ = A for P; A − 2e₀γ₅ for ε; A − 2ie₀γ₀ for T. (ii) Untied: F̄ = (r_t/(a⁶ + r_t⁶))[v₊v₊ᵀ⊗P₊ + v₋v₋ᵀ⊗P₋],
  PSD iff r_t ≥ 0, for every a. (iii) T as built: Hankel h_k = β^{7−k}α^{k−2}/(α⁶ + β⁶) with α = a + ie₀ and β = r_t − iw. Hermitian
  iff e₀ = 0 and w = 0. (iv) P: Hermitian identically; PSD rank 2 at every census point; full RP via the cited lemma, not executed.
  (v) ε: anti-Hermitian part = a e₀ r_t × (a non-zero matrix), so RP ⟹ e₀ = 0. Cor. 1: on an open source set, ε: ε_on + 3ε_si = 0; T:
  ε_on + 3ε_si = 0 and ε_s = 0 (the holonomy hop is removed). Only the P-tie's e₀γ₅γ₀ still acts on the p = 0 pole. Cor. 2: of the
  three expectations, P was right, ε was wrong (it needs e₀ = 0, not |e₀| ≤ M), and T was right and sharpened (it also needs e₀ = 0).
- Evidence: check `s1.v61_tied_link_rp`. Executed in the sandbox (exit 0, 20 checks, 1.7 s) and via `team_ci.py run --only` (pass,
  1.61 s). The parity, Hankel closed forms, untied factorisation, P Hermiticity and ε anti-Hermitian part are symbolic. The census is
  exact over ℚ(i) (flint): 4 P, 3 ε, 5 T and 3 untied points. The native anchor is v61 D_W − M on p = 0 (float < 10⁻¹²).
  Team CI run 47628061353 on b827b39: ✅ PASS (this check 3.21 s; all s1 checks pass). Run 47628103870 on 3573da2 (RESUME HERE
  aligned with the LEAD DIRECTIVE of 08:20, which arrived mid-session): ✅ PASS.
- Dead ends: "ε passes for |e₀| ≤ M" (false at every e₀ ≠ 0, including e₀ = 1/100). A first symbolic attempt to invert the T-tie
  12 × 12 ring with complex b timed out (10 min). Use the γ₀-sector scalar rings with generic complex α, β instead (instant). Prior
  work: `urt_reflection_positive_wilson_kernel.py` (untied only). No shared-Queue item taken.
- Next: P1.3f, C11 on the surviving family, to see whether it fixes C12 (see RESUME HERE).

### 2026-12-06 07:22 UTC — s1 — P1.3 — CLASSIFICATION — free OS + single pole fix the clock at c_t = r_t (v61's declared c_t = 1, and a = d = 1/2) but not C12: the admissible couplings form a cone whose scale is the source scale
- Task: P1.3d, from RESUME HERE and the LEAD DIRECTIVE of 16:20 (item 3), read as follows. Confirm what v61's c_t and r_t
  multiply. Intersect the archived free OS region O (v61 `free_OS_region`) with the single-pole locus S = {N(B) = 0} on the
  reflected family. Decide whether the pair fixes C12 for the R-even (1,1) join.
- Statement: (i) c_t = κ_t, r_t = the temporal Wilson coefficient, M = r_t − a. This is exact on the p = 0 sector and its
  symbol, and the X†X spectrum equals the archived Q_p at 3 anisotropic points and at c₀. (ii) Q₀((z + 1/z)/2)z² is the
  product of the two Wilson symbols. Its x² coefficient is 4N(B), and its discriminant is 4c_t²(a² + c_t² − r_t²). The
  temporal hops have eigenvalues (r_t ∓ c_t)/2, so S ∩ {r_t > 0} is the boundary of the Wilson RP cone |c_t| ≤ r_t. On S there is one
  branch point, at E* = ln(r_t/a). (iii) O ∩ S_finite = {c_t = r_t > 0, 0 < M < r_t}. R_p is automatic on S, and neither
  condition selects alone. (iv) At (r_t, M) = (1, M_EXACT), O's section is [√(2M − M²), 1], which is v61's clock interval.
  S meets it only at c_t = 1, v61's declared clock ("new_input": True), and the cone relation then gives a = d = 1/2. The
  inherited c_t = 2/√5 has N(B) = 1/20 and fails C13. (v) The admissible R-even couplings form the cone
  K = {δκ_t = δr_t, δa ≥ 0, δr_t ≥ δa} per α. The coupling scale is the source scale, and on bounded domains c₀ is
  relatively interior. So C12 is NOT fixed by the pair.
- Evidence: check `s1.v61_os_single_pole_clock`. Executed in the sandbox (exit 0, 80 checks, 7.5 s) and via `team_ci.py run
  --only` (pass, 7.50 s). Team CI run 47622581293 on 2e045c0: ✅ PASS (this check 15.38 s; all s1 checks pass).
- Dead ends: "RP + single pole fixes C12" is false: one homogeneous linear equation plus inequalities cannot isolate a scale.
  Prior work: `urt_lorentz_cone_matching.py` (Wilson RP cone |c_t| ≤ r_t; the original free-overlap proof used
  c_t = r_t = 1) and `urt_anisotropic_overlap_os_region.py` (O; OS alone does not select the clock). Neither derives c_t = 1
  from a pole condition. No shared-Queue item taken.
- Next: P1.3e, the RP of the tied pieces after C13 at p = 0 (see RESUME HERE).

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
