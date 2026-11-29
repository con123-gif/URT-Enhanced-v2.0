import sys, hashlib, zipfile, gzip, collections, re, json, time
from array import array
import orjson
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order

def require(ok, msg):
    if not ok: raise ValueError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def key(v): return tuple(tuple(t) for t in v)
def mod(v): return '.'.join(str(t[1]) for t in v)
base='job/outputs/run92/'
t=time.perf_counter()
with zipfile.ZipFile(sys.argv[1]) as z:
    require(hashlib.file_digest(open(sys.argv[1],'rb'),'sha256').hexdigest()=='b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68','ZIP digest')
    def read(n): return z.read(base+n)
    def load(n): return json.loads(read(n))
    r=load('run92_squared_star_results.json'); m=r['input_manifest']; stages={s['module']:s for s in m['stages']}
    require(m['pin']=='72fead102f663d5c7a407964a13dc0cf9d977207' and m['mathlib']=='56a005855ea17e0b0958f73ec801ae140b0a1679','pins')
    require(r['joined_candidate_kernel_and_graph_checked'] and not r['human_assembly_verified'] and all(s['returncode']==0 for s in r['steps'].values()),'receipt')
    imports={}; src={}; ax={'propext','Classical.choice','Quot.sound'}
    for n,s in stages.items():
        b=read(f'{n}/{n}.lean'); v=r['steps'][n]; src[n]=b.decode()
        require(blob(b)==s['sha'] and sha(read(f'{n}/{n}.olean'))==v['object_sha256'],n)
        require(v['guard_observed'] and v['axiom_audit_ok'] and set(v['axioms'])==set(s['probes']) and all(set(a)<=ax for a in v['axioms'].values()),n+' guards')
        imports[n]=[i for l in src[n].splitlines() if l.startswith('import ') for i in l.split()[1:]]
    rec=load('graph_archive_receipt.json'); ids={}; nodes={}; rows=array('I'); cols=array('I'); H=hashlib.sha256(); size=0
    def idx(v): return ids.setdefault(key(v),len(ids))
    fields=('type_constants','value_constants','type_literals','value_literals','type_projections','value_projections','constructors','group','parent','mutual_block','quotient_package')
    with gzip.GzipFile(fileobj=z.open(base+'joined_root_graph.jsonl.gz')) as f:
        for l in f:
            H.update(l);size+=len(l); a=orjson.loads(l)
            if a['record']=='header': header=a;continue
            if a['record']=='footer': footer=a;continue
            require(a['record']=='node','record');u=idx(a['id']);require(u not in nodes,'duplicate')
            nodes[u]=(mod(a['module']),a['display'],a['kind'])
            targets={idx(v) for k in fields for v in a[k]}
            for rule in a['rules']:
                targets.add(idx(rule['constructor']))
                for k in ('constants','literals','projections'): targets.update(idx(v) for v in rule[k])
            targets.discard(u);rows.extend([u]*len(targets));cols.extend(targets)
    require(H.hexdigest()==rec['raw_sha256'] and size==rec['raw_bytes'] and len(nodes)==len(ids)==footer['nodes'],'graph authentication')
    mat=csr_matrix((np.ones(len(rows),dtype=np.int8),(np.asarray(rows),np.asarray(cols))),shape=(len(ids),len(ids)))
    require(mod(header['roots'][5])=='run132_same_q_zeta_line','root')
    live=breadth_first_order(mat,ids[key(header['roots'][5])],return_predecessors=False)
    require(len(live)==load('audit-5.json')['nodes']==208027,'closure')
    allmods=collections.Counter(v[0] for v in nodes.values()); lm=collections.Counter(nodes[u][0] for u in live)
    require(sum(lm.values())==len(live),'module partition')
    prior={x['compiled_module']['name'] for x in m['chain']}|{m['base_module']['name']}
    out={n:{'terminal':lm[n],'union':allmods[n],'importers':[k for k,v in imports.items() if n in v], 'live_declarations':sorted(nodes[u][1] for u in live if nodes[u][0]==n)} for n in sorted(set(stages)|prior)}
    upstream=[n for n in lm if n.startswith(('New.','Lib.')) or n=='Statements']
    print(json.dumps({'terminal_nodes':len(live),'unique_edges':mat.nnz,'modules':out,'upstream_module_count':len(upstream),'upstream_nodes':sum(lm[n] for n in upstream),'seconds':round(time.perf_counter()-t,3)},indent=2))
