#!/usr/bin/env python3
"""RUN127: preserve accepted stage 1-3, repair only actual fourth-stage alias diagnostic."""
from pathlib import Path
import RUN126_EDITOR_PAIRED_C_ENTRY_REPLAY as old

def main():
    q=old.old.q
    q.req(q.queue.blob(Path(old.__file__))=="f3cc1e59acb39f16380e652880455aecef52b65d","changed RUN126 driver")
    invoke=q.main
    q.main=lambda: None
    try:
        old.main()
    finally:
        q.main=invoke
    stage=[s for s in q.STAGES if s["module"]=="EditorPairedFitLongFormsCaller"]
    q.req(len(stage)==1 and stage[0]["sha"]=="2f21a43f9ae1f07b5fd0a311be5d0225722c50fc","wrong caller stage")
    p=Path(__file__).resolve().parent/"2026-11-29_PAIRED_C_CALLER_ALIAS_REPAIR.lean"
    q.req(q.queue.blob(p)=="fd3d545283ab85e01f9e74dbb7d5473808f87b1e","changed alias repair")
    stage[0].update(path="specialists/proof_editor/"+p.name,sha="fd3d545283ab85e01f9e74dbb7d5473808f87b1e")
    q.__file__=str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
