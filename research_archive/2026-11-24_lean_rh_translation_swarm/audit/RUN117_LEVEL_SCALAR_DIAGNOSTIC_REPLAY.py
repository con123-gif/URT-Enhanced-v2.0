#!/usr/bin/env python3
"""Audit RUN117, 28 November 2026: exact RUN112 repaired scalar replay.
Source-matched audit executed in connector JS: five exact headers, four
unchanged non-gauge bodies, unchanged guard block, four negative controls.
Original 478c61a953575c497ee5a241b1379c678118cc59; repair
32386396d0c8fe33c6c9182e56928cf4b51b06c4. Credit Alpoge, Sernau,
Anthropic collaborators and Claude. Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207.
Mission c894234c49cf82dac100631755fe71fc01127a7b, spine
9740bf583d9b0ea854700851f76b41035b6c0d4b, ledger ff05be6e277abc5f9b955c52e1577d8712f0a86e.
All five URT checkpoints read. Native RUN109 46167991747 and joined
RUN111 46180107827 retained. RUN112 failed 46181377505; no repair replay
registered as of preflight. RUN113 repair being handled by MATH RUN116
46188318028: do not duplicate. RUN115 weighted budget accepted locally,
does not establish the missing scalar cap. Dynamic choice: merge already
checked terminal contexts; backtrack from global orbit-rank obstruction;
recompute resistance at shared scalar supplier, use cached native replay
rather than a new arithmetic reformulation. Strengthen graph guards to
reject old determinant or RH shortcuts in EVERY scalar root, not just
the final cap; original determinant must remain reachable from control.
No native Lean executable or new PASS here. No global dependency deletion.
RESUME HERE: read actual status and compiler/graph receipts of
rh-compact-urt-level-scalar-diagnostic-replay-20261128 on
cathedral-research-state. If accepted, hand off to hybrid integration;
otherwise repair exact compiler diagnostic. Preserve all original graphs.
"""
import re
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "specialists" / "character_boxes"))
import RUN108_URT_NATIVE_ENDPOINT_JOIN as q

def compare_sources():
    old = HERE.parent / "integration/2026-11-28_URT_LEVEL_SCALAR_CAP.lean"
    new = HERE / "2026-11-28_RUN112_LEVEL_SCALAR_DIAGNOSTIC_REPAIR.lean"
    q.req(q.queue.blob(old) == "478c61a953575c497ee5a241b1379c678118cc59", "changed original")
    q.req(q.queue.blob(new) == "32386396d0c8fe33c6c9182e56928cf4b51b06c4", "changed repair")
    def check(a,b):
        marker = "set_option debug.skipKernelTC"
        a,b = a[a.index(marker):],b[b.index(marker):]
        h = lambda s: re.findall(r"^lemma\s+([\s\S]*?) := by$", s, re.M)
        g,n = "lemma Data.urt_scalar_diag_gauge", "lemma Data.urt_scalar_diag_integral"
        return len(h(a)) == 5 and h(a) == h(b) and a[:a.index(g)] == b[:b.index(g)] and a[a.index(n):] == b[b.index(n):]
    a,b = old.read_text(),new.read_text()
    q.req(check(a,b), "changed non-gauge statements or bodies")
    controls = [
        ("lemma Data.urt_scalar_diag_gauge", "lemma Data.urt_scalar_diag_gauge2"),
        ("D.urt_scalar_diag_integral D.nonInducedPlaces", "D.urt_scalar_diag_integral D.piPlaces"),
        ("debug.skipKernelTC false", "debug.skipKernelTC true"),
        ("URT_SCALAR_LEVEL_GUARDS_OK", "FAKE"),
    ]
    for x,y in controls:
        q.req(x in b and not check(a,b.replace(x,y)), "source negative control accepted")
    print("5 exact source headers, 4 unchanged non-gauge bodies, 4 rejected controls")

def main():
    compare_sources()
    q.req(q.queue.blob(Path(q.__file__)) == "5628d69064cde65ee22e5aa043714237c9fee5fc", "changed RUN108")
    q.STAGES = [dict(path="audit/2026-11-28_RUN112_LEVEL_SCALAR_DIAGNOSTIC_REPAIR.lean",
        module="URTLevelScalarDiagnosticRepair", guard="URT_SCALAR_LEVEL_GUARDS_OK",
        sha="32386396d0c8fe33c6c9182e56928cf4b51b06c4",
        probes=["Data.urt_tableau_weight_sum_le","Data.urt_scalar_diag_gauge",
                "Data.urt_scalar_diag_integral","Data.urt_fourier_integral_move",
                "Data.urt_fourier_scalar_cap"])]
    q.ROOTS = ["Data.exists_indexDvd_fourierOp_pow"] + q.STAGES[0]["probes"]
    q.REQUIRED = q.STAGES[0]["probes"] + ["Data.adeleExtension_map_diagN",
        "Data.fourierOp_mem_column","Data.sum_height_mul_kappa_le"]
    q.BANNED = ["Data.exists_indexDvd_fourierOp_pow","one_determinant",
        "Data.integral_forms_long","star_inequality","New.grh","riemannHypothesis"]
    q.TAIL=q.once(q.TAIL,'"EditorSquaredStarNativeEndpoint"','"URTLevelScalarDiagnosticRepair"')
    q.TAIL=q.once(q.TAIL,"native joined candidate retains original A/B suppliers",
        "repaired scalar cap only; no hybrid existence or terminal closure")
    q.TAIL=q.once(q.TAIL,'        native.dump(out/"six_root_comparison.json",',
        '        checks.update({n+":absent_all_scalar_roots":not bool(masks[n]&((1<<len(roots))-2)) for n in BANNED})\n'
        '        checks["old_determinant_control_present"]=bool(masks[roots[0]]&1)\n'
        '        native.dump(out/"six_root_comparison.json",')
    q.__file__ = str(Path(__file__).resolve())
    q.main()

if __name__ == "__main__":
    main()
