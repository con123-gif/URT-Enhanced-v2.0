# RUN122 — C1 local shift invariance: exact caller reconciliation
30 November 2026, manager 07:12 assignment. PARTIAL: graph gate resolved; no mathematical replacement or native replay.
Credit: Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; manager board d7df1201eefa2a71d914173a955836ee761a124a; spine 9a310cb5b39cca1d485f3b202cfd77538e16f273; ledger ed2e7045e89ac52f251e173557b0fc0e538c4f92.

## Exact source and live interface
Lib/Cyclotomic/Kolyvagin/ComponentBound.lean blob 61d0f229eda03e81c8d89372f05f7444ca45b09b. Enclosing theorem starts line 64: structured ID [["s","exists_kolyvagin_cocycles"]], mask 51 = roots 0,1,4,5, 1015 direct value constants and 177 direct type constants. Its only direct nonself incoming edge over the scanned named roles is from [["s","exists_detecting_points_component"]], mask 51, VALUE. The actual source caller is line 438; detector declaration starts line 387. No direct TYPE edge. These are distinct constants, not proof-use multiplicities.

At line 110, hE is a LOCAL have, not an exported constant:
```lean
have hE {i J} : J ⊆ I → ∀ {d}, Λ J d (F i) = Λ J 0 (F i) := ...
```
Body 110–121; downstream source uses at line 144 (cocycle relation normalization) and line 162 (Frobenius-to-inertia after U). Both use contexts must survive. Keep arbitrary i, all J subsets of fixed I, arbitrary d; original hP congruences, p congruence and same valuation B; all existing Λ1, hΛ, U, D, μ injectivity and torsion guards; no field or division assumption on coefficient O. In particular, the source proof of the inner unweighted distribution D comes from the original Jacobi D at the enlarged level and μ injectivity, not from finite translation reindexing alone.

15 reachable generated declarations have the enclosing theorem prefix (listed below). None is named hE; without local elaboration-to-term instrumentation cannot attribute any of them exclusively to hE. Do not treat a local binder as a cuttable graph node or subtract all 1015 dependencies. The actual two consumers must be preserved in any shorter in-body argument. Reconcile with integration before any native replay.

## Actual verification
Downloaded accepted artifact 15323328748 into sandbox, authenticated ZIP b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68 and raw graph a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff. One independent Python streaming scan, 10.480 s measured; 208113 unique node IDs exactly equal archived membership, footer nodes 208113 missing 0; six root counts [207825,207937,149913,152243,207099,208027]; all six axiom closures reconciled against header root_axioms (standard propext, Classical.choice, Quot.sound). This is archived membership reconciliation, not independent global closure recomputation. Exact structured names recursively matched in value_constants,type_constants,constructors,group,mutual_block,quotient_package,parent,type_projections,value_projections,rules. 25 edges all satisfy source mask subset of target mask; incoming-mask OR equals target mask for each of seven selected targets. Four RUN121 edges independently reconciled byte-for-structure by separate JS assertions against persisted RUN121_norm_distribution.json blob 9bfc44c4aa19814ae1370493f1e53e3625dbe9a2. Peer RUN145 propagation script blob 9dd2ba21d8e4c7fc0e34e30d22ac14dcd5a44131 expected counts match exactly; no rerun of peer's permutations. Actual RUN132 job list re-read: 141439225567 pick, 141439291679 run, 141446926342 record all completed/success.

Exact edge projection (V=value_constants; T=type_constants; all source masks 51 except two marked 63; all targets mask 51 except NumberField.Embeddings.pow_eq_one_of_norm_eq_one mask 63). Each line is source -> target : role(s); two roles denote two edges. Dot-delimited names denote string-tagged name components.
```
NumberField.Units.mem_torsion -> NumberField.Embeddings.pow_eq_one_of_norm_eq_one : V [63]
nonempty_splittingChar -> NumberField.Embeddings.pow_eq_one_of_norm_eq_one : V [63]
isOfFinOrder_of_norm_eq_one -> NumberField.Embeddings.pow_eq_one_of_norm_eq_one : V
exists_detecting_points_component -> exists_kolyvagin_cocycles : V
exists_detecting_points_component -> floorDiff : V
exists_jacobi_family -> floorDiff : T,V
exists_jacobi_family -> isOfFinOrder_of_norm_eq_one : V
exists_jacobi_family -> sum_floorDiff : V
exists_kolyvagin_cocycles -> exists_jacobi_family : V
exists_kolyvagin_cocycles -> floorDiff : T,V
exists_kolyvagin_cocycles._abel_1_13 -> floorDiff : T,V
exists_length_shaOdd_le -> nsmul_component_eq_zero : V
nsmul_component_eq_zero -> exists_jacobi_family : V
nsmul_component_eq_zero -> floorDiff : V
nsmul_component_eq_zero._proof_1_13 -> floorDiff : T,V
sum_floorDiff -> floorDiff : T,V
sum_floorDiff_dvd -> floorDiff : T,V
sum_floorDiff_dvd._proof_1_6 -> floorDiff : T,V
```
Generated names under exists_kolyvagin_cocycles: _abel_1_13, _abel_1_17, _abel_1_21, _simp_1_1, _simp_1_2, _simp_1_5, _simp_1_6, _simp_1_8, _simp_1_11, _simp_1_12, _simp_1_18, match_1_3, match_1_9, match_1_14, match_1_19.

## Reproduction using existing pipeline
Run specialists/on_acceleration/RUN145_JACOBI_DISTRIBUTION_PROPAGATION.py against the same ZIP for the seven-target named graph and 25 edge checks. To reproduce the additional local-prefix inventory and axiom check, use the same root_membership.jsonl IDs and add:
```python
local = sorted('.'.join(str(v) for _, v in k) for k in masks
               if k[0] == ('s','exists_kolyvagin_cocycles') and len(k)>1)
assert len(local)==15
k=next(k for k in targets if k==(('s','exists_kolyvagin_cocycles'),))
assert {(a,r,masks[a]) for a,b,r in edges if b==k} == {
    ((('s','exists_detecting_points_component'),),'value_constants',51)}
```
For the independent scan, iterate graph node records with unique exact IDs; collect kind=axiom IDs, and assert each per-bit set equals header.root_axioms[i].lean_collect_axioms converted to tagged tuples. Hash the uncompressed bytes; compare graph IDs to membership and require footer missing=0. The above snippets reproduce extra checks against peer script variables; independent scan also recursively inspected rules/projections.

Adaptive decision: reject reopening global distribution or assuming hE is a named dependency. Follow the one live external detector and two source-local uses instead; maintain shared original Jacobi supplier because annihilator remains independent. No proof, native source reduction, or general O(N) discovery claimed. A1–C3 OPEN, D/E conditional, original Main and independent human assembly OPEN. Frozen accepted baselines intact. No duplicate CI.

RESUME HERE: when URT/integration supplies literal net-negative same-statement hE body, inspect both source use contexts at 144 and 162 and compare actual generated-declaration/terminal graph after manager-approved native replay. If none, follow the next distinct manager-assigned supplier; do not reopen Jacobi distribution or repeat this scan.
HANDOFF TO: manager, integration, acceleration, formal audit.
