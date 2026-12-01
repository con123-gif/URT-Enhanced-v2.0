# RUN167 — one covolume-one unfolding, two counting receivers
1 December 2026, O(N) acceleration. Human source-matched derivation; independent review pending. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. No native replacement or RH closure.

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint/lightning blobs 1bcc460bf4a9049ab7897dba26b610ab463236ec and c894234c49cf82dac100631755fe71fc01127a7b; board 92229208b3f5e82f3462fc7d7c0cd9bb76f17f70, ledger 434b22303a08cc9421650619671fea274f28a9a1, spine e21c3c8db51e9ef46ef717c689ca592e5404724d (13,539 words per editor). Protocol, queue, expansion, AGENTS, five lightning checkpoints and RUN166 consulted. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

## Common input
E CM, f=numInfPlaces(E)>0, d=card n, r=rootDiscr(E)>0, A its adeles, L=diagonal E^n in A^n. Retain native product Haar μ, complex Lebesgue measure at infinity, volÔ=(2/r)^f, discrete compact rational quotient A^n/L of covolume one, and compact cover F with F+L=A^n (RationalPoints:32–39,79–112,156–158). The quotient measure ν is probability. For y∈GL_n(A), μ(yS)=|det y|_A μ(S) (AdelicModulus:73–82); the pushforward by y^-1 is |det y| times μ, not its reciprocal. For measurable S, nonnegative unfolding gives
    |det y|_A μ(S) = ∫_(A^n/L) N_y,S(x) dν(x),
    N_y,S(x)=#{ξ∈E^n : y^-1(ξ_A+x)∈S}.
Integrate over a measurable fundamental domain and sum its lattice translates, which partition the ambient space; invertible change of variables gives μ(yS). Counts descend by reindexing; native qms on ambient group uses its cutoff and gives the same invariant integral. No unitary quotient finite-volume assumption. Relatively compact S gives finite counts since L is discrete closed. Actual MinkowskiSecond:25–32.

## Assigned first Minkowski:34–51
Take S=( {z: |z_w|<1/2 for all infinite w} × Ô )^n and W_0 with strict unit discs instead. S−S⊆W_0 by triangle inequality and additive integrality. For every nonempty fiber fix ξ_0 in it; ξ↦ξ−ξ_0 injects into the rational W_0 count M for y. Empty fibers also satisfy N≤M. M is finite and contains zero. Thus
    |det y| μ(S) ≤ M,
    μ(S)=((π/4)^f (2/r)^f)^d=(π/(2r))^(fd).
Consequently |det y|≤(2r/π)^(fd) M≤(2r)^(fd) M, the exact native weaker constant. Rank zero: empty vector singleton, determinant and measures one, M=1, strict trigger false. If |det y|>(2r)^(fd), then M>1, giving a nonzero vector. Pays rank-d and rank-one RUN166 calls and Defs:110–112 multiplicity denominator. Preserve RUN166's other premises and independent audit.

## Same unfolding at dyadic count:201–214
For compact B⊂A^n and z∈Z^n write z⁺_i=max(z_i,0), D_z=diag(t^z_i), t=2 at infinity and 1 finite. Let W=(closed unit discs × Ô)^n and H=WB+WF (coordinatewise multiplication); compact H has finite mass uniform in z. Suppose j:S₀→E^n injective, D_z^-1 j(a)_A∈B. For each x choose η∈E^n with η_A+x∈F. Then
    D_z⁺^-1(j(a)_A+η_A+x)
       =D_(z−z⁺)(D_z^-1 j(a)_A)+D_(-z⁺)(η_A+x)∈H.
Both diagonal multipliers belong to W as coordinate vectors, including negative z_i; both equal one at finite places. The injection a↦j(a)+η maps into the H-fiber for y=D_z⁺. Every fiber count ≥#S₀. Unfold to obtain
    #S₀ ≤ |det D_z⁺| μ(H)=μ(H)·2^(2f Σ_i max(z_i,0)).
No measurable choice of η(x) or j needed: only the compact H count is integrated. Extended nonnegative inequality covers infinite S₀ (which is thereby excluded). Rank zero follows from injection into a singleton. This pays the exact uniform dyadic count used at Defs:48–58 and 79–82, not the separate Hermitian encoding, Gram constraints, Weyl sum or summability.

## In-place editor delta
Before RUN166 compact basis and Defs dyadic count, use: “With μ(Ô)=(2/rd)^f and additive rational quotient of mass one, unfolding gives |det y|μ(S)=E_x N_y,S(x). For the half-unit box, each nonempty fiber injects by subtraction into the rational unit-box count M, giving |det y|≤(2rd/π)^(fn)M≤(2rd)^(fn)M; the strict threshold yields a nonzero vector. Rank zero trivial. For compact B and cover F put H=WB+WF, W the closed unit box; representative correction injects into each D_z⁺ H-fiber, giving count ≤μ(H)2^(2fΣ z_i⁺). [Exact proof].” Retain the normalization, rational lattice and modulus inputs and separate unpaid analytical suppliers. Gap payment, not compression.

## Adaptive route and evidence
Rejected extracting a nonzero vector from average without the difference injection and zero count; rejected normalizing finite integral adeles to mass one and reversing modulus. Recomputed after half-box volume; same orbit identity pays dyadic counting with opposite fiber inequality. Negative z requires z⁺ to keep the correction bounded. No repeat minimal-sum/chart derivation. No graph changes, new rh_scan/prune/reduce/auto/frontier, native Lean replay, CI dispatch or verified deletion. No O(N) general proof-discovery claim.

Authenticated source blobs, 22 executed literal source assertions:
- Lib/Adelic/Reduction/MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e (9 assertions)
- Lib/Adelic/Adeles/RationalPoints.lean aebdd974ccdf94b1d9b9ea4ead153261ee1717cd (5 assertions)
- Lib/Adelic/Adeles/AdelicModulus.lean e70c2615d159aa498d1ebd94ededf33291879a53 (2 assertions)
- Lib/Adelic/Reduction/MahlerForms.lean e9813ececc420c3d83b2dce1f134a2eb8020b124 (2 assertions)
- Lib/Adelic/Reduction/Defs.lean efa24ee790c5ecc4189cecf94d8f9a165005adb5 (4 assertions)
Historical baseline 46167991747 queried: jobs 141049757839, 141049807770, 141054376890 all success. No fresh replay. Native subtraction zero per board; A1–C3 OPEN, D/E conditional; ten-page objective unmet; no spine edit.

Executed finite additive regression, not analytic or kernel verification: 7306 averaging, 19948 nonempty difference injections, 31070 translated-cover injections. Reproduce with Node:
```js
const regression=()=>{
 let averaging=0,difference=0,translation=0;
 for(let N=1;N<=10;N++)for(let m=1;m<=N;m++)if(N%m===0){
  const mod=x=>(x%N+N)%N, L=Array.from({length:N/m},(_,i)=>i*m);
  for(let mask=0;mask<2**N;mask++){
   const S=Array.from({length:N},(_,i)=>i).filter(i=>mask>>i&1), D=new Set(S.flatMap(a=>S.map(b=>mod(a-b))));
   let total=0;
   for(let x=0;x<m;x++){
    const F=L.filter(a=>S.includes(mod(a+x)));total+=F.length;
    if(F.length){const image=new Set(F.map(a=>mod(a-F[0])));if(image.size!==F.length||[...image].some(a=>!L.includes(a)||!D.has(a)))throw Error("difference injection");difference++;}
    const T=new Set(S.filter(a=>a%m===0).map(a=>mod(a+x)));const H=new Set(S.filter(a=>a%m===0).flatMap(a=>Array.from({length:m},(_,v)=>mod(a+v))));
    if(T.size!==S.filter(a=>a%m===0).length||[...T].some(a=>!H.has(a)))throw Error("cover translation");translation++;
   }
   if(total!==S.length||total>m*L.filter(a=>D.has(a)).length)throw Error("averaging");averaging++;
  }
 }
 return {averaging,difference,translation};
};
const expected={"averaging":7306,"difference":19948,"translation":31070};
const actual=regression();if(JSON.stringify(actual)!==JSON.stringify(expected))throw Error("coverage");console.log(actual);
```

RESUME HERE: independent audit of both opposite fiber inequalities at MinkowskiSecond:25–51,201–214, including normalization and positive part; then if unassigned combine dyadic receiver with Hermitian encoding at Defs:48–58. HANDOFF manager/editor and positivity audit; in-place merge only after review of RUN166 and RUN167, retain native graph.
