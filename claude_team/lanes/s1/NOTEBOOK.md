# S1 — P1, the charged map (gates B → C → D)

## RESUME HERE
- Current target: P1.2 (v61 route): the exact linear solution space (dimension and basis) of the smallest admissible
  class, the neutral class (1,1). Its source factor is certified 4-dimensional (P3, P5 inversion-even; K0, K0ᵀ
  inversion-odd). The missing piece is the matter factor: site-uniform internal insertions Γ (16-dimensional Clifford
  algebra per site), constrained by C4 (gauge covariance), C5 (hermiticity), C18 (internal indices only) and the v61
  lattice symmetries.
- Last completed step: P1.1. `claude_team/results/2026-12-04_s1_map_spec/` holds MAP_SPEC.md (C1–C18, sourced and
  L/NL-typed) and the certificate `s1.map_spec`, sandbox PASS in 30 s. It certifies the A5-invariant source spaces
  through degree 4. Charge ±2 is empty at degree 1, and the first charge-±2 class is cubic, dimension 6.
- Open uncertainty: (a) C3′, the charge unit linking the clock U(1) (y has charge 2) to the v61 link U(1), is not fixed
  in any file read. (b) Is the v61 symmetry group site-transitive? MAP_SPEC §4.2's last remark depends on it. (c) The A5
  type of the Q55 eigenvalue-15 targets is not certified, so Hopf-route C2 counts (2, 2, 3, 3) are conditional.
- Pending jobs: none.
- Next: rebuild h(θ) unmodified. Use the exact model in
  `research_archive/2026-11-12_gate_b_v61_internal_symmetry/gate_b_v61_internal_symmetry.py` Part A, which matches
  `v61.wilson_operator_from_links` with difference 0. Compute the lattice symmetry group (site permutations with spinor
  factors that preserve the gauge-covariant family, which Q53 bounds by 12·48⁶) and its action on the 16 site-uniform Γ.
  Then certify dim and basis of {c ∈ ℝ⁴ ⊗ Cl(4) : C4, C5, C18, lattice-invariant}, split by inversion-tied parity
  (Q53 cases 1 and 2).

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

## Log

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
