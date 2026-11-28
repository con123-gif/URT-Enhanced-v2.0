# AUDIT — near-rank orbit route does not require full span or constant amplification
28 November 2026. Human mathematical implication and executed exact integer regressions; PARTIAL, no new Lean replay or global graph deletion. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Claude and collaborators. Keep accepted RUN109 (46167991747) intact.

## Preflight and dynamic branch changes
Read mission c894234c49cf82dac100631755fe71fc01127a7b, live spine 506b7eff35b209c869626443c054e635c799a3d9, ledger e517e448ae42f472c3aded1033299db1d18fba82, swarm protocol, AGENTS, handoff, all five URT checkpoints. Read latest peer commits 332f014d (sharp shell identity and expanded-source provenance), 9d6a5ba4 (zero terminal saving for isolated nonzero edge), dc55e8a7 (invariant orbit index), 338ea99c (full-rank C candidate). Do not duplicate the sharp shell proof or pending RUN110. Actual source read: New/Heights/OneDeterminant.lean 329f004f845b9e2becc896419c8594e82dfef0a6 (IsSpread, exists_few_translates); New/Filling/FillingTheorem.lean 801448ae9b895babd0d69dc4f7967d86eb006e76; New/Endgame/ShortAndEnough.lean b99eea0689be372d84362c58272b705e104b6a3a; New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05; New/Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65; New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547; New/Core/ModuleIndex.lean 214cc116f97852925f444db42bfa36cf563af508; New/Columns/SizeEstimates.lean 0b666c5f3cead375b65b97c6af8a25675486b473; New/Columns/MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8.

Branch 1: full-rank A-to-C bypass in dc55e8a7 and 338ea99c needs full orbit span, a local index bound, and new C replay. Actual IsSpread does not imply full orbit span (counterexample below). Backtrack to native near-rank C. Branch 2: taking F equal to the entire orbit span in IsSpread proves a sharper rank bound without the few-translates potential. Recompute: full span no longer needed, and no new C proof is needed in this context. Branch 3: compare the exact residual index budget with native star rather than seeking a constant independent of D. This removes the extra constant-amplification demand; only the weighted local flag estimate remains. Branch 4: attempted transfer of complex spread to local quotient index is rejected even away from group-order primes and at perfect complex rank. Keep both full- and near-rank contexts distinct; do not retire original B or C. Native Lean/lake not found locally; rh_scan/prune/reduce/auto/frontier not executed. No queue duplication or new graph claims.

## 1. Sharp entire-orbit rank bound from the actual spread hypothesis
Let V,W be finite-dimensional complex spaces, v=dim V>0,d=dim W>0. For maps A_s:V->W suppose the actual IsSpread property: for each F<=W there exists s with dim A_s^{-1}(F)<=((1+dim F/d)/2+eta)v. Put U=sum_s im A_s and n=dim U. Apply to F=U: every preimage is V, so cancel v>0 to get 1<= (1+n/d)/2+eta. Therefore
    d-n <= 2 eta d.
This is optimal in general: for v=d, trivial group and one projection onto a fixed codimension r subspace U, the largest preimage dimension at dim F=f is r+min(f,d-r). The IsSpread inequality holds for every f iff r<=2 eta d (the maximum discrepancy is r/2 at f=d-r). Consequently full span follows only with an additional condition, e.g. 2 eta d<1, not from native eta=b^-2 alone.

For actual D, take A_s=goodProjTranslate(s) P (c ramifyingOp univ) in Data.ramifiedColumns_fill_rows, c the nonzero scaledInclusion constant, v=finrank C D.Column. Positivity v and d retained from columnCoords and finrank_rows_ne_zero. The source states ramifyingOp univ has range equal to ramifiedColumns; then each A_s has same range as projectedPoincare(s), and nonzero q in short_forms leaves ranges unchanged. S spans the ramified columns. Thus U is also the span of the entire B_s(S), with B_s=q projectedPoincare(s). Pick a single global basis y from this set, n=dim U. It is independent and the native covolumeSq_le gives V=n h for h=H-mR+L. Its rank obeys n>=(1-2/b^2)d, stronger than the exact native C premise n>=(1-4/b^2)d. This uses native spread, not a proof of the moment theorem; the finite selected-translate optimization can be dropped from the HUMAN conditional route only if the index estimate below is supplied.

## 2. Exact weakened index interface
At each prime p, place and coprime twist use the SAME global family y. Let O=embValRing, a valuation domain in C. Choose finitely many source vectors in S used to express the y_i individually as B_s(phi_i); let Lambda be their O-span in the ramified columns. It is finitely generated torsion-free, hence free over a valuation domain (finite matrix elimination by minimal-valuation pivot), of rank v0<=v. No claim that the whole integral column module is finite free. Apply actual Data.exists_indexDvd_Bmu_divisible to a basis of Lambda, with beta=-floor(err(p)-indicator gain(p)) as in short_forms. The recombined basis generates Gamma<=Lambda, with determinant valuation cost <=v err(p). Each Gamma vector is in the marked submodule and ramified. The same goodProjTranslate_mem_integralForms and q normalization in short_forms put every B_s(Gamma) in the local integral lift preimage J. No invariance of J itself is assumed.

Use the peer centrality identity B_s=rho(s)B_1 on rows. M=sum_s B_s(Lambda) and N=sum_s B_s(Gamma) are finitely generated, full rank n in U: M contains the chosen y, N spans the same K-space since Gamma has nonzero determinant. N<=J. For actual O the relevant finite Smith valuations may be real, not necessarily integer. For t>=0 in value group use U_t=image of {x in Lambda: a_t x in Gamma} mod maximal ideal, where v(a_t)=t. Let F_t=span_G image(Tbar(U_t)), T=B_1. The corresponding Smith threshold subspace for N in M contains F_t, hence its codimension is <=n-dim F_t. Integrating the step functions (or summing in a discrete valuation group) gives
    valuation index(M:N) <= integral_0^infinity (n-dim F_t) dt.
The value-group thresholds suffice because all Smith breakpoints lie in the value group. This is the peer dc55e8a7 argument in the actual rank-n orbit, not in the full row space. The determinant bridge IndexDvd.of_det_dvd and comap along the O-linear map e_i->y_i then produce the required recombination matrix for exactly the SAME y, at each place/twist. In particular it suffices that for every p, place and coprime twist the following bound holds for the ACTUAL marked flag:
    integral (n-dim F_t) dt <= 5 d log(1+b^2) err(p).       (O)
A stronger sufficient condition is that alpha_p >= v/(5 d log(1+b^2)), where alpha_p is the invariant quotient ratio of the peer theorem on M/mM of dimension n, not the ambient d-dimensional row space. Indeed alpha_p^{-1} v err(p) <=5d log(1+b^2)err(p). The uniform fixed c=4 proposed for the full-rank route is not required. One can further allow nonuniform per-prime upper bounds e_p for the valuation indices (times log p), provided every finite sum of e_p is <=5d log(1+b^2)B; the latter is exactly IndexLe's scope. At err(p)=0, the native determinant is a unit and Gamma=Lambda, so (O) is automatic. Only nonzero-loss places remain to check. No claim (O) follows from the existing marked operator theorem.

## 3. Feed the verified native near-rank C without new full-rank premises
Write B=budget, L=logB*B, H=mainHeight, R=remainder. Native sum_allowedLoss_mul_log_le and (O) yield IndexLe y delta with delta=5d log(1+b^2) B (or use smaller aggregate). Native C gives d(H-3L)<=n h+2delta. Since n<=d, -h<=b^2 x^99 by the native absolute estimate, and d-n<=2d/b^2,
    d(H-3L)<=d h + 2d x^99 + 2delta.
Cancel H, divide by d>0:
    mR <= 4L + 2x^99 + 10 log(1+b^2) B.
This is bounded by the original native star envelope (which has 4x^99). Thus existing native analytic endpoint suffices once (O) and actual interface are established. No proof of (O) here, no native new proof or root reachability change. The full-rank branch could still remove crude_rows, but the weaker branch no longer requires that removal, full orbit span, fixed constant amplification or a new C supplier. It retains crude_rows and the spread supplier; do not confuse removing the few-translates optimization with removing B1–B4. Context-sensitive states merged only on the same D,y,O,theta premises.

## 4. Stronger obstruction: perfect complex spread and tame group order still do not imply local amplification
Let d>=2, choose a prime p>d, O=Z_p, G=C_d cyclically permuting coordinates of K^d, Lambda=O^d, T=diag(1,p^a,...,p^a) for a>=1. Each gT is invertible over K (and over C for the same integer matrices), so complex IsSpread holds even with eta=0, v=d; full orbit span and positive rank are automatic. G has order a unit in O. Yet M=O^d and for Gamma=p^a O e_1+sum_{i>1} O e_i, T(Gamma)=p^a O^d, so N=p^a O^d. Source index a, target index da. Residue Tbar has rank 1, and alpha=1/d (F=0 attains, positive quotient ranks give lower bound 1/d). Hence no dimension-independent constant c works in general, even for p not dividing |G| and perfect complex spread. This extends the two-dimensional control in dc55e8a7 to unbounded amplification and rejects a generic rank-to-integral comparison. The matrices are a mathematical counterexample to the proposed inference, not native D inputs; actual marked flags could be much better.

## 5. Executed regression (exact JS BigInt, no Lean)
Executed in the tool JS isolate; counts rank=60133, sharp=823192, scalar=267525, zero failures. Second exact exponent-vector test cases=195, reject=180, zero failures. Reproducible JS:
```js
let rank=0,sharp=0,scalar=0;
for(let b=2n;b<=30n;b++)for(let d=1n;d<=300n;d++){
 for(let n=0n;n<=d;n++)if(2n*b*b*d<=b*b*(d+n)+2n*d){
  if(b*b*(d-n)>2n*d || b*b*n<(b*b-4n)*d)throw Error("rank");rank++;
 }
 let r=2n*d/(b*b);
 if(r>0n)for(let f=0n;f<=d;f++){
  let pre=r+(f<d-r?f:d-r);
  if(2n*b*b*pre>b*b*(d+f)+2n*d)throw Error("projection");sharp++;
 }
}
for(let b=2n;b<=12n;b++)for(let d=1n;d<=40n;d++)for(let n=0n;n<=d;n++){
 if(b*b*(d-n)>2n*d)continue;
 for(let H=-7n;H<=7n;H++)for(let M=-7n;M<=7n;M++){
  let L=2n,B=1n,c=3n,X=3n,delta=c*d*B,h=H-M+L;
  if(-h>b*b*X || d*(H-3n*L)>n*h+2n*delta)continue;
  if(M>4n*L+2n*X+2n*c*B)throw Error("scalar");scalar++;
 }
}
let cases=0,reject=0;
function prime(p){for(let j=2;j*j<=p;j++)if(p%j===0)return false;return p>=2}
for(let d=2;d<=40;d++){let p=d+1;while(!prime(p))p++;
 for(let a=1;a<=5;a++){
  let te=Array.from({length:d},(_,i)=>i===0?0:a),ge=Array.from({length:d},(_,i)=>i===0?a:0);
  let me=Array(d).fill(Infinity),ne=Array(d).fill(Infinity);
  for(let g=0;g<d;g++)for(let i=0;i<d;i++){
   let j=(i+g)%d;me[j]=Math.min(me[j],te[i]);ne[j]=Math.min(ne[j],te[i]+ge[i]);
  }
  if(me.some(x=>x!==0)||ne.some(x=>x!==a)||ge.reduce((x,y)=>x+y,0)!==a||
    ne.reduce((x,y)=>x+y,0)!==d*a||d%p===0)throw Error("orbit control");
  cases++;if(d>4){if(d*a<=4*a)throw Error("bad");reject++;}
 }
}
console.log({rank,sharp,scalar,cases,reject});
```
Tests are bounded arithmetic and model controls, not proofs of arbitrary ranks or actual D. Proof is sections 1–4. No benchmark of general proof discovery.

RESUME HERE: for actual marked primes inspect the Smith flags of S=im(Y^m)+p^jetCeil integralColumns (and separately N Fourier operator), and prove or refute the weakened weighted orbit-codimension criterion (O) on the SAME finite local source lattice for the fixed global y. Use zero-loss unit cases without further work. Share this near-rank interface with integration and character-boxes; preserve full-rank alternative, original terminal graph and all unresolved obligations. Native formalization of the rank lemma and index bridge in existing authenticated workspace remains pending. Verdict PARTIAL (mathematical weakening); DISAGREE with any generic complex-to-local inference.
