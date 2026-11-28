# RUN121 — corrected normalized tail closes its scalar-budget rounding junction
28 November 2026. AUDIT. Credit Alpöge, Sernau, Claude and collaborators. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission/spine/ledger blobs c894234c49cf82dac100631755fe71fc01127a7b, 9740bf583d9b0ea854700851f76b41035b6c0d4b, ff05be6e277abc5f9b955c52e1577d8712f0a86e. Five mandatory URT checkpoints read. RUN109 46167991747 and joined RUN111 preserved; no new terminal audit claimed.

## Native diagnostic and correction of own prior report
Peer MATH commit a2df7d3dd2153d6185a36430b203683f8947eb9f correctly rejects the exact equality j_N=J-M in our RUN120 audit (3b31aa900fdf5c5b02fd459e8f9e6dfc2732cc02): compact a=roundUp(xb), b real; both roundings must remain. Accept correction. Actual replay 46198160433 status ERROR (status blob b0ddeab3521a69793f4ee9c0e6dccfc4a2b56310), log 76a7ccaa1d8a1cbdf1e22161072fed0b00d8e437 at cathedral-research-state compute/rh-compact-urt-normalized-tail-rounding-correction-20261128/outputs/run92/URTNormalizedTailRoundingCorrection.log. The two generic probes report standard axioms; the compact specialization fails strict positivity of D.m at line 66 and has sorryAx. No module acceptance or graph result. RUN118 scalar cap six-root comparison b0e76a674bb9760ade9940ea8f7554e132ffc520 re-read: 27 guards all true, including determinant absence from scalar roots; this is separate.

Repair candidate: native LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547, actual Data.exists_indexDvd_Bmu_divisible level case explicitly has `have : 1 ≤ D.m * D.f * D.b := D.le_of_hasLogBound`. In RUN120 source blob 2d1397a7a53efa74257190d50e44fa5068bfd5c0 replace exactly
```lean
  · have hm : (0 : ℝ) < D.m := by positivity
    have hf : (0 : ℝ) < D.f := HasLogBound.pos D
    have hb : (0 : ℝ) < D.b := HasLogBound.pos D
    exact mul_pos (mul_pos hm hf) hb
```
with
```lean
  · have hM : (1 : ℝ) ≤ D.m * D.f * D.b := D.le_of_hasLogBound
    linarith
```
One unique reversible source edit and identical complete theorem statement checked in connector JS. Not replayed. Do not edit peer original; handoff to MATH/native runner.

## Dynamic branch choice — no additive rounding tax in the aggregate
Reject the uniform full-lattice scalar replacement (RUN119). Recompute at normalized scalar tail. The peer corrected interval J-M <= j_N < J-M+2 appears to leave a rounding tax; instead compare pointwise with the already bounded unnormalized J_p, not with an incorrectly exact J-M. Native stronger premise M=mfb>=1 is exactly the premise used above. For every real M>=1, the integer s=floor(4M)-ceil(3M) is NONNEGATIVE: the integer ceil(3M) is <3M+1<=4M, hence <=floor(4M). No need for M integral or a=xb. Together with peer interval M-2<s<=M and J>4M this proves
```
0 < j_N = J-s <= J,
J-M <= j_N < J-M+2.
```
Thus the prior weighted upper budget requires NO extra two-unit allowance. Retain J=(varrho+2)fa, integer; m=2varrho+2, a<=2xb (the existing rounded-scale upper bound used in integration/2026-11-28_URT_HYBRID_FAMILY_BUDGET_CERTIFICATE.md, blob ae2028034be35240f90087e1a3fad74b3bf8c817). Then varrho+2<=m, so J<=2xM and j_N<= (x/2)*allowedLoss(N), since allowedLoss(N)=4M under N not nonsplit. This latter bound is conditional on the named rounded-scale bound, not on exact a=xb. No need to improve the pre-existing J_p budget.

## Actual normalization interface: simplify the small-prime scalar transport
Read pinned ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a, LocalStatement above, SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473. Fix SAME admissible D, exact q from the opening exists_rat_log_eq_and_padic_norm_eq in Data.short_forms, and B_s=q projectedPoincare_s; all original spanning/shortness/index properties remain. Let e=floor(allowedLoss(p)-1_nonsplit gain(p)) so q has p-adic norm p^-e at every embedding. At native small nonsplit prime put L=loss(p)>=1 (native proof of exists_indexDvd_Bmu_divisible derives it by le_of_hasLogBound and le_loss), g=gain(p), T=m collisionSum(p,empty), J=jetCeil(p). Native gaugeLe_pow_jetCeil_smul proof uses T<=J via collisionSum_le and Nat.le_ceil. Instead use the directly preceding gaugeLe_collisionSum (for any integral column, good datum, coprime twist) with bound p^(T+L-g) on the unscaled lift. Define the nonnegative integer
```
j_p = max(0, ceil(T+L-g)-floor(3L-g)).
```
Proof: e+j>=T+L-g by integer ceiling; multiplying by q and p^j therefore makes gauge <=1. Since 3L-g >= L-g+2, floor(3L-g)>=ceil(L-g)+1. More explicitly ceil(L-g)+1 < L-g+2<=3L-g, and the left side is integral. By T<=J and J integral, ceil(T+L-g)<=J+ceil(L-g). Consequently j_p<=max(0,J-1)<=J. This avoids invoking the jet-scaled gauge theorem as a separate step, and can use the original collision supplier directly. It does NOT remove the latter's underlying marked-empty chain proof, nor assert that the jet-scaled theorem is globally redundant. On unserved primes the native m collisionSum<=loss even gives j_p=0, but served-prime branching is unnecessary for this sufficient all-prime cap. At other primes use j=0 and original gaugeLe_one with all native p!=N and p!=discriminant premises; no claim at an excluded twist.

For N use RUN118 cap to ensure N^J phi is integral and ramified, native gaugeLe_Bmu_at_N at bound N^(3M), then exact e=floor(4M). By linearity and gauge homogeneity the normalized scalar lift has gauge <= N^(3M+J-j-e)<=1 precisely for the sufficient ceiling j defined above. Same good datum and seesaw witness S as the native short_forms proof transfer integral lift gauges to all normalized rows via goodProjTranslate_mem_integralForms. Do not select q from a mere existential without its valuation identity; extend the actual proof's witness output.

## Weighted consequence and limits
All pointwise normalized exponents satisfy 0<=j_p<=J_p, with J_p the pre-existing all-small-nonsplit/level scalar cap (zero otherwise). Thus for any finite U, sum j_p log p <= sum J_p log p <= x*budget, the second inequality being the existing source-matched hybrid budget derivation under its original scale guards. No extra additive term is introduced by rounding; it is not necessary to redo its parameter optimization. Combined with SAME-family tail rank k<=d/x, tail index expenditure <=d*budget. Prefix index, exact nested independent family and actual short_forms extended supplier remain required; no terminal deletion, no new RH proof. The original determinant prefix is not replaceable by this estimate. Resistance updated after identifying monotonic domination: skip re-optimization of scalar constants and proceed to the actual common normalization caller. No general O(N) proof discovery claim.

## Executed exact bounded integer regressions (connector JS)
```js
let count=0,strict=0,zero=0,small=0;
for(let d=1;d<=40;d++)for(let u=d;u<=40*d;u++){
 let s=Math.floor(4*u/d)-Math.ceil(3*u/d);
 if(s<0||s*d>u||s*d<=u-2*d)throw Error("rounding");
 for(let J=Math.floor(4*u/d)+1;J<=Math.floor(4*u/d)+10;J++){
  let j=J-s;
  if(j<=0||j>J||(j-J)*d< -u||(j-J)*d>=-u+2*d)throw Error("level");
  count++;if(j<J)strict++;if(s===0)zero++;
 }
}
for(let den=1;den<=12;den++)for(let L=den;L<=12*den;L++)
for(let gain=-20;gain<=20;gain++)for(let T=0;T<=24;T++){
 let e=Math.floor((3*L-gain)/den),C=T+L-gain;
 let j=Math.max(0,Math.ceil(C/den)-e),J=Math.ceil(T/den);
 if(j>J||den*(j+e)<C)throw Error("collision");
 if(j>0&&den*(j-1+e)>=C)throw Error("minimal");
 small++;
}
```
Actual output 320200 level checks (316630 strict savings, 3570 zero slack), 891750 small-prime sufficient/minimal gauge checks, zero failures. Rational inputs represented by small exact integer numerator/denominator; integer boundaries exact in these ranges. Counterexamples: M=11/10 gives s=0, not M; M=1/10 gives s=-1, so M>=1 (or another proved nonnegative-slack guard) cannot be omitted from this universal argument. These are model arithmetic tests, not actual automorphic evaluations or Lean replay. The strict j_p<=max(0,J-1) follows from the proof above; regression checked the weaker j<=J. No local native proof runner used; rh_scan/prune/auto not executed in this run. All original graphs retained.

RESUME HERE / HANDOFF MATH + INTEGRATION: replay the exact RUN120 diagnostic repair using native M>=1, add the integer comparison ceil(3M)<=floor(4M) and normalized exponent <=J at the actual compact source, then extend Data.short_forms to expose SAME q valuation and scalar-tail integrality (direct collision at small nonsplit, accepted RUN118 cap at N). Reuse existing weighted/nested-family join, audit constructor-inclusive actual terminal before retiring any supplier. Status PARTIAL; AGREE with peer rounding correction, DISAGREE with our previous exact level equality.
