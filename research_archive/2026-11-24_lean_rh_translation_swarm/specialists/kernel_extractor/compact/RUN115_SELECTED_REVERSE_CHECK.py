#!/usr/bin/env python3
"""Verify the persisted indexed projection against the actual RUN132 ZIP.
Run: python RUN115_SELECTED_REVERSE_CHECK.py RUN132.zip RUN115_SELECTED_REVERSE.json
Readback projection commit c7e0c936c7a86d2789373f1669222575344ce121.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
No independent root reachability replay here: use authenticated published masks.
The equivalent local targeted extraction executed successfully; this exact
readback-verifier file is a prepared independent check, not a new native run.
"""
import sys, hashlib, json, gzip, zipfile, re
from collections import Counter, defaultdict

def key(x): return tuple(tuple(y) for y in x)
def need(b,m):
    if not b: raise ValueError(m)

def main(path, projection):
    with open(projection) as f: p=json.load(f)
    with open(path,'rb') as f:
        need(hashlib.file_digest(f,'sha256').hexdigest()==p['zip_sha256'],'zip hash')
    nodes=p['nodes']; keys=[key(n['id']) for n in nodes]
    lookup={k:i for i,k in enumerate(keys)}
    need(len(lookup)==len(nodes),'duplicate ID')
    selected={keys[t['node']] for t in p['targets']}
    pat=re.compile(b'"(?:'+b'|'.join(re.escape(s.encode()) for s in sorted({i[-1][1] for i in selected}))+b')"')
    fields=(('type_constants','type_projections','type_literals'),('value_constants','value_projections','value_literals'),('constructors','group','parent','mutual_block','quotient_package'))
    roles=('type','value','structural')
    rev=defaultdict(lambda:[set(),set(),set()]); out={}; seen=set(); digest=hashlib.sha256(); count=0
    prefix='job/outputs/run92/'
    with zipfile.ZipFile(path) as z:
        summary=json.loads(z.read(prefix+'union_summary.json'))
        with gzip.GzipFile(fileobj=z.open(prefix+'joined_root_graph.jsonl.gz')) as f:
            first=next(f);digest.update(first);header=json.loads(first)
            need(header['roots']==p['root_order'],'root order')
            for line in f:
                digest.update(line);count+=1
                if not pat.search(line):continue
                r=json.loads(line)
                if r['record']!='node':continue
                i=key(r['id'])
                groups=[{key(x) for field in fs for x in r[field]} for fs in fields]
                for rule in r['rules']:
                    groups[2].add(key(rule['constructor']))
                    groups[2].update(key(x) for field in ('constants','projections','literals') for x in rule[field])
                for k,g in enumerate(groups):
                    for j in g&selected:
                        if j!=i:rev[j][k].add(i)
                if i in selected:out[i]=[g&selected-{i} for g in groups]
                if i in lookup:
                    need(i not in seen,'duplicate record');seen.add(i)
                    n=nodes[lookup[i]];need(n['module']==r['module'] and n['kind']==r['kind'],'metadata')
            footer=json.loads(line)
        need(digest.hexdigest()==p['raw_sha256'],'raw digest')
        need(count-1==footer['nodes']==p['union_nodes'] and footer['missing']==0,'record count')
        need(seen==set(keys),'selected metadata incomplete')
        masks={};hist=Counter()
        for line in z.open(prefix+'root_membership.jsonl'):
            r=json.loads(line);i=key(r['id']);m=r['root_mask'];hist[str(m)]+=1
            if i in lookup:
                need(i not in masks,'duplicate membership');masks[i]=m
        need(dict(hist)==summary['mask_histogram'],'mask histogram')
        need(all(sum(v for m,v in hist.items() if int(m)&(1<<k))==summary['per_root'][n]['nodes'] for k,n in enumerate(summary['roots'])),'root totals')
    need(masks=={k:n['mask'] for k,n in zip(keys,nodes)},'selected masks')
    for t in p['targets']:
        i=keys[t['node']]
        for k,role in enumerate(roles):
            need(rev[i][k]=={keys[j] for j in t['reverse'][role]},'reverse '+str(i)+role)
            need(out[i][k]=={keys[j] for j in t['direct_selected'][role]},'outgoing '+str(i)+role)
    print('PASS selected reverse projection; no new Lean replay or source retirement')
if __name__=='__main__':main(*sys.argv[1:])
