# RUN171 — independent proportional-orbit lattice audit (1 December 2026)

**AGREE, conditional receiver only.** Manager 02:12 board c2dcd607840e640e9e25053b457826189900a02c; live mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger 874edb0b4fdac904b7131bfd6368184643939c2b; peer RUN170 blob 8c884b66e7cb271eb7ab0795dfbd739269623bc7. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

## Exact source and caller audit

- `Lib/Shimura/GoodReduction/ThetaOrthogonality.lean` blob 759f783ca424063e815a89a9626fed7be4eba028
- `Lib/Shimura/ComplexTheta/ThetaDimension.lean` blob ed569261cc7a60fb2f0b0acc12f804a7201ee34e
- `Lib/Shimura/Uniformisation/LieExponential.lean` blob 0f875be95071681eaed1ec1377ecf56fcb60c1aa
- `Lib/Shimura/ThetaGroup/ComplexComparison.lean` blob c793a64ee6c2dfc39e5d47f28dc611056a1b1aad
- `Lib/Shimura/ThetaGroup/RigidFibres.lean` blob 14bbae52b66264c378408640299431ed179755ca

ThetaOrthogonality 202–221 (finite Schur sum), 223–250 (orbit lattice); ThetaDimension 143–197 and 209–220 (dimension, span, Schur); LieExponential 158–205 (projective multiplication, lattice scalar); ComplexComparison 65–92 (actual use of BOTH implications, once in mapped section module and once in translation-stable vanishing submodule); RigidFibres 71–77 (valuation dichotomy). All five pinned blobs and 16 named anchors matched directly. The comparison's two uses forbid replacing the statement by existence of one integral family in one particular module. No assertion that the generic theta representation is already established in the human proof.

## Manuscript-ready replacement of the OPEN orbit receiver

Let H=L^vee/L, U_a=thetaShift_a and d=dim_C Theta. Retain positive Appell–Humbert data and the unpaid original supplier d>0, d²=|H|, span_C{U_a}=End_C(Theta). For finite nonzero families (only one nonzero member each), choose evaluation ell with ell(f_i0) nonzero. The finite sum of U_s (x tensor ell) U_s^(-1) commutes with every U_t: conjugation permutes cosets and the reciprocal projective/lattice factors cancel. The span premise makes it scalar; taking traces gives d times this sum = |H| ell(x) Id. Here U_-s=U_s^(-1) for the selected actual representatives by the alternating Riemann form.

For a family h_j choose nonzero q of minimum additive valuation among u_js=c(-s)ell(U_-s h_j); if all these vanish the Schur sum with x=f_i0 forces h_j=0. Put v_js=u_js/q in O and e_s=c(s)c(-s) in O^×. The **single exact receiver identity**, as an identity of functions, is

    |H| ell(x) h_j = d sum_s (v_js/e_s) c(s) U_s(q x).

N kills H and is a unit of O, so |H| divides a power of N and is a unit. Consequently if each c(s)U_s(qx) lies in an arbitrary O-submodule M, then ell(x)h_j belongs to M. This uses only the paired units, not individual integrality of c(s), c(-s), or an assumption that M is a C-vector space.

Use this helper for f and g with maxima q and p. Set gamma=p/q. If g_j in M for all j, choose x=q^(-1)c(-b)U_-b g_j* at the maximizing g-pair; stability twice gives all required c(s)U_s(qx) in M, ell(x)=gamma. Thus gamma f_i in M for all i. Conversely choose x=p^(-1)c(-a)U_-a(gamma f_i*) at the f-maximizing pair; then ell(x)=1, and stability twice proves g_j in M. Gamma is chosen before M and works for every stable O-submodule of ambient functions, with no completeness/discreteness premise. This is the exact original biconditional.

Keep ComplexComparison's actual section lift unit product, generic evaluation map Q, section-coordinate nonvanishing and both uses of H, and RigidFibres' separate valuation branches; this delta supplies only the orbit theorem.

## Adaptive route decisions

Start from actual two-sided receiver, not the closed rank route. (1) Attempt using only perfect commutator and nonzero representation: reject; two copies retain commutator but fail scalar averaging and orbit proportionality. (2) Retain original dimension/span, conjugate rank-one sum and cancel exact paired weights before taking any valuation; this removes a need to prove individual c's integral or divide by d. (3) Once common ratio obtained, propagate the same gamma to both actual module contexts, no additional branch or hypothesis. Both contexts require the biconditional; retain shared theorem and all root dependencies. (4) The next unpaid supplier is exactly finrank_sq_eq_relIndex, not another Schur/valuation variant. No full graph rescan or proof discovery complexity claim.

Negative controls: two copies of the Pauli representation permit independent stable summands (no common gamma). At p=2, the Pauli orbit lattice of (1,1) is the proper parity lattice and the orbit lattice of (1,0) is full; no scalar can identify them (primitive minimum valuations force a unit). This demonstrates why |H| must be a unit. If pair factors are nonunits, at p=3 take c(0)=1 and c(nonidentity)=3: O² and O×3O are stable; f=e1, g=e2. Full O² forces gamma integral, whereas O×3O then contains gamma f but not g. Do not weaken these premises.

## Executed independent finite regression

Exact BigInt models in JS: {"inverse":100,"schur":2500,"paired_weight":6912,"common_ratio":1728,"negative":3}. The weighted lift model uses independent reciprocal labelled factors for positive/negative representatives (not a globally defined complex theta cocycle); checks algebraic cancellations only. The finite model cannot prove the analytic dimension theorem, or substitute for the above proof. The original run 46167991747's three historical job receipts were read directly as successful; not rerun. No Lean/lake executable found in local PATH. No new native compile, dispatch, scanner, pruning, axiom check, dependency retirement or verified net subtraction. Original baseline and all open gates remain. No schedule change.

Reproduce arithmetic by saving the following as a JS file and running node. Source provenance checks above were separately executed against the pinned GitHub files.

```js
function certificate(){
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],scale=(k,a)=>a.map(x=>k*x),dot=(a,b)=>a[0]*b[0]+a[1]*b[1],eq=(a,b)=>a.every((x,i)=>x===b[i]);
 const U=[x=>x,x=>[x[1],x[0]],x=>[x[0],-x[1]],x=>[-x[1],x[0]]],I=[U[0],U[1],U[2],x=>[x[1],-x[0]]];
 const V=[];for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)V.push([BigInt(a),BigInt(b)]);
 const count={inverse:0,schur:0,paired_weight:0,common_ratio:0,negative:0};
 const check=(k,b)=>{if(!b)throw Error(k);count[k]++};
 for(const x of V)for(let s=0;s<4;s++)check("inverse",eq(I[s](U[s](x)),x));
 for(const f of V)for(const g of V)for(const l of [[1n,0n],[0n,1n],[1n,2n],[-2n,1n]]){
  let sum=[0n,0n];for(let s=0;s<4;s++)sum=add(sum,scale(dot(l,I[s](g)),U[s](f)));
  check("schur",eq(scale(2n,sum),scale(4n*dot(l,f),g)));
 }
 // Fractions, no floating point: arbitrary reciprocal labelled lift factors.
 const rat=(n,d=1n)=>[n,d], mul=(x,y)=>[x[0]*y[0],x[1]*y[1]],div=(x,y)=>[x[0]*y[1],x[1]*y[0]],same=(x,y)=>x[0]*y[1]===x[1]*y[0];
 const vp=(x,p)=>{if(x[0]===0n)return Infinity;let a=x[0],b=x[1],k=0;while(a%p===0n){a/=p;k++}while(b%p===0n){b/=p;k--}return k};
 const max=(arr,p)=>arr.reduce((a,b)=>vp(a,p)<=vp(b,p)?a:b);
 for(const p of [3n,5n,7n])for(const f of V.filter(x=>x.some(v=>v!==0n)))for(const g of V.filter(x=>x.some(v=>v!==0n))){
   const l=f[0]!==0n?[1n,0n]:[0n,1n];
   const cp=[rat(1n),rat(p),rat(1n,p*p),rat(p*p*p)],cm=cp.map(x=>div(rat(1n),x));
   const vals=x=>I.map((u,s)=>mul(cm[s],rat(dot(l,u(x)))));
   const F=vals(f),G=vals(g),q=max(F,p),r=max(G,p),gamma=div(r,q);
   check("common_ratio",q[0]!==0n&&r[0]!==0n&&same(mul(gamma,q),r)&&F.every(x=>vp(div(x,q),p)>=0)&&G.every(x=>vp(div(x,r),p)>=0));
   for(let s=0;s<4;s++){
    const v=div(G[s],r);
    const coefficient=mul(mul(v,cp[s]),r);
    check("paired_weight",vp(v,p)>=0&&same(coefficient,rat(dot(l,I[s](g)))));
   }
 }
 // Multiplicity two: U acts diagonally on two copies; second copy stable and excludes all nonzero multiples of f from first.
 check("negative",U.every(u=>eq(u([0n,0n]),[0n,0n]))); 
 // p=2, parity lattice stable under all U, contains (1,1) but not (1,0). Full lattice forces scalar integral and primitive lattice forces valuation zero.
 const parity=x=>(x[0]-x[1])%2n===0n;
 check("negative",V.filter(parity).every(x=>U.every(u=>parity(u(x))))&&parity([1n,1n])&&!parity([1n,0n]));
 // p=3, nonunit pair c(+a)c(-a)=p². Scaled operators preserve O x pO, but g=e2 not in it.
 const M=x=>x[1]%3n===0n;
 check("negative",V.filter(M).every(x=>M(x)&&U.slice(1).every(u=>M(scale(3n,u(x)))))&&M([1n,0n])&&!M([0n,1n]));
 return count;
}
console.log(certificate());
```

**RESUME HERE:** editor may integrate this one exact orbit receiver in place; retain explicit dimension/span premise. Independently audit the translator's next quotient-mean upper-bound derivation at ThetaDimension:143–197 (especially the bounded exponential and dual-family coefficient vanishing), once available. Do not repeat rank or orbit audit. **PARTIAL — full RH reconstruction remains OPEN.**
