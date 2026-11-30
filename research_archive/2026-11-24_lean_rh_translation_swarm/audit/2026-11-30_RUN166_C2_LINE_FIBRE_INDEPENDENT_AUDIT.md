# RUN166 — independent C2 line-fibre audit at Model.congruence
30 November 2026. Manager board 21b732c6a9060f1c4bb5363b52a71f264f86ac12, mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine 40ec141a9c75c033536da22911496fbd237f2bf1, ledger 7e9af61ffe051ebb075df16d9e9870c7fa225568. Pinned directives 6369213f644dce0fd862090490e048b4723ba17e and 915f23bed902066111065dbdf0c5c3342d15fb52 read; five URT checkpoint excerpts consulted. Audit of character-box note blob 6a462d34832b46e1c85907d5b3c0e02e7c20eb24, not independent discovery. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude; classical subspace complement counting.

## Decision and manuscript-ready replacement
AGREE with the integer line-fibre cancellation; clarify the direction of the last transport and the scope of the residue extension. Model.congruence quantifies **every field k of characteristic p**, not only finite or perfect fields. The auxiliary field K in congruence_step is algebraically closed with a surjective residue map; it is not asserted to be a finite extension of the residue field of the countable point z. The finite field of size q is ResField(w), used for the subspace indices only. Keep original x, prime-killing assumption, common z, valuation arc and common legs, safe/good split place, full original hypotheses of the geometric congruence_step, and p^m_A=q^(n-dim A) with m_A=(n-dim A)f, q=p^f.

Let y'_A denote the reduced Frobenius-twisted arc points in the common K. The geometric supplier gives W != 0 with y'_A depending only on A+W. Choose a line L <= W after W has been supplied. For B >= L, b=dim B, the fibre A+L=B is B itself and precisely the complements of L in B. Fix any B=L direct sum C. Projection onto C restricts to an isomorphism on each complement; its inverse is c -> c+g(c) for a unique linear g:C->L. Conversely each graph is a complement. Therefore q^(b-1) complements, including the zero complement when b=1. With the original integer weight mu(A)=(-1)^dim A q^choose(dim A,2), the coefficient at B is exactly mu(B)+q^(b-1)mu(C)=0. This proves Cancels(mu,A->A+L) over Z, not merely modulo p. Since (A+L)+W=A+W, push forward first to A+W and then to y'_A, or merge those transports directly. Keep repeated indices with their integer multiplicities; never deduplicate points before summation.

For original twisted points y_A over k, establish **FactorsThrough(y,y')**: if y'_A=y'_B, both sides are the pullbacks of the corresponding twisted z-points along the same field embedding into K, by naturality of iterated Frobenius. Spec of that field embedding is epi, so cancel this *precomposition* to obtain equality at z; precompose with Spec of the residue-field embedding into k to obtain y_A=y_B. This works for arbitrary k, not requiring surjectivity of Frobenius on k. Apply Cancels.mono to this implication. This is the exact direction used at ModelExistence 99–101. It is not a map from arbitrary K-points to k-points nor equality of the Hecke leg morphisms. The earlier central kernel calculation at 97–98 is still required; do not cancel it as part of the combinatorial simplification.

## Exact source matches
- Lib/Shimura/IntegralModel/ModelExistence.lean fc9ac013a589a298a1f5139d4107a0647abf1949: 87–91 common residue point/arc and congruence_step, 92–96 two Cancels.mono applications and original four-line inversion/q-binomial, 97–98 prime kernel, 99–101 iterateFrobenius_comm and cancel_epi.
- Lib/Shimura/CongruenceRelation/CongruenceStep.lean fa7480e3eec58abe19bbdf61dfa5598e6b722159: 23–31 exact algebraically closed k, surjective pi, full supplier hypotheses, nonzero W and FactorsThrough; 104–122 geometric construction remains.
- Lib/Shimura/Uniformisation/RiemannFormAdelic.lean 0eff57ba126347876b3697fffaa11308ad6de073: 80–83 exact integer weight and exponent.
- Lib/General/Geometry/LocalTerms.lean e924464dc0410fb445bc48e63ba53458755d47e1: 90–94 arbitrary field k and point killing the prime set.
- Lib/Cohomology/Etale/Defs.lean 03e6459a8cecc33498c8feeb3df1b06da807f6c3: 188–193 Cancels and correct FactorsThrough direction.
- Lib/Adelic/Adeles/IdeleHilbert90.lean a2136c7b9d7e7f4ab291bbab633e46958e71bb23: 30–52 original q-binomial. No claim that other callers disappear.

## Adaptive navigation and negative controls
Original lower-sum inversion is valid, but introduces two combinatorial suppliers. On seeing W nonzero, refine to a line, prove fibre classification, then recompute: only count and exponent identity remain. Once paid, merge the shared context through A+W and reuse exact native descent. Backtrack from W=0, p substituted for q when f>1, deduplicating coefficients, and a fictitious reverse map K-points to k-points. No global graph rescan or retirement. Manager's 4-line native block already compact; no native candidate authorized here and no measured source savings. Human simplification only. No O(N) general proof-search claim.

## Executed independent finite model
RREF basis enumeration (rather than peer's iterative closure of all subspaces), all lines and all nonzero W, exact GF(4), GF(9) arithmetic plus prime fields, integer BigInt weights. Rows (q,n,subspaces,lineFibres,complements,transports,wFibres,dedupBad,wrongQBad,zeroWBad,frob):
2,3,16,35,77,560,50,50,0,16,18
2,4,67,240,765,16080,446,446,0,67,18
3,3,28,78,286,2184,105,105,0,28,27
4,3,44,147,777,6468,190,190,126,44,18
9,2,12,20,100,240,21,21,10,12,27
Totals 167 subspaces, 520 line fibres, 2005 complement membership/dimension/intersection checks, 25532 transport checks, 812 W-fibre cancellations, 812 first-index dedup counterexamples, 136 wrong-q counterexamples, 167 W=0 singleton nonzero controls, 108 prime-field inclusion Frobenius checks. Finite checks are regressions, not a proof of geometric supplier, arbitrary-field naturality or Lean replay.

Reproduce in Node (executed equivalent code in JS isolate, output via text rather than console):
```js
function audit(p,e,n){
 const q=p**e, mod=x=>(x%p+p)%p, digits=(x,k,b)=>Array.from({length:k},(_,i)=>Math.floor(x/b**i)%b), enc=(a,b)=>a.reduce((s,x,i)=>s+x*b**i,0);
 const add=(a,b)=>enc(digits(a,e,p).map((x,i)=>mod(x+digits(b,e,p)[i])),p);
 const mul=(a,b)=>{if(e===1)return mod(a*b);const [x,y]=digits(a,2,p),[z,w]=digits(b,2,p);return enc([mod(x*z+(p===2?1:-1)*y*w),mod(x*w+y*z+(p===2?1:0)*y*w)],p)};
 const pow=(x,k)=>{let y=1;for(;k;k=Math.floor(k/2),x=mul(x,x))if(k%2)y=mul(y,x);return y};
 const vecs=Array.from({length:q**n},(_,i)=>digits(i,n,q)), plus=(a,b)=>enc(vecs[a].map((x,i)=>add(x,vecs[b][i])),q);
 const scale=(c,a)=>enc(vecs[a].map(x=>mul(c,x)),q);
 const key=S=>[...S].sort((a,b)=>a-b).join(",");
 const span=rows=>{let S=new Set([0]);for(const r of rows)S=new Set([...S].flatMap(a=>Array.from({length:q},(_,c)=>plus(a,scale(c,r)))));return S};
 const join=(A,B)=>new Set([...A].flatMap(a=>[...B].map(b=>plus(a,b))));
 const le=(A,B)=>[...A].every(x=>B.has(x));
 const weight=(d,Q=q)=>BigInt(d%2?-1:1)*BigInt(Q)**BigInt(d*(d-1)/2);
 const assert=(x,msg)=>{if(!x)throw Error(msg)};
 let all=[];
 for(let mask=0;mask<(1<<n);mask++){
  let piv=Array.from({length:n},(_,i)=>i).filter(i=>mask>>i&1), d=piv.length, rows=piv.map(i=>Array.from({length:n},(_,j)=>+(i===j)));
  let slots=piv.flatMap((v,i)=>Array.from({length:n},(_,j)=>j).filter(j=>j>v&&!piv.includes(j)).map(j=>[i,j]));
  for(let k=0;k<q**slots.length;k++){
   let ds=digits(k,slots.length,q);slots.forEach(([i,j],h)=>rows[i][j]=ds[h]);
   let S=span(rows.map(r=>enc(r,q)));assert(S.size===q**d,"dimension");all.push({S,d,k:key(S)});
  }
 }
 let by=new Map(all.map(a=>[a.k,a]));assert(by.size===all.length,"RREF uniqueness");
 for(let x=1;x<q;x++)assert(pow(x,q-1)===1,"field");
 let lines=all.filter(a=>a.d===1), pos=all.filter(a=>a.d>0), out={q,n,subspaces:all.length,lineFibres:0,complements:0,transports:0,wFibres:0,dedupBad:0,wrongQBad:0,zeroWBad:0,frob:0};
 const joins=new Map();const jn=(a,b)=>{let k=a.k+";"+b.k;if(!joins.has(k)){let v=by.get(key(join(a.S,b.S)));assert(v,"join");joins.set(k,v)}return joins.get(k)};
 for(let L of lines){
  let fibres=new Map();
  for(let A of all){let B=jn(A,L);if(!fibres.has(B.k))fibres.set(B.k,[]);fibres.get(B.k).push(A)}
  for(let [k,as] of fibres){
   let B=by.get(k), cs=as.filter(a=>a.k!==k);assert(le(L.S,B.S),"contains line");
   assert(as.length===q**(B.d-1)+1&&cs.length===q**(B.d-1),"complement count");
   for(let C of cs){assert(C.d===B.d-1&&le(C.S,B.S)&&[...L.S].filter(x=>C.S.has(x)).length===1,"complement");out.complements++}
   assert(as.reduce((s,a)=>s+weight(a.d),0n)===0n,"integer cancellation");out.lineFibres++;
   if(as.reduce((s,a)=>s+weight(a.d,p),0n)!==0n)out.wrongQBad++;
  }
 }
 for(let W of pos){
  let sums=new Map(), dedup=new Map();
  for(let A of all){let B=jn(A,W);sums.set(B.k,(sums.get(B.k)||0n)+weight(A.d));if(!dedup.has(B.k))dedup.set(B.k,weight(A.d));}
  for(let [k,v] of sums){assert(v===0n,"W fibre");out.wFibres++;if(dedup.get(k)!==0n)out.dedupBad++}
  for(let L of lines.filter(l=>le(l.S,W.S)))for(let A of all){assert(jn(jn(A,L),W).k===jn(A,W).k,"factor through");out.transports++}
 }
 for(let A of all)if(weight(A.d)!==0n)out.zeroWBad++;
 for(let x=0;x<p;x++)for(let m=0;m<9;m++){assert(pow(x,p**m)===x,"Frobenius naturality");out.frob++}
 return out;
}
console.log([[2,1,3],[2,1,4],[3,1,3],[2,2,3],[3,2,2]].map(a=>audit(...a)));
```

RUN109 historical actual persisted status b79fa2f7645c9a43ba4568bea712d13dbb1a847c rc0, 928.49s; jobs API 3/3 success directly verified. No new native compile, graph retirement, root audit or independently rebuilt candidate; manager controls native scheduling. A1–C3 remain OPEN.

RESUME HERE: editor may replace the local inversion exposition with the direct line count and exact pairwise descent above, if shorter; retain original 97–101 and all geometric suppliers, no parallel manuscript and no new native dispatch. Manager to assign next independent audit. AGREE scoped human cancellation and transport; PARTIAL complete RH reconstruction.
