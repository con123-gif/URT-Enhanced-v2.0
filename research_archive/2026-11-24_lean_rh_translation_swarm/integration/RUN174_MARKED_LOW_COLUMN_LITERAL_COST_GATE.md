# RUN174 — actual marked-low-column native literal gate
1 December 2026. Integration lane, manager 08:12 assignment. No native patch meets the positive-net gate in this cycle; source and scalar guard checks actually executed. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Intake: latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, pinned sprint 6369213f644dce0fd862090490e048b4723ba17e blob 1bcc460bf4a9049ab7897dba26b610ab463236ec, lightning 915f23bed902066111065dbdf0c5c3342d15fb52 blob c894234c49cf82dac100631755fe71fc01127a7b; five linked checkpoints fetched. Manager board 4fa3d63996292eb20243e28d92151590367b597d, ledger fdc9cdf394df93ed64cb9d6d20c7bafa07a29073, spine 4fa82ef615bfd42793719b54b4f68c21cc723a96 directly counted 13474 whitespace words. Editor's exact 27-word C2 subtraction is already applied; do not repeat. AGENTS and swarm protocol fetched. Reuse RUN63 source b4dba667bafbbdf8bb997c403d4be105541fe2e9, upper audit e51d31f3d940475e00673ee2c8716c5421cf887b and lower audit 38901955be36259c0b2200a3b3b8d3394dfcb1f9; no duplicate theta derivation.

## Actual same-scope cost
New/Columns/JetExponentBound.lean blob bedef08c7c1707f74e9afce0c8008b88ba37dc8a, Data.IsMarked.sum_lowColumns_le:208–221. Exactly 14 nonblank code lines (942 characters, 145 whitespace tokens including statement, no trailing newline); same statement occupies 3 lines, body 11. Positive net ceiling 13 total / 10 body with unchanged statement, counting all extra helpers/imports; no whitespace packing or tactic hiding. Existing split:
- 208–210 unchanged signature.
- 211–214 4 lines aggregate, loss bound, cardinalities, deltaP.
- 215–216 2 lines lowColumns bound and nonthick specialization.
- 217–218 2 lines nonempty served data, p≤m branch.
- 219–221 3 lines p≥m branch including actual orbit/class guard.
The current proof already performs the RUN63 §4 scalar argument in one aggregate rewrite, without an extra helper. The generic helper marked_budget at the end of RUN63 assumes its two partial inequalities and loss budget; it supplies neither the orbit guard nor the partial estimates. Adding its four-line declaration and invocation without paying all three original premises is not subtraction. No helper replacement staged.

## Adaptive route and exact obstruction
Fix the original p, [Fact p.Prime], [PadicPlace p], j<m, H:IsMarked Λ. CrudeModularData.lean 2be49b2690280e070d21691f8a569fc81e113b2b:77–95 makes served conditional on NONEMPTY Λ, evenPlaces means inducedPlace σ∈Λ (not union with conjugates). Nonempty even membership discharges this premise locally. H.nonsplit remains unconditional even for empty Λ. Let R=ceilLogM(p), W=a/x₁, u=a/(pm), E=x^60. The exact receiver needs R·lowColumns≤u+1_top W at every even place. Existing nonthick guard bounds lowColumns≤W+E; R E≤u/2 and R W≤u/2 when p≤m. For p≥m R=1 and served gives o₀≤R, hence o₀=1 and every even place is a top by the same induced prime/orbit and place-class kernel. Thus the large-p guard cannot just be replaced by a magnitude estimate on W.

Alternative local routing: split R=1 rather than p≤m. Because m>1 and p prime, R=1 iff m≤p; in the R>1 branch p<m and the original small-p estimate applies. In the R=1 branch the exact same o₀ and orbit proof is still required. This is equivalent under the native premises, not a new theorem or a reduction. No shorter complete body located. The scalar aggregation branch still needs all estimates and both cardinalities, including empty Λ. Switching to the audited lower jet estimate cannot provide an upper bound on lowColumns; the two quantities occur with opposite signs only at the actual downstream caller.

New/Columns/LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547:254–260 consumes this upper theorem AND le_jetExponent:168–204 of JetExponentBound, with full-mark collision zero and le_loss. Preserve the full mark, coprime twist and original norm/ordered-product premises. Empty-mark caller 262–268 uses le_jetExponent separately; p^jetCeil caller 270–278 uses that route and collisionSum_le. No retirement of either scalar theorem or their suppliers, no claim exhaustive minimality. Prime-window owns human literal pricing after lower audit; no parallel manuscript edit.

## Executed finite guard checks
Exact BigInt synthetic data (NOT admissible D; only verifies the local scalar logic and tests consequences of deliberately relaxing numerical/geometry guards). Reproduce:
```js
let cases=0,small=0,large=0,eq=0,missingTop=0,missingSmall=0,missingNonthick=0,empty=0;
const clog=(p,m)=>{let r=0n,z=1n;while(z<m){z*=p;r++}return r};
for(const m of [2n,4n,8n,16n])for(const p of [2n,3n,5n,7n,11n,17n,31n,101n])
for(const x1 of [128n,1024n,8192n,65536n]){
 if(p>=x1)continue;
 const R=clog(p,m),a=p*m*x1*100n,u=a/(p*m),W=a/x1,E=u/(2n*R);
 for(const top of [false,true]){
  if(p<=m&&2n*R*W>u)continue;
  if(p>=m&&!top){if(R*(W+E)>u)missingTop++;continue;}
  if(R*(W+E)>u+(top?W:0n))throw Error("valid");
  cases++;if(p<m)small++;else if(p>m)large++;else eq++;
  if(R*(2n*W+E)>u+(top?W:0n))missingNonthick++;
 }
 if(p<m&&2n*R*W>u&&R*(W+E)>u)missingSmall++;
 if(0n>u)throw Error("empty");empty++;
}
console.log({cases,small,large,eq,missingTop,missingSmall,missingNonthick,empty});
```
Output actually executed: cases=158 (small=74, large=80, equality=4); missingTop=13, missingSmall=7, missingNonthick=19 violations in relaxed controls; empty=128 scalar checks. These are not counterexamples to the native theorem or full admissible-data bounds. The top and scale relaxations specifically show why the selected pointwise estimate cannot be inferred from W+E alone. E chosen as floor(u/(2R)); only maximal allowed low count tested; lower counts follow monotonicity. For a direct top-guard control m=4,p=101,x₁=128 gives R=1, W/u=404/128>1, so at a hypothetical non-top even place W already exceeds u. Such a place is excluded by actual marked geometry. Empty checks are trivial and not independent Lean proofs.

## Native receipt and disposition
Directly fetched persisted compute/rh-compact-urt-native-endpoint-join-20261128/status.json blob b79fa2f7645c9a43ba4568bea712d13dbb1a847c: status pass, rc0, 928.49s, 2026-11-28 17:15:03Z; run 46167991747 jobs 141049757839,141049807770,141054376890 all completed success. Historical only. No new Lean build or dispatch, native rh_scan/prune/reduce/auto/frontier or terminal graph replay in this cycle; no actual native subtraction. Preserve all original and reduced graphs and axioms. No broad complexity or proof-discovery advantage claim. RUN173 height gate 53→≤52 remains blocked, not reopened. Human A1–C3 OPEN, D/E conditional, ten-page goal unmet.

RESUME HERE: return exact 14→≤13 marked upper gate to manager; do not dispatch or reopen this scalar lemma absent a complete smaller same-statement patch. Next manager-selected live receiver must have a demonstrated positive-net candidate or genuine gap payment. Coordinate with prime-window and editor on the already audited lower/upper cancellation; no duplicate edits.
