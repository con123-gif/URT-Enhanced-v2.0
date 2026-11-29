#!/usr/bin/env python3
"""Targeted continuation of RUN132 after actual 10:14:55 UTC failure.
PREPARED; no new mathematical premise or native verification claimed.
Reuse the bounded replay and peer RUN128 fixed-instance repair; preserve all
terminal checks and frozen parents. Actual failed run 46250348943.
Credit Alpoge, Sernau and collaborators. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
"""
from pathlib import Path
import RUN132_BOUNDED_LEVEL_REPAIR as bounded

HERE = Path(__file__).resolve().parent
q = bounded.q
PEER = HERE.parent / "structure/2026-11-29_RUN128_SPRINT_LEVEL_INSTANCE_HEADER_REPAIR.lean"
INSERT = "    letI : IsSplitLevel D.nonInducedPlaces D.N := D.isSplitLevel_nonInducedPlaces;\n"
ANCHOR = "    (hφ : φ ∈ D.integralRamified) :\n"
IMPORT = "\nimport URTLevelScalarNormRepair"

def configure():
    q.req(q.queue.blob(Path(bounded.__file__)) == "be4abad7577eae307deab2077ddc44557efb17bb", "bounded driver drift")
    q.req(q.queue.blob(PEER) == "23f6e6f65ab40c4301c06da56fff11d32e4bce9d", "peer source drift")
    bounded.configure()
    matches = [i for i,s in enumerate(q.STAGES) if s["module"] == "URTLevelDirection"]
    q.req(len(matches) == 1, "unexpected level stage count")
    i = matches[0]
    stage = q.STAGES[i]
    dst = HERE.parent / stage["path"]
    q.req(q.queue.blob(dst) == "d20f7abd289124d4196f3f248601089175c7b072", "failed stage drift")
    old = dst.read_text()
    peer = PEER.read_text()
    q.req(peer.count(INSERT) == 1 and INSERT not in old, "instance insertion not unique")
    q.req(peer[peer.index(IMPORT):].replace(INSERT, "", 1) == old[old.index(IMPORT):], "peer differs beyond fixed instance")
    q.req(old.count(ANCHOR) == 2, "theorem anchor drift")
    repaired = old.replace(ANCHOR, ANCHOR + INSERT, 1)
    q.req(repaired.replace(INSERT, "", 1) == old, "nonlocal source change")
    q.req(bounded.guard_tail(repaired) == bounded.guard_tail(old), "guard drift")
    q.req(stage["guard"] == "LEVEL_DIRECTION_GUARDS_OK" and stage["probes"] == ["Data.audit_level_scaled_fourier","Data.audit_level_scaled_gauge"], "probe drift")
    dst.write_text(repaired, encoding="utf-8")
    q.STAGES[i] = dict(stage, sha=q.queue.blob(dst))
    q.__file__ = str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__ == "__main__":
    main()
