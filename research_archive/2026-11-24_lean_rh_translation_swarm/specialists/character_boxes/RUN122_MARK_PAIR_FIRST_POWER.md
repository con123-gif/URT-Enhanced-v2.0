# RUN122 — first-power residue criterion for ALL marked orientations
28 November 2026; PARTIAL, human derivation and exact finite-model checks executed, no new native replay. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. Credit Alpöge, Sernau, Claude and collaborators.

Preflight: current mission blob c894234c49cf82dac100631755fe71fc01127a7b, live spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e, five required URT files, AGENTS and relevant swarm/handoff/expansion instructions retrieved. RUN121 7e3f0b8c42333d0ca5eb012965857ee159454171 read. Latest peer commit titles checked (theta RUN116 cached spread replay, prime RUN115 collision witness, Galois RUN113 trace contraction); no claim of auditing their full proofs. Baseline 46167991747 jobs retrieved successful, six-root comparison blob 5bd15b64a5b166d36a60433f6058b9c767e68722 read: old endpoints absent but original A/B/C suppliers remain; human_assembly_verified=false. Joined baseline 46180107827 accepted in live spine; preserve both graphs.

## Source-linked common chart, closing a premise of RUN121

Native New/Columns/TwistedHeckeType.lean blob ccae44b8b21d1bface80bc3c8b10370a48c8ea48, Columns.hasType_markOperator, lines 160–221. The proof already constructs class representatives rho integral above p, epsilon = freeLevelEquiv using classAut_columnLevel_eq_bot, and f = epsilon.symm composed with pointwise inclusion embValRing -> C. Its le_antisymm proof identifies range(f) with D.integralColumns using weylGauge_le_one_iff, class-rep evaluation and level invariance. The map f is injective (pointwise subtype inclusion and epsilon are injective). Thus this is the existing finite coordinate chart for the integral module, not an assumed discretely valued or Noetherian lattice. The finite class and coefficient index sets and the original finrank_levelSpace_smoothFormRep count give a free O=embValRing module of rank dim_C Column. The choice of class representatives is for p and columnLevel, not a marking; use the SAME rho for both operators. This is extraction of an existing proof-body construction, not a native exported free-module theorem. Replay the exact chart extraction before using it as a new native dependency.

Native New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a lines 106–111 defines A=p^{markExponent(l)} T_l and B=p^{markExponent(star l)} T_star l. Both preserve M by New/Columns/MarkedPrimeType.lean 5433d457d06b8f0e209209be1407fe1971ef86f8 lines 15–18. Lib/Weil/Unramified/SphericalHecke.lean 37493fc793c98f8e31d1d2e101e77a4ac2a4023b lines 91–99 provides their commutation on column-level invariants via maxCompactAt_le_columnLevel. New/Exchange/CrudeModularData.lean 2be49b2690280e070d21691f8a569fc81e113b2c lines 85–98 gives integralColumns, full-mark cover and markExponent. LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547 lines 230–240 and 252–307 are actual index and output-integrality consumers. Keep D, p, embedding, beta, twists, normalization and short rows fixed.

## Exact first-power reduction, including arbitrary modules

Let A,B be commuting endomorphisms of an R-module M, R commutative, m>=1 and c in R. Then

 A^m M + B^m M + c M = M  iff  A M + B M + c M = M.

Proof: reverse implication from powered sum to first sum is containment. For the other, set Q=M/(A^m M+B^m M+cM). All three summands are preserved by A and B, by commutation and R-linearity. The induced maps a,b on Q satisfy a^m=b^m=0 and aQ+bQ=Q. Iterate the latter equality 2m-1 times, distributing images over sums. Each word of length 2m-1 can be reordered as a^i b^j with i+j=2m-1; one exponent is >=m, hence every word annihilates Q. Thus Q=0. This argument does not need finite generation, valuation, or division by binomial coefficients. An equivalent constructive proof repeatedly writes x=Ay+Bz (mod cM), moves A through B, and substitutes until both powers reach m. No enumeration is needed in the mathematical proof.

For actual c=p^J, J>0, once the native finite coordinate chart above is extracted, Nakayama over the local ring O applies even if its valuation is nondiscrete: N=M/(AM+BM+p^JM) is finitely generated; p belongs to the maximal ideal mathfrak m, so N/mathfrak m N=0 iff N=0. Therefore the exact RUN121 all-orientation zero-index criterion reduces to

  S_all=M iff for EVERY marked conjugate pair l, rank_k [ Abar_l | Bbar_l ] = d,

where k=O/mathfrak m, d=dim_C Column and the matrices are the original scaled operators in the SAME integral coordinate chart, reduced only AFTER normalization. For J=0 the scalar already gives M. No powering by the large chain length m or enumeration of orientations is necessary for this yes/no question. This does not imply the rank condition holds for any actual marked pair; the native theorem gives an upper index bound, not full residue rank. Do not replace reduction modulo mathfrak m by mod p in the nondiscrete ring without justification.

## Further equivalent pencil test and fallback
Over any field k, commuting d-by-d matrices Abar,Bbar have joint image full iff det(Abar+t Bbar) is a nonzero polynomial in k[t]. To prove, split into ker(Abar^d) and im(Abar^d) by Fitting decomposition. Bbar preserves both. On the image summand Abar is invertible, so the determinant polynomial has nonzero constant term. On the kernel summand Abar is nilpotent; joint surjectivity there implies Bbar surjective by the preceding substitution argument (use Abar^d=0), so its determinant polynomial has nonzero top-degree coefficient. Their product is nonzero. Conversely, a proper joint image remains proper after extending scalars to k(t), so the pencil determinant is zero. This is a polynomial criterion, not an assertion that t=1 or any fixed residue t works. If a field contains >d distinct elements, one of any d+1 distinct scalar tests suffices. Direct joint rank is normally cheaper, so prefer it over pencil evaluation.

If a pair fails the zero-index test, do NOT discard the powered mixed image or infer its positive valuation budget from residue rank alone. The dual of its residue quotient has dimension dim(ker((Abar^T)^m) intersect ker((Bbar^T)^m)); each kernel stabilizes by exponent d. Thus min(m,d) suffices for computing that residue deficiency, even though it does not give a full valuation index. Exact powered mixed minors or the previous native weighted bound remain available. Noncommuting counterexample: A sends e2 to e1 and B sends e1 to e2; their images sum to M but both squares vanish. Also A=B=I in characteristic 2 illustrates cancellation at t=1.

Adaptive branch decision: start from RUN121 orientation sum, first test common quotient rather than enumerate. First-power proof removes the exponentiation obligation; chart extraction reduces it further to joint residue rank. Pencil provides an alternative equivalent state, not a second premise. When joint rank is deficient, backtrack to the positive-index branch and reuse prior weighted and mixed-minor evidence. The local equivalences share the same chart and parameters; neither proof body has been integrated. No O(N) general discovery claim, nor O(d) matrix-rank claim. No native Lean or rh_scan/prune/reduce/auto/frontier executed this run. No deep dependency retired.

## Executed exact finite regression (connector JavaScript)
Exhaustive commuting 2x2 matrices over F2,F3,Z/4,F5, not actual Hecke matrices. Tested first-power vs m=2,3,7 full image; polynomial coefficients over fields; stabilized dimension for m>=2; noncommuting negative controls. 26,058 commuting pairs, 78,174 power checks (19,200 over Z/4), 19,658 pencil and 19,658 stabilization checks, 1,880 strict image-size drops at m=2 (shows positive index need not be invariant), 23,052 full-image pairs, four negative controls, zero mismatches. Exact integer modular arithmetic. Reproducible script:

```javascript
const I=[1,0,0,1];
let pairs=0,powerChecks=0,stableChecks=0,pencils=0,drop=0,full=0,modularChecks=0;
for(const q of [2,3,4,5]){
  const mod=x=>((x%q)+q)%q;
  const mul=(a,b)=>[mod(a[0]*b[0]+a[1]*b[2]),mod(a[0]*b[1]+a[1]*b[3]),mod(a[2]*b[0]+a[3]*b[2]),mod(a[2]*b[1]+a[3]*b[3])];
  const eq=(a,b)=>a.every((x,i)=>x===b[i]);
  const mats=Array.from({length:q**4},(_,n)=>Array.from({length:4},(_,i)=>Math.floor(n/q**i)%q));
  const pow=(a,n)=>{let r=I;while(n-- >0)r=mul(r,a);return r};
  const image=a=>{const r=new Set;for(let x=0;x<q;x++)for(let y=0;y<q;y++)r.add(mod(a[0]*x+a[1]*y)+q*mod(a[2]*x+a[3]*y));return r};
  const sum=(a,b)=>{const s=new Set;for(const x of a)for(const y of b)s.add(mod(x%q+y%q)+q*mod(Math.floor(x/q)+Math.floor(y/q)));return s};
  const size=(a,b)=>sum(image(a),image(b)).size;
  const det=a=>mod(a[0]*a[3]-a[1]*a[2]);
  for(const a of mats)for(const b of mats){
    if(!eq(mul(a,b),mul(b,a)))continue;
    pairs++;const s=size(a,b); if(s===q*q)full++;
    for(const m of [2,3,7]){
      const t=size(pow(a,m),pow(b,m));
      if((s===q*q)!==(t===q*q))throw Error('power criterion');
      if(t>s)throw Error('image monotonicity');
      if(m===2&&t<s)drop++;
      powerChecks++;
      if(q===4)modularChecks++;
    }
    if(q!==4){
      if(size(pow(a,2),pow(b,2))!==size(pow(a,7),pow(b,7)))throw Error('Fitting stabilization');
      stableChecks++;
      const c=[det(a),mod(a[0]*b[3]+b[0]*a[3]-a[1]*b[2]-b[1]*a[2]),det(b)];
      if(c.some(x=>x!==0)!==(s===q*q))throw Error('pencil criterion');
      pencils++;
    }
  }
  const a=[0,1,0,0],b=[0,0,1,0];
  if(size(a,b)!==q*q||size(pow(a,2),pow(b,2))!==1)throw Error('noncommuting negative control');
}
console.log({pairs,powerChecks,stableChecks,pencils,drop,full,modularChecks,noncommutingControls:4});
```

RESUME HERE: extract the common integral coordinate equivalence from Columns.hasType_markOperator (same rho), and derive the actual joint residue image from the two conjugate twisted Hecke matrices via their explicit sum formula in that proof. Determine full rank or an actual rank obstruction before attempting any terminal replacement. Keep RUN121 span certificate and current native index supplier live until original-statement and constructor-inclusive root audits pass.
HANDOFF TO: theta, prime, integration. No new native proof, no actual RH root closed.
