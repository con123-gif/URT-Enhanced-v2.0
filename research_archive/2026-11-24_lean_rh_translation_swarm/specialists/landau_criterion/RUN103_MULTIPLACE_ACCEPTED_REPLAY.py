#!/usr/bin/env python3
"""RUN103: retained-workspace, six-root RUN102 replay (prepared, not run).

28 November 2026. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, EXPANSION, continuity, current peer 228b1f2e
(general local-factor interface) and 9ad4f3ff (signed primitive Landau)
read. This is ONLY the exact-coefficient replay from RUN102 d323a4d3,
not a competing factorized product or analytic smoothing proof.

Actual receipt check: RUN101 status.json, outputs/run101_budget_receipt.json
and outputs/fixedlines/run101_fixedlines_receipt.json each returned 404.
Compute run 46144048467 was executing the distinct convex leaf job.
Do not infer RUN101 failure or acceptance. No duplicate cold build/job.
No local lean/lake in PATH. Native execution remains pending.

Important dependency correction: RUN101's exact-coefficient caller uses
the accepted directChart bottom with its ORIGINAL rank guard, not the
new budgeted bottom theorem. Its required arithmetic is
C=10^10*n^4 <= n^6, 3*n^6+12 <= n^7 <= k;
t=floor(2*k/3)+1, so t+C<=k. Since 9*(t+1)>=6*k+12,
the normalized local suppression in RUN101 retains b^(-6*k).
The exact-coefficient caller does NOT logically require RUN100's
sharper rank budget; the registered script nevertheless gates its
FixedLines stage on the independent RUN100 budget/graph stage.
Preserve both scopes. If the budget stage fails, do not mark the
FixedLines mathematics refuted; request its separate targeted replay
against authenticated RHRun85/RHRun90Shells/RHRun92Callers objects.
This driver only accepts an actual positive FixedLines receipt.

Pinned actual caller sources FixedLines a9305a4f1db1dc1cc9861ce3abe53a8a6331fdc9,
FiniteSystem 1c169e04852f767f1d1a0140448d902c16dd04e7,
Moments ec2cb964ede0d5eeae41a077dc6dbfface9c0444.
FiniteSystem has four distinct replaced direct suppliers; generic
Level.enorm_floorForm_le at line 284 MUST remain. Moments line 143
consumes the sieve. Moments line 51 has a separate depth-zero trace
dependency, intentionally outside this six-root scope; do not infer
its removal or full B3 closure. The six roots alternate old/new,
so new-product/new-sieve/new-moment masks are 2,8,32, respectively.
Original graphs remain untouched. No Main import, new axiom claim,
rh_scan/prune/reduce/auto/frontier execution or full RH replay here.
Existing native graph/audit engine reused, not reimplemented.

Actual preparation: fetched the three source blobs and RUN102 exact
six root probes, checked queue job and receipts. Tested the mask/direct
delta logic with 1 positive and 5 negative synthetic controls in JS
(guard tests only, not native graphs). This Python is executable
preparation; its own native runtime has not run.

RESUME HERE: when the actual FixedLines receipt is accepted, execute
this driver on the retained compact workspace:
 python3 RUN103_MULTIPLACE_ACCEPTED_REPLAY.py --compact-root ROOT \
   --lean-bin LEAN_BIN --accepted-dir RUN101_OUTPUT --out NEW_OUTPUT
If original Moments object is missing, build that target once in the
same authenticated workspace before running. Require three RUN102
markers, six standard axiom reports and all graph guards. Repair the
first real diagnostic, not the earlier speculative routes.
HANDOFF integration / audit / kernel. RH OPEN.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess

import RUN93_FIVE_CALLER_NATIVE_REPLAY as r
import RUN101_BUDGET_AND_FIXEDLINES_REPLAY as fixed
native, graph = r.native, r.graph
HERE = Path(__file__).resolve().parent
SOURCE = HERE / "COMPACT_RUN102_EXACT_COEFFICIENT_MULTIPLACE.lean"
BLOB = "0faa0ea5fded04c3a61bd05ec43422c6c9b5592b"
SOURCES = {**r.SOURCES,
           fixed.FIXED: fixed.FIXED_BLOB,
           "New/Filling/FiniteSystem.lean":"1c169e04852f767f1d1a0140448d902c16dd04e7",
           "New/Filling/Moments.lean":"ec2cb964ede0d5eeae41a077dc6dbfface9c0444"}
OLD = ["Filling.IsFillingLevel.exists_intermediateGroup_lines",
       "Filling.IsFillingLevel.exists_finite_sieveSystem",
       "Filling.energy_fixingSet_le"]
NEW = [n+"_restricted_depth" for n in OLD]
ROOTS = [n for a,b in zip(OLD,NEW) for n in (a,b)]
GENERIC = "Level.enorm_floorForm_le"
SUPPLIERS = ["IntegralPlace.IsStdLevel."+s for s in
             ("enorm_floorForm_le","lintegral_formMajorant_ne_top",
              "floorZeroForm_le_main_term")]
PAIRS = [((fixed.OLD_FIXED,fixed.NEW_FIXED),),
         ((OLD[0],NEW[0]),)+tuple((s,s+"_via_directChart") for s in SUPPLIERS),
         ((OLD[1],NEW[1]),)]
ACCEPTED = {
    "RHRun85":"902f57571e47bc7c2a78e1de44514f4d7a59122238ca6728472fdf62803f10c3",
    "RHRun90Shells":"ff60aeb9ba8de9a11f291e8f0384182c2b56330ed52e901ede6e8c4035bcfa7b",
    "RHRun92Callers":"9015f1b4cb15d8d39283e3d954e2da43cea55974b089285d9b6a4bf1743b37af"}

def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def guards(m,d):
    has = lambda n,mask: m.get(n,0)&mask == mask
    g = {}
    for i,(a,b) in enumerate(zip(OLD,NEW)):
        before,after = d.get(a,set()),d.get(b,set())
        pairs = dict(PAIRS[i])
        oldbit,newbit = 1<<(2*i),1<<(2*i+1)
        g[b+":exact_direct_delta"] = bool(before) and set(pairs)<=before and after=={pairs.get(n,n) for n in before}
        g[b+":no_old_caller"] = not bool(m.get(a,0)&newbit)
        for x,y in pairs.items():
            g[b+":"+y+":reach"] = has(x,oldbit) and has(y,newbit)
    g["new_product_old_oneprime_absent"] = not bool(m.get(fixed.OLD_FIXED,0)&2)
    g["new_sieve_old_product_absent"] = not bool(m.get(OLD[0],0)&8)
    g["new_moment_old_sieve_absent"] = not bool(m.get(OLD[1],0)&32)
    g["sieve_generic_floor_retained"] = GENERIC in d.get(OLD[1],set()) and GENERIC in d.get(NEW[1],set()) and has(GENERIC,12)
    return g

def preflight():
    native.require(native.git_blob(SOURCE.read_bytes())==BLOB,"Changed RUN102 source")
    s=SOURCE.read_text()
    native.require(s.count("run_cmd run102Transport")==3,"Unexpected RUN102 transport count")
    native.require([x[len("#print axioms "):] for x in s.splitlines() if x.startswith("#print axioms ")]==ROOTS,"Unexpected roots")

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--compact-root",type=Path,required=True)
    p.add_argument("--lean-bin",type=Path,required=True)
    p.add_argument("--accepted-dir",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    root,out,accepted=a.compact_root.resolve(),a.out.resolve(),a.accepted_dir.resolve()
    native.require(out!=accepted and accepted not in out.parents,"Separate output directory required")
    out.mkdir(parents=True,exist_ok=True)
    state={"compact":native.PIN,"mathlib":native.MATHLIB,"source_blob":BLOB,
           "roots":ROOTS,"all_requested_checks_ok":False,"new_Lean_execution":False,
           "full_RH_replay":False,"human_assembly_verified":False}
    save=lambda:native.dump(out/"run103_multiplace_receipt.json",state)
    save()
    try:
        preflight()
        native.require(native.capture(["git","rev-parse","HEAD"],root)==native.PIN,"Wrong source pin")
        native.require(native.capture(["git","rev-parse","HEAD"],root/".lake/packages/mathlib")==native.MATHLIB,"Wrong Mathlib")
        for rel,blob in SOURCES.items():
            native.require(native.git_blob((root/"src"/rel).read_bytes())==blob,"Changed source "+rel)
        rp=accepted/"fixedlines"/"run101_fixedlines_receipt.json"
        prior=json.loads(rp.read_text())
        native.require(prior.get("all_requested_checks_ok") is True and prior.get("new_Lean_execution") is True,"FixedLines not accepted")
        native.require(prior["source_blob"]==fixed.FIXED_BLOB,"Wrong FixedLines pin")
        native.require(prior["generated_blob"]==native.git_blob(fixed.candidate_fixed((root/"src"/fixed.FIXED).read_bytes()).encode()),"Wrong FixedLines candidate")
        native.require(prior["fixed_compile"]["returncode"]==0 and prior["fixed_compile"]["axiom_audit_ok"] and prior["fixed_compile"]["marker_ok"],"FixedLines compiler audit incomplete")
        native.require(prior["graph"]["returncode"]==0 and prior["graph"]["axiom_audit_ok"] and prior["graph_summary"]["missing"]==0 and all(prior["reachability_guards"].values()),"FixedLines graph incomplete")
        native.require(sha(accepted/"fixedlines"/"roots.jsonl")==prior["graph_sha256"],"FixedLines graph hash mismatch")
        hashes={**ACCEPTED,"RHRun101Fixed":prior["fixed_compile"]["object_sha256"]}
        for name,h in hashes.items():
            obj=accepted/(name+".olean")
            native.require(sha(obj)==h,"Wrong accepted object "+name)
            shutil.copyfile(obj,out/obj.name)
        state["prior_receipt_sha256"]=sha(rp);state["accepted_objects"]=hashes;save()
        env=os.environ.copy();env["PATH"]=str(a.lean_bin.resolve())+os.pathsep+env["PATH"]
        env.update(LEAN_NUM_THREADS="2",LEAN_ABORT_ON_PANIC="1")
        native.require("4.35.0" in subprocess.check_output(["lean","--version"],env=env,text=True),"Wrong Lean version")
        setup=subprocess.check_output(["lake","env","python3","-c",
            "import os,json; print(json.dumps({k:os.environ[k] for k in ['LEAN_PATH','LEAN_SRC_PATH','LEAN_SYSROOT','LD_LIBRARY_PATH','PATH'] if k in os.environ}))"],cwd=root,env=env,text=True,timeout=300)
        env.update(json.loads(setup.strip().splitlines()[-1]))
        env["LEAN_PATH"]=str(out)+os.pathsep+env["LEAN_PATH"]
        lean=shutil.which("lean",path=env["PATH"])
        native.require(lean is not None,"Lean unavailable")
        # No cold source build. Missing Moments objects are an explicit
        # incomplete retained workspace, not a proof failure.
        native.require(any((Path(d)/"New/Filling/Moments.olean").is_file() for d in env["LEAN_PATH"].split(os.pathsep) if d),"Missing retained Moments.olean")
        src=out/"RHRun102System.lean";src.write_bytes(SOURCE.read_bytes())
        obj=src.with_suffix(".olean");log=src.with_suffix(".log")
        state["new_Lean_execution"]=True;save()
        ans=native.step([lean,"--tstack=400000","-Dpp.fullNames=true","-R",out,"-o",obj,src],root,env,log,2700)
        ans.update(native.audit(log,ROOTS))
        ans["markers"]={n:("RUN102_SYSTEM: "+n+" exact original type") in log.read_text(errors="replace") for n in NEW}
        state["compile"]=ans;save()
        native.require(ans["returncode"]==0 and ans["axiom_audit_ok"] and all(ans["markers"].values()) and obj.is_file(),"RUN102 compilation failed")
        state["object_sha256"]=sha(obj);save()
        graph.ROOTS=ROOTS
        driver=graph.driver()
        native.require(driver.count("import Main\n")==1,"Unexpected exporter import")
        driver=r.adapted.adapt_exporter_435(driver.replace("import Main\n","import RHRun102System\n",1))
        gp=out/"Run103Graph.lean";gp.write_text(driver)
        stream=out/"six_roots.jsonl";env["CATHEDRAL_RH_GRAPH"]=str(stream)
        log=out/"graph.log"
        ans=native.step([lean,"--tstack=400000","-j","2",gp],root,env,log,1800)
        ans.update(native.audit(log,ROOTS));state["graph"]=ans;save()
        native.require(ans["returncode"]==0 and ans["axiom_audit_ok"],"Graph export failed")
        graph.audit_union(stream,out,out)
        name=lambda parts:".".join(x[1] for x in parts) if all(x[0]=="s" for x in parts) else None
        watch=set(ROOTS+r.OLD+r.NEW+r.ROOTS+r.SHELL_ROOTS+[r.MAJOR,r.INVERSE,r.prior.COM,r.prior.PARSEVAL,GENERIC,fixed.OLD_FIXED,fixed.NEW_FIXED])
        masks={};direct={}
        with (out/"root_membership.jsonl").open() as f:
            for line in f:
                row=json.loads(line);n=name(row["id"])
                if n in watch:masks[n]=row["root_mask"]
        with stream.open() as f:
            for line in f:
                row=json.loads(line)
                if row["record"]=="node" and (n:=name(row["id"])) in ROOTS:
                    direct[n]={name(x) for x in row["value_constants"]}
        checks=guards(masks,direct)
        state.update(root_masks=masks,reachability_guards=checks,
                     indirect_old_masks={n:masks.get(n,0)&42 for n in r.OLD+r.SHELL_ROOTS[::2]+r.ROOTS[::2]},
                     graph_summary=json.loads((out/"union_summary.json").read_text()),
                     graph_sha256=sha(stream),graph_source_blob=native.git_blob(driver.encode()))
        save()
        native.require(all(checks.values()) and state["graph_summary"]["missing"]==0,"RUN102 graph guard failed")
        state["all_requested_checks_ok"]=True;save()
    except Exception as exc:
        state["failure"]=str(exc);save();raise

if __name__=="__main__":
    main()
