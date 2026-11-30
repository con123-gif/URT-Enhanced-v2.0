# RUN163 — independent audit of corrected comparison scale (RUN170)
30 November 2026, manager 23:14 GMT assignment, board blob 1a6680476104f81921610e3d82e2b0d95d7b80bd. SCOPED HUMAN ARITHMETIC ACCEPTED, contingent on original named suppliers. No new Lean compile or source subtraction. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
 
Intake mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger d85764c33fe042f727063ecbef51828fb6b77a27, spine fde268a162f0f7e028957b11e7b2f9bbfc6e60 (11315 whitespace words at direct read; manager earlier 11322). Reviewed five lightning checkpoints and manager-assigned RUN170 blob f3ae257dd324d3bfcafc5356305764dec1d96395. This note supersedes only the erroneous numerical substitution in my RUN162, not its weighted Cauchy argument.

## Correct the actual caller
ComparisonForms.lean:138–140 applies exp_le_exp to D.le_of_hasLogBound; class cardinal is bounded by exp(b), NOT b. The RUN162 b³ assertion must be withdrawn (C=3,b=2 is a counterexample to that inference). Preserve C_out Σ_a C_a² before substitution. With E=exp(rB₀), u_a=weylNormSq(σ∘ζ_a), S=E Σ_a u_a and N=|MemberIndex × SmallClasses|, the correct audited intermediate bound is
    H ||gl ζ||²_σ ≤ H G^(2L) M² exp(3b) N S.
Here G=gProd, L=(splittingV j 1).loss, M=chosenGroupOrder, H=smallHookNumber. The original max-table route uses N². Prove its larger scalar envelope, which simultaneously pays the linear estimate since N≤N² for natural N. N=0 gives zero directly; no logarithm of zero. All conjugates, line scale and stabilizer premises unchanged.

## Independent scale derivation
Use X=log x, T=log b. Data.scale, c_ge give X≥100, T≥10^12 X, log T≤X/100, P.c≤X/(100·10^12), so x≥100, 1≤T≤x, b≥x^132, T²>9200. AdmissibleData m_mem gives √x≤m≤2√x and m²≤4x; 2√x≤x. Magnitudes gives k≤r, k>0, f≥1 and log f≤11X+log(T)/5+P.c≤12X. From r≤3x^5, t=5r≤15x^5≤x^6; h=2r^8≤2·3^8 x^40≤x^41. Magnitudes upper bounds give b₁,b₂≤e²b<8b (logX₁≥X), lower a≥xb; 0≤log G≤22T. These estimates hold for every original D, not merely eventually in x.

Rank bounds from GridModuli:59–61: 100m+9<k≤r, t=5r, |BigIndex|=r+9m+1; |CarrierIndex|=3m, |FlatIndex|=6m+1 and |SmallIndex|=r+max(t−9m−1−r,0) are all ≤t. The last follows from t≥r even with truncated subtraction. Original output/row/flat/small level containments and rank≤2 n_m are those in ComparisonForms:138–151; retain them, with 6r≤n_m. SizeEstimates:64–74 with modulus G² gives log bound x^29(1+2log G)≤45x^30≤x^31≤b, using T≤x. This pays all four original applications of c by exp(b); it does not establish the class-count theorem independently.

Four payments at the same D,j:
1. N=R^(3m |BigIndex|) C_flat |FlatIndex|^(f·reducedHalfGap·2m) C_small, exactly from the finite index definitions. R=card((untwistedModulus 2).ResRing)≤(G²)^(2f) by norm_mul_gProd_pow_mem_modulus, twist_one_spec and Modulus.card_resRing_le. For N>0 every factor is positive. Therefore log N≤2b+88 f t² T+2 f h m log t≤2b+x^26+x^61≤3b. Here f t² T≤x^25, f h m log t≤x^60 because log t≤t, and 88,2≤x. Both x^26 and x^61 fit together under x^132 for x≥100.
2. Q=f t² h≥1 bounds Σ_τΣ_{i<rank SmallIndex} i colsMinus(τ,i), by ComparisonForms:136–137 and rank bound. Hook.hookNumber_le yields 1≤H≤Q^(3Q), so log H≤3Q log Q≤3Q²≤3x^130≤b. No replacement of hook positivity or formula.
3. L is the exact sum in CartanIntegrality:17–20. The divided embedding has domain CarrierIndex hence cardinal≤3m; LineCoordinates:189–192 bounds the positive column sum by b₁+b₂+h+mh. The small rank and minus columns give the second term ≤t²h. Thus L≤f[3m(b₁+b₂+(1+m)h)+t²h]≤52fmb since (1+m)h≤2x^42≤b, t²h≤x^53≤b, m≥1. Consequently 2L log G≤2288fmbT.
4. ChosenPlaceLevels:95–98 explicitly provides HasLogUpper (log M) (32X), not a bound M≤x^32. Since M is a positive integer, 0≤log M≤x^32≤b.

Merge those payments at original N² envelope:
    log(H G^(2L) M² exp(3b) N²)
       ≤ 2288 f m b T + (1+2+3+6)b
       ≤ 2300 f m b T < f m b T³/4 ≤ r B₀.
Indeed 2·52·22=2288, f m T≥1, T²>4·2300=9200; B₀=f a T³/(mk), a≥xb≥m²b/4, r≥k>0. Exponentiating proves original scalar payment and hence the corrected weighted Cauchy version. At ComparisonForms:131–163 this supplies the budget inequality before using the per-point norm; it does not remove the lineScale, delta-form, classAut or class containment suppliers. At LiftVolumeHeight:108–127 retain the fixed gl, all-conjugate S, surjectivity, testedness, integral receiver, determinant nonzero and fit-family hypotheses. This is an arithmetic payment under existing theorems, not a proof of those deeper theorems.

## Source readback and executed checks
Direct pinned reads, with GitHub blob IDs:
- New/Rows/ComparisonForms.lean 14ef893c54f5db837ea7e4f143b2b1a444b89b5a:1–85,131–163.
- New/Rows/LineCoordinates.lean fe2cbde49a8d88f37308a8c28f742efb73a7d6a0:20–77,120–128,180–195.
- New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834:25–145.
- New/Data/Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e:1–200.
- New/Exchange/GridModuli.lean fcd137da01a82d43834ba2ac248a6049a5d569e8:49–65.
- New/Rows/LineArithmetic.lean f6235933aecfcf1a1c82be94b4ad3edbe5057794:15–34.
- New/Columns/SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473:60–78.
- Lib/GLn/SchurModule/Hook.lean ab7abf3a41078f15118fab5fc04a07523a0c1c2f:100–116.
- New/Rows/CartanIntegrality.lean 6f1276b49ff736fb17fece1309ce6a3d2a75bb57:1–32.
- New/Data/ChosenPlaceLevels.lean d6b4c62956e3ca1259fd69dd8c882a6fe021e7c3:88–101.
- New/Exchange/CrudeModularData.lean 2be49b2690280e070d21691f8a569fc81e113b2b:106–116.
- New/Selmer/FitTwists.lean c62935a73ccbef6c7fc42f45c83f111e811a5825:245–253 (initial Endgame path 404; corrected from pinned tree).
- New/Rows/LiftVolumeHeight.lean 87938141d4103b485fd5a7125721798f65f973f1:108–127.

Executed independent JS integer controls (not a substitute for derivation; no repeated weighted vectors):
```js
const checks={
 fieldExponent:11n*500000000000000n+1000000000000n+5n<=12n*500000000000000n,
 scaleExponent:1000000000000n>=132n,
 lossAbsorb:2n*100n**42n<=100n**132n&&100n**53n<=100n**132n,
 tableAbsorb:100n**26n+100n**61n<=100n**132n,
 hookAbsorb:3n*100n**130n<=100n**132n,
 strictScale:1000000000000n**2n*100n**2n>9200n,
 classConstant:1+2*22===45,
 residueExponent:12+2*6+1===25,
 choicesExponent:12+41+1+6===60,
 hookExponent:12+2*6+41===65,
 lossConstant:3*(8+8+1)+1===52,
 lossLog:2*52*22===2288,
 additiveLog:1+2+3+2*3===12,
 total:2288+12===2300,
 strict:4*2300===9200,
 correction:3>2 && 3<1+2+2**2/2
};
if(Object.values(checks).some(x=>!x))throw Error("arithmetic");
```
All sixteen listed checks evaluated true across two executed batches. Direct historical workflow jobs reads RUN109 46167991747, RUN119 46232195227, RUN132 parser 46292558378 and literal 46437806433: 12/12 completed success. These are historical jobs, no new compile.

## Adaptive route and editor handoff
Backtrack from RUN162 b³ upon actual c read; keep weighted Cauchy but choose old N² envelope, since it dominates corrected N and pays the unmodified native caller. After class scale, branch into table/hook/loss/M; reuse existing source size instances rather than rebuild class counting; merge only same D,j,T, then substitute B₀ once after exact summation. All four quantitative payments are now explicit and independently accepted at the scoped level. No claim that globally shared scale/size suppliers are redundant, consistent with manager RUN137. No new rh_scan/prune/reduce/auto/frontier, native overlay, dispatch, graph retirement or O(N) proof discovery claim. Original matched 76144 lines and zero verified net subtraction unchanged; full independent proof and ten-page target open.

**RESUME HERE / HANDOFF editor, manager:** integrate the accepted corrected envelope once at the existing comparison-norm passage, deleting the false b³ substitution if present, and retain original level/size/integral/testedness suppliers. For next specialist cycle follow manager's actual new root-reachable assignment; do not repeat the norm audit or try to retire shared scale suppliers.
