#!/usr/bin/env python3
"""RUN113 — actual C1/C2 graph receipts accepted; terminal replay adapter PREPARED.
28 Nov 2026. Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact 72fead102f663d5c7a407964a13dc0cf9d977207 / Lean 4.35.0 /
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger 3adc76221a978016e3505cdf3e36ad688354d7d7,
4cf51182430d4eb527a76c329ef1269d7fe6dc34,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, EXPANSION and latest peer C1/C2 results read.
Actual C2 pass run 46155708848, status f6d02b111d61a012ee595d9db46236e884d0e582,
six-root comparison 163af58be68ad5599a5ebe00e08af3802a0337ab, all recorded checks;
original C vs squared C only-left 9, only-right 82; original vs squared
star only-left 10, only-right 83. This is a human algebra simplification
but NOT a reduction in native reachable node count.
Actual C1 five-root comparison e3b339c0e0bbc689fca91ba58b68d976923244d6,
run 46169790403, all 26 guards. C1/C2 individual receipts now accepted.
Joint 11-root queue registered by b8050e53acf75e0bb44cd23b5be0aa5157b5f11f;
status not published when checked. RUN109 existing direct endpoint queue
also remains pending evidence. Do not duplicate either. This adapter is
not yet registered, and is not a new native pass.

Same native D, independent y, fit family, nonzero ratio and signed heights,
original A/B, finite arithmetic budget, polar/remainder/Landau/reflection.
No new premises or Main imports; no new rh_scan/prune/reduce/auto/frontier
execution. Use exact RUN106 inner patches, append two already prepared
terminal stages, and export all 18 RUN112 roots in a single environment.
Keep both prerequisite native receipts and original/reduced graphs.
Actual connector JS executed seven prior patch pairs, seven new inner and
three outer reversible edits, 30 missing/duplicate/already-replaced
negative controls, exact 18-root roster and 10 terminal compiler probes.
No native Lean or graph execution this turn.
RESUME HERE: after RUN106 and RUN109 actual acceptance, register this
single adapter in the shared queue and execute
 python3 RUN113_FINITE_TERMINAL_REPLAY.py --out FRESH_OUT
(or pass authenticated --artifact, --compact-root, --lean-bin, --out).
Require actual eighteen_root_comparison.json, all compiler and graph
axiom guards, exact terminal type and source hashes; repair first real
diagnostic in warm cache. No cold build. Human A1–C3 and RH OPEN.
HANDOFF integration/Galois/kernel/audit.
"""
import inspect
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SWARM = HERE.parents[1]
GALOIS = HERE.parent / "galois_representations"
sys.path.insert(0, str(GALOIS))
import RUN106_C1_C2_JOINT_REPLAY as joint
import RUN94_C2_AUTHENTICATED_CACHE_QUEUE as queue
import RUN102_C2_RETAINED_GRAPH_PERMISSION_REPAIR as c2
import RUN102_C1_FINSET_DIAGNOSTIC_REPAIR as c1

PINS = {SWARM / p: h for p, h in [["specialists/galois_representations/RUN106_C1_C2_JOINT_REPLAY.py","b8740fe064ed9d67ef28bdcdbb2e6223a802b13a"],["specialists/character_boxes/RUN92_C2_SQUARED_STAR_REPLAY.py","d4d34e0e158cff60a2a109f352920e009afd518b"],["specialists/character_boxes/RUN94_C2_AUTHENTICATED_CACHE_QUEUE.py","d5dd37fab09da635ea70b34081416410119d09c8"],["specialists/character_boxes/RUN112_FINITE_TERMINAL_UNION_AUDIT.mjs","4f088eaf6908aa989cf75f6ae5af105be5585ab5"],["specialists/character_boxes/RUN111_FINITE_FIT_TERMINAL_JOIN.lean","bb210dcfe1fc6ddcc3d185033d263b804cb67ed2"],["integration/2026-11-28_URT_NATIVE_ENDPOINT_FALLBACK.lean","1e2430169b5806ae30cc0758d1575b6e7ee1a730"]]}
COMPARATOR = SWARM / "specialists/character_boxes/RUN112_FINITE_TERMINAL_UNION_AUDIT.mjs"
INNER = [
  [
    "M[\"roots\"] = [\"exists_isFitFamily\",\"c2_exists_isFitFamily\",\"fit_budget_finite_run92\",\"exists_isFitFamily_finite_late_run92\",\"exists_isFitFamily_finite_fused_run92\",\"Data.integral_forms_long\",\"Data.run90_squared_witness_integral_forms_long\",\"Data.run103_finite_integral_forms_long\",\"run91_original_star_control\",\"run91_squared_star_inequality\",\"run103_finite_squared_star\"]",
    "M[\"stages\"].extend([{\"path\":\"integration/2026-11-28_URT_NATIVE_ENDPOINT_FALLBACK.lean\",\"module\":\"URTNativeEndpointFallback\",\"guard\":\"URT_NATIVE_ENDPOINT_GUARDS_OK\",\"sha\":\"1e2430169b5806ae30cc0758d1575b6e7ee1a730\",\"probes\":[\"urt_native_primeError\",\"urt_native_right_half\",\"urt_native_reflection\",\"urt_native_zeta_line\"]},{\"path\":\"specialists/character_boxes/RUN111_FINITE_FIT_TERMINAL_JOIN.lean\",\"module\":\"C1FiniteFitTerminalJoin\",\"guard\":\"RUN111_FINITE_MATHLIB_TARGET_OK\",\"sha\":\"bb210dcfe1fc6ddcc3d185033d263b804cb67ed2\",\"probes\":[\"exists_isFitFamily_finite_fused_run92\",\"run103_finite_squared_star\",\"run111_finite_primeError\",\"run111_finite_right_half\",\"run111_finite_zeta_line\",\"run111_finite_mathlib_RH\"]}])\nM[\"roots\"] = [\"exists_isFitFamily\",\"c2_exists_isFitFamily\",\"fit_budget_finite_run92\",\"exists_isFitFamily_finite_late_run92\",\"exists_isFitFamily_finite_fused_run92\",\"Data.integral_forms_long\",\"Data.run90_squared_witness_integral_forms_long\",\"Data.run103_finite_integral_forms_long\",\"run91_original_star_control\",\"run91_squared_star_inequality\",\"run103_finite_squared_star\",\"urt_native_primeError\",\"urt_native_right_half\",\"urt_native_zeta_line\",\"run111_finite_primeError\",\"run111_finite_right_half\",\"run111_finite_zeta_line\",\"run111_finite_mathlib_RH\"]"
  ],
  [
    "        need(len(roots)==len(set(roots))==11,\"duplicate or missing graph roots\")",
    "        need(len(roots)==len(set(roots))==18,\"duplicate or missing graph roots\")"
  ],
  [
    "out/\"eleven_root_graph.jsonl\"",
    "out/\"eighteen_root_graph.jsonl\""
  ],
  [
    "                             \"C1FiniteFitSquaredStar\",roots,rawgraph,out/\"graph.log\",5400)",
    "                             \"C1FiniteFitTerminalJoin\",roots,rawgraph,out/\"graph.log\",5400)"
  ],
  [
    "out/\"eleven_root_comparison.json\"",
    "out/\"eighteen_root_comparison.json\""
  ],
  [
    "\"eleven-root comparator incomplete\"",
    "\"eighteen-root comparator incomplete\""
  ],
  [
    "            run[\"object_sha256\"]=digest(dest/(module+\".olean\"))",
    "            if module==\"C1FiniteFitTerminalJoin\":\n                log=(out/(module+\".log\")).read_text()\n                need(log.count(\"RUN111_FINITE_EDGE|\")==3 and log.count(\"RUN111_FINITE_MATHLIB_TARGET_OK\")==1,\"missing or duplicate terminal markers\")\n            run[\"object_sha256\"]=digest(dest/(module+\".olean\"))"
  ]
]
OUTER = [
  [
    "out/\"run92/six_root_comparison.json\"",
    "out/\"run92/eighteen_root_comparison.json\""
  ],
  [
    "require(len(cc[\"comparisons\"])==2 and all(cc[\"checks\"].values()),\"six-root guards incomplete\")",
    "require(cc[\"all_comparison_guards_ok\"] and cc[\"root_count\"]==18 and not cc[\"full_RH_replay\"] and len(rr[\"graph_receipt\"][\"roots\"])==18 and rr[\"graph_receipt\"][\"missing\"]==0 and len(rr[\"graph_receipt\"][\"per_root\"])==18 and all(v[\"exit\"]==0 and v[\"missing\"]==0 for v in rr[\"graph_receipt\"][\"per_root\"].values()),\"eighteen-root guards incomplete\")"
  ],
  [
    "\"scope\":\"C2 squared reciprocal height and actual star\"",
    "\"scope\":\"finite C1 fit to squared C/star to exact Mathlib RH candidate\""
  ]
]

def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)

def patch(raw, edits):
    s = raw
    for a,b in edits:
        require(s.count(a)==1 and b not in s, "nonunique terminal anchor")
        s=s.replace(a,b,1)
    back=s
    for a,b in reversed(edits):
        require(back.count(b)==1,"nonunique terminal reverse anchor")
        back=back.replace(b,a,1)
    require(back==raw,"terminal patch not reversible")
    return s

def prepare():
    for p,h in {**joint.PINS,**PINS}.items():
        require(queue.blob(p)==h,"changed terminal input: "+str(p))
    raw=joint.patch(joint.OLD.read_text())
    return c2.patch(patch(raw,INNER))

def main():
    source=prepare()
    outer_source=inspect.getsource(queue.main)
    outer=patch(outer_source,OUTER)
    if sys.argv[1:]==["--self-test"]:
        n=0
        for raw,edits in [(joint.patch(joint.OLD.read_text()),INNER),(outer_source,OUTER)]:
            for a,b in edits:
                for bad in (raw.replace(a,""),raw.replace(a,a+"\\n"+a),raw.replace(a,b)):
                    try:
                        patch(bad,edits)
                    except RuntimeError:
                        n+=1
                    else:
                        raise RuntimeError("terminal patch negative control accepted")
        require(n==30,"wrong test count")
        compile(source,str(joint.OLD),"exec")
        compile(outer,queue.__file__,"exec")
        print("RUN113 source and reversible patch controls: 30 rejected; no native Lean")
        return
    if "--artifact" in sys.argv:
        exec(compile(source,str(joint.OLD),"exec"),{
            "__name__":"__main__","__file__":str(joint.OLD),
            "restore_extended":c2.restore_extended,"preflight":c2.repair.preflight,
            "normalize_path":c2.repair.normalize_path,"authorize_exporter":c2.authorize_exporter,
            "repair_candidate":c1.repair_candidate,"COMPARATOR":COMPARATOR})
    else:
        queue.DRIVER=Path(__file__).resolve()
        queue.INPUTS.update(PINS)
        exec(compile(outer,queue.__file__,"exec"),queue.__dict__)
        queue.main()

if __name__=="__main__":
    main()
