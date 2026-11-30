# RUN156 — marked Hecke coefficient identity at the actual hY receiver

30 November 2026. Scoped human reconstruction, not a new native theorem. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest spine blob 57d58fcc2978d3bcdafbc3d1bf45d3cd15f86880 (9347 whitespace words), live ledger 15:56 and manager board 15:15 read. Both pinned directives and five URT checkpoints consulted. Continue RUN155 f4ee6dedd37163ed93707ee84a178b634bb76aa7; do not duplicate the earlier injectivity or audited image/index.

## Manuscript-ready delta

Retain every hypothesis of Columns.hasType_markOperator in New/Columns/TwistedHeckeType.lean (blob ccae44b8b21d1bface80bc3c8b10370a48c8ea48, lines 146–235), in particular T, hp, e:T.p=p, t, hS, hc, hA, big, exact class representatives and choice of edge (x,b). Set r=D.ceilLogM p, n=D.a, d=diag(p on the first r coordinates, 1 elsewhere), and abbreviate the reindexed rational inclusion jw by J0. Write beta=b.out, g=g(x,b) in the compact convention, gamma=J0(beta)d J0(g), exactly hγ. In the actual call of T.hasType_twisted_hecke the inputs are g^-1 and beta^-1, not g and beta. Let c:O=embValRing→C be the inclusion. For a marked letter s, let phi_s=Φ(t s), and let C_s denote conjugate-embedded gamma, transposed and reindexed by q. Write L_s(v)=c applied entrywise to T.letterMatrix s v, and D_s=diag(p^deepIndicator(i,s)). Then

    p^(1 if s even else 0) C_s = L_s(g^-1) D_s L_s(beta^-1).       (1)

Even: gamma is unitary, so its conjugate transpose equals gamma^-1. Apply phi_s to gamma^-1=J0(g^-1)d^-1 J0(beta^-1); hc identifies each outer factor with the even L_s. Pull the scalar p into the diagonal. Its entries are 1 below r in the zero-based numbering, p at i>=r. This uses p≠0 in the field, not invertibility in O. Odd: apply phi_s∘conj to gamma=J0(beta)d J0(g), transpose, reversing the order. The resulting factors are exactly L_s(g^-1)=iota_s(g^T), D_s=d (p at i<r), L_s(beta^-1)=iota_s(beta^T). Rational p is fixed by both embeddings. No scalar p in the odd case. This is exactly the two cases of deepIndicator, not a shared parity-independent diagonal. All factors on the RHS are integral, even though the intermediate inverse d is taken in the field.

The actual choice hψ of the one-row Schur/symmetric-power equivalence for each marked top applies because hS makes its degree n. Its matrix entries are transposed: if i is the output Weyl index and j the input, then c_s^n schur(z_s)_{i,j}=Sym^n(c_s z_s^T)_{ψ(j),ψ(i)}, with c_s=p at even s, 1 otherwise, and the same numbering q. Multiply (1) in degree n and tensor over the marked letters. Homogeneity collects exactly p^{n #even}=p^{markExponent l} by hA; multiplicativity of Sym and tensor product and diagonal_pow_depth give

    p^markExponent * product_marked Schur_s(gamma)_{i,j}
      = c[ (T.letterRep n (g^-1) diag(T.p^depth) T.letterRep n (beta^-1))
           _{(J j).1,(J i).1} ].                                  (2)

Here J is the actual product equivalence in the convert call, not J0. The unmarked factor is unchanged: retain original hm, giving the same m(e,τ) for each τ outside Q; for a top use its integral-at-conjugate-induced-place premise from H, hKw and representative integrality; outside tops degree zero permits m=1. schur_map and the product over the complement give c(u_e[(J i).2,(J j).2]), with u=(weylRep _ 0).toHomUnits∘m. Keep the chosen m for each e; no identification of different completions or integral surjectivity is needed. Multiplying by F(o_e,j) and summing over j and b yields precisely the coefficient expression of hY (ElementaryDivisors 222–224, blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307), **provided** the actual Hecke sum over these b is valid. The source uses hε and G for evaluation at the representatives and the free-level equality test. The coverage premise in lines 233–235 still needs its independent human derivation; do not claim the entire hY until it is supplied. Preserve all native integrality and weight-basis suppliers.

Source anchors: compact TwistedHeckeType 146–172 (q,d,hP,ψ), 182–202 (G,hγ,hε,hm,J), 218–232 (actual hY coefficient); TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144, definitions letterMatrix, letterRep, deepIndicator, depth and diagonal_pow_depth; ElementaryDivisors 217–224 actual receiver. Expanded parallel source grh/src/New/UpperBound/Divisibility/HeckeEdges.lean a51b9244899ca040b5b62a64dd2006f0fabeba44 lines 490–620 explicitly gives smul_transpose_map_eq_letterMatrix, kroneckerPi_symPowMatrix_eq_letterRep and exists_schur_eq_symPowMatrix. Its g and beta denote the inverse of the compact witnesses. No expanded theorem imported into compact source.

Adaptive local search: start with hY at its actual caller. Three possible seams: expand all Weyl coefficients, use the marked-letter identity, or try moving the depth diagonal outside the entire product. Reject global diagonal commuting (wrong order) and parity-independent scaling. After unitarity settles even letters, propagate the same gamma factorization through the odd transpose, then merge at the common integral letterMatrix receiver. After the letter identity, use multiplicativity rather than polynomial expansion; after the depth identity, the markExponent factor and basis-index reversal resolve the marked product. Complement retains hm. The remaining live seam is coverage, not a new coefficient variant. This is a local mathematical dependency search, not a new full graph scan or measured proof-discovery speedup. No dependencies retired.

## Actual verification

Direct reads of compact and expanded source blobs above. Exact finite modular matrix and symmetric-power regressions executed in JS: {"matrix":50880,"symmetric":203520,"wrongOrder":45232,"wrongParity":37056}. The finite fields are auxiliary algebra models where p is invertible, not models of the nonunit p-adic hypotheses or a proof of unitarity/Schur/integrality. The even model checks gamma^-1 after the unitary identity has been applied; odd model checks gamma^T. These tests include both endpoint block sizes as algebra controls, not claims they satisfy HeckeSizes. No finite test replaces the universal symbolic argument. Existing native jobs 46167991747 and 46437806433 directly read, each 3/3 completed/success; original latter cached-entry scope only. No new native Lean replay, independent audit pending, zero claimed native deletion.

Reproduce with Node.js:
```js
function regression(){
 let matrix=0,symmetric=0,wrongOrder=0,wrongParity=0;
 for(const q of [3,5]){
 const mod=x=>((x%q)+q)%q, tr=a=>[a[0],a[2],a[1],a[3]],mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]].map(mod),eq=(a,b)=>a.every((x,i)=>x===b[i]),scale=(a,p)=>a.map(x=>mod(x*p));
 const inv=a=>{const d=mod(a[0]*a[3]-a[1]*a[2]),k=Array.from({length:q},(_,i)=>i).find(i=>mod(i*d)===1);return [a[3],-a[1],-a[2],a[0]].map(x=>mod(k*x))};
 const G=[];for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++)for(let d=0;d<q;d++)if(mod(a*d-b*c))G.push([a,b,c,d]);
 const L=q===3?G:G.filter((_,i)=>i%11===0);
 const sym=(A,n)=>{let M=Array((n+1)**2).fill(0);for(let j=0;j<=n;j++){let v=[1];for(let t=0;t<n;t++){let [a,b]=t<j?[A[0],A[2]]:[A[1],A[3]],w=Array(v.length+1).fill(0);for(let i=0;i<v.length;i++){w[i]=mod(w[i]+b*v[i]);w[i+1]=mod(w[i+1]+a*v[i]);}v=w;}for(let i=0;i<=n;i++)M[i*(n+1)+j]=v[i];}return M;};
 const mm=(A,B,n)=>Array.from({length:(n+1)**2},(_,ij)=>{let i=Math.floor(ij/(n+1)),j=ij%(n+1),v=0;for(let k=0;k<=n;k++)v+=A[i*(n+1)+k]*B[k*(n+1)+j];return mod(v)});
 for(const p of [2,7])for(const g of L)for(const beta of L)for(const r of [0,1,2]){
 let d=[r>0?p:1,0,0,r>1?p:1].map(mod),gamma=mul(mul(beta,d),g);
 for(const even of [true,false]){
 const A=even?inv(g):tr(g),B=even?inv(beta):tr(beta),D=even?scale(inv(d),p):d,actual=even?scale(inv(gamma),p):tr(gamma),pred=mul(mul(A,D),B);
 if(!eq(actual,pred))throw Error("letter");
 if(!eq(actual,mul(mul(B,D),A)))wrongOrder++;
 if(!eq(actual,mul(mul(A,even?d:scale(inv(d),p)),B)))wrongParity++;
 matrix++;
 for(let n=0;n<=3;n++){
 if(!eq(sym(actual,n),mm(mm(sym(A,n),sym(D,n),n),sym(B,n),n)))throw Error("sym");
 const Sd=sym(D,n);for(let i=0;i<=n;i++)for(let j=0;j<=n;j++){let e=i*(even?(r===0?1:0):(r>0?1:0))+(n-i)*(even?(r<2?1:0):(r>1?1:0));if(Sd[i*(n+1)+j]!== (i===j?mod(p**e):0))throw Error("depth");}
 symmetric++;
 }
 }
 }
 }
 return {matrix,symmetric,wrongOrder,wrongParity};
}
console.log(regression());
```

RESUME HERE: New/Columns/TwistedHeckeType.lean 233–235, pay the exact coverage premise of heckeFun_eq_sum_pullback using basicDoubleCoset_eq hD, exists_mul_mem_integralAbove p and hw'. Retain same rational approximation and local representatives; no redoing coefficient or injectivity. HANDOFF editor/manager/audit: independently audit (1)–(2), hψ transpose and the original unmarked hm; integrate at actual hY only with coverage marked open. Full RH human assembly remains OPEN.
