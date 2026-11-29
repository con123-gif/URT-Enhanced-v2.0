#!/usr/bin/env python3
"""Theta RUN117 — explicit-domain repair of RUN116 spread replay.

29 November 2026. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Read current mission c894234c, spine 9740bf58, ledger ff05be6e and five
URT checkpoints 99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c.
Native baseline 46167991747 job receipts completed success.
Peer URT RUN118 b15a1f79 works on Bessel support, not duplicated.

ACTUAL RUN116 receipt: 46201663981, status ccc5326c, inner receipt 9609502c,
spread_kernel.log 0ea96fd9. Fresh leaf and accepted mass kernel both exit 0.
Spread exit 1: lines 79 and 100, scalar multiple of ramifyingOp has
type End C (SubmoduleElem D.Column), expected a map with unknown domain.
Later missing theorem names and sorryAx are downstream of this failure;
no spread or positivity graph accepted. Preserve failed source/logs.

Dynamic search: mass replay succeeded, so do not reopen arithmetic;
trace supplier remains peer-owned. Instead of patching downstream missing
names, merge the two identical failed statement expressions into one
explicit-domain source edit: fixed s : D.G and explicit Column -> Column
linear map, with scalar multiplication elaborated in Module.End.
Use the same admissible D, nonzero c, maps, bounds and original proof body.
Native FillingTheorem.lean blob 801448ae is unchanged. Exact original
statement and axiom checks remain mandatory. If this repair fails, inspect
the first elaboration error; do not relax type equality or guards.
No new mathematical premise. No new native verification in this session.
Connector JS: 2 exact occurrences, reversible replacement, 3/3
missing/duplicate/already-edited source controls rejected; runtime repeats.
No general O(N) proof discovery claim; no terminal dependency retirement.

RESUME HERE: inspect compute/rh-compact-theta-spread-domain-20261129/
outputs/mass/run113.json and spread_kernel.log. If kernel and five-root
audit pass, propagate the accepted spread and positivity to enough_forms.
HANDOFF integration/kernel/audit. Existing schedule and baseline preserved.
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
    "\"scope\":\"RUN117 explicit-domain five-root spread and positivity; mass kernel replay only\""
  ],
  [
    "native.audit(out/\"kernel.log\",ROOTS)",
    "native.audit(out/\"kernel.log\",MASS_ROOTS)"
  ],
  [
    "        graph.ROOTS=ROOTS",
    "        spread_src=HERE/\"RUN115_ACCEPTED_MASS_CONDITIONAL_SPREAD.lean\"\n        require(blob(spread_src)==\"613344d3055f367fa61c2b77964809c2ee63a4e1\", \"changed RUN115 spread source\")\n        require(blob(root/\"src/New/Filling/FillingTheorem.lean\")==\"801448ae9b895babd0d69dc4f7967d86eb006e76\", \"changed filling source\")\n        require((root/\".lake/build/lib/lean/New/Filling/FillingTheorem.olean\").is_file(), \"retained cache lacks FillingTheorem; no cold build\")\n        dst=out/\"ThetaSpreadRun115.lean\"\n        dst.write_text(repair_spread(spread_src.read_text()))\n        spread_obj=out/\"ThetaSpreadRun115.olean\"\n        state[\"mass_kernel_replayed\"]=True\n        state[\"kernel\"]=False\n        save()\n        run(\"spread_kernel\",[\"lean\",\"--tstack=400000\",\"-R\",out,\"-o\",spread_obj,dst],3600)\n        spread_log=(out/\"spread_kernel.log\").read_text(errors=\"replace\")\n        require(spread_obj.is_file() and spread_log.count(\"THETA115_SPREAD_GUARDS_OK\")==1\n                and not re.search(r\"\\berror(?:\\([^)]*\\))?:|sorryAx\",spread_log)\n                and native.audit(out/\"spread_kernel.log\",ROOTS)[\"axiom_audit_ok\"], \"spread kernel/axiom guard\")\n        state[\"kernel\"]=True\n        state[\"spread_object_sha256\"]=sha(spread_obj)\n        save()\n        graph.ROOTS=ROOTS"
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

OLD_SPREAD = "(D.goodProjTranslate · ∘ₗ D.poincare ∘ₗ (c.1 • D.ramifyingOp .univ))"
NEW_SPREAD = "(fun s : D.G ↦ (D.goodProjTranslate s).comp (D.poincare.comp\n    (show D.Column →ₗ[ℂ] D.Column from c.1 • (D.ramifyingOp .univ : Module.End ℂ D.Column))))"

def repair_spread(raw):
    require(raw.count(OLD_SPREAD)==2 and NEW_SPREAD not in raw, "spread type anchors")
    fixed=raw.replace(OLD_SPREAD,NEW_SPREAD)
    require(fixed.count(NEW_SPREAD)==2 and fixed.replace(NEW_SPREAD,OLD_SPREAD)==raw, "spread type roundtrip")
    return fixed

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
    spread=(HERE/"RUN115_ACCEPTED_MASS_CONDITIONAL_SPREAD.lean").read_text()
    fixed=repair_spread(spread)
    for bad in (spread.replace(OLD_SPREAD,"",1),spread.replace(OLD_SPREAD,OLD_SPREAD+OLD_SPREAD,1),fixed):
        try:
            repair_spread(bad)
        except RuntimeError:
            continue
        raise RuntimeError("bad spread source accepted")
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
        ns={"__file__":parent.__file__,"__name__":"theta117_inner","repair_spread":repair_spread}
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
        return s.replace('"run114_queue.json"','"run117_queue.json"',1).replace(
            "theta reference mass, retained extended workspace",
            "theta spread and positivity, retained extended workspace",1)
    bootstrap.native_stage=stage
    bootstrap.patch=patched_outer
    bootstrap.main()

if __name__=="__main__":
    main()
