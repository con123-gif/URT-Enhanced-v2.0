#!/usr/bin/env python3
"""RUN117, 30 Nov 2026. Manager board 5d27e8826a625d0f60ffe62ef18da255a385d610.
Mission d659bda372380d2f4ce11ced0abb469a0bff9e64, live ledger
71076e8dd7ab958b38ddbda625688ec55c826c53, live spine
71a6f04c72e1e08be84c7488af3ea4d7572af8f7 and five URT checkpoints consulted.
Credit Alpoge, Sernau, Anthropic collaborators and Claude. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207. RUN132 artifact 15323328748
from run 46292558378. Exact role projection of existing accepted graph,
not a new Lean proof. Run:
  python RUN117_PROJECTOR.py RUN132.zip > projector_full.json
Then python RUN117_PROJECTOR.py --compact projector_full.json > projector.json
Actual original scanner run: 25.31s, 613888 KB peak RSS; full output
425446 bytes SHA256 1357d9235ff4c4efffcc7164cefa13a7c5d7d9b0e39b00c1e33fcce19993fdad.
The compact projection was separately produced from that output: 5742
UTF-8 bytes SHA256 c8c20f60f243fc9fdebd098eb6a803fad513f1e87c495d4114bf2dd0da56a4f7,
git blob 4a8f354ebef20df9484a2f2d8d804ff740b180df, persisted 2b02cf4398021d9554f74cdee6729157fafd5162.
Archive graph, masks, counts and standard axiom closures reconciled.
The selected original theorem and caller each have mask 59; direct
external VALUE chain is exists_projector -> hasType_twisted_hecke ->
Columns.hasType_markOperator. No TYPE or nonself structural callers for
either. Each of the five original sum-expansion helpers has other
terminal-live users (map_add_univ 2, sum_eq_add_sum_compl 1,
Finset.induction 55, piecewise_insert 5, sub_eq_of_eq_add' 7).
Thus replacing this local expansion alone cannot remove those library
declarations from terminal reachability, even if all five edges vanish.
ClassMean.exists_mean and FrobeniusFactors coefficient/degree/map
suppliers are singleton consumers at this interface; both image and
pairing still rely on them. Diagonal form also feeds exists_mean.
Adaptive choice: reject global library-deletion route after first
reverse-edge check; retain source-local telescoping candidate only if
literal net saving and equivalent caller replay. Redirect human work
to ClassMean.exists_mean (prime lane owns it); no new wrapper, no
retired proof, no native replay, no duplicate dispatch. Source
ElementaryDivisors blob 1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307
lines 153-208,232-246, peer RUN141 read. Preserve three outputs,
all-frame guards, original strict thresholds, degree cutoff and
inverse-transpose orientation. Kernel edges do not prove elaboration
independence or general O(N) proof discovery.
RESUME HERE: acceleration ingest exact projector.json, integration
and URT compare only actual in-place candidate 197-206; if no positive
net source change retain native original. No compression accepted.
"""
import gzip, hashlib, json, sys, zipfile
from array import array
from collections import Counter

def need(test,msg):
    if not test: raise ValueError(msg)
def ident(x): return tuple(tuple(y) for y in x)
def name(x): return '.'.join(str(v) for _,v in x)
def main(path):
    with open(path,'rb') as f: need(hashlib.file_digest(f,'sha256').hexdigest()=='b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68','zip')
    prefix='job/outputs/run92/'; h=hashlib.sha256(); ids={}; keys=[]; rows={}; meta={}; header=footer=None
    def intern(x):
        k=ident(x); i=ids.get(k)
        if i is None: i=len(keys); ids[k]=i; keys.append(k)
        return i
    fields=(('type_constants','type_projections','type_literals'),('value_constants','value_projections','value_literals'),('constructors','group','parent','mutual_block','quotient_package'))
    with zipfile.ZipFile(path) as z, gzip.GzipFile(fileobj=z.open(prefix+'joined_root_graph.jsonl.gz')) as f:
        expected=json.loads(z.read(prefix+'union_summary.json'))
        for line in f:
            h.update(line); r=json.loads(line); kind=r['record']; need(footer is None,'after footer')
            if kind=='header': need(header is None,'duplicate header'); header=r; continue
            if kind=='footer': footer=r; continue
            need(header is not None and kind=='node','record'); i=intern(r['id']); need(i not in rows,'duplicate')
            need(not r['unsafe'] and not r['partial'],'unsafe/partial'); need(r['kind'] not in ('theorem','definition','opaque') or r['has_value'],'missing value')
            gs=[set(intern(x) for field in fs for x in r[field]) for fs in fields]
            for rule in r['rules']:
                gs[2].add(intern(rule['constructor'])); gs[2].update(intern(x) for field in ('constants','projections','literals') for x in rule[field])
            rows[i]=tuple(array('I',sorted(g)) for g in gs); meta[i]=(ident(r['module']),r['kind'])
    need(h.hexdigest()=='a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff','raw hash')
    need(header['schema']=='compact-kernel-union-v1' and footer['nodes']==len(rows)==len(keys)==208113 and footer['missing']==0,'coverage')
    roots=[ids[ident(r)] for r in header['roots']]; need([name(keys[i]) for i in roots]==expected['roots'],'root order')
    masks=bytearray(len(keys)); q=[]
    for k,i in enumerate(roots): masks[i]|=1<<k; q.append((i,1<<k))
    for i,b in q:
        for g in rows[i]:
            for j in g:
                if not masks[j]&b: masks[j]|=b; q.append((j,b))
    need({str(k):v for k,v in Counter(masks).items()}==expected['mask_histogram'],'masks')
    for k,n in enumerate(expected['roots']): need(sum(bool(m&(1<<k)) for m in masks)==expected['per_root'][n]['nodes'],'root count')
    ax={i for i in rows if meta[i][1]=='axiom'}
    for a in header['root_axioms']:
        bit=1<<roots.index(ids[ident(a['root'])]); need({i for i in ax if masks[i]&bit}=={ids[ident(x)] for x in a['lean_collect_axioms']},'axioms')
    mod='New.TwistedHecke.ElementaryDivisors'
    def unique(s):
        a=[i for i in rows if name(meta[i][0])==mod and keys[i][-1]==('s',s)]; need(len(a)==1,'target '+s); return a[0]
    projector=unique('exists_projector'); caller=unique('hasType_twisted_hecke'); need(projector in rows[caller][1],'actual caller'); need(masks[projector]&32 and masks[caller]&32,'terminal')
    suffix={'map_add_univ','sum_eq_add_sum_compl','piecewise_insert','induction','neg_mem','mem_span','toLinearMap','exists_mean','exists_tensor_dual','exists_invariant_diagonal_form','pow_dvd_coeff_conj_frobOperator','frobOperator_map','degree_le_of_coeff_frobOperator','sub_eq_of_eq_add\'','sum_mem','dvd_sum'}
    helpers={j for j in rows[projector][1] if keys[j][-1][1] in suffix}
    helpers|={j for j in rows[projector][1] if any(t in name(keys[j]).lower() for t in ('map_add_univ','sum_eq_add_sum_compl','piecewise_insert','finset.induction','sub_eq_of_eq_add','multilinearmap.tolinearmap'))}
    need(any(keys[j][-1][1]=='map_add_univ' for j in helpers),'map_add_univ not directly found')
    targets={projector,caller}|helpers; rev={i:[[],[],[]] for i in targets}
    for i,groups in rows.items():
        for k,g in enumerate(groups):
            for j in g:
                if j in rev: rev[j][k].append(i)
    def rec(i): return dict(id=keys[i],module=meta[i][0],kind=meta[i][1],mask=masks[i])
    def sort(xs): return sorted(xs,key=lambda i:repr(keys[i]))
    roles=('type','value','structural')
    def detail(i):
        return dict(rec(i),reverse={role:[rec(j) for j in sort(rev[i][k])] for k,role in enumerate(roles)},selected_outgoing={role:[rec(j) for j in sort(set(rows[i][k])&targets)] for k,role in enumerate(roles)})
    out=dict(raw_sha256=h.hexdigest(),terminal_bit=32,root_order=[keys[i] for i in roots],projector=detail(projector),caller=detail(caller),helpers=[detail(i) for i in sort(helpers)],root_counts={n:expected['per_root'][n]['nodes'] for n in expected['roots']},verified_net_reduction=False)
    print(json.dumps(out,separators=(',',':'),sort_keys=True))

def compact(path):
    x=json.load(open(path))
    def n(d):
        need(all(b[0]=='s' and '.' not in b[1] for b in d['id']),'nonplain ID')
        return name(d['id'])
    targets=['MultilinearMap.map_add_univ','Fintype.sum_eq_add_sum_compl','Finset.induction','Finset.piecewise_insert',"sub_eq_of_eq_add'",'ClassMean.exists_mean','ClassMean.exists_invariant_diagonal_form','TwistingData.degree_le_of_coeff_frobOperator','TwistingData.frobOperator_map','TwistingData.pow_dvd_coeff_conj_frobOperator','exists_tensor_dual']
    y={k:x[k] for k in ('raw_sha256','terminal_bit','root_order','root_counts','verified_net_reduction')}; y['targets']={}
    for t in [x['projector'],x['caller']]+[t for t in x['helpers'] if n(t) in targets]:
        y['targets'][n(t)]={'mask':t['mask'],'module':name(t['module']),**{k:{n(a):a['mask'] for a in v} for k,v in t['reverse'].items()}}
    need(len(y['targets'])==13,'projection size')
    print(json.dumps(y,ensure_ascii=False,sort_keys=True,separators=(',',':')))

if __name__=='__main__':
    if sys.argv[1]=='--compact': compact(sys.argv[2])
    else: main(sys.argv[1])
