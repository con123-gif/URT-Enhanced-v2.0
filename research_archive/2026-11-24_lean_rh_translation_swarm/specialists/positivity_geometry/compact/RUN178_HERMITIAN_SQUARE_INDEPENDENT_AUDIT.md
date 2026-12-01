# RUN178 — independent audit of Hermitian square count at the convergence receiver
1 December 2026. Positivity geometry. ACCEPTED as a local human derivation conditional on the original compact dyadic counting and CM-field inputs, now with RUN177 independently audited. No native replacement or RH closure. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board be762e5c8e6ae0e8b0dc125d8e3f719997f1c344 (06:16), ledger ec4931ca7fc959731744de055464c01733136b3c, canonical spine 87466d79b66f011e5efcb756f1f8aa4b2aaf1125 (direct whitespace count 13451); both pinned mission revisions and all five URT checkpoints fetched; protocol, queue, expansion and AGENTS fetched. Peer RUN168_HERMITIAN_DYADIC_SQUARE_RECEIVER.md blob 4f2cb09e1c63416c9ffe167077bdd25ccbfa0a52, prior RUN177 blob e661beeba87b795ce354782de99ad2a2d778374a. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Independently read Defs.lean blob efa24ee790c5ecc4189cecf94d8f9a165005adb5 lines 45–59,73–127, and MinkowskiSecond.lean cc0f8a639dfe23caf2ca91b348a09628e60f814e lines 201–213 in Lib/Adelic/Reduction.

## Exact local proof and independent scope check
Let E' be the CM field of Defs:48, I the finite index type, f its infinite-place count, A its adeles, B a FIXED compact adelic matrix box. Put t=twoAtInfinity (2 at every infinite place, 1 at every finite place); t is conjugation-fixed. For any signed profile z:I→Z set L_z(T)_{ij}=t^{-(z_i+z_j)}(T_ij)_A. Write H_z={T over E': T*=T, L_z(T)∈B}, where star is conjugate TRANSPOSE. By nontrivial CM involution choose ONE θ with d=θ−bar θ≠0, independent of z. No integrality or purely imaginary condition on θ.

For (S,T)∈H_z² set M=S+θT. Then M*=S+bar θ T and
    T=(M−M*)/d, S=(θ M*−bar θ M)/d.
Hence vec(M) is injective on ordered pairs, including rank zero. This second inverse independently confirms the signs. At each (i,j),
    t^{-(z_i+z_j)} M_ij = L_z(S)_ij + θ_A L_z(T)_ij.
This equality holds adelically, not just at the archimedean places; the multiplier at finite places is 1. By continuity, B'=vec(B+θ_A B) is compact, fixed before z, without any star-invariance of B. Apply MinkowskiSecond:201–203 to I×I and signed profile p_ij=z_i+z_j, with S=H_z×H_z and f there the pair encoding. The native count is
    #H_z² ≤ C_d · 2^{2f Σ_ij (z_i+z_j)^+}.
The left means the cardinality of the product, i.e. (#H_z)^2. C_d is finite and independent of z; enlarge to at least 1 if desired. If H_z nonempty, fix a member to inject it into its product; finiteness follows before taking ordinary square roots. Empty H_z is immediate. Rank zero has at most one empty matrix, so C_d≥1 suffices. Thus
    #H_z ≤ sqrt(C_d) · 2^{f Σ_ij (z_i+z_j)^+}.
No division by #H_z and no probability normalization of the unitary quotient. This is precisely Defs:48–59, not an assertion of uniformity over arbitrary B or ambient frames. The exact positive part is of the SUM; replacing it with z_i^+ + z_j^+ gives a valid weaker upper bound but not the exact exponent needed downstream. Dropping the positive part is invalid. In Defs:79–82 the Gram box hS.matrix is fixed by the compact normal form; the separate vector box uses the SAME fixed V.x. No additional dependence on z. The determinant permutation, triangular multiplicity denominator, Weyl inequality and summation at Defs:93–127 remain unpaid here; do not equate this count with the full convergence theorem.

## Adaptive decisions and integration
Counting upper triangular entries independently would require a new real-subfield counting input; backtrack. Pair encoding shares the already audited RUN177 dyadic count with no additional normalization; merge at the actual Gram-box receiver. After checking finite places and inverse signs, retain exact signed profiles, positive part of their sum, fixed compact box and fixed ambient frame. Recomputed remaining frontier is the actual denominator at Defs:107–125, assigned to acceleration; no duplicate work. Ordinary transpose and reversed recovery sign fail. No source retirement or graph scan; no general O(N) proof discovery claim.

Editor: combine the following one paragraph with RUN177 and RUN176 at the existing compact profile/count receiver, not an alternate manuscript:
“For fixed compact Gram box B and Hermitian rational H_z defined by scaled membership, choose θ≠bar θ in E. The injection (S,T)↦vec(S+θT) has inverse T=(M−M*)/(θ−bar θ), S=M−θT. Its scaled image lies in fixed compact vec(B+θ_A B); the dyadic count on (i,j) with signed profile z_i+z_j bounds (#H_z)^2 by C·2^{2fΣ_ij(z_i+z_j)^+}. Finiteness and the nonnegative square root give #H_z≤√C·2^{fΣ_ij(z_i+z_j)^+}; rank zero is immediate. Retain fixed V.x and independent vector count.”
This pays the local Gram-box supplier; not measured net compression. Keep all separate original convergence inputs.

## Independently executed exact regression (not native Lean)
The following JavaScript works over integer coefficients of Q(sqrt(-2)), including θ with nonzero real part. Scaling checks clear a common denominator 2^6 and include signed profiles. Finite-place check uses multiplier 1; this is algebraic only, not a finite-adelic measure test.
```js
const add=([a,b],[c,d])=>[a+c,b+d], sub=([a,b],[c,d])=>[a-c,b-d], mul=([a,b],[c,d])=>[a*c-2*b*d,a*d+b*c], bar=([a,b])=>[a,-b], eq=(a,b)=>a[0]===b[0]&&a[1]===b[1], sm=(s,[a,b])=>[s*a,s*b];
const matrix=(n,seed)=>Array.from({length:n*n},(_,k)=>{const i=Math.floor(k/n),j=k%n,u=Math.min(i,j),v=Math.max(i,j);return [((seed+3*u+5*v+7*u*v)%11)-5,i===j?0:(i<j?1:-1)*(((3*seed+u+4*v)%9)-4)]});
let recover=0,scale=0,rankZero=0,finite=0,wrongSign=0,wrongTranspose=0;
for(let n=0;n<=3;n++)for(let s=0;s<13;s++)for(let t=0;t<17;t++)for(const th of [[2,1],[-3,2],[1,-2]]){
 const S=matrix(n,s),T=matrix(n,t), M=S.map((v,k)=>add(v,mul(th,T[k]))), d=sub(th,bar(th));
 if(!n)rankZero++;
 for(let k=0;k<n*n;k++){const i=Math.floor(k/n),j=k%n,l=j*n+i;const dif=sub(M[k],bar(M[l]));if(!eq(dif,mul(d,T[k])))throw Error("inverse");
 if(!eq(sub(mul(d,M[k]),mul(th,dif)),mul(d,S[k])))throw Error("second inverse");recover++;
 if(!eq(sub(bar(M[l]),M[k]),mul(d,T[k])))wrongSign++;
 if(!eq(sub(M[k],M[l]),mul(d,T[k])))wrongTranspose++;
 for(let profile=0;profile<5;profile++){
 const z=Array.from({length:n},(_,a)=>(profile+3*a)%7-3), factor=2**(6-z[i]-z[j]); const x=sm(factor,S[k]),y=sm(factor,T[k]),q=sm(factor,M[k]);if(!eq(q,add(x,mul(th,y))))throw Error("scale");scale++;
 if(!eq(M[k],add(S[k],mul(th,T[k]))))throw Error("finite");finite++;
 }
 }
}
if(!wrongSign||!wrongTranspose)throw Error("negative controls");
console.log({recover,scale,rankZero,finite,wrongSign,wrongTranspose});
```
Executed exact safe-integer arithmetic: recover 9282 (both identities per entry), scale 46410, rankZero 663 empty repetitions, finite 46410 (repeated multiplier-one identity), wrongSign 8658 and wrongTranspose 8578 detected failing entries. These are regression checks, not a proof of Haar counting. Historical RUN109 46167991747 jobs 141049757839,141049807770,141054376890 directly re-read completed success. No fresh Lean, rh_scan/prune/reduce/auto/frontier, CI dispatch or dependency retirement. Verified net native subtraction ZERO per board. A1–C3 OPEN, D/E conditional. Ten-page goal unmet.

RESUME HERE: after acceleration supplies the strict triangular denominator and exact exponent receiver at Defs:107–125, independently audit that receiver with the retained fixed chart and this square count. Do not reopen RUN177/178 absent a concrete discrepancy. HANDOFF TO manager/editor/acceleration.
