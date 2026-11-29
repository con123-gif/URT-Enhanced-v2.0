#!/usr/bin/env python3
"""RUN115 cache-backed helper replay; no original-statement or terminal closure claim.
Reuse authenticated RUN71 setup. Preserve actual compiler diagnostic, axiom guards,
bounded scan of actual original of_pairing and new helpers. No cold source build.
"""
import hashlib
from pathlib import Path
LANE=Path(__file__).resolve().parent
BASE=LANE.parent/"kernel_extractor"/"compact"/"RUN71_A1_CACHED_NATIVE_QUEUE.py"
def pin(p,h):
    d=p.read_bytes()
    if hashlib.sha1(b"blob "+str(len(d)).encode()+b"\0"+d).hexdigest()!=h:
        raise RuntimeError("changed input "+str(p))
    return d
base=pin(BASE,"befdf596efb250d6ba66b6962dc557d0b764148e").decode()
base=base.replace("HERE = Path(__file__).resolve().parent","HERE = BASE.parent",1)
a='            leaf_out=out/"a1"\n'
b='    except Exception as e:\n'
if base.count(a)!=1 or base.count(b)!=1 or base.index(a)>=base.index(b):
    raise RuntimeError("changed replay anchors")
body=r'''            state["scope"]="RUN116 diagnostic repair of six unchanged helper statements"
            require(blob(root/"src/New/TwistedHecke/ElementaryDivisors.lean")=="1373fd6d510b5df87bfde3b6a0d7bdce4c7ee307","original source changed")
            require(subprocess.check_output(["git","rev-parse","HEAD"],cwd=root/".lake/packages/mathlib",text=True).strip()==MATHLIB,"wrong Mathlib checkout")
            run("restore_original_cache",["tar","--zstd","-xf",receipt/ARCHIVE,"-C",root],root,900)
            require((lib/"New/TwistedHecke/ElementaryDivisors.olean").is_file(),"cached original Hecke module missing")
            src=out/"Run115Pairing.lean"; obj=out/"Run115Pairing.olean"
            require(not src.exists() and not obj.exists(),"stale module")
            src.write_bytes(pin(LANE/"COMPACT_RUN116_UNIT_COLLISION_REPAIR.lean","0e9e95f263b4f7927eb54d2fe874f968aaf9cfb9"))
            rec={"source_blob":blob(src),"helpers_native_verified":False,"original_of_pairing_replaced":False,"terminal_audit":False}
            def checkpoint():
                (out/"run116.json").write_text(json.dumps(rec,indent=2)+"\n")
            checkpoint()
            rc=run("pairing_compile",["lake","env","lean","--tstack=400000","-R",out,"-o",obj,src],root,1800,False)
            rec["compiler_returncode"]=rc;checkpoint()
            require(rc==0 and obj.is_file() and "RUN115_SIX_HELPER_AXIOM_GUARDS_OK" in (out/"pairing_compile.log").read_text(),"helper compile/guard failure")
            rec["helpers_native_verified"]=True;rec["object_sha256"]=digest(obj);checkpoint()
            state["native_verified"]=True;save()
            setup=subprocess.check_output(["lake","env","python3","-c","import os,json; print(json.dumps({k:os.environ[k] for k in ['LEAN_PATH','LEAN_SRC_PATH','LEAN_SYSROOT','LD_LIBRARY_PATH','PATH'] if k in os.environ}))"],cwd=root,env=env,text=True,timeout=300)
            env.update(json.loads(setup.strip().splitlines()[-1]))
            env["LEAN_PATH"]=str(out)+os.pathsep+env["LEAN_PATH"]
            engine=pin(HERE.parent/"RHProofTermPrune.lean","f6d3e7f6047a7895ecf183be3fb54c203f4fc46a").decode()
            require(engine.count("import Lean\n")==1,"engine import drift")
            scan=out/"PairingScanPrune.lean"
            roots=["TwistingData.of_pairing","run115_hermite_split","run115_scaled_collision","run115_collision_transport"]
            scan.write_text(engine.replace("import Lean\n","import Lean\nimport Run115Pairing\n",1)+"\n"+"\n".join("rh_scan "+n+" limit 2000\nrh_prune "+n+" as Run115Pruned"+str(i) for i,n in enumerate(roots))+"\n")
            rc=run("pairing_scan_prune",["lean","--tstack=400000",scan],root,1800,False)
            rec["bounded_scan_prune_returncode"]=rc;checkpoint()
            require(rc==0,"scan/prune incomplete; preserve helper result")
            state["bounded_scan_prune_verified"]=True;save()
'''
exec(compile(base[:base.index(a)]+body+base[base.index(b):],__file__,"exec"),globals())
