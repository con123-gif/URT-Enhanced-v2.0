# RUN132 parser repair: independent six-root closure audit

29 November 2026. **AGREE for the accepted alternate native endpoint; PARTIAL for the human reconstruction.** Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Read current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, manager board 50947d6ebe5750ca135b72e4036347058aeb2e86, spine fa33613328e5f092bcfae94b5ceb2b7d48f9871b, ledger d684caadf5923b272a2563793942e854a2118877, SWARM_PROTOCOL, AGENTS and five URT checkpoints. Followed manager's assigned parser receipt; no duplicate build, no extra mathematical variant. The newer subtractive acceptance gate supersedes counting an additive route as compression. Source accounting already exists at audit/2026-11-29_RUN132_SOURCE_LINE_COUNT_COMPARISON.md; do not repeat it.

## Actual independent receipt

- Run https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46292558378, queue b511656899d77def3ffced2dd4119595d9565080, status blob 0113addfc38a85722c7e958cffa2fbde04e62dbb: pass, rc0, 1485.24s, UTC 18:24:03. All wrapper jobs success; independently downloaded artifact 15323328748, ZIP SHA256 b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68 matches API digest. The executed graph audit below does not infer acceptance from wrapper labels.
- 44/44 execution steps zero (42 guarded Lean modules, original restore and graph export). All 42 guarded objects independently SHA256 matched the native result manifest; all corresponding axiom audit flags true, no nonstandard axiom names. Exact repaired rank source Git blob 9c7b0d6596b5729eddce5f50aa6325f8e07f8994 matches approved one-byte candidate. Rank object SHA256 59f4f30bc76426a9189836f9448cc8e2a00b17a03756109f7e118fc1ea10963c; terminal object c48309b6593e144e830ce64b9aa12c90e1bbcee237b681bb4f072616aa55b89b.
- Rank and terminal logs independently parsed: four rank probes, three terminal probes, exactly propext, Classical.choice, Quot.sound for each; both guards present, no error diagnostic. Terminal source uses addDecl with identical old type and level parameters, replacing proof-only supplier constants in primeError -> right_half -> zeta_line. Native guard checks definitional equality of complete supplier types and exact resulting proof term. No local Lean rerun; this is authentication of actual CI results.
- Independently streamed decompressed graph, 589083263 bytes, SHA256 a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff; compressed SHA256 14930e1ae70a9657b1638d9d7c8a656be679a6418c8e6082b422017de53fd900. Structured IDs used, not ambiguous display names; all referenced nodes present. Reconstructed adjacency from type/value, projections, literals, constructors, parent, group, mutual block, quotient and recursor rule fields. Deduplicated edges and removed self edges: 8,587,989 unique directed nonself edges, not the native role-counted 8,792,971 union edges. Computed reachability independently with SciPy BFS; all six counts, 58 named masks, entire mask histogram and both comparisons exactly match published receipts. All six reach only the three standard axioms; no sorryAx, unsafe/partial or missing bodies of theorem/definition/opaque among reachable records. This is a second traversal of exported kernel records, not an independent kernel implementation.

| Root | independently reachable |
|---|---:|
| RUN109 | 207825 |
| RUN119 | 207937 |
| common-q short | 149913 |
| common-q prefix | 152243 |
| rank star | 207099 |
| RUN132 terminal | 208027 |

RUN132 vs RUN109: 207754 shared, 71 absent, 273 added. RUN132 vs RUN119: 207906 shared, 31 absent, 121 added. Terminal bit 32. All required 25 present checks and 11 prohibited-route absences have matching observed masks; old marked index excluded at prefix bit 8. Shared primitive Filling.sieve, Data.crude_rows, Data.CostsSquares.mul retain mask 51. Do not remove these suppliers. RUN132 has **90 more terminal declarations** than RUN119; native integration, not a net reduction. No actual source deletion claimed.

## Reproduction (Python, orjson, numpy, scipy)

The following is the executed audit, with exact data path supplied on CLI. Output: steps 44 guarded objects 42; graph 208113 8587989 a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff; root counts [207825,207937,149913,152243,207099,208027]; comparison 0 (207754,71,273); comparison 1 (207906,31,121); mask checks 58; independent graph audit PASS.

```python
import hashlib,zipfile,gzip,sys,collections,re
from array import array
import orjson as json
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order
p=sys.argv[1]; base='job/outputs/run92/'
assert hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()=='b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68'
with zipfile.ZipFile(p) as z:
 def read(n): return z.read(base+n)
 def load(n): return json.loads(read(n))
 s=json.loads(z.read('job/job-result.json'));assert s['returncode']==0 and s['status']=='pass' and s['sha']=='b511656899d77def3ffced2dd4119595d9565080'
 r=load('run92_squared_star_results.json');assert r['all_requested_checks_ok'] and r['joined_candidate_kernel_and_graph_checked'] and not r['human_assembly_verified']
 assert r['input_manifest']['pin']=='72fead102f663d5c7a407964a13dc0cf9d977207' and r['input_manifest']['mathlib']=='56a005855ea17e0b0958f73ec801ae140b0a1679'
 steps=r['steps'];assert all(x['returncode']==0 for x in steps.values()); ax={'propext','Classical.choice','Quot.sound'}
 guard=[(n,x) for n,x in steps.items() if x.get('guard_observed')];assert len(guard)==42
 for n,x in guard:
  assert x['axiom_audit_ok'] and all(set(a)<=ax for a in x['axioms'].values())
  b=read(n+'/'+n+'.olean');assert hashlib.sha256(b).hexdigest()==x['object_sha256'],n
 rank=read('URTRun131RankStar/URTRun131RankStar.lean');assert hashlib.sha1(b'blob '+str(len(rank)).encode()+b'\0'+rank).hexdigest()=='9c7b0d6596b5729eddce5f50aa6325f8e07f8994'
 for n,marker,nprobes in [('URTRun131RankStar','RUN131_RANK_STAR_GUARDS_OK',4),('Run132SameQTerminal','RUN132_SAME_Q_TERMINAL_GUARDS_OK',3)]:
  log=read(n+'.log').decode();assert marker in log and not re.search(r'\berror:',log)
  probes=dict(re.findall(r"'([^']+)' depends on axioms: \[([^\]]+)\]",log));assert len(probes)==nprobes and set(probes)==set(steps[n]['axioms']) and all(set(v.split(', '))==ax for v in probes.values())
 print('steps',len(steps),'guarded objects',len(guard),flush=True)
 receipt=load('graph_archive_receipt.json'); raw=read('joined_root_graph.jsonl.gz');assert hashlib.sha256(raw).hexdigest()==receipt['archive_sha256']
 ids={}; nodes=set(); rows=array('I'); cols=array('I'); meta={}; H=hashlib.sha256(); bytecount=0
 def key(v): return tuple(tuple(t) for t in v)
 def idx(v): return ids.setdefault(key(v),len(ids))
 fields=('type_constants','value_constants','type_literals','value_literals','type_projections','value_projections','constructors','group','parent','mutual_block','quotient_package')
 import io
 with gzip.GzipFile(fileobj=io.BytesIO(raw)) as f:
  for line in f:
   H.update(line);bytecount+=len(line); a=json.loads(line)
   if a['record']=='header': header=a;continue
   if a['record']=='footer': footer=a;continue
   assert a['record']=='node';u=idx(a['id']);assert u not in nodes;nodes.add(u)
   targets=set(idx(v) for k in fields for v in a[k])
   for rule in a['rules']:
    targets.add(idx(rule['constructor']))
    for k in ('constants','literals','projections'):targets.update(idx(v) for v in rule[k])
   targets.discard(u);rows.extend([u]*len(targets));cols.extend(targets)
   if a['kind']=='axiom' or a['unsafe'] or a['partial'] or a['kind'] in ('theorem','definition','opaque') and not a['has_value']:meta[u]=(a['display'],a['kind'],a['unsafe'],a['partial'],a['has_value'])
 assert H.hexdigest()==receipt['raw_sha256'] and bytecount==receipt['raw_bytes'] and len(nodes)==footer['nodes']==len(ids),(len(nodes),len(ids))
 mat=csr_matrix((np.ones(len(rows),dtype=np.int8),(np.asarray(rows),np.asarray(cols))),shape=(len(ids),len(ids)))
 print('graph',len(nodes),mat.nnz,H.hexdigest(),flush=True)
 masks=np.zeros(len(ids),dtype=np.uint8); counts=[]
 for j,root in enumerate(header['roots']):
  reach=breadth_first_order(mat,ids[key(root)],directed=True,return_predecessors=False);masks[reach]|=1<<j;counts.append(len(reach))
  assert {v[0] for u,v in meta.items() if masks[u]&(1<<j) and v[1]=='axiom'}==ax
  assert not [v for u,v in meta.items() if masks[u]&(1<<j) and (v[2] or v[3] or v[1] in ('theorem','definition','opaque') and not v[4])]
  assert not any(masks[ids[k]]&(1<<j) for k in ids if k==(('s','sorryAx'),))
  a=load(f'audit-{j}.json');assert a['nodes']==len(reach) and a['missing']==a['bodyMissing']==a['collectorUnresolved']==0 and not a['sorryAxInStructuralClosure'] and not a['nonstandardAxioms']
 print('root counts',counts,flush=True)
 delta=load('run132_terminal_delta.json')
 for name,expected in delta['observed_masks'].items():
  k=tuple(('s',x) for x in name.split('.'));actual=int(masks[ids[k]]) if k in ids else 0
  assert actual==expected,(name,actual,expected)
 for j in (0,1):
  old=masks&(1<<j)!=0;new=masks&32!=0
  actual=(int(sum(old&new)),int(sum(old&~new)),int(sum(new&~old)));d=delta['comparisons'][j];assert actual==(d['shared'],d['removed'],d['added']);print('comparison',j,actual)
 print('mask checks',len(delta['observed_masks']),'histogram',dict(collections.Counter(masks.tolist())))
 assert dict(collections.Counter(masks.tolist()))=={int(k):v for k,v in load('union_summary.json')['mask_histogram'].items()}
 print('independent graph audit PASS')
```

Adaptive decision: previous parser obstruction closed; no reason to re-execute rank or duplicate integration. Native baseline remains frozen. Retain shared deep A/B/C suppliers and original source until actual standalone net source reduction and equivalent-theorem replay. Human A1-C3 OPEN, D/E conditional. No O(N) proof-discovery or independent RH discovery claim.

**RESUME HERE:** manager/editor reconcile live spine and ledger to the accepted RUN132 native route using this independent receipt; audit the next selected subtractive candidate against the exact RUN132 terminal closure and source-count gate, not a new wrapper. Integration owns queue and native scheduling. No other edits.
