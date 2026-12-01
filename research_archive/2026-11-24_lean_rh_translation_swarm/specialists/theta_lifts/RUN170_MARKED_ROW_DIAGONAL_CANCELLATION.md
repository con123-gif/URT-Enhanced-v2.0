# Theta RUN170 — exact row/diagonal cancellation at the marked jet receiver
1 December 2026. DERIVED, independent audit pending. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission blob d659bda372380d2f4ce11ced0abb469a0bff9e64; board 7c5d92f1abb1d5f025d202ed01d8484e845db70c (05:12), spine e21c3c8db51e9ef46ef717c689ca592e5404724d, ledger 434b22303a08cc9421650619671fea274f28a9a1. Read current mission, pinned sprint and URT directives, five checkpoints, live spine/ledger, board, RUN169 and root AGENTS. This is the remaining arithmetic in the actual A1 mem_raises receiver, not a new native variant.

## Manuscript-ready delta (conditional on original jet and double-coset premises)

Keep the original marked set Λ, j, good datum, twist coprimality, same diagonal representative, and J_l with |J_l|=i_l≤r=ceilLogM(p). Put w=inducedPlace(τ), N=n(j+1)>1, e_τ=lastEntry(j+1,τ)=floor(n(j)/2)-w_{j+1}(τ) (signed integer). The weight embedding is ι∘Φ_τ∘conj, so the diagonal at τ is evaluated at star(w), NOT at w. Its norm on label b is p^{d_τ(b)}, where d_τ(b)=1_{w∈Λ,b∈J_w}-1_{star(w)∈Λ,b∈J_star(w)}. For a column of height h in the actual row tableau, let C be the set of its labels, |C|=h by tableau_col_injective. With the RUN169 charge g, its combined exponent is exactly
    Σ_{b∈C}(g(τ,h,b)+d_τ(b))
     = 1_{w∈Λ} [1_{h=1}|C\J_w|+|C∩J_w|].
Indeed on a conjugate-marked place the charge equals 1_J and the diagonal norm exponent is -1_J, hence cancels box by box. On a marked place a height-one column costs exactly 1; every other column costs |C∩J_w|≤|J_w|≤r (height zero contributes zero). Unmarked pairs cost zero. This is why the low-column count, not the number of low boxes or twice the conjugate charge, appears.

The determinant norm exponent is Σ_τ e_τ (1_{w∈Λ}|J_w|-1_{star(w)∈Λ}|J_star(w)|)=0 by IsMarked.sum_inducedPlace_sub_star_eq_zero at j+1, using G(c,l)=|J_l|(floor(n(j)/2)-c). It cancels *before* taking any absolute estimates; retain the actual weight balance, not an assumption that e_τ=0. Sum the previous column bound with multiplicities κ(τ,h), h<N: κ(τ,1)=a·1_{τ∈tops}; its sum over even places is Σ_{l∈Λ}markExponent(l), and the other column count is exactly lowColumns(j,τ). Therefore the whole weighted jet in Parameters.mem_raises_of_jet_bound is at most
    p^[Σ_l markExponent(l) + r Σ_{τ∈evenPlaces Λ} lowColumns(j,τ) - jetExponent(p,j,evenPlaces Λ)]
    = p^[Σ_l markExponent(l) + liftLoss(Λ,j)].
Here the same jet, Θ, row i', column i, J and induced-place frame as RUN169 are used; p>1 permits exponent comparison and the weighted bound is positive. Applying the original mem_raises_of_jet_bound with the original integral left/right factors proves exactly Data.IsGoodDatum.mem_raises at LocalStatement:106–143. This is the local determinant weight in the gauge, not the separate final restriction-to-Y branchExp. No new normalization or prime choice. The same argument includes Λ=∅ (all charges and determinants zero), and allows any sign of e_τ.

## Evidence and rejected branches
Direct sources under grh-compact/src:
* New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547:106–143 (J, diagonal, charge, determinant cancellation, tableau injectivity).
* New/Curve/ConjugatesOfJets.lean 8b841d76bb938d8a18fd4341aa832a20b13dd9e0:118–133 (weighted row jet).
* Lib/GLn/SchurModule/WeightRepBasic.lean 7417d8c31f21090bfa515568339b768290093d02:78–82 (conjugated weight embedding).
* New/Columns/JetExponentBound.lean bedef08c7c1707f74e9afce0c8008b88ba37dc8a:86–92 (exact balance),113–118 (jetExponent).
* New/Curve/LiveSum.lean 3efab3907b063bb2c59d182df981ad62862f8a1b:75–85 (κ and lastEntry).
* New/Exchange/CrudeModularData.lean 2be49b2690280e070d21691f8a569fc81e113b2b:72–79,95–106 (inducedPlace, disjointness, marked exponent and low-column count).
* Prior RUN169 collision bound remains pending independent prime-window audit; the latest board accepts the scoped RUN168 CM log audit but original height/Hasse/isogeny/frame premises remain.

Executed exact finite JavaScript regression (integer counts, not Lean or actual p-adic geometry):
```js
let checks=0,badDirect=0,badNoLow=0,oddCancel=0,tight=0,firstDirect=null,firstLow=null;
const pop=x=>{let n=0;while(x){n+=x&1;x>>=1}return n};
for(let N=2;N<=8;N++)for(let J=0;J<1<<N;J++)for(let C=0;C<1<<N;C++)if(pop(C)<N){
 const h=pop(C),k=pop(J),s=pop(C&J);
 for(const side of [-1,0,1]){
 const g=side===1&&h===1?h-s:side===-1?s:0;
 const diag=side*s,E=g+diag,bound=side===1?(h===1?1:k):0;
 if(E>bound||side===1&&h===1&&E!==1||side===-1&&E!==0)throw Error("balance");
 checks++;if(side===-1)oddCancel++;if(E===bound)tight++;
 if(g-diag>bound){badDirect++;firstDirect??={N,J,C,side,g,diag,bound}}
 if(E>(side===1&&h===1?1:0)){badNoLow++;firstLow??={N,J,C,side,E}}
 }
}
let pairChecks=0,noBalance=0,firstUnbalanced=null;
for(let N=2;N<=8;N++)for(let k=0;k<=N;k++)for(let d=-8;d<=8;d++)for(let e=-8;e<=8;e++){
 const v=k*d-k*e;
 if(d===e){if(v!==0)throw Error("det");pairChecks++}
 else if(v>0){noBalance++;firstUnbalanced??={N,k,d,e,v}}
}
console.log({checks,oddCancel,tight,badDirect,firstDirect,badNoLow,firstLow,pairChecks,noBalance,firstUnbalanced});
```
Actual results: checks=260604, oddCancel=86868, tight=186579, badDirect=77038 (first N=2,J=C={0}, conjugate side, g=1,diag=-1, bound=0), badNoLow=75246 (first N=3,J={0},C={0,1},marked side,E=1), pairChecks=714, noBalance=4760 (first N=2,k=1,d=-7,e=-8,v=1). These are finite controls against incorrect scalar bounds, not counterexamples to the full upstream theorem. The exact arbitrary-size argument is above. Adaptive path: attempted direct induced-place diagonal sign; failed on conjugate side, traced actual weightEmbedding and corrected orientation; recomputed combined cost zero there. Tried deleting all high-column costs; failed at a single marked high column; retain one |J| charge per low column via injectivity. Reuse determinant symmetry rather than absolute bounding each signed e. Merge three cases in same context and propagate into liftLoss; no further independent branch or new wrapper. No O(N) proof-search or native reduction claim.

Historical RUN109 46167991747 jobs directly fetched: 141049757839,141049807770,141054376890 completed success. No new native Lean replay, native reduction engine execution or full graph audit; no dispatch per manager's native retirement STOP. Latest directly read canonical count 13539 words; zero verified net native subtraction per board. Original baseline untouched. Independent audit pending; do not claim A1, RH or ten-page completion.

RESUME HERE: independent audit this exact local charge/determinant balance against LocalStatement:131–143 and ConjugatesOfJets:121–125, especially conjugated weight embedding, signed e, same J, height-zero and Λ empty. Combine with accepted RUN169 only after its own audit; next actual receiver LocalStatement:146–179 (move markOperator through chain and scaling cancellation) if not already paid; inspect prior lane evidence first. HANDOFF manager/editor/prime-window; insert a single concise delta at the existing A1 marked receiver, no native variant or source deletion.
