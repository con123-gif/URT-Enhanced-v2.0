#!/usr/bin/env python3
"""RUN126 actual marked Hecke caller, prepared. Reuse RUN121 cache, not Smith timeout.
Do not call result PASS until the three declarations and exact guards compile.
"""
import hashlib
from pathlib import Path
LANE=Path(__file__).resolve().parent
p=LANE/"RUN121_BAD_BLOCK_REPAIR_REPLAY.py"
raw=p.read_bytes()
def gb(b): return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
s=raw.decode()
assert 'bad_block_native_verified' in s and 'run121.json' in s
addition=r'''            require(blob(bad)=="b6c67578c55d0c74d36f3c794fd8c70d94d942cc","RUN121 accepted source drift")
            caller=out/"Run126Caller.lean"
            caller.write_bytes(pin(LANE/"COMPACT_RUN126_ACTUAL_HECKE_CALLER.lean","b1c2daaf171c10479bd9df41a3dfccaf32a7913b"))
            rec["actual_caller_source_blob"]=blob(caller)
            rec["actual_caller_native_verified"]=False
            checkpoint()
            rc=run("actual_caller_compile",["lean","--tstack=400000","-R",out,"-o",out/"Run126Caller.olean",caller],root,900,False)
            rec["actual_caller_compile_returncode"]=rc
            checkpoint()
            log=(out/"actual_caller_compile.log").read_text()
            require(rc==0 and all(m in log for m in ("RUN126_INDEX_WITNESS_DONE","RUN126_PAIRING_DONE","RUN126_ACTUAL_CALLER_GUARDS_OK")),"actual caller compile/guard failure")
            rec["actual_caller_native_verified"]=True
            checkpoint()
'''
anchor="\n'''\ninject = "
assert s.count(anchor)==1
s=s.replace(anchor,"\n"+addition+anchor,1)
s=s.replace("run121.json","run126.json")
old='import Run120BadBlock'+chr(92)*4+'n",1)'
new='import Run120BadBlock'+chr(92)*4+'nimport Run126Caller'+chr(92)*4+'n",1)'
assert s.count(old)==1,(old,s[-1500:])
s=s.replace(old,new,1)
old='roots=["run120_bad_block","TwistingData.run120_rank_of_bad_block"]'
new='roots=["run126_index_witness","TwistingData.run126_of_pairing_nonzero","TwistingData.run126_hasType_twisted_hecke"]'
assert s.count(old)==1
s=s.replace(old,new,1)
exec(compile(s,str(p),"exec"),globals())
