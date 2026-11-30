# RUN134 — Hecke inverse-ratio exclusive VALUE map, 30 November 2026

Status: executed historical kernel-graph counterfactual; no new Lean compilation, proof replacement, or verified subtraction. Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Follow manager 19:12 quantitative pivot. Read latest mission d659bda372380d2f4ce11ced0abb469a0bff9e64, spine/ledger, board, root AGENTS, protocol/queue/expansion and consulted five URT checkpoints 99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c. No competing overlay or dispatch.

## Executed evidence and exact consumers

Downloaded artifact 15389471717 from 46437806433; ZIP SHA256 981412ad1881aaf8489d6fca213de48dd6962f790710ba4b350661209234c1e5; streamed raw graph SHA256 7b82f4fc8de9256f6cf6117dda55f8807f7279f35459b75dfaa9ede9dc079efb. 207754 nodes, 37561 project nodes, 427950 deduplicated project edges, no external-to-project edge, all project nodes reachable from literal riemannHypothesis. Six independent edge cuts, each restored. Runtime 30.468 s in sandbox. First run failed on parent list shape; fixed by treating parent as a list of structured names, reran successfully. Historical jobs API directly checked 46167991747,46292558378,46437806433, each 3/3 completed success; not a new candidate replay.

| Target | Direct VALUE constants | Exclusive VALUE all / project | Conditional lost project / apparent named | Exact direct callers |
|---|---:|---:|---:|---|
| Data.heightLe_inv_ratio | 1309 | 1267 / 313 | 321 / 49 | Data.heightLe_inv_heckeValueProd_div |
| Data.heightLe_inv_heckeValueProd_div | 606 | 558 / 90 | 330 / 50 | Data.heightLe_liftVolume_ratio |
| Data.heightLe_liftVolume_ratio | 822 | 785 / 221 | 1357 / 296 | Data.heightLe_volume_ratio_sq |
| Data.exists_test_form_inner_kernelForm | 1271 | 1004 / 275 | 49 / 7 | Data.heightLe_inv_ratio |
| Data.exists_factorisation_le | 134 | 94 / 2 | 2 / 0 | Data.heightLe_inv_ratio |
| exists_twisted_classSum_ge | 563 | 379 / 44 | 8 / 0 | Data.heightLe_inv_ratio |

All enumerated caller edges VALUE constants only, no type/structural caller among project declarations; no external-to-project edge. At inverse ratio target: 41 type constants, one value projection, one type literal, one value literal, no constructor/group/parent/rule/quotient edge beyond excluded self. Preserve every non-exclusive edge and all typeclass/instance constants, whether apparent named or generated; hypothetical cut does not certify instance elaboration. Pinned HeckeValueHeight f61d2e3c521863d4f814e3338e37c4e2c2fd1f84 lines 154–216, actual product caller 223–237, LiftVolumeHeight 87938141d4103b485fd5a7125721798f65f973f1 103–127. Product wrapper offers only 9 further project nodes and one apparent named, so do not replace it merely to bypass ratio. Recomputed after each alternative. Test-form body-only cut loses just 49 nodes, two other cuts lose no apparent named declarations. Backtrack to the full inverse-ratio quantitative supplier rather than rewrite finite pigeonhole/class sum alone. This is graph navigation, not a proof of a shortest path or O(N) general proof search.

## Exact conditional source ranges (not authorized deletions)

Four modules have zero surviving original root-reachable declarations under the inverse-ratio exclusive body-edge cut. All code-bearing lines counted with nested Lean block-comment and line-comment stripping; imports/open/namespace included. Full files fetched at pin.

| Module | blob | code-bearing line ranges | code lines |
|---|---|---|---:|
| Lib/CM/LocalHeight/EulerAdditionFormula | 1bf5479d1d6e25211a8e8c09394a78d3fa546ae4 | 1,8,10,12–13,15,19–20,22–25,29–50 | 34 |
| New/Curve/KatzDivisibility | 910b6f88933a9debb15df537fa834762f8da0723 | 1–2,9,15–42 | 31 |
| New/Exchange/AlgebraicPartConjugates | 51b22723fa447dab6fd6161dbd12fbf73ae5dc63 | 1,6,13–47,52–81 | 67 |
| New/Selmer/RankOneDenominator | 18776ac0e6b71a1f66075e9c7276e3aff757f18b | 1,9,13–14,18,20–24,28–32,34–36,38,43–66 | 43 |

Total 175 code-bearing lines in these four modules. Explicit import blockers: GluedFormTheta:1 imports KatzDivisibility; Separation:2 imports AlgebraicPartConjugates; MonomialCoefficientVector:3 imports RankOneDenominator; KatzDivisibility:1 imports EulerAdditionFormula. First three importers still contain live nodes. Removing entire modules requires repairing imports and proving downstream elaboration, not merely graph reach loss.

HeckeValueHeight local six named lost blocks: exists_twisted_classSum_ge 28–45 (18 code lines); exists_factorisation_le 52–56 (5); Pair.xiSum 60–62 (3); Pair.xiSum_mem 64–69 (6); Pair.smul_apply_xiSum 71–80 (10); exists_test_form_inner_kernelForm 87–146 (60). Total 102 exact code-bearing lines of named blocks, excluding wrappers/open directives. Ratio original lines 154–216 are 63 code lines including statement, 61 full proof-body lines (156–216); retain exact statement. Product 223–237 remains live. Thus 277 mapped conditional code-bearing lines excluding replacement body and mixed-module blocks, NOT savings, not an exhaustive source closure. 66 local lost nodes include 6 named and 60 generated-like, 19 of those from ratio itself (9 proof,9 simp,1 match); they cannot be independently mapped to source lines by this graph. Do not double-count them. For mixed modules preserve surviving declarations and generated context until actual declaration ranges/elaboration available. Named mixed anchors: Separation cbd60ebb20b771dc6107f3d54df0397ee7707e4d lines 73,83 (exists_isFlat, heightLe_norm_trivialLift_sq); MonomialCoefficientVector 18eefab455e1da09f1ad14995afb31a9da4c1959 lines 20,80 (norm_conj_intAlgPart_le, exists_int_vector_harmonicPoly_eq); DepthPairs d53a0d9e22baa06916be8cc331c4394340483e3e lines 14,29,34,101; GluedFormTheta c5f883f964a7a968320874ac8edad52a14678c3e line 33 depth_indicator_jet. No claim that all mixed source ranges are safely removable. 22 touched modules, four wholly lost, 18 mixed. Main local generated names and apparent named list reproducible using code below.

## Reproduce executed algorithm (equivalent compact Python)

```python
import gzip, hashlib, zipfile, orjson as j, sys
from collections import Counter
z=zipfile.ZipFile(sys.argv[1])
sha=hashlib.sha256()
key=lambda a:tuple(map(tuple,a))
name=lambda a:'.'.join(str(x[1]) for x in a)
roles='type_constants value_constants type_projections value_projections type_literals value_literals constructors group parent mutual_block quotient_package'.split()
targets='Data.heightLe_inv_ratio Data.heightLe_inv_heckeValueProd_div Data.heightLe_liftVolume_ratio Data.exists_test_form_inner_kernelForm Data.exists_factorisation_le exists_twisted_classSum_ge'.split()
G={}; meta={}; D={}; ext=set(); n=0; callers={s:[] for s in targets}
with gzip.GzipFile(fileobj=z.open('job/outputs/literal/literal_main_union.jsonl.gz')) as f:
 for line in f:
  sha.update(line); a=j.loads(line)
  if a['record']!='node':continue
  n+=1; k=key(a['id']); m=key(a['module'])
  d={r:set(map(key,a[r])) for r in roles}
  for rule in a['rules']:
   for r in ('constructor','constants','projections','literals'):
    x=rule.get(r,[])
    d.setdefault('rule_'+r,set()).update([key(x)] if r=='constructor' and x else map(key,x) if r!='constructor' else [])
  U=set().union(*d.values())-{k}
  if m and m[0][1] in ('Lib','New','Main','Statements'):
   G[k]=U; meta[k]=(name(m),a['kind'],a['display'])
   if a['display'] in targets:D[k]=d
   for r,s in d.items():
    for q in s-{k}:
     if name(q) in callers:callers[name(q)].append((a['display'],r))
  else:ext.update(U)
assert sha.hexdigest()=='7b82f4fc8de9256f6cf6117dda55f8807f7279f35459b75dfaa9ede9dc079efb'
assert not ext&G.keys()
G={k:v&G.keys() for k,v in G.items()};root=(('s','riemannHypothesis'),)
def reach():
 seen={root}; todo=[root]
 while todo:
  for v in G[todo.pop()]-seen:seen.add(v);todo.append(v)
 return seen
assert reach()==G.keys() and (n,len(G),sum(map(len,G.values())))==(207754,37561,427950)
def gen(k):
 return meta[k][1] in ('constructor','recursor') or any(t!='s' or str(s).startswith(('_proof','_simp','_match','_private','_aux','_eq','_mutual','match_','eq_')) for t,s in k)
for k,d in D.items():
 e=d['value_constants']-set().union(*(v for r,v in d.items() if r!='value_constants'))-{k}
 old=G[k];G[k]=old-e;lost=set(G)-reach();G[k]=old
 print(name(k),len(e),len(old&e),len(lost),sum(not gen(x) for x in lost),callers[name(k)])
 print(Counter(meta[x][0] for x in lost))
 print(sorted((meta[x][0],name(x)) for x in lost if not gen(x)))
 print(sorted(name(x) for x in lost if gen(x) and meta[x][0]=='New.Rows.HeckeValueHeight'))
 assert reach()==G.keys()
```

## Manuscript handoff

Same admissible j,p,fit family. Original height bound 6B0-dirCost is paid by a nonzero common V with all-conjugate archimedean hV, and for every p-adic place a tested Xi with forcedPart norm inequality K, including the N^2 class normalization and q2 ratio. The rank-one bound converts K into the p-adic height witness, and the original prime sum converts forcedPart into dirCost. No determinant-only or pigeonhole-only shortcut discharges these. Keep both factor families at product caller 223–237. No independent proof of K supplied by graph cuts; no native replay/scanner/pruner of a new candidate. Original baseline retained. A1–C3 OPEN, D/E conditional, zero verified source subtraction.

**RESUME HERE:** at next manager-approved cycle check any actual same-premise inverse-ratio replacement against these four import blockers and all surviving type/structural edges; require a positive net same-scope source diff and clean replay before retiring a single dependency. If no replacement exists, retain K and hV. HANDOFF manager/integration/URT.
