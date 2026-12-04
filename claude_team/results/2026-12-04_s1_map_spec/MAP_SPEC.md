# MAP_SPEC — the §5 charged map as a finite, graded constraint system (P1.1)

Lane s1 · 2026-12-04 · deliverable of P1 acceptance item 1 (`claude_team/PROGRAMME.md`). Certified parts are produced by
`certificate.py` in this folder (check `s1.map_spec`), which was executed in the sandbox (exit 0, about 30 s). Everything
else here is either quoted from a named source file or argued in the text and labelled as such. No gate is closed,
no physical identification is made, and δ⋆, δ_cl and Δ are untouched.

## 0. The object

RESEARCH_STATE §5 (verbatim): *a source-preserving, U(1)- and A5-equivariant map from the 64-history source
(H64 = H₁₃ ⊕ H₅₁; hidden 4₃ ⊕ 4₅ via U_h) to the charged matter of the archived v61 Wilson operator (192 states,
Q96 registry, 48 sites, 528 links), with fixed normalisation, keeping both Ward orders (seagulls, source rotation,
Schur relaxation), and producing a gauge-invariant pole with a residue.*

`cathedral_engine.interfaces.require("h64_to_v61_charged_map")` raises `UnresolvedInterface`. That is still true after
this result.

## 1. Fixed data (named native operators, and where each is built)

| Symbol | Object | Built by | Status here |
|---|---|---|---|
| P3, P5, Ph | 4₃, 4₅ and hidden projectors on the 20 icosahedron faces, P3 = Ph(5−L)/2, P5 = Ph(L−3)/2 | `cathedral_engine.geometry.icosahedron()` | rebuilt, A1 |
| I_h, A5 | the 120 symmetries and 60 rotations, as face permutations | `geometry.ih_symmetries()` | rebuilt, A2–A4 |
| C | central inversion; on H8 it is −P3 + P5, so hidden parity R = P3 − P5 = −C | `geometry.ih_symmetries()` | rebuilt, A4 |
| M, U_h | 64×20 hemisphere/face matrix; U_h = M Ph/√2 maps H8 isometrically onto im P8 ⊂ ℂ⁶⁴ | `histories.M_matrix()`, `histories.carrier_projectors()` | rebuilt, A5 |
| y | hidden source amplitude, y ∈ H8 = 4₃ ⊕ 4₅, clock-U(1) charge 2 | Q53 Thm C; Q60 charge tensor | definition |
| x | the native all-five source vector | `cathedral_engine.source.exact_source()` (Q81) | not used by linear constraints |
| h(θ) | v61 kernel (1⊗γ₅)(D_W(e^{iθ}) − M), 192×192, 48 sites × 4 spinors, θ ∈ ℝ⁵²⁸ | `research_archive/2026-10-17_original_oct08_source/common_action_work/matter/microscopic_source_currents.py` via `research_archive/cathedral_arf_runner/run_native_source.py` (checks `native.wilson_source`, `native.output_gate`) | **not rebuilt here** |
| Q96 | registry charge, Tr Q² = 32, Tr Q⁴ = 176/9 | RESEARCH_STATE §1–§2; `research_archive/2026-11-14_q96_original_arf_action/` | not rebuilt here |
| T_n, L_n | Hopf face→vertex lifts and 600-cell charge-n Wilson kinetic, n = ±2, ±4 | `research_archive/2026-11-12_q55_hopf_wilson/` | not rebuilt here |
| J, M_n | proper SO(3) face permutation; M_n = T_n J U_h† | `research_archive/2026-11-12_q60_hopf_h64_frame/` | not rebuilt here |

## 2. The unknown and the ansatz classes

**v61 route (the §5 target).** Q53 Theorem A says every A5 or 2I action on the gauge-covariant v61 family by local
covariant symmetries is trivial. By Corollary A, every A5-respecting, U(1)-gauge-covariant join therefore has the form

  J(y, ȳ; ψ̄, ψ; θ) = Σ_α s_α(y, ȳ) · O_α(ψ̄, ψ; θ),

where each s_α is an A5-invariant polynomial in (y, ȳ) and each O_α is a gauge-covariant v61 matter operator.
The **ansatz class** 𝒜(p, q; 𝒪) fixes the bidegree (p, q) of s in (y, ȳ) and a finite matter-operator space 𝒪.
Examples of 𝒪 are site-uniform insertions ψ̄_x Γ ψ_x with Γ in the 16-dimensional Clifford algebra, link-dressed
nearest-neighbour bilinears, and pairing operators ψ_xᵀ Γ ψ_x. The unknown is the finite coefficient tensor

  c ∈ Pol^{p,q}(H8)^{A5} ⊗ 𝒪.

**Hopf route (Q55/Q60).** Here the target sheets V_n carry an A5 action. The unknown is an A5-equivariant map
C_n : Pol^{p,q}(H8) → V_n with 2(p − q) = n. The §5 sentence names v61, but Q55's RESUME HERE asks for the Hopf carrier
instead. Both routes are specified below, because only constraint C2 differs between them.

## 3. Constraints

Type is stated for a fixed ansatz class, as a function of the unknown c. **L** means linear: the solution set is a
subspace. **NL** means nonlinear. "Certified" names the part of `certificate.py` that executes it.

| Id | Constraint | Source | Type | Certified |
|---|---|---|---|---|
| C1 | A5 invariance of the source factor: s(g·y) = s(y) for all g ∈ A5 | Q53 Thm A, Cor A (`research_archive/2026-11-12_gate_b_v61_internal_symmetry/`) | L | B1, B2: dimension of every class with p+q ≤ 4 |
| C2 | v61: A5 acts trivially on the matter, so it puts no A5 condition on O. Hopf: A5-equivariance into V_n | Q53 Thm A; Q4 (`research_archive/2026-11-11_q4_native_matter_map/`); Q55 | structural (v61) / L (Hopf) | C2 (Hopf, conditional on the target type) |
| C3 | U(1) charge matching: charge(s) + charge(O) = 0 with charge(s) = 2(p − q) | Q53 Thm C; `research_archive/2026-11-13_q60_charge_tensor_ward/` | L (selects graded pieces) | C1 table |
| C3′ | Charge-unit identification between the clock U(1) (y has charge 2) and the v61 link U(1) (ψ has charge 1) / Q96 | none found in the files read (Q53, Q55, Q60, Q60 charge tensor, RESEARCH_STATE §5) | **open discrete datum** | — |
| C3″ | Local gauge invariance with a *global* source amplitude: see §4.2 | argued in §4.2 | L, plus a discrete datum k for p ≠ q | argument, not executed |
| C4 | Lattice gauge covariance of O under ψ_x → e^{iλ_x}ψ_x, θ → θ + Bᵀλ | v61 kernel; Q53 "Setting" | L | not executed here (needs h(θ)) |
| C5 | Hermiticity of the joined operator | — | L over ℝ | — |
| C6 | No pure-source term: O ≠ 1, and the native source action S(v, y; Δ) is unchanged | reading of "source-preserving" (R2) | L (restricts 𝒜) | — |
| C7 | First-order Ward identity on the joined operator | RESEARCH_STATE §5; `native.wilson_source` | implied by C4 (§4.1) | proof in §4.1 |
| C8 | Second-order Ward identity (seagull/contact); free-sheet seagull coefficients n² = 4, 4, 16, 16 | Q60 charge tensor | implied by C4 (§4.1); coefficients fixed | proof in §4.1 |
| C9 | Source-rotation Ward identity: invariance under y → e^{2iα}y with the matching matter rotation | RESEARCH_STATE §5 | equivalent to C3 | — |
| C10 | Schur relaxation: after integrating out the source sector, the Schur complement h − B G_s B† keeps gauge covariance and both Ward orders | contact list in `research_archive/2026-11-10_urt_arf_forward/new_gate/URT_WINDING_WARD_CLOCK_THEOREM_2026_11_10.md` (l. 71); Q55 RESUME HERE | equals C4 for a source-function join (B = 0); **NL (quadratic in B)** for an off-diagonal (Yukawa-type) join | — |
| C11 | Source preservation as an isometry (reading R1): Σ_n M_n†M_n = P8 (Q60), or the partial-isometry normalisation K = K₀/√60 (Q53 Thm B) | Q60 frame; Q53 | **NL (quadratic)** | — |
| C12 | Fixed normalisation of the overall coupling, set by a native principle rather than chosen | RESEARCH_STATE §5 | **NL** | — |
| C13 | Gauge-invariant pole with a non-zero gauge-invariant residue in the joined propagator | RESEARCH_STATE §5; Gate C (`native.output_gate`: residue `unselected`) | **NL (spectral)** | — |
| C14 | Only if a Δ-linear α term is wanted: the join must be R-odd, hence inversion-odd (Q53 Thm C). Either it respects inversion and gives no first-order Δ-linear term, or it violates parity with one unfixed constant g | Q53 Thm C, Thm D addendum; `research_archive/2026-11-11_hidden_parity/` | L (parity grading) + one free modulus | B1/B2 parity splits |
| C15 | Target facts, not constraints on c: Wilson-sea Ward identities hold; Tr Q² = 32; site Schur kernel 4×4; link Hessian rank 481, gauge nullity 47 | RESEARCH_STATE §2 (l. 183), §5 | data check | not rebuilt here |
| C16 | The 7 November action has no vertex-to-edge charged coupling, so c is new data and is not read off that action | RESEARCH_STATE §5 | structural | — |
| C17 | The 24-clock cannot carry the A5 repair by itself | RESEARCH_STATE §5 (l. 288); no certificate file located by search | recorded | not re-certified |
| C18 | No action on lattice sites or links: 𝒪 acts on internal (spinor/registry) indices only | Q4; Q53 Thm A step 1 | L (restricts 𝒪) | — |

**Two readings of "source-preserving"** are recorded. R1: isometric on the hidden source (Q60 sense; C11).
R2: the join leaves the native source action unchanged (C6). Both are imposed. If Con means only one of them, drop the other.

## 4. Structural facts used by the table

### 4.1 Both Ward orders are implied by gauge covariance (proof)

Let 𝔈(θ; c) be the sea energy, or any spectral functional, of h(θ) + J_c(θ). Let B be the 48×528 site–link incidence.
Suppose that for every λ ∈ ℝ⁴⁸ a site-diagonal unitary G_λ satisfies G_λ (h + J_c)(θ) G_λ† = (h + J_c)(θ + Bᵀλ). This is C4.
Spectral functionals are unitarily invariant, so 𝔈(θ + Bᵀλ; c) = 𝔈(θ; c) for all λ and θ. Differentiating in λ at λ = 0
gives B ∇_θ𝔈 = 0, the first-order Ward identity. Differentiating that identity once more in θ gives B ∇²_θ𝔈 = 0, the
second-order (contact/seagull) identity. Both hold for every c in the C4 solution space. So for a fixed ansatz class
they add **no equation** beyond the linear C4. What stays nonlinear is C10 (off-diagonal joins only), C11, C12 and C13. ∎

Scope: the proof holds y fixed under gauge transformations. That is exactly the case k = 0 of §4.2, which covers every
neutral class. For a charged class with k ≠ 0, the same argument applies to the joint (y, ψ) system with y transformed
by its character. 𝔈 must then be read as a functional of y and θ together.

### 4.2 Charged classes on the v61 route need a declared localisation of the source (argument, not executed)

The v61 gauge group is the torus U(1)⁴⁸ of site phases. Its continuous characters are λ ↦ e^{iΣ_x k_x λ_x} with k ∈ ℤ⁴⁸.
The hidden amplitude y is a single global vector, not a site field. If the join is invariant under the *local* group,
y can transform only by such a character. Call its charge vector k. The global part (constant λ) must reproduce y's
charge, so Σ_x k_x = 2 in units of C3′.

- If k = 0, every O_α must be locally neutral. The clock U(1) then forces s_α to be neutral, so **p = q**.
- If p ≠ q, the matter operator O_α must carry the site-charge vector −(p − q)k. That is only possible once a k ≠ 0
  with integer entries summing to 2 has been chosen. No such k is constant across the 48 sites, because 2/48 ∉ ℤ.
  So no group of lattice symmetries that acts transitively on the sites leaves k invariant.

Consequence: on the v61 route, every charged class (p ≠ q) requires either a declared site localisation k (a new
choice, of the kind the programme's method excludes), or a promotion of y to a site field (a new premise), or a U(1)
that is global only. The neutral classes p = q need none of these. Whether the v61 symmetry group is site-transitive
was **not** checked here. The argument does not use it except in the last sentence of the second bullet.

## 5. Linear solution spaces of the source factor (certified, `certificate.py` Parts B–C)

Pol^{p,q}(H8)^{A5} means A5-invariant polynomials of bidegree (p, q) in (y, ȳ), y ∈ H8 = 4₃ ⊕ 4₅. They are counted
exactly by the character formula and, independently, by exact nullspaces for p + q ≤ 3 and for (2, 2). The split is by
inversion parity. R-parity on bidegree (p, q) is (−1)^{p+q} times inversion parity.

| charge 2(p−q) | classes: dim [inversion-even, odd] |
|---|---|
| 0 | (0,0): 1 [1,0] · (1,1): 4 [2,2] · (2,2): 29 [17,12] |
| ±2 | (1,0): **0** · (2,1): 6 [3,3] |
| ±4 | (2,0): 3 [2,1] · (3,1): 20 [10,10] |
| ±6 | (3,0): 4 [2,2] |
| ±8 | (4,0): 11 [7,4] |

The v61 route needs W = 1 (Q53). The Hopf route needs W = the A5 type of the target. The full table of m_W(p, q) for
W ∈ {1, 3, 3′, 4, 5} and p + q ≤ 4 is printed by the certificate.

## 6. What P1.2 and P1.3 must do with this

- **P1.2 (next).** The smallest class not excluded is the neutral class (1,1). Its source factor is 4-dimensional:
  P3, P5 (inversion-even) and K₀, K₀ᵀ (inversion-odd). Its matter factor is the space of site-uniform internal insertions
  Γ allowed by C4, C5 and C18 together with the v61 lattice symmetries. That needs h(θ) rebuilt from the archived
  original (C4 is not executed here). Deliver the exact dimension and basis of c.
- **Hopf-route P1.2.** Rebuild the Q55 sheets and certify the A5 type of each eigenvalue-15 target. Then
  Hom_A5(Pol^{p,q}, target) is read off §5. If the target is the 4, the counts are 2, 2, 3, 3 for n = +2, −2, +4, −4.
  That would answer Q60's RESUME question (a non-zero A5-equivariant C₊₄ : Sym²H8 → 4 exists, in a 3-dimensional space).
- **P1.3.** Impose C10–C13 on those spaces and classify the result.
