#!/usr/bin/env python3
"""Landau RUN119, 29 November 2026 — retained-workspace replay of RUN118.
PREPARED, not yet executed in Lean. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207, Mathlib
56a005855ea17e0b0958f73ec801ae140b0a1679, Lean 4.35.0.
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine 7cf933971cff3eb7d48a6923e7741ccce16db415,
ledger ff05be6e, five mandatory URT checkpoints (99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c).
AGENTS, SWARM, HANDOFF, EXPANSION inspected. Baseline run 46167991747 actual jobs success.
Previous RUN118 source blob 1519bbf77d9ab9dcf1db1c3669ce6e14ad9cf0b2 unchanged.

Actual peer evidence read, not inferred from a job label: A2/relative C
run 46219789188 accepted (207847 declarations, 8750399 edges per peer
receipt); delta d67d4aa0b3cdf66eb4d2c34c53f0831fe65c5828 shows
45 old-only / 67 new-only vs native baseline, both old reciprocal
height and old volume factorisation masks 7, first signed height 31.
B4 combined run 46222557162 status ERROR e537b5c1793c8da64273dd71a9441e032e77cf2c.
Actual Run126B4A2RelativeJoin.log 2e253c1d52db048e280179e03a0b0181f064267f:
five RUN126_EDGE markers, guard OK, five standard axiom reports.
Graph.log 64d1190e4184c10391dbe2c1306ed5efefc6197e:
Root theorem not present as checked theorem: run116_a2_relative_zeta_line.
Peer acceleration 7f2b949e already prepared the audit umbrella;
do not duplicate that repair or remove the root.
Theta 815cde37 handles the independent mass interface; preserve it.

Dynamic choice: after peer terminal compilation, do not reprove the
A2/C/star or analytic endpoint. The outstanding distinct RUN118 joins
both fused energy branches and restricted sieve/trace into the same
B4 data. Its obstacle is access to ONE compatible retained environment.
Recompute: replay the ten declarations once; use a single 20-root union
rather than 20 separate exports; only after this audit transport the
two accepted B4 inputs into the peer terminal. No new mathematics
assumed, original premises retained, no dependency retired.
The earlier B3 job 46157393340 actually failed; do not use its artifacts.
Use accepted repaired 46170603848 and B2 local receipt (see hashes below)
and accepted B4 46213521256. Distinct artifact object hashes cannot be
equated. Exact accepted files must be supplied in --imports directories
from authenticated archives, in the same pinned source environment.
Fail closed if incompatible; rebuild only the exact replacement in
shared cache, never trigger a duplicate cold build or edit workflows.
Actual connector JS source preflight: 20 alternating original/new roots,
10 transports, 14 proof-only replacements with topological fresh-name
ordering; three required leaves reached, three leaf-removal controls
rejected in explicit source subgraph. These are NOT Lean graph tests.
No local lean/lake available, no native rh_scan/prune/reduce/auto/frontier
execution or general O(N) proof discovery claim.

RESUME HERE: in authenticated shared compact workspace run this file
with --compact-root ROOT --lean-bin BIN --imports DIR (repeat for all
accepted module directories) --out NEW_OUTPUT. Require actual compiler
exit 0, ten exact markers, all twenty axiom reports and paired native
graph/guards. Then provide new enough_forms and row positivity to
RUN126 peer terminal; preserve peer A2/relative C and its audit umbrella.
HANDOFF integration/positivity/acceleration/audit. Human RH OPEN.
"""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess

import RUN103_MULTIPLACE_ACCEPTED_REPLAY as prev
native, graph = prev.native, prev.graph
HERE = Path(__file__).resolve().parent
SOURCE = HERE / "COMPACT_RUN118_RAW_RESTRICTED_FUSED_B4_JOIN.lean"
BLOB = "1519bbf77d9ab9dcf1db1c3669ce6e14ad9cf0b2"
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
MATHLIB = "56a005855ea17e0b0958f73ec801ae140b0a1679"
HASHES = {
    **prev.ACCEPTED,
    "RHRun101Fixed": "e8e310f43b34887ee390debbb09b0e47655a462a290b38040d7ef6daefec9a1a",
    "RHRun102System": "5c606796e067c8484c2bc7fa138cf790146108ba0376d6018c60eddd457dcdb6",
    "active_b2_fused": "e521f160ce09aa26f22976e1aed07f7c8d0648c2ddd3391500746029e899166f",
    "Run121RawToFits": "c5fbc5860d1a509a9a74bc91ec9cc4ef76e23b307c3afe2585ecf801ac058d98",
    "Run122B4Enough": "2e29b6dac8a00a1316e32637f5b3166476cea7744dc312cabafb9a1eee3e4381",
}
LEAVES = [
    "Filling.IsFillingLevel.exists_finite_sieveSystem_restricted_depth",
    "Filling.b2_fused_energy_le_of_linkEnergy_le",
    "IntegralPlace.IsStdLevel.floorZeroForm_le_main_term_via_directChart",
]
OBSERVE = [
    "Filling.IsFillingLevel.exists_finite_sieveSystem",
    "Filling.energy_le_of_linkEnergy_le", "Filling.energy_fixingSet_le",
    "Filling.energy_compl_besselS_le", "Filling.sieve",
    "Filling.sum_le_of_positive_type",
    "IntegralPlace.IsStdLevel.floorZeroForm_le_main_term",
    "Data.finrank_rows_le_mass", "Data.ramifiedColumns_fill_rows",
    "Data.finrank_rows_ne_zero", "Data.enough_forms",
    "Level.enorm_floorForm_le", "Data.short_forms",
]
def need(x, message):
    if not x:
        raise RuntimeError(message)

def preflight():
    need(native.git_blob(SOURCE.read_bytes()) == BLOB, "Changed RUN118 source")
    s = SOURCE.read_text()
    roots = re.findall(r"^#print axioms (\S+)$", s, re.M)
    blocks = re.findall(r"^  run118Join ``(\S+) `(\S+)\n([\s\S]*?)(?=^  run118Join|^#print axioms)", s, re.M)
    pairs = [dict(re.findall(r"\(\s*``([^,\s]+),\s*``([^) \n]+)\)", body)) for _,_,body in blocks]
    need(len(roots)==20 and len(set(roots))==20 and len(blocks)==10
         and roots==[n for a,b,_ in blocks for n in (a,b)]
         and sum(map(len,pairs))==14, "Changed exact caller list")
    known=set()
    for (_,b,_), p in zip(blocks,pairs):
        need(all(a!=c and (not c.endswith("_run118joined") or c in known)
                 for a,c in p.items()), "Bad order or substitution")
        known.add(b)
    return roots,pairs

def graph_guards(roots,pairs,masks,direct):
    checks={}
    for i,p in enumerate(pairs):
        a,b=roots[2*i:2*i+2]
        oldbit,newbit=1<<(2*i),1<<(2*i+1)
        before,after=direct.get(a,set()),direct.get(b,set())
        checks[b+":direct_delta"] = bool(before) and set(p)<=before and after=={p.get(n,n) for n in before}
        checks[b+":root"] = bool(masks.get(b,0)&newbit)
        checks[a+":root"] = bool(masks.get(a,0)&oldbit)
        for old,new in p.items():
            checks[b+":supplier:"+new] = bool(masks.get(old,0)&oldbit) and bool(masks.get(new,0)&newbit)
    for leaf in LEAVES:
        # Both actual row-positivity and enough-forms roots must reach all three.
        checks["both_b4_roots:"+leaf] = masks.get(leaf,0)&((1<<17)|(1<<19)) == ((1<<17)|(1<<19))
    return checks

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--compact-root", type=Path, required=True)
    parser.add_argument("--lean-bin", type=Path, required=True)
    parser.add_argument("--imports", type=Path, action="append", required=True)
    parser.add_argument("--out", type=Path, required=True)
    a=parser.parse_args()
    root,out=a.compact_root.resolve(),a.out.resolve()
    dirs=[p.resolve() for p in a.imports]
    need(all(p.is_dir() for p in dirs) and len(set(dirs))==len(dirs), "Bad import directories")
    need(all(out!=p and p not in out.parents for p in dirs), "Output must be separate from imports")
    out.mkdir(parents=True, exist_ok=True)
    state={"source_blob":BLOB,"compact":PIN,"mathlib":MATHLIB,
           "new_Lean_execution":False,"all_requested_checks_ok":False,
           "full_RH_replay":False,"human_assembly_verified":False}
    def save(): native.dump(out/"run119_joined_receipt.json",state)
    save()
    try:
        roots,pairs=preflight()
        state["roots"]=roots
        need(native.capture(["git","rev-parse","HEAD"],root)==PIN,"Wrong source pin")
        need(native.capture(["git","rev-parse","HEAD"],root/".lake/packages/mathlib")==MATHLIB,"Wrong Mathlib")
        subprocess.run(["git","diff","--exit-code",PIN,"--","src","lakefile.toml"],cwd=root,check=True)
        env=os.environ.copy()
        env["PATH"]=str(a.lean_bin.resolve())+os.pathsep+env["PATH"]
        env.update(LEAN_NUM_THREADS="2",LEAN_ABORT_ON_PANIC="1")
        lean=a.lean_bin.resolve()/"lean"
        version=subprocess.check_output([lean,"--version"],env=env,text=True)
        need("4.35.0" in version and "eb6cafb7290e8bd5f2937522d8d804f58f02bafc" in version,"Wrong Lean compiler")
        setup=subprocess.check_output(["lake","env","python3","-c",
            "import os,json; print(json.dumps({k:os.environ[k] for k in ['LEAN_PATH','LEAN_SRC_PATH','LEAN_SYSROOT','LD_LIBRARY_PATH','PATH'] if k in os.environ}))"],
            cwd=root,env=env,text=True,timeout=300)
        env.update(json.loads(setup.strip().splitlines()[-1]))
        native_dirs=[Path(d).resolve() for d in env["LEAN_PATH"].split(os.pathsep) if d]
        for name,digest in HASHES.items():
            files=list(dict.fromkeys(p/(name+".olean") for p in [out,*dirs,*native_dirs] if (p/(name+".olean")).is_file()))
            need(len(files)==1 and files[0].parent in dirs and prev.sha(files[0])==digest,"Missing, shadowed or incompatible accepted object "+name)
        need(not (out/"Run118Joined.olean").exists(),"Use a fresh output directory")
        state["accepted_objects"]=HASHES; save()
        env["LEAN_PATH"]=os.pathsep.join([str(out),*map(str,dirs),*map(str,native_dirs)])
        src=out/"Run118Joined.lean"; src.write_bytes(SOURCE.read_bytes())
        obj=src.with_suffix(".olean"); log=src.with_suffix(".log")
        state["new_Lean_execution"]=True;save()
        receipt=native.step([lean,"--tstack=400000","-Dpp.fullNames=true","-Ddebug.skipKernelTC=false","-R",out,"-o",obj,src],root,env,log,2700)
        receipt.update(native.audit(log,roots))
        receipt["markers"]={n:("RUN118_JOIN|"+n) in log.read_text() for n in roots[1::2]}
        state["compile"]=receipt; save()
        need(receipt["returncode"]==0 and receipt["axiom_audit_ok"] and all(receipt["markers"].values()) and obj.is_file(),"RUN118 compilation failed")
        state["object_sha256"]=prev.sha(obj);save()
        # Reuse the already accepted constructor-inclusive exporter.
        graph.ROOTS=roots
        driver=graph.driver()
        need(driver.count("import Main\n")==1,"Changed exporter anchor")
        driver=prev.r.adapted.adapt_exporter_435(driver.replace("import Main\n","import Run118Joined\n",1))
        gp=out/"Run119Graph.lean";gp.write_text(driver)
        stream=out/"twenty_roots.jsonl";env["CATHEDRAL_RH_GRAPH"]=str(stream)
        log=out/"graph.log"
        receipt=native.step([lean,"--tstack=400000","-j","2",gp],root,env,log,5400)
        receipt.update(native.audit(log,roots))
        state["graph"]=receipt;save()
        need(receipt["returncode"]==0 and receipt["axiom_audit_ok"],"Graph export failed")
        graph.audit_union(stream,out,out)
        summary=json.loads((out/"union_summary.json").read_text())
        need(summary["missing"]==0 and set(summary["per_root"])==set(roots)
             and all(x["exit"]==0 for x in summary["per_root"].values()),"Incomplete union")
        # Preserve non-string name parts without collisions in exact value-edge sets.
        def name(parts):
            if all(x[0]=="s" for x in parts):
                return ".".join(x[1] for x in parts)
            return tuple(tuple(x) for x in parts)
        watch=set(roots+LEAVES+OBSERVE)
        for p in pairs:watch.update(p);watch.update(p.values())
        masks={};direct={}
        with (out/"root_membership.jsonl").open() as f:
            for line in f:
                row=json.loads(line); n=name(row["id"])
                if n in watch:masks[n]=row["root_mask"]
        with stream.open() as f:
            for line in f:
                row=json.loads(line)
                if row["record"]=="node" and (n:=name(row["id"])) in roots:
                    direct[n]={name(x) for x in row["value_constants"]}
        checks=graph_guards(roots,pairs,masks,direct)
        state.update(graph_summary=summary,root_masks=masks,reachability_guards=checks,
                     observed_old_masks={n:masks.get(n,0) for n in OBSERVE},
                     graph_sha256=prev.sha(stream),graph_source_blob=native.git_blob(driver.encode()))
        save()
        need(all(checks.values()),"RUN118 exact substitution or root guard failed")
        state["all_requested_checks_ok"]=True;save()
    except Exception as exc:
        state["failure"]=str(exc);save();raise

if __name__=="__main__":
    main()
