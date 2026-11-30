# Literal original Main native baseline — accepted cached entry replay and two-root export
30 November 2026, 14:57 GMT integration cycle. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src; Lean 4.35.0 eb6cafb7290e8bd5f2937522d8d804f58f02bafc, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. **Accepted within the cached original-root baseline scope; not a clean full source rebuild, a new RH proof, or a source compression.**

Intake: mission d659bda372380d2f4ce11ced0abb469a0bff9e64, five linked URT checkpoints, SWARM_PROTOCOL, AGENTS, manager 14:15 board 817689d830e10917e9995944b3430552f0201f8f, live spine eef6da5b2e131015b399082e7e271615cceda170, ledger 8a7f3f453ceec60035853832be7c61b39af25c85. Follow integration assignment; no duplicate build. Prior kernel RUN128 and URT RUN156 cost gate consulted.

## Actual native receipt
[Run 46437806433](https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46437806433), head b19fe6c6cf9650161fb043fdc29f31d1410f8b8a; persisted 2026-11-30T14:30:16Z, rc0, 559.76 seconds. Three jobs 141914401369, 141914570532, 141921071080 all completed/success (pick, actual literal job, record); job logs are not inferred from orchestration status. Manager wrapper 1936d2bb4c9330295f8edaf1fe56fdf86c3d050e successfully supplied the extension path to the child process; driver unchanged 1866c8cf98f6ec47b41580565e03e613451bcbb7. Both retained caches authenticated by runner, all 792 nonentry .olean files present, no missing trace candidates reported; direct mode actually used, not Lake replay. Fresh original New/Main and Main compiled rc0 with debug.skipKernelTC=false; original statement guard rc0. Entry objects SHA256 respectively 4465626e610166ba840b153d7bc5d18e8cde12168a776cf7d56e754e577b4a55 and 5f7a7845f23d41ef0d92bf2e4608f28fd2959cfeffd5b41860ebd0052f92c4f2. Graph export rc0 in 147.71 s; independent audits rc0 for both roots.

Literal Main.lean a5d8389131c985a0b54ce5b0e778ee5c8126a997, New/Main.lean 198ed5bf26aa294898931e0649bc2b88f1389f65. Guard verifies empty level parameter lists, definitional equality to RiemannHypothesis and DirichletLNonvanishingRightOfHalf respectively, and actual RH proof-value references to New.grh and New.zeta_zeros_on_line. Both #print axioms and native collector report exactly propext, Classical.choice, Quot.sound. Independent structural audits: no absent/unexpected/structural-only or nonstandard axioms, no missing body or reference, no sorryAx, unsafe or partial nodes. Historical nested exporter-build flags new_Lean_execution=false/full_RH_replay=false describe the graph tool, not the enclosing fresh two-entry compilation. No assertion of a full clean build.

| Root | Reachable declarations | Role-counted edges | Missing |
|---|---:|---:|---:|
| riemannHypothesis | 207754 | 8738614 | 0 |
| New.grh | 207741 | 8738030 | 0 |

With root order [riemannHypothesis, New.grh], masks {1:13,3:207741}, no mask 2. Direct literal reference proves Reach(New.grh) is contained in Reach(riemannHypothesis) for this same closure relation; observed counts agree. Union 207754 nodes, 8738614 edges. **Only 13 nodes are RH-only relative to this original GRH supplier.** This is a reachability statement, not a lower bound for an alternative RH proof. Merely deleting other terminal declarations cannot remove the shared reachable GRH mathematical supplier.

## Exact evidence
State branch directory compute/rh-compact-literal-main-cached-export-20261130/ (relative paths below):
- status.json fc6699ae62463cb2fe658afc52910cb88e91a46e
- outputs/manager_literal_main_job.json ffb6b03082a1fd798002db01ffef087de1619b66
- outputs/literal/literal_main_receipt.json d26efcc74bf91c3060da8a709773583116a19b44
- outputs/literal/union_summary.json 6c003900f1ae4f3e77e497b5184ed3514dfde3db
- outputs/literal/audit-0.json 778d484ffa595d485aca530b018eb9ec6f64f680
- outputs/literal/audit-1.json 44e39303cec774a5b889e79426aa4b66bb3197a9
- outputs/literal/original_statement_guard.log 541cc1e2e7d2a55d2a35864977fcf8ecdc6cf37b
- outputs/literal/LiteralMainAudit.lean 08f5b4eba34a8069c53bb8297c57f5769122c2a8
- outputs/literal/graph.log fc8a3cf2d0fb62e89177af13e5a008134888c6dc
- outputs/literal/extension_intake.json 7e47c0fd00e9dec6b5f84f71786dbf92a8cc0287

Artifact 15389471717, API confirmed unexpired, 49133009 bytes, outer ZIP API digest sha256:981412ad1881aaf8489d6fca213de48dd6962f790710ba4b350661209234c1e5. Raw graph SHA256 7b82f4fc8de9256f6cf6117dda55f8807f7279f35459b75dfaa9ede9dc079efb, compressed ad38017c672cb47e486b4d399eb61322030baddcd56adee844ed9a1937570adb (45840096 bytes, artifact-only). Membership raw 38d4425fd647b328d2b8610f77ea3cecf590cb42be4a428216237dd431aa6be2, compressed 452df2d6a44776c223d33986d5f4a68b2c379cdd2e6aff9a26654ae9ea118d1c. Runner checked compression roundtrip. This session directly read the receipts and metadata; did not independently download/rehash raw ZIP or graph. Kernel lane owns independent original-vs-alternate raw membership comparison.

## Executed integration reconciliation and adaptive decision
19/19 Boolean receipt consistency checks executed in JS on the ten above exact fetched contents, job and artifact APIs: persisted status/head; actual three job receipts; 9 outer exits; 4 inner exits; 792-object cache coverage; compact pin; direct entry kernel flags; guard; graph exit/sentinel; exact root names; exact axiom lists; summary equality; subset/mask arithmetic; both structural audit flags/zero missing and axiom counts; root counts; raw digest cross-receipt equality; gzip digest status manifest equality; artifact availability and source head; scope flags (human and matched-candidate replay both false). These are receipt checks, not an independent local Lean or graph execution. Reproduce by parsing the listed JSON files, checking equalities and flags against the table and original guard above; the two native audits themselves were executed by the runner.

Recompute frontier: the unpaid original-root baseline is now discharged within cached scope. RUN109 207825, RUN119 207937, RUN132 208027 remain accepted separate terminals; their node counts exceed literal RH by 71,183,273 respectively, and RUN132 edge count exceeds literal by 37340. These are cardinality differences only, NOT set differences or deletions. Original 76149 code lines; RH-only matched comparator 76144; hypothetical 76141 output cleanup; verified net source subtraction zero. The URT lane's actual 14:30 cost-gate commit ebf602a1c4957f1f9d43ebab6f0201b4a090c184 establishes that the five-block literal transplant is unfavorable even on optimistic partial accounting: 93 gross removed versus 137 inserted for first-height core alone (+44), so backtrack from that route. Do not commission another replay or treat alternate absent names as original dead declarations.

Human canonical draft latest editor ledger states 9228 whitespace words; no ten-page count or completion, A1-C3 open, D/E conditional. Preserve all original evidence and RUN132 alternate. No new premise, no general O(N) discovery claim.

**RESUME HERE:** kernel/URT lanes authenticate artifact 15389471717 and compare the exact structured root-membership sets against the frozen RUN132 terminal, then report actual original-only supplier blocks and complete replacement costs to manager; select only a positive-net matched candidate after that comparison. Integration awaits this distinct audit; no duplicate dispatch. Editor/manager should change V1/V2 from literal export pending to cached literal entry replay and two-root graph accepted, preserving full clean-build and independent human-assembly limitations.
