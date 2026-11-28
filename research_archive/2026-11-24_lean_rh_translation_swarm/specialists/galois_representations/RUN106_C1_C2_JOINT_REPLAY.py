#!/usr/bin/env python3
"""RUN106 — executable joint finite C1 -> squared C -> star replay, PREPARED.
28 November 2026. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34, 579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, EXPANSION read. Reuse peer C2 permission repair
and RUN103/104 rather than a new proof. C1 RUN105 state status.json and
three output receipts returned 404 on inspection; do not infer failure
or acceptance, or duplicate the registered graph-only job.
Earlier C1 and C2 normal kernel acceptance is separately recorded in
RUN105 and peer RUN102; their graph-only failures remain preserved.
Compile C2, repaired C1, then the two exact RUN103 theorem-value
substitutions in one authenticated extended workspace. No new assumptions,
same D/row/twist witnesses and signed heights, no Main import.
Use existing extended archive instead of cold build. Strict native graph
and standard axioms, then existing RUN104 eleven-root comparator; keep old
roots and indirect reachability. Separate C1 and C2 audits remain required.
Actual connector JS: 7 reversible source changes, 21 negative controls
rejected, exact eleven-root comparator roster and 8/7 new probe rosters
checked. First reverse-check prototype rejected an embedded original
anchor; fixed by checking unique replacement then full round trip.
No new native compilation, graph/axiom audit or rh_scan/prune/reduce/
auto/frontier. No mathematical closure. Not registered as another queue
job while graph-only jobs remain outstanding.
RESUME HERE: inspect RUN105 five-root and peer RUN102 six-root actual
receipts; after acceptance execute this adapter in the authenticated
extended workspace:
 python3 RUN106_C1_C2_JOINT_REPLAY.py --artifact EXTRACTED_BASE_ARTIFACT \
   --compact-root PINNED_GRH_COMPACT --lean-bin PINNED_BIN --out FRESH_OUT
Set RUN102_EXTENSION_ZIP to the authenticated prior extended ZIP if
available; the unchanged peer otherwise fetches and validates it.
Require all_requested_checks_ok and eleven_root_comparison.json from
actual native output. Do not use the older outer RUN94 queue wrapper's
six-root acceptance contract for this eleven-root job.
HANDOFF integration/kernel/audit. C1/C3, human assembly and RH OPEN.
"""
import hashlib
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PEER = HERE.parent / "character_boxes"
sys.path.insert(0,str(PEER))
OLD = PEER / "RUN92_C2_SQUARED_STAR_REPLAY.py"
C2FIX = PEER / "RUN102_C2_RETAINED_GRAPH_PERMISSION_REPAIR.py"
C1FIX = HERE / "RUN102_C1_FINSET_DIAGNOSTIC_REPAIR.py"
COMPARATOR = HERE / "RUN104_COMPACT_FINITE_STAR_UNION_GUARDS.mjs"
JOINT = HERE / "RUN103_COMPACT_FINITE_FIT_TO_SQUARED_STAR.lean"
C1 = HERE / "RUN92_COMPACT_C1_FINITE_BUDGET_MINIMAL.lean"
PINS = {OLD:"d4d34e0e158cff60a2a109f352920e009afd518b",C2FIX:"039ef70cffe77b765dad2aa16d82de5d2d82b3be",C1FIX:"c6393bbcd7aefae0e167ce041bc4255e87536566",
        COMPARATOR:"d79b3c4d35340d17d248bbb3c0955534d2ba1874",JOINT:"a5729ddf68e323d53a64910ff1f8fb5935eb886d",C1:"850241aa06d82ee40d67b304db42c052e22ad862"}
EDITS = [
  [
    "M[\"roots\"] = list(M[\"stages\"][0][\"probes\"])",
    "M[\"stages\"].extend([{\"path\":\"specialists/galois_representations/RUN92_COMPACT_C1_FINITE_BUDGET_MINIMAL.lean\",\"module\":\"C1FiniteBudgetMinimal\",\"guard\":\"RUN92_C1_MINIMAL_OK\",\"sha\":\"850241aa06d82ee40d67b304db42c052e22ad862\",\"probes\":[\"RHGaloisRun92.finite_weighted_range\",\"RHGaloisRun92.finite_prime_weighted\",\"RHGaloisRun92.log_le_half_of_two_le\",\"RHGaloisRun92.finite_prime_log_tail\",\"fit_budget_finite_run92\",\"exists_isFitFamily_finite_late_run92\",\"exists_isFitFamily_finite_fused_run92\",\"c2_exists_isFitFamily\"]},{\"path\":\"specialists/galois_representations/RUN103_COMPACT_FINITE_FIT_TO_SQUARED_STAR.lean\",\"module\":\"C1FiniteFitSquaredStar\",\"guard\":\"RUN103_ORIGINAL_INTERFACES_OK\",\"sha\":\"a5729ddf68e323d53a64910ff1f8fb5935eb886d\",\"probes\":[\"exists_isFitFamily_finite_fused_run92\",\"Data.integral_forms_long\",\"Data.run90_squared_witness_integral_forms_long\",\"Data.run103_finite_integral_forms_long\",\"run91_original_star_control\",\"run91_squared_star_inequality\",\"run103_finite_squared_star\"]}])\nM[\"roots\"] = [\"exists_isFitFamily\",\"c2_exists_isFitFamily\",\"fit_budget_finite_run92\",\"exists_isFitFamily_finite_late_run92\",\"exists_isFitFamily_finite_fused_run92\",\"Data.integral_forms_long\",\"Data.run90_squared_witness_integral_forms_long\",\"Data.run103_finite_integral_forms_long\",\"run91_original_star_control\",\"run91_squared_star_inequality\",\"run103_finite_squared_star\"]"
  ],
  [
    "            module=s[\"module\"]\n            dest=out/module",
    "            module=s[\"module\"]\n            if module==\"C1FiniteBudgetMinimal\":\n                raw=repair_candidate(raw)\n                need(native.git_blob(raw)==\"1fb1b9013462ff0a8124f81b16187d8dae5f3d2d\",\"unexpected repaired C1 source\")\n                state[\"repaired_C1_blob\"]=native.git_blob(raw)\n            dest=out/module"
  ],
  [
    "            save()\n            need(run[\"axiom_audit_ok\"] and run[\"guard_observed\"],\"missing native evidence \"+module)",
    "            save()\n            need(run[\"axiom_audit_ok\"] and run[\"guard_observed\"],\"missing native evidence \"+module)\n            if module==\"C1FiniteFitSquaredStar\":\n                log=(out/(module+\".log\")).read_text()\n                need(log.count(\"RUN103_FIT_STAR_EDGE|\")==2 and log.count(\"RUN103_ORIGINAL_INTERFACES_OK\")==1,\"missing or duplicate integration markers\")"
  ],
  [
    "        need(len(set(roots))==6,\"duplicate or missing graph roots\")",
    "        need(len(roots)==len(set(roots))==11,\"duplicate or missing graph roots\")"
  ],
  [
    "        rawgraph=out/\"six_root_graph.jsonl\"",
    "        rawgraph=out/\"eleven_root_graph.jsonl\""
  ],
  [
    "                             \"C2SquaredStarMinimal\",roots,rawgraph,out/\"graph.log\",5400)",
    "                             \"C1FiniteFitSquaredStar\",roots,rawgraph,out/\"graph.log\",5400)"
  ],
  [
    "        wanted=set(roots)|{\"exists_isFitFamily\",\"c2_exists_isFitFamily\",\"HeightLe.nonneg\",\n          \"c2_heightLe_of_sq\",\"c2_norm_map_le_exp_half\",\"c2_heightLe_single_witness_budget\",\n          \"HeightLe.pow\",\"HeightLe.mul\",\"HeightLe.mono\",\"Data.exists_family_covolumeSq_le\",\n          \"Data.finrank_rows_ne_zero\",\"Data.heightLe_volume_rows\",\"Data.heightLe_volume_ratio_sq\",\n          \"Data.volume_iota_eq_prod_liftVolume\",\"denominatorLe_rowBudget\",\"log_product_formula\",\n          \"isAlgebraic_of_padic\"}\n        watched={n:0 for n in wanted}\n        with (out/\"root_membership.jsonl\").open() as f:\n            for line in f:\n                row=json.loads(line)\n                if all(x[0]==\"s\" for x in row[\"id\"]):\n                    name=\".\".join(str(x[1]) for x in row[\"id\"])\n                    if name in wanted: watched[name]=row[\"root_mask\"]\n        def reaches(i,name): return bool(watched.get(name,0)&(1<<i))\n        checks={name:reaches(i,name) for i,name in enumerate(roots)}\n        checks[\"arch_algebraic\"]=reaches(1,roots[0])\n        checks[\"arch_product\"]=reaches(1,\"log_product_formula\")\n        for i in (2,3,4,5):\n            for n in (\"HeightLe.pow\",\"HeightLe.mul\",\"HeightLe.mono\",\n                      \"Data.heightLe_volume_rows\",\"Data.heightLe_volume_ratio_sq\",\n                      \"Data.volume_iota_eq_prod_liftVolume\"):\n                checks[str(i)+\":\"+n]=reaches(i,n)\n        for i in (2,4):\n            checks[str(i)+\":original_fit\"]=reaches(i,\"exists_isFitFamily\")\n            checks[str(i)+\":original_nonneg\"]=reaches(i,\"HeightLe.nonneg\")\n        for i in (3,5):\n            checks[str(i)+\":new_fit\"]=reaches(i,\"c2_exists_isFitFamily\")\n            checks[str(i)+\":new_arch\"]=reaches(i,roots[1])\n        for i in (4,5):\n            for n in (\"Data.exists_family_covolumeSq_le\",\"Data.finrank_rows_ne_zero\"):\n                checks[str(i)+\":\"+n]=reaches(i,n)\n        checks[\"original_C_in_original_star\"]=reaches(4,roots[2])\n        checks[\"new_C_in_new_star\"]=reaches(5,roots[3])\n        hist=summary[\"mask_histogram\"]\n        def delta(i,j):\n            return {\"only_left\":sum(v for m,v in hist.items() if int(m)&(1<<i) and not int(m)&(1<<j)),\n                    \"only_right\":sum(v for m,v in hist.items() if int(m)&(1<<j) and not int(m)&(1<<i))}\n        comparisons={roots[i]+\" -> \"+roots[j]:delta(i,j) for i,j in [(2,3),(4,5)]}\n        # Report all indirect paths (including old fit/nonneg) rather than assuming removal.\n        native.dump(out/\"six_root_comparison.json\",{\"checks\":checks,\"watched\":watched,\n           \"comparisons\":comparisons,\"full_RH_replay\":False,\n           \"original_star_source_control_not_upstream_object\":True})\n        need(all(checks.values()),\"missing expected reachable supplier\")\n",
    "        comparison=out/\"eleven_root_comparison.json\"\n        with comparison.open(\"w\") as dest:\n            subprocess.run([\"node\",str(COMPARATOR),str(rawgraph)+\".gz\",\n                str(out/\"union_summary.json\"),str(out/\"root_membership.jsonl\")],\n                cwd=root,stdout=dest,check=True,timeout=1800)\n        cc=json.loads(comparison.read_text())\n        need(cc[\"all_comparison_guards_ok\"] and not cc[\"full_RH_replay\"],\n             \"eleven-root comparator incomplete\")\n"
  ]
]

def require(ok,msg):
    if not ok:
        raise RuntimeError(msg)

def blob(path):
    raw=path.read_bytes()
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()

def replace_once(s,a,b):
    require(s.count(a)==1 and b not in s,"nonunique joint replay anchor")
    return s.replace(a,b,1)

def patch(raw):
    s=raw
    for a,b in EDITS:
        s=replace_once(s,a,b)
    back=s
    for a,b in reversed(EDITS):
        require(back.count(b)==1,"nonunique reverse anchor")
        back=back.replace(b,a,1)
    require(back==raw,"joint patch not reversible")
    return s

def main():
    for p,h in PINS.items():
        require(blob(p)==h,"changed source: "+str(p))
    raw=OLD.read_text()
    patched=patch(raw)
    for a,b in EDITS:
        for bad in (raw.replace(a,""),raw.replace(a,a+"\n"+a),raw.replace(a,b)):
            try:
                patch(bad)
            except RuntimeError:
                pass
            else:
                raise RuntimeError("negative joint patch accepted")
    if sys.argv[1:]==["--self-test"]:
        print("RUN106 exact reversible patch and negative controls; no native execution")
        return
    require("--artifact" in sys.argv,"use authenticated explicit workspace, not legacy six-root queue wrapper")
    import RUN102_C2_RETAINED_GRAPH_PERMISSION_REPAIR as c2
    import RUN102_C1_FINSET_DIAGNOSTIC_REPAIR as c1
    source=c2.patch(patched)
    exec(compile(source,str(OLD),"exec"),{
        "__name__":"__main__","__file__":str(OLD),
        "restore_extended":c2.restore_extended,"preflight":c2.repair.preflight,
        "normalize_path":c2.repair.normalize_path,"authorize_exporter":c2.authorize_exporter,
        "repair_candidate":c1.repair_candidate,"COMPARATOR":COMPARATOR})

if __name__=="__main__":
    main()
