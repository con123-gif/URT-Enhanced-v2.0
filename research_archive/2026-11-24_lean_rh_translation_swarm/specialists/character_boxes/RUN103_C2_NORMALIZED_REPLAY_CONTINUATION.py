#!/usr/bin/env python3
"""RUN103 — 28 November 2026. PREPARED native replay continuation.
Credit Alpöge, Sernau, Anthropic collaborators and Claude.
Compact lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Mission/spine/ledger 3adc76221a978016e3505cdf3e36ad688354d7d7,
1c4608f2190154fd4bc4b38fc77db10ec5e60e64,579ecc1cafdb28eae7d1c97565700c571dfa7484.
AGENTS, SWARM, HANDOFF, EXPANSION read. Latest peer editor 582741f9
already joins accepted baseline star to the native endpoint. Galois
906d9a85 joins its finite-fit candidate to baseline; theta 24735505
repairs future-name quotation diagnostics. Do not duplicate those joins.

Actual RUN102 state queries (status, squared receipt, six-root comparison)
all returned 404 at inspection; original repair workflow 46145848283
cancelled. Shared compute 46149809428 was executing editor dircost,
not C2; 46150386696 pending. No inference of a new C2 failure or PASS.
Retain the real earlier compiler receipt 46131256694 separately.
No local lean/lake/elan; git remote DNS failed in this session.

New: executable continuation for the already prepared RUN100 strengthened
C, in the SAME authenticated restored workspace as RUN102. No new
mathematical premise, no separate cold build and no alteration of any
existing queue, workflow or baseline source. After the six-root audit
is actually accepted, run the stronger module and audit 11 unique
roots, including its sharp star, all requested axiom probes, exact
original statement controls, reciprocal height and combined budget.
Original baseline receipts stay independent even if the continuation
fails. Never equate absence of an old direct supplier with global
deletion; record old indirect paths. The original A/B family, same
independent y, near-rank premise, same index and all-conjugate bound,
one fit family, and nonzero volume ratio all survive. The candidate
C is d(H-L)<=V+2delta with J+E+b<L; the sharp star is
mR<=2L+4x^99+10log(1+b^2)B<=logB^2 B.
This is not another new scalar estimate or full RH proof.

Actually executed connector checks: three exact input blobs, unique
reversible post-audit hook, three invalid hook cases rejected,
ten compiler probes and eleven distinct graph roots extracted, and
40/40 synthetic root-mask negative controls rejected (25 missing
supplier edges, 15 forbidden edges). Initial source check used fully
qualified names for dot-notation suppliers and was corrected; it was
not an elaborated proof check. The mask fixture is not a native graph.
No new Lean/rh_scan/prune/reduce/auto/frontier run, graph or axiom
receipt, no root retirement; this script's Python execution is pending.

RESUME HERE: inspect actual RUN102 receipt first. In its authenticated
workspace invoke replay_normalized after baseline acceptance, or use
this exact co-staged driver on the next shared restore if still needed.
Inspect normalized/run103_normalized_results.json and
normalized/eleven_root_comparison.json; repair the first real compiler
or graph diagnostic. If accepted, hand the resulting exact RUN100
object and root masks to RUN101 peer integration. Do not launch a
duplicate cold build or rerun an already accepted stage gratuitously.
HANDOFF integration/kernel/audit. RH OPEN.
"""
import json
import os
from pathlib import Path
import sys

import RUN102_C2_RETAINED_GRAPH_PERMISSION_REPAIR as previous
import RUN94_C2_AUTHENTICATED_CACHE_QUEUE as queue

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "RUN100_COMPACT_C2_NORMALIZED_NEAR_RANK.lean"
PINS = {
    previous.OLD: "d4d34e0e158cff60a2a109f352920e009afd518b",
    Path(previous.__file__): "039ef70cffe77b765dad2aa16d82de5d2d82b3be",
    SOURCE: "1c1e2d9ce2fa7b4556c43a4f1e8030241156ebaf",
}
MODULE = "C2NearRankNormalized"
PROBES = [
    "Data.integral_forms_long",
    "Data.run100_integral_forms_long_original",
    "Data.run100_heightLe_liftVolume_ratio_exact",
    "Data.run100_heightLe_volume_ratio_sq_exact",
    "Data.run100_chainBudget_normalized",
    "Data.run100_combined_budget_lt",
    "Data.run100_integral_forms_long_near_rank",
    "run100_original_star_control",
    "run100_star_inequality",
    "run100_heightLe_nonneg_arch",
]
ROOTS = PROBES + ["run100_star_sharp_error"]
REQUIRED = {
    "Data.run100_integral_forms_long_original": [
        "Data.run100_integral_forms_long_near_rank"],
    "Data.run100_integral_forms_long_near_rank": [
        "Data.run100_combined_budget_lt", "Data.heightLe_volume_rows",
        "Data.run100_heightLe_volume_ratio_sq_exact", "c2_exists_isFitFamily",
        "run100_heightLe_nonneg_arch", "Data.volume_iota_eq_prod_liftVolume",
        "HeightLe.pow", "HeightLe.mul", "HeightLe.mono"],
    "Data.run100_heightLe_volume_ratio_sq_exact": [
        "Data.run100_heightLe_liftVolume_ratio_exact",
        "Data.volume_iota_eq_prod_liftVolume"],
    "Data.run100_combined_budget_lt": [
        "Data.run100_chainBudget_normalized", "Data.le_of_hasLogBound",
        "Data.lt_of_hasLogBound"],
    "run100_original_star_control": [
        "Data.integral_forms_long", "Data.exists_family_covolumeSq_le"],
    "run100_star_inequality": [
        "run100_star_sharp_error", "Data.run100_integral_forms_long_near_rank",
        "Data.exists_family_covolumeSq_le", "Data.finrank_rows_ne_zero",
        "Data.abs_mainHeight_add_remainder_le", "Data.le_of_hasLogBound"],
    "run100_heightLe_nonneg_arch": [
        "run100_isAlgebraic_of_arch", "log_product_formula"],
}
FORBIDDEN = ["New.grh", "riemannHypothesis", "Main.riemannHypothesis",
             "star_inequality", "run100_original_star_control"]
TARGETS = ["Data.run100_integral_forms_long_near_rank",
           "Data.run100_integral_forms_long_original", "run100_star_inequality"]
STALE = ["Data.integral_forms_long", "Data.heightLe_volume_ratio_sq",
         "HeightLe.nonneg", "exists_isFitFamily", "heightLe_liftVolume_ratio",
         "c2_exists_isFitFamily", "Data.heightLe_volume_rows"]
WATCHED = set(ROOTS + FORBIDDEN + STALE)
for names in REQUIRED.values():
    WATCHED.update(names)

def need(ok, reason):
    if not ok:
        raise RuntimeError(reason)

def bit(root):
    return 1 << ROOTS.index(root)

def guards(masks):
    def reaches(root, name):
        return bool(masks.get(name, 0) & bit(root))
    checks = {"root:" + r: reaches(r, r) for r in ROOTS}
    for r, names in REQUIRED.items():
        for name in names:
            checks[r + " -> " + name] = reaches(r, name)
    for r in TARGETS:
        for name in FORBIDDEN:
            checks[r + " !-> " + name] = not reaches(r, name)
    return checks

ANCHOR = ('    except Exception as exc:\n'
          '        state["failure"]=str(exc); save(); raise\n\n'
          'if __name__=="__main__": main()')
HOOK = ('    except Exception as exc:\n'
        '        state["failure"]=str(exc); save(); raise\n'
        '    replay_normalized(root, value, dirs, env, bin, native_path, opts, out)\n\n'
        'if __name__=="__main__": main()')

def patch(raw):
    need(raw.count(ANCHOR) == 1 and HOOK not in raw,
         "nonunique post-acceptance continuation anchor")
    revised = raw.replace(ANCHOR, HOOK, 1)
    need(revised.count(HOOK) == 1 and revised.replace(HOOK, ANCHOR, 1) == raw,
         "nonreversible continuation")
    return revised

def preflight():
    for path, sha in PINS.items():
        need(queue.blob(path) == sha, "changed source: " + str(path))
    raw = SOURCE.read_text()
    need([s.split(" ", 2)[2] for s in raw.splitlines()
          if s.startswith("#print axioms ")] == PROBES, "changed compiler probes")
    need(len(ROOTS) == len(set(ROOTS)) == 11, "changed graph roots")
    need(not any(s.strip() in ("import Main", "import New.Main")
                 for s in raw.splitlines()), "forbidden root import")

def self_test():
    preflight()
    raw = previous.OLD.read_text()
    for bad in (raw.replace(ANCHOR, ""), raw.replace(ANCHOR, ANCHOR+"\n"+ANCHOR),
                patch(raw)):
        try:
            patch(bad)
        except RuntimeError:
            pass
        else:
            raise RuntimeError("bad continuation anchor accepted")
    masks = {r: bit(r) for r in ROOTS}
    for r, names in REQUIRED.items():
        for name in names:
            masks[name] = masks.get(name, 0) | bit(r)
    need(all(guards(masks).values()), "valid synthetic masks rejected")
    count = 0
    for r, names in REQUIRED.items():
        for name in names:
            bad = dict(masks)
            bad[name] &= ~bit(r)
            need(not all(guards(bad).values()), "missing edge accepted")
            count += 1
    for r in TARGETS:
        for name in FORBIDDEN:
            bad = dict(masks)
            bad[name] = bad.get(name, 0) | bit(r)
            need(not all(guards(bad).values()), "forbidden edge accepted")
            count += 1
    need(count == 40, "changed negative-control roster")
    print("Three hook controls and 40 synthetic mask controls rejected; no Lean replay")

def replay_normalized(root, value, dirs, env, bin, native_path, opts, baseline):
    """Called only in the already authenticated RUN102 process after its audit."""
    from RUN89_C2_RESTORED_STAR_REPLAY import (
        native, execute_graph, archive_before_audit, graph, digest)
    preflight()
    baseline = Path(baseline)
    prior = json.loads((baseline/"run92_squared_star_results.json").read_text())
    comparison = json.loads((baseline/"six_root_comparison.json").read_text())
    need(prior["all_requested_checks_ok"] and prior["new_Lean_execution"]
         and not prior["full_RH_replay"] and len(comparison["comparisons"]) == 2
         and all(comparison["checks"].values()), "baseline graph not accepted")
    out = baseline/"normalized"
    out.mkdir(exist_ok=False)
    state = {"full_RH_replay":False, "human_assembly_verified":False,
             "all_requested_checks_ok":False, "new_Lean_execution":False,
             "baseline_receipt_sha256":digest(baseline/"run92_squared_star_results.json"),
             "baseline_comparison_sha256":digest(baseline/"six_root_comparison.json"),
             "source_blob":PINS[SOURCE], "roots":ROOTS, "steps":{}}
    def save():
        native.dump(out/"run103_normalized_results.json",state)
    save()
    try:
        dest = out/MODULE
        dest.mkdir()
        src = dest/(MODULE+".lean")
        src.write_bytes(SOURCE.read_bytes())
        env = dict(env)
        env["LEAN_PATH"] = os.pathsep.join([str(dest), *map(str,dirs), native_path])
        state["new_Lean_execution"] = True
        save()
        log = out/(MODULE+".log")
        obj = dest/(MODULE+".olean")
        run = native.step([bin/"lean", *opts, "-Dpp.fullNames=true",
            "-Ddebug.skipKernelTC=false", "-j", "2", "-R", dest, "-o", obj, src],
            root, env, log, 3600)
        state["steps"][MODULE] = run
        save()
        need(run["returncode"] == 0, "first failed phase: normalized compiler")
        run.update(native.audit(log, PROBES))
        run["guard_observed"] = "RUN100_NORMALIZED_NEAR_RANK_GUARDS_OK" in log.read_text()
        save()
        need(run["axiom_audit_ok"] and run["guard_observed"],
             "missing compiler axiom or exact-statement guard")
        run["object_sha256"] = digest(obj)
        save()
        raw = out/"eleven_root_graph.jsonl"
        result = execute_graph(value/"earlier/native_exporter", root, env, bin,
                               MODULE, ROOTS, raw, out/"graph.log", 5400)
        state["steps"]["graph_export"] = result
        save()
        need(result["returncode"] == 0 and result["axiom_audit_ok"],
             "normalized native graph/axiom failure")
        graph.ROOTS = ROOTS
        packed = archive_before_audit(raw)
        graph.audit_union(packed, out, out)
        summary = json.loads((out/"union_summary.json").read_text())
        need(summary["missing"] == 0 and len(summary["per_root"]) == len(ROOTS)
             and all(x["exit"] == 0 for x in summary["per_root"].values()),
             "normalized graph incomplete")
        masks = {n:0 for n in WATCHED}
        with (out/"root_membership.jsonl").open() as f:
            for line in f:
                row = json.loads(line)
                if all(x[0] == "s" for x in row["id"]):
                    name = ".".join(str(x[1]) for x in row["id"])
                    if name in masks:
                        masks[name] = row["root_mask"]
        checks = guards(masks)
        hist = summary["mask_histogram"]
        def delta(a,b):
            return {
                "only_left":sum(v for m,v in hist.items() if int(m)&bit(a) and not int(m)&bit(b)),
                "only_right":sum(v for m,v in hist.items() if int(m)&bit(b) and not int(m)&bit(a))}
        pairs = [("Data.integral_forms_long","Data.run100_integral_forms_long_original"),
                 ("run100_original_star_control","run100_star_inequality")]
        native.dump(out/"eleven_root_comparison.json", {
            "checks":checks, "watched":masks,
            "comparisons":{a+" -> "+b:delta(a,b) for a,b in pairs},
            "retained_or_absent_old_paths":{r:{n:bool(masks[n]&bit(r)) for n in STALE}
                                           for r in TARGETS},
            "original_star_source_control_not_upstream_object":True,
            "full_RH_replay":False})
        need(all(checks.values()), "normalized graph failed supplier or exclusion guard")
        state.update(all_requested_checks_ok=True, graph_receipt=summary)
        save()
    except Exception as exc:
        state["failure"] = str(exc)
        save()
        raise

def main():
    preflight()
    if sys.argv[1:] == ["--self-test"]:
        self_test()
        return
    if "--artifact" not in sys.argv:
        queue.DRIVER = Path(__file__).resolve()
        queue.INPUTS.update(PINS)
        queue.main()
        return
    source = patch(previous.patch(previous.OLD.read_text()))
    exec(compile(source, str(previous.OLD), "exec"), {
        "__name__":"__main__", "__file__":str(previous.OLD),
        "restore_extended":previous.restore_extended,
        "preflight":previous.repair.preflight,
        "normalize_path":previous.repair.normalize_path,
        "authorize_exporter":previous.authorize_exporter,
        "replay_normalized":replay_normalized})

if __name__ == "__main__":
    main()
