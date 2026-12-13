# Full link reflection positivity of the P-tie at p = 0, executed with no cited lemma: the whole positive-half Grassmann form factors through the 16-dimensional boundary algebra with kernel diag((r_t/2)^|K|), so the P-tied measure is RP iff r_t ≥ 0 for every real a and e₀. W7 is upgraded from one-particle to full RP, and W18 is answered

- Problem: P1.3 (row W18 of `s1.v61_route_consolidated_obstruction`: replace the cited Osterwalder–Seiler/Lüscher lemma for the P-tie by an executed positivity proof)
- Lane: s1
- Type: THEOREM
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (exact; archived v61 lattice, flat links, p = 0 sector after C13, one stated reflection)
- Review: pending
- Executed: sandbox 2026-12-13 (exit 0, 36 checks, 10.8 s, under `python -W error`; numpy + python-flint `fmpq_mpoly`/`fmpq_mat`); `team_ci.py run --only s1.v61_ptie_full_link_rp` pass (11.42 s); team CI run 49172508940 on ccdbfc1: ✅ PASS (this check 19.37 s; all s1 checks pass)
- Check: `s1.v61_ptie_full_link_rp`

## Setting

P1.3c Cor. 2 and P1.3e (both cited, CI-certified there) put the P-tie, after C13 at flat links, on the p = 0 sector of the
archived 6 × 2³ lattice in the form

  X = A ⊗ 1 − r_t P₋ ⊗ T₆ − r_t P₊ ⊗ T₆⁻¹,  A = a + e₀ γ₅γ₀,  P± = (1 ± γ₀)/2,

on the 6-slice antiperiodic ring, with a = m − 3r_s and e₀ = e_on + 3e_si real. In the v61 spinor basis γ₀ = σ₁ ⊗ 1₂,
γ₅ = σ₃ ⊗ 1₂ and γ₅γ₀ = σ₃σ₁ ⊗ 1₂ (Part A, exact). So the 24-dimensional p = 0 sector is **two identical copies** of a
12-dimensional 2 × 2 ring ("one copy" below). The measure is the Grassmann Gaussian e^{−ψ̄Xψ}, with
⟨Y⟩ = Top[e^{−S}Y]/Top[e^{−S}] (independent of the generator ordering).

**The reflection is P1.3e's, fixed before computing.** It is the link reflection t ↦ 1 − t on the antiperiodic cover, with
planes 0|1 and 3|4 and positive half {1, 2, 3}, and the γ₀ twist θψ(t) = ψ̄(1 − t)γ₀, θψ̄(t) = γ₀ψ(1 − t). It is extended to
the Grassmann algebra as an **antilinear anti-automorphism** (θ(YZ) = θ(Z)θ(Y)). **Full RP** means that the form
B(Y, Y′) = ⟨Y θ(Y′)⟩ is Hermitian PSD on the **whole** positive-half algebra 𝒜₊. That is every Grassmann polynomial in the
fields at t = 1, 2, 3: dimension 2¹² = 4096 for one copy and 2²⁴ for the p = 0 sector. At degree 1, B is P1.3e's pair of
one-particle forms with its calibrated factor order ⟨F θF⟩ (re-derived here, Part E).

Basis used for the proof: the γ₀ eigenbasis u = ψ₀ + ψ₁, d = ψ₀ − ψ₁, ū = ψ̄₀ + ψ̄₁, d̄ = ψ̄₀ − ψ̄₁ (rational and invertible).
Then ψ̄Xψ = ψ̄′X″ψ′ with on-site block [[a, −e₀], [e₀, a]]/2, the forward hop −r_t/2 on d only and the backward hop −r_t/2
on u only (checked symbolically). θ on the new generators is **derived** from the v61-basis definition by linearity, and
comes out as u ↔ ±ū, d ↔ ±d̄ between the halves.

## Statement

**Theorem (W18).** For all real a, e₀, r_t, on one copy:

**(i) OS decomposition (symbolic, identically in a, e₀, r_t).** S = S₊ + θ(S₊) + C, where S₊ holds the 16 terms inside
{1, 2, 3}, θ(S₊) is exactly the 16 terms inside {0, 5, 4}, and the 4 cross-plane terms satisfy

  −C = (r_t/2) Σ_β β θ(β),  β ∈ {d(1), ū(1), d̄(3), u(3)},

the four boundary generators. For the ε-tie (Ω = γ₅), θ(S₊) ≠ S₋ (teeth; P1.3e (i)).

**(ii) Factorisation through the boundary algebra (executed entry by entry).** For all Y, Y′ ∈ 𝒜₊,

  Top[e^{−S} Y θ(Y′)] = κ Σ_K (r_t/2)^{|K|} W[Y, K] · conj W[Y′, K],  W[Y, K] = Top₊[e^{−S₊} Y Φ_K],

with K over the 16 subsets of the boundary generators, Φ_K their ordered product, and κ = 1 in the ordering used
(θ(top₊) = κ·top₋). Executed as all 16 × 4096 entries of the boundary kernel, as polynomial identities in ℚ[a, e₀, r_t]
(2646 non-zero). Independently cross-checked against Wick's theorem (determinants of X″⁻¹, no factorisation used) on all
89,401 entries ⟨Y θ(Y′)⟩ with deg Y, deg Y′ ≤ 3, at four census points: (a₀ = 1 − M, 1/3, 1), (2, −1/7, 3/2), (−1/2, 3, 1)
and (a₀, 1/2, −1).

**(iii) The boundary map has full rank, identically.** For Y_K = (all positive generators except those in K),
W[Y_K, K′] = 0 unless K′ ⊆ K, and W[Y_K, K] = ±1. So W has a unitriangular 16 × 16 minor and rank W = 16 for every
(a, e₀, r_t). Moreover the W-row of Y_K is ±e_K for |K| = 1, and is supported on {K, ∅} for |K| = 2.

**(iv) RP holds iff r_t ≥ 0.** From (ii) and (iii), for every real a and e₀:
- the unnormalised form Top[e^{−S} Y θ(Y)] is ≥ 0 on all of 𝒜₊ **iff r_t ≥ 0**;
- Z = Top[e^{−S}] = det X″ identically, so det X = 4⁶ Σ_K (r_t/2)^{|K|} W[1, K]². This is an exact weighted sum of
  squares, ≥ 0 for r_t ≥ 0. When det X ≠ 0, ⟨Y θ(Y)⟩ ≥ 0 for all Y **iff r_t ≥ 0**;
- for r_t < 0, RP fails for **every** real (a, e₀), whatever the sign of Z. The unnormalised form is κr_t/2 on Y_K with
  |K| = 1, and κ((r_t/2)² + W[Y_K, ∅]²) on Y_K with |K| = 2, and these have opposite signs.

For r_t ≠ 0 the form has rank exactly 16 = dim End(Λℂ²): the reconstructed OS space of one copy is 16-dimensional.

**(v) The p = 0 sector (two copies, 48 generators).** The same holds with 8 boundary generators, 256 subsets, κ₂ = 1 and
rank 256 = dim End(Λℂ⁴). Executed: θ(S₊) = S₋ (32 + 32 terms); −C = (r_t/2)Σ βθ(β) over the 8 boundary generators; κ₂ = 1;
the 256 × 256 unitriangular minor; and the kernel identity for all 256 K on every Y′ of degree ≤ 3 or ≥ 21 (4650
monomials, 23,145 non-zero entries, as polynomials). For the remaining Y′ the identity is the derivation in the Proof,
which uses only the executed hypotheses. Its sign bookkeeping is verified entry by entry on one copy.

**Corollary 1 (W7 → full RP, W18 answered).** After C13, the P-tie's e₀γ₅γ₀ is reflection positive in full (not only at
one particle) for this reflection, at p = 0 and flat links, iff r_t ≥ 0, with **no condition on e₀ or a**. W7's FAMILY
verdict stands: e₀ free. RP adds no scale, so C12 stays free (P1.3d's cone argument, now at full strength). At the
archived point (a₀ = 1 − M, r_t = 1) the measure is RP for every e₀.

**Corollary 2 (factor order).** On non-zero entries ⟨θ(Y′) Y⟩ = (−1)^{deg Y}⟨Y θ(Y′)⟩, so the opposite order makes the
odd sector negative. This is P1.3e's calibration, now shown as one entry of the full form (executed at the archived point).

## Proof

Everything below is executed by `certificate.py` except the five-line derivation in step 3, which is written out here
in full. The derivation is the Osterwalder–Seiler argument, proved here rather than cited. It is verified entry by entry
on one copy (step 4) and on 4650 × 256 entries for two copies.

1. **Part A (native anchor).** v61 gammas; v61 D_W − M at flat links leaves p = 0 invariant and equals a₀ − P₋T₆ − P₊T₆⁻¹
   there (float < 10⁻¹², as in P1.3e); γ₅γ₀ = (σ₃σ₁) ⊗ 1₂ exactly.
2. **Part B (symbolic, ℚ[a, e₀, r_t]).** X″ = Q′XP′ entry by entry. θ derived on generators and checked to be an
   involution. The 36 action terms split 16/16/4. θ(S₊) = S₋ as Grassmann quadratics. −C = (r_t/2)Σβθ(β). The ε-tie fails.
3. **Derivation (any even E₊; homogeneous Y, extended by linearity).** Let E₊ = e^{−S₊} and μ = r_t/2.
   - θ is an anti-automorphism, so θ(E₊) = e^{−θ(S₊)} = e^{−S₋}, and e^{−S} = E₊ θ(E₊) e^{−C}, all factors even.
   - Each βθ(β) is even, nilpotent and commuting, so e^{−C} = Π_β(1 + μβθ(β)) = Σ_K μ^{|K|} Φ_K θ(Φ_K). This uses
     Φ_{K∪β}θ(Φ_{K∪β}) = Φ_K βθ(β) θ(Φ_K) = Φ_Kθ(Φ_K) βθ(β).
   - Move the even θ(E₊) to the right. The two signs (−1)^{|K||Y|} cancel, giving
     E₊θ(E₊)Φ_Kθ(Φ_K)Yθ(Y′) = E₊YΦ_K · θ(Φ_K)θ(Y′)θ(E₊) = E₊YΦ_K · θ(E₊Y′Φ_K).
   - With the positive generators ordered first, Top[PQ] = Top₊[P]·Top₋[Q] for P ∈ 𝒜₊, Q ∈ 𝒜₋, and
     Top₋[θ(P)] = κ conj Top₊[P]. Hence Top[e^{−S}Yθ(Y′)] = κ Σ_K μ^{|K|} W[Y, K] conj W[Y′, K].
4. **Part C (one copy, parametric).** E₊ = Π(1 − τ) over S₊, and R = Π(1 − τ) over S₋ ∪ C (486 and 2646 coefficients,
   fermion-number neutral). For every Y′ ∈ 𝒜₊ (4096) and K (16), Top₋ of the Φ_K-component of Rθ(Y′) equals
   κμ^{|K|}W[Y′, K]. Since Top[e^{−S}Yθ(Y′)] = Σ_K W[Y, K]·Top₋[(Rθ(Y′))_K] (split of the top monomial), this proves (ii)
   for one copy **without using step 3**. The unitriangular minor (iii) is checked as polynomials. Z = κΣ_K μ^{|K|}W[1,K]².
5. **Part D (independent).** X″⁻¹ is computed exactly (flint) at four census points. Every entry with deg ≤ 3 is
   recomputed by Wick (sign of the reordering into ψψ̄ pairs times a determinant) and agrees with the factorisation.
6. **Part E.** The kernel is diag(μ^{|K|}) and κ² = 1. The |K| = 1 and |K| = 2 rows are checked as polynomials, which
   gives the r_t < 0 failure for every (a, e₀). Z = det X″ identically: both have degree ≤ 12 in each variable and agree on
   the 13³ grid {−6..6}³. The degree-1 blocks at the archived point are symmetric PSD of rank 2 (P1.3e recovered). The
   16 × 16 minor has det ±1 there. Factor order as in Corollary 2.
7. **Part F (two copies).** Generators are laid out positive copy 0 | positive copy 1 | negative copy 0 | negative copy 1.
   E₊ and R are products of the one-copy elements, with the interleaving sign (−1)^{#neg₀·#pos₁} for R. The hypotheses,
   the minor and the sampled identity are as stated in (v). ∎

From (ii) and (iii): B̃ := (Top[e^{−S}Yθ(Y′)]) = κ W diag(μ^{|K|}) W^†, with W^† surjective onto ℂ¹⁶. So B̃ is PSD iff every
κμ^{|K|} ≥ 0, i.e. iff r_t ≥ 0 (κ = 1). Normalisation divides by Z = det X″ ≥ 0.

## Scope (the hypotheses this holds under)

- **One reflection.** The link reflection t ↦ 1 − t with the γ₀ twist (P1.3e), in the as-built gauge, extended
  anti-multiplicatively, with the form ⟨Y θ(Y′)⟩. The site reflection and reflections composed with gauge transformations
  are not tested (W16). A multiplicative extension would change B by (−1)^{k(k−1)/2} on degree-k arguments and is not tested.
- **p = 0 sector, flat links, after C13, P-tie.** The ε- and T-ties already fail at one particle (P1.3e). The seven static
  p ≠ 0 sectors, and with them RP of the whole 192-state lattice measure, are **not** claimed here: by P1.3a (ii) they have
  no temporal hop, so C = 0 there, but their θ(S₊) = S₋ is not executed (W19). Nothing off flat links.
- **Two copies.** Full entry-by-entry execution is for one copy. For the p = 0 sector, the identity on all Y′ rests on the
  written derivation (step 3) plus the executed hypotheses, minor and 4650 × 256 sampled entries.
- Hypothesis L, the tie rows (P1.2a/b) and the C13 reading are premises, as in P1.3a–e. No photon, charge or Hamiltonian
  identification is made, and no gate is closed. δ⋆, δ_cl and Δ are untouched. There are no fitted or measured inputs and no
  random matrices. v61's frozen M_EXACT enters only as one census point (a₀ = 1 − M) and the archived anchor.

## Prior-work ledger

Searched `docs/`, `research_archive/**`, `RESEARCH_LOG.md` and `claude_team/**` for Osterwalder, Seiler, transfer matrix,
full RP, and Grassmann / fermion reflection positivity.

| Source | Scope | Status | Executed? |
|---|---|---|---|
| P1.3e `s1.v61_tied_link_rp` | one-particle link forms of the tied pieces at p = 0; P-tie Hermitian identically, PSD at census; full RP cited (OS/Lüscher) | CLASSIFICATION, CI pass, review pending | cited (setting, reflection, calibration); its open item 2 is this result |
| `s1.v61_route_consolidated_obstruction` | branch table; W7 (one-particle), W18 OPEN | OBSTRUCTION, CI pass, review pending | W18 answered here; the table itself is not edited (review pending) |
| P1.3c `s1.v61_all_ties_reduced_norm`, P1.3a `s1.v61_wilson_family_pole` | the p = 0 form after C13; static p ≠ 0 sectors | established (STATE.md) | cited (setting; scope) |
| P1.3d `s1.v61_os_single_pole_clock` | archived OS region; c_t = r_t; cone argument for C12 | CLASSIFICATION, review pending | cited (Corollary 1) |
| `research_archive/urt_reflection_positive_wilson_kernel.py` | untied free Wilson/overlap kernel on the *reflected Cathedral* lattice; cross-reflection Grassmann cone | archived | read; different lattice, untied, no tie |
| `research_archive/urt_anisotropic_overlap_os_region.py` | free overlap OS region (c_t, r_t, M) at zero spatial momentum | archived | read; untied (used via P1.3d) |
| `research_archive/urt_reflection_positive_gauge_action.py` | site OS positivity of a compact Wilson **gauge** action by S₊ + θS₊ + S₀ | archived | read; bosonic gauge action, different lattice |
| `research_archive/urt_os_reflection_phase_selector.py`, `urt_quasifree_gibbs_merger.py`, `urt_domain_wall_pv_os_obstruction.py`, `urt_temporal_link_coherence_obstruction.py` | determinant-line phase; quasi-free Gibbs merger; PV reflection obstruction; link-coherence gap | archived | read (docstrings); unrelated objects |

No archived file executes Grassmann-level (full) RP for any tied v61 join. No shared-Queue item was taken.

## What stays open

1. RP of the whole v61 measure: the seven static p ≠ 0 sectors (θ(S₊) = S₋ with their spatial Wilson terms and residual
   ε/T directions) and off flat links (W19). The same factorisation applies verbatim once θ(S₊) = S₋ holds there (C = 0
   since there is no temporal hop), so it is a one-session check if the Lead wants it.
2. The site reflection, and the T-tie at real holonomy through a θ-compatible gauge (W16).
3. C12. Full RP leaves e₀ and the coupling normalisation free. The scale principle is still a premise call for Con or the
   Lead (P1.3f; cross-route item 4 of the v61 consolidation).
4. The 16-dimensional OS space (256 for the sector) is the Fock-space End(Λℂ²) of a positive transfer matrix. Reading off
   the transfer matrix and its Hamiltonian (and whether e₀γ₅γ₀ acts as a twisted mass there) is a construction, not done
   here.

## Final comparison

None. No measured value is used or compared.
