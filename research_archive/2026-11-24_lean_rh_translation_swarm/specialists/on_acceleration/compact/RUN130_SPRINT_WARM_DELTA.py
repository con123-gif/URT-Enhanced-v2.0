#!/usr/bin/env python3
"""Three authentic RUN132 receipts; no Lean run or measured warm speedup.
Usage: python3 RUN130_SPRINT_WARM_DELTA.py old.zip nested.zip junction.zip
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
"""
import hashlib, json, re, sys, zipfile
from pathlib import Path
P='job/outputs/run92/'
N='URTNestedHybridFamily'; J='URTSameQRankFamilyJunction'; R='URTRun131RankStar'
AX={'propext','Classical.choice','Quot.sound'}
PINS=[
('932bf60525f01f8f50345598f98990524d2cfd34614935c691c5c91552ee8876','f00b717661a8917402274ee30d361c3f09ea7802c2e69563fb9f08eaee32c00b',N),
('26e08b371d3e166131ee1a719052cbe8dc59eede14606154422099ea5215dd1b','284916e4144bf9a4b8d7740c629f21acbf0c0c9e6ce2f44cdf64fa5c5e6f6e60',J),
('0efab8c067777e6b27ca256482f8f9732720b6c38216d2029c88446cb928e99b','17c91133d2cb2ec25a3214ee9f23695644652393bc2abea318e5d0a0f5e77be9',R)]
def req(x, msg):
    if not x: raise ValueError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def check(s,t,src,obj,log):
    req(t['returncode']==0 and t['guard_observed'] is True and t['axiom_audit_ok'] is True,'status')
    req(blob(src)==s['sha'] and sha(obj)==t['object_sha256'],'bytes')
    req(set(t['axioms'])==set(s['probes']) and s['guard'] in log and 'sorryAx' not in log,'guard/coverage')
    for n,a in t['axioms'].items():
        hits=re.findall(r"^'"+re.escape(n)+r"' depends on axioms: \[([^\n]*)\]",log,re.M)
        req(len(hits)==1 and set(a)<=AX and set(map(str.strip,hits[0].split(',')))==set(a),'axioms '+n)
def load(path,pin):
    archive,receipt,fail=pin
    req(sha(Path(path).read_bytes())==archive,'archive')
    with zipfile.ZipFile(path) as z:
        names=z.namelist(); req(len(names)==len(set(names)),'duplicate paths')
        raw=z.read(P+'run92_squared_star_results.json'); req(sha(raw)==receipt,'receipt')
        r=json.loads(raw); m=r['input_manifest']; t=r['steps']; s={x['module']:x for x in m['stages']}
        req(m['pin']=='72fead102f663d5c7a407964a13dc0cf9d977207' and m['mathlib']=='56a005855ea17e0b0958f73ec801ae140b0a1679','pins')
        req(all(r[k] is False for k in ('full_RH_replay','human_assembly_verified','all_requested_checks_ok')),'terminal flags')
        req(r['failure']=='first failed phase: '+fail and t[fail]['returncode']==1,'failure boundary')
        ok={}; imp={}; probes=controls=0
        for n,v in t.items():
            if 'object_sha256' not in v: continue
            src=z.read(f'{P}{n}/{n}.lean'); obj=z.read(f'{P}{n}/{n}.olean'); log=z.read(P+n+'.log').decode()
            check(s[n],v,src,obj,log); ok[n]=(blob(src),sha(obj)); probes+=len(v['axioms'])
            imp[n]=re.findall(r'^import[ \t]+([\w.]+)[ \t]*$',src.decode(),re.M)
            if n in ('URTCommonQSplit',N,J):
                for args in ((s[n],v,src+b'\n',obj,log),(s[n],v,src,obj+b'0',log),(s[n],dict(v,returncode=1),src,obj,log),(s[n],v,src,obj,log+'sorryAx')):
                    try: check(*args)
                    except ValueError: controls+=1
                    else: raise ValueError('negative control accepted')
        req(set(ok)=={n.split('/')[-1][:-6] for n in names if n.endswith('.olean')},'object coverage')
        log=z.read(P+fail+'.log').decode(); src=z.read(f'{P}{fail}/{fail}.lean')
        req(blob(src)==s[fail]['sha'] and 'sorryAx' in log and fail not in ok,'failed module')
        imports=re.findall(r'^import[ \t]+([\w.]+)[ \t]*$',src.decode(),re.M)
        return m,s,t,ok,imp,probes,controls,imports,sha(log.encode())
def closure(todo,imp):
    todo=list(todo); seen=set(); ext=set()
    while todo:
        n=todo.pop()
        if n in seen or n in ext: continue
        if n not in imp: ext.add(n); continue
        seen.add(n); todo.extend(imp[n])
    return seen,ext
def main(paths):
    req(len(paths)==3,'three archives required')
    a,b,c=[load(p,h) for p,h in zip(paths,PINS)]
    for old,new,added in ((a,b,N),(b,c,J)):
        req({k:v for k,v in old[0].items() if k!='stages'}=={k:v for k,v in new[0].items() if k!='stages'},'external manifest drift')
        req(old[1].keys()==new[1].keys() and {k for k in old[1] if old[1][k]!=new[1][k]}=={added},'stage drift')
        req(set(new[3])-set(old[3])=={added} and all(new[3][n]==v and new[4][n]==old[4][n] for n,v in old[3].items()),'accepted prefix drift')
    m,s,t,ok,imp,_,_,imports,loghash=c
    req([len(x[3]) for x in (a,b,c)]==[38,39,40],'prefix size')
    req(set(imports)=={J,'Run122B4Enough','Lean'},'actual rank imports')
    live,ext=closure(imports,imp); req(not ext.intersection(s) and {N,J}<=live,'rank closure')
    print(json.dumps(dict(accepted=[len(x[3]) for x in (a,b,c)],axiom_probes=[x[5] for x in (a,b,c)],negative_controls=sum(x[6] for x in (a,b,c)),new_objects={n:ok[n] for n in (N,J)},rank_log_sha256=loghash,rank_import_closure=sorted(live),external_frontier=sorted(ext),historical_rank_closure_seconds=round(sum(t[n]['seconds'] for n in live),2),historical_prefix_seconds=round(sum(t[n]['seconds'] for n in ok),2),unverified=sorted(set(s)-set(ok)),cache_sha=m['cache_sha'],cache_bytes=m['cache_bytes'],external_bytes_authenticated=False,new_lean_execution=False,terminal_accepted=False),indent=2))
if __name__=='__main__': main(sys.argv[1:])
