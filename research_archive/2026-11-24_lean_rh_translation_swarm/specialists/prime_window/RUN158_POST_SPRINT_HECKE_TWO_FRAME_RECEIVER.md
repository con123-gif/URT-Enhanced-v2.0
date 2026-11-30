# RUN158 — transport the marked Hecke chart to the two actual depth receivers

30 November 2026, after sprint deadline. Scoped human caller delta, not an independent audit of RUN157 or a new native theorem. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest mission d659bda3, board 2dd926a7 (18:12), spine 704360e1 and ledger 310ffc08 read; immutable directive blobs 1bcc460b/c894234c and five URT checkpoints consulted. Manager assigns final coverage and depth receiver, while theta independently audits full hY. Do not duplicate that audit, the accepted parity derivation, or RUN153 image/index proof.

## Manuscript-ready caller transport

Retain all premises of Columns.hasType_markOperator and TwistingData.hasType_twisted_hecke. Put B=GL_k(W)/P, beta_b=b.out, E=X×B, and write g0_e for the ORIGINAL g chosen in TwistedHeckeType 188–190, so gamma_e=jw(beta_b)d jw(g0_e). Keep the actual class source o_e, complement representation u_e and basis equivalence J. Distinguish three inverse occurrences:

* Coverage of the support of the Hecke indicator (TwistedHeckeType 236–239, HeckeBasic 63–67): the chosen approximation has A=j_l(jw beta) C_x k1 and d_l^(-1) A d_l in K. For z=k1 d_l k2 the exact receiver is (delta_x(beta^(-1)))^(-1) z=d_l^(-1) A d_l k2 in K, i.e. [delta_x(beta^(-1))]=[z]. The same beta from hw' is used; passing to its quotient representative uses hP, not matrix equality. This is the RUN157 supplier, not a new proof of it. The inverse here is a coverage witness, not an instruction to replace every chosen beta_b in the operator by its inverse twice.
* The actual convert at TwistedHeckeType 200–202 substitutes g_e=g0_e^(-1) into ElementaryDivisors 222–224; the other factor is beta_b^(-1). Under hc, the even letter uses Phi applied to gamma_e^(-1), with the scalar p multiplying the inverse diagonal, whereas the odd letter uses Phi∘conj applied to gamma_e and transposition, with no scalar p. RUN156 supplies these identities. Homogeneity in degree n=D.a and hA collect exactly p^(n #even)=p^markExponent, already absorbed in the marked operator. Thus its marked matrix is rho(g_e) P_d rho(beta_b^(-1)), where rho=T.letterRep n, P_d=diag(p^depth), and the hY coefficient uses row (J j).1, column (J i).1, NOT the reverse. No second markExponent factor. Keep the unmarked hm and G; full hY awaits independent audit.
* At ElementaryDivisors 231–235 the two depth-factorization calls have different frames. With H the complement-weight index set and edge (h,(x,b)), first use source (h,o_e) and frame a_e=transposeGL(g_e). Second use source (h,x) and frame a'_e=beta_b^(-1). The first required map to (H×X)×B is
      (h,e) ↦ ((h,o_e), [a_e^(-1)]),
  which is bijective because hs is injective E→X×B and E is finite with this same cardinality, hence bijective. In detail, for any ((h,y),b') choose the unique e=hs^(-1)(y,b'); the unchanged h gives a preimage. The second map is
      (h,(x,b)) ↦ ((h,x), [(a'_e)^(-1)]) = ((h,x),b),
  exactly the product associator using Quotient.out_eq. These explicit preimages pay the surjectivity premise of exists_depth_factorization 77–82 for both calls; neither uses surjectivity of rational points on the completion, nor equates the two chosen frames. The first frame is transposeGL(g0_e^(-1)), not transposeGL(g0_e), and hs's quotient uses its inverse. Here hs^(-1) denotes the inverse of the finite-set bijection, not the inverse of a matrix.

The common depth bound hm and ha.le apply unchanged to both; the two factorization matrices use W_d=diag(w^depth) on the LEFT of their respective rho(a_e), rho(a'_e). For each exponent beta, diagonal_pow_depth in TwistingData 131–133 and w_sq give (w^depth(beta))²=p^depth(beta), so W_d²=P_d, including zero depth. This pays the normalization at the actual two-frame receiver: the absorbed p^markExponent is not a further scalar on W_d². The original hρ (intertwiner of the projector), both separate factorization determinants, and pairing/image arguments remain required as in RUN153; no new proof of those or any global dependency cut. The common J and edge witness are retained throughout.

## Exact source / evidence

Direct pinned reads: New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48 lines 146–155, 182–202, 209–239 (actual final coverage is 236–239, correcting earlier 233–235 shorthand); New/TwistedHecke/ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307 lines 77–82, 217–235 (manager's New/Columns/ElementaryDivisors path returns 404; correct path is New/TwistedHecke); New/TwistedHecke/TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144 lines 55–74,131–133; Lib/Adelic/Hecke/HeckeBasic.lean d166991c495c40b0b5c2280a8822bcbb6806f41b 54–67; New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a 106–111. Direct receipt job list 46167991747: pick, native endpoint run, record all completed/success. This is the old native baseline, not verification of RUN158. No new native Lean run, no native scanner or pruner available here; no new CI dispatch or retired dependency.

Executed JS model below: 7650 cases, 15300 full frame-map checks, 345924 edges checked in both frames; omitting first inverse collapses coverage in 7614 cases, omitting first transpose in 7632, omitting second inverse in 7614. Model GL2(F_p)/lower triangular, with varying quotient representatives, class sources and complementary labels; it only checks finite-frame transport, not the original nonunit p-adic or arithmetic premises. No duplicate of RUN157 coverage test or RUN156 coefficient test. Reproduce with Node.js:

```js
function regression(){
let frames=0, edges=0, badInverse=0,badTranspose=0,badSecond=0, cases=0;
for(const p of [2,3,5,7]){
 const m=x=>((x%p)+p)%p, iv=a=>Array.from({length:p},(_,i)=>i).find(i=>m(a*i)===1), tr=a=>[a[0],a[2],a[1],a[3]], inv=a=>{const d=iv(m(a[0]*a[3]-a[1]*a[2]));return [a[3],-a[1],-a[2],a[0]].map(x=>m(x*d))}, mm=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]].map(m);
 const key=a=>a[3]===0?p:m(a[1]*iv(a[3]));
 const reps=Array.from({length:p},(_,i)=>[1,i,0,1]).concat([[0,1,1,0]]);
 const P=[];for(let a=1;a<p;a++)for(let d=1;d<p;d++)for(let c=0;c<p;c++)P.push([a,0,c,d]);
 const C=p+1,X=3,H=2,N=X*C;
 for(let t=0;t<P.length;t++)for(let shift=0;shift<N;shift++){
  const A=new Set(),B=new Set(),WI=new Set(),WT=new Set(),WS=new Set();
  for(let h=0;h<H;h++)for(let e=0;e<N;e++){
   const x=Math.floor(e/C),b=e%C,k=(N-1-e+shift)%N,src=Math.floor(k/C),j=k%C;
   const beta=mm(reps[b],P[(t+b+x)%P.length]), target=mm(reps[j],P[(t+j+src)%P.length]);
   const g0=tr(target),g=inv(g0),gA=tr(g),gB=inv(beta);
   const a=`${h},${src},${key(inv(gA))}`,bb=`${h},${x},${key(inv(gB))}`;
   if(A.has(a)||B.has(bb)||key(inv(gA))!==j||key(inv(gB))!==b)throw Error("frame coverage");
   A.add(a);B.add(bb);WI.add(`${h},${src},${key(gA)}`);WT.add(`${h},${src},${key(inv(g))}`);WS.add(`${h},${x},${key(gB)}`);
   edges++;
  }
  if(A.size!==H*N||B.size!==H*N)throw Error("missing target");
  frames+=2;cases++;
  if(WI.size!==H*N)badInverse++;if(WT.size!==H*N)badTranspose++;if(WS.size!==H*N)badSecond++;
 }
}
return {cases,frames,edges,badInverse,badTranspose,badSecond}
}
console.log(regression());
```

Adaptive URT: first follow support chart to actual hY receiver, reusing RUN157 rather than reconstructing approximation. Recompute frontier after coefficient and chart suppliers: only the two frame surjectivities and normalization are needed at this seam. Resolve second by quotient.out, first by finite injectivity; reject treating support coverage alone as first-frame surjectivity (does not contain o_e), and reject equating frames or repeating p^markExponent. Merge only common depth bound and common edge/basis context. No measured proof-discovery speedup or source reduction. Manager's primary compression target is height/comparison, not a new Hecke overlay.

RESUME HERE: next, subject to manager's updated board, pay the separate f.range=integralColumns and finrank receiver at TwistedHeckeType 203–208 using exact freeLevelEquiv, r1 and classAut; don't repeat hY or these frame preimages. HANDOFF editor/manager and independent audit: integrate only as a short caller clarification, not a new manuscript section; await peer hY audit. A1–C3 remain OPEN; D/E conditional, ten-page proof not achieved, zero verified net source subtraction.