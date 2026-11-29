# Verified-alternative circuit optimizer — full RH
29 November 2026. User requests best optimized method, prioritizing subtraction and existing connections. This is a new exact finite OR-choice/AND-dependency graph optimizer inspired by URT; it is not the unmodified physical URT algorithm. Credit Alpöge, Sernau and collaborators for upstream proof. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; preserve RUN109 and every checked alternative. No new Lean compilation or proof discovery.

## Executed audit and search
Actual shared run 46232195227 artifact 15298799303, compressed graph raw SHA256 0c05b2c19c198d4dc1f3b9f99549d5bbfa3472fb031297ec0bcfdc813d2c4adb. Parsed 208021 declarations and 8779362 edges, zero unresolved nodes. All nine recorded root membership masks exactly matched independent BFS on constructor-inclusive graph. All nine audits: zero missing/bodyMissing/collectorUnresolved, three axioms, no nonstandard axioms, sorry or unsafe/partial nodes. Eight RH endpoint roots eligible; exclude run124_b4_squared_star, which is not a complete RH endpoint.
- 207770 declarations shared by every one of the eight verified endpoints; union 208019. Intersection alone is NOT a proof.
- Upstream project defined by New./Lib./Main/Statements module prefixes. Common core: 37475 upstream project declarations, 160624 Mathlib, 9671 other. This measures declarations, not source lines.
- Actual runtime 31.897 s including parsing, root verification and search.
- Three old/new theorem pairs have exact type/universe guards in accepted source: Data.finrank_rows_ne_zero -> Data.finrank_rows_ne_zero_run122 (RUN122 source f405ecd223c68f680e681875490f37a58c1ad299); Data.span_short_ramifiedColumns -> Data.run111_span_short_ramifiedColumns (RUN113 source 28f3085c45a2ee19d020566572093cafc94ddcd7); Data.heightLe_volume_ratio_sq -> Data.dep95_heightLe_volume_ratio_sq (RUN96 source 7317f31443d85b24124bd29b2d4f0b6aa034789d). Actual corresponding accepted compiler logs and root audit checked.
- Only proof-body-only incoming edges are eligible, respectively 8, 1, 2 in the union. Type/constructor/structural and recursor edges are retained. Individual candidate replacement closure does not contain the old theorem or affected callers. Enumerate all 8 binary combinations against all 8 complete roots, recompute exact transitive reachability, deduplicate shared costs. This is a finite exhaustive graph comparison; simultaneous edits are not compiled and no general joint noncircularity theorem asserted. Actual fresh native copies/transport overhead may increase counts.

| Verified endpoint | Total | Upstream project |
|---|---:|---:|
| urt_native_zeta_line | 207825 | 37524 |
| urt_finite_nonzero_zeta_line | 207835 | 37508 |
| run114_a2_zeta_line | 207845 | 37496 |
| dep96_relative_zeta_line | 207837 | 37497 |
| run116_a2_relative_zeta_line | 207847 | 37485 |
| run126_a2_b4_relative_zeta_line | 207906 | 37483 |
| editor128_paired_relative_zeta_line | 207868 | 37489 |
| run119_a2_b4_paired_relative_zeta_line | 207937 | 37475 |

Best by total declarations among all 64 modeled options: unmodified verified urt_native_zeta_line, 207825. Best nonempty switch option: same root with reciprocal height switch, 207834, i.e. worse by 9. Best by original project declarations: run119_a2_b4_paired_relative_zeta_line with old row positivity redirected to existing run122 alternative: 37417 upstream, 207879 total, -58 vs its parent. Same switch at run126 yields 37425 upstream and 207848 total (-58). These last two are prospective exact graph counts, NOT verified terminal reductions. RUN129 already proposes proof-only comparison-forms transport: reuse it; no duplicate build or new proof of positivity. Do not revert RUN131/RUN132 human consolidation to baseline merely because of a dependency count metric. No actual net reduction beyond the frozen baseline established.

## Optimizer rule and next action
Select OR among whole accepted equivalent proofs; preserve AND of every required premise. Cost of a route is size of its dependency UNION, not sum of independently scored subproofs. Keep Pareto distinction between original project, external libraries, total reachable declarations and human page count. Reject a change for the total-size objective when it adds net dependencies. Reevaluate costs after a successful native transport. No threshold or current concentration may discard a required premise. Only the tested finite portfolio is optimized; no claim of global proof minimality or general O(N) proof search.

The already accepted geometry route (separate artifact 15299605688, run 46232703813, dep105_relative_zeta_line 207860) also exceeds baseline count per its receipt and is outside the enumerated eight-root candidate graph. Keep its useful local results. Next target actual term-level dead binder/let elimination using native Lean and existing rh_prune; graph-level alternatives alone are almost identical at scale. Do not divert ongoing workers, edit workflows or repeat hypothetical 50% cuts. Retain actual same-context comparison-forms transport in existing integration run.

Local executed code and result: /mnt/data/urt_verified_route_optimizer.py, /mnt/data/urt_verified_route_optimizer.json. JSON SHA256 65cf572c137183dd93d41f16adc369a0b1be1e9217f84dd9703b8a342cb20af4. This commit records results and reproduction procedure, not local files. Human reconstruction remains incomplete.
