# The order-1 graded RG on the native hidden 8: B*K_c⁻²B adds exactly one dimensionless invariant beyond ρ, σ₃ = 1 + ε² with ε = c/(10(c+12)), and ρ = (9/8)(1 − ε²), so ρ/(2 − σ₃) = 9/8 for every c; the whole resolvent adds nothing further

- Problem: P3.1 (continued; s3 Ideas (ii), set as the target by LEAD DIRECTIVE 2026-12-14 04:08 and 08:08)
- Lane: s3
- Type: CLASSIFICATION (a general theorem plus the complete invariants of the exact native instance)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-14 08:49 UTC: exit 0, 32 exact checks, 2.9 s (integers, `fractions`, sympy; no floating
  point in any check). Also passes under `python -W error`. Local team-CI runner: `pass 3.12s`. Team CI: see the
  commit's run.
- Check: `s3.order1_graded_rg` (gating)
- Builds on: `s3.channel_resolved_susceptibility` (imports its `hidden8.py`; reproduces its y₃, y₅, ρ) and
  `s3.rho_dictionary_census` (the identity U_hᵀ(12·Abar − H)U_h = 0 on the selected orbit).

## Question and reading

The directive asks: "does B*K_c⁻²B add a second dimensionless invariant beyond ρ on the native hidden 8 (the order-1
graded RG)?" It is read as follows.
- The static RG axiom RGW of the earlier result is **order 0**. It identifies configurations with the same static Schur
  complement.
- **Order 1** keeps the first two terms of the derivative expansion of the exactly reduced operator. Then the invariants
  of the admissible rules are classified, first in general and then on the native source.

## Statement

**Setting** (as in `s3.channel_resolved_susceptibility`).
- A configuration (H, B) has H positive definite on a real inner-product space V, and B: ℝʳ → V injective.
- For a split V = V_s ⊕ V_h with ran B ⊂ V_s, the exact frequency-dependent reduction is
  Σ(z) = (H − z)_ss − H_sh(H_hh − z)⁻¹H_hs, so that B*(H − z)⁻¹B = B*Σ(z)⁻¹B.
- Its derivative expansion is Σ(z) = Σ₀ − zΣ₁ − O(z²), with
  - Σ₀ = H/H_hh, the static Schur complement;
  - Σ₁ = I + H_sh H_hh⁻² H_hs, the wave-function factor, which satisfies Σ₁ ≥ I.
- The **moment triple** is (X, Y₀, Y₁) = (B*B, B*H⁻¹B, B*H⁻²B).

**Axioms.** G_V, N_GL and RGi are as before. The new axiom is

| key | exact condition on F |
|---|---|
| RGW₁ | F(H, B) = F(H′, B) whenever V and V′ share a subspace V_s ⊇ ran B on which the order-1 pairs agree: (Σ₀, Σ₁)(H) = (Σ₀, Σ₁)(H′) |

Static RGW (order 0) implies RGW₁, so the admissible rules can only grow with the order. This gives the graded family.

**Theorem A (order-1 classification).** F satisfies G_V, RGW₁ and N_GL **if and only if** F depends only on the
congruence class of the moment triple (X, Y₀, Y₁) under B ↦ BT, T ∈ GL(r). Equivalently, with B normalised to an
isometry (X = I), F depends only on the O(r)-orbit of the pair (Y₀, Y₁).
- With RGi, F is also invariant under (Y₀, Y₁) ↦ (Y₀/s, Y₁/s²).
- RGW₁ is **strictly** weaker than RGW: there are configurations with equal (X, Y₀) and different Y₁.
- The order-1 excess Y₁ − Y₀X⁻¹Y₀ = B*Σ₀⁻¹(Σ₁ − I)Σ₀⁻¹B is ≥ 0. It vanishes iff ran B is H-invariant (H_sh = 0).

**Theorem B (the native hidden 8).** The source is the native one of the earlier result:
- U_h on the hidden 8 = im P3 ⊕ im P5;
- the Q64-selected dictionary D₀ = (0,2,4,6,10,9);
- K_c = H + c·Abar on V = Walsh 2 ⊕ 3.

Then, for every c ≥ 0:

- (a) **The whole source resolvent in closed form.**

  B*(K_c − z)⁻¹B = P₅/(λ₅ − z) + ½[1/(λ₂₇ − z) + 1/(λ₃₃ − z)]·P₃,

  with λ₅ = 16 + 4c/3 = (4/3)(c+12), λ₂₇ = 18 + 27c/20 and λ₃₃ = 18 + 33c/20.

  The P5 source spans a K_c-invariant space, so it has one pole. The P3 source spans a 2-dimensional K_c-invariant
  Krylov space with equal weights on the two Walsh-3 Abar branches 27/20 and 33/20. The cross block vanishes at every
  z.
- (b) **Order 1.** Y₁ = B*K_c⁻²B = y₃⁽²⁾P₃ + y₅⁽²⁾P₅, with

  y₅⁽²⁾ = 9/(16(c+12)²) and y₃⁽²⁾ = 200/(360+27c)² + 200/(360+33c)².

  An independent exact 35×35 inversion at c = 0, 1 and 3 reproduces Y₁ entry by entry, as a 20×20 rational matrix. For
  example, at c = 1: Y₁ = (6760400/2570185809)·P₃ + (9/2704)·P₅.
- (c) **Complete order-1 invariants.**
  - X = I, and Y₀, Y₁ commute and lie in span{P₃, P₅}. So the O(8)-orbit of (Y₀, Y₁) is exactly the joint spectrum
    {(y₃, y₃⁽²⁾)×4, (y₅, y₅⁽²⁾)×4}, with the channels labelled canonically by y₅ > y₃.
  - Modulo RGi, every admissible value is a function of three ratios:

    **ρ = y₅/y₃, σ₃ = y₃⁽²⁾/y₃², σ₅ = y₅⁽²⁾/y₅².**
  - Each of the three is realised by an admissible rule. For example, F = tr(Ỹ₀⁻²Ỹ₁Π_min)/tr Π_min returns σ₃.
- (d) **Native values.** Put **ε = c/(10(c+12)) ∈ [0, 1/10)**. Then:
  - **σ₅ = 1** (a single pole);
  - **σ₃ = 1 + ε²**;
  - **ρ = (9/8)(1 − ε²)**, which is the earlier ρ = 9/8 − 9c²/(800(c+12)²);
  - **the pole ratios are λ₂₇/λ₅ = (9/8)(1 − ε) and λ₃₃/λ₅ = (9/8)(1 + ε)**.

  σ₃ increases strictly from 1 at c = 0 towards 101/100 as c → ∞. At c = 1, σ₃ = 16901/16900 and
  ρ = 152091/135200.
- (e) **The c-free relation.** For every c:

  **ρ = (9/8)(2 − σ₃), i.e. ρ + (9/8)σ₃ = 9/4, i.e. ρ/(2 − σ₃) = 9/8.**

  It says that the mean Walsh-3 pole is exactly 9/8 times the Walsh-2 pole, (λ₂₇ + λ₃₃)/2 = (3/2)(c+12) = (9/8)λ₅. In
  operator form this is U_hᵀ(12·Abar − H)U_h = 0 on the hidden 8. That holds although (12·Abar − H)S₃ ≠ 0: it is a
  first-moment identity, the one `s3.rho_dictionary_census` found on the selected orbit only.

**Answer to the directive.**
1. **Yes: exactly one, and it is new over the universe.** Under G_V, RGW₁, N_GL and RGi the native source admits
   exactly one dimensionless invariant beyond ρ, namely σ₃. σ₅ ≡ 1 carries nothing. Over the universe σ₃ is not a
   function of ρ: the two-channel sources with poles (16 | 18, 18) and (16 | 12, 36) both have ρ = 9/8, but σ₃ = 1 and
   5/4.
2. **On the native family it does not add a free number; it splits ρ into a c-free part and a c-part.** The pair is
   (ρ, σ₃) = ((9/8)(1 − ε²), 1 + ε²).
   - Order 0 saw only the window ρ ∈ (891/800, 9/8] with c unknown.
   - Order 1 separates the c-free ratio 9/8 = ρ/(2 − σ₃) from the c-dependent splitting ε² = σ₃ − 1 ∈ [0, 1/100).
   - So the native theory makes one c-free prediction between two admissible observables: ρ + (9/8)σ₃ = 9/4.
   - ε determines c (c = 120ε/(1 − 10ε)), so (ρ, σ₃) fixes c, but nothing fixes ε.
3. **The graded tower stops at order 1 on this source.** By (a), the whole z-dependent resolvent is three poles with
   fixed weights, and its scale-free content is the two ratios (9/8)(1 ∓ ε). Those are functions of (ρ, σ₃). Orders
   ≥ 2 add nothing here. They do add invariants on general sources.

## Proof

**Theorem A.**
- (⇐)
  - Σ(z)⁻¹ = Σ₀⁻¹ + zΣ₀⁻¹Σ₁Σ₀⁻¹ + O(z²), and B*(H − z)⁻¹B = B*Σ(z)⁻¹B. So Y₀ = B*Σ₀⁻¹B and Y₁ = B*Σ₀⁻¹Σ₁Σ₀⁻¹B
    depend only on (Σ₀, Σ₁) and B. The certificate checks (H⁻¹)_ss = Σ₀⁻¹ and (H⁻²)_ss = Σ₀⁻¹Σ₁Σ₀⁻¹ symbolically,
    on the generic symmetric 3×3 matrix with |s| = 1 and |s| = 2.
  - N_GL acts on the triple by one congruence, which is checked. G_V is immediate.
  - RGi sends (Y₀, Y₁) to (Y₀/s, Y₁/s²), which is checked.
- (⇒)
  - Put V_s = ran B, with (A, Z) = (Σ₀, Σ₁)(H) on V_s, A > 0 and Z ≥ I. Choose C with CCᵀ = Z − I.
  - The canonical configuration H_can = [[A + hCCᵀ, hC], [hCᵀ, hI]] on V_s ⊕ ℝʳ (any h > 0) is positive definite,
    since its Schur complement is A > 0. Its order-1 pair is (A, Z). The certificate checks this exactly on a rational
    instance.
  - So F(H, B) = F(H_can, B) by RGW₁.
  - By N_GL, replace B by an isometry E onto V_s. Then (A, Z) is recovered from (Y₀, Y₁) as A = (EY₀Eᵀ)⁻¹ on V_s and
    Z = A·EY₁Eᵀ·A.
  - By G_V, F depends only on the O(r)-orbit of (Y₀, Y₁).
- **Strictness.** On the rational instance, (A, I₂) and its realisation with Z = I + CCᵀ have equal (X, Y₀), unequal
  Y₁, and excess 0 versus a positive definite one. This is checked.

**Theorem B.** All relations are exact identities in the certificate.
- Part B uses integer matrices from `hidden8.py`: Abar S₅ = (4/3)S₅; H S₃ = 18S₃ and H·Abar S₃ = 18·Abar S₃;
  Abar²S₃ = 3·Abar S₃ − (891/400)S₃; S₃ᵀAbar S₃ = (3/2)S₃ᵀS₃; S₅ᵀS₃ = S₅ᵀAbar S₃ = 0.
- On span{S₃, Abar S₃}, K_c acts by the 2×2 matrix [[18, −891c/400], [c, 18 + 3c]].
  - sympy inverts K_c − z on that span and gives (a) for every z and c.
  - (b) is its z-derivative at 0.
  - The independent route inverts K_c on the 35-dimensional V exactly with Fractions, squares the inverse, and
    compresses it to the hidden 8, at c = 0, 1 and 3.
- For (c): Y₀ and Y₁ are commuting symmetric matrices, which can be diagonalised simultaneously by an orthogonal
  matrix. Their O(8)-orbit is therefore the joint spectrum with multiplicities. Under RGi, the scaling orbit of
  (y₃, y₅, y₃⁽²⁾, y₅⁽²⁾) is cut out by the three ratios.
- (d) and (e) are sympy identities. The operator form of (e) is checked as S₈ᵀ(240·Abar − 20H)S₈ = 0 (with
  240·Abar the integer matrix of `hidden8.py`), together with (240·Abar − 20H)S₃ ≠ 0.

## Scope (the hypotheses this holds under)

- **The graded axiom is the premise.**
  - RGW₁ is the order-1 truncation of the exact frequency-dependent Schur reduction. It is a different axiom from
    static RGW, and weaker.
  - The archive's own Schur relaxation is static (`s3.channel_resolved_susceptibility`, Scope). So RGW₁ is offered as a
    graded extension, not as the archive's operation.
  - The order-1 invariants are admissible only for rules that may see Y₁.
- **N_GL** is assumed as before. The general Theorem A is stated with N_GL only.
- **Native instance.** It holds on the Q64-selected dictionary D₀ with the native U_h, K_c and V. Other dictionaries
  have unequal Walsh-3 splits (Q82). There the two-pole weights differ, and the census shows the first-moment identity
  fails off the selected orbit. Neither (d) nor (e) is claimed there.
- **c is underived** (Q85). (e) holds for every c ≥ 0, which is what makes it c-free. Nothing here fixes c or ε.
- **Static and derivative scheme.** ρ and σ₃ are Taylor data of the source resolvent at z = 0, not a pole, residue or
  on-shell quantity. The resolvent's poles λ are not photon-like (no pole at z = 0).
- **No physics claim.** No measured value or fitted constant enters. δ⋆ and δ_cl do not enter. No ARF is used or
  matched.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `claude_team/results/2026-12-04_s3_channel_resolved_susceptibility/` | order 0: ρ(c), Theorem 1, the native relations, `hidden8.py` | CLASSIFICATION, review pending | its y₃, y₅, ρ re-derived here from the same integer relations; Part 3's exact inversion reused for Y₁ |
| `claude_team/results/2026-12-04_s3_rho_dictionary_census/` | ρ_D(c) on 768 classes; ρ′_D(0) = 0 ⟺ U_hᵀ(12·Abar_D − H)U_h = 0, selected orbit only | CLASSIFICATION, review pending | the D₀ instance of the identity re-checked here (operator form) |
| `claude_team/results/2026-12-04_s3_observable_axiom_classification/` | the traced universe; C3 | established | not re-run |
| `RESEARCH_LOG.md` 24-clock entry (native Schur susceptibility ratio 1.0937–1.1249, E3/E5 = (18 + x)/(16 + x)) | clock-dressed H only, no chronology | shared, read | not re-run; a different object, which agrees at x = 0, c = 0 (9/8) |
| `claude_team/cathedral_bots/**`, `research_archive/2026-11-22_urt_zpe_*` (searched: "derivative expansion", "graded RG", "m_{-2}", "K_c⁻²", "H⁻²B") | derivative expansions of other objects (holonomy, ZPE metric kernel) | — | no computation of B*K_c⁻²B or of the order-1 pencil on the hidden 8 exists |

## What stays open

1. **A principle that uses the c-free relation.** ρ/(2 − σ₃) = 9/8 is the one c-free order-1 datum on the native
   source. Whether some native principle reads it as the physical ratio, rather than ρ itself, is open and is not
   claimed. Adopting it would be a new hypothesis and must be named.
2. **Other dictionaries.** The census already gives the order-0 picture on all 768 classes. The order-1 relation (e)
   needs the first-moment identity, which holds on the selected orbit only. Mapping σ₃ on the other classes is a
   cheap batch, but it is not needed for the directive's question.
3. **Orders ≥ 2 on general sources.** Each order adds invariants in general. Here the tower stops at order 1 because
   the source spectral measures have at most two atoms.
4. **Physical identification** requires gates B–D (the charged map).

## Final comparison (measured values, if any; never used upstream)

None. No measured value is compared or used.
