#!/usr/bin/env python3
"""RUN133 A1 same-workspace marked caller continuation, PREPARED ONLY.
29 November 2026. No dispatch by default, no new mathematical variant.
Credit Alpöge, Sernau, Claude and collaborators.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Live mission blob 654dbeb5090be12628ea1ae8f0af2b27a638f4a5;
board 455578652bc292b8ed757f2fcc06e302ca2f85a2; spine
49e51d47dbbcfb0a9fd415033d3bbc52e4f98a9d; ledger
3ca186f1074d36f3e2f14c47c3ee71f7342c4b55. Read five URT checkpoints.
RUN109 46167991747 directly checked completed/success; current shared
rank-scalar persisted status 404; compute queue 46287290844 in progress.
No duplicate dispatch. No new native Lean process or terminal audit.

Actual blocker: pinned RUN71_A1_CACHED_NATIVE_QUEUE.py blob
befdf596efb250d6ba66b6962dc557d0b764148e sets up Lean/toolchain, root
and imports in tempfile.TemporaryDirectory. On exit they disappear.
Running a standalone RUN131 after RUN130 would not reuse this context.
The child must run INSIDE the existing parent callback, after rc0 and
all three guards, before leaving that workspace. This continuation
adds only that stage; parent pin, guards, scan/prune remain unchanged.
Child gets separate 900s cap, no increase in parent heartbeat/time cap.
This is a proposed integration execution path, not queue registration.

Actual connector source checks: 13/13, including
exact reversal, three negative controls, original scan suffix preserved,
child import and guard; Python runtime and Lean NOT run here.
No global O(N) discovery claim. A1 and independent RH remain OPEN.
RESUME HERE: manager/integration may authorize this single joined
replay in lieu of RUN130 standalone, with original authenticated ZIP
and fresh output. Inspect run126.json parent AND marked flags, exact
object/log hashes and actual axiom log. Run actual terminal consumer
substitution + constructor-inclusive reachability separately; no
retirement solely from these local flags. No edits to canonical spine.
"""
import sys
from pathlib import Path
import RUN130_HECKE_CALLER_PIN_CONTINUATION as parent

LANE = Path(__file__).resolve().parent
PARENT_WRAPPER_BLOB = "d8ee9f90ad2f5707fc1bc09fc507a493e8086e31"
CHILD = "COMPACT_RUN131_SPRINT_MARKED_OPERATOR_CALLER.lean"
CHILD_BLOB = "1161946431b16db8f62cbba7f1e2562d7c4f0e87"
ANCHOR = b'            rec["actual_caller_native_verified"]=True\n            checkpoint()\n'
ADDITION = r'''            require((out/"Run126Caller.olean").is_file(),"RUN133 parent object missing")
            rec["actual_caller_object_sha256"]=digest(out/"Run126Caller.olean")
            marked=out/"Run131MarkedCaller.lean"
            marked_obj=out/"Run131MarkedCaller.olean"
            require(not marked.exists() and not marked_obj.exists(),"RUN133 stale marked module")
            marked.write_bytes(pin(LANE/"COMPACT_RUN131_SPRINT_MARKED_OPERATOR_CALLER.lean","1161946431b16db8f62cbba7f1e2562d7c4f0e87"))
            rec["marked_caller_source_blob"]=blob(marked)
            rec["marked_caller_native_verified"]=False
            checkpoint()
            rc=run("marked_caller_compile",["lean","--tstack=400000","-R",out,"-o",marked_obj,marked],root,900,False)
            rec["marked_caller_compile_returncode"]=rc
            checkpoint()
            log=(out/"marked_caller_compile.log").read_text()
            require(rc==0 and marked_obj.is_file() and "RUN131_MARKED_CALLER_GUARDS_OK" in log,"RUN133 marked caller compile/guard failure")
            rec["marked_caller_object_sha256"]=digest(marked_obj)
            rec["marked_caller_native_verified"]=True
            checkpoint()
'''.encode("ascii")

def inject(raw):
    parent.require(raw.count(ANCHOR) == 1 and ADDITION not in raw,
                   "RUN133 callback anchor drift")
    changed = raw.replace(ANCHOR, ANCHOR + ADDITION, 1)
    parent.require(changed.replace(ANCHOR + ADDITION, ANCHOR, 1) == raw,
                   "RUN133 callback reversal failed")
    return changed

def preflight():
    parent.require(parent.blob(Path(parent.__file__).read_bytes()) == PARENT_WRAPPER_BLOB,
                   "RUN133 wrapper drift")
    parent.preflight()
    child = (LANE / CHILD).read_bytes()
    parent.require(parent.blob(child) == CHILD_BLOB and
                   b"import Run126Caller\n" in child and
                   b'logInfo "RUN131_MARKED_CALLER_GUARDS_OK"' in child,
                   "RUN133 child drift")
    raw = parent.replace_pin((LANE / parent.DRIVER).read_bytes())
    changed = inject(raw)
    for bad in (raw.replace(ANCHOR,b"",1),raw+ANCHOR,changed):
        try:
            inject(bad)
        except RuntimeError:
            pass
        else:
            raise RuntimeError("RUN133 invalid input accepted")
    print("RUN133 prepared callback blob",parent.blob(changed),flush=True)
    return compile(changed,str(LANE / parent.DRIVER),"exec")

def main():
    args = sys.argv[1:]
    if args and args[0] != "--execute":
        raise SystemExit("Read-only preflight by default; manager-authorized --execute only.")
    code = preflight()
    if not args:
        return
    sys.argv = [str(LANE / parent.DRIVER), *args[1:]]
    exec(code, {"__name__":"__main__", "__file__":str(LANE / parent.DRIVER), "__package__":None})

if __name__ == "__main__":
    main()
