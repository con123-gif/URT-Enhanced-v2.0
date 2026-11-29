import hashlib, json, pathlib, sys, zipfile

def check(x):
    if not x: raise ValueError('candidate precondition failed')
def code_count(s):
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
    return n
p=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=False)
check(hashlib.file_digest(p.open('rb'),'sha256').hexdigest()=='b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68')
base='job/outputs/run92/'
with zipfile.ZipFile(p) as z:
    m=json.loads(z.read(base+'run92_squared_star_results.json'))['input_manifest']
    orig={s['module']:z.read(base+s['module']+'/'+s['module']+'.lean').decode() for s in m['stages']}
def imports(s): return {w for l in s.splitlines() if l.startswith('import ') for w in l.split()[1:]}
def closure(src):
    seen=set(); pending=['Run132SameQTerminal']
    while pending:
        n=pending.pop()
        if n in seen: continue
        seen.add(n); pending.extend(imports(src[n])-seen if n in src else ())
    return seen
old='URTCanonicalHybrid'; users={'URTActualQMargin','URTActualPrimeGauge'}
check(set(k for k,v in orig.items() if old in imports(v))==users)
check(imports(orig[old])=={'URTCanonicalPrimeExponent','URTCommonQSplit','Lean'})
check(all('urt_canonical_exponent_hybrid' not in s for n,s in orig.items() if n!=old))
new=dict(orig); del new[old]
for n in users:
    check(new[n].count('import URTCanonicalHybrid\n')==1 and 'Lean' in imports(new[n]))
    new[n]=new[n].replace('import URTCanonicalHybrid\n','import URTCanonicalPrimeExponent\nimport URTCommonQSplit\n',1)
check(closure(new)==closure(orig)-{old})
check(all(new[n]==orig[n] for n in new if n not in users))
check(all(imports(new[n])==imports(orig[n])-{old}|{'URTCanonicalPrimeExponent','URTCommonQSplit'} for n in users))
check(new['Run132SameQTerminal']==orig['Run132SameQTerminal'])
for n,s in new.items(): (out/(n+'.lean')).write_text(s)
print(json.dumps({'original_modules':len(orig),'candidate_modules':len(new),'original_code':sum(map(code_count,orig.values())),'candidate_code':sum(map(code_count,new.values())),'omitted_code':code_count(orig[old]),'original_closure':len(closure(orig)),'candidate_closure':len(closure(new)),'changed':{n:hashlib.sha256(new[n].encode()).hexdigest() for n in sorted(users)},'terminal_sha256':hashlib.sha256(new['Run132SameQTerminal'].encode()).hexdigest(),'native_replay':False},indent=2))
