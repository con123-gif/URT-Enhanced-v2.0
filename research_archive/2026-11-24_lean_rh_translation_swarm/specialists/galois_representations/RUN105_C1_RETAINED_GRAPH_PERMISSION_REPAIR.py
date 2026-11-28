#!/usr/bin/env python3
"""RUN105 — actual C1 normal kernel acceptance; graph-only repair.
28 November 2026. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7, 4cf51182430d4eb527a76c329ef1269d7fe6dc34, 579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, EXPANSION; reuse peer ba03414f permission method
and latest editor direct endpoint route; no duplicate C2 or endpoint job.

ACTUAL run 46155395176 (status b3d05c9b605ce6a54679986c45a5f5889f91ac5d,
receipt 447dfb202116177af689b7197b0f396503d567ea,
log edb84cfdcd6e73c3f059e7cd9158e0ea4ae0197e): C1 compile exit 0,
28.54 s, marker true, 13 authenticated retained modules, all eight axiom
reports exactly propext, Classical.choice, Quot.sound. Repaired candidate
1fb1b9013462ff0a8124f81b16187d8dae5f3d2d; checked olean SHA256
fb6567031c2be88c0b681eb930b140ae1e072023ce34f9a4958078d5c1f6badc.
Finite prime-weighted bound and finite log-tail, fit-budget, late/fused
fit-family declarations now actually checked. Same admissible data, original
row/twist construction, local Selmer and normalization premises retained.
This resolves previous compiler diagnostics, not the primitive C1 foundations.

Aggregate error: permission denied on retained native_graph, after compile.
Reuse original archive SHA, original module/source/pin guards and all five
root checks. Repair only owner execute bit after existing validated_executable
source, compile/link, core comparison and digest checks. Verify unchanged
bytes; no modification to proof, graph or axiom guards. Replay accepted source
rather than trusting prior olean in a different environment. Original failed
receipts retained; C2 permission queue targets distinct six roots.

Actual connector JS: 3 reversible source substitutions and 9 missing,
duplicate or already patched controls rejected. No new native execution in
this session; no rh_scan/prune/reduce/auto/frontier or graph acceptance.
RESUME HERE: inspect compute/rh-compact-c1-retained-graph-permission-20261128/outputs/run93/
run93_receipt.json, graph_permission_audit.json, five_root_comparison.json
on cathedral-research-state. If all accepted, hand actual finite fused
supplier to RUN103/RUN104 integrated proof; otherwise repair first diagnostic.
HANDOFF integration/kernel/audit. Full C1/C3, human assembly and RH OPEN.
"""
import hashlib
import json
import os
from pathlib import Path
import stat

HERE = Path(__file__).resolve().parent
OLD102 = HERE / "RUN102_C1_FINSET_DIAGNOSTIC_REPAIR.py"
OLD93 = HERE / "RUN93_C1_FINITE_NATIVE_REPLAY.py"
GRAPH_ANCHOR = "        stream=out/\"five_roots.jsonl\""
GRAPH_REPLACEMENT = "        authorize_exporter(value/\"earlier/native_exporter\",out)\n        stream=out/\"five_roots.jsonl\""
EDITS = [
    ("        exec(compile(src,str(OLD),'exec'),", "        src=replace_once(src,GRAPH_ANCHOR,GRAPH_REPLACEMENT)\n        exec(compile(src,str(OLD),'exec'),"),
    ("'repair_path':pf.repair_path,'repair_candidate':repair_candidate", "'repair_path':pf.repair_path,'repair_candidate':repair_candidate,'authorize_exporter':authorize_exporter"),
]

def blob(raw):
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def replace_once(s, a, b):
    require(s.count(a)==1 and b not in s, "nonunique permission repair anchor")
    return s.replace(a,b)

def authorize_exporter(directory, out):
    # RUN93 loads the authenticated peer and integration module before this.
    from prepare_native_graph_exporter import validated_executable
    binary, manifest = validated_executable(directory)
    require(binary.is_file() and not binary.is_symlink(), "unsafe exporter")
    before=stat.S_IMODE(binary.stat().st_mode)
    binary.chmod(before | stat.S_IXUSR)
    after=stat.S_IMODE(binary.stat().st_mode)
    with binary.open("rb") as f:
        digest=hashlib.file_digest(f,"sha256").hexdigest()
    require(after==(before | stat.S_IXUSR) and os.access(binary,os.X_OK)
            and digest==manifest["executable_sha256"], "permission or digest mismatch")
    (out/"graph_permission_audit.json").write_text(json.dumps({
        "before":oct(before),"after":oct(after),"sha256":digest,
        "source_and_core_receipts_checked":True},indent=2)+"\n")

def main():
    raw=OLD102.read_bytes()
    driver=OLD93.read_bytes()
    require(blob(raw)=="c6393bbcd7aefae0e167ce041bc4255e87536566" and blob(driver)=="1a673a86f0310b7934fd5fc4afad4611b0891438", "changed immutable driver")
    # Check all exact anchors before replay, including the graph call in RUN93.
    replace_once(driver.decode(),GRAPH_ANCHOR,GRAPH_REPLACEMENT)
    src=raw.decode()
    for a,b in EDITS:
        src=replace_once(src,a,b)
    # __file__ is this adapter so the original RUN102 bootstrap re-enters it.
    exec(compile(src,str(OLD102),"exec"),{
        "__name__":"__main__","__file__":str(Path(__file__).resolve()),
        "GRAPH_ANCHOR":GRAPH_ANCHOR,"GRAPH_REPLACEMENT":GRAPH_REPLACEMENT,
        "authorize_exporter":authorize_exporter})

if __name__=="__main__":
    main()
