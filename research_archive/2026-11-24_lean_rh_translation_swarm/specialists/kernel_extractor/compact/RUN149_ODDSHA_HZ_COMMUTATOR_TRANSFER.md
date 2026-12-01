# RUN149 — pay the shared hZ commutator-transfer receiver

1 December 2026. Source-matched human derivation, independent audit pending. No native replay or compression claim. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 93d1064ae46933afb595af9c8c5fd9aee72aa5cb, ledger 2787b30c6781fb53890dbc071c92712865c866e9, spine 4a5d6bb91e22a400de64a2377af4780ef8bdd38c. Pinned directives 1bcc460bf4a9049ab7897dba26b610ab463236ec and c894234c49cf82dac100631755fe71fc01127a7b; five checkpoint reads 99916ed1a2060ab6df89ed2c5e98304e71e887e3,52b7e4ba0f017c3a381cfa300db940b6cbe514bc,e3ffa2510895ddfda715a50fed35d11c9a1d5352,d1222a0c4b223842a4364dae820ff8caf80e2aee,da755b6ca49f64b39a6c97c120ceb68b8f956cb8. RUN109 actual jobs 141049757839,141049807770,141054376890 completed/success reread. No new run.

## Actual caller selection and surviving contract

- Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b :367–378 chooses a from the first Stickelberger clause for the current ell, then p,B,sigma by Chebotarev at modulus N ell^nu, then J at :372, independent of the derivative family. It needs equivariance, off-p unit and prescribed order from GaussSums.lean b242e0965fdabcf6a8dcc3da33511507bf8bd4bf :96–101. The large-prime detector at :387–452 instead fixes a by CRT and a primitive root mod ell; :438 consumes the common derivative family with m=v_ell(X)+1, not nu. The genuinely small-ell detector is OddShaBound:19–57, not the separate annihilator at :372. Retain all three contracts.
- Both annihilator and large-prime detector consume component membership hZ at the actual callers OddShaBound.lean 71e1148ba135da7530abe211af57ba8a0d63f195 :124,130. This remains explicitly OPEN in the current spine. RUN148 already integrated after independent Galois RUN172; no repetition of those three clauses or intervening reciprocity.
- First unpaid shared receiver selected: hZ, OddShaBound:86–112. Supporting definitions Components.lean fbd540929083786c70247cfeace76a5ae9454547 :15–34; SelmerDefs.lean ce10f7c03f6155db4ccd49bc228eb03bc23e2347 :74–97; Conjugation.lean 6257f4e136a0afc7e79f3c85f9e4179357d2e52c :49–68. All fetched directly at compact pin.

## One commutator identity for hZ, retaining the original local conditions

Identify H=G_E with its closed embedded image in G=Gal(Omega/Q). K=ker(cyc_N) is contained in H by E subset Q(mu_N), and is normal in G. Write c=cmConj (c^2=1), rho=cyc_ell^e, chi=rho*psi(cyc_N) in O^units; R=O/(ell^n). Fix e>0 and x in shaOdd, so x is locally constant, x(hk)=x(h)+rho(h)^(-1)x(k), with original off-ell inertia and above-ell decomposition/cyc=1 vanishings. Oddness is retained but not needed for this particular hZ argument; it is required in hPhi. The following works for every psi, not only odd chi, with no inversions of nonunit integers and no division by phi(N).

Put d(g)=c g c^(-1) g^(-1) in K (abelian cyclotomic quotient), b(u,g)=u d(g) u^(-1) in K and T(u,g)=chi(u)x(b(u,g)). Use the original section s(v)=S(v)/S(1) of cyc_N; z(g)=sum_{v in (Z/N)^units} T(s(v),g). All b values mean the unique lift through the injection H→G.

1. For h in K, b(hu,g)=h b(u,g) h^(-1). Since rho(b)=1, the cocycle rule gives x(h b h^(-1))=rho(h)^(-1)x(b). As chi(h)=rho(h), T(hu,g)=T(u,g). This is exactly the coset-independence hT :100–102, with left K-cosets (w/v in K), not an arbitrary H-coset.
2. d(gk)=d(g) g d(k) g^(-1). Consequently b(u,gk)=b(u,g)b(ug,k). Since rho(b(u,g))=1, the two terms add without a further action. Thus

    T(u,gk)=T(u,g)+chi(g)^(-1)T(ug,k).

   Right multiplication by cyc_N(g) permutes all labels v. Coset independence allows replacing s(v)g by s(v cyc_N(g)); summing proves z(gk)=z(g)+chi(g)^(-1)z(k). This is the required inverse-character component, not the e+1 derivative cocycle. z(c)=0 since d(c)=1 and x(1)=0. Each summand is locally constant because b is continuous into K, then into H by the closed embedding; the finite sum stays locally constant.
3. For g in K in either native local vanishing set, put w=u g u^(-1) and w'=u c g c^(-1)u^(-1), both in K. Then b(u,g)=w'w^(-1), rho(w')=rho(w), hence x(b)=x(w')-x(w). Off ell, transport the original inertia membership to the two conjugate closure places, then restrict to H and a place of E below each: both are off ell, since rational ell is invariant. The original Selmer condition kills x(w) and x(w'). Above ell, component membership requires g in a decomposition group with cyc_ell(g)=1 (shaLocalSet ell Q 1); both conjugate elements still have cyc_ell=1, belong to the transported decomposition groups over E, and are killed by shaLocalSet ell E e since e>0. These are precisely the two branches :106–112, not an assumption that all decomposition groups above ell vanish. Hence all T terms vanish on the required local sets. No claim that K itself is killed by x.

Thus z belongs to component ell e psi n with full local constancy, inverse-character law, normalization and both local vanishings, supplying hZ at :98–112. This is a human derivation of a supplier already present in the upstream theorem, not a new mathematical theorem or independent RH proof. Retain the pinned Galois closed-embedding and local inertia/decomposition transport facts. hPhi and the original small/large detector conditions still apply.

## Editor-ready delta (replace the OPEN hZ sentence only after independent audit)

With K=ker(cyc_N) subset G_E, d(g)=[c,g], b(u,g)=u d(g)u^(-1) in K, let T(u,g)=chi(u)x(b(u,g)). Since rho(b)=1, rho=cyc^e, the cocycle law and chi|K=rho|K give T(hu,g)=T(u,g) for h in K. The identity d(gk)=d(g)g d(k)g^(-1) gives T(u,gk)=T(u,g)+chi(g)^(-1)T(ug,k); permuting the section labels proves the inverse-character cocycle for z. Finite continuous commutator pullbacks preserve local constancy, and d(c)=1. For g in K in either local vanishing set, b=w'w^(-1) with w=ugu^(-1), w'=ucgcu^(-1); equal rho gives x(b)=x(w')-x(w). Both are killed by the original transported off-ell inertia or above-ell decomposition/cyc=1 conditions over E. Thus hZ holds for every psi. Keep hPhi and all remaining suppliers.

This is necessary gap payment, not a positive-net word reduction. No direct edit to editor-owned spine. Independent audit should ensure the exact conjugation direction of transported places, and local membership over E; no deletion of their suppliers. After hZ is paid, reuse its single state at :124 and :130, rather than repeating it for every detector. Do not claim closure of the whole C1 branch.

## Adaptive navigation and verification

Initial route :372 separately priced against :438; prior accepted Jacobi/derivative and reciprocity arguments cannot replace each other's quantifiers. Pivot to common hZ; merge after b in K and rho(b)=1; use K-coset invariance to remove section-choice dependence; recompute remaining obligation as two local-vanishing branches. Reject H-coset substitution when psi nontrivial, direct rather than inverse twist, and killing all above-ell decomposition elements. Source-matched human algebra, no fresh exact graph, no native rh_scan/prune/reduce/auto/frontier execution or new axiom receipt. Historical baseline preserved. No general O(N) proof discovery claim.

Actual finite algebra regression, executed in JS: 25792 cocycle comparisons, 25792 coset comparisons, 12896 section replacements, 144 nonzero output cases, 4672 counterexamples to replacing inverse twist by direct twist, 400 normalization checks. These models exercise algebra only, not number-field local transport. First JS parse attempt rejected unary minus before exponentiation; corrected and rerun. Reproduce below.

```js
let cocycle=0,coset=0,sections=0,nonzero=0,wrong=0,normal=0;
for(const p of [3,5,7,8]){
 const mod=a=>(a%p+p)%p,U=Array.from({length:p-1},(_,i)=>i+1).filter(u=>Array.from({length:p},(_,i)=>i).some(v=>mod(u*v)===1)),inv=u=>U.find(v=>mod(u*v)===1);
 const G=Array.from({length:p},(_,a)=>U.flatMap(u=>[0,1].map(t=>[a,u,t]))).flat(),H=G.filter(g=>g[2]===0),c=[0,1,1],one=[0,1,0];
 const mul=([a,u,t],[b,v,s])=>[mod(a+(-1)**t*u*b),mod(u*v),(t+s)%2],gi=([a,u,t])=>[mod(-((-1)**t)*inv(u)*a),inv(u),t],b=(u,g)=>mul(mul(u,mul(mul(mul(c,g),c),gi(g))),gi(u));
 for(const sign of [-1,1]){
  const chi=([a,u,t])=>mod(inv(u)*sign**t),T=(u,g)=>mod(chi(u)*b(u,g)[0]),z=g=>mod(T(one,g)+T(c,g));
  for(const g of G){if(z(g))nonzero++;if(z(c)!==0)throw Error("normalization");normal++;
   for(const h of H)for(const u of [one,c]){if(T(mul(h,u),g)!==T(u,g))throw Error("coset");coset++}
   for(const u of H){if(mod(T(one,g)+T(mul(u,c),g))!==z(g))throw Error("section");sections++}
   for(const k of G){if(z(mul(g,k))!==mod(z(g)+inv(chi(g))*z(k)))throw Error("cocycle");cocycle++;if(z(mul(g,k))!==mod(z(g)+chi(g)*z(k)))wrong++}
  }
 }
}
console.log({cocycle,coset,sections,nonzero,wrong,normal});
```

RESUME HERE: independent Galois/formal audit of hZ at OddShaBound:86–112 (including both transported local branches); editor replace only the existing hZ OPEN sentence if accepted. Kernel next distinct supplier: check exact :129–134 combined large-prime detector count/receiver against the latest spine, retaining :19–57 small-prime detector and independent annihilator. No verified Lean source subtraction; ten-page proof incomplete.
