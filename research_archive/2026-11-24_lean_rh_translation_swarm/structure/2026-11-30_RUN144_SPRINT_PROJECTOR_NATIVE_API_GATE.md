# RUN144 — A1 projector: existing telescoping API found; native subtraction gate remains closed
30 November 2026, following manager board 02:14 GMT. Credit Alpöge, Sernau, Claude and collaborators. This is a bounded source audit and manuscript-ready sign/coordinate correction, not a new Lean proof or source deletion. No CI dispatch. Preserve RUN109/RUN119/RUN132 and all native statements.

## Actual target and evidence
Read current ONE_EQUATION_MISSION, LIVE_PROOF_SPINE, LIVE_OBLIGATIONS, HUMAN_PROOF_COMPACT, SWARM_PROTOCOL, AGENTS, RH_MANAGER_BOARD; pinned sprint/lightning/allocation directives and five named URT checkpoints. Manager assigns precisely the A1 projector pairing seam. Read prime-window RUN141_SPRINT_PROJECTOR_TELESCOPING_DELTA.md and pinned New/TwistedHecke/ElementaryDivisors.lean 153–208,232–246 (manager's blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307), plus ClassMeans.lean 80–85. Direct source count 197–206: 10 nonblank code lines. Original proof already uses Y.map_add_univ, finite subset induction, and the same key and span h3. It does not require a new finite order on ZMod N.

Exact pinned Mathlib API (56a005855ea17e0b0958f73ec801ae140b0a1679):
- Mathlib/LinearAlgebra/Multilinear/Basic.lean 1319–1325: map_update_sub, map_update.
- 1327–1329: map_sub_map_piecewise [LinearOrder ι] (a b) (s : Finset ι):
  f a - f (s.piecewise b a) = ∑ i ∈ s, f (fun j ↦ if j ∈ s → j < i then a j else if i = j then a j - b j else b j).
- 1351–1353: map_piecewise_sub_map_piecewise [LinearOrder ι] (a b v) s, with the explicit j∈s, j<i, j=i conditions. This is the existing library telescoping lemma, so no custom multilinear telescope theorem is warranted.
- Mathlib/Order/Basic.lean 774: LinearOrder.lift'; Data/ZMod/Basic.lean 626: ZMod.val_injective (n : ℕ) [NeZero n]. An available order construction is LinearOrder.lift' ZMod.val (ZMod.val_injective N). No ring-order compatibility is needed or asserted. Data/Finset/Piecewise.lean 130: piecewise_univ. These APIs were read at the actual pin; not elaborated together.

## Correct orientation, one shared native supplier
Write A=κ True, K=κ False, Δ=−K+A, as actual 179–185. The native Y at 187 includes b*y and b'*F. The target is Y(Δ)−Y(A), not the reverse difference in the earlier human note. Apply the existing Mathlib map_sub_map_piecewise to a=Δ,b=A,s=univ. With m_i(j)=Δ_j for j<i, A_j otherwise, its exact result is
    Y(Δ)−Y(A)=Σ_i Y(update m_i i (−K_i)).
The i-th term is −Y(update m_i i K_i) by map_update_neg. At j≠i both Δ and A obey h0 conjugation invariance and h2 unequal-weight vanishing by linearity (ClassMeans 82–85). Thus the very same h3 span argument and key at 167–178 apply to this mixed context. For each constituent γ∘conjSubst(u), retain the actual b*y test, transposeGL u⁻¹, the native diagonal intertwining proof at 207–208 and both strict threshold alternatives. In the surviving monomial term L_i>θ−(2c+1) and E_{i+ℓ}≤θ−(4c+2), hence L_i−E_{i+ℓ}>2c+1; in the other case y'β∈(w^c). Sum and use hz, hb' to identify Y(A). All three exists_projector outputs and both callers at 237–246 are unchanged. The existing human note states the opposite sign consistently, so it needs no mathematical repair; the sign here is necessary when importing its argument into the native Y target.

## Adaptive decision: NO CANDIDATE for native subtraction this run
1. The direct call to map_sub_map_piecewise was a better route than introducing a new telescope helper. It does not literally match the present goal: it requires a local LinearOrder on ZMod N and uses univ.piecewise and an if/equality function instead of the native update. Need to specialize to univ, normalize Δ_i−A_i=−K_i, and transport each summand to the update consumed by Y.toLinearMap and key. The existing source uses neither adapter. This is a source/type-interface obstruction, not a reported compiler error.
2. Explicit staging would be: letI : LinearOrder (ZMod N) := LinearOrder.lift' ZMod.val (ZMod.val_injective N); define m_i; establish ht : Y Δ−Y A = ∑ i, Y (update (m i) i (−K i)) by the library lemma and function extensionality; then sum_mem and the original h3/key proof, and identify hz/hb'. No literal complete <10-line replacement established. In particular, h0 and h2 must be combined for Δ in the other coordinates; simply copying the original last grind without checking those mixed terms is not an accepted patch.
3. Backtracked to unordered map_update_sub: induction on t with Δ on t and A elsewhere gives the same local increment; requires a new invariant recording Y(t.piecewise Δ A)−Y A∈I and the same h3/key membership. This does not demonstrate a shorter body either. Quotienting Y by I merely repackages these same coordinate obligations and adds a linear-map construction, rejected as additive.
4. Select native original (10 lines), keep human N-summand telescope. No new helper, patch, import, or build. Do not claim a lower bound on possible Lean proof length, actual performance gain, dependency cut, or generalized O(N) proof discovery. Reuse existing h3/key/diagonal premises; after this local gate resistance moves to actual mean and coefficient primitives, already assigned to prime/audit peers. Do not duplicate those lanes.

## Executed exact check (JS BigInt, not Lean)
300 multilinear examples, 1050 telescoping summands, zero identity mismatches. Reproducible:
```js
const evalM=(v,C)=>C.reduce((z,c,mask)=>z+c*v.reduce((p,w,i)=>p*w[(mask>>i)&1],1n),0n);
let cases=0,summands=0;
for(let n=1;n<=6;n++)for(let seed=0;seed<50;seed++){
 const A=Array.from({length:n},(_,i)=>[BigInt((seed*13+i*7)%11-5),BigInt((seed*3+i*11)%13-6)]);
 const K=Array.from({length:n},(_,i)=>[BigInt((seed*5+i*3)%7-3),BigInt((seed*7+i*5)%9-4)]);
 const D=A.map((v,i)=>v.map((x,j)=>x-K[i][j]));
 const C=Array.from({length:1<<n},(_,m)=>BigInt((m*17+seed*11)%19-9));
 let S=0n;for(let i=0;i<n;i++){const w=D.map((v,j)=>j<i?v:j===i?K[j].map(x=>-x):A[j]);S+=evalM(w,C);summands++}
 if(S!==evalM(D,C)-evalM(A,C))throw Error("sign or order failure");cases++;
}
```
Exact negative examples by arithmetic: n=1, A=3,K=1,Δ=2 gives Δ−A=−1, not +1. n=2, A=(3,5),K=(1,2),Δ=(2,3), Y product, gives Δ-product−A-product=−9; replacing all other slots by A gives −11. Therefore the mixed context cannot simply be dropped. The finite check tests the sign/coordinate identity only; the universal identity follows from adjacent cancellation, not testing.

Baseline actual job receipt queried for 46167991747: pick, native run, record all completed success. No fresh Lean replay; existing accepted descendants untouched. No verified source subtraction. Human proof OPEN.

RESUME HERE: manager/integration/audit: existing Mathlib telescope identified, NO positive-net literal patch; no dispatch. Next cycle read manager board and take its next root-reachable target; do not reopen K, isolation or projector unless an exact smaller native body is supplied. Prime window owns ClassMeans 80–136.
