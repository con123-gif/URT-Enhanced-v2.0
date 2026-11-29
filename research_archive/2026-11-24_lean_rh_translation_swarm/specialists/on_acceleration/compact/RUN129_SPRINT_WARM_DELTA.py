#!/usr/bin/env python3
"""Compare two actual RUN132 artifacts, not a Lean execution.
Usage: python3 RUN129_SPRINT_WARM_DELTA.py old.zip new.zip
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
"""
import hashlib, json, re, sys, zipfile
from pathlib import Path
P = 'job/outputs/run92/'
AX = {'propext', 'Classical.choice', 'Quot.sound'}
ROOTS = ('URTCommonQSplit', 'URTLevelDirection')
FAIL = 'URTNestedHybridFamily'
PINS = (
    ('99712c65b77c2e4d6ea32a9ef1e750c419fec451160e15b0d2ff46603f488837', '7e53da8d32f689ee789d7c42b5f529d31daa873fb9355c6249d946646f5992bd'),
    ('932bf60525f01f8f50345598f98990524d2cfd34614935c691c5c91552ee8876', 'f00b717661a8917402274ee30d361c3f09ea7802c2e69563fb9f08eaee32c00b'),
)
def req(ok, label):
    if not ok: raise ValueError(label)
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def accept(s, t, src, obj, log):
    req(t['returncode']==0 and t['guard_observed'] is True and t['axiom_audit_ok'] is True, 'stage status')
    req(blob(src)==s['sha'] and sha(obj)==t['object_sha256'], 'byte identity')
    req(set(t['axioms'])==set(s['probes']), 'probe coverage')
    req(s['guard'] in log and 'sorryAx' not in log, 'log guard')
    for n, a in t['axioms'].items():
        hits=re.findall(r"^'"+re.escape(n)+r"' depends on axioms: \[([^\n]*)\]",log,re.M)
        req(set(a)<=AX and len(hits)==1 and set(map(str.strip,hits[0].split(',')))==set(a), 'axioms '+n)
def load(path, pins):
    req(sha(Path(path).read_bytes())==pins[0], 'archive hash')
    with zipfile.ZipFile(path) as z:
        names=z.namelist(); req(len(names)==len(set(names)), 'duplicate archive path')
        b=z.read(P+'run92_squared_star_results.json'); req(sha(b)==pins[1], 'receipt hash')
        r=json.loads(b); m=r['input_manifest']; steps=r['steps']; ss={s['module']:s for s in m['stages']}
        req(m['pin']=='72fead102f663d5c7a407964a13dc0cf9d977207' and m['mathlib']=='56a005855ea17e0b0958f73ec801ae140b0a1679', 'source pins')
        req(all(r[k] is False for k in ('full_RH_replay','human_assembly_verified','all_requested_checks_ok')), 'terminal status')
        req(r['failure']=='first failed phase: '+FAIL and steps[FAIL]['returncode']==1, 'failed boundary')
        ok={}; imp={}; probes=controls=0
        for n,t in steps.items():
            if 'object_sha256' not in t: continue
            s=ss[n]; src=z.read(f'{P}{n}/{n}.lean'); obj=z.read(f'{P}{n}/{n}.olean'); log=z.read(P+n+'.log').decode()
            accept(s,t,src,obj,log); ok[n]=(blob(src),sha(obj)); probes+=len(t['axioms'])
            imp[n]=re.findall(r'^import[ \t]+([\w.]+)[ \t]*$',src.decode(),re.M)
            if n in ROOTS:
                for args in ((s,t,src+b'\n',obj,log),(s,t,src,obj+b'0',log),(s,dict(t,returncode=1),src,obj,log),(s,t,src,obj,log+'sorryAx')):
                    try: accept(*args)
                    except ValueError: controls+=1
                    else: raise ValueError('negative control accepted')
        req(set(ok)=={n.split('/')[-1][:-6] for n in names if n.endswith('.olean')} and FAIL not in ok, 'object coverage')
        log=z.read(P+FAIL+'.log').decode(); src=z.read(f'{P}{FAIL}/{FAIL}.lean')
        req(blob(src)==ss[FAIL]['sha'] and 'sorryAx' in log, 'failed source/log')
        return m,steps,ss,ok,imp,probes,controls,log

def closure(roots, imp, accepted):
    seen=set(); ext=set(); todo=list(roots)
    while todo:
        n=todo.pop()
        if n in seen or n in ext: continue
        if n not in accepted: ext.add(n); continue
        seen.add(n); todo.extend(imp[n])
    return seen,ext

def main(old,new):
    a,b=[load(p,h) for p,h in zip((old,new),PINS)]
    ma,ta,sa,oa,ia,pa,ca,la=a; mb,tb,sb,ob,ib,pb,cb,lb=b
    req({k:v for k,v in ma.items() if k!='stages'}=={k:v for k,v in mb.items() if k!='stages'}, 'external manifest drift')
    req(sa.keys()==sb.keys() and {k for k in sa if sa[k]!=sb[k]}=={FAIL}, 'stage manifest drift')
    req(oa==ob and ia==ib, 'accepted prefix drift')
    req("unexpected token '('" in lb and ':57:19:' in lb, 'latest diagnostic')
    live,ext=closure(ROOTS,ib,ob)
    req(FAIL not in live and not (ext & set(sb)), 'incomplete probe closure')
    req(ca==cb==8, 'negative controls')
    print(json.dumps(dict(accepted_identical=len(ob),axiom_probes=[pa,pb],negative_controls_rejected=ca+cb,changed_stage=FAIL,unverified_stages=sorted(set(sb)-set(ob)),probe_closure=sorted(live),external_frontier=sorted(ext),historical_probe_compile_seconds=round(sum(tb[n]['seconds'] for n in live),2),historical_prefix_compile_seconds=round(sum(tb[n]['seconds'] for n in ob),2),external_cache_sha=mb['cache_sha'],external_cache_bytes=mb['cache_bytes'],external_cache_bytes_verified_here=False,new_lean_execution=False,terminal_accepted=False),indent=2))
if __name__=='__main__': main(*sys.argv[1:])
