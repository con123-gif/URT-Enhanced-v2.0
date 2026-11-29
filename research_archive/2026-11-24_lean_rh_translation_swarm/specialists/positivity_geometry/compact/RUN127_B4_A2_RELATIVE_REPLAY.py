#!/usr/bin/env python3
"""Positivity RUN127, 29 Nov 2026: authenticated joint B4/A2/relative C.
PREPARED, not yet executed. Compact 72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
7cf933971cff3eb7d48a6923e7741ccce16db415, live ledger and five lightning
checkpoints consulted. Native baseline 46167991747 preserved.

Actual acceleration RUN117 pass: 46219789188, status 856c6f8115b8249b076c3056c5efdeccc9c234ec,
909.86 s, 2026-11-29T03:34:59Z. Joint A2/relative C endpoint has 207847 nodes,
8750399 edges, zero missing/bodyMissing/collectorUnresolved, three standard axioms,
no sorry or unsafe; audit d192b1a66bb605f076c5de586361e27af85534f1.
Union 13b19ef2a2dadac7b107bd9049bea473300c5a07, delta
d67d4aa0b3cdf66eb4d2c34c53f0831fe65c5828, guards
327841a79bd1f2064ae7a103806991e2441b0f82.
Executed independent JS reconciliation: all five root counts and five pair deltas,
55 true guards, five corrupted controls rejected. Old signed reciprocal height and
volume_iota_eq_prod_liftVolume mask 7, absent from accepted A2/relative terminal;
generic cost helpers and first signed height remain. Baseline to joint:
45 old-only, 67 new-only, net +22. No claim deep mathematics deleted.
Six unique runner anchors and five RUN126 axiom probes inspected.
Previous B4 star pass 46213521256: 206956 nodes, 8695277 edges, unchanged.

Dynamic search: RUN126 shared candidate can now use accepted A2/relative parent.
Do not reopen arithmetic or cold-build. Theta 815cde37 and Landau 7df92647
prepare independent, overlapping B4 routes; retain both until native acceptance.
Do not prematurely combine unverified variants or count their cuts. The shortest
current checked path is the accepted parents, then exactly five RUN126 transports
using the same D, q, y, delta, signed heights. Reuse shared authenticated replay;
seven-root membership compares old terminal, parents, B4 star and new terminal.
Observe all old rank/energy paths; no global retirement before full audit.
No new local Lean or rh_scan/prune/reduce/auto/frontier run. No general O(N)
proof-discovery claim. Independent human A1-C3 reconstruction remains OPEN.
"""
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
SWARM=HERE.parents[2]
sys.path.insert(0,str(SWARM/"specialists"/"on_acceleration"/"compact"))
import RUN117_A2_RELATIVE_REPLAY as parent
q=parent.q

def configure():
    q.req(q.queue.blob(Path(parent.__file__)) ==
          "c8b4878552d9894f8278216f3f1edf9e10777f2d","changed accepted parent driver")
    parent.configure()
    stages=[
        dict(path="specialists/positivity_geometry/compact/RUN121_RAW_TO_FITS_CORE.lean",
             module="Run121RawToFits",guard="RUN110_B3_FITS_GUARDS_OK",
             sha="4521409ef311110e88a12c7b879601cb7e0254fb",
             probes=["Filling.raw_linkEnergy_fixingSet_run110","Filling.energy_fixingSet_le_run110",
                     "Filling.sum_le_of_positive_type_run110","Filling.Fits.exists_translate_finrank_comap_le_run110"]),
        dict(path="specialists/positivity_geometry/compact/RUN122_B4_ENOUGH_TRANSPORT.lean",
             module="Run122B4Enough",guard="RUN122_B4_ENOUGH_GUARDS_OK",
             sha="f405ecd223c68f680e681875490f37a58c1ad299",
             probes=["Data.ramifiedColumns_fill_rows_run122","Data.finrank_rows_ne_zero_run122",
                     "Data.enough_forms_run122"]),
        dict(path="specialists/positivity_geometry/compact/RUN124_B4_STAR_JOIN.lean",
             module="Run124B4Star",guard="RUN124_B4_STAR_GUARDS_OK",
             sha="f9d6b68cac74b2bd93f49f91971ec3f7e229e06a",
             probes=["Data.exists_family_covolumeSq_le_run124","run124_b4_squared_star"]),
        dict(path="specialists/positivity_geometry/compact/RUN126_B4_A2_RELATIVE_JOIN.lean",
             module="Run126B4A2RelativeJoin",guard="RUN126_A2_B4_RELATIVE_GUARDS_OK",
             sha="33d5275cdf302b991f81df751e6b3df68448356e",
             probes=["Data.run126_a2_b4_family","run126_a2_b4_relative_star",
                     "run126_a2_b4_relative_primeError","run126_a2_b4_relative_right_half",
                     "run126_a2_b4_relative_zeta_line"])]
    q.req(not set(s["module"] for s in stages)&set(s["module"] for s in q.STAGES),
          "duplicate native stage")
    q.STAGES+=stages
    q.req(q.ROOTS[-1]=="run116_a2_relative_zeta_line","changed parent root order")
    q.ROOTS+=["run124_b4_squared_star","run126_a2_b4_relative_zeta_line"]
    old=["Data.enough_forms","Data.finrank_rows_ne_zero","Data.run114_a2_family",
         "run116_a2_relative_star","run116_a2_relative_primeError",
         "run116_a2_relative_right_half","run116_a2_relative_zeta_line"]
    q.REQUIRED=[n for n in q.REQUIRED if n not in old]+stages[0]["probes"]+stages[1]["probes"]+stages[3]["probes"]
    q.BANNED+=["run116_a2_relative_zeta_line"]
    observed=old+["Data.ramifiedColumns_fill_rows","Filling.Fits.exists_translate_finrank_comap_le",
                  "Filling.energy_fixingSet_le","Filling.sum_le_of_positive_type",
                  "Data.finrank_rows_le_mass","Filling.sieve","Data.short_forms",
                  "Data.exists_family_covolumeSq_le","Data.heightLe_volume_ratio_sq",
                  "Data.volume_iota_eq_prod_liftVolume","Data.heightLe_volume_rows",
                  "Data.CostsSquares.mul","Data.dep96_relative_C"]
    q.TAIL=q.once(q.TAIL,'"Run116A2RelativeJoin",roots,rawgraph','"Run126B4A2RelativeJoin",roots,rawgraph')
    q.TAIL=q.once(q.TAIL,'        masks={n:0 for n in wanted}',
                  '        wanted.update('+repr(observed)+')\n        masks={n:0 for n in wanted}')
    q.TAIL=q.once(q.TAIL,'pairs=[(0,4),(1,4),(2,4),(3,4),(2,3)]',
                  'pairs=[(0,6),(1,6),(2,6),(3,6),(4,6)]')
    q.TAIL=q.once(q.TAIL,'counts[:4]==[207825,207835,207845,207837]',
                  'counts[:6]==[207825,207835,207845,207837,207847,206956]')
    q.TAIL=q.once(q.TAIL,'expected_edges=[8747620,8749037,8750169,8749267]',
                  'expected_edges=[8747620,8749037,8750169,8749267,8750399,8695277]')
    q.TAIL=q.once(q.TAIL,'native.dump(out/"a2_relative_delta.json",',
                  'native.dump(out/"a2_b4_relative_delta.json",')
    anchor='        state.update(all_requested_checks_ok=True,graph_receipt=summary,'
    q.TAIL=q.once(q.TAIL,anchor,
                  '        native.dump(out/"b4_surviving_paths.json", {"masks":{n:masks[n] for n in '+repr(observed)+'},'
                  '"terminal_bit":terminal,"human_assembly_verified":False})\n'+anchor)
    q.__file__=str(Path(__file__).resolve())

def main():
    configure()
    q.main()

if __name__=="__main__":
    main()

# RESUME HERE: inspect actual compute/rh-compact-b4-a2-relative-join-20261129/status.json
# and Run126B4A2RelativeJoin.log; if passed, reconcile seven-root graph and
# b4_surviving_paths.json; otherwise repair first actual diagnostic only.
# HANDOFF integration/acceleration/theta/Landau/dependency/audit.
