"""RUN125 — A1 depth-factorization terminal gate, 30 November 2026.

Manager board 10:12 GMT assignment. Compact upstream lsernau/grh-lean
72fead102f663d5c7a407964a13dc0cf9d977207, grh-compact/src;
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Status: authenticated archived kernel projection; not new native replay.

Actual Python execution on downloaded Actions artifact 15323328748:
9.824 seconds including ZIP hash, 208113 unique declarations, six root
counts 207825,207937,149913,152243,207099,208027 and six axiom sets
reconciled; footer missing=0. Both SHA256 hashes matched.
RUN109 46167991747 and RUN132 46292558378 jobs directly reread:
141049757839,141049807770,141054376890,141439225567,141439291679,
141446926342 all completed/success. No new Lean or CI dispatch.

Exact tagged IDs (all components strings, namespace TwistingData).
Target                                    mask  type/value dependencies
exists_depth_factorization                  59  146/638
root_lemma                                  59  108/1010
card_le_finrank_translatesIn                59   83/261
of_pairing                                  59  147/455
hasType_twisted_hecke                        59  112/775

All nonself incoming edges found are VALUE references (no other
roles among the ten scanned roles). Caller masks all 59 (terminal
bit 32; also bits 1,2,8,16; NOT bit 4).
- exists_depth_factorization <- hasType_twisted_hecke (one distinct
  declaration, TWO source calls at ElementaryDivisors 233–235).
- root_lemma <- exists_depth_factorization AND finrank_excessCond_le_volume.
- card_le_finrank_translatesIn <- exists_depth_factorization AND of_pairing.
- of_pairing <- hasType_twisted_hecke.
- hasType_twisted_hecke <- Columns.hasType_markOperator.
The exporter deduplicates references: caller count is not occurrence count.

Direct pinned source reads:
New/TwistedHecke/ElementaryDivisors.lean
1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307: 77–138 original
four-output theorem, 98–109 determinant bound, 110–138 excess tail;
233–235 both surjections; 236–245 downstream pairing consumes hQ/hQ'.
Keep same w,p, ha, hm, hs, RQ=1, matrix factorization, determinant
bound and universally quantified e,j,h with 2*c<=h.
New/TwistedHecke/RootLemma.lean
0b933c458f7ccf3ee856dfda11a145a846d667b7: 83–91: distinct roots,
same Levi block, all inverse translates in Gauss filtration,
nondivisibility at l+1, every root-weight difference in [0.4,1.6].
New/TwistedHecke/Counting.lean
42f70c497698b45ac20533664cb50929222151b9: 49–51 characteristic-p
volume bound; 108–115 second root_lemma call with Levi frame and l=0;
183 onward uses this volume bound in further counting.
New/Columns/TwistedHeckeType.lean
ccae44b8b21d1bface80bc3c8b10370a48c8ea48: 200–202 actual Hecke caller.

Adaptive decision: the single external depth declaration looked like
an exclusive junction. Propagating its outgoing references reveals
root_lemma remains live through the independent characteristic-p
volume count, even if the mixed-characteristic tail stopped calling it.
Do not substitute a CharZero-only root result globally. Likewise the
determinant rank helper remains live through of_pairing. Merge the
depth theorem's two uses only at the common universal statement;
do not identify the two separate surjection witnesses. Reject
global retirement of either shared helper via this local replacement.
The bounded in-place 110–138 tail remains the relevant target, not an
overlay or a fresh root_lemma proof. Direct dependency counts do not
measure source savings; no deletion, no new mathematical assumption,
no general O(N) proof discovery. Original 76149 vs alternate 81138
code lines from manager remain unchanged; zero verified subtraction.

RESUME HERE: once URT supplies a literal net-negative in-place tail
patch, check unchanged four-output type and both calls at 233–235,
then compare exact constructor-inclusive terminal closure after the
manager-approved replay. Retain both shared helpers and original
source until that audit. No duplicate dispatch. If no eligible patch,
record precise blocker and follow next manager assignment.
HANDOFF: manager, URT compression, acceleration, integration, editor.

Reproduce: python RUN125_A1_DEPTH_FACTORIZATION_TERMINAL_GATE.py run132.zip
Python 3.11+; only stdlib. Original executed extraction body below.
This authenticates and projects the archived graph; not a fresh
Lean proof or independent full graph closure computation.
"""
import collections,gzip,hashlib,json,sys,time,zipfile
p='job/outputs/run92/'
roles=('type_constants','value_constants','constructors','group','mutual_block','quotient_package','parent','type_projections','value_projections','rules')
targets={tuple(('s',x) for x in n.split('.')) for n in ('TwistingData.exists_depth_factorization','TwistingData.root_lemma','TwistingData.hasType_twisted_hecke','TwistingData.card_le_finrank_translatesIn','TwistingData.of_pairing')}
def key(x): return tuple(tuple(y) for y in x)
def label(x): return '.'.join(str(v) for _,v in x)
def refs(x):
 if isinstance(x,list):
  if x and all(isinstance(y,list) and len(y)==2 and y[0] in ('s','n') and isinstance(y[1],(str,int)) for y in x): yield key(x)
  else:
   for y in x: yield from refs(y)
 elif isinstance(x,dict):
  for y in x.values(): yield from refs(y)
start=time.monotonic(); path=sys.argv[1]
with open(path,'rb') as f: ziphash=hashlib.file_digest(f,'sha256').hexdigest()
assert ziphash=='b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68'
with zipfile.ZipFile(path) as z:
 summary=json.loads(z.read(p+'union_summary.json')); membership={}
 with z.open(p+'root_membership.jsonl') as f:
  for line in f:
   a=json.loads(line); k=key(a['id']); assert k not in membership; membership[k]=a['root_mask']
 assert collections.Counter(map(str,membership.values()))==summary['mask_histogram']
 seen=set(); sha=hashlib.sha256(); nodes={}; incoming=collections.defaultdict(list); axioms=[set() for _ in summary['roots']]; header=footer=None; suffixes=[]
 with z.open(p+'joined_root_graph.jsonl.gz') as f,gzip.GzipFile(fileobj=f) as g:
  for line in g:
   sha.update(line); a=json.loads(line)
   if a['record']=='header': header=a; continue
   if a['record']=='footer': footer=a; continue
   assert a['record']=='node'; k=key(a['id']); assert k not in seen; seen.add(k); mask=membership[k]
   if k[-1][1] in ('root_lemma','exists_depth_factorization'): suffixes.append(label(k))
   if a['kind']=='axiom':
    for i,s in enumerate(axioms):
     if mask & (1<<i): s.add(k)
   if k in targets: nodes[label(k)]={'id':a['id'],'mask':mask,'kind':a['kind'],'module':a['module'],'type_count':len(a['type_constants']),'value_count':len(a['value_constants']),'target_references':{r:[label(t) for t in set(refs(a[r])) & targets if t!=k] for r in roles}}
   # Byte prefilter is safe here: names are ASCII and exact matches require these suffixes.
   if not any(t[-1][1].encode() in line for t in targets): continue
   for r in roles:
    for t in set(refs(a[r])) & targets - {k}:
     assert mask & ~membership[t]==0
     incoming[label(t)].append({'id':a['id'],'mask':mask,'role':r,'module':a['module']})
 assert sha.hexdigest()=='a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff'
 assert seen==set(membership) and len(seen)==summary['nodes']
 counts=[sum(bool(m & (1<<i)) for m in membership.values()) for i in range(len(axioms))]
 assert counts==[summary['per_root'][r]['nodes'] for r in summary['roots']]
 assert axioms==[set(map(key,r['lean_collect_axioms'])) for r in header['root_axioms']]
 print(json.dumps({'zip_sha256':ziphash,'raw_sha256':sha.hexdigest(),'node_count':len(seen),'root_counts':counts,'axioms_reconciled':True,'footer':footer,'suffix_matches':suffixes,'nodes':nodes,'incoming':dict(incoming),'seconds':round(time.monotonic()-start,3)},indent=2))
