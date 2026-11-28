#!/usr/bin/env python3
"""RUN107 — strict warm continuation of RUN106 terminal repair, 28 Nov 2026.

PREPARED, no native execution in this session. Credit Alpoge, Sernau,
Anthropic collaborators and Claude. Compact source 72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger blobs 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
Read AGENTS, SWARM, HANDOFF, EXPANSION, continuity and latest peer work,
especially dependency cddb2a34 and editor/integration direct endpoint.
Do not reopen already derived D1/E1 or launch a competing cold build.

Actual RUN102 receipt 13ad7ceb708182997f7691a6e0789cc1eb4229f5,
status 0f24b57d409d7f23bade1c394bc41123dd8105d8, run 46146956443:
finite-power module exit 0, all five standard axiom reports; selector
first two reports standard, terminal two sorryAx; no combined graph.
Artifact 15264294569 size 2399443 bytes, not a full warm source workspace.
RUN106 source 9c817dfc53c003c6977569265225135a14ae06b8 is the prepared
terminal repair. Independently compared in this session: selector prefix,
axiom roster and full guard tail exactly identical to RUN86; integration
deletion unique, resulting complete text equals accepted source blob
accd934c5734f7bf06e346b236a76fd80db5142a. No mathematical premise removed.

RUN98 keeps CountEscapeBudget: for every analytic epsilon in range,
a fixed prime set S with count not O(X^(1-2epsilon/9)); each d has
fixed native P, eps, K, C satisfying positive scale/slack and all
GuardedBudgetOn quartic constraints. The arithmetic inequality is
m*run90Remainder <= C*f*a*(log b)^K. All original/reduced graphs and
unproved premises survive. Neither source comparison nor successful
conditional replay proves this inequality or the original definition bridge.

This runner consumes an existing authenticated compact checkout and
previously accepted RUN102 module objects/logs. It DOES NOT fetch or
build the upstream project. Copies only three exact prerequisite objects
and two accepted short modules into a fresh directory, then reuses the
immutable RUN99 stage and graph guards with two surgical substitutions:
replace lake build with actual warm import probe, and replace two
accepted-module recompilations with authenticated object/log reuse.
Compile repaired DepCountEscape82 and RUN98 normally; execute exact
omitted-budget control, four-root graph and all original guards.
No Main import, no new cold queue, no native engine execution claimed.

RESUME HERE: in next authenticated warm endpoint workspace, execute
python COMPACT_RUN107_COUNT_BUDGET_WARM.py --root <compact checkout>
--prior <RUN102 outputs dir> --out <fresh dir>.
If preflight fails, retain diagnostic and use existing shared warm host;
do not claim failure of the mathematical lemma or silently relax hashes.
If compiler fails, repair its FIRST actual diagnostic. HANDOFF prime,
dependency, integration, kernel, audit. RH OPEN.
"""
import argparse
import hashlib
import inspect
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import COMPACT_RUN99_COUNT_BUDGET_REPLAY as old
import COMPACT_RUN102_COUNT_BUDGET_REPAIR as repair

HERE = Path(__file__).resolve().parent
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
MATHLIB = "56a005855ea17e0b0958f73ec801ae140b0a1679"
REPAIR_BLOB = "9c817dfc53c003c6977569265225135a14ae06b8"
INTEGRATION_BLOB = "accd934c5734f7bf06e346b236a76fd80db5142a"
HASHES = {
    "Run88Endpoint": "cfb59e9ec61bec0158ed1bd62c9f9bd43c6d8692eda418a685bfdd51606e86fa",
    "Run90Adapter": "bf4908300ab47303a49144cf81ff86bbda031a4e7b7774c30e220b94e60e6ed6",
    "Run91PrincipalBridge": "b116de9d8cba6a28dbe0f9fc4947e1a950697403e2cf95b8c0f4318ea4fb7ccc",
    "Run94StarGrid": "b08e8b708fedfb4de3e25dfd09c72323ecaeac8911ca313b2e3e4ec99d8f620c",
    "IntegrationGuardedFinitePower": "02aa115a873b8b5574a465e1f8ab1048778e5b479c29133251f6d335c92cb270",
}
BUILD = '''        graph.require(run("data_exist_build",["lake","build","+New.Data.DataExist:olean"],5400)==0,
                      "DataExist build failed")'''
PROBE = '''        graph.require(run("data_exist_warm_import",["lake","env","lean",str(probe)],300)==0,
                      "warm DataExist import failed")'''
REUSE_OLD = '''        graph.require(compile_one(SPECS[0]), "RUN94 prerequisite failed")
        left = compile_one(SPECS[1])'''
REUSE_NEW = '''        graph.require(reuse_one(SPECS[0], state, save), "RUN94 prerequisite reuse failed")
        left = reuse_one(SPECS[1], state, save)'''

def require(ok, why):
    old.graph.require(ok, why)

def replace_once(text, anchor, replacement):
    require(text.count(anchor)==1, "warm stage anchor changed")
    return text.replace(anchor, replacement, 1)

def digest(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def run(root, prior, out):
    require(not out.exists(), "output exists; preserve previous evidence")
    out.mkdir(parents=True)
    preflight = {"compact":PIN,"mathlib":MATHLIB,"native_replay_started":False,
                 "arithmetic_premise_proved":False,"full_RH_replay":False}
    def save_preflight():
        old.graph.dump(out/"run107_preflight.json",preflight)
    save_preflight()
    try:
        capture=lambda args,cwd:subprocess.check_output(args,cwd=cwd,text=True).strip()
        require(capture(["git","rev-parse","HEAD"],root)==PIN,"wrong compact checkout")
        require(capture(["git","rev-parse","HEAD"],root/".lake/packages/mathlib")==MATHLIB,
                "wrong Mathlib checkout")
        require("4.35.0" in capture(["lean","--version"],root),"wrong Lean")
        require((root/".lake/build/lib/lean/New/Data/DataExist.olean").is_file(),
                "warm DataExist object unavailable; no cold build")
        require(old.graph.git_blob((HERE/"COMPACT_RUN99_COUNT_BUDGET_REPLAY.py").read_bytes())
                ==repair.OLD_BLOB,"old runner changed")
        require(old.graph.git_blob((HERE/"COMPACT_RUN102_COUNT_BUDGET_REPAIR.py").read_bytes())
                =="1ea39a2522775986e5d98d1372cfc130a37eb060","RUN102 runner changed")
        old.checked_sources()
        require(old.graph.git_blob((prior/"run99_count_budget_receipt.json").read_bytes())
                =="13ad7ceb708182997f7691a6e0789cc1eb4229f5","prior receipt changed")
        receipt=json.loads((prior/"run99_count_budget_receipt.json").read_text())
        require(receipt["compact"]==PIN and receipt["mathlib"]==MATHLIB,"prior pin mismatch")
        modules=out/"modules"
        modules.mkdir()
        for name,sha in HASHES.items():
            src=prior/"modules"/(name+".olean")
            require(digest(src)==sha,"prior object mismatch: "+name)
            shutil.copy2(src,modules/src.name)
        orig=old.SPECS[1]
        dep=old.SPECS[2]
        source=(old.SWARM/orig[1]).read_text()
        changed=repair.patch(source)
        require(old.graph.git_blob(changed.encode())==INTEGRATION_BLOB,"integration patch differs")
        require((prior/"modules"/"IntegrationGuardedFinitePower.lean").read_text()==changed,
                "accepted integration source mismatch")
        new=HERE/"COMPACT_RUN106_COUNT_ESCAPE_TERMINAL_REPAIR.lean"
        require(old.graph.git_blob(new.read_bytes())==REPAIR_BLOB,"RUN106 changed")
        prev=(old.SWARM/repair.PEER_REL).read_text()
        curr=new.read_text()
        for f in [repair.axiom_roster,repair.guard_tail]:
            require(f(prev)==f(curr),"selector audit contract changed")
        def prefix(s):
            return s[s.index("noncomputable def goodPrimes"):s.index("theorem principal_right_from_count_escape_grid")]
        require(prefix(prev)==prefix(curr),"accepted selector changed")
        patched=modules/"IntegrationGuardedFinitePower.lean"
        patched.write_text(changed)
        old.SPECS[1]=[orig[0],str(patched),INTEGRATION_BLOB,orig[3],orig[4]]
        old.SPECS[2]=[dep[0],str(new),REPAIR_BLOB,dep[3],dep[4]]
        old.checked_sources()
        probe=out/"Run107WarmDataExist.lean"
        probe.write_text("import New.Data.DataExist\n#check exists_data\n")
        def reuse_one(spec,state,save):
            name,rel,sha,marker,roots=spec
            entry=receipt["stages"][name]
            require(receipt["source_blobs"][name]==sha and entry["checked"] is True and
                    entry["returncode"]==0 and entry["olean_sha256"]==HASHES[name],
                    "prior module not accepted: "+name)
            obj=modules/(name+".olean")
            require(digest(obj)==HASHES[name],"copied object changed")
            log=prior/(name+".log")
            ax=old.audit(log,roots)
            require(ax["axiom_audit_ok"] and marker in log.read_text(),"prior log guard failed")
            shutil.copy2(log,out/(name+".log"))
            state["stages"][name]=dict(entry,reused_authenticated_prior=True,
                                        prior_run=46146956443)
            save()
            return True
        stage=inspect.getsource(old.stage)
        stage=replace_once(stage,BUILD,PROBE)
        stage=replace_once(stage,REUSE_OLD,REUSE_NEW)
        for a in (BUILD,REUSE_OLD):
            for bad in (a+a,""):
                rejected=False
                try:
                    replace_once(bad,a,"")
                except RuntimeError:
                    rejected=True
                require(rejected,"source-anchor negative control failed")
        # Same module imports, graph driver, exact root set and negative test.
        ns=dict(vars(old),probe=probe,reuse_one=reuse_one)
        exec(compile(stage,"<RUN107 warm stage>","exec"),ns)
        preflight.update(native_replay_started=True,prior_run=46146956443,
                         prior_objects=HASHES,source_negative_controls=4,
                         no_cold_build=True)
        save_preflight()
        ns["stage"](root,os.environ.copy(),out,modules)
    except Exception as e:
        preflight["failure"]=str(e)
        save_preflight()
        raise

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for arg in ("root","prior","out"):
        p.add_argument("--"+arg,required=True,type=Path)
    a=p.parse_args()
    run(a.root.resolve(),a.prior.resolve(),a.out.resolve())
