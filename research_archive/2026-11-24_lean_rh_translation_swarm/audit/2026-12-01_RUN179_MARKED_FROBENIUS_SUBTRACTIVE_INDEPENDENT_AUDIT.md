# RUN179 — independent audit of exact marked Frobenius subtraction
1 December 2026, 10:12 manager cycle. **AGREE: accept the exact RUN175 1251→1212-word replacement, scoped human argument; editor alone applies. PARTIAL: RH reconstruction.** Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. No new native theorem, dependency retirement or RH closure.

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64, immutable sprint 6369213f (blob 1bcc460bf4a9049ab7897dba26b610ab463236ec), lightning 915f23be (c894234c49cf82dac100631755fe71fc01127a7b), five linked checkpoints retrieved; root AGENTS and SWARM_PROTOCOL read. Manager board 93d1064ae46933afb595af9c8c5fd9aee72aa5cb; ledger 5de1b177b8da5b00ee2266a142525b57ca9f8a19; spine 38535ea502337b991a57f8105d1c93140d5884e4. Exact candidate structure/2026-12-01_RUN175_MARKED_FROBENIUS_LITERAL_COST_GATE.md blob c4be363bc66cb93972bd9e30e10b0b68eb8d029a. Prior RUN176 audit blob 288a5bf78c4b0ca918329b57d289be102c06655d remains the base. No overlap with level-prime or Kolyvagin edits.

## Source-matched audit
Pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Eight distinct original files retrieved:
- New/Data/WeilDataOfE.lean 8baa0621fbd228428a1226da1a8e98aa1251740d:46–130;
- New/Columns/MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8:15–67;
- New/TwistedHecke/TwistingData.lean fd376cc6956e23a5cc117093e5f4083238cbc144:23–96;
- New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a:19–75;
- New/TwistedHecke/ElementaryDivisors.lean 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307:33–140,217–261;
- New/TwistedHecke/Counting.lean 42f70c497698b45ac20533664cb50929222151b9:155–185;
- New/TwistedHecke/RootLemma.lean 0b933c458f7ccf3ee856dfda11a145a846d667b7:83–91;
- New/Data/AdmissibleData.lean 04208a5044bb7cf6464ef142a14d939148bed834:127.
Read prior two-generator 3d4d94de1947251f97c0997098e6b858003d2138, residue-degree 16c11ef1e2ac2844466bdd6ff01113b9d75cb3b7, cyclic frame 64af9a34017b5f63fb27eccac88daf49d0c2176a, residue transport 63c4b4fb102ac517c99967325357005143c681e9, depth ac4a45ce18be022d2e0ca35498e05d60f48d9762, actual pairing 37fadb7c369a9667de08c3022e21ef1a767a0fe3.

Executed word-level LCS comparison against the actual old paragraph, then checked changed interfaces rather than redoing identical long suffix. Adaptive route: (1) general characteristic-p generator identity, backtrack from field cancellation in quotient; (2) after domain-only equivalence, propagate common period through the actual marked frame; (3) reuse full-cycle unit cancellation for both depth and flag, then check surviving pairing and incidence. No claim of global search optimality, no graph scan or rh_prune/scan/reduce/auto/frontier execution.

1. In the integral two-generator argument, t²=-d and p odd imply t^(p-1)=(-d)^((p-1)/2)=chi by reciprocity; also p=d gives zero. Frobenius fixes scalar chi and n=0 is valid even chi=0. Thus t^(p^n)=chi^n t. Generator agreement includes (e chi^n-1)t=0 without cancellation. At the distinct domain caller p∤N1 d gives t² a unit and separability of X^N1-1 gives the exact order of the image of z; the pair is g^n. For the same quotient map q, specializing v=1,b=id and using surjectivity gives F^n q=q iff f|n iff ord(g)|n; taking both positive exponents establishes f=ord(g). The decomposition action is by preimage; sigma_v b^-1 acts on the quotient iff the place equality holds. All f powers exhaust automorphisms, and conversely equality of maps and injectivity of F identify kernels. No new field or place selection.

2. In the actual served mark, H=ord(h)=d0 nu since d0 is the order of the reduction of h; d0 odd, m a positive even power of two, m|H give m|nu, hence nu even and f=lcm(H,2)=H. This implication fails for arbitrary even m (H=6,d0=3,m=6). The top condition is a kernel of reduction, so h^i tau is a top iff d0|i; the cycle j mod nu bijects the UNION of the two fibres, not each separately. The phrase 'alternating places distinct' means l != bar(l), not pairwise distinct embeddings' induced places. Each fibre has nu/2 elements, addition by one swaps them even at wrap. The marked a nu/2 and residue cardinal P0^nu use exactly the same period. Preserve star_ne independent of inertness. The alternating embeddings are restricted to the same valuation subring W with the original p-adic valuation. Their integral relation g_(j+1)(C u)=g_j(sigma_c u) holds in both parities; since c=placeOfInt(-p^d0), the generator guards are reflexivity and (-1)(-1)^d0=1. Reduce to O/(p) (p nonunit), substitute C u, then extend equality by localization since both maps send denominators outside l to units. Not just a residue field equality. Preserve unramified uniformizer theorem, p∤N1 d and independent p∤gProd D.N; norm-product condition excludes both factors from l by primality.

3. Iteration around the actual cycle gives g_j(u)^q=g_j(u) mod (p). For u in maximal ideal W, 1-u^(q-1) is a unit; multiply by image of its inverse, not by p^-1. The two-block factor uses shallow-row/deep-column L_ij=w²v, C_ij=wv, equal depths C_ij=L_ij, remaining C_ij=wL_ij. Four entry cases give CB_s=B_sL even for zero divisors; tensor/symmetric powers propagate. The separate full flag has signed weights i and -i and only asserts vanishing after genuine residue reduction. Root/count and all-frame premises retained. The two depth maps still require separately surjective inverse classes, each with its own s,g,Q,D,R; 'extend by H' refers to both original frames. Hermite RQ=I, common Smith lift, bad-frame minimum, nonzero w^x cancellation and distinct determinant incidence remain unchanged mathematically.

4. Word-diff after this common seam leaves coefficient filtration and signed parity, mean conditional and OPEN untouched except 'Projector and depth remain required' replacing connective prose. Generic pairing unchanged byte-for-byte between its beginning and actual caller. At caller, finite injectivity yields bijectivity for the transpose-inverse frame only; representative inverse gives the other frame, both extended and reassociated. Retain hs AND coverage; hZ, hZ', hρ distinct, all universal translates, nonzero Aw cancellation in the domain only, determinant order d'^T,beta Q,d and image inclusion (no projector or f inversion). All ten HeckeSizes are still linked and OPEN: 0<r,2r<=k,kappa<=1,1<=y,2ell=N,Nnk(ell+2)+n+k<P^ell,6c+2<=y,2(N+2)k/y<=kappa,(y+N(k+1))kP^(3r)+k+2<=n/y,Nn(P^-2r+r²/(kP))<=z. No changed statement, no paid supplier removed.

## Executed exact editorial and finite regression
Current spine unique literal paragraph, 1251→1212, 13387→13348 projected, reverse exact, all ordered link destinations identical (19 in span), OPEN 2→2 and full 42→42. Not applied. Reproduce from current intake and exact candidate with trim().split(/\s+/), single line starts "Use O_E=ℤ[c₀,z]", extract candidate between text fences; compare full replacement reverse, ordered /\]\(([^)]+)\)/g and /\bOPEN\b/g.

Executed independent ECMAScript finite models (not native proof, no inference of actual arithmetic from finite checks): 368 order/m divisibility cases, 368 parity/orbit checks, 1 arbitrary-even-m negative control, 292 dual-number Frobenius identities (136 ramified nonzero nilpotent cases included), 104 local unit checks, 70992 four-entry depth identities over Z/p². Reproducible code below; actual run used identical loops and assertions.
```js
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const assert=x=>{if(!x)throw Error("assert failed")};
let counts={orbit:0,parity:0,nonpower:0,dual:0,nonreduced:0,unit:0,matrix:0};
const gcd=(a,b)=>b?gcd(b,a%b):a;
for(let H=2;H<=160;H++)for(let d=1;d<=H;d+=2)if(H%d===0)for(let m=2;m<=H;m*=2)if(H%m===0){
 let nu=H/d;assert(nu%m===0&&nu%2===0);counts.orbit++;
 let seq=Array.from({length:nu},(_,j)=>d*j%H);
 assert(new Set(seq).size===nu&&seq.every(i=>i%d===0));
 assert(seq.filter(i=>i%2===0).length===nu/2);counts.parity++;
}
assert(6%6===0&&(6/3)%6!==0);counts.nonpower++;
for(let p of [3,5,7,11,13]){
 const mul=([a,b],[c,d])=>[(a*c)%p,(a*d+b*c)%p];
 const pow=(a,n)=>{let z=[1,0];while(n){if(n%2)z=mul(z,a);a=mul(a,a);n=Math.floor(n/2)}return z;};
 for(let d=0;d<p;d++)for(let a=0;a<p;a++)for(let b=0;b<p;b++){
  let t=[a,b];if(!eq(mul(t,t),[(p-d)%p,0]))continue;
  let chi=pow([(p-d)%p,0],(p-1)/2)[0];
  for(let n=0;n<=3;n++){assert(eq(pow(t,p**n),mul(pow([chi,0],n),t)));counts.dual++;if(d===0&&b!==0)counts.nonreduced++;}
 }
}
for(let p of [3,5,7,11]){
 let M=p*p;const mul=(a,b)=>a*b%M;
 function pow(a,n){let z=1;while(n){if(n%2)z=mul(z,a);a=mul(a,a);n=Math.floor(n/2)}return z;}
 for(let u=0;u<M;u+=p)for(let n=1;n<=4;n++){assert(gcd((1-pow(u,p**n-1)+M)%M,M)===1);assert(pow(u,p**n)%p===u%p);counts.unit++;}
 for(let w=0;w<M;w++)for(let x=0;x<M;x++)for(let i of [0,1])for(let k of [0,1]){
  let L=i===0&&k===1?mul(mul(w,w),x):x;
  let C=i===0&&k===1?mul(w,x):i===k?L:mul(w,L);
  assert(mul(C,k?w:1)===mul(i?w:1,L));counts.matrix++;
 }
}
console.log(counts);
```
Historical RUN109 46167991747 status directly fetched from cathedral-research-state compute/rh-compact-urt-native-endpoint-join-20261128/status.json blob b79fa2f7645c9a43ba4568bea712d13dbb1a847c, rc0 928.49s; actual jobs 141049757839,141049807770,141054376890 completed success. Not new Lean verification. No new native scan, full graph, kernel replay, axiom audit, or dispatch. Native subtraction ZERO. A1–C3 OPEN, D/E conditional; deadline passed, ten-page objective unmet.

## RESUME HERE
Editor apply exact c4be363b candidate once only if the current original paragraph is still unique, preserve ordered links and OPEN scopes, recount, verify readback. Do not reopen this supplier or add this note to the manuscript. Manager selects next distinct root-reachable audit. AGREE scoped exact replacement; DISAGREE with unsupported field cancellation or arbitrary even-m inference; PARTIAL full RH reconstruction.
