# RUN125 — common chart for all full markings; aggregate the obstruction without double charging
29 November 2026. Human source-matched deduction and exact finite combinatorial regression. No new native Lean or terminal audit. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. Credit Alpöge, Sernau, Claude and collaborators. Preserve all original A/B/C mathematics and graphs.

Preflight: read live mission c894234c49cf82dac100631755fe71fc01127a7b, spine 7cf933971cff3eb7d48a6923e7741ccce16db415, obligations ff05be6e277abc5f9b955c52e157d8712f0a86e, five lightning checkpoints, relevant swarm protocols and AGENTS. RUN124 blob 1ac18235a61a2955a4d3305974e9accd71c2e926 and RUN122/123 reread. Actual jobs for baseline 46167991747 returned success for pick/run/record; no fresh kernel execution. Latest integration caa0d626 notes accepted relative endpoint and RUN127 lexer/same-q split; current peer titles f8e12729 (fixed-power exponential norm repair), e36764b5 (Selmer fixed field), c74d5552 (jet supplier transport) and 2dcb28ab (bounded spread synthesis) checked. Do not duplicate their replay.

## 1. Human extraction of the common chart (not a native exported theorem)
Source:
- New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48, Columns.hasType_markOperator.
- New/Columns/MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8, IsMarked.hasType_markOperator, t, hS, g, T, A.
- New/TwistedHecke/ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307, hasType_twisted_hecke hY.
- New/Exchange/CrudeModularData.lean 2be49b2690280e070d21691f8a569fc81e113b2c, IsMarked, IsFullMark, integralColumns, markExponent.
- Lib/Weil/Unramified/SphericalHecke.lean 37493fc793c98f8e31d1d2e101e77a4ac2a4023b, heckeSplit_comm.
- New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547, hasType_prod_markOperator_pow, gaugeLe_Bmu_of_isMarked, gaugeLe_pow_jetCeil_smul, exists_indexDvd_Bmu_divisible.
- New/Core/ModuleIndex.lean 214cc116f97852925f444db42bfa36cf563af508, IndexDvd, HasType.

Fix the SAME admissible D, p, embedding, level, and nonempty full marking situation. For each unordered induced conjugate pair j let Q_j be the subset of tops inducing either prime. These blocks partition tops by the cover field of IsFullMark; distinct pairs give disjoint blocks. Each choice of one prime in each pair is again a full marking: served/nonsplit unchanged, star_notMem immediate, served_top for either prime follows from the cycle hS and T.isEven_succ (both parities occur), cover unchanged. Only choices for these actual pairs are included.

In Columns.hasType_markOperator the class reps rho are selected from exists_reps_integralAbove at D.columnLevel 0 and p, not at a chosen l. Choose them ONCE. The equivalence q : D.X 0 ≃ Fin D.k is independent of l, and the Schur equivalences psi are selected for each top tau and degree from schur_one_row_eq_symPowMatrix using this same q, independently of l. The map f = epsilon.symm restricted to O composed with pointwise O -> C inclusion, epsilon = freeLevelEquiv at the same rho, is injective. Its image is exactly integralColumns by the explicit le_antisymm proof using class-rep evaluation and weylGauge_le_one_iff. Thus one chart works for all pairs; do not identify independently chosen proof terms by definitional equality. The chart can be extracted by moving these choices to the front of the proof. The index equivalence J in the hY call uses piEquivPiSubtypeProd Q and t.piCongr with psi. For a pair Q the two orientations have the SAME Q. They have the same c = D.placeOfInt(-p)^o0 and cyclic orbit t(s)=c^s tau by hS; choosing the opposite initial top tau' simply shifts s by a constant (tau' lies in range t). After relabelling to a fixed orbit the parity is complemented. The polynomial F=product_s C_s of RUN124 is invariant under cyclic relabelling of letters. The spectator coordinate set is the same for both orientations, and different Q can be reindexed from the common full product of coefficient sets. The actual hY may have different cosets, g, u and src; the RUN124 argument is termwise and does not require these to coincide.

This closes the chart-choice obstruction at the level of a source-matched human construction. It is NOT a native two-hY export, which must move the choices explicitly. On the common integral module all scaled operators commute: heckeSplit_comm applies to the column-level invariants at both primes by maxCompactAt_le_columnLevel and its conjugate, and scalar multiples commute. This is the source route, not a claim of a newly compiled declaration.

## 2. Aggregate the actual full-product obstruction
Let O=embValRing, n=D.a, q=D.k, P=p^(D.o0 p), J=D.jetCeil p, and L_j the even orbit length of pair j. Set D_j=binom(n+q-1,q-1)^L_j, and let H be the combined class and remaining coefficient multiplicity. Rank d=H*product D_j. On each block independently use the RUN124 monic triangular basis indexed by monomials with t_j the largest power of the leading monomial dividing that monomial. Its dual covectors give divisibility p^(L_j t_j) on BOTH orientations, by RUN124's mod-p principal-ideal argument. Tensor the block bases and retain the common spectator/class basis: unimodular over O. For any such covector its value on every powered full marking product image is divisible by p^(L_j t_j) for each j separately (commute the chosen factor first on the dual; all other factors integral). Thus on the sum of all these images plus p^J M it is divisible by p^e, with

 e = min(J, max_j L_j t_j).

No stability of the Frobenius filtration under repeated factors is needed, and no additive valuation across factors is asserted. This is the critical correction to the tempting but unjustified additive path: the intersection of principal power ideals is the power with MAX exponent, not their product. No factor m is justified.

For positive integer k <= J define
 r_j(k)=binom(n-ceil(k/L_j)*(P+1)+q-1,q-1)^L_j,
 interpreted as zero for negative residual degree. These are exact ranks of the block filtration from RUN124. Count all tensor basis labels with e >= k by complement: number = d - H*product_j(D_j-r_j(k)). Therefore the single determinant divisibility leaf of RUN124 yields the joint bound

 ell >= E_joint = sum_(k=1)^J [d - H*product_j(D_j-r_j(k))].

Here IndexDvd M N (p^ell) uses the actual definition; the determinant argument pairs a recombination of one integral basis against the unimodular tensor dual basis. This is a lower bound on any index witness for this mixed-image construction, not an upper bound for Theorem A. It subsumes every individual lower bound and is at most their sum and J*d. The sum over k may be evaluated by intervals at the thresholds L_j*t; no need to enumerate orientations, tensors or actual Hecke matrices. Empty marking gives zero (empty product convention); J=0 gives zero. The existing native gauge bounds hold for all full markings at the same D,p,twist and normalization; the good output module is closed under addition, so the mixed sum also satisfies the required uniform output divisibility. Keep all existing native upper bounds.

## 3. Recompute resistance: bound the strength of this certificate before continuing
For each pair and t>=1 with n-t(P+1)>=0, the normalized rank ratio satisfies
 r_j(L_j*t)/D_j = product_(h=1)^(q-1) (1-t(P+1)/(n+h))^L_j
 <= (1-u)^(L_j*(q-1)*t), u=(P+1)/(n+q-1).
Use 1-tu <= (1-u)^t (Bernoulli), valid on nonnegative residual degree; zero ranks after cutoff. If n<P+1 the certificate vanishes. Otherwise 0<u<1 for q>=2. With B=L_j*(q-1), geometric summation and (1-u)^(-B)>=1+B*u give
 E_j/d <= L_j * sum_(t>=1) (1-u)^(B*t) <= L_j/(B*u)
 = (n+q-1)/((q-1)*(P+1)).
For actual native parameters q-1>=m, n>=m, P>=p (see RUN123 source scale guards), hence E_j/d <= 2*n/(m*p). The leading term of the SINGLE mark HasType upper coefficient in MarkedPrimeType is 128*A_l*logB/(m*p), with A_l=n*L_j/2. Thus this explicit certificate is at most 1/(32*L_j*logB) of that leading term (logB>0). The inequality is about the strength of THIS lower certificate, not an upper bound on the true minimal index. It does not imply the native upper bound is sharp, nor does it compare directly with the final aggregated 3*loss without the source inequalities. Joint E_joint/d <= sum_j E_j/d. This rules out treating the known Frobenius filtration as a demonstration that the large native upper budget is unavoidable.

Adaptive decision: first unify charts and then merge the single-pair lower-bound states by the tensor max formula, rejecting additive/divisibility-by-m and orientation enumeration. After bounding its strength, stop pursuing stronger lower obstructions absent a new link to a usable upper estimate. Return to the actual positive-index supplier and the accepted relative C endpoint; do not keep iterating isolated model refinements. Retain exact source and old branches. The generic determinant leaf is the same RUN124 prepared Lean lemma; no duplicate native build, no rh_scan/prune/reduce/auto/frontier run, and no new kernel result. General O(N) proof discovery not established.

## 4. Executed reproducible exact regression (BigInt)
The following was executed: single bound cases 7200; joint cases 2160; strict improvement over maximum single certificate 1980; 99 cases with naive sum exceeding J*d (therefore an impossible universal lower bound); no mismatch. These count finite synthetic rank formulas, NOT actual RH parameters or kernel verification. Independent histogram convolution computes the same sum without the complement formula.

```javascript
function C(n,k){if(n<k||k<0)return 0n;let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);return v}
function rank(n,q,L,P,t){return n-t*(P+1)<0?0n:C(n-t*(P+1)+q-1,q-1)**BigInt(L)}
let single=0,combined=0,strict=0,negative=0;
for(let n=1;n<=30;n++)for(let q=2;q<=5;q++)for(let L of [2,4,6])for(let P of [2,3,5,7])for(let J of [1,3,8,19,60]){
let d=rank(n,q,L,P,0),E=0n;for(let t=1;t<=Math.floor(n/(P+1));t++)E+=BigInt(Math.min(J,L*t)-Math.min(J,L*(t-1)))*rank(n,q,L,P,t);
if(E*BigInt((q-1)*(P+1))>d*BigInt(n+q-1))throw Error("cap");single++;
}
for(let n=3;n<=18;n++)for(let q=2;q<=4;q++)for(let P of [2,3,5])for(let Ls of [[2,2],[2,4],[2,2,2]])for(let J of [1,3,8,15,40]){
let ds=Ls.map(L=>rank(n,q,L,P,0));let D=ds.reduce((a,b)=>a*b,1n);let E=0n, sum=0n, max=0n;
for(let k=1;k<=J;k++){let complement=1n;let each=[];for(let i=0;i<Ls.length;i++){let v=rank(n,q,Ls[i],P,Math.ceil(k/Ls[i]));complement*=ds[i]-v;each.push(v*(D/ds[i]));}E+=D-complement;sum+=each.reduce((a,b)=>a+b,0n)}
for(let i=0;i<Ls.length;i++){let e=0n;for(let k=1;k<=J;k++)e+=rank(n,q,Ls[i],P,Math.ceil(k/Ls[i]))*(D/ds[i]);if(e>max)max=e}
if(E<max||E>sum||E>BigInt(J)*D)throw Error("joint bound");
let hist=Ls.map((L,i)=>Array.from({length:Math.floor(n/(P+1))+1},(_,t)=>[Math.min(J,L*t),rank(n,q,L,P,t)-rank(n,q,L,P,t+1)]));
let oracle=0n;function walk(i,e,m){if(i===hist.length){oracle+=BigInt(e)*m;return}for(let [w,h] of hist[i])walk(i+1,Math.max(e,w),m*h)}walk(0,0,1n);
if(E!==oracle)throw Error("hist");if(E>max)strict++;if(sum>BigInt(J)*D)negative++;combined++;
}
console.log({single,combined,strict,negative});
```

RESUME HERE: in the shared actual positive-index path, inspect New/TwistedHecke/ElementaryDivisors.lean hasType_twisted_hecke and isolate the specific approximate-projector supplier exists_projector used by the pairing, choosing a shorter sufficient pairing statement rather than optimizing the now-quantified lower obstruction. Check against theta/kernel peers first; leave native common-q replay to RUN127 and retain all marked bounds until an exact replacement audit. HANDOFF integration, theta, kernel, editor. No global dependency retired; independent human RH remains OPEN.
