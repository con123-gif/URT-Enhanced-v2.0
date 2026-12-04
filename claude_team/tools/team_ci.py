#!/usr/bin/env python3
"""Claude team CI: run the registered team checks, then merge into summary.md, board.md and results.json.

Checks are discovered from claude_team/results/*/check.toml (no shared registry, so lanes never conflict).

  run   --out PART [--select all|event] [--shard i/n] [--only ID ...] [--budget-minutes 40]
        A push runs only the infra checks and the checks whose folders changed since the last published run
        (--select event --since SHA), so a session gets its verdict in minutes. The hourly schedule runs everything, sharded across parallel jobs.
  merge --parts DIR... --out OUT [--state-dir .state]
        Combines the parts; checks not run this time carry their previous status forward (marked ↻), so the
        summary always lists every check. A gating check whose latest status is not pass makes the verdict FAIL.
  list
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEAM = ROOT / "claude_team"
REQUIRED = {"id": str, "lane": str, "problem": str, "claim": str, "run": str, "timeout_seconds": int, "gating": bool}
CLAIMS = {"theorem", "obstruction", "lemma", "classification", "computation", "review", "inconclusive", "regression"}
ICON = {"pass": "✅ pass", "fail": "❌ fail", "timeout": "⏱️ timeout", "error": "⚠️ error",
        "skipped-budget": "⏭️ skipped (budget)", "not-run": "· not run yet"}


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def discover() -> tuple[list[dict], list[str]]:
    checks, problems, seen = [], [], {}
    for f in sorted(TEAM.glob("results/*/check.toml")):
        rel = f.relative_to(ROOT).as_posix()
        try:
            c = tomllib.loads(f.read_text())
        except Exception as e:
            problems.append(f"{rel}: unparsable ({e})")
            continue
        bad = [k for k, t in REQUIRED.items() if not isinstance(c.get(k), t)]
        if bad:
            problems.append(f"{rel}: missing or mistyped {', '.join(bad)}")
            continue
        if c["claim"] not in CLAIMS:
            problems.append(f"{rel}: claim '{c['claim']}' not in {sorted(CLAIMS)}")
            continue
        if not c["id"].startswith(c["lane"] + "."):
            problems.append(f"{rel}: id '{c['id']}' must start with '{c['lane']}.'")
            continue
        if c["id"] in seen:
            problems.append(f"{rel}: duplicate id '{c['id']}' (also {seen[c['id']]})")
            continue
        seen[c["id"]] = rel
        c["dir"] = str(f.parent)
        c["folder"] = f.parent.relative_to(ROOT).as_posix()
        checks.append(c)
    checks.sort(key=lambda c: (not c["gating"], c["id"]))
    return checks, problems


def touched_files(since: str | None) -> set[str] | None:
    """Files changed since the last published team-CI run (None = unknown, so run everything).

    Using the last published run as the baseline, rather than this push's own commits, means that a run which
    GitHub superseded while pending is still covered by the run that replaced it."""
    if not since:
        return None
    ok = subprocess.run(["git", "cat-file", "-e", f"{since}^{{commit}}"], cwd=ROOT, capture_output=True)
    if ok.returncode != 0:
        return None
    p = subprocess.run(["git", "diff", "--name-only", since, "HEAD"], cwd=ROOT, text=True, capture_output=True)
    if p.returncode != 0:
        return None
    return {line.strip() for line in p.stdout.splitlines() if line.strip()}


def select(checks: list[dict], how: str, since: str | None = None) -> list[dict]:
    if how != "event":
        return checks
    files = touched_files(since)
    if files is None or any(f.startswith("claude_team/tools/") or f.startswith(".github/") for f in files):
        return checks
    return [c for c in checks if c["lane"] == "infra" or any(f.startswith(c["folder"] + "/") for f in files)]


def run_check(c: dict, logdir: Path) -> dict:
    limit = min(int(c["timeout_seconds"]), 300 if c["gating"] else 1800)
    env = dict(os.environ, PYTHONHASHSEED="0", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1",
               MPLBACKEND="Agg", PYTHONDONTWRITEBYTECODE="1",
               PYTHONPATH=os.pathsep.join([str(ROOT), os.environ.get("PYTHONPATH", "")]).rstrip(os.pathsep))
    t0 = time.time()
    status, rc, out = "error", None, ""
    try:
        p = subprocess.run(["bash", "-c", c["run"]], cwd=c["dir"], env=env, text=True, capture_output=True,
                           timeout=limit)
        rc = p.returncode
        out = (p.stdout or "") + (("\n[stderr]\n" + p.stderr) if p.stderr else "")
        status = "pass" if rc == 0 else "fail"
    except subprocess.TimeoutExpired as e:
        status = "timeout"
        raw = e.stdout or ""
        out = raw.decode(errors="replace") if isinstance(raw, bytes) else raw
    except Exception as e:  # noqa: BLE001
        out = f"could not start: {e}"
    wall = round(time.time() - t0, 2)
    (logdir / f"{c['id']}.log").write_text(out[-200_000:])
    return {"id": c["id"], "lane": c["lane"], "problem": c["problem"], "claim": c["claim"], "gating": c["gating"],
            "folder": c["folder"], "status": status, "returncode": rc, "wall": wall,
            "tail": "\n".join(out.strip().splitlines()[-25:]), "run_id": os.environ.get("GITHUB_RUN_ID", "local")}


def cmd_run(a) -> int:
    out = Path(a.out)
    (out / "logs").mkdir(parents=True, exist_ok=True)
    checks, problems = discover()
    chosen = select(checks, a.select, a.since)
    if a.only:
        chosen = [c for c in chosen if c["id"] in a.only]
    i, n = (int(x) for x in a.shard.split("/"))
    chosen = [c for k, c in enumerate(chosen) if k % n == i]
    deadline = time.time() + a.budget_minutes * 60
    results = []
    for c in chosen:
        if not c["gating"] and time.time() > deadline:
            r = {k: c[k] for k in ("id", "lane", "problem", "claim", "gating", "folder")}
            r.update(status="skipped-budget", returncode=None, wall=0, tail="", run_id=os.environ.get("GITHUB_RUN_ID", "local"))
        else:
            r = run_check(c, out / "logs")
        print(f"{r['status']:<15} {r['wall']:>8.2f}s  {r['id']}", flush=True)
        results.append(r)
    (out / "part.json").write_text(json.dumps({"shard": a.shard, "select": a.select, "results": results,
                                               "registry_problems": problems}, indent=1))
    bad = [r for r in results if r["gating"] and r["status"] != "pass"]
    print(f"part {a.shard}: {len(results)} run, {len(bad)} gating not passing, {len(problems)} registry problems")
    return 1 if (bad or problems) else 0


# ----------------------------------------------------------------------------- merge + rendering
def read_notebook(lane_dir: Path) -> dict:
    nb = lane_dir / "NOTEBOOK.md"
    info = {"target": "", "last": "", "lock": ""}
    if nb.exists():
        for line in nb.read_text().splitlines():
            if line.startswith("- Current target:") and not info["target"]:
                info["target"] = line.split(":", 1)[1].strip()
            if line.startswith("### ") and not info["last"]:
                info["last"] = line[4:].strip()
    lk = lane_dir / "LOCK"
    if lk.exists():
        try:
            info["lock"] = f"working since {json.loads(lk.read_text()).get('since', '?')}"
        except Exception:
            info["lock"] = "lock unreadable"
    return info


def review_state(folder: Path) -> str:
    r = folder / "RESULT.md"
    if not r.exists():
        return "no RESULT.md"
    m = re.search(r"^- Review:\s*(.+)$", r.read_text(), re.M)
    return m.group(1).strip() if m else "missing"


def jobs_rows(state_dir: Path | None) -> list[str]:
    rows = []
    for f in sorted(TEAM.glob("jobs/*.toml")):
        try:
            j = tomllib.loads(f.read_text())
        except Exception:
            rows.append(f"| `{f.stem}` | ? | unparsable job file | | | |")
            continue
        jid = j.get("id", f.stem)
        state, wall, code = "queued", "", ""
        if state_dir:
            st = state_dir / "compute" / jid / "status.json"
            if st.exists():
                try:
                    s = json.loads(st.read_text())
                    state, wall, code = s.get("status", "?"), f"{s.get('wall_seconds', '')} s", str(s.get("exit_code", ""))
                except Exception:
                    state = "done (unreadable)"
            elif (state_dir / "claims" / f"{jid}.json").exists():
                state = "running"
        q = (j.get("question") or "").replace("|", "/")[:90]
        rows.append(f"| `{jid}` | {j.get('lane', '?')} | {state} | {wall} | {code} | {q} |")
    return rows


def render_board(full: list[dict], problems: list[str], state_dir: Path | None, stamp: str) -> str:
    lines = ["# Claude team board", "",
             f"Updated {stamp}. Protocol `claude_team/README.md` · programme `claude_team/PROGRAMME.md` · "
             "throttle `claude_team/CONTROL.toml` · CI `summary.md` · farm `compute/INDEX.md`.", ""]
    prog = (TEAM / "PROGRAMME.md").read_text() if (TEAM / "PROGRAMME.md").exists() else ""
    m = re.search(r"## Board\n\n(.*?)(?:\n\n|\Z)", prog, re.S)
    lines += ["## Problems", "", (m.group(1).strip() if m else "_PROGRAMME.md has no board table_"), ""]
    try:
        control = tomllib.loads((TEAM / "CONTROL.toml").read_text())
    except Exception:
        control = {"lanes": {}}
    lines += ["## Lanes", "", f"Paused: **{control.get('paused')}**", "",
              "| Lane | State | Current target | Last entry |", "|---|---|---|---|"]
    for lane, cfg in control.get("lanes", {}).items():
        info = read_notebook(TEAM / "lanes" / lane)
        st = "parked" if not cfg.get("enabled", True) else (info["lock"] or "idle")
        lines.append(f"| {lane} | {st} | {info['target'][:140]} | {info['last'][:140]} |")
    by_folder = {r["folder"]: r for r in full}
    lines += ["", "## Results (newest first)", "", "| Result | Lane | Problem | Claim | Review | CI |", "|---|---|---|---|---|---|"]
    for d in sorted((p for p in TEAM.glob("results/*") if p.is_dir()), reverse=True):
        rel = d.relative_to(ROOT).as_posix()
        r = by_folder.get(rel)
        ci = ICON.get(r["status"], r["status"]) if r else "no check"
        lines.append(f"| `{d.name}` | {r['lane'] if r else '?'} | {r['problem'] if r else '?'} | "
                     f"{r['claim'] if r else '?'} | {review_state(d)} | {ci} |")
    lines += ["", "## Compute farm", "", "| Job | Lane | State | Wall | Exit | Question |", "|---|---|---|---|---|---|"]
    lines += jobs_rows(state_dir) or ["| _no jobs_ | | | | | |"]
    if problems:
        lines += ["", "## Registry problems", ""] + [f"- {p}" for p in problems]
    return "\n".join(lines) + "\n"


def cmd_merge(a) -> int:
    out = Path(a.out)
    (out / "logs").mkdir(parents=True, exist_ok=True)
    state_dir = Path(a.state_dir) if a.state_dir and Path(a.state_dir).exists() else None
    prev_results, prev_state = {}, {}
    if state_dir and (state_dir / "results.json").exists():
        try:
            prev_results = {r["id"]: r for r in json.loads((state_dir / "results.json").read_text()).get("results", [])}
        except Exception:
            prev_results = {}
    if state_dir and (state_dir / "state.json").exists():
        try:
            prev_state = json.loads((state_dir / "state.json").read_text())
        except Exception:
            prev_state = {}
    current, problems = {}, set()
    for d in a.parts:
        for pj in Path(d).rglob("part.json"):
            part = json.loads(pj.read_text())
            for r in part["results"]:
                current[r["id"]] = r
            problems.update(part.get("registry_problems", []))
            for log in (pj.parent / "logs").glob("*.log"):
                (out / "logs" / log.name).write_bytes(log.read_bytes())
    checks, disc_problems = discover()
    problems.update(disc_problems)
    full = []
    for c in checks:
        if c["id"] in current:
            r = dict(current[c["id"]], carried=False)
        elif c["id"] in prev_results:
            r = dict(prev_results[c["id"]], carried=True)
            r.update({k: c[k] for k in ("lane", "problem", "claim", "gating", "folder")})
        else:
            r = {k: c[k] for k in ("id", "lane", "problem", "claim", "gating", "folder")}
            r.update(status="not-run", returncode=None, wall=0, tail="", carried=False, run_id="")
        full.append(r)
    passes = dict(prev_state.get("passes", {}))
    for r in current.values():
        if r["status"] == "pass":
            passes[r["id"]] = passes.get(r["id"], 0) + 1
    gating_bad = [r for r in full if r["gating"] and r["status"] not in ("pass", "not-run")]
    verdict = "FAIL" if (gating_bad or problems) else "PASS"
    stamp = now()
    run_id = os.environ.get("GITHUB_RUN_ID", "local")
    repo = os.environ.get("GITHUB_REPOSITORY", "con123-gif/URT-Enhanced-v2.0")
    sha = os.environ.get("GITHUB_SHA") or subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True,
                                                         capture_output=True).stdout.strip()
    link = f"[run {run_id}](https://github.com/{repo}/actions/runs/{run_id})" if run_id != "local" else "local run"
    s = [f"# Claude team CI — {'✅' if verdict == 'PASS' else '❌'} {verdict}", "",
         f"{stamp} · {link} · `{sha[:7]}` · {os.environ.get('GITHUB_EVENT_NAME', 'local')} · "
         f"checkpoint #{prev_state.get('runs', 0) + 1}", "",
         f"{len(full)} checks · {len(current)} run now · {sum(r['status'] == 'pass' for r in full)} passing · "
         f"{len(gating_bad)} gating not passing · {len(problems)} registry problems · ↻ = status carried from an earlier run",
         "", "| Lane | Check | Problem | Claim | Gating | Status | Passing runs | Wall |", "|---|---|---|---|---|---|---|---|"]
    for r in full:
        mark = " ↻" if r.get("carried") else ""
        s.append(f"| {r['lane']} | `{r['id']}` | {r['problem']} | {r['claim']} | {'yes' if r['gating'] else 'no'} | "
                 f"{ICON.get(r['status'], r['status'])}{mark} | {passes.get(r['id'], 0)} | {r['wall']}s |")
    bad = [r for r in full if r["status"] not in ("pass", "skipped-budget", "not-run")]
    if bad or problems:
        s += ["", "## Failures"]
        s += [f"- registry: {p}" for p in sorted(problems)]
        for r in bad:
            s += ["", f"### `{r['id']}` — {r['status']} (exit {r['returncode']}, run {r.get('run_id', '')})", "",
                  "```", (r.get("tail") or "")[-4000:], "```"]
    (out / "summary.md").write_text("\n".join(s) + "\n")
    (out / "board.md").write_text(render_board(full, sorted(problems), state_dir, stamp))
    (out / "results.json").write_text(json.dumps({"verdict": verdict, "time": stamp, "run_id": run_id, "sha": sha,
                                                  "results": full, "registry_problems": sorted(problems)}, indent=1))
    (out / "state.json").write_text(json.dumps({"runs": prev_state.get("runs", 0) + 1, "passes": passes,
                                                "last_verdict": verdict, "last_time": stamp}, indent=1))
    (out / "history_line.json").write_text(json.dumps({"time": stamp, "run_id": run_id, "sha": sha, "verdict": verdict,
                                                       "ran": sorted(current), "failing": [r["id"] for r in bad]}) + "\n")
    print(f"verdict: {verdict} ({len(current)} run now, {len(full)} total)")
    return 1 if verdict == "FAIL" else 0


def cmd_list(a) -> int:
    checks, problems = discover()
    for c in checks:
        print(f"{c['id']:<50} {c['lane']:<9} gating={c['gating']!s:<5} {c['folder']}")
    for p in problems:
        print("PROBLEM:", p)
    return 1 if problems else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    # Local runs (README §9: `team_ci.py run --only <id>`) must not drop a part/ folder inside claude_team/, where
    # `lane.py commit` would stage it. The CI workflow always passes --out explicitly.
    r.add_argument("--out", default=str(Path(os.environ.get("TMPDIR", "/tmp")) / "claude_team_ci_part"))
    r.add_argument("--select", choices=["all", "event"], default="all")
    r.add_argument("--shard", default="0/1")
    r.add_argument("--since", help="sha of the last published run (with --select event)")
    r.add_argument("--only", nargs="*")
    r.add_argument("--budget-minutes", type=float, default=40)
    r.set_defaults(f=cmd_run)
    m = sub.add_parser("merge")
    m.add_argument("--parts", nargs="+", required=True)
    m.add_argument("--out", default="out")
    m.add_argument("--state-dir")
    m.set_defaults(f=cmd_merge)
    sub.add_parser("list").set_defaults(f=cmd_list)
    a = ap.parse_args()
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
