# Theta RUN171 — exact marked jet to ordered-chain receiver
1 December 2026. HUMAN DERIVED, source-matched conditional composition, independent combined audit pending. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Read mission d659bda372380d2f4ce11ced0abb469a0bff9e64, pinned sprint 6369213f and URT 915f23be, five checkpoints, manager board be762e5c8e6ae0e8b0dc125d8e3f719997f1c344 (06:16), spine 87466d79b66f011e5efcb756f1f8aa4b2aaf1125 and ledger ec4931ca7fc959731744de055464c01733136b3c, AGENTS, swarm/handoff/expansion. Reuse RUN137 four-branch prefix, RUN169 accepted collision audit 658dc0721788e3f70672ab98aea0323ef48e9547, RUN170 fcdc0295b3e4c7d84280989a2dd52e31438ec06a (independent audit pending). Do not rederive collision or single-mark index.

## Manuscript-ready bridge at the existing A1 marked receiver (not a second route)
Fix the SAME good Ψ, coprime twist, p, marked Λ, j, local J and diagonal representative of RUN170. With A_l=markExponent(l), r=ceilLogM(p), ev=evenPlaces Λ and N=n(j+1), the combined row/diagonal cost is at most Σ_l A_l+rΣ_ev lowColumns: the conjugated embedding cancels odd-place charges boxwise, a marked height-one column costs one, other columns cost at most |J_l|≤r by column injectivity, and height zero costs zero. Signed determinant weights cancel by the original IsMarked.sum_inducedPlace_sub_star_eq_zero, not by separate absolute bounds. Subtract jetExponent(p,j,ev); applying the original standard-data/jet raising supplier with the same left/right compact factors gives mem_raises with exponent Σ_l A_l+liftLoss(Λ,j).

Use the coefficients c_i of exists_hecke_transfer, uniform over x∈supp Ψ and integral for j<m. Put δ=deltaP(p), s_l=p^(A_l−δ), Y_l=p^A_l T_{l,r}. For a duplicate-free ordered list L of marked places, move its operators to the j-th datum by induction, starting with t_∅=1 and setting t_(l::L)=(Σ_{i≤r}s_l c_i T_{l,i}^{datum})t_L. The prior list omits l, so compact invariance at l survives; commutation with the G_f×Kf actions uses the original local compact/equivariance lemmas, not commutativity of arbitrary Hecke operators. The transfer identity pays p^δ, so s_l p^δ=p^A_l and k.lift(t_(l::L)Φ,C_j y)=C_(j+1)(Y_l (∏_L Y)y). In the translated raising bound g_l=1 on the moved list; a summand of T_{l,i} inserts at l a representative of the original basic double coset, with the other components unchanged. Apply the prior-list bound to that tuple. The norm |s_l c_i|_p≤p^(δ−A_l) and ultrametric sum closure add only δ−A_l to the exponent. Thus the exact list invariant is

    E(L)=liftLoss(Λ,j)+Σ_{l∉L}A_l+|L|δ.

For the full list, every A_l cancels. Use the SAME t_j for all x and the original j<m chain raising and restriction-to-Y lemma (distinct from the determinant cancellation). Induct on j, in the original order, to identify the modified j-stage chain with the original chain on Y^j v, Y=∏_Λ Y_l; no arbitrary commutation. It follows that GaugeLe 1 p^[Σ_{j<m}(|Λ|δ+liftLoss(Λ,j))] Bμ(Y^m v) for integral v. For a full mark put T=#(tops∩ev)a/x₁. Inertness makes (1−χ)/2=1, the collision sum is zero, and the original scalar suppliers give |Λ|δ+rΣ_ev lowColumns≤loss/m+T and jetExponent≥gain/m+T−loss/m (using le_loss). Subtract before estimating: the identical T disappears and each j contributes at most (2loss−gain)/m. This gives exactly the full-mark gauge used in RUN137, without changing its index or submodule. The empty-list case gives E(∅)=liftLoss+Σ A_l; an empty marked set uses the original unserved/collision branch, not the full-mark gain estimate.

## Source and live obligations
New/Columns/LocalStatement.lean blob 9d5bd0d698b0db2850cbd306d8d400d7e99a3547:50–99 (uniform integral Hecke transfer and spherical input),106–143 (same local jet receiver),146–179 (ordered list induction, off-list support and scalar norm),184–196 (chain and restriction),254–260 (full-mark scalar receiver). New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a:30 (le_loss),49–53 (conjugate place),86–92 (signed determinant symmetry),106–118 (mark operator and jet exponent),148–151 (full-mark zero collision),168–204 (jet lower bound),208–221 (low-column/δ upper bound). RUN76 exact transfer coefficient extraction is prior prepared evidence, not native acceptance; reuse it. Keep original good datum, p/level restrictions, standardData, normal form/CM, all compact and local Hecke transfer premises, exact original weight/diagonal, integral columns, uniform coefficients, no duplicate list, full-mark versus unserved scope and restriction lemma. No claim of proving those suppliers afresh. Next missing human suppliers include the quantitative scalar bounds at 168–221; distinguish their application above from their proof.

Adaptive navigation: first merge RUN169 and RUN170 only in their shared context; do not charge conjugate columns again or reopen accepted collision derivation. After obtaining mem_raises, compare bounding each A_l independently with exact transfer normalization; the latter cancels A_l for each moved place, reducing remaining cost obligations to δ, lowColumns and jetExponent. For full mark, cancel T before bounding. Reject reversed scalar sign and reordering of arbitrary matrices. No general O(N) proof search claim; no new wrappers, no native graph rescan or deletion. Manager/editor: this fills the actual marked gauge link in existing A1, replace/merge the relevant conditional statement once after audit, not a parallel proof.

## Executed finite controls (JavaScript, not Lean)
```js
let checked=0,wrongSign=0,missing=0;
for(let n=0;n<=5;n++)for(let d=0;d<=5;d++)
for(let a=0;a<=7;a++)for(let b=0;b<=7;b++)for(let c=0;c<=7;c++){
 let A=Array.from({length:n},(_,i)=>[a,b,c][i%3]);
 let base=A.reduce((s,x)=>s+x,0),E=base;
 for(let k=0;k<n;k++){
  E+=d-A[k];
  if(E!==(k+1)*d+A.slice(k+1).reduce((s,x)=>s+x,0))throw Error("prefix");
  checked++;
 }
 if(E!==n*d)throw Error("terminal");
 if(base+A.reduce((s,x)=>s+x-d,0)!==n*d)wrongSign++;
 if(base!==n*d)missing++;
}
const mul=(a,b)=>[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]];
const eq=(a,b)=>a.every((x,i)=>x===b[i]);
const I=[1,0,0,1],Y=[1,1,0,1],Z=[1,0,1,1];
let ordered=mul(Y,Z),reversed=mul(Z,Y),pow=I,seq=I;
for(let j=0;j<5;j++){pow=mul(ordered,pow);seq=mul(Y,mul(Z,seq));if(!eq(pow,seq))throw Error("ordered");}
console.log({checked,wrongSign,missing,ordered,reversed,orderCounterexample:!eq(ordered,reversed),stages:5});
```
Executed: checked=46080, wrongSign=14380, missing=14380, ordered=[2,1,1,1], reversed=[1,1,1,2], orderCounterexample=true, stages=5. These are scalar/order regression controls, not tests of the actual theta kernels. Historical RUN109 jobs 141049757839,141049807770,141054376890 fetched directly: completed success. Manager records actual C1 reduction 13539→13446 words (13451 after metadata), verified native subtraction zero. No new native compilation, CI dispatch, rh_scan/prune/reduce/auto/frontier execution or terminal retirement. A1 remains OPEN human suppliers, RH and ten-page target outstanding.

RESUME HERE: independent combined audit of this link with RUN170 at LocalStatement:106–196,254–260; then inspect original scalar supplier JetExponentBound:208–221 and reconcile prior evidence before deriving the first unpaid inequality. HANDOFF prime-window/manager/editor. Preserve frozen RUN109 and accepted descendants.