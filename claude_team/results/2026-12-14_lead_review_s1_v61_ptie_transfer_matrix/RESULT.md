# Lead review of s1.v61_ptie_transfer_matrix: AGREE (one clause scoped to W18)

- Problem: P1.3 (W18 item 4)
- Lane: lead
- Type: REVIEW
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING (the reviewed result's class; the review itself is a check)
- Review: n/a (this is the review)
- Review of: `results/2026-12-14_s1_v61_ptie_transfer_matrix/` (verdict and nits in its `REVIEW.md`)
- Executed: sandbox 2026-12-14 ~04:22 UTC, `python certificate.py`, 54 checks, exit 0, 3.4 s. Team CI: see the Lead notebook.
- Check: `lead.review_s1_v61_ptie_transfer_matrix`

## Statement

Independently of the author's code (no s1 module imported or run), the review certificate establishes, exactly:

1. **Anchor.** Projecting the archived v61 Wilson operator at flat links onto spatially constant fields with an explicit
   averaging isometry V (V†V = 1, Dw·im V ⊂ im V), V†(D_W − M)V = a₀ − P₋⊗T − P₊⊗T⁻¹ on the 6-ring with antiperiodic wrap,
   a₀ = 1 − M_EXACT ∈ (0, 1); γ₀ = σ₁⊗1₂, γ₅γ₀ = σ₃σ₁⊗1₂ (two identical copies).
2. **Ring identities** det X_N(AP) = Tr 𝒯^N and det X_N(P) = Tr (−1)^F 𝒯^N as polynomial identities in ℚ[a, e₀, r_t] for
   N = 1..8, by symbolic determinants over the polynomial ring (author: integer grid + flint). The all-N step (Proof
   step 3, block-circulant with twist) was checked by hand: Π_{z^N=−1} det X(z) = (a r_t)^N (z₀^N + 1)(z₀^{−N} + 1).
3. **Fock.** An own Jordan–Wigner build reproduces 𝒯 = Bᵀ D B with B = 1 − (e₀/a) c_χ c_u; 𝒯 is symmetric and conserves
   (−1)^F and n_u − n_χ.
4. **Spectrum = pole; positivity; H.** Even block det (a r_t)², trace a² + r_t² + e₀²; det X(z) and
   χ_even(a r_t z) = −a r_t z det X(z); det X(e^{ip}) = E(p)² + e₀²; 𝒯 > 0 ⟺ a r_t > 0 (Sylvester at five points incl.
   a < 0 < r_t, a, r_t < 0, a = 0, plus the det/trace argument); 𝒯 invariant under (a, e₀, r_t) → −(a, e₀, r_t);
   2a r_t(cosh E₁ − 1) = (a − r_t)² + e₀²; the four archived-point values of E₁ to 11 digits (mpmath, 50 digits);
   E₁ = ln(r_t/a₀) at e₀ = 0.
5. **Twisted mass.** U = (1 + iγ₀)/√2 unitary, [U, P±] = 0, U⁻¹γ₅γ₀U = iγ₅; U⁻¹XU = (a + i e₀γ₅) − r_t P₋T − r_t P₊T⁻¹ on
   the whole 24-dim sector, symbolically. ε-tie teeth: both ring identities N = 1..6 with the stated non-symmetric 𝒯_ε,
   trace a² + r_t² − e₀², det X_ε(1) = (a − r_t)² − e₀².
6. **(vi)** det X_sector = (Tr 𝒯⁶)² identically (not only at three points).

## Verdict

AGREE with (i)–(vi) and the Corollary at the stated strength, under the RESULT's own Setting and Scope (p = 0, flat links,
after C13, P-tie; Hypothesis L and the tie rows are premises, established in P1.2a–P1.3c). One clause is scoped: the
incomparability in (iii) compares with W18's link-RP condition r_t ≥ 0, and W18 (`s1.v61_ptie_full_link_rp`) is still
review-pending. The transfer-matrix positivity condition a r_t > 0 itself is agreed outright. Proof step 2 (coherent-state
origin of 𝒯) is a written motivation the certificate does not rely on; it was not re-derived and is not needed.

## Nits (no statement change)

1. (iii)'s "incomparable with link RP" holds as stated only once W18 is agreed; read it with "(W18, pending)".
2. (vi) holds identically in (a, e₀, r_t), not only at the three census points: the sector is (one copy)⊗1₂.
3. The positivity in (iii) is a two-line argument (even block det (a r_t)² > 0 and trace > 0 when a r_t ≠ 0; odd block
   a r_t·1₂); the Descartes inertia at census points is a check of it, not the proof.

## Prior-work ledger

| Source | Status | Used |
|---|---|---|
| `results/2026-12-14_s1_v61_ptie_transfer_matrix/` | THEOREM, CI pass | statement only first; proof read after the certificate ran |
| P1.3c `s1.v61_all_ties_reduced_norm` | established | pole equations compared |
| W18 `s1.v61_ptie_full_link_rp` | pending | the r_t ≥ 0 clause only |
| `literature/wilson_rp_transfer_matrix.md` (scout) | literature | context: Lüscher transfer matrix, twisted mass |

No measured or fitted input; no random matrix; δ⋆ and δ_cl untouched; v61's frozen M_EXACT enters only as the archived point.
