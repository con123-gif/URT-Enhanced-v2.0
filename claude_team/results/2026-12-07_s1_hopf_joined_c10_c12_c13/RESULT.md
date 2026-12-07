# C10, C12, C13 on the Hopf finite set: C13 and C12 cut nothing (the dressed source pole is the same for every lift on the C11-Q60 locus, and g stays free); C10 empties the set unless the gauge charges are fractional (n/12 per site); the charge-resolved residue takes 6 values on the 14 certified orbits

- Problem: P1.4h (Hopf route; P1 acceptance 3: the nonlinear constraints C10, C12, C13 on the finite set PC₄ ∧ C ∧ C11-Q60)
- Lane: s1
- Type: OBSTRUCTION + CLASSIFICATION
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox 2026-12-07 08:22 UTC (exit 0, 20 checks, 6.2 s; Part 0 re-executes P1.4g's certificate in full);
  `team_ci.py run --only` pass (6.89 s); team CI run 47780314037 on 0c4d413: ✅ PASS (this check 10.24 s)
- Check: `s1.hopf_joined_c10_c12_c13`

## Setting

The finite set is P1.4g's: general A5 lifts T = Σ_{n=±2,±4} (λ_nP_nF′P_h + μ_nP_nF′XP_h) of the hidden 8 into the Hopf charge
sheets (P1.4e), with PC₄ (product compatibility on the ±4 channels), C (λ₋ₙ = conj λ_n, μ₋ₙ = conj μ_n) and C11-Q60
(c·Gram_count(T) = d·Gram_count(faces) on H8, i.e. T is an isometry in the native metrics c on 2I and d on the faces, with
c = d/a). P1.4g certified 14 ℤ5-orbits of it (completeness not claimed). The joined operator is the Yukawa (off-diagonal)
join that MAP_SPEC's C10 row describes:

  H_T = [[K_s, g T†], [g T, W]]   on   H8 ⊕ (charged sheets ±2, ±4 of C(2I)),   W = L_600 = 12 − Σ_{c∈C_φ} R(c) (Q55).

K_s is any Hermitian source operator on H8 (independent of the links) and g is the overall coupling (C12). C10, C12 and C13
are read as recorded in MAP_SPEC §3: C10 = the Schur complement W − g²T(E − K_s)⁻¹T† (equivalently the joined operator)
keeps gauge covariance and both Ward orders; C12 = the coupling normalisation is fixed by a native principle; C13 = a
gauge-invariant pole with a non-zero gauge-invariant residue.

## Statement

1. **The lift-independence theorem (C13, C12).** (a) Exact over ℚ: the χ₄-isotypic projector E4 = (1/30)Σ_g χ₄(g)L(g) of
   C(2I) has rank 16, L_600E4 = 15E4, and ker(L_600 − 15) = im E4 exactly. im E4 lies 4 + 4 + 4 + 4 on the sheets
   n = ±2, ±4 and nowhere else. So, by Schur, **every** A5-equivariant T: H8 → C(2I) satisfies L_600T = 15T (the whole 8-dim
   lift space, not only the finite set). (b) Hence, on the C11-Q60 locus (T†T = P_h natively), for every K_s, g and
   E ∉ {15} ∪ spec K_s: T†(E − W)⁻¹T = P_h/(E − 15), and the dressed source propagator is

     G_ss(E) = [E − K_s − g²P_h/(E − 15)]⁻¹,  the same for every lift T.

   More strongly, H_T and H_T′ are unitarily equivalent by diag(I, U) with [U, W] = 0, for any two lifts on the locus. So
   every spectral functional is lift-independent: pole positions, total residues, determinants, sea energies and the spectra
   of both Schur complements. In particular it does not see the 2I metric c. (c) Corollary. On each K_s-eigenspace
   (eigenvalue κ) the dressed poles solve (E − κ)(E − 15) = g², with residues Z = (E* − 15)/(2E* − κ − 15) (Z₊ + Z₋ = 1).
   C13 holds at every point of the finite set for every g ≠ 0, so **C13 cuts nothing**. The poles move strictly
   monotonically with g², and nothing in C10–C13 fixes g, so **C12 stays open: g is a free modulus**. So is K_s.
2. **C10, classified.** The source is a global object (MAP_SPEC §4.2; no site field). The matter gauge group is Q55's
   U(1)¹² (site phase α_i, charge n on sheet n, generators Q_i), allowed to change by sheet-wise global shifts
   Q_i → Q_i + Σ_n c_{i,n}P_n (these commute with W at every link configuration). A5-covariance of the generators forces
   c_{i,n} = c_n (A5 is transitive on the 12 vertices).
   - (a) *Inert source, link-independent T.* Covariance of the Schur complement needs [D(α), TG_sT†] = 0 for all α ∈ ℝ¹².
     The 48 (sheet, vertex) characters are distinct, so TG_sT† is diagonal in the basis δ_{n,i}. Its image lies in im E4. But
     (Lδ_{n,i})(q_i) = 12 − 2cos(πn/5) ≠ 15, so no δ_{n,i} lies in im E4. Hence TG_sT† = 0 and T = 0 (G_s = (E − K_s)⁻¹ for
     large E).
   - (b) *Transported T and a source with a gauge charge.* The constant gauge directions act trivially on the links, so
     (N + C)T = Tq with N = Σ nP_n and C = Σ 12c_nP_n. C11-Q60 makes T injective, so q = T†(N + C)T, which commutes with A5,
     so q ∈ End_A5(H8 ⊗ ℂ) ≅ M₂(ℂ) has at most 2 eigenvalues. **With integral charges (the compact torus), c_n ∈ ℤ**, and the
     effective charges e_n = n + 12c_n are pairwise distinct, because 2, −2, 4, −4 are distinct mod 12. So im T is graded
     sheet by sheet. Each piece has dimension ≤ dim(im E4 ∩ sheet n) = 4, so T lives on exactly two sheets. There PC₄ forces
     T = 0 (all 6 pairs, Gröbner over ℚ(ζ₁₀); this re-verifies P1.4f item 2). **So PC₄ ∧ C11-Q60 ∧ C10 = ∅** on the whole
     set, not only on the certified orbits. Directly, at each of the 14 certified orbits, T†P_{|2|}T = (a₂P3 + b₂P5 + s₂S)/a
     has both eigenvalues strictly inside (0, 1) (arb), so im T is not even graded by |n|.
   - (c) *The only A5-covariant escape.* For an inert source, (N + C)T = 0 forces c_n = −n/12. Then Σ_iQ′_i = 0 on the
     charged sheets, every T is covariant, and both Ward orders hold at the Lie-algebra level (ℝ¹²). But n/12 ∉ ℤ, so this
     is **not** a representation of the compact torus U(1)¹²: exp(2πiQ′_i) = e^{−2πin/12} ≠ 1 on the other sites of sheet n. A
     non-A5-covariant integral shift (a declared base site, MAP_SPEC §4.2's localisation k) also works, and is excluded as
     a declared choice.
3. **The charge-resolved residues, classified on the certified orbits (C13 data).** The per-channel self-energy operators
   T†P_{|n|}T = (a_nP3 + b_nP5 + s_nS)/a are gauge-invariant (P_n commutes with every D(α) and D′(α)) and A5-equivariant. With
   scalar K_s, the residue of tr P_{|n|}(E − H_T)⁻¹_mm at a dressed pole is Z·ω_{|n|}, where ω_{|n|} = tr T†P_{|n|}T and
   ω_{|2|} + ω_{|4|} = 8. ω_{|2|} takes **exactly 6 distinct values** on the 14 certified orbits:

   | orbits | a = d/c | ω_{\|2\|} | eigenvalues ν₊, ν₋ of T†P_{\|2\|}T |
   |---|---|---|---|
   | P1, P3 (10 pullbacks) | 6 | 4 − 4√5/15 = 3.403715206… | (5 + √5)/10, (3 − √5)/6 |
   | P2, P4 (10 pullbacks) | 6 | 4 + 4√5/15 = 4.596284794… | (5 − √5)/10, (3 + √5)/6 |
   | N1–N4 (20 non-pullbacks) | 6 | 5.456850346387… | 0.8902277714…, 0.4739848152… |
   | A1, A2 | 3.772674497466… | 5.077486349548… | 0.8044030506…, 0.4649685368… |
   | B1, B2 | 9.411559337921… | 3.882816689939… | 0.8617437383…, 0.1089604342… |
   | D1, D2 | 50.415766164613… | 1.522954879065… | 0.3717043885…, 0.0090343313… |

   The pullback rows are exact: (a₂, b₂, s₂) = (3 + 3√5/5, 3 − √5, 0) and its Galois conjugate. So **even PC_all** (the 20
   pullbacks, c = d/6) leaves the charge-resolved residue two-valued, and the two values are swapped by √5 ↦ −√5. Every
   ω is strictly between 0 and 8, so the residue is non-zero on both channels.

**OBSTRUCTION.** Acceptance 3 on the Hopf route's finite set comes out as follows. Under C10 with integral, A5-covariant
gauge charges it is **empty**. In the one A5-covariant reading where C10 survives (fractional charge n/12 per site, not a
torus character), **nothing is cut**: the set stays a family (the 14+ orbits × g > 0 × K_s). The total pole and residue are
lift-independent, and the charge-resolved residue depends on the orbit. In neither case does P1 yield a fixed pole or
residue. The only native number in the dressed pole is the bare charged eigenvalue 15; g (C12) and K_s are free.

## Proof

Item 1(a) is executed exactly: integer 120×120 matrices for N4 = 30E4 and A, with N4² = 30N4, tr = 480, AN4 = −3N4 and
rank(L − 15) = 104 (flint). The charge dimensions come from tr(E4R(z^k)) = 4χ₄(z^k) by an arb-enclosed inverse DFT. χ₄ is
read off Re g = cos(θ/2), and its irreducibility is checked by Σχ₄² = 120. Schur: H8 has A5-character 2χ₄ (P1.4a), so an
equivariant map lands in the χ₄-isotypic part. Item 1(b) is linear algebra. (E − W)T = (E − 15)T gives the resolvent
identity. For the unitary equivalence, let T, T′: H8 → im E4 be isometries. Then V = T′T† maps im T isometrically onto
im T′. Extend V by an isometry between the 8-dim complements inside im E4, and by the identity on im E4^⊥. The result U is
unitary, [U, W] = 0 (W = 15 on im E4 and U preserves its complement), and UT = T′. So diag(I, U)H_Tdiag(I, U)† = H_T′. Item
1(c) is the 2 × 2 pole equation of G_ss.

Item 2(a): the D(α) are diagonal in the δ_{n,i} basis, with characters α ↦ e^{inα_i}, distinct for distinct (n, i). So their
commutant is the diagonal matrices. A diagonal M has im M spanned by those δ_{n,i} with M_{n,i} ≠ 0. If im M ⊂ im E4, each
such δ_{n,i} would be an L-eigenvector with eigenvalue 15. But C_φ ∩ ⟨z⟩ = {z, z⁻¹} (executed), so (Lδ_{n,i})(q_i) =
12 − ζⁿ − ζ⁻ⁿ, and |ζⁿ + ζ⁻ⁿ| ≤ 2 < 3. Item 2(b): the constant gauge direction gives dα = 0, so covariance at a = 0 reads
G(c)H_TG(c)† = H_T. Its off-diagonal block is (N + C)T = Tq. The dimension count uses item 1(a) (4 per sheet) and
End_A5(H8 ⊗ ℂ) ≅ M₂(ℂ) (P1.4f lemma; A5-invariant subspaces have dimension 0, 4 or 8). The two-sheet step is the executed
Gröbner check B2 (powers of all four coordinates lie in the ideal, for each of the 6 sheet pairs). B3 evaluates the
|2|-parts of P1.4g's embedded Gram polynomials on the Krawczyk boxes. The split has no cross terms (executed), and
a₂P3 + b₂P5 + s₂S ≅ [[a₂, √15 s₂], [√15 s₂, b₂]] ⊗ I₄ (S² = 15P_h, S swaps 4₃ and 4₅). If im T were P_{|2|}-invariant,
T†P_{|2|}T would be a projector. Item 2(c): (N + C)T = 0 with T ≠ 0 on all four sheets forces C_n = −n. A5 gives
c_n = −n/12. Item 3: interval evaluation at the 14 boxes (class equality to 10⁻³⁰, separation > 10⁻³), and exact
evaluation over ℚ(ζ₁₀) at P1.4g's 4 pullback representatives.

## Scope (the hypotheses this holds under)

- The lift space is P1.4e's (8-dim), and the finite set and its 14 certified orbits are P1.4g's. Items 1 and 2(a)–(b) hold
  on the whole C11-Q60 locus, resp. the whole set PC₄ ∧ C11-Q60, by the general arguments. Item 3 is a classification of
  the **certified** orbits only. Completeness of P1.4g's list is still open: farm job `s1-pc4-c11-groebner` timed out at 300 min without an answer.
- The join is the Yukawa form H_T with a link-independent K_s. Source-function joins and nonlinear source maps are not
  covered.
- C10: the matter gauge action is Q55's D(α) up to sheet-wise global shifts. That these are the only shifts commuting with
  W at every link configuration is argued, not executed. The source is global, not a site field. The generators are
  A5-covariant. The joined Ward identities themselves are not executed; they follow from covariance by MAP_SPEC §4.1.
- C13 is read through the source propagator and the charge-resolved (P_n-traced) matter propagator. ω_{|n|} as a residue
  uses scalar K_s. For non-scalar K_s the residues refine to tr(P_nTΠ_jT†).
- Item 1(b)'s unitary equivalence is a text proof. Its hypotheses (L E4 = 15E4, ker(L − 15) = im E4, T†T = P_h on the
  locus) are certified (A3–A4 here; P1.4f Part J; P1.4g).

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|
| `research_archive/2026-11-12_q55_hopf_wilson/` (Q55) | L_n spectra, L = 15 on the 2I four, ΣK_n = 15P_h for the bare T; kinematic Ward identities; RESUME: "joint sourced interaction and physical pole" open | archive THEOREM | archived; L E4 = 15E4 re-derived here independently over ℚ |
| `research_archive/2026-11-12_q60_hopf_h64_frame/` (Q60) | one complex-linear charge-2 map cannot intertwine ±2, ±4; joined Ward contacts, pole/residue open | archive | archived |
| `research_archive/2026-11-13_q60_charge_tensor_ward/` | minimal charge-matched degrees (1,1,2,2): "the four sectors must not all be sourced linearly" | archive | archived; item 2(b) proves the linear case fails at the level of C10 for this set, with the mod-12 sharpening and the fractional escape 2(c) |
| `results/2026-12-04_s1_map_spec/` (P1.1) | C10–C13 as recorded; §4.1 (Ward orders from covariance), §4.2 (declared localisation k) | **established** | CI pass |
| `results/2026-12-06_s1_hopf_eigen15_a5_type/` (P1.4a) | V_n¹⁵ = 4; C13 "sees only 15‖C(y,y)‖²" in the state reading | pending review | sandbox + CI |
| `results/2026-12-06_s1_hopf_c_product_compatibility/` (P1.4d) | "C12 is the datum itself; C13 sees only gλ²" (per-sheet) | pending review | sandbox + CI |
| `results/2026-12-07_s1_hopf_fibre_star_c3/` (P1.4f) | C3 (linear ℤ10) ∧ PC₄ ⟹ T = 0 via the ≤ 2-sheet lemma; Gram = aP3 + bP5 + sS | pending review | sandbox + CI; item 2 re-verified here (B2) |
| `results/2026-12-07_s1_hopf_pc4_c_real_points/` (P1.4g) | 14 certified C orbits, a values | pending review | re-executed here (Part 0) |
| archive grep: "Schur relaxation" (27 files), "joined propagator", "dressed pole", "fractional charge", "charge-resolved residue" (0) | the Q56 Schur relaxation is the 190-cochain/64-history one; Q111/Q115 fractional charges are Q96's, unrelated to the n/12 here | — | — |

No shared-Queue item was taken. The Q60 line in the shared log is related prior work, read for provenance only.

## What stays open

- **The C10-compatible class.** With integral charges, C10 allows only joins whose image is graded by charge. With
  T injective, that is at most two sheets linearly, so the other two charges need a nonlinear source map. This is the
  (1,1,2,2) charge transport of the Q60 charge tensor: y ↦ T₂y on +2, its conjugate on −2, and a quadratic C₄(y, y) ∈
  Hom_A5(Sym²H8, V₄¹⁵) (P1.4a: 3-dim) on +4, with its conjugate on −4. Next concrete attempt: write the joined operator of
  that class (the cubic vertex ψ₄†C₄(y, y) + h.c. replaces the Yukawa block) and test whether C10 holds there with the
  integral source charge 2. Then impose C11 and PC on its (2 + 3)-dim complex coefficient space.
- C12 (g) and K_s are not fixed by anything in C10–C13 on this route. The candidate native source operator is the native
  source action of R2/C6. Not examined here.
- Whether the fractional n/12 reading has a native meaning, for example as the per-site share of a charge spread uniformly
  over the 12 Hopf base points. This is a discrete datum of the same kind as MAP_SPEC's open C3′. It is recorded for Con,
  not decided here.
- Completeness of the finite set. The saturated farm Gröbner basis timed out. The cheaper route is the 130 × 130
  multiplication matrix of a on P1.4f's unsaturated zero-dimensional basis. Also open: the observed extra involution (P1.4g).

## Final comparison (measured values, if any; never used upstream)

None. No measured or fitted value enters. δ⋆ and δ_cl do not enter.
