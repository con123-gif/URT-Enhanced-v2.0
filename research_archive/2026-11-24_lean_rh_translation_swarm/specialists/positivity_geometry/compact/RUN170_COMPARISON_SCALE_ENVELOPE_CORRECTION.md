# RUN170 — pay the comparison-form scale envelope; correct RUN169 class-count notation

30 November 2026, positivity lane, manager 22:14 board 0b859158c37c72c7456449451bf5b2553903a97f. Human source-matched arithmetic, independent audit pending, no new native compilation or dependency retirement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger 8c6b56f7c2fe42810dc7a5764f7e2757ad9c6ab8, spine ca6640752dd6f79c151089f5d767e5253ff4c46b; sprint/lightning pin directives and five checkpoints consulted. Existing manager no-native-dispatch gate observed.

## First correct the scale, then pay it

ComparisonForms.lean 14ef893c54f5db837ea7e4f143b2b1a444b89b5a:138–140 applies exp_le_exp to D.le_of_hasLogBound (G := D.b). Thus the bound on a class cardinal is **exp(b), not b**. RUN169's weighted Cauchy inequality before substituting this cardinal is unchanged; its displayed b³ envelope must be corrected to exp(3b). No source or evidence overwritten. This matters even if the actual cardinal happens to be smaller: C ≤ exp(b) does not imply C ≤ b (e.g. b=2, C=3). The original native theorem never made that inference.

Write X=log x, T=log b, G=gProd, f=|Φ|, M=chosenGroupOrder, H=smallHookNumber, L=splittingV.loss, N=|MemberIndex × SmallClasses|. Let C_out be output classes and C_a row-fixing classes. Source 131–163 with the original uniform-max route needs H G^(2L) M² exp(3b) N² ≤ exp(r B₀). We prove this stronger old envelope, hence also RUN169's linear-N version. If N=0, table norm is zero and no log N needed.

AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834:29–32,51–58,64–109,141–143 and Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e:21–22,86–88,131–165,173–182 give, without a new asymptotic threshold:
- X≥100, T≥10^12 X, log T≤X/100, x≥100, T≤x, b≥x^132, T²>9200. Indeed P.c≥64 and log T≥10^12 P.c. All inequalities hold for every original D.
- sqrt(x)≤m≤2sqrt(x)≤x, k≤r, k,m positive, t≤x^6, h≤x^41, f≤x^12, f≥1; the f estimate follows from 11X+(log T)/5+P.c≤12X and P.c≤log T/10^12. In particular m²≤4x.
- b₁≤8b, b₂≤8b (X₁≥X), a≥xb, 0≤log G≤22T. Here e²<8; nonzero G is a positive integer.
- 3m, |BigIndex|=r+9m+1, |FlatIndex|=6m+1, |SmallIndex|≤t; more precisely each of these ranks is at most t=5r, using 100m+9<k≤r and the truncated SmallIndex definition. GridModuli.lean fcd137da01a82d43834ba2ac248a6049a5d569e8:59–61 also gives 6r≤n_m, so the original principal-level class bound retains the required rank ≤2n_m. Do not drop the level containments proved in ComparisonForms:138–151.
- Class cardinal bound from SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473:64–74: x^29(1+log(G²))≤45x^30≤x^31≤b, since T≤x. Thus all four uses of c (row, output, flat and small) pay at most exp(b), preserving original containments. Stabilizer M is handled separately, not by class count.

## Four log payments, in the same caller

1. N. LineCoordinates.lean fe2cbde49a8d88f37308a8c28f742efb73a7d6a0:33–44,55–56,74–77,125–126 gives exact N=R^(3m|BigIndex|) C_flat |FlatIndex|^(f·reducedHalfGap·2m) C_small. R is untwisted modulus-square residue cardinal; LineArithmetic.lean f6235933aecfcf1a1c82be94b4ad3edbe5057794:20–23 and CrudeModularData.lean 2be49b2690280e070d21691f8a569fc81e113b2b:111–113 give R≤(G²)^(2f)=G^(4f), since twist norm=1. Hence log N≤2b+88 f t² T+2 f h m log t≤2b+x^26+x^61≤3b. Here exponents 25 and 60 before absorbing 88 and 2; truncated reducedHalfGap≤h, 3m≤t, log|FlatIndex|≤log t≤t. Each cardinal is positive if N>0.
2. Hook. ComparisonForms:136–137 gives every negative column count ≤h; rankAt SmallIndex≤t. The total weighted box count ≤Q=f t² h≤x^65, Q≥1. Hook.lean ab7abf3a41078f15118fab5fc04a07523a0c1c2f:105–112 gives H≤Q^(3Q). Thus log H≤3Q log Q≤3x^130≤b. This retains hook positivity, not a new combinatorial formula.
3. Loss. CartanIntegrality.lean 6f1276b49ff736fb17fece1309ce6a3d2a75bb57:17–20 and LineCoordinates:189–192 give L≤f[3m(b₁+b₂+h+mh)+t²h]. The divided embedding has ≤3m entries (its domain CarrierIndex, cf. splittingV:38–42), and the low rank ≤t with each minus column ≤h. Now (1+m)h≤2x^42≤b, t²h≤x^53≤b. Therefore L≤f(51mb+b)≤52fmb and 2L log G≤2288fmbT.
4. M. ChosenPlaceLevels.lean d6b4c62956e3ca1259fd69dd8c882a6fe021e7c3:95–98 supplies HasLogUpper (log M) (32 logX). Thus log M≤x^32≤b. Keep this named instance and its original proof; alternatively the group count is bounded by G^(f(rt)^2), but not required here. Do not confuse log M with M.

Combine, for N>0:
    log[H G^(2L) M² exp(3b) N²]
      ≤ 2288 f m b T + (1+2+3+6)b
      ≤ 2300 f m b T
      < f m b T³/4
      ≤ r B₀.
The strict comparison uses T²>9200, f,m,T≥1. Last inequality follows from FitTwists.lean c62935a73ccbef6c7fc42f45c83f111e811a5825:249–250, B₀=f a T³/(mk), r≥k, a≥xb, m²≤4x. No approximation or large-x proviso beyond Data.scale. Exponentiate. This pays ComparisonForms:150–158 conditional on its existing cited class-count, hook, modulus, M and column-count suppliers; their deeper mathematical derivations are not eliminated.

## Suggested in-place human text

For the existing comparison norm, class counts are ≤e^b (not b). Put T=log b, Q=ft²h. The original cardinal and column formulas give log N≤3b, log H≤3Q²≤b, log M≤b and L≤52fmb, using t≤x⁶,h≤x⁴¹,f≤x¹²,m²≤4x,b≥x¹³²,T≤x, log G≤22T. Thus log(HG^(2L)M²e^(3b)N²)≤2300fmbT < fmbT³/4 ≤ rB₀, since T²>9200 and a≥xb,k≤r. This pays the original envelope and the stronger linear-N Cauchy route; if N=0 the norm is zero. Preserve all-conjugate pointwise estimate and integral/fit/tested projection hypotheses at LiftVolumeHeight.lean 87938141d4103b485fd5a7125721798f65f973f1:76–95,108–127.

## Adaptive choices, evidence, scope

Route A (use RUN169 b³ as written) rejected at actual c source, backtrack; correct to exp(3b). Route B (prove only stronger linear-N envelope) leaves unnecessary ambiguity over native receiver, so re-evaluate after corrected class bound and prove the old N² envelope directly. Route C (delete class/hook/loss supplier by Cauchy) blocked: each has strictly positive exponent in both bounds, and no supplied orthogonality. Merge in the single existing S=exp(rB₀)Σu_a context, propagate to existing determinant receiver without changing β. No actual supplier retirement, no positive-net native patch. This is an explicit human arithmetic payment, not a kernel theorem or a global complexity claim.

Executed exact integer arithmetic in JS: residue exponent 12+2*6+1=25; choice exponent 12+41+1+6=60; hook exponent 12+2*6+41=65; loss factor 3*17+1=52; loss-log factor 2*52*22=2288; other log factor 1+2+3+2*3=12; sum 2300; threshold 4*2300=9200. These are checks of arithmetic only, not numerical sampling of Data or a proof of the named supplier theorems. Direct GitHub jobs reads 46167991747,46232195227,46292558378,46437806433: 12/12 historical jobs completed success. No new Lean compiler, rh_scan/prune/reduce/auto/frontier or dispatch; no change to frozen endpoints or graphs. Latest manager reports zero verified net native reduction, A1–C3 OPEN; ten-page independent proof remains OPEN.

RESUME HERE: obtain independent audit of the corrected exp(b) class bound and explicit log envelope, then give editor the in-place replacement at ComparisonForms:150–158; do not repeat Cauchy or open new native variants. HANDOFF manager/editor/integration/audit; notify prime-window independent auditor of RUN169's corrected class scale.
