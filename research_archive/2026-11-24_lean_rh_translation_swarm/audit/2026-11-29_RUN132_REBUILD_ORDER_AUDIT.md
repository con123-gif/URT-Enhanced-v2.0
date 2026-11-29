# RUN132 consolidation audit — explicit native rebuild order and cache invalidation
29 November 2026. V1/V2 handoff to integration/editor; no new mathematical variant. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Mission 1bcc460bf4a9049ab7897dba26b610ab463236ec, live spine 72fe6b20cf3fd60caaf722b3b7b8ee379e2402b5 and ledger cf41b14c5ced2a1e2e985a2cb1f9f4e22918da96; SWARM/AGENTS and five URT checkpoints consulted. Freeze RUN109 46167991747 and all accepted descendants.

## Actual staging omission
The current RUN132 generator integration/RUN132_SAME_Q_CALLER_STAGE.py, blob 57b854ff6728b7f3e09f8633d88010f6a54f502a, makes the three correct same-type source substitutions but its manifest uses the ambiguous phrase "RUN128 downstream canonical normalization/fixed-tail stages" BEFORE URTCommonQSplit. Neither URTCanonicalPrimeExponent nor URTCanonicalHybrid is explicitly listed later. The **actual accepted** URTCanonicalHybrid imports BOTH URTCanonicalPrimeExponent AND URTCommonQSplit. Thus a literal reading that rebuilds the canonical stages before the replacement split, or skips them because an old olean is present, is not a valid rebuild plan. In particular the actual q-margin and prime-gauge callers both import URTCanonicalHybrid. Do not use the old canonical objects to bridge the new same-q source. This is a source/import-order audit, not a claim of an observed compiler failure.

RUN128 state receipt (compute/rh-compact-canonical-exponent-hybrid-20261129/status.json, bd2666f4c765dc61d3d5a0eae578a4546f97dd9d) is PASS, exit 0, 709.28 s, Actions 46221067371. RUN119 confluent parent is separately accepted, Actions 46232195227; actual terminal source 5299c281047529c102906b5db42687943214a31d. C2SquaredStarMinimal source in both authenticated outputs is byte-identical, blob 1bd5f9339e7a588439173ccb8be396f208cfb120 (14,076 connector string characters). This checks the shared source, not all olean compatibility. Actual RUN128 URTHybridIndexJunction equals the RUN132 pinned archive input exactly; actual URTCommonQSplit equals the archive input after the one already-identified import alias change. No new C theorem, q or family.

## Exact topological order (after authenticating RUN119 and the common compact environment)
The following 16-module order has zero violated internal import edges. Preserve existing module names and the three planned leaf substitutions. Starred modules are changed directly or depend transitively on a changed module; rebuild these rather than reusing old compiled objects.

|Order|Module|Source blob (before replacement, where applicable)|Internal imports|
|---:|---|---|---|
|1|URTHybridIndexJunction *|c6ca847357c5bb9db54507afaa646ea1910213b7|—|
|2|URTCommonQNormalizationTransport|46e8f1e9cb7d4db9a101b698690c79c1f5bd7e77|—|
|3|URTFixedPowerTailIndex *|aa3b5ab2b4af8c5198a70c2086e098b754b7c477|1|
|4|URTCommonQFixedTailHybrid *|ff1f856466175e312f2b419962789cc945f21895|2,3|
|5|URTCommonQSplit *|7eefc2592e5321ecf55b4ee34f0f6ad9b2ccc4a2|4|
|6|URTCanonicalPrimeExponent *|1fbf07439dbba3fd6b6dd7c00cc2502e88fda63f|3,4|
|7|URTCanonicalHybrid *|1af229058d878f685da5b650c9037cadf746df89|5,6|
|8|URTLevelScalarNormRepair|001b342b3e7b40156ae21fa129ee5fa96d66371e|—|
|9|URTLevelDirection|0a5d1bdd2bfd3a25197f5a0af91ce9783c517393|8|
|10|URTActualQMargin *|8920a05cf32a068522dac6d3990fa1dc9f0fd8d0|7|
|11|URTActualPrimeGauge *|82e2ea8bad090bdb9b1794e6ab5a469a82ed6d8c|7,9|
|12|URTActualTailBudget *|8d7c6fb0d1e938626e8ea90cc4d1d73179aeb56a|10,11|
|13|URTNestedHybridFamily *|d0efb13078a11f5c35c8b628ef73f6fbde023416|1|
|14|URTSameQRankFamilyJunction *|f548f859c87069975ad2a2aeb07da7ecdfe00782|12,13|
|15|URTRun131RankStar *|f212a090edb0aef061f68467c6d680295f4ea5e5|14|
|16|Run132SameQTerminal *|57b854ff6728b7f3e09f8633d88010f6a54f502a (generator, embedded terminal)|15|

External imports include the accepted RUN119 parent (new direct import at 1,5,16), C2SquaredStarMinimal (1), New.Endgame.ShortAndEnough (2,9), New.Seesaw.LiftCharacters (8), Run122B4Enough (15), and Lean. The unchanged three aliases 2,8,9 are not permission to reuse an unauthenticated compiled object; verify their exact import closures. This order is sufficient at the module-visibility level only, not proof of elaboration or mathematical correctness.

## Executed reproducible evidence
Fetched the seven actual RUN128 Lean sources from cathedral-research-state at compute/rh-compact-canonical-exponent-hybrid-20261129/outputs/run92/<module>/<module>.lean, eight prepared peer sources, and the embedded RUN132 terminal. Parse top-level lines starting with "import "; add the two new parent imports in the generator; filter to the 16 aliases. Actual graph: 16 vertices, 19 internal directed edges; zero ordering violations for the table. The following independent negative controls were executed: omit URTCanonicalHybrid (four violated edges), move it before URTCommonQSplit (two violations in this ordering), omit URTCanonicalPrimeExponent (three violations). All rejected. Forward propagation from the two changed modules marks 13 of 16 modules (11 other modules in addition to the two seeds). No full graph rescan or repeated scalar model. The three unmarked modules are 2,8,9; no unmarked internal consumer depends on a marked module.

Reproduction (Python, numbers refer to table; imports independently obtained by connector as above):
```python
deps = [[], [], [1], [2,3], [4], [3,4], [5,6], [], [8], [7],
        [7,9], [10,11], [1], [12,13], [14], [15]]
order = list(range(1,17))
def violations(seq):
    pos = {v:i for i,v in enumerate(seq)}
    return [(d,v) for v,ds in enumerate(deps,1) for d in ds
            if v not in pos or d not in pos or pos[d] >= pos[v]]
assert sum(map(len,deps)) == 19
assert not violations(order)
assert len(violations([i for i in order if i!=7])) == 4
assert len(violations([1,2,3,4,7,5,6]+list(range(8,17)))) == 2
assert len(violations([i for i in order if i!=6])) == 3
changed = {1,5}
for v in order:
    if changed.intersection(deps[v-1]):
        changed.add(v)
assert changed == set(order)-{2,8,9}
```
Equivalent JS checks were actually run; Python shown for reproducibility. This is linear dependency propagation for a fixed DAG, not O(N) discovery of arbitrary mathematics. No Lean, rh_scan/prune/reduce/auto/frontier or terminal graph replay performed in this audit. Do not infer kernel dependency closure from module imports. The RUN132 manifest says PREPARED_NOT_COMPILED; no new acceptance claim.

## Canonical handoff
For the live proof, retain one q, the same valuation, actual marked prefix, enlarged tail, rank and paired C suppliers; A1–C3 human gaps remain. For V1/V2, reject skipping the canonical modules or reusing their previous oleans, and merge the two changed branches at the actual URTCanonicalHybrid consumer before the margin/gauge/tail. Native verification must include actual direct used-constant checks in the changed short-only and budget-star callers (new A2, paired C and row positivity present, old edges absent); terminal type and universe lists vs RUN109/RUN119, standard axioms, then constructor-inclusive root graph. Keep all old evidence and compare actual masks rather than assuming deletion.

RESUME HERE: integration should replace the ambiguous RUN132 manifest rebuild_order with the explicit table order (parent authenticated first), then execute the existing shared replay with no stale descendant oleans. Repair the first actual native diagnostic or reconcile terminal root masks if successful. No standalone new mathematical helper or duplicate cold job. Verdict PARTIAL — precise build dependency blocker resolved at source-plan level; actual native replay and independent human proof still open.
