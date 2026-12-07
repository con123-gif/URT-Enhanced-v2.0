# The lattice-covariant site-diagonal matter factor of the neutral (1,1) class on v61 is one-dimensional; its R-even part is exactly a source-dependent Wilson-mass shift

- Problem: P1.2 (v61 route, smallest class not excluded: neutral bidegree (1,1), site-diagonal matter)
- Lane: s1
- Type: CLASSIFICATION
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact, for the archived operator and under Hypothesis L below)
- Review: agreed (redteam 2026-12-07, `REVIEW.md`, check `redteam.review_s1_v61_chain`, one review for the s1 v61 chain; nits, no statement change)
- Executed: sandbox 2026-12-04 (exit 0, 106 checks, 4.6 s, stdlib + numpy); `team_ci.py run --only s1.v61_site_matter_factor` pass (4.3 s); team CI: pending
- Check: `s1.v61_site_matter_factor`

## Setting and definitions

h(θ) = (1⊗γ₅)(D_W(e^{iθ}) − M) is the archived v61 Hermitian kernel: 192×192, 48 sites (6 time slices × 2³), 528 links,
built from `Newton_Cathedral_Full_v61.py` (imported, not copied). R_EXACT and M_EXACT are used unmodified, and nothing
is fitted. The on-site block is m·γ₅ with m = 3R + 1 − M = 1275583512663433/10¹⁵ ≠ 0 (exact).

**𝒢 (local covariant (anti)symmetries).** This extends Q53's definition by a sign. 𝒢 is the set of pairs (ρ, ε), where
ρ is a unitary on ℂ¹⁹² that maps site fibres onto site fibres, ε = ±1, and for every θ there is a θ′ with
ρ h(θ) ρ† = ε h(θ′). 𝒢 is a group, and ε is a character of it. Q53's local covariant symmetries are its ε = +1 part,
and gauge transformations lie in it with ε = +1. Spatial inversion has ε = −1, as Q53 Part C showed.

**Hypothesis L (lattice covariance of the join).** The joined family H(θ, y) = h(θ) + Σ_α s_α(y, ȳ) O_α satisfies
ρ H(θ, y) ρ† = ε H(θ′, C^{π(g)} y) for every g = (ρ, ε). Here C is central inversion on the hidden source, and
π : 𝒢 → ℤ₂ is the **tie**: it says which lattice elements also invert the source. The source is otherwise
lattice-blind (Q53 Thm A). Because s_α(Cy) = ±s_α(y), L is the linear condition ρ O_α ρ† = ε(g) χ_α(g) O_α, with
χ_α = (inversion parity of s_α)^π. There are four ties. π = 0 is untied. π_P = [det R = −1] ties the source to spatial
inversion; this is Q53's "join respects inversion" (case 1). π_T = [s₀ = −1] ties it to time reversal. π_P + π_T =
[ε = −1] ties it to every antisymmetry. Here (s₀, R) is the signed permutation that the spinor factor induces on
(γ₀ | γ₁, γ₂, γ₃), defined below.

## Statement

**Theorem (P1.2a).**

**(i) An explicit symmetry group 𝒢₀ ⊂ 𝒢.** The following eight elements are local covariant (anti)symmetries of the
archived family:
- the translations by e₁, e₂, e₃ and t → t+1 (spinor factor 1, ε = +1);
- the quarter turns in the (x₁,x₂) and (x₂,x₃) planes (spinor factors ∝ 1 + γ₁γ₂ and ∝ 1 + γ₂γ₃, ε = +1);
- spatial inversion (spinor factor γ₀, ε = −1);
- time reversal t → −t (spinor factor γ₁γ₂γ₃, ε = −1).

Each maps every one of the 1056 link terms exactly to ε × (unit phase) × a link term, bijectively. The induced map
θ → θ′ is a signed permutation of the links plus quarter-turn shifts. The group 𝒢₀ they generate has two properties.
(a) It is transitive on the 48 sites, and the four translations alone already are. (b) Its spinor factors induce
**all 96** signed permutations of (γ₀ | γ₁, γ₂, γ₃) that keep time and space apart (B₃ × ℤ₂), with ε = s₀·det R on every
generator.

**(ii) The matter factor (upper bound, 𝒢₀).** Let 𝒟 be the 768-dimensional real space of site-diagonal Hermitian
insertions D = ⊕ₓ Dₓ. It contains the 16 site-uniform Clifford insertions. Every element of 𝒟 satisfies C4 (gauge
covariance) and C18 (internal indices only) automatically. The subspace {D ∈ 𝒟 : ε χ(g) ρ D ρ† = D for all g ∈ 𝒢₀} is
**one-dimensional and site-uniform** in every case:

| source sector / tie | χ | invariant matter factor | in D-language (Γ_D = γ₅Γ_h) |
|---|---|---|---|
| R-even sources (P₃, P₅), any tie | 1 | span{1⊗γ₅} | 1: the Wilson mass term |
| R-odd sources (X, iY), untied | 1 | span{1⊗γ₅} | 1 |
| R-odd, tied to spatial inversion | det R | span{1⊗γ₀} | γ₅γ₀ |
| R-odd, tied to time reversal | s₀ | span{1⊗iγ₅γ₀} | iγ₀ |
| R-odd, tied to every antisymmetry | ε | span{1⊗1} | γ₅ |

Site-uniformity is a consequence here, not an assumption. Without Hypothesis L the space would be all 768 dimensions.
The proper cubic rotations alone fix span{1, γ₅, γ₀, iγ₅γ₀}: all vectors and pseudovectors die. Spatial inversion and
time reversal then leave one survivor for each tie.

**(iii) Full group.** For χ ≡ 1 and for χ = ε, the rows above hold for the **full** group 𝒢, not just for 𝒢₀.

**(iv) Classification of the (1,1) class.** The source factor is Pol^{1,1}(H8)^{A5} over ℝ. It is span{|P₃y|², |P₅y|²}
(inversion-even) ⊕ span{ȳXy, ȳ(iY)y} (inversion-odd), certified in `s1.map_spec` with the basis of Q53 Thm B. Under
Hypothesis L, the linear solution space of the (1,1) class on site-diagonal matter is therefore **ℝ⁴**, with basis

  { |P₃y|² γ₅, |P₅y|² γ₅, (ȳXy) Γ_π, (ȳ iY y) Γ_π },  where Γ_π = γ₅, γ₀, iγ₅γ₀, 1 for the four ties.

**Corollary 1 (the neutral site-local class is a mass renormalisation).** The R-even part of every lattice-covariant
(1,1) join on site-diagonal matter is exactly

  h + (a₃|P₃y|² + a₅|P₅y|²)γ₅ = γ₅(D_W − M_eff(y)),  with M_eff = M − a₃|P₃y|² − a₅|P₅y|².

It adds no new operator structure: on site-diagonal matter, the R-even (1,1) join only shifts the Wilson mass. The
whole (1,1) class is U(1)-neutral, so charged content (p ≠ q) needs a charged class. Inside the (1,1) class, any
structure other than a mass shift must come from the R-odd sector through a tie (γ₀, iγ₅γ₀ or 1), or from link-dressed
(off-diagonal) matter operators.

**Corollary 2 (Q53's dichotomy, sharpened by the rest of 𝒢₀).** Q53 used spatial inversion alone. It allowed
Γ ∈ {1, γ₀, iγ₅γ_k, iγ_jγ_k} in case 1 and Γ ∈ {γ₅, iγ₅γ₀, γ_k, iγ₀γ_k} in case 2. With the cubic rotations and time
reversal of the same family, case 1 (tie to spatial inversion) leaves **only γ₀**, and case 2 (untied) leaves **only
γ₅**. This bears on the open shared-Queue item Q54, which is not taken here. If the join must respect 𝒢₀ and the source
is untied, then only Γ = γ₅ remains of Q54's two candidates; iγ₅γ₀ survives only with the time-reversal tie.

**Corollary 3 (MAP_SPEC §4.2, open uncertainty (b)).** The v61 translation group is site-transitive (certified). A
translation-invariant integer site-charge vector k is therefore constant, and Σk = 2 would need k₀ = 1/24. This
certifies the one step of the §4.2 argument that depended on transitivity. The rest of §4.2 remains an argument.

## Proof

(i) The certificate executes this exactly; see Part B. For each generator it computes the induced signed permutation
of the γ's exactly over ℚ(i), builds the site map from it (x′_{π(k)} = x_k mod 2, t′ = s₀t mod 6), and reads ε off the
on-site block. It then checks every link term exactly. It also checks the full identity ρ h(θ) ρ⁻¹ = ε h(θ′) on the
archived `v61.wilson_operator_from_links` at the deterministic non-flat links of Q53, in floating point; the largest
residual over the 8 generators is 1.1·10⁻¹⁶. Closure of the 8 signed permutations gives 96 elements, which is the whole of B₃ × ℤ₂.

(ii) Each generator acts on the basis {eₓ ⊗ B_a} of 𝒟 by a signed permutation. The B_a are the 16 Hermitian Clifford
elements; they are trace-orthogonal and square to 1. A twisted-fixed vector is constant up to sign along each orbit,
and an orbit contributes exactly when the signs are consistent. The certificate runs the exact orbit computation for
each tie (Part C2). Exactly one orbit is consistent each time, and it is the listed Γ on all 48 sites with equal
coefficients. Part C repeats the site-uniform case as an exact rational nullspace on the 16-dimensional basis.

(iii) This is the lower bound. Every g ∈ 𝒢 maps on-site blocks to on-site blocks. No link term is site-diagonal
(checked), and the on-site block of h(θ) is mγ₅ for every θ, with m ≠ 0 (exact). Comparing on-site blocks of
ρ h(θ) ρ† = ε h(θ′) gives ρₓ γ₅ ρₓ† = ε γ₅ at every site, for every g ∈ 𝒢. So 1⊗γ₅ is twisted-invariant under all
of 𝒢 when χ ≡ 1. When χ = ε the condition reads ρ D ρ† = D, which 1⊗1 satisfies. Since 𝒢₀ ⊂ 𝒢, (ii) gives the upper
bound, and the bounds coincide. ∎

(iv) The class is the tensor product of the source factor with the matter factor of each parity sector. It is not a
new computation; the source dimensions (2 + 2) are certified by `s1.map_spec`.

## Scope (the hypotheses this holds under)

- It covers the archived v61 kernel with the archived R and M. The symmetry identities were verified for those values
  only. Part (iii) uses only m ≠ 0 and the on-site structure.
- Matter operators are site-diagonal (on-site) Hermitian insertions. Link-dressed bilinears and pairing operators are
  **not** covered; they are the next class.
- **Hypothesis L is a premise, not a derivation.** It requires the join to respect the symmetry group of the native
  operator, with the source lattice-blind except through the stated tie. The tie π is a discrete choice. All four
  ties are classified, and none is selected.
- The P- and T-tie rows are proved for 𝒢₀ only. The certificate does not establish whether every element of 𝒢 induces
  the same (s₀, det R) at every site; see the open items. The R-even row, the untied row and the ε-tied row hold for
  all of 𝒢.
- 𝒢 may be larger than 𝒢₀. No claim is made about |𝒢|.
- The nonlinear constraints C10–C13 (normalisation, coupling, pole and residue) are not imposed here; that is P1.3.
- No gate is closed and no physical identification is made. δ⋆, δ_cl and Δ are untouched.

## Prior-work ledger

Searched `docs/`, `research_archive/**/*.md` and `claude_team/**` for: Q54; "site-uniform insertion"; "local covariant
symmetr"; iγ₅γ₀; and hypercubic / octahedral / signed permutation / time reversal near v61 or Wilson.

| Source | Scope | Status | Executed? |
|---|---|---|---|
| Q53 `research_archive/2026-11-12_gate_b_v61_internal_symmetry/` | A5/2I act trivially on v61. Spatial parity relation (1⊗γ₀)h(θ)(1⊗γ₀) = −h(Pθ). Parity split of the 16 Γ (cases 1, 2) | THEOREM + OBSTRUCTION, check `research.q53_v61_internal_symmetry` | CI-executed. Its exact term model is rebuilt here independently; generator Par reproduces its Part C relation |
| Q4 `research_archive/2026-11-11_q4_native_matter_map/` | v61 site graph has no order-5 automorphism | CI-executed | used only through Q53 |
| `s1.map_spec` `claude_team/results/2026-12-04_s1_map_spec/` | (1,1) source factor dimension 4 = 2 + 2. §4.2 charged-class argument | LEMMA, sandbox + team CI pass | executed. Source factor cited; §4.2 transitivity step now certified (Cor. 3) |
| Shared Queue Q54 (`research_archive/cathedral_arf_runner/RESEARCH_LOG.md` l. 1162) | ∂ₛΠ for Γ = γ₅ and iγ₅γ₀ | open, unchecked | not executed. Not taken (shared Queue); Cor. 2 bears on it |
| v61 §9 `reflect_periodic_site` (`Newton_Cathedral_Full_v61.py` l. 1972) | OS reflection t → −t with spatial shift t, used for reflection positivity | archived code | not used. The time reversal here keeps spatial coordinates fixed; both are fine because temporal hops join complete slices |

No archived file computes the cubic or time-reversal symmetries of v61, or the twisted invariants beyond Q53's parity split.

## What stays open

1. **P1.2b, the next class.** Link-dressed nearest-neighbour matter operators: gauge-covariant deformations
   T_l → T_l + δT_l of the hop terms, one complex 4×4 matrix per link orbit, under Hypothesis L and 𝒢₀. This is the
   first class where structure other than the mass can live.
2. Whether every g ∈ 𝒢 has site-independent (s₀, det R). If so, the P- and T-tie rows extend to all of 𝒢. A sketch,
   not executed, suggests that a spatial neighbour block forces ρ_y ∝ ρₓ when R² ≠ 1. Temporal hops are rank 2:
   γ₀ · γ₅(γ₀ − 1) = γ₅(γ₀ − 1). They need a separate argument.
3. P1.3 on this ℝ⁴. For the R-even part, C11–C13 become statements about the M-dependence of the spectrum of h, so the
   pole and residue question is a question about h(θ; M_eff(y)).
4. Which tie, if any, the native source action selects. Not decided here.

## Final comparison

None. No measured value is used or compared.
