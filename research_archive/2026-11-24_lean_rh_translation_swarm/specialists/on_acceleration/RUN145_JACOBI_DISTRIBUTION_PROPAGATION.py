"""
RUN145 — 30 November 2026, acceleration lane, manager 06:12 board e54dd29347470d784801c5351a6b9587203826bf.
Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; ledger 5eeb92d855a092cf8822584bdf55254db01c0dd9.
Latest editor 350ea3f8736eec1e7c37bd90c6cec8f3320d68f7 scoped annihilator integrated; conditional draft 7551 words.
Pinned source lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
GaussSums.lean blob b242e0965fdabcf6a8dcc3da33511507bf8bd4bf, lines 96–138 directly read: distribution 133–138 invokes norm-to-torsion and floor sum, shift 127–132.
RUN120 kernel 33711d1c4440df483c2e42646cbf54ad05945cf6, oddsha.json d65d579337a1d7960ac1615e68c0152bb5052970, integration 8fe7eebd8fa885b6f29aa13355521a98451add7f read. No duplicate valuation tests.
Fresh independent artifact 15323328748 scan; ZIP and raw hashes verified, membership IDs reconciled, all six root counts. Seven exact named targets, 25 reverse role edges. No matching recursor rule objects found by textual check. Selected graph only; archived root membership not independently recomputed globally. External callers fixed live; no unsupported full transitive deletion.
Actual executed result (Python, 11.08s wall, peak RSS 335704 KiB): 1182 comparisons, 1836 edge-decrements, 32 negative controls (all 25 individual edge omissions and seven zero masks). First exploratory parser failed because parent is already an array of IDs, corrected before final successful execution.
The two distribution-only edges are value references from exists_jacobi_family to isOfFinOrder_of_norm_eq_one and sum_floorDiff. Each has precisely one direct nonself caller, mask 51. Hypothetically cutting both disconnects both wrappers in the selected graph but leaves NumberField.Embeddings.pow_eq_one_of_norm_eq_one (mask 63) through NumberField.Units.mem_torsion and nonempty_splittingChar, both mask 63. floorDiff survives through 16 original role references including external and type references. Cutting just either Jacobi consumer leaves Jacobi live; cutting both would also disconnect Jacobi and those two wrappers in this model only. This is stronger evidence against a large compression payoff from a local distribution rewrite, not a rejection of a future positive-net proof.
No legal positive-net patch supplied; integration's sign-twist obstruction blocks deduction of W from the other five clauses alone. No native change or build; preserve uniform M, p congruence, all six outputs, and detector enlarged level. No new axiom or general O(N) proof-search claim.
Fresh direct job lists 46167991747, 46232195227, 46292558378: all 9 completed/success. Original 76149 vs alternate 81138 inherited; no verified subtraction. Sprint conditional draft exists; A1–C3 open, D/E conditional; independent ten-page proof not achieved.
Reproduce: python RUN145_JACOBI_DISTRIBUTION_PROPAGATION.py github-actions-artifact-15323328748.zip
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
RESUME HERE: manager/kernel reconcile this fresh scan against their norm-to-torsion projection; select next distinct shared root-reachable supplier, only reopen distribution on a literal positive-net same-statement proof. No duplicate CI.
"""
import gzip, hashlib, json, zipfile, sys
p=sys.argv[1]
assert hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()=='b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68'
roles=('value_constants','type_constants','constructors','group','mutual_block','quotient_package','parent','type_projections','value_projections')
want={'exists_jacobi_family','isOfFinOrder_of_norm_eq_one','sum_floorDiff','exists_kolyvagin_cocycles','nsmul_component_eq_zero','pow_eq_one_of_norm_eq_one','floorDiff'}
def name(x): return tuple(tuple(a) for a in x)
with zipfile.ZipFile(p) as z:
 pre='job/outputs/run92/'
 masks={}
 for line in z.open(pre+'root_membership.jsonl'):
  d=json.loads(line); k=name(d['id']); assert k not in masks; masks[k]=d['root_mask']
 assert len(masks)==208113
 roots=[sum(bool(m&(1<<i)) for m in masks.values()) for i in range(6)]
 assert roots==[207825,207937,149913,152243,207099,208027]
 raw=hashlib.sha256(); seen=set(); targets={}; edges=set(); header=None; rules_found=[]
 with gzip.GzipFile(fileobj=z.open(pre+'joined_root_graph.jsonl.gz')) as f:
  for line in f:
   raw.update(line); d=json.loads(line)
   if d['record']=='header': header=d;continue
   if d['record']!='node': continue
   k=name(d['id']); assert k not in seen and k in masks;seen.add(k)
   if k[-1][1] in want: targets[k]=d['display']
   for role in roles:
    vals=d.get(role,[])
    for a in vals:
     if a and a[-1][1] in want:
      t=name(a)
      if t!=k: edges.add((k,t,role))
   if d.get('rules'):
    for rule in d['rules']:
     if any(x in str(rule) for x in want): rules_found.append((d['display'],rule))
 assert raw.hexdigest()=='a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff'
 assert seen==set(masks) and header['roots'][5]==[['s','run132_same_q_zeta_line']]
 assert not rules_found, rules_found
 for a,b,r in edges: assert b in targets and masks[a]&~masks[b]==0
 for k,v in sorted(targets.items()):
  print(v,masks[k]);print([( '.'.join(str(v) for _,v in a),masks[a],r) for a,b,r in sorted(edges) if b==k])
 print('roots',roots,'edges',len(edges),'targets',len(targets))
from collections import Counter,defaultdict,deque
from itertools import permutations
K=set(targets)
def display(k): return '.'.join(str(v) for _,v in k)
by={display(k):k for k in K}
assert len(by)==7
expected={'NumberField.Embeddings.pow_eq_one_of_norm_eq_one':3,'exists_jacobi_family':2,'exists_kolyvagin_cocycles':1,'floorDiff':16,'isOfFinOrder_of_norm_eq_one':1,'nsmul_component_eq_zero':1,'sum_floorDiff':1}
def validate(E,M):
 assert len(E)==25 and all(b in K and a in M and b in M and r in roles and a!=b and M[a]&~M[b]==0 for a,b,r in E)
 assert Counter(display(b) for a,b,r in E)==expected
 for b in K:
  u=0
  for a,t,r in E:
   if t==b:u|=M[a]
  assert u==M[b]
 assert {display(k):M[k] for k in K}=={k:63 if k.startswith('NumberField.') else 51 for k in expected}
validate(edges,masks)
negative=0
for e in edges:
 try:validate(edges-{e},masks)
 except AssertionError:negative+=1
 else:raise AssertionError('missing edge accepted')
for b in K:
 m=dict(masks);m[b]=0
 try:validate(edges,m)
 except AssertionError:negative+=1
 else:raise AssertionError('corrupted mask accepted')
J=by['exists_jacobi_family']; norm=by['isOfFinOrder_of_norm_eq_one']; floor=by['sum_floorDiff']; kr=by['NumberField.Embeddings.pow_eq_one_of_norm_eq_one']
choices=[(J,norm,'value_constants'),(J,floor,'value_constants'),(by['exists_kolyvagin_cocycles'],J,'value_constants'),(by['nsmul_component_eq_zero'],J,'value_constants')]
assert set(choices)<=edges
comparisons=0; summary={}; operations=0
for i in range(6):
 bit=1<<i; live0={k for k in K if masks[k]&bit}; E={e for e in edges if masks[e[0]]&bit}; outgoing=defaultdict(list)
 for e in E:outgoing[e[0]].append(e)
 def fresh(cuts):
  live=set();q=deque(b for a,b,r in E-cuts if a not in K)
  while q:
   a=q.popleft()
   if a in live:continue
   live.add(a);q.extend(e[1] for e in outgoing[a] if e not in cuts)
  return live
 assert fresh(set())==live0
 for n in range(5):
  for seq in permutations(choices,n):
   live=live0.copy();counts=Counter(b for a,b,r in E);inactive=set();q=deque();cuts=set()
   def drop(e):
    global operations
    if e not in E or e in inactive:return
    inactive.add(e);operations+=1;b=e[1];counts[b]-=1
    assert counts[b]>=0
    if counts[b]==0:q.append(b)
   for e in seq:
    cuts.add(e);drop(e)
    while q:
     a=q.popleft()
     if a in live:
      live.remove(a)
      for o in outgoing[a]:drop(o)
    assert live==fresh(cuts);comparisons+=1
   if not seq:assert live==fresh(cuts);comparisons+=1
   if i==5 and (seq==tuple(choices[:2]) or seq==tuple(choices[2:]) or seq==tuple(choices)):
    summary[str([choices.index(e) for e in seq])]=sorted(display(k) for k in live0-live)
print(json.dumps(dict(negative=negative,comparisons=comparisons,operations=operations,terminal_removals=summary,kronecker_external=[display(a) for a,b,r in sorted(edges) if b==kr and a!=norm],scope='selected named graph; all external callers fixed live; no proof replacement or full terminal cut'),sort_keys=True))
