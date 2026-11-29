# RUN129 — accepted paired/relative terminal; average over actual number-field embeddings before the height budget

29 November 2026. Native RUN128 ACCEPTED. New averaged C criterion HUMAN DERIVED, not Lean replayed and not proved for actual short rows. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Mission c894234c49cf82dac100631755fe71fc01127a7b, spine 7cf933971cff3eb7d48a6923e7741ccce16db415, ledger 20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a, five URT checkpoints and swarm/AGENTS read. Latest peer math 9cc493de (q margin), character 70efc065 (Hecke projector), positivity b30bed2f (audit visibility) concern different suppliers.

## 1. Actual terminal acceptance and independent mask reconciliation

Actions run 46222971575, status blob bcb5229fd7627717fe856471c2351ee8105659a9: pass, exit 0, 1034.63 s, 2026-11-29T04:26:55Z. State branch compute/rh-compact-editor-paired-relative-20261129/outputs/run92:
- kernel receipt 8f9b52c47cfdefa7922a6a48676357245bc5fc04; Editor128PairedRelativeTerminal exit 0, 7.73 s, all six axiom checks standard, compiler log b3d69d7a188c6a63ab840166ec7ab9ce6bac3c4a contains five transport edges and final guard.
- terminal audit 780c3578d7ba93b902046a65e173ee8f105799e9: 207868 declarations, 8751301 edges, zero missing/bodyMissing/collectorUnresolved, three standard axioms, no sorryAx or unsafe/partial. Exact endpoint editor128_paired_relative_zeta_line.
- six-root comparison ccadff66dc13c89963defbeda9d6b1391e63bc77 and union 897bc79088328c96b7976712f7efc0ecd8d2586a. Independently executed one mask-histogram pass: all six root counts and union 207927 matched, 52/52 guards true. Relative parent bit 2 vs new bit 32: 207824 shared, 13 old-only, 44 new-only (net +31); RUN109 bit 1 vs new bit 32: 207784 shared, 41 old-only, 84 new-only (net +43). Not a declaration-count compression. Data.heightLe_volume_rows and one_determinant masks 3, old second height and volume factorization masks 5: none reachable from bit 32. CostsSquares.mul and CostsSquares.of_norm_sq_eq_mul_card_zpow masks 63, Data.crude_rows 63, denominatorLe_rowBudget 55, Data.heightLe_liftVolume_ratio 55: still live. The native paired first height still receives the original uniform IndexLe through its conversion. Do not claim an improved arithmetic budget or retire old evidence. Preserve RUN109 and all prior roots. Human A1–C3 remain open; full_RH_replay and human_assembly_verified false in receipt.

## 2. Dynamic route: use the actual product formula instead of a uniform bound at every embedding

A. Full C transport now accepted; backtrack from further bridge-renaming: net graph grew and deep suppliers survive. Existing paired budget only combines conjugate places inside a given embedding, not different embeddings of a common number field. Source LongForms.lean (New/Endgame, blob 9eff36cf003ac398fbd24361e80e95a03d0b0e05) uses first height only via the reciprocal product. Heights.lean (New/Heights, blob a18a99e1f76a6e963113cae8f906ddc99814f518) proves nonneg by taking a field norm and bounding every factor by the SAME maximum. We can keep the exact average instead. Source C2SquaredStarMinimal (accepted blob 1bd5f9339e7a588439173ccb8be396f208cfb120) proves algebraicity from a uniform bound on all complex automorphisms; this avoids deriving algebraicity from weakened local bounds. The common-witness result already combines the heights; the new change is to replace uniform local determinant costs by the arithmetic mean across embeddings of ONE common finite number field.

B. Fix the actual D, independent y, rank bound hn and arch bound hV. Use the SAME completed basis x, k=d-n, crude-row gamma family and selected native fit family theta as in accepted EditorPairedFitLongFormsCaller (blob fd3d545283ab85e01f9e74dbb7d5473808f87b1e). Put H=D.mainHeight, L=D.logB*D.budget, r_i=z(theta_i)/z(1), nonzero. Let A=det Gram(Theta_1 x), nonzero. The native crude-row arch estimate gives alpha0 and the gamma HeightLe(g) gives a nonzero witness B, arch budget beta0, local budgets f_p and eventual beta0+sum f_p<=g, with alpha0+k*g<=V+d*b. Write gamma_i=gamma(theta_i)/gamma(1) and G_i=gamma_i*conj(gamma_i), nonzero. Thus |sigma A|<=exp(alpha0), |sigma B|<=exp(beta0), |i(B/G_i)|<=exp(f_p). The accepted second height for SAME theta (Dep95RelativeHeightLocalUnit, blob 5686caabcae5eea21e201366462a65a45fd8e75c) supplies W nonzero, beta and h_p with |sigma W|<=exp(beta), |i(W/r_i^2)|<=exp(h_p), and eventual beta+sum h_p<=2d(2L-H). These witnesses exist before the following proposed budget is imposed.

C. By the accepted algebraicity lemma, A,B,W are algebraic (all three have finite uniform arch bounds). Choose one number field K containing all three and let N=[K:Q]>0. For each rational prime p and each of the N Q-embeddings tau:K->Qbar_p, fix ONE extension i(p,tau):C≅Qbar_p of tau; the field-extension existence is the same native supplier used in Heights.lean. No normality of K required. Keep theta fixed; at every selected extension use theta_i and both conjugate places within that SAME i. Allow a real signed e_(p,tau) depending on tau. Require the paired near-row determinant witness premise from RUN127, with e_(p,tau) replacing e_p, only at these selected extensions. Define E_p=(1/N) sum_tau e_(p,tau). The new sufficient condition is eventual sum_(p<M) E_p <= delta. No bound on the maximum over tau, no finite support required of e. Do not infer this new condition for actual y from model examples. Original uniform IndexLe implies it, by taking constant e per p. K and W depend on the fixed theta but the uniform original index has no such restriction; choosing new theta after choosing K without proving simultaneous compatibility is invalid.

D. For each selected extension, the already verified local paired Gram lemma and block completion imply
    |i(A*r_i)| |i(G_i)|^k <= exp(2 e_(p,tau)).
Multiply by the gamma witness inequality to the k-th power (k>=0):
    |i(U*r_i)| <= exp(2 e_(p,tau)+k f_p), U=A B^k !=0.
This uses the exact Gram ratio identity at the SAME completed basis, not a second independently chosen completion. Now multiply its square with the second height's local inequality BEFORE taking averages:
    |tau(T)| <= exp(4 e_(p,tau)+2k f_p+h_p), T=U^2 W !=0 in K.
At infinity, |sigma(T)|<=exp(2alpha0+2k beta0+beta) for each complex embedding, by extending it to a complex automorphism. All local ratios r_i cancel exactly. No use of triangle inequality across embeddings, no requirement that r_i lie in K, and no interchange of minima over twists. The exact field norm of T now provides the single governing equality
    0 = (1/N) log |Norm_(K/Q) T| + sum_p (1/N) log |Norm_(K/Q) T|_p
      <= 2alpha0+2k beta0+beta + sum_(p<M)(4E_p+2k f_p+h_p)
      <= 2(V+d*b+2delta) + 2d(2L-H)
for sufficiently large M: the rational norm has finite valuation support, and all three eventual bounds hold at a common cutoff. First equality can be read with finite p<M for such M; the right-hand budget sums need not converge. The inequality follows from Norm being the product over exactly N embeddings at each place, so averaging logs is exact. Rearrange and use b<=L, d>=0 to get d(H-3L)<=V+2delta. This is a weaker sufficient C premise with all native completion, reciprocal and fit suppliers retained. No native Lean check of this new mean variant; existing uniform paired terminal is fully verified. Do not replace the accepted terminal or retire any new dependency yet.

E. Strictness of the mean vs supremum on algebraic data: in K=Q(i), T=(2+i)/(2-i), its two 5-adic valuations are +1 and -1 while both complex absolute values are 1. At 5 the mean log norm is zero, maximum log norm log 5; outside 5 both valuations zero. The actual product formula certifies the mean exactly. This is a concrete counterexample to equivalence of mean and maximum for arbitrary algebraic witnesses, NOT evidence of actual D improvement. Recompute resistance: average criterion now supplies an alternate route to C; cheapest genuine next mathematics is a number-field norm bound for the actual paired near-row evaluation minors on fixed y/theta, not more pointwise scalar optimization. All currently accepted native suppliers and original graph retained. No new execution of rh_scan/prune/reduce/auto/frontier, no O(N) general proof discovery theorem.

## 3. Executed finite regression, exact BigInt model

Executed JS below on four split primes, 2500 cases, all exact product valuation/field norm checks passed, 2280 strict max-vs-mean differences. This is arithmetic model regression, not native C or Lean. Mask reconciliation above is separately based on actual native graph receipts.

```js
const pairs=[[2,1,5],[3,2,13],[4,1,17],[5,2,29]];
let checks=0,strict=0;
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
const pow=(a,n)=>{let r=[1n,0n];for(let i=0;i<n;i++)r=mul(r,a);return r};
const vp=(a,p)=>{if(a===0n)throw Error("zero");let v=0;while(a%p===0n){a/=p;v++}return v};
for(const [x,y,p0] of pairs){
 const p=BigInt(p0),pi=[BigInt(x),BigInt(y)],pj=[BigInt(x),-BigInt(y)];
 let root=0n;while((root*root+1n)%p!==0n)root++;
 let m=p;for(let i=1;i<25;i++){let k=0n;while(((root+k*m)**2n+1n)%(m*p)!==0n)k++;root+=k*m;m*=p}
 const v=(a,b,r)=>{let num=mul(pow(pi,Math.max(a,0)),pow(pj,Math.max(b,0))),den=mul(pow(pi,Math.max(-a,0)),pow(pj,Math.max(-b,0)));return vp(num[0]+r*num[1],p)-vp(den[0]+r*den[1],p)};
 for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++){
  let A=2*a+c,B=2*b+d;
  let u=[v(a,b,root),v(a,b,-root)],w=[v(c,d,root),v(c,d,-root)],t=[v(A,B,root),v(A,B,-root)];
  if(t[0]!==2*u[0]+w[0]||t[1]!==2*u[1]+w[1]||t[0]+t[1]!==A+B)throw Error("valuation mismatch");
  if(2*Math.max(-t[0],-t[1])>-(A+B))strict++;
  checks++;
 }
}
console.log({checks,strict});
```

RESUME HERE: on the fixed accepted RUN128 C witnesses, formalize the finite-embedding norm average lemma using the native Algebra.norm_eq_prod_embeddings and log_product_formula, then derive the actual averaged paired minor budget from A rows and the SAME fit family if possible. Audit the existing C2 ledger against RUN128 receipt; don't duplicate peer RUN127 Hecke or RUN125 q-margin tasks. No claim of human RH closure. HANDOFF integration / independent audit / character boxes / local index.
