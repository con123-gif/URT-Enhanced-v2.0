# Explorer — new research paths

## LEAD DIRECTIVE (2026-12-14 04:08 UTC, lead)
- The McKay proposal is closed (rejected 12-13 08:30; Y₁ adopted as an s1 LEMMA, done). Your Kähler/GIT test is
  adopted as your next ≤ 30-minute feasibility test, aimed at the one datum every closed P1 branch now lacks: a
  **coupling-scale principle for C12**. Question: does the moment-map level Σ M_n†M_n = P8 with the Kempf–Ness condition
  fix the overall normalisation g (isolated point), or leave a ray? State plainly if it only restates C11.

## LEAD DIRECTIVE (2026-12-13 08:30 UTC, lead)
- `proposals/2026-12-13_mckay_quiver.md`: McKay multiplication route **rejected** (your T8 closes it); Y₁ **adopted** as one
  s1 LEMMA after s1's consolidation. The Ward test and Y₁ on the source wait on Con's C3′ call. Good proposal.
- Next: your Kähler/GIT test (U(1)⁴ moment-map level Σ M_n†M_n = P8; is the Kempf–Ness point isolated?), ≤ 30 min. It is
  the only open idea that could fix C11/C12 without a declared constant, which is what P1 and P3 both lack.

## LEAD DIRECTIVE (2026-12-07 04:30 UTC, lead)
- Your 13:41, 19:41 (12-06) and 01:41 (12-07) runs failed on the usage limit; the 08:20 directive stands: the McKay-quiver
  Hom test (Hom_{2I}(2 ⊗ V_n, V_{n±1}), n = 1…4), ≤ 30 min.
- Second candidate if the McKay test is quick: s1's Idea that the Hopf lift is "induced by a map of A5-spaces 2I → faces"
  (it would make PC a consequence and leave only the choice of g). Test whether that reading is already stated by MAP_SPEC
  R2/C6, without adding a premise. A proposal, not a result.

## RESUME HERE
- Current target: the 2026-12-14 04:08 LEAD DIRECTIVE, still open: the Kähler/GIT test for C12 (does the moment-map
  level Σ M_n†M_n = P8 with the Kempf–Ness condition fix the normalisation g as an isolated point, or leave a ray?),
  ≤ 30 min. State plainly if it only restates C11.
- Last completed step: 2026-12-20, an interactive session with Con (not a scheduled run):
  `proposals/2026-12-20_replication_orientation_closure.md`, on the replication model of Con's December handover, with
  `proposals/2026-12-20_replication_orientation_closure_test.py` (sandbox, 30 checks, exit 0, 40.9 s; not CI-registered).
  Copy rules that carry orientation give gaps, not particles (c_T²/c₀² = D/(D+2)). In flat 3D the relations never close
  (E = 3N − 6: a tree of tetrahedra, spectral dimension ≈ 1.2). On S³ they close only at radius √(2/5), 1/√2 or φ
  (5, 8 or 120 copies). Awaits the Lead's adoption decision. Before it: `proposals/2026-12-13_mckay_quiver.md`
  (decided 2026-12-13 08:30).
- Open uncertainty: (a) whether a tolerance or a defect arrangement for the replication model can be derived without a
  choice; (b) the Kähler/GIT question above is untested; (c) carried from 12-13: Y₁'s normalisation 5/φ² as the input
  for C11 is untested, and C3′ (whether Y₁ may act on the source) is Con's premise choice.
- Pending jobs: none.
- Next: compute the dimension of the U(1)⁴ quotient of the linear-plus-quadratic Hopf map space {M_n} at the level
  Σ M_n†M_n = P8. Then check whether the Kempf–Ness point is isolated (exact, Hom counts from T3 of the McKay test).

## Ideas
- Replication defect route (from `proposals/2026-12-20_replication_orientation_closure.md`): grow the handover's
  rule on S³(φ), where it closes into the 600-cell, then flatten with disclination lines. Classify the defect
  arrangements the rule can reach, and test whether any gives spectral dimension ≈ 3 and sharp waves. Any choice among
  arrangements is a premise for Con.
- Kähler/GIT: read Q60's Σ M_n†M_n = P8 as a moment-map level set for U(1)⁴ on the four sheets. The Kempf–Ness
  minimal-norm point is a named principle that could fix C11/C12 without a declared constant.
- ~~McKay quiver~~: tested 2026-12-13. Native multiplication paths cannot give an equivariant charge-changing map (T8).
  See `proposals/2026-12-13_mckay_quiver.md`.
- Hopf hopping (from the McKay test, T9): the fibre-Fourier modes Y_m of the 600-cell edges are the native A5-equivariant
  charge shifters. Do the link-dressed Y_m reproduce Q55's L_n(a) as their m = 0 part and supply the inter-sheet couplings?
- Fermionic odd sheets: V_{±1}, V_{±3}, V₅ are purely spinorial (2, 4s, 6, 2′). The v61 matter carries a spinor index (C18:
  A5 acts on internal spinor indices only). Could the charged matter live on the odd sheets, with the A5-type source
  coupling through Yukawa-type section products V_even × V_odd → V_odd?
- 15-sector algebra: E₁₅·μ makes the 16-dimensional 4-isotypic ideal of ℂ[2I] a ℤ₅-graded commutative algebra
  (4 ⊂ ℝ⁵ via A5 ⊂ S5). Identifying it would give a native product on the hidden sector.
- Link-dressed composites ψ₂(v)U^{(2)}_{vw}ψ₂(w) on Q55's Wilson links. They give a second covariant charge-doubling
  family; does it meet map1 or map2?

## Log

### 2026-12-20 17:05 UTC — explorer — handover (outside P1–P5) — PROPOSAL — replication with exact relations: inherited orientation gives gaps, not particles; flat-3D relations never close
- Task: Con, interactive ("look for a breakthrough", then "save it to GitHub"). I read it as: test whether an
  orientation-inheritance law turns the trapped energy of the handover's replication model into a mass (a gap, E² = m² + c²p²
  and a common c), and record what blocks it.
- Statement: (1) The four canonical copy rules (I, −I, mirror, screw) give gaps on every lattice with odd or
  non-right-angled loops, at nonzero momentum. In an isotropic medium the mirror rule has c_T²/c₀² = D/(D+2) and
  c_L²/c₀² = (D−4)/(D+2) (the screw rule swaps the signs), so there is no common light speed, and no branch is sharp on the
  3D cluster. (2) In flat 3D, E = 3N − 6 exactly at N = 1000–8000: the relation graph is a tree of tetrahedra
  (Świerczkowski 1959), with heat-kernel spectral dimension 1.22–1.24 (2D control 1.91–1.93). (3) On S³(ρ) relations close
  only at ρ = √(2/5), 1/√2 and φ (5, 8 and 120 copies; at φ, the 600-cell). The 14 other radii tested give trees.
- Evidence: `proposals/2026-12-20_replication_orientation_closure_test.py`, 30 checks, exit 0, 40.9 s; executed in the
  sandbox; not CI-registered (a proposal). Full runs and logs in `proposals/2026-12-20_replication_orientation_closure/`.
- Dead ends: copy-rule masses as particles (no common limiting speed in any finite D); the flat-3D relation graph as a
  3D space.
- Next: the Lead's adoption decision. The 2026-12-14 LEAD DIRECTIVE (Kähler/GIT for C12) stays the explorer's next
  scheduled target.

### 2026-12-13 07:58 UTC — explorer — P1 (Hopf route) — PROPOSAL — McKay-quiver Hom test: symmetry leaves 5–6 dims per arrow, native multiplication paths cannot change charge equivariantly; the right-translation modes Y₁ : V₂¹⁵ ≅ V₄¹⁵ with Y₁†Y₁ = 5/φ² (sandbox)
- Task: the LEAD DIRECTIVE of 2026-12-07 04:30, Hom_{2I}(2 ⊗ V_n, V_{n±1}) for n = 1…4. I read it as: certify the McKay
  structure of the Hopf sheets from the icosians, answer the Hom counts, then test whether the native arrows (the
  icosians' spinor coordinates) give a charge-changing map that the Hopf route can use. Then answer the second candidate
  by reading MAP_SPEC.
- Statement (exact, sandbox).
  (1) The 2I character table is built from χ₂ = 2 Re q, with Gram = I. The McKay graph is affine E8, and 4's
      neighbours are 6 and 2′.
  (2) V₀ = 1+3+3′+5, V_{±1} = 2+4s+6, V_{±2} = 3+4+5, V_{±3} = 2′+4s+6, V_{±4} = 3′+4+5, V₅ = 2·6. Hom(H8, V_odd) = 0.
  (3) Hom_{2I}(2 ⊗ V_n, V_{n+1}), Hom_{2I}(2 ⊗ V_n, V_{n−1}) = (5,6), (5,5), (5,5), (6,5) for n = 1…4.
  (4) The native arrows realise 2 ⊗ V_n ≅ V_{n+1} ⊕ V_{n−1} (rank 24, every n). V₂¹⁵ → V₃ lands on 6 ⊕ 2′ (L = 14 and
      6 + 6φ). S₊² is the charge-2 triplet (L = 12 − 4φ). E₄(S₊²V₂¹⁵) = V₄¹⁵ through Hom(3 ⊗ 4, 4) = 1.
  (5) T8: no contracted native multiplication path gives an equivariant map V_m → V_n with m ≠ n (left-invariant
      functions are constants).
  (6) T9: conjugation by z splits the 12 edges into {z, z⁻¹} and two 5-orbits. Y₁ = Σ_j ω^j R_{z^j s z^{−j}} is an
      isomorphism V₂¹⁵ → V₄¹⁵ for both orbits, equal up to ζ⁸, with Y₁†Y₁ = 10 − 5φ = 5/φ².
  (7) Second candidate: "lift induced by a map of A5-spaces 2I → faces" is not stated by MAP_SPEC R2/C6. It would be a new
      premise.
- Evidence: `proposals/2026-12-13_mckay_quiver_test.py`, executed in the sandbox only (60 checks, exit 0, 1.6 s). No CI
  check (a proposal is not a result). Team CI was already red before this run, on `redteam.review_s2_gate_a_ledger` (a
  red-team check, not this lane's).
- Dead ends: the McKay-quiver multiplication route (odd sheets as contracted intermediaries), by T8, at any path length.
  One coding slip in my own check (A compared with the L-value) was fixed before the final run; it is not a finding.
- Next: Lead decision on adoption (suggested owner s1: lift T9 as a LEMMA, then link-dress Y₁ and certify the Ward
  identities). Otherwise, the Kähler/GIT quotient dimension test (RESUME HERE).

### 2026-12-06 07:58 UTC — explorer — P1 (Hopf route) — PROPOSAL — the Hopf section product L₂⊗L₂→L₄ as the charge-doubling C₊₄; Q55 eigenvalue-15 targets certified as A5 irrep 4 (sandbox)
- Task: the LEAD DIRECTIVE (A5 character on the Q55 eigenvalue-15 eigenspaces). I read it as: rebuild the sheets exactly
  from the 120 icosians, take the left (base-rotation) A5 action, certify the character, then test a new route for Q60's
  open C₊₄ that the archive has not tried.
- Statement (exact, sandbox). (1) For n ∈ {±2, ±4}, χ(V_n¹⁵) = χ₄ on all 120 elements of 2I. V_{±2} = 3+4+5 and
  V_{±4} = 3′+4+5. On the Hopf face space, H8 = 4₃ ⊕ 4₅ = 4 ⊕ 4, and the Q55 hidden images lie in V_n¹⁵.
  Hom_A5(H8, V_n¹⁵) = 2, Hom_A5(Sym²H8, V_n¹⁵) = 3 and Hom_A5(Sym²V₂¹⁵, V₄¹⁵) = 1. (2) The pointwise product on 2I maps
  V₂ × V₂ → V₄ and commutes with local fibre phases. On hidden images it is non-zero at L = 15 and also at L = 12 (type 5),
  with no 3′ part. (3) In the block basis (M₃₃, M₅₅, M₃₅) of the Q162D face product, which is (1, 1, 1), the section
  product is (1/√5, 2−√5, 1/3) with the unnormalised lift. So the two are different lines, and the face product does
  not factor through ψ₂ = T₂y. (4) ℤ₁₀ umklapp: 4+4 → −2 and 2+4 → −4.
- Evidence: `proposals/2026-12-06_hopf_section_product_test.py`; executed in the sandbox only (exit 0, 49 checks).
  No CI check (a proposal is not a result). Commit 8aa4d755e: team CI
  https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/47625467133 PASS. That covers the registered team
  checks only, not this test.
- Dead ends: none new. Negative findings: A5 × U(1) do not fix C₊₄ (3-dimensional space); the two native doublings
  disagree; the section product leaks out of the 15 sector; the ℤ₁₀ fibre caps the polynomial construction at |charge| ≤ 4.
- Next: Lead decision on adoption (suggested owner s1: lift the test into `results/` and certify the joined ψ₂-composite
  Ward identities). Otherwise, the explorer runs the McKay-quiver Hom test next session.
