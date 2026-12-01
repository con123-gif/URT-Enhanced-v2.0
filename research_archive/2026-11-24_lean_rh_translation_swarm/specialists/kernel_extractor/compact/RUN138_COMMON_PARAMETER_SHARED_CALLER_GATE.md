# RUN138 — common-parameter shared caller gate
1 December 2026, 00:12 GMT cycle. Authenticated existing literal kernel graph; PARTIAL, no new Lean proof or accepted source subtraction. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, current spine/ledger, manager 23:14 board, prior RUN137, character-box conditional common-kernel handoff, AGENTS and swarm protocol/queue/expansion consulted. Both directives at 6369213f and 915f23be read; five lightning checkpoints fetched at the latter revision (99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c). No native dispatch, no competing variant.

## Exact original-kernel direct consumers

Downloaded historical literal comparator artifact 15389471717 from run 46437806433; ZIP SHA256 981412ad1881aaf8489d6fca213de48dd6962f790710ba4b350661209234c1e5 and decompressed literal_main_union.jsonl.gz SHA256 7b82f4fc8de9256f6cf6117dda55f8807f7279f35459b75dfaa9ede9dc079efb both matched. 207754 node records. Actual targeted named query 9.487s, second targeted prefix-helper incidence query 7.432s, no whole-graph adjacency reconstruction, reachability simulation or global graph cut. Initial attempts encountered parent nesting and rule dictionary format; corrected direct-constant queries below, not reported as passes. Value/type incidence counts exclude self; no claim of a new complete constructor/recursor audit.

| Exact constant | Value | Type | Named direct consumers (generated match listed when relevant) |
|---|---:|---:|---|
| exists_ker_parameter | 2 | 0 | UniversalFamily.congruence_step; exists_param_pow_card_eq_zero |
| exists_param_pow_card_eq_zero | 2 | 0 | UniversalFamily.congruence_step; finrank_le_of_placeTorsion |
| exists_lie_line | 3 | 0 | exists_ker_parameter; exists_param_pow_card_eq_zero; finrank_le_of_placeTorsion |
| ker_factors_of_torsionPoint | 2 | 0 | UniversalFamily.congruence_step; exists_ker_parameter |
| ker_factors_of_points | 1 | 0 | ker_factors_of_torsionPoint |
| cartier | 2 | 1 | ker_factors_of_points; ker_factors_of_points.match_1_6 (value+type) |
| exists_mem_colon_of_tangent | 4 | 0 | exists_ker_parameter; cartier; exists_isCoincidenceSet; exists_diagonal_local_terms |
| UniversalFamily.congruence_step | 1 | 0 | exists_model |
| isGoodAt_ker_spec | 3 | 0 | tangent_bound; finrank_le_of_placeTorsion; exists_param_pow_card_eq_zero |
| placeTorsion | 15 | 13 | includes deformation, congruence, parameter and map definitions |
| placeTorsionMap | 6 | 4 | includes deformation, congruence, parameter and composition |
| placeTorsionMap_comp | 2 | 0 | finrank_le_of_placeTorsion; finrank_le_of_placeTorsion._simp_1_3 |

The common parameter itself has 633 direct value constants and 163 type constants; the congruence caller 997 and 179. These are counts of direct references, not mathematical complexity. The two modules account for 53 and 21 literal graph records respectively. Five prefix-generated helpers of exists_ker_parameter (_simp_1_2 through _simp_1_6) each have that theorem as their sole observed nonself direct constant consumer. Twenty prefix helpers of UniversalFamily.congruence_step (19 _simp helpers and match_1_16) likewise have only that theorem as observed direct constant consumer. This is a tightly scoped *possible* local retirement boundary, not evidence of removal: a replacement may regenerate them, and structural, elaboration and terminal closure must still be checked. No mapping of those 20 to just lines 93–112 is claimed.

## Adaptive caller decision, actual source premises and imports

Pinned KernelReduction.lean f0243554a3555783bb3baf60ff804311727942d9: 147–200 supplies one tau for **all** isogenies, injective families and base-change ring maps at a local B-point; 204–226 calls it to obtain cardinal nilpotence and zero-specialization mod tau. CongruenceStep.lean fa7480e3eec58abe19bbdf61dfa5598e6b722159:37–43 uses the second theorem; :71–81 uses generic torsion factorization; :93–101 uses the common parameter in the weighted fibre descent; :104–112 needs the unscaled isogeny and pairing. Neither a new argument at just :93–112 nor changing the parameter proof alone licenses deletion of its shared named suppliers. In particular, source-confirmed DrinfeldLifting.lean f1c25ba3a3888e19dbf558aeb1b116c3ed5f6daa:1 imports KernelReduction, :42 uses exists_param_pow_card_eq_zero, :44 uses exists_lie_line. TangentBound.lean e913ea6c0867b2412b82cee67db9bd64734af60e also has live kernel incidences to placeTorsion, placeTorsionMap, isGoodAt_ker_spec. ModelExistence.lean fc9ac013a589a298a1f5139d4107a0647abf1949:1 imports CongruenceStep, :90 calls congruence_step. The tangent-colon theorem in TangentNakayama.lean 0e6c3dc255ebaf4a8c99724d17cb7c063814ac99:10 also has actual other-module callers at IsolatedCoincidences.lean 50f5ea18da42cf0247e9ec645a7d64d94a24b1c6:38 and FixedPointFormula.lean 2b596198506af4204dc94d9ce9a5a1f4c05e2124:66. These are direct original-live consumers and positive import blockers; a separate counterfactual reachability audit would be required to prove survival under a larger replacement.

Recompute local search: (i) bypass just the weighted fibre receiver: second parameter caller and earlier congruence incidence remain; cannot credit 54 parameter lines as savings. (ii) replace whole parameter body at its shared interface: one replacement serves both callers, so focus here rather than duplicating scaled/unscaled arguments. The named Lie, Cartier/closure and tangent-colon suppliers have other original-live uses; no proposed retirement. (iii) remove tangent-colon lemma globally: backtrack because other mathematical areas call it and field-point simplification loses infinitesimal conditions. Keep finite-local nonreduced rings, finite-flat generic closure, injective families and multiplicities, common tau independent of isogeny and G, beta coprimality, Lie line and tangent-colon induction. Character-box lane owns actual geometric proof; no duplicate derivation. Keep one selected route at original signature, retain all original imports pending matched replay. No claim that these counts establish a shorter proof.

## Correction to RUN137

The displayed class-scale substitution in RUN137 is superseded. Direct reread ComparisonForms.lean 14ef893c54f5db837ea7e4f143b2b1a444b89b5a:138–140: the cardinal estimate passes through exp_le_exp, so the combined class-scale envelope is exp(3b), **not b^3 or a b^2 class-scale factor**. The corrected manager/RUN170 expression is H G^(2L) M^2 exp(3b) N^2, or its linear-N version under the separately audited Cauchy premises. Do not use the old displayed C_out b² substitution as the native numeric envelope. Prior direct-edge results unaffected. Preserve historical RUN137 unchanged as evidence; no new proof of quantitative constants here (assigned prime/positivity audits).

## Reproducible targeted constant-incidence query

Python 3 + orjson; runs against the authenticated existing ZIP (no network or Lean required). Compact equivalent of actual executed focused named and prefix scans; only value/type incidence assertions, not a terminal constructor audit.

```python
import sys, gzip, zipfile, orjson, hashlib, collections
p=sys.argv[1]
with open(p,'rb') as f:
    assert hashlib.file_digest(f,'sha256').hexdigest()=='981412ad1881aaf8489d6fca213de48dd6962f790710ba4b350661209234c1e5'
names=['exists_ker_parameter','exists_param_pow_card_eq_zero','exists_lie_line',
       'ker_factors_of_torsionPoint','ker_factors_of_points','cartier',
       'exists_mem_colon_of_tangent','UniversalFamily.congruence_step',
       'isGoodAt_ker_spec','placeTorsion','placeTorsionMap','placeTorsionMap_comp']
keys={tuple(('s',v) for v in n.split('.')):n for n in names}
prefixes=tuple(tuple(('s',v) for v in n.split('.')) for n in (names[0],names[7]))
key=lambda k:tuple(map(tuple,k))
def fmt(k): return '.'.join(str(v) for _,v in k)
def helper(k): return any(len(k)>len(a) and k[:len(a)]==a for a in prefixes)
inc=collections.defaultdict(list); found=set(); h=hashlib.sha256(); count=0
with zipfile.ZipFile(p) as z, gzip.open(z.open('job/outputs/literal/literal_main_union.jsonl.gz')) as f:
    for line in f:
        h.update(line); d=orjson.loads(line)
        if d.get('record')!='node': continue
        count+=1; ident=key(d['id'])
        if helper(ident): found.add(ident)
        for role in ('value_constants','type_constants'):
            for k in map(key,d[role]):
                if k!=ident and (k in keys or helper(k)):
                    inc[k].append((d['display'],role))
assert count==207754 and h.hexdigest()=='7b82f4fc8de9256f6cf6117dda55f8807f7279f35459b75dfaa9ede9dc079efb'
expect=[(2,0),(2,0),(3,0),(2,0),(1,0),(2,1),(4,0),(1,0),(3,0),(15,13),(6,4),(2,0)]
for k,n in keys.items():
    c=collections.Counter(r for _,r in inc[k])
    assert (c['value_constants'],c['type_constants'])==expect[names.index(n)]
    print(n,inc[k])
assert [sum(k[:len(a)]==a for k in found) for a in prefixes]==[5,20]
for k in sorted(found):
    a=next(a for a in prefixes if k[:len(a)]==a)
    assert inc[k]==[(fmt(a),'value_constants')]
    print(fmt(k),inc[k])
```

No new native Lean execution, rh_scan/rh_prune/rh_reduce/rh_auto or CI registration. Original baseline 76149 / matched 76144 lines as manager ledger; **verified net native subtraction ZERO**. Preserve all accepted receipts, including run 46167991747, and open A1–C3, D/E conditional. No general O(N) proof discovery claim.

**RESUME HERE / HANDOFF manager, URT and character boxes:** wait for the actual common-parameter generic-section/tangent-colon supplier derivation at KernelReduction:147–200 from assigned mathematics lane; compare one same-signature in-place proof body against the 54 physical lines, retaining both callers and all external imports. Only then run a changed-edge and constructor-inclusive terminal audit on authorized matched native replay; no further speculative full scans.
