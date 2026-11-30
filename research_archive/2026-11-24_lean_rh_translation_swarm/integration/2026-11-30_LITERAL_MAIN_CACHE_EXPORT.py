#!/usr/bin/env python3
"""Integration, 30 November 2026 13:56 GMT cycle. PREPARED native baseline exporter.
Credit Levent Alpöge, Luke Sernau, Anthropic collaborators and Claude.
Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; manager 13:13 board
97eb241a110598707c2a74f28659c6e1962e1619; spine 52f97ca182b9a78a03852ad63f8ab0cffe5c88fa;
ledger 9d03274548a052e1fb219ffef968a0830d88dbc5. Current lane assignment:
export literal upstream riemannHypothesis and New.grh, not RUN132 alias.

ACTUAL preflight this cycle: six pinned source assertions true (Main blob,
New/Main blob, exact terminal body, GRH supplier type, zeta adapter, LongForms
import). Connector rechecked RUN132 3/3 completed/success, no fresh Lean.
Registry d861ec3e905f438a7fecca1a83c9fe95d1587f1d contains 563 id entries;
only two matching subtractive/RUN133 ids, no literal-original-root job by
id search. Existing RUN133 is not the required baseline. Direct API confirms
both cache artifacts unexpired: 15234434421 (900881325 bytes, digest pinned
by RUN94) and 15262926063 (895664915 bytes, digest pinned by RUN102).
The latter is a retained original extended build, not a RUN132 overlay.
RUN132 artifact 15323328748 is only 72837999 bytes, not the extended cache.
No cache bytes materialized in this session. Local /mnt/data empty, lean/lake
not on PATH, no matching checkout or .lake in /mnt/data or /tmp to depth 3;
git ls-remote failed DNS. This is not a proof or graph PASS.

Adaptive path: reject alias export (wrong root); reject whole-module cuts
(all 794 imports required); reject cold paired rebuild for three lines.
Reuse RUN102 original extended cache + earlier validated exporter without
compiling the 42 alternate overlay modules. Recompute on actual original
import closure. Gate all 792 nonentry objects; no mixed caches. Lake trace
metadata is not established by the archive listing: the retained tar only
promises .lake/build/lib/lean. Record trace coverage before any Lake attempt.
If missing, stop, rather than accidentally rebuilding everything. Separate
explicit direct-compiler mode is a controlled fallback for a manager-
approved cached baseline, not a Lake build or matched candidate acceptance.
No proof assumptions changed; no general O(N) proof-search claim.

Bootstrap in ONE manager-approved runner, not this session:
  git init /tmp/grh-original
  git -C /tmp/grh-original fetch --depth=1 https://github.com/lsernau/grh-lean.git 72fead102f663d5c7a407964a13dc0cf9d977207
  git -C /tmp/grh-original checkout --detach FETCH_HEAD
  # Download exact Lean release using RUN94 queue.RELEASE SHA256 guard,
  # extract it, prepend its bin to PATH; in grh-compact:
  lake exe cache get
  # Retrieve two exact public artifact URLs in RUN94.URL and RUN102.EXT_URL
  # (or authorized equivalent downloads); do not trust URL alone.
  python3 THIS_FILE --compact-root /tmp/grh-original/grh-compact \
    --lean-bin /tmp/lean-4.35.0-linux/bin --cache-zip /tmp/base.zip \
    --extension-zip /tmp/extension.zip --out /tmp/original-root-evidence
The script checks SHA256/size and original receipt using existing functions.
Use --mode direct only with manager approval if Lake trace gate blocks.
No protected workflows or registry edits. No new job requested here.
RESUME HERE: manager review and register ONE cache-backed original-root
export if no matching active job; execute this command, inspect first
actual failure or literal two-root union/axiom receipt; then and only then
select a substantial subtractive candidate. A1-C3 OPEN; D/E conditional;
human assembly OPEN; zero verified net source reduction.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import tomllib

HERE = Path(__file__).resolve().parent
SWARM = HERE.parent
sys.path.insert(0, str(SWARM / "specialists/character_boxes"))
sys.path.insert(0, str(SWARM / "specialists/kernel_extractor"))
import RUN94_C2_AUTHENTICATED_CACHE_QUEUE as cache
import RUN102_C2_RETAINED_GRAPH_PERMISSION_REPAIR as extension
from RUN97_C2_SEARCH_PATH_REPAIR import normalize_path
from build_b2_sequential import flatten_options
from prepare_native_graph_exporter import execute_graph
import RUN26_COMPACT_GRAPH as graph

ROOTS = ["riemannHypothesis", "New.grh"]
STANDARD = {"propext", "Classical.choice", "Quot.sound"}
ENTRY = "theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh"
GUARD = """import Main
import Lean
open Lean in
run_cmd do
  let a ← getConstInfo %riemannHypothesis
  let b ← getConstInfo %New.grh
  unless a.levelParams.isEmpty && b.levelParams.isEmpty do
    throwError "unexpected universe parameters"
  let sameA ← Elab.Command.liftTermElabM do
    Meta.isDefEq a.type (mkConst %RiemannHypothesis)
  let sameB ← Elab.Command.liftTermElabM do
    Meta.isDefEq b.type (mkConst %DirichletLNonvanishingRightOfHalf)
  unless sameA && sameB do throwError "original statement mismatch"
  let some v := a.value? (allowOpaque := true) | throwError "no RH body"
  let ds := v.getUsedConstants
  unless ds.contains %New.grh && ds.contains %New.zeta_zeros_on_line do
    throwError "original proof edge mismatch"
  logInfo "LITERAL_MAIN_TYPES_AND_EDGES_OK"
#print axioms riemannHypothesis
#print axioms New.grh
""".replace("%", chr(96) * 2)

def need(ok, message):
    if not ok:
        raise RuntimeError(message)

def main():
    ap = argparse.ArgumentParser()
    for n in ("compact-root", "lean-bin", "cache-zip", "extension-zip", "out"):
        ap.add_argument("--"+n, type=Path, required=True)
    ap.add_argument("--mode", choices=("lake", "direct"), default="lake")
    a = ap.parse_args()
    root, bin, out = a.compact_root.resolve(), a.lean_bin.resolve(), a.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    state = {"roots": ROOTS, "mode": a.mode, "pin": cache.PIN,
             "original_root_export_verified": False, "human_assembly_verified": False,
             "matched_candidate_replayed": False, "steps": {}}
    def save():
        (out/"literal_main_receipt.json").write_text(json.dumps(state, indent=2)+"\n")
    save()
    env = os.environ.copy()
    for k in ("LEAN_PATH", "LEAN_SRC_PATH", "LEAN_SYSROOT"):
        env.pop(k, None)
    env.update(PATH=str(bin)+os.pathsep+env["PATH"], LEAN_NUM_THREADS="2",
               LEAN_ABORT_ON_PANIC="1", RUN102_EXTENSION_ZIP=str(a.extension_zip.resolve()))
    def capture(argv, cwd=root):
        return subprocess.check_output(list(map(str, argv)), cwd=cwd, env=env,
                                       text=True, timeout=300).strip()
    def step(label, argv, seconds):
        argv = list(map(str, argv))
        log = out/(label+".log")
        with log.open("w") as f:
            proc = subprocess.Popen(argv, cwd=root, env=env, stdout=f,
                                    stderr=subprocess.STDOUT, start_new_session=True)
            try:
                rc = proc.wait(timeout=seconds)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
                rc = 124
        state["steps"][label] = {"argv":argv, "returncode":rc, "log_sha256":cache.digest(log)}
        save()
        need(rc==0, "first failed phase: "+label)
        return log
    try:
        need(cache.blob(Path(cache.__file__))=="d5dd37fab09da635ea70b34081416410119d09c8",
             "cache wrapper drift")
        need(cache.blob(Path(extension.__file__))=="039ef70cffe77b765dad2aa16d82de5d2d82b3be",
             "extension wrapper drift")
        need(capture(["git","rev-parse","HEAD"])==cache.PIN,"wrong source pin")
        need(capture(["git","rev-parse","HEAD"],root/".lake/packages/mathlib")==cache.MATHLIB,
             "wrong mathlib pin")
        need(not capture(["git","diff","--name-only",cache.PIN,"--","src","lakefile.toml",
                          "lake-manifest.json","lean-toolchain"]),"source tree changed")
        need(cache.blob(root/"src/Main.lean")=="a5d8389131c985a0b54ce5b0e778ee5c8126a997",
             "Main blob changed")
        need(cache.blob(root/"src/New/Main.lean")=="198ed5bf26aa294898931e0649bc2b88f1389f65",
             "New.Main blob changed")
        need(cache.blob(root/"lakefile.toml")=="171c6a3a8cf59aaf629a4a2c8b5533ae1e80c611",
             "Lake config changed")
        need(ENTRY in (root/"src/Main.lean").read_text(),"literal body absent")
        version = capture([bin/"lean","--version"])
        need("4.35.0" in version and "eb6cafb7290e8bd5f2937522d8d804f58f02bafc" in version,
             "wrong compiler")
        state["lean_version"] = version
        tracked = capture(["git","ls-files","--","src"]).splitlines()
        tracked = {p for p in tracked if p.endswith(".lean")}
        actual = {p.relative_to(root).as_posix() for p in (root/"src").rglob("*.lean")}
        need(tracked==actual and len(actual)==794,"unexpected source roster")
        lib = root/".lake/build/lib/lean"
        need(not lib.exists() or not any(lib.iterdir()),"refuse mixed original objects")
        base = a.cache_zip.resolve()
        need(base.stat().st_size==cache.ZIP_SIZE and cache.digest(base)==cache.ZIP_SHA,
             "wrong base artifact")
        with tempfile.TemporaryDirectory(prefix="literal-main-cache-") as temp:
            art = Path(temp)
            state["extracted_members"] = cache.extract(base,art)
            tar = extension.restore_extended(art,out)
            step("restore_original_extended",["tar","--zstd","-xf",tar,"-C",root],900)
            state["cache_authenticated"] = True
            required = [Path(p).relative_to("src").with_suffix(".olean")
                        for p in sorted(actual-{"src/Main.lean","src/New/Main.lean"})]
            missing = [str(p) for p in required if not (lib/p).is_file()]
            state["missing_nonentry_objects"] = missing
            state["required_nonentry_objects"] = len(required)
            # Do not assume .trace naming or presence from an artifact URL.
            missing_trace = [str(p) for p in required if
                             not (lib/p.with_suffix(".trace")).is_file() and
                             not (lib/Path(str(p)+".trace")).is_file()]
            state["missing_trace_candidates"] = missing_trace
            save()
            need(not missing,"cache incomplete; refuse cold upstream build")
            # Remove both entry modules' artifacts and traces only; do not
            # touch any immutable archive or other module.
            removed=[]
            for area in (lib,root/".lake/build/ir"):
                for prefix in ("Main","New/Main"):
                    for f in (area/prefix).parent.glob(Path(prefix).name+".*"):
                        if f.is_file() or f.is_symlink():
                            removed.append(str(f.relative_to(root)))
                            f.unlink()
            state["invalidated_entry_artifacts"]=removed
            save()
            if a.mode=="lake":
                need(not missing_trace,"Lake trace gate blocked; review explicit direct mode")
                step("lake_literal_Main",["lake","build","+Main:olean"],900)
            setup=capture(["lake","env","python3","-c",
                "import os,json; print(json.dumps({k:os.environ[k] for k in ['LEAN_PATH','LEAN_SRC_PATH','LEAN_SYSROOT','LD_LIBRARY_PATH','PATH'] if k in os.environ}))"])
            env.update(json.loads(setup.splitlines()[-1]))
            env["LEAN_PATH"]=normalize_path(env["LEAN_PATH"],root,env["LEAN_SYSROOT"],
                                            out/"fresh_path_audit.json")
            conf=tomllib.loads((root/"lakefile.toml").read_text())
            opts=list(conf.get("moreLeanArgs",[]))+list(flatten_options(conf["leanOptions"]))
            opts+=["-Ddebug.skipKernelTC=false","-j","2"]
            if a.mode=="direct":
                # Fresh compilation of unchanged original source, no wrapper
                # theorem, no alternate proof modules in the search path.
                for m in ("New/Main","Main"):
                    step("compile_"+m.replace("/","_"),[bin/"lean",*opts,"-R",root/"src",
                        "-o",lib/(m+".olean"),root/"src"/(m+".lean")],900)
            state["entry_object_sha256"]={m:cache.digest(lib/(m+".olean"))
                                         for m in ("New/Main","Main")}
            save()
            guard=out/"LiteralMainAudit.lean"
            guard.write_text(GUARD,encoding="utf-8")
            log=step("original_statement_guard",[bin/"lean",*opts,"-R",out,guard],900)
            need("LITERAL_MAIN_TYPES_AND_EDGES_OK" in log.read_text(),"statement guard absent")
            exporter=art/"c2_value_family/earlier/native_exporter"
            extension.authorize_exporter(exporter,out)
            raw=out/"literal_main_union.jsonl"
            receipt=execute_graph(exporter,root,env,bin,"Main",ROOTS,raw,out/"graph.log",5400)
            state["graph_export"]=receipt
            save()
            need(receipt["returncode"]==0 and receipt["axiom_audit_ok"] and
                 set(receipt["axioms"])==set(ROOTS) and
                 all(set(ax)==STANDARD for ax in receipt["axioms"].values()),
                 "literal original graph or exact standard axiom set failed")
            graph.ROOTS=ROOTS
            graph.audit_union(raw,out,out)
            summary=json.loads((out/"union_summary.json").read_text())
            need(summary["missing"]==0 and all(x["exit"]==0 and x["missing"]==0
                 for x in summary["per_root"].values()),"independent closure audit failed")
            state["graph_sha256"]=cache.digest(raw)
            state["graph_summary"]=summary
            state["original_root_export_verified"]=True
            save()
    except Exception as e:
        state["failure"]=str(e)
        save()
        raise

if __name__=="__main__":
    main()
