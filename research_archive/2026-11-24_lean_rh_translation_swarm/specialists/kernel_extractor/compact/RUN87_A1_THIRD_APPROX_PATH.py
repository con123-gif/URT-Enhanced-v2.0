"""
RUN87 — actual A1 retained approximation paths, 28 Nov 2026.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau,
Anthropic collaborators and Claude. Read mission c894234c49cf82dac100631755fe71fc01127a7b,
spine 9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e,
all five URT checkpoints, protocols and RUN86. RUN109/RUN111 retained.

Actual native RUN85 Actions 46179850211 artifact 15277202772 downloaded;
ZIP SHA256 b50c1f3e501974ecf67f612a3f9fa6bbfadc4e6cf6c63b179575a83851032d46.
Executed independent Python equivalent of RUN80 audit on its exact graph.
RUN80 key validator expects numeric JSON values; actual exporter uses tagged
canonical decimal strings, including 16711 roster rows with numeric name
components. Preserve tags and exact strings; never flatten IDs for lookup.
Recomputed 8 complete masks from cached constructor-inclusive graph, including
literal/projection/recursor edges. 131780 nodes, 4476746 deduplicated edges,
all 8 masks exactly matched, zero unresolved edges. All 7 expected direct
value edges present, old direct marked-leaf edge absent.
No new Lean invocation; audited actual earlier native artifact. Local
executed result SHA256 8ee8a0461ccbeeebb86a2816cdcdc22d43f816df7324319ff61c4d29f95366dd.

NEW FINDING: three, not two, distinct immediate callers of the old
approximation supplier remain in the new final local root:
  exists_reps_integralAbove mask 255 (all eight roots)
  Data.exists_indexDvd_fourierOp_pow mask 192 (both final roots)
  Parameters.mem_raises_of_jet_bound mask 192 (both final roots).
Original Columns.hasType_markOperator mask 85 (old roots only) is the
fourth immediate caller in union. weylGauge_le_one_of_integralAbove absent
from this union. All four incoming edges are value_constants only.
New final root -> Data.IsGoodDatum.gaugeLe_one ->
Parameters.mem_raises_of_standardData -> Parameters.mem_raises_of_jet_bound
is one exact path. Jet bound also has immediate value parent
Data.IsGoodDatum.mem_raises (mask 192). Therefore a two-caller replacement
cannot retire the old approximation supplier even LOCALLY.

Pinned source checked this run:
ClassReps.lean ae1cca5dba16666224c91ff6a90eaaec2e1e5b33 lines 21-25,95-98;
LiftCharacters.lean db457ba5fb4c37feeb4c22c6b3f47fa9e5a8eb45 lines 128-145;
ConjugatesOfJets.lean 8b841d76bb938d8a18fd4341aa832a20b13dd9e0 lines 121-143;
LocalStatement.lean 9d5bd0d698b0db2850cbd306d8d400d7e99a3547 lines 106-121.

Dynamic branch decision: after accepted marked replacement, inspect exact live
incoming edges instead of repeating the build. Rep uses d=1; Fourier uses
nontrivial d. New jet path uses TWO independent rational points, at g and
g' x d, with d=1 for first and general d for second. StandardData specializes
x=d=y=1 and u=1, so an identity-only jet proof could replace its general call.
But IsGoodDatum.mem_raises directly uses general diagonal entries p^(0,±1)
under marked/basicDoubleCoset hypotheses. Thus identity-only route cannot
retire the general jet caller; backtrack from proposed global cut, retain
it as a local candidate. Merge the common all-place approximation obligation
for reps and first jet point (same theorem schema; actual witnesses separate).
For K integral above p, K intersect d^-1 K d is open and contains 1, so
weak approximation supplies a rational gamma with gamma*g in it. This is
the existing general supplier, not a new removal of weak approximation.
No additional premises, no candidate dependency retired. No O(N) discovery
claim; this audit builds adjacency once and checks fixed eight roots.

RESUME HERE: source-match the two actual jet callers and specialize only
Parameters.mem_raises_of_standardData to d=1 with a single-open-set
approximation helper, retaining the nontrivial marked diagonal jet path.
Do not queue another cold build or claim deletion until native proof transport
and terminal audit. Handoff theta/kernel/integration/audit.
Reproduce: python RUN87_A1_THIRD_APPROX_PATH.py /path/to/outputs/a1/a1_graph
"""
import sys,json,hashlib,collections,array,pathlib
p=pathlib.Path(sys.argv[1]); read=lambda f:json.loads((p/f).read_text())
def need(x,msg):
    if not x: raise ValueError(msg)
def key(a):
    need(isinstance(a,list) and bool(a),'empty name')
    for t,v in a:
        need(t=='s' and isinstance(v,str) or t=='n' and isinstance(v,str) and v.isascii() and v.isdecimal() and str(int(v))==v,'invalid name component')
    return tuple(map(tuple,a))
def nm(s):return tuple(('s',x) for x in s.split('.'))
def disp(a):return '.'.join(v for _,v in a)
for f,expected in [('a1_union.jsonl','c820ac9c94c94e70ba80ea551f431340f05118ca9bfc27743d6f02f75e05a34c'),('root_membership.jsonl','74d62a64281189c91b3ea2d7af354829291a99bd924d87b6c5478bd450dff948')]:
    with (p/f).open('rb') as h:need(hashlib.file_digest(h,'sha256').hexdigest()==expected,'hash mismatch '+f)
s=read('union_summary.json'); roots=s['roots']; N=s['nodes']; need(len(roots)==8 and s['missing']==0 and read('a1_graph_result.json')['graph_audited'],'unaccepted graph')
ids={}; masks=[]; numeric=0
for line in (p/'root_membership.jsonl').open():
    r=json.loads(line); k=key(r['id']); m=r['root_mask'];need(k not in ids and type(m)==int and 0<m<256,'bad membership');ids[k]=len(masks);masks.append(m);numeric+=any(t=='n' for t,v in k)
need(len(ids)==N and collections.Counter(masks)=={int(k):v for k,v in s['mask_histogram'].items()},'membership mismatch')
rev=list(ids); root_ids=[ids[nm(r)] for r in roots]; old='exists_mul_mem_integralAbove'; rep='exists_reps_integralAbove'; gauge='weylGauge_le_one_of_integralAbove'; four='Data.exists_indexDvd_fourierOp_pow'; target=ids[nm(old)]; jet="Parameters.mem_raises_of_jet_bound"; jt=ids[nm(jet)]; jetparents=[]
watched={nm(x) for x in roots+[old,rep,gauge,four]}; values={}; parents=[]; adj=[None]*N; edges=0; footer=False
roles=['type_constants','value_constants','type_projections','value_projections','type_literals','value_literals','constructors','group','parent','mutual_block','quotient_package']
with (p/'a1_union.jsonl').open() as f:
    h=json.loads(next(f));need(h['schema']=='compact-kernel-union-v1' and list(map(key,h['roots']))==list(map(nm,roots)),'header mismatch')
    for line in f:
        r=json.loads(line);need(not footer,'trailing record')
        if r['record']=='footer':need(r['missing']==0 and r['nodes']==N,'footer mismatch');footer=True;continue
        need(r['record']=='node','not node'); k=key(r['id']);i=ids[k];need(adj[i] is None,'duplicate node')
        # Names were validated in membership. Exact typed tuples, no display-string matching.
        resolve=lambda a:ids[tuple(map(tuple,a))]
        deps=set(); hit=[]
        for role in roles:
            ds={resolve(a) for a in r[role]};deps.update(ds)
            if target in ds:hit.append(role)
            if jt in ds and i!=jt:jetparents.append((disp(k),masks[i],role))
        for rule in r['rules']:
            ds={resolve(rule['constructor'])}
            for role in ['constants','projections','literals']:ds.update(resolve(a) for a in rule[role])
            deps.update(ds)
            if target in ds:hit.append('recursor_rule')
        if hit and i!=target:parents.append((disp(k),masks[i],hit))
        if k in watched:values[disp(k)]={disp(rev[resolve(a)]) for a in r['value_constants']}
        need(all(masks[i]&masks[j]==masks[i] for j in deps),'mask closure violation')
        adj[i]=array.array('I',deps);edges+=len(deps)
need(footer and all(a is not None for a in adj) and edges==s['edges'],'edge count mismatch')
# Recompute least reachability from each exact root using the cached adjacency,
# no graph reparse. A mask closure condition alone permits disconnected SCCs.
actual=[0]*N
for b,root in enumerate(root_ids):
    bit=1<<b;q=[root];actual[root]|=bit
    for i in q:
        for j in adj[i]:
            if not actual[j]&bit:actual[j]|=bit;q.append(j)
    a=read(f'audit-{b}.json');need(len(q)==s['per_root'][roots[b]]['nodes']==a['nodes']==a['collectorNodes'] and a['missing']==a['bodyMissing']==a['collectorUnresolved']==0 and a['leanAxiomCount']==a['collectorAxiomCount']==3 and not a['nonstandardAxioms'] and not a['sorryAxInBuiltin'] and not a['sorryAxInStructuralClosure'] and not a['unsafeOrPartialNodes'],'root audit mismatch')
need(actual==masks,'exact membership mismatch')
expected=[(roots[0],old),(roots[0],rep),(roots[1],rep),(rep,old),(roots[6],four),(roots[7],four),(four,old)]
need(all(b in values[a] for a,b in expected) and old not in values[roots[1]],'RUN80 path mismatch')
# One cached BFS from new final caller, recording shortest dependency paths.
q=[root_ids[7]]; prev={q[0]:None}; goals={ids[nm(x)] for x in [rep,four,jet]}
for i in q:
    if goals <= prev.keys():break
    for j in adj[i]:
        if j not in prev:prev[j]=i;q.append(j)
def route(x):
    j=ids[nm(x)]; a=[]
    while j is not None:a.append(disp(rev[j]));j=prev[j]
    return a[::-1]
print(json.dumps({'jet_parents':sorted(jetparents),'paths_from_new_final':{x:route(x) for x in [rep,four,jet]},'nodes':N,'edges':edges,'exact_masks_recomputed':True,'numeric_name_rows':numeric,'expected_value_edges':expected,'old_direct_leaf_edge_absent':True,'named_masks':{x:masks[ids[nm(x)]] if nm(x) in ids else 0 for x in [old,rep,gauge,four]},'all_immediate_parents':sorted(parents),'new_root_parents':[a for a in sorted(parents) if a[1]&170],'global_deletion':False,'new_lean_execution':False},indent=2))
