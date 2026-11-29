import Run126B4A2RelativeJoin
import Lean

/-!
RUN129 — positivity geometry — 2026-11-29.
Compact source 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0.
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
7cf933971cff3eb7d48a6923e7741ccce16db415, obligations
20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a, five URT checkpoint files read.
Baseline 46167991747 retained.
RUN128 shared native replay 46226576105 PASS, exit 0, 1181.71s.
State compute/rh-compact-b4-a2-relative-visibility-20261129:
status 13bf37588556d3cc917cbf22df05e67325bb7864;
union e9581f8c0de0e89a19b7f95d521507a008362ca1;
terminal audit-6 112e7238894afc7376f59534c8dc0c7a67bc92cd.
Seven roots: 207973 nodes, 8773210 edges, zero missing.
Terminal: 207906 nodes, 8758341 edges, zero missing, standard axioms only.
Versus baseline 47 removed, 128 introduced, net +81.

Actual independent graph read of authenticated artifact 15296324961.
Rebuilt full role-labelled union, BFS terminal membership EXACT for all 207973
names, confirmed 207906 nodes and 8758341 edges. Value-only 204992 nodes.
After successful audit, considered repeating native compilation, primitive
sieve replacement, and hidden caller isolation. Chose third: first already
verified, second overlaps theta/Landau peer work (b7cea320,8f89225b).
Observed sole live incoming edge to Data.finrank_rows_ne_zero:
exists_comparison_forms (New.Rows.ComparisonForms, pinned blob
14ef893c54f5db837ea7e4f143b2b1a444b89b5a line 211).
All links of the following actual terminal path are value-only:
zeta_line -> right_half -> primeError -> star -> Data.dep96_relative_C ->
Data.dep95_heightLe_volume_ratio_sq -> Data.heightLe_liftVolume_ratio ->
exists_comparison_forms -> Data.finrank_rows_ne_zero ->
Data.ramifiedColumns_fill_rows -> Filling.Fits.exists_translate_finrank_comap_le ->
Filling.sum_le_of_positive_type -> Filling.energy_fixingSet_le.
Each of the five old B-side names has exactly one nonself live incoming
caller, as do the four C-side names listed before old row positivity.
Recomputed resistance: use accepted Data.finrank_rows_ne_zero_run122 of
identical complete type (RUN128 accepted source module) instead of new
rank argument or changing any D, fit family, local witnesses or signed
height premises. Propagate through the eight actual callers, retaining
all unrelated dependencies. No invocation of original claimed RH.
Single value-edge counterfactual traversal on SAME graph:
207848 nodes, 8750891 edge visits; 58 nodes no longer reachable,
all five old B names absent. This is NOT mathematical retirement:
fresh proof transport can introduce new names/paths. Filling.sieve
and Data.finrank_rows_le_mass survive via both old and revised paths
before cut, and revised paths after cut. Keep primitive estimates.
Dependency peer af124255 investigates ungraded triangle; do not conflate.
Local graph experiment 21.39s, not Lean compilation. No new native
rh_scan/prune/reduce/auto execution or general O(N) proof-discovery claim.
Full human proof remains open.

Reproduction: extract the Python between PYTHON_BEGIN and PYTHON_END
to run129_b4_live_cut.py, run with the downloaded artifact zip as argv[1].
Uses Python 3.11+ orjson; adapted from dependency RUN102 graph loader.
Observed script SHA256 4ed00edfdad796b1ba13c1e2fa5e6178d5fbc1ae5e43c29d0bbb269ce8fbc679
and original output SHA256 b39a34ff258f3f601efa8dd80eb06d9dddb705bf1a0c2860eb13dee6cff5ec42
(timing in output varies). Full constructor roles retained.

PYTHON_BEGIN
import sys,gzip,hashlib,zipfile,json,time
from array import array
from collections import deque,Counter
import orjson
P='job/outputs/run92/'
EXPECTED={'joined_root_graph.jsonl.gz':'636ea511aeedbadb495971e6b8555e1be742545333e3f0dc6c747b6908d8eba2','root_membership.jsonl':'65c12306f0decd5c4526f14142b647d1d6bfcf1bcee6e39a1536d76e0070196d'}
RAW='8732f6827c048272a3d2559be442d32c8f0605a6b3ed5d179d8239c6edc5acbc'
ROOT='run126_a2_b4_relative_zeta_line'
TARGETS=['Data.finrank_rows_ne_zero','Data.ramifiedColumns_fill_rows','Filling.Fits.exists_translate_finrank_comap_le','Filling.sum_le_of_positive_type','Filling.energy_fixingSet_le','Filling.sieve','Data.finrank_rows_le_mass','exists_comparison_forms','Data.heightLe_liftVolume_ratio','Data.dep95_heightLe_volume_ratio_sq','Data.dep96_relative_C']
roles={'type_constants':1,'value_constants':2,'type_literals':4,'value_literals':8,'type_projections':16,'value_projections':32,'constructors':64,'group':128,'mutual_block':256,'parent':512,'quotient_package':1024,'rule_constants':2048,'rule_literals':4096,'rule_projections':8192,'rule_constructor':16384}
def key(n):return tuple(map(tuple,n))
def name(n):return '.'.join(str(v) for k,v in n)
def labels(r):return [k for k,v in roles.items() if r&v]
t0=time.monotonic()
with zipfile.ZipFile(sys.argv[1]) as z:
 for f,h in EXPECTED.items():
  with z.open(P+f) as s:assert hashlib.file_digest(s,'sha256').hexdigest()==h
 with z.open(P+'root_membership.jsonl') as s:
  idx={};names=[];masks=[]
  for line in s:
   x=orjson.loads(line);k=key(x['id']);assert k not in idx;idx[k]=len(names);names.append(k);masks.append(x['root_mask'])
 N=len(names);assert N==207973
 lookup=lambda n:idx[tuple(('s',x) for x in n.split('.'))]
 targets={n:lookup(n) for n in TARGETS}; root=lookup(ROOT)
 start=array('I',[0])*N;end=array('I',[0])*N;dest=array('I');role=array('H');modules=['']*N;seen=set();raw=hashlib.sha256();miss=Counter();records=Counter()
 with z.open(P+'joined_root_graph.jsonl.gz') as f,gzip.GzipFile(fileobj=f) as g:
  for line in g:
   raw.update(line);x=orjson.loads(line);records[x['record']]+=1
   if x['record']!='node':continue
   i=idx[key(x['id'])];assert i not in seen;seen.add(i);modules[i]=name(x['module']);edges={}
   def add(items,r):
    for item in items:
     k=key(item);j=idx.get(k)
     if j is None:miss[name(k)]+=1
     else:edges[j]=edges.get(j,0)|r
   for field in ('type_constants','value_constants','type_literals','value_literals','type_projections','value_projections','constructors','group','mutual_block','quotient_package'):add(x[field],roles[field])
   if x['parent']:add(x['parent'],roles['parent'])
   for r in x['rules']:
    for field in ('constants','literals','projections'):add(r[field],roles['rule_'+field])
    add([r['constructor']],roles['rule_constructor'])
   start[i]=len(dest);dest.extend(edges);role.extend(edges.values());end[i]=len(dest)
 assert raw.hexdigest()==RAW and len(seen)==N and not miss
 print('loaded',N,len(dest),flush=True,file=sys.stderr)
 def walk(root,allowed=32767,cut=frozenset()):
  prev=array('i',[-1])*N;via=array('H',[0])*N;prev[root]=root;q=deque([root]);n=e=0
  while q:
   i=q.popleft();n+=1
   for k in range(start[i],end[i]):
    j=dest[k];r=role[k];e+=1
    if (i,j) in cut:r&=~2
    if r&allowed and prev[j]<0:prev[j]=i;via[j]=r;q.append(j)
  return prev,via,n,e
 def path(p,v,j):
  if p[j]<0:return None
  out=[]
  while p[j]!=j:out.append([name(names[p[j]]),name(names[j]),labels(v[j])]);j=p[j]
  return out[::-1]
 p,v,n,e=walk(root);assert n==207906 and all((p[i]>=0)==bool(masks[i]&64) for i in range(N))
 pv,vv,nv,ev=walk(root,2)
 incoming={j:[] for j in targets.values()}
 for i in range(N):
  if p[i]<0:continue
  for k in range(start[i],end[i]):
   j=dest[k]
   if j in incoming and i!=j:incoming[j].append({'name':name(names[i]),'module':modules[i],'roles':labels(role[k]),'path':path(p,v,i)})
 pc,vc,nc,ec=walk(root,cut={(lookup('exists_comparison_forms'),lookup('Data.finrank_rows_ne_zero'))})
 out={'hypothetical_single_value_edge_cut':{'nodes':nc,'edges':ec,'removed':n-nc,'targets':{s:pc[j]>=0 for s,j in targets.items()}},'artifact':15296324961,'hashes':EXPECTED,'raw_hash':RAW,'union_nodes':N,'union_edges_including_self':len(dest),'terminal_nodes':n,'terminal_edges_including_self':e,'terminal_membership_exact':True,'value_only_nodes':nv,'targets':{s:{'mask':masks[j],'shortest_path':path(p,v,j),'value_path':path(pv,vv,j),'live_callers':incoming[j]} for s,j in targets.items()},'elapsed_seconds':time.monotonic()-t0}
 print(json.dumps(out,indent=2,ensure_ascii=False))
PYTHON_END

RESUME HERE: integration stage this exact file as Run129B4ComparisonForms
in authenticated RUN128 shared workspace, compile with kernel TC enabled.
If accepted, export union with prior terminal and new terminal. Verify
five old B names absent, revised positivity and both signed heights
present, retained sieve/mass present, standard axioms only, no original
RH shortcut. Observe actual net delta; do not assume 58 removed. If
failed, repair first actual diagnostic, preserving prior roots.
No separate cold replay. HANDOFF integration, acceleration, dependency/audit.
-/

set_option debug.skipKernelTC false
set_option Elab.async false
set_option maxHeartbeats 0

open Lean in
private def run129Transport (old fresh a b : Name) :
    Elab.Command.CommandElabM Unit := do
  let .thmInfo orig ← getConstInfo old | throwError "RUN129 expected theorem {old}"
  let before := orig.value.getUsedConstants
  let ai ← getConstInfo a
  let bi ← getConstInfo b
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq ai.type bi.type
  unless same && ai.levelParams == bi.levelParams &&
      before.contains a && !before.contains b &&
      !orig.type.getUsedConstants.contains a do
    throwError "RUN129 expected exact proof-only edge {old} {a}"
  let revised := orig.value.replace fun e =>
    match e with
    | .const n us => if n == a then some (.const b us) else none
    | _ => none
  Elab.Command.liftCoreM <| addDecl (.thmDecl {
    name := fresh, levelParams := orig.levelParams, type := orig.type, value := revised })
  let .thmInfo checked ← getConstInfo fresh | throwError "RUN129 missing checked theorem"
  let expected := before.map fun n => if n == a then b else n
  let got := checked.value.getUsedConstants
  unless checked.type == orig.type && checked.levelParams == orig.levelParams &&
      expected.all (fun n => got.contains n) && got.all (fun n => expected.contains n) &&
      !got.contains a && got.contains b do
    throwError "RUN129 unexpected dependency or statement delta {fresh}"
  let oa ← collectAxioms old
  let na ← collectAxioms fresh
  unless na.all (fun n => oa.contains n &&
      #[`propext,``Classical.choice,``Quot.sound].contains n) do
    throwError "RUN129 unexpected axiom {fresh}"
  logInfo m!"RUN129_EDGE|{fresh}"

open Lean in
run_cmd do
  run129Transport `exists_comparison_forms `run129_comparison_forms
    `Data.finrank_rows_ne_zero `Data.finrank_rows_ne_zero_run122
  run129Transport `Data.heightLe_liftVolume_ratio `Data.run129_heightLe_liftVolume_ratio
    `exists_comparison_forms `run129_comparison_forms
  run129Transport `Data.dep95_heightLe_volume_ratio_sq `Data.run129_heightLe_volume_ratio_sq
    `Data.heightLe_liftVolume_ratio `Data.run129_heightLe_liftVolume_ratio
  run129Transport `Data.dep96_relative_C `Data.run129_relative_C
    `Data.dep95_heightLe_volume_ratio_sq `Data.run129_heightLe_volume_ratio_sq
  run129Transport `run126_a2_b4_relative_star `run129_b4_relative_star
    `Data.dep96_relative_C `Data.run129_relative_C
  run129Transport `run126_a2_b4_relative_primeError `run129_b4_relative_primeError
    `run126_a2_b4_relative_star `run129_b4_relative_star
  run129Transport `run126_a2_b4_relative_right_half `run129_b4_relative_right_half
    `run126_a2_b4_relative_primeError `run129_b4_relative_primeError
  run129Transport `run126_a2_b4_relative_zeta_line `run129_b4_relative_zeta_line
    `run126_a2_b4_relative_right_half `run129_b4_relative_right_half
  logInfo "RUN129_B4_COMPARISON_FORMS_GUARDS_OK"

#print axioms run129_b4_relative_zeta_line
