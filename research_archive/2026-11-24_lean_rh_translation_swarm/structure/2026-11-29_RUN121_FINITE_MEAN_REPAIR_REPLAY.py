#!/usr/bin/env python3
"""RUN121: actual finite mean native diagnostic repair.
Read latest mission/spine/ledger, five URT checkpoints, relevant B manuscript,
AGENTS, SWARM, HANDOFF, expansion, research state/protocol and CI summary.
Baseline 46167991747 completed success; preserve existing endpoints.
RUN120 actual run 46215981698 failed after 168.4 s (status
67eeee5a9c5b5dde0335e41bdda0ec65cb9a4604); log
e7529dfbc5703dd7b0d2f70c4da1ca7dc05f5b83. Pointwise stage produced
olean and the central mean printed standard axioms. The second theorem
failed due to classical decide at Fin 2 and ambiguous norm_natCast;
its sorryAx and guard failure are real, not accepted. No graph yet.
Dynamic choice: backtrack from computational decide, replace it by
modular arithmetic on Fin.val (no classical reduction); qualify
Complex.norm_natCast. Reuse the same pointwise/mean/trace states and
three-root graph guards, unchanged theorem statements. Do not restart
the geometric route or pretend hNorm is supplied. No new Lean test.
RESUME HERE: inspect compute/rh-compact-urt-finite-mean-repair-20261129
on cathedral-research-state; if accepted, move to native Fourier/Krylov
hNorm supplier (RUN113, RUN115-116). Otherwise repair first new error.
The following retained RUN120 doc is historical, not fresh tests.

29 November 2026. PREPARED, not compiled. Credit Alpöge, Sernau,
Anthropic collaborators and Claude. Compact pin
72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.

Preflight mission c894234c49cf82dac100631755fe71fc01127a7b,
live spine 7cf933971cff3eb7d48a6923e7741ccce16db415,
ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e,
human manuscript 619ae01be98c32e053eef1c8bcd44ccddd0664e7 (B),
five lightning checkpoints and lane protocols consulted. Baseline
46167991747 actual audit d37774def985d483a16867f2a034044b61da829c:
207825 nodes, 8747620 edges, zero missing, 3 standard axioms,
no sorryAx or unsafe/partial. Preserve that and later terminal baselines.
RUN118 status d311d5bf41abb5dfd3a27632532685d2fb9ed2b4 reports
returncode 0, 330.59 s. RUN119 immutable conditional theorem is
9e02162c8734b4c8ed37f4a33ade742bcea480ae. The original Moments.lean
ec2cb964ede0d5eeae41a077dc6dbfface9c0444 lines 38-100 and parallel
noncompact 05ebe97ed1068478917a25ae4afd41be63b839a4 lines 1033-1074
were independently reread. Both preserve centrality and self-adjoint
idempotence. The finite mean argument is not new by itself.

Dynamic path: the pointwise proof is already replayed; reuse its exact
source in one authenticated environment, no separate cold build.
Reject another geometric bound or an unconditional replacement using
hNorm as an axiom. Queue conditional theorem with old and pointwise
controls. Recompute after isolating its only additional mathematical
norm supplier: RUN115 (115.4) and RUN116 split-character identification.
For native scalar formalization avoid the logarithm/exponential detour.

New exact budget lemma (human derivation, not Lean replay):
Under RUN115's premises q >= b^10, r <= b, m >= r+2, b >= 1000,
and f <= b/1000, put u=r/q, t=(2r+1)/q, v=u+2t=(5r+2)/q.
RUN115 gives N_local <= (1+u)/(1-t)^2 for both middle pairings.
Since 0 <= v < 1, 1+u <= 1/(1-u).
The three-factor product inequality prod(1-a_j) >= 1-sum a_j
for a_j in [0,1] gives (1-u)(1-t)^2 >= 1-v > 0.
Consequently N_local <= 1/(1-v).
For the SAME chosen-level product (RUN116), norm factorization
gives N_total <= prod (1-v_w)^(-1) <= 1/(1-sum v_w).
The sum is <= f(5b+2)/b^10 <= 7/(1000 b^8) < 1/2.
Hence N_total < 2 directly, without log or exp and even for f=0.
The product inequality follows by induction: (1-A)(1-a) =
1-(A+a)+Aa; alternatively use prod in [0,1] and induction on
1-prod <= sum, so no sign assumption on 1-sum is needed until inversion.
Strict positivity of denominators is essential; q=5r+2 excluded.
This only simplifies the last scalar adapter, not the missing finite
norm native proof or split-character identification.

Actual exact integer regression in tool runtime: 80 comparisons of
(1+r/q)/(1-(2r+1)/q)^2 <= 1/(1-(5r+2)/q) after clearing positive
denominators, r=1..20, q=5r+3,10r+11,1000r+13,10^30;
20 boundary denominator zero controls. Reproducible via budget_checks.
Five unique RUN108 tail anchors and all three source blob pins checked.
No fresh Lean test or graph audit in this run; pending shared runner.
Graph comparison is local, with different statements; no global cuts,
no general O(N) proof discovery claim. One union pass for masks.

RESUME HERE: inspect compute/rh-compact-urt-finite-mean-20261129/status.json
and outputs/run92/URTFiniteMeanTrace.log plus six_root_comparison.json
on cathedral-research-state. Repair first actual diagnostic if failed;
if accepted, formalize the RUN113 Fourier norm identity with explicit
split-character premises and the RUN115 Krylov estimate, using the
log-free budget above. HANDOFF integration/audit; preserve all suppliers.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "specialists" / "character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def budget_checks():
    count=controls=0
    for r in range(1,21):
        for n in (5*r+3,10*r+11,1000*r+13,10**30):
            assert n>5*r+2
            assert (n+r)*(n-5*r-2) <= (n-2*r-1)**2
            count+=1
        assert (5*r+2)-5*r-2==0
        controls+=1
    assert (count,controls)==(80,20)

def main():
    budget_checks()
    q.req(q.queue.blob(Path(q.__file__))=="5628d69064cde65ee22e5aa043714237c9fee5fc","changed RUN108")
    point="Filling.urt_one_level_bessel_trace"
    new="Filling.urt_re_trace_besselS_le_of_finite_norm"
    mean="Filling.urt_sum_mul_conj_mean"
    old="Filling.re_trace_besselS_le"
    floor="IntegralPlace.IsStdLevel.floorZeroForm_le_main_term"
    amp="Filling.amplitudeSum_besselS_one"
    q.STAGES=[
      dict(path="structure/2026-11-28_RUN117_ONE_LEVEL_BESSEL_TRACE.lean",
           module="URTOneLevelBesselTrace",guard="URT_ONE_LEVEL_TRACE_GUARDS_OK",
           sha="b9bcb35a470c9582f6dcea8bd53ec0f3fc5a2266",probes=[point]),
      dict(path="structure/2026-11-29_RUN121_FINITE_MEAN_REPAIR.lean",
           module="URTFiniteMeanTrace",guard="URT_FINITE_MEAN_TRACE_GUARDS_OK",
           sha="2ff16cc7e74c3e892a548795b529c4a3de3b02a1",probes=[mean,new])]
    q.ROOTS=[old,point,new]
    q.REQUIRED=[amp,point,mean]
    q.BANNED=[old,floor,"New.grh","riemannHypothesis"]
    q.TAIL=q.once(q.TAIL,'"EditorSquaredStarNativeEndpoint"','"URTFiniteMeanTrace"')
    q.TAIL=q.once(q.TAIL,'wanted=set(roots+REQUIRED+BANNED)',
        'wanted=set(roots+REQUIRED+BANNED)\n        histogram={}')
    q.TAIL=q.once(q.TAIL,'row=json.loads(line)',
        'row=json.loads(line)\n                m=row["root_mask"]\n                histogram[m]=histogram.get(m,0)+1')
    q.TAIL=q.once(q.TAIL,'native.dump(out/"six_root_comparison.json",{"checks":checks,"masks":masks,',
        'checks["floor_positive_control"]=masks[BANNED[1]]==1\n        checks["amplitude_all_three"]=masks[REQUIRED[0]]==7\n        checks["pointwise_reused"]=masks[REQUIRED[1]]==6\n        for n in BANNED[2:]: checks[n+":absent_all"]=masks[n]==0\n        native.dump(out/"six_root_comparison.json",{"checks":checks,"masks":masks,"histogram":histogram,')
    q.TAIL=q.once(q.TAIL,"native joined candidate retains original A/B suppliers",
        "conditional finite norm caller only; no complete statement replacement, quantitative premise and terminal audit remain open")
    q.__file__=str(Path(__file__).resolve())
    q.main()

if __name__=="__main__":
    main()
