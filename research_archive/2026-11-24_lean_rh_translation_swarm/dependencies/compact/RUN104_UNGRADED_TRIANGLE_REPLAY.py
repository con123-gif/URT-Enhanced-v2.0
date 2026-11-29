#!/usr/bin/env python3
"""RUN104 dependency lane, 29 Nov 2026. PREPARED, not native replayed.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpoge,
Sernau, Claude and collaborators. Mission c894234c49cf82dac100631755fe71fc01127a7b;
spine 7cf933971cff3eb7d48a6923e7741ccce16db415. Read live ledger, five URT
checkpoints, SWARM/HANDOFF/AGENTS and continuity. Latest peer head 1e8192b7f1e80f347663fbc6ef3ba72496fe2e60.

Actual baseline 46167991747 pick/run/record all success. Also read current
A2-relative peer status 856c6f8115b8249b076c3056c5efdeccc9c234ec,
run 46219789188, 2026-11-29T03:34:59Z, exit 0, 909.86 s. Its terminal audit
d192b1a66bb605f076c5de586361e27af85534f1: 207847 nodes, 8750399 edges,
zero missing/bodyMissing/collectorUnresolved, only three axioms, no sorry/unsafe.
Delta d67d4aa0b3cdf66eb4d2c34c53f0831fe65c5828: 45 removed, 67 added vs
native baseline; the two cost suppliers have mask 31, present in all five
roots. This confirms the local geometric branch is still relevant; do not
duplicate A2, B4 or paired first-height peer transports.

Dynamic search: (1) projecting full triangle retains both costs; rejected.
(2) specialize the generic triangle with M=True and G=False as RUN103.
Read original TriangleArrows cbbd1f5b49f575b5097be80369e485ba5dd42d1e,
CostOfSquares 3842be43cd82966d3398d9929f72dd7667a62f4d,
TriangleNorms 7fbffde1546ee8fb2cf919567908a89a7c80de07,
ChainNorms 81063837780f8c2663c14fba08a403b82adaa49e,
RowsReached 0b7103b47e41866a41826f16cc4dc72b0b0e6567.
The generic injectivity theorem has no G premise; its graded conjunct
is an implication and False eliminates it. Retain all nonzero weight,
square and length-one assumptions. (3) Recompute: replay existing
RUN103 exact callers before writing another replacement. Registry
had no RUN103 job. Four local roots only; keep previously accepted
terminal receipts instead of another global rescan. One union stream
computes two paired deltas and supplier masks. Old grade paths are
observations, not required absent. If old costs persist, use actual
graph paths, not source-name disappearance. Retain quantitative
determinant and crude-row suppliers; no global retirement or O(N)
general proof-discovery claim.

Executed connector source preflight: 10 checks, all true.
No native Lean, rh_scan/prune/reduce/auto execution in this session.
RESUME HERE: inspect actual compute/rh-compact-ungraded-triangle-callers-20261129/status.json
and outputs/run92/Dep103UngradedTriangle.log; if compiled, reconcile
six_root_comparison.json (historical filename, four local roots).
Otherwise repair first diagnostic only. HANDOFF integration/kernel/audit.
"""
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "specialists" / "character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def configure():
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    q.STAGES = [dict(path="dependencies/compact/RUN103_UNGRADED_TRIANGLE_CALLERS.lean",
        module="Dep103UngradedTriangle", guard="DEP103_LOCAL_GUARDS_OK",
        sha="068c353aee6fe0947d96e16361c0f0ac8f072463",
        probes=["Data.dep103_isTameFor","Data.dep103_exists_triangle",
                "Data.dep103_iotaAtLevel_injective","Data.dep103_gridLevelForms_eq_map_iotaPlus"])]
    q.ROOTS = ["Data.iotaAtLevel_injective","Data.dep103_iotaAtLevel_injective",
               "Data.gridLevelForms_eq_map_iotaPlus","Data.dep103_gridLevelForms_eq_map_iotaPlus"]
    q.REQUIRED = []
    q.BANNED = []
    q.TAIL = q.once(q.TAIL, '"EditorSquaredStarNativeEndpoint",roots,rawgraph',
                            '"Dep103UngradedTriangle",roots,rawgraph')
    marker = '        wanted=set(roots+REQUIRED+BANNED)'
    q.req(q.TAIL.count(marker)==1,"changed audit prefix")
    q.TAIL = q.TAIL.split(marker)[0] + '''        observed=["Data.exists_isTriangle","Data.exists_isTameFor_costsSquares_one",
            "Data.CostsSquares.mul","Data.CostsSquares.one",
            "Data.CostsSquares.of_norm_sq_eq_mul_card_zpow",
            "Data.dep103_exists_triangle","Data.dep103_isTameFor",
            "IsTriangle.eq_zero_of_weightedChain","IsTriangle.weightedChain_descent",
            "riemannHypothesis","New.grh"]
        wanted=set(roots+observed)
        masks={n:0 for n in wanted}
        pair=[dict(shared=0,old_only=0,new_only=0) for _ in range(2)]
        counts=[0]*4
        with (out/"root_membership.jsonl").open() as f:
            for line in f:
                row=json.loads(line)
                m=row["root_mask"]
                need(0<m<16,"invalid four-root membership")
                for i in range(4):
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
        for n in ["Data.dep103_exists_triangle","Data.dep103_isTameFor"]:
            checks[n+":both_new"]=masks[n]&10==10
        checks["old_triangle:both_old"]=masks["Data.exists_isTriangle"]&5==5
        checks["generic_injectivity:all"]=masks["IsTriangle.eq_zero_of_weightedChain"]==15
        for n in ["riemannHypothesis","New.grh"]:
            checks[n+":absent"]=masks[n]==0
        for i,rec in enumerate(pair):
            checks["pair_"+str(i)+":counts"]=(rec["shared"]+rec["old_only"]==counts[2*i]
                and rec["shared"]+rec["new_only"]==counts[2*i+1])
        native.dump(out/"six_root_comparison.json",{"checks":checks,"masks":masks,
            "roots":roots,"counts":counts,"paired_local_delta":pair,
            "scope":"four local roots only; no terminal deletion",
            "human_assembly_verified":False})
        need(all(checks.values()),"local triangle reachability guard failed")
        state.update(all_requested_checks_ok=True,graph_receipt=summary,
                     joined_candidate_kernel_and_graph_checked=True,
                     local_triangle_only=True,terminal_replacement_verified=False)
        save()
'''
    q.__file__ = str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__ == "__main__":
    main()
