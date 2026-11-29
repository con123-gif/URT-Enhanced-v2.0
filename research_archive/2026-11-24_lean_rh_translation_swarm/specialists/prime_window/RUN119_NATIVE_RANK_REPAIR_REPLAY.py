#!/usr/bin/env python3
"""RUN119: repair RUN118 exact column transport; use accepted RUN117 exact repair and existing authenticated cache.
Compile actual rank caller candidates, check direct dependencies and axioms;
bounded scans are not terminal audits. No original theorem replacement yet.
"""
import hashlib
from pathlib import Path
LANE=Path(__file__).resolve().parent
def gitblob(b):
    return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
p=LANE/"RUN116_UNIT_COLLISION_REPAIR_REPLAY.py"
raw=p.read_bytes()
assert gitblob(raw)=="f43177073aa985b0a311bd5d04aca8e5bad1147d"
s=raw.decode()
a='            src.write_bytes(pin(LANE/"COMPACT_RUN116_UNIT_COLLISION_REPAIR.lean","0e9e95f263b4f7927eb54d2fe874f968aaf9cfb9"))'
b='''            original=pin(LANE/"COMPACT_RUN116_UNIT_COLLISION_REPAIR.lean","0e9e95f263b4f7927eb54d2fe874f968aaf9cfb9")
            anchor="  obtain ⟨U, _, D, _, e, _⟩ := isValuationPair_top.hermite i C".encode()
            require(original.count(anchor)==1,"Hermite anchor drift")
            src.write_bytes(original.replace(anchor,b"  letI : DecidableEq J := Classical.decEq J\\n"+anchor,1))
            require(blob(src)=="5912ed8893106a962306e1b9d5a3e28518f2714b","RUN117 accepted source drift")'''
assert s.count(a)==1
s=s.replace(a,b,1).replace("run116.json","run119.json")
anchor='            engine=pin(HERE.parent/"RHProofTermPrune.lean"'
i=s.index(anchor)
addition='''            rank=out/"Run118Rank.lean"
            rank.write_bytes((LANE/"COMPACT_RUN119_NATIVE_RANK_REPAIR.lean").read_bytes())
            rec["rank_source_blob"]=blob(rank)
            rec["rank_native_verified"]=False
            checkpoint()
            rc=run("rank_compile",["lean","--tstack=400000","-R",out,"-o",out/"Run118Rank.olean",rank],root,1800,False)
            rec["rank_compile_returncode"]=rc
            checkpoint()
            require(rc==0 and "RUN118_NATIVE_RANK_GUARDS_OK" in (out/"rank_compile.log").read_text(),"rank caller compile/guard failure")
            rec["rank_native_verified"]=True
            checkpoint()
'''
s=s[:i]+addition+s[i:]
s=s.replace('import Run115Pairing\\n",1)','import Run115Pairing\\nimport Run118Rank\\n",1)')
s=s.replace('"run115_collision_transport"]','"run115_collision_transport","TwistingData.run118_rank_of_collision","TwistingData.run118_rank_of_split"]')
assert 'import Run118Rank' in s and '"TwistingData.run118_rank_of_split"]' in s
compile(s,str(p),"exec")
exec(compile(s,str(p),"exec"),globals())
