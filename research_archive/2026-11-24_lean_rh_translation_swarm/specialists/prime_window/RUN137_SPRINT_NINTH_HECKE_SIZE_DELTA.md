# RUN137 — ninth HeckeSizes conjunct at the original marked-prime caller

29 November 2026, 21:16 GMT cycle. DERIVED human scalar supplier using original native magnitude bounds, pending independent audit. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager board 21:12 assigns exactly this conjunct; retain the original pairing, all source and baseline. Mission/spine/ledger, prior RUN136, manager board, AGENTS, protocol and lightning checkpoint texts consulted. No native replacement.

## Manuscript-ready delta

At Data.IsMarked.hasType_markOperator (New/Columns/MarkedPrimeType.lean 62–64), keep the actual D, p, mark l and the RUN136 frame. Set X=logX, B=logB (a logarithmic scale, NOT the main error budget), U=logX₁, T=log B, C=P.c, x=e^X, d=o₀(p), r=ceilLogM(p), ν=orderOf c (c the existing cyclic generator), P₀=p^d, k=D.k, a=D.a, y=x^40. In Counting.HeckeSizes the ninth conjunction is a REAL inequality:
    
    (y+ν(k+1)) k P₀^(3r)+k+2 ≤ a/y.

Native scales (AdmissibleData 29–32 and Magnitudes.c_ge) give C≥64, T≥10^12 C, X≥100T, U≥10^6 X, B≥10^6 U, 6 log U≤T. In particular X≥3, x≥4, U≥2, B≥10^12 X and U^6≤B.

Three direct supplier bounds suffice:

(1) p<x₁=e^U from the SAME hΛ.4.1, d≤r from servedness, and r≤s≤32X≤U. For the latter, m=2^(e+1) and s=22(e+1) from D.m_pow, so p^s≥m since p≥2; the least exponent r is at most s. This also proves the existing HasLogUpper r (log U) estimate without needing to expand the typeclass search. Thus

    log(P₀^(3r)) = 3rd log p ≤ 3U^3 ≤ U^6/2 ≤ B/2.

The middle inequality holds since U≥2 gives U^3≥8≥6. Consequently P₀^(3r)≤e^(B/2).

(2) ν≤card Φ=f≤exp(11X+T/5+C)≤x^12 by the existing orderOf_le_card_univ, Magnitudes.hasLogBound_f and T/5+C≤T≤X/100. Also k≤D.r≤3x^5≤x^6 by Magnitudes.k_le_r and r_mem (the record field D.r is distinct from the local r). So k+1≤x^7 and ν(k+1)≤x^19≤y. Also k+2≤2x^6. All factors are nonnegative; y>0.

(3) a≥xb by Magnitudes' lower bound on Data.a, so a/y≥e^(B−39X).

Combine:
    
    (y+ν(k+1))k P₀^(3r)+k+2
      ≤ 2x^46 e^(B/2)+2x^6
      ≤ 4x^46 e^(B/2)
      ≤ x^47 e^(B/2)
      ≤ e^(B−39X)
      ≤ a/y.

The fourth inequality is exactly 86X≤B/2, implied by B≥10^12 X and X>0. This is a derivation of the original ninth conjunct using the SAME mark and parameters, with the original f magnitude estimate retained. No arbitrary large-p approximation, replacement theorem or additional premise. It does not discharge the separate sixth exponential count or primitive depth/flag/cone mathematics.

## Source and audit evidence

Exact pinned blobs checked:
- New/Columns/MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8, 15–67 (ninth proof uses hΛ.4.1, exponential B/2 and HasLogBound).
- New/TwistedHecke/Counting.lean 42f70c497698b45ac20533664cb50929222151b9, 163–166 (exact conjunct); New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48, 147–154 (actual consumer).
- New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834, 25–34, 82, 100–106 (scales, m_pow, round-up); New/Data/Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e, 16–22, 119–155, 169–177 (log bounds and positivity).
- New/Curve/LiveSum.lean 3efab3907b063bb2c59d182df981ad62862f8a1b, 31–57; New/Exchange/CrudeModularData.lean 2be49b2690280e070d21691f8a569fc81e113b2b, 77–82.

Executed 21/21 literal source anchor checks across those seven files, not Lean verification. Reproduce by fetching pinned files and checking: MarkedPrimeType contains "grw [p.cast_pow, hΛ.4.1,", "(D.logB / 2) (by simpa using D.le_of_hasLogBound)", "apply Columns.hasType_markOperator", "orderOf_le_card_univ"; Counting contains "(y + N * (k + 1)) * k * P ^ (3 * r) + k + 2 ≤ y⁻¹ * n"; TwistedHeckeType contains "HeckeSizes T.P T.o₀ N D.k D.a (D.ceilLogM p)"; AdmissibleData contains "100 * log logB ≤ logX", "1e6 * logX ≤ logX₁", "1e6 * logX₁ ≤ logB", "6 * log logX₁ ≤ log logB", "s_le : s ≤ 32 * logX", "m = 2 ^ (e + 1) ∧ s = (e + 1) * 22", "def a := D.roundUp (D.x * D.b)"; Magnitudes contains "lemma c_ge : 64 ≤ P.c", "11 * D.logX + ite u (D.logB.log / 5 + P.c) 0", "5 * D.logX + ite u 3 (-2)", "D.logB + D.logX + ite u 1 0"; LiveSum contains "def ceilLogM := p.clog D.m", "abbrev IsSmallNonsplit := p < D.x₁", "D.o₀ p ≤ D.ceilLogM p"; CrudeModularData contains "nonsplit : D.IsSmallNonsplit p". All fetched blobs matched stated hashes. Fresh GitHub job query for RUN109 46167991747 and RUN132 46292558378 returned all three jobs completed/success for each; no new Lean run or graph, refer to manager's persisted terminal receipts for theorem scope. No rh_scan/prune/reduce/auto executed locally; no source removal.

Adaptive route: direct raw estimate with p<x₁ alone leaves unknown exponent 3rd; use servedness and the common m_pow/s scale to remove both unknowns, then the sixth-power log separation bounds the entire exponential factor. The remaining polynomial prefactor no longer needs separate cyclic order estimates: reuse ν≤f and k≤D.r. This changes the remaining local frontier from ninth scalar conjunct to the separate sixth exponential count, without a new overlay. No general O(N) proof-discovery claim.

RESUME HERE / HANDOFF editor and manager: replace the ninth-conjunct OPEN scalar sentence with the three bounds and final chain above, subject to independent audit. Next if assigned: derive the distinct sixth HeckeSizes inequality N(n(k(ℓ+2)))+n+k<P₀^ℓ at MarkedPrimeType 59–61, with ℓ=ν/2, original m divisibility and p≥13; do not repeat ninth or final scalar bound. A1 primitive depth/flag/cone and intertwining remain OPEN; human RH incomplete.
