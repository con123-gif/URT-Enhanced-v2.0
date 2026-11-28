#!/usr/bin/env python3
"""RUN81: explicit complement and determinant repair of actual RUN79 terminal native failure.
Prepared only. Reuses pinned RUN70/71 pipeline and all eight graph/prune guards.
See RUN81_A1_EXPLICIT_COMPLEMENT.lean for premises, source, actual diagnostics and RESUME HERE.
"""
import hashlib
import sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
THIS=Path(__file__).resolve()
CANDIDATE="b5cef85b8aa3aa4f02fd970a2d3598b0dccf23e9"
OLD="29b7e1d057d721dedf6cde6a7242c2f2b2d5f598"
PINS={
    "RUN71_A1_CACHED_NATIVE_QUEUE.py":"befdf596efb250d6ba66b6962dc557d0b764148e",
    "RUN70_A1_SINGLE_PASS.py":"2babe82e5d67c8f9d0b9b5570e0c8ecfa486c272",
    "RUN65_A1_HEADER_CACHE_REPLAY.py":"a0707b8aa7d62d2966f8b16e20ee43b53dde8c24",
    "RUN81_A1_EXPLICIT_COMPLEMENT.lean":CANDIDATE,
    "RUN59_A1_ELAB_REPAIR.lean":"0b809db534349fdf6b5d179365a6045f28d7dc7c",
}
MARKER=b"set_option pp.fullNames true"
IMPORTS=b"\nimport Lean\nimport New.Columns.LocalStatement\n"

def require(ok,msg):
    if not ok: raise RuntimeError(msg)

def blob(raw):
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()

def validate(old,new):
    require(old.count(MARKER)==new.count(MARKER)==1 and
            old.split(MARKER,1)[1]==new.split(MARKER,1)[1],
            "changed original transport/audit suffix")
    require(new.startswith(b"/- RUN81") and new.count(IMPORTS)==1,
            "changed import roster/comment")
    require([line for line in new.splitlines() if line.startswith(b"import ")]==
            [b"import Lean",b"import New.Columns.LocalStatement"],
            "unexpected import")

def preflight():
    for f,h in PINS.items():
        require(blob((HERE/f).read_bytes())==h,"changed pinned input "+f)
    old=(HERE/"RUN59_A1_ELAB_REPAIR.lean").read_bytes()
    new=(HERE/"RUN81_A1_EXPLICIT_COMPLEMENT.lean").read_bytes()
    validate(old,new)
    variants=(new+MARKER,new.replace(MARKER,b"bad"),
        new.replace(b"A1_RUN57_LEAF_CHECKED",b"A1_RUN57_LEAF_OTHER"),
        new.replace(b"import New.Columns.LocalStatement",b"import New.Main"))
    rejected=0
    for bad in variants:
        try: validate(old,bad)
        except RuntimeError: rejected+=1
    require(rejected==4,"source controls failed")
    require(new.count(b"RUN76_EXACT_TYPE_CHECKED|")==1, "exact type guard absent")
    return new

def main():
    new=preflight()
    if sys.argv[1:]==["--preflight"]:
        print("RUN81 source controls: 4/4 rejected; native verification false")
        return
    if "--compact-root" in sys.argv or "--graph-stage" in sys.argv:
        import RUN70_A1_SINGLE_PASS as single
        import RUN65_A1_HEADER_CACHE_REPLAY as header
        require(single.CANDIDATE==OLD,"unexpected original expected blob")
        single.CANDIDATE=CANDIDATE
        single.THIS=THIS
        original=header.repair
        def repair(raw):
            fixed=original(raw)  # preserve original source guards and negative controls
            require(blob(fixed)==OLD,"original parser-repaired candidate changed")
            validate(fixed,new)
            return new
        header.repair=repair
        single.main()
        return
    import RUN71_A1_CACHED_NATIVE_QUEUE as queue
    require(queue.REPLAY==HERE/"RUN70_A1_SINGLE_PASS.py","unexpected original child")
    # Keep queue.INPUTS unchanged: still authenticates the original RUN70.
    # This adapter independently pins all five inputs in every child process.
    queue.REPLAY=THIS
    queue.main()

if __name__=="__main__":
    main()
