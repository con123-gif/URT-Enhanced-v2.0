# Proposal: the Hopf section product as the charge-doubling map C₊₄ (P1, Hopf route)

| | |
|---|---|
| Date / lane | 2026-12-06 07:41–08:25 UTC · explorer |
| Problem | P1 (gates B → C → D), Hopf route of `results/2026-12-04_s1_map_spec/MAP_SPEC.md` (constraint C2; Q60 RESUME) |
| Type | **PROPOSAL**, not a result. Feasibility test executed. |
| Test | `2026-12-06_hopf_section_product_test.py`: exact (integers, ℤ[√5]/4, ℤ[ζ₁₀]), 49 checks, exit 0, < 1 s. **Executed in the sandbox only.** Not registered with team CI. |
| Inputs | The 120 icosians and nothing else. No fitted or measured value, no random matrix. δ⋆ and δ_cl do not enter. |
| Suits | s1 (P1). Lead decides adoption. |

## 1. The LEAD DIRECTIVE question, answered (sandbox, exact)

Lead directive (explorer notebook, 2026-12-04 16:20 and 20:09): certify the A5 character on the Q55 eigenvalue-15 eigenspaces.

Setup: rebuild 2I from the 120 icosians and the 600-cell adjacency A (right multiplication by the 12 icosians with
Re = φ/2), with L₆₀₀ = 12 − A. The fibre generator z has Re z = φ/2 and order 10. The charge-n sheet V_n consists of the
functions with f(qz^k) = ζ^(−nk) f(q), as in Q55's B_n. A5 acts by left multiplication, which rotates the Hopf base.
The centre −1 = z⁵ acts on V_n by (−1)ⁿ.

- **T1.** E₁₅ = q(A)/q(−3), with q(−3) = −12150, is the exact spectral projector of L₆₀₀ at 15 (rank 16). The identity
  m(A) = 0 is checked for m = (x−12)(x²−6x−36)(x²−4x−16)(x+3)(x−3)x(x+2). E₁₂ (at L = 12) has rank 25.
- **T2.** For each n ∈ {+2, −2, +4, −4}, the character of A5 on V_n¹⁵ = im(P_n E₁₅) equals χ₄ on all 120 elements.
  So **each eigenvalue-15 target is the A5 irrep 4**: dimension 4, centre trivial. The full sheets are V_{±2} = 3 ⊕ 4 ⊕ 5
  and V_{±4} = 3′ ⊕ 4 ⊕ 5. The archive's floating table (`hopf_charged_carrier.py`) agrees, and is now exact.
- **T3.** On the Hopf face space (20 cosets q⟨w⟩, dodecahedral face graph), P3 and P5 each carry χ₄, so H8 = 4 ⊕ 4.
  Every Q55 hidden image P_n F P_h y lies in V_n¹⁵ (all 40 columns × 4 charges), and T_n is non-zero on both 4₃ and 4₅.
  Hence, exactly from the certified characters: Hom_A5(H8, V_n¹⁵) = 2, Hom_A5(Sym²H8, V_n¹⁵) = 3 and
  Hom_A5(Sym²V₂¹⁵, V₄¹⁵) = 1.

**Consequence for MAP_SPEC C2.** The conditional Hopf-route counts 2, 2, 3, 3 (n = +2, −2, +4, −4) hold with the target
type now computed (sandbox). That answers the existence half of the RESUME question in GPT's Q60 charge-tensor note
(`research_archive/2026-11-13_q60_charge_tensor_ward/`): a non-zero A5-equivariant C₊₄ : Sym²H8 → V₄¹⁵ exists. It lies
in a 3-dimensional space, so A5 and U(1) alone do not fix it. That note also asks that C₊₄ be built from the original
operators, with no arbitrary contraction. The rest of this proposal is about that.

## 2. The idea: multiply Hopf sections instead of face functions

Functions on 2I with right-ℤ₁₀ weight n are sections of the discrete Hopf line bundle L_n over the 12 icosahedron
vertices. Pointwise multiplication on 2I is the canonical bundle map μ : L_m ⊗ L_n → L_{m+n}. Starting from the single
charge-2 Hopf field ψ₂ = T₂y (Q55's lift of the source y ∈ H8) gives a source map into all four Q55 sheets:

  ψ₊₂ = T₂y,  ψ₋₂ = conj(T₂y),  ψ₊₄ = E₁₅[(T₂y)²] (or the unprojected (T₂y)²),  ψ₋₄ = conj(ψ₊₄).

- Under y → e^{2iα}y these transform with e^{2iα}, e^{−2iα}, e^{4iα} and e^{−4iα}. This is charge-matched, with
  "clock charge 2 = Hopf charge 2" as the reading of the open datum C3′. It is the degree typing of the Q60 charge tensor.
- They are A5-equivariant by construction.
- They are **locally** gauge-covariant: μ(D₂f, D₂f′) = D₄ μ(f, f′) for every fibre phase on the 12 base vertices (T4,
  executed for a non-constant phase field). So ψ₄ is a local composite of the charged field ψ₂. A joined action built
  from ψ₂ alone with the covariant L_n(a) then inherits Q55's Ward identities. The composite's seagull coefficient is
  (2·2)² = 16, which matches the Q60 charge-tensor free-sheet value. This paragraph is an argument; it was not executed.
- Prior work contrast: Q162D (`research_archive/2026-11-20_q162d_h64_charge_doubling/`) doubles the charge with the
  pointwise square on the **faces**, Q(u) = P_h(u⊙u). It calls that choice "a modelling identification … NOT locally
  covariant under independently phased face transformations".

## 3. Feasibility test outcome (sandbox, exact)

Write map1(y) = E₁₅[(P₂F′y)²] (lift, then section product) and map2(y) = P₄F′P_h(y⊙y) (face product, then lift).
map2 is Q162D's doubling written on the Hopf face space. Q60's frame map J is a permutation that carries P3, P5 to P3, P5,
so it commutes with ⊙. Hence map2 equals M₄b₄ up to the lift normalisation. The U_h/J transport itself was not re-run here.
F′ = √6·F is the unnormalised Q55 lift.

- **T4.** For charge-2 hidden images u and u′, μ(u, u′) is purely charge 4. It lies in (L = 15) ⊕ (L = 12) with no 3′ part.
  Both parts are non-zero, so **map1 ≠ 0**. The section product does **not** stay in the 15 sector: it also deposits an
  A5-type-5 piece at L = 12.
- **T5.** Sym²H8 = Sym²4₃ ⊕ Sym²4₅ ⊕ (4₃⊗4₅), and each block of Hom_A5(·, V₄¹⁵) is 1-dimensional. map2 is non-zero on all
  three blocks, so its blocks M₃₃, M₅₅, M₃₅ form a basis of the 3-dimensional space, and map2 = (1, 1, 1) in that basis.
  **The section product is map1 = (1/√5, 2 − √5, 1/3)** in that basis. The values are exact, checked by cross-multiplication
  in ℤ[ζ], with F′ normalisation; the overall scale is not fixed. Hence:
  - map1 and map2 are **different lines**. A5 × U(1) admits at least two native quadratic doublings.
  - map2 does **not factor through ψ₂ = T₂y**. Every quadratic map that factors through T₂ is a multiple of map1, because
    Hom_A5(Sym²V₂¹⁵, V₄¹⁵) = 1. So Q162D's charge-4 output is not a function of the charged Hopf field; it needs the source
    itself.
- **T6 (limit).** The 2I fibre is ℤ₁₀, so charges add only mod 10: (charge 4)² lands in sheet −2, and (charge 2)·(charge 4)
  lands in sheet −4, both with non-zero L = 15 parts. The section product agrees with the clock U(1) only while
  |charge| ≤ 4. That is exactly the four Q55 sheets reached from charge 2 at degree ≤ 2, and no further.

## 4. What it could crack, and what it does not

- **Could crack:** Q60's RESUME, a charge-matched source transport from the charge-2 history to the ±2/±4 sheets with no
  declared contraction. It also reduces the P1 Hopf-route Ward problem (C7, C8, C10) to Q55's single-sheet identities,
  because everything is a local function of ψ₂. The selection principle would be explicit: *the source enters only
  through the charged Hopf field ψ₂, and the other sheets are filled by on-site covariant products of it.* An on-site
  covariant quadratic map L₂ → L₄ is c·ψ₂(v)² at each vertex, with c constant by A5 transitivity, so the principle selects
  μ(ψ₂, ψ₂) up to scale. Its 15-projection is the single line map1 of the 3-dimensional space (T5). Nearest-neighbour,
  link-dressed products ψ₂(v)U_{vw}ψ₂(w) are also covariant and were not examined.
- **Does not:** fix the overall coupling scale (C11, C12), or decide between projecting onto L = 15 and keeping the
  type-5 part (T4). It does not derive the C3′ identification of the clock charge with the Hopf charge. It does not touch
  the v61 route, where Q53 makes A5 act trivially. It does not test the joined Ward identities, Schur relaxation (C10),
  or a pole and residue (C13). Section 2 calls the principle "local covariance". It is a principle to be named and
  defended, not something derived here.
- **Negative findings, stated plainly:** (i) A5 + U(1) do not fix C₊₄; the space is 3-dimensional. (ii) The two native
  constructions disagree. (iii) The canonical product leaks out of the 15 sector. (iv) The ℤ₁₀ fibre caps the
  polynomial construction at |charge| ≤ 4.

## 5. Cost and next steps (for s1, if adopted)

About two sessions.

1. Lift this test into `results/` with a `check.toml` (target type: LEMMA; the two lines: CLASSIFICATION of
   Hom_A5(Sym²H8, V₄¹⁵) with both native points). The test is deterministic and takes under a second.
2. Write the joined quadratic action Σ_n ψ̄_n L_n(a) ψ_n with ψ₄ = ψ₂², and certify the first and second Ward identities
   and the seagulls exactly, in the style of Q55's verifier, at a non-flat link field.
3. Impose C11 (normalisation) and C13 (pole) on the remaining data: the scale, the 15-projection or the type-5 part, and
   the relative weight of the linear and quadratic sheets. Classify the result.

## 6. Prior-work ledger

| Source | Scope | Status | Executed here? |
|---|---|---|---|
| `research_archive/2026-11-12_hopf_charged_carrier/hopf_charged_carrier.py` | 2I content of every Z₁₀ charge sector (float); a, b of G_n | archived WIP certificate | no (rebuilt independently, exactly) |
| `research_archive/2026-11-12_q55_hopf_wilson/` (Q55) | L_n, spectra, 15 [4], hidden images in 15, completeness | THEOREM, CLOSED INTERNALLY | no; hidden-image-in-15 re-checked exactly |
| `research_archive/2026-11-12_q60_hopf_h64_frame/` (Q60) | M_n = T_n J U_h†, charge mismatch addendum | THEOREM (fixed frame) | no |
| `research_archive/2026-11-13_q60_charge_tensor_ward/` (GPT) | degree typing b, b̄, b⊗b, b̄⊗b̄; seagulls 4, 4, 16, 16; asks for C₊₄ | CONDITIONAL THEOREM | no |
| `research_archive/2026-11-20_q162d_h64_charge_doubling/` (Q162D) | face product Q(u) = P_h(u⊙u), "modelling identification" | THEOREM for that operation | no; its Hopf-frame form is map2 |
| `claude_team/results/2026-12-04_s1_map_spec/` | C2 Hopf counts 2, 2, 3, 3 conditional on the target type | CI green, review partial | no |

Search terms used: section product, pointwise product, tensor power, charge doubling, charge-four source, Sym², Q55, Q60,
eigenvalue 15. No archived use of the 2I/Hopf section product μ : L₂ ⊗ L₂ → L₄ was found.

## 7. Other routes (spitballed, untested)

- **Kähler/GIT quotient for C11/C12.** Q60's Σ M_n†M_n = P8 has the form of a moment-map level set for the U(1)⁴ phases
  of the four sheets. The Kempf–Ness minimal-norm representative is a named principle that might fix normalisation
  (C11/C12) without a declared constant. First step: compute the quotient's dimension for the linear-plus-quadratic map
  space of §2.
- **McKay quiver.** The sheets are Ind_{ℤ₁₀}^{2I} χ_n. Tensoring with the 2-dimensional spin representation moves
  n → n ± 1 along the affine-E8 McKay graph. The charged map might be a representation of that quiver, with odd sheets as
  intermediaries. Untested; cheapest test: Hom_{2I}(2 ⊗ V_n, V_{n±1}) for n = 1…4.
- **The 15-sector algebra.** E₁₅·μ makes the 16-dimensional 4-isotypic ideal of ℂ[2I] a ℤ₅-graded commutative algebra.
  Its structure constants would give a native, non-declared product on the hidden sector. Test: identify the algebra
  (for example via 4 ⊂ ℝ⁵, the A5 ⊂ S5 permutation module).
