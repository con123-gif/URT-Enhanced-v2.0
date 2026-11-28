#!/usr/bin/env python3
"""Theta RUN116 — execute the prepared spread and positivity caller checks.

28 November 2026. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Mission c894234c, spine 9740bf58, ledger ff05be6e and five URT checkpoints
99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c reviewed. Baseline run
46167991747 and accepted mass run 46191777239 job receipts rechecked.
No new Lean result yet. No protected workflow edits.

Dynamic search: the arithmetic supplier is accepted, so don't repeat its
four-root graph or reopen the old rank equality. Weighted trace repair
belongs to integration/editor (2671a132,098161cf); backtrack there.
The actual spread proof consumes one explicit mass bound, and row
positivity consumes spread, so merge both caller routes into one five-root
native check. Replay the accepted mass source in the same authenticated
extended cache, but export only the new caller union. Recompute the next
obligation from the first failing receipt or actual accepted root masks.
This does not retire any mathematics, prove general O(N) proof search,
or complete independent human RH.

Executed connector JS: 10 unique parent-source anchors and 20 missing/duplicate
anchor controls. Runtime Python repeats these controls and checks exact
source blobs before executing. No local Lean/graph/prune test reported.
RESUME HERE: inspect state branch compute/rh-compact-theta-spread-20261128/
outputs/run116_queue.json and outputs/mass/run113.json (new scope field);
if accepted, propagate spread/positivity to actual enough_forms and
endgame caller, with terminal dependency audit. On failure inspect the
first compiler/graph diagnostic, not job label. HANDOFF integration/audit.
"""
import sys
from pathlib import Path
import re

HERE=Path(__file__).resolve().parent
SELF=Path(__file__).resolve()
import RUN114_REFERENCE_MASS_AUTHENTICATED_QUEUE as bootstrap
import RUN113_REFERENCE_MASS_REPLAY as parent

EDITS=[
  [
    "ROOTS = [\"Data.finrank_rows_le_mass\", \"Data.theta_mass_native_bridge_run113\",\n         \"Data.theta_reference_mass_bound_run112\",\n         \"Data.finrank_rows_le_mass_reference_theta112\"]",
    "MASS_ROOTS = [\"Data.finrank_rows_le_mass\", \"Data.theta_mass_native_bridge_run113\",\n         \"Data.theta_reference_mass_bound_run112\",\n         \"Data.finrank_rows_le_mass_reference_theta112\"]\nROOTS = [\"Data.ramifiedColumns_fill_rows\",\"Data.ramifiedColumns_fill_rows_of_mass_run115\",\"Data.ramifiedColumns_fill_rows_run115\",\"Data.finrank_rows_ne_zero\",\"Data.finrank_rows_ne_zero_run115\"]"
  ],
  [
    "WATCH = ROOTS + [",
    "WATCH = ROOTS + MASS_ROOTS + ["
  ],
  [
    "\"scope\":\"reference mass and native equality bridge\"",
    "\"scope\":\"RUN116 five-root spread and positivity; mass kernel replay only\""
  ],
  [
    "native.audit(out/\"kernel.log\",ROOTS)",
    "native.audit(out/\"kernel.log\",MASS_ROOTS)"
  ],
  [
    "        graph.ROOTS=ROOTS",
    "        spread_src=HERE/\"RUN115_ACCEPTED_MASS_CONDITIONAL_SPREAD.lean\"\n        require(blob(spread_src)==\"613344d3055f367fa61c2b77964809c2ee63a4e1\", \"changed RUN115 spread source\")\n        require(blob(root/\"src/New/Filling/FillingTheorem.lean\")==\"801448ae9b895babd0d69dc4f7967d86eb006e76\", \"changed filling source\")\n        require((root/\".lake/build/lib/lean/New/Filling/FillingTheorem.olean\").is_file(), \"retained cache lacks FillingTheorem; no cold build\")\n        dst=out/\"ThetaSpreadRun115.lean\"\n        shutil.copyfile(spread_src,dst)\n        spread_obj=out/\"ThetaSpreadRun115.olean\"\n        state[\"mass_kernel_replayed\"]=True\n        state[\"kernel\"]=False\n        save()\n        run(\"spread_kernel\",[\"lean\",\"--tstack=400000\",\"-R\",out,\"-o\",spread_obj,dst],3600)\n        spread_log=(out/\"spread_kernel.log\").read_text(errors=\"replace\")\n        require(spread_obj.is_file() and spread_log.count(\"THETA115_SPREAD_GUARDS_OK\")==1\n                and not re.search(r\"\\berror(?:\\([^)]*\\))?:|sorryAx\",spread_log)\n                and native.audit(out/\"spread_kernel.log\",ROOTS)[\"axiom_audit_ok\"], \"spread kernel/axiom guard\")\n        state[\"kernel\"]=True\n        state[\"spread_object_sha256\"]=sha(spread_obj)\n        save()\n        graph.ROOTS=ROOTS"
  ],
  [
    "\"import ThetaReferenceMassRun113\\nset_option pp.fullNames true\\n\"",
    "\"import ThetaSpreadRun115\\nset_option pp.fullNames true\\n\""
  ],
  [
    "require(masks[\"ThetaRun82.chosenLevel_free\"]&14==14,\n                \"new leaf not reachable in all three new roots\")",
    "require(masks[\"Data.theta_mass_native_bridge_run113\"]&20==20,\n                \"mass bridge not reachable in both new unconditional roots\")\n        require(masks[\"Data.ramifiedColumns_fill_rows_of_mass_run115\"]&22==22,\n                \"conditional spread not reachable in both new consumers\")\n        require(masks[\"Data.ramifiedColumns_fill_rows\"]&9==9,\n                \"original spread control lost\")"
  ],
  [
    "\"import Lean\\nimport ThetaReferenceMassRun113\\n\"",
    "\"import Lean\\nimport ThetaSpreadRun115\\n\""
  ],
  [
    "as Theta113Pruned",
    "as Theta116Pruned"
  ],
  [
    "out/\"theta113_union.jsonl\"",
    "out/\"theta116_union.jsonl\""
  ]
]
def require(ok,msg):
    if not ok:
        raise RuntimeError(msg)

def patch_parent(raw):
    for a,b in EDITS:
        require(raw.count(a)==1,"changed replay anchor: "+a)
        raw=raw.replace(a,b,1)
    return raw

def checked_parent():
    require(parent.blob(Path(parent.__file__))=="8e66aaacc5ac4b3ac734087cb7aeb4d442ebe4f4" and
            parent.blob(Path(bootstrap.__file__))=="371fe79c5dc6a197c2696e916a3db6b8f9591454" and
            parent.blob(HERE/"RUN115_ACCEPTED_MASS_CONDITIONAL_SPREAD.lean")=="613344d3055f367fa61c2b77964809c2ee63a4e1",
            "changed pinned replay sources")
    raw=Path(parent.__file__).read_text()
    s=patch_parent(raw)
    for a,b in EDITS:
        for bad in (raw.replace(a,"",1),raw.replace(a,a+"\n"+a,1)):
            try:
                patch_parent(bad)
            except RuntimeError:
                continue
            raise RuntimeError("negative anchor control accepted")
    return compile(s,str(parent.__file__),"exec")

def main():
    code=checked_parent()
    if sys.argv[1:]==["--self-test"]:
        print("10 anchors, 20 negative controls; Python compilation only")
        return
    if len(sys.argv)>2 and sys.argv[1]=="--spread-inner":
        fresh=sys.argv[2]
        require(re.fullmatch(r"[0-9a-f]{64}",fresh),"invalid fresh object digest")
        sys.argv=[str(parent.__file__)]+sys.argv[3:]
        ns={"__file__":parent.__file__,"__name__":"theta116_inner"}
        exec(code,ns)
        ns["LEAF_SHA"]=fresh
        ns["main"]()
        return
    original_stage=bootstrap.native_stage
    original_patch=bootstrap.patch
    def stage(root,out,env,w,art,run,state,save):
        def redirected(label,argv,cwd,seconds):
            if label=="mass":
                require(str(argv[1])==str(bootstrap.SELF) and argv[2]=="--mass-inner",
                        "changed inner dispatch")
                argv=[argv[0],SELF,"--spread-inner",*argv[3:]]
            return run(label,argv,cwd,seconds)
        return original_stage(root,out,env,w,art,redirected,state,save)
    def patched_outer(raw):
        s=original_patch(raw)
        require(s.count('"run114_queue.json"')==1,"changed outer receipt")
        return s.replace('"run114_queue.json"','"run116_queue.json"',1).replace(
            "theta reference mass, retained extended workspace",
            "theta spread and positivity, retained extended workspace",1)
    bootstrap.native_stage=stage
    bootstrap.patch=patched_outer
    bootstrap.main()

if __name__=="__main__":
    main()
