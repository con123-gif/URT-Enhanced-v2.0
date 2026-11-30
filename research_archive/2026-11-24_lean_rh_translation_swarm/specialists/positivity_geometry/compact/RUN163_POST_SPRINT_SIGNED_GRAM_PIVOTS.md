# RUN163 — near-maximum signed Gram factorisation via one scalar prefix
30 November 2026. Positivity lane, manager 15:15 assignment. Human source-matched local proof, independent audit pending. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Read latest mission, pinned sprint 6369213f644dce0fd862090490e048b4723ba17e and lightning 915f23bed902066111065dbdf0c5c3342d15fb52, five checkpoints, current manager board, spine and obligations. Reuse RUN162, do not repeat isolation.

## Exact caller and premises
Direct pinned reads: Lib/DiscreteSeries/Holomorphic/NearMaximum.lean (blob dbbca26cdd462dedf352f136a493f43596ba68f1), exists_near_max local K lines 32–35, proof 80–118; actual K applied for every archimedean w and z at 58–60. New/Rows/Separation.lean (cbd60ebb20b771dc6107f3d54df0397ee7707e4d) 216–222 consumes the resulting depth at the same g as isolation; New/Rows/NaturalFormNear.lean (2393479c4efe2c146f1251298992c00021cba4c8) 76–78 also consumes near-max. No change to F, weight, place or level. Keep finite nonempty index, injective positive-first order o, J=diag(s_i) with signs ±1, integral weight u=u(w), |u_i|≤B, B≥2, u_i+1≤u_j for every positive i and negative j (HasHolGap 1); v complex with v*Jv=0; t complex, τ=2 Re t; M=I−t vv*J; 1−Re(t) Σ|v_i|²=y−η with y>1, 0<η≤1/2. Need upper triangular invertible b in order o, h in U(J), M=h b, and |diagChar(u)b|≤exp(2Bη)/sqrt(y). All original outer theorem hypotheses retained; no uniform positive margin over the full group.

## Manuscript-ready replacement for K
Order indices by o (not assuming consecutive values of o). Write x_i=s_i|v_i|², A=Σ_{s_i=+1}|v_i|²=Σ_{s_i=−1}|v_i|² by isotropy, Q=y−η=1−τ A>1/2. Every prefix partial sum S_j of x_i lies in [0,A], by positive-first order, even if one sign block empty (then v=0). Put p_j=1−τ S_j; p_0=p_n=1, and p at the sign boundary is Q. Thus p_j≥min(1,Q)>0, with no assumption on sign of τ or whether Q exceeds 1.

Nilpotence (vv*J)^2=0 gives M invertible and exact cancellation
    G=M*JM=J−τ Jvv*J.
For every leading j×j block, the rank-one determinant lemma gives det G_j=(Π_{i≤j}s_i) p_j, including empty determinant 1. Therefore unpivoted Hermitian elimination is possible with real signed pivots d_j=det G_j/det G_{j−1}=s_j p_j/p_{j−1}. For clarity: eliminate the first row/column by a unit upper triangular congruence, leaving its nonzero scalar pivot and Hermitian Schur complement; repeat, since every successive leading determinant is the original next determinant divided by the product of earlier nonzero pivots. This constructs G=U*diag(d_j)U with U unit upper triangular (not a positive-definite Cholesky assumption). Set b=diag(sqrt(p_j/p_{j−1})) U. Then b*Jb=G, all b_jj>0, and h=M b^{-1} obeys h*Jh=J, so lies in U(J). This supplies the actual Borel factorisation. It replaces the explicit inverse triangular matrix c entrywise calculation at 92–97,110–118, in the human argument only.

Let L_j=log(p_j/p_{j−1}). Telescoping gives sum over positive block L_j=log Q, negative block =−log Q, entire sum zero. Since diagChar is the product of diagonal integer powers, log|diagChar(u)b|=(1/2)Σu_j L_j. 
- If τ≤0, Q≥1, L_j≥0 on positive block and ≤0 on negative block. When both blocks nonempty choose U0=max_{s=+1}u_j. Gap implies all negative weights ≥U0+1, hence Σu_j L_j≤U0 log Q−(U0+1)log Q=−log Q. If one block empty, A=0 and all L_j=0, same conclusion.
- If τ>0, Q≤1, L_j≤0 on positive block and ≥0 on negative block. |u_j|≤B gives Σu_j L_j≤−2B log Q. This branch uses bounded weights rather than the gap. Includes zero vector and Q=1.
In both cases log y−log Q=log(1+η/Q)≤η/Q≤2η. First branch log character ≤−(log y)/2+η≤−(log y)/2+2Bη. Second branch log character ≤−B log Q≤2Bη−B log y≤2Bη−(log y)/2, since B≥2 and y>1. Exponentiate. This pays all K conclusions at the unchanged caller. In particular neither assuming y−η>1 nor taking a positive-definite square root of G is justified.

## Adaptive decisions and tests
Started from the manager's signed-Gram and character nodes, compared reproducing the entrywise c identity, ordinary Cholesky, and leading determinants. Reject ordinary Cholesky on indefinite J; exact isotropic cancellation reduces G to one rank-one perturbation. After prefix positivity, recompute: only signed pivots and diagonal powers remain; merge both on p_j (same v,t,w). Use signed elimination, then sign-separated telescoping. Backtrack from τ≤0-only route since Q may lie in (1/2,1); use weight cap in the other branch. No new branch/global dependency deletion; existing native proof remains. No new native Lean compile, scanner or pruner; no duplicate CI. The finite regression checks the determinant and character subbounds exactly on real integer vectors, not general complex proof or full near-max theorem.

Executed JavaScript BigInt regression (copy into a JS runtime):
```js
let pivots=0,weights=0,signs={negative:0,zero:0,positive:0};
function det(a){a=a.map(r=>r.slice());let n=a.length,prev=1n;
 for(let k=0;k<n-1;k++){let p=a[k][k];if(!p)throw Error("zero pivot");
 for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
 let x=a[i][j]*p-a[i][k]*a[k][j];if(x%prev)throw Error("Bareiss");a[i][j]=x/prev;}prev=p;}
 return n?a[n-1][n-1]:1n;}
for(let a=0;a<=3;a++)for(let c=0;c<=3;c++)for(let swap of [false,true])for(let t of [-3,-1,0,1]){
 let v=[a,c,...(swap?[c,a]:[a,c])].map(BigInt),s=[1n,1n,-1n,-1n],T=BigInt(t),S=BigInt(a*a+c*c),D=2n*S+1n,Q=D-T*S,P=[D];
 for(let k=0;k<4;k++)P.push(P[k]-T*s[k]*v[k]**2n);
 let G=v.map((x,i)=>v.map((y,j)=>(i===j?D*s[i]:0n)-T*s[i]*x*s[j]*y));
 for(let k=1;k<=4;k++){let z=s.slice(0,k).reduce((a,b)=>a*b,1n)*D**BigInt(k-1)*P[k];
 if(P[k]<=0n||det(G.slice(0,k).map(r=>r.slice(0,k)))!==z)throw Error("pivot");pivots++;}
 for(let u0=-2;u0<=2;u0++)for(let u1=-2;u1<=2;u1++)for(let u2=-2;u2<=2;u2++)for(let u3=-2;u3<=2;u3++){
 let u=[u0,u1,u2,u3];if(Math.max(u0,u1)+1>Math.min(u2,u3))continue;
 let N=1n,R=1n;for(let k=0;k<4;k++){let e=u[k],a=P[k+1],b=P[k];if(e<0)[a,b]=[b,a];N*=a**BigInt(Math.abs(e));R*=b**BigInt(Math.abs(e));}
 if(t<=0?N*Q>R*D:N*Q**4n>R*D**4n)throw Error("character");weights++;signs[t<0?"negative":t>0?"positive":"zero"]++;
 }}
console.log({pivots,weights,signs});
```
Actual output pivots=512, weights=8960, negative τ 4480, zero τ 2240, positive τ 2240. B=2, τ=t/D in code (t is integer numerator, not original complex t). Tested intermediate squared bounds Q^{-1}, Q^{-2B}. No-gap counterexample v=(1,1), J=diag(1,−1), τ=−1, u=(0,0), Q=2: character squared=1>1/2, so the first branch bound cannot simply drop gap. No general O(N) proof search claim.

Direct actual job-list reads this cycle: RUN109 46167991747, RUN119 46232195227, RUN132 46292558378, literal original cached entry comparator 46437806433: each 3/3 completed/success. Comparator manager acceptance is cached entry, not clean full rebuild. Accepted net native subtraction zero; human A1–C3 open. No new native verification of this replacement.

## RESUME HERE
After independent audit, substitute this single K proof at NearMaximum 32–35/80–118, not a competing near-max theorem. Next exact primitive: NearMaximum 41–60, establish the isotropic short lattice vector, the same adelic level transvection and its period-one holomorphic curve, preserving the actual depth and all finite/archimedean scales; then 61–79 cusp disk Schwarz estimate. No repeat RUN162 or this K. HANDOFF manager/editor/formal audit.