#!/usr/bin/env python3
"""RUN117 acceleration, 29 Nov 2026: exact combined A2 / relative C replay.
PREPARED only. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207;
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Read mission c894234c49cf82dac100631755fe71fc01127a7b, spine
7cf933971cff3eb7d48a6923e7741ccce16db415, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e
and five lightning checkpoints, protocol and peer relative acceptance.
Actual parent statuses pass: 46209853417 / 46206535867,
status blobs f3fda59a323bf5b0934497d3e210f73e0a9df942 /
326820d76acd490cc8807895a7fb203fd3651da4.
Actual parent audit blobs 777498a2a74652d746b62c08efde7d28c62dc1f3 /
3577124bf019596e1e688a6f786b4ef5370ff5d7: both no missing,
bodyMissing, unresolved, nonstandard axioms, sorry or unsafe.
Independent connector preflight executed: 6 input blobs, 6 unique anchors,
6 altered-anchor controls rejected, all 13 parent mask counts reconciled
(union blobs 67d886dcf51245a9fdac5bfae7db7b8a2a69355b /
994ac31e75b9cb44f5c221a7b9e546ec47a6e4d2).
Dynamic branch: after both parent passes the remaining obstruction is
joint native replay, not interpolation or the height lemma. Recompute:
two exact proof-only substitutions at the same star are compatible
candidates; use repaired relative driver and append already accepted A2,
then single joint caller chain. Reject unpatched RUN97 (known compiler
errors), separate cold builds and summing independent graph deletions
(overlap unknown). Retain all parent proofs and graphs. Both original
signed height premises and quantitative C factorization survive in
substance, with relative C replacing one supplier. No new mathematics
or runtime speedup claimed, no local Lean or native reduction execution.
"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SWARM = HERE.parents[2]
sys.path.insert(0, str(SWARM / "dependencies" / "compact"))
sys.path.insert(0, str(SWARM / "specialists" / "character_boxes"))
import RUN100_RELATIVE_TERMINAL_ZPOW_REPLAY as relative
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def configure():
    q.req(q.queue.blob(Path(relative.__file__)) ==
          "48b6dcd3290fc575cc634d831a94882aeb143dd2", "changed RUN100")
    saved = q.main
    try:
        q.main = lambda: None
        relative.main()
    finally:
        q.main = saved
    q.STAGES += [
        dict(path="specialists/on_acceleration/compact/RUN113_ZERO_POWER_A2_DOMAIN_REPAIR.lean",
             module="Run113ZeroPowerA2", guard="A2_RUN111_ZERO_POWER_CALLERS_OK",
             sha="28f3085c45a2ee19d020566572093cafc94ddcd7",
             probes=["PolyRep.run111_ext_weylEval_zero","run111_span_isShort_eq_top",
                     "Data.run111_span_short_ramifiedColumns","Data.run111_short_forms"]),
        dict(path="specialists/on_acceleration/compact/RUN114_A2_JOINED_TERMINAL.lean",
             module="Run114A2JoinedTerminal", guard="RUN114_A2_JOIN_GUARDS_OK",
             sha="290245342d3525061a31c27c17f536f709be5a4a",
             probes=["Data.run114_a2_family","run114_a2_star","run114_a2_primeError",
                     "run114_a2_right_half","run114_a2_zeta_line"]),
        dict(path="specialists/on_acceleration/compact/RUN116_A2_RELATIVE_JOIN.lean",
             module="Run116A2RelativeJoin", guard="RUN116_A2_RELATIVE_JOIN_OK",
             sha="b4e738fd8fe8d5a77d44dbce394b5bc790b0a989",
             probes=["run116_a2_relative_star","run116_a2_relative_primeError",
                     "run116_a2_relative_right_half","run116_a2_relative_zeta_line"])]
    q.ROOTS = ["urt_native_zeta_line","urt_finite_nonzero_zeta_line",
               "run114_a2_zeta_line","dep96_relative_zeta_line",
               "run116_a2_relative_zeta_line"]
    replaced = {"Data.exists_family_covolumeSq_le","dep96_relative_star",
                "dep96_relative_primeError","dep96_relative_right_half","dep96_relative_zeta_line"}
    q.REQUIRED = [n for n in q.REQUIRED if n not in replaced] + [
        "Data.enough_forms","Data.heightPerRow_le",
        "Data.ramifyingOp_finrank_comap_and_short","linearIndependent_nablaBasis",
        "Data.run114_a2_family"] + q.STAGES[-3]["probes"] + q.STAGES[-1]["probes"]
    q.BANNED += ["urt_finite_nonzero_zeta_line","run114_a2_zeta_line",
                 "dep96_relative_zeta_line"]
    observed = ["Data.short_forms","Data.exists_family_covolumeSq_le",
                "Data.run111_short_forms","Data.run114_a2_family",
                "Data.heightLe_volume_ratio_sq","Data.volume_iota_eq_prod_liftVolume",
                "Data.CostsSquares.mul","Data.CostsSquares.of_norm_sq_eq_mul_card_zpow",
                "Data.heightLe_volume_rows","Data.dep94_split_volume_factor",
                "Data.dep95_heightLe_volume_ratio_sq","Data.dep96_relative_C"]
    q.TAIL = q.once(q.TAIL,'"Dep96RelativeTerminalTransport",roots,rawgraph',
                    '"Run116A2RelativeJoin",roots,rawgraph')
    q.TAIL = q.once(q.TAIL,'        masks={n:0 for n in wanted}',
                    '        wanted.update('+repr(observed)+')\n        masks={n:0 for n in wanted}')
    anchor = '        need(all(checks.values()),"joined reachability guard failed")'
    q.TAIL = q.once(q.TAIL,anchor,anchor+'''
        hist=summary["mask_histogram"]
        counts=[0]*len(roots)
        total=0
        pairs=[(0,4),(1,4),(2,4),(3,4),(2,3)]
        deltas=[{"shared":0,"removed":0,"added":0} for pair in pairs]
        for key,num in hist.items():
            mask=int(key)
            need(0<mask<(1<<len(roots)) and type(num) is int and num>0,"invalid membership mask")
            total+=num
            for i in range(len(roots)):
                if mask&(1<<i): counts[i]+=num
            for (a,b),d in zip(pairs,deltas):
                x,y=bool(mask&(1<<a)),bool(mask&(1<<b))
                if x and y: d["shared"]+=num
                elif x: d["removed"]+=num
                elif y: d["added"]+=num
        need(total==summary["nodes"] and all(counts[i]==summary["per_root"][n]["nodes"] for i,n in enumerate(roots)),"mask count mismatch")
        need(counts[:4]==[207825,207835,207845,207837],"accepted parent closure changed")
        expected_edges=[8747620,8749037,8750169,8749267]
        for i,e in enumerate(expected_edges):
            audit=json.loads((out/("audit-"+str(i)+".json")).read_text())
            need(audit["edges"]==e and audit["missing"]==0 and audit["bodyMissing"]==0
                 and audit["collectorUnresolved"]==0 and not audit["nonstandardAxioms"]
                 and not audit["sorryAxInStructuralClosure"] and not audit["sorryAxInBuiltin"]
                 and not audit["unsafeOrPartialNodes"],"accepted parent audit changed")
        native.dump(out/"a2_relative_delta.json",{
            "root_counts":dict(zip(roots,counts)),
            "comparisons":[{"old":roots[a],"new":roots[b],**d} for (a,b),d in zip(pairs,deltas)],
            "observed_masks":{n:masks[n] for n in '''+repr(observed)+'''},
            "human_assembly_verified":False})
''')
    q.__file__ = str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__ == "__main__":
    main()

# RESUME HERE: inspect compute/rh-compact-a2-relative-join-20261129/status.json
# and actual Run116A2RelativeJoin.log, a2_relative_delta.json, five root audits
# on cathedral-research-state. Repair first actual failure; otherwise reconcile
# all named masks and parent deltas. No retirement before complete terminal audit.
# HANDOFF integration, dependency, kernel, theta. Human RH reconstruction OPEN.
