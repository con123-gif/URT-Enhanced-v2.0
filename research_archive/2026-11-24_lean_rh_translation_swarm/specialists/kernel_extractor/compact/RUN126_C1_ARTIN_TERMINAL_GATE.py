"""RUN126 — 30 November 2026. Manager 11:12 GMT assignment, kernel lane.
Archived kernel dependency projection; not fresh Lean replay.
Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
grh-compact/src; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.

RUN125 depth scan already committed 3d1f81ea68f466dbf3c29a5f9ebd82e903cbbcfa.
Manager now rejects the depth-tail route; do not repeat it. Latest spine blob
52196933001c18c01653a08e90dac10ea0a9d020, ledger 0d0c6f6efaaea84b5cd3ccd7a1081a931d9647a8.
Investigate existing C1 Artin seam, not another theorem variant.

Actual sandbox execution of extraction body below, artifact 15323328748:
10.146 seconds, 208113 unique declarations, footer missing=0,
root counts [207825,207937,149913,152243,207099,208027].
ZIP and raw graph SHA256 matched, six archived Lean axiom sets reconciled.
RUN109 46167991747 and RUN132 46292558378 job lists directly rechecked:
141049757839,141049807770,141054376890,141439225567,141439291679,
141446926342 all completed/success. No fresh native replay or dispatch.

Exact structured suffix selection (all eight matching IDs are printed).
Terminal bit 32. Incoming counts are nonself caller/role pairs, not source
occurrences; for the six theorem targets below all incoming roles are VALUE.
Name                                  mask  type/value count  terminal incoming
artin_law_component                     51     181/615          2
QZ.eq_zero_of_forall_hom_eq_zero          63      19/2           10
char_artinMap_principalIdele_eq_one       63      82/119          3
sum_ord_smul_frob_eq_zero                51     185/328          2
artinMap_principalIdele                  63      50/153          5
abelianLift_artinMap_eq_finprod           63      67/185          7
QZChar                                  63      13/15         247 (107 type,140 value)
QZChar.abelianLift                       63      31/26         115 (43 type,72 value)

artin_law_component <- nsmul_component_eq_zero, reciprocity_mod_ell.
All five targeted supplier edges in its body survive independently:
QZ separation also serves exists_detecting_points_hom, eq_zero_of_mem_evenClasses,
QZChar.exists_apply_ne_zero_of_notMem_ker, QZChar.eq_zero_of_unramified_off,
exists_corepresenting_coords, exists_isCuspidalType, SplitPlaces.power_residue_reciprocity,
exists_kummer_chars, card_mul_card_le_of_orthogonal.
Principal-idele character reciprocity also serves
char_artinMap_principalIdele_eq_one_iff, QZChar.sup_le_ker_abelianLift_artinMap.
Weighted Frobenius sum also serves SplitPlaces.power_residue_reciprocity.
The finite-product identity also has six other callers. The totally-positive
principal-idele theorem is already live via five other callers, including
chebotarev. No nonself structural/constructor roles observed for these targets.

Pinned direct source:
Lib/Cyclotomic/Kolyvagin/ComponentBound.lean
61d0f229eda03e81c8d89372f05f7444ca45b09b 233–271: m-torsion, y fixed
by cycloGalGroup(N*m), all-place H off lq, section hs, q=1 mod N*m;
conclusion integer orders k and weighted sum annihilating
2*(a^e-1) • x(phi). Existing proof separates via Q/Z, constructs continuous
QZChar, kills decomposition at l and real conjugation via factor 2,
uses distinct split places and off-support unramified alternatives.
273–317 reciprocity_mod_ell uses this exact annihilation and integer orders.
Lib/ClassField/Global/ArtinReciprocity.lean
72cbcb94dd0762e91178fe6c0d04acb0e642414b 117–124: character-specific
principal finite idele reciprocity assumes chi(c)=0 for every complex
conjugation; alternate artinMap_principalIdele assumes total positivity of x.
Cannot replace former by latter on arbitrary y merely because d includes 2.
Lib/ClassField/Global/Avatars.lean
dd2be51ae27b881c0f436d4aa3cb1f777c96f0aa 80–100:
sum_ord_smul_frob_eq_zero assumes n*chi=0, principal Artin image killed,
distinct places, specified Frobenii, unramifiedness, and off-support
either killed local image or inertia-fixed r with y/r^n unit plus
unramifiedness. These are essential, not inferred by finite target alone.

Adaptive propagation: initial route was to remove QZ separation at Artin
component, then recomputed live incoming support from actual edges. QZChar,
its lift, separation, principal reciprocity and weighted sum cannot be
retired by that local change. Backtrack from global cut and from total
positivity shortcut. Retain audited finite-quotient human argument; for
native work integration/URT must first find an existing matching finite
abelian quotient bridge with full local and real-place scope. This scan
does not prove API absence: unused library declarations are not in the
terminal graph. The two Artin component callers have distinct contexts,
so merge only the unchanged universal supplier, never their witnesses.
No local native patch, no source deletion, no new mathematical axiom,
no general O(N) proof-discovery claim. Original 76149 vs alternate 81138
lines (manager counts), zero accepted subtraction, human RH OPEN.

RESUME HERE: if integration/URT finds a literal net-negative unchanged-type
Artin component patch, check its real-place and off-support guards and
both terminal callers before manager-approved replay; compare complete
constructor-inclusive closure. If bridge absent, retain all suppliers
and follow next distinct manager assignment. Do not dispatch another build.
HANDOFF manager, URT compression, integration, editor.

Reproduce: python RUN126_C1_ARTIN_TERMINAL_GATE.py run132.zip
Python 3.11+ stdlib. Actual executed extraction body (only docstring added).
"""
import collections,gzip,hashlib,json,sys,time,zipfile
p='job/outputs/run92/'
roles=('type_constants','value_constants','constructors','group','mutual_block','quotient_package','parent','type_projections','value_projections','rules')
suffixes={'artin_law_component','eq_zero_of_forall_hom_eq_zero','char_artinMap_principalIdele_eq_one','sum_ord_smul_frob_eq_zero','artinMap_principalIdele','abelianLift_artinMap_eq_finprod','QZChar','abelianLift'}
def key(x): return tuple(tuple(y) for y in x)
def label(x): return '.'.join(str(v) for _,v in x)
def refs(x):
 if isinstance(x,list):
  if x and all(isinstance(y,list) and len(y)==2 and y[0] in ('s','n') and isinstance(y[1],(str,int)) for y in x): yield key(x)
  else:
   for y in x: yield from refs(y)
 elif isinstance(x,dict):
  for y in x.values(): yield from refs(y)
start=time.monotonic();path=sys.argv[1]
with open(path,'rb') as f: ziphash=hashlib.file_digest(f,'sha256').hexdigest()
assert ziphash=='b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68'
with zipfile.ZipFile(path) as z:
 summary=json.loads(z.read(p+'union_summary.json')); membership={}
 with z.open(p+'root_membership.jsonl') as f:
  for line in f:
   a=json.loads(line);k=key(a['id']);assert k not in membership;membership[k]=a['root_mask']
 targets={k for k in membership if k[-1][1] in suffixes}; seen=set();sha=hashlib.sha256();nodes={};incoming=collections.defaultdict(list);axioms=[set() for _ in summary['roots']];header=footer=None
 with z.open(p+'joined_root_graph.jsonl.gz') as f,gzip.GzipFile(fileobj=f) as g:
  for line in g:
   sha.update(line);a=json.loads(line)
   if a['record']=='header':header=a;continue
   if a['record']=='footer':footer=a;continue
   assert a['record']=='node';k=key(a['id']);assert k not in seen;seen.add(k);mask=membership[k]
   if a['kind']=='axiom':
    for i,s in enumerate(axioms):
     if mask & (1<<i):s.add(k)
   if k in targets: nodes[label(k)]={'id':a['id'],'mask':mask,'kind':a['kind'],'module':a['module'],'type_count':len(a['type_constants']),'value_count':len(a['value_constants']),'target_references':{r:sorted(label(t) for t in set(refs(a[r]))&targets if t!=k) for r in roles}}
   if not any(s.encode() in line for s in suffixes):continue
   for r in roles:
    for t in set(refs(a[r])) & (targets-{k}):
     assert mask & ~membership[t]==0
     incoming[label(t)].append({'id':a['id'],'mask':mask,'role':r,'module':a['module']})
 assert sha.hexdigest()=='a448aa317dfeb20358ecd49758b08be5703d0baa3cc5c2609b3bdc9b69b8afff'
 assert seen==set(membership) and len(seen)==summary['nodes']
 counts=[sum(bool(m&(1<<i)) for m in membership.values()) for i in range(len(axioms))]
 assert counts==[summary['per_root'][r]['nodes'] for r in summary['roots']]
 assert axioms==[set(map(key,r['lean_collect_axioms'])) for r in header['root_axioms']]
 print(json.dumps({'zip_sha256':ziphash,'raw_sha256':sha.hexdigest(),'node_count':len(seen),'root_counts':counts,'roots':summary['roots'],'axioms_reconciled':True,'footer':footer,'nodes':nodes,'incoming':dict(incoming),'seconds':round(time.monotonic()-start,3)},indent=2))
