#!/usr/bin/env python3
"""Actual A2 original-statement and caller replay via authenticated shared cache.
Prepared, not a receipt. No terminal cut or cold-build authorization.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def main():
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed shared runner")
    q.STAGES = [dict(
        path="specialists/on_acceleration/compact/RUN112_ZERO_POWER_A2_BINDER_REPAIR.lean",
        module="Run112ZeroPowerA2",
        guard="A2_RUN111_ZERO_POWER_CALLERS_OK",
        sha="87ee6a9c05d858104d0de848beab949dfc474602",
        probes=["PolyRep.run111_ext_weylEval_zero", "run111_span_isShort_eq_top",
                "Data.run111_span_short_ramifiedColumns", "Data.run111_short_forms"])]
    q.ROOTS = ["span_isShort_eq_top", "Data.span_short_ramifiedColumns",
               "Data.short_forms"] + q.STAGES[0]["probes"]
    q.REQUIRED = q.STAGES[0]["probes"] + ["linearIndependent_nablaBasis",
                  "Data.heightPerRow_le", "Data.ramifyingOp_finrank_comap_and_short"]
    # The old generic determinant lemma may remain through unrelated
    # Schur/Gram suppliers; only its DIRECT use is prohibited in Lean.
    q.BANNED = ["Data.short_forms", "New.grh", "riemannHypothesis"]
    q.TAIL = q.once(q.TAIL, '"EditorSquaredStarNativeEndpoint"', '"Run112ZeroPowerA2"')
    q.TAIL = q.once(q.TAIL, "native joined candidate retains original A/B suppliers",
        "A2 short_forms local caller only; original quantitative suppliers retained; no terminal or human closure")
    q.__file__ = str(Path(__file__).resolve())
    q.main()

if __name__ == "__main__":
    main()
