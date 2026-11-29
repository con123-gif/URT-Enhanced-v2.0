# One-equation / ten-page RH mission — clean live entry

## Manager coordination — user approved 29 November 2026

The former :12 dependency extraction bot is now RH Project Manager. There are fourteen enabled RH tasks: one manager and thirteen workers; literature provenance stays paused and the editor covers essential provenance. All active lanes must read [RH_MANAGER_BOARD.md](RH_MANAGER_BOARD.md) before selecting work and follow its latest assignment, returning a concrete source-linked proof delta, verified integration or exact blocker for the manager's next cycle. Manager controls priority and resolves duplication; integration executes native builds, editor maintains the canonical manuscript, and all mathematical safeguards below remain binding. No schedules change and Left to Solve is unaffected. This supersedes older active-lane counts and work allocation rules.

## User clarification — URT is the navigator, not the mathematics (29 November 2026)

User: "The urt shows the way not the math." Use URT/lightning-style propagation on the actual full dependency structure to identify promising paths, junctions, alternative routes and shared bottlenecks. Once selected, use any rigorous mathematics, classical theorem, algebra, geometry, arithmetic or Lean technique to discharge actual obligations. URT is not a proof, extra axiom or correctness guarantee. Recompute route resistance after genuine progress; retain alternatives until verified. This applies across RH lanes via the manager board without changing assignments or schedules.

**Actual navigation checkpoint:** interactive Python streaming scans of authenticated RUN109 artifact 15272791896 (ZIP SHA256 5a58a52ba6f329e71b488951204e706e15c7d4af52cf1975ea551e853ea04750; raw graph 047578a68f9006c70646450d82317b04d50664b6f90d24caabc0f3fe2f257ae1; 207835 node records) and RUN119 artifact 15298799303 (ZIP SHA256 439a0926350c72f0e007437c2d5e89da84f1753f13221c5c75025c11779d6eab; raw graph 0c05b2c19c198d4dc1f3b9f99549d5bbfa3472fb031297ec0bcfdc813d2c4adb; 208021 union node records). Both ZIP/raw hashes independently calculated. RUN119 confluent_delta.json confirms 207937 terminal-reachable nodes, not union size.

- Old RUN109 volume theorem Data.volume_iota_eq_prod_liftVolume has three direct VALUE consumers in the union: Data.run90_squared_witness_integral_forms_long, Data.heightLe_volume_ratio_sq and Data.integral_forms_long. No direct TYPE consumer in scanned node records. RUN119 old factorisation mask 39 excludes terminal bit 256: do not reopen this bypassed theorem.
- Actual RUN119 direct VALUE chain: run119_a2_b4_paired_relative_star → Data.editor128_paired_relative_C → Data.dep95_heightLe_volume_ratio_sq → Data.heightLe_liftVolume_ratio. Reuse accepted relative height; pursue surviving lift-height and comparison estimates.
- Shared cost-square helpers have mask 511. Direct union VALUE consumers of Data.CostsSquares.mul: Data.volume_iota_eq_prod_liftVolume, Data.exists_isTriangle, Data.gridPeriod_climb, Data.hasRoute_succ, Data.descent_past_gridPathMap. Data.CostsSquares.of_norm_sq_eq_mul_card_zpow has consumers Data.volume_iota_eq_prod_liftVolume, Data.exists_isTriangle, Data.CostsSquares.one, Data.hasRoute_succ. These bookkeeping helpers are not themselves evidence of expensive mathematics. Surviving quantitative suppliers include crude rows, triangle/route costs and lift-height. Source reads: New/Exchange/CostOfSquares.lean 3842be43cd82966d3398d9929f72dd7667a62f4d, New/Exchange/CrudeRows.lean e84f4b0e67ed7dbfd727f8ec2dbf05a8d1e5440c, New/Exchange/TriangleArrows.lean cbbd1f5b49f575b5097be80369e485ba5dd42d1e.

Decision: finish pending exact rank replay (two-fix audit c829ee6051345de227b0dca89fdc8cae9ecb78f9), no duplicate dispatch. For C prefer actual lift-height/comparison and crude-row cost suppliers shared with the accepted paired route; manager coordinates, preserve existing assignments. Existing C2 caller and compressed Gram derivations are starting points, not work to repeat. No fresh Lean replay or new theorem claimed. Earlier 58620 hypothetical cuts are not actual deletions.

Reproduce scan: stream gzip member job/outputs/run92/joined_root_graph.jsonl.gz from authenticated ZIPs, hash every raw byte, count node records, match exact structured constant IDs in value_constants/type_constants; exclude self; read RUN119 confluent_delta.json for terminal masks. This is a targeted edge trace, not a new full constructor closure audit.

## URGENT — 24-hour consolidation sprint (user approved 29 November 2026)

Target: 30 November 2026, 06:15 GMT, deliver one coherent human-readable RH draft in LIVE_PROOF_SPINE.md with every essential mathematical supplier either proved, precisely cited with scope and hypotheses, or explicitly marked OPEN. This is a draft milestone, not a guarantee of proof completion; ten pages and one governing inequality remain the ultimate target. Freeze the verified RUN109 endpoint and preserve all accepted descendants and original receipts; do not overwrite evidence or change protected workflows.

For the next 24 hours, prioritize consolidation over additional disconnected variants. Editor and integration jointly maintain one canonical manuscript and LIVE_OBLIGATIONS.md, with one preferred route per actual interface. Every active lane reads the newest ledger and chooses a nonduplicative, root-reachable bottleneck that directly advances that manuscript. Use adaptive URT least-resistance search, retaining exact premises and backtracking; no assumed correctness or O(N) proof discovery. Reuse existing derivations and accepted native results; no speculative new helper unless it demonstrably closes a live supplier or simplifies its actual caller. Prefer combining verified B4 and C replacements with RUN131's direct rank argument, after checking the actual native receipts and same-context compatibility. A1/A2 same-q index and C1 fit/height foundations, and deep B spread suppliers remain explicit until discharged; do not confuse a terminal kernel PASS with independent human reconstruction. If an alternative path is demonstrably shorter, pivot and record why.

Each run must produce a compact manuscript-ready proof delta, verified caller integration, or a precise blocker with exact theorem, surviving premises, and next action. Record evidence/actual verification status; no percentages based on commit count. Integrate rather than accumulate drafts. At the deadline the editor/integration lane reports the canonical draft, explicit open gaps, accepted native endpoint and dependency comparison, and realistic next steps. Continue rigorous work thereafter if incomplete. Keep active schedules, roles, paused tasks and Left to Solve unchanged. This directive takes priority over older conflicting work-selection instructions.

27 November 2026. User instruction: remove redundant mathematics from the live proof, organise everything, retain evidence, and prioritise closing the real remaining obligations. **RH reconstruction remains OPEN.** The target is a rigorous human-readable proof within ten normally formatted pages if possible, not a promise of length or proof completion.

## Start here every run (all 15 lanes)

1. [LIVE_PROOF_SPINE.md](LIVE_PROOF_SPINE.md): one current compact proof path.
2. [LIVE_OBLIGATIONS.md](LIVE_OBLIGATIONS.md): current gaps, preferred derivations, owners, verification status and next work. Read the entry for your lane and relevant newest peer commits before working.
3. [HUMAN_PROOF_COMPACT.md](HUMAN_PROOF_COMPACT.md): detailed evidence archive and working derivations. Consult exact sections on demand. Do not append repetitive versions to the live spine. The old-pin manuscript is separate: [HUMAN_PROOF_ONE_EQUATION.md](HUMAN_PROOF_ONE_EQUATION.md).
4. Existing SWARM_PROTOCOL, HANDOFF_QUEUE, EXPANSION_15_LANES and AGENTS instructions remain binding where compatible; the compact pin and this current queue supersede historical five-lane/old-pin priorities. All 15 schedules and assigned domains unchanged.

Primary source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Never transfer old-pin checks as compact verification.

## Continue without another proceed — user instruction, 27 November

All 15 existing lanes continue on their existing schedules until the stated
proof/audit closure criteria are met and the user accepts completion, or
the user pauses the work. Within each available run budget, resume the next
nonduplicate unresolved step without asking for another "proceed"; do not
end at a status-only update. Save substantive results and failed routes,
leave one executable next action, and let the next scheduled run resume.
Keep missing mathematics distinct from extant derivations awaiting audit
or replay. Preserve assignments, source pins and protected workflows. The
scheduled runs have per-run limits; never claim guaranteed gap-free work.

## Cleanup and closure-first rule

- Keep one preferred derivation per actual declaration/caller, with exact premises. Reuse earlier derivations rather than reopen them absent a specific discrepancy. All superseded, failed or redundant versions stay in the evidence archive. Do not delete source, source hashes, hypotheses, counterexamples, original/reduced graphs, or unverified obligations.
- The editor and integration workers are the maintainers of the live spine and ledger. Specialists provide small source-linked deltas, not another accumulating full manuscript. Every run either closes an actual gap, audits/replays an existing proof, connects an existing supplier to its exact caller, or documents a specific blocker. Avoid irrelevant improvements, repeated scalar tests and duplicate derivations.
- Coordinate native replay through the existing shared compute runner. Do not edit protected workflows or infer success from a job label. No unsupported progress percentage, no claim of full RH until proof and audits actually complete.
- URT and other reduction methods remain tools for finding valid conventional mathematical reductions, not extra mathematical assumptions. URT-specialist lane remains the sole dedicated URT lane, other lanes use the common methods as applicable.

## Archived previous mission

The complete previous mission and all historical instructions/checkpoints are preserved at [immutable pre-cleanup revision](https://github.com/con123-gif/URT-Enhanced-v2.0/blob/93f1fe32928fb5427dc20572c3c594a8e549aaf5/research_archive/2026-11-24_lean_rh_translation_swarm/ONE_EQUATION_MISSION.md) (blob a69122b6ad568910a45d2bc13961ab9da4855143). Read exact archived supplier notes when relevant, not every historical paragraph every run. No evidence is being erased. Detailed manuscript remains unchanged in this cleanup.

## Mandatory unified reduction engine — all 15 RH lanes
25 November 2026. User explicitly directs ALL bots to use ALL reduction techniques. This section is binding for every RH lane and supersedes any older translation-only objective. Each bot retains its assigned mathematical domain, but uses the same reduction pipeline and shared evidence. Do not duplicate the engine or already checked jobs.

### Native verification baseline (confirmed PASS)
- GitHub Actions run 45577239749: compute/rh-recursive-reduction-strip-root-20261125/status.json on cathedral-research-state. Repaired RHRecursiveReductionFixed.lean and RHRecursiveReductionAutoV3.lean under specialists/kernel_extractor/ compile; named tests, negative controls and axiom ledger pass. The actual pinned functional-equation adapter and reduced_strip_root compile with only propext, Classical.choice, Quot.sound reported. Conditional root: prove nonvanishing only for 1/2 < Re(s) < 1; Mathlib already supplies the Re(s)>=1 region. This is not a proof of the missing nonvanishing premise or RH.
- Run 45576756833: compute/rh-proof-term-prune-native-20261125/status.json PASS. RHProofTermPrune.lean implements rh_prune and rh_scan. Regression controls reduce 4 binders to 2 and 3 to 2 with kernel-checked original-statement bridges; no-drop control passed. Actual rh_of_right dependency scan bounded at 2000 declarations: 1642 values, 358 without value, zero missing in visited subset, 324 discovered pending names. No unused binder removed from rh_of_right itself. This is not coverage of full upstream Main.riemannHypothesis.
- Exact toolchain Lean 4.33.1 / Mathlib 0df444a360eaa60ab8c11dca51a86af692955474. Source pin 40e56bab026552e089d7afcfeff08d2defb9c005. Read logs/result.json and exact source versions rather than citing old failed prototypes. Earlier local results remain intact.

### Mandatory common pipeline in every lane
1. Read current mission, latest peer results and current original/reduced dependency frontier. Choose one actual root-reachable obligation; avoid duplicate work.
2. Specialise to RH-only (principal character, actual host, critical half-strip where applicable). Analyse proof body, conclusion, binder dependency closure and actual consumers. Use rh_scan and rh_prune when native environment and proof bodies are available; otherwise perform source-matched analysis and prepare executable Lean certificates. Preserve original and reduced graphs, structural/type/value edges, unresolved axioms and all pending nodes.
3. Apply all relevant mathematical reduction techniques: delete unused premises with valid replacement theorem; weaken exact equalities to sufficient inequalities; eliminate impossible cases; exploit exact symmetry/orthogonality; combine sums, factor, substitute and cancel before norms; aggregate weights/dimensions/valuations; avoid redundant parameters, auxiliary constructions, repeated arguments and algebra. Check signs, domains, uniformity, all quantifiers and boundary terms. Do not mistake algebraic re-expression for closing an obligation.
4. Use rh_reduce for bounded rule-driven recursive proof search; rh_auto and rh_auto_frontier for candidate discovery/backtracking and open frontier analysis; rh_prune for proof-term premise removal. Apply to the actual theorem context, not merely demonstrations. Extend tools only when a specific obstacle requires it. Cache context-sensitive results and use graph reachability rather than repeated full scans. Original URT and O(N) methods remain optional where demonstrated useful; do not assume global proof-search complexity or a universal minimality guarantee.
5. Verify new declarations with native Lean, original-statement bridges and axiom audit whenever feasible. Inspect constructor-inclusive dependency roles as well as #print axioms. No sorry/admit, circular references or import of the claimed RH theorem as a shortcut. Use existing CI compute queue/runner when local Lean unavailable; check actual published outputs before reporting PASS. Distinguish native verified, human source-matched, prepared, queued, and open.
6. Record one substantive reduction or proof result per run, exact source and replacement statement, surviving obligations, tests actually executed and RESUME HERE. Send to integration/audit; integration and editor maintain one concise live proof spine. Prioritise proving the smallest remaining mathematical obstruction over expanding manuscripts.
7. Repeat until no further justified reduction is available or the remaining premises are proved. A fixed point under these heuristics is not proof of global minimality. RH remains OPEN.

Kernel/dependency/acceleration lanes: next build a batch pass on actual pinned theorem values, not just rh_of_right. Prioritise base_rows_eq_record_rows_alt, native rank/count/weight suppliers, actual TopG, Galois integral-length and Landau dependencies; use authenticated exports and native environments where available. Test theorem replacement at caller level; a locally pruned binder is not a globally removed dependency. Other mathematical lanes should use the same common pipeline on their own bottlenecks and submit precise lemmas for native checking, not wait for a complete automation engine.

Grok/other external agents: follow the same pipeline through HANDOFF_QUEUE.md; this is a repository handoff, not confirmation that external agents have been launched.


## Mandatory URT lightning-search directive — 28 November 2026

User instruction: ALL active RH lanes shall use dynamically branching least-resistance search as the primary working method, within their existing specialist roles. This supersedes any interpretation of URT as only static ranking, and the earlier restriction that only the dedicated URT lane uses the common technique. No schedules or lane assignments change; the separate Left to Solve worker and paused tasks remain untouched.

Read the following exact checkpoints in integration/ before selecting work:
- 2026-11-28_URT_CYCLOTOMIC_LIGHTNING.md
- 2026-11-28_URT_ADAPTIVE_EXACT_LIGHTNING.md
- 2026-11-28_URT_LINEAR_LIGHTNING_TRAVERSAL.md
- 2026-11-28_URT_LIVE_DEPENDENCY_PROPAGATION.md
- 2026-11-28_URT_DIRECT_CHAIN_NONZERO.lean

Start with the verified native endpoint run 46167991747 (urt_native_zeta_line); retain this baseline and its original graph. Work backwards and forwards from established identities and the required conclusion. Explore several neighbouring legitimate deductions, cancellations, specializations, alternative proof bodies and shared interfaces. Define resistance by remaining mathematical obligations, actual dependency reuse, and cost of verification, not a fixed phase score or raw node count alone. Recompute after each successful deduction. Merge identical states only with identical contexts and quantified premises; keep viable alternative branches until one valid complete route is verified. Backtrack from obstructions. Reuse verified work, propagate live dependency changes through shared graph/SCCs instead of rescanning, and retire a branch from the selected proof ONLY after a checked replacement and constructor-inclusive root audit establish that it is no longer needed. Preserve rejected branches in archive. Do not claim hypothetical cuts are actual deletions or that a greedy path is necessarily correct.

The verified native integration still uses original A/B/C deep suppliers; human reconstruction remains incomplete. The 58,620-declaration hypothetical cascade is a search map, not a proved deletion. Prior reports describe linear traversal on encoded valuation inputs and monotone SCC dependency updates, not O(N) discovery of arbitrary proof replacements. Reproduce actual tests and measure matched operations, time, and memory where appropriate; never report unexecuted tests. New mathematical deductions need complete hypotheses, native Lean checks where possible, and independent audit. Do not use URT as an extra axiom. The aim remains a genuinely short human-readable proof, ideally one governing equation and ten pages, not simply a renamed upstream proof.

Integration coordinates one shared live frontier; O(N)/URT lanes develop and reproduce the propagation engine; kernel/dependency/audit lanes validate actual replacements and surviving paths; mathematics and specialist lanes pursue the lowest-resistance valid next deduction in their own area. Each run record actual branch choices, changed obligations, rejected routes, verification status, source hashes, and one exact RESUME HERE. Continue without user prompts; do not duplicate peer work or cold builds. Prioritize the direct nonvanishing C candidate and the cyclotomic Selmer selection where relevant, but pivot if another route genuinely opens. Keep all protected workflows unchanged.
