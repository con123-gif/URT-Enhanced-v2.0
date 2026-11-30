# RUN151 — scoped C1 component-annihilator independent audit
30 November 2026, post-sprint. AGREE with RUN150 scoped human argument, with precision corrections below; PARTIAL for independent RH. No native patch or new build. Credit Alpöge, Sernau, Anthropic collaborators and Claude.

Manager board blob e54dd29347470d784801c5351a6b9587203826bf, mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger 401c90e4052efb09b3c387290c0e2e06bbdb0e85, spine d4f50b658ece981798dafcab6991909968f59f9b. Peer RUN150 math blob 06de113a06c9fb7171bcb2defc434087d7b298ca. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Direct source paths and verified Git blobs:
- Lib/Cyclotomic/Kolyvagin/ComponentBound.lean 61d0f229eda03e81c8d89372f05f7444ca45b09b
- Lib/Cyclotomic/Kolyvagin/Components.lean fbd540929083786c70247cfeace76a5ae9454547
- Lib/Cyclotomic/Stickelberger/GaussSums.lean b242e0965fdabcf6a8dcc3da33511507bf8bd4bf
- Lib/Cyclotomic/Voronoi/StickelbergerInteger.lean 8745d5ed91856758a39027c95fbc0b97087005be

## Manuscript-ready acceptance at ComponentBound 367–378
Keep all original hypotheses: N nonzero, l prime, PadicIntegerRing O l, psi modulo N, e positive, h=IsStickelbergerBound N e X, cyc^e psi odd at c=cmConj, arbitrary nu, z in original locally constant inverse-character component. Work in R=O/(l^nu), including nu=0 (zero quotient); X=0 is immediate. h.1 selects a,t,r,b with t: a=1 mod N, r: gcd(l,a)=1, X=(a^e-1)(a^(e+1)-1)b in naturals; a>0 follows from primality and r. Thus natural subtraction here agrees with ring subtraction. Write A,B for the two factors. No X≠0 premise or l odd premise is introduced.

If 4X²z≠0 set w=2X²z. It is a cocycle for χ=(cyc^e psi)^(-1), with w(c)=0 and χ(c)=-1. Let M=N l^nu and K=ker(cycCharMod M). For any g, [c,g]=c g c⁻¹ g⁻¹ is in K because the cyclotomic quotient is abelian. The cocycle law gives w([c,g])=-2w(g) (χ([c,g])=1); hence if w vanished on K then 4X²z=0. This is the exact source not_cycloGalGroup_le_zeroSubgroup application, not a claim that c belongs to K. The zero subgroup is open by local constancy. Chebotarev exists_frob_notMem gives the same prime p, P:p=1 mod M, closure place Bplace with D:Bplace(p)<1, Frobenius σ with F:IsFrob Bplace p σ and w(σ)≠0. (D is the strict valuation condition, not a new normalized valuation hypothesis.)

Use exists_jacobi_family D a with the same M and P, x=ofZMod M 1, y=J(x), and one section s of cycCharMod M. Equivariance fixes y on K and gives galUnitsRep(s(u),y)=J(ofZMod M u); order clause yields integer k(u)=floorDiff(a,ofZMod M u) at the same Bplace. In the off-l,p local alternative of artin_law_component the off-p unit clause supplies the witness r_local=0 in the additive DiscreteUnits notation (multiplicative 1), fixed by inertia. The other r is gcd(l,a)=1; do not conflate these. Since m=l^nu kills every value of z, artin_law_component r t D F hz P yields S(2A)z(σ)=0 with S=sum_u k(u)u.val^e psi(u.val). sum_floorDiff_dvd h hc he nu t r provides S | BX in R. Choose q0 with BX=S q0 in R. Multiply Artin equality by b q0, using commutativity and X=ABb, to obtain 2X² z(σ)=0, contradiction. This is multiplication only, not cancellation by a potentially nonunit in R. All quantified context, the exact place, congruence, section and character are retained.

Precision corrections to peer: equation (3) should read -4X²z, not '-,4X²z'; the local witness 0 is additive notation for the multiplicative unit. The 'factor 4 cannot be reduced to 2 by this route' statement is only a uniform no-division observation: for odd l, 2 is a unit; for l=2 the two local implications do not in general permit halving. Our finite countermodels are not counterexamples to the arithmetic theorem or proof of optimality of 4.

## Scope / adaptive route
Start at actual Artin caller. Full six-clause Jacobi input → local three needed clauses (equivariance, unit, order). Recompute: local obligation has no distribution or shift requirement. Merge exact M,p,Bplace,a context and reuse existing sum_floorDiff_dvd; quotient division route rejected by 2-primary control. Backtrack from global three-clause deletion: derivative caller uses D at 114 and W at 170 (ComponentBound), and norm-to-torsion remains internal to GaussSums 134–138. Keep all six native outputs and shared proof until genuine subtractive replacement; no competing lemma, no graph retirement. First unpaid local human input remains GaussSums 70–89 plus construction of the actual J, and Artin reciprocity proof/citation scope. Detector remains separate and OPEN; no repetition of odd-character assembly.

## Verification
Direct source checks 4 blobs, 26 anchors. Executed exact finite cocycle/commutator model and 2-primary scalar controls: {"laws":18736,"comm":1272,"implications":60,"evenControls":7,"halfControls":20,"scalarControls":2}. These model tests check algebra and hypothesis boundaries, not Chebotarev, Artin reciprocity, or the number-theoretic primitives. Initial JS attempt rejected by parser (unparenthesized unary minus before exponentiation); corrected before execution. For reproduction, source anchors (file index in ordered list, 1-based line, required substring): [[0,204,"not_cycloGalGroup_le_zeroSubgroup"],[0,206,"sah hz.2.1"],[0,321,"exists_frob_notMem"],[0,322,"IsFrob A q σ"],[0,233,"artin_law_component"],[0,234,"galUnitsRep g y = y"],[0,235,"y - m • r"],[0,238,"2 * (a ^ e - 1)"],[0,337,"sum_floorDiff_dvd"],[0,367,"4 * X * X"],[0,370,"2 * X * X"],[0,372,"exists_jacobi_family D a"],[0,375,"artin_law_component r t D F hz P"],[0,376,"sum_floorDiff_dvd h hc he ν t r"],[1,33,"(cycPowDirichlet l e ψ)⁻¹"],[1,34,"insert cmConj"],[2,97,"IsOfFinAddOrder"],[2,98,"galUnitsRep σ (J x)"],[2,99,"floorDiff c x"],[2,101,"principalUnits A"],[0,89,"choose D T V Q _ W"],[0,170,"W h"],[0,114,"@D"],[2,134,"isOfFinOrder_of_norm_eq_one"],[3,31,"l.Coprime c"],[3,32,"(c ^ (e + 1) - 1) ∣ X"]]. Executable JS below. No native Lean scanner/pruner or fresh kernel proof, no O(N) discovery claim, no new proof deletion. Direct current job-list reads: RUN109 46167991747, RUN119 46232195227, RUN132 46292558378 all 9 completed/success. Sprint milestone manager records canonical conditional draft (7297 whitespace words at editor intake), A1–C3 OPEN, D/E conditional, original Main and independent human assembly OPEN; no ten-page completed proof, zero verified net subtraction. This audit does not change that status.

RESUME HERE: editor may integrate this scoped annihilator at actual C1 caller, keeping Jacobi order/construction and Artin input explicit; keep detector D/W shared. Next audit should examine the translator's new GaussSums 70–89 derivation when supplied, not repeat this assembly.

```js
function check(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let laws=0,comm=0,implications=0,evenControls=0,halfControls=0;
 const mod=(x,n)=>(x%n+n)%n;
 for(const n of [2,4,8,16,3,9,5,25])for(const k of [2,3,4,6,8,10])for(let v=0;v<n;v++){
   if(mod(k*v,n)!==0)continue;
   const elems=Array.from({length:2*k},(_,j)=>[j%k,Math.floor(j/k)]);
   const mul=([i,s],[j,t])=>[mod(i+(-1)**s*j,k),mod(s+t,2)];
   const inv=([i,s])=>[mod(-((-1)**s)*i,k),s];
   const w=([i,s])=>mod(i*v,n);
   const c=[0,1];
   for(const g of elems)for(const h of elems){assert(w(mul(g,h))===mod(w(g)+(-1)**g[1]*w(h),n),"cocycle");laws++}
   for(const g of elems){
     const z=mul(mul(mul(c,g),inv(c)),inv(g));
     assert(w(z)===mod(-2*w(g),n),"commutator sign");comm++;
   }
   const K=elems.filter(([i,s])=>s===0&&i%2===0);
   if(k%2===0 && K.every(g=>w(g)===0)){assert(elems.every(g=>mod(2*w(g),n)===0),"abelian quotient");implications++;if(v!==0)halfControls++}
 }
 for(const n of [2,3,4,5,8,9,16]){
   const g=Array.from({length:2*n},(_,j)=>[j%n,Math.floor(j/n)]);
   const w=([i,s])=>i;
   for(const x of g)for(const y of g)assert(w([mod(x[0]+y[0],n),mod(x[1]+y[1],2)])===mod(w(x)+w(y),n),"even law");
   assert(w([0,1])===0&&w([1,0])!==0,"even control");evenControls++;
 }
 const a=3,e=1,A=a**e-1,B=a**(e+1)-1,b=1,X=A*B*b,n=512,S=B*X,z=1;
 assert(mod(2*A*S*z,n)===0&&mod(2*X*X*z,n)===0&&mod(X*X*z,n)!==0,"2-primary local control");
 assert(mod(-2*X*X,n)===0&&mod(X*X,n)!==0,"2-primary conjugation control");
 return {laws,comm,implications,evenControls,halfControls,scalarControls:2};
}
console.log(check());
```
