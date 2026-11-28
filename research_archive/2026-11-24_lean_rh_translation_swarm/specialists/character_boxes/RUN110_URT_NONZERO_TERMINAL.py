#!/usr/bin/env python3
"""RUN110: replay direct chain nonvanishing at the exact terminal root.
Prepared, not executed. Use RUN108's authenticated cache and strict graph
export, preserving verified RUN109. No full human proof closure.
"""
from pathlib import Path
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def main():
    q.req(q.queue.blob(Path(q.__file__)) ==
          "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    q.STAGES = [
        dict(path="integration/2026-11-28_URT_NATIVE_ENDPOINT_FALLBACK.lean",
             module="URTNativeEndpointFallback",
             guard="URT_NATIVE_ENDPOINT_GUARDS_OK",
             sha="1e2430169b5806ae30cc0758d1575b6e7ee1a730",
             probes=["urt_native_primeError","urt_native_right_half",
                     "urt_native_reflection","urt_native_zeta_line"]),
        dict(path="integration/2026-11-28_URT_DIRECT_CHAIN_NONZERO.lean",
             module="URTDirectChainNonzero", guard="URT_NONZERO_GUARDS_OK",
             sha="da755b6ca49f64b39a6c97c120ceb68b8f956cb8",
             probes=["Data.urt_chain_volume_ne_zero","Data.urt_direct_nonzero_integral_forms_long"]),
        dict(path="integration/2026-11-28_URT_NONZERO_TERMINAL_TRANSPORT.lean",
             module="URTNonzeroTerminalTransport", guard="URT_NONZERO_JOIN_GUARDS_OK",
             sha="ca3e813dccd3f3f294066963586facc501418298",
             probes=["urt_nonzero_star","urt_nonzero_primeError",
                     "urt_nonzero_right_half","urt_nonzero_zeta_line"])
    ]
    q.ROOTS = ["Data.run90_squared_witness_integral_forms_long",
               "Data.urt_direct_nonzero_integral_forms_long",
               "run91_squared_star_inequality","urt_nonzero_star",
               "urt_native_zeta_line","urt_nonzero_zeta_line"]
    q.REQUIRED = ["Data.urt_chain_volume_ne_zero",
        "Data.urt_direct_nonzero_integral_forms_long","urt_nonzero_star",
        "urt_nonzero_primeError","urt_nonzero_right_half","urt_native_reflection",
        "Data.exists_family_covolumeSq_le","Data.finrank_rows_ne_zero",
        "Data.heightLe_volume_rows","Data.heightLe_volume_ratio_sq",
        "Data.volume_iota_eq_prod_liftVolume","Data.remainder_eq","exists_data",
        "IsPolar.exists_window_sub_mul_le","entireL_ne_zero_of_primeError_le"]
    q.BANNED = ["Data.run90_squared_witness_integral_forms_long",
                "run91_squared_star_inequality","urt_native_primeError",
                "urt_native_right_half","urt_native_zeta_line",
                "New.grh","New.zeta_zeros_on_line","star_inequality",
                "riemannHypothesis","riemannZeta_eq_zero_re","run91_original_star_control"]
    q.TAIL=q.once(q.TAIL,'"EditorSquaredStarNativeEndpoint"','"URTNonzeroTerminalTransport"')
    q.TAIL=q.once(q.TAIL,"native joined candidate retains original A/B suppliers",
                  "direct nonvanishing C; quantitative factorisation retained; baseline versus new terminal")
    q.__file__=str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
