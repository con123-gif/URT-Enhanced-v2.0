# RUN138 — remaining scalar HeckeSizes conditions at the original marked-prime caller

29 November 2026, 22:16 GMT cycle. DERIVED source-matched human scalar proof; independent audit pending. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Pinned lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. No new Lean declaration, no source removal, no build dispatch.

## Manuscript-ready replacement paragraph

At Data.IsMarked.hasType_markOperator (MarkedPrimeType.lean 56–67), retain the same served prime p≥13, mark l, Data D and cyclic frame from RUN136. Write X=logX, B=logB (not the error budget), T=log B, x=e^X, d=o₀(p), r=ceilLogM(p), h=placeOfInt(-p), c=h^d, ν=ord(c), ℓ=ν/2, P₀=p^d, k=D.k, a=D.a, κ=x^(-14), y=x^40. Since d is odd and m is a power of two, m | ord(h)=dν implies m | ν by coprimality. Thus ν≥m≥2B: X≥100T, B≥2, and m≥e^(X/2)≥B^50≥2B. The scale chain also gives B≥10^12 X, X≥3 and x≥4. By the same native magnitude estimates used in RUN137, ν≤f≤x^12, 1≤k≤x^6 and 1≤a≤e^(B+X+1). In particular ℓ≥1 and ℓ+2≤2ν. For the original sixth NATURAL inequality, work in reals via the order-preserving inclusion:
    
    ν a k (ℓ+2)+a+k ≤ 2ν a k(ℓ+2) ≤ 4ν²ak
      ≤ exp(B+31X+1+log 4) < exp(2B) ≤ exp(ν) < 3^ν = 9^ℓ ≤ P₀^ℓ.

The first inequality uses a+k≤2ak and ν(ℓ+2)≥2. Strictness uses 31X+1+log 4<B from B≥10^12 X and X≥3, and e<3 with ν>0. The last comparison uses p≥13 and d≥1. This proves exactly the sixth conjunct, with the original ℓ and no independently chosen cycle.

Reuse the same bounds to finish the other inexpensive conjuncts rather than reopen a new counting construction. Because m>1, p≥2 and p^m≥m, 1≤r≤m≤2√x≤x, and 1≤d≤r. Native hundred_mul_m_le_k implies 2r≤k. Since x≥4, κ≤1≤y; the actual alternating frame gives ℓ+ℓ=ν. For C_H=2((k+k²)dν²)+2 (the seventh-conjunct coefficient, not Parameters.c), the same bounds give C_H≤4x^37+2; hence 6C_H+2≤24x^37+14≤38x^37≤x^40=y. Also ν≥2 implies 2(ν+2)k/y≤4x^(-22)≤x^(-14)=κ. Together with RUN137's ninth inequality and RUN136's final scalar estimate νa(P₀^(-2r)+r²/(kP₀))≤128 markExponent(l) B/(mp), every one of the ten HeckeSizes scalar conjuncts now has an explicit human derivation at the original caller. This does NOT prove the depth, flag/cone count, divisibility/intertwining or geometric primitives in Columns.hasType_markOperator; those remain OPEN.

## Adaptive route and surviving premises

The raw bound on νak(ℓ+2) leaves a huge a≈e^B, so an estimate using only ν≤f cannot prove the sixth conjunct. Backtrack to the actual served-prime divisibility; preserve the original odd d, 2-power m and ord(h)=dν. This yields ν≥2B, paying the entire exponential via the two equal half-cycle factors 9^ℓ=3^ν. Once the exponential comparison is paid, the same ν≤x^12, k≤x^6 and r≤m≤x state supplies the seventh/eighth and first four conjuncts with no new hypothesis or alternative pairing. Merge only these scalar bounds for the same D and l; do not merge distinct marked frames. No new theorem overlay, no claim of general O(N) proof discovery or code compression. Original compact pairing remains preferred (RUN135). All existing source and frozen endpoints preserved.

## Executed source checks and actual receipts

Latest mission blob d659bda372380d2f4ce11ced0abb469a0bff9e64; spine 5b374cf701680e85f149249365f12042cc4a6cf4; ledger e075e5cae453ea467ae81a0b2de56e96723dde84; manager board 0a7334f5cca1f92175b312b4680819abe79934be; previous RUN137 9eb557a60a68bf2f940a80ef092406ef5bb73310. Latest manager assignment sixth follows completed ninth; ledger still describes ninth as OPEN, so send both RUN137 and this delta to editor. Mission, protocols and five lightning checkpoint texts consulted. Source anchors actually checked via connector on immutable pin (literal substring checks, not Lean proof validation), 28/28 matched:
- MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8, lines 19–26,54–67: m_dvd_orderOf; P.thirteen_le_of_chiK_ne_one; orderOf_le_card_univ; "orderOf c),"; D.m_even.two_dvd.trans hs; le_of_dvd (orderOf_pos _) hs; D.logB * 2 ≤ D.m; le_self_add.trans_eq e; apply Columns.hasType_markOperator (9).
- New/TwistedHecke/Counting.lean 42f70c497698b45ac20533664cb50929222151b9, 163–166: ℓ + ℓ = N; N * (n * (k * (ℓ + 2))) + n + k < P ^ ℓ; 6 * (2 * ((k + k ^ 2) * (d * N) * N) + 2 :) + 2; 2 * (N + 2) * k / y ≤ κ (4).
- New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834, 25–32: 100 * log logB ≤ logX; 1e6 * logX ≤ logX₁; 1e6 * logX₁ ≤ logB; m = 2 ^ (e + 1); 2 * exp (logX / 2); 3 * exp (5 * logX) (6).
- New/Data/Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e, 16–22,119–155,169–177: 64 ≤ P.c; 100 * D.m ≤ D.k; 11 * D.logX + ite u (D.logB.log / 5 + P.c) 0; D.logB + D.logX + ite u 1 0; lemma k_le_r (5).
- New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a, 19–28: D.m ∣ orderOf (D.placeOfInt (-p)) (1).
- New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48, 146–152: HeckeSizes T.P T.o₀ N D.k D.a (D.ceilLogM p) ℓ x y z (1).
- New/Curve/LiveSum.lean 3efab3907b063bb2c59d182df981ad62862f8a1b, 31–57: def ceilLogM := p.clog D.m; D.o₀ p ≤ D.ceilLogM p (2).

Actual fresh GitHub job queries for 46167991747 (RUN109) and 46292558378 (RUN132) returned three completed/success jobs each (pick/run/record). No new Lean replay, rh_scan/prune/reduce/auto or graph extraction executed here. Source checks are not independent audit. Native terminal scope remains that established by existing accepted receipts, not the new human proof. No dependency retired.

## RESUME HERE / HANDOFF

Editor/manager/audit: replace the scalar OPEN sentence in §2 of LIVE_PROOF_SPINE with the above combined scalar estimates, including RUN137, subject to independent mathematical audit. Do not count this as A1 closure. Next distinct mathematical bottleneck, if manager confirms no overlap: actual New/TwistedHecke/Counting.lean finrank_excessCond_le_volume (49–115), inspect the precise cone/count interface consumed by the original pairing, retaining all hypotheses. Do not repeat the now-derived scalar conditions or overlay the native pairing. Human RH reconstruction OPEN.
