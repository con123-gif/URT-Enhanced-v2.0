# RUN155 — original-root declaration-block subtraction gate
30 November 2026, URT lane; manager 13:13 GMT assignment. Source-matched obstruction and executed local source-count/edge-propagation checks, not a new mathematical theorem or native replay. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 97eb241a110598707c2a74f28659c6e1962e1619, spine 52f97ca182b9a78a03852ad63f8ab0cffe5c88fa, ledger 9d03274548a052e1fb219ffef968a0830d88dbc5, SWARM_PROTOCOL, root AGENTS (RH subdir AGENTS 404), five lightning checkpoints and relevant manuscript/receipt sections. Follow RUN154 and RUN127 module census (script a590c4a193701bc297ebc08902362eca980d03f6) without repeating full census or reopening prior mathematical audits.

## Exact candidate inventory
Source blobs fetched directly at pin: Main.lean a5d8389131c985a0b54ce5b0e778ee5c8126a997; New/Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65; New/Endgame/LongForms.lean 9eff36cf003ac398fbd24361e80e95a03d0b0e05; New/Selmer/FitTwistsExist.lean da769eba595af2f883eed9b82dbd322a521aea14. Counts executed in JS over actual fetched texts using nested block comments, line comments, strings/escapes, physical lines without terminal phantom line; same convention as integration staging.

| Block (inclusive lines) | Physical | Nonblank | Code | Explicit original caller |
|---|---:|---:|---:|---|
| LongForms 19–32, Data.heightLe_volume_ratio_sq | 14 | 14 | 11 | LongForms 69 |
| LongForms 39–58, Data.heightLe_volume_rows | 20 | 20 | 18 | LongForms 68 |
| LongForms 63–71, Data.integral_forms_long | 9 | 9 | 7 | New/Main 134 |
| LongForms 78–92, Data.exists_family_covolumeSq_le | 15 | 15 | 13 | New/Main 122 |
| FitTwistsExist 24–65, exists_isFitFamily | 42 | 42 | 42 | LongForms 66 |

Largest contiguous LongForms declaration block is 16–92 (including docstrings and include/omit commands at 34/73): 77 physical / 72 nonblank / 51 code lines. FitTwistsExist 20–65 including docstring: 46 / 45 / 42. Combined gross alternate-only candidate inventory: 123 / 117 / 93, of which 91 are actual declaration code and two context commands. Whole file totals LongForms 92 physical/58 code, FitTwistsExist 65/47; do NOT count remaining headers as savings. No deletion applied.

## Dynamic context-sensitive decision
The previous RUN127 census reports zero defining-module nodes for these two files in RUN132 terminal, but LongForms root counts 12,2,0,0,0,0 and FitTwistsExist 15,0,0,0,0. This is alternate-terminal absence, not original-root absence and not source-elaboration absence. Direct source provides a conservative explicit-call obstruction independent of missing original-root export. Starting from unchanged literal Main.lean:4, verify all eight anchors and propagate in the original scope:

    riemannHypothesis -> New.grh                    Main:4
    New.grh -> eventually_primeError_le_rpow        New/Main:190
    eventually_primeError_le_rpow -> star_inequality New/Main:165
    star_inequality -> Data.exists_family_covolumeSq_le New/Main:122
    star_inequality -> Data.integral_forms_long      New/Main:134
    Data.integral_forms_long -> exists_isFitFamily  LongForms:66
    Data.integral_forms_long -> Data.heightLe_volume_rows LongForms:68
    Data.integral_forms_long -> Data.heightLe_volume_ratio_sq LongForms:69

Executed eight exact line-anchor assertions and worklist reachability on these edges; nine distinct nodes reached, all five proposed declarations live in this explicit original-source subgraph. This is a lower bound on actual source elaboration demands, not a fresh kernel graph export. The other literal RH adapter New.zeta_zeros_on_line at Main:4 is deliberately retained; the graph only models the assigned two-file cut. Preserve original independence, n >= (1-4/b²) rowDim, index, all-conjugate covolume, same D, and fit family hypotheses. Retain both height bounds and both A/B suppliers; no weakenings proved here.

Recompute after opening each caller: Fit alone is blocked by integral_forms_long; removing just either height proof is blocked by the same caller; removing the entire LongForms block is blocked at two distinct star_inequality call sites. Merge the three dependencies of the same integral_forms_long only in the original context. The alternate scope's zero module count cannot discharge any of those explicit original-source demands. A transplanted alternate proof could change these demands, but requires a separately justified in-place replacement with same theorem and native closure, including actual source imports and elaboration users; not an alias to a verified alternate terminal. The 93 lines are therefore a gross inventory, not even an eligible unconditional cut, much less net savings. Do not stage this cut in original comparator. Full original-root graph is still missing; no incoming edges beyond the eight source anchors asserted. No theorem removal from archived fallbacks.

Corrected RUN133 selection_results.json directly read from cathedral-research-state/compute/rh-compact-run133-corrected-selection-20261129/outputs/selection_results.json blob 53b4688ca4d34dc4f3db8858b2d6437b187952: all seven restored; zero candidates, verified_net_reduction=false, eligible_for_cold_replay=false. Do not reopen those cuts. Historical native receipts directly reread job lists RUN109 46167991747 (141049757839,141049807770,141054376890), RUN119 46232195227 (141250255511,141250339798,141255322929), RUN132 46292558378 (141439225567,141439291679,141446926342): all nine completed/success. No fresh Lean build, full graph scan, or workflow dispatch. RUN132 native acceptance remains scoped to its alternate endpoint as described in integration/2026-11-29_RUN132_PARSER_TERMINAL_ACCEPTANCE.md. No O(N) general proof search claim.

Reproduce the local calculation: split each fetched UTF-8 source at newline, discard only final phantom empty line, select inclusive ranges above, count nonblank and noncomment nonwhitespace lines with nested /- ... -/ and -- comments and string escape handling. For each explicit edge assert its source line contains the given supplier token; initialize worklist with literal riemannHypothesis; mark each destination once, propagate its outgoing explicit edges. Do not interpret lexical absence as a cut certificate (RUN133 counterexample).

**RESUME HERE:** integration/kernel export literal original riemannHypothesis and New.grh from authenticated pinned native workspace with the existing constructor-inclusive exporter, not RUN132 aliases. Once that receipt exists, intersect these five named declarations with original and selected-candidate closure plus full staged source/elaboration callers, and review actual in-place replacement cost before considering any deletion; absent the receipt, retain all five and pivot on manager assignment to a shared supplier. Do not cold-build for this rejected cut or the prior 3-line output cleanup. HANDOFF manager/integration/kernel. Accepted net native source subtraction zero; independent human A1–C3 open, D/E conditional, ten-page proof not achieved.
