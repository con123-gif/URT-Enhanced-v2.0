# RUN102 — actual terminal cost paths and ungraded injectivity reduction
29 November 2026. Dependency lane; independent artifact traversal EXECUTED; ungraded chain lemma HUMAN-DERIVED, NOT native-replayed. Independent human RH OPEN. Credit Alpöge, Sernau, Claude and collaborators. Compact source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission c894234c49cf82dac100631755fe71fc01127a7b; spine 7cf933971cff3eb7d48a6923e7741ccce16db415; ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e. Five lightning checkpoints, SWARM, AGENTS, HANDOFF reviewed; peer HEAD c74d55523fc03d6c2dcd5c179ce0acc5e6d775ca (A1 jet caller transport) is separate. Previous verified baseline 46167991747 and selected relative terminal 46206535867 preserved. RUN101 447d576802ff4a94db4fe164db3dabf5a92cd577.
 
## Actual graph evidence
Downloaded artifact 15288636640 from the accepted relative terminal run, not a fresh compile. Compressed graph SHA256 769456d2fd7dfc6b544f0672b78d2c66f0e0d5251d0b056bcbfb77ab4b802e15, raw d94032328dbf818e50eebeb08027f5861c9e376e1bfcff0de0da1597f47cdab0, membership 192a594d87dca204e05c5d1e7b36e8c2716ea4f706055250f2f4f082879d68ae: all independently matched. Parse tagged Lean name components, never identify names by lossy display. Reconstruct all constructor/type/value/literal/projection/parent/mutual/quotient/rule edges, deduplicate destinations retaining role bitmasks. Union 207875 nodes / 8757316 distinct directed edges including self edges; terminal 207837 / 8749267 exactly, all 207875 membership flags agree with independent BFS, zero missing names. All four exact targets mask 63. All shortest paths below are pure value edges, not merely structural dependencies. Value-only traversal 204924 nodes, 8673107 edge inspections. Shared BFS for all targets, one incoming-edge pass, one diagnostic cut BFS. Python runtime 23.786s (one execution including hashing/parse and traversals; no comparative speed claim). No new Lean kernel execution, rh_scan/prune/reduce/auto/frontier or CI pass claimed.
 
Common prefix P = dep96_relative_zeta_line → dep96_relative_right_half → dep96_relative_primeError → dep96_relative_star → Data.dep96_relative_C. Shortest suffixes:
- Data.dep95_heightLe_volume_ratio_sq → Data.dep94_split_volume_factor → Data.exists_isTriangle (7 total edges).
- Same split → IsTriangle.inner_weightedChain_eq (7).
- Same split → Data.exists_isTriangle → Data.CostsSquares.mul / Data.CostsSquares.of_norm_sq_eq_mul_card_zpow (8 each).
All direct terminal-live nonself callers (all value_constants):
| Target | Callers |
|---|---|
| Data.exists_isTriangle | Data.gridLevelForms_eq_map_iotaPlus; Data.iotaAtLevel_injective; Data.dep94_split_volume_factor |
| IsTriangle.inner_weightedChain_eq | Data.dep94_split_volume_factor |
| Data.CostsSquares.mul | Data.descent_past_gridPathMap; Data.exists_isTriangle; Data.hasRoute_succ; Data.gridPeriod_climb |
| Data.CostsSquares.of_norm_sq_eq_mul_card_zpow | Data.CostsSquares.one; Data.exists_isTriangle; Data.hasRoute_succ |
 
Recomputed resistance after hypothetical suppression ONLY of the two split-factorization value edges to triangle and inner_weightedChain_eq: 207831 reachable (six fewer, not a proved deletion); inner_weightedChain_eq absent, other three survive. Explicit bypass witnesses from P:
- Data.urt_chain_volume_ne_zero → Data.iotaAtLevel_injective._simp_1 → Data.iotaAtLevel_injective → Data.exists_isTriangle → Data.CostsSquares.of_norm_sq_eq_mul_card_zpow.
- Data.heightLe_volume_rows → Data.crude_rows → Data.gridPeriod_climb → Data.CostsSquares.mul.
- Data.heightLe_volume_rows → Data.crude_rows → Data.exists_isTidy_integral_eq_gridPeriod → Data.gridLevelForms_eq_map_iotaPlus → Data.exists_isTriangle.
Hence reject the single-factorization-cut branch as a global cost removal. Replacing generic multiplication by an equivalent helper cannot eliminate the actual cost premise. The direct chain nonzero and row reachability now share a common ungraded injectivity subgoal. The independent crude-row graded cost branch must remain. No deletions made.
 
## Human mathematical reduction: ungraded weighted-chain injectivity
Pinned TriangleNorms.lean 7fbffde1546ee8fb2cf919567908a89a7c80de07, ChainNorms.lean 81063837780f8c2663c14fba08a403b82adaa49e (line 53), RowsReached.lean 0b7103b47e41866a41826f16cc4dc72b0b0e6567 (line 39), TriangleArrows.lean cbbd1f5b49f575b5097be80369e485ba5dd42d1e (line 113). Retain the same triangle size m, all complex inner product spaces, maps a and d, linear isometries j, nonzero natural weights w; fix any twist t. Write W(i,n) = (w_(n-1) a_(i,n-1)) ... (w_0 a_(i,0)), W(i,0)=id. Drop cost_one, cost_mul and the entire G-conditional second conjunct of square_law. Keep only its first identity, for i+n+1<m, after extensionality in the first inner argument:
  w_n a_(i+1,n) d_(i,n) = conj(beta_n)^(-1) w_(n+2) d_(i,n+1) a_(i,n+1).
Keep the length-one return property: for i<m and y in V there exists v with j_(i+1) v = d_(i,0) a_(i,0) j_i y and (v=0 implies y=0). The adjoint half of length_one is also unnecessary for injectivity itself (it remains required for the determinant and other callers).
 
For i+n<m, induction in n gives W(i+1,n) d_(i,0) a_(i,0) = c_(i,n) d_(i,n) W(i,n+1). Base c_(i,0)=1/w_0; successor multiply on left by w_n a_(i+1,n) and substitute the retained square identity, obtaining c_(i,n+1)=c_(i,n) conj(beta_n)^(-1) w_(n+2)/w_(n+1). This only divides by nonzero w. No beta nonzero is assumed; the source uses totalized complex inverse, and no division by beta is performed beyond its existing inverse.
 
Induct on n for all i+n≤m. At n=0, j_i is injective by isometry. If W(i,n+1) j_i y=0, the retained return property produces v, and the descent identity implies W(i+1,n) j_(i+1) v=0. Since (i+1)+n≤m, induction gives v=0 and then y=0. Thus the exact conclusion of IsTriangle.eq_zero_of_weightedChain follows under the weakened premises, without M, G, or an arithmetic height. This is an ordinary mathematical proof of a generic replacement, not yet an actual source-level Data theorem. The original Data.exists_isTriangle constructs both graded and ungraded parts together; its weakened constructor still needs exact square-law and return witnesses, not supplied by this abstraction alone. Do not instantiate the weakened record via the full original triangle and claim deletion.
 
The other graded route is pinned CrudeRows.lean e84f4b0e67ed7dbfd727f8ec2dbf05a8d1e5440c lines 52,109 and RowLadder.lean 1b9bd28609da6f038003d3bc080aa41f37adbc88 line 40. These actually combine costs of square-law scalars. CostOfSquares.lean 3842be43cd82966d3398d9929f72dd7667a62f4d lines 22,33. Keep it separate. No numerical cost bound inferred from injectivity.
 
## Reproduction
Executed sandbox script run102_path_audit.py SHA256 b0cb8f3cee41e2ae0aec23762a6cc487c64a70eba6d95d55ad6b3812fa8ec902; output (including two progress lines) SHA256 9c8ad3709a80dcffe45911703b5f25b18d55566181aa633a93bfc30e07cd6e67. Exact source below (Python 3, orjson); output timing naturally differs. Download artifact ZIP through authenticated GitHub Actions. Invoke python run102_path_audit.py path/to/zip.
 
```python
import sys, gzip, hashlib, zipfile, json, time
from array import array
from collections import deque, Counter
import orjson
ZIP=sys.argv[1]
PREFIX='job/outputs/run92/'
EXPECTED={'joined_root_graph.jsonl.gz':'769456d2fd7dfc6b544f0672b78d2c66f0e0d5251d0b056bcbfb77ab4b802e15','root_membership.jsonl':'192a594d87dca204e05c5d1e7b36e8c2716ea4f706055250f2f4f082879d68ae'}
RAW='d94032328dbf818e50eebeb08027f5861c9e376e1bfcff0de0da1597f47cdab0'
ROOT='dep96_relative_zeta_line'
TARGETS=['Data.exists_isTriangle','IsTriangle.inner_weightedChain_eq','Data.CostsSquares.mul','Data.CostsSquares.of_norm_sq_eq_mul_card_zpow']
# Preserve tagged Lean Name components (numeric name components are not strings).
def key(name):return tuple(map(tuple,name))
def name_string(n):return '.'.join(str(v) for k,v in n)
roles={'type_constants':1,'value_constants':2,'type_literals':4,'value_literals':8,'type_projections':16,'value_projections':32,'constructors':64,'group':128,'mutual_block':256,'parent':512,'quotient_package':1024,'rule_constants':2048,'rule_literals':4096,'rule_projections':8192,'rule_constructor':16384}
def labels(bits):return [k for k,v in roles.items() if v&bits]
t0=time.monotonic()
with zipfile.ZipFile(ZIP) as z:
    for f,h in EXPECTED.items():
        with z.open(PREFIX+f) as s: assert hashlib.file_digest(s,'sha256').hexdigest()==h, f
    with z.open(PREFIX+'root_membership.jsonl') as s:
        index={}; names=[]; masks=[]
        for line in s:
            x=orjson.loads(line); k=key(x['id']); assert k not in index
            index[k]=len(names); names.append(k); masks.append(x['root_mask'])
    N=len(names); print('membership',N,flush=True)
    # Exact string-tagged identifiers for named targets; no lossy display join.
    lookup=lambda n:index[tuple(('s',x) for x in n.split('.'))]
    target_ids={n:lookup(n) for n in TARGETS}; root=lookup(ROOT)
    start=array('I',[0])*N; end=array('I',[0])*N; dest=array('I'); role=array('H'); module=['']*N; seen=set(); raw_hash=hashlib.sha256(); record_counts=Counter(); all_misses=Counter(); terminal_misses=Counter()
    with z.open(PREFIX+'joined_root_graph.jsonl.gz') as f, gzip.GzipFile(fileobj=f) as g:
        for line in g:
            raw_hash.update(line); x=orjson.loads(line); record_counts[x['record']]+=1
            if x['record']!='node':continue
            i=index[key(x['id'])]; assert i not in seen; seen.add(i); module[i]=name_string(x['module']); edges={}
            def add(items, r):
                for item in items:
                    k=key(item); j=index.get(k)
                    if j is None:
                        all_misses[name_string(k)]+=1
                        if masks[i]&32:terminal_misses[name_string(k)]+=1
                    else:edges[j]=edges.get(j,0)|r
            for field in ('type_constants','value_constants','type_literals','value_literals','type_projections','value_projections','constructors','group','mutual_block','quotient_package'):
                add(x[field],roles[field])
            if x['parent']:add(x['parent'],roles['parent'])
            for r in x['rules']:
                for field in ('constants','literals','projections'):add(r[field],roles['rule_'+field])
                add([r['constructor']],roles['rule_constructor'])
            start[i]=len(dest);dest.extend(edges.keys());role.extend(edges.values());end[i]=len(dest)
    assert raw_hash.hexdigest()==RAW,(raw_hash.hexdigest(),RAW)
    assert len(seen)==N and not all_misses,(len(seen),all_misses.most_common(5))
    print('loaded',len(dest),'edges',time.monotonic()-t0,flush=True)
    # Traverse once, sharing prefixes across targets. Ignore self loops for distance.
    def walk(root, allowed, suppressed=frozenset()):
        prev=array('i',[-1])*N; via=array('H',[0])*N; prev[root]=root; q=deque([root]); count=0; visits=0
        while q:
            i=q.popleft();count+=1
            for e in range(start[i],end[i]):
                j=dest[e]; r=role[e]; visits+=1
                if (i,j) in suppressed:r&=~2 # hypothetical value-only edge cut, preserves all other roles
                if r&allowed and prev[j]==-1:
                    prev[j]=i;via[j]=r;q.append(j)
        return prev,via,count,visits
    def path(p,v,j):
        if p[j]<0:return None
        out=[]
        while p[j]!=j:
            out.append({'from':name_string(names[p[j]]),'to':name_string(names[j]),'roles':labels(v[j])});j=p[j]
        return out[::-1]
    p,v,n,e=walk(root,32767)
    assert n==207837 and all((p[i]!=-1)==bool(masks[i]&32) for i in range(N))
    assert all(masks[i]&32 for i in target_ids.values())
    # All immediate terminal-live callers, preserving every observed role.
    incoming={j:[] for j in target_ids.values()};
    for i in range(N):
        if p[i]<0:continue
        for k in range(start[i],end[i]):
            j=dest[k]
            if j in incoming and i!=j:incoming[j].append({'name':name_string(names[i]),'module':module[i],'roles':labels(role[k]),'path':path(p,v,i)})
    # Re-evaluate after removing the verified direct factorization-to-triangle proof edges hypothetically.
    # This is not a mathematical replacement. Never suppress a type or structural edge.
    cuts=[]
    for j in (target_ids[TARGETS[0]],target_ids[TARGETS[1]]):
        for i in range(N):
            if p[i]<0 or not name_string(names[i]).startswith('Data.dep94_'):continue
            for k in range(start[i],end[i]):
                if dest[k]==j and role[k]&2:cuts.append((i,j))
    pv,vv,nv,ev=walk(root,2)
    pc,vc,nc,ec=walk(root,32767,frozenset(cuts))
    out={'hashes':EXPECTED,'raw_hash':RAW,'record_counts':dict(record_counts),'union_nodes':N,'union_edges_including_self':len(dest),'terminal_nodes':n,'terminal_edges_including_self':e,'terminal_membership_exact':True,'value_only_nodes':nv,'value_only_edge_inspections':ev,'targets':{s:{'mask':masks[j],'shortest_constructor_inclusive_path':path(p,v,j),'shortest_value_only_path':path(pv,vv,j),'live_direct_callers':incoming[j]} for s,j in target_ids.items()},'hypothetical_value_edge_cut':{'cuts':[(name_string(names[i]),name_string(names[j])) for i,j in cuts],'nodes':nc,'inspections':ec,'targets':{s:path(pc,vc,j) for s,j in target_ids.items()}},'elapsed_seconds':time.monotonic()-t0}
    print(json.dumps(out,indent=2,ensure_ascii=False))
```
 
RESUME HERE: prepare a separate ungraded triangle constructor by projecting only the first square law and return witness directly from the pinned TriangleArrows.lean proof (not by calling Data.exists_isTriangle), together with the generic cost-free injectivity lemma above; inspect which actual local tame/square suppliers survive, then use the shared native runner for exact original Data.iotaAtLevel_injective and row-level reachability callers. Do not remove graded determinant or crude-row suppliers. HANDOFF integration/kernel/audit: native graph identifies three independent live routes; the generic ungraded induction removes cost hypotheses mathematically but awaits its actual constructor and terminal audit. Preserve all previous proofs and schedules.
