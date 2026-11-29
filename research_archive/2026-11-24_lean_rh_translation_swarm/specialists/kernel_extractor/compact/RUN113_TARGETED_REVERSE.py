#!/usr/bin/env python3
"""RUN113 targeted archived RUN132 kernel reverse edges; 29 November 2026.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Compact source 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0.
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Manager assignment f83fd77a9237a06a58284c16a4a2f4bd659905aa.
Run: python RUN113_TARGETED_REVERSE.py RUN132.zip > reverse.json
Actual local execution on artifact 15323328748 (run 46292558378):
ZIP/raw hash, six root counts, full mask histogram, published masks and
axiom closure reconciliation passed. Output SHA256
e1936595517b93064631c816e8d62007b3a2a489d7b50457f2a2b679683e6932.
The resolved constant ID is [["s","exists_comparison_forms"]], not
New.Rows.ComparisonForms.exists_comparison_forms. Mask 51 = roots 0,1,4,5.
Exactly one nonself direct value caller: Data.heightLe_liftVolume_ratio
(mask 51); no type or nonself structural callers. Source ComparisonForms
14ef893c54f5db837ea7e4f143b2b1a444b89b5a; LiftVolumeHeight
87938141d4103b485fd5a7125721798f65f973f1. Both read at compact pin.
24 selected first-level suppliers, 51 new second-level, all mask 51.
Actual value-only theorem edges (all mask 51):
Data.eq_zero_of_integral_fNatural_tableTheta, inner_adjoint_comparisonForm,
tableTheta_adjoint_eq_zero, comparisonForm_mem_integralForms,
normSqAt_comparisonForm_le each has only exists_comparison_forms as
nonself direct consumer. Data.cosetKernelSum_eq_fNatural also feeds
Data.mul_fNatural_mem_rapidOfLevel_and_hol, so cannot retire it by changing
only the existential assembly. Data.finrank_rows_eq_finrank_goodForms
has four RUN132-live callers including Data.dep94_split_volume_factor
(mask 50), Data.finrank_rows_le_mass, Data.heightLe_liftVolume_ratio,
exists_comparison_forms (all 51); historical volume_iota caller mask 1.
Data.finrank_rows_ne_zero also has two old-only callers (mask 1).
27 old-module union declarations: LongForms 12, FitTwistsExist 15;
25 mask 1, two mask 3; all absent at terminal bit 32. Exact reverse
sets including generated proof constants in emitted JSON. No deletion.
Adaptive route: use source-name resolution -> exact value caller ->
single-consumer separation and testedness -> reject blanket weakening:
the actual height caller destructures H,ad,sur,tst,int,S and uses
sur for determinant nonzero, tst for both arch/padic determinant bounds,
int and S for their respective bounds, H for nonzero/ratio, ad for
Gram identity. Keep same gamma,A,gl and same D,j,theta. The source
uses U for both surjectivity and testedness. Reuse U, not a new wrapper;
finite-dimensional abstract injectivity alone cannot supply integrality,
testedness or the ratio. Kernel graph is not import-elaboration graph.
No module census rerun, no cold build, no native replacement, no global
proof or O(N) general proof discovery. Output is a selected edge projection.
RESUME HERE: URT/integration use exact singleton reverse edge to review
in-place ComparisonForms 200-227 with Data.heightLe_liftVolume_ratio,
and only propose a net-negative source patch preserving all six clauses.
HANDOFF TO: URT compression, integration, manager.
"""
import hashlib, json, gzip, zipfile, sys
from array import array
from collections import Counter

def need(b,m):
    if not b: raise ValueError(m)
def main(path):
    with open(path,'rb') as f:
        need(hashlib.file_digest(f,'sha256').hexdigest()=='b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68','zip hash')
    names={}; keys=[]; rows={}; modules={}; kinds={}; h=hashlib.sha256(); header=footer=None
    def intern(x):
        k=tuple(tuple(y) for y in x)
        i=names.get(k)
        if i is None:
            i=len(keys); names[k]=i; keys.append(k)
        return i
    roles=(('type_constants','type_projections','type_literals'),('value_constants','value_projections','value_literals'),('constructors','group','parent','mutual_block','quotient_package'))
    with zipfile.ZipFile(path) as z, gzip.GzipFile(fileobj=z.open('job/outputs/run92/joined_root_graph.jsonl.gz')) as f:
        expected=json.loads(z.read('job/outputs/run92/union_summary.json'))
        delta=json.loads(z.read('job/outputs/run92/run132_terminal_delta.json'))
        for line in f:
            h.update(line); r=json.loads(line); t=r['record']; need(footer is None,'trailing data')
            if t=='header':need(header is None,'duplicate header');header=r;continue
            if t=='footer':footer=r;continue
            need(header is not None and t=='node','invalid node'); i=intern(r['id']);need(i not in rows,'duplicate node')
            need(not r['unsafe'] and not r['partial'],'unsafe/partial')
            need(r['kind'] not in ('theorem','definition','opaque') or r['has_value'],'missing body')
            groups=[set(intern(x) for field in fs for x in r[field]) for fs in roles]
            for rule in r['rules']:
                groups[2].add(intern(rule['constructor']));groups[2].update(intern(x) for field in ('constants','projections','literals') for x in rule[field])
            rows[i]=tuple(array('I',g) for g in groups)
            modules[i]=tuple(tuple(x) for x in r['module']); kinds[i]=r['kind']
    need(h.hexdigest()=='a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff','raw hash')
    need(header['schema']=='compact-kernel-union-v1' and footer['nodes']==len(rows)==len(keys)==208113 and footer['missing']==0,'roster')
    roots=[intern(x) for x in header['roots']]; need(len(set(roots))==6,'root count')
    need(['.'.join(str(v) for _,v in keys[i]) for i in roots]==expected['roots'],'root order')
    def mod(s):return tuple(('s',x) for x in s.split('.'))
    cm=mod('New.Rows.ComparisonForms'); retired={mod('New.Endgame.LongForms'),mod('New.Selmer.FitTwistsExist')}
    mainids=[i for i in rows if modules[i]==cm and keys[i][-1]==('s','exists_comparison_forms')];need(len(mainids)==1,'ambiguous main target'); target=mainids[0]
    # Select actual direct suppliers from the proof value, including source-named
    # suppliers and all same-module declarations; no assumption about namespace.
    wanted={'cosetKernelSum_eq_fNatural','finrank_rows_ne_zero','finrank_rows_eq_finrank_goodForms','eq_zero_of_integral_fNatural_tableTheta','inner_adjoint_comparisonForm','comparisonForm_mem_integralForms','normSqAt_comparisonForm_le','tableTheta_adjoint_eq_zero','comparisonForm','lineScale','glueLattice','weilScalar','heckeValueProd','goodLift'}
    # Include direct suppliers of the target, and second-level selected dependencies of these suppliers.
    suppliers=set(); frontier={target}; stages=[]
    for depth in range(2):
        discovered={j for i in frontier for group in rows[i][:2] for j in group if j!=i and (keys[j][-1][1] in wanted or modules[j]==cm)}-suppliers-{target}
        stages.append(discovered);suppliers|=discovered;frontier=discovered
    removed={i for i in rows if modules[i] in retired}; targets={target}|suppliers|removed
    # Compute masks using incremental root-bit propagation. Each root bit is
    # processed at most once per node; no graph regeneration or module census.
    masks=bytearray(len(keys)); q=[]
    for k,r in enumerate(roots):q.append((r,1<<k));masks[r]|=1<<k
    for i,bit in q:
        for group in rows[i]:
            for j in group:
                if not masks[j]&bit:masks[j]|=bit;q.append((j,bit))
    counts={str(i):v for i,v in Counter(masks).items()};need(counts==expected['mask_histogram'],'mask histogram')
    need(all(sum(bool(m&(1<<k)) for m in masks)==expected['per_root'][n]['nodes'] for k,n in enumerate(expected['roots'])),'root totals')
    for n,m in delta['observed_masks'].items():
        k=names.get(mod(n));need((masks[k] if k is not None else 0)==m,'published mask '+n)
    ax={i for i in rows if kinds[i]=='axiom'}
    for entry in header['root_axioms']:
        r=names[tuple(tuple(x) for x in entry['root'])]; bit=1<<roots.index(r)
        need({i for i in ax if masks[i]&bit}=={names[tuple(tuple(y) for y in x)] for x in entry['lean_collect_axioms']},'axiom closure')
    rev={i:[[],[],[]] for i in targets}
    for i,groups in rows.items():
        for k,group in enumerate(groups):
            for j in group:
                if j in targets:rev[j][k].append(i)
    def rec(i):return {'id':keys[i],'module':modules[i],'kind':kinds[i],'mask':masks[i]}
    def order(i):return repr(keys[i])
    def detail(i):
        return dict(rec(i), reverse={role:[rec(j) for j in sorted(rev[i][k],key=order)] for k,role in enumerate(('type','value','structural'))}, selected_outgoing={role:[rec(j) for j in sorted((j for j in rows[i][k] if j in targets),key=order)] for k,role in enumerate(('type','value','structural'))})
    out={'root_order':expected['roots'],'terminal_bit':32,'raw_sha256':h.hexdigest(),'target':detail(target),'supplier_stages':[[rec(i) for i in sorted(s,key=order)] for s in stages],'suppliers':[detail(i) for i in sorted(suppliers,key=order)],'retired_module_union_declarations':[detail(i) for i in sorted(removed,key=order)],'verified_net_reduction':False,'elaboration_caveat':'Kernel edges are not import-elaboration edges. Structural self references retained; no source deletion.'}
    print(json.dumps(out,indent=2))
if __name__=='__main__': main(sys.argv[1])
