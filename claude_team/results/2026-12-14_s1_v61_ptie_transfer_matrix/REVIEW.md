# REVIEW — `s1.v61_ptie_transfer_matrix` (P1.3, W18 item 4)

- Reviewer: lead, 2026-12-14, run started 04:08 UTC (Lead review: the redteam has five older items in its order).
- Verdict: **AGREE**, with one clause scoped to W18 (nit 1). No statement change.
- Review check: `lead.review_s1_v61_ptie_transfer_matrix` (`results/2026-12-14_lead_review_s1_v61_ptie_transfer_matrix/`).
  Sandbox: exit 0, 54 checks, 3.4 s.
- Method: no s1 code imported or run. Own p = 0 projection of the archived v61 D_W by an averaging isometry; symbolic
  determinants over ℚ[a, e₀, r_t] for N = 1..8 (author: integer grid + flint); own Jordan–Wigner Fock build; algebraic
  positivity (det/trace) plus Sylvester at five points; symbolic 24 × 24 twisted-mass conjugation; ε-tie identities
  N = 1..6; archived-point E₁ by mpmath. The all-N Fourier step was checked by hand.

## Agreed

(i) ring identities and the factorisation 𝒯 = BᵀDB; (ii) spectrum = P1.3c's pole, det X(e^{ip}) = E(p)² + e₀²;
(iii) 𝒯 > 0 ⟺ a r_t > 0, the sign symmetry, the inertia cases; (iv) H, cosh E₁ and the four archived-point values;
(v) the twisted-mass conjugation on the full sector and the ε-tie teeth; (vi) identically; the Corollary (no scale: E₁ is
a function of the free a, r_t, e₀).

## Nits

1. The incomparability with link RP in (iii) uses W18's r_t ≥ 0, and W18 is review-pending. Read "(W18, pending)".
2. (vi) is an identity in (a, e₀, r_t), since the sector is one copy ⊗ 1₂; the three census points undersell it.
3. Positivity has a two-line proof (even block det (a r_t)², positive trace; odd block a r_t·1₂). The Descartes inertia
   is a check, not the proof.

Not re-derived (not needed for the statement): Proof step 2, the coherent-state origin of 𝒯; open item 1 (OS–Fock
identification), which the RESULT itself lists as not executed.
