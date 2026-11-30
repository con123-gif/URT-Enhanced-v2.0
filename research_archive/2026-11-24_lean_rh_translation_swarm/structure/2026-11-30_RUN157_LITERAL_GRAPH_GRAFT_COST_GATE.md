# RUN157 — literal-root graph graft rejects the relative-height transplant
30 November 2026, URT lane, manager 15:15 assignment. Executed authenticated graph navigation and source accounting, not a new Lean proof. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Preserve all frozen baselines, no workflow edits or duplicate dispatch.

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager board e081fcbf0d50f5b0a399609004b66676ce8c8398, ledger d596382db687b3d7c2026f2c06b8194433541a08, spine and detailed manuscript excerpts, SWARM_PROTOCOL, root AGENTS, five linked lightning checkpoints, RUN156 3e2f3e6768f591916e8d101cf2d5b415424fd331 and kernel RUN129 6996e6f7b915c8fcadd330b6806846d933b7b949. Native RUN109 46167991747 and literal original comparator 46437806433 actual job lists rechecked: each 3/3 complete/success. The latter is cached original-entry replay, not full from-source rebuild.

## Actual graph computation
Downloaded two actual ZIPs and checked SHA256 (not inferred from prior prose).
- Original artifact 15389471717 ZIP 981412ad1881aaf8489d6fca213de48dd6962f790710ba4b350661209234c1e5; member job/outputs/literal/literal_main_union.jsonl.gz raw SHA256 7b82f4fc8de9256f6cf6117dda55f8807f7279f35459b75dfaa9ede9dc079efb.
- RUN132 artifact 15323328748 ZIP b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68; member job/outputs/run92/joined_root_graph.jsonl.gz raw SHA256 a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff.
- Parsed structured names and every edge role including constructors, parent, mutual blocks, rules, types and values. Original deduplicated CSR graph exactly 207754 nodes, 8738614 edges; fresh BFS from riemannHypothesis visits ALL nodes, agreeing with authenticated original bit-1 closure. Of these 37561 have module prefix New, Lib, Main, Statements (proxy for source-owned including generated names, not a lexical declaration count). Initial parse attempted wrong parent nesting; corrected and reran with exact edge and closure assertions.

Hypothetical suppress BODY-ONLY edges of the named theorem, retaining all type and structural edges. Recompute exact reachability; these are ceilings for that particular deletion-only intervention, not proposed proof replacements. The actual reverse callers and measured lost nodes:
| Supplier | Direct reverse callers (excluding self) | Total lost | Source-prefix lost |
|---|---|---:|---:|
| exists_isFitFamily | Data.integral_forms_long | 4782 | 3590 |
| Data.heightLe_volume_ratio_sq | Data.integral_forms_long | 1846 | 1361 |
| Data.heightLe_liftVolume_ratio | Data.heightLe_volume_ratio_sq | 1842 | 1357 |
| Data.heightLe_volume_rows | Data.integral_forms_long | 610 | 543 |
| Data.crude_rows | Data.heightLe_volume_rows | 576 | 531 |
| one_determinant | Data.heightLe_volume_rows | 25 | 3 |
| Data.volume_iota_eq_prod_liftVolume | Data.integral_forms_long; Data.heightLe_volume_ratio_sq | 32 | 28 |
| Data.short_forms | Data.exists_family_covolumeSq_le | 1476 | 1086 |
| Data.enough_forms | Data.exists_family_covolumeSq_le | 12 | 6 |

Joint hypothetical suppression of heightLe_volume_ratio_sq and volume_iota_eq_prod_liftVolume: 1888 total, 1389 source-prefix. Joint suppression of heightLe_volume_rows and heightLe_volume_ratio_sq: 2513 total, 1954 source-prefix, not sum of independent cuts. Joint short/enough: 1488 total, 1092 source-prefix. These are graph diagnostics, not actual deletions. Do not confuse one_determinant's small private closure with the importance of its proof.

## Adaptive actual-alternative graft, not assumed free deletion
At original Data.integral_forms_long keep its original type and every original edge except the two exact BODY-ONLY edges to Data.volume_iota_eq_prod_liftVolume and Data.heightLe_volume_ratio_sq. Add edges to the actual authenticated alternate Data.urt_chain_volume_ne_zero and Data.dep95_heightLe_volume_ratio_sq. Retain original graph records for all shared IDs; import alternate records only for new IDs. This conservative graph model does not establish elaboration, same-shared-body equality, or a valid replacement theorem. It tests if existing alternatives actually bypass deep suppliers without paying the larger transplant. Both removed edges checked body-only. The direct original caller is New/Endgame/LongForms.lean 63–71; preserve identical i, hn, I, hV, theta and product-formula height comparison. Original nonzero input is used only to simplify the reciprocal product to 1, whereas the quantitative estimate still needs the lift-height bound.

Actual recomputed closure:
| Graft at original C | Lost original | Added alternate | Net declarations |
|---|---:|---:|---:|
| Relative height + chain nonzero | 11 | 16 | +5 |
| Fused fit only (restore original two edges, replace exists_isFitFamily by exists_isFitFamily_finite_fused_run92) | 19 | 96 | +77 |
| Both | 30 | 112 | +82 |

For the relative graft the 11 lost names comprise the two named source declarations and nine generated proof/simp/match names in their two modules; there are NO deeper dead source declarations in this model. The 16 added names are the four named theorems (dep95_heightLe_volume_ratio_sq, urt_chain_volume_ne_zero, dep94_split_volume_factor, dep95_ratio_cancel) and 12 generated names. All three grafts retain Data.heightLe_liftVolume_ratio and Data.crude_rows. Thus recalculated resistance after testing the actual replacements is much worse than their free-edge-cut ceilings. Fit-only and joint graft do not supply proof of a positive net source candidate; do not count the generated fused fit proof as zero source.

## Exact negative cost for the relative-only literal transplant
Source read at original pin:
- New/Rows/RowVolume.lean 925de9c592b40763516e70ddeae48b4ad1a35b88 lines 37–58, original volume theorem, 22 code lines.
- New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05 lines 19–32, original ratio theorem, 11 code lines; 63–71 C caller, 7 code lines.
- New/Rows/LiftVolumeHeight.lean 87938141d4103b485fd5a7125721798f65f973f1 lines 103–127 actual retained deep quantitative supplier. Native New/Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65 lines 121–145 consumes original C unchanged in statement.
Actual literal alternative text counted from current repo (these are source previews corresponding to named graft suppliers; not asserting byte identity to the runner's generated text):
- dependencies/compact/RUN94_DIRECT_RELATIVE_CHAIN_HEIGHT.lean b7948c1a904e7d8043122323fb4cf2fa0877bbc9 lines 181–207: 27.
- dependencies/compact/RUN95_RELATIVE_HEIGHT_LOCAL_UNIT.lean 13ac1bc246fa825189f986c96c11824616be0974 lines 123–138: 16; 140–170: 31.
- integration/2026-11-28_URT_DIRECT_CHAIN_NONZERO.lean da755b6ca49f64b39a6c97c120ceb68b8f956cb8 lines 22–24: 3.
Gross 33 original lines vs 77 literal replacement lines, +44 BEFORE C caller editing, imports, or elaboration dependencies. Even giving away all seven original C lines as additional gross savings leaves +37, with no C replacement counted. Matched baseline 76144, optimistic partial candidate >=76181 in that deliberately favorable accounting. This is an exact blocker for this literal transplant, NOT a lower bound for an algebraically rederived proof. No positive patch submitted, no native source retirement. Existing paired first-height alternative explicitly calls D.crude_rows at 2026-11-29_PAIRED_C_CALLER_ALIAS_REPAIR.lean fd3d545283ab85e01f9e74dbb7d5473808f87b1e lines 119–128, so its apparent 543-node deletion ceiling is also not available by copying that existing proof.

## Reproduce graph result
Using Python orjson, NumPy, SciPy, zipfile/gzip: hash both ZIPs; stream graph raw lines into SHA256; for node records map tuple(map(tuple,id)) to integer IDs. Per node union type_constants, type_projections, type_literals, constructors, group, parent (list of names), mutual_block, quotient_package, plus each rule's constructor (single name), constants, projections, literals. Let K be these structural/type edges, V union value_constants, value_projections, value_literals; adjacency K|V. Deduplicate, CSR, assert exact original edge count and BFS closure. Build CSR transpose to recover exact callers. For hypothetical cut replace V-K edges by self loops and BFS. For graft, retain original adjacency for each shared ID, add alternate adjacency for IDs not present in original; assert every endpoint has a record; restore original C between options; assert removed IDs in V-K and add exact new IDs as above; BFS then compare sets with original closure. Source counts use nonblank lines excluding full line comments in selected ranges (no block comments in these excerpts); counts include declaration signatures. These were actual executed graph and lexical tests, not Lean compilation. Repeated BFS for bounded options is not a demonstration of O(N) arbitrary proof search. No exact source-deletion or new native verification claim.

**RESUME HERE:** keep the original literal source and all accepted alternate endpoints. At actual New/Endgame/LongForms.lean 39–58 target the one private high-impact supplier Data.crude_rows, not one_determinant or the already rejected relative transplant. Read New/Exchange/CrudeRows.lean and its GridMove/GridFirstColumns/RowsReached/RowLadder callers; seek direct completion of the SAME independent short family by a basis with the required archimedean and fit-uniform integral bounds, without the existing grid construction. The paired first-height proof retains this supplier; do not substitute it again. Supply an exact theorem with all quantifiers or first mathematical obstruction; compare real source cost before proposing replay. A1–C3 remain OPEN, D/E conditional, independent human assembly OPEN; ten pages not achieved. HANDOFF manager/integration/kernel.
