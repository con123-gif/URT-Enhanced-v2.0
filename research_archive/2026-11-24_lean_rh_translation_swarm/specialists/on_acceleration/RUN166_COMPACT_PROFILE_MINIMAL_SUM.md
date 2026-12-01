# RUN166 — compact profile bases from one minimal-sum descent
1 December 2026, O(N) acceleration lane. Human derivation conditional on the precise adelic first Minkowski theorem and rational lattice primitives below; independent audit pending. No native Lean replay or global source retirement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude for the original argument.

## Actual receiver and scope
Manager board blob 5cf4496f18d454d15f8227a0d6b381f5ec8aeb88 assigns MahlerForms:54–61, MinkowskiSecond:138–140, Defs:73–131; read mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine 6b2f8a237230d378048e0f0eed81112e3ed0fc51, ledger fe369c75846b32fff443c9227a1b901f05e41b20 and five URT checkpoints. Follow RUN165 without repeating quotient unfolding. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Let E be the same CM number field, f=numInfPlaces(E)>0, n the finite matrix rank, r=rootDiscr(E)>0, t the idele 2 at infinity and 1 at finite places, b=2^(2f), D_z=diag(t^z_i), y any adelic GL_n element. Set H=(8fn r)^(fn), K=max(H,1). At n=0 use the empty basis, H=1 (zero exponent), c=0. For n>0 write S=Σ z_i. Native MinkowskiSecond:161–190 supplies a rational invertible matrix Y (transpose of the row-indexed witnesses) with columns v_i of y^(-1)Y_A integral at finite places, combined Euclidean archimedean norm <=2^z_i, and |det y|_A b^S<=H. Here and below A denotes rational-to-adelic embedding, not complex conjugation.

## 1. Pay the second-theorem receiver by a minimal-sum descent
Retain as a precise classical input the first Minkowski statement at MinkowskiSecond:35–49: for any h∈GL_n(A_E), if |det h|_A>(2r)^(fn), then some nonzero a∈E^n has h^(-1)a_A integral at finite places and every infinite coordinate of modulus <1. The rank-one case is reused below. Also retain rational points form a discrete covolume-one additive lattice (the pinned normalization), finite-adelic denominator clearing, product formula, and ordinary finite-dimensional unitary triangularization. No RH premise.

At least one feasible (Y,z) exists: clear the finitely many finite-adelic denominators of the entries of y^(-1) by a positive rational integer N, take Y=NI and choose integer dyadic upper bounds for its column norms. For every feasible pair put B=y^(-1)Y_A and U=B D_z^(-1). Each column of U at every infinite place has Euclidean norm <=1, so Hadamard gives |det U_w|<=1. At finite places U is integral, so each local determinant norm <=1. By product formula,
    |det U|_A = (|det y|_A b^S)^(-1) <= 1.
Consequently S is bounded below for fixed y; take a feasible pair of minimum integer S. This avoids using the desired second-theorem bound for existence of the minimum.

At each infinite place w, choose a unitary Q_w adapted to the increasing filtration spanned by columns of B_w whose z_i<=k. Assign orthonormal coordinates to the same index blocks. The matrix T_w=Q_w^* B_w has (i,j) entry zero when z_i>z_j. Set C=2 sqrt(fn). Form h with finite component B_f^(-1) and infinite component (C T_w)^(-1), then multiply on the right by D_z. Thus
    |det h|_A = |det y|_A b^S / (4fn)^(fn).
If |det y|_A b^S>H, first Minkowski applies exactly because H/(4fn)^(fn)=(2r)^(fn). Obtain nonzero a∈E^n with B_f a integral and |(T_w a)_i|<2^z_i/C at every w,i. Pick j in support(a) maximizing z_j. Adapted filtration gives (T_w a)_i=0 whenever z_i>z_j. Therefore
    Σ_(w,i) |(B_w a)_i|² = Σ_(w,i) |(T_w a)_i|² <= fn·2^(2z_j)/C² = 2^(2(z_j−1)).
Replace column j of Y by Ya. Its determinant equals a_j det Y ≠0, its finite coordinates are integral, its combined archimedean length <=2^(z_j−1), and all other columns are unchanged. Replace z_j by z_j−1: contradict minimum S. Hence |det y|_A b^S<=H. This uses the same orientation and constant as the pinned proof, without a new normal-form theorem. Ties in z and negative profiles are permitted.

## 2. Pay uniform GL compactness, not merely bounded matrices
Let P be the compact set of adelic matrices with each entry in (closed infinite unit ball) × O_hat. The normalized U above belongs to P. Product formula and the bound just derived give the single joint receiver
    U = y^(-1)Y_A D_z^(-1) ∈ P,   |det U|_A = (|det y|_A b^S)^(-1) >= K^(-1).
This proves membership in M={A∈GL_n(A_E): A∈P, |det A|_A>=K^(-1)}, independent of y. To see compactness in GL rather than just matrix space, for a general compact P and c0>0 let N∈N satisfy c0 b^N>(2r)^f. For any A∈M with determinant module>=c0 apply the rank-one first Minkowski theorem to det(A)t^N. There is ξ∈E^× with u=ξ_A/(det(A)t^N) in the compact unit box W. Hence ξ_A∈ t^N det(P)W, a compact set intersecting the discrete closed rational lattice in a finite set. Then det(A)^(-1)=t^N u ξ_A^(-1) belongs to a fixed compact finite union. Multiplying by adj(A) puts A^(-1) in another compact set. The pairs (A,A^(-1)) satisfying both inverse identities form a closed subset of the product of those compacts; the extra closed determinant-module bound is retained (module continuous on GL). This proves M compact by the usual inverse-pair topology. A determinant lower bound alone without compact forward matrices, or compact forward matrices alone, would not suffice.

If |det y|_A>=1 then b^S<=K, hence S<=floor(log_b K), an integer uniform in y. At Defs:73–131 take the SAME moving y=(V.move g).x=xg; ideleAbs_det_x applies to V.move g itself, hence |det y|_A=1. No boundedness of g, fixed y, positivity of each z_i or finite quotient volume assumed. This supplies exists_isCompact_profileBases at its actual caller; RUN165 chart proof can reuse the same M.

## 3. Editor in-place delta and remaining work
Replace the phrase “compact normal forms, Weyl, Minkowski and quotient charts OPEN” only in the C_N compact-profile seam (after separately accepted RUN165 chart audit), not every unrelated compact normal-form use, with:
“Adelic first Minkowski, in the pinned covolume-one normalization, gives the reduced basis by minimizing Σz_i and lowering a maximal-support column using unitary triangularization (factor 2√(fn)). For y=xg and U=y⁻¹Y_A D_z⁻¹ the compact unit-box condition and |det U|=(|det y|·2^(2fΣz_i))⁻¹≥1/K yield one uniform compact GL set (rank-one Minkowski bounds its inverses), and Σz_i≤floor(log_(2^(2f))K), K=max(1,(8fn·rd)^(fn)). [Exact proof].”
Keep first Minkowski and its normalization explicitly cited with exact hypotheses, compact normal forms beyond this receiver, Weyl, summability majorants and signed Siegel–Weil equality separate; do not promote C2 closure. Do not append an alternate full proof. Local classical reconstruction, no native compression claim.

## 4. Adaptive route and actual evidence
Rejected trying to bound every z_i independently: native contract only bounds sum and individual coordinates may be negative. Rejected treating entrywise compact matrix set as compact GL: inversion may diverge (diag(1/m,1) at the real place). Recomputed after determinant identity: one shared product-formula receiver provides inverse lower bound and profile sum; reused the rank-one first Minkowski theorem instead of adding a new topology primitive. The adapted flag closes the second-Minkowski step with original constant; choose maximal support, not an arbitrary column. No rh_scan/rh_prune/rh_reduce/rh_auto/native engine or whole graph execution in this run; manager explicitly prohibits duplicate builds. No general O(N) proof-discovery claim.

Direct pinned source fetches and 17 literal assertions executed, not kernel tests:
- Lib/Adelic/Reduction/MahlerForms.lean e9813ececc420c3d83b2dce1f134a2eb8020b124 (25–39,54–61).
- Lib/Adelic/Reduction/MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e (35–49,138–140,146–190).
- Lib/Adelic/Reduction/Defs.lean efa24ee790c5ecc4189cecf94d8f9a165005adb5 (65–131).
- Lib/Adelic/Witt/SpaceOperations.lean 42d0ff55145da26c116891f9822c3a3dfddec57a (224–225).
Baseline run 46167991747 actual job list: pick 141049757839, run 141049807770, record 141054376890 all success, historical not new replay. Latest directly fetched spine 13123 whitespace words (trimmed), ledger 18454; no new edit by this lane. Last manager matched native 76149 / 76144 source lines, no verified net native subtraction. A1–C3 OPEN, D/E conditional, independent ten-page assembly OPEN.

Finite regression executed in JS: 3250 exact filtration/support tests, 3250 replacement determinant tests, 210 integer constant checks, 1160 negative controls for arbitrary first-support choice. These are finite integer examples, not validation of analytic topology, adelic Minkowski or Lean. Reproduce using Node:
```js
const vals=[-2,-1,0,1,2],cs=[-1,0,1]; let support=0,replace=0,scale=0,bad=0;
const det=M=>M.length===0?1:M[0].reduce((a,v,j)=>a+(-1)**j*v*det(M.slice(1).map(r=>r.filter((_,i)=>i!==j))),0);
const Y=[[1,2,0],[0,1,1],[0,0,1]];
for(const a of vals)for(const b of vals)for(const d of vals){
 const x=[a,b,d], B=x.map((u,i)=>x.map((v,j)=>i===j?1:u<v?i+j+1:0));
 if(det(B)!==1)throw Error("adapted filtration");
 for(const r of cs)for(const s of cs)for(const t of cs){
  const c=[r,s,t]; if(c.every(z=>z===0))continue;
  const j=c.map((z,i)=>i).filter(i=>c[i]!==0).reduce((i,k)=>x[i]>=x[k]?i:k);
  const bc=B.map(row=>row.reduce((a,z,k)=>a+z*c[k],0));
  if(bc.some((z,i)=>x[i]>x[j]&&z!==0))throw Error("support");
  support++;
  const Z=Y.map(row=>row.map((z,k)=>k===j?row.reduce((a,v,l)=>a+v*c[l],0):z));
  if(det(Z)!==c[j]*det(Y))throw Error("column replacement");
  replace++;
  const wrong=c.findIndex(z=>z!==0);
  if(x[wrong]<x[j]&&bc.some((z,i)=>x[i]>x[wrong]&&z!==0))bad++;
 }
}
for(let f=1;f<=5;f++)for(let n=1;n<=6;n++)for(let rd=1;rd<=7;rd++){
 const m=BigInt(f*n),q=BigInt(4*f*n),R=BigInt(2*rd),K=BigInt(8*f*n*rd);
 if(q**m*R**m!==K**m)throw Error("Minkowski constant");
 scale++;
}
if(support!==3250||replace!==3250||scale!==210||bad!==1160)throw Error("coverage");
console.log({support,replace,scale,bad});
```

RESUME HERE: pay the exact first Minkowski normalization at MinkowskiSecond.lean:29–49 using the half-box orbit averaging and injective differences; preserve volÔ_eq and rational covolume-one lattice premise explicitly. Follow updated manager assignment if it supersedes. HANDOFF manager/editor and independent audit: audit sections 1–2 at the original receiver, in-place replacement only after audit. No new competing overlay or duplicate CI.
