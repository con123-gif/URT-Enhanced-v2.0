#!/usr/bin/env python3
"""Verify actual RUN132 scalar continuation, not a native Lean replay."""
import hashlib, json, re, sys, zipfile
from pathlib import Path
P='job/outputs/run92/'
R='URTRun131RankStar'
AX={'propext','Classical.choice','Quot.sound'}
PINS=[('621a526219988f1cbdfc80418ae79178c849428504117335264184164cd1c6e3','214e873aae4ec0bbea54ef248f20779e27ea4ed2af8a63451ad6b43f86bc14d3'),('0826e14bc5822dd354b163c9e3383d0df48fa8b597238d11fcba94ae8cdd3139',None)]
def req(ok,msg):
    if not ok: raise ValueError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def check(s,t,src,obj,log):
    req(t['returncode']==0 and t['guard_observed'] and t['axiom_audit_ok'],'acceptance flags')
    req(blob(src)==s['sha'] and sha(obj)==t['object_sha256'],'bytes')
    req(set(t['axioms'])==set(s['probes']) and s['guard'] in log and 'sorryAx' not in log,'coverage')
    for n,a in t['axioms'].items():
        hits=re.findall(r"^'"+re.escape(n)+r"' depends on axioms: \[([^\n]*)\]",log,re.M)
        req(len(hits)==1 and set(a)<=AX and set(map(str.strip,hits[0].split(',')))==set(a),'axiom '+n)
def load(path,pins):
    req(sha(Path(path).read_bytes())==pins[0],'ZIP digest')
    with zipfile.ZipFile(path) as z:
        names=z.namelist(); req(len(names)==len(set(names)),'duplicate members')
        raw=z.read(P+'run92_squared_star_results.json'); req(pins[1] is None or sha(raw)==pins[1],'receipt digest')
        r=json.loads(raw); m=r['input_manifest']; st=r['steps']; ss={s['module']:s for s in m['stages']}; ok={}; imports={}; probes=controls=0
        req(r['failure']=='first failed phase: '+R and st[R]['returncode']==1 and not r['all_requested_checks_ok'],'failed rank receipt')
        for n,t in st.items():
            if 'object_sha256' not in t: continue
            s=ss[n]; src=z.read(f'{P}{n}/{n}.lean'); obj=z.read(f'{P}{n}/{n}.olean'); log=z.read(P+n+'.log').decode()
            check(s,t,src,obj,log); ok[n]=(blob(src),sha(obj)); probes+=len(t['axioms']); imports[n]=re.findall(r'^import[ \t]+([\w.]+)[ \t]*$',src.decode(),re.M)
            if n in ('URTNestedHybridFamily','URTSameQRankFamilyJunction'):
                for args in [(s,t,src+b'\n',obj,log),(s,t,src,obj+b'0',log),(s,dict(t,returncode=1),src,obj,log),(s,t,src,obj,log+'sorryAx')]:
                    try: check(*args)
                    except ValueError: controls+=1
                    else: raise ValueError('corruption accepted')
        req(set(ok)=={n.split('/')[-1][:-6] for n in names if n.endswith('.olean')},'object coverage')
        src=z.read(f'{P}{R}/{R}.lean'); log=z.read(P+R+'.log').decode(); req(blob(src)==ss[R]['sha'] and R not in ok,'rank source/object')
        imports[R]=re.findall(r'^import[ \t]+([\w.]+)[ \t]*$',src.decode(),re.M)
        absent=[a['name'] for o in [m['base_module']]+[x['compiled_module'] for x in m['chain']] for a in o['artifacts'] if not any(n.endswith('/'+a['name']) for n in names)]
        return m,st,ss,ok,imports,probes,controls,src,log,absent,sha(raw)
def main(a,b):
    ma,ta,sa,oa,ia,pa,ca,xa,la,aa,ha=load(a,PINS[0]); mb,tb,sb,ob,ib,pb,cb,xb,lb,ab,hb=load(b,PINS[1])
    req({k:v for k,v in ma.items() if k!='stages'}=={k:v for k,v in mb.items() if k!='stages'},'external drift')
    req(sa.keys()==sb.keys() and {k for k in sa if sa[k]!=sb[k]}=={R} and oa==ob and ia==ib and len(ob)==40,'prefix drift')
    req(pa==pb==130 and ca==cb==8,'probe/control counts')
    req('sorryAx' in la and 'sorryAx' not in lb and sb[R]['guard'] in lb,'rank probe regression')
    for n in sb[R]['probes']:
        hits=re.findall(r"^'"+re.escape(n)+r"' depends on axioms: \[([^\n]*)\]",lb,re.M)
        req(len(hits)==1 and set(map(str.strip,hits[0].split(',')))==AX,'rank axiom '+n)
    req(len(re.findall(r': error(?:\([^\n]*?\))?:',lb))==1 and ":198:75: error: unexpected token 'open'; expected 'lemma'" in lb,'parser diagnostic')
    old=b'/-- Same original star statement, consuming the raw rank bridge and\npeer conditional hybrid arithmetic theorem. No original star invocation. -/\nopen Data in\nlemma urt_run131_hybrid_star'
    req(xb.count(old)==1,'parser anchor'); new=old[:2]+old[3:]; y=xb.replace(old,new,1)
    req(blob(y)=='9c7b0d6596b5729eddce5f50aa6325f8e07f8994' and len(xb)-len(y)==1 and y.replace(new,old,1)==xb,'parser edit')
    live=set(); ext=set(); todo=[R]
    while todo:
        n=todo.pop()
        if n in live or n in ext: continue
        if n not in ib: ext.add(n); continue
        live.add(n); todo.extend(ib[n])
    req(live-{R}==set(ob),'prefix closure')
    print(json.dumps(dict(accepted_identical=len(ob),prefix_probes=[pa,pb],negative_controls=ca+cb,rank_standard_axiom_probes=4,rank_exit=tb[R]['returncode'],parser_candidate=blob(y),unverified=sorted(set(sb)-set(ob)),historical_seconds=[round(sum(t[n]['seconds'] for n in ob),2) for t in (ta,tb)],external_frontier=sorted(ext),missing_base_chain_objects=ab,cache_sha=mb['cache_sha'],cache_bytes=mb['cache_bytes'],receipt_hashes=[ha,hb],terminal_accepted=False,new_lean_execution=False),indent=2))
if __name__=='__main__': main(*sys.argv[1:])
