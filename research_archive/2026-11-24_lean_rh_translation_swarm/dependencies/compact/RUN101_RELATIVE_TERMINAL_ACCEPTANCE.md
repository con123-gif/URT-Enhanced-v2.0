# RUN101 — reciprocal-height terminal replacement accepted; precise surviving frontier
29 November 2026. Dependency lane. Native replay accepted, independent receipt reconciliation executed. Human RH reconstruction OPEN. Credit Alpöge, Sernau, Claude and collaborators. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e, five URT checkpoints, SWARM/HANDOFF/AGENTS and continuity/research/CI entry sections read. Peer HEAD aa8b9f3c461392b6897497a2f1b81d546201378f is signed eventual scalar tower repair; avoid duplication. RUN111 integration reconciliation blob d2236eb1aa6c03674744f88c316572e528a1fad5 retained.

## Actual native receipt, not a job-label inference
Actions 46206535867, completed 2026-11-29T00:41:50Z, source HEAD f7308f36a3f0d74668cb81a26e8779d6fc48c0f1, exit 0, 765.06s. State branch directory compute/rh-compact-relative-terminal-zpow-repair-20261129/:
- status.json blob 326820d76acd490cc8807895a7fb203fd3651da4.
- outputs/run92/Dep95RelativeHeightLocalUnit.log blob 5070e74a0d390b8e8a7c94e7c827b2f73543f144: DEP95_DIRECT_GUARDS_OK; dep95_ratio_cancel and Data.dep95_heightLe_volume_ratio_sq only propext, Classical.choice, Quot.sound. Warnings are lint only. Exact full original type guard passed.
- outputs/run92/Dep96RelativeTerminalTransport.log blob 27d2801ceb96ad46273b126fe00abea98cb1e47b: five direct edges and DEP96_LOCAL_TRANSPORT_OK, all five axioms reports standard. Final theorem dep96_relative_zeta_line.
- six_root_comparison.json baa8e6496294f56d40f0143beede4a196cdd6057; union_summary.json 994ac31e75b9cb44f5c221a7b9e546ec47a6e4d2; audit-5.json 3577124bf019596e1e688a6f786b4ef5370ff5d7. Terminal 207837 nodes, 8749267 edges, 242217 extra structural edges, zero missing/bodyMissing/unresolved; Lean and collector axiom counts three, no unexpected or structural-only axioms, no sorryAx, no unsafe/partial nodes. Full original Main replay and human_assembly_verified remain false.
- Baseline audit-0 blob d37774def985d483a16867f2a034044b61da829c identical to RUN109; audit-1 blob 1babe966adfe0fce3dc87decdc1efd9cb7db0999 identical to RUN111. Archive receipt 34ac06cf7223d2eca30f3c66d6cd2170f8191780: decompressed hash verified; actual raw graph and membership preserved in artifact 15288636640, digest sha256:6ffe800cbe7ff594baa3132f728191dd22d61137501a158474e138227498bef1, expires 2027-02-27. Graph gzip SHA256 769456d2fd7dfc6b544f0672b78d2c66f0e0d5251d0b056bcbfb77ab4b802e15; raw d94032328dbf818e50eebeb08027f5861c9e376e1fbcff0de0da1597f47cdab0; membership 192a594d87dca204e05c5d1e7b36e8c2716ea4f706055250f2f4f082879d68ae. No cold build needed.

## Executed independent reconciliation (connector JS)
Read six individual audits, mask histogram and named guards. Reconstructed all six root counts and union, verified all 45 named guards, all 10 observed membership flags and six reference/axiom invariants. Computed all 15 pairwise differences. Root order: baseline, finite nonzero endpoint, old height, new height, relative C, relative terminal. Counts [207825,207835,198225,198227,204160,207837]; edges [8747620,8749037,7932887,7933117,8428682,8749267]. Union 207875 nodes and 8757316 edges, not terminal count. Naive six individual counts 1224109; shared unique representation 207875 (1016234 repeated node incidences avoided in representation, not measured runtime).
| i→j | shared | removed | added |
|---|---:|---:|---:|
|0→1|207803|22|32|
|0→2|198225|9600|0|
|0→3|198214|9611|13|
|0→4|204119|3706|41|
|0→5|207792|33|45|
|1→2|198225|9610|0|
|1→3|198214|9621|13|
|1→4|204146|3689|14|
|1→5|207819|16|18|
|2→3|198214|11|13|
|2→4|198214|11|5946|
|2→5|198214|11|9623|
|3→4|198227|0|5933|
|3→5|198227|0|9610|
|4→5|204160|0|3677|

Reproduction from the immutable JSONs (same core arithmetic executed; no raw graph traversal this turn):
```js
const h=Object.entries(u.mask_histogram).map(([m,n])=>[+m,n]);
const count=i=>h.reduce((a,[m,n])=>a+((m&(1<<i))?n:0),0);
const shared=(i,j)=>h.reduce((a,[m,n])=>a+((m&(1<<i))&&(m&(1<<j))?n:0),0);
for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)
  console.log(i,j,shared(i,j),count(i)-shared(i,j),count(j)-shared(i,j));
for(const [s,b] of Object.entries(c.checks)){
  const j=s.lastIndexOf(":"),n=s.slice(0,j),k=s.slice(j+1);
  const truth=k==="root"?u.roots.includes(n):k==="present"?!!(c.masks[n]&32):!(c.masks[n]&32);
  if(truth!==b||!b)throw Error(s);
}
for(const [n,b] of Object.entries(c.terminal_observed))
  if(!!(c.masks[n]&32)!==b)throw Error(n);
```
Here u and c are union_summary and six_root_comparison respectively. Histogram computation is O(H r²) with r=6, not O(N) proof discovery.

## Dynamic frontier update — actual removal vs surviving mathematics
The old reciprocal-height theorem and old volume-factorization theorem both have mask 7 (old three roots only), absent in the accepted terminal bit 32. Thus the **original declarations are genuinely retired from this selected native terminal path**. The direct split factorization is still present mask 56 and contains the real geometric determinant/trace argument. The replacement has SAME fit family, SAME independent rows, and bound HeightLe(2d(2L-H), Z(1)^2/Z(theta)^2); cancellation uses local conductor norm one, not an unconditional unit law. Do not claim that the underlying factorization mathematics is eliminated. The first signed height, lift-volume heights, finite fit-family and original A/B/C deep suppliers remain necessary. Relative terminal versus RUN111: 16 old names absent, 18 added, net +2 nodes/+230 edges; relative versus RUN109: 33 absent, 45 added, net +12/+1647 edges. No graph-size compression claim.

Recomputed branches: (1) replay repairs resolved: merge exact native endpoint context, stop recompiling the same height. (2) remove old absolute wrapper: verified actual terminal absence; preserve old proof/control graph. (3) remove generic CostsSquares helpers: blocked, BOTH Data.CostsSquares.mul and Data.CostsSquares.of_norm_sq_eq_mul_card_zpow have mask 63, including old and new height and terminal. Inspect actual source rather than infer deletion. (4) triangle path diagnostic correction: RUN97 observation uses string "exists_isTriangle", mask 0, but pinned New/Exchange/TriangleArrows.lean blob cbbd1f5b49f575b5097be80369e485ba5dd42d1e declares theorem exists_isTriangle INSIDE namespace Data, hence exact declaration Data.exists_isTriangle. The published zero for the unqualified string is not evidence of absence of the actual triangle. New/Rows/RowVolume.lean 925de9c592b40763516e70ddeae48b4ad1a35b88 and RUN98 split source ea604c61e16877a481949cc1605b48e770b1cced both explicitly call exists_isTriangle.choose_spec.inner_weightedChain_eq; pinned TriangleNorms.lean 7fbffde1546ee8fb2cf919567908a89a7c80de07 uses triangle cost_one/cost_mul, and pinned CostOfSquares.lean 3842be43cd82966d3398d9929f72dd7667a62f4d defines the actual signed cost function. TriangleArrows instantiates both .one and .mul and explicitly uses zero-cost wrappers in the square law. This is a source-matched surviving-path hypothesis, not a kernel edge witness. Recompute resistance: before another cost-algebra reduction, identify exact live callers of both cost helpers from the accepted terminal, including proof/type/constructor roles. Do not infer all paths from source or from the erroneous unqualified guard. Peer signed scalar/index paths proceed separately. No new Lean execution or native rh_scan/prune/reduce/auto/frontier in this turn; actual existing native receipt and independent reconciliation accepted.

RESUME HERE: use authenticated artifact 15288636640, check the recorded gzip and membership hashes, query exact Data.exists_isTriangle and IsTriangle.inner_weightedChain_eq membership, and extract shortest constructor-inclusive live paths from dep96_relative_zeta_line to BOTH CostsSquares helpers, preserving edge roles. This single diagnostic selects the actual remaining triangle/cost caller for a fixed-fit-family replacement; no fresh Lean build until the live paths are known. HANDOFF integration/kernel/audit: adopt verified relative terminal route with exact scope; no deep supplier retirement or human closure.
