# Theta RUN172 — independent audit of the existing marked low-column budget
1 December 2026. HUMAN scope audit ACCEPTS RUN63 §4 at its exact compact receiver, conditional on the original low-column and marked-orbit suppliers; not a new native theorem or a new proof route. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read live mission, spine, ledger, 07:12 manager board, pinned sprint 6369213f and URT 915f23be and all five checkpoints; AGENTS, swarm, handoff, expansion consulted. RUN76 (233b16d49af5a088029d2d5395ef540fba06684d) explicitly points back to RUN63, so audit rather than duplicate its proof. RUN63 source record ../on_acceleration/compact/RUN63_JET_NUMERICAL_SUPPLIERS.lean blob b4dba667bafbbdf8bb997c403d4be105541fe2e9; RUN171_MARKED_JET_TO_CHAIN_EXACT_RECEIVER.md blob 06cb3583a171242f332e700451fc5c560a2a1875. Distinct from prime-window combined RUN171 audit.

## Manuscript-ready delta (one existing A1 receiver, not a parallel derivation)
Fix the same D, prime p, PadicPlace, j<m and IsMarked Λ as in JetExponentBound:208–221. Put u=a/(pm), W=a/x₁, E=x^60, R=ceilLogM(p), δ=R f(n_m+R), ev=evenPlaces Λ. Empty Λ gives zero left side and nonnegative loss; otherwise the original served condition holds. Every σ∈ev is nonthick, so lowColumns(j,σ)≤W+E. If p≤m then R W≤u/2 and R E≤u/2 by the admissible scales; if p≥m then R=1, o₀=1, and the top inducing the same prime as σ has its entire (-p)-orbit among tops, so σ is top. Thus R lowColumns(j,σ)≤u+1_top(σ)W in both cases. The same scales give δ≤u, #Λ≤f and #ev≤f. Summing, #Λδ+RΣ_ev lowColumns≤2fu+#(tops∩ev)W≤loss(p)/m+#(tops∩ev)W. This pays the existing RUN171 upper scalar receiver; its lower jet estimate still needs separate scope audit. Do not change the uniform p-adic coefficient bound or other chain hypotheses.

## Independent scope checks and magnitude audit
1. Compact IsMarked has star_notMem, served for NONEMPTY Λ only, served_top for every l∈Λ, and nonsplit. The empty mark cannot be used to infer inertness or o₀. At a nonempty even set use served_top at l=inducedPlace σ, then inducedPlace_eq_or_star_iff (inert) to write σ=(-p)^i τ with τ top. When p≥m, m>1 and p≥2 imply clog_p(m)=1. Odd(o₀) and o₀≤1 give o₀=1; the class of -p modulo N₀ is the identity, so membership in tops (kernel of the place-class map) is preserved. No full-mark cover is needed for this estimate. Equality p=m can be handled by either case.
2. Verify RUN63's exponent simplifications rather than assuming f≤x^12. Write X=log x, Y=log x₁, B=log b, L=log B. Data.scale and c_ge give L≥10^12 c≥64·10^12, X≥100L, Y≥10^6 X, B≥10^6 Y, c≤L/10^12. Hence X≫27. The actual Magnitudes instances imply m≤2√x (from m_mem), n_m≤exp(5.5X+12)≤x^6, f≤exp(11X+L/5+c)≤x^12 since L/5+c≤(1/500+10^-14)X<X. Also a≥exp(B+X); as p<x₁, u≥exp(B+X-Y-X/2-log 2)≥x^100. Since m>1 and p≥2, 1≤R≤m≤x. It follows δ≤x·x^12·(x^6+x)≤2x^19≤u, R E≤x^61≤u/2. For p≤m, 2Rmp≤2x m²≤8x²≤x₁, giving R W≤u/2. For p≥m, R=1 and E≤u. Finally B²≥2 and le_loss gives loss(p)/m≥f B² u≥2fu. These are strict scale comparisons, not asymptotic estimates with unknown constants. The original lowColumns bound at JetExponentBound:154–164 remains its own supplier; RUN63 §1 derives it but this audit only accepts the §4 receiver.
3. At LocalStatement:175–179 the coefficient is a_i * p^(A_l-δ), not its inverse. The native integrality at the actual embedding is ‖ιₚ(a_i)‖≤1; ‖ιₚ(p)‖=p^-1 gives the coefficient bound p^(δ-A_l). This audit retains RUN76's coefficient construction and all spherical/Hecke hypotheses, rather than substituting an archimedean bound. No new claim about the complete RUN171 induction (separate lane).
4. Lower receiver is NOT a consequence of the upper one. At the actual full-mark caller, JET≥gain/m+T-U/m is a separate input, where T=#(tops∩ev)W and U=f B² a/p. Once that lower estimate is audited, subtract the common T before summing, obtaining (loss+U-gain)/m≤(2loss-gain)/m. Retain full-mark cover and the fact 1∈tops (forces nonempty marks) only for this downstream cancellation, not for §4.

Source reads at compact pin (all exact): New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a (30, 67–84, 154–164, 208–221); New/Curve/LiveSum.lean 3efab3907b063bb2c59d182df981ad62862f8a1b (loss, ceilLogM, deltaP, IsServed); New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834 (scale, m_mem, nominalWeight, tops); New/Data/Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e (c_ge, log bounds, le_m); New/Data/Weights.lean 8749d68da003347685ca36817b32cafda51a3a6a; New/Exchange/CrudeModularData.lean (IsMarked, evenPlaces, lowColumns); New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547 (145–196, 254–260). Expanded grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean 5d773083cdf834b8269b3cd280c81b467c6c2029 was consulted for orientation only; no old-version verification transferred.

## Exact executed finite controls (JS, not Lean)
The following is a reduced arithmetic model, deliberately not an admissible D or native proof. It checks branch boundaries and aggregate bookkeeping using integer cross-multiplication; cyclic quotient controls check only the group-theoretic orbit step.
```js
let small=0,large=0,aggregate=0,orbit=0;
for(let m=2n;m<=10n;m++){
 let x1=2n*m**3n+1n,E=7n,n=13n;
 for(let f=1n;f<=5n;f++){
  let U=2n*m*E+f*m*(n+m)+1n,a=x1*m*U,w=a/x1;
  for(let p=2n;p<x1;p++){
   let q=1n,R=0n;while(q<m){q*=p;R++}
   let den=p*m,delta=R*f*(n+R);
   if(delta*den>a)throw Error("delta");
   for(let top=0n;top<=1n;top++){
    if(p>m&&top===0n)continue;
    if(R*(w+E)*den>a+top*w*den)throw Error("row");
    if(p<=m)small++;else large++;
   }
   for(let T=0n;T<=f;T++){
    if(p>m&&T!==f)continue;
    if((f*delta+R*f*(w+E))*den>2n*f*a+T*w*den)throw Error("sum");
    aggregate++;
   }
  }
 }
}
for(let d=2;d<=12;d++)for(let k=1;k<=5;k++)
for(let g=0;g<d*k;g+=d)for(let t=0;t<d*k;t+=d)
for(let i=0;i<d*k;i++){
 if(((t+i*g)%(d*k))%d!==0)throw Error("orbit");
 orbit++;
}
console.log({small,large,aggregate,orbit});
```
Actual results: small=450, large=29970, aggregate=30870, orbit=17325. Example illustrating why one must not omit top membership in the large-p branch: p=109,m=8,x₁=110,a=8800,R=1 gives W=80>u=8800/872. This is a scalar countermodel to dropping the top rebate, not an admissible-data counterexample.

Adaptive navigation: initially consider direct W≤u; rejected for p large. Recover R=1, then use served_top and inert orbit to obtain top membership and its rebate. On the small-p branch no orbit work is needed. Both meet at one row inequality, then reuse the existing #Λ and le_loss bounds. No second transfer proof, no full-graph rescan, no O(N) general discovery claim. RUN63 already had this valid route: new work is exact independent scope and magnitude audit, not a novelty claim. Editor should integrate it once at the existing receiver, not append a parallel proof.

Historical baseline directly fetched immutable status.json b79fa2f7645c9a43ba4568bea712d13dbb1a847c at state 8cf590a71ded71a5ebd00fbdea29d6fa45c39427: pass, rc0, 928.49s, run 46167991747. Jobs 141049757839,141049807770,141054376890 completed success. This is NOT a new replay of this audit. No new native compilation, rh_scan/prune/reduce/auto/frontier execution, source deletion, or terminal dependency retirement. Manager reports 13559 words and 58-word projected marked subtraction not yet accepted; verified native subtraction zero. A1–C3 OPEN; D/E conditional; ten-page target not achieved.

RESUME HERE: independently check RUN63 §§1–3 at JetExponentBound:154–204, especially ramified e=0 class(-1) and finite cutoff versus geometric tail, before combining the lower scalar receiver with this accepted upper scope. HANDOFF TO manager/editor; no duplicate CI. Retain original graphs and all geometric, arithmetic and p-adic hypotheses.
