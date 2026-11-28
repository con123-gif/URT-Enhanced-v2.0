#!/usr/bin/env python3
"""RUN104: accept RUN101 receipts and queue RUN102's distinct six-root replay.

28 Nov 2026. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, EXPANSION and current peer commit list
(including 195aa6bb rowwise covolume and 30be9799 terminal reflection).
No new endpoint or B2 claim.

ACTUAL native evidence: run 46144613635, state commit
dbcaa6459b34924b10c5af7dc64efbfa2af49efa. Status blob 6fc928a0b3f00d702fe1d4b52eb858ffbcedc4a3.
Budget receipt cf208f092205206b24a94885044d9bcd671cf9f6:
three new declarations compile exit 0 (13.96 s), five-root graph
45,026 nodes, 1,042,574 edges, missing=0, six guards true.
FixedLines receipt 23d3e5bd809305d812da6fe3ea6e986bb3acf5b8:
exact original statement marker, compile exit 0 (11.65 s), two-root
graph 75,204 nodes, 2,052,429 edges, missing=0, five guards true.
Only standard axioms reported. Old bottom absent from new caller.
Both receipts separately all_requested_checks_ok=true; no RH replay.
The retained t=floor(2k/3)+1 argument therefore has actual native
acceptance under the original premises, with original b^(6k) bound.
The sharper rank-budget proof is also accepted independently.

NEXT: RUN102 has the exact same multiline run_cmd layout risk as
the actual failed RUN93; proactively apply the accepted RUN95 layout
pattern to all three calls, preserving all tokens, source and premises.
JS source check actually executed: three matches, exact reversal.
No new Lean execution in this preparation. Native proof-term transport
and six-root original/reduced graph remain pending.

Reuse four authenticated .olean objects and the prior receipt from
the immutable state snapshot. The previous full graph is archived
in artifact 15264231277; its 145,390,020-byte digest is recorded
both in the accepted receipt and in the state manifest. This job
cross-checks those archived digests, not the old graph bytes; it
does not claim to re-audit the old graph. The untouched RUN103
retained-workspace mode still requires actual old graph bytes.
The registered shared runner lacks an exposed retained source
workspace and does not receive an Actions token. Use the existing
pinned bootstrap for ONE new target Moments, not another RUN101
budget or FixedLines proof build/replay. If an authenticated retained
workspace is available, pass --compact-root and --lean-bin instead.
No Main import. Preserve all previous graphs and source pins.

RESUME HERE: inspect outputs/multiplace/run103_multiplace_receipt.json
from rh-compact-b3-exact-multiplace-20261128; require three marker
checks, six standard axiom reports and complete old/new graph guards.
Repair first actual diagnostic if any. HANDOFF integration/audit/kernel.
RH OPEN.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

import RUN103_MULTIPLACE_ACCEPTED_REPLAY as previous
r = previous.r
native = previous.native
HERE = Path(__file__).resolve().parent
STATE = "dbcaa6459b34924b10c5af7dc64efbfa2af49efa"
PREFIX = "compute/rh-compact-b3-budget-fixedlines-20261128/"
BASE = "https://raw.githubusercontent.com/con123-gif/URT-Enhanced-v2.0/" + STATE + "/" + PREFIX
STATUS_BLOB = "6fc928a0b3f00d702fe1d4b52eb858ffbcedc4a3"
FIXED_RECEIPT_BLOB = "23d3e5bd809305d812da6fe3ea6e986bb3acf5b8"
BUDGET_RECEIPT_BLOB = "cf208f092205206b24a94885044d9bcd671cf9f6"
GRAPH_HASH = "4f838a261036ee41caaef03a2d6aa5503b1718bdc2f8d6be44018ee9aa282477"
DRIVER_BLOB = "12dd312cb21d3f818875fa4c39ec69e31a083ad0"

def replace_once(s, old, new):
    native.require(s.count(old) == 1, "Unexpected driver anchor: " + old)
    return s.replace(old, new, 1)

def layout():
    src = previous.SOURCE.read_bytes()
    native.require(native.git_blob(src) == previous.BLOB, "Changed RUN102 source")
    s = src.decode()
    pat = re.compile(r"^run_cmd (run102Transport[^\n]*(?:\n  [^\n]+)+)", re.M)
    blocks = pat.findall(s)
    native.require(len(blocks) == 3, "Expected three applications")
    fixed = pat.sub(lambda m: "run_cmd do\n  " + " ".join(m[1].split()), s)
    undo = iter(blocks)
    restored, count = re.subn(r"^run_cmd do\n  run102Transport[^\n]+",
                              lambda m: "run_cmd " + next(undo), fixed, flags=re.M)
    native.require(count == 3 and restored == s, "Non-layout source change")
    return fixed

def fetch(rel, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["curl", "--fail", "--location", "--retry", "3", "--max-time", "300",
                    "-o", str(dest), BASE + rel], check=True, timeout=330)

def accepted(out):
    dest = out / "accepted"
    dest.mkdir(exist_ok=True)
    status = dest / "status.json"
    fetch("status.json", status)
    native.require(native.git_blob(status.read_bytes()) == STATUS_BLOB, "Wrong state status")
    j = json.loads(status.read_text())
    native.require(j["status"] == "pass" and j["returncode"] == 0
                   and j["run_url"].endswith("/46144613635"), "Wrong prior native run")
    entries = {x["path"]: x for x in j["outputs_committed"]}
    graph = {x["path"]: x for x in j["outputs_artifact_only"]}["fixedlines/roots.jsonl"]
    native.require(graph["sha256"] == GRAPH_HASH and graph["bytes"] == 145390020,
                   "Wrong archived graph manifest")
    names = ["fixedlines/run101_fixedlines_receipt.json", "run101_budget_receipt.json"]
    names += [n + ".olean" for n in [*previous.ACCEPTED, "RHRun101Fixed"]]
    for name in names:
        p = dest / name
        fetch("outputs/" + name, p)
        native.require(p.stat().st_size == entries[name]["bytes"] and
                       previous.sha(p) == entries[name]["sha256"], "Archive hash mismatch: " + name)
    rp = dest / names[0]
    bp = dest / names[1]
    native.require(native.git_blob(rp.read_bytes()) == FIXED_RECEIPT_BLOB and
                   native.git_blob(bp.read_bytes()) == BUDGET_RECEIPT_BLOB, "Wrong accepted receipts")
    f,b = json.loads(rp.read_text()),json.loads(bp.read_text())
    for x in (f,b):
        native.require(x["all_requested_checks_ok"] is True and x["new_Lean_execution"] is True
                       and x["full_RH_replay"] is False and x["graph_summary"]["missing"] == 0
                       and all(x["reachability_guards"].values()), "Prior scope not accepted")
    native.require(f["graph_sha256"] == graph["sha256"], "Receipt/manifest graph mismatch")
    native.dump(out / "run104_archive_provenance.json",
        {"state":STATE,"status_blob":STATUS_BLOB,"fixed_receipt":FIXED_RECEIPT_BLOB,
         "budget_receipt":BUDGET_RECEIPT_BLOB,"accepted_objects":{n:entries[n] for n in names},
         "archived_graph_sha256":GRAPH_HASH,"old_graph_bytes_rehashed":False,
         "old_graph_artifact_id":15264231277,"full_RH_replay":False})
    return dest

def driver(out):
    # Keep original RUN103 immutable. Derive a new driver by exactly two
    # explicit changes: layout-aware preflight and archived manifest mode.
    raw = Path(previous.__file__).read_bytes()
    native.require(native.git_blob(raw) == DRIVER_BLOB, "Changed RUN103 driver")
    text = raw.decode()
    text = replace_once(text, 's.count("run_cmd run102Transport")',
                        's.count("run_cmd do\\n  run102Transport")')
    text = replace_once(text,
        'native.require(sha(accepted/"fixedlines"/"roots.jsonl")==prior["graph_sha256"],"FixedLines graph hash mismatch")',
        'native.require(prior["graph_sha256"] == ARCHIVED_GRAPH_HASH,"Archived FixedLines graph digest mismatch")')
    candidate = out / "RUN104_LAYOUT_FIXED.lean"
    candidate.write_text(layout())
    derived = out / "RUN104_DERIVED_DRIVER.py"
    derived.write_text(text)
    scope = {"__name__":"run104_derived_driver","__file__":str(Path(previous.__file__)),
             "ARCHIVED_GRAPH_HASH":GRAPH_HASH}
    exec(compile(text, str(derived), "exec"), scope)
    scope["SOURCE"] = candidate
    scope["BLOB"] = native.git_blob(candidate.read_bytes())
    scope["preflight"]()
    return scope

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("--compact-root",type=Path)
    p.add_argument("--lean-bin",type=Path)
    p.add_argument("--preflight",action="store_true")
    a = p.parse_args()
    out = a.out.resolve()
    out.mkdir(parents=True,exist_ok=True)
    scope = driver(out)
    if a.preflight:
        print("RUN104 source layout and derived driver preflight only")
        return
    prior = accepted(out)
    base = native.step
    def follow(root, lean_bin):
        argv = sys.argv[:]
        try:
            sys.argv = [str(previous.__file__), "--compact-root", str(root),
                        "--lean-bin", str(lean_bin), "--accepted-dir", str(prior),
                        "--out", str(out/"multiplace")]
            scope["main"]()
        finally:
            sys.argv = argv
    if a.compact_root:
        native.require(a.lean_bin is not None, "Supply authenticated Lean bin")
        follow(a.compact_root.resolve(),a.lean_bin.resolve())
        return
    # Shared bootstrap, only new target; accepted theorem objects are not rebuilt.
    native.PEERS = {}
    native.SOURCES = previous.SOURCES
    native.ORIGINALS = previous.OLD
    def step(argv,cwd,env,log,seconds):
        argv = list(argv)
        leaf = Path(str(argv[-1]))
        if argv == ["lake","build","+New.Filling.BlockBound:olean"]:
            argv = ["lake","build","+New.Filling.Moments:olean"]
            seconds = 6600  # previous source-build timeout was 2700 s
        if leaf.name == "original_callers.lean":
            leaf.write_text("import New.Filling.Moments\n" +
                            "\n".join("#print axioms "+n for n in previous.OLD)+"\n")
        if leaf.name == "missing_projector_guard.lean":
            lean = shutil.which("lean",path=env["PATH"])
            native.require(lean is not None,"Missing pinned Lean binary")
            follow(cwd,Path(lean).parent)
        return base(argv,cwd,env,log,seconds)
    old = sys.argv[:]
    native.step = step
    try:
        sys.argv = [str(__file__),"--out",str(out)]
        native.main()
        result=json.loads((out/"multiplace/run103_multiplace_receipt.json").read_text())
        native.require(result["all_requested_checks_ok"] is True,"New six-root replay incomplete")
    finally:
        native.step=base
        sys.argv=old

if __name__=="__main__":
    main()
