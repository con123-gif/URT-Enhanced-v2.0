#!/usr/bin/env python3
"""Theta RUN122, 29 November 2026 — repair joint replay configuration, not mathematics.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
7cf933971cff3eb7d48a6923e7741ccce16db415, live ledger and five URT checkpoints read.
Native baseline 46167991747 all three jobs succeeded.

Actual RUN121 failure: 46226460661, status 9a60f6a6487cc650ab4bef174e0648f6397e1380,
inner 05fa05b8b19afda256098dcdec111e046f78bfa1. Both mass and spread
kernel replay exit 0. First failing stage Run121RawToFits exit 1,
log fe0aa71deb42b66a85fb69571dfe51ec0ff7b403 line 301:19:
rewrite inner_sum fails on dyadSum. Subsequent sorryAx and guard failure
are real rejection; joint seven-root graph never ran.
Identical peer source blob 4521409ef311110e88a12c7b879601cb7e0254fb
passed under RUN125 action 46213521256, actual log
985281fcb8188a08db805e0a43e69d24fed70cad: guard and four standard
axiom reports, including Fits. Peer RUN127 (04579a62) separately joins
B4/A2/relative C; do not duplicate its terminal audit.
The accepted peer runner RUN92 d4d34e0e158cff60a2a109f352920e009afd518b
uses all native lakefile options, pp.fullNames, debug.skipKernelTC=false,
-j 2. RUN121 instead used only --tstack. The native project lakefile
171c6a3a8cf59aaf629a4a2c8b5533ae1e80c611 sets autoImplicit=false,
relaxedAutoImplicit=false, maxSynthPendingDepth=3, pp.unicode.fun=true,
maxHeartbeats=4000000. This is a concrete configuration difference,
not yet a proved explanation of the tactic failure.

Dynamic branch: (1) rederive dyad/packing proof, rejected because exact
same source previously passed; (2) copy peer olean from different
workspace, rejected because of provenance; (3) retain successful theta
mass and spread configuration and match peer options only for the
three joined stages, same authenticated workspace. Choose (3).
No altered mathematical premise, source theorem, graph root, or guard.
Do not suppress the failure or rerun the already accepted mass graph.
Two exact source anchors and four corrupted controls were checked in
connector JS, reversible source transformation. No Lean or native
prune execution in this run. No general O(N) proof discovery.

RESUME HERE: inspect compute/rh-compact-theta-joined-native-options-20261129/
status.json and outputs/mass/run113.json, Run121RawToFits.log and
ThetaRun120JoinedEnough.log, then theta121_delta.json if graph succeeds.
If the first rewrite persists, compare actual successful and failed
elaboration contexts before modifying mathematics. If accepted, send
joined enough and positivity to the terminal integration lane.
HANDOFF integration/positivity/audit. Preserve original graphs and schedule.
"""
from pathlib import Path
import RUN121_JOINED_ENOUGH_REPLAY as joined

HERE = Path(__file__).resolve().parent
OLD = 'run(module,["lean","--tstack=400000","-R",out,"-o",obj,dst],3600)'
NEW = 'run(module,["lean",*peer_opts,"-R",out,"-o",obj,dst],3600)'
ANCHOR = "        for rel,pin,module,guard,probes in stages:"
OPTIONS = ["--tstack=400000", "-DautoImplicit=false",
           "-DrelaxedAutoImplicit=false", "-DmaxSynthPendingDepth=3",
           "-Dpp.unicode.fun=true", "-DmaxHeartbeats=4000000",
           "-Dpp.fullNames=true", "-Ddebug.skipKernelTC=false", "-j", "2"]
PREFIX = ('        require(blob(root/"lakefile.toml")=='
          '"171c6a3a8cf59aaf629a4a2c8b5533ae1e80c611",'
          '"changed accepted project options")\n'
          '        peer_opts='+repr(OPTIONS)+'\n'
          '        state["joined_native_options"]=peer_opts\n'
          '        save()\n')

def fix(s):
    for a,b in [(OLD,NEW),(ANCHOR,PREFIX+ANCHOR)]:
        joined.base.require(s.count(a)==1,"RUN122 changed option anchor "+a)
        s=s.replace(a,b,1)
    return s

def main():
    joined.base.require(joined.base.parent.blob(Path(joined.__file__))==
        "bf3fa9a7ead9c1f5b61de931d7695525de7923b9","changed RUN121 driver")
    candidates=[e for e in joined.EDITS if OLD in e[1]]
    joined.base.require(len(candidates)==1,"missing or duplicate stage edit")
    e=candidates[0]
    raw=e[1]
    result=fix(raw)
    joined.base.require(result.replace(NEW,OLD,1).replace(PREFIX,"",1)==raw,
                        "RUN122 nonreversible option change")
    for a in (OLD,ANCHOR):
        for bad in (raw.replace(a,"",1),raw.replace(a,a+a,1)):
            try:
                fix(bad)
            except RuntimeError:
                continue
            raise RuntimeError("RUN122 damaged control accepted")
    e[1]=result
    joined.__file__=str(Path(__file__).resolve())
    joined.main()

if __name__=="__main__":
    main()
