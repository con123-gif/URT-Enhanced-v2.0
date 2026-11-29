"""RUN136: root-conditioned source accounting, not theorem-level pruning.
Run with failed RUN133 ZIP, accepted RUN132 ZIP, corrected selection ZIP,
optionally followed by output scope manifest filename.
Credits: Alpöge, Sernau, Anthropic collaborators and Claude.
Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; board
0a7334f5cca1f92175b312b4680819abe79934be; spine
5b374cf701680e85f149249365f12042cc4a6cf4; ledger
e075e5cae453ea467ae81a0b2de56e96723dde84. Five lightning checkpoints read.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Actual Python run 29 November: original 794/112827/95030/76149;
RH-only root selected without changing source: identical. Public-wrapper
projection 794/112818/95025/76144 (uncompiled, not accepted or a mathematical
reduction). Accepted RUN132 847/121284/102860/81138. 1400 and 1547 header
edges respectively; manifest SHA256
638289e4462a3b03a02d0960bd7413e1b6925d9de13d859c29e94c2fb4c3df1d.
All 794 original source blobs checked against corrected manifest;
all 42 staged source/object hashes verified. Prior 13 C2 metadata from
RUN135; ten re-read via immutable blobs this cycle; 11th direct blob 404,
remaining three depend on RUN135 captured metadata. No local Lean or replay.
Root projection retains literal New.zeta_zeros_on_line New.grh; no change
of mathematical suppliers. Removing only New.Main->LongForms would
disconnect 582 modules/58929 code lines in the HEADER graph, not a valid
proof cut. DataExist branch 6/562 and Statements 1/12. These are diagnostic
sensitivity values only. Do not repeat lexical pruning or schedule a build.
Actual adaptive choice: restore failed candidate, verify all original bytes
against independent corrected receipt, compare root-conditioned closures,
reject public-root trimming as a substantive compression, retain LongForms
junction for manager's existing supplier lanes. Three independent closure
comparisons and two parser controls passed; no theorem equivalence claim.
RESUME HERE: merge this exact source scope/manifest digest with kernel lane's
root-conditioned declaration-to-module map; inspect only source modules with
no surviving declaration AND no necessary elaboration role. Require a
positive reviewed in-place mathematical reduction before integration replay.
HANDOFF TO: manager, kernel, integration, audit. No duplicate build.
"""
import collections, hashlib, io, json, re, sys, zipfile
from pathlib import Path

def need(ok,msg):
    if not ok: raise ValueError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def scan(s):
    lines=s.splitlines(); depth=0; string=False; clean=[]
    for l in lines:
        i=0; out=[]
        while i<len(l):
            if depth:
                if l.startswith('/-',i): depth+=1; i+=2
                elif l.startswith('-/',i): depth-=1; i+=2
                else: i+=1
            elif string:
                out.append(l[i])
                if l[i]=='\\' and i+1<len(l): out.append(l[i+1]); i+=2
                else:
                    if l[i]=='"': string=False
                    i+=1
            elif l.startswith('--',i): break
            elif l.startswith('/-',i): depth=1; out.append(' '); i+=2
            else:
                out.append(l[i]); string=l[i]=='"'; i+=1
        clean.append(''.join(out))
    need(not depth and not string,'unclosed comment/string')
    imports=[]; header=True
    for l in clean:
        if not l.strip(): continue
        m=re.fullmatch(r'\s*import\s+([\w.]+(?:\s+[\w.]+)*)\s*',l)
        if m:
            need(header,'late import '+l); imports.extend(m[1].split())
        elif header and l.strip() in ('prelude','module'): continue
        else: header=False
    return imports,(len(lines),sum(bool(l.strip()) for l in lines),sum(bool(l.strip()) for l in clean))
def close(g,root):
    seen=set(); ext=set(); q=[root]
    while q:
        n=q.pop()
        if n in seen or n in ext: continue
        if n not in g: ext.add(n); continue
        seen.add(n); q.extend(g[n])
    return seen,ext
def oracle(g,root):
    v={root}
    while True:
        nxt=v|{d for n in v for d in g.get(n,())}
        if nxt==v: return v&g.keys(),v-g.keys()
        v=nxt

def count(ns,counts): return [len(ns),*[sum(counts[n][i] for n in ns) for i in range(3)]]
# Immutable prior-source metadata: imports, physical/nonblank/code.
prior=[
('C2Combined','New.Rows.Carrier Mathlib.Tactic',(520,473,317)),
('C2StandardExchange','C2Combined New.Rows.Carrier Mathlib.Tactic',(82,74,67)),
('C2DeterminantLift','Lib.Weil.GaussSum.ShearInvariance Mathlib.Tactic',(74,65,61)),
('C2DeterminantExchange','C2StandardExchange C2DeterminantLift Mathlib.Tactic',(92,85,78)),
('C2RealMatchingStandard','New.Rows.RealMatching Mathlib.Tactic',(78,70,63)),
('C2DeterminantClassSum','C2DeterminantExchange C2RealMatchingStandard Mathlib.Tactic',(186,174,169)),
('C2DeterminantCarrierTransport','C2DeterminantClassSum Lean',(53,49,42)),
('C2DeterminantFixedLine','New.Rows.RealMatching Mathlib.Tactic',(56,47,41)),
('C2DeterminantWeilAction','New.Rows.RealMatching Mathlib.Tactic',(65,56,49)),
('C2DeterminantContinuousLine','C2DeterminantFixedLine C2DeterminantWeilAction Mathlib.Tactic',(81,73,65)),
('C2DirectRealMatching','C2DeterminantContinuousLine C2RealMatchingStandard Mathlib.Tactic',(98,88,82)),
('C2DirectDeterminantTransport','C2DirectRealMatching C2DeterminantCarrierTransport Lean',(67,63,56)),
('C2ValueFamilyTransport','C2DirectDeterminantTransport New.Selmer.FitTwistsExist Lean',(64,60,50))]
expected=['2935269c57b5585f815d1b710d89c6f681c973ed11be351a9bf1c359c603daf8','b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68','aa47885c2db30ebef8bf51c881b8f16a75010cd31d2879ad2c6fed2a90591fc5']
for p,h in zip(sys.argv[1:4],expected): need(sha(Path(p).read_bytes())==h,'archive '+p)
with zipfile.ZipFile(sys.argv[1]) as z:
    raw=z.read('job/outputs/candidate_source.zip'); r=json.loads(z.read('job/outputs/subtractive_results.json'))
    need(sha(raw)==r['candidate_zip_sha256'] and not r['verified_net_reduction'],'rejected candidate')
    patch=z.read('job/outputs/subtractive.patch').decode()
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    sources={n[4:-5].replace('/','.'):z.read(n) for n in z.namelist() if n.startswith('src/') and n.endswith('.lean')}
n='Lib.General.LinearAlgebra.Base'; b=sources[n].decode()
for h in reversed(re.split(r'^@@ .*?@@.*\n',patch,flags=re.M)[1:]):
    old=''.join(l[1:] for l in h.splitlines(keepends=True) if l.startswith((' ','-')))
    new=''.join(l[1:] for l in h.splitlines(keepends=True) if l.startswith((' ','+')))
    need(b.count(new)==1,'restore patch anchor'); b=b.replace(new,old,1)
sources[n]=b.encode()
with zipfile.ZipFile(sys.argv[3]) as z:
    mbytes=z.read('job/outputs/source_manifest.json'); need(blob(mbytes)=='75c4b94af930e2cedac5d1d67565c74d0e898b47','corrected manifest')
    manifest=json.loads(mbytes); selection=json.loads(z.read('job/outputs/selection_results.json'))
    need(selection['restored_all_seven'] and not selection['verified_net_reduction'] and not selection['changed_paths'],'corrected receipt')
need(set(manifest)=={n.replace('.','/')+'.lean' for n in sources},'exact original file inventory')
for n,b in sources.items():
    entry=manifest[n.replace('.','/')+'.lean']; need(blob(b)==entry['original_blob']==entry['candidate_blob'],'original blob '+n)
need(len(sources)==794,'corpus size')
original=set(sources); prefix='job/outputs/run92/'
with zipfile.ZipFile(sys.argv[2]) as z:
    receipt=json.loads(z.read(prefix+'run92_squared_star_results.json')); m=receipt['input_manifest']
    need(receipt['joined_candidate_kernel_and_graph_checked'] and not receipt['human_assembly_verified'],'accepted receipt')
    for s in m['stages']:
        n=s['module']; b=z.read(prefix+n+'/'+n+'.lean')
        need(n not in sources and blob(b)==s['sha'] and sha(z.read(prefix+n+'/'+n+'.olean'))==receipt['steps'][n]['object_sha256'] and receipt['steps'][n]['returncode']==0,n)
        sources[n]=b
    prior_hashes=dict([(m['base_module']['name'],m['base_source'])]+[(x['compiled_module']['name'],x['source_blob']) for x in m['chain']])
need(len(sources)==836 and set(prior_hashes)=={x[0] for x in prior},'overlay inventory')
g={}; counts={}; hashes={}
for n,b in sources.items(): g[n],counts[n]=scan(b.decode()); hashes[n]=blob(b)
for n,i,c in prior:
    need(n not in g,'prior duplicate'); g[n]=i.split(); counts[n]=c; hashes[n]=prior_hashes[n]
# Independent fixed-point oracle on each actual header closure.
roots=['Main','New.Main','Run132SameQTerminal']; closure={}
for r in roots:
    ns,ex=close(g,r); need((ns,ex)==oracle(g,r),'oracle '+r); closure[r]=(ns,ex)
o,oe=closure['Main']; a,ae=closure['Run132SameQTerminal']; nn,ne=closure['New.Main']
need(o==original and nn==o-{'Main'} and oe==ne=={'Mathlib'},'original scope')
need(o-a=={'Main','New.Main'} and ae=={'Mathlib','Mathlib.Tactic','Lean'},'alternate scope')
need(g['Main']==['New.Main'],'shared entry')
# RH-only wrapper projection, not accepted source removal: same exact original theorem line.
main=sources['Main'].decode(); line='theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh'
need(main.count(line)==1,'literal RH theorem')
projection='import New.Main\n-- The proof is Levent Alpöge\'s, with Claude.\n\n'+line+'\n'
pi,pc=scan(projection); need(pi==g['Main'],'same module header')
need({n for n,ds in g.items() if 'Main' in ds}==set(),'unexpected Main importer')
projected=dict(counts); projected['Main']=pc
# All five public roots start in Main; the two zeta roots share the exact same module closure.
public_roots=re.findall(r'^theorem (\w+)\s*:',main,re.M)
need(len(public_roots)==5 and public_roots[0]=='riemannHypothesis','five public roots')
# No code retirement: header edge sensitivity measures ONLY the modules reachable exclusively through one import.
branches={}
for dep in g['New.Main']:
    g2=dict(g); g2['New.Main']=[d for d in g['New.Main'] if d!=dep]
    surviving,_=close(g2,'Main'); branches[dep]=count(o-surviving,counts)
# Check nested comment, inline import comment, late import rejection.
need(scan('/- import Fake\n/- x -/ -/\nimport A -- note\nimport B\ndef x := "--"\n')[0]==['A','B'],'header controls')
try: scan('import A\ndef x := 1\nimport B\n')
except ValueError: pass
else: raise ValueError('late import negative control')
summary={'original_five_root':count(o,counts),'original_RH_selected_unchanged':count(o,counts),'original_RH_wrapper_projection_unverified':count(o,projected),'accepted_RUN132':count(a,counts),'original_only':sorted(o-a),'external':{r:sorted(ex) for r,(_,ex) in closure.items()},'original_header_edges':sum(len(g[n]) for n in o),'accepted_header_edges':sum(len(g[n]) for n in a),'public_roots':public_roots,'entry_import_edge_sensitivity_not_safe_cuts':branches,'verified_net_reduction':False,'native_replay':False,'prior_metadata_only':13,'original_blobs_matched':794,'accepted_stage_objects_matched':42}
manifest_out={n:{'blob':hashes[n],'imports':g[n],'counts':counts[n],'original':n in o,'accepted':n in a,'metadata_only':n in prior_hashes} for n in sorted(g)}
encoded=json.dumps(manifest_out,sort_keys=True,separators=(',',':')).encode(); summary['scope_manifest_sha256']=sha(encoded)
if len(sys.argv)>4: Path(sys.argv[4]).write_bytes(encoded)
print(json.dumps(summary,indent=2))
