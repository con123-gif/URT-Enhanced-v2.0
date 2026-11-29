#!/usr/bin/env python3
"""Authenticate two RUN132 replay prefixes, not a Lean execution."""
import hashlib, json, re, sys, zipfile
from pathlib import Path
P='job/outputs/run92/'
FAIL='URTRun131RankStar'
AX={'propext','Classical.choice','Quot.sound'}
PINS=[('0efab8c067777e6b27ca256482f8f9732720b6c38216d2029c88446cb928e99b','17c91133d2cb2ec25a3214ee9f23695644652393bc2abea318e5d0a0f5e77be9'),('621a526219988f1cbdfc80418ae79178c849428504117335264184164cd1c6e3','214e873aae4ec0bbea54ef248f20779e27ea4ed2af8a63451ad6b43f86bc14d3')]
def req(x,msg):
    if not x: raise ValueError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def accept(s,t,src,obj,log):
    req(t['returncode']==0 and t['guard_observed'] is True and t['axiom_audit_ok'] is True,'stage flags')
    req(blob(src)==s['sha'] and sha(obj)==t['object_sha256'],'bytes')
    req(set(t['axioms'])==set(s['probes']) and s['guard'] in log and 'sorryAx' not in log,'coverage')
    for n,a in t['axioms'].items():
        hits=re.findall(r"^'"+re.escape(n)+r"' depends on axioms: \[([^\n]*)\]",log,re.M)
        req(set(a)<=AX and len(hits)==1 and set(map(str.strip,hits[0].split(',')))==set(a),'axioms '+n)
def load(path,pins):
    req(sha(Path(path).read_bytes())==pins[0],'zip hash')
    with zipfile.ZipFile(path) as z:
        names=z.namelist(); req(len(names)==len(set(names)),'duplicate paths')
        raw=z.read(P+'run92_squared_star_results.json'); req(sha(raw)==pins[1],'receipt hash')
        r=json.loads(raw); m=r['input_manifest']; st=r['steps']; ss={s['module']:s for s in m['stages']}
        req(all(r[k] is False for k in ('full_RH_replay','human_assembly_verified','all_requested_checks_ok')),'terminal flags')
        req(r['failure']=='first failed phase: '+FAIL and st[FAIL]['returncode']==1,'failure')
        ok={}; imp={}; probes=controls=0
        for n,t in st.items():
            if 'object_sha256' not in t: continue
            s=ss[n]; src=z.read(f'{P}{n}/{n}.lean'); obj=z.read(f'{P}{n}/{n}.olean'); log=z.read(P+n+'.log').decode()
            accept(s,t,src,obj,log); ok[n]=(blob(src),sha(obj)); probes+=len(t['axioms'])
            imp[n]=re.findall(r'^import[ \t]+([\w.]+)[ \t]*$',src.decode(),re.M)
            if n in ('URTNestedHybridFamily','URTSameQRankFamilyJunction'):
                for args in ((s,t,src+b'\n',obj,log),(s,t,src,obj+b'0',log),(s,dict(t,returncode=1),src,obj,log),(s,t,src,obj,log+'sorryAx')):
                    try: accept(*args)
                    except ValueError: controls+=1
                    else: raise ValueError('negative control accepted')
        req(set(ok)=={n.split('/')[-1][:-6] for n in names if n.endswith('.olean')} and FAIL not in ok,'object coverage')
        src=z.read(f'{P}{FAIL}/{FAIL}.lean'); log=z.read(P+FAIL+'.log').decode()
        req(blob(src)==ss[FAIL]['sha'] and 'sorryAx' in log,'failed rank')
        imp[FAIL]=re.findall(r'^import[ \t]+([\w.]+)[ \t]*$',src.decode(),re.M)
        return m,st,ss,ok,imp,probes,controls,log

def main(a,b):
    ma,ta,sa,oa,ia,pa,ca,la=load(a,PINS[0]); mb,tb,sb,ob,ib,pb,cb,lb=load(b,PINS[1])
    req({k:v for k,v in ma.items() if k!='stages'}=={k:v for k,v in mb.items() if k!='stages'},'external manifest drift')
    req(sa.keys()==sb.keys() and {k for k in sa if sa[k]!=sb[k]}=={FAIL},'stage manifest drift')
    req(oa==ob and ia==ib and len(ob)==40,'accepted context drift')
    req(ca==cb==8 and pa==pb==130,'controls/probes')
    req(':192:8: error: not a positivity goal' in lb and 'HasLogBound.pos' in lb,'latest failure')
    live=set(); ext=set(); todo=[FAIL]
    while todo:
        n=todo.pop()
        if n in live or n in ext: continue
        if n not in ib: ext.add(n); continue
        live.add(n); todo.extend(ib[n])
    req(live-{FAIL}==set(ob) and not ext.intersection(sb),'incomplete import closure')
    print(json.dumps(dict(accepted_identical=len(ob),axiom_probes=[pa,pb],negative_controls=ca+cb,changed_stage=FAIL,unverified=sorted(set(sb)-set(ob)),historical_seconds=[round(sum(t[n]['seconds'] for n in ob),2) for t in (ta,tb)],external_frontier=sorted(ext),external_cache_sha=mb['cache_sha'],external_cache_bytes=mb['cache_bytes'],external_cache_verified_here=False,terminal_accepted=False,new_lean_execution=False),indent=2))
if __name__=='__main__': main(*sys.argv[1:])
