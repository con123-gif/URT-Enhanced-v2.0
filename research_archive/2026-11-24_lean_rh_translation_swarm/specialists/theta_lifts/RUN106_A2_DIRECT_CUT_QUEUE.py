#!/usr/bin/env python3
"""RUN106 — exact RUN105 direct-cut replay using pinned RUN103 runner.
28 November 2026. PREPARED, not a Lean result.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Read latest mission/spine/ledger (3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64, 579ecc1cafdb28eae7d1c97565700c571dfa7484),
AGENTS, SWARM, HANDOFF, EXPANSION, continuity and latest peer results.
Actual RUN103 job 46149589337 is running at inspection, with no state
receipt yet. Do NOT cancel or replace that job. RUN105 is a distinct
direct proof-term argument cut, not the RUN103 compatibility adapter.
Its four direct leaf calls remove the rank proof only at that invocation;
the seven caller statements and the GL cardinality bound remain.
Accepted leaf receipt blob 492e6c7c2590f849ba59eae6f11517b646d72f44
was reread, native/graph/prune true, caller/full RH false.
Preserve RUN103 results, RUN93 timeout, original graphs and every
unresolved A/B/C premise. No Main import or cold source rebuild.
The transformed runner requires the strengthened leaf in all seven
new roots; report the original leaf and old adapter masks independently
rather than assume their transitive absence. Standard axioms, exact
types, 14-root strict graph, bounded native scan/prune retained.
Source preflight actually executed in JS against authenticated current
files: 16 exact anchor counts, 32/32 missing/duplicate controls rejected,
7 pairs/14 unique roots. Python self-test and native CI not executed here.
RESUME HERE: read actual RUN103 receipt and then RUN106 receipt at
compute/rh-compact-a2-direct-cut-20261128/outputs/run106.json; inspect
first failure or compare old/adapter/strengthened masks and surviving
rank paths before routing accepted replacements into RUN85. Do not
infer global dependency deletion or RH closure. HANDOFF kernel/integration/audit.
"""
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE / "RUN103_A2_ACCEPTED_CALLER_QUEUE.py"
CANDIDATE = HERE / "RUN105_A2_DIRECT_FREENESS_ARGUMENT_CUT.lean"
BASE_BLOB = "ba352e9c36009b7f6c1813cacf1577d666bcc521"
CANDIDATE_BLOB = "c3200b1a60a3251888e416477558f845b2f7fc2d"
RULES = [
    ("RUN102_A2_ACCEPTED_LEAF_CALLER_TRANSPORT.lean", "RUN105_A2_DIRECT_FREENESS_ARGUMENT_CUT.lean", 1),
    ("c25427b67f11a43fcb427294ea3911f6310a4ac6", "c3200b1a60a3251888e416477558f845b2f7fc2d", 1),
    ("theta84Transport", "theta105(?:Cut|Transport)", 1),
    ("ThetaCallerRun102", "ThetaCallerRun105", 4),
    ("THETA84_", "THETA105_", 2),
    ("Theta103Graph", "Theta106Graph", 1),
    ("theta103_union", "theta106_union", 1),
    ("Theta103ScanPrune", "Theta106ScanPrune", 1),
    ("Theta103Pruned", "Theta106Pruned", 1),
    ("theta103_bootstrap", "theta106_bootstrap", 1),
    ("\"run103.json\"", "\"run106.json\"", 1),
    ("\"ThetaRun82.chosenLevel_free_original\",\"ThetaRun81.matrix_torsion_eq_one\"", "\"ThetaRun82.chosenLevel_free_original\",\"ThetaRun82.chosenLevel_free\",\"ThetaRun81.matrix_torsion_eq_one\"", 1),
    ("masks.get(\"ThetaRun82.chosenLevel_free_original\",0)&(1<<(2*i+1))", "masks.get(\"ThetaRun82.chosenLevel_free\",0)&(1<<(2*i+1))", 1),
    ("    save()\n    require(len(state[\"new_leaf_reachable_in_new_callers\"])==7", "    state[\"adapter_reachable_in_new_callers\"]=[\n        b for i,(a,b) in enumerate(pairs) if masks.get(\"ThetaRun82.chosenLevel_free_original\",0)&(1<<(2*i+1))]\n    save()\n    require(len(state[\"new_leaf_reachable_in_new_callers\"])==7", 1),
    ("    state[\"roots\"]=roots", "    state[\"roots\"]=roots\n    state[\"accepted_leaf_reused\"]=True\n    state[\"candidate_blob\"]=blob(CALLER)\n    state[\"candidate_direct_rank_argument_cut\"]=True", 1),
    ("A2 seven accepted-leaf caller transports", "A2 seven direct-cut callers; original statements retained", 1),
]

def blob(p):
    data = p.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def require(ok, why):
    if not ok:
        raise RuntimeError(why)

def patch(s):
    for a, b, n in RULES:
        require(s.count(a) == n, "changed patch anchor: " + a)
        s = s.replace(a, b)
    return s

def prepare():
    require(blob(BASE) == BASE_BLOB, "changed RUN103 source")
    require(blob(CANDIDATE) == CANDIDATE_BLOB, "changed RUN105 source")
    s = BASE.read_text()
    result = patch(s)
    for a, b, n in RULES:
        for damaged in (s.replace(a, "", 1), s.replace(a, a+a, 1)):
            try:
                patch(damaged)
            except RuntimeError:
                continue
            raise RuntimeError("damaged anchor accepted")
    pairs = re.findall(r"(?m)^  theta105(?:Cut|Transport) \x60+([\w.]+) \x60+([\w.]+)", CANDIDATE.read_text())
    require(len(pairs)==7 and len({n for p in pairs for n in p})==14, "bad direct-cut roster")
    require("ThetaCallerRun102" not in result, "stale adapter module")
    return compile(result, str(BASE), "exec")

def main():
    code = prepare()
    if sys.argv[1:] == ["--self-test"]:
        print("RUN106 source anchors, negative controls and Python syntax checked; no native verification")
        return
    scope = {"__file__":str(BASE), "__name__":"theta106_runner"}
    exec(code, scope)
    scope["main"]()

if __name__ == "__main__":
    main()
