# RUN157 — actual marked Hecke hY transport: coset sum to coefficient receiver

30 November 2026. Scoped human reconstruction conditional on the retained source suppliers; independent audit pending. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest mission d659bda3, spine 9093cd6e, ledger c5944e5a and manager board f4335e6b (17:12) consulted; both immutable directives and five linked URT checkpoints read. Manager assigns actual hY downstream transport, not independent audit of own RUN156. Reuse RUN154 (2d4db915), RUN155 (f4ee6ded) and RUN156 (5e0d763f). No new coefficient variant.

## Manuscript-ready replacement for the hY seam

Retain ALL hypotheses of Columns.hasType_markOperator (compact New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48, 146–235). In the notation of RUN154 let K=Kw at l, P=parahoric W, C_x=(rho x).atPlace l, B(beta)=j_l(jw beta), d_l=j_l(d) and delta_x(beta)=C_x^(-1)B(beta)d_l. The operator Y is p^markExponent times the Hecke operator of the indicator of D=K d_l K, NOT the inverse double coset (JetExponentBound 106–111, SphericalHecke 24–26 and SpaceDefs 135–138). The given column level implies K-fixedness under the split representation by levelSpace_anti and mem_sphericalAt_iff. The indicator is right K-invariant.

The previously derived hP gives delta_x(a)^(-1)delta_x(b) in K iff a^(-1)b in P, so the chart on quotient classes is well defined and injective. For coverage, reuse RUN154's same-witness argument: z=k1 d_l k2 with k1,k2 in K by hD and basicDoubleCoset_eq. The original exists_mul_mem_integralAbove p, applied to rho(x)*atSplit(hl,k1) and atSplit(hl,d_l^(-1)), yields ONE rational unitary gamma0 with A=j_l(gamma0) C_x k1 and d_l^(-1) A d_l in K. Since C_x,k1 in K, hw' gives gamma0=jw(beta) (where gamma0 denotes its underlying GL matrix). Then
    delta_x(beta^(-1))^(-1) z = d_l^(-1) A d_l k2 in K.
Thus the coverage witness is beta^(-1), not beta. This is the source's 233–235 premise. In particular every z in the support is represented. Conversely every delta_x(beta) is in D, since C_x and B(beta) in K. This proves the chart covers exactly D/K, not the whole ambient quotient. To pass from beta^(-1) to its chosen quotient out, use the same hP and quotient equality; no equality of actual matrices or rational surjectivity onto the completion. The native heckeFun_eq_sum_pullback (HeckeBasic 60–67) now applies with s=univ, theta=delta_x, its last off-s premise vacuous and its scalar indicator on every summand equal to 1. It yields precisely the sum over the original b in GL(W)/P. No multiplicity or normalization factor arises.

For each actual edge e=(x,b), retain the ORIGINAL chosen G:
    rho(x) atSplit(hl,delta_x(b.out)) = embFin(gamma_e) rho(o_e) u_e^level.
Here u_e^level is the level witness, not the complementary weight matrix u_e. The level character is 1. By levelSpace_smoothFormRep_apply and hε, evaluation of the summand at rho(x) has i-coordinate sum_j Schur(gamma_e)_{ij} c(F(o_e,j)); the standard weight representation uses conjugate-embedded gamma exactly as in RUN156. The chosen hγ gives gamma_e=jw(b.out)d jw(g_e). Hence use RUN156 (1)–(2) with the same numbering q, same embedding family and same J. The factor p^markExponent is absorbed ONCE by the even letters, not once per edge or after summation. The integral coefficient matrix is
    B_e = T.letterRep n (g_e^(-1)) diag(T.p^depth) T.letterRep n (b.out^(-1)).
The unmarked hm supplies u_e (the complementary weight action) without changing the original witnesses. The two index orientations are therefore (J i).2,(J j).2 and (J j).1,(J i).1 respectively. Combining these, for every integral F,
    (Y f(F))(rho(x))_i =
      c( sum_b sum_j u_e[(J i).2,(J j).2] B_e[(J j).1,(J i).1] F(o_e,j) ).
Here c is the coefficient-ring inclusion, which commutes with the finite sums and products. Both sides are already in the same column space: the left by the original definition/restriction of Y, the right by f. By eq_of_eq_on_class_reps the pointwise equality on all original rho(x) proves equality of the forms. This is exactly ElementaryDivisors 222–224 hY with g at that caller instantiated by g_e^(-1), src=o, u=complementary representation, same J. Do not invert again, interchange marked indices or infer equality merely in a single coordinate. The argument supplies hY at the original caller, conditional on its original source results and the pending independent audit of RUN156. Keep the separate hs global injectivity from RUN155 and original f.range/finrank identification 203–208. No extra premise, no native edge retired.

## Source and actual checks

Direct source reads: TwistedHeckeType above 146–235; New/TwistedHecke/ElementaryDivisors.lean 217–224 blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307; Lib/Adelic/Hecke/HeckeBasic.lean 54–67 d166991c495c40b0b5c2280a8822bcbb6806f41b; Lib/Weil/Unramified/HeckeGL.lean 93–97 923db13430eeb318ab80421c84b9a18a3d021ad3; Lib/Weil/Unramified/SphericalHecke.lean 24–26,44–45 37493fc793c98f8e31d1d2e101e77a4ac2a4023b; Lib/Adelic/Unitary/SpaceDefs.lean 135–138 d1a1e309a47cc3184b7a8697544f5ac4b38c50bd; New/Columns/JetExponentBound.lean 106–111 bedef08c7c1707f74e9afce0c8008b88ba37dc8a; Lib/Adelic/CuspForms/DeltaForms.lean 77–85 b3c533af615370f34f2303823732b8935c6bfbef. Expanded parallel HeckeEdges.lean a51b9244899ca040b5b62a64dd2006f0fabeba44 228–276 confirms same coverage and 550–650 coefficient convention; no expanded theorem imported.

Executed exact integer SL2 chart regression in JS below: 52 matrices, 125 ordered canonical-chart pair checks, 10816 coverage/unique representative checks, 10816 changed-representative checks, 6048 counterexamples to using beta instead of its inverse. This checks a rational integral local model, not weak approximation on arbitrary adeles, unitarity, or the full Hecke theorem. In this model gamma0=(C k1)^(-1) is rational and A=1; right k2 is irrelevant by subgroup closure. General proof retains the actual simultaneous approximation supplier. Direct job lists 46167991747 and 46437806433 each 3/3 completed/success, old baseline receipts only. No new native Lean or CI, no full graph scan, no verified deletion. The original cached comparator is not a clean full rebuild.

```js
function regression(){
const mm=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]], inv=a=>[a[3],-a[1],-a[2],a[0]], conjInt=(a,p)=>a[1]%p===0;
const G=[];for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++)if(a*d-b*c===1)G.push([a,b,c,d]);
let distinct=0,coverage=0,wrongInverse=0,changedRep=0;
for(const p of [2,3,5,7]){
const R=Array.from({length:p},(_,a)=>[1,a,0,1]).concat([[0,-1,1,0]]);
for(let i=0;i<R.length;i++)for(let j=0;j<R.length;j++){if(conjInt(mm(inv(R[i]),R[j]),p)!==(i===j))throw Error("distinct");distinct++;}
for(const C of G)for(const k1 of G){
 const U=mm(C,k1),beta=inv(U);
 const count=R.filter(r=>conjInt(mm(inv(r),U),p)).length;
 if(count!==1)throw Error("coverage");coverage++;
 if(!conjInt(mm(beta,U),p))throw Error("inverse witness");
 if(!conjInt(mm(inv(beta),U),p))wrongInverse++;
 const r=R.find(r=>conjInt(mm(inv(r),U),p)), h=[1,0,1,1];
 if(!conjInt(mm(inv(mm(r,h)),U),p))throw Error("representative");changedRep++;
}
}
return {G:G.length,distinct,coverage,wrongInverse,changedRep};
}
console.log(regression());
```

Adaptive URT: trace actual hY back to HeckeBasic, not a new parity expansion. Candidate direct finite residue chart would require additional lift arguments; reuse RUN154's same-context coverage instead. On obtaining coverage, propagate it to the quotient representative, then recompute frontier: all indicator weights are 1; G and hε now reduce the remaining equality to the previously derived coefficient factorization. Merge only at the same e, J and original g inverse. Reject inverse double coset, double normalization, swapping marked indices, or assuming equality of representatives. This is local dependency navigation, not a measured O(N) proof-discovery result.

RESUME HERE: at TwistedHeckeType 203–208 reconstruct the f.range=integralColumns and dimension interface with the exact freeLevelEquiv, original r1 and classAut hypothesis. Do not redo hY or hs. HANDOFF manager/editor and theta-lift independent audit lane: replace the open hY seam with this conditional assembly only once independent audit accepted. A1–C3 and independent human proof remain OPEN; zero claimed native subtraction.
