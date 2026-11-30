# RUN169 — comparison norm: remove one table-cardinality payment in the human estimate
30 November 2026; positivity lane, manager 21:12 assignment. Scoped human estimate, NOT a compiled patch or accepted reduction. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint pin 6369213f644dce0fd862090490e048b4723ba17e and lightning pin 915f23bed902066111065dbdf0c5c3342d15fb52 read; five integration lightning checkpoints consulted; board 21b732c6a9060f1c4bb5363b52a71f264f86ac12, ledger 7e9af61ffe051ebb075df16d9e9870c7fa225568, spine 40ec141a9c75c033536da22911496fbd237f2bf1. AGENTS/SWARM/HANDOFF/EXPANSION consulted. Do not reopen FitTwists normality or dispatch a second compute candidate.

## Actual receiver and source premises
New/Rows/ComparisonForms.lean blob 14ef893c54f5db837ea7e4f143b2b1a444b89b5a:70–75, 128–163, 200–219. normSqAt_comparisonForm_le is 33 nonblank code lines (131–163 inclusive; 2 statement, 31 body). The output S is passed unchanged by exists_comparison_forms at 219 into New/Rows/LiftVolumeHeight.lean blob 87938141d4103b485fd5a7125721798f65f973f1:76–95,108–127; do not replace testedness, integrality, fit, or all-conjugate hypotheses. Distinguish S of this receiver from the local scalar named S at ComparisonForms:133.
Let I=MemberIndex(j) × SmallClasses, N=|I|, u_a=weylNormSq(σ∘ζ_a)≥0, U=Σ_a u_a, E=exp(rB₀)>0, G=gProd≥1, M=chosenGroupOrder≥1, L=(splittingV j 1).loss, H=smallHookNumber>0. Native local S=EU, and the goal after exp_add is H ||gl ζ||²_σ ≤ E S. All are at trivial twist, same j, arbitrary σ in Aut(C). Do not apply σ to a real inequality or commute it with conjugation.

For each a let C_a be the number of row-fixing double cosets (level depending on a), C_out the number of output level classes. Let P_a(h,g) be the evaluated productForm at output g before class summing, with the original star(lineScale • lineMultiplier) and ζ_a. Source 159–163 uses
    weylNormSq(σ∘P_a(h,g)) ≤ M² E u_a.
This is pointwise: map_cartanProduct and weylNormSq_cartanProduct, delta-form bound by stabilizer order squared, lineMultiplier_integral_and_small at empty twist, and divisibility of that stabilizer order into M. For each a keep its own class sum. Sources: New/Rows/GluedFormTheta.lean c5f883f964a7a968320874ac8edad52a14678c3e:246–248; Lib/GLn/Dual/ClassSum.lean 5aef22dff3a95f8e53040667188aa6fb891098d2:52–54,78–85,112–113; Lib/Adelic/CuspForms/ClassReps.lean ae1cca5dba16666224c91ff6a90eaaec2e1e5b33:119–123; New/Rows/LineArithmetic.lean f6235933aecfcf1a1c82be94b4ad3edbe5057794:30–32; New/Data/ChosenPlaceLevels.lean d6b4c62956e3ca1259fd69dd8c882a6fe021e7c3:75–79. No orthogonality between distinct product forms supplied.

## Exact same-premise human receiver (only if integrated in place)
Write ||v||_W=√weylNormSq(v). ClassSumBounds.lean c6139c29f46898cb1444d94e1960844722647d66:26–29 gives a factor C_a in ||·||_W. The rational class-sum weights are fixed by σ, and so is G^L. Apply triangle then finite Cauchy–Schwarz once:
    ||σ(gl ζ)(g)||_W ≤ G^L M √E Σ_a C_a √u_a
    ||σ(gl ζ)(g)||_W² ≤ G^(2L) M² E (Σ_a C_a²) U.
Now integrate by the nonnegative class sum; each reciprocal stabilizer weight ≤1. LevelForms.lean fffc85cdb75f20ad53d25ed6100b330e6b458896:162–164. Thus
    H ||gl ζ||²_σ ≤ H G^(2L) M² C_out (Σ_a C_a²) S
                      ≤ H G^(2L) M² C_out N b² S.
The last step uses the very same uniform C_a≤b from ComparisonForms:138–147: SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473:64–74 bounds C_a by exp(x^29(1+log(G²))) given rank≤2n_m and principalLevel(G²)≤K; retain original principal-level containment and D.le_of_hasLogBound. If I empty or U=0, both bounds hold with zero. All scalar factors nonnegative. No dividing by U.

The original max-table route 142–149 first uses u_a≤U, then counts all N terms in the triangle inequality, giving the same expression with N² instead of N. Since N≤N² for N natural, the original scale payment suffices for the stronger estimate; keep it unchanged. If using uniform C_out≤b as in line 150, its old scalar envelope is H G^(2L) M² b³ N²≤E, and new envelope H G^(2L) M² b³ N≤E. The old scalar bound is the precise remaining numerical supplier, not independently rederived from all scale instances here. Keep original 150–158 and exact rank conditions. N=|ResRing|^(|CarrierIndex||BigIndex|) · |StdClasses(flat principal)| · |FlatIndex|^(|Φ|·reducedHalfGap·2m) · |SmallClasses| (LineCoordinates.lean fe2cbde49a8d88f37308a8c28f742efb73a7d6a0:43–56,125–126); retain all original modulus/cardinality bounds, loss (CartanIntegrality.lean 6f1276b49ff736fb17fece1309ce6a3d2a75bb57:17–20), hookNumber_le (Hook.lean ab7abf3a41078f15118fab5fc04a07523a0c1c2f:111–112), hm, detIndex, reducedHalfGap and HasLogBound instances. Do not claim full human S discharged without that arithmetic. No need for a stronger quantitative conclusion at existing receiver.

## Adaptive routing and subtraction gate
Start at shared local S. Route A: delete table count entirely by apparent orthogonality; obstructed (collinear unit terms give squared norm N², not N). Route B: keep each C_a and u_a until after triangle, then Cauchy; proved above. Recompute: only class-count scalar and old scale arithmetic remain, and merge into same S=EU context; no new mathematical hypothesis. Route C: weaken final scale assumptions using N instead of N²; no complete original-context numerical proof and no benefit for current caller, reject for now. The exact weighted inequality is a human refinement; implementing variable bounds in sqrt_weylNormSq_classSum_le and outer sum may require additional tactic lines; no demonstrated positive-net 33-line replacement including all imports/helpers. Do not submit an additive helper or repeat graph traversal. Native lemma unchanged; no accepted dependency retirement. FitTwists:96–112 unchanged. Editor may use the compact paragraph only when closing this existing unpaid supplier in place, without claiming the original scale budget discharged.

## Actual reproducible finite model check
Executed Python:
```python
from itertools import product
count=0; strict=0
for n in range(1,5):
 for a in product(range(4),repeat=n):
  for c in product(range(1,4),repeat=n):
   lhs=sum(x*y for x,y in zip(a,c))**2
   weighted=sum(y*y for y in c)*sum(x*x for x in a)
   C=max(c); new=n*C*C*sum(x*x for x in a); old=n*new
   assert lhs<=weighted<=new<=old
   count+=1;strict+=new<old
assert (1+1)**2>1**2+1**2
assert (1+2)**2 > 2*1**2*(1+1)
print(f'{count} exact scalar cases; {strict} strict new/old; 2 negative controls rejected')
```
Actual stdout: 22620 exact scalar cases; 22491 strict new/old; 2 negative controls rejected. Only finite scalar checks, not proof of automorphic scales or kernel replay. Direct job-list checks 46167991747,46232195227,46292558378,46437806433: 12/12 historical jobs completed/success. No fresh Lean/lake executables; no new rh_scan/prune/reduce/auto/frontier or CI. Baselines/graphs untouched. Manager matched count 76144 vs entire original 76149; verified net source subtraction still ZERO. No O(N) proof-search claim.

RESUME HERE: derive the old scalar envelope at ComparisonForms:150–158 explicitly from the exact native HasLogBound instances, or identify the first unpaid instance; do not repeat this Cauchy or tested-projection derivation. HANDOFF manager/editor/integration/audit. RH independent ten-page proof remains OPEN.
