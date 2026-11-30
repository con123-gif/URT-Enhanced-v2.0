# RUN168 — C2 shared fibre and unscaled receiver independent audit
30 November 2026. AGREE with corrected notation and quantifiers, conditional on native common-parameter and rigidity suppliers. PARTIAL for C2/RH. Credit Alpöge, Sernau, Anthropic collaborators and Claude. No alternate native wrapper.

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64; board 1a6680476104f81921610e3d82e2b0d95d7b80bd (23:14); ledger d85764c33fe042f727063ecbef51828fb6b77a27; spine fde268a162f0f7e028957b11e7b9f2f9bbfc6e60. Both pinned directives 6369213f644dce0fd862090490e048b4723ba17e and 915f23bed902066111065dbdf0c5c3342d15fb52 and five URT checkpoints fetched. Peer character-box common-kernel report 9d1f3a5ed04512b473a9839038795ac2f8ecbb02 and translator RUN167 d10830615f03378bbd6bcf1487c410d6be976021 audited.

Upstream lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src/Lib/Shimura; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Five direct source reads: CongruenceRelation/CongruenceStep.lean fa7480e3eec58abe19bbdf61dfa5598e6b722159 (23–112), KernelReduction.lean f0243554a3555783bb3baf60ff804311727942d9 (147–226); AbelianScheme/ThetaFamily.lean bd3ea7d6355f81c816e7811596193b0a27612b99 (30–42); IntegralModel/UniversalPoints.lean 351bd08e69b067f029357acbe4de7f8d7e87d6ac (97–113); Uniformisation/LiftedIsogenies.lean c6fb215b3a567ed117d6e6bbdb5801be6bda1d0d (118–147).

## Selected caller, with precision corrections
Retain the entire congruence_step context: full valuation arc, good safe split place, algebraically closed residue field k of prime characteristic l and surjective reduction, all Hecke neighbours, scalar-frame and finite-flat surjective isogenies, original level structure, conjugate coprimality and theta rigidity. Let q_w=|ResField(w)|, h=m(0), mu=l^h=q_w^n, d=(beta-b)^h and e=(bar(beta)-b)^h. **Distinguish Q=absNorm_span(c0-b), named q locally in Lean, from q_w**. At 34–35 and 90–92 Q=(beta-b)(bar(beta)-b) after mapping into O_E; l|Q suffices for Y because de=Q^h is a multiple of mu. For beta^2-beta+1=0 and b=10, Q=91 while a place over 7 has q_w=7; coprimality follows from gcd(91,19)=1. No equality of Q and q_w is needed.

For ANY finite local Noetherian k-algebra B and section u killed by g_A, K gives mu u=0. Set z=e u transported to the original valuation arc; Y gives d z=0. Choose a residue map pi_B:B→k (finite local and algebraic closure) and one tau in ker pi_B via exists_ker_parameter BEFORE choosing psi_C. H C at 94–98 selects the identical existential with fixed z,B,h,pi_B, not independent parameters. For generic torsion s killed by psi_A, Z,Y,J.2 and kappa imply e s is in sigma(A); conversely kappa puts all sigma(A') in ker psi_A'. Keep section conditions on the original arc, not merely reduced point counts.

Writing r for reduction, o for reduction of z, f_C(o)=|{s in C:r(s)=o}|, the first parameter implication gives tau^(l^(m(A))*f_A(o))=0. **G_C is the absolute l-Frobenius iterate on B, not necessarily a k-linear map or q_w-Frobenius iterated m(C) times.** Its power identity follows from comp_absFrobenius; valid for m=0 and empty fibres. By hM and M,
    l^(m(C))*f_C(o)=1_{o in r(C)} mu/|r(C)|.
The image contains zero. For absent o the exponent is zero, and 1=0 is impossible in a nontrivial local algebra. Equal reduced images transfer the same tau exponent. The second parameter implication gives e g_A'(u)=0. Swap A,A' for reverse inclusion. ThetaFamily:30–42 then produces both additive factor maps nu,nu' with g_A;nu=e g_A' and g_A';nu'=e g_A.

For y in ker g_A' over ANY such B, the reverse equation kills e g_A(y). For arbitrary test base change and v on the A target, lift v to s under g_A after an fpqc cover. Both sides of
    <e v,g_A(y)>_A = <nu(v),g_A'(y)>_A' = 0
pull back to the common mu-multiple of the source pairing of e s with y, by cg, scalar-linearity and the equation for nu. Descend by P (102–103); no cancellation of mu or surjectivity on B-valued points is used. By adjointness and symmetry d g_A(y) is universally radical, while K gives l^h d g_A(y)=0. Native eq_zero_of_pairing_eq_zero on the rigid pulled-back target kills d g_A(y) (identity test map on nontrivial B). Bezout a d+c e=1 gives
    g_A(y)=a d g_A(y)+c e g_A(y)=0.
Therefore factorization on the full finite local Noetherian test category gives a literal unscaled additive j with g_A';j=g_A. Preserve this same j for 113–122 and assigned level/marked-section transport. This is the selected existing caller, not a proof of the deep parameter theorem.

## Adaptive audit and executed checks
Count-only route lacks support; field points miss nilpotents. After hM/M and identical choice H, merge both exponent obligations only for same z,B,h,pi_B. Remaining obstruction is unscaled kernel; one scaled inclusion is insufficient, division by e or mu invalid. Use existing reverse equation, fpqc pairing, torsion rigidity and Bezout. No new isogeny or duplicate branch. Common parameter KernelReduction:147–200 (tangent colon induction, generic section closure) remains OPEN for independent reconstruction. No native graph retirement or O(N) proof discovery claim.

Executed exact integer JS finite-local toy modules over F_p[t]/t^r for p=2,3, r=1,2,3. Counts: adjoint 76280, radical 7707, unscale 33, dropPairing 166, dropReverse 166, dropCoprime 897, nonreduced 14, frobenius 400, wrongFrobenius 2, normDistinct 63. Zero assertion failures. Counts are instances, not distinct theorem counterexamples. These are algebraic controls, not models of all abelian schemes or proofs of fpqc descent. Reproduce:
```js
const c={adjoint:0,radical:0,unscale:0,dropPairing:0,dropReverse:0,dropCoprime:0,nonreduced:0,frobenius:0,wrongFrobenius:0,normDistinct:0};
for(const p of [2,3])for(const r of [1,2,3]){
 const n=p**r, digs=x=>Array.from({length:r},(_,i)=>Math.floor(x/p**i)%p), enc=a=>a.reduce((s,x,i)=>s+(x%p+p)%p*p**i,0);
 const add=(x,y)=>enc(digs(x).map((a,i)=>a+digs(y)[i])), neg=x=>enc(digs(x).map(a=>-a)), mul=(x,y)=>{let a=digs(x),b=digs(y),d=Array(r).fill(0);for(let i=0;i<r;i++)for(let j=0;i+j<r;j++)d[i+j]+=a[i]*b[j];return enc(d)};
 const pow=(x,e)=>{let a=1;while(e){if(e%2)a=mul(a,x);x=mul(x,x);e=Math.floor(e/2)}return a};
 const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1], zero=x=>eq(x,[0,0]), pair=(x,y)=>add(mul(x[0],y[1]),neg(mul(x[1],y[0]))), scale=(a,b,x)=>[mul(a,x[0]),mul(b,x[1])];
 const V=Array.from({length:n*n},(_,i)=>[i%n,Math.floor(i/n)]), basis=[[1,0],[0,1]];
 for(let a=0;a<p;a++)for(let b=0;b<p;b++)for(const y of V){
   const d=scale(a,b,y),e=scale(b,a,y),rad=basis.every(v=>pair(scale(b,a,v),y)===0);
   for(const v of basis.concat(r<=2?V:[])){if(pair(scale(b,a,v),y)!==pair(v,d))throw Error("adjoint");c.adjoint++}
   if(rad!==zero(d))throw Error("radical");c.radical++;
   if(a||b){if(zero(e)&&rad){if(!zero(y))throw Error("unscale");c.unscale++}
     if(zero(e)&&!zero(y))c.dropPairing++;
     if(rad&&!zero(y))c.dropReverse++;
   }else if(zero(e)&&rad&&!zero(y))c.dropCoprime++;
 }
 for(let t=0;t<n;t++)if(t%p===0){
   if(t!==0)c.nonreduced++;
   for(let m=0;m<=3;m++)for(let f=0;f<=4;f++){
     if(pow(pow(t,p**m),f)!==pow(t,p**m*f))throw Error("frobenius");c.frobenius++;
     if(pow(t,p**m*f)!==pow(t,p**(2*m)*f))c.wrongFrobenius++;
   }
 }
}
for(let b=2;b<=60;b++){const N=b*b-b+1;for(let p=2;p<=N;p++)if(N%p===0&&Array.from({length:p-2},(_,i)=>i+2).every(d=>p%d!==0)&&N!==p&&(2*b-1)%p!==0)c.normDistinct++}
console.log(c)
```
Historical receipts directly fetched status.json and actual jobs (3/3 success each): 46167991747 rc0 928.49s b79fa2f7645c9a43ba4568bea712d13dbb1a847c; 46232195227 rc0 1253.33s 9e0f7f8ddd15c7af360d72208e82dfc23bee423b; 46292558378 rc0 1485.24s 0113addfc38a85722c7e958cffa2fbde04e62dbb; 46437806433 rc0 559.76s fc6699ae62463cb2fe658afc52910cb88e91a46e. No new Lean run, no new axiom scan or CI dispatch. Latest manager 11322 words, zero verified net Lean subtraction; A1–C3 OPEN D/E conditional. Do not count this as compression or ten-page proof.

RESUME HERE: editor/manager select the single corrected conditional receiver at CongruenceStep:74–112. Next exact unpaid geometric supplier is KernelReduction:147–200, including tangent colon and generic section induction. Independently audit the assigned character-box reconstruction once available. Preserve original source and frozen baseline. AGREE scoped caller; PARTIAL complete RH.
