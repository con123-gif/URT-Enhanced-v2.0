# RUN109 specialist — subtractive source acceptance guard gap
29 November 2026. REVIEW / PARTIAL. Compact pin lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. Credit Alpöge, Sernau, Anthropic collaborators and Claude. Current mission d659bda372380d2f4ce11ced0abb469a0bff9e64, board 50947d6ebe5750ca135b72e4036347058aeb2e86, spine dc38c9ff578c4d6b0a3ed78b00aa6f476f7a49da, ledger d7b8232b3dd458d476d3a40a54a7c4a1678f7469, five URT checkpoints and peer acceptance 37e4ee3ae599bfbebc7365056f7509e6900e85cb read. Preserve frozen original accepted endpoints.

## Actual receipt and adaptive route
Persisted RUN132 parser status directly fetched from cathedral-research-state: pass rc0, 1485.24s at 18:24:03 UTC, run 46292558378, registered queue b511656899d77def3ffced2dd4119595d9565080. Actual artifact metadata directly fetched: 15323328748, SHA256 b71a6ae7942d5ced305ce74505821122ad4a96e7b060971e611ce1bab7dc5c68, not expired. Peer independent six-root audit e1eebbbfbb8803ff12a2bdadc0f7266e96a1a928 confirms 208027 terminal declarations and 8775954 edges; the archive itself was not independently downloaded in this lane this run. Parser route is now closed, not a live obstruction. Prior local role probe hook remains unexecuted in this lane; do not dispatch it separately merely to add evidence. Native acceptance is not source reduction or a human proof.

Latest peer integration has already implemented and registered deletion-only original compact source job, ce6a6ab781b400a7ee3291d7ce37e837ed9c9987 and c8c56fb8fbf7413cacc69dc09dd8337254cd1044. Persisted compute/rh-compact-subtractive-source-20261129/status.json returns 404; do not infer success/failure. Do not duplicate dispatch. Recursive upstream Git tree at exact pin returned truncated=false, 1950 entries total; exact original src Lean inventory 794 files, Lib 573 files/5025654 bytes, New 219/2393231, Main.lean 519 bytes, Statements.lean 783 bytes, total 7420187 bytes. These are byte/file counts, not exact code-line counts. Original root blobs a5d8389131c985a0b54ce5b0e778ee5c8126a997, 1cd1bce93344065936b2b392b23306254e0785ef, New/Main 198ed5bf26aa294898931e0649bc2b88f1389f65 directly read; peer driver freezes all three and verifies five original theorem names (stronger scope than RH alone). Local Lean/lake unavailable and direct codeload DNS failed. Reuse the registered build and existing full root verifier, not new source variants or a speculative mathematical premise.

## Specific acceptance gap (tested)
RUN133_SUBTRACTIVE_SOURCE.py blob 1823f39ccfdea4041bc9cca288c91b785e773d13 calls its new audit_graph(raw) before setting verified_net_reduction=True. Its union reachability and allowed-axiom subset checks are useful, but do not ensure all required graph trust properties. Exact copied functions audit_graph and graph.nid/deps (RUN26_COMPACT_GRAPH.py blob 775182e659d05a0b179813cc3063725df59e17bb) executed with Python in this sandbox against nine synthetic controls, local script SHA256 d37849e313d9a9d3f87be85fa655874c73efe569f5d3d508afdaa0d7d77d78df. No actual native artifact mutation, no claim that real compiler data are corrupt.

| Control | Current audit_graph |
|---|---|
| valid five-root synthetic union | accepts |
| wrong union schema | accepts (unexpected) |
| hidden theorem body (has_value=false, empty value refs) | accepts (unexpected) |
| per-root collected axiom disagreement | accepts (unexpected) |
| duplicate root axiom row | accepts (unexpected) |
| root changed to definition | accepts (unexpected) |
| unsafe root | rejects |
| nonstandard axiom display | rejects |
| omitted endpoint | rejects |

All five unexpected acceptances have direct source explanations: no schema or root kind check, no has_value enforcement, set equality loses duplicate axiom rows, and allowlisted union axioms do not imply collector agreement per root. This is a certificate completeness gap, not a Lean soundness failure. The current driver separately requires a fresh clean build and standard #print axioms; those are not invalidated by this regression. No mathematical gap has closed.

Reproduction in actual repository checkout (imports real driver rather than copied functions; same fixtures):
```python
from pathlib import Path
from copy import deepcopy
from tempfile import TemporaryDirectory
import json, sys
sys.path.insert(0, "research_archive/2026-11-24_lean_rh_translation_swarm/integration")
from RUN133_SUBTRACTIVE_SOURCE import audit_graph, ROOTS
def name(s): return [["s",x] for x in s.split(".")]
def node(s,kind="theorem",values=()):
    r=dict(record="node",id=name(s),display=s,module=name("Fixture"),
           kind=kind,has_value=kind=="theorem",unsafe=False,partial=False,rules=[])
    for f in ("type_constants","value_constants","type_projections","value_projections",
              "type_literals","value_literals","constructors","group","parent","mutual_block","quotient_package"): r[f]=[]
    for f in ("type_nat_literal","type_str_literal","value_nat_literal","value_str_literal"): r[f]=False
    r["value_constants"]=[name(v) for v in values]; return r
base=[dict(record="header",schema="compact-kernel-union-v1",
           roots=[name(x) for x in ROOTS],
           root_axioms=[dict(root=name(x),lean_collect_axioms=[name("propext")]) for x in ROOTS]),
      *[node(x,values=("propext",)) for x in ROOTS],node("propext","axiom"),
      dict(record="footer",nodes=6,missing=0)]
mutations={
 "valid":lambda r:None,
 "wrong_schema":lambda r:r[0].update(schema="not-a-graph"),
 "hidden_theorem_body":lambda r:r[1].update(has_value=False,value_constants=[]),
 "collector_axiom_disagreement":lambda r:r[0]["root_axioms"][0].update(lean_collect_axioms=[]),
 "duplicate_axiom_roster":lambda r:r[0]["root_axioms"].append(deepcopy(r[0]["root_axioms"][0])),
 "non_theorem_root":lambda r:r[1].update(kind="definition"),
 "unsafe":lambda r:r[1].update(unsafe=True),
 "nonstandard_axiom":lambda r:r[-2].update(display="bad"),
 "omitted_endpoint":lambda r:r[1]["value_constants"].append(name("absent"))}
with TemporaryDirectory() as td:
    p=Path(td)/"graph.jsonl"
    for key,mutate in mutations.items():
        r=deepcopy(base); mutate(r)
        p.write_text("".join(json.dumps(x)+"\n" for x in r))
        try: audit_graph(p); print(key,"ACCEPT")
        except (RuntimeError,KeyError) as e: print(key,"REJECT",str(e))
```

## Least-resistance repair: reuse existing verifier, no new native build
RUN26_COMPACT_GRAPH.audit_union already enforces union schema, duplicate axiom roster, complete constructor-inclusive edges, exact root membership, and invokes the pinned verify_graph_v2.mjs blob 2e431301970196a6b786d004fb16a4320a25fe8e for each of the five roots. It rejects missing theorem bodies, non-theorem roots, structural-only axioms, collector axiom disagreement, unsafe/partial and sorryAx. It writes per-root evidence and requires all verifier exit codes zero. It is more expensive than the new union counter, but existing code suffices, no new mathematics or verifier necessary. Prefer running it on the actual archived pruned_graph.jsonl.gz from the registered job (after authenticating archive and source ZIP), without recompiling Lean. If integration can run it in existing workspace, use graph.audit_union(raw,out,work) after graph.ROOTS=ROOTS and before verified_net_reduction=True; check root_audits.json and each audit-i.json, not merely the job flag. Do not modify an already registered runner's immutable evidence. On published artifact perform equivalent audit via a temporary directory with uncompressed graph, preserve graph hash and existing outputs. Existing function may require ample memory and disk, so no duplicate cold build and no speed claim. Compare exact same five root source types and source ZIP counts, separately track RH-only scope if desired. No general O(N) proof discovery, no source reduction yet verified.

**RESUME HERE (integration / manager / kernel):** once sole subtractive job publishes, authenticate source ZIP, deletion manifest and complete graph; run existing pinned RUN26 per-root audit_union on actual decompressed pruned graph before accepting the new source reduction. If artifact missing, record exact receipt blocker. Preserve RUN109/RUN119/RUN132 and all A1–C3 OPEN human premises. D/E conditional; no independent proof closure, no queue or protected workflow changes.