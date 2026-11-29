#!/usr/bin/env python3
"""RUN120: reuse RUN119's accepted rank replay and cache; compile bad-block caller,
scan only new roots. No terminal audit or original-statement replacement claim."""
import hashlib
from pathlib import Path
LANE=Path(__file__).resolve().parent
p=LANE/"RUN119_NATIVE_RANK_REPAIR_REPLAY.py"
raw=p.read_bytes()
assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()=="4a58af8dd22b4cdd5b18781f10af70fdc0148bac"
s=raw.decode()
extra=r'''            bad=out/"Run120BadBlock.lean"
            bad.write_bytes(pin(LANE/"COMPACT_RUN120_BAD_BLOCK_RANK.lean","b118dbecb701a0f11af568d1430d0559fe4cdd93"))
            rec["bad_source_blob"]=blob(bad)
            rec["bad_block_native_verified"]=False
            checkpoint()
            rc=run("bad_block_compile",["lean","--tstack=400000","-R",out,"-o",out/"Run120BadBlock.olean",bad],root,1800,False)
            rec["bad_block_compile_returncode"]=rc
            checkpoint()
            require(rc==0 and "RUN120_BAD_BLOCK_GUARDS_OK" in (out/"bad_block_compile.log").read_text(),"bad-block compile/guard failure")
            rec["bad_block_native_verified"]=True
            checkpoint()
'''
inject = '''import re
anchor2='            engine=pin(HERE.parent/"RHProofTermPrune.lean"'
assert s.count(anchor2)==1
s=s.replace(anchor2,EXTRA+anchor2,1)
s=s.replace("run119.json","run120.json")
a='import Run118Rank\\\\n",1)'
b='import Run118Rank\\\\nimport Run120BadBlock\\\\n",1)'
assert s.count(a)==1
s=s.replace(a,b,1)
s,n=re.subn(r'(?m)^            roots=\\[.*\\]$', '            roots=["run120_bad_block","TwistingData.run120_rank_of_bad_block"]',s)
assert n==1
'''.replace("EXTRA",repr(extra))
anchor='compile(s,str(p),"exec")\n'
assert s.count(anchor)==1
s=s.replace(anchor,inject+anchor,1)
exec(compile(s,str(p),"exec"),globals())
