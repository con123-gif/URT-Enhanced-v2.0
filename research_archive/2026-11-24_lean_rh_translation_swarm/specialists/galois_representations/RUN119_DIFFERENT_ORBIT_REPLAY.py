#!/usr/bin/env python3
"""Galois RUN119, 29 November 2026. Prepared native replay, NOT a new PASS.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Read mission c894234c49cf82dac100631755fe71fc01127a7b, spine
7cf933971cff3eb7d48a6923e7741ccce16db415, ledger 20e7d7685c4050dfb94dcf15b1e1cd0d57acfa3a
and five checkpoints 99916ed1,52b7e4ba,e3ffa251,d1222a0c,da755b6c.
RUN116 status 7fa8f9a34fc469f39dab725b49109457e9751ad4 actually reread:
pass, exit 0, 240.89s, 46216807527. Preserve prior baseline 46167991747.
Current integration RUN127 and editor RUN128 are separate callers.

Dynamic route: accepted factor witness reduces remaining obligations to
one common symmetry transport. RUN117 and RUN118 share the same context.
Rather than create another fractional-ideal or prime action construction,
test those exact modules together. Reuse prior authenticated runner,
retain factor-count roots and compare local membership. No native
rh_prune/auto execution or general O(N) proof-search claim here.
The older modules have explicit guard markers; RUN117/118 do not.
Their named axiom lines are only log-presence guards, NOT independent
proof guards; the runner must additionally check compiler exit, all
requested axiom probes, and complete graph with required/forbidden masks.

Human downstream junction, under finite Galois number-field hypotheses:
write n=[L:K], T finite ramified support in K and q product of rational
primes below T. For P over p in T, the candidate root gives
d_P < e_P*(v_p(n)+1) <= v_P(nq) (v_p(q)>=1).
For P outside T, d_P=0 by unramifiedness. Thus D divides (nq)O_L
at every prime, and N(D) divides (nq)^[L:Q] as positive integers.
This uses norm multiplicativity and integral ideal quotient; no
independent prime-by-prime norm bound or new ramification constant.
Tower discriminant gives absDisc(L) <= absDisc(K)^n*(nq)^[L:Q].
With n<=|V| this is the exact RUN116 uniform Hermite bound.
Do not infer native support/norm transport from the factor root:
those and fixed field/inertia and actual Selmer caller remain open.

RESUME HERE: inspect state branch compute/rh-compact-galois-different-orbit-20261129/status.json
and first actual module diagnostic or complete root audit; on success
connect factor bound to native different norm and unramified support.
No terminal cut. HANDOFF TO integration/editor/audit: local C1 only.
"""
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def main():
    a="RHGaloisRun113.degree_mem_of_different_le_map"
    b="RHGaloisRun115.exists_different_count_lt_of_degree_notMem"
    c="RHGaloisRun115.different_count_lt_of_uniform"
    d="RHGaloisRun117.count_eq_of_fixed_orbit"
    e="RHGaloisRun117.different_count_lt_of_fixed_orbit"
    f="RHGaloisRun118.different_mem_transport"
    g="RHGaloisRun118.actual_galois_factor_bound"
    q.req(q.queue.blob(Path(q.__file__))=="5628d69064cde65ee22e5aa043714237c9fee5fc","changed RUN108")
    q.STAGES=[
        dict(path="specialists/galois_representations/RUN114_COMPACT_DIFFERENT_CONTRACTION.lean",
             module="GaloisDifferentContraction",guard="RUN114_DIFFERENT_CONTRACTION_GUARDS_OK",
             sha="b0231497e28683ea345ea89ca02f9bfafd6b8c9d",probes=[a]),
        dict(path="specialists/galois_representations/RUN115_COMPACT_DIFFERENT_FACTOR_BOUND.lean",
             module="GaloisDifferentFactorBound",guard="RUN115_DIFFERENT_FACTOR_BOUND_GUARDS_OK",
             sha="eceb2a3ce784dc925e52cbf3f8b644b24acf0bf3",probes=[b,c]),
        dict(path="specialists/galois_representations/RUN117_COMPACT_DIFFERENT_ORBIT.lean",
             module="GaloisDifferentOrbit",guard=e,
             sha="2f9fcae31b8a9926d48b3d55c3442584c00da0ff",
             probes=[d,"RHGaloisRun117.idealMapMulEquiv",e]),
        dict(path="specialists/galois_representations/RUN118_COMPACT_DIFFERENT_MEMBERSHIP_ORBIT.lean",
             module="GaloisDifferentMembershipOrbit",guard=g,
             sha="4978353e4357bc8a59fddc3d2801206d68ecbbf6",
             probes=["RHGaloisRun118.one_mem_transport","RHGaloisRun118.dual_mem_transport",
                     "RHGaloisRun118.mem_different_iff_predicate",f,
                     "RHGaloisRun118.map_different_fixed","RHGaloisRun118.map_base_ideal_fixed",g])
    ]
    q.ROOTS=[a,b,c,d,e,f,g]
    q.REQUIRED=[a,b,d,e,f,g,"RHGaloisRun118.map_different_fixed",
                "RHGaloisRun118.map_base_ideal_fixed",
                "differentialIdeal_le_iff","FractionalIdeal.mem_div_iff_of_ne_zero",
                "Algebra.trace_algebraMap"]
    q.BANNED=["selmerZ1.finite_unramified_cocycles","New.grh","riemannHypothesis","star_inequality"]
    q.TAIL=q.once(q.TAIL,'"EditorSquaredStarNativeEndpoint"','"GaloisDifferentMembershipOrbit"')
    q.TAIL=q.once(q.TAIL,"native joined candidate retains original A/B suppliers",
                   "seven local relative different roots, no Selmer or RH replacement")
    q.__file__=str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
