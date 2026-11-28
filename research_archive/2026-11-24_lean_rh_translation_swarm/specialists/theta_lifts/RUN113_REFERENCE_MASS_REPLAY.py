#!/usr/bin/env python3
"""Theta RUN113: independently replay factored reference mass and actual caller.
28 Nov 2026. PREPARED, not a native result. Credit Alpoge, Sernau, Claude
and collaborators. Compact 72fead102f663d5c7a407964a13dc0cf9d977207.
Mission c894234c, spine 9740bf58, ledger ff05be6e and five URT checkpoints
99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c read. Native endpoint receipt
a8b088f0 and accepted theta leaf 492e6c7c reread. Latest integration
7d8b9f8c: terminal joined audit accepted; independent A/B/C human work open.

Dynamic search: branch 1 weighted trace RUN113 (integration) is awaiting
repair and is not duplicated. Branch 2 direct use of native equality at
W_m is already proved, so use it to discharge the conditional rank premise
locally; then both branches share the same factored mass theorem. Branch 3
retaining the original un-factored mass proof is a fallback only; using it
would not test the new supplier. Recompute after inspecting cache manifests:
the original A1/A2 cache build target is LocalStatement, not RowDimension;
do not assume that it contains the latter. Require the actual RowDimension
object in a retained authenticated extended workspace. No new cold build.
The exact old theorem statement is restored without waiting for weighted
trace repair. If the common supplier passes, the new one-sided rank proof
can replace the equality later without replaying the arithmetic derivation.
This is an integration/replay step, not new unconditional RH mathematics.

Actual checks here: 4 unique source anchors, 8 missing/duplicated anchor
controls rejected in JS; RUN112 prefix retained exactly. Local lean/lake
not installed; GitHub DNS unavailable in local shell. RUN106/RUN107 state
receipts returned 404. No native execution or scan/prune result this run.
The verified native endpoint and all original/pending graphs retained.
RESUME HERE: in the shared authenticated extended compact cache run
  python3 RUN113_REFERENCE_MASS_REPLAY.py --compact-root /path/grh-compact \
    --leaf-object /path/ThetaLeafRun92.olean --out /fresh/theta113
Read first compiler diagnostic or exact graph masks. Do not infer global
deletion from direct guards. HANDOFF integration/kernel/audit.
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

HERE = Path(__file__).resolve().parent
SWARM = HERE.parents[1]
KERNEL = SWARM / "specialists/kernel_extractor"
SOURCE = HERE / "RUN112_COMMON_REFERENCE_MASS_FACTOR.lean"
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
MATHLIB = "56a005855ea17e0b0958f73ec801ae140b0a1679"
LEAF_SHA = "09cfb2c1db343b5f6d5369927ac018c5745e9141b0e5266ae2144937c7fc15ce"
ROOTS = ["Data.finrank_rows_le_mass", "Data.theta_mass_native_bridge_run113",
         "Data.theta_reference_mass_bound_run112",
         "Data.finrank_rows_le_mass_reference_theta112"]
WATCH = ROOTS + ["Data.classAut_eq_bot_of_le_chosenLevel",
                 "ThetaRun82.chosenLevel_free",
                 "ThetaRun82.chosenLevel_free_original",
                 "Data.finrank_rows_eq_finrank_goodForms",
                 "Data.trace_heckeOnGood_eq", "classAut_eq_bot"]

BRIDGE = r"""
lemma Data.theta_mass_native_bridge_run113 {P} (D : Data P) :
    D.rowDim ≤ Nat.card D.G * D.filling.besselDegree * mass D.E D.r := by
  apply D.finrank_rows_le_mass_reference_theta112
  exact le_of_eq (D.finrank_rows_eq_finrank_goodForms D.thetaRefRun112)

open Lean in
run_cmd do
  let a ← getConstInfo ``Data.finrank_rows_le_mass
  let b ← getConstInfo ``Data.theta_mass_native_bridge_run113
  let same ← Elab.Command.liftTermElabM do Meta.isDefEq a.type b.type
  unless same && a.levelParams == b.levelParams do
    throwError "THETA113 changed full mass statement"
  let some v := b.value? (allowOpaque := true) | throwError "missing proof"
  let ds := v.getUsedConstants
  unless ds.contains ``Data.finrank_rows_le_mass_reference_theta112 &&
      ds.contains ``Data.finrank_rows_eq_finrank_goodForms &&
      !ds.contains ``Data.finrank_rows_le_mass do
    throwError "THETA113 direct supplier guard failed"
  unless (← collectAxioms ``Data.theta_mass_native_bridge_run113).all
      (fun x => #[``propext,``Classical.choice,``Quot.sound].contains x) do
    throwError "THETA113 unexpected axiom"
  logInfo "THETA113_EXACT_MASS_BRIDGE_OK"

#print axioms Data.finrank_rows_le_mass
#print axioms Data.theta_mass_native_bridge_run113
"""

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def blob(p):
    raw = p.read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()

def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def candidate():
    require(blob(SOURCE) == "a921950fde70b350c6897fcac6aa0738bde5fd18",
            "changed RUN112 source")
    s = SOURCE.read_text()
    for a in ("lemma Data.theta_reference_mass_bound_run112 :",
              "lemma Data.finrank_rows_le_mass_reference_theta112"):
        require(s.count(a) == 1, "changed source anchor")
        for bad in (s.replace(a, "", 1), s.replace(a, a+a, 1)):
            require(bad.count(a) != 1, "negative source control failed")
    require("Data.theta_mass_native_bridge_run113" not in s, "duplicate bridge")
    return s + "\n" + BRIDGE

def main():
    if sys.argv[1:] == ["--self-test"]:
        candidate()
        print("Exact source and four negative controls checked; no Lean execution")
        return
    ap = argparse.ArgumentParser()
    ap.add_argument("--compact-root", type=Path, required=True)
    ap.add_argument("--leaf-object", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    root, out = args.compact_root.resolve(), args.out.resolve()
    require(root.name == "grh-compact" and root.parent not in out.parents
            and root.parent != out and not out.exists(), "fresh external output required")
    out.mkdir(parents=True)
    state = {"scope":"reference mass and native equality bridge", "kernel":False,
             "graph":False, "prune":False, "terminal_audit":False,
             "full_RH_replay":False, "steps":{}}
    def save():
        (out/"run113.json").write_text(json.dumps(state, indent=2)+"\n")
    env = os.environ.copy()
    env.update(LEAN_NUM_THREADS="2", LEAN_ABORT_ON_PANIC="1")
    def run(label, argv, seconds):
        log = out/(label+".log")
        with log.open("w") as f:
            try:
                rc = subprocess.run(list(map(str,argv)), cwd=root, env=env,
                    stdout=f, stderr=subprocess.STDOUT, timeout=seconds).returncode
            except subprocess.TimeoutExpired:
                rc = 124
        state["steps"][label] = {"returncode":rc, "log_sha256":sha(log)}
        save()
        require(rc == 0, "first failed phase: "+label)
    def capture(argv, cwd):
        return subprocess.check_output(argv, cwd=cwd, env=env, text=True,
                                       timeout=300).strip()
    save()
    try:
        for p,h in {
            KERNEL/"RUN26_COMPACT_GRAPH.py":"775182e659d05a0b179813cc3063725df59e17bb",
            KERNEL/"RHProofTermPrune.lean":"f6d3e7f6047a7895ecf183be3fb54c203f4fc46a",
            SWARM/"integration/audit_active_b2_graph.py":"ccb8c306cdffc72464b0f01e70577b1811b6ffe0",
            root/"src/New/Filling/RowDimension.lean":"5f8292b806de0cc8a11c560b573efb6ec7fe7316",
            root/"src/New/Trace/GoodFormTransfer.lean":"464999652ab3053d94e62b0da003053ed5820d41",
        }.items():
            require(blob(p)==h, "changed input "+str(p))
        require(capture(["git","rev-parse","HEAD"],root)==PIN, "wrong compact pin")
        require(capture(["git","rev-parse","HEAD"],root/".lake/packages/mathlib")==MATHLIB,
                "wrong Mathlib pin")
        require(not capture(["git","diff","--name-only",PIN,"--","src","lakefile.toml"],root),
                "modified original source")
        require("4.35.0" in capture(["lake","env","lean","--version"],root),
                "wrong Lean version")
        require((root/".lake/build/lib/lean/New/Filling/RowDimension.olean").is_file(),
                "retained cache lacks RowDimension; do not cold build")
        require(sha(args.leaf_object)==LEAF_SHA,"accepted leaf object digest mismatch")
        shutil.copyfile(args.leaf_object,out/"ThetaLeafRun92.olean")
        state["leaf_object_sha256"]=LEAF_SHA
        state["workspace_authentication"]="caller must supply authenticated extended cache; source pins and object presence checked here"
        save()
        setup=capture(["lake","env","python3","-c",
            "import os,json; print(json.dumps({k:os.environ[k] for k in ['LEAN_PATH','LEAN_SRC_PATH','LEAN_SYSROOT','LD_LIBRARY_PATH','PATH'] if k in os.environ}))"],root)
        env.update(json.loads(setup.splitlines()[-1]))
        env["LEAN_PATH"]=str(out)+os.pathsep+env["LEAN_PATH"]
        sys.path.insert(0,str(KERNEL))
        sys.path.insert(0,str(SWARM/"integration"))
        import RUN26_COMPACT_GRAPH as graph
        import run_compact_b2_native_replay as native
        from audit_active_b2_graph import adapt_exporter_435
        path=out/"ThetaReferenceMassRun113.lean"
        path.write_text(candidate())
        obj=out/"ThetaReferenceMassRun113.olean"
        run("kernel",["lean","--tstack=400000","-R",out,"-o",obj,path],3600)
        log=(out/"kernel.log").read_text(errors="replace")
        require(obj.is_file() and log.count("THETA112_REFERENCE_MASS_GUARDS_OK")==1
                and log.count("THETA113_EXACT_MASS_BRIDGE_OK")==1
                and not re.search(r"\berror(?:\([^)]*\))?:|sorryAx",log)
                and native.audit(out/"kernel.log",ROOTS)["axiom_audit_ok"],"kernel/axiom guard")
        state["kernel"]=True
        state["object_sha256"]=sha(obj)
        save()
        graph.ROOTS=ROOTS
        s=graph.driver()
        require(s.count("import Main\n")==1,"changed graph import anchor")
        g=out/"Theta113Graph.lean"
        g.write_text(adapt_exporter_435(s.replace("import Main\n",
            "import ThetaReferenceMassRun113\nset_option pp.fullNames true\n",1)))
        stream=out/"theta113_union.jsonl"
        env["CATHEDRAL_RH_GRAPH"]=str(stream)
        run("graph",["lean","--tstack=400000","-j","2",g],3600)
        require(native.audit(out/"graph.log",ROOTS)["axiom_audit_ok"],"graph axiom guard")
        graph.audit_union(stream,out,out)
        masks={n:0 for n in WATCH}
        with (out/"root_membership.jsonl").open() as f:
            for line in f:
                row=json.loads(line)
                if all(x[0]=="s" for x in row["id"]):
                    n=".".join(str(x[1]) for x in row["id"])
                    if n in masks:
                        require(masks[n]==0,"ambiguous graph name")
                        masks[n]=row["root_mask"]
        require(all(masks[n]&(1<<i) for i,n in enumerate(ROOTS)), "missing graph root")
        require(json.loads((out/"union_summary.json").read_text())["missing"]==0,
                "incomplete union")
        require(masks["ThetaRun82.chosenLevel_free"]&14==14,
                "new leaf not reachable in all three new roots")
        state["graph"]=True
        state["watched_masks"]=masks
        save()
        s=(KERNEL/"RHProofTermPrune.lean").read_text()
        require(s.count("import Lean\n")==1,"changed prune anchor")
        sc=out/"Theta113ScanPrune.lean"
        sc.write_text(s.replace("import Lean\n","import Lean\nimport ThetaReferenceMassRun113\n",1)
            +"\n".join("rh_scan "+n+" limit 2000\nrh_prune "+n+" as Theta113Pruned"+str(i)
                       for i,n in enumerate(ROOTS))+"\n")
        run("scan_prune",["lean","--tstack=400000",sc],3600)
        require(not re.search(r"\berror(?:\([^)]*\))?:|sorryAx",
            (out/"scan_prune.log").read_text(errors="replace")),"prune guard")
        state["prune"]=True
        save()
    except Exception as e:
        state["error"]=str(e)
        save()
        raise

if __name__=="__main__":
    main()
