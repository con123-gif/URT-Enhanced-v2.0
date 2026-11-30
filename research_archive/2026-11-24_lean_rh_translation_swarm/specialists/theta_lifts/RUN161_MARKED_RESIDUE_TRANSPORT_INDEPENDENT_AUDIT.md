# RUN161 — independent audit of marked residue transport, 30 November 2026
Status: ACCEPT scoped human receiver derivation of finite-prime commit 8d1575f6d1cddcb52775748d860fa5973e1a4b1c, with ring/flag scope clarification below. No native replay, source retirement, or A1 closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest mission blob d659bda372380d2f4ce11ced0abb469a0bff9e64, live ledger c03051f3e883d31cc3a261f8c92b95291dcfd5ce, manager 20:12 board read. All five lightning checkpoint files at 915f23bed902066111065dbdf0c5c3342d15fb52 fetched. RUN109 jobs directly checked 3/3 completed success (historical only).

## Exact receiver proof and scope
Fix original marked prime, same W, O=embValRing, maps iota_s, letter cycle of length nu>0 and P=p^d. MarkedPrimeType 19–56 constructs T with full congruence in O/(p), not just residue field of O; it uses frob_ext, which does not require a domain. Its cardinal q=P^nu follows from q_eq_inert, m even dividing ord(-p), and ord(-p)=d nu. Preserve p∤N1*d_K, separate p∤gProd*D.N, and original valuation_p, star_ne, p nonunit and HeckeSizes. These are not consequences of the cardinal alone. No rederivation of peer cyclic frame.

In any commutative coefficient ring R, the full mod-p cycle gives iota_s(x)^q=iota_s(x) mod pR. For x in maximal ideal of local W, q>1 makes 1-x^(q-1) a unit in W. Hence p | iota_s(x)(1-iota_s(x)^(q-1)) implies p | iota_s(x) by multiplication by the image of the inverse unit. This proof does not require p regular, O/(p) reduced, Frobenius injective, or W's maximal ideal principal. Exact scope refinement: equality of residue cardinal is a field-count premise downstream; this local divisibility itself needs only q=P^nu>1 and the full cyclic congruence.

At ElementaryDivisors 85–96, put h=(g_e gamma^-1)^-1 in the two-block parahoric, L_s=letterMatrix(s,h), and D_s=diag(w^deep_i). If deep_i=0,deep_j=1, then even s gives tau_i<tau_j for h, odd s gives tau_j<tau_i for inverse transpose; inverse membership and the preceding unit cancellation give L_ij=p u=w^2 u. Set A_ij=w u. If equal depths use A_ij=L_ij; if deep_i=1,deep_j=0 use A_ij=w L_ij. Then A D_s=D_s L_s in all four cases. Symmetric powers and Kronecker product preserve the identity, exactly the hA receiver. No division by w. Do not reopen previous two-frame audit.

At Counting 48–115 the field K has CharP K T.p and the parahoric is the FULL flag (tau=i, not the two-block parahoric). Here the same lemma with T mapped to residue field of O makes a coefficient L_ij zero whenever signed weight w(i)<w(j), where w(i)=i even, -i odd. Thus any nonzero coefficient in the linear substitution of X_j has nonnegative weight change; this is precisely the contrapositive at 114–115 for Gauss filtration. It is NOT asserting an O-valued coefficient is zero. ElementaryDivisors 217–235 uses S=T.map(residue O) for counts, T over O for projector and depth factorizations. Full mod-p congruence cannot be recovered from S alone: chosen w^2=p, norm w=p^(-1/2) puts w in maximal ideal but not pO. Keep both rings and both distinct flags. Root lemma, volume estimates, Hermite/Smith, full hY, HeckeSizes and dimension remain separate original suppliers.

## Exact finite model regression (executed, not native)
The following JS is reproducible with node or an ECMAScript runner. Finite ring model only, not actual E or O. First enumerates dual numbers in char p and raises to p^2 by repeated squaring; second uses W=Z/p^2, R=W[w]/(w^2-p) and all indicated lifted lower triangular 2x2 matrices. The model has residue size p, not p^2, so it tests the weakened local unit-cancellation premise, not the full marked cardinal theorem. The inverse-transpose negative control counts forbidden lower entries if one wrongly uses g on odd letters.
```js
let fixed=0,bad=0,depth=0,oddWrong=0,gauss=0;
for(const p of [13,17,19]){
 const mul0=([a,b],[c,d])=>[(a*c)%p,(a*d+b*c)%p];
 for(let a=0;a<p;a++)for(let b=0;b<p;b++){
  let k=p*p,y=[1,0],x=[a,b];
  while(k){if(k%2)y=mul0(y,x);x=mul0(x,x);k=Math.floor(k/2)}
  if((y[0]===a&&y[1]===b)!==(b===0))throw Error("fixed point");
  if(a===0&&b!==0){if(y[0]!==0||y[1]!==0)throw Error("nilpotent");bad++}fixed++;
 }
 const m=p*p,mod=x=>((x%m)+m)%m;
 const inv=x=>{for(let j=1;j<m;j++)if(mod(x*j)===1)return j;throw Error("nonunit")};
 const mul=([a,b],[c,d])=>[mod(a*c+p*b*d),mod(a*d+b*c)];
 const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 for(let a=1;a<p;a++)for(let d=1;d<p;d++)for(let c=0;c<p;c++)for(let u of [0,1]){
  const b=p*u,di=inv(mod(a*d-b*c)),L=[a,b,c,d],odd=[mod(d*di),mod(-c*di),mod(-b*di),mod(a*di)];
  for(const [s,M] of [[0,L],[1,odd]]){
   let deepInd=s===0?[0,1]:[1,0];
   for(let i=0;i<2;i++)for(let j=0;j<2;j++){
    const x=M[2*i+j],wi=deepInd[i]?[0,1]:[1,0],wj=deepInd[j]?[0,1]:[1,0];
    let A=deepInd[i]===deepInd[j]?[x,0]:deepInd[i]===1?[0,x]:[0,x/p];
    if(!Number.isInteger(A[1])||!eq(mul(A,wj),mul(wi,[x,0])))throw Error("depth");
    depth++;
    if((s===0?i<j:i>j)&&x%p!==0)throw Error("Gauss");gauss++;
   }
  }
  if(c!==0)oddWrong++;
 }
}
console.log({fixed,bad,depth,oddWrong,gauss});
```
Actual executed two portions: fixed=819, bad=46, depth=198080, oddWrong=23312, gauss=198080 entry visits (49520 forbidden-direction checks). No actual native arithmetic or independent graph replay inferred from models.

## Source readback
MarkedPrimeType 5433d457d06b8f0e209209be1407fe1971ef86f8 (19–56); TwistedHeckeType ccae44b8b21d1bface80bc3c8b10370a48c8ea48 (146–202); TwistingData fd376cc6956e23a5cc117093e5f4083238cbc144 (25–124); ElementaryDivisors 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307 (75–105,217–235); Counting 42f70c497698b45ac20533664cb50929222151b9 (1–115); WeilDataOfE 8baa0621fbd228428a1226da1a8e98aa1251740d (46–60,94–130); JetExponentBound bedef08c7c1707f74e9afce0c8008b88ba37dc8a (21–28,64–104); Different 44f64349db3642e89b752cc92979999edac5c185 (55–61).

Adaptive search: reject residue-only route by w counterexample; recompute residual to full mod-p fixed point; cancel the unit in the original ring, reducing remaining local obligations to orientation and caller scope; merge the unit lemma across both receivers, not the distinct ring/flag contexts; reject g on odd branch and preserve native depth/count dependencies. No general O(N) claim, no new wrappers or engine/CI dispatch. Original dependencies unchanged.

HANDOFF editor: use peer sentence only as replacement, specifying "two-block depth over O and full-flag Gauss filtration over residue field"; preserve all separate level and valuation premises. RESUME HERE: manager to record scoped acceptance of 8d1575f6; next distinct assigned theta obligation, not a repeat of this or RUN160. No claim of net native subtraction or proof completion.
