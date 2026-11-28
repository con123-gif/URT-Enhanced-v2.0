#!/usr/bin/env python3
"""URT least-resistance integration: join accepted native star and endpoint.
28 Nov 2026. Prepared, not replayed. Reuse RUN102 authenticated extended cache;
recompile exact accepted modules in one environment, not mixed oleans.
No Main import; no change to original A/B suppliers; no human proof closure.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
"""
import json,sys
from pathlib import Path
import RUN102_C2_RETAINED_GRAPH_PERMISSION_REPAIR as reuse
import RUN94_C2_AUTHENTICATED_CACHE_QUEUE as queue
import RUN97_C2_SEARCH_PATH_REPAIR as repair

HERE=Path(__file__).resolve().parent
OLD=HERE/"RUN92_C2_SQUARED_STAR_REPLAY.py"
OUTER=HERE/"RUN94_C2_AUTHENTICATED_CACHE_QUEUE.py"
STAGES=[
  {
    "path": "specialists/prime_window/COMPACT_RUN93_ANALYTIC_REPAIR.lean",
    "module": "Run88Endpoint",
    "guard": "RUN88_ANALYTIC_GUARDS_OK",
    "sha": "3398702ee71980b05b67dac8747d5a2c40c6e68f",
    "probes": [
      "quartic_cover",
      "RHPrimeWindow84.hinge",
      "RHPrimeWindow84.log_correction",
      "RHPrimeWindow84.primeError_chord",
      "RHPrimeWindow87.quartic_cover",
      "RHPrimeWindow88.eventual_from_endpoint_grid",
      "RHPrimeWindow88.principal_right_from_endpoint_grid",
      "RHPrimeWindow88.zeta_line_from_endpoint_grid"
    ]
  },
  {
    "path": "specialists/prime_window/COMPACT_RUN93_ADAPTER_REPAIR.lean",
    "module": "Run90Adapter",
    "guard": "RUN90_ADAPTER_GUARDS_OK",
    "sha": "cafaa2442d0889d26f4ccaefd4a2888dfe422c81",
    "probes": [
      "Data.run90Remainder_eq",
      "RHPrimeWindow90.pointwise_good_data",
      "RHPrimeWindow90.endpoint_from_good_grid"
    ]
  },
  {
    "path": "specialists/prime_window/COMPACT_RUN93_BRIDGE_REPAIR.lean",
    "module": "Run91PrincipalBridge",
    "guard": "RUN91_PRINCIPAL_BRIDGE_GUARDS_OK",
    "sha": "d1f58ba6d8c29b70e5a07e1eb497abd830a7a29b",
    "probes": [
      "RHPrimeWindow91.principal_grid_from_class_inputs",
      "RHPrimeWindow91.zeta_line_from_class_inputs"
    ]
  },
  {
    "path": "specialists/prime_window/COMPACT_RUN94_NATIVE_WINDOW_STAR_GRID.lean",
    "module": "Run94StarGrid",
    "guard": "RUN94_STAR_GRID_GUARDS_OK",
    "sha": "bb5b6bb13884b9d161481e38da357d5fee9a10c8",
    "probes": [
      "RHPrimeWindow94.eventually_primeError_on_set",
      "RHPrimeWindow94.endpoint_from_star_grid",
      "RHPrimeWindow94.principal_grid_from_star",
      "RHPrimeWindow94.zeta_line_from_star"
    ]
  },
  {
    "path": "specialists/proof_editor/2026-11-28_NATIVE_REMAINDER_JUNCTION.lean",
    "module": "EditorNativeRemainderJunction",
    "guard": "EDITOR_NATIVE_REMAINDER_OK",
    "sha": "bf3cb5e27f3f3b688c84e06d3c6e46a36ed4198e",
    "probes": [
      "Data.editor_mainAsk_same",
      "Data.editor_remainder_same",
      "Data.editor_remainder_eq_from_light",
      "editor_original_to_light_star"
    ]
  },
  {
    "path": "specialists/proof_editor/2026-11-28_SQUARED_STAR_NATIVE_ENDPOINT_JOIN.lean",
    "module": "EditorSquaredStarNativeEndpoint",
    "guard": "EDITOR_SQUARED_ENDPOINT_OK",
    "sha": "1a107469c344b9957e09e7d679da1311805adb7b",
    "probes": [
      "editor_class_grid_of_original_star",
      "editor_zeta_line_from_squared_star"
    ]
  }
]
ROOTS=["Data.run90_squared_witness_integral_forms_long",
       "run91_original_star_control","run91_squared_star_inequality",
       "RHPrimeWindow94.zeta_line_from_star","editor_original_to_light_star",
       "editor_zeta_line_from_squared_star"]
REQUIRED=["Data.run90_squared_witness_integral_forms_long",
          "run91_squared_star_inequality","RHPrimeWindow94.zeta_line_from_star",
          "editor_original_to_light_star","Data.editor_remainder_same",
          "Data.exists_family_covolumeSq_le","Data.finrank_rows_ne_zero",
          "Data.heightLe_volume_rows","Data.heightLe_volume_ratio_sq",
          "exists_data","IsPolar.exists_window_sub_mul_le"]
BANNED=["New.grh","star_inequality","riemannHypothesis",
        "run91_original_star_control","RHPrimeWindow90.TailGrid",
        "RHPrimeWindow90.GoodGrid","RHPrimeWindow91.ClassGridInputs"]
def req(x,m):
    if not x: raise RuntimeError(m)
def once(s,a,b):
    req(s.count(a)==1,"changed anchor: "+a)
    return s.replace(a,b,1)

TAIL='''        roots=M["roots"]
        rawgraph=out/"joined_root_graph.jsonl"
        result=execute_graph(value/"earlier/native_exporter",root,env,bin,
                             "EditorSquaredStarNativeEndpoint",roots,rawgraph,out/"graph.log",5400)
        state["steps"]["graph_export"]=result
        save()
        need(result["returncode"]==0 and result["axiom_audit_ok"],"joined graph export/axioms failed")
        graph.ROOTS=roots
        packed=archive_before_audit(rawgraph)
        graph.audit_union(packed,out,out)
        summary=json.loads((out/"union_summary.json").read_text())
        need(summary["missing"]==0 and all(x["exit"]==0 for x in summary["per_root"].values()),"graph incomplete")
        wanted=set(roots+REQUIRED+BANNED)
        masks={n:0 for n in wanted}
        with (out/"root_membership.jsonl").open() as f:
            for line in f:
                row=json.loads(line)
                if all(x[0]=="s" for x in row["id"]):
                    name=".".join(str(x[1]) for x in row["id"])
                    if name in wanted: masks[name]=row["root_mask"]
        terminal=1<<(len(roots)-1)
        checks={n+":present":bool(masks[n]&terminal) for n in REQUIRED}
        checks.update({n+":absent":not bool(masks[n]&terminal) for n in BANNED})
        checks.update({n+":root":bool(masks[n]&(1<<i)) for i,n in enumerate(roots)})
        native.dump(out/"six_root_comparison.json",{"checks":checks,"masks":masks,
            "scope":"native joined candidate retains original A/B suppliers",
            "human_assembly_verified":False})
        need(all(checks.values()),"joined reachability guard failed")
        state.update(all_requested_checks_ok=True,graph_receipt=summary,
                     joined_candidate_kernel_and_graph_checked=True)
        save()
'''
def prepare():
    req(queue.blob(OLD)=="d4d34e0e158cff60a2a109f352920e009afd518b","changed RUN92")
    req(queue.blob(Path(reuse.__file__))=="039ef70cffe77b765dad2aa16d82de5d2d82b3be","changed RUN102")
    req(queue.blob(OUTER)=="d5dd37fab09da635ea70b34081416410119d09c8","changed RUN94")
    swarm=HERE.parents[1]
    for stage in STAGES:
        req(queue.blob(swarm/stage["path"])==stage["sha"],"changed stage "+stage["module"])
    source=reuse.patch(OLD.read_text())
    source=once(source,'M["roots"] = list(M["stages"][0]["probes"])',
                'M["stages"] += EXTRA_STAGES\nM["roots"] = JOIN_ROOTS')
    a='        roots=M["roots"]'
    b='    except Exception as exc:'
    req(source.count(a)==1 and source.count(b)==1,"changed tail boundary")
    i=source.index(a);j=source.index(b,i)
    source=source[:i]+TAIL+source[j:]
    outer=once(OUTER.read_text(),
          'require(len(cc["comparisons"])==2 and all(cc["checks"].values()),"six-root guards incomplete")',
          'require(all(cc["checks"].values()) and rr.get("joined_candidate_kernel_and_graph_checked") is True,"joined graph guards incomplete")')
    outer=once(outer,'DRIVER = HERE / "RUN92_C2_SQUARED_STAR_REPLAY.py"','DRIVER = JOIN_DRIVER')
    # Keep original RUN92 input authentication even though execution driver changes.
    outer=once(outer,'INPUTS = {DRIVER:', 'INPUTS = {HERE/"RUN92_C2_SQUARED_STAR_REPLAY.py":')
    return compile(source,str(OLD),"exec"),compile(outer,str(OUTER),"exec")
def main():
    inner,outer=prepare()
    if sys.argv[1:]==["--self-test"]:
        print("Pinned sources and exact anchors verified; no Lean replay")
        return
    if "--artifact" in sys.argv:
        exec(inner,{"__name__":"__main__","__file__":str(OLD),
            "restore_extended":reuse.restore_extended,"preflight":repair.preflight,
            "normalize_path":repair.normalize_path,"authorize_exporter":reuse.authorize_exporter,
            "EXTRA_STAGES":STAGES,"JOIN_ROOTS":ROOTS,"REQUIRED":REQUIRED,"BANNED":BANNED})
    else:
        exec(outer,{"__name__":"__main__","__file__":str(OUTER),"JOIN_DRIVER":Path(__file__).resolve()})
if __name__=="__main__":main()
