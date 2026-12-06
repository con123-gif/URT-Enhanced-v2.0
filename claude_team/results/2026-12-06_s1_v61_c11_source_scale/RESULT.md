# C11 (MAP_SPEC reading R1) does not fix C12 for source-function joins on the v61 route: the Q60 frame reading is unsatisfiable, the Q53 reading normalises only the source basis, and on the native normalised source domain the post-C13 R-even (1,1) couplings form an open, unbounded 8-dimensional set

- Problem: P1.3 (P1.3f: C12 through C11 on the surviving post-C13 family; RESUME HERE of 13:20 and the LEAD DIRECTIVE of 08:20)
- Lane: s1
- Type: OBSTRUCTION
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-06 (exit 0, 42 checks, 7.7 s); `team_ci.py run --only s1.v61_c11_source_scale`: pass (7.64 s); team CI run 47678347798 on 1fceac0: ✅ PASS (10.56 s)
- Check: `s1.v61_c11_source_scale`

## Setting

A **source-function join** on the v61 route is MAP_SPEC §2's form J_d(y) = Σ_α s_α(y) Δ_α(d). Here s_α ∈ Pol^{p,q}(H8)^{A5} is homogeneous,
Δ_α(d) = Σ_c d_{α,c} X_c is linear in the couplings d, and the joined operator is X(c₀) + J_d(y) (no off-diagonal block, B = 0).
P1.3's class is (1,1), R-even: s₃ = ȳP₃y, s₅ = ȳP₅y, and the X_c are the five Wilson pieces (MASS, K_s, W_s, K_t, W_t) at flat
links. "Post-C13" means δκ_t,α = δr_t,α (P1.3a Cor. 1). c₀ is the archived v61 point, with margins a₀ = 1 − M and M₀ = M
(M = v61's M_EXACT, frozen). C11 is MAP_SPEC's "source preservation as an isometry (reading R1): Σ_n M_n†M_n = P8 (Q60),
or the partial-isometry normalisation K = K₀/√60 (Q53 Thm B)". C12 is "fixed normalisation of the overall coupling, set
by a native principle rather than chosen".

## Statement

**(1) Dilation and image (executed).** For t > 0, s(ty) = t^{p+q}s(y), so J_d(ty) = J_{t^{p+q}d}(y). For (1,1) this holds
exactly for all four A5-invariant forms (P₃, P₅, X = K + Kᵀ, iY), at 4 test sources × 4 complex λ (s(λy) = |λ|²s(y)). The
R-even image y ↦ (s₃, s₅) is the whole closed quadrant. Every (1,1) image point obeys the Gram-cone bound sX² + sY² ≤ 4s₃s₅.
The A5-commutant map A = P₃/2 + P₅/3 sends (s₃, s₅, sX, sY) to (s₃/4, s₅/9, sX/6, sY/6). So no condition on the image set
over all sources can tell d₃ from 4d₃, or d₅ from 9d₅.

**(2) Lemma: every MAP_SPEC constraint except C11 is blind to the coupling scale (proved in the text; its ingredients are
executed in (1)).** Consider couplings d constrained by any family of
- (E) equations that are linear and homogeneous in d, or real-analytic in (y, d) and required on a set of sources with
  non-empty interior, and
- (I) strict, continuous inequalities required either at every source of a cone, or at every source of a compact domain
  on which c₀ satisfies them.

Then the set of admissible d has no isolated point, except possibly d = 0 when the equations leave only 0. For a
source-function join, MAP_SPEC's C1, C3, C3″, C4, C5, C6, C9, C14 and C18 are linear and homogeneous. C7 and C8 follow from
C4 (MAP_SPEC §4.1), and C10 = C4 at B = 0. C13 in the reading of P1.3a–c (single pole on an open source set) is type E. The
OS/RP and chamber conditions of P1.3a, P1.3d and P1.3e are type I. C15–C17 are data, not constraints. **So no combination of
the MAP_SPEC constraints other than C11 fixes C12 for a source-function join.**

**(3) C11 itself, in each R1 reading (executed).**
- (a) *Q60 frame identity on the linear part.* J(εy) = ε²J(y), so the linear part of every source-function join is 0
  (symbolic, generic quadratic forms). Σ_n M_n†M_n = P8 then reads 0 = P8, and P8 has rank 8 (rebuilt). **C11-Q60 is
  unsatisfiable by every source-function join.** Its pointwise form N(J(y)) = ‖y‖ fails at every y ≠ 0, for every d
  (including d = 0): homogeneity of degree 2 against degree 1.
- (b) *Q53 normalisation.* K₀ was rebuilt from the 8 A5-orbitals on face pairs. The cross parts P₅AP₃ span one dimension, and
  the primitive integer K₀ has K₀ᵀK₀ = 60P₃ and K₀K₀ᵀ = 60P₅ (Q53's c = 60 re-derived). K = K₀/√60 is a partial isometry with
  K² = 0 and X² = Ph. So every basis form obeys |s_α(y)| ≤ ‖Ph y‖². This fixes the units of the **source basis**. It is a
  statement about the s_α and contains no equation on d.
- (c) *Q53 plus the native normalised source domain.* U_h = MPh/√2 is an isometry on H8 (Ph MᵀM Ph = 2Ph, exact), so a
  normalised history h gives ‖y‖ = ‖P8h‖ ≤ 1, and (s₃, s₅) runs over the triangle s₃ + s₅ ≤ 1. The coupling d is now a
  number, but the post-C13 R-even (1,1) admissible set (P1.3d's O ∩ S_finite at every source of the domain, plus P1.3a's
  chamber μ_j > 0) is

  𝒦₁ = {δκ_t,α = δr_t,α ; a₀ + δa_α > 0 ; M₀ + δr_t,α − δa_α > 0 ; a₀ + δa_α + 2j(R + δr_s,α) > 0 (j = 1, 2, 3) ; α = 3, 5},

  with δa = δm − 3δr_s and R = v61's R_EXACT. 𝒦₁ is open in the 8-dimensional C13 subspace. It contains every corner of the
  box |z| ≤ ρ = min(a₀/4, M₀/5)/2 ≈ 0.0261 (256 corners × 3 triangle vertices; affine in both, so the corners suffice), and
  the ray d₃ = d₅ = t(1, 0, 0, 1, 1) for t up to 10¹² (a grows, M is unchanged). It leaves the C13 subspace at a 10⁻⁹
  perturbation. At 3 points of 𝒦₁, the native p = 0 ring of the joined archived operator is exactly a − αT₆ − βT₆⁻¹ with one
  finite pole (Hankel test, both γ₀ sectors). **No coupling is isolated, so C12 is not fixed.**
- (d) *The isometry readings that do name the source scale are not native.* In any inner-product norm:
  graded ‖J(y)‖ = κ‖y‖² for all y ⟺ ‖Δ₃‖² = ‖Δ₅‖² = ⟨Δ₃, Δ₅⟩ = κ² ⟺ Δ₃ = Δ₅ with ‖Δ₃‖ = κ. Moment-map isometry
  ‖s₃Δ₃ + s₅Δ₅‖² = ν(s₃² + s₅²) ⟺ ‖Δ₃‖² = ‖Δ₅‖² = ν and Δ₃ ⊥ Δ₅. Jointly they admit no solution with ν > 0, and with ν free
  only the zero join (symbolic). Each sets a scale only through a declared norm and a declared constant. At flat links the
  HS Gram matrix of the post-C13 operator directions (1, W_s, K_t + W_t) is diag(192, 576, 24) (exact). So κ = 1 means a mass
  shift δa = 1/√192 in the HS norm, but δa = 1 in the operator norm or the normalised trace.

**(4) Side fact (exact).** K_s = 0 identically at flat links on the archived N_s = 2 lattice: the forward and backward
spatial hops reach the same site with opposite signs. P1.3a Cor. 3's "δκ_s is invisible to every flat-link spectral
functional" holds because the operator itself vanishes there.

**Corollary (dichotomy; argued from the executed facts and cited archive results).** C11 in its Q60 form fixes a scale only
for a join whose source map has a non-zero linear part. For B = gB₀ with Σ B₀†B₀ = βP8, the identity gives g²β = 1. On
v61, every A5-equivariant linear source map into A5-trivial matter vanishes: H8 has no A5-invariant vector (Σ_{g∈A5}
tr(Ph Π_g) = 0, executed; Q53 Thm A). So on the v61 route C12 needs a premise outside MAP_SPEC, for example an extremal
principle, a pinned native source value, or a declared matter norm. On the Hopf route the linear sheets satisfy Q60's frame
identity M†M = P8 (Q60 Theorem; Q55: the face → charge-n map "has fixed normalisation"). That is where C11 can carry a scale.

## Proof / construction

- (1) `certificate.py` Parts A–B. P₃, P₅ and Ph come from `cathedral_engine.geometry.icosahedron()`. The 60 rotations act on
  faces through `a5_rotations()`. The orbitals are A5-orbits on ordered face pairs. The forms are evaluated exactly over
  ℚ(i). Onto the quadrant: s₃(αu + βv) = α²s₃(u) and s₅ = β²s₅(v), with u ∈ 4₃, v ∈ 4₅ and no cross term. Gram-cone bound:
  with K a partial isometry, sX + i·(−sY) = 2⟨v, Ku⟩, so |·|² ≤ 4‖u‖²‖v‖² (Cauchy–Schwarz). Onto the whole PSD cone holds
  because dim 4 ≥ 2, so any 2 × 2 Gram matrix is realised. This last step is argued, not executed.
- (2) For type E: a linear homogeneous solution set is a subspace. For an analytic identity Φ(c₀ + J_d(y)) = 0 on a set with
  interior, the identity theorem extends it to all y. Then J_{td}(y) = J_d(t^{1/(p+q)}y) shows that td is a solution
  whenever d is. So the type-E set 𝒞 is a cone. For type I on a cone D, the same substitution keeps D, so the set is a cone.
  For type I on a compact D, Ψ is uniformly continuous on D × (a neighbourhood of d), so the set is open and contains 0. A
  relatively open subset of a cone that contains d ≠ 0 also contains (1 ± ε)d for small ε, so d is not isolated. The
  typing of each MAP_SPEC constraint is MAP_SPEC §3–§4 as recorded there; none of them is re-typed here.
- (3a) Symbolic in sympy with two generic symmetric 8 × 8 forms. P8 is from `cathedral_engine.histories.carrier_projectors()`.
  Pointwise: n = r and 4n = 2r force n = r = 0.
- (3b) Exact sympy over ℚ. K₀ is made primitive (lcm of denominators, then gcd of entries). X² = K₀K₀ᵀ + K₀ᵀK₀ = 60Ph
  because K₀² = 0 (P₃P₅ = 0).
- (3c) P1.3d Part B gives O ∩ S_finite = {κ_t = r_t > 0, 0 < a < r_t}. On S, in_O reduces to this (R_p = c_t²A² ≥ 0). Every
  condition is affine in s for fixed d and affine in d for fixed s. So the triangle's vertices and the box's corners
  suffice, and 𝒦₁ as written is exact. The native operator is rebuilt with P1.3d's rules (Gaussian integers ×16, imported
  v61 lattice), anchored to `wilson_operator_from_links` − M (float, < 10⁻¹³). Its 6 × 6 p = 0 sectors are extracted exactly,
  with an invariance check.
- (3d) Polynomial identities in (s₃, s₅) on the quadrant (non-empty interior) are coefficient identities. Then
  ‖Δ₃ − Δ₅‖² = g₃₃ + g₅₅ − 2g₃₅. The HS Gram is computed as exact integer traces of the ×16 pieces, divided by 256.
- Corollary: the linear-part statement is (3a). The A5-invariant count is the character sum over the 60 face permutations.
  Q60's M†M = P8 and Q55's fixed normalisation are cited, not re-executed.

## Scope (the hypotheses this holds under)

- v61 route, source-function joins only (B = 0). Off-diagonal (Yukawa-type) joins, where C10 is quadratic in B and the
  source map can be linear, are **not** covered. They are exactly where C11-Q60 could fix a scale (Corollary).
- (2) covers constraints of types E and I as typed in MAP_SPEC. A constraint that names a source scale or a target value is
  outside the lemma: a pinned source point with a prescribed operator value, an extremal or variational principle in d, or
  a declared norm with a constant. Such a constraint would be a new premise, and none is in MAP_SPEC.
- (3c) is for the R-even (1,1) class, χ = 1, range ≤ 1, at flat links, with P1.3d's O ∩ S_finite (O as archived) and P1.3a's
  chamber. The tied pieces that survive P1.3e (P-tie e₀γ₅γ₀; ε and T with e₀ = 0) are **not** in 𝒦₁. (2) still applies to
  them, provided their constraints are of type E or I.
- The C11 readings tested are those MAP_SPEC records (Q60 frame, Q53 normalisation), the pointwise isometry, the native
  normalised domain via U_h, and two scale-naming extensions (graded, moment map). Other readings are not covered.
- Hypothesis L and the tie are premises, as in P1.2–P1.3. No fitted or measured inputs. δ⋆, δ_cl, R_EXACT and M_EXACT are
  untouched. No random matrices.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| MAP_SPEC (`claude_team/results/2026-12-04_s1_map_spec/`, `s1.map_spec`) | C11/C12 typing; readings R1/R2; §4.1 Ward orders from C4 | review pending | cited; the constraint typing is used as recorded |
| P1.3d `s1.v61_os_single_pole_clock` | cone K; a neighbourhood of 0 on the bounded domain [0,1]²; "C12 needs a source-scale principle: C11 or a native normalised domain" | review pending | its admissibility criterion and builders are rebuilt here; this result supplies both named candidates |
| P1.4a `s1.hopf_eigen15_a5_type` | Hopf route: C11-R1 as a joint isometry forces C₊₄ = 0 (homogeneity) | review pending | the same homogeneity argument, here for v61 source-function joins |
| Q53 Thm B (`research_archive/2026-11-12_gate_b_v61_internal_symmetry/`) | K₀, c = 60, K = K₀/√60 unique up to sign | archived | re-derived here from A5 orbitals (primitive K₀, c = 60) |
| Q60 (`research_archive/2026-11-12_q60_hopf_h64_frame/`) | stacked linear Hopf frame M†M = P8 | archived | cited; P8 rebuilt (rank-8 projector) |
| Q55 (`research_archive/2026-11-12_hopf_charged_carrier/HOPF_CHARGED_CARRIER_2026_11_12.md` l. 33–34) | the face → charge-n section map is linear, covariant, with fixed normalisation | archived | cited |
| `docs/RESEARCH_STATE.md` §5 l. 281; l. 10 (Q161) and Q161ay | "with fixed normalisation"; Q161 lines list "coupling normalization" as open | shared / archived | read; no derivation of a coupling normalisation found |
| Search: "fixed normalisation", "coupling normali", "source scale", "overall coupling", "frame identity", "dilation" in `docs/RESEARCH_STATE.md`, `RESEARCH_LOG.md`, `research_archive/2026-11-1*/`, `claude_team/**` | | | No prior statement on whether C11 fixes C12 for source-function joins. The "dilation" hits are about time dilation (unrelated). No shared-Queue item taken. |

## What stays open

- **C12 on the v61 route** needs a premise outside MAP_SPEC, named as such: an extremal principle in d (for example
  stationarity of the sea energy at the native source), a pinned native source value with a target, or a declared matter
  norm. Each would be a new premise, not a derivation.
- **Off-diagonal joins on v61.** C11-Q60 can normalise them, but their source map needs an A5 carrier for y (Q4, Q53). That
  is the Hopf sheets, which points C12 to the Hopf route.
- **Hopf route (next).** With the linear sheets T_n normalised by Q60's frame identity, is the scale of the section product
  map1 = E₁₅[(T₂y)(T₂y′)] fixed by inheritance, while the face product map2 has none? Not executed here.
- 𝒦₁ for the tied directions that survive P1.3e. Whether a non-flat-link condition (uncertainty (h)) adds an equation.

## Final comparison (measured values, if any; never used upstream)

None. No measured value enters or is compared.
