#!/usr/bin/env python3
"""Certificate for s2.gate_a_ledger (P2.1). Exits non-zero on failure and prints what it proved.

The ledger (ledger.toml) records every archived Gate A line of work Q58-Q127 as cells
    datum x premise-set -> verdict (+ selected value),
copied at the strength the cited log entry states. This certificate checks the ledger against the archive and
computes, from the ledger alone, the classification stated in RESULT.md.

Part A  vocabulary: every cell uses the declared data / premise / verdict vocabularies; a value is given exactly
        when the verdict selects or narrows.
Part B  provenance: every cited check id exists in the shared registry; its script and folder exist. The sha256 of
        each script is printed (drift record only, not a failure condition, so that a repair elsewhere in the
        archive does not turn team CI red).
Part C  completeness: every RESEARCH_LOG heading that carries a Gate A tag ("Gate A" or "(A)") and names a
        Q-number in [58, 127] is covered by a ledger row or by an explicit exclusion with a reason; every ledger
        row's Q-numbers occur in some log heading.
Part D  classification: the datum x premise coverage matrix; the never-tested cells; the P2.3 principles' coverage;
        the conditional selections and where different premises select different values; the dependency closure
        of the (D, sigma) selection. Every number stated in RESULT.md is asserted here.

Part E  the first never-tested combination, decided: executes the archived Q65 and Q82 certificates unmodified and
        intersects their exact class sets, deciding whether (4,2,2,0) holds on the conditionally selected
        dictionary orbits 1 (Q64/Q65), 3 (n = 3..11) and X (n >= 12 and Doob). Erratum 1 (2026-12-04): the record
        selects a fourth orbit, 5 (Q65, admissibility as data); its cell is now in ledger.toml (80 cells), and its
        weights are certified in s2.gate_a_c_fibre, so Part E is not extended here.

Optional:  python certificate.py --rerun   re-executes every cited registry check (sandbox use; not run by CI).
"""
import hashlib
import os
import re
import shlex
import subprocess
import sys
import time
import tomllib
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SELECTING = {"selects", "selects_conditional", "narrows"}
CODE = {"selects": "S", "selects_conditional": "s", "narrows": "n", "free": "f", "excluded": "x", "support": "."}

FAILS = []


def check(cond, msg):
    if not cond:
        FAILS.append(msg)
        print("  FAIL:", msg)
    return cond


def load():
    with open(os.path.join(HERE, "ledger.toml"), "rb") as fh:
        return tomllib.load(fh)


def part_a(L):
    print("Part A — vocabulary")
    meta = L["meta"]
    data, prem, verd = set(meta["data"]), set(meta["premises"]), set(meta["verdicts"])
    check(set(meta["p23"]) <= prem, "p23 principles not all in the premise vocabulary")
    ids = [r["id"] for r in L["row"]]
    check(len(ids) == len(set(ids)), "duplicate row ids")
    ncell = 0
    for r in L["row"]:
        check(r["range"] in ("in", "adjacent"), f"{r['id']}: bad range")
        check(len(r["cells"]) > 0, f"{r['id']}: no cells")
        for c in r["cells"]:
            ncell += 1
            check(c["datum"] in data, f"{r['id']}: unknown datum {c['datum']}")
            check(len(c["premises"]) >= 1 and set(c["premises"]) <= prem, f"{r['id']}: bad premises {c['premises']}")
            check(c["verdict"] in verd, f"{r['id']}: unknown verdict {c['verdict']}")
            check(("value" in c) == (c["verdict"] in SELECTING), f"{r['id']}: value present iff selecting ({c})")
            check(bool(c.get("note")), f"{r['id']}: every cell carries the source statement as a note")
            check("refines" not in c or c["verdict"] in SELECTING, f"{r['id']}: refines without a selection")
    print(f"  {len(ids)} rows, {ncell} cells; vocabularies: {len(data)} data, {len(prem)} premises, {len(verd)} verdicts")
    return ncell


def part_b(L):
    print("Part B — provenance against research_archive/cathedral_arf_runner/registry.toml")
    with open(os.path.join(ROOT, L["meta"]["registry"]), "rb") as fh:
        reg = tomllib.load(fh)
    by_id = {c["id"]: c for c in reg["check"]}
    scripts = []
    for r in L["row"]:
        check(len(r["checks"]) >= 1, f"{r['id']}: no certificate cited")
        for cid in r["checks"]:
            if not check(cid in by_id, f"{r['id']}: check id {cid} not in the registry"):
                continue
            toks = [t for t in shlex.split(by_id[cid]["run"]) if t.endswith(".py")]
            if not check(len(toks) == 1, f"{cid}: cannot find the script in run = {by_id[cid]['run']}"):
                continue
            path = os.path.join(ROOT, toks[0])
            if check(os.path.isfile(path), f"{cid}: script {toks[0]} missing"):
                sha = hashlib.sha256(open(path, "rb").read()).hexdigest()[:12]
                scripts.append((r["id"], cid, toks[0], sha, by_id[cid]))
    for rid, cid, path, sha, _ in scripts:
        print(f"  {rid:9s} {cid:48s} sha256:{sha}  {os.path.dirname(path)}")
    print(f"  {len(scripts)} registered certificates cited, all present")
    return scripts


QRE = re.compile(r"\bQ(\d{2,3})(?:[A-Za-z]{1,2})?\b")


def part_c(L):
    print("Part C — completeness against RESEARCH_LOG.md headings")
    lo, hi = L["meta"]["qrange"]
    heads = [ln.rstrip("\n") for ln in open(os.path.join(ROOT, L["meta"]["log"]), encoding="utf-8") if ln.startswith("#")]
    covered = {q for r in L["row"] for q in r["qnums"]}
    excluded = {e["qnum"]: e["reason"] for e in L.get("excluded", [])}
    tagged = defaultdict(list)
    named = set()
    for h in heads:
        qs = {int(m.group(1)) for m in QRE.finditer(h)}
        named |= qs
        if "Gate A" in h or "(A)" in h:
            for q in qs:
                if lo <= q <= hi:
                    tagged[q].append(h)
    for q in sorted(tagged):
        check(q in covered or q in excluded, f"Gate A heading for Q{q} not in the ledger: {tagged[q][0][:100]}")
    for r in L["row"]:
        for q in r["qnums"]:
            check(q in named, f"{r['id']}: Q{q} occurs in no log heading")
        if not r["qnums"]:
            if "state_ref" in r:
                state = open(os.path.join(ROOT, "docs", "RESEARCH_STATE.md"), encoding="utf-8").read()
                check(r["state_ref"] in state, f"{r['id']}: state_ref not found in docs/RESEARCH_STATE.md")
            else:
                check(any(r["title"] in h for h in heads), f"{r['id']}: title not found among log headings")
    for q, why in sorted(excluded.items()):
        print(f"  excluded Q{q}: {why[:110]}")
    print(f"  {len(tagged)} Gate A-tagged Q-numbers in [{lo},{hi}] found in {len(heads)} headings; all covered")
    return sorted(tagged)


def part_d(L):
    print("Part D — classification of the archived record")
    meta = L["meta"]
    data, prem = meta["data"], meta["premises"]
    cells = [(r, c) for r in L["row"] for c in r["cells"]]

    # D1. coverage matrix (single premises: a cell counts for every premise in its conjunction)
    M = defaultdict(set)
    for r, c in cells:
        for p in c["premises"]:
            M[(c["datum"], p)].add(c["verdict"])
    w = 9
    print("  D1 coverage matrix (S selects, s selects conditionally, n narrows, f free, x excluded, . support only, blank never tested)")
    print("     " + " ".join(f"{p[:w]:>{w}}" for p in prem))
    for d in data:
        row = []
        for p in prem:
            v = M.get((d, p), set())
            row.append("".join(CODE[x] for x in sorted(v, key=lambda t: "Ssnfx.".index(CODE[t]))) or "")
        print(f"  {d[:14]:>14} " + " ".join(f"{x:>{w}}" for x in row))
    tested = {k for k in M}
    decided = {k for k, v in M.items() if v - {"support"}}
    untested = [(d, p) for d in data for p in prem if (d, p) not in tested]
    print(f"  cells: {len(data)}x{len(prem)} = {len(data) * len(prem)}; tested {len(tested)}, of which decided "
          f"(a non-support verdict) {len(decided)}; never tested {len(untested)}")

    # D2. no unconditional selection anywhere
    n_sel = sum(1 for _, c in cells if c["verdict"] == "selects")
    print(f"  D2 unconditional selections in the whole record: {n_sel}")

    # D3. conditional selections, per datum, grouped by value; disagreements
    print("  D3 conditional selections (value <- premise sets)")
    sel = defaultdict(lambda: defaultdict(list))
    for r, c in cells:
        if c["verdict"] == "selects_conditional":
            sel[c["datum"]][c["value"]].append((r["id"], "+".join(c["premises"])))
    for d in data:
        for v, src in sel.get(d, {}).items():
            print(f"     {d:15s} {v:28s} <- " + "; ".join(f"{i} [{p}]" for i, p in src))
    coarse = defaultdict(set)
    for r, c in cells:
        if c["verdict"] == "selects_conditional":
            coarse[c["datum"]].add(c.get("refines", c["value"]))
    disagree = {d: sorted(v) for d, v in coarse.items() if len(v) > 1}
    for d, vs in disagree.items():
        print(f"     DISAGREEMENT on {d}: {len(vs)} incompatible values selected by different premises: {vs}")

    # D4. per-datum status
    print("  D4 per-datum status")
    status = {}
    for d in data:
        vs = [c["verdict"] for _, c in cells if c["datum"] == d]
        if "selects" in vs:
            s = "selected"
        elif "selects_conditional" in vs:
            s = "selected only conditionally"
        elif "narrows" in vs:
            s = "narrowed, never to a point"
        else:
            s = "never selected (free / excluded under every premise tried)"
        status[d] = s
        nfree = sum(1 for x in vs if x in ("free", "excluded"))
        print(f"     {d:15s} {s:58s} free/excluded cells: {nfree}")

    # D5. the P2.3 principles
    print(f"  D5 P2.3 principles x data (premise appears in a tested conjunction?)")
    p23_untested = []
    for p in meta["p23"]:
        hit = [d for d in data if (d, p) in tested]
        miss = [d for d in data if (d, p) not in tested]
        p23_untested += [(p, d) for d in miss]
        print(f"     {p:16s} tested on {len(hit)}/{len(data)}: {', '.join(hit) or '-'};  never on: {', '.join(miss) or '-'}")
    # D6. dependency closure of the (D, sigma) selection
    roots = {"Q64", "Q72"}
    deps = {r["id"]: [x for x in r["conditional_on"] if re.fullmatch(r"Q\d+[a-z]?", x)] for r in L["row"]}
    down = set()
    changed = True
    while changed:
        changed = False
        for rid, ds in deps.items():
            if rid not in down and (set(ds) & (roots | down)):
                down.add(rid)
                changed = True
    pos_down = sorted(rid for rid in down
                      for r in L["row"] if r["id"] == rid
                      if any(c["verdict"] == "selects_conditional" for c in r["cells"]))
    print(f"  D6 rows conditional (transitively) on the Q64/Q72 (D, sigma) selection: {len(down)}: {sorted(down)}")
    print(f"     of which carry a conditional selection: {pos_down}")
    return dict(tested=len(tested), decided=len(decided), untested=untested, n_sel=n_sel, disagree=disagree,
                status=status, p23_untested=p23_untested, down=sorted(down), pos_down=pos_down, sel=sel)


Q65 = "research_archive/2026-11-13_q65_horizon_conditioned_selection/Q65_HORIZON_SELECTION_CERTIFICATE.py"
Q82 = "research_archive/2026-11-13_q82_oriented_source_weights/Q82_ORIENTED_SOURCE_WEIGHTS_CERTIFICATE.py"


def part_e():
    """The sharpest never-tested combination found by Part D: the source weights on the competing dictionary
    branches. Executes the archived Q65 and Q82 certificates unmodified (their own checks run and must pass) and
    intersects their exact class sets."""
    import contextlib
    import io
    import runpy
    from fractions import Fraction as Fr
    print("Part E — (4,2,2,0) on the three conditionally selected dictionary orbits (archived Q65 x Q82, unmodified)")
    cwd = os.getcwd()
    os.chdir(ROOT)
    sys.path.insert(0, ROOT)
    globs = {}
    try:
        for name, rel in (("Q65", Q65), ("Q82", Q82)):
            t0 = time.time()
            buf = io.StringIO()
            try:
                with contextlib.redirect_stdout(buf):
                    globs[name] = runpy.run_path(os.path.join(ROOT, rel))
            except SystemExit as e:
                check(e.code in (0, None), f"{name} certificate exited {e.code}")
                return None
            print(f"  {name} archived certificate executed unmodified in {time.time() - t0:.1f} s")
    finally:
        os.chdir(cwd)
    g65, g82 = globs["Q65"], globs["Q82"]
    check(set(g65["classes"]) == set(g82["classes"]) and len(g82["classes"]) == 768,
          "Q65 and Q82 index the same 768 A5 classes")
    O1, O3, X = (frozenset(g65[k]) for k in ("O1", "O3", "X"))
    check(O1 == frozenset(g82["W64"]), "key control: Q65's orbit 1 is Q82's selected orbit")
    check(len(O1) == len(O3) == len(X) == 8 and not (O1 & O3) and not (O1 & X) and not (O3 & X),
          "three disjoint Q24 orbits of 8 classes")
    eq, data = frozenset(g82["eq"]), g82["data"]
    out = {}
    for lab, O in (("orbit 1 (likelihood / bridge / time reversal + bridge)", O1),
                   ("orbit 3 (n-step conditioning, n = 3..11)", O3),
                   ("orbit X (n >= 12 and the Doob limit)", X)):
        base = {data[D][:4] for D in O}
        check(len(base) == 1, f"{lab}: pole data (a2, a4, s, q) constant on the orbit")
        a2, a4, sm, q = next(iter(base))
        disc = 2 * q - sm * sm                     # (mu+ - mu-)^2, rational
        check(disc > 0, f"{lab}: Walsh-3 pair non-degenerate")
        devs = sorted({data[D][4] - 2 * sm for D in O})   # P3 weights are 2 +- dev / sqrt(disc)
        hit = len(O & eq)
        out[lab] = (hit, devs, disc)
        print(f"  {lab}: (4,2,2,0) on {hit}/8 classes; poles P5 16+({a2})c, P3 18+(3/2 +- sqrt({disc})/2)c, "
              f"dark 16+({a4})c")
        for dv in devs:
            n_d = sum(1 for D in O if data[D][4] - 2 * sm == dv)
            w = 2 + float(dv) / float(disc) ** 0.5
            print(f"      {n_d} classes: P3 weights 2 +- ({dv})/sqrt({disc}) = ({w:.6f}, {4 - w:.6f})")
    v = list(out.values())
    check(v[0][0] == 8 and v[0][1] == [0], "orbit 1 carries (4,2,2,0) exactly (Q82 2b reproduced)")
    check(v[1][0] == 0 and 0 not in v[1][1], "orbit 3: (4,2,2,0) fails on all 8 classes")
    check(v[2][0] == 0 and 0 not in v[2][1], "orbit X: (4,2,2,0) fails on all 8 classes")
    check((v[1][2], v[2][2]) == (Fr(37, 100), Fr(29, 100)), "Walsh-3 splittings 37/100 (orbit 3), 29/100 (orbit X)")
    return out


def rerun(scripts):
    print("Re-executing every cited registry check (sandbox) ...")
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
    bad = 0
    for rid, cid, path, sha, c in scripts:
        t0 = time.time()
        try:
            p = subprocess.run(shlex.split(c["run"]), cwd=ROOT, capture_output=True, text=True,
                               timeout=c.get("timeout", 300), env=env)
            rc = p.returncode
        except subprocess.TimeoutExpired:
            rc = "timeout"
        bad += rc != 0
        print(f"  {cid:48s} exit {rc} in {time.time() - t0:.1f} s")
    return bad


def main() -> int:
    L = load()
    ncell = part_a(L)
    scripts = part_b(L)
    tagged = part_c(L)
    R = part_d(L)
    E = part_e()
    check(E is not None, "Part E did not complete")

    # Every number RESULT.md states is asserted here.
    D = L["meta"]["data"]
    check(len(L["row"]) == 39, f"row count {len(L['row'])} != 39")
    check(ncell == 80, f"cell count {ncell} != 80")
    check(len(scripts) == 66, f"cited certificate count {len(scripts)} != 66")
    check(len(tagged) == 47, f"Gate A-tagged Q-numbers {len(tagged)} != 47")
    check((R["tested"], R["decided"], len(R["untested"])) == (52, 46, 92),
          f"matrix (tested, decided, untested) = {(R['tested'], R['decided'], len(R['untested']))} != (52, 46, 92)")
    check(R["n_sel"] == 0, "an unconditional selection appeared in the record")
    check(set(R["disagree"]) == {"dictionary"}, f"disagreement set {sorted(R['disagree'])} != ['dictionary']")
    check(R["disagree"].get("dictionary") == ["orbit 1", "orbit 3", "orbit 5", "orbit X (non-exceptional)"],
          f"dictionary values {R['disagree'].get('dictionary')}")
    check(sorted(R["sel"]["lift"]) == ["sigma1"], "lift: every conditional selection should be sigma1")
    never = sorted(d for d, st in R["status"].items() if st.startswith("never selected"))
    check(never == ["coefficient_c", "time_generator", "transport"],
          f"data never selected: {never} != ['coefficient_c', 'time_generator', 'transport']")
    for d in ("dictionary", "lift", "chronology", "source_weights", "clock"):
        check(R["status"][d] == "selected only conditionally", f"{d} status changed: {R['status'][d]}")
    p23 = defaultdict(list)
    for p, d in R["p23_untested"]:
        p23[p].append(d)
    check(len(p23["mdl"]) == len(D), "mdl should be untested on every datum")
    check(len(p23["max_entropy_rate"]) == len(D), "max_entropy_rate (no reference potential) should be untested on every datum")
    kms_tested = sorted(set(D) - set(p23["kms"]))
    check(kms_tested == ["clock", "time_generator"], f"kms tested on {kms_tested}")
    check(sorted(set(D) - set(p23["time_reversal"])) == ["chronology", "dictionary", "lift", "source_weights"],
          "time_reversal coverage changed")
    check(len(R["down"]) == 17, f"rows downstream of Q64/Q72: {len(R['down'])} != 17")
    check(R["pos_down"] == ["Q73", "Q77", "Q82"], f"conditional selections downstream of Q64/Q72: {R['pos_down']}")
    print()
    print(f"SUMMARY  rows {len(L['row'])}, cells {ncell}, certificates {len(scripts)}, Gate A Q-numbers covered "
          f"{len(tagged)}; matrix {len(D)}x{len(L['meta']['premises'])}: tested {R['tested']}, decided {R['decided']}, "
          f"never tested {len(R['untested'])}")
    print(f"SUMMARY  unconditional selections 0; conditional selections disagree only on the dictionary "
          f"(orbit 1 vs orbit 3 vs orbit 5 vs orbit X); never selected: {', '.join(never)}")
    print(f"SUMMARY  P2.3: mdl 0/{len(D)}, max_entropy_rate 0/{len(D)}, kms {len(kms_tested)}/{len(D)} "
          f"({', '.join(kms_tested)})")

    print("SUMMARY  (4,2,2,0) holds on orbit 1 and on none of the 16 classes of orbits 3 and X: the source weights "
          "exclude both large-deviation branches, for every c > 0")

    if "--rerun" in sys.argv:
        bad = rerun(scripts)
        check(bad == 0, f"{bad} cited certificates did not exit 0")

    if FAILS:
        print(f"\nFAILED: {len(FAILS)} check(s)")
        return 1
    print("\nPASS (ledger consistent with registry and log; classification numbers as stated)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
