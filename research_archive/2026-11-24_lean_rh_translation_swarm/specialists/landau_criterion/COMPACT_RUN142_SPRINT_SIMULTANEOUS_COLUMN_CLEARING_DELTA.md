# RUN142 — simultaneous column clearing at the B3 finite gauge caller
30 November 2026, 03:19 GMT cycle. Source-matched HUMAN proof of the assigned column-clearing supplier, not native replay. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, pinned sprint and lightning directives, five linked checkpoints, ledger 73eddf4a7e417b62954f99c1ce8d6ac05157d749, manager 03:12 board, latest spine b48b22813f7958483ac63892f465317f69c732d7, RUN141 e1d52ce0d4d6498c930522d12d99fc0236835bd5 consulted. No new standalone native wrapper.

## Actual caller substitution (editor can use this paragraph)
Stack the native rows M=[v; N restricted to inr∘inr; (u^(-1)-1)N restricted to inl], N=y x^(-1)E with E=F.orthonormalPart, using exactly sigma: SplitIndex rho (Fin rho) ⊕ Fin(F.volumeExponent+m+5) ≃ iota and embedding i= sigma∘inl. Ordinary transpose Hermite gives M^T=U_i D with U in GL_iota(R). If J_i is the column inclusion, U_i=U J_i, hence for V=(U^(-1))^T, MV=D^T J_i^T. Thus Y=V J_(sigma∘inr) simultaneously annihilates all stacked rows, with V and V^(-1) integral. The remaining inr rows of (u^(-1)-1)NY vanish by the original BesselU row identity (StandardLevel:170–173, not arbitrary unipotence); this yields vY=0 and (u^(-1)-1)NY=0 for the SAME Y. For any integral t, r=x^(-1)EYt is integral by original E,x^(-1),V hypotheses. Writing the native position y'=y^(-1)u y k gives (xy')^(-1)EYt=k^(-1)r; the divided difference g^(-1)(r-k^(-1)r) is integral by k^(-1)∈K(g), even if g is not an R-unit. Hence Yt∈W with the original level conditions. Keep sigma/cardinalities, valPair, x∈box, y'∈positions, u∈besselU, k∈K(g), integral data, alpha/self-conjugate depth, and subsequent Haar/measure/quadric premises unchanged. Both pointwise clauses and the content integral reuse this Y, not independently cleared blocks.

## Direct support-only proof (avoids unexplained full Hermite in this human supplier)
For any finite k×n matrix M over the original commutative A and injection i:k→n, enumerate the rows a. Maintain after each row that the processed rows have support only in the selected prefix of i(k). For the next row a use its prescribed new pivot i(a) and visit every still-unused nonpivot column j. Both columns are zero in every previously processed row. For the current pair (x,y), valPair supplies e∈R idempotent with R x+R y=R t, t=(1-e)x+ey. Therefore q=ex+(1-e)y=ct for some c∈R. No division, no pivot-unit or rank assumption (including t=0). Right multiply in the (i(a),j) columns by
    P_e E_c, P_e=[[1-e,e],[e,1-e]], E_c=[[1,-c],[0,1]].
Then (x,y) P_e E_c=(t,0), inverse E_c^(-1)P_e has integral entries. Previously processed rows stay zero in these two columns; already cleared columns in the current row are untouched. At completion all rows vanish outside i(k). Product V is integral invertible with integral inverse. This is the exact conclusion of FrameAction:85–88; the transpose formula above independently confirms the orientation. It extends RUN141's idempotent pair operation without its extra selected-unit condition. No block weights, nonzero pivot, common valuation maximum, or Hermitian transpose needed. It is not a replacement for the full weighted Hermite theorem elsewhere.

## Adaptive navigation and evidence
Considered independent clearing of the two row blocks (does not ensure same Y), separate pivot selection per row without preserving prior supports (unsafe), and native transpose factorization. The exact transpose identity immediately settles simultaneous support with the same embedding; remaining cost is existence of an integral frame. Reuse RUN141's pair operation but drop its unit premise because only a multiple q=ct, not division, is needed. After each row, resistance decreases by the number of still-unpaid row supports while retaining previous zero constraints; merge the direct proof with the native column-clearing conclusion in the same context. Do not touch weighted Hermite consumers or infer a global deletion. No full graph scan, native engine, new CI dispatch or O(N) general proof-discovery claim.

Pinned source:
- New/Filling/StandardLevel.lean ec149f4a38c54931f75c7e106ce94d1d6e65c5a4:146–196, especially 160–177 and 181–182.
- Lib/Adelic/Witt/FrameAction.lean cd3f13d59a5f2351c2fa22267765c723bd3b6001:55–69,82–88 (ordinary transpose, inverse orientation).
- Lib/General/Groups/ValuationPair.lean 46f7d3a3fc67d432aa9c6a52997563aff69f4f95:378–385 (idempotent module containment).
- New/RealPlace/WeightPlancherel.lean 65619443ca5867bf45af038448a16dc1262103fd and prior RUN138/141 for caller context. BesselU row identity is retained as the exact named native premise in StandardLevel:172, not rederived here.

Executed JS exact finite regression (Z/8 and Z/9, R=A, not a semilocal-field or Haar proof). Initial harness incorrectly required the current row to be entirely cleared before visiting all its columns; failed the support assertion. Corrected to test earlier rows at every step, and the current row only on already-visited columns until the end. Reproduce:
```js
const mod=(x,q)=>((x%q)+q)%q, I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))), mm=(A,B,q)=>A.map(r=>B[0].map((_,j)=>mod(r.reduce((s,x,k)=>s+x*B[k][j],0),q))), eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
function clear(M,q,emb){
 const n=M[0].length;let C=M.map(r=>r.slice()),V=I(n),U=I(n),used=new Set(),swaps=0;
 for(let a=0;a<M.length;a++){
  const i=emb[a];used.add(i);const done=new Set();
  for(let j=0;j<n;j++)if(!used.has(j)){
   const x=C[a][i],y=C[a][j];
   let e=0,u=Array.from({length:q},(_,k)=>k).find(k=>mod(k*x,q)===y);
   if(u===undefined){e=1;u=Array.from({length:q},(_,k)=>k).find(k=>mod(k*y,q)===x);swaps++;}
   if(u===undefined)throw Error("valuation pair");
   const P=I(n),E=I(n),Ei=I(n);P[i][i]=P[j][j]=1-e;P[i][j]=P[j][i]=e;E[i][j]=mod(-u,q);Ei[i][j]=u;
   const T=mm(P,E,q);C=mm(C,T,q);V=mm(V,T,q);U=mm(mm(Ei,P,q),U,q);done.add(j);
   for(let b=0;b<a;b++)for(let l=0;l<n;l++)if(!used.has(l)&&C[b][l])throw Error("previous support");
   for(const l of done)if(C[a][l])throw Error("current cleared support");
  }
  for(let b=0;b<=a;b++)for(let l=0;l<n;l++)if(!used.has(l)&&C[b][l])throw Error("final row support");
 }
 if(!eq(mm(M,V,q),C)||!eq(mm(V,U,q),I(n))||!eq(mm(U,V,q),I(n)))throw Error("witness");
 return {C,V,swaps};
}
let seed=137, samples=0, swaps=0,zero=0,orientationFailures=0;
for(let k=0;k<1000;k++)for(const q of [8,9]){
 const M=Array.from({length:2},()=>Array.from({length:4},()=>{seed=(1664525*seed+1013904223)>>>0;return (seed>>>8)%q;}));
 if(k%11===0)M[0].fill(0);
 if(k%13===0)M[1]=M[0].slice();
 const {C,V,swaps:s}=clear(M,q,[2,0]);samples++;swaps+=s;if(M[0].every(x=>!x))zero++;
 const Vt=V[0].map((_,j)=>V.map(r=>r[j]));const bad=mm(M,Vt,q);if(bad.some(r=>r[1]||r[3]))orientationFailures++;
}
const a=clear([[2,1,0,0],[0,0,0,0]],8,[0,2]),b=clear([[1,3,0,0],[0,0,0,0]],9,[0,2]);console.log({samples,swaps,zero,orientationFailures,splitPivot:a.swaps!==b.swaps});
```
Actual corrected output: samples=2000, swaps=1533, zero=182, orientationFailures=1972, splitPivot=true. Finite cases include dependent rows and nonstandard embedding; wrong transpose control failed in 1972 cases. Direct job lists 46167991747 and 46292558378 each 3 completed success (run jobs 141049807770 and 141439291679). No new Lean compilation, independent audit, actual dependency retirement, or source reduction.

HANDOFF editor/manager: replace the generic simultaneous-column-clearing premise at the existing finite B3 gauge caller with the support induction and exact V/Y orientation; keep the original Bessel row identity and integral geometry hypotheses. RUN138–141 content, cone and shell proofs need no repetition. Original Main and independent human assembly remain OPEN. Latest direct spine 7270 whitespace words; no ten-page typeset evidence.
RESUME HERE: subject to manager board, derive the exact BesselU inr row identity used at StandardLevel:170–174 from its pinned subgroup definition (resolve via imports), retaining the same eStar row and inverse orientation; no new cone, content or Hermite variant.
