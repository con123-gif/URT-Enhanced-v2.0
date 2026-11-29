#!/usr/bin/env python3
"""RUN108 — optional single-prefix hook for the existing authenticated shared replay.
29 November 2026, PARTIAL / PREPARED, not native executed. Credit Alpöge,
Sernau, Anthropic collaborators and Claude. Compact 72fead102f663d5c7a407964a13dc0cf9d977207,
Lean 4.35.0 / Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Manager board 50947d6ebe5750ca135b72e4036347058aeb2e86; live ledger
d684caadf5923b272a2563793942e854a2118877; spine fa33613328e5f092bcfae94b5ceb2b7d48f9871b.
Mission, pinned sprint/lightning instructions and five checkpoints consulted.

Actual scalar receipt 46287290844 persisted a0dc1027a99d6b2d053d7f9ea5df96dd6ac3bff2:
error rc1, 819.04s, 17:16:23 UTC. Artifact 15320668959 digest independently
listed 0826e14bc5822dd354b163c9e3383d0df48fa8b597238d11fcba94ae8cdd3139.
Manager and formal audit ad58680fb37c9d90184e05b9a7524ba3895cd946 report
41/42 exits zero, 40 guarded stages; four standard rank axioms and guard
marker, but parser error at 198:75 unexpected 'open', no clean rank object.
No independent log download in this turn. Parser status 404 twice; sole
integration replay already registered. No duplicate job or protected edit.

Actual RUN92 driver d4d34e0e158cff60a2a109f352920e009afd518b lines 127–145
constructs LEAN_PATH from current dest, prior dirs and native_path, checks
exit, original guard and axioms, hashes object, appends dest and saves.
Hook belongs after that save, BEFORE next rank stage, preserving all
previous environment bytes. Never call lake env again (could reset path).
An audit failure is recorded separately and cannot satisfy the additional
role acceptance predicate; it does not suppress the existing rank attempt
or change original kernel/terminal flags. No proof source modifications.

Executed connector JS checks: 11/11 actual source/manifest/anchor/count
checks, 3/3 missing/duplicate/already-inserted anchor controls rejected.
11 unique callers, 27 VALUE and 3 TYPE requirements. Exact reverse patch
equals original driver. Original RUN103 and RUN104 renderer hashes matched.
These are source tests, not Python or Lean execution of this hook.
Same-q environment must contain actual margin, gauge, tail, nested and
family objects plus full pinned Lean/Mathlib/import cache. No new
mathematical assumptions, no actual retirement, no O(N) discovery claim.

RESUME HERE (integration, manager, audit): use prefix_role_postcheck in
the existing authenticated workspace only (no new dispatch); if integration
needs a future shared replay, patch its already-prepared inner driver
before compile, bind prefix_role_postcheck in the inner exec globals.
Do not change the already-registered parser run. Read separate
RUN108PrefixRole/receipt.json and probe.log; require ok=true and actual
RUN103_PREFIX_ROLE_POSTCHECK_OK, all 11 named axiom reports. If absent,
record exact import/cache blocker and do not claim PASS. Keep both frozen
RUN109/RUN119, all terminal masks and A1–C3 OPEN (D/E conditional).
"""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

HERE = Path(__file__).resolve().parent
PINS = {
    "RUN103_SPRINT_STAGE_ROLE_POSTCHECK.py": "b04c6b73861e5eb178a6ede65f1a396524f7648f",
    "RUN104_SPRINT_NESTED_ROLE_POSTCHECK.py": "f819081d30c8d2569f30ea93e829708b419c486c",
}
CALLERS = [
    "Data.audit_actual_prime_margin_from_source",
    "Data.urt_actual_prime_gauge",
    "Data.urt_integral_selected_tail",
    "Data.urt_prime_J_le_x_allowedLoss",
    "Data.urt_prime_J_weighted_budget",
    "Data.urt_integral_selected_tail_budget",
    "urt_nested_short_basis",
    "Data.urt_hybrid_family_of_sets",
    "Data.urt_hybrid_star_of_sets",
    "Data.audit_tail_of_image2",
    "Data.audit_same_q_hybrid_star"
]
ANCHOR = "            dirs.append(dest)\n            save()\n        env[\"LEAN_PATH\"]=os.pathsep.join([*map(str,dirs),native_path])"
REPLACEMENT = "            dirs.append(dest)\n            save()\n            if module == \"URTSameQRankFamilyJunction\":\n                prefix_role_postcheck(root, env, bin, out, opts, native, SWARM)\n        env[\"LEAN_PATH\"]=os.pathsep.join([*map(str,dirs),native_path])"
MARKER = "RUN103_PREFIX_ROLE_POSTCHECK_OK"

def blob(path):
    b = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()

def patch_driver(source):
    if source.count(ANCHOR) != 1 or REPLACEMENT in source:
        raise ValueError("missing, duplicate or already inserted RUN108 anchor")
    changed = source.replace(ANCHOR, REPLACEMENT, 1)
    if changed.replace(REPLACEMENT, ANCHOR, 1) != source:
        raise ValueError("nonreversible hook")
    return changed

def render(target):
    for name, sha in PINS.items():
        if blob(HERE / name) != sha:
            raise ValueError("renderer changed: " + name)
    import RUN104_SPRINT_NESTED_ROLE_POSTCHECK as w
    r = w.previous
    rows = [g for s in ("margin", "gauge", "tail", "nested", "family")
            for g in r.GROUPS[s]]
    if ([g[0] for g in rows] != CALLERS or len(set(CALLERS)) != 11
        or sum(len(g[1]) for g in rows) != 27
        or sum(len(g[2]) for g in rows) != 3):
        raise ValueError("prefix role manifest drift")
    r.GROUPS["prefix"] = rows
    r.MODULES["prefix"] = "URTSameQRankFamilyJunction"
    with target.open("x", encoding="utf-8") as f:
        f.write(r.render("prefix"))

def prefix_role_postcheck(root, env, bin, out, opts, native, SWARM):
    # The original stage has already returned 0 and passed original guards.
    # Keep this observational check isolated from the rank/terminal state.
    work = out / "RUN108PrefixRole"
    work.mkdir(exist_ok=False)
    src = work / "RUN107Prefix.lean"
    log = work / "probe.log"
    receipt = {"ok": False, "expected_value": 27, "expected_type": 3,
               "expected_callers": CALLERS, "native_attempted": False}
    try:
        worker = SWARM / "specialists/kernel_extractor/compact/RUN108_SPRINT_PREFIX_HOOK.py"
        with (work / "render.log").open("x") as f:
            proc = subprocess.run([sys.executable, str(worker), "--render", str(src)],
                                  cwd=root, env=env, stdout=f,
                                  stderr=subprocess.STDOUT, timeout=60)
        receipt["render_returncode"] = proc.returncode
        if proc.returncode:
            raise RuntimeError("prefix rendering failed; inspect render.log")
        receipt["source_sha256"] = hashlib.sha256(src.read_bytes()).hexdigest()
        receipt["native_attempted"] = True
        run = native.step([bin/"lean", *opts, "-Dpp.fullNames=true",
                           "-Ddebug.skipKernelTC=false", "-j", "2", "-R", work, src],
                          root, dict(env), log, 900)
        receipt["native"] = run
        if run["returncode"] != 0:
            raise RuntimeError("prefix probe nonzero exit; inspect probe.log")
        run.update(native.audit(log, CALLERS))
        receipt["marker_observed"] = MARKER in log.read_text()
        receipt["ok"] = bool(run["axiom_audit_ok"] and receipt["marker_observed"])
        if not receipt["ok"]:
            raise RuntimeError("prefix role/axiom marker incomplete")
    except Exception as exc:
        receipt["error"] = repr(exc)
    finally:
        native.dump(work / "receipt.json", receipt)
    return receipt

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--render":
        render(Path(sys.argv[2]))
    else:
        raise SystemExit("Use --render NEW_PATH or import patch_driver/prefix_role_postcheck")
