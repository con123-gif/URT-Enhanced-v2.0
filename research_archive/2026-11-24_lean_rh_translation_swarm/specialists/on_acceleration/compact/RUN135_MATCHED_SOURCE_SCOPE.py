"""RUN135 (29 Nov 2026): exact whole-module RH-entry source accounting.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Manager board f961c9112856aa449d9b06f9565d72a6efcf800d; mission
d659bda372380d2f4ce11ced0abb469a0bff9e64; spine 2bde4e65ef016fd1217f7486770deea21bc52f25;
ledger e7b760b3acdb731d149e677f2d9d1564cae9a3e3. Five lightning checkpoints read.
Original pin 72fead102f663d5c7a407964a13dc0cf9d977207, Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679. Authenticated original failed
RUN133 artifact 15327006219; restore ALL seven invalid deletions from its
reverse patch, check restored Base blob against direct upstream retrieval.
Other corpus files trusted through pinned checkout/runner artifact, not
independently re-fetched from GitHub. Accepted RUN132 artifact 15323328748.
Direct connector blob reads of all 13 prior modules provided import lists
and physical/nonblank/code counts below. They are captured metadata, not
the full earlier source bytes in these ZIPs; supply optional prior dir to
authenticate exact bytes and independently recount. All 42 current source
and object hashes checked. Executed Python accounting on both ZIPs, and JS
same-convention recount on all 13 prior source blobs.

Whole imported modules, all non-Mathlib source, guards/metaprograms retained:
original Main (RH and zeta-line entries, also GRH sibling declarations):
794 files / 112827 physical / 95030 nonblank / 76149 code.
RUN132 accepted: 847 / 121284 / 102860 / 81138.
Existing subtractive wrapper candidate: 846 / 121234 / 102814 / 81102.
All 792 common upstream files retained; only Main and New.Main absent
(71 code lines). Candidate has 54 overlay modules; savings 36 relative to
RUN132 but STILL +4953 code lines relative to original Main.
This is exact source-import closure of the respective RH entries, not
minimal declaration source or theorem-only source: original Main retains
GRH sibling declarations and imported modules retain all elaboration
dependencies. The actual terminal statement was audited by prior RUN132;
no fresh kernel equivalence proof, no accepted pruning or speedup here.
Adaptive choice: recover valid original bytes instead of rerunning failed
lexical deletion; expand missing earlier C2 import frontier; recompute
same-scope cost, retain original native route for compression target rather
than call 36 wrapper lines a net saving. Existing six dirty stages unchanged.
RESUME HERE: manager/integration should use corrected corpus selector on
restored 794-file upstream set; only dispatch positive safe net candidate
with exact equivalent RH root and clean constructor/axiom audit. No duplicate
native replay or new speculative wrapper. Human A1-C3 remain open.
Run: python RUN135_MATCHED_SOURCE_SCOPE.py failed.zip accepted.zip [prior_dir]
"""
import collections
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import zipfile

def need(ok, msg):
    if not ok:
        raise ValueError(msg)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def blob(b):
    return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()

def count(s):
    depth=0; string=False; n=0
    for l in s.splitlines():
        i=0; live=False
        while i<len(l):
            if depth:
                if l.startswith('/-',i): depth+=1; i+=2
                elif l.startswith('-/',i): depth-=1; i+=2
                else: i+=1
            elif string:
                live=True
                if l[i]=='\\': i+=2
                elif l[i]=='"': string=False; i+=1
                else: i+=1
            elif l.startswith('--',i): break
            elif l.startswith('/-',i): depth=1; i+=2
            elif l[i]=='"': live=True; string=True; i+=1
            else: live|=not l[i].isspace(); i+=1
        n+=live
    need(not depth and not string,'lexical state')
    return len(s.splitlines()),sum(bool(x.strip()) for x in s.splitlines()),n

def imports(s):
    out=[]
    for l in s.splitlines():
        if re.match(r'^\s*(?:public |private |meta )?import\b',l):
            need(re.fullmatch(r'import [\w.]+(?: [\w.]+)*\s*',l),'unhandled import syntax '+l)
            out.extend(l.split()[1:])
    return out

def close(g,root):
    seen=set(); ext=set(); q=[root]
    while q:
        n=q.pop()
        if n in seen or n in ext: continue
        if n not in g: ext.add(n); continue
        seen.add(n); q.extend(g[n])
    return seen,ext

def oracle(g,root):
    seen={root}
    while True:
        nxt=seen|{d for n in seen if n in g for d in g[n]}
        if nxt==seen: return seen&g.keys(),seen-g.keys()
        seen=nxt

def total(names,c):
    return tuple(map(sum,zip(*(c[n] for n in names))))

prior=[
('C2Combined','aba46120ca4118decd864f817b51bcca2bc31c19','New.Rows.Carrier Mathlib.Tactic',(520,473,317)),
('C2StandardExchange','1b945d4df64ade81cb8ccf5f345a52668afc5f7a','C2Combined New.Rows.Carrier Mathlib.Tactic',(82,74,67)),
('C2DeterminantLift','052a8d386b6573cac924804cbc7640a34957b045','Lib.Weil.GaussSum.ShearInvariance Mathlib.Tactic',(74,65,61)),
('C2DeterminantExchange','acefc3125d97bd02906c555c35e46722d6a31a6b','C2StandardExchange C2DeterminantLift Mathlib.Tactic',(92,85,78)),
('C2RealMatchingStandard','45fc666e330b42e0c38605f22e190748168e3a9d','New.Rows.RealMatching Mathlib.Tactic',(78,70,63)),
('C2DeterminantClassSum','67473a75e141e04e3bed87f97e57cb5979c7bce1','C2DeterminantExchange C2RealMatchingStandard Mathlib.Tactic',(186,174,169)),
('C2DeterminantCarrierTransport','5083aea866074ba1e52b025342752df605581c78','C2DeterminantClassSum Lean',(53,49,42)),
('C2DeterminantFixedLine','2bc7219f8db7e72f6cff11b4ac29c2f9a84ce261','New.Rows.RealMatching Mathlib.Tactic',(56,47,41)),
('C2DeterminantWeilAction','3f9228248dd81112be16a0f6e1b79170715683f0','New.Rows.RealMatching Mathlib.Tactic',(65,56,49)),
('C2DeterminantContinuousLine','e70b65e517b843ab4f1ce6e438879e80463db998','C2DeterminantFixedLine C2DeterminantWeilAction Mathlib.Tactic',(81,73,65)),
('C2DirectRealMatching','aaec88856a302d40e1e501395da463f7a0f28d50','C2DeterminantContinuousLine C2RealMatchingStandard Mathlib.Tactic',(98,88,82)),
('C2DirectDeterminantTransport','1c1c1a5370e06e831e900cae35cdc68cb0eebd37','C2DirectRealMatching C2DeterminantCarrierTransport Lean',(67,63,56)),
('C2ValueFamilyTransport','7e912b212aa0a365106cca2e7a0c30a17eb65ff6','C2DirectDeterminantTransport New.Selmer.FitTwistsExist Lean',(64,60,50))]
need(sha(Path(sys.argv[1]).read_bytes())=='2935269c57b5585f815d1b710d89c6f681c973ed11be351a9bf1c359c603daf8','failed ZIP')
need(sha(Path(sys.argv[2]).read_bytes())=='b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68','accepted ZIP')
with zipfile.ZipFile(sys.argv[1]) as z:
    r=json.loads(z.read('job/outputs/subtractive_results.json'))
    need(r['pin']=='72fead102f663d5c7a407964a13dc0cf9d977207' and not r['verified_net_reduction'],'failed scope')
    raw=z.read('job/outputs/candidate_source.zip')
    need(sha(raw)==r['candidate_zip_sha256'],'inner source ZIP')
    patch=z.read('job/outputs/subtractive.patch').decode()
    need(patch.count('diff --git ')==1 and 'Base.lean' in patch,'patch scope')
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    src={n[4:-5].replace('/','.'):z.read(n).decode() for n in z.namelist() if n.startswith('src/') and n.endswith('.lean')}
name='Lib.General.LinearAlgebra.Base'; base=src[name]
need(blob(base.encode()).startswith('eb2d017'),'candidate base')
hunks=re.split(r'^@@ .*?@@.*\n',patch,flags=re.M)[1:]
need(len(hunks)==2,'patch hunk count')
for h in reversed(hunks):
    lines=h.splitlines(keepends=True)
    old=''.join(x[1:] for x in lines if x.startswith((' ','-')))
    new=''.join(x[1:] for x in lines if x.startswith((' ','+')))
    need(base.count(new)==1,'reverse patch anchor')
    base=base.replace(new,old,1)
need(blob(base.encode())=='199505527b91a7cecd60af3235a9c6c6bca19947','restored base blob')
src[name]=base
for n,h in [('Main','a5d8389131c985a0b54ce5b0e778ee5c8126a997'),('New.Main','198ed5bf26aa294898931e0649bc2b88f1389f65'),('Statements','1cd1bce93344065936b2b392b23306254e0785ef')]:
    need(blob(src[n].encode())==h,n)
p='job/outputs/run92/'
with zipfile.ZipFile(sys.argv[2]) as z:
    r=json.loads(z.read(p+'run92_squared_star_results.json')); m=r['input_manifest']
    need(m['pin']=='72fead102f663d5c7a407964a13dc0cf9d977207' and m['mathlib']=='56a005855ea17e0b0958f73ec801ae140b0a1679','accepted pins')
    need(r['joined_candidate_kernel_and_graph_checked'] and not r['human_assembly_verified'],'accepted scope')
    need([(m['base_module']['name'],m['base_source'])]+[(x['compiled_module']['name'],x['source_blob']) for x in m['chain']]==[(n,h) for n,h,_,_ in prior],'prior list')
    over={}
    for s in m['stages']:
        n=s['module']; b=z.read(p+n+'/'+n+'.lean')
        need(blob(b)==s['sha'] and sha(z.read(p+n+'/'+n+'.olean'))==r['steps'][n]['object_sha256'] and r['steps'][n]['returncode']==0,n)
        over[n]=b.decode()
need(len(over)==42 and len(src)==794 and not src.keys()&over.keys(),'module inventory')
g={n:imports(s) for n,s in (src|over).items()}
counts={n:count(s) for n,s in (src|over).items()}
for n,h,im,c in prior:
    need(n not in g,'duplicate '+n)
    if len(sys.argv)>3:
        b=(Path(sys.argv[3])/(n+'.lean')).read_bytes()
        need(blob(b)==h and imports(b.decode())==im.split() and count(b.decode())==c,'prior '+n)
    g[n]=im.split(); counts[n]=c
o,oe=close(g,'Main'); a,ae=close(g,'Run132SameQTerminal')
need(o==src.keys() and oe=={'Mathlib'},'original root')
need(o-a=={'Main','New.Main'} and len(a)==847 and ae=={'Mathlib','Mathlib.Tactic','Lean'},'accepted closure')
g2=dict(g); del g2['URTCanonicalHybrid']; c2=dict(counts)
seeds={'URTActualQMargin','URTActualPrimeGauge'}
need({n for n,ds in g.items() if 'URTCanonicalHybrid' in ds}==seeds,'actual callers')
for n in seeds:
    s=over[n]; need(s.count('import URTCanonicalHybrid\n')==1,'replacement '+n)
    t=s.replace('import URTCanonicalHybrid\n','import URTCanonicalPrimeExponent\nimport URTCommonQSplit\n',1)
    g2[n]=imports(t); c2[n]=count(t)
c,ce=close(g2,'Run132SameQTerminal')
need(a-c=={'URTCanonicalHybrid'} and not c-a and ce==ae,'candidate closure')
for gg,root,expected in [(g,'Main',(o,oe)),(g,'Run132SameQTerminal',(a,ae)),(g2,'Run132SameQTerminal',(c,ce))]:
    need(oracle(gg,root)==expected,'independent fixed-point oracle '+root)
rev=collections.defaultdict(set)
for n,ds in g2.items():
    for d in ds: rev[d].add(n)
dirty=set(seeds); q=list(seeds)
while q:
    for d in rev[q.pop()]-dirty:
        dirty.add(d); q.append(d)
need(dirty=={'URTActualQMargin','URTActualPrimeGauge','URTActualTailBudget','URTSameQRankFamilyJunction','URTRun131RankStar','Run132SameQTerminal'},'dirty closure')
need(total(o,counts)==(112827,95030,76149) and total(a,counts)==(121284,102860,81138) and total(c,c2)==(121234,102814,81102),'whole module count')
print(json.dumps(dict(original=[len(o),*total(o,counts)],accepted=[len(a),*total(a,counts)],candidate=[len(c),*total(c,c2)],original_only=sorted(o-a),candidate_removed=sorted(a-c),candidate_net_vs_original=total(c,c2)[2]-total(o,counts)[2],dirty=sorted(dirty),prior_bytes_checked_locally=len(sys.argv)>3,native_candidate_replay=False,verified_net_reduction=False),indent=2))
