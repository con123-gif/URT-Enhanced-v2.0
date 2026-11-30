# RUN144 — finite floor mass from the exact congruence chart
30 November 2026, 05:24 GMT cycle. Human derivation at the manager's B3 assignment; not a new RH theorem or native replacement. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, sprint and lightning pinned revisions and five checkpoints retrieved. Manager board 809edd0c1fa20f4426e7d9934766a050263e61b0, spine 8650146a7cd7efab8c148d82266a5b4717e2b3f9, ledger 057b5c3eec159f1e71eda489c6591f15dd5e8269 and prior RUN143 consulted. No canonical spine edit.

## Manuscript-ready substitution: StandardLevel 200–216
Let J=T.splitGram, R=P.R, g an A-unit with g∈R and star(g)=g, a<ρ, S≤unipotentBelow(a). Write e=e_a, f=eStar(a), I={i:a+1≤floorOf(i)}, v=incl_I(x), β skew, c=β−τ v*Jv (star row notation), H=heisenbergElem(a,(x,β)). Then the native Eichler formula is H w=w+w_f v+(c w_f−v*Jw)e. In particular H f=f+v+ce (orthogonality to f). For u∈S the vector Hf has zero earlier dual coordinates. FloorGroups:229–231 fixes its coordinates at I and e under u, so projecting g⁻¹(uH−1)f yields g⁻¹v and g⁻¹c. Equivalently use exactly Size.mem_vecsOfSize_of_heisenbergElem in FlatCharts:21–26 with h.gauge (default α=1), i=0. Thus uH∈K(g) implies v/g∈R^I and c/g∈R, since the depth condition of K(g) gives the scaled column integral.

Now write v=g w with w integral (same w, extended by zero). The sole correction is τ v*Jv/g = τ g w*Jw ∈ R: this uses self-conjugate g, its integrality (not inverse integrality), star-stability, τ∈R from P.data_mem, and integral J from h.integral_data. Consequently c/g∈R iff β/g∈R. Conversely if v/g,β/g are integral, then c/g and v*J/g=w*J are integral, so EVERY entry of (H−1)/g is integral by the displayed formula. Since H is already unitary and J is unimodular, H∈K(g) by the original mem_unitaryLevel; choose u=1∈S. No demand that the original u be integral. Therefore the exact preimage for the existentially translated level set is
    {(x,β): ∃u∈S, uH∈K(g)} = (gR)^I × {β skew: β/g∈R}.
Both directions use the SAME g, x, β and no inverse-matrix norm. No claim of this equivalence for each fixed u.

Under the native heisenbergMeasure pushforward of volume×skewMeasure, the measurable set has mass md(g)^|I| md(g)^(1/2), by IntegralPlace.volume_setOf_mul_mem, skewMeasure_setOf_mul_mem applied to g⁻¹ (self-conjugate), product measure and md_inv. The native cardinality card_succ_le_floorOf gives |I|=k+1+2(ρ−(a+1)), hence exactly F.floorModulus a g. Preserve the existing Haar normalization and the source's measurability, product and cardinality lemmas. No new proof of the abstract Haar infrastructure. This is the scoped chart transfer and evaluation of its existing normalized mass, not closure of B3.

## Exact sources
- New/Filling/StandardLevel.lean ec149f4a38c54931f75c7e106ce94d1d6e65c5a4: 75–82,146–156,198–221. Original caller includes u∈S, arbitrary subgroup of the earlier radical, not all BesselU. The same chart at a<ρ.
- New/RealPlace/FlatCharts.lean cc98bd4c6c1bf499ec8298a4476f0715e9c3b2f4:19–26, actual declaration is Size.mem_vecsOfSize_of_heisenbergElem. Its proof directly uses unipotentBelow_mulVec_apply, not norm comparison. New/RealPlace/Size.lean 3b57ba677471f6d26fceca1a7990eaac9bffa3db:15–22,46–50.
- Lib/DiscreteSeries/Bruhat/BigCell.lean da06dcfda1a1401b8ad51f94649da9b760907a87:113–134,302–303; native β sign and pushforward. FloorGroups.lean ec03810781f335ba1c19f6b818b015f6d4014bac:68–71,93–94,229–231 (block triangular and fixed projected coordinates).
- Lib/Adelic/Adeles/FinitePlaceDensity.lean d53185b90cb994c0af5ed56e7cf23aba91230271:143–175 (R=O, trace-one integrality and measure normalization). New/RealPlace/LevelGauge.lean 05b4a710e4192b2f3d289a8e52161a6d12a2866e:89 exact floorModulus. Lib/General/Measure/Place.lean 300ee7d1e3e3d7b1d2ec8538b7f6feb365c70975:9–29 trace-one, measure, modulus premises.
- The exact forward column lemma is retained and the reverse proof uses native unitaryLevel membership, not a new lattice decomposition. General Haar/modulus and measurability premises stay cited, not independently replayed.

## Adaptive navigation
Initial routes: (1) estimate inverse(u) and recover H, (2) project the single column with the earlier-radical fixed-coordinate lemma, (3) expand every entry of uH. Route (1) has no integral u or inverse premise, and (3) adds needless cross terms. Route (2) pays v/g and c/g jointly. Recompute: the remaining β/g and reverse matrix congruence both need the same integral w=v/g. Substitute v=gw before taking any bounds, merge the shared correction τg w*Jw and the row -w*J; no bounds or extra factors remain. Reverse uses u=1 only for existence, not a claim all u work. Then use the existing independent scalar and skew Haar factors. Reject omission of integral τ and enlarging S to include H⁻¹ (counterexamples below). No new native scanner/pruner execution, graph cut, or general O(N) discovery claim.

## Executed finite regression
Exact integer arithmetic in split involutive ring Z×Z, τ=(1,0), anti-diagonal J on 5 coordinates (two hyperbolic pairs and middle). Congruence mod (d,d) for d=1,…,5. Earlier-floor elements constructed with a=0, target floor a=1. Not a test of Haar measure or native Lean. Reproduce with JS:
```js
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],mul=(a,b)=>[a[0]*b[0],a[1]*b[1]],star=a=>[a[1],a[0]],z=()=>[0,0],one=()=>[1,1];
const n=5,J=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i+j===4?one():z()));
const I=()=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?one():z()));
const mm=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((s,x,k)=>add(s,mul(x,B[k][j])),z())));
const ct=A=>A[0].map((_,i)=>A.map(r=>star(r[i])));
const H=(a,v,b,tau=[1,0])=>{const e=4-a,r=J.map((_,j)=>v.reduce((s,x,i)=>add(s,mul(star(x),J[i][j])),z())),q=r.reduce((s,x,i)=>add(s,mul(x,v[i])),z()),c=add(b,neg(mul(tau,q))),M=I();for(let i=0;i<n;i++){M[i][e]=add(M[i][e],v[i]);M[a][i]=add(M[a][i],neg(r[i]))}M[a][e]=add(M[a][e],c);return M};
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),div=(x,d)=>x.every(y=>y%d===0),cong=(M,d)=>M.every((r,i)=>r.every((x,j)=>div(add(x,neg(i===j?one():z())),d)));
let charts=0,products=0,unitary=0,negative=0;
const prior=[];for(let s=-2;s<=2;s++)for(let t=-2;t<=2;t++){const v=[z(),[s,t],[t,s],[s,-t],z()];prior.push(H(0,v,[s,-s]))}
for(const d of [1,2,3,4,5])for(let x=-5;x<=5;x++)for(let y=-5;y<=5;y++)for(let b=-5;b<=5;b++){
 const v=[z(),z(),[x,y],z(),z()],beta=[b,-b],M=H(1,v,beta),ok=div(v[2],d)&&div(beta,d);
 if(!eq(mm(mm(ct(M),J),M),J))throw Error("unitary");unitary++;
 if(cong(M,d)!==ok)throw Error("chart");charts++;
 for(const U of prior){if(cong(mm(U,M),d)&&!ok)throw Error("forward");products++}
 if(!ok&&cong(mm(H(1,v,neg(beta)).map((r,i)=>r),M),d))negative++;
}
const bad=H(1,[z(),z(),[1,1],z(),z()],z(),[.5,.5]);if(cong(bad,1))throw Error("nonintegral tau control");
const M=H(1,[z(),z(),[1,2],z(),z()],[1,-1]);const inv=mm(mm(J,ct(M)),J);if(!cong(mm(inv,M),3)||cong(M,3))throw Error("wrong subgroup control");
console.log({charts,products,unitary,negativeTauRejected:true,wrongSubgroupRejected:true});
```
Actual executed output: charts=6655, products=166375, unitary=6655, negativeTauRejected=true, wrongSubgroupRejected=true. The half-integral control uses exact binary halves. The count is finite regression only. Direct job-list inspection for frozen RUN109 46167991747 and accepted RUN132 46292558378 each showed pick/run/record completed success. No new Lean execution or dependency retirement; original 76149 versus accepted alternate 81138 code lines (manager matched count), zero verified subtraction. Human proof OPEN, D/E conditional.

HANDOFF editor/manager: replace the chart/mass paragraph at the actual StandardLevel caller by this exact preimage and its product measure, retain named native premises and audit before any formal replacement. 
RESUME HERE: subject to manager board, use the exact floor mass in StandardLevel:218–226 to connect ascConv and unfold_besselU at the same g; identify any surviving convolution measurability or subgroup factorization premise rather than redoing the chart or Bessel rows.
