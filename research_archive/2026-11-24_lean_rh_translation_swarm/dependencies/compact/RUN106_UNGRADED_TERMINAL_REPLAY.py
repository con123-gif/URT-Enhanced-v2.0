#!/usr/bin/env python3
"""RUN106 dependency lane, 29 November 2026. Prepared; no new native PASS.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Claude and collaborators.
Mission/spine/live ledger, five lightning checkpoints, handoff, AGENTS
and continuity entry sections read. Latest branch parent 74f73a9f2a209e7daa203a6212dd8e072c2eadca.
Baseline 46167991747 completed success independently reconfirmed;
accepted RUN101 terminal 46206535867 (207837 declarations), and
RUN104 local replay 46225667155 retained. No new arithmetic premise.

Dynamic decision: merge verified two local geometric interfaces from
RUN104 at the SAME relative C via RUN105. First branch direct nonzero
alone leaves crude_rows reachable; second branch replaces the common
row supplier before joining. Do not transplant peer RUN128 paired height
whole C; its fit and quantitative second-height context must be retained.
Peer RUN128 blob 405d3368b1fe7be586615a0213f93f5d65351f34 distinct.
Backtrack if any proof-only edge fails; never weaken the exact caller type
or remove a quantitative premise to obtain a smaller graph.
Use one six-root union, not six independent native exports. Local
reductions not additive; observe old geometric supplier masks at the
actual terminal, retain quantitative determinant/cost suppliers.
Executed 11 source preflight checks via connector JS (immutable blobs,
imports, terminal edge, same-C suppliers, runner anchors, peer separation).
No new Lean execution or rh_scan/prune/reduce/auto/frontier this session.
No O(N) general proof discovery claim. Human A1-C3 remain open.
RESUME HERE: inspect actual compute/rh-compact-ungraded-terminal-20261129/
status.json and Dep105UngradedLiveTransport.log, then six_root_comparison
on success, or repair first genuine diagnostic. HANDOFF integration/audit.
"""
from pathlib import Path
import RUN97_RELATIVE_TERMINAL_REPLAY as old

HERE = Path(__file__).resolve().parent

def main():
    q = old.q
    q.req(q.queue.blob(Path(old.__file__)) ==
          "0f20d68cbbf1ed65cdb38c67064a7b8273797c70", "changed RUN97")
    old.configure()
    patches = {
      "Dep94DirectRelativeChainHeight": ("RUN98_DEP94_CAST_REPAIR.lean",
          "ea604c61e16877a481949cc1605b48e770b1cced"),
      "Dep95RelativeHeightLocalUnit": ("RUN100_DEP95_ZPOW_REPAIR.lean",
          "5686caabcae5eea21e201366462a65a45fd8e75c"),
    }
    seen = set()
    for stage in q.STAGES:
        if stage["module"] in patches:
            dst, sha = patches[stage["module"]]
            q.req(q.queue.blob(HERE/dst) == sha, "changed accepted repair")
            stage.update(path="dependencies/compact/"+dst, sha=sha)
            seen.add(stage["module"])
    q.req(seen == set(patches), "missing accepted repair")
    q.STAGES += [
      dict(path="dependencies/compact/RUN103_UNGRADED_TRIANGLE_CALLERS.lean",
           module="Dep103UngradedTriangle",guard="DEP103_LOCAL_GUARDS_OK",
           sha="068c353aee6fe0947d96e16361c0f0ac8f072463",
           probes=["Data.dep103_isTameFor","Data.dep103_exists_triangle",
                   "Data.dep103_iotaAtLevel_injective",
                   "Data.dep103_gridLevelForms_eq_map_iotaPlus"]),
      dict(path="dependencies/compact/RUN105_UNGRADED_LIVE_TRANSPORT.lean",
           module="Dep105UngradedLiveTransport",
           guard="DEP105_LIVE_TRANSPORT_GUARDS_OK",
           sha="986bddee82e3de32878a0a6f98fbc55c1a1dbfee",
           probes=["Data.dep105_chain_volume_ne_zero","Data.dep105_crude_rows",
                   "Data.dep105_heightLe_volume_rows","Data.dep105_relative_C",
                   "dep105_relative_zeta_line"])
    ]
    q.ROOTS = ["Data.urt_chain_volume_ne_zero","Data.dep105_chain_volume_ne_zero",
               "Data.crude_rows","Data.dep105_crude_rows",
               "dep96_relative_zeta_line","dep105_relative_zeta_line"]
    q.REQUIRED = ["Data.dep105_chain_volume_ne_zero","Data.dep105_crude_rows",
          "Data.dep105_heightLe_volume_rows","Data.dep105_relative_C",
          "dep105_relative_star","dep105_relative_primeError","dep105_relative_right_half",
          "Data.dep103_iotaAtLevel_injective","Data.dep103_gridLevelForms_eq_map_iotaPlus",
          "Data.dep103_exists_triangle","Data.dep103_isTameFor",
          "Data.dep94_split_volume_factor","Data.dep95_heightLe_volume_ratio_sq",
          "Data.heightLe_liftVolume_ratio","Data.CostsSquares.mul",
          "Data.CostsSquares.of_norm_sq_eq_mul_card_zpow",
          "exists_isFitFamily_finite_fused_run92","Data.exists_family_covolumeSq_le",
          "Data.finrank_rows_ne_zero","exists_data","IsPolar.exists_window_sub_mul_le"]
    q.BANNED = ["riemannHypothesis","New.grh","New.zeta_zeros_on_line",
                "star_inequality","riemannZeta_eq_zero_re"]
    q.TAIL = q.once(q.TAIL,'"Dep96RelativeTerminalTransport",roots,rawgraph',
                          '"Dep105UngradedLiveTransport",roots,rawgraph')
    marker = '        wanted=set(roots+REQUIRED+BANNED'
    q.req(q.TAIL.count(marker)==1,"changed audit anchor")
    q.TAIL = q.TAIL.split(marker)[0] + '''        observed=["Data.exists_isTriangle","Data.exists_isTameFor_costsSquares_one",
            "Data.iotaAtLevel_injective","Data.gridLevelForms_eq_map_iotaPlus",
            "Data.exists_isTidy_integral_eq_gridPeriod","Data.heightLe_volume_rows",
            "Data.urt_chain_volume_ne_zero","Data.crude_rows","Data.dep96_relative_C",
            "Data.heightLe_volume_ratio_sq","Data.volume_iota_eq_prod_liftVolume"]
        wanted=set(roots+REQUIRED+BANNED+observed)
        masks={n:0 for n in wanted}
        counts=[0]*6
        pair=[dict(shared=0,old_only=0,new_only=0) for _ in range(3)]
        with (out/"root_membership.jsonl").open() as f:
            for line in f:
                row=json.loads(line)
                m=row["root_mask"]
                need(0<m<64,"invalid six-root membership")
                for i in range(6):
                    counts[i]+=bool(m&(1<<i))
                for i,rec in enumerate(pair):
                    a,b=bool(m&(1<<(2*i))),bool(m&(1<<(2*i+1)))
                    if a and b: rec["shared"]+=1
                    elif a: rec["old_only"]+=1
                    elif b: rec["new_only"]+=1
                if all(x[0]=="s" for x in row["id"]):
                    name=".".join(str(x[1]) for x in row["id"])
                    if name in wanted: masks[name]=m
        checks={n+":root":bool(masks[n]&(1<<i)) for i,n in enumerate(roots)}
        checks.update({n+":present":bool(masks[n]&32) for n in REQUIRED})
        checks.update({n+":absent":not bool(masks[n]&32) for n in BANNED})
        checks["accepted_old_terminal_count"]=counts[4]==207837
        checks["new_geometry_nonzero"]=bool(masks["Data.dep103_iotaAtLevel_injective"]&2)
        checks["new_geometry_rows"]=bool(masks["Data.dep103_gridLevelForms_eq_map_iotaPlus"]&8)
        for i,rec in enumerate(pair):
            checks["pair_"+str(i)+":counts"]=(rec["shared"]+rec["old_only"]==counts[2*i]
                and rec["shared"]+rec["new_only"]==counts[2*i+1])
        native.dump(out/"six_root_comparison.json",{"checks":checks,"masks":masks,
            "roots":roots,"counts":counts,"paired_delta":pair,
            "terminal_observed":{n:bool(masks[n]&32) for n in observed},
            "scope":"same-context geometric propagation; measured terminal delta, old cost routes retained",
            "human_assembly_verified":False})
        need(all(checks.values()),"ungraded terminal reachability guard failed")
        state.update(all_requested_checks_ok=True,graph_receipt=summary,
                     joined_candidate_kernel_and_graph_checked=True)
        save()
'''
    q.__file__=str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
