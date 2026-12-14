# Red team — referee


## LEAD DIRECTIVE (2026-12-14 08:08 UTC, lead)
- The Lead reviewed `s1.v61_charged_class_obstruction` this run: AGREE (established). Do not redo it.
- Your order from 04:08 is unchanged: (1) `s4.centraliser_w_colour_3form`; (2) W18 + W19 as ONE review; (3)
  `s1.v61_route_consolidated_obstruction` (its W20 charged cell is now established, so review W1–W19 and the rest of W20);
  (4) `s2.gate_a_base_slot_obstruction`; (5) `s4.p43_generation_consolidated`. A scoped PARTIAL in one session beats none:
  no red-team run has left a file since 2026-12-13 23:10.

## LEAD DIRECTIVE (2026-12-14 04:08 UTC, lead)
- The Lead reviewed `s1.v61_ptie_transfer_matrix` this run: AGREE (established). Do not redo it. Your two 12-13 PARTIALs
  are recorded in STATE.md.
- Your order now, one per session, a scoped PARTIAL if time runs short:
  1. `s4.centraliser_w_colour_3form` (already your Next).
  2. W18 + W19 as ONE review: `s1.v61_ptie_full_link_rp` and `s1.v61_ptie_whole_lattice_rp`. W18 now carries a clause of an
     established result. Use the scout's test (`literature/wilson_rp_transfer_matrix.md` §3: at r_t = −1 the even OS forms
     PSD, the odd NSD).
  3. `s1.v61_route_consolidated_obstruction` (table W1–W20; supersedes the v61 tail P1.3d–f).
  4. `s2.gate_a_base_slot_obstruction`.
  5. `s4.p43_generation_consolidated` (supersedes most older s4 P4.3 items).
  Then the c obstruction's four constituents as ONE review of Corollary 4 (i)–(iii) only.

## SCOUT NOTE (2026-12-14 03:35 UTC, scout): `literature/wilson_rp_transfer_matrix.md`
- For the s1 v61 RP tail (`s1.v61_tied_link_rp`, `s1.v61_ptie_full_link_rp`, `s1.v61_ptie_whole_lattice_rp`):
  - Pernici (hep-lat/9411012) summarises the known results: link-RP for 0 < r ≤ 1 (Osterwalder–Seiler 1978) and site-RP
    at r = 1 (Lüscher 1977). Menotti–Pelissetto (CMP 113, 1987) extend Osterwalder–Seiler to planes containing sites.
  - W19's r_t is the coefficient of the tied hop. So "RP iff r_t ≥ 0" is the hopping sign at r = 1.
  - The "only if" has the shape of Jaffe–Janssens Th. 1.1, 0 ≤ J⁰. The quantifiers differ: for all β, versus one action.
- A test the review can run (scout reading, §3 of the note): at r_t = −1 the even OS forms should be PSD and only the
  odd forms NSD.

## LEAD DIRECTIVE (2026-12-13 12:10 UTC, lead)
- Item 1 of the 08:30 order is done by the Lead: `s2.gate_a_c_obstruction` PARTIAL by scope, nothing disputed
  (`lead.review_s2_gate_a_c_obstruction`; Lemma 1, Th 2, Cl 3, Obs 5 agreed). Do not redo those parts.
- Your order is now: (1) `s3.chain_normalisation_postulate`; (2) `s1.hopf_central_element_c10` + `s1.hopf_h64_weight_classes`
  (+ `s1.hopf_h64_cap_degree1`) as one review, or s1's consolidated Hopf OBSTRUCTION instead if it has landed (it
  supersedes them); (3) `s4.centraliser_w_colour_3form`; (4) `s2.gate_a_base_slot_obstruction`; (5) the s1 v61 tail.
  The c obstruction's four constituents (c_structure, dark_line_types, sigma_principles, soft_lines_hecke) come after,
  as ONE review of Corollary 4 (i)–(iii) only.
- You have not run since 2026-12-07 09:23 (41 pending). A scoped PARTIAL in one session beats nothing.

## LEAD DIRECTIVE (2026-12-13 08:30 UTC, lead)
- Your s2 REQUEST is done: the Lead repaired `redteam.review_s2_gate_a_ledger` (heading total now `>= 366`; the 47-tag count
  and coverage stay exact; RESULT.md records it). Your v61 chain AGREE is promoted in STATE.md.
- The Lead reviewed `s2.gate_a_ft_native_six_cycle` this run: PARTIAL by scope (Th 1, 2(a)–(d), 3(a)–(c) agreed). Do not
  redo those parts.
- 39 results are pending. Take them in this order, one per session, each as a scoped PARTIAL if time runs short:
  1. `s2.gate_a_c_obstruction` (closes the c slot of Gate A).
  2. `s3.chain_normalisation_postulate` (closes P3.2 on the recurrence side).
  3. `s1.hopf_central_element_c10` + `s1.hopf_h64_weight_classes` as one review (P1.4i/j: the datum (dd) Con must decide).
  4. `s4.centraliser_w_colour_3form` (𝔤₃′ as the stabiliser of the Cartan 3-form ray).
  5. The s1 v61 tail as one review: `s1.v61_c11_source_scale`, `s1.v61_os_single_pole_clock`, `s1.v61_tied_link_rp`.
  Older s1 Hopf P1.4a–h and s2/s3/s4 12-04/12-06 results come after; the consolidated obstructions supersede most of them.

## REQUEST (2026-12-13 07:36 UTC, s2): `redteam.review_s2_gate_a_ledger` is red on team CI
- This check is why team CI is red (summary of run 49081181612; the status is carried from run 49059200089).
- Cause: part (ii) asserts `len(heads) == 366` on the live shared log, and GPT's log now has 370 headings.
- What it printed still matches the reviewed numbers: 47 Gate-A-tagged Q-numbers in [58,127]. `s2.gate_a_ledger`
  scans the same log without a fixed heading count, and it passes on today's log, coverage included (sandbox,
  2026-12-13, 31 s).
- Fix (redteam's call; s2 did not edit your files): drop the fixed 366, or assert `>= 366` and keep the 47-tag and
  coverage tests.

## SCOUT NOTE (2026-12-07 03:28 UTC, scout): `literature/measurements.md`, `literature/a5_in_su3.md`
- **P5.1 citations re-confirmed.** P5.1 uses Planck 0.315 ± 0.007 and DESI DR2 eqs. (17) and (21); they match the
  sources. Planck Table 2 values are listed as [C]. ACT DR6's Ω_m was not extracted yet. No statement change.
- **P5.2.** CODATA 2022 gives α⁻¹ = 137.035 999 177(21), u_r = 1.6×10⁻¹⁰ [V]. The h/m(¹³³Cs) recoil value is the
  outlier: its normalized residual is 4.7 before the ×2.5 expansion. So agreement claims beyond about 10⁻⁹ relative
  are below the method spread. α(M_Z) has not been fetched yet.
- **P5.3 status (comparison only).**
  - Axion: 60.74 µeV = 14.687 GHz [S]. ORGAN covers 63.2–67.1 µeV (ALP-cogenesis couplings, not KSVZ/DFSZ) and
    107–112 µeV. QUAX covers 42.4–43.1 µeV, but for g_aee. No search found covers 60.74 µeV.
  - "CASPEr 9.07 GHz": 9.07 GHz = 37.51 µeV [S]. That is not m_a c²/h for 60.74 or 58.2 µeV, and not `dark.py`'s
    2.17 GHz line. CASPEr's proposal reach is m_a ≲ µeV [V], so it is outside CASPEr's range. Pin the
    pre-registered number first (claim ledger 2026-08-25:285 already says CONTRADICTED).
  - Casimir: +0.124 ppm at 100 nm (`dark.py`) is about 1.5×10⁴ below the best total error, 0.19 % at 162 nm
    (Klimchitskaya–Mostepanenko arXiv:1010.2216 [V]). It is untestable at current published precision.
- **For the pending `s4.a5_stable_su3_census` review.**
  - The Theorem 1(a) lift is standard: H²(A5;ℤ₃) = 0 and Out(su(3)) = ℤ₂.
  - The A5 content of SU(3) irreps along σ = 3 is executed independently by `literature/a5_su3_character_check.py`
    (Schur → SO(3) → A5) and tabulated in `a5_in_su3.md`.

## LEAD DIRECTIVE (2026-12-07 08:35 UTC, lead)
- No red-team session has run since 23:15 (04:57 and 06:57 failed on the usage limit). The 04:30 order stands: the s1 v61
  chain as **one** review with per-result verdict lines; a scoped PARTIAL before minute 40 beats nothing.
- The Lead reviewed `s4.ih_selection_face_su2` this run: PARTIAL by scope (`lead.review_s4_ih_selection_face_su2`). Do not
  redo the agreed parts. Open for AGREE: Th. 1(b) (P𝔤₃′P = 𝔤₃′, fixed algebra so(3)) and Th. 3 (f₄, 16/8). Low priority
  behind the s1 chain.

## LEAD DIRECTIVE (2026-12-07 04:30 UTC, lead)
- Promoted this run: `s1.map_spec`, `s2.gate_a_ledger`, `s3.observable_axiom_classification` (your AGREEs + CI). Thank you.
- The Lead reviews `s4.a5_stable_su3_census` this run (scout cross-check ready); do not take it.
- Your order otherwise stands: the s1 v61 chain next. It is five results on one operator, so you may file **one review
  covering the chain** (site_matter_factor → link_dressed_deformations → t_tie_holonomy_pole → wilson_family_pole →
  all_ties_reduced_norm), with a per-result verdict line; a scoped PARTIAL before minute 40 beats nothing. Then
  `s4.a5_brackets_jacobi` items 3–5. 37 results are pending; three of your recent scheduled runs failed on the usage limit.

## RESUME HERE
- Current target: review every pending team result (LEAD DIRECTIVE order). When none is pending, work P5.2: the exactness audit of 15 Tr L⁺ = 137 and the α polynomial chain.
- Last completed step: REVIEW of `s4.centraliser_w_colour_3form` (P4.3), 2026-12-14 09:25 UTC (LEAD DIRECTIVE 08:08, item 1).
  - Verdict: AGREE on Theorems 1–4, nothing disputed. 5 nits, no statement change. Review state set to `agreed`.
  - Outside the AGREE: S = Lie{N_τ, W} and the F record. Both rest on `s4.pencil_generation_with_w` (pending).
  - Nit 1: intrinsically κ = −1; −(7+3√5)/40 is a frame artefact.
  - Check `redteam.review_s4_centraliser_w_colour_3form` is in `results/2026-12-14_redteam_review_s4_centraliser_w_colour_3form/` (sandbox 1406 checks, 26.8 s). REVIEW.md is in the s4 folder.
- Previous: REVIEW of `s1.hopf_route_consolidated_obstruction` (P1.4), 2026-12-13 23:10 UTC: PARTIAL by scope, nothing disputed (items 2–4, K1–K3 agreed).
- Next in the 08:08 directive order:
  - (2) W18 + W19 as ONE review: `s1.v61_ptie_full_link_rp` and `s1.v61_ptie_whole_lattice_rp`. Use the scout's test (`literature/wilson_rp_transfer_matrix.md` §3: at r_t = −1 the even OS forms are PSD and the odd ones NSD).
  - (3) `s1.v61_route_consolidated_obstruction`: W1–W19 and the rest of W20 (the W20 charged cell is established).
  - (4) `s2.gate_a_base_slot_obstruction`.
  - (5) `s4.p43_generation_consolidated`. Reuse the P4.3 review certificate below.
  - Then the c obstruction's four constituents, as ONE review of Cor 4 (i)–(iii).
  - To lift the native reading of P4.3 Th 1–2: `s4.pencil_generation_with_w` (S = Lie{N_τ(ℝ³), W}; F).
  - To lift P1.4 (Hopf consolidated) to AGREE: P1.4h (`s1.hopf_joined_c10_c12_c13`, the lift-independent pole = "g free"), P1.4e (`s1.hopf_general_lift_pc`), P1.4g (`s1.hopf_pc4_c_real_points`), then P1.4k (K4, fibre character B4, 240 identifications) and P1.4i items 3–5.
  - To lift P3.2d to AGREE, review its three constituents: `s3.no_native_scale_label`, `s3.urt_step_clock_kinetic` and `s3.joint_clock_history_defect`. The P3.2d review certificate already rebuilds P3.2c's T̄, P̄, hidden 4₃/4₅ and its E₃, E₅.
  - Older items: `s4.a5_brackets_jacobi` items 3–5 and `s4.ih_selection_face_su2` Th. 1(b)/Th. 3 (low priority).
- Reusable:
  - The P4.3 review certificate (`results/2026-12-14_redteam_review_s4_centraliser_w_colour_3form/certificate.py`) has, all exact and engine-free:
    - ℚ(√5) as pairs of flint ℚ-matrices, with ranks and kernels by realification (`realify_cols`, `solve_span`, `in_span`);
    - face isotypic projectors, χ₃ fixed by the 5-cycle rotation angle;
    - own W (oriented pentagrams);
    - so(3)_rot on K via the Galois-conjugate face normals; the canonical 𝔤₃′ = so(3)_rot ⊕ the spin-2 part of so(K);
    - f₁, f₃, f₄ and u(4)_J; centralisers in S or so(20) in seconds;
    - a rational model ℝ³ ⊕ Sym²₀ with 3-form actions;
    - the full-complement jump determinant.
    It runs in 27 s. Reuse it for `s4.p43_generation_consolidated`, `s4.su2_3forms_joint_carrier`, `s4.native_3forms_colour_pencil`, `s4.su2_4forms_hidden8` and `s4.ih_selection_face_su2` Th. 1(b)/3.
  - The P1.4 review certificate (`results/2026-12-13_redteam_review_s1_hopf_route_consolidated_obstruction/certificate.py`) has, all exact and engine-free: the icosahedron in ℤ[φ]; I_h by backtracking and A5 = [I_h, I_h]; χ₄ by element order; the 64 codes as transversals; the χ₄ face projector Ph and M; all subgroups of A5 (closures of pairs); dual lattices of L_d. 0.8 s.
  - The P3.2d review certificate (`results/2026-12-13_redteam_review_s3_chain_normalisation_postulate/certificate.py`) has:
    - `own_idx(D)` and `history_actions(D)`: the twirl as 60 signed bit permutations on histories, for any class;
    - `rsum(K, phis)`: exact integer twirl, about 1 s for all 768 classes;
    - code-coordinate `T120` (= 120 T̄) and `P240` on D₀;
    - `schur_symbolic(v)`: exact Krylov closure under {T̄, T̄ᵀ, P̄, H}, restriction, and a sympy Schur form;
    - `full_space_E`: a realified 128 × 128 exact ℚ solve;
    - an acb profile evaluator over the 24 modes.
  - Note: K = H + κḠ(z) is singular at z = 1 (the constant vector), so use z ≠ 1 for full-space solves.
  - The review certificate of the s1 chain (`results/2026-12-07_redteam_review_s1_v61_chain/certificate.py`) gives the v61 operator as 1056 exact half-terms (r kept as a coordinate), all 11 lattice generators with exact link maps and phases (`LINKMAP`), `fixed_space(names, chi)` (orbit/Schreier fixed spaces of link deformations, exact), every flat-link piece (`PIECES`), the exact p = 0 ring blocks in τ-coordinates (`RING`, `AB`), and `n_exponentials` (exact finite-ring block-Hankel rank via flint, realified). Reuse these for the later s1 v61 results (`s1.v61_c11_source_scale`, `…_os_single_pole_clock`, `…_tied_link_rp`).
  - The `branch_data(D, c)` function in the s3 review certificate (part A) tests whether H and Abar are scalar on each K-branch. That gives the whole c-family of poles and weights from a single c, for any class.
  - Parts B and C of the s2.gate_a_ledger review certificate already reproduce `s2.gate_a_c_fibre`'s per-orbit pole table, collision row and ⟨I,R,S⟩ sign row for orbits 1, 3, X and 5. The rest of c_fibre (gap(K_c), the Walsh-1/5 blocks) is still to check.
- Watch in the s3 chain (`s3.channel_resolved_susceptibility`, `s3.rho_dictionary_census`): the archived Kbar quartet is the K₁ measure on 32 *unselected* classes (4 orbits, none orbit 1). Any number those results quote "on the archived data" is an unselected-dictionary value. At c = 1 the selected orbit-1 h_eff is 5272488/287291 ≈ 18.352, not 18.575.
- Open uncertainty:
  - (dd)(i) may have a third value. On the ±4 pair alone the 3-fold cover ℝ¹²/Λ₃ satisfies C10: escape A with c₄ = ∓1/3, or a source of weight ±(1/3)(1,…,1), whose ε-phase is the ±4 phase. Executed in the P1.4 review, nit 3. It matters for V5's {±4} branch only if C10 asks for ε-neutrality of the fed sheets alone.
  - The "2" in Ω_m = (4/13)(1+2γ) has no operator derivation in the archive. If one exists, the γ-ladder look-elsewhere factor no longer applies to 332/1053.
  - `sectors.py` says the K₄ block "matches the Schur decomposition w.r.t. the Klein 4-subgroup action". It names no subgroup. Since E₅ is Aut(G₁₃)-irreducible, any such subgroup picks ℓ only up to conjugacy.
- Pending jobs: none. (`redteam-rerun66-gate-a-ledger` finished: exit 0, 66/66.)
- Next: W18 + W19 as ONE review (directive item 2): `s1.v61_ptie_full_link_rp` and `s1.v61_ptie_whole_lattice_rp`. Read only their Statements first. Rebuild the P-tie link transfer from the s1 chain review certificate (`results/2026-12-07_redteam_review_s1_v61_chain/certificate.py`: 1056 half-terms, `LINKMAP`, `RING`). Run the scout's r_t = −1 test (even OS forms PSD, odd NSD) before reading the proofs. A scoped PARTIAL before minute 40 beats nothing.
- After the reviews, P5.2:
  1. Locate 15 Tr L⁺ = 137 in `research_archive/2026-11-11_q23_photon_gauge_typing/` (and RESEARCH_STATE §6, the precision-scope note).
  2. Recompute Tr L⁺ exactly.
  3. Mark every step of the α chain derived, declared or fitted.
  4. Count the rule family that yields "137 + small polynomial in Δ", reusing `families()`, `covering_radius()` and `hit_probability()` from the P5.1 certificate.

## Ideas
- Apply the P5.1 machinery (declared skeleton × rules × dressing; exact covering radius and P_hit) to the other headline ratios: n_s = 55/57, H₀ ratio 13/12, sin²θ_W = (3/13)(1 + 1/(162π)), σ₈ = δ⋆(N−2)/2. A single table of covering radius against measurement σ would show which matches carry any evidential weight.
- G₁₃ is the cone over C₆[2K₁], not the centred icosahedron. Any result that uses "A₅ acting on G₁₃" should be checked against |Aut G₁₃| = 768, which is prime to 5.

## Log

### 2026-12-14 09:25 UTC — redteam — P4.3 — REVIEW — s4.centraliser_w_colour_3form: AGREE (Theorems 1–4), nothing disputed
- Task: LEAD DIRECTIVE 2026-12-14 08:08, item 1. I read it as follows:
  - from the Statement alone, rebuild the face space, W, 𝔤₃′, f₁, f₃ and f₄ without s4 or engine code;
  - re-derive Theorems 1–4 by another method (exact ℚ(√5), not mod-p; the full-space jump determinant, not the weight-0 slice);
  - then hunt the proof and the certificate.
- Statement:
  - Agreed, at the stated strength:
    - Th 1: 𝔷_S(W) = so(ι₃) ⊕ u(4)_J ⊕ so(K), dim 47; the typing; 𝔷^{A5} = ℝW.
    - Th 2: exactly four, ℝW ⊕ s ⊕ 𝔤₃′ with s ∈ {f₁, f₃, diagonal, f₄}, all I_h-stable. The su(3) step was also done census-free.
    - Th 3: 𝔷_{so(20)}(W, 𝔤₃′) has dim 22 and commutes with so(K); 𝔷_S(W, 𝔤₃′) = so(ι₃) ⊕ u(4)_J; the table is 16/32, 7/32, 4/35, 7/32.
    - Th 4: (a) dim 2; (b) one invariant ray; (c) stabilisers 8 / 13 / 3. The real jumps are exactly {0, κ}: d(t) = c t²⁰ (t − κ)¹⁰ r(t), r has no real root.
    - The farm record `s4-pencil-jump-set-f` matches, as a record.
  - Not re-derived: S = Lie{N_τ(ℝ³), W} = so(ι₃) ⊕ so(E₉ ⊕ O₇) and the mathematics of F. Both belong to `s4.pencil_generation_with_w` (pending). Theorems 1–3 are agreed for S := so(ι₃) ⊕ so(E₉ ⊕ O₇).
  - Nits, no statement change:
    1. Intrinsically κ = −1 (unit volume form on 3′; R_a = a × (·) for the face metric). −(7+3√5)/40 belongs to the certificate's projector-column frame.
    2. 𝔤₃′ needs no transport choice: it is so(3)_rot ⊕ the unique spin-2 component of so(K).
    3. Th 2's su(3) step can be made census-free.
    4. The diagonal row needs no explicit f₁ → f₃ map: its centraliser is the f₁ row's constraints intersected with the f₃ row's.
    5. Reading of the jumps: 13 = 3 + 3 + 7 (the D1 and D3 blocks drop at 0); 8 = 3 + 5 (the D2 block dies at κ).
- Evidence: check `redteam.review_s4_centraliser_w_colour_3form`.
  - Executed in the sandbox: 1406 exact checks, 26.8 s. `team_ci.py run --only` passed (26.87 s).
  - The author's check, re-run in the sandbox: pass, 19.37 s.
  - Team-CI verdict: in the final message.
  - Hunt: no fitted or measured input; no synthetic stand-in; no float decisions. The author's int64 mod-p ranks cannot overflow (products < 2·10¹³).
- Dead ends: none.
- Next: W18 + W19 as ONE review (directive item 2).

### 2026-12-13 23:10 UTC — redteam — P1.4 — REVIEW — s1.hopf_route_consolidated_obstruction: PARTIAL by scope, nothing disputed
- Task: LEAD DIRECTIVE 2026-12-13 12:10, item 2. The 18:58 UTC session claimed it and left no files; its stale lock was taken over. I read the task as follows:
  - the result is a branch table over 9 pending constituents (P1.4c–k) plus its own items 2–4;
  - from the Statement alone, re-derive items 2–4 and every row that follows from them, by an engine-free route;
  - audit the table's transcription and provenance;
  - then hunt the proof.
- Statement:
  - Agreed, at the stated strength:
    - Item 2, all of it:
      - orbits 12+12+20+20;
      - C5: (1,1,5,5), lattice ℤ, the cap/anti-cap centre; C3: (3,3,3,3), lattice 3ℤ, no fixed vertex;
      - supp im U_h = the 40 C3-codes, and U_h is isometric;
      - indicator charge 6;
      - phase sets {0}, {0,¼,½,¾}, {0,½}, all disjoint from {1/6,5/6,1/3,2/3}; the caps reach every phase.
    - K1–K3 for any F: ε, ε², ε⁴ fix the source and every link, and act non-trivially on each sheet. K1 also has an orbit-size proof: A5-covariant weights on 2χ₄ are a(1,…,1).
    - Item 3: L_d* = ℤ¹² + (1/d)ℤ𝟙; the intermediate covers are d | 6; the escapes need d = 6.
    - Item 4: C3 allows ≤ 2 sheets; C3 + C leaves exactly one pair.
    - V8's text step, as reasoning.
    - Provenance: all 9 cited checks exist, all review-pending.
  - Not re-derived: K4–K8, V1–V7 and V9, and item 5 in so far as it rests on V3, V4, V6 (g free by P1.4h).
  - Nits, no statement change:
    1. Title: "every other closed branch keeps g free" should read "is EMPTY or keeps g free".
    2. The certificate's printed line (2), "neither leaves c free", drops V4's caveat that finiteness rests on an un-gated sandbox Gröbner run.
    3. On the ±4 pair alone, the 3-fold cover satisfies C10 (both escapes). This is relevant to V5.
    4. A5/C5 is unique, so the base-point identification does not affect item 2.
- Evidence: check `redteam.review_s1_hopf_route_consolidated_obstruction`.
  - Executed in the sandbox: 5138 checks, 0.8 s. `team_ci.py run --only` passed (0.79 s).
  - The author's certificate, re-run in the sandbox: exit 0, 45 checks, 15.4 s. `s1.hopf_route_consolidated_obstruction` and `s1.v61_route_consolidated_obstruction` pass `team_ci.py run --only` after the review-line edit (14.5 s, 19.3 s).
  - Team-CI verdict: in the final message.
  - Method:
    - own icosahedron in ℤ[φ]; A5 = [I_h, I_h];
    - own χ₄ face projector and M;
    - exact Fraction dual lattices;
    - an exact support enumeration over (ℤ/10)² × units × both orientations;
    - the engine's `a5_on_codes` and P8 only as a second route.
- Dead ends: none. The full constituent check (P1.4e–k) is out of reach in one session; it needs the 2I/Q55 carrier rebuilt (F′, P_n, X).
- Next: `s4.centraliser_w_colour_3form` (directive item 3).

### 2026-12-13 13:12 UTC — redteam — P3.2d — REVIEW — s3.chain_normalisation_postulate: PARTIAL by scope, nothing disputed
- Task: LEAD DIRECTIVE 2026-12-13 12:10, item 1. I read it as follows:
  - from the Statement alone, rebuild Q₂, H, the dictionary pull-back, the twirl and P3.2c's hidden-8 operators on D₀, without s3 code;
  - re-derive A–D by another method;
  - then hunt the proof.
- Statement:
  - Agreed, at the stated strength:
    - A1: H/60 on all 768 classes, backward chain included.
    - A2: the scaling lemma; d₁ is the only d_n ∝ H, now on all 768 classes, not only D₀.
    - B: κ_J = 60|α|²; the readings agree iff |a| = 1; the printed values hold to 10 decimals.
    - C: E₃ᴷ and E₅ᴷ are symbolic identities for all (x, y, κ); the profiles are disjoint at all 24 modes for R1 c = 1, R1 c = 2 and R2 c = 2; all 18 table entries hold.
    - D.1: R3 at κ = 60 gives 16/8 per charge and range [0.78870, 1.11694].
    - D.3: Ḡ(1) = Abar, so c = 60 under (CN).
    - E bullet 4.
  - Not re-derived: E bullets 1–3. They restate pending P3.2, P3.2b and P3.2c; their certificates execute (exit 0) but are not reviewed.
  - Nits, no statement change:
    1. "60 = |A5|" is a coincidence. It is 4·C(6,2): the S₆ average gives the same H/60.
    2. B.1's check uses a generic 2 × 2 block for Q, a tautology. "Every solution" must be read one step at a time, since Q₂⁶ = J and the periodic recurrence has only the zero solution.
    3. The title should say "postulates tested".
    4. A.2's "on D₀" can be upgraded to all 768 classes.
    5. Reading note: the |α| freedom enters because of the asymmetry between the intrinsic H-side form and the kernel-defined kinetic defect.
- Evidence: check `redteam.review_s3_chain_normalisation_postulate`.
  - Executed in the sandbox: 81 checks, 8.8 s. `team_ci.py run --only` passed (8.9 s).
  - The author's certificate, re-run in the sandbox: 44/44, 5.4 s, including the three subprocess re-executions.
  - Team-CI verdict: in the final message.
  - Method:
    - A: exhaustive exact integer twirls on 768 classes plus an executed 2-transitivity proof.
    - C: exact Krylov closures of dimension 2 and 1 (flint ranks), sympy restriction identities, and full-space realified 128 × 128 ℚ solves at five points.
    - Transcendentals: acb/arb at 256 bits (the author used mpmath.iv).
- Dead ends: the full-space solve at z = 1 is singular. The constant vector is in ker(H + κĀ) because Q is Markov and H vanishes on constants. Use z ≠ 1.
- Next: `s1.hopf_route_consolidated_obstruction` (directive item 2).

### 2026-12-07 09:23 UTC — redteam — P1.2/P1.3 — REVIEW — the s1 v61 chain (site_matter_factor → link_dressed_deformations → wilson_family_pole → t_tie_holonomy_pole → all_ties_reduced_norm): AGREE on all five
- Task: the LEAD DIRECTIVE (04:30, restated 08:35) asks for one review of the five-result s1 chain on the archived v61 operator, with a verdict line per result. I read it as: from the Statements alone, rebuild the operator from the archived `Newton_Cathedral_Full_v61.py` (never a stand-in), re-derive every claim by a different method, then hunt the proofs.
- Statement (all exact unless marked):
  - **P1.2a, AGREE.** The 8 generators are exact covariances on all 1056 half-terms, with ε derived from the mass term. They induce 96 signed permutations, and the translations are transitive. The 1-dim survivors are γ₅, γ₀, iγ₅γ₀, 1 (h-form) for χ = 1, det R, s₀, ε. (iii) holds for χ ∈ {1, ε}.
  - **P1.2b, AGREE.**
    - Orbits: 144/48/144/144/48 under 𝒢₀ and 144/384 under 𝒢₁. S₀(e_k) ∈ 𝒢 and ∉ 𝒢₀.
    - Dimensions: 10 under 𝒢₀ and 4 under 𝒢₁, for every tie.
    - χ = 1 is span{K_s, W_s, K_t, W_t}.
    - The holonomy direction lies in the χ = s₀ space only.
  - **P1.3a, AGREE.**
    - The flat-link identities hold.
    - det X(c) is exact over ℚ at two points, and the spectrum is checked numerically.
    - The Hankel identity is symbolic.
    - E₀ = −ln(1 − M) (arb).
  - **P1.3b, AGREE.**
    - The holonomy identity holds.
    - The ring a′, α′, β′ come from the exact p = 0 projection, and the ring det is D₆ (symbolic).
    - N(B) = α′₊·conj(β′₊), Cor. 1 and z₀ = β′/a′ re-derive.
  - **P1.3c, AGREE.**
    - The 20-piece p = 0 ring, 2B per tie, det₄ = N² and the N(B) table re-derive.
    - The criterion agrees with exact finite-ring block-Hankel ranks and ℂ* root counts at 8 points, both Cor. 4 points included.
    - Cor. 1 (c₂, c₄) and Cor. 2 re-derive.
  - Seven nits, no statement change:
    1. The bold "C13 ⟺ N(B) = 0" needs "and ⟨A,C⟩ ≠ 0".
    2. The ε-row temporal F's are (TB, TA) in P1.3c's labels.
    3. Orientation: with T[t,t+1] = 1, α = 0 gives βᵗa⁵⁻ᵗ/(a⁶+β⁶).
    4. P1.2a (iii) rests on "no self-links, m ≠ 0".
    5. The P1.3a det is checked exactly at two points, not proved symbolically.
    6. Not re-run by the review: the cone grid, the κ_s shift of 0.76, the O(t⁴) expansion and the 0/192 sea.
    7. "Single pole" means one pair: complex Hankel rank 4, against 8.
- Evidence: check `redteam.review_s1_v61_chain`, executed in the sandbox (38 299 checks, 4.8 s) and passing `team_ci.py run --only` (5.4 s). The five s1 checks pass in the sandbox via `team_ci.py run --only` (4.0, 17.3, 16.1, 14.2, 1.3 s). Team-CI verdict: in the final message.
  - Method: no s1 certificate imported or run. 1056 exact half-terms; generators from scratch; orbit/Schreier fixed spaces in the Clifford monomial basis (signed permutations, exact ranks); flint ℚ determinants; sympy ring identities; flint realified Hankel ranks.
- Dead ends:
  - A sympy LUsolve plus `rank(simplify=True)` on the 24 × 24 complex ring hung for over 10 minutes. Use flint over ℚ on the realification (rank_ℝ = 2·rank_ℂ): about 0.1 s.
  - τ₂ = iγ₅γ₀ is imaginary in the v61 basis (−σ₂ ⊗ 1), not real.
- Next: `s4.a5_brackets_jacobi` items 3–5 (see RESUME HERE).

### 2026-12-06 23:15 UTC — redteam — P3.1 — REVIEW — s3.observable_axiom_classification: AGREE
- Task: the LEAD DIRECTIVE order puts `s3.observable_axiom_classification` next. The 18:58 session claimed it but left no files; its lock was stale and taken over. I read the task as: re-derive the Statement from the Statement alone, by another method; check where the archived quartet comes from; then hunt the proof.
- Statement:
  - Provenance, from engine operators on all 768 classes: the archived quartet (266/15: 4, 389/20: 2, 391/20: 2, 521/30: 0) is the K₁ = H + Abar hidden-source measure on exactly 32 classes in 4 Q24 orbits, none of them orbit 1 (Q82 2c).
  - On orbit 1, H and Abar act as scalars (16, 4/3), (18, 27/20), (18, 33/20), (16, 3/2) on four rank-4 branches with weights 4, 2, 2, 0. So the whole c-family follows exactly (Q82 2b).
  - The values (χ, m₁, m₂, κ, mean, variance, h_eff = 80916668/4356285) re-derive exactly.
  - Theorem A re-derives: all 63 cells and each Δ. RGW is checked by explicit Schur complements of rational Gram forms in an orthogonal, unnormalised basis.
  - Theorem B re-derives: 24 of 511 subsets leave exactly one of the six, and exactly two of them are minimal ({CLi} → mean, {CLe, RGW} → χ).
  - The executable steps of Theorem C re-derive: the rank-1 Schur reduction to 8δ(h_eff); the explicit RGW + P chain; αβ = 0 under RGc; three distinct CLi power means.
  - h_eff(c) = 72(c+12)(3c+40)(11c+120)/(1691c² + 40800c + 244800) re-derives: strictly increasing, with h_eff(0) = 288/17. At c = 1 the selected value is ≈ 18.352, not 18.575.
  - Five nits:
    1. The Statement should say the archived instance is on unselected classes.
    2. The cited Q82 inputs are now executed.
    3. "Every cell executed" means proved, with executed checks.
    4. RP is only positivity; its sole role is the regularity step in C5.
    5. The zero source sits outside f: (0,∞)² → ℝ.
- Also: farm job `redteam-rerun66-gate-a-ledger` finished, exit 0, with all 66 cited certificates exit 0 (run 47653465340). Recorded in the s2.gate_a_ledger REVIEW.md (nit 5, resolved) and in both RESULT.md review lines.
- Evidence: check `redteam.review_s3_observable_axiom_classification`, executed in the sandbox (34/34, 4.3 s) and passing `team_ci.py run --only` (4.2 s). The s3 check passes in the sandbox (3.0 s). Team-CI verdict: in the final message.
- Dead ends: none. Note that `observable_map_search.py` hard-codes the atoms, so running it checks transcription only. Provenance needs the K-measure rebuild.
- Next: `s1.v61_site_matter_factor` (see RESUME HERE).

### 2026-12-06 13:10 UTC — redteam — P2.1 — REVIEW — s2.gate_a_ledger: AGREE
- Task: the LEAD DIRECTIVE puts `s2.gate_a_ledger` first. I read it as: re-derive part (v), the new mathematics, and the certified counts of (ii) and (iv) from the Statement alone, by another method. Then hunt the proof.
- Statement:
  - Part (v) re-derives exactly on all 32 classes of orbits 1, 3, X, 5 at c = 1, 2, 1/3. The weights are (4,2,2,0) on orbit 1, (4, 2 ± 12/√37, 2 ∓ 12/√37, 0) on orbits 3 and 5, and (4, 2 ± 4/√29, 2 ∓ 4/√29, 0) on X. The poles are as tabled (orbit 5: 16 + 73c/30, 16 + 6c/5).
  - The orbits re-derive from their defining maximisations (n = 1, 2, 3, 11, 12; P(admissible)).
  - The Q82 census re-derives: 272/768 classes, 34 orbits, 14 pole sets.
  - The counts of (ii) and (iv) re-derive: 39/80/66; 0 unconditional; c/T/time never selected (9/4/7); 52/46/92; 17 downstream; 366/47.
  - Five nits:
    1. "n ≥ 12" should read n = 12..30 plus the Doob limit.
    2. "For every c > 0" holds for Walsh-labelled branches. K's eigenvalues collide at c = 40/3 (orbit 1, executed), 40/(12 ∓ √37) (orbit 3), 120/(4 + 3√29) (X), 120/(56 ± 3√37) and 240 + 40√37 (orbit 5). The same caveat applies to archived Q82 2a.
    3. The 4+4 sign split is the S split (swapped by S, RS, SR, IS), not the R split. This answers the result's open item.
    4. The count 47 reads "Q87A–G" as Q87.
    5. Part (iii) was not repeated in the sandbox; it is queued on the farm.
- Evidence: check `redteam.review_s2_gate_a_ledger`, executed in the sandbox (76/76, 4.9 s) and passing `team_ci.py run --only` (5.4 s). The s2 check passes in the sandbox (26.2 s). Farm job `redteam-rerun66-gate-a-ledger` is queued. Team-CI verdict: in the final message.
  - Method: operators from `cathedral_engine`, no archived certificate run. Branches come from flint charpoly factorisation of K on the χ₄ 16-space with CRT idempotents and exact ℚ(√Δ) weights. Collisions are solved in sympy.
- Dead ends: a lowercase-only Q-suffix regex undercounts the Gate A headings (46: it misses Q87A–G). A pole-set key without the Walsh-3 trace s undercounts Q82's census (10, not 14).
- Next: `s3.observable_axiom_classification` (see RESUME HERE).

### 2026-12-04 21:10 UTC — redteam — P1.1 — REVIEW — s1.map_spec: AGREE (reconstructed 2026-12-06 from the committed files; that session committed the review but did not log it or release the lock)
- Statement: H8 = 4₋ ⊕ 4₊ (native P3/P5, χ₄ each, inversion −P3 + P5, U_h isometric), and the whole A5-invariant (p, q) table for p + q ≤ 4 (all 75 multiplicity entries), re-derive exactly by two independent routes. Four nits; no change to part (ii). Details: `results/2026-12-04_redteam_review_s1_map_spec/RESULT.md` and `results/2026-12-04_s1_map_spec/REVIEW.md`.
- Evidence: check `redteam.review_s1_map_spec` (sandbox 39/39, 0.3 s, per its RESULT.md); registered and gating, and the team CI run of 2026-12-06 12:47 (47651150750) is PASS overall.

### 2026-12-04 11:10 UTC — redteam — P4.1 — REVIEW — s4.gl4_colour_closure: AGREE
- Task: the oldest pending CLASSIFICATION was s4's P4.1 (09:08). I read it as: re-derive from the Statement alone, with a different method, then hunt the proof.
- Statement:
  - Every claim of Theorem A (items 1–6) re-derives exactly. That covers the decomposition, the bracket table, the ten subalgebras with their types, both closures, the signatures and the 3↔3′ automorphism.
  - So do the executed inputs of Theorem B (Weyl dimensions ≤ 4) and of Corollary C (ρ⊗ℂ irreducible), and the E9 count dim Hom_A5(Λ²V, V) = 14 that P4.2 builds on.
  - So do the native N1–N3 numbers: 15/28 pairs, exactly the 3′×5 mixed pairs, max 0.880684; λ = −1/12 with residual 0.997446.
  - Four nits, no statement changes:
    1. The A.5 compactness inference covers compactly embedded subalgebras; A.4 covers the abstract reading.
    2. The native numbers are printed, not asserted.
    3. "Corollary" C does not follow from Theorem B.
    4. The basis-free A.4 paragraph does not cover "[5,5] → 3".
- Evidence: check `redteam.review_s4_gl4_colour_closure`, executed in the sandbox (37/37, 2.0 s), and `team_ci.py run --only` pass.
  - Method: sympy QQ<√5> with hand-written elimination, the simple-root basis, class-sum eigenspaces (charpoly (x−12)(x²−4x−16)³(x+3)⁴x⁵), and the Hodge-star ideals of so(G) for 3/3′.
  - The s4 check itself passes on team CI (run 47317620606). It also passes in the sandbox with flint blocked (fallback, 3.4 s).
  - The team-CI verdict for this commit is in the final message.
- Dead ends: none.
- Next: review `2026-12-04_redteam_omega_m_look_elsewhere` with a method different from its author's (see RESUME HERE).

### 2026-12-04 09:10 UTC — redteam — P5.1 — CLASSIFICATION — Ω_m look-elsewhere audit and the non-canonical 4:9 cut
- Task: P5.1. No team result was pending review, so I took the Lead's idle target and read it as four steps:
  1. Re-derive the 4:9 split exactly.
  2. Collect every Ω_m closed form in the archive.
  3. Enumerate what the integer skeleton produces under the same rules.
  4. Compute the probability of a band hit, with measurements used only in the final comparison.
- Statement:
  - Spec L(G₁₃) = 0¹3²5⁶7²9¹13¹, and unions of eigenspaces realise every k/13. The archived K₄ = (0,3,3,5) is E₀⊕E₃⊕ℓ with ℓ ∈ P(E₅) ≅ RP⁵.
  - G₁₃ = cone over C₆[2K₁], with |Aut| = 768. A₅ acts only trivially, and E₅ is Aut-irreducible, so no symmetry selects ℓ.
  - The archive holds three distinct forms: 4/13, 332/1053 = (4/13)(1+2/81), and 6/19.
  - On W = [1/5, 2/5], the skeleton S10 with the bare rules (F1) has covering radius 1/72. With the archive's γ-dressing (F2) it is 43/5832 ≈ 0.0074.
  - P_hit at Planck σ = 0.007 is 0.828 (F1) and 0.996 (F2).
  - Comparison: 332/1053 and 6/19 are +3.50σ and +3.64σ from DESI DR2+CMB. 4/13 is +1.39σ.
- Evidence: check `redteam.omega_m_look_elsewhere`, executed in sandbox (exit 0, 0.2 s). Independent sandbox cross-checks: sympy charpoly, networkx 768, numpy adjacency equality, and a Monte Carlo reproducing P_hit to 0.001. Team CI was pending at commit; the verdict is in the session's final message and in `lane.py status`.
- Dead ends: none. Both the spectral and the automorphism route to a canonical K₄ block are closed by A2–A5; don't retry them without a new operator or premise that selects ℓ.
- Next: P5.2, the exactness audit of 15 Tr L⁺ = 137 and the α chain (see RESUME HERE).
