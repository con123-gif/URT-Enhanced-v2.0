#!/usr/bin/env python3
"""RUN112: isolate the only new scalar-level premise of the hybrid route.
PREPARED, not executed. Reuse authenticated RUN108 cache; do not rebuild.
Keep original prefix determinant and all original proof receipts.
"""
from pathlib import Path
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def main():
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    q.STAGES = [dict(path="integration/2026-11-28_URT_LEVEL_SCALAR_CAP.lean",
        module="URTLevelScalarCap",guard="URT_SCALAR_LEVEL_GUARDS_OK",
        sha="478c61a953575c497ee5a241b1379c678118cc59",
        probes=["Data.urt_tableau_weight_sum_le","Data.urt_scalar_diag_gauge",
                "Data.urt_scalar_diag_integral","Data.urt_fourier_integral_move",
                "Data.urt_fourier_scalar_cap"])]
    # Control is the original determinant theorem, not the new scalar statement.
    q.ROOTS = ["Data.exists_indexDvd_fourierOp_pow","Data.urt_tableau_weight_sum_le",
        "Data.urt_scalar_diag_gauge","Data.urt_scalar_diag_integral",
        "Data.urt_fourier_integral_move","Data.urt_fourier_scalar_cap"]
    q.REQUIRED = ["Data.urt_tableau_weight_sum_le","Data.urt_scalar_diag_gauge",
        "Data.urt_scalar_diag_integral","Data.urt_fourier_integral_move",
        "Data.urt_fourier_scalar_cap","Data.adeleExtension_map_diagN",
        "Data.fourierOp_mem_column","Data.sum_height_mul_kappa_le"]
    q.BANNED = ["Data.exists_indexDvd_fourierOp_pow","one_determinant",
                "Data.integral_forms_long","star_inequality","New.grh",
                "riemannHypothesis"]
    q.TAIL=q.once(q.TAIL,'"EditorSquaredStarNativeEndpoint"','"URTLevelScalarCap"')
    q.TAIL=q.once(q.TAIL,"native joined candidate retains original A/B suppliers",
        "local scalar cap only; no terminal or human proof closure")
    # RUN108 sets a generic join flag; it denotes these local roots only.
    q.__file__=str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
