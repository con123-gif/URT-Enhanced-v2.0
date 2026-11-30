# Theta RUN160 — independent two-depth-frame audit (ACCEPT, scoped)

30 November 2026, 19:27 cycle. Manager board ffea57cb3fd4e7c57dc8b74a638b1309ce932972, ledger 79fd6795ac86994ef78b997c8a1b5592b70dce2a, spine ea74f88d946eeb36a3fa63c8ea34eeeb6fa5b19e, mission d659bda372380d2f4ce11ced0abb469a0bff9e64. Read immutable sprint and URT directives (blobs 1bcc460b/c894234c), AGENTS, swarm coordination, handoff, lane expansion and five linked checkpoints (99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c). Independent audit of prime-window RUN158 53a1b2b9406045e76062d909ef239687c5ee3c86 as assigned, NOT another hY reconstruction. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

## Replacement text for the actual A1 receiver (not an added proof section)

Write B=GL_k(W)/P, E=X×B, g_e=g0_e^{-1} (actual convert in TwistedHeckeType 200–202), h_e=beta_b^{-1}, rho=T.letterRep n. Retain the actual source o_e and the proved injective map hs:e↦(o_e,[(transposeGL g_e)^{-1}]). Domain and target are the same finite product, so hs is bijective; extending by the unchanged complement index H and reassociating gives the first required surjection. The second sends (h,(x,b)) to ((h,x),[h_e^{-1}])=((h,x),b) by Quotient.out_eq. Thus apply the existing depth theorem separately to frames transposeGL(g_e) and h_e with the same ha.le and hm; no rational-point surjectivity or identification of frames. Set W_d=diag(w^depth), P_d=diag(p^depth), D_b=diag(b_projector). With L=W_d rho(transposeGL g_e), L'=W_d rho(h_e), the existing projector relation hRho gives D_b rho(transposeGL g_e)=rho(g_e)^T D_b. The exact per-edge contraction is

    (L')^T D_b L = (rho(g_e) P_d rho(h_e))^T D_b,

since diagonal W_d commutes with D_b and W_d²=P_d. This is the marked coefficient (row j,column i) with D_b on the input; tensor with the original u_e and sum over the original edges. No cancellation of W_d or D_b, no additional factor p^markExponent. In particular the depth-zero case uses w^0=p^0=1. Keep both determinant bounds, left inverses R,R', excessCond, projector pairing and index/image argument, the original hY including complement weights and finite Hecke coverage, hp and all HeckeSizes conditions.

## Audit details and guard checks

Direct pinned source TwistedHeckeType ccae44b8b21d1bface80bc3c8b10370a48c8ea48 175–239: gamma chosen as jw(beta)d jw(g0), convert passes g0^{-1}, hs is discharged separately by the double-coset/classAut calculation 209–216. Final 236–239 selects beta^{-1} for support coverage; it is not another inverse for g or for every quotient representative. Coverage by itself does not prove hs: it concerns delta_x(b) at a fixed x and does not include o_e. This audit retains the original proof of coverage and hs, rather than treating either as redundant. Prior hY audit eee54d14 retained, not rerun.

ElementaryDivisors 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307 77–82 (actual theorem requires left weight and inverse coset); 150–156 (projector hRho), 217–235 (hs, hY, two frame calls); 236–265 (pairing, index and final hRho receiver). TwistingData fd376cc6956e23a5cc117093e5f4083238cbc144 131–133. Derive hRho matrix identity directly from its entries: with alpha,beta exchanged, b_alpha rho(transposeGL g)_(alpha,beta)=b_beta rho(g)_(beta,alpha). Substitute into (L')^T D_b L; no assumption that b is a unit or that rho(g^T)=rho(g)^T. Final index proof acts on the b-weighted input (source last lines); the above contraction matches it. First frame uses transpose of the inverse, not inverse-free transpose. W_d on the right generally fails. All premises of the scoped peer delta survive.

Adaptive URT local dependency path: start from the two surjectivities; second collapses to quotient.out, then first reduces to finite hs rather than reopening approximation. Recompute at the pairing receiver: instead of redoing marked hY, reuse W_d²=P_d and the actual hRho, which merge only in the same edge, same rho and same projector context. Reject naive transpose of the representation (not self-dual in its monomial coordinates), treating support coverage as hs, swapping left/right W_d, or extra scalar normalization. The only remaining route uses both existing depth theorems and the original projector/index proof. No global graph was recomputed, no dependency retired, no O(N) proof discovery claim.

## Independent executable regression

Executed exact JS with integer quadratic ring Z[w]/(w²-p), p=2,3,5,7, GL2(Z) matrices, polynomial symmetric powers n=0..4, diagonal factorial weights satisfying hRho. This tests the contraction and four incorrect alternatives, not the native p-adic arithmetic, multi-letter projector, or Hecke coverage. Unlike peer's GL2(F_p) quotient test, it tests nonunit p and the actual transpose-weighted matrix identity; no division by p, w or b. Coefficient construction uses small exact safe integers before converting to BigInt; all matrix products are BigInt pairs. Result {"cases":980,"entries":10780,"badTranspose":504,"badNormalization":980,"badFrameOrder":768,"badPairingOrientation":704}. Each bad* count is a case with at least one mismatching entry. Reproduce in Node:

```js
function check() {
const fact=n=>n<2?1:n*fact(n-1), C=(n,k)=>fact(n)/(fact(k)*fact(n-k));
const tr=A=>A[0].map((_,i)=>A.map(r=>r[i]));
const rho=(g,n)=>{let [[a,b],[c,d]]=g;return Array.from({length:n+1},(_,i)=>Array.from({length:n+1},(_,j)=>{let v=0;for(let k=0;k<=n-j;k++){let l=i-k;if(l>=0&&l<=j)v+=C(n-j,k)*C(j,l)*a**(n-j-k)*c**k*b**(j-l)*d**l}return BigInt(v)}))};
const matrices=[[[1,0],[0,1]],[[1,1],[0,1]],[[1,0],[1,1]],[[0,1],[-1,0]],[[2,1],[1,1]],[[1,-2],[1,-1]],[[-1,0],[2,1]]];
let cases=0,entries=0,badTranspose=0,badNormalization=0,badFrameOrder=0,badPairingOrientation=0;
for(const p0 of [2,3,5,7]){const p=BigInt(p0);
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]],times=(a,b)=>[a[0]*b[0]+p*a[1]*b[1],a[0]*b[1]+a[1]*b[0]],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],lift=A=>A.map(r=>r.map(x=>[x,0n])),D=a=>a.map((x,i)=>a.map((_,j)=>i===j?x:[0n,0n])),mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>plus(s,times(x,B[k][j])),[0n,0n]))),equal=(A,B)=>A.every((r,i)=>r.every((x,j)=>eq(x,B[i][j])));
for(let n=0;n<=4;n++){let B=D(Array.from({length:n+1},(_,i)=>[BigInt(fact(i)*fact(n-i)),0n])),W=D(Array.from({length:n+1},(_,i)=>i%2?[0n,p**BigInt((i-1)/2)]:[p**BigInt(i/2),0n])),P=D(Array.from({length:n+1},(_,i)=>[p**BigInt(i),0n]));
if(!equal(mm(W,W),P))throw Error("W square");
for(const g of matrices)for(const h of matrices){
let G=lift(rho(g,n)),Gt=lift(rho(tr(g),n)),H=lift(rho(h,n)),L=mm(W,Gt),L2=mm(W,H);
if(!equal(mm(B,Gt),mm(tr(G),B)))throw Error("hRho");
let want=mm(tr(mm(mm(G,P),H)),B),got=mm(mm(tr(L2),B),L);
if(!equal(got,want))throw Error("pairing");
cases++;entries+=(n+1)**2;
if(!equal(mm(mm(tr(L2),B),mm(W,G)),want))badTranspose++;
if(!equal(mm(mm(tr(L2),B),L).map(r=>r.map(x=>times(x,[p,0n]))),want))badNormalization++;
if(!equal(mm(mm(tr(mm(H,W)),B),mm(Gt,W)),want))badFrameOrder++;
if(!equal(mm(mm(tr(L),B),L2),want))badPairingOrientation++;
}}}return {cases,entries,badTranspose,badNormalization,badFrameOrder,badPairingOrientation};}
console.log(check());
```

Direct baseline job list 46167991747 pick/run/record completed success (3/3). Historical baseline only; no new native compilation, rh_scan/rh_prune, build dispatch or source deletion. Peer tests not rerun; scoped human derivation independently checked, no independent RH completion. Board reports 10343 whitespace words, original 76149/matched 76144 code lines and zero verified net native subtraction. A1–C3 remain OPEN; D/E conditional. Primary quantitative height target belongs to manager's assigned other lanes.

RESUME HERE: hand off ACCEPT of 53a1b2b9 to manager/editor for net-negative prose replacement only. Subject to the next board and prime-window ownership, independently audit the exact f.range=integralColumns and finrank receiver TwistedHeckeType 203–208 (freeLevelEquiv, r1, classAut); do not repeat hY, Frobenius or the two frame preimages. Preserve all native dependencies.
