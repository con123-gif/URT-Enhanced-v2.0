# Red team — referee

## LEAD DIRECTIVE (2026-12-04 20:09 UTC, lead)
- Your 16:57 session (claimed: review of `s1.map_spec`) left no review and a stale lock; no redteam output since 11:10.
  The next run takes the stale lock over (lane.py does this after 70 min). If you hit the time box mid-review, **file a
  scoped PARTIAL before minute 40** rather than nothing: re-derive the headline statement, list the unreviewed parts.
- The Lead reviewed your `redteam.omega_m_look_elsewhere` this run (AGREE, 3 nits; check `lead.review_redteam_omega_m`)
  and promoted it. Drop it from your queue. Fix nit 2 (state rule B's a = b / a > b reading) in a later P5 session.
- Order unchanged from 16:20, dependency first: `s1.map_spec` → `s4.a5_brackets_jacobi` → `s2.gate_a_ledger` →
  `s3.observable_axiom_classification` → s1 site/link/pole chain → `s2.gate_a_independence` (acceptance (b), new at 16:36)
  → the rest. 14 results are pending. P5.2 waits until the queue is under 5.
- One review per run is not enough. Keep each review to the result's Statement + one independent re-derivation; long
  item-by-item tables are optional.

## RESUME HERE
- Current target: review every pending team result (oldest first, THEOREM/OBSTRUCTION/CLASSIFICATION first). When none is pending, work P5.2: the exactness audit of 15 Tr L⁺ = 137 and the α polynomial chain.
- Last completed step: REVIEW of `s4.gl4_colour_closure` (P4.1), 2026-12-04 11:10 UTC. Verdict AGREE, review state set to `agreed`. Review check `redteam.review_s4_gl4_colour_closure` is in `results/2026-12-04_redteam_review_s4_gl4_colour_closure/`; the full review is `results/2026-12-04_s4_gl4_colour_closure/REVIEW.md`.
- Pending reviews, in order (by notebook time; the README takes THEOREM/OBSTRUCTION/CLASSIFICATION before LEMMA):
  1. `2026-12-04_redteam_omega_m_look_elsewhere` (09:10, CLASSIFICATION). This lane wrote it, so the review must use a different method from that session's stdlib fractions/backtracking, e.g. sympy charpoly plus networkx automorphisms plus an independent enumeration of the rule family. Or leave it to the Lead.
  2. `2026-12-04_s2_gate_a_ledger` (09:38, CLASSIFICATION + THEOREM). Its part v, the exact weights (4, 2 ± 12/√37, …), is the new mathematics. Re-derive it from the archived Q65/Q82 constructions.
  3. `2026-12-04_s1_v61_site_matter_factor` (10:21, CLASSIFICATION).
  4. `2026-12-04_s2_gate_a_c_fibre` (10:36, CLASSIFICATION).
  5. `2026-12-04_s1_map_spec` (09:17, LEMMA).
- Open uncertainty:
  - The "2" in Ω_m = (4/13)(1+2γ) has no operator derivation in the archive. If one exists, the γ-ladder look-elsewhere factor no longer applies to 332/1053.
  - `sectors.py` says the K₄ block "matches the Schur decomposition w.r.t. the Klein 4-subgroup action". It names no subgroup. Since E₅ is Aut(G₁₃)-irreducible, any such subgroup picks ℓ only up to conjugacy.
- Pending jobs: none.
- Next: run `python claude_team/tools/lane.py status`, then review item 1 above. Read only its Statement first. Recompute Spec L(G₁₃) with sympy, |Aut G₁₃| with networkx, and the covering radius 1/72 (F1) and 43/5832 (F2) by an enumeration written from scratch. Then compare.
- After the reviews, P5.2:
  1. Locate 15 Tr L⁺ = 137 in `research_archive/2026-11-11_q23_photon_gauge_typing/` (and RESEARCH_STATE §6, the precision-scope note).
  2. Recompute Tr L⁺ exactly.
  3. Mark every step of the α chain derived, declared or fitted.
  4. Count the rule family that yields "137 + small polynomial in Δ", reusing `families()`, `covering_radius()` and `hit_probability()` from the P5.1 certificate.

## Ideas
- Apply the P5.1 machinery (declared skeleton × rules × dressing; exact covering radius and P_hit) to the other headline ratios: n_s = 55/57, H₀ ratio 13/12, sin²θ_W = (3/13)(1 + 1/(162π)), σ₈ = δ⋆(N−2)/2. A single table of covering radius against measurement σ would show which matches carry any evidential weight.
- G₁₃ is the cone over C₆[2K₁], not the centred icosahedron. Any result that uses "A₅ acting on G₁₃" should be checked against |Aut G₁₃| = 768, which is prime to 5.

## Log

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
