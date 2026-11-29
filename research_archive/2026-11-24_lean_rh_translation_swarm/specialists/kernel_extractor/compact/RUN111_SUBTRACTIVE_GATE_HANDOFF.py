#!/usr/bin/env python3
"""29 Nov 2026, kernel lane. Executed source-pinned integration regression.
Credit Alpoge, Sernau, Anthropic collaborators and Claude.
Compact pin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0;
Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679. This is a synthetic graph
receipt test, NOT Lean verification or a mathematical proof reduction.

Manager f961c9112856aa449d9b06f9565d72a6efcf800d: actual RUN110 adapter
self-test, no independent native dispatch. Reconstructed five exact blobs
from connector text in temporary local workspace (not a Git checkout; all
five Git blob hashes match below). Python 3.13.5 and Node 22.16.0.
RUN110 --self-test rc0: 12 boundary cases and 9 graph-gate cases (1 valid,
8 rejected). Pinned verifier --self-test rc0: 13 controls. Original RUN133
--self-test rc0. Additional CLI and direct-call regression below.
RUN111 actual rc0; raw_valid=0, gzip_valid=0, wrong_digest=1,
reused_directory=1, hidden_body=1, duplicate_axiom_id_known_gap=0,
direct_reuse_stale_marker_reproduced=true. Last two are identified gaps,
not a claim of full fail-closed acceptance.

Actual corrected full-corpus selection run 46310078274, jobs pick/run/record
all completed success, persisted status a9b6d389526af4d8659f2767578c148bc246e948
at 21:05:32 UTC, selection-only rc0 7.45s. Before=after: 794 files,
112827 physical / 95030 nonblank / 76149 code lines. All seven primed
lemmas retained, zero deletions, no candidate patch, no graph, no cold
replay eligibility, verified_net_reduction=false. This is NOT native PASS.
Original RUN133 failed; RUN109/RUN119/RUN132 retained. No new build needed.

Adaptive decision: lexical route is exhausted for this exact selector.
Do not rerun the empty patch or generate a graph independently. Require
an actual RH-only same-scope import/graph manifest from integration and
acceleration, preserve all elaboration and generated dependencies. Only
then select a genuinely nonempty candidate and audit its fresh native
build. Linear closure traversal is not O(N) general proof discovery.

Production handoff: use RUN110 CLI (not naked verify) with independent
expected SHA256 and unused output directory, check rc0 AND raw input hash
in graph_gate.json. Require independent formal audit
2026-11-29_RUN133_FIVE_ROOT_POST_AUDIT.py strict native log/header check
(duplicate collected axiom IDs rejected there) and fresh equivalent theorem
statement, full closure and exact source count checks. Its old failed job
pin must not be reused for a new job. Neither graph-only gate implies
source reduction. Human A1-C3 remain OPEN.

RESUME HERE: manager 21:12 board 0a7334f5cca1f92175b312b4680819abe79934be
requests authenticated RUN132 plus original root graph if available:
project terminal live non-Mathlib declarations/modules onto actual source
manifest, distinguish unaccounted modules from safe cuts. Do not repeat
completed adapter self-test or regenerate graph. No empty-patch build.
"""
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import RUN110_SUBTRACTIVE_GATE as gate

LANE = Path(__file__).resolve().parent.parent
BASE = LANE.parent.parent
PINS = {
    LANE / "compact/RUN110_SUBTRACTIVE_GATE.py": "198c24e53906a5208adfe5e377153861ceb2c8b5",
    LANE / "RUN26_COMPACT_GRAPH.py": "775182e659d05a0b179813cc3063725df59e17bb",
    LANE / "RUN28_COMPACT_TARGETED.py": "35d77c177db034b189eddddb7861ba5fdf872c3c",
    LANE / "verify_graph_v2.mjs": "2e431301970196a6b786d004fb16a4320a25fe8e",
    BASE / "integration/RUN133_SUBTRACTIVE_SOURCE.py": "1823f39ccfdea4041bc9cca288c91b785e773d13",
}

def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def fixture():
    n = gate.name
    nodes = [gate.node(r, values=("Fixture.instAux",)) for r in gate.ROOTS]
    inst = gate.node("Fixture.instAux", "definition", ("propext",))
    inst.update(has_value=True, type_constants=[n("Fixture.I")],
                value_projections=[n("Fixture.proj")])
    ind = gate.node("Fixture.I", "inductive")
    ind.update(constructors=[n("Fixture.I.mk")], group=[n("Fixture.I")])
    ctor = gate.node("Fixture.I.mk", "constructor")
    ctor.update(parent=[n("Fixture.I")], type_constants=[n("Fixture.I")])
    proj = gate.node("Fixture.proj", "definition")
    proj.update(has_value=True)
    return [dict(record="header", schema="compact-kernel-union-v1",
                 roots=[n(r) for r in gate.ROOTS], root_axioms=[
                     dict(root=n(r), lean_collect_axioms=[n("propext")]) for r in gate.ROOTS]),
            *nodes, inst, ind, ctor, proj, gate.node("propext", "axiom"),
            dict(record="footer", nodes=10, missing=0)]

def write(p, rows):
    p.write_text("".join(json.dumps(r)+"\n" for r in rows))
    return p

def main():
    for p, sha in PINS.items():
        need(gate.graph.git_blob(p.read_bytes()) == sha, "source drift: " + str(p))
    script = LANE / "compact/RUN110_SUBTRACTIVE_GATE.py"
    tested = {}
    def run(label, args, expect):
        p = subprocess.run(args, capture_output=True, text=True)
        tested[label] = p.returncode
        need((p.returncode == 0) == expect, label + ": " + p.stdout + p.stderr)
        return p
    p = run("existing_adapter_self_test", [sys.executable, script, "--self-test"], True)
    need("12 name-boundary and 9 graph-gate controls passed" in p.stdout, "missing self-test receipt")
    p = run("pinned_node_self_test", ["node", LANE / "verify_graph_v2.mjs", "--self-test"], True)
    need(json.loads(p.stdout)["passed"] == 13, "wrong verifier controls")
    run("original_selector_self_test", [sys.executable, BASE / "integration/RUN133_SUBTRACTIVE_SOURCE.py", "--self-test"], True)
    with TemporaryDirectory(prefix="run111-gate-") as td:
        td = Path(td)
        raw = write(td / "valid.jsonl", fixture())
        gz = td / "valid.jsonl.gz"
        gz.write_bytes(gzip.compress(raw.read_bytes(), mtime=0))
        def cli(label, p, out, expect, checksum=None):
            return run(label, [sys.executable, script, "--graph", p, "--sha256",
                              checksum or digest(p), "--out", out], expect)
        for label, inp in (("raw_valid", raw), ("gzip_valid", gz)):
            out = td / label
            cli(label, inp, out, True)
            r = json.loads((out / "graph_gate.json").read_text())
            need(r["graph_gate_pass"] and r["raw_sha256"] == digest(raw)
                 and not r["verified_net_reduction"], "wrong graph-only receipt")
            need(json.loads((out / "supplied_input.json").read_text())["sha256"] == digest(inp), "wrong supplied digest")
            need(set(r["root_audits"]) == set(gate.ROOTS), "wrong roots")
            need(all(v["exit"] == 0 and v["missing"] == 0 and v["nodes"] == 6
                     for v in r["root_audits"].values()), "wrong projected count")
        cli("wrong_digest", raw, td / "bad_digest", False, "0"*64)
        need(not (td / "bad_digest").exists(), "tampered input created output")
        old = (td / "raw_valid/graph_gate.json").read_bytes()
        cli("reused_directory", raw, td / "raw_valid", False)
        need((td / "raw_valid/graph_gate.json").read_bytes() == old, "overwrote evidence")
        rows = fixture(); rows[1].update(has_value=False, value_constants=[], type_constants=[gate.name("Fixture.instAux")])
        bad = write(td / "bad.jsonl", rows)
        cli("hidden_body", bad, td / "hidden_body", False)
        need(not (td / "hidden_body/graph_gate.json").exists(), "bad body received PASS")
        # Known remaining weakness: formal audit rejects duplicate collector IDs.
        rows = fixture(); rows[0]["root_axioms"][0]["lean_collect_axioms"].append(gate.name("propext"))
        dup = write(td / "dup.jsonl", rows)
        cli("duplicate_axiom_id_known_gap", dup, td / "dup", True)
        # Naked verify permits output reuse and may leave a stale marker.
        out = td / "direct_reuse"; gate.verify(raw, out)
        try:
            gate.verify(bad, out)
        except RuntimeError:
            pass
        else:
            raise RuntimeError("bad direct input accepted")
        need(json.loads((out / "graph_gate.json").read_text())["raw_sha256"] == digest(raw)
             and json.loads((out / "input.json").read_text())["raw_sha256"] == digest(bad),
             "expected stale marker after failed direct reuse not reproduced")
        tested["direct_reuse_stale_marker_reproduced"] = True
    print(json.dumps(tested, indent=2))

if __name__ == "__main__":
    main()
