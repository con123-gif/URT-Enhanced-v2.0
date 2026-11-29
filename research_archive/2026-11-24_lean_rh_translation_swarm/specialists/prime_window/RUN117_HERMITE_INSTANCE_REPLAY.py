#!/usr/bin/env python3
"""RUN117, 29 November 2026. Native repair candidate, not verified.

Actual RUN116 receipt fab48e32c1f78e2b1b6205a7b26259144f35e5ec:
compiler_returncode=1, helpers_native_verified=false.
Actual log blob 028259cfa8a00eb8fe2c9825df91a8d2207848fc:
line 130 U.2 uses inferred Classical.decEq J while synthesis uses
the supplied DecidableEq J. The previous removal of classical alone
did not repair the mismatch. Rectangular subtraction now elaborates;
scaled collision and collision transport each print only standard
axioms. Do not claim the whole module passed.

Dynamic branch: (1) use explicit local instance matching hermite;
(2) reconstruct a unit by transporting its monoid instance; (3) avoid
Hermite via a new minor theorem. Select (1) because it changes only
proof-local synthesis, not the original six theorem signatures.
If it fails, inspect the actual first diagnostic before backtracking.
The Hermite result's unit lives in the classical matrix monoid.
DecidableEq J does not occur in the proposition C=F*A and S*F=1:
the latter uses DecidableEq L, which remains unchanged.
Set letI J explicitly, not classical (which is low priority).
Keep the original five unaffected helper proofs, axiom guard, and
bounded original/candidate scan-prune. No new arithmetic tests:
the obstruction is elaboration, not a new arithmetic estimate.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Mission c894234c49cf82dac100631755fe71fc01127a7b, obligations
ff05be6e277abc5f9b955c52e1577d8712f0a86e and all five URT
checkpoints read. Baseline 46167991747 and joined 46180107827
job conclusions independently checked: success. Original suppliers
and graphs remain; no terminal dependency deletion or new RH proof.
Latest peer head 1a529dc0df25cd5e0b79ea351dd7201853cb322a; no other prime repair identified.

RESUME HERE: inspect run117.json and pairing_compile.log at
compute/rh-compact-prime-hermite-instance-repair-20261129/outputs/ on cathedral-research-state.
If helper guards pass, apply actual card_le_finrank_translatesIn
to the combined frame [Q,det(H)F] in original of_pairing context.
If not, repair the first actual compiler diagnostic.
HANDOFF TO: theta, kernel, integration.
"""
import hashlib
from pathlib import Path
lane = Path(__file__).resolve().parent
def gitblob(b):
    return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
p=lane/"RUN116_UNIT_COLLISION_REPAIR_REPLAY.py"
raw=p.read_bytes()
assert gitblob(raw)=="f43177073aa985b0a311bd5d04aca8e5bad1147d"
s=raw.decode()
a='            src.write_bytes(pin(LANE/"COMPACT_RUN116_UNIT_COLLISION_REPAIR.lean","0e9e95f263b4f7927eb54d2fe874f968aaf9cfb9"))'
b='''            original=pin(LANE/"COMPACT_RUN116_UNIT_COLLISION_REPAIR.lean","0e9e95f263b4f7927eb54d2fe874f968aaf9cfb9")
            anchor=b"  obtain \\xe2\\x9f\\xa8U, _, D, _, e, _\\xe2\\x9f\\xa9 := isValuationPair_top.hermite i C"
            require(original.count(anchor)==1,"Hermite proof anchor drift")
            src.write_bytes(original.replace(anchor,b"  letI : DecidableEq J := Classical.decEq J\\n"+anchor,1))'''
assert s.count(a)==1
s=s.replace(a,b,1).replace("run116.json","run117.json").replace("RUN116 diagnostic repair of six unchanged helper statements","RUN117 explicit classical J instance; six unchanged helper statements")
exec(compile(s,str(p),"exec"),globals())
