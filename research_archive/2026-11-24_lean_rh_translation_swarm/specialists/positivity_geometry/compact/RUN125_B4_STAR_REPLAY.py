#!/usr/bin/env python3
"""Positivity RUN125, 29 Nov 2026: actual B4 family/star replay.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Mission c894234c, spine 9740bf58, ledger ff05be6e; five lightning
checkpoints 99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c read.
RUN123 accepted, RUN124 source f9d6b68c prepared. No prior B4 star job
in registry at preflight. Latest peers: audit 5e77fbff (same-q marked
index), theta f589b2ee (exact spread type), URT 81d9fba3 (conditional
finite mean trace), and editor aa8b9f3c (paired C scalar repair).
Keep those alternative routes and all original deep arithmetic suppliers.
Dynamic choice: after B4 verification, both family and row-positivity
edges converge at the same D star; verify both together rather than
replay the B3 graph or duplicate the peer mass route. Exact type checks
are in RUN124, original statements and axioms unchanged if replay succeeds.
One graph export, paired counts from root masks, including numeric names.
Five runner anchor checks and five corrupted-anchor rejections executed
in connector JS; all four source blob pins matched. No local Lean found;
no native scan/prune/reduce/auto/frontier or new theorem PASS claimed.
Observe old B4 paths rather than ban them. Existing RUN109/111 terminal
baseline remains unchanged. No O(N) general proof-search or global deletion.
RESUME HERE: inspect compute/rh-compact-b4-star-20261129/status.json and
outputs/run92/six_root_comparison.json; on acceptance hand the exact
star and paired masks to integration for the endpoint adapter. On
failure repair only the first actual diagnostic. Human A1-C3 still open.
HANDOFF: integration/audit.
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
                   "Data.finrank_rows_ne_zero_run122","Data.enough_forms_run122"]),
      dict(path="specialists/positivity_geometry/compact/RUN124_B4_STAR_JOIN.lean",
           module="Run124B4Star",guard="RUN124_B4_STAR_GUARDS_OK",
           sha="f9d6b68cac74b2bd93f49f91971ec3f7e229e06a",
           probes=["Data.exists_family_covolumeSq_le_run124",
                   "run124_b4_squared_star"])]
    q.ROOTS = ["Data.exists_family_covolumeSq_le","run91_squared_star_inequality"] + q.STAGES[2]["probes"]
    q.REQUIRED = q.STAGES[0]["probes"] + q.STAGES[1]["probes"] + q.STAGES[2]["probes"] + [
      "Data.short_forms","Data.run90_squared_witness_integral_forms_long",
      "Data.abs_mainHeight_add_remainder_le","Data.heightLe_volume_rows",
      "Data.heightLe_volume_ratio_sq","Data.finrank_rows_le_mass","Filling.sieve"]
    q.BANNED = ["New.grh","riemannHypothesis"]
    q.TAIL = q.once(q.TAIL,"\"EditorSquaredStarNativeEndpoint\"","\"Run124B4Star\"")
    q.TAIL = q.once(q.TAIL,"wanted=set(roots+REQUIRED+BANNED)","wanted=set(roots+REQUIRED+BANNED+[\"Data.enough_forms\",\"Data.finrank_rows_ne_zero\",\"Data.ramifiedColumns_fill_rows\",\"Filling.Fits.exists_translate_finrank_comap_le\",\"Filling.energy_fixingSet_le\",\"Filling.sum_le_of_positive_type\",\"Data.exists_family_covolumeSq_le\",\"Data.volume_iota_eq_prod_liftVolume\"])\n        pairs=[dict(shared=0,old_only=0,new_only=0) for _ in range(2)]")
    q.TAIL = q.once(q.TAIL,"row=json.loads(line)","row=json.loads(line)\n                m=row[\"root_mask\"]\n                for i,c in enumerate(pairs):\n                    a,b=bool(m&(1<<i)),bool(m&(1<<(i+2)))\n                    if a and b: c[\"shared\"]+=1\n                    elif a: c[\"old_only\"]+=1\n                    elif b: c[\"new_only\"]+=1")
    q.TAIL = q.once(q.TAIL,"native.dump(out/\"six_root_comparison.json\",{\"checks\":checks,\"masks\":masks,","for n in [\"Data.exists_family_covolumeSq_le_run124\",\"Data.enough_forms_run122\",\"Data.short_forms\",\"Filling.Fits.exists_translate_finrank_comap_le_run110\"]:\n            checks[n+\":both_new_roots\"]=masks[n]&12==12\n        for n in BANNED:\n            checks[n+\":absent_all_roots\"]=masks[n]==0\n        paired={roots[i]:dict(pairs[i],replacement=roots[i+2],net=pairs[i][\"new_only\"]-pairs[i][\"old_only\"]) for i in range(2)}\n        native.dump(out/\"six_root_comparison.json\",{\"checks\":checks,\"masks\":masks,\"paired_counts\":paired,")
    q.TAIL = q.once(q.TAIL,"native joined candidate retains original A/B suppliers","B4 family/star join; original arithmetic and C suppliers retained; not terminal closure")
    q.__file__ = str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
