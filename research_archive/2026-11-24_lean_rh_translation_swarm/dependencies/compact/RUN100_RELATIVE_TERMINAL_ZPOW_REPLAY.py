#!/usr/bin/env python3
"""RUN100: actual RUN99 compiler errors, corrected exact conductor declaration and signed-power map law. See RUN100_DEP95_ZPOW_REPAIR.lean for premises, receipt and RESUME HERE. PREPARED, not replayed."""
from pathlib import Path
import RUN97_RELATIVE_TERMINAL_REPLAY as old

HERE = Path(__file__).resolve().parent
def main():
    q=old.q
    q.req(q.queue.blob(Path(old.__file__))=="0f20d68cbbf1ed65cdb38c67064a7b8273797c70","changed RUN97")
    old.configure()
    patches={
      "Dep94DirectRelativeChainHeight": ("RUN98_DEP94_CAST_REPAIR.lean","ea604c61e16877a481949cc1605b48e770b1cced"),
      "Dep95RelativeHeightLocalUnit": ("RUN100_DEP95_ZPOW_REPAIR.lean","5686caabcae5eea21e201366462a65a45fd8e75c"),
    }
    seen=set()
    for stage in q.STAGES:
        if stage["module"] not in patches:
            continue
        dst,sha=patches[stage["module"]]
        q.req(q.queue.blob(HERE/dst)==sha,"repair source changed")
        stage.update(path="dependencies/compact/"+dst,sha=sha)
        seen.add(stage["module"])
    q.req(seen==set(patches),"missing repaired stage")
    q.__file__=str(Path(__file__).resolve())
    q.main()
if __name__=="__main__":
    main()
