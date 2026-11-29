#!/usr/bin/env python3
"""RUN115: authenticated terminal replay of locally verified A2 replacement.
No new mathematics or human RH closure is implied. No cold build.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q
import RUN111_URT_FINITE_NONZERO_JOIN as peer

def main():
    q.req(q.queue.blob(Path(peer.__file__)) ==
          "1d026538bf6ad376831f56abceef438a9e063234","changed peer driver")
    saved = q.main
    try:
        q.main = lambda: None
        peer.main()  # configure only: no execution of the peer queue
    finally:
        q.main = saved
    q.STAGES += [
        dict(path="specialists/on_acceleration/compact/RUN113_ZERO_POWER_A2_DOMAIN_REPAIR.lean",
             module="Run113ZeroPowerA2",guard="A2_RUN111_ZERO_POWER_CALLERS_OK",
             sha="28f3085c45a2ee19d020566572093cafc94ddcd7",
             probes=["PolyRep.run111_ext_weylEval_zero","run111_span_isShort_eq_top",
                     "Data.run111_span_short_ramifiedColumns","Data.run111_short_forms"]),
        dict(path="specialists/on_acceleration/compact/RUN114_A2_JOINED_TERMINAL.lean",
             module="Run114A2JoinedTerminal",guard="RUN114_A2_JOIN_GUARDS_OK",
             sha="290245342d3525061a31c27c17f536f709be5a4a",
             probes=["Data.run114_a2_family","run114_a2_star","run114_a2_primeError",
                     "run114_a2_right_half","run114_a2_zeta_line"])]
    q.ROOTS = ["urt_native_zeta_line","urt_finite_nonzero_zeta_line",
               "Data.short_forms","Data.run111_short_forms",
               "Data.exists_family_covolumeSq_le","Data.run114_a2_family",
               "run114_a2_zeta_line"]
    old = {"urt_finite_nonzero_star","urt_finite_nonzero_primeError",
           "urt_finite_nonzero_right_half","Data.exists_family_covolumeSq_le"}
    q.REQUIRED = [n for n in q.REQUIRED if n not in old] + [
        "Data.enough_forms","Data.heightPerRow_le",
        "Data.ramifyingOp_finrank_comap_and_short","linearIndependent_nablaBasis"
    ] + q.STAGES[-2]["probes"] + q.STAGES[-1]["probes"]
    q.BANNED += ["urt_finite_nonzero_zeta_line"]
    # Old A2 suppliers are observations, not assumed globally absent.
    q.TAIL=q.once(q.TAIL,'"URTFiniteNonzeroTerminal"','"Run114A2JoinedTerminal"')
    q.TAIL=q.once(q.TAIL,'finite C1 and direct nonzero C joined at terminal; original deep suppliers retained',
                  'A2 joined to accepted finite C1/direct C terminal; original quantitative suppliers retained')
    anchor='        need(all(checks.values()),"joined reachability guard failed")'
    q.TAIL=q.once(q.TAIL,anchor,anchor+'''
        hist=summary["mask_histogram"]
        counts=[0]*len(roots)
        total=0
        pairs=[(0,6),(1,6),(2,3),(4,5)]
        deltas=[{"shared":0,"removed":0,"added":0} for pair in pairs]
        for key,num in hist.items():
            mask=int(key)
            need(0<mask<(1<<len(roots)) and isinstance(num,int) and num>0,"invalid membership mask")
            total+=num
            for i in range(len(roots)):
                if mask&(1<<i): counts[i]+=num
            for (a,b),d in zip(pairs,deltas):
                x,y=bool(mask&(1<<a)),bool(mask&(1<<b))
                if x and y: d["shared"]+=num
                elif x: d["removed"]+=num
                elif y: d["added"]+=num
        need(total==summary["nodes"] and all(counts[i]==summary["per_root"][n]["nodes"] for i,n in enumerate(roots)),"mask count mismatch")
        need(counts[0]==207825 and counts[1]==207835,"accepted baseline changed")
        native.dump(out/"a2_terminal_delta.json",{
            "root_counts":dict(zip(roots,counts)),
            "comparisons":[{"old":roots[a],"new":roots[b],**d} for (a,b),d in zip(pairs,deltas)],
            "old_supplier_terminal_presence":{n:bool(masks[n]&terminal) for n in roots[2:6]},
            "human_assembly_verified":False})
''')
    q.__file__=str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
