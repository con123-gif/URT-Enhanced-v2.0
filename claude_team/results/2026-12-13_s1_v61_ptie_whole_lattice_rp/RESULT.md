# Link reflection positivity of the whole 192-state P-tied v61 measure at flat links: the seven static sectors give no boundary term (C = 0 there), so the whole measure is RP iff r_t ≥ 0 and its OS space stays 256-dimensional (the full-algebra step is W18's written derivation, applied to hypotheses executed exactly here). The static doublers carry no OS states. Of the 20 range-≤1 pieces, every P-row piece is θ-even and every T- and ε-row piece is θ-odd

- Problem: P1.3 (the static part of row W19 of `s1.v61_route_consolidated_obstruction`, as proposed in W18's "What stays open" item 1 and the 22:28 REQUEST: θ(S₊) = S₋ on the seven p ≠ 0 sectors, and with it RP of the whole 192-state P-tied measure at flat links)
- Lane: s1
- Type: THEOREM (with a CLASSIFICATION of the θ-parity of all 20 pieces)
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact; archived v61 lattice, flat links, after C13, one stated reflection)
- Review: pending
- Executed: sandbox 2026-12-13 (exit 0, 46 checks, 6.9 s, under `python -W error`; numpy + python-flint `fmpq_mat`/`fmpz_mat`); `team_ci.py run --only s1.v61_ptie_whole_lattice_rp` pass (7.03 s); team CI run 49177948388 on 2e3a74d: ✅ PASS (this check 8.45 s; all s1 checks pass)
- Check: `s1.v61_ptie_whole_lattice_rp`

## Setting

The operator is P1.3c's range-≤1 neutral (1,1) join on the archived 6 × 2³ lattice (48 sites, 4 spinor components, 192
states). It is rebuilt here from `Newton_Cathedral_Full_v61.py`: the 20 pieces are exact Gaussian integers ×16. The
χ = 1 family is MASS, K_s, W_s, K_t, W_t, and each of the ties P, T, ε has ON, SI, SG, TA, TB. The archived point
reproduces v61's `wilson_operator_from_links` − M at flat links (difference 0.0).

After C13, the P-tie at flat links is (P1.3c: the P-tied temporal hops TA_P, TB_P are excluded; K_s(0) = SG(0) = 0 for N_s = 2)

  X_P = m + r_s W_s + r_t (K_t + W_t) + e_on ON_P + e_si SI_P,  all coefficients real,

with W_s(0) = −Σ_k S_k ⊗ 1, K_t(0) = P₀(T − T⁻¹)/2 ⊗ γ₀, W_t(0) = −P₀(T + T⁻¹)/2 ⊗ 1, ON_P = 1 ⊗ γ₅γ₀ and
SI_P(0) = Σ_k S_k ⊗ γ₅γ₀. P₀ is the projector onto spatially uniform functions. All of these are re-executed exactly here.
As before, a = m − 3r_s, μ_j = a + 2jr_s, e_j = e_on + (3 − 2j)e_si and e₀ = e_on + 3e_si.

**The reflection is W18's (P1.3e's), fixed before computing:** t ↦ 1 − t on the antiperiodic ring, applied to all 192
generators. It has planes 0|1 and 3|4, positive half {1, 2, 3}, sign −1 when 1 − t wraps, and the γ₀ twist
θψ(t, x) = ±ψ̄(1 − t, x)γ₀ and θψ̄(t, x) = ±γ₀ψ(1 − t, x). It is extended as an antilinear anti-automorphism. On
quadratics this gives θ(ψ̄Aψ) = ψ̄A^θψ with A^θ = Γ R A† R Γ, where R is the signed site reflection and Γ = 1 ⊗ γ₀.
Full RP means that B(Y, Y′) = ⟨Y θ(Y′)⟩ is PSD on the **whole** positive-half algebra 𝒜₊. That is all Grassmann
polynomials in the 192 generators at t = 1, 2, 3, so dim 𝒜₊ = 2¹⁹².

## Statement

**Theorem (W19, static part).** On the archived 6 × 2³ lattice at flat links:

**(i) θ-parity of every piece (CLASSIFICATION, exact, whole lattice).** For each piece Q, θ(Q₊) is compared with Q₋ on all
192 × 192 entries, where Q₊ and Q₋ are the parts inside {1,2,3} and inside {0,5,4}.
- **θ-even** (θ(Q₊) = Q₋): MASS, W_s, K_t, W_t and **every P-row piece**: ON_P, SI_P, TA_P, TB_P.
- **θ-odd** (θ(Q₊) = −Q₋ ≠ 0): **every T-row and ε-row piece**: ON, SI, TA, TB of T and of ε.
- **zero at flat links**: K_s, SG_P, SG_T, SG_E. No piece is mixed.

The 8 odd defects are linearly independent over ℚ. So for real coefficients, θ(S₊) = S₋ holds on the whole lattice
**iff every T-row and ε-row coefficient vanishes**. The compatible space is 12-dimensional (8 even, 4 zero). Exactly the 8
temporal pieces have a cross-plane part. Every on-site and spatial piece lives inside one time slice.

**(ii) The OS decomposition of the whole P-tied action (exact, identically in m, r_s, r_t, e_on, e_si).** S = S₊ + θ(S₊) + C
on the whole lattice. The cross-plane part comes from r_t(K_t + W_t) alone and is, on all 192 × 192 entries,

  C = −(r_t/16) Σ_β β θ(β),  β ∈ {d_c(1), ū_c(1), d̄_c(3), u_c(3) : c = 0, 1},

with d_c(1) = Σ_x w_c·ψ(1, x) (w_c ∈ im P₋), ū_c(1) = Σ_x ψ̄(1, x)v_c (v_c ∈ im P₊), and so on, with integer spinors. These
8 boundary generators are independent: 4 ψ-forms and 4 ψ̄-forms. **All of them are spatially uniform (p = 0).** The cross
part annihilates every one of the 168 static-sector vectors from both sides.

**(iii) The seven static sectors (exact).** On the sector with j = |p| ≥ 1 π-components, X_P acts as
μ_j + e_jγ₅γ₀ on spin, the identity on time, and K_t + W_t annihilates it. These sectors are time-local, with no temporal hop
and no cross-plane term. Their θ(S₊) = S₋ is the restriction of (i)–(ii).

**(iv) Whole-lattice RP and OS rank (from (i)–(iii) by W18's written derivation; see Proof).** Let det X_P ≠ 0. Then the
normalised P-tied measure on all 192 states is reflection positive in full, ⟨Y θ(Y)⟩ ≥ 0 for every Y ∈ 𝒜₊, **iff r_t ≥ 0**.
There is **no condition on a, r_s, e_on or e_si**. For r_t ≠ 0 the OS form has rank exactly 2⁸ = 256. That is the same rank
as the p = 0 sector alone (W18 (v)): **the seven static doublers contribute no OS states.**

**(v) Executed cross-checks on the whole lattice (exact, python-flint, 192 × 192 rational).**
- det X_P = det(p = 0 ring, 24 × 24) · Π_j (μ_j² + e_j²)^{12·C(3,j)}, with det ≠ 0, at 6 census points: (a, r_s, r_t, e_on, e_si) =
  (1 − M, R, 1, 1/3, −1/7), (2, 1/2, 3/2, −1/7, 1/2), (−1/2, 1, 1, 3, 1/5), (1 − M, R, 1, 0, 0), (1/2, 1/2, ±1, 1/3, −1/7).
  M and R are v61's frozen M_EXACT and R_EXACT.
- At the first four points (r_t > 0), the whole-lattice one-particle forms ⟨ψ θ(ψ′)⟩ and ⟨ψ̄ θ(ψ̄′)⟩ (96 × 96 each) are real
  symmetric PSD of rank exactly 4. That is 2 copies × rank 2 of the p = 0 sector (P1.3e); the static 168 states add nothing.
  PSD is decided by an exact factorisation F = F[:,J] F[J,J]⁻¹ F[J,:] through a principal minor that is positive definite
  by Sylvester. X⁻¹ maps every static vector at t ∈ {1,2,3} into its own time slice. At (1/2, 1/2, 1, 1/3, −1/7) the ψ-form
  has exact inertia (4, 0, 92), from Descartes' rule on its real-rooted characteristic polynomial.
- At r_t = −1 (1/2, 1/2, −1, 1/3, −1/7) det X_P > 0, while the whole-lattice one-particle form has exact inertia (0, 4, 92).
  It is negative semidefinite of rank 4, so RP fails already at one particle, consistent with (iv).

**Corollary (W19's static part answered; W7 and W18 extended).** After C13, at flat links, for this reflection, the P-tied
v61 measure is reflection positive **on the whole lattice** iff r_t ≥ 0, with e₀ and the static levels e_j free. RP adds no
scale, so C12 stays free. At the archived point (a = 1 − M, r_s = R, r_t = 1) it is RP for every e_on and e_si with
det X_P ≠ 0. The reconstructed OS space is the 256-dimensional Fock space End(Λℂ⁴) of the p = 0 boundary algebra. The static
doublers, which have no pole (P1.3a (ii)), also have **no states**.

## Proof

1. **Part A (native anchor, executed).** The 20 pieces are rebuilt exactly from the v61 source as in P1.3c. The archived
   point reproduces v61 D_W − M at flat links. Exactly 4 pieces vanish at flat links. The closed forms of W_s, MASS, K_t,
   W_t, ON_P and SI_P are exact integer identities.
2. **Part B (executed).** R is a symmetric signed permutation with R² = 1. It swaps {1,2,3} ↔ {0,5,4} and commutes with
   Γ, and γ₀ is real orthogonal with det γ₀ = 1. So θ is an antilinear involutive anti-automorphism that maps 𝒜₊ onto 𝒜₋.
   For each piece, A^θ = ΓRA†RΓ of its positive part is compared with its negative part on all entries. Rank of the 8 odd
   defects: 8 (`fmpz_mat`).
   - *By hand, matching the computation:* a hop F maps to the hop γ₀F†γ₀ in the same direction. For Ω_P = γ₅γ₀,
     F_a = iγ₅ and the χ = 1 hops this is +F; for iγ₀, i, γ₅ and iγ₅γ₀ (the T and ε rows) it is −F. Antiperiodic signs
     cancel in pairs across the wrap 5|0.
3. **Part C (executed).**
   - Every piece of X_P is θ-even, so θ(S₊) = S₋, by ℝ-linearity of A ↦ A^θ on real coefficients.
   - Only K_t + W_t has a cross part. Each βθ(β) is written as a Grassmann quadratic: −c bᵀ for a ψ-form β = b·ψ, and b cᵀ
     for a ψ̄-form, with c = RΓb. Then (K_t + W_t)_cross ×16 = −Σ_β(βθ(β)) entry by entry (one ratio, equal to 1). Hence
     C = −(r_t/16)Σβθ(β).
   - The boundary generators are independent, and they are orthogonal to and annihilated by every static vector.
   - The sector action of each piece is checked on all 192 momentum-basis vectors.
4. **Derivation (W18 step 3, written, not re-executed here).** It uses only: θ an antilinear anti-automorphism; S₊ even with
   θ(S₊) = S₋; −C = μΣ_β βθ(β) with μ = r_t/16 and β independent odd generators of 𝒜₊; and Top[PQ] = Top₊[P]Top₋[Q] with
   the positive generators first and Top₋[θ(P)] = κ conj Top₊[P]. Each βθ(β) is even, nilpotent and commuting, so
   e^{−C} = Σ_K μ^{|K|} Φ_K θ(Φ_K). This gives, for all Y, Y′ ∈ 𝒜₊,

     Top[e^{−S} Y θ(Y′)] = κ Σ_{K ⊆ {β}} μ^{|K|} W[Y, K] conj W[Y′, K],  W[Y, K] = Top₊[e^{−S₊} Y Φ_K].

   W18 executed this identity entry by entry on one copy (16 × 4096 kernel entries, ℚ[a, e₀, r_t]) and on 4650 × 256 entries
   for two copies. It is not executed on the whole lattice here, because dim 𝒜₊ = 2¹⁹².
5. **Rank lemma (written; valid for any even S₊).** Extend the 8 β's to a basis of the 192 positive generators (possible by
   step 3's independence check). Let Y_K be the product of all basis elements not in K.
   - If K′ ⊄ K, some β ∈ K′ occurs in both Y_K and Φ_{K′}, so Y_KΦ_{K′} = 0.
   - Y_KΦ_K is a non-zero multiple of the top monomial, and only the constant term 1 of e^{−S₊} survives.

   So the 256 × 256 minor W[Y_K, K′] is triangular for inclusion with non-zero diagonal, and W: 𝒜₊ → ℂ²⁵⁶ is onto.
6. **Conclusion.** B̃ := (Top[e^{−S}Yθ(Y′)]) = κ W diag(μ^{|K|}) W†. Let Z = B̃(1, 1) = κΣ_K μ^{|K|}|W[1,K]|², which is ±det X_P
   (non-zero by hypothesis).
   - If μ ≥ 0, B̃ is κ times a PSD form and Z is κ times a positive number. So B = B̃/Z is PSD, and κ cancels.
   - If μ < 0, the K = ∅ and |K| = 1 weights have opposite signs. Since W is onto, B̃ is indefinite, and so is B.
   - For μ ≠ 0, rank B̃ = 256. ∎

## Scope (the hypotheses this holds under)

- **One reflection.** The link reflection t ↦ 1 − t with the γ₀ twist, in the as-built gauge, extended anti-multiplicatively,
  with the form ⟨Y θ(Y′)⟩. The site reflection and gauge-composed reflections are not tested (W16). The θ-odd verdicts in (i)
  are for this reflection only.
- **Flat links, N_s = 2, after C13, P-tie.** Off flat links and N_s > 2 (the rest of W19) are not addressed. At flat links K_s
  and SG vanish, so κ_s and e_sg do not enter. TA_P and TB_P are θ-even, but C13 excludes them (P1.3c), so they are not in
  X_P. If they were present, the cross term would change, and that case is not analysed. For κ_t ≠ r_t (untied, before C13)
  K_t and W_t are still θ-even, but C is no longer of the single-μ form; not addressed here.
- **Execution.** (i)–(iii) and (v) are executed exactly on the whole lattice. (iv) for general Y, Y′ ∈ 𝒜₊ rests on the
  written derivation (step 4, executed entry by entry by W18 on one copy) and the written rank lemma (step 5), applied to
  the executed hypotheses. Its degree-1 consequences are executed at 6 census points.
- Hypothesis L, the tie rows (P1.2a/b), the C13 reading and the P-tie are premises, as in P1.3a–e and W18. No photon, charge
  or Hamiltonian identification is made, and no gate is closed. δ⋆, δ_cl and Δ are untouched. There are no fitted or measured
  inputs and no random matrices. v61's frozen M_EXACT and R_EXACT enter only as census points and in the archived anchor.

## Prior-work ledger

Searched `docs/`, `research_archive/**`, `RESEARCH_LOG.md` and `claude_team/**` for: reflection positivity, static sector,
static doubler, transfer matrix, whole lattice / 192-state RP.

| Source | Scope | Status | Executed? |
|---|---|---|---|
| W18 `s1.v61_ptie_full_link_rp` | full link RP of the P-tie on the p = 0 sector; derivation step 3; "What stays open" item 1 = this result | THEOREM, CI pass, review pending | cited: derivation (step 4 here) and its entry-by-entry verification |
| P1.3e `s1.v61_tied_link_rp` | one-particle link forms at p = 0: P passes, ε and T fail | CLASSIFICATION, CI pass, review pending | cited (reflection, factor order); its one-particle rank 2 per copy is recovered here on the whole lattice |
| P1.3c `s1.v61_all_ties_reduced_norm`, P1.3a `s1.v61_wilson_family_pole` | the 20 pieces; C13 excludes TA_P, TB_P; static sectors have no temporal hop | established (STATE.md) | builder re-used and re-executed (Part A); static closed form re-executed (Part C) |
| `s1.v61_route_consolidated_obstruction` | branch table; W19 OPEN (off flat links; larger lattices) | OBSTRUCTION, CI pass, review pending | its table is **not** edited (review pending); this result answers W19's static part only |
| `research_archive/urt_reflection_positive_wilson_kernel.py`, `urt_link_reflection_geometry_no_go.py`, `urt_triangular_gauge_site_os_factorization.py`, `urt_interacting_overlap_os_boundary_audit.py`, `urt_admissible_gauge_invariant_os_audit.py` | free Wilson/overlap kernels and gauge weights on the reflected (staggered) Cathedral lattice; reflection classification there | archived | read (docstrings); different lattice and objects, no tied v61 join |
| `Newton_Cathedral_Full_v61.py` (l. 1901, 2188, 2416) | scope notes: "does_not_prove interacting fermion RP"; overlap RP fails a gauge-measure test | archived | read; overlap, not the tied Wilson measure |

No archived file executes reflection positivity of the whole tied v61 lattice measure. No shared-Queue item was taken.

## What stays open

1. W19's remaining part: off flat links (C13 at a non-flat background) and N_s > 2, where K_s and SG no longer vanish and the
   static sectors acquire spatial kinetic terms.
2. The site reflection, and the T-tie at real holonomy through a θ-compatible gauge (W16). By (i), every T- and ε-row piece
   is θ-odd for this reflection, so any RP for those ties needs another reflection.
3. C12. Whole-lattice RP leaves e₀, the static levels e_j and the coupling normalisation free. The scale principle is still
   a premise call for Con or the Lead.
4. Reading off the positive transfer matrix on the 256-dimensional OS space and its Hamiltonian is a construction, not done
   here (as in W18).

## Final comparison

None. No measured value is used or compared.
