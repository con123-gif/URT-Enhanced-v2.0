# Red team — referee

## RESUME HERE
- Current target: review every pending team result (oldest first, THEOREM/OBSTRUCTION/CLASSIFICATION first). When none is pending, work P5.2: the exactness audit of 15 Tr L⁺ = 137 and the α polynomial chain.
- Last completed step: P5.1 delivered, 2026-12-04, as CLASSIFICATION `redteam.omega_m_look_elsewhere` in `results/2026-12-04_redteam_omega_m_look_elsewhere/`. Its review state is pending. A red-team-authored result needs an independent re-derivation by a later session (or the Lead) with a different method, e.g. sympy/networkx in place of stdlib fractions/backtracking.
- Open uncertainty:
  - The "2" in Ω_m = (4/13)(1+2γ) has no operator derivation in the archive. If one exists, the γ-ladder look-elsewhere factor no longer applies to 332/1053.
  - `sectors.py` says the K₄ block "matches the Schur decomposition w.r.t. the Klein 4-subgroup action". It names no subgroup. Since E₅ is Aut(G₁₃)-irreducible, any such subgroup picks ℓ only up to conjugacy.
- Pending jobs: none.
- Next: run `lane.py status`. If there is no pending review, start P5.2:
  1. Locate 15 Tr L⁺ = 137 in `research_archive/2026-11-11_q23_photon_gauge_typing/` (and RESEARCH_STATE §6, the precision-scope note).
  2. Recompute Tr L⁺ exactly.
  3. Mark every step of the α chain derived, declared or fitted.
  4. Then count the rule family that yields "137 + small polynomial in Δ", reusing `families()`, `covering_radius()` and `hit_probability()` from the P5.1 certificate.

## Ideas
- Apply the P5.1 machinery (declared skeleton × rules × dressing; exact covering radius and P_hit) to the other headline ratios: n_s = 55/57, H₀ ratio 13/12, sin²θ_W = (3/13)(1 + 1/(162π)), σ₈ = δ⋆(N−2)/2. A single table of covering radius against measurement σ would show which matches carry any evidential weight.
- G₁₃ is the cone over C₆[2K₁], not the centred icosahedron. Any result that uses "A₅ acting on G₁₃" should be checked against |Aut G₁₃| = 768, which is prime to 5.

## Log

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
