# RUN154 — exact interval surplus pays lowest K-type dominance

30 November 2026; positivity geometry, manager 06:12 assignment. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, pinned sprint mission 1bcc460bf4a9049ab7897dba26b610ab463236ec; board e54dd29347470d784801c5351a6b9587203826bf, spine d4f50b658ece981798dafcab6991909968f59f9b, ledger 401c90e4052efb09b3c387290c0e2e06bbdb0e85. Five linked URT checkpoints inspected. RUN153 185263ea5f455b537818d72acf99f57fe934eb25 retained.

## Replace the dominance premise in RUN153, not the whole proof
Actual theorem HCParam.HasGap.isKDominant_lowestKType in Lib/DiscreteSeries/FlenstedJensen/FlenstedJensenInvariance.lean (blob 46f4a4931a139742e73fc43f519da651ed680233); its use in flenstedJensen_eq_of_accretive is explicit. Definitions in RepresentationDefs.lean 40–44, 87–98 (94fea15fbc65ed74c2a44e83dda2cd423d39fbea); doubling identity CasimirBound.lean 120–125 (f47bbb602c8e77086cbc4506f6580739716dd2b7). MinorEquivariance.lean 062b3ebed0519f48edeb7853533ed8ccdda4370a consumes the exact dominance orientation. No new analytic or representation hypothesis.

Let l be the original HasGap parameter: finite index set, injective integer l, l_k+|n|−1 even, opposite-sign gaps >=2h in absolute value. Let i,j have the same sign and l_i>l_j. Set d=l_i−l_j; s and o count, respectively, same-sign and opposite-sign indices k with l_j<l_k<l_i. Write R for twoRho with all indices and C for twoRho restricted to the common sign. Since every exterior index has identical contribution at i and j, each interior index contributes 2 to R_i−R_j, and the two endpoints each contribute 1. In C only the s interior same-sign indices and the two endpoints remain. Thus R_i−R_j=2(s+o+1), C_i−C_j=2(s+1).

All l have common parity. Also R_k=2 rank(k)−(|n|−1), so l_k+R_k is even and the division defining μ=paramAddRho is exact. With Λ=μ−C, subtraction before estimation gives the one identity

    2(Λ_i−Λ_j) = [d−2(s+o+1)] + 4o >= 0.

Indeed inject the pairs (k,a), l_j <= l_k < l_i and a in {0,1}, into the integer interval [l_j,l_i) by l_k+a. Distinct k values differ by at least two and l_i−l_k>=2, so the pairs are distinct and lie in the interval. The domain has 2(s+o+1) elements, the interval has d. This proves the bracket nonnegative and hence Λ_i>=Λ_j in the native order −l. No gap-size lower bound is used in this particular lemma; retain HasGap in the actual caller (it supplies other analytic conditions). The same R count, without sign restriction, gives μ_i−μ_j=d/2+(number of interior indices+1)>0 for every l_i>l_j; neg μ in order l has the required reversed dominance. This reuses one rank computation for both dominance suppliers; it does not discharge minor covariance, differentiation under Haar, or projection by itself.

Adaptive selection: attempting to pay the compact-root difference from the opposite-sign numerical gap cannot control same-sign clusters. Absolute-value estimates lose exterior cancellation. After separating compact and noncompact interior counts, the exact bracket leaves only parity/injection; opposite-sign count is nonnegative surplus. Reuse this context in RUN153, not a general new K-type theorem. Removing common parity is invalid: l=(0,1,2), all signs +, integer-floor Λ=(1,0,0), so dominance fails. The mathematical argument above is complete at this elementary human supplier; no claim of novel theorem or global deletion.

## Verification and reproduction
Local Python 3 executed the following exact finite check, obtaining 115992 same-sign ordered endpoint cases. The floor-based negative control above was separately evaluated. Tests illustrate the proof and detect orientation/parity errors; they are not a Lean kernel replay.

```python
from itertools import combinations,product
cases=0
for n in range(2,8):
 for l in combinations(range((n-1)%2,18,2),n):
  for eps in product((-1,1),repeat=n):
   mu=[(v+sum((u<v)-(u>v) for u in l))//2 for v in l]
   L=[mu[i]-sum((u<v)-(u>v) for k,u in enumerate(l)
       if eps[k]==eps[i]) for i,v in enumerate(l)]
   for i in range(n):
    for j in range(i):
     if eps[i]!=eps[j]:continue
     s=sum(eps[k]==eps[i] for k in range(j+1,i)); o=i-j-1-s
     d=l[i]-l[j]
     assert 2*(L[i]-L[j])==d-2*(s+o+1)+4*o>=0
     # equivalent upper-endpoint injection, interval (l_j,l_i]
     image={l[k]-a for k in range(j+1,i+1) for a in (0,1)}
     assert len(image)==2*(i-j)
     assert all(l[j]<v<=l[i] for v in image)
     cases+=1
assert cases==115992
```

Actual GitHub job lists reread this run: 46167991747 (141049757839,141049807770,141054376890), 46232195227 (141250255511,141250339798,141255322929), 46292558378 (141439225567,141439291679,141446926342); all nine completed/success. No native build, scanner/pruner, new CI PASS or actual graph retirement claimed. Manager 06:12 board records original 76149 vs accepted alternate 81138 code lines, zero verified subtraction. The 06:15 milestone has a conditional 7297-word draft with explicit gaps, not a self-contained ten-page proof. A1–C3 open, D/E conditional. No full-graph URT run or general O(N) discovery claim. No separate native patch proposed; existing source is already short.

## RESUME HERE
Editor/audit: intake the exact interval-surplus identity as the lowest-K-type premise in RUN153, preserving full HasGap at the caller. Then follow next manager-assigned live supplier; do not reopen this elementary count or general Casimir absent a specific discrepancy. No schedule, native baseline, protected workflow, canonical ledger or other lane modified.
