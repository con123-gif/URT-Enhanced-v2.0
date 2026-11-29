# RUN123 — common residue obstruction to zero marked index
29 November 2026. Human derivation at the source-matched coordinate formula; native extraction/Lean replay NOT done. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, credit Alpöge, Sernau, Claude and collaborators. No RH closure or historical novelty claim.

Preflight: latest mission c894234c49cf82dac100631755fe71fc01127a7b, spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, obligations (current content read), five URT checkpoints, AGENTS and swarm/handoff/expansion read. RUN122 0ccadac9d9eca38173a497ee8403e0e664e811c2 retrieved. Actual Actions 46167991747 retrieved completed/success, head f61768e67e7bc19f2933eb41b292acc62b1e90cd. Latest integration RUN125 05c78ab5e921a37fd6e981fa7b6a24c4f6275265 (same-q fixed-tail hybrid), kernel RUN90 2ac8ddc0adc894972ca6ce2fb61eefa61c9c8588 (jet supplier split), Galois RUN114 f571a5ae4efc8d3c2c8f6bf622d047f9af2a38e9 (different contraction diagnostic) reviewed relevant deltas; no duplication of those tasks. Preserve original/alternate graphs and all native obligations.

## 1. Dynamic branch choice: avoid explicit enormous matrices
RUN122 reduces zero index to rank_k[Abar | Bbar]=d, with A and B the two scaled conjugate Hecke maps in one integral coordinate chart. Read actual New/Columns/TwistedHeckeType.lean ccae44b8b21d1bface80bc3c8b10370a48c8ea48 lines 160–240, New/Columns/MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8, New/TwistedHecke/ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307 theorem hasType_twisted_hecke (explicit hY), and New/TwistedHecke/TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144 (letterMatrix, letterRep, deepIndicator, depth, polyAction_polyOfCoeffs). Rather than enumerate cosets or compute enormous minors, reduce hY modulo the maximal ideal and exploit its common transpose-factorization.

Let k0 denote the residue FIELD (not mod p quotient), q0 the column rank D.k, n=D.a the symmetric power degree at the affected tops, r=D.ceilLogM p, L=orderOf c (the even number of affected letters), and P0=p^(D.o₀ p). Work in polynomial coefficient space W_n of multihomogeneous degree n in each of the L letters, variables X_(i,s), 0<=i<q0. The hY formula has each matrix block acting on primal inputs by the TRANSPOSE of
    rho(g_e) diag(p^depth) rho(b_e^-1)
times the spectator factor u_e in the indicated indices. Consequently on the dual coordinate space the term has the displayed order and a transposed spectator factor. The rightmost rho(b_e^-1) acts on dual polynomial coefficients, then diag(p^depth), then rho(g_e). In the residue field the diagonal is the projector onto depth-zero monomials. A subspace annihilated by that projector after EVERY rho(g) is therefore in the left annihilator of the full Hecke operator, regardless of src/e multiplicities or spectator blocks. Do not apply the polynomial argument directly to the primal without this transpose check.

## 2. Exact Frobenius-contraction identity
For every s cyclic modulo L define
    C_s = sum_(i<q0) X_(i,s)^P0 X_(i,s+1).
By TwistingData.frobenius_congr (reduce modulo maximal ideal, which contains p), iota_(s+1)(g)=iota_s(g)^P0 entrywise. Successive letters have opposite parity (isEven_succ); letterMatrix at the next letter is the inverse transpose of the entrywise P0-power of the previous letter matrix. Let U=letterMatrix_s(g) in the residue field. The transformed C_s has coefficient at X_(i,s)^P0 X_(j,s+1)
    sum_b U_(i,b)^P0 [(U^[P0])^-T]_(j,b) = delta_(i,j).
The Frobenius power distributes over sums in characteristic p, so C_s is invariant under EVERY rho(g). This is valid over the residue field even if it is infinite. It works equally for the flipped parity.

Let F=product_s C_s. The polynomial ring over the residue field is a domain, each C_s is nonzero, so F is nonzero, invariant and of degree P0+1 in each letter. In the depth-zero projection, even letters may use only i<r and odd letters only i>=r, by the actual deepIndicator definition. Thus EVERY term of EVERY C_s vanishes under setting the deep variables to zero (same index i in opposite-parity letters). The same holds after complementing parity; no choice of marking resolves this constraint. Hence if n>=P0+1 then the nonzero subspace
    K = F * W_(n-P0-1)
is stable under rho(g) and annihilated by BOTH depth-zero projections. Multiplication by F injective gives
    dim K = binom(n-P0-1+q0-1,q0-1)^L.
All statements here are exact conventional algebra, not assumptions on Hecke eigenvalues.

## 3. Match the two actual orientations; check scales
Both orientations can use the SAME class reps rho and freeLevelEquiv chart from TwistedHeckeType.lean: reps integral above p and the Schur-to-symmetric index equivalences psi depend on D,p,top and degree, not on the orientation. The affected set Q is identical. Keep spectator index unchanged. In the second orientation use the same cyclic top labels t(s), complement isEven, and compose the ring maps with conjugation W_star -> W_l. This obeys the displayed TwistingData congruences because conjugation is a ring isomorphism. Specifically for g' = star(g), iota'_s(g')=iota_s(g); flipping parity makes letterRep'(g')=letterRep(g^-T), which ranges over the same group actions. The new deep indicator is the complement. The full chart still needs an exported native equivalence and the two simultaneous hY identities; this reasoning is source-matched human extraction, not a native certificate.

Scale checks for an actual nonempty marked pair: New/Curve/LiveSum.lean 3efab3907b063bb2c59d182df981ad62862f8a1b lines 42,53,57 defines ceilLogM=p.clog m and IsServed with o₀<=ceilLogM. Hence P0<=p^ceilLogM < p*m (m>1). Small nonsplit means p<x1; m<=2 sqrt(x)<=x because x>=4; x1<b from the scale guards in New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834. Thus P0 < x*b <= a, so P0+1<=a. Magnitudes.lean 306fe7e22378322422d11b1f8415fcdac75ffd6e has 10000<=m and 100*m<=k; 1<=r<=m<q0. MarkedPrimeType.lean constructs the nonempty even cycle (parity toggles), and each finite coordinate/class/spectator index is nonempty (the class quotient has identity, and the monomial sets contain pure powers). No estimate on actual values or materialization of huge matrices required.

In the common coordinate formula, take arbitrary dual coordinates valued in K independently at each class and spectator index. The dual block argument annihilates them under both Abar^T and Bbar^T. With X the class index and H the spectator index, the resulting rank bound is
    rank_k0[Abar|Bbar] <= d - |X||H| binom(n-P0-1+q0-1,q0-1)^L < d,
where d=|X||H| binom(n+q0-1,q0-1)^L. Equivalently a normalized upper bound for joint image rank is
    rank/d <= min(1, L*(q0-1)*(P0+1)/(n+1)).
This follows by expanding the ratio of binomial coefficients as product_(j=1)^(q0-1)(1-(P0+1)/(n+j)), then 1-product <= sum of the nonnegative losses across all L letters. The strict inequality comes from K nonzero, not this coarse ratio. For a nonempty marked pair with J>0, the all-orientation zero-index branch of RUN121/122 is therefore obstructed under the source-matched common chart formula; for J=0 the scalar supplies M. This is not a flaw in the original RH argument, which only needs bounded positive index. Nor does residue deficiency imply a quantitative valuation lower bound in the nondiscrete valuation ring. The obstruction applies to a common dual subspace, not the assumption that separate individual deficiencies coincide.

Dynamic resistance update: retire the *search branch* aiming for zero index (archive it as obstructed under chart extraction, not a globally deleted theorem). Retain the native positive index supplier and the signed/mixed determinant branch. No reason to compute powered matrices or enumerate orientations to test zero cost. Next explore quotient-by-common-defect only if its positive valuation budget can be paid, not by ignoring the defect. No native rh_scan/prune/reduce/auto/frontier run here; no terminal graph modification. No general O(N) proof search claim.

## 4. Executed exact finite checks (connector JavaScript)
For L=2, q0=2, r=1, P0=p, test the coefficient identity for both parities and both edges over GF(p^2). Exhaust all 2x2 matrices at p=2,3; deterministic sample of 12000 matrices each at p=5,7, allowing repeats. Only invertible matrices count. The native P0>=5 constraint is met in p=5,7; small fields are additional algebraic regressions. These are NOT actual RH matrices. Tested both projections on every product support term. Results:
p=2: 180 invertible, 720 checks, 176 wrong-dual and 174 wrong-Frobenius rejections, 8 depth checks.
p=3: 5760, 23040, 5744, 5712, 8.
p=5: 11500, 46000, 11499, 11492, 8.
p=7: 11733, 46932, 11732, 11732, 8.
Total 29173 invertible matrix trials, 116692 identity checks, 32 depth checks, no unexpected failures. Wrong-dual and wrong-Frobenius controls deliberately need not fail for every g.

```javascript
let stats=[];
for(const [p,h,limit] of [[2,1,0],[3,2,0],[5,2,12000],[7,1,12000]]){
 const mod=x=>(x%p+p)%p,q=p*p;
 const add=(a,b)=>mod(a%p+b%p)+p*mod((a/p|0)+(b/p|0));
 const neg=a=>mod(-(a%p))+p*mod(-(a/p|0));
 const ns=p===7?3:h;
 const mul=(a,b)=>{let x=a%p,y=a/p|0,z=b%p,w=b/p|0;return p===2?mod(x*z+y*w)+p*mod(x*w+y*z+y*w):mod(x*z+ns*y*w)+p*mod(x*w+y*z)};
 const pow=(a,n)=>{let b=1;while(n){if(n&1)b=mul(b,a);a=mul(a,a);n>>=1}return b};
 const det=g=>add(mul(g[0],g[3]),neg(mul(g[1],g[2])));
 const invT=g=>{const d=pow(det(g),q-2);return [g[3],neg(g[2]),neg(g[1]),g[0]].map(x=>mul(d,x))};
 const fr=g=>g.map(x=>pow(x,p));
 const check=(a,b)=>{for(let i=0;i<2;i++)for(let j=0;j<2;j++){let s=0;for(let t=0;t<2;t++)s=add(s,mul(pow(a[2*i+t],p),b[2*j+t]));if(s!==+(i===j))return false}return true};
 let invertible=0,checks=0,wrong=0,wrongFrob=0,seed=0x712319;
 const max=limit?limit:q**4;
 for(let n=0;n<max;n++){
   const g=Array.from({length:4},(_,i)=>{if(!limit)return Math.floor(n/q**i)%q;seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%q});
   if(det(g)===0)continue;
   invertible++;
   if(!check(g,fr(invT(g)))||!check(fr(invT(g)),g)||!check(invT(g),fr(g))||!check(fr(g),invT(g)))throw Error('contraction failure');
   checks+=4;
   if(!check(g,fr(g)))wrong++;
   if(!check(g,invT(g)))wrongFrob++;
 }
 let supports=new Set();let deepChecks=0;
 for(let i=0;i<2;i++)for(let j=0;j<2;j++){
   const e=[0,0,0,0];e[i]+=p;e[2+i]++;e[2+j]+=p;e[j]++;
   supports.add(e.join(','));
   if(e[1]+e[2]===0||e[0]+e[3]===0)throw Error('deep support failure');
   deepChecks+=2;
 }
 if(supports.size!==4)throw Error('unexpected collision');
 stats.push({p,q,invertible,checks,wrong,wrongFrob,deepChecks});
}
console.log(stats);
```

RESUME HERE: extract the simultaneous hY common chart from Columns.hasType_markOperator and formalize the common dual annihilator (the cyclic Frobenius-contraction polynomial) against the actual two marked operators; retain original positive index supplier and then investigate quotient budget rather than zero index. HANDOFF TO integration, kernel, theta, editor. No new native replay, no root discharged, no dependency retired.
