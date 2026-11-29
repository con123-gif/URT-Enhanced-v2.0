#!/usr/bin/env python3
"""RUN122 — extend accepted RUN121 with exact Smith transport and conjugate witness.
Reuse authenticated replay; never treat prepared certificates as PASS.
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
            smith=out/"Run122Smith.lean"
            smith.write_bytes((LANE/"COMPACT_RUN122_SMITH_CONJUGATE.lean").read_bytes())
            rec["smith_source_blob"]=blob(smith)
            rec["smith_native_verified"]=False
            checkpoint()
            rc=run("smith_compile",["lean","--tstack=400000","-R",out,"-o",out/"Run122Smith.olean",smith],root,1800,False)
            rec["smith_compile_returncode"]=rc
            checkpoint()
            require(rc==0 and "RUN122_SMITH_GUARDS_OK" in (out/"smith_compile.log").read_text(),"Smith compile/guard failure")
            rec["smith_native_verified"]=True
            checkpoint()
'''
anchor="\n'''\ninject = "
assert s.count(anchor)==1
s=s.replace(anchor,"\n"+addition+anchor,1)
s=s.replace("run121.json","run122.json")
old='import Run120BadBlock'+chr(92)*4+'n",1)'
new='import Run120BadBlock'+chr(92)*4+'nimport Run122Smith'+chr(92)*4+'n",1)'
assert s.count(old)==1,(old,s[-1500:])
s=s.replace(old,new,1)
old='roots=["run120_bad_block","TwistingData.run120_rank_of_bad_block"]'
new='roots=["run122_index_from_diagonal","TwistingData.run122_rank_of_smith"]'
assert s.count(old)==1
s=s.replace(old,new,1)
exec(compile(s,str(p),"exec"),globals())
