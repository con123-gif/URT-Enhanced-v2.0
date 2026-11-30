/*
# RUN162 independent C1 Fontaine nonzero scalar audit — 30 November 2026

AGREE with RUN154 (peer blob 48533eaadf40b9376e782c01ffc4ef9e87fcc4ae), scoped human proof.
Compact upstream lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src/Lib/PadicHodge/PeriodRings/.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Manager board f4335e6be305c5701cc6f5f55588cc44d882ff71 (17:12 GMT);
mission d659bda372380d2f4ce11ced0abb469a0bff9e64; exact sprint 6369213f644dce0fd862090490e048b4723ba17e;
lightning 915f23bed902066111065dbdf0c5c3342d15fb52, five checkpoints read; spine 9093cd6ecb98b7e939daff973023add022038f5f;
ledger c5944e5aec6ab38cf5d73010e571dbf909f47b31; AGENTS, swarm and handoff read.
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

## Manuscript delta (actual crystalline receiver, no new native variant)
Let k=OFlat, S=W_p(k), e=epsRoot, tau=[e]-1, mu=[e^p]-1 and xi=sum_{j=0}^{p-1}[e]^j.
Ainf 26–32 provides a perfect characteristic-p DOMAIN k (domain needed below, not for Frobenius injectivity).
Ainf 65–77 supplies e^sharp primitive order p; since sharp preserves 1 and p>=2, e!=1.
The ring homomorphism c0 on Witt vectors gives simultaneously
    c0(tau)=e-1, c0(mu)=(e-1)^p, c0(xi)=(e-1)^(p-1).
Last equality follows in F_p[T] from sum_{j<p} T^j=(T-1)^(p-1), by polynomial identity, not division at e=1.
Thus all three coordinates are nonzero (injective Frobenius suffices for mu, or use the actual tilt domain).
By Witt.p_dvd_iff (ThetaKernel 21–24) none is divisible by p. This pays the shared xi prerequisite
before any faithful scalar embedding. It also proves c0(mu^2) nonzero (actual k domain).
In particular, theta(mu)=0; theta(tau)=zeta_p-1 need not be nonzero mod p (p=2: -2).
Do not infer non-p-divisibility merely from theta(tau)!=0.

For A0=S[X]/(pX-xi), p is regular: if p f=(pX-xi)g, reduction mod p yields
    0=-c0(xi) bar(g) in k[X].
As k is a domain and c0(xi)!=0, g=p h. Cancel p in S[X] (Witt p-regularity)
to get f=(pX-xi)h. Nonzero in a general ring would not suffice here.
For A=Amax=lim A0/p^n, if p x=0, the representative a at level n+1 obeys
p a in p^(n+1) A0, hence a in p^n A0 by regularity. Its reduction at level n is zero.
All coordinates vanish, so p is regular in A. This is the actual AmaxStructure 188–193
argument with its nonzero-divisor guard explicit; no Amax domain assumed.

For the map S->A, if an element has zero image it lies in the preimage of p^n A for
every n. AmaxStructure 314–323 gives membership in (p,xi)^n; ThetaKernel 238–251
supplies separatedness, hence it is zero. Retain this filtration and separation theorem
as existing suppliers (their proofs may use c0(mu)!=0, established FIRST above).
Only the inclusion of the preimage is needed; the opposite inclusion, if quoted,
is AmaxStructure 200ff. No need to prove the whole filtration here.
p-regularity gives A->BPlus=A[1/p] injective (BdRPlus 19–20); composing gives
S->BPlus injective (77–79). Therefore mu!=0 in BPlus (81), BEFORE BPlus domain
at 142. Once that independent domain is established, powers of mu are regular
and BPlus->Bcris injective (148–152); do not infer BPlus domain from mu!=0.
At BdR 169–175 retain independently established BPlus->BdR faithful embedding
and field/unit premises. The universal localization map is injective because
b/mu^n maps to zero only when b maps to zero (multiply by the image unit).
This last statement checks the interface only, not the Galois lane's downstream proof.

## Adaptive navigation
Start at BdRPlus.mu_ne_zero. Reject theta(mu) route (identically zero) and domain-first route
(circular given native order); choose coefficient route. After obtaining c0(mu), recompute:
the same polynomial identity pays c0(xi) and c0(mu^2), with no extra roots. Next
faithfulness splits into separated filtration and p-regular localization; merge the
shared c0(xi) prerequisite. Backtrack from nonzero=>regular in arbitrary coefficient rings,
or from completion regularity without the adjacent-level cancellation. Retain the
existing Ainf separation, filtration and domain suppliers at their actual callers.
Do not retire any source edge; this is a short human proof of an existing supplier.
No general O(N) proof discovery claim.

## Direct immutable source readback
Ainf.lean d8c081552c611132f69033129f9a37dbd167484a (7 source anchors)
ThetaKernel.lean ab5766dd9ea95412ad15247cef74b9b701250797 (9 source anchors)
AmaxStructure.lean 1be9736d2c48bece6dd038c72d14b6f807cff9df (5 source anchors)
BdRPlus.lean f828ee87f4914572d457b364b38c6c6b0fbc8372 (6 source anchors)
BdR.lean 326d41233ac7638a50194f3ade22350c9b038ad5 (4 source anchors)
All 5 blob identities and 31 textual anchors checked in this session.
Ranges Ainf 26–46,65–96; ThetaKernel 21–24,74,113–125,150–164,169–196,203–207,229–251;
AmaxStructure 141–155,186–193,314–323; BdRPlus 19–20,77–81,129–152; BdR 75–85,169–175,205–220.
Finite certificate below: executed in this session's JavaScript runtime; {"polynomial":1834,"modpCancellation":181050,"completionDescent":201064,"nilpotentControls":5,"nonregularControls":5,"nonseparatedControls":5,"localizationControls":1}.
These are algebraic model regressions/negative controls, not actual Fontaine ring or Lean tests.
No Lean/lake executable in local container; no fresh native compilation, scanner/pruner,
#print axioms or constructor closure. Existing source remains unchanged; no new Lean declaration
is justified for this already short native supplier. Do not report native PASS for this delta.
Direct job lists for runs 46167991747, 46232195227, 46292558378, 46437806433:
all 12 pick/run/record jobs completed success; cached original comparator not a clean rebuild.
A1–C3 remain OPEN; D/E conditional, independent assembly OPEN, zero verified net subtraction.
No schedules, workflows, graph or canonical manuscript edited.

RESUME HERE: editor integrate this paragraph once at C1 crystalline nonzero scalar/faithfulness,
retaining existing separation/filtration and independently established domains; Galois lane owns
BdR localization/fundamental sequence, no duplicate work. Audit next manager-selected live supplier.
HANDOFF TO: editor, manager, Galois and integration.
AGREE scoped RUN154, with explicit common xi regularity and proof order; PARTIAL entire RH reconstruction.
*/
function certificate(){
const out={polynomial:0,modpCancellation:0,completionDescent:0,nilpotentControls:0,nonregularControls:0,nonseparatedControls:0,localizationControls:0};
const assert=(x,m)=>{if(!x)throw Error(m)};
const mod=(a,p)=>((a%p)+p)%p;
const trim=a=>{while(a.length>1&&a[a.length-1]===0)a.pop();return a};
const add=(a,b,p)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>mod((a[i]||0)+(b[i]||0),p)));
const mul=(a,b,p)=>{let c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=mod(c[i+j]+a[i]*b[j],p);return trim(c)};
const pow=(a,n,p)=>{let b=[1];for(let j=0;j<n;j++)b=mul(b,a,p);return b};
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const zero=a=>a.length===1&&a[0]===0;
for(const p of [2,3,5,7,11]){
for(let n=0;n<p**3;n++){let e=trim([n%p,Math.floor(n/p)%p,Math.floor(n/p**2)]),t=add(e,[p-1],p),m=add(pow(e,p,p),[p-1],p),xi=[0];for(let j=0;j<p;j++)xi=add(xi,pow(e,j,p),p);
assert(eq(m,pow(t,p,p))&&eq(xi,pow(t,p-1,p))&&eq(m,mul(xi,t,p)),"coefficient identities");assert(zero(t)===zero(m)&&zero(t)===zero(xi),"domain/Frobenius guard");out.polynomial++;
if(!zero(xi))for(let i=0;i<p*p;i++){let g=trim([i%p,Math.floor(i/p)]);assert(zero(mul(xi,g,p))===zero(g),"mod p regular cancellation");out.modpCancellation++}
}
for(let n=1;n<=4;n++){let hi=p**(n+1),lo=p**n;for(let a=0;a<hi;a++){assert((p*a%hi===0)===(a%lo===0),"adjacent-level completion descent");out.completionDescent++}}
// F_p[t]/t², e=1+t: distinct e with e^p=1.
let v=[1,0];for(let i=0;i<p;i++)v=[v[0],mod(v[0]+v[1],p)];assert(v[0]===1&&v[1]===0,"nonreduced counterexample");out.nilpotentControls++;
// R/p = F_p x F_p: nonzero xi=(1,0) is not regular; g=(0,1).
assert(1*0===0&&0*1===0,"nonregular counterexample");out.nonregularControls++;
// I=0 x F_p in F_p x F_p is idempotent, so nonzero (0,1) lies in every power.
assert(0*0===0&&1*1===1,"nonseparated counterexample");out.nonseparatedControls++;
}
// In Z/6, 2*3=0, so 3 dies after localizing at 2.
assert(3%6!==0&&(2*3)%6===0,"nonregular localization counterexample");out.localizationControls++;
return out;
}
console.log(JSON.stringify(certificate(),null,2));
