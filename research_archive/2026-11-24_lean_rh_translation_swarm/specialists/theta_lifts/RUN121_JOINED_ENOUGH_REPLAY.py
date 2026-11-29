#!/usr/bin/env python3
"""Theta RUN121 — 29 November 2026. Prepared joint native replay, not PASS.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Mission, spine, ledger, five lightning checkpoints and peer RUN126 read.
Baseline 46167991747 three jobs succeeded. Actual theta 46216219432
status 6539efe2c2249894b4dc332bc6804d9fa1cb1ec1 and inner
4299e27bc50946f72449dbdfa4ba492410d975f5 kernel/graph/prune true;
actual positivity 46213521256 status 2c313fcde2d003c043e4975f3b7894bb2f087fb6
pass. Neither closes human A/B/C. RUN120 source already prepared.
Adaptive choice: after both parents accepted, the remaining local
obligation is their shared spread/positivity/independent-basis caller.
Reject redoing arithmetic mass or peer raw packing; reject terminal-only
substitution before joined enough is checked. Merge on SAME D and
proof-only supplier edges in RUN120. Reuse one authenticated cache;
recompile accepted local modules for consistent object provenance,
export only the new seven-root union. Do not repeat old five-root
and peer four-root audits. Compare with peer enough and native originals;
measure overlap via membership masks. Old rank equality remains live.
Connector JS executed exact parent patch, 5 unique anchors, 10 missing/
duplicated-anchor controls rejected. Native Lean not executed here;
no new kernel/graph acceptance or general O(N) discovery. No changed
assumptions. Preserve originals and accepted receipts.
RESUME HERE: inspect compute/rh-compact-theta-joined-enough-20261129/
status.json and outputs/mass/run113.json, ThetaRun120JoinedEnough.log,
theta121_delta.json and seven root audits. On acceptance hand joined
enough/positivity to peer RUN126 A2/B4/relative terminal transport;
on failure repair the first diagnostic. HANDOFF integration/positivity.
"""
from pathlib import Path
import RUN119_SPREAD_SYNTHESIS_BUDGET_QUEUE as previous
import RUN117_SPREAD_EXPLICIT_DOMAIN_QUEUE as base

EDITS = [
  [
    "        graph.ROOTS=ROOTS",
    "        state[\"kernel\"]=False\n        save()\n        stages=[\n            (\"specialists/positivity_geometry/compact/RUN121_RAW_TO_FITS_CORE.lean\",\n             \"4521409ef311110e88a12c7b879601cb7e0254fb\",\"Run121RawToFits\",\n             \"RUN110_B3_FITS_GUARDS_OK\",[\n                \"Filling.raw_linkEnergy_fixingSet_run110\",\"Filling.energy_fixingSet_le_run110\",\n                \"Filling.sum_le_of_positive_type_run110\",\n                \"Filling.Fits.exists_translate_finrank_comap_le_run110\"]),\n            (\"specialists/positivity_geometry/compact/RUN122_B4_ENOUGH_TRANSPORT.lean\",\n             \"f405ecd223c68f680e681875490f37a58c1ad299\",\"Run122B4Enough\",\n             \"RUN122_B4_ENOUGH_GUARDS_OK\",[\"Data.ramifiedColumns_fill_rows_run122\",\n                 \"Data.finrank_rows_ne_zero_run122\",\"Data.enough_forms_run122\"]),\n            (\"specialists/theta_lifts/RUN120_JOINED_ENOUGH_TRANSPORT.lean\",\n             \"175891b8e332e14f5b948b2cd22568e512c10ba4\",\"ThetaRun120JoinedEnough\",\n             \"THETA120_JOINED_ENOUGH_GUARDS_OK\",[\"Data.theta120_conditional_spread\",\n                 \"Data.theta120_spread\",\"Data.theta120_row_positive\",\"Data.theta120_enough_forms\"])]\n        for rel,pin,module,guard,probes in stages:\n            src=SWARM/rel\n            require(blob(src)==pin,\"changed joined stage \"+rel)\n            dst=out/(module+\".lean\")\n            obj=out/(module+\".olean\")\n            shutil.copyfile(src,dst)\n            run(module,[\"lean\",\"--tstack=400000\",\"-R\",out,\"-o\",obj,dst],3600)\n            log=(out/(module+\".log\")).read_text(errors=\"replace\")\n            require(obj.is_file() and log.count(guard)==1\n                    and not re.search(r\"\\berror(?:\\([^)]*\\))?:|sorryAx\",log)\n                    and native.audit(out/(module+\".log\"),probes)[\"axiom_audit_ok\"],\n                    \"joined stage kernel/axiom guard \"+module)\n            state[module+\"_sha256\"]=sha(obj)\n            save()\n        state[\"kernel\"]=True\n        globals()[\"ROOTS\"]=[\"Data.ramifiedColumns_fill_rows\",\"Data.finrank_rows_ne_zero\",\n            \"Data.enough_forms\",\"Data.enough_forms_run122\",\"Data.theta120_spread\",\n            \"Data.theta120_row_positive\",\"Data.theta120_enough_forms\"]\n        globals()[\"WATCH\"]=list(dict.fromkeys(ROOTS+WATCH+[\n            \"Data.theta120_conditional_spread\",\"Filling.Fits.exists_translate_finrank_comap_le\",\n            \"Filling.Fits.exists_translate_finrank_comap_le_run110\",\n            \"Data.ramifiedColumns_fill_rows_run122\",\"Data.finrank_rows_ne_zero_run122\",\n            \"New.grh\",\"riemannHypothesis\"]))\n        save()\n        graph.ROOTS=ROOTS"
  ],
  [
    "ThetaSpreadRun115\\nset_option pp.fullNames true\\n",
    "ThetaRun120JoinedEnough\\nset_option pp.fullNames true\\n"
  ],
  [
    "import Lean\\nimport ThetaSpreadRun115\\n",
    "import Lean\\nimport ThetaRun120JoinedEnough\\n"
  ],
  [
    "        require(masks[\"Data.theta_mass_native_bridge_run113\"]&20==20,\n                \"mass bridge not reachable in both new unconditional roots\")\n        require(masks[\"Data.ramifiedColumns_fill_rows_of_mass_run115\"]&22==22,\n                \"conditional spread not reachable in both new consumers\")\n        require(masks[\"Data.ramifiedColumns_fill_rows\"]&9==9,\n                \"original spread control lost\")\n",
    "        for n in (\"Data.theta_mass_native_bridge_run113\",\"Data.theta120_conditional_spread\",\n                  \"Data.theta120_spread\",\"Filling.Fits.exists_translate_finrank_comap_le_run110\"):\n            require(masks[n]&112==112,\"missing joined supplier \"+n)\n        require(masks[\"Data.theta120_row_positive\"]&96==96,\"joined positivity missing\")\n        require(masks[\"New.grh\"]==0 and masks[\"riemannHypothesis\"]==0,\"RH shortcut\")\n        summary=json.loads((out/\"union_summary.json\").read_text())\n        counts=[0]*len(ROOTS)\n        pairs=[(0,4),(1,5),(2,6),(3,6)]\n        delta=[dict(shared=0,removed=0,added=0) for _ in pairs]\n        for key,num in summary[\"mask_histogram\"].items():\n            m=int(key)\n            require(0<m<(1<<len(ROOTS)) and type(num) is int and num>0,\"bad membership mask\")\n            for i in range(len(ROOTS)):\n                if m&(1<<i): counts[i]+=num\n            for (a,b),d in zip(pairs,delta):\n                x,y=bool(m&(1<<a)),bool(m&(1<<b))\n                if x and y: d[\"shared\"]+=num\n                elif x: d[\"removed\"]+=num\n                elif y: d[\"added\"]+=num\n        require(sum(summary[\"mask_histogram\"].values())==summary[\"nodes\"]\n                and all(counts[i]==summary[\"per_root\"][n][\"nodes\"] for i,n in enumerate(ROOTS)),\n                \"union count mismatch\")\n        for i in range(len(ROOTS)):\n            audit=json.loads((out/(\"audit-\"+str(i)+\".json\")).read_text())\n            require(audit[\"missing\"]==0 and audit[\"bodyMissing\"]==0\n                    and audit[\"collectorUnresolved\"]==0 and not audit[\"nonstandardAxioms\"]\n                    and not audit[\"sorryAxInStructuralClosure\"] and not audit[\"sorryAxInBuiltin\"]\n                    and not audit[\"unsafeOrPartialNodes\"],\"incomplete root audit \"+ROOTS[i])\n        (out/\"theta121_delta.json\").write_text(json.dumps({\n            \"root_counts\":dict(zip(ROOTS,counts)),\n            \"comparisons\":[dict(old=ROOTS[a],new=ROOTS[b],**d) for (a,b),d in zip(pairs,delta)],\n            \"watched_masks\":masks,\"human_assembly_verified\":False,\"terminal_audit\":False\n        },indent=2)+\"\\n\")\n"
  ],
  [
    "\"scope\":\"RUN119 bounded synthesis five-root spread and positivity; mass kernel replay only\"",
    "\"scope\":\"RUN121 joined theta mass and B3/B4 enough; local seven-root audit\""
  ]
]

def patch_join(raw):
    for a,b in EDITS:
        base.require(raw.count(a)==1,"RUN121 changed anchor "+a)
        raw=raw.replace(a,b,1)
    return raw

def main():
    base.require(base.parent.blob(Path(previous.__file__))=="cd1d7068ace2b7c3a43b9b6538bfd02c365bf67a",
                 "RUN121 changed RUN119")
    old=base.patch_parent
    def patched(raw):
        s=old(raw)
        fixed=patch_join(s)
        for a,b in EDITS:
            for bad in (s.replace(a,"",1),s.replace(a,a+a,1)):
                try:
                    patch_join(bad)
                except RuntimeError:
                    continue
                raise RuntimeError("RUN121 negative control accepted")
        return fixed
    base.patch_parent=patched
    previous.__file__=str(Path(__file__).resolve())
    previous.main()

if __name__=="__main__":
    main()
