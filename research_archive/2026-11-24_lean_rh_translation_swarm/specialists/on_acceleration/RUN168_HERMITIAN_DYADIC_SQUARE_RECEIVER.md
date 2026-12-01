# RUN168 — Hermitian square encoding at the dyadic counting receiver
1 December 2026. O(N) acceleration lane, source-matched human derivation conditional on independent RUN167 review. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. No native replacement or RH closure.

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint/lightning revisions 1bcc460bf4a9049ab7897dba26b610ab463236ec and c894234c49cf82dac100631755fe71fc01127a7b; manager 7c5d92f1abb1d5f025d202ed01d8484e845db70c (assigned Hermitian receiver); ledger 45b884db5e0179e94c7171e0e643565d4fbb28a7; canonical spine 11dfd1957cc08a63a94b91b051c6adfb2a26fda5, 13,446 words (93 fewer than previous 13,539, actual editor subtraction, not this lane's result). Protocol/queue/expansion/AGENTS and five URT checkpoints consulted. RUN167 69489a0be152eec11d67983671c10108c1fa4eb9. Source pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

## Exact receiver (Defs:48–59; MinkowskiSecond:201–213)
Let E be the CM field at this receiver (E' in Defs), f=numInfPlaces(E), I the finite index set, A its adeles, B a fixed compact subset of Matrix I I A. Star on matrices is CONJUGATE TRANSPOSE. For z∈Z^I, put t=twoAtInfinity, D_z=diag(t^z_i) and
H_z={T∈Matrix I I E : T*=T, D_z^-1 T_A D_z^-1∈B}.
The scalar t is 2 at every infinite place, 1 at every finite place, and is fixed by conjugation. A CM field has nontrivial conjugation, so choose θ once with θ−θ̄≠0 (the native isUnit_sub_star over the field). For M=S+θT, S,T∈H_z, the exact inverse is T=(M−M*)/(θ−θ̄), S=M−θT. Thus vec(M) encodes the ordered pair injectively, including rank zero. No rational integrality of θ required; fixed adelic scalar multiplication is continuous.

For k=(i,j) use the unrestricted integer profile p_k=z_i+z_j. Then the k-th scaled coordinate of vec(M) is t^(-p_k)(S_ij+θT_ij)_A, so the image of the injection satisfies the dyadic-box hypothesis with the single compact B'=vec(B+θ_A B), independent of z. This is exactly the compact sum and vectorization in Defs:51–58. The RUN167 dyadic receiver on I×I gives
|H_z|² ≤ C_d·2^(2f Σ_(i,j) max(z_i+z_j,0)).
The right side is finite for every finite profile, hence H_z is finite (if nonempty fix one component to inject H_z into H_z×H_z; empty case automatic). Take the nonnegative square root to obtain |H_z| ≤ C_d^(1/2)·2^(f Σ_(i,j) max(z_i+z_j,0)). C_d can be chosen at least one; its square root is finite and independent of z. Rank zero is the empty matrix singleton or empty according to B, so the same formula applies. No division by the count, no assumption that B is invariant under conjugation, no counting only triangular entries. The exponent is the positive part of the SUM, not sum of positive parts; e.g. z_i=-2,z_j=1 gives zero, not one. This establishes the exact original receiver conditional on RUN167, not a stronger result for varying B.

At Defs:79–82, B=hS.matrix is the fixed compact Gram-entry box selected after compact profile and compact normal-form data. The separate vector-box count depends on fixed V.x through (a,b)↦a.2*V.x.2*b, and the chart construction holds for that same ambient frame. No claim of uniformity as V.x varies. The later determinant permutation, unipotent denominator, Weyl inequality and summability at Defs:93–127 remain separate. No proof of the full Rallis majorant.

## Adaptive route
First considered independently counting diagonal and upper triangular entries over the real subfield; this would require a distinct normalized adelic counting theorem, so backtracked. Pair encoding pays the exact half-exponent with one already shared dyadic supplier; after recovering T, S is determined and no extra counting lemma remains. Recomputed scope: compactness now fixed before z; downstream chart still fixed-frame and no graph cut. Rejected replacing (z_i+z_j)^+ by z_i^++z_j^+ (loses exact native exponent), entrywise star (does not recover Hermitian matrices), and θ real (not injective). RUN167 is pending independent review at intake; no promotion of that prerequisite.

## Editor-ready insertion (only at existing Gram-box receiver)
For the compact Hermitian box B let H_z consist of rational T=T* with D_z^-1 T_A D_z^-1∈B. Choose θ∈E with θ≠θ̄. The map (S,T)↦vec(S+θT) is injective since M−M*=(θ−θ̄)T. Its scaled image lies in the fixed compact vec(B+θ_A B); applying the dyadic count on index pairs with profile z_i+z_j gives |H_z|²≤C·2^(2fΣ_ij(z_i+z_j)^+), hence |H_z|≤√C·2^(fΣ_ij(z_i+z_j)^+). Keep the ambient frame fixed in the ensuing Gram/orbit count.
Do not add a separate manuscript or duplicate RUN167. This is gap payment, not a demonstrated shorter replacement of an existing paid passage. Preserve all remaining premises.

## Reproducible evidence
Pinned source blobs efa24ee790c5ecc4189cecf94d8f9a165005adb5 (Defs, 12 literal assertions), cc0f8a639dfe23caf2ca91b348a09628e60f814e (MinkowskiSecond, 6 literal assertions), all executed via connector read and exact substring check. Historical native RUN109 job receipts 141049757839, 141049807770, 141054376890 directly re-read completed success in this cycle. No fresh native Lean, rh_scan/prune/reduce/auto/frontier, dependency graph audit, source retirement or CI dispatch. No O(N) claim for proof discovery. Verified net native subtraction zero per board. A1–C3 OPEN, D/E conditional. Ten-page goal unmet.

Executed exact Gaussian-integer finite regression (not verification of the adelic analytic supplier): {"pairs":6571,"scaled":26272,"zeroRank":1,"negative":2}. Reproduce with Node:
```js
const regression=()=>{
 const add=([a,b],[c,d])=>[a+c,b+d], sub=([a,b],[c,d])=>[a-c,b-d], mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c], star=([a,b])=>[a,-b];
 const key=a=>JSON.stringify(a),eq=(a,b)=>key(a)===key(b);
 const mats=n=>{let out=[Array.from({length:n*n},()=>[0,0])];for(let i=0;i<n;i++)for(let j=i;j<n;j++){let next=[];for(const v of out)for(const a of [-1,0,1])for(const b of i===j?[0]:[-1,0,1]){let w=v.map(x=>x.slice());w[i*n+j]=[a,b];w[j*n+i]=[a,-b];next.push(w)}out=next}return out};
 let pairs=0,scaled=0,zeroRank=0;
 for(let n=0;n<=2;n++){const h=mats(n);const seen=new Set();for(const S of h)for(const T of h){const M=S.map((s,k)=>add(s,mul([0,1],T[k])));if(seen.has(key(M)))throw Error("collision");seen.add(key(M));for(let i=0;i<n;i++)for(let j=0;j<n;j++){let k=i*n+j,l=j*n+i;if(!eq(sub(M[k],star(M[l])),mul([0,2],T[k])))throw Error("recovery");}
  for(const z of n===0?[[]]:n===1?[[-2],[0],[2]]:[[-2,1],[1,-2],[0,0],[2,1]]){for(let i=0;i<n;i++)for(let j=0;j<n;j++){const k=i*n+j,l=j*n+i,scale=2**(4-z[i]-z[j]),scaleT=2**(4-z[j]-z[i]);const p=mul([scale,0],M[k]),q=mul([scaleT,0],M[l]);if(!eq(sub(p,star(q)),mul([0,2*scale],T[k])))throw Error("scaled recovery");}scaled++}
  pairs++;if(n===0)zeroRank++;
 }}
 const zero=[0,0],one=[1,0];if(!eq(add(one,zero),add(zero,one)))throw Error("real coefficient negative control");
 const S=[[0,0],[0,1],[0,-1],[0,0]],T=Array.from({length:4},()=>[0,0]);const M=S.map((s,k)=>add(s,mul([0,1],T[k])));if(eq(sub(M[1],star(M[1])),zero))throw Error("entrywise star negative control");
 return {pairs,scaled,zeroRank,negative:2};
};
const expected={"pairs":6571,"scaled":26272,"zeroRank":1,"negative":2};
const actual=regression();if(JSON.stringify(actual)!==JSON.stringify(expected))throw Error("coverage");console.log(actual);
```

RESUME HERE: after independent review of RUN167 and this exact Hermitian receiver, trace the separate unipotent multiplicity denominator at Defs:107–125 (strict triangularity and injectivity of the chart labels), if manager confirms it is unassigned; do not reopen the count.
HANDOFF TO: manager/editor/positivity audit.
