#!/usr/bin/env python3
"""RUN121: isolate four clean core probes from RUN118 optional failure.
Prepared; do not report PASS until actual receipts. Reuse authenticated cache.
No original theorem shortcut or terminal-deletion claim.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def main():
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    q.STAGES = [dict(path="specialists/positivity_geometry/compact/RUN121_RAW_TO_FITS_CORE.lean",
        module="Run121RawToFits", guard="RUN110_B3_FITS_GUARDS_OK",
        sha="4521409ef311110e88a12c7b879601cb7e0254fb",
        probes=["Filling.raw_linkEnergy_fixingSet_run110",
                "Filling.energy_fixingSet_le_run110", "Filling.sum_le_of_positive_type_run110",
                "Filling.Fits.exists_translate_finrank_comap_le_run110"])]
    q.ROOTS = ["Filling.Fits.exists_translate_finrank_comap_le"] + q.STAGES[0]["probes"]
    q.REQUIRED = ["Filling.raw_linkEnergy_fixingSet_run110",
                  "Filling.energy_fixingSet_le_run110",
                  "Filling.sum_le_of_positive_type_run110",
                  "Filling.Fits.exists_translate_finrank_comap_le_run110",
                  "Filling.sieve", "Filling.IsFillingLevel.sum_blocks_le_topKernel",
                  "Filling.IsFillingLevel.exists_finite_sieveSystem",
                  "Filling.energy_le_of_linkEnergy_le"]
    q.BANNED = ["Filling.energy_fixingSet_le", "Filling.sum_le_of_positive_type",
                "Filling.Fits.exists_translate_finrank_comap_le", "New.grh",
                "riemannHypothesis"]
    q.TAIL = q.once(q.TAIL, '"EditorSquaredStarNativeEndpoint"', '"Run121RawToFits"')
    q.TAIL = q.once(q.TAIL, "native joined candidate retains original A/B suppliers",
        "local Fits caller only; raw and crude suppliers retained, no terminal or human proof closure")
    q.__file__ = str(Path(__file__).resolve())
    q.main()

if __name__ == "__main__":
    main()
