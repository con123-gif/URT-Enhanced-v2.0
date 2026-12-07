# PC₄ ∧ C ∧ C11-Q60 does not fix the 2I metric: certified charge-conjugation-real lifts with d/c ≈ 3.7727, 9.4116, 50.4158 besides d/c = 6, and 20 C-real lifts at d/c = 6 that are not pullbacks

- Problem: P1.4g (Hopf route; P1 acceptance 3, the nonlinear constraints on the general A5 lift space)
- Lane: s1
- Type: OBSTRUCTION + LEMMA (existence by interval Newton; completeness NOT claimed)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-07 04:25 UTC (exit 0, 12 checks, 0.8 s); with `--anchor` (re-executes P1.4f and P1.4e in
  full) exit 0, 13 checks, 93.9 s; `team_ci.py run --only` pass (1.13 s); team CI run 47749445494 on 88f37ab: ✅ PASS (1.8 s)
- Check: `s1.hopf_pc4_c_real_points`

## Setting (from P1.4e and P1.4f, unchanged)

General A5 lifts T = Σ_{n=±2,±4} (λ_n T⁰_n + μ_n T⁰_n X) of the hidden 8 into the Hopf charge sheets (P1.4e: a basis of
Hom_A5(H8, C(2I)) on the charged sheets). **PC₄** = product compatibility on the channels k = ±4 (P1.4e: 6 quadrics,
3 per channel). **C** = charge conjugation, read as in P1.4e's certificate (l. 463): λ₋ₙ = conj λ_n, μ₋ₙ = conj μ_n (T sends
real face functions to real functions). **C11-Q60**: P1.4f Part J proved Gram_count(T)|_H8 = aP3 + bP5 + sS with no X part,
so C11-Q60 ⟺ a = b = d/c and s = 0, where c, d are the 2I and face metrics. The 9 polynomials (PC₄, a, b, s) are embedded
in the certificate in complexified form (conj λ_n written λ₋ₙ). Part 0 (`--anchor`) re-executes P1.4f and checks that
they equal its namespace exactly mod Φ₁₀.

## Statement

1. **Exact symmetries (over ℚ(ζ₁₀)).** σ (λ_n ↔ λ₋ₙ, μ_n ↔ μ₋ₙ, z ↦ z⁹) maps PC4_i to PC4_{i+3} (i = 0, 1, 2) and fixes a, b
   and s. So on the C slice the channel −4 equations are the conjugates of the channel +4 equations, and a, b and s are real.
   The fibre ℤ5 (λ_n, μ_n ↦ ζⁿλ_n, ζⁿμ_n) multiplies the channel ±4 equations by ζ^{±4} and fixes a, b and s. It commutes
   with σ, so it preserves the C slice, and it acts freely on non-zero lifts. In closed form,
   s = −(4/√5)(λ₋₂μ₂ + λ₂μ₋₂ − λ₋₄μ₄ − λ₄μ₋₄), so on C, s = 0 ⟺ Re(conj λ₂ μ₂) = Re(conj λ₄ μ₄).
2. **Existence (rigorous).** Take the square real system G = (Re, Im PC4_0..2, a − b, s) in the 8 real coordinates
   (Re, Im of λ₂, λ₄, μ₂, μ₄). By item 1, its zeros are exactly the C points of PC₄ ∧ {a = b, s = 0}. For 14 boxes of
   radius 10⁻⁴⁰ (arb, 256 bits), the Krawczyk operator maps the box into its interior. So each box holds exactly one zero,
   and that zero is simple (the interval Jacobian is nonsingular). The 14 zeros lie in 14 distinct ℤ5-orbits, separated by
   the charge-0 invariants |λ_n|², |μ_n|², λ_nμ₋ₙ, λ₂²λ₋₄ and μ₂²λ₋₄. So there are **at least 70 distinct C-real lifts
   satisfying PC₄ and C11-Q60**.
3. **Their 2I metrics.** At every certified zero a = b > 0 and s = 0, so c = d/a is an admissible metric:

   | orbits | d/c = a (enclosure width < 10⁻³⁷) | c/d |
   |---|---|---|
   | 8 | 6 | 1/6 |
   | 2 | 3.772674497466… | 0.265063948844… |
   | 2 | 9.411559337921… | 0.106252318462… |
   | 2 | 50.415766164613… | 0.019835065022… |

   The values a ≠ 6 are certified to differ from 6, and from each other, by interval arithmetic. They agree numerically with
   the three roots of 10x³ − 636x² + 7002x − 17901 from P1.4f's uncertified char-poly preview. Root identity is not certified.
4. **At a = 6.** Four orbits each contain a ℤ5-translate of one of the 4 exact pullback representatives R_gF′P_h (P1.4e),
   by box containment, so these are the 20 pullbacks. The other **four orbits (20 lifts) are not pullbacks** (charge-0
   invariants separated from all 4 pullback orbits). By P1.4e's completeness (PC_all ⟺ T = 0 or a pullback), these
   20 lifts, and all 50 lifts with a ≠ 6, violate PC on the ±2 channels.

**OBSTRUCTION.** Product compatibility on the ±4 channels, with charge conjugation and the Q60 frame normalisation, does
**not** fix the 2I metric c. It allows at least the four values c/d ∈ {1/6, 0.26506…, 0.10625…, 0.019835…}. And even at
c = d/6, it does not pick the pullbacks. On this lift space, c = d/6 needs PC on the ±2 channels as well (PC_all, P1.4e).
Equivalently, the umklapp-carrying channel-4 product rule alone is too weak. The charge-2 product rule does the selection.

## Proof

Item 1 is exact polynomial identity checking mod Φ₁₀ (sympy). The s formula uses r = 1 + 2(z² − z³), with r² = 5 checked
exactly. Item 2 is Krawczyk's theorem. Let X be a box, x̂ ∈ X, and Y any real matrix. If
K(X) = x̂ − YG(x̂) + (I − Y·J_G(X))(X − x̂) ⊂ int X, then G has exactly one zero in X, and every matrix in J_G(X) is
nonsingular. All quantities are rigorous arb/acb enclosures. ζ₁₀ is enclosed by `acb(1/5).exp_pi_i()`, and the
coefficients are exact rationals times enclosed powers of ζ. The midpoint x̂ and the matrix Y come from a 256-bit
Newton refinement, but the theorem holds for any x̂ and Y, so no claim rests on that refinement. A zero of G is a C point
of all 8 complexified equations by item 1. Simplicity in the real system is equivalent to simplicity in the complexified
system, because dF at a C point is the complexification of dG. Item 3 evaluates a and b on the certified boxes. Item 4
uses exact pullback values in ℚ(ζ₁₀), checked to satisfy PC₄, s = 0 and a = b = 6 and to be C-real. Box containment is
tested for every ℤ5 translate, and separation by interval invariants.

## Scope (the hypotheses this holds under)

- The lift space is P1.4e's 8-dim general A5 lift space on the charged sheets ±2, ±4. PC₄ and the Gram coefficients are
  exactly P1.4e/P1.4f's (Part 0 anchor).
- C is read as λ₋ₙ = conj λ_n, μ₋ₙ = conj μ_n. Other readings of charge conjugation are not covered.
- C11-Q60 is read as in P1.4f Part J: c·Gram_count(T) = d·Gram_count(faces) on H8.
- **Not claimed:** that these 70 lifts are *all* C points of PC₄ ∧ C11-Q60. Sandbox census, not certified:
  125,797 Newton starts on the real C slice found exactly these 14 orbits, and nothing else with a ≠ 0. 137,910 starts on
  the complexified system found 106 distinct non-zero solutions: 13 of these C orbits (it missed one orbit at 50.4158),
  plus 20 non-C solutions at a = 6, 20 at a = −9/10 (a < 0, so no C point), and one spurious near-zero point. This tallies
  with P1.4f's preview multiplicities: 130 = 20 (T = 0) + 60 (a = 6: 40 C + 20 non-C) + 20 (a = −9/10) + 3 × 10 (cubic,
  all C). The preview itself is not certified.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `results/2026-12-06_s1_hopf_general_lift_pc/` (P1.4e) | PC_all complete (T = 0 or 20 pullbacks, all c = d/6); PC₄ has ≥ 2-dim families; C read as λ₋ₙ = conj λ_n | pending review | sandbox + CI pass |
| `results/2026-12-07_s1_hopf_fibre_star_c3/` (P1.4f) | Gram = aP3 + bP5 + sS; C11-Q60 ⟺ a = b, s = 0; PC₄ + {a − b, s} zero-dimensional (scratch, 130 std monomials); preview char poly of a | pending review | sandbox + CI pass; items (4) and the preview scratch only |
| farm `s1-pc4-groebner-dim` | dim PC₄ = 2 | pass (exit 0, 1165.6 s) | farm |
| farm `s1-pc4-c11-groebner` | certified count and char poly of t = c/d on PC₄ + {a − b, s} + ta − 1 | **running** at the time of writing | farm (pending) |
| `results/2026-12-06_s1_hopf_c_product_compatibility/` (P1.4d) | per-sheet PC ⟹ c = d/6; the per-sheet five | pending review | sandbox + CI pass |
| `results/2026-12-06_s1_hopf_c11_frame_section_scale/` (P1.4c) | C11-Q60 alone leaves c free | pending review | sandbox + CI pass |
| `research_archive/2026-11-12_q55_hopf_wilson/`, `…/2026-11-12_q60_hopf_h64_frame/` | carrier and frame (Q55/Q60); declared, not derived | archive | archived |
| archive grep: "product compatib", "PC_4", "2I metric", "Krawczyk" | only s1's own P1.4c–f treat this system. Krawczyk appears in Q77, Q115 and Q118B on unrelated systems | — | — |

No shared-Queue item was taken.

## What stays open

- **Completeness** (the precise next step). Certify the 40 non-C complex solutions (8 orbits: 4 at a = 6, 4 at
  a = −9/10) by Krawczyk in ℝ¹⁶ and show that each box is disjoint from its σ-image. Then 70 + 40 = 110 simple solutions
  with a ≠ 0. If the farm's count of `s1-pc4-c11-groebner` is 110 (with multiplicity, a ≠ 0), the C points are
  **exactly** these 14 orbits. That would be a complete CLASSIFICATION of PC₄ ∧ C ∧ C11-Q60.
- Which recorded constraint, if any, supplies PC on the ±2 channels: the premise that picks c = d/6 and the pullbacks.
  Carried: whether the identity-base-map premise is a reading of MAP_SPEC R2/C6.
- An observed symmetry, not used here: the orbits P3, B1 and D2 have λ real and μ imaginary. N1 and N4 have equal moduli
  |λ_n|, |μ_n|. This suggests an extra involution of the system. Not checked.

## Final comparison (measured values, if any; never used upstream)

None. No measured or fitted value enters. δ⋆ and δ_cl do not enter.
