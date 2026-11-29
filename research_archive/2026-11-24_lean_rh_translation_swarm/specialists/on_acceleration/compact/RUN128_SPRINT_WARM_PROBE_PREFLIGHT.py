#!/usr/bin/env python3
"""RUN128: authenticate warm probe inputs, NOT a Lean proof or terminal replay.
Artifact 15311857975, run 46265323836; compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Usage: python3 RUN128_SPRINT_WARM_PROBE_PREFLIGHT.py <artifact.zip>
Do not extract or compile the failed nested module. Existing shared runner owns replay.

29 November 2026, actual execution against downloaded artifact:
38 object/source/log triples, 124 axiom probes, 8/8 negative controls rejected.
33 staged modules in source-import closure of the two probe imports,
14 external module names, 709.38 seconds historical compiler time for those
33 modules (NOT measured savings or a new compile). No new Lean execution.
The artifact contains no Lean binary or full native dependency cache.
Do not substitute source-level import closure for kernel declaration closure.

Mission 0ff8999d0e5ed97c446c0e76828f76d4077c9502; manager board
5c0a3d04df12b6f5857909f1339edf286ffc2c9c. All five lightning checkpoints read.
RUN127 invocation daaa6a56a52f1407b0e2f6be0c789c8cf024758e already prepared;
this run supplies its missing byte-level warm-input authentication, not a
new probe variant. Actual tail accepted in 11.94s, nested failed in 12.94s.
Nested log SHA256 6c182851c8e12267e4d36c88c872d2b60ca0dd0c12c0cec8686ac7943dc41163:
composition at line 33, subtype injectivity at 42, Type 0 helper at 44;
all three nested probes include sorryAx. Integration already registered
the same-universe quotient extension repair 1d8555a3b1e60e082d720dcd56a13da2fcc5ef0e.
Its body retains actual Z members, not arbitrary linear combinations;
do not create another variant or queue. The previous rank witness and
same-q normalization remain unchanged. No native result for repair yet.

RESUME HERE: integration run the existing bounded RUN127 invocation only
in the authenticated shared environment after the critical replay or at
its accepted URTLevelDirection stage. Before invoking, check first
LEAN_PATH-resolved URTCommonQSplit.olean and URTLevelDirection.olean
against receipt object SHA256 ab4eb3fc106afce91682329e6fff6b4ea0483e0ec633a52ab2498d2dbf28e54a
and 0e7132d70b1c18aa044e1525afcf46d5e91ec1116970b9961b1ed69f3d0ee695
respectively; on mismatch authenticate fresh actual receipts rather than
mix artifacts. Existing certificate blob 0f3dbec6ed45ef10db70b6bd93b3b5e7fae833c9.
External frontier still requires original compact/toolchain/cache
authentication. If unavailable record no-op; no duplicate cold build.
No local cuts measured and no retirement; frozen RUN109/RUN119 and
human A1-C3 gaps retained. HANDOFF manager/integration/editor.
"""
import hashlib, json, re, sys, zipfile
from pathlib import Path

ZIP_SHA = '99712c65b77c2e4d6ea32a9ef1e750c419fec451160e15b0d2ff46603f488837'
RECEIPT_SHA = '7e53da8d32f689ee789d7c42b5f529d31daa873fb9355c6249d946646f5992bd'
BASE = 'job/outputs/run92/'
AXIOMS = {'propext', 'Classical.choice', 'Quot.sound'}
ROOTS = ['URTCommonQSplit', 'URTLevelDirection']

def req(ok, label):
    if not ok:
        raise ValueError(label)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def blob(b):
    return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()

def accept(stage, step, source, obj, log):
    req(step['returncode']==0 and step['guard_observed'] is True and step['axiom_audit_ok'] is True, 'stage status')
    req(set(step['axioms'])==set(stage['probes']), 'probe coverage')
    req(all(set(a)<=AXIOMS for a in step['axioms'].values()), 'axioms')
    req(blob(source)==stage['sha'], 'source hash')
    req(sha(obj)==step['object_sha256'], 'object hash')
    req(stage['guard'] in log and 'sorryAx' not in log, 'log guard')
    for name, a in step['axioms'].items():
        hits=re.findall(r"^'"+re.escape(name)+r"' depends on axioms: \[([^\n]*)\]",log,re.M)
        req(len(hits)==1 and set(filter(None,map(str.strip,hits[0].split(','))))==set(a), 'log axioms '+name)

def main(path):
    req(sha(Path(path).read_bytes())==ZIP_SHA, 'artifact hash')
    with zipfile.ZipFile(path) as z:
        req(len(z.namelist())==len(set(z.namelist())), 'duplicate archive path')
        b=z.read(BASE+'run92_squared_star_results.json'); req(sha(b)==RECEIPT_SHA,'receipt hash')
        r=json.loads(b); m=r['input_manifest']; steps=r['steps']
        req(m['pin']=='72fead102f663d5c7a407964a13dc0cf9d977207' and m['mathlib']=='56a005855ea17e0b0958f73ec801ae140b0a1679', 'pins')
        req(r['full_RH_replay'] is False and r['human_assembly_verified'] is False and r['all_requested_checks_ok'] is False, 'terminal status')
        req(r['failure']=='first failed phase: URTNestedHybridFamily', 'first failure')
        stages={s['module']:s for s in m['stages']}; ok={}; controls=0; probes=0
        for name, step in steps.items():
            if 'object_sha256' not in step: continue
            src=z.read(f'{BASE}{name}/{name}.lean'); obj=z.read(f'{BASE}{name}/{name}.olean'); log=z.read(BASE+name+'.log').decode()
            stage=stages[name]; accept(stage,step,src,obj,log); probes+=len(step['axioms'])
            ok[name]=re.findall(r'^import\s+(\S+)',src.decode(),re.M)
            if name in ROOTS:
                for args in [(stage,step,src+b'\n',obj,log),(stage,step,src,obj+b'0',log),(stage,dict(step,returncode=1),src,obj,log),(stage,step,src,obj,log+'sorryAx')]:
                    try: accept(*args)
                    except ValueError: controls+=1
                    else: raise ValueError('negative control accepted')
        req(set(ok)=={n.split('/')[-1][:-6] for n in z.namelist() if n.endswith('.olean')}, 'object coverage')
        req(steps['URTNestedHybridFamily']['returncode']==1 and 'URTNestedHybridFamily' not in ok,'failed stage excluded')
        seen=set(); ext=set(); todo=ROOTS[:]
        while todo:
            n=todo.pop()
            if n in seen: continue
            if n not in ok: ext.add(n); continue
            seen.add(n); todo.extend(ok[n])
        req('URTNestedHybridFamily' not in seen,'failed import')
        print(json.dumps(dict(verified_objects=len(ok),axiom_probes=probes,negative_controls_rejected=controls,probe_local_import_closure=sorted(seen),external_import_frontier=sorted(ext),prior_compile_seconds=round(sum(steps[n]['seconds'] for n in seen),2),new_lean_execution=False,terminal_accepted=False),indent=2))

if __name__=='__main__': main(sys.argv[1])
