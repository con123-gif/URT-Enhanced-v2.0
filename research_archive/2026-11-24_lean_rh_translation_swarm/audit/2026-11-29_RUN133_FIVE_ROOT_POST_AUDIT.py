#!/usr/bin/env python3
"""29 Nov 2026, formal audit lane, PARTIAL: fail-closed post-audit of the
existing RUN133 source-deletion job, not a new native build or proof.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.

Mission d659bda372380d2f4ce11ced0abb469a0bff9e64; board
78602f4facea78dd060d45b9f37e4fea82a5234f; spine
dc38c9ff578c4d6b0a3ed78b00aa6f476f7a49da; ledger
d7b8232b3dd458d476d3a40a54a7c4a1678f7469. SWARM_PROTOCOL and AGENTS read.
Queue c8c56fb8fbf7413cacc69dc09dd8337254cd1044 confirmed by commit API.
State branch compute/rh-compact-subtractive-source-20261129/status.json
returned 404. No actual RUN133 artifact, source deletion or native PASS
observed. RUN132 remains accepted; do not redispatch or overwrite it.

Actual executed controls: fetched exact verify_graph_v2.mjs blob
2e431301970196a6b786d004fb16a4320a25fe8e and evaluated its unmodified
validate and selfTest function bodies in JS. All 13 built-in controls passed.
An independent five-root synthetic projection harness accepted valid and
rejected wrong_schema, hidden_theorem_body, collector_disagreement,
duplicate_roster, non_theorem_root, unsafe, nonstandard_axiom,
omitted_endpoint, duplicate_axiom_id, structural_only_axiom (10/10).
The raw pinned validator alone accepted duplicate axiom IDs within one
collector row (it converts to Set). Require unique axiom IDs and exact
agreement with the separate native print-axioms log before projecting.
This is a receipt completeness issue, NOT a Lean soundness finding.
The Python adapter below reuses RUN26/RUN28/RUN133; its full execution on
actual RUN133 bytes is pending. --self-test runs the equivalent fixtures
through the actual RUN26 Python + pinned Node verifier in a checkout.

RESUME HERE: once integration publishes the sole registered artifact,
obtain its API SHA256, run this script with --artifact --sha256 --out,
and provide --original-src for independent matched source accounting.
Require graph_gate=true AND matched_source_gate=true before a source
compression claim. Keep the five-original-root scope distinct from RH-only
or RUN132 overlays. All human A1-C3 primitive suppliers remain OPEN.
"""
import argparse
from copy import deepcopy
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import sys
import tempfile
import zipfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "specialists/kernel_extractor"))
sys.path.insert(0, str(HERE.parent / "integration"))
import RUN26_COMPACT_GRAPH as graph
import RUN133_SUBTRACTIVE_SOURCE as driver

QUEUE = "c8c56fb8fbf7413cacc69dc09dd8337254cd1044"
ROOTS = list(driver.ROOTS)
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
MATHLIB = "56a005855ea17e0b0958f73ec801ae140b0a1679"

def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)

def ident(name):
    return tuple(("s", p) for p in name.split("."))

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def strict_log(log):
    require(not re.search(r"\berror:|\bsorryAx\b|declaration uses 'sorry'", log),
            "native diagnostics")
    result = {}
    for name in ROOTS:
        q = r"['‘]" + re.escape(name) + r"['’]\s+"
        pattern = q + r"(?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)"
        hits = list(re.finditer(pattern, log))
        require(len(hits) == 1, "missing or duplicate native axiom probe: " + name)
        ax = [s.strip() for s in (hits[0].group(1) or "").split(",") if s.strip()]
        require(len(ax) == len(set(ax)) and set(ax) <= ALLOWED, "bad native axiom list")
        result[ident(name)] = {ident(s) for s in ax}
    return result

def header_gate(raw, printed):
    with raw.open("rb") as f:
        h = json.loads(f.readline())
    roots = list(map(ident, ROOTS))
    require(h["record"] == "header" and h["schema"] == "compact-kernel-union-v1",
            "union schema")
    require([graph.nid(k) for k in h["roots"]] == roots, "root roster")
    rows = h["root_axioms"]
    require(len(rows) == len(roots), "axiom roster size")
    actual = {}
    for row in rows:
        k = graph.nid(row["root"])
        ax = [graph.nid(a) for a in row["lean_collect_axioms"]]
        require(k not in actual and len(ax) == len(set(ax)), "duplicate axiom root or ID")
        actual[k] = set(ax)
    require(actual == printed, "graph header versus native log disagreement")

def full_graph_gate(raw, printed, out, work):
    header_gate(raw, printed)
    graph.ROOTS = ROOTS
    graph.audit_union(raw, out, work)
    summary = json.loads((out / "union_summary.json").read_text())
    require(summary["roots"] == ROOTS and summary["missing"] == 0, "union result")
    for i, name in enumerate(ROOTS):
        a = json.loads((out / f"audit-{i}.json").read_text())
        require(a["status"] == "REFERENCE_CLOSURE_AND_AXIOM_AGREEMENT"
                and a["missing"] == a["bodyMissing"] == a["collectorUnresolved"] == 0
                and not any(a[k] for k in ("absent", "unexpected", "structuralOnlyAxioms",
                   "nonstandardAxioms", "sorryAxInBuiltin", "sorryAxInStructuralClosure",
                   "unsafeOrPartialNodes")), "root trust discrepancy: " + name)
        require(a["nodes"] == summary["per_root"][name]["nodes"], "root count mismatch")
    return summary

def self_test():
    def n(s): return [list(x) for x in ident(s)]
    def node(s, kind="theorem"):
        v = dict(record="node", id=n(s), display=s, module=n("Fixture"), kind=kind,
                 has_value=kind=="theorem", unsafe=False, partial=False, rules=[])
        for f in ("type_constants","value_constants","type_projections","value_projections",
                  "type_literals","value_literals","constructors","group","parent",
                  "mutual_block","quotient_package"):
            v[f]=[]
        for f in ("type_nat_literal","type_str_literal","value_nat_literal","value_str_literal"):
            v[f]=False
        if kind=="theorem": v["value_constants"]=[n("propext")]
        return v
    base=[dict(record="header",schema="compact-kernel-union-v1",
               roots=[n(s) for s in ROOTS],
               root_axioms=[dict(root=n(s),lean_collect_axioms=[n("propext")]) for s in ROOTS]),
          *[node(s) for s in ROOTS],node("propext","axiom"),
          dict(record="footer",nodes=6,missing=0)]
    printed={ident(s):{ident("propext")} for s in ROOTS}
    log="\n".join(f"'{s}' depends on axioms: [propext]" for s in ROOTS)
    require(strict_log(log)==printed,"valid native log")
    for malformed in (log+"\n"+log, log.replace("[propext]","[propext, propext]",1),
                      log.replace("[propext]","[sorryAx]",1)):
        try: strict_log(malformed)
        except RuntimeError: pass
        else: raise RuntimeError("bad log accepted")
    def hidden(r):
        r[1].update(has_value=False,value_constants=[],type_constants=[n("propext")])
    def structural(r):
        r[1].update(value_constants=[],value_projections=[n("propext")])
        r[0]["root_axioms"][0]["lean_collect_axioms"]=[]
    def unusual(r):
        r[-2].update(id=n("bad"),display="bad")
        for x in r[1:6]: x["value_constants"]=[n("bad")]
        for x in r[0]["root_axioms"]: x["lean_collect_axioms"]=[n("bad")]
    mutations={
      "valid":lambda r:None,
      "wrong_schema":lambda r:r[0].update(schema="not-a-graph"),
      "hidden_theorem_body":hidden,
      "collector_disagreement":lambda r:r[0]["root_axioms"][0].update(lean_collect_axioms=[]),
      "duplicate_roster":lambda r:r[0]["root_axioms"].append(deepcopy(r[0]["root_axioms"][0])),
      "non_theorem_root":lambda r:r[1].update(kind="definition"),
      "unsafe":lambda r:r[1].update(unsafe=True),
      "nonstandard_axiom":unusual,
      "omitted_endpoint":lambda r:r[1]["value_constants"].append(n("absent")),
      "duplicate_axiom_id":lambda r:r[0]["root_axioms"][0]["lean_collect_axioms"].append(n("propext")),
      "structural_only_axiom":structural}
    with tempfile.TemporaryDirectory() as td:
        for label, mutate in mutations.items():
            work=Path(td)/label;work.mkdir()
            raw=work/"graph.jsonl";rows=deepcopy(base);mutate(rows)
            raw.write_text("".join(json.dumps(x)+"\n" for x in rows))
            # For collector disagreement and structural-only tests, align the
            # independent log with the wrong collector to exercise RUN26 itself.
            probe=deepcopy(printed)
            if label in ("collector_disagreement","structural_only_axiom"):
                probe[ident(ROOTS[0])]=set()
            if label=="nonstandard_axiom":
                probe={ident(s):{ident("bad")} for s in ROOTS}
            try: full_graph_gate(raw,probe,work,work); accepted=True
            except (RuntimeError,KeyError,ValueError): accepted=False
            require(accepted==(label=="valid"),"unexpected fixture result "+label)
            print(label,"ACCEPT" if accepted else "REJECT")
    print("FIVE_ROOT_POST_AUDIT_SELF_TEST_OK")

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--self-test",action="store_true")
    ap.add_argument("--artifact",type=Path)
    ap.add_argument("--sha256",help="SHA256 from authenticated Actions artifact metadata")
    ap.add_argument("--out",type=Path)
    ap.add_argument("--original-src",type=Path,
                    help="independently authenticated compact pinned src directory")
    a=ap.parse_args()
    if a.self_test: self_test();return
    require(a.artifact and a.sha256 and a.out,"artifact, SHA256 and output required")
    a.out.mkdir(parents=True,exist_ok=True)
    require(digest(a.artifact)==a.sha256.removeprefix("sha256:"),"artifact digest mismatch")
    # Pin the exact reused modules, not just names.
    require(graph.git_blob(Path(graph.__file__).read_bytes())==
            "775182e659d05a0b179813cc3063725df59e17bb","RUN26 drift")
    require(graph.git_blob(Path(driver.__file__).read_bytes())==
            "1823f39ccfdea4041bc9cca288c91b785e773d13","RUN133 drift")
    report=dict(graph_gate=False,matched_source_gate=False,
                scope="original five roots, not RUN132 overlay",artifact_sha256=digest(a.artifact),
                human_assembly_verified=False)
    dest=a.out/"independent_post_audit.json"
    def save(): dest.write_text(json.dumps(report,indent=2)+"\n")
    save()
    try:
        with zipfile.ZipFile(a.artifact) as z, tempfile.TemporaryDirectory() as td:
            work=Path(td)
            def member(s):
                hits=[n for n in z.namelist() if n==s or n.endswith("/"+s)]
                require(len(hits)==1,"missing or duplicate artifact member: "+s)
                return hits[0]
            job=json.loads(z.read(member("job-result.json")))
            require(job["sha"]==QUEUE and job["status"]=="pass" and job["returncode"]==0,
                    "job receipt not accepted")
            receipt=json.loads(z.read(member("subtractive_results.json")))
            require(receipt["pin"]==PIN and receipt["mathlib"]==MATHLIB and
                    receipt["same_five_theorems"]==ROOTS,"source/scope receipt mismatch")
            for name in ("fresh_pruned_build","same_five_axioms","pruned_graph"):
                require(receipt["steps"][name]["returncode"]==0,"native step "+name)
            require(all(s["returncode"]==0 for s in receipt["steps"].values()),"failed native phase")
            printed=strict_log(z.read(member("same_five_axioms.log")).decode())
            raw=work/"graph.jsonl"
            with z.open(member("pruned_graph.jsonl.gz")) as f,gzip.GzipFile(fileobj=f) as g,raw.open("wb") as w:
                shutil.copyfileobj(g,w)
            report["raw_graph_sha256"]=digest(raw)
            report["union"]=full_graph_gate(raw,printed,a.out,work)
            report["graph_gate"]=True;save()
            data=z.read(member("candidate_source.zip"))
            require(hashlib.sha256(data).hexdigest()==receipt["candidate_zip_sha256"],"candidate ZIP digest")
            with zipfile.ZipFile(io.BytesIO(data)) as c:
                paths=[n for n in c.namelist() if n.startswith("src/") and n.endswith(".lean")]
                require(len(paths)==len(set(paths))==794,"candidate inventory")
                candidate={n[4:]:c.read(n).decode("utf-8") for n in paths}
                for n,sha in driver.FROZEN.items():
                    require(graph.git_blob(candidate[n].encode())==sha,"root source drift: "+n)
            after=driver.counts(candidate)
            require(after==receipt["candidate_after"],"candidate recount mismatch")
            report["candidate_after"]=after
            if a.original_src:
                # The checkout's pin and clean source tree are checked by the caller;
                # the Git command below verifies the exact commit and tracked src.
                import subprocess
                def git(*args):
                    return subprocess.check_output(["git","-C",str(a.original_src),*args],text=True).strip()
                require(git("rev-parse","HEAD")==PIN,"original checkout pin")
                require(not git("status","--porcelain","--","."),"dirty original src")
                original={str(p.relative_to(a.original_src)):p.read_bytes().decode("utf-8")
                          for p in a.original_src.rglob("*.lean")}
                require(set(original)==set(candidate),"scope drift")
                before=driver.counts(original)
                require(before==receipt["before"],"original recount mismatch")
                expected,removed=driver.prune(original)
                require(expected==candidate,"candidate not exact registered deletion transform")
                require(removed==json.loads(z.read(member("removed_declarations.json"))),
                        "deletion manifest mismatch")
                saved=before["code"]-after["code"]
                require(saved>0 and saved==receipt["candidate_code_lines_saved"],"no matched reduction")
                report.update(matched_source_gate=True,before=before,code_lines_saved=saved)
            else:
                report["source_blocker"]="independently authenticated original src checkout required"
            save()
    except Exception as e:
        report["failure"]=str(e);save();raise
    print(json.dumps({k:report[k] for k in ("graph_gate","matched_source_gate","scope")}))
if __name__=="__main__": main()
