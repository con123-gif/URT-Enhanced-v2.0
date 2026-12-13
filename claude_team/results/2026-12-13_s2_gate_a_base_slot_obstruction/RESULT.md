# Base slot, consolidated: every native symmetry tested acts on the six axes inside A = PSL(2,5). Q55's Hopf Wilson kinetic W pins this exactly: its triangle trace Tr(E_a W E_b W E_c W) is −14 on the 10 face triples of the hemi-icosahedron and 0 on the other 10, and only A preserves that set. FT's six-cycle lies in the odd coset, which carries W to its Galois twin W′. So FT is a postulate, and an FT time step cannot commute with W.

- Problem: P2.3, the base slot (LEAD DIRECTIVE 2026-12-13 08:30: the Q55 commutant check, then ONE consolidated
  base-slot OBSTRUCTION).
- Lane: s2
- Type: OBSTRUCTION, with CLASSIFICATION parts (the axis action of W's commutant; the outer class of Aut(2I) on Q55's
  carrier; the two A-invariant triple systems on the axes).
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-13, `certificate.py`, exit 0, 52 checks in 17.5 s (17 s of it re-runs the two constituent
  certificates). Exact throughout: icosians as ℤ[φ]/2 integer pairs, integer path counts, ℚ(ζ₅) as Fraction vectors,
  ℚ(φ) as Fraction pairs. No floating-point number enters any check. `--negative-control` smuggles one
  fibration-preserving outer permutation operator into the commutant (its commutation test skipped) and exits 1.
  Team CI: see the notebook entry.
- Check: `s2.gate_a_base_slot_obstruction`

## Setting and notation

- 2I: the 120 icosians. The six **axes** are its six C10 subgroups. **A** = Inn(2I) on the axes (60, even).
  **N** = N_S6(A) ≅ PGL(2,5) (120). The odd coset N ∖ A is 10 involutions of type 2³, 20 six-cycles, 30 of type 4·1².
- **Q55's kinetic** (`research_archive/2026-11-12_q55_hopf_wilson/`). C_φ = {g : Re g = φ/2} (12 elements of order 10),
  A₆₀₀ = Σ_{g∈C_φ} R(g) (right translations), L₆₀₀ = 12 − A₆₀₀. Fix z ∈ C_φ. Sector n = {f : f(xz) = ω^{−n} f(x)},
  ω = e^{2πi/10}; L_n = L₆₀₀ on sector n (Q55's B_n frame); **W = L₂ ⊕ L₋₂ ⊕ L₄ ⊕ L₋₄ on ℂ⁴⁸**.
- **Axis projectors.** The 12 sites are the cosets q⟨z⟩. Site q⟨z⟩ lies on axis ⟨qzq⁻¹⟩, and each axis carries two
  antipodal sites. E_a projects onto the sites of axis a on all four sheets (rank 8). 𝒜 = span{E_a}.
- **"X acts on the axes by π"** means X E_a X⁻¹ = E_π(a) for every a. For invertible X this is the same as
  X𝒜X⁻¹ = 𝒜: an algebra automorphism of 𝒜 permutes its six minimal projections. X may be linear or antilinear.
- **F3**: the 10 axis triples that carry a face of the base icosahedron (each carries a face and its antipode). This is
  the hemi-icosahedron, the 6-vertex triangulation of ℝP². F3ᶜ is the other 10 of the 20 triples.
- **C′** = {g : Re g = −1/(2φ)}, the other class of order-10 elements. **W′** is built like W with C′ in place of C_φ,
  on the same four sectors: the Galois twin.

## Statement

**Theorem A (the commutant of W acts on the axes by A, exactly).**
(a) Second order is blind: Tr(E_a W E_b W) = 12 for every a ≠ b, which is S6-invariant.
(b) Third order: t_W(a,b,c) := Tr(E_a W E_b W E_c W) = −14 for every ordering of every triple in F3, and 0 on F3ᶜ.
Per sheet: Tr(E_a L_n E_b L_n E_c L_n) = −φ⁴ (n = ±2) and −φ⁻⁴ (n = ±4) on F3, 0 on F3ᶜ. All values are real.
(c) A has exactly two orbits on the 20 axis triples, F3 and F3ᶜ. Every element of N ∖ A maps F3 onto F3ᶜ, and
Stab_S6(F3) = A.
(d) Therefore, let X be any invertible linear or antilinear operator on ℂ⁴⁸ with XW = WX that acts on the axes by π.
Then π ∈ A. The same holds for X on one sheet ℂ¹² that commutes with that sheet's L_n.
(e) Every π ∈ A occurs. The left translations λ(h), h ∈ 2I, commute with W and act on the axes by conjugation by h.

**Theorem B (no outer twist commutes with W).** Let α be an outer automorphism of 2I. No invertible linear or
antilinear X with XW = WX satisfies X λ(g) X⁻¹ = λ(α(g)) for all g. The same holds on any single sheet.
The reason: W is 12 − 4φ = 10 − 2√5 on the λ-isotypic part of type 3 (which occurs once in each of sectors ±2 and
never in ±4), and 8 + 4φ = 10 + 2√5 on the part of type 3′ (once in each of ±4, never in ±2). An outer α exchanges
3 and 3′.

**Theorem C (the outer class lives in a Galois twist).**
(a) |Aut(2I)| = 120. The 60 automorphisms that fix C_φ act on the axes exactly by A. The 60 that map C_φ onto C′
act exactly by N ∖ A.
(b) Exactly 10 outer automorphisms preserve ⟨z⟩ (z ↦ z³ or z⁷). Their permutation operators U_α on ℂ[2I] preserve the
base fibration and the sector set {±2, ±4}. They permute the axis projectors by exactly the 10 odd elements of type
4·1² that fix the fibre axis ⟨z⟩. That is the cycle type of the URT map read in 𝔽₅ (Corollary D(ii)).
(c) But U_α A₆₀₀ U_α⁻¹ = Σ_{g∈C′} R(g), so U_α W U_α⁻¹ = W′ ≠ W.
(d) The twin's triangle trace is −14 exactly on F3ᶜ and 0 on F3.
(e) The Galois-symmetric kinetic W_sym is built like W from the class sum over C_φ ∪ C′ (all 24 elements of order 10),
on the same four sectors. Every λ(h) and every λ(h)U_α commutes with it and permutes the E_a, and the axis permutations
so realised are exactly N. That includes all 20 six-cycles and all 10 odd involutions. W_sym's triangle trace is 4 on
every ordered triple, which is S6-blind. So only "contains N" is certified for W_sym; whether more of S6 occurs is open.

**Corollary D (OBSTRUCTION, the base slot consolidated).**
(i) FT ("the time shift permutes the five octahedral frames") is equivalent to πρπ⁻¹ ∈ N ∖ A, a six-cycle
(`s2.gate_a_frame_rule` Th 5; `s2.gate_a_ft_native_six_cycle` Th 3).
(ii) Every native source tested acts on the axes inside A, or not on the axes at all. None supplies an element of
N ∖ A:

| Source | Action on the six axes |
|---|---|
| All 14400 isometries of the 600-cell, through any of the 12 Hopf fibrations, and one fibration's stabiliser | A |
| The 24-clock's permutation symmetries (its 24 translations) | only through the dictionary D (circular) |
| W's commutant on the axis algebra (linear or antilinear, all four sheets or one) | exactly A |
| 2I-twisted intertwiners commuting with W | none exist |
| Galois maps in the standard icosian frame | types 2³ and 4·1², never a six-cycle |
| The URT map read in ℤ[φ]/(√5) = 𝔽₅, x ↦ 2x + 4 on P¹(𝔽₅) | one odd element of type 4·1², neither a six-cycle nor an involution |

The last row needs a bijection of the axes with P¹(𝔽₅) that carries A to PSL(2,5). Such a bijection is canonical only
up to N. So FT is a postulate relative to all of these.
(iii) Conditional no-go. Suppose a time-step operator X on ℂ⁴⁸ acts on the axes by FT's six-cycle c. Then XᵏWX⁻ᵏ has
triangle support F3 for even k and F3ᶜ for odd k, so XWX⁻¹ ≠ W. An FT time step cannot commute with Q55's kinetic.
It must exchange W's face system with its Galois twin's at every step.
(iv) What would derive FT is a canonical odd involution τ that exchanges F3 and F3ᶜ (W-type with W′-type, 3 with 3′).
By `s2.gate_a_ft_native_six_cycle` Th 2(c), c = c³·c⁴, so τ gives FT up to orientation. No native object tested
supplies τ.
(v) The premise that removes the obstruction is now named. Call it (GS): the Hopf kinetic is Galois-symmetric (W_sym)
instead of Q55's W. Under (GS), time steps that act on the axes by FT's six-cycles exist as symmetries of the kinetic
(C(e)). Under Q55's W they cannot (iii). Whether (GS) together with "the time step is a kinetic symmetry" forces FT
depends on the open upper bound in C(e): it does exactly when W_sym's axis-acting symmetries are N and no more of S6.
(GS) is a new choice, not Q55's construction.

## Proof

**A(d).** X E_a X⁻¹ = E_π(a) and X⁻¹WX = W give t_W(πa, πb, πc) = Tr(X E_a X⁻¹ W X E_b X⁻¹ W X E_c X⁻¹ W) =
Tr(X E_a W E_b W E_c W X⁻¹) = t_W(a, b, c). For antilinear X the right side is complex-conjugated, which changes nothing
since the values are real. So π preserves supp t_W = F3 (A(b), executed), and Stab_S6(F3) = A (A(c), executed). The
same argument applies on one sheet with t_n.

**A(b), as computed.** For distinct axes, E_a L E_b = −E_a A₆₀₀ E_b. Q55's frame satisfies B_n E_a B_n† = Ẽ_a Π_n with
Π_n = (1/10) Σ_k ω^{nk} R(zᵏ). So t_n(a,b,c) = −(1/10) Σ_k ω^{nk} N_k(a,b,c), where N_k counts the closed paths
x → xg₁ → xg₁g₂ → xg₁g₂g₃ = xz⁻ᵏ with gᵢ ∈ C_φ and x, xg₁, xg₁g₂ on axes a, b, c. These counts are integers. With
ω^{nk} = ζ₅^{(n/2)k}, the sheet values are exact in ℚ(ζ₅). Summed over the four sectors, Σ_n ω^{nk} is 4 if 5 | k and
−1 otherwise, so t_W is rational. The executed values agree with the gauge-invariant reading: two antipodal faces carry
opposite fluxes e^{∓inπ/10}, giving −2w_n³cos(nπ/10) = −φ⁴ or −φ⁻⁴, and the total is −2(φ⁴ + φ⁻⁴) = −14.

**A(e).** λ(h) commutes with every R(g), so with L₆₀₀ and every Π_n; this is executed on the table for g ∈ C_φ ∪ {z}.
The site x goes to hx, and axis(hx) = h·axis(x)·h⁻¹ (executed for all 14400 pairs). The induced permutations are
exactly A (executed).

**B.** χ₃ = 4 Re² − 1 and its Galois conjugate χ₃′ are distinct irreducible characters (exact inner products). The
class sum acts on the ρ-isotypic part of ℂ[2I] by the scalar |C_φ|·χ_ρ(c)/dim ρ. This gives 4φ for 3 and −4/φ for 3′,
so L₆₀₀ is 12 − 4φ and 8 + 4φ there. The Frobenius multiplicities of 3 and 3′ in the four sectors are exact in ℚ(ζ₅):
(1, 1, 0, 0) and (0, 0, 1, 1).

An outer α maps C_φ onto C′ (Theorem C(a)), so χ₃∘α takes the value χ₃(C′) = 1 − φ ≠ φ at c. Hence χ₃∘α = χ₃′, the
only other irreducible character of degree 3. A twisted intertwiner maps the 3-part into the 3′-part. Commuting with W
then forces it to vanish on the 3-part, which is non-zero, so X is not invertible. On sheet ±2 alone the 3′-part is 0.
For antilinear X the argument is the same, since all 2I characters are real.

**C.** The automorphisms are enumerated by generator images (orders 10 and 4), and each is checked to be a bijective
homomorphism. U_α R(g) U_α⁻¹ = R(α(g)), so U_α maps A₆₀₀ to the C′ class sum. α(z) ∈ {z³, z⁷} maps the sector n to 7n
or 3n mod 10, which permutes {±2, ±4}. axis(α(x)) = α(axis(x)) is executed for all x. W′'s triangle counts are
recomputed directly with C′. For (e): λ(h) commutes with every R(g). U_α maps C_φ ∪ C′ onto itself and permutes the
sectors, so λ(h)U_α commutes with W_sym. The induced permutations INNER[h]∘α are exactly N (executed). W_sym's triangle
counts are computed directly with C_φ ∪ C′.

**D.** (ii) collects A, B, the two constituent certificates (re-executed unmodified, exit 0), and Part 5b. (iii) is
A(d)'s computation with W replaced by XᵏWX⁻ᵏ, together with C(c): odd elements map F3 to F3ᶜ.

## Scope (the hypotheses this holds under)

- **The operator.** W is Q55's kinetic as archived: the C_φ class sum and the sectors ±2, ±4. It is rebuilt here from
  2I, not imported. The 8 → 48 isometry T is not needed.
- **The axes.** They are the six C10 subgroups. On Q55's sites, the axis of site q⟨z⟩ is ⟨qzq⁻¹⟩.
- **"Acts on the axes."** This means the operator normalises the axis algebra 𝒜. W's full commutant is
  ⊕ End(eigenspace) (dimension 36 + 400 + 256 + 36 = 728). Its elements that do not normalise 𝒜 do not act on the
  axes in this sense and are not classified. Theorem A is about the intersection of the commutant with the normaliser
  of 𝒜.
- **Linear and antilinear operators are covered. Galois-semilinear maps are not.** Field automorphisms of ℚ(ζ₅) applied
  entrywise are not ℂ-(anti)linear operators. Theorem C shows that this is exactly where the outer class lives, since
  W′ = W^σ.
- **What is proof and what is executed.** A(d) is a proof whose two inputs, supp t_W = F3 and Stab_S6(F3) = A, are
  executed. Its realisation half is executed for the 120 left translations.
- **(iii) is conditional.** It requires the time step to be realised on ℂ⁴⁸ by an operator that permutes the axis
  projectors. No such joint construction exists in the archive.
- **The URT row.** Reading φ in 𝔽₅ is an arithmetic premise: the reduction ℤ[φ] → ℤ[φ]/(√5) of the archived
  2026-11-12 observation. Only the cycle type and the coset are certified.
- **FT** is tested here against native symmetries, not against dictionary data. FR's sign classes are unchanged.

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `research_archive/2026-11-12_q55_hopf_wilson/` | Q55 kinetic: spectra, face flux e^{−inπ/10}, Ward orders, 8 → 48 isometry | THEOREM, CLOSED INTERNALLY | archive check (float); here W is rebuilt exactly and the 10 ∓ 2√5 levels are re-derived from characters |
| `research_archive/2026-11-12_hopf_time_and_axis_order/` §3 | 20 six-cycles of N in 2 of 12 order classes; URT mod 5 = x ↦ 2x + 4 ∈ PGL ∖ PSL | WORK IN PROGRESS, not on CI | §3's mod-5 observation executed here (Part 5b): type 4·1², not a six-cycle |
| `claude_team/results/2026-12-07_s2_gate_a_frame_rule` | FR; FT ⟺ T_D = T₀ | review pending | re-executed here unmodified, exit 0 |
| `claude_team/results/2026-12-13_s2_gate_a_ft_native_six_cycle` | 600-cell isometries → A; Aut(2I) outer class; 24-clock | Lead review PARTIAL | re-executed here unmodified, exit 0 |
| `claude_team/results/2026-12-06_s2_gate_a_dark_line_types` | great-icosahedron (Galois) embedding | review pending | not re-run; Theorem C identifies the Galois twin with the complementary face system F3ᶜ |
| `claude_team/results/2026-12-06_s1_hopf_c11_frame_section_scale` | A5-commutant X on the hidden 8 | review pending | different question (A5-maps on hidden 8); no overlap |
| `claude_team/cathedral_bots/source_interactions/runs/20261213T034533Z` (B2) | interaction commutant on the Q96 carrier | bot report | different carrier; no overlap |
| `s4` 3 ↔ 3′ mirror (`s4.a5_brackets_jacobi`, `s4.a5_stable_su3_census`) | registry typing vs its mirror | partial / established | consistent: Theorem B is the kinetic's own 3/3′ asymmetry |

Nothing in the archive or the team record computes W's commutant on the axes, or the triangle invariant. The fact that
the hemi-icosahedron's automorphism group is A5 is classical; it is executed here, not cited.

## What stays open

- **A canonical odd involution τ, exchanging F3 and F3ᶜ.** The only native-adjacent place where the outer class
  appears is the Galois pair (W, W′): the two class sums C_φ and C′ of 2I. A principle that treats the pair
  symmetrically (for example a Galois-covariant time step, or a kinetic built from both classes) is a new premise.
  Whether to adopt FT is on Con's decision list; the team does not decide it.
- **W_sym's upper bound.** Do W_sym's axis-acting symmetries form exactly N, or more of S6? Third order is blind
  (constant 4). Decide it with the 4th-order trace invariant, or with the linear system XW_sym = W_symX,
  XE_a = E_π(a)X for one π in each S6 class outside N. If the answer is exactly N, then (GS) plus "the time step is a
  kinetic symmetry" derives FT. One session.
- Operators that commute with W but do not normalise 𝒜 (Scope) are not classified.
- (iii) bites only once a time step is realised on the Hopf carrier. That needs P1's joined operator.
- c still waits on P1's pole (`s2.gate_a_c_obstruction`).

## Final comparison

None. No measured value is used anywhere.
