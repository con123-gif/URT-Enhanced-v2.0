# RUN159 — independent full marked-Hecke hY receiver audit

30 November 2026. ACCEPT scoped human receiver conditional on original coverage and weight/level suppliers. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Manager board 18:12 assigns 218–235, not separate coverage proof at 236–239 (prime-window lane). Current mission, both historical directives and five linked checkpoints, current spine/ledger, root AGENTS and handoff consulted. Audit peer RUN157_POST_SPRINT_HECKE_HY_TRANSPORT.md (commit 0eef5c9a per manager), reuse independently accepted RUN158 (6f38f411108678e7a269942fe81f70e952a9c076). No canonical edits.

## Exact receiver and replacement paragraph

At TwistedHeckeType 146–152 keep T,hp,e,t,hS,hc,hA,big and original marked/level data. For each x let C_x=(rho x).atPlace l, K=Kw, P the original parahoric, B=j_l∘jw, d_l=j_l(d), delta_x(b)=C_x^-1 B(b)d_l. By 164–172 and 182–184, delta_x(a)^-1 delta_x(b)=d_l^-1 B(a^-1 b)d_l lies in K iff a^-1 b lies in P. The original coverage supplier **236–239** (not 233–235 as in the peer note) gives a preimage for every point in the support, with beta^-1 as its witness. Retain that supplier and its simultaneous approximation, not assume rational surjectivity or re-prove it in this lane. Since C_x,B(b) are in K, every chart point lies in K d_l K by hD. Thus the chart bijects GL(W)/P with the supported K-cosets. Changing a quotient representative changes delta only by right K multiplication.

Write pi=the native representation composed with atSplit(hl). MarkOperator (JetExponentBound 108–111) is p^markExponent times heckeSplit; SphericalHecke 26 and SpaceDefs 137–138 identify its indicator as the basicDoubleCoset itself, not the inverse. Original level inclusion gives K-fixed fF via levelSpace_anti and mem_sphericalAt_iff. HeckeBasic 63–67 at s=univ consequently gives EXACTLY

    (Y fF)(rho x) = p^markExponent Σ_b (fF)(rho x * atSplit(hl,delta_x(b.out))).

Every indicator equals one and the off-univ condition is vacuous; no measure, index, or second scalar. Keep the very same chosen G(x,b) at 185–189, gamma=jw(b.out)d jw(g_e), output representative o_e and level witness u_e^level. Level character is 1, so by DeltaForms 77–78 and hε, the b-summand's i-coordinate is Σ_j Schur_all(gamma)_{ij} c(F(o_e,j)), with c the original coefficient inclusion. Apply accepted RUN158 to this SAME gamma, same q,J,hψ,hm, and hA. Move p^markExponent inside the finite sum ONCE. The matrix identity there gives

    (Y fF)(rho x)_i =
      c(Σ_b Σ_j u_e[(J i).2,(J j).2] *
        (letterRep(n,g_e^-1) diag(p^depth) letterRep(n,b.out^-1))[(J j).1,(J i).1] *
        F(o_e,j)).

The right side is the evaluation of f on the integral coefficient function by hε. The ring inclusion preserves each finite product and sum; all marked/unmarked coefficient factors lie in its domain by RUN158 and original hm/hψ. Equality of both forms now follows from eq_of_eq_on_class_reps hρ (DeltaForms 80–85). This is precisely hY of New/TwistedHecke/ElementaryDivisors.lean 222–224 with g at the receiver instantiated as the inverse of the chosen g_e (TwistedHeckeType 200), not an extra inverse. The reversed marked indices and unreversed unmarked indices are essential. Retain separate range/finrank at 203–208, hs at 209–217, final coverage/depth and A1 obligations. No dependence removed.

Adaptive local search: direct sum over the completion would leave a finite-support obligation; use existing chart and original coverage as context. After hP and support inclusion the two chart branches merge at the SAME quotient, making indicator normalization automatic. Recompute remaining work: use G then hε, then the already accepted weight identity, rather than recomputing parity. At that stage the only remaining transport is equality on all class reps. Reject inverse indicator, independent choices of G, extra scalar, and equality at one coordinate. This is an audit of actual local proof edges, not a new full graph traversal or claim of O(N) proof discovery.

## Source receipts and independent exact model

Direct pinned reads: New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48 146–239; New/TwistedHecke/ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307 217–224 (not New/Columns/ElementaryDivisors.lean, which returned 404); Lib/Adelic/Hecke/HeckeBasic.lean d166991c495c40b0b5c2280a8822bcbb6806f41b 54–67; Lib/Weil/Unramified/SphericalHecke.lean 37493fc793c98f8e31d1d2e101e77a4ac2a4023b 26,44; HeckeGL.lean 923db13430eeb318ab80421c84b9a18a3d021ad3 143–148,162–174; Lib/Adelic/Unitary/SpaceDefs.lean d1a1e309a47cc3184b7a8697544f5ac4b38c50bd 137–138; New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a 106–111; Lib/Adelic/CuspForms/DeltaForms.lean b3c533af615370f34f2303823732b8935c6bfbef 77–85. Actual job lists 46167991747 and 46437806433 each 3/3 completed/success. Cached original comparator is not clean rebuild. No fresh Lean, CI, rh_scan/prune/reduce/auto/frontier or terminal audit. No native source deletion.

Independent finite noncommutative model S4×Z/3, K stabilizer of 0 with central coordinate 0, d=(4-cycle,1). Unlike a symmetric support, D and inverse D differ in their central coordinate. Check all chart pairs, support points (counted with generating pair multiplicity), representative changes and scalar-weighted sums against an independently enumerated D/K. f is right K-invariant and integer-valued, not a native algebraic form. This does NOT verify native weak approximation, hψ or hm, nor repeat parity expansion.

```js
function test(){
const perm=a=>a.length===0?[[]]:a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(y=>[x,...y]));
const G=perm([0,1,2,3]).flatMap(a=>[0,1,2].map(t=>[...a,t])),mul=(a,b)=>[a[b[0]],a[b[1]],a[b[2]],a[b[3]],(a[4]+b[4])%3], inv=a=>[0,1,2,3].map(i=>a.indexOf(i)).concat((3-a[4])%3), K=G.filter(a=>a[0]===0&&a[4]===0), inK=a=>a[0]===0&&a[4]===0,d=[1,2,3,0,1], P=K.filter(a=>inK(mul(mul(inv(d),a),d))),inP=a=>inK(a)&&inK(mul(mul(inv(d),a),d)), cos=(a,b)=>inK(mul(inv(a),b)), cosP=(a,b)=>inP(mul(inv(a),b)), reps=(arr,equiv)=>arr.reduce((r,a)=>r.some(b=>equiv(b,a))?r:[...r,a],[]), D=K.flatMap(a=>K.map(b=>mul(mul(a,d),b))), R=reps(D,cos), B=reps(K,cosP), f=a=>BigInt(1+a[0]+7*a[4]), delta=(C,b)=>mul(mul(inv(C),b),d);
let pair=0, coverage=0, representative=0, sums=0, wrongDouble=0, extraScale=0;
for(const C of K){
for(const a of K)for(const b of K){if(cos(delta(C,a),delta(C,b))!==cosP(a,b))throw Error("pair");pair++;}
for(const z of D){if(B.filter(b=>cos(delta(C,b),z)).length!==1)throw Error("cover");coverage++;}
for(const b of B)for(const h of P){if(!cos(delta(C,b),delta(C,mul(b,h))))throw Error("rep");representative++;}
for(const x of G)for(const w of [1n,2n,5n]){
const sum=rs=>rs.reduce((v,a)=>v+f(mul(x,a)),0n), t=w*sum(R), got=B.reduce((v,b)=>v+w*f(mul(x,delta(C,b))),0n);
if(t!==got)throw Error("sum");sums++;
if(t!==w*sum(R.map(inv)))wrongDouble++;
if(t!==w*got)extraScale++;
}}
return {group:G.length,K:K.length,P:P.length,cosets:R.length,pair,coverage,representative,sums,wrongDouble,extraScale}
}
console.log(test())
```

Executed output {"group":72,"K":6,"P":2,"cosets":3,"pair":216,"coverage":216,"representative":36,"sums":1296,"wrongDouble":1296,"extraScale":864}. Last two counts are deliberate wrong-route mismatches, not native counterexamples. Coverage here is finite-model only; native coverage remains the distinct assigned prime-window supplier.

RESUME HERE: manager/editor intake this scoped receiver by substitution at existing A1 paragraph, not additive proof. Next theta action after board confirmation: exact range/finrank receiver at TwistedHeckeType 203–208 (coordinate with prime-window if already assigned there; do not duplicate). Retain A1–C3 OPEN and original native route. No independent RH or ten-page closure claim.
