"""29 Nov 2026, RUN134: exact reverse invalidation of existing RUN133 wrapper candidate.

Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Read mission d659bda372380d2f4ce11ced0abb469a0bff9e64, ledger
104c4414488b6ca3df7ecf8303aae5866bc3dbf7, manager board
78602f4facea78dd060d45b9f37e4fea82a5234f and five lightning checkpoints.
Input accepted RUN132 run 46292558378 artifact 15323328748.
Run: python3 RUN134_AUTHENTICATED_REVERSE_INVALIDATION.py <artifact.zip>
This is source-import invalidation, not a kernel graph replacement or a new build.
RUN133 original five-root pruning FAILED (46298252918, result blob
2ef020bd216757b5a82652a2c6602e1b82a32cc2); 14 candidate lines not accepted.
Backtrack from lexical deletion; retain existing separate wrapper candidate,
not a new proof variant. Recompute resistance by dirty transitive callers.
42 source and object hashes checked; 3 reverse-propagation controls and
6 stale-object negative controls executed successfully on authenticated ZIP.
13 earlier module source blobs were separately retrieved via GitHub and
counted by the same comment/string-aware rule; their recorded counts are
included below, not reauthenticated by this standalone ZIP-only script.

RESUME HERE: integration to test the existing wrapper candidate with
authenticated upstream environment and unchanged object bytes, rebuilding
all six dirty stages in topological order, then perform complete terminal
statement/axiom/constructor closure audit. No dispatch from this lane.
Do not accept warm objects if Lean/toolchain, options, external dependencies,
or import/elaboration environment mismatch; use fresh equivalent replay for
the actual compression acceptance gate. No dependency retirement yet.
HANDOFF TO: manager, integration, formal audit.
"""
import collections, hashlib, json, sys, zipfile
def require(ok, label):
    if not ok: raise ValueError(label)
def sha(b): return hashlib.sha256(b).hexdigest()
def imports(s):
    return [w for l in s.splitlines() if l.startswith('import ') for w in l.split()[1:]]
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
    require(not depth and not string,'source lexical state')
    return len(s.splitlines()),sum(bool(x.strip()) for x in s.splitlines()),n
def total(src): return tuple(map(sum,zip(*map(count,src.values()))))
def descendants(src,seeds):
    rev=collections.defaultdict(set)
    for n,s in src.items():
        for i in imports(s): rev[i].add(n)
    seen=set(seeds); queue=list(seeds)
    for x in queue:
        for y in sorted(rev[x]-seen):
            seen.add(y); queue.append(y)
    return seen
def oracle(s,seed):
    d=set(seed)
    while True:
        nxt=d|{n for n,v in s.items() if set(imports(v))&d}
        if nxt==d: return d
        d=nxt
# physical, nonblank, code. Direct GitHub blob reads in this run:
prior=[
('C2Combined','aba46120ca4118decd864f817b51bcca2bc31c19',(520,473,317)),
('C2StandardExchange','1b945d4df64ade81cb8ccf5f345a52668afc5f7a',(82,74,67)),
('C2DeterminantLift','052a8d386b6573cac924804cbc7640a34957b045',(74,65,61)),
('C2DeterminantExchange','acefc3125d97bd02906c555c35e46722d6a31a6b',(92,85,78)),
('C2RealMatchingStandard','45fc666e330b42e0c38605f22e190748168e3a9d',(78,70,63)),
('C2DeterminantClassSum','67473a75e141e04e3bed87f97e57cb5979c7bce1',(186,174,169)),
('C2DeterminantCarrierTransport','5083aea866074ba1e52b025342752df605581c78',(53,49,42)),
('C2DeterminantFixedLine','2bc7219f8db7e72f6cff11b4ac29c2f9a84ce261',(56,47,41)),
('C2DeterminantWeilAction','3f9228248dd81112be16a0f6e1b79170715683f0',(65,56,49)),
('C2DeterminantContinuousLine','e70b65e517b843ab4f1ce6e438879e80463db998',(81,73,65)),
('C2DirectRealMatching','aaec88856a302d40e1e501395da463f7a0f28d50',(98,88,82)),
('C2DirectDeterminantTransport','1c1c1a5370e06e831e900cae35cdc68cb0eebd37',(67,63,56)),
('C2ValueFamilyTransport','7e912b212aa0a365106cca2e7a0c30a17eb65ff6',(64,60,50))]
with open(sys.argv[1],'rb') as f:
    require(hashlib.file_digest(f,'sha256').hexdigest()=='b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68','ZIP hash')
base='job/outputs/run92/'
with zipfile.ZipFile(sys.argv[1]) as z:
    r=json.loads(z.read(base+'run92_squared_star_results.json')); m=r['input_manifest']
    require(m['pin']=='72fead102f663d5c7a407964a13dc0cf9d977207' and m['mathlib']=='56a005855ea17e0b0958f73ec801ae140b0a1679','pins')
    require(r['joined_candidate_kernel_and_graph_checked'] and not r['human_assembly_verified'],'scope')
    require([(m['base_module']['name'],m['base_source'])]+[(x['compiled_module']['name'],x['source_blob']) for x in m['chain']]==[(n,h) for n,h,_ in prior],'prior manifest')
    src={}
    for stage in m['stages']:
        n=stage['module']; b=z.read(base+n+'/'+n+'.lean'); src[n]=b.decode()
        require(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==stage['sha'],n+' source')
        require(sha(z.read(base+n+'/'+n+'.olean'))==r['steps'][n]['object_sha256'],n+' object')
        require(r['steps'][n]['returncode']==0,n+' receipt')
old='URTCanonicalHybrid'; seeds={'URTActualQMargin','URTActualPrimeGauge'}
require(len(src)==42 and {n for n,s in src.items() if old in imports(s)}==seeds,'wrapper imports')
require(imports(src[old])==['URTCanonicalPrimeExponent','URTCommonQSplit','Lean'],'wrapper direct imports')
require(all('urt_canonical_exponent_hybrid' not in s for n,s in src.items() if n!=old),'named reference')
new=dict(src); del new[old]
for n in seeds:
    require(new[n].count('import URTCanonicalHybrid\n')==1,'exact replacement')
    new[n]=new[n].replace('import URTCanonicalHybrid\n','import URTCanonicalPrimeExponent\nimport URTCommonQSplit\n',1)
dirty=descendants(new,seeds)
require(descendants(src,{old})==dirty|{old},'old reverse closure')
for seed in [{x} for x in seeds]+[seeds]:
    require(descendants(new,seed)==oracle(new,seed),'propagation oracle')
require(dirty=={'URTActualQMargin','URTActualPrimeGauge','URTActualTailBudget','URTSameQRankFamilyJunction','URTRun131RankStar','Run132SameQTerminal'},'dirty closure')
reused=set(new)-dirty
require(not (oracle(new,seeds)&reused),'reuse partition')
for n in dirty:
    require(bool(oracle(new,seeds)&(reused|{n})),'stale control '+n)
require(new['Run132SameQTerminal']==src['Run132SameQTerminal'],'terminal source')
p=tuple(map(sum,zip(*(x[2] for x in prior))))
before=tuple(a+b for a,b in zip(total(src),p)); after=tuple(a+b for a,b in zip(total(new),p))
require(before==(8674,8016,5060) and after==(8624,7970,5024),'same-scope overlay counts')
print(json.dumps(dict(authenticated_stages=len(src),original_overlay_modules=len(src)+len(prior),
    candidate_overlay_modules=len(new)+len(prior),original_overlay_counts=before,candidate_overlay_counts=after,
    dirty=sorted(dirty),unchanged_stage_objects=len(reused),prior_modules=len(prior),
    previous_dirty_seconds=round(sum(r['steps'][n]['seconds'] for n in dirty),2),
    previous_unchanged_seconds=round(sum(r['steps'][n]['seconds'] for n in reused),2),
    removed_wrapper_seconds=r['steps'][old]['seconds'],
    reverse_controls=3,stale_controls=6,native_candidate_replay=False,
    verified_net_reduction=False),indent=2))
