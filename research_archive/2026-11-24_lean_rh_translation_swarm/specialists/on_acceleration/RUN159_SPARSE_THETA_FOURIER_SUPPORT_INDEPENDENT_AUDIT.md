# RUN159 — C2 finite Fourier projector and separated support, independent audit
30 November 2026. Scope: manager board 20:12, blob ab28c0fdbe643232e1635ff1853e01716bbc14b3; exact receiver New/Rows/SparseThetaSum.lean:140–171, NaturalFormNear.lean:110–141. Credit Alpöge, Sernau, Anthropic collaborators and Claude. No native replay, no source deletion, no independent RH claim.

## Source-matched compact receiver replacement (human, conditional on original suppliers)

Use compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src. Let R=𝔪.ResRing, T0=Mat_(n×n')(R), H=Hom(S,T), p=G.onHom(g,h), L=H.move(p), v=polyVector(Q), Ω=realPairWeil(γ,γ')(u,u'). Define χ_t(A)=ψ(tr(A t)) using the native primitive additive ψ. Set K_t(g,h)=modKernel(S,T,a,b,𝔪,χ_t,Q)(g,h) and Ψ=|T0|^-1 Σ_t conjugate(K_t(g,h)) χ_t. This is one fixed Ψ for all u,u' at the chosen g,h, not a datum reselected at every real translate.

By bilinearity of the theta kernel, the translated kernel for Ψ equals the normalized sum of K_t(g(u,1),h(u',1)) conjugate(K_t(g,h)). PairReal:97–99 moves the real pair action to Ωv; the unit-modulus pairChar(g,h) cancels with its conjugate. Apply PairDefs:224–225 to f=ω(p)modDatum(χ_t,Ωv), f'=ω(p)modDatum(χ_t,v), then move ω(p) across the pairing (Projections:142–143) and use its Heisenberg covariance. The resulting term indexed by rational y is dataInner_traceChar (SparseThetaSum:118–128) at z=L.vecAtPoint(y), NOT at the unmoved frame. Put X(y)=realCoord(z), r_i=α^-1 z_(i,f). The finite factor is vacuumFn((0,z_f)) times the mean of liftFn(χ_t)(r). The vacuum is zero unless ALL r_i are integral, including places away from 𝔪. Under this guard reduction of idem(𝔪.places)r_i equals reduction(r_i) by NameModulus:115–116. For A=vecToMat(red r), the exact finite average is
    |T0|^-1 Σ_t ψ(tr(A t)) = 1_(A=0).
For A≠0 choose a nonzero entry; primitivity of ψ implies the corresponding nonzero ideal is not contained in its kernel, so a translation of the dual coordinate multiplies the sum by a nontrivial phase, forcing zero. No inverse of an entry or residue-field assumption. The finite sum of HasSum identities justifies termwise projection, without an unproved rearrangement of infinite sums.

Thus the y=0 term is exactly realInner(v,Ωv) (finite phase and normalized projection both 1); every remaining nonzero summand is supported on c y∈L.baseLattice. Indeed for every coordinate red(r_i)=0 and hc gives c α r_i=c z_(i,f) integral. The cutoff is an inclusion, not an equality of supports; the residual finite phase can be nontrivial but has norm ≤1. Define U={y≠0:c y∈L.baseLattice}. With λ=L.firstMinimum>0, |Φ_w(c)|/sqrt(2π Im Φ_w(j))≤λ/m by hm. Hence λ≤||archCoords_L(c y)||≤(λ/m)||X(y)||, so ||X(y)||≥m on U. Differences y−y' of distinct elements satisfy the same condition since baseLattice is an additive subgroup and c≠0. The dimension of the complex coordinate space is k=|InfinitePlace E×n'×n|<q, hence its real dimension 2k obeys 2k+2≤2q. Packing:141–146 gives summability and Σ_U||X||^-2q≤(5/m)^(2q). Use the original FockCoeffDecay:13–16 with A=d+q and n=q (A>0), and the unit determinant phase in realPairWeil. Since k+2q≤3q, ||pairHomInf(u,u')||≤maxOpNorm(u)maxOpNorm(u'), each norm ≥1, and Re realInner(v,v)≤||realInner(v,v)||, we obtain exactly
    |K_Ψ(g(u,1),h(u',1))−realInner(v,Ωv)|
      ≤ (100(d+2q)/m²)^q ||realInner(v,v)|| maxOpNorm(u)^3q maxOpNorm(u')^3q.
The factor 100 is 4·25; no squaring of the theta value, no loss of a dimension or missing zero subtraction.

At NaturalFormNear:110–141 keep its actual S=D.spaceW j and T=(standard negative ⊕ standard positive) composite, g selected for the row, h from the fixed carrier point, c=N₁/(πGBar)^2, q=2 nStar D and m=D.b^7 D.x. Preserve c≠0, the original conductor/different and both depth frames, hom transference and separate modulus proof :132–135 (principal ideal, reduction_eq_zero_iff, P.N₁_mul_α_mem). RUN158 already paid the scale calculation at :136–141; do not repeat it. Fourier inversion for the subsequent row expansion :116–118 is separate from the projector; leave that receiver intact. This is an independent acceptance of this local projection/support/packing junction with original theta, Fock decay, packing, modulus and transference suppliers, not a proof of those suppliers. No new Lean replacement is proposed because the existing 32-line receiver is already tightly integrated and no smaller checked body has been established.

## Adaptive route decisions
Start with normalized coefficient identity; reject dropping conjugation or swapping the moving frame. This makes phase cancellation available and changes the next obligation to support. Reject using only integrality at modulus places; the vacuum supplies global integrality, then idempotent invariance permits hc, merging the support into the existing c-scaled lattice. After this merge use one difference bound for both separation and distance from zero. No renewed Hom-lattice computation, no graph rescan, no deletion or generic O(N) proof-search claim. Shared live frontier now excludes this local human audit but retains the original native supplier and its dependencies. Editor may replace existing sparse-theta wording if net shorter; do not add a parallel section or claim the whole C2 closed.

## Exact source anchors read at compact pin
- SparseThetaSum 7c3ab33ebfb2e34b81e79db63a2decc029146d53 :118–171.
- NaturalFormNear 2393479c4efe2c146f1251298992c00021cba4c8 :110–146.
- Lib/Weil/GaussSum/LocalHomUnit.lean bee7de70e18e0ad7658f38984b4ff83e0ad1eb33 :48–51.
- Lib/Weil/MixedModel/NameModulus.lean f382771e76b0624e7b10d523ce9d854737be00ec :57–71,111–116.
- Lib/Weil/Construction/PairDefs.lean 8a5eaed1249fcc1c482e3af4f15373682fa34af1 :31–40,224–225,294–301.
- Lib/Weil/Construction/AdelicHeisenberg.lean 6d56fe0aa1762a56778d40f9086f69e721f91b14 :14–16.
- Lib/Weil/Construction/Projections.lean 7a187f8be18a00b889082b56818393f20a7f88e4 :142–143.
- Lib/Adelic/Unitary/SpaceDefs.lean d1a1e309a47cc3184b7a8697544f5ac4b38c50bd :297–303.
- Lib/Adelic/QuotientMeasure/Packing.lean 498aaa596eb8176d0ee865c61f94e8391a478f7a :141–146.
- New/Weil/FockCoeffDecay.lean c0227b0795c824d1cbfe815bb33e30f153defba5 :13–16.
- Lib/Weil/DualPair/PairReal.lean b45749d2e304ca38912dba6379ab5284468e8f77 :28–37,97–99.

Direct jobs API this run: 46167991747,46232195227,46292558378,46437806433 each 3 completed success (12/12 historical wrapper jobs; not new compilation). Current editor spine blob 40ec141a9c75c033536da22911496fbd237f2bf1, direct whitespace count 10418. No new native replay. No verified net source compression.

## Executed finite regression (exact integer exponents, not a substitute for the proof)
{"checks":595,"pairs":84869,"negativeControls":3}. Histogram of dot-product exponents over Z/N for flattened rectangular matrices (including nonfields), compared with exact subgroup multiplicities; cyclic root sum evaluated symbolically by full subgroup. Three elementary negative-control observations illustrate necessary guards; these are not exhaustive adelic tests. Reproduce the loop with Node after extracting the fenced block.
```js
const gcd=(a,b)=>b?gcd(b,a%b):a;
const vec=(i,n,k)=>Array.from({length:k},()=>{let d=i%n;i=Math.floor(i/n);return d});
let checks=0,pairs=0;
for(const n of [2,3,4,6,8,9]) for(const k of [1,2,...(n<=4?[4]:[])]) {
  const N=n**k;
  for(let x=0;x<N;x++){
    const a=vec(x,n,k), hist=Array(n).fill(0);
    const g=a.reduce((d,z)=>gcd(d,z),n);
    for(let t=0;t<N;t++){
      const b=vec(t,n,k);
      hist[a.reduce((s,z,i)=>s+z*b[i],0)%n]++; pairs++;
    }
    for(let j=0;j<n;j++) if(hist[j] !== (j%g===0?N*g/n:0)) throw Error("hist");
    // For g<n the occupied exponents are a full cyclic subgroup of size n/g>1,
    // whose primitive root sum is zero. For g=n all phases equal 1.
    if((g===n)!==(x===0)) throw Error("projection");
    checks++;
  }
}
const neg=[
  // Nonprimitive character on Z/4: psi(x)=(-1)^x, nonzero x=2 survives.
  [0,1,2,3].every(t=>(2*2*t)%4===0),
  // 2/3 is zero modulo 2, but is not integral at 3 (vacuum kills it).
  2%2===0 && 2%3!==0,
  // The conjugate is essential: conj(i)*i=1, i*i=-1.
  1!==-1
];
if(!neg.every(Boolean)) throw Error("negative control");
console.log(JSON.stringify({checks,pairs,negativeControls:neg.length}));
```

## RESUME HERE
Manager/editor: accept the projection/support junction at SparseThetaSum:140–171 under its original suppliers; next audit the distinct finite Fourier inversion/row expansion at NaturalFormNear:116–123 and 142–146, if still assigned and not already accepted. No new native dispatch, no independent full graph rescan, preserve baseline and ledger.