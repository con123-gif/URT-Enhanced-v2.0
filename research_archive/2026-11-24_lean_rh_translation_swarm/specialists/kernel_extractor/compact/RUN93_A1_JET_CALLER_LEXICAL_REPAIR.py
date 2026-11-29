#!/usr/bin/env python3
"""RUN93 — 29 Nov 2026. Repair actual RUN92 lexical obstruction only.
Compact source 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission c894234c49cf82dac100631755fe71fc01127a7b, ledger
ff05be6e277abc5f9b955c52e1577d8712f0a86e; live spine and all five
URT checkpoints read. Preserve baseline 46167991747 and prior graphs.

Actual run 46215459000, not queue-pick run 46214617002:
compute/rh-compact-a1-jet-caller-transport-20261129/status.json
blob f955acf89e6d2a69b2a6dc3587923c3351fa1b48, receipt
8d6b0d192c1b60e0b62093f136e3ed1578708310. Compiler exit 1,
authenticated Run90Jet.olean SHA256 56b14e1398fb85f5cde20423a792f53d1197ba5d40d13ba043fb38e9182166dc.
Actual log blob 9baa2406116576c38085c0a94a108c00d1920880:
Run92Transport.lean:202:0: error: unterminated comment.
Line 37 in RUN91 prose has slash-minus opening a nested comment.
Independent delimiter scan: opens at 4,37, closes at 67; depth 1 at EOF.
Repair only this prose token; leave EVERY byte after the doc comment
unchanged, including six proof bodies, theorem types, options, axiom and
direct-edge guards. Static checks actually executed in JS: suffix
identical, two balanced delimiters, four malformed controls rejected.
Native replay NOT executed by this run. Retain previous failed artifact.

Dynamic route: authenticated import succeeded, so no cold rebuild;
diagnostic is lexical, so no new mathematical premise or proof
rewrite; resume same paired index graph and bounded scan/prune after
compilation. Alternative broader comment deletion rejected as unnecessary.
No retired mathematics, no general O(N) proof discovery claim.
RESUME HERE: read compute/rh-compact-a1-jet-caller-lexical-repair-20261129/status.json,
outputs/run92_transport.json and actual transport_compile.log, then
caller_graph/caller_masks.json if present. Repair only first actual
diagnostic or propagate accepted index root into A1 join.
HANDOFF TO: integration/theta/audit.
"""
import hashlib
import re
from pathlib import Path
HERE=Path(__file__).resolve().parent

def pin93(path, expected):
    data=path.read_bytes()
    if hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()!=expected:
        raise RuntimeError("RUN93 pin mismatch "+str(path))
    return data

OLD=b"class reps 6/5/69928/-1;"
NEW=b"class reps 6/5/69928 (net negative 1);"
BOUND=b"\nset_option debug.skipKernelTC false"

def repair93(data):
    if data.count(OLD)!=1 or data.count(BOUND)!=1:
        raise RuntimeError("RUN93 exact lexical anchor mismatch")
    result=data.replace(OLD,NEW,1)
    depth=0
    for m in re.finditer(rb"/-|-/",result):
        depth+=1 if m.group()==b"/-" else -1
        if depth<0:
            raise RuntimeError("RUN93 unmatched comment close")
    if depth or data.split(BOUND,1)[1]!=result.split(BOUND,1)[1]:
        raise RuntimeError("RUN93 unbalanced comment or proof drift")
    if result.replace(NEW,OLD,1)!=data:
        raise RuntimeError("RUN93 nonreversible edit")
    return result

candidate=pin93(HERE/"RUN91_A1_JET_CALLER_TRANSPORT.lean","9423d9ce5bbd3d348de051059d33885dd8ac99ff")
repair93(candidate)
for bad in (candidate.replace(OLD,b"x"),candidate+b"\n"+OLD,
            candidate+b"\n/-",candidate+b"\n-/"):
    try:
        repair93(bad)
    except RuntimeError:
        continue
    raise RuntimeError("RUN93 malformed-source control accepted")
print("RUN93 lexical controls 4/4; all proof/guard bytes unchanged",flush=True)
driver=pin93(HERE/"RUN92_A1_JET_CALLER_TRANSPORT_REPLAY.py","b459346574c6c4d71c2a5c27699f7eb71cd9cfa3").decode()
anchor='candidate=pin(HERE/"RUN91_A1_JET_CALLER_TRANSPORT.lean","9423d9ce5bbd3d348de051059d33885dd8ac99ff")'
if driver.count(anchor)!=1:
    raise RuntimeError("RUN93 replay driver anchor drift")
patched=driver.replace(anchor,"candidate=repair93("+anchor.split("=",1)[1]+")",1)
exec(compile(patched,__file__,"exec"),globals())
