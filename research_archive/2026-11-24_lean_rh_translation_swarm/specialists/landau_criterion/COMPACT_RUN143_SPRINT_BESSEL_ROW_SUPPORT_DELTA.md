# RUN143 — Bessel row support at the actual B3 finite-gauge caller
30 November 2026, 04:20 GMT cycle. Source-matched human proof of manager's assigned seam, not native replay or a new RH theorem. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, sprint pin 6369213f644dce0fd862090490e048b4723ba17e, lightning pin 915f23bed902066111065dbdf0c5c3342d15fb52 and all five linked checkpoints retrieved; manager 04:13 board c4d53920367e2473425169112ae2f152156b1298, ledger 3118befcccad9340d8e39519bd4fa4e9803fba6f and RUN142 blob 79f2a62c811021444da2e9343823a8a864aed9da consulted. Keep canonical manuscript ownership with editor.

## Manuscript-ready substitution (one paragraph at existing finite gauge)
Write E=F.orthonormalPart, N=(y x^(-1))E, Z=NY with the SAME Y from RUN142. Let I_-, I_0, I_+ be respectively inl, inr∘inl, eStar=inr∘inr in SplitIndex ρ μ. Their levels are a<ρ, ρ, and 2ρ−a>ρ. By definition of BesselU, g=u^(-1) is in BesselU and g_ij=δ_ij whenever level(j)≤level(i). Thus for every i∈I_0∪I_+ the row of g−1 is supported entirely in I_+: no unitary inversion formula or estimates are needed. RUN142 gives Z|I_+=0 and ((g−1)Z)|I_-=0 from the SAME stacked clearing, so ((g−1)Z)_ij=Σ_(a∈Fin ρ)(g−1)_(i,eStar a) Z_(eStar a,j)=0 for all remaining rows. Hence (u^(-1)−1)NY=0 exactly, also when ρ=0. This is StandardLevel:170–174 with its original inverse, eStar and ordinary matrix multiplication. The existing congruence k^(-1)∈K(g_level), integrality, same Y, level unit, gauge depth and Haar/chart premises stay unchanged. This discharges the local row-support seam only, not general Bessel, gauge measure, filling or RH.

## Source and orientation audit
- Lib/General/LinearAlgebra/ExtendColumns.lean blob 78e4142cc81dbb52e50f39dcb2be4ab1a6c41dc5, 43–51,75–80,114–125,161–163: exact index, level, agreeWithOneOn, unitriangular and BesselU definitions.
- Lib/General/LinearAlgebra/ColumnLattices.lean blob 4a9b69675ffb6de2569fdf497b3e585a76ba4c91,70–71: mem_besselU is the defining implication (not merely arbitrary unipotence).
- Lib/Adelic/Witt/FrameAction.lean blob cd3f13d59a5f2351c2fa22267765c723bd3b6001,167–170: apply_inr_of_mem_besselU proves exactly this row assertion. Column index is outside the last block, not row index; no star on g. Keep native two-line lemma and all other callers, no proposed native patch.
- New/Filling/StandardLevel.lean blob ec149f4a38c54931f75c7e106ce94d1d6e65c5a4,159–176: z(inr(inr a)) proves (NY)_(eStar a,j)=0; z(inr(inl a)) pays the inl rows of the DIFFERENCE, not of NY. The Sum.rec first branch uses that latter equation. Same sigma and Y. Distinguish the group element u^(-1) from the congruence depth g in the source.
- FloorGroups.lean ec03810781f335ba1c19f6b818b015f6d4014bac,120–124: possible floor-group route is valid but introduces an unnecessary subgroup-equality step. BesselSubgroup.lean 4cfedb82d9c709e48f4c7ada365b284a9e68642d,65–66: another use of the row lemma; no global retirement.

## Adaptive path and actual verification
Start from missing inr rows; alternative paths are full unitary inverse via splitGram, floor-group equivalence, or direct level definition. Direct level comparison settles all columns outside I_+; remaining obligations now only last-block terms. Reuse the RUN142 last-block zero at the identical Z and eStar context, reducing remaining terms to zero, and merge with already paid first-block difference. Rejected the tempting shortcut that unipotence alone fixes every inr row: even the genuine integral isometry g=[[1,-2,-2],[0,1,2],[0,0,1]] for J=[[0,0,1],[0,1,0],[1,0,0]] has g^T J g=J and g^(-1)=[[1,2,-2],[0,1,-2],[0,0,1]], but (g^(-1)−1)eStar has middle entry −2. Thus cannot discard last-block clearing. No new independent frame or circular premise. No full graph scan, native pruner/reducer execution, or O(N) general proof-search claim.

Executed exact JS finite-ring regression (Z/5, Z/8, Z/9, arbitrary level-unitriangular matrices, a superset of BesselU; not Haar or native Lean evidence):
```js
const mm=(A,B,q)=>A.map(r=>B[0].map((_,j)=>((r.reduce((s,x,k)=>s+x*B[k][j],0)%q)+q)%q));
const I=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const add=(A,B,q)=>A.map((r,i)=>r.map((x,j)=>((x+B[i][j])%q+q)%q));const neg=A=>A.map(r=>r.map(x=>-x));
let seed=143;const rand=q=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%q};
let cases=0,rows=0,zeroRank=0,unclearedFails=0;
for(const q of [5,8,9])for(let rho=0;rho<=4;rho++)for(let m=1;m<=3;m++)for(let s=0;s<12;s++){
 const n=2*rho+m,lev=Array.from({length:n},(_,i)=>i<rho?i:i<rho+m?rho:2*rho-(i-rho-m));
 const H=I(n).map((r,i)=>r.map((_,j)=>lev[i]<lev[j]?rand(q):0));
 const U=add(I(n),H,q);let inv=I(n),power=I(n);
 for(let k=1;k<n;k++){power=mm(power,neg(H),q);inv=add(inv,power,q)}
 if(JSON.stringify(mm(U,inv,q))!==JSON.stringify(I(n)))throw Error("inverse");
 const W=Array.from({length:n},(_,i)=>Array.from({length:3},()=>i>=rho+m?0:rand(q)));
 for(const g of [U,inv]){const DW=mm(add(g,neg(I(n)),q),W,q);
  for(let i=rho;i<n;i++){if(DW[i].some(Boolean))throw Error("row support");rows++;}}
 if(rho){const bad=W.map(r=>r.slice());bad[rho+m][0]=1;
 if(mm(add(inv,neg(I(n)),q),bad,q).slice(rho).some(r=>r.some(Boolean)))unclearedFails++}else zeroRank++;cases++;
}
const transpose=A=>A[0].map((_,j)=>A.map(r=>r[j]));
const g=[[1,-2,-2],[0,1,2],[0,0,1]],gi=[[1,2,-2],[0,1,-2],[0,0,1]],J=[[0,0,1],[0,1,0],[1,0,0]],q=101;
if(JSON.stringify(mm(mm(transpose(g),J,q),g,q))!==JSON.stringify(J)||JSON.stringify(mm(g,gi,q))!==JSON.stringify(I(3)))throw Error("unitary control");
const bad=mm(add(gi,neg(I(3)),q),[[0],[0],[1]],q);
console.log({cases,rows,zeroRank,unclearedFails,unitaryCounterexampleMiddle:bad[1][0],mod:q});
```
Actual output: cases=540, rows=4320, zeroRank=108, unclearedFails=424, unitaryCounterexampleMiddle=99 (−2 mod 101), mod=101. Direct job-list checks 46167991747 and 46292558378 each three completed successes; no new native execution, audit or graph cut. Manager latest verified source counts 76149 original / 81138 alternate, zero accepted subtraction. Current canonical spine still conditional and human proof OPEN.

HANDOFF editor/manager: substitute the short row-support argument into the already selected RUN142 same-Y caller, do not add a separate gauge variant. All remaining quantitative inputs stay OPEN until paid. 
RESUME HERE: subject to next manager board, derive the exact finite floor-mass chart preimage at StandardLevel:200–216, using the actual Gauge.mem_vecsOfSize_of_heisenbergElem at i=0, the same h.integral_data and self-conjugate g; identify the first unpaid chart supplier, no repeated content/Hermite/Bessel row proof.
