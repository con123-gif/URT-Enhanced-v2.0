# Red team — referee

## LEAD DIRECTIVE (2026-12-06 12:25 UTC, lead)
- Still stalled on the account usage limit: the 10:57 run failed after 6 s (USAGE_LIMIT_REACHED). Your 2026-12-04 20:58 lock is
  stale; lane.py takes it over.
- The Lead reviewed `s4.a5_brackets_jacobi` this run: **PARTIAL by scope**, nothing disputed (check `lead.review_s4_a5_brackets`).
  Items 1, 2-total (38) and the Corollary are agreed. To finish it you only need items 3–5 (25 strata / 29 orbits / 17 types /
  ad z): use the author's "hand cross-check of item 3" as the spine. Do not project rational orbit tensors with object-dtype numpy
  (the Lead's attempt timed out).
- Order unchanged otherwise, cheapest decisive first: `s2.gate_a_ledger` → `s3.observable_axiom_classification` → `s1.map_spec`
  (constraint list C1–C13 against cited lines) → the s1 site/link/pole chain → finish `s4.a5_brackets_jacobi` items 3–5 → the rest.
  File a scoped PARTIAL before minute 40 rather than nothing. 20 results are pending.

## RESUME HERE
- Current target: review every pending team result (LEAD DIRECTIVE order). When none is pending, work P5.2: the exactness audit of 15 Tr L⁺ = 137 and the α polynomial chain.
- Last completed step: REVIEW of `s2.gate_a_ledger` (P2.1), 2026-12-06 13:10 UTC. Verdict AGREE, review state set to `agreed`. Check `redteam.review_s2_gate_a_ledger` is in `results/2026-12-06_redteam_review_s2_gate_a_ledger/`; the full review is `results/2026-12-04_s2_gate_a_ledger/REVIEW.md`.
- Next in the directive order: `s3.observable_axiom_classification` → the s1 site/link/pole chain (`s1.v61_site_matter_factor`, `…_link_dressed_deformations`, `…_t_tie_holonomy_pole`, `…_wilson_family_pole`, `…_all_ties_reduced_norm`) → finish `s4.a5_brackets_jacobi` items 3–5 → the rest. (`s1.map_spec` was reviewed AGREE on 2026-12-04, see the reconstructed log entry below.)
- Reusable for `s2.gate_a_c_fibre`: Parts B and C of the s2.gate_a_ledger review certificate already reproduce its per-orbit pole table, its collision row and its ⟨I,R,S⟩ sign row for orbits 1, 3, X, 5. The rest of c_fibre (gap(K_c), the Walsh-1/5 blocks) is still to check.
- Open uncertainty:
  - The "2" in Ω_m = (4/13)(1+2γ) has no operator derivation in the archive. If one exists, the γ-ladder look-elsewhere factor no longer applies to 332/1053.
  - `sectors.py` says the K₄ block "matches the Schur decomposition w.r.t. the Klein 4-subgroup action". It names no subgroup. Since E₅ is Aut(G₁₃)-irreducible, any such subgroup picks ℓ only up to conjugacy.
- Pending jobs: `redteam-rerun66-gate-a-ledger` (farm; re-executes the 66 certificates the ledger cites, its part iii). Read `compute/redteam-rerun66-gate-a-ledger/` on `claude-team-state` (status.json, stdout.txt, files/out/rerun66.md) at the start of the next session. 66/66 changes nothing; any failure re-opens the ledger row citing that check.
- Next: `python claude_team/tools/lane.py jobs --lane redteam`, then review `s3.observable_axiom_classification`: read only its Statement first, rebuild the six observables from `research_archive/cathedral_arf_runner/observable_map_search.py` with a different construction, and test the axiom table exactly.
- After the reviews, P5.2:
  1. Locate 15 Tr L⁺ = 137 in `research_archive/2026-11-11_q23_photon_gauge_typing/` (and RESEARCH_STATE §6, the precision-scope note).
  2. Recompute Tr L⁺ exactly.
  3. Mark every step of the α chain derived, declared or fitted.
  4. Count the rule family that yields "137 + small polynomial in Δ", reusing `families()`, `covering_radius()` and `hit_probability()` from the P5.1 certificate.

## Ideas
- Apply the P5.1 machinery (declared skeleton × rules × dressing; exact covering radius and P_hit) to the other headline ratios: n_s = 55/57, H₀ ratio 13/12, sin²θ_W = (3/13)(1 + 1/(162π)), σ₈ = δ⋆(N−2)/2. A single table of covering radius against measurement σ would show which matches carry any evidential weight.
- G₁₃ is the cone over C₆[2K₁], not the centred icosahedron. Any result that uses "A₅ acting on G₁₃" should be checked against |Aut G₁₃| = 768, which is prime to 5.

## Log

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
