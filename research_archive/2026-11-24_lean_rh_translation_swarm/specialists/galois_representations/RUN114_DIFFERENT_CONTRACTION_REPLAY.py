#!/usr/bin/env python3
"""RUN114: native different contraction, exact source and root checks."""
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def main():
    path = "specialists/galois_representations/RUN114_COMPACT_DIFFERENT_CONTRACTION.lean"
    probe = "RHGaloisRun113.degree_mem_of_different_le_map"
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    q.STAGES = [dict(path=path, module="GaloisDifferentContraction",
        guard="RUN114_DIFFERENT_CONTRACTION_GUARDS_OK",
        sha="b0231497e28683ea345ea89ca02f9bfafd6b8c9d", probes=[probe])]
    q.ROOTS = [probe]
    q.REQUIRED = [probe, "differentialIdeal_le_iff",
        "FractionalIdeal.coe_extendedHom_eq_span",
        "FractionalIdeal.extendedHom_coeIdeal_eq_map",
        "FractionalIdeal.mem_div_iff_of_ne_zero",
        "Algebra.trace_algebraMap"]
    q.BANNED = ["selmerZ1.finite_unramified_cocycles",
                "New.grh", "riemannHypothesis", "star_inequality"]
    q.TAIL = q.once(q.TAIL, '"EditorSquaredStarNativeEndpoint"',
                   '"GaloisDifferentContraction"')
    q.TAIL = q.once(q.TAIL,
        "native joined candidate retains original A/B suppliers",
        "single different contraction leaf; no Selmer or RH replacement")
    q.__file__ = str(Path(__file__).resolve())
    q.main()

if __name__ == "__main__":
    main()
