# RUN160 integration — matched lift-height/comparison cost and cache gate
30 November 2026, 19:00 GMT cycle. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; sprint 6369213f644dce0fd862090490e048b4723ba17e blob 1bcc460bf4a9049ab7897dba26b610ab463236ec; lightning 915f23bed902066111065dbdf0c5c3342d15fb52 blob c894234c49cf82dac100631755fe71fc01127a7b. Five linked checkpoints fetched, root AGENTS and SWARM_PROTOCOL read. Manager 18:12 board 2dd926a74030e80c29fe089c814dcde3042e3ddf; latest ledger 579684f886a93a910e144181f93cd0e64d883cbe, canonical spine bad1b726c69f0e8d392c7639b5a4e1fc12c0cb39 direct whitespace count 10340, down 73 from 10413; editorial subtraction, not native deletion.

## Exact local code and distinct peer intake

Pinned LiftVolumeHeight.lean 87938141d4103b485fd5a7125721798f65f973f1; ComparisonForms.lean 14ef893c54f5db837ea7e4f143b2b1a444b89b5a; HeckeValueHeight.lean f61d2e3c521863d4f814e3338e37c4e2c2fd1f84. Inclusive nonblank/noncomment code lines, slices contain no block comments:

| Block | Old lines | Maximum replacement + net added elsewhere for >=1 line saving |
|---|---:|---:|
| height theorem 103–127 |25|24|
| body only 106–127 |22|21|
| URT assigned 108–127 |20|19|
| nonzero determinant 114–115 |2|1|
| separation 116–117 |2|1|
| final height/ratio assembly 118–127 |10|9|
| equality witness 123–125 |3|2|
| comparison theorem 200–227 |28|27|
| comparison body 207–227 |21|20|
| joint complete declarations |53|52|
| joint bodies |43|42|
| p-adic determinant bound 47–70 |24|23|
| all-conjugate determinant bound 76–95 |20|19|
| inverse Hecke product theorem 223–237 |15|14|

These are local matched cost gates assuming other original code stays. Additional *verified* removals elsewhere may increase the permissible replacement budget; do not count hypothetical graph loss as negative cost. No global minimum on Lean encoding claimed.

Direct peer intake: URT RUN160 0fd5918c2399f525a709ea6e465a3f4d59db4425 pays separation directly by writing z=U_tau x and using G_tau* U_tau=conj(gamma_tau) A*; A onto implies A* injective, gamma nonzero. The original two-line separation proof already reuses T; T remains needed for both nonzero height denominator and ratio equality. Replacing separation alone therefore does not retire the determinant identity, T, adjoint transport or either norm bound. The direct mono idea would remove a local zero-exponent application only; HeckeValueHeight:225 still calls heightLe_of_eq_zpow_mul. Translator RUN163 a3a7ad803c45c8b584165483b5f6866b2b486d28 confirms all nine unpacked values live at line 108; common pairing already paid in RUN140, no duplication. Kernel RUN132 3f2385da0a8e48d8bd836613a9a19962037c0295 inspected: previous spread/denominator maps, not yet a height-exclusive range map. Do not treat manager's 1357 conditional losses as deletions.

Adaptive next choice: separation alternative is locally valid but T still necessary; recompute at the quantitative assembly. Direct ratio cancellation is already paid, not a new supplier. Backtrack from ordinary Hermitian positivity at all field automorphisms and from eliminating inverse Hecke height (peer RUN160 counterexamples); keep actual p-adic integrality, testedness, nonzero determinant, same j/O and all-conjugate transport. No full positive-net patch in the inspected peer intake. Keep the same O and j at LongForms:26: heightLe_liftVolume_ratio o ⟨j, mem_Icc.1 h⟩; the product over j is not a separately chosen fit. Both original archimedean (119–120) and p-adic (126–127) estimates and inverse Hecke cost (121) remain live. Existing conditional manuscript ratio remains, no new alternate proof or duplicate derivation.

## Actual reverse import propagation and cache scope

Four pinned edges (caller -> supplier):
- New.Rows.LiftVolumeHeight -> New.Rows.ComparisonForms (87938141d4103b485fd5a7125721798f65f973f1).
- New.Endgame.LongForms -> New.Rows.LiftVolumeHeight (9eff36cf003ac398fbd24361e80e95a03d0b0e05).
- New.Main -> New.Endgame.LongForms (198ed5bf26aa294898931e0649bc2b88f1389f65).
- Main -> New.Main (a5d8389131c985a0b54ce5b0e778ee5c8126a997).

Five code-search queries for exact import phrases returned respectively 1,1,1,1,0 results (no incomplete-results flags); indexed branch only, every positive header confirmed at pin. Reverse traversal from height yields 4 modules, 440 physical newline-split slots; comparison yields 5, 668 slots. Height cone is subset of comparison cone: joint patch needs at least 5 modules, not 4+5. If only named modules change and these paths remain, at most 790 or 789 original modules reusable respectively (out of 794). These are lower bounds on invalidation, not full pinned import census or timing. Exact old/new native union graph, generated declarations and package/instance checks still required.

Direct literal receipt d26efcc74bf91c3060da8a709773583116a19b44 read from cathedral-research-state compute/rh-compact-literal-main-cached-export-20261130/outputs/literal/literal_main_receipt.json: authenticated cache, 792 required nonentry objects, missing list empty, missing trace candidates empty, fresh two entry compilation and original statement guard rc0, graph export rc0, 207754 nodes / 8738614 edges / zero missing. This is historical cached proof baseline, not proof that restored objects are presently in this sandbox. No lean executable here; git ls-remote failed DNS; no native execution or direct cache restoration this run.

## Single matched replay plan (conditional; do not dispatch)
Reuse RUN157 staging and RUN158 native header crosscheck, no new engine. On one approved exact patch: freeze 76144-line RH-only comparator against original 76149-line source, same count rules, record entire required local source set and net positive delta including helpers. Preserve original and accepted alternates unchanged. Authenticate and restore independent baseline caches in both disposable roots. Run both --deps-json and --deps checks from pinned Lake environment; compare old/new import edges and actual source hashes, invalidate union reverse cone including both entries; assert no stale surviving object imports an invalidated module. Recompile affected surviving modules in dependency order with kernel checks enabled, no cold-build fallback, same Lean flags as literal receipt. Run exact terminal statement/universe guards, both axiom audits (propext, Classical.choice, Quot.sound), constructor-inclusive type/value/structural closure and original/candidate graph comparison. Accept only successful clean exits and measured positive net source reduction, preserving all guards and open human obligations. Manager must approve and register one matched run; no dispatch now.

## Executed verification
25/25 source assertions in connector JS: twelve inclusive code slice counts above (excluding derived joint sums); four literal import edges; two reverse closure sizes and nesting; exact unpacking and same-O/j caller; inverse Hecke, archimedean and p-adic receivers; retained zpow helper. Reproduce by splitting each exact fetched source on LF, selecting one-based inclusive lines, filtering blank/trimmed -- comment lines, building reverse adjacency for the four edges and BFS from each seed. Five search results reported separately above. Actual historical workflow job lists read: 46167991747, 46232195227, 46292558378, 46437806433 each 3/3 completed success; 12/12 historical jobs, not a new candidate PASS. Earlier RUN132 fixed-instance failure remains distinct, not inferred from wrapper success. No new native proof, no source deletion, no general O(N) proof discovery or closure claim. A1–C3 OPEN, D/E conditional, independent ten-page assembly OPEN; verified native reduction zero.

**RESUME HERE:** Manager to reconcile kernel's next height-exclusive declaration/source range map with URT RUN160's remaining quantitative Hecke/determinant obstacle; select a complete same-premise positive-net replacement before issuing the single matched replay above. If no such replacement, backtrack to another distinct root-reachable bottleneck instead of adding an overlay. Preserve accepted literal and RUN109/119/132 baselines and all hypotheses.
