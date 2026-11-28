#!/usr/bin/env python3
"""Positivity RUN123: authenticated RUN122 B4 caller replay.
28 November 2026; compact 72fead102f663d5c7a407964a13dc0cf9d977207.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Mission c894234c, spine 9740bf58, ledger ff05be6e, lightning checkpoints
99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c reviewed.

RUN121 actual comparison blob 5bf3b376afcf517a52e37a0ef838b187710feef6
has all 18 guards true; local native B3 path accepted. RUN122 source
f405ecd223c68f680e681875490f37a58c1ad299 is prepared, not yet replayed.
No existing RUN122 B4 registry job at preflight. State path 404.
Dynamic search: raw chain accepted; do not repeat its five-root graph.
Theta RUN116 (3a3012e6) transports a different mass supplier, not the
new B3 chain; keep it as a viable alternative, do not overwrite or
prematurely join its same-context spread. The next dependency is the
actual enough_forms caller; its three proof-only transports share the
same D, c, native mass, ramifying operator and projectedPoincare.
Recompile only the needed local modules in the existing authenticated
RUN108/RUN102 environment; export a single union of paired actual B4 roots.
Recompute pair reachability deltas in ONE pass over membership, including
numeric names; do not scan the graph separately for each proposed cut.
Old names remain observable, not arbitrarily forbidden. Guard exact
original types, direct suppliers, all new axioms and RH shortcut absence.
No claim of O(N) proof discovery, new Lean PASS, or terminal retirement.
RESUME HERE: inspect compute/rh-compact-b4-enough-20261128/status.json and
outputs/run92/six_root_comparison.json. On actual successful audit send
the enough_forms replacement and paired counts to integration for the
star with the same D. On failure use first actual diagnostic. Do not
repeat the accepted RUN121 graph or cold build. HANDOFF integration/audit.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def main():
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc","changed RUN108")
    q.STAGES = [
      dict(path="specialists/positivity_geometry/compact/RUN121_RAW_TO_FITS_CORE.lean",
           module="Run121RawToFits",guard="RUN110_B3_FITS_GUARDS_OK",
           sha="4521409ef311110e88a12c7b879601cb7e0254fb",
           probes=["Filling.raw_linkEnergy_fixingSet_run110",
                   "Filling.energy_fixingSet_le_run110",
                   "Filling.sum_le_of_positive_type_run110",
                   "Filling.Fits.exists_translate_finrank_comap_le_run110"]),
      dict(path="specialists/positivity_geometry/compact/RUN122_B4_ENOUGH_TRANSPORT.lean",
           module="Run122B4Enough",guard="RUN122_B4_ENOUGH_GUARDS_OK",
           sha="f405ecd223c68f680e681875490f37a58c1ad299",
           probes=["Data.ramifiedColumns_fill_rows_run122",
                   "Data.finrank_rows_ne_zero_run122","Data.enough_forms_run122"])]
    q.ROOTS = ["Data.ramifiedColumns_fill_rows","Data.finrank_rows_ne_zero",
               "Data.enough_forms"] + q.STAGES[1]["probes"]
    q.REQUIRED = q.STAGES[0]["probes"] + q.STAGES[1]["probes"] + [
      "Data.finrank_rows_le_mass","Filling.sieve",
      "Filling.IsFillingLevel.sum_blocks_le_topKernel",
      "Filling.IsFillingLevel.exists_finite_sieveSystem",
      "Filling.energy_le_of_linkEnergy_le"]
    q.BANNED = ["New.grh","riemannHypothesis"]
    q.TAIL = q.once(q.TAIL,'"EditorSquaredStarNativeEndpoint"','"Run122B4Enough"')
    q.TAIL = q.once(q.TAIL,'wanted=set(roots+REQUIRED+BANNED)',
      'wanted=set(roots+REQUIRED+BANNED+["Filling.energy_fixingSet_le","Filling.sum_le_of_positive_type","Filling.Fits.exists_translate_finrank_comap_le"])\n        pairs=[dict(shared=0,old_only=0,new_only=0) for _ in range(3)]')
    q.TAIL = q.once(q.TAIL,'row=json.loads(line)',
      'row=json.loads(line)\n                m=row["root_mask"]\n                for i,c in enumerate(pairs):\n                    a,b=bool(m&(1<<i)),bool(m&(1<<(i+3)))\n                    if a and b: c["shared"]+=1\n                    elif a: c["old_only"]+=1\n                    elif b: c["new_only"]+=1')
    q.TAIL = q.once(q.TAIL,'native.dump(out/"six_root_comparison.json",{"checks":checks,"masks":masks,',
      'for n in REQUIRED[:4]+[roots[3]]:\n            checks[n+":new_B4_all"]=masks[n]&56==56\n        checks[roots[4]+":new_positive_and_enough"]=masks[roots[4]]&48==48\n        for n in BANNED:\n            checks[n+":absent_all_roots"]=masks[n]==0\n        paired={roots[i]:dict(pairs[i],replacement=roots[i+3],net=pairs[i]["new_only"]-pairs[i]["old_only"]) for i in range(3)}\n        native.dump(out/"six_root_comparison.json",{"checks":checks,"masks":masks,"paired_counts":paired,')
    q.TAIL = q.once(q.TAIL,"native joined candidate retains original A/B suppliers",
      "local B4 caller transport; original mass and arithmetic suppliers retained; no terminal or human closure")
    q.__file__ = str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
