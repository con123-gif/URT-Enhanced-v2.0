#!/usr/bin/env python3
"""RUN111: join two already accepted native routes in the retained C2 cache.
Prepared, not executed. Preserve all prior results and use strict graph export.
"""
from pathlib import Path
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def main():
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    q.STAGES = [
        dict(path="integration/2026-11-28_C1_FINITE_BUDGET_VERIFIED_SOURCE.lean",
             module="C1FiniteBudgetMinimal",guard="RUN92_C1_MINIMAL_OK",
             sha="1fb1b9013462ff0a8124f81b16187d8dae5f3d2d",
             probes=["RHGaloisRun92.finite_weighted_range","RHGaloisRun92.finite_prime_weighted",
                     "RHGaloisRun92.log_le_half_of_two_le","RHGaloisRun92.finite_prime_log_tail",
                     "fit_budget_finite_run92","exists_isFitFamily_finite_late_run92",
                     "exists_isFitFamily_finite_fused_run92","c2_exists_isFitFamily"]),
        dict(path="specialists/galois_representations/RUN103_COMPACT_FINITE_FIT_TO_SQUARED_STAR.lean",
             module="C1FiniteFitSquaredStar",guard="RUN103_ORIGINAL_INTERFACES_OK",
             sha="a5729ddf68e323d53a64910ff1f8fb5935eb886d",
             probes=["Data.run103_finite_integral_forms_long","run103_finite_squared_star"]),
        dict(path="integration/2026-11-28_URT_NATIVE_ENDPOINT_FALLBACK.lean",
             module="URTNativeEndpointFallback",guard="URT_NATIVE_ENDPOINT_GUARDS_OK",
             sha="1e2430169b5806ae30cc0758d1575b6e7ee1a730",
             probes=["urt_native_primeError","urt_native_right_half",
                     "urt_native_reflection","urt_native_zeta_line"]),
        dict(path="integration/2026-11-28_URT_DIRECT_CHAIN_NONZERO.lean",
             module="URTDirectChainNonzero",guard="URT_NONZERO_GUARDS_OK",
             sha="da755b6ca49f64b39a6c97c120ceb68b8f956cb8",
             probes=["Data.urt_chain_volume_ne_zero","Data.urt_direct_nonzero_integral_forms_long"]),
        dict(path="integration/2026-11-28_URT_NONZERO_TERMINAL_TRANSPORT.lean",
             module="URTNonzeroTerminalTransport",guard="URT_NONZERO_JOIN_GUARDS_OK",
             sha="ca3e813dccd3f3f294066963586facc501418298",
             probes=["urt_nonzero_star","urt_nonzero_primeError","urt_nonzero_right_half","urt_nonzero_zeta_line"]),
        dict(path="integration/2026-11-28_URT_FINITE_NONZERO_TERMINAL.lean",
             module="URTFiniteNonzeroTerminal",guard="URT_FINITE_NONZERO_JOIN_OK",
             sha="74625df3fb2d0f2687189c1d85448a24cdd57969",
             probes=["Data.urt_finite_nonzero_C","urt_finite_nonzero_star",
                     "urt_finite_nonzero_primeError","urt_finite_nonzero_right_half",
                     "urt_finite_nonzero_zeta_line"])
    ]
    q.ROOTS = ["urt_native_zeta_line","urt_nonzero_zeta_line",
               "run103_finite_squared_star","Data.run103_finite_integral_forms_long",
               "Data.urt_finite_nonzero_C","urt_finite_nonzero_zeta_line"]
    q.REQUIRED = ["Data.urt_chain_volume_ne_zero","Data.urt_finite_nonzero_C",
        "urt_finite_nonzero_star","urt_finite_nonzero_primeError","urt_finite_nonzero_right_half",
        "exists_isFitFamily_finite_fused_run92","fit_budget_finite_run92",
        "c2_exists_mFoldTwist_selmerLengthLe","denominatorLe_rowBudget",
        "Data.exists_family_covolumeSq_le","Data.finrank_rows_ne_zero",
        "Data.heightLe_volume_rows","Data.heightLe_volume_ratio_sq",
        "Data.volume_iota_eq_prod_liftVolume","Data.remainder_eq","exists_data",
        "IsPolar.exists_window_sub_mul_le","entireL_ne_zero_of_primeError_le","urt_native_reflection"]
    q.BANNED = ["exists_isFitFamily","c2_exists_isFitFamily",
        "exists_mFoldTwist_selmerLengthLe","HeightLe.nonneg",
        "Data.run90_squared_witness_integral_forms_long",
        "Data.urt_direct_nonzero_integral_forms_long","Data.run103_finite_integral_forms_long",
        "run103_finite_squared_star","run91_squared_star_inequality",
        "urt_nonzero_star","urt_nonzero_zeta_line","urt_native_zeta_line",
        "New.grh","New.zeta_zeros_on_line","star_inequality",
        "riemannHypothesis","riemannZeta_eq_zero_re"]
    q.TAIL=q.once(q.TAIL,'"EditorSquaredStarNativeEndpoint"','"URTFiniteNonzeroTerminal"')
    q.TAIL=q.once(q.TAIL,"native joined candidate retains original A/B suppliers",
                  "finite C1 and direct nonzero C joined at terminal; original deep suppliers retained")
    q.__file__=str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
