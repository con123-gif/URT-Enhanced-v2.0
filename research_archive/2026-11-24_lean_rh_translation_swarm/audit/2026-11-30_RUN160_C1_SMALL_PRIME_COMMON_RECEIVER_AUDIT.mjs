/*
RUN160 independent C1 small-prime/common receiver audit — 30 November 2026.
AGREE with common receiver, mt and zero twist; correct finite-quotient
description before manuscript integration. PARTIAL for RH. Credit Alpöge,
Sernau, Anthropic collaborators and Claude. Compact source pin
lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
grh-compact/src; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Manager board e081fcbf0d50f5b0a399609004b66676ce8c8398; mission d659bda372380d2f4ce11ced0abb469a0bff9e64;
math RUN159 note 0fc386ea0ccf1dcb3ff62aee723471fe403a15cf.
Direct pinned source reads:
Lib/Cyclotomic/OddSha/OddShaBound.lean 71e1148ba135da7530abe211af57ba8a0d63f195 (19–57,69–134)
Lib/ClassField/Places/SelmerDefs.lean ce10f7c03f6155db4ccd49bc228eb03bc23e2347 (35–97)
Lib/ClassField/Places/CyclotomicCharacter.lean 646e8d1d9697198253eed8ada1073e7996d5c939 (cycCharMod_eq_one_of_dvd, cycCharMod_prime_pow_eq, cycloGalGroup)
Lib/ClassField/Global/Avatars.lean dd2be51ae27b881c0f436d4aa3cb1f777c96f0aa (local index lemma, 209–235)
Lib/General/NumberTheory/ClassNumberBound.lean e0078b852468ddabc3c288509bd9a45a79dc4aee (classNumber_le)
Lib/General/Algebra/FittingDuality.lean 50c522f409cc0214163df1d26b77aede4aa8100a (133–155).

MANUSCRIPT DELTA at OddShaBound 69–92 and 121–126. Fix the original E CM
in Q(mu_N), N>0, t, and positive twist e<t. Let y=N+t+3,
Y_e=16 phi(N) X_e^2, A=prod_(0<j<t)Y_j, W=A^(y^20) h_E.
W is selected before l,O,e,n (including root-of-unity premise on O).
Use the already audited diagonal receiver without repeating it: with
a finite joint detector I for the SAME shaOdd(l,E,O,e,n),
Y_e annihilates it and #I<=y^20 gives
length_O shaOdd <= addVal_O(Y_e^#I) <= addVal_O(W).
Indeed Y_e|A, #I<=y^20, h_E is nonzero, and natural divisibility survives
the cast to characteristic-zero O. No cancellation or stronger uniform
detector across different l. This common receiver K is under by_contra C,
so K sends the detector count hypothesis to False.

The universal small-prime p is selected after l but before O,n,e;
shaOdd membership is a conjunction whose last projection h.2 is membership
in precisely the full Selmer module in H (same representation, O,n,e,
placesDividing E l and empty extra relations). For each subtype i:p,
evaluation at its underlying point is exactly H's z g. Subtype.forall
converts forall i:p to forall g in p; no surjectivity, twist change or
additional local condition required. Thus H supplies the final argument of
K, with card_coe p=p.card. As N<=y, hp y gives l<=y^2 -> #p<=y^20.
The exact mt line 126 combines this with #p<=y^20 -> False, proving
y^2<l under C; ONLY under C. This is not a theorem that every prime
is large, or a constructive choice of a different p after seeing e.
Then the original large-prime detector enters the very same K.

CORRECTION to RUN159 small-detector explanation: cycloGalGroup M is the
ABSOLUTE subgroup fixing Q(mu_M), not the finite group Gal(Q(mu_M)/Q).
For M=N*l^2, f:G_E -> (Z/M)^units, r identifies G_(Q(mu_M)) with ker f
inside G_E using N|M and E subset Q(mu_N). Source r is inclusion of the
kernel, not an embedding of the finite quotient or a splitting.
Source uses all of the finite target of f as an index for invFun f
(representatives are valid on the image; extra indices may give arbitrary
elements), plus b_i in the kernel via r. An image-only set is possible
but is not the literal source index. Do not assume f surjective over E.
A cocycle z killed by l^k and zero on this fixed set has l*z satisfying
the SAME Selmer and evaluation conditions, killed by l^(k-1).
Induction yields l*z=0. On ker f, cyclotomic action on l-torsion is
trivial because l|M, hence the restriction is an additive locally
constant homomorphism. It is killed by M, and unramified off places
over l by the original inertia pullback (placeOver comparison in lines
54–57, all places retained). Original exists_detecting_points_hom
kills this restriction. For g in G_E, let s=invFun f(f(g)).
Then g*s^-1 in ker f and z(g)=z(g*s^-1)+rho(g*s^-1)z(s)=0.
No homomorphic section required. In particular, this argument preserves
the l^n coefficient level; M is a conductor and annihilating integer
for the restricted l-torsion map, not a new coefficient modulus.

A short explicit bound on the exact sum-type index: let d=phi(M)<=M,
s=#places over l<=d. Avatars local index J<=M^(2s+d), classNumber bound
h_K<=(2^d |disc K|)^(d+1), |disc K|<=M^d. Since M<=2^M,
2^r<=prod_i m_i<=h_K J<=2^(M^3+5M^2+M), r=#kernel detector indices.
Therefore #p<=phi(M)+r<=M^3+5M^2+2M<=M^4 (M>=4; since
M^4-(M^3+5M^2+2M)=M*(M^3-M^2-5M-2)>0 for M>=4,
using M^3-M^2>=3M^2 and 3M^2-5M-2>0). With N<=y, l<=y^2,
M<=y^5 and #p<=y^20. Retain divisibility from original CFT and
m_i>=2; mere finite quotient size without cyclic generator theorem is
not this estimate. Do not replace class-field theorem by this count.

Zero twist is separate: use CM totally complex, e=0 makes rho=1 and
the Selmer cocycle a locally constant homomorphism. At places above l,
shaLocalSet imposes inertia vanishing; at other finite places Selmer
unramified condition supplies it. Thus exists_detecting_points_hom with
S=empty,m=0 applies, since 0*z=0 imposes no extra condition and the
empty local-power index is 1. Its weights d_i have product dividing
h_E, not Y_0. The original varying-weight receiver (or coordinate kernels)
gives length<=addVal_O(prod d_i)<=addVal_O(h_E)<=addVal_O(W).
Empty positive twist product (t<=1) and n=0 are harmless; t=0 has no e<t.
Retain all arithmetic suppliers and nonzero h_E. No identification
of normalized addVal_O with rational-prime v_l.

Adaptive local route: test direct annihilation alone (already rejected
RUN159); reuse common K, then propagate subtype membership rather than
rebuild full detector. Recompute at mt: explicit contrapositive closes
the branch split. Next inspect actual kernel r: reject finite quotient
embedding/splitting, use kernel inclusion plus arbitrary coset reps.
This merges the two prime regimes at K only; zero twist stays separate.
No new variant, source deletion, native compilation or O(N) claim.
Finite synthetic regressions below are independent algebra and counting
checks, not proof of CFT, local inertia pullback, or Lean elaboration.

Actual job lists re-read: 46167991747,46232195227,46292558378 each 3/3
completed/success; original cached comparator 46437806433 3/3 completed/
success. Manager's literal Main receipt is cached-entry scope, not a
clean full rebuild. No new CI dispatched, no native source subtraction
or independent human assembly. Retain original graph and axioms.

RESUME HERE: editor substitute the corrected common K and exact kernel/
coset-representative explanation once at C1; retain the original
exists_detecting_points_hom (Avatars 209–235) and its local/global
class-field suppliers OPEN, finite-prime lane assigned; audit lane next
independently check its exact primitive supplier when handed off.
HANDOFF: editor, manager, finite-prime, translator.
Executed independent JS results: {"mt":1,"cardinality":9997,"conductorKernel":60,"properImage":3260,"nonSplit":2,"cocycle":42502,"induction":1603,"restriction":23257,"reassembly":42502,"missingKernel":327,"missingRepresentative":4090,"uniformDivisibility":20160,"missingBudget":63,"zeroTwist":8120,"missingClassNumber":100}
*/
function certificate(){
 const C={mt:0,cardinality:0,conductorKernel:0,properImage:0,nonSplit:0,cocycle:0,induction:0,restriction:0,reassembly:0,missingKernel:0,missingRepresentative:0,uniformDivisibility:0,missingBudget:0,zeroTwist:0,missingClassNumber:0};
 const ok=(x,k)=>{if(!x)throw Error(k);C[k]++};
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 const mod=(x,m)=>(x%m+m)%m;
 const v=(x,l)=>{let i=0;while(x%l===0){x/=l;i++}return i};
 for(const a of [false,true])for(const b of [false,true]){
  if((!a||b)&&!b)ok(!a,"mt");
 }
 for(let m=4n;m<=10000n;m++)ok(m**3n+5n*m*m+2n*m<=m**4n,"cardinality");
 for(let N=1;N<=20;N++)for(const l of [2,3,5]){
  const M=N*l*l;
  for(let a=0;a<M;a++)if(gcd(a,M)===1){
    if(a%M===1)ok(a%N===1%N&&a%l===1,"conductorKernel");
    if(N>2&&a%N!==1%N)ok(a%M!==1,"properImage");
  }
 }
 // C4 -> C2 has no group-homomorphic right inverse.
 for(const a of [1,3])ok(2*a%4!==0,"nonSplit");
 for(const l of [2,3,5])for(let n=1;n<=3;n++){
  const m=l**n;
  for(let d=1;d<=10;d++)for(let k=1;k<=d;k++)if(d%k===0){
   for(let a=0;a<m;a++)if(gcd(a,m)===1){
    const ap=[1],sum=[0];for(let j=1;j<=d;j++){sum.push((sum[j-1]+ap[j-1])%m);ap.push(ap[j-1]*a%m)}
    if(ap[d]!==1||ap[k]%l!==1)continue;
    for(let x=0;x<m;x++)if(sum[d]*x%m===0){
     const z=sum.slice(0,d).map(s=>s*x%m), val=j=>z[j%d];
     const reps=z.slice(0,k).every(s=>s===0),ker=val(k)===0;
     // Actual cocycle law at a generator; cyclic recurrence determines all pairs.
     for(let g=0;g<d;g++)ok(val(g+1)===(val(g)+ap[g]*x)%m,"cocycle");
     if(reps&&ker){
      // A hypothetical nonzero element has a last nonzero l-power in l-torsion.
      let w=z.slice();while(w.some(s=>l*s%m!==0))w=w.map(s=>l*s%m);
      for(let j=0;j<d;j+=k)ok(w[j]===0,"induction");
      ok(z.every(s=>s===0),"restriction");
     }
     if(z.every(s=>l*s%m===0)){
      for(let g=0;g<d;g+=k)for(let h=0;h<d;h+=k)
       ok(val(g+h)===(val(g)+val(h))%m,"restriction");
     }
     for(let g=0;g<d;g++){const r=g%k,b=g-r;ok(val(g)===(val(b)+ap[b]*val(r))%m,"reassembly")}
     if(reps&&!ker)ok(z.some(s=>s!==0),"missingKernel");
     if(ker&&!reps)ok(z.some(s=>s!==0),"missingRepresentative");
    }
   }
  }
 }
 // Test uniform divisibility by normalized valuation, including empty products.
 for(const l of [2,3,5,7])for(let t=1;t<=5;t++)for(let h=1;h<=18;h++)for(let B=0;B<=6;B++){
  const Y=Array.from({length:t-1},(_,i)=>16*(i+1)*(i+2)**2);
  const va=Y.reduce((s,a)=>s+v(a,l),0);
  for(let e=0;e<Y.length;e++)for(let c=0;c<=B;c++)ok(c*v(Y[e],l)<=B*va+v(h,l),"uniformDivisibility");
  for(let q=1;q<=h;q++)if(h%q===0)ok(v(q,l)<=v(h,l)&&v(h,l)<=B*va+v(h,l),"zeroTwist");
  if(v(h,l)>0&&B===0)ok(0<v(h,l),"missingClassNumber");
  if(Y.length===1&&v(Y[0],l)>0&&h%l!==0)ok((B+1)*v(Y[0],l)>B*va+v(h,l),"missingBudget");
 }
 return C;
}
console.log(JSON.stringify(certificate()));
