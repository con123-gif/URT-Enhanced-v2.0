# RUN173 — independent audit of the shared OddSha hZ receiver

1 December 2026, 11:13 manager assignment. ACCEPTED scoped human derivation of hZ under its original premises; not a new Lean proof, not full C1 closure, not a compression claim. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake candidate RUN149 b113d9589cba9126e41bace9801e8083b312ea26; mission d659bda372380d2f4ce11ced0abb469a0bff9e64; board 872b9c933d1f649032cba3ddc81c49a65c54b653; ledger 2787b30c6781fb53890dbc071c92712865c866e9; spine 4a5d6bb91e22a400de64a2377af4780ef8bdd38c. Both pinned directives (1bcc460bf4a9049ab7897dba26b610ab463236ec, c894234c49cf82dac100631755fe71fc01127a7b), five checkpoint files fetched, root AGENTS and swarm/queue/expansion consulted. Current spine directly counted 13222 whitespace words and 42 OPEN tokens. No manuscript edit.

## Source correction and independent audit

The manager and RUN149 shorthand path OddShaBound under Kolyvagin is incorrect (404); the authenticated recursive pinned tree (not truncated) identifies **Lib/Cyclotomic/OddSha/OddShaBound.lean** blob 71e1148ba135da7530abe211af57ba8a0d63f195 :86–112,124,130. Correct companion paths are **Lib/ClassField/Places/SelmerDefs.lean** ce10f7c03f6155db4ccd49bc228eb03bc23e2347 :74–97 and **Lib/ClassField/Places/Conjugation.lean** 6257f4e136a0afc7e79f3c85f9e4179357d2e52c :49–68. Lib/Cyclotomic/Kolyvagin/Components.lean fbd540929083786c70247cfeace76a5ae9454547 :15–34; ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b :367–378,387–452. All four primary source blobs match RUN149. Additionally read Places/GaloisDefs.lean 77fa4e8f3a4003d0312fa38c73a56197367a2153 :85–111,122–137, Places/Places.lean d3431143d7914055b5db3be94bd5178efb392637 :85–86,135–138, and Places/CyclotomicCharacter.lean 646e8d1d9697198253eed8ada1073e7996d5c939 :158–159. Initial path failures corrected by immutable blobs and exact tree paths, not substituted old pin.

Fix all original parameters, 0<e<t, x in shaOdd, R=O/(ell^n). Write G=Gal(Omega/Q), H=embedded Gal(Omega/E), K=ker(cyc_N) normal in G and contained in H by E in Q(mu_N). Identify H with its closed image using native j, not with all of G. rho=cyc_ell^e, chi=rho*(psi composed with cyc_N), c=cmConj. The character acts through R by reduction; retain its O-valued definition for hPhi. x satisfies inverse-rho cocycle and local constancy on H. Define d(g)=cgc^-1g^-1, b(u,g)=u d(g) u^-1, T(u,g)=chi(u)x(b(u,g)) (unique lift into H). Both cyclotomic characters annihilate commutators, so b in K and rho(b)=1; the latter is **not** a consequence of membership in K alone.

1. For h in K, x(h b h^-1)=rho(h)^-1 x(b), by expanding the two products and x(h^-1)=-rho(h)x(h), using rho(b)=1. Thus T(hu,g)=T(u,g) because chi|K=rho|K. Native hT :100–102 uses w/v in K, i.e. w=h v, precisely the left K-multiplication above. Do not replace it by H-invariance. Native s(v)=S(v)/S(1) is a section, since cyc_N(S(1))=1; right multiplication by g sends its label to v cyc_N(g). No division by phi(N).
2. d(gk)=d(g)g d(k)g^-1; hence b(u,gk)=b(u,g)b(ug,k). rho(b)=1 makes x additive on these two factors. Consequently T(u,gk)=T(u,g)+chi(g)^-1 T(ug,k). Sum over the same finite labels, using step 1, to obtain z(gk)=z(g)+chi(g)^-1 z(k), exactly Components:31–34, NOT the e+1 derivative-family twist. d(c)=1, x(1)=0, so z(c)=0. The commutator is continuous into K and into H via the inverse of its closed embedding, not an arbitrary continuous choice of lifts. Composition with locally constant x, fixed scalar multiplication and finite summation preserves local constancy.
3. Local receiver :106–112: given g in K intersect either local set, let w=u g u^-1 and w'=u c g c^-1 u^-1, both in K. b=w'w^-1, rho(w')=rho(w) by abelian target, so x(b)=x(w')-x(w) even if rho(w) is not 1. For off-ell inertia at A over a rational place p not dividing ell, GaloisDefs:111,124 transports to u•A and (uc)•A (not inverse action); the action is comap by the inverse, :88. Rational ell is fixed and the place extensions over E below these transported closure places exist by Places:85–86,135–138. Both are still away from ell, so the defining inertia condition in SelmerDefs:76,97 kills x(w),x(w'). In the other branch g in a decomposition group above ell and cycChar(g)=1 by shaLocalSet ell Q 1, use GaloisDefs:90,100 and conjugation invariance of cycChar; both lifted elements satisfy shaLocalSet ell E e since e>0 and the nonzero-e branch is decomposition AND cyclotomic kernel. Again x(w)=x(w')=0. This does not kill all decomposition elements or all K, and uses the original unramified and local conditions, not just oddness. Hence z belongs to component for EVERY psi.

The audited identity is T(u,gk)=T(u,g)+chi(g)^(-1)T(ug,k). Same context, one shared state hZ is consumed by both :124 (annihilator under its hypotheses) and :130 (large-prime detector). Oddness is not needed for hZ but is retained for hPhi :113–120. Keep the separate e=0 case :80–85, small-prime detector :19–57, original annihilator choice :372, derivative-family choice :438, common count/length receiver and all source-level primitive inputs. No inference that the full C1 fit/period or arithmetic argument is closed.

## Adaptive routing and literal handoff

The route through the already accepted common derivative e+1 family is a context mismatch, so rejected; the inverse-e component is the shared caller. After the commutator factorization, reprice the only remaining tasks as K-coset invariance and the two transported local sets. Both pass independently above; merge only identical K-lift states. Retain original dependency graph and all primitive local suppliers. RUN149's editor-ready delta is mathematically accepted, with explicit clarification that rho(b)=1 follows from commutator structure and not K membership. The exact live sentence begins "Native hZ remains OPEN for EVERY ψ and x:"; another mention later reads "hZ and small-prime detector OPEN". Editor should reconcile both references consistently after inserting the single accepted shared proof, not count as positive-net compression or delete the remaining small-prime detector. Scope of other OPEN markers unchanged. No direct editorial mutation.

## Independent exact finite-model regression (executed JS)

Unlike RUN149's K=H toy model, this model has K properly contained in H and nontrivial psi on H/K. It tests the algebra and negative controls only, not arithmetic local transport. All exact comparisons succeeded: 98048 inverse-cocycle, 98048 K-coset, 1376 normalization, 1376 section changes; 112 nonzero outputs. Incorrect direct twist fails 4672 comparisons; replacing K by H fails 40448 individual T comparisons. Reproduce:

```js
let cocycle=0,cosets=0,normal=0,wrongTwist=0,wrongH=0,nonzero=0,section=0;
for(const p of [3,5,7]){
 const mod=x=>(x%p+p)%p,U=Array.from({length:p-1},(_,i)=>i+1),inv=u=>U.find(v=>mod(u*v)===1),c=[0,1,1],G=Array.from({length:p},(_,a)=>U.flatMap(u=>[0,1].map(t=>[a,u,t]))).flat(),H=G.filter(g=>g[2]===0),K=H.filter(g=>g[1]===1),S=G.filter(g=>g[0]===0);
 const mul=([a,u,t],[b,v,s])=>[mod(a+(-1)**t*u*b),mod(u*v),(t+s)%2],gi=([a,u,t])=>[mod(-((-1)**t)*inv(u)*a),inv(u),t],b=(u,g)=>mul(mul(u,mul(mul(mul(c,g),c),gi(g))),gi(u));
 for(let j=0;j<p-1;j++)for(const sign of [-1,1]){
  const chi=([a,u,t])=>mod(inv(u)*u**j*sign**t),T=(u,g)=>mod(chi(u)*b(u,g)[0]),z=g=>mod(S.reduce((n,u)=>n+T(u,g),0));
  for(const g of G){if(z(g))nonzero++;if(z(c)!==0)throw Error("norm");normal++;
   for(const u of S){for(const h of K){if(T(mul(h,u),g)!==T(u,g))throw Error("K coset");cosets++}
    for(const h of H.filter(h=>h[1]!==1&&h[0]===0))if(T(mul(h,u),g)!==T(u,g))wrongH++;
   }
   if(mod(S.reduce((n,u,i)=>n+T(mul(K[(i+g[0])%p],u),g),0))!==z(g))throw Error("section");section++;
   for(const k of G){if(z(mul(g,k))!==mod(z(g)+inv(chi(g))*z(k)))throw Error("cocycle");cocycle++;if(z(mul(g,k))!==mod(z(g)+chi(g)*z(k)))wrongTwist++}
  }
 }
}
console.log({cocycle,cosets,normal,section,nonzero,wrongTwist,wrongH});
```

Historical RUN109 46167991747 actual job API returned 141049757839,141049807770,141054376890 completed/success; no new Lean build, rh_scan/prune/reduce/auto/frontier, graph traversal or terminal axiom/dependency retirement. Native subtraction ZERO. No claim of general O(N) proof discovery. No protected workflow changes.

RESUME HERE: editor integrate the accepted shared hZ once at OddSha/OddShaBound:98–112, explicitly update both hZ mentions without retiring any independent local suppliers; kernel owns separate small-ell :19–57, Galois next audit its exact receiver only when a new candidate exists and manager assigns it. Ten-page proof incomplete.
