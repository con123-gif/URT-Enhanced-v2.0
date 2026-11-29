#!/usr/bin/env python3
"""RUN110, 29 Nov 2026 — fail-closed post-audit adapter; no native build.

Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207, Lean 4.35.0,
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.

Actual RUN133 rejected: https://github.com/con123-gif/URT-Enhanced-v2.0/actions/runs/46298252918
Persisted status 4cf9f7c2856facda2ec6a256b2f0be3d29f29664, rc1 at 19:49:03 UTC.
Results blob 2ef020bd216757b5a82652a2c6602e1b82a32cc2: 76149 -> 76135
code lines (794 files, original five-root comparator), fresh build rc1
after 2853.41s; verified_net_reduction=false. No pruned graph emitted.
Source ZIP SHA256 97723e79f7b63e5a094529badb3e01650a06f5c887d6fe1ff5c313a6fa3bc5db.
Build log blob a1a3dc09406d69b22e8d6fd9b7fe57de9bd2bc05.
Actual patch removes seven primed Matrix wrappers. All seven have actual
failed callers: det_vandermonde_ne_zero_iff' (Average:19),
det_succ_row_zero' (CutOutIdeals:103, Size:87),
det_succ_column_zero' (InterlacingCone:35, SigmaFunction:53),
det_kronecker' (Kronecker:10, SkewCoordinates:17),
adjugate_fin_succ_eq_det_submatrix' (EichlerMaps:53),
det_succ_row' (Bordering:104,113), det_succ_column' (GrothendieckSymbol:42).
Root cause: DECL ends in word boundary, which backtracks BEFORE trailing
apostrophe because both apostrophe and following space are non-word.
Manifest recorded seven unprimed names although patch removed primed names.
Restore all seven, not just first diagnostic. Corrected name boundary below
is a conservative lexical filter, NOT a proof of safe deletion. Reject
unsupported identifier syntax; preserve attributes, generated declarations,
instances and elaboration context by fresh replay and full audit.
No point in rerunning same candidate or graph gate on absent graph.
Adaptive route: first receipt -> actual patch -> all seven compiler consumers
-> restore seven (zero verified deletion) -> corrected lexical filter only
for subsequent candidate. Do not dispatch; integration owns replay.

Executed separately this run: exact Python old/new regex on seven primed
caller models and five boundary cases (12/12). Exact fetched
verify_graph_v2.mjs validate function executed on nine synthetic projections
with union schema/roster controls and CLI exit predicates: valid accepted,
eight bad rejected. This was NOT a run of this Python adapter or a native
Lean artifact. Actual RUN26 audit_union integration self-test below remains
to be executed in repository checkout; formal audit owns actual artifact.
No source retirement; frozen RUN109/RUN119/RUN132 preserved. Human A1-C3 OPEN.

RESUME HERE: Integration restores all seven and fixes the lexical name
boundary before any further candidate selection; execute --self-test in
existing checkout, then use verify(raw,out) on authenticated fresh graph
before declaring any future reduction. Formal audit independently verifies
the actual five-root artifact. Never interpret this gate as authenticating
the source ZIP, fresh build, source counts, or theorem statements on its own.
"""
import argparse
from copy import deepcopy
import gzip
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys
from tempfile import TemporaryDirectory

LANE = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(LANE), str(LANE.parent.parent / "integration")]
import RUN26_COMPACT_GRAPH as graph
from RUN133_SUBTRACTIVE_SOURCE import audit_graph, ROOTS

# Unlike a word boundary, this lookahead cannot discard trailing primes.
DECL_FIXED = re.compile(r"^(?:lemma|theorem)\s+([A-Za-z_][A-Za-z0-9_'.]*)(?=\s|[:({\[]|$)")
PRIMED = ("det_vandermonde_ne_zero_iff", "adjugate_fin_succ_eq_det_submatrix",
          "det_succ_column_zero", "det_succ_row_zero", "det_succ_column",
          "det_succ_row", "det_kronecker")

def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)

def verify(raw, out):
    """Call on raw authenticated JSONL. Raises on any incomplete certificate.
    Keep cheap guard for display allowlist and union completeness, then exact
    per-root constructor/type/value/projection/literal/recursor/mutual/quotient
    closure and collector-axiom agreement via existing pinned verifier.
    Generated and instance constants used in terms are included as normal
    constants; unused elaboration inputs still require a fresh clean build.
    """
    need(graph.git_blob((LANE / "RUN26_COMPACT_GRAPH.py").read_bytes())
         == "775182e659d05a0b179813cc3063725df59e17bb", "RUN26 verifier driver changed")
    out.mkdir(parents=True, exist_ok=True)
    with raw.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    graph.dump(out / "input.json", {"raw_sha256": digest, "roots": ROOTS,
                                   "graph_only": True, "verified_net_reduction": False})
    cheap = audit_graph(raw)
    graph.dump(out / "cheap_union.json", cheap)
    old = graph.ROOTS
    try:
        graph.ROOTS = list(ROOTS)
        with TemporaryDirectory(prefix="five-root-projections-") as work:
            graph.audit_union(raw, out, Path(work))
    finally:
        graph.ROOTS = old
    audits = json.loads((out / "root_audits.json").read_text())
    need(set(audits) == set(ROOTS), "missing root audit")
    need(all(a["exit"] == 0 and a["missing"] == 0 for a in audits.values()),
         "root audit failure")
    graph.dump(out / "graph_gate.json", {"raw_sha256": digest, "graph_gate_pass": True,
        "root_audits": audits, "verified_net_reduction": False,
        "scope": "graph only; separate actual source/build/equivalence evidence required"})

def name(s):
    return [["s", x] for x in s.split(".")]

def node(s, kind="theorem", values=()):
    r = dict(record="node", id=name(s), display=s, module=name("Fixture"),
             kind=kind, has_value=kind=="theorem", unsafe=False, partial=False, rules=[])
    for f in ("type_constants","value_constants","type_projections","value_projections",
              "type_literals","value_literals","constructors","group","parent","mutual_block","quotient_package"):
        r[f] = []
    for f in ("type_nat_literal","type_str_literal","value_nat_literal","value_str_literal"):
        r[f] = False
    r["value_constants"] = [name(v) for v in values]
    return r

def self_test():
    from RUN133_SUBTRACTIVE_SOURCE import DECL, TOKEN
    for x in PRIMED:
        s = f"lemma {x}' : True := by exact {x}\nlemma use : True := {x}'"
        need(DECL.match(s).group(1) == x, "old truncation not reproduced")
        need(DECL_FIXED.match(s).group(1) == x+"'", "fixed prime name lost")
        need(TOKEN.findall(s).count(x)==1 and TOKEN.findall(s).count(x+"'")==2,
             "wrong lexical frequency")
    for s, want in [("lemma Foo.bar'' : True := by trivial","Foo.bar''"),
                    ("lemma Foo.bar' (x : Nat) : True := by trivial","Foo.bar'"),
                    ("theorem unprimed: True := by trivial","unprimed"),
                    ("lemma fooα : True := by trivial",None),
                    ("lemma foo'α : True := by trivial",None)]:
        m = DECL_FIXED.match(s)
        need((m.group(1) if m else None)==want,"wrong name boundary")
    base = [dict(record="header",schema="compact-kernel-union-v1",
                 roots=[name(x) for x in ROOTS],
                 root_axioms=[dict(root=name(x),lean_collect_axioms=[name("propext")]) for x in ROOTS]),
            *[node(x, values=("propext",)) for x in ROOTS], node("propext","axiom"),
            dict(record="footer",nodes=6,missing=0)]
    mutations = {
        "valid":lambda r:None,
        "wrong_schema":lambda r:r[0].update(schema="not-a-graph"),
        "hidden_theorem_body":lambda r:r[1].update(has_value=False,value_constants=[],
                                                  type_constants=[name("propext")]),
        "collector_axiom_disagreement":lambda r:r[0]["root_axioms"][0].update(lean_collect_axioms=[]),
        "duplicate_axiom_roster":lambda r:r[0]["root_axioms"].append(deepcopy(r[0]["root_axioms"][0])),
        "non_theorem_root":lambda r:r[1].update(kind="definition"),
        "unsafe":lambda r:r[1].update(unsafe=True),
        "nonstandard_axiom":lambda r:r[-2].update(display="bad"),
        "omitted_endpoint":lambda r:r[1]["value_constants"].append(name("absent"))}
    with TemporaryDirectory(prefix="five-root-regression-") as td:
        td=Path(td)
        for key,mutate in mutations.items():
            rows=deepcopy(base); mutate(rows)
            p=td/(key+".jsonl")
            p.write_text("".join(json.dumps(x)+"\n" for x in rows))
            try:
                verify(p,td/key)
                accepted=True
            except (RuntimeError,KeyError) as e:
                accepted=False
                print(key,"REJECT",str(e))
            need(accepted==(key=="valid"),"incorrect acceptance: "+key)
            if accepted: print(key,"ACCEPT")
    print("12 name-boundary and 9 graph-gate controls passed")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--self-test",action="store_true")
    ap.add_argument("--graph",type=Path)
    ap.add_argument("--sha256",help="expected SHA256 of supplied raw/gzip artifact member")
    ap.add_argument("--out",type=Path)
    a=ap.parse_args()
    if a.self_test:
        self_test()
        return
    need(a.graph and a.sha256 and a.out,"graph, expected SHA256 and out required")
    need(not a.out.exists(),"use a new evidence directory")
    with a.graph.open("rb") as f:
        need(hashlib.file_digest(f,"sha256").hexdigest()==a.sha256,"input checksum mismatch")
    a.out.mkdir(parents=True)
    graph.dump(a.out/"supplied_input.json",{"sha256":a.sha256,"path":str(a.graph)})
    if a.graph.suffix==".gz":
        with TemporaryDirectory(prefix="decompress-five-root-") as td:
            raw=Path(td)/"graph.jsonl"
            with gzip.open(a.graph,"rb") as f,raw.open("wb") as g:
                shutil.copyfileobj(f,g)
            verify(raw,a.out)
    else:
        verify(a.graph,a.out)

if __name__=="__main__":
    main()
