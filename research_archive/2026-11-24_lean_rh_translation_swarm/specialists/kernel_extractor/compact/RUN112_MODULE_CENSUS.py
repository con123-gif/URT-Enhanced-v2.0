#!/usr/bin/env python3
"""RUN112: authenticated kernel-to-source census, 29 Nov 2026.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Inputs: artifact 15323328748 from run 46292558378, artifact 15329551327
from run 46310078274. Run with their downloaded ZIPs in that order.
Locally executed the census (Python, no Lean); independently recomputed
three constructor-inclusive closures from authenticated raw stream.
RUN109 207825 nodes/8747620 edges, 792 original modules/37524 declarations.
RUN119 207937 nodes/8760375 edges, 791 original modules/37475 declarations.
RUN132 208027 nodes/8775954 edges, 790 original modules/37461 declarations.
Four manifest modules lack live declarations at RUN132: Main.lean [0,0,0],
New/Main.lean [0,0,0], New/Endgame/LongForms.lean [12,2,0],
New/Selmer/FitTwistsExist.lean [15,0,0]. Counts in root order.
43 nonmanifest nonstandard-library modules with 373 declarations, not LOC.
Actual source archive imports FitTwistsExist in C1FiniteBudgetMinimal,
LongForms in C2SquaredStarMinimal, Dep94DirectRelativeChainHeight and
EditorSignedEventualDeterminant. Thus neither newly unaccounted module
can be deleted from the existing build solely from its live count.
Main/New.Main were absent from all three alternate roots, not an original
Main graph; no comparison to original RH root is asserted. The current
native endpoint is accepted, independent human A1-C3 open.
Adaptive route: four census gaps -> discard two alternate-root artifacts
as evidence of original scope reduction -> check two newly zero modules
against actual archived import headers -> both blocked at existing imports.
No duplicate build, no graph regeneration, no change to accepted code.
Prior RUN110 adapter self-test recorded in RUN111; not repeated in this
cycle (exact five-root adapter workspace is not staged).
RESUME HERE: integration/O(N) use exact source import closure to decide
whether the four direct imports can be narrowed after in-place theorem
and elaboration checks, keeping frozen theorem types and all premises.
No source deletion or verified net reduction; no O(N) general proof search.
"""
import hashlib,zipfile,gzip,json,sys
from collections import Counter
from array import array

def need(x,m):
    if not x: raise ValueError(m)
def digest(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def nid(x):return tuple(tuple(y) for y in x)
def module(x):
    return '/'.join(y[1] for y in x)+'.lean' if all(y[0]=='s' and '/' not in y[1] for y in x) and x else None

def main(a,b):
    need(digest(a)=='b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68','RUN132 ZIP hash')
    need(digest(b)=='aa47885c2db30ebef8bf51c881b8f16a75010cd31d2879ad2c6fed2a90591fc5','manifest ZIP hash')
    with zipfile.ZipFile(b) as z: manifest=json.loads(z.read('job/outputs/source_manifest.json'))
    need(len(manifest)==794 and all(v['original_blob']==v['candidate_blob'] for v in manifest.values()),'manifest mismatch')
    ids={}; rows={}; adj={}; core={}; mods={}; kinds={}; h=hashlib.sha256(); header=footer=None
    def intern(x):
        k=nid(x)
        if k not in ids:ids[k]=len(ids)
        return ids[k]
    type_fields=('type_constants','type_projections','type_literals')
    val_fields=('value_constants','value_projections','value_literals')
    structural=('constructors','group','parent','mutual_block','quotient_package')
    with zipfile.ZipFile(a) as z,gzip.GzipFile(fileobj=z.open('job/outputs/run92/joined_root_graph.jsonl.gz')) as f:
        for line in f:
            h.update(line);r=json.loads(line); t=r['record'];need(footer is None,'trailing data')
            if t=='header':need(header is None,'duplicate header');header=r;continue
            if t=='footer':footer=r;continue
            need(header and t=='node','missing/unknown record'); k=intern(r['id']);need(k not in rows,'duplicate node')
            kind=r['kind'];need(not r['unsafe'] and not r['partial'],'unsafe/partial')
            need(kind not in ('theorem','definition','opaque') or r['has_value'],'body missing')
            groups=[set(intern(x) for field in fields for x in r[field]) for fields in (type_fields,val_fields,structural)]
            for rule in r['rules']:
                groups[2].add(intern(rule['constructor']));groups[2].update(intern(x) for field in ('constants','projections','literals') for x in rule[field])
            c=set() if kind=='quotient' else set(intern(x) for field in ('type_constants','value_constants','constructors') for x in r[field])
            adj[k]=array('I',set.union(*groups));core[k]=array('I',c); rows[k]=tuple(map(len,groups));mods[k]=module(r['module']);kinds[k]=kind
    need(h.hexdigest()=='a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff','raw hash')
    need(header['schema']=='compact-kernel-union-v1' and footer['nodes']==len(ids)==len(rows)==208113 and footer['missing']==0,'closure roster')
    expected=['urt_native_zeta_line','run119_a2_b4_paired_relative_zeta_line','Data.audit_common_q_short_only','Data.audit_common_q_prefix','urt_run131_hybrid_star','run132_same_q_zeta_line']
    roots=[ids[nid(x)] for x in header['roots']]; need(header['roots']==[[['s',p] for p in name.split('.')] for name in expected],'root roster')
    axids={ids[nid([['s',p] for p in name.split('.')])] for name in ('propext','Classical.choice','Quot.sound')}
    need(len(header['root_axioms'])==6 and {ids[nid(x['root'])] for x in header['root_axioms']}==set(roots),'axiom roster')
    def walk(root,edges):
        seen={root};q=[root]
        for k in q:
            for d in edges[k]:
                if d not in seen:seen.add(d);q.append(d)
        return seen
    seen=[];counts=[]; maps=[]
    for root in (roots[0],roots[1],roots[-1]):
        s=walk(root,adj);c=walk(root,core);seen.append(s);need({i for i in s if kinds[i]=='axiom'}==axids=={i for i in c if kinds[i]=='axiom'},'axiom mismatch')
        collected=next(x['lean_collect_axioms'] for x in header['root_axioms'] if ids[nid(x['root'])]==root)
        need(len(collected)==3 and {ids[nid(x)] for x in collected}==axids,'header axiom mismatch')
        count=Counter(mods[i] for i in s);maps.append(count)
        counts.append(dict(nodes=len(s),edges=sum(len(adj[i]) for i in s),collector_nodes=len(c),source_modules=len(set(count)&manifest.keys()),source_declarations=sum(v for m,v in count.items() if m in manifest)))
    need([(x['nodes'],x['edges']) for x in counts]==[(207825,8747620),(207937,8760375),(208027,8775954)],'accepted totals drift')
    live=maps[-1]; unaccounted=sorted(manifest.keys()-live.keys()); baseline_only=sorted((manifest.keys()&maps[0].keys())-live.keys())
    out=dict(roots=[expected[i] for i in (0,1,5)],counts=counts,manifest_only_candidates=unaccounted,baseline_only_candidates=baseline_only,source_module_counts={m:[c.get(m,0) for c in maps] for m in sorted(manifest)},nonmanifest_module_counts={str(m):v for m,v in live.items() if m not in manifest and not (m or '').startswith(('Mathlib/','Mathlib.lean','Lean/','Lean.lean','Init/','Init.lean','Std/','Std.lean','Batteries/','Batteries.lean','Aesop/','Aesop.lean','Qq/','Qq.lean','ProofWidgets/','ProofWidgets.lean','Plausible/','Plausible.lean','ImportGraph/','ImportGraph.lean'))},root_difference=dict(removed=len(seen[0]-seen[-1]),added=len(seen[-1]-seen[0])),verified_net_reduction=False)
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':main(*sys.argv[1:])
