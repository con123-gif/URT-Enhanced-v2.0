#!/usr/bin/env python3
"""RUN126: see 2026-11-29_PAIRED_C_ENTRY_DET_REPAIR.lean for actual RUN125
stage receipts and exact repair. PREPARED; no native replay claimed.
Reuse RUN125 configured runner, keep stages 1 and 2 unchanged, replace
only failed stage 3, preserve all probes and four-root audit."""
from pathlib import Path
import RUN125_EDITOR_PAIRED_C_SCALAR_REPLAY as old

def main():
    q=old.q
    q.req(q.queue.blob(Path(old.__file__))=="f48b5b13ca36b00f69c9528d0f277df612f06473","changed RUN125")
    invoke=q.main
    q.main=lambda: None
    try:
        old.main()
    finally:
        q.main=invoke
    stage=[s for s in q.STAGES if s["module"]=="EditorPairedDeterminantLocalLimit"]
    q.req(len(stage)==1 and stage[0]["sha"]=="0d23bd53f015d4c25a41b0beb9f669420b313de0","wrong stage")
    p=Path(__file__).resolve().parent/"2026-11-29_PAIRED_C_ENTRY_DET_REPAIR.lean"
    q.req(q.queue.blob(p)=="4699ac5ddbfc7bd7ba1c6a5b4e8e19075d72b24e","changed repair")
    stage[0].update(path="specialists/proof_editor/"+p.name,sha="4699ac5ddbfc7bd7ba1c6a5b4e8e19075d72b24e")
    q.__file__=str(Path(__file__).resolve())
    q.main()
if __name__=="__main__":
    main()
