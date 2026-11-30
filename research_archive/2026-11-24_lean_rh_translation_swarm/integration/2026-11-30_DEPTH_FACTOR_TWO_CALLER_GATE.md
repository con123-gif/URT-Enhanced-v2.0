# A1 depth factorization — both caller interfaces and subtractive gate
30 November 2026, 10:55 GMT cycle. Source-matched human interface audit; no native replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207 (Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679). Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64; pinned 6369213f and 915f23be read; five lightning checkpoints inspected. Board 05a6c60d0f7136f41efedbb9955a6bd6dd9ef697, ledger f7054ddac31dbd2a37422135f112e13960862c8d, spine ae7b99d62deb04a2a70286b4a6895082b3fac2f1 (8415 whitespace words directly counted). Source ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307 lines 77–140, 217–260; Counting.lean 42f70c497698b45ac20533664cb50929222151b9 161–175; TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144 74–96. Reuse prime RUN149 depth join 605411cc and RUN150 of_pairing (blob 4c07648cc9cb5c38f52bca8646cdeef7f23ae209), independent audits pending; no duplication of their Smith argument.

## Both calls, same ring and exponents, different frame maps
Let C=GL/𝒫 be the finite coset set, L the letter-monomial index, A=H×X, E=H×(X×C). Both calls factor matrices from O^(A×L) into O^(E×L), with their own Q,d,R and Q',d',R'. Define B_d=diag(w^depth), D_b=diag(b) for the projector's diagonal coefficient vector b (not the coset variable). With e=(h,c0,t) and input (h',x), the first frame map is (h,src(c0,t)), with g_e=transposeGL(g(c0,t)); the second is (h,c0), with g'_e=t.out⁻¹. The first induced map to A×C is surjective because hs is injective from finite X×C to itself, hence bijective, then take product with id_H and reassociate. The second induced map is exactly (h,c0,t)↦((h,c0),t), since [t.out]=t. Thus both calls satisfy the same original surjection hypothesis but do not identify their frames. Keep CharZero O, nonunit p=w² (therefore w nonunit and nonzero), same a<r (from adjacent a+1=r), finite bound x on depth, and original HeckeSizes, including its degree guard. Both supply left inverse, determinant divisor and all j,e,h with 2c≤h excess membership modulo w^c. No stronger discrete valuation or frame restriction.

Write A0=(k+k²)(o0 N)N; c=2A0+2, projector scale p^A0=w^(2A0), y≥6c+2. The hQ' test for hZ' is legal at threshold y−(4c+2)≥2c, hQ test for hZ at y≥2c. In the pairing congruence the projector pays w^c and therefore w^(2A0+1); transposing R'Q'=1 yields Q'^T R'^T=1; the block U and inverse U^-1 cancel because they act on H, separately from the monomial operator. For the translate condition the difference Qv−M v' is in w^c excess at threshold y slice by slice, since both hQ and hZ apply. If that difference equals w^(2A0+1)F, applying every Levi translate and cancelling the nonzero power yields w | each forbidden coefficient of F, hence membership in the maximal ideal. This only checks threshold/interface compatibility; RUN150's next scoped audit still owns full of_pairing and vec orientation.

## Exact final caller orientation (lines 249–260)
Put J1=Qd, J2=Q'd', let U=blockDiagonal(u) act on the H coordinate per (c0,t), and β=Q'^T(U⊗D_b). Before any norms or determinant bounds,
    d'^T β Q d = J2^T (U⊗D_b) J1.
For output (h,c0,i), input (h',x,j), expand one coset t with src(c0,t)=x, sum over monomial v:
    u(c0,t)_(h,h') rho(t.out⁻¹)_(v,i) b_v w^(2 depth(v)) rho(g(c0,t)^T)_(v,j).
The native hρ identity is b_v rho(g^T)_(v,j)=b_j rho(g)_(j,v), so the sum becomes
    b_j Σ_t u(c0,t)_(h,h') [rho(g(c0,t)) diag(p^depth) rho(t.out⁻¹)]_(j,i).
This is precisely hY's coefficient with the **input** scalar b_j (after the original coordinate equivalence ε). No inverse of b_j; no assumption of invertibility of projector scale. The same actual factors d and d'^T are used for the two determinant payments. The factor orientation survives for all original indices, not just one frame. Do not switch b_j to b_i or use g in place of transposeGL(g) at the first factor. This is a source-matched bridge, not a new theorem replacing depth factorization or its root lemma.

## Adaptive gate
First attempted merging the factors at their common dimensions; reject because the two frame maps differ, and their left inverses have different domains/witnesses. After the transpose/intertwiner identity, merge only their common exponent budget and identical depth bound; retain both determinant and excess suppliers. RUN152 (blob c6924be17658b36f830073edd4329f094f3a4c37) rejects uncapped divisibility, single-frame root hypotheses and floor-only rounding by explicit counterexamples. Recompute: no literal net-negative in-place patch delivered, so no eligible native job; do not introduce a wrapper, dispatch or retire a dependency. A1 remains OPEN; no general O(N) discovery or verified source subtraction. Original 76149 vs alternate 81138 lines inherited, not recounted. Existing nine job receipts directly rechecked: RUN109 46167991747 pick/run/record IDs 141049757839/141049807770/141054376890, RUN119 46232195227 IDs 141250255511/141250339798/141255322929, RUN132 46292558378 IDs 141439225567/141439291679/141446926342: all completed/success. No fresh Lean or scanner/pruner execution.

## Executed exact finite regression
The following JS BigInt calculation executed in the tool isolate, not Lean. It uses two degree-two symmetric-power letters, second inverse transpose, nontrivial diagonal intertwiner, abstract finite coset labels and distinct source permutations, non-symmetric integral invertible u. These are algebraic model checks, not evidence that the toy labels realize a parahoric quotient or a proof of the deep native supplier. Output {"frame":72,"transpose":2916,"product":7776,"inverse":144,"negative":4608}. Negative controls count entries that fail if the output rather than input diagonal scalar is used.

```js
const run=()=>{const tr=A=>A[0].map((_,j)=>A.map(r=>r[j]));
const mul=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,v,k)=>s+v*B[k][j],0n)));
const kron=(A,B)=>A.flatMap(r=>B.map(s=>r.flatMap(a=>s.map(b=>a*b))));
const inv=([[a,b],[c,d]])=>{let e=a*d-b*c;if(e!==1n&&e!==-1n)throw Error("unit");return [[d/e,-b/e],[-c/e,a/e]]};
const sym=([[a,b],[c,d]])=>[[a*a,a*b,b*b],[2n*a*c,a*d+b*c,2n*b*d],[c*c,c*d,d*d]];
const rho=g=>kron(sym(g),sym(tr(inv(g))));
const diag=v=>v.map((x,i)=>v.map((_,j)=>i===j?x:0n));
const eq=(x,y)=>x===y;
const range=n=>Array.from({length:n},(_,i)=>i);
const F=[2n,1n,2n], B=F.flatMap(x=>F.map(y=>x*y));
const dep=range(3).flatMap(i=>range(3).map(j=>2-i+j));
const C=range(3), X=range(2), H=range(2), I=range(9);
const slots=H.flatMap(h=>X.flatMap(x=>I.map(i=>[h,x,i])));
const rows=H.flatMap(h=>X.flatMap(c=>C.flatMap(b=>I.map(i=>[h,c,b,i]))));
let frame=0,transpose=0,product=0,inverse=0,negative=0;
for (const w of [2n,3n]) for (const shift of [0,1,2]){
 const src=(c,b)=>(c+b+shift)%2, cls=(c,b)=>(b+shift)%3;
 const pairs=new Set(X.flatMap(c=>C.map(b=>src(c,b)+","+cls(c,b))));
 const pairs2=new Set(X.flatMap(c=>C.map(b=>c+","+b)));
 if(pairs.size!==6||pairs2.size!==6)throw Error("surjectivity");frame+=12;
 const g=(c,b)=>[[1n,BigInt(c+2*b+shift+1)],[0n,1n]];
 const rep=b=>[[1n,0n],[BigInt(b+1),1n]];
 const u=(c,b)=>[[1n,BigInt(c+b+1)],[1n,BigInt(c+b+2)]];
 const D=dep.map(d=>w**BigInt(d));
 const GS=X.map(c=>C.map(b=>rho(g(c,b))));
 const GT=X.map(c=>C.map(b=>rho(tr(g(c,b)))));
 const V=C.map(b=>rho(inv(rep(b))));
 for(const c of X)for(const b of C){
  for(const i of I)for(const j of I){if(B[i]*GT[c][b][i][j]!==B[j]*GS[c][b][j][i])throw Error("intertwiner");transpose++;}
  const ui=mul(u(c,b),inv(u(c,b)));for(const i of H)for(const j of H){if(ui[i][j]!==BigInt(i===j))throw Error("inverse");inverse++;}
 }
 const J1=rows.map(([h,c,b,i])=>slots.map(([h2,x,j])=>h===h2&&src(c,b)===x?D[i]*GT[c][b][i][j]:0n));
 const J2=rows.map(([h,c,b,i])=>slots.map(([h2,x,j])=>h===h2&&c===x?D[i]*V[b][i][j]:0n));
 const UJ=rows.map(([h,c,b,i])=>slots.map(([h2,x,j])=>src(c,b)===x?u(c,b)[h][h2]*B[i]*D[i]*GT[c][b][i][j]:0n));
 const A=mul(tr(J2),UJ);
 for(let k=0;k<slots.length;k++)for(let l=0;l<slots.length;l++){
  const [h,c,i]=slots[k], [h2,x,j]=slots[l];
  let expected=0n,wrong=0n;
  for(const b of C)if(src(c,b)===x)for(const v of I){
   const t=u(c,b)[h][h2]*GS[c][b][j][v]*D[v]*D[v]*V[b][v][i];
   expected+=B[j]*t; wrong+=B[i]*t;
  }
  if(A[k][l]!==expected)throw Error("caller");
  if(A[k][l]!==wrong)negative++;
  product++;
 }
}
if(!negative)throw Error("negative control");
return {frame,transpose,product,inverse,negative};};
console.log(run());
```

RESUME HERE: manager to register no eligible depth-tail native job; preserve RUN149 four-clause derivation pending independent audit and both caller factors. Next distinct integration target only after latest manager allocation or literal positive-net original-statement patch. HANDOFF manager/editor/audit: the weighted transpose orientation is a compact caller seam, not an extra manuscript or new proof body.
