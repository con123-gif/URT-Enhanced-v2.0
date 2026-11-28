#!/usr/bin/env python3
"""RUN109: shortest native endpoint join in the existing RUN108 job.
28 Nov 2026. Prepared, not native replay. Preserve RUN108 and RUN102.
Use exact original analytic bodies, not upstream Main or its theorem.
Credit Alpoge, Sernau, Claude and collaborators. Original deep A/B/C retained.
"""
from pathlib import Path
import RUN108_URT_NATIVE_ENDPOINT_JOIN as previous

HERE=Path(__file__).resolve().parent
def main():
    previous.req(previous.queue.blob(Path(previous.__file__))==
        "5628d69064cde65ee22e5aa043714237c9fee5fc","changed RUN108")
    previous.STAGES=[{
        "path":"integration/2026-11-28_URT_NATIVE_ENDPOINT_FALLBACK.lean",
        "module":"URTNativeEndpointFallback",
        "guard":"URT_NATIVE_ENDPOINT_GUARDS_OK",
        "sha":"1e2430169b5806ae30cc0758d1575b6e7ee1a730",
        "probes":["urt_native_primeError","urt_native_right_half",
                  "urt_native_reflection","urt_native_zeta_line"]
    }]
    previous.ROOTS=["Data.run90_squared_witness_integral_forms_long",
        "run91_original_star_control","run91_squared_star_inequality",
        "urt_native_primeError","urt_native_right_half","urt_native_zeta_line"]
    previous.REQUIRED=["Data.run90_squared_witness_integral_forms_long",
        "run91_squared_star_inequality","urt_native_primeError",
        "urt_native_right_half","urt_native_reflection",
        "Data.exists_family_covolumeSq_le","Data.finrank_rows_ne_zero",
        "Data.heightLe_volume_rows","Data.heightLe_volume_ratio_sq",
        "Data.remainder_eq","exists_data","IsPolar.exists_window_sub_mul_le",
        "entireL_ne_zero_of_primeError_le"]
    previous.BANNED=["New.grh","New.zeta_zeros_on_line","star_inequality",
        "riemannHypothesis","riemannZeta_eq_zero_re","run91_original_star_control"]
    previous.TAIL=previous.once(previous.TAIL,
        '"EditorSquaredStarNativeEndpoint"','"URTNativeEndpointFallback"')
    previous.TAIL=previous.once(previous.TAIL,
        "native joined candidate retains original A/B suppliers",
        "direct native endpoint candidate retains original A/B/C suppliers")
    # The outer runner must invoke this wrapper, not the previous driver.
    # HERE, OLD, OUTER and all authentication constants were already resolved
    # by RUN108 before this assignment.
    previous.__file__=str(Path(__file__).resolve())
    previous.main()
if __name__=="__main__":main()
