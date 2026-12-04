#!/usr/bin/env python3
"""Claude team compute farm: parallel GitHub Actions execution of claude_team/jobs/*.toml.

  plan   --state-dir .state [--cap 8]          pick queued jobs (respecting running claims), write claims
  run    <id> --out results                    execute one job (read-only token; this is the research code)
  record --results results --state-dir .state --selected '<json list>'
                                               persist compute/<id>/ on the state branch, drop claims, rebuild INDEX.md

A job file:
  id = "s1-classify-deg2"         # [a-z0-9-], equal to the file name, never reused
  lane = "s1"
  question = "what the outcome decides"
  command = "python claude_team/results/<dir>/search.py --part 1"   # run from the repository root
  timeout_minutes = 300           # <= 330
  outputs = ["claude_team/results/<dir>/out/*.json"]                 # files to keep (globs)
  priority = 5                    # lower runs sooner
  created = "2026-12-04T09:00:00Z"
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JOBS = ROOT / "claude_team" / "jobs"
ID = re.compile(r"[a-z0-9][a-z0-9-]{0,62}")
CLAIM_HOURS = 6.0
MAX_FILES_BYTES = 50 * 1024 * 1024


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def iso(t: dt.datetime) -> str:
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def load_jobs() -> list[dict]:
    jobs = []
    for f in sorted(JOBS.glob("*.toml")):
        try:
            j = tomllib.loads(f.read_text())
        except Exception as e:
            print(f"skip {f.name}: unparsable ({e})", file=sys.stderr)
            continue
        jid = j.get("id", "")
        if jid != f.stem or not ID.fullmatch(jid):
            print(f"skip {f.name}: id must equal the file name and match {ID.pattern}", file=sys.stderr)
            continue
        if not isinstance(j.get("command"), str) or not j["command"].strip():
            print(f"skip {f.name}: no command", file=sys.stderr)
            continue
        j["timeout_minutes"] = max(1, min(int(j.get("timeout_minutes", 60)), 330))
        j["priority"] = int(j.get("priority", 5))
        jobs.append(j)
    return jobs


def gh_output(**kv) -> None:
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a") as f:
            for k, v in kv.items():
                f.write(f"{k}={v}\n")


def cmd_plan(a) -> int:
    state = Path(a.state_dir)
    claims = state / "claims"
    claims.mkdir(parents=True, exist_ok=True)
    t = now()
    running, queued = 0, []
    for j in load_jobs():
        jid = j["id"]
        if (state / "compute" / jid / "status.json").exists():
            continue
        c = claims / f"{jid}.json"
        if c.exists():
            try:
                since = dt.datetime.fromisoformat(json.loads(c.read_text())["since"].replace("Z", "+00:00"))
            except Exception:
                since = t - dt.timedelta(days=1)
            if (t - since).total_seconds() < CLAIM_HOURS * 3600:
                running += 1
                continue
        queued.append((j["priority"], j.get("created", ""), jid))
    queued.sort()
    free = max(0, a.cap - running)
    sel = [jid for _, _, jid in queued[:free]]
    for jid in sel:
        (claims / f"{jid}.json").write_text(json.dumps({"id": jid, "since": iso(t),
                                                         "run_id": os.environ.get("GITHUB_RUN_ID", "local")}) + "\n")
    print(f"running {running}, queued {len(queued)}, launching {len(sel)}: {sel}")
    Path(a.selection).write_text(json.dumps(sel))
    gh_output(remaining=len(queued) - len(sel))
    return 0


def cmd_run(a) -> int:
    jobs = {j["id"]: j for j in load_jobs()}
    if a.id not in jobs:
        print(f"unknown or invalid job {a.id}", file=sys.stderr)
        return 2
    j = jobs[a.id]
    out = Path(a.out) / a.id
    out.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONHASHSEED="0", MPLBACKEND="Agg", PYTHONDONTWRITEBYTECODE="1",
               PYTHONPATH=os.pathsep.join([str(ROOT), os.environ.get("PYTHONPATH", "")]).rstrip(os.pathsep))
    started = now()
    t0 = time.time()
    status, code = "error", None
    with open(out / "stdout.txt", "w") as so, open(out / "stderr.txt", "w") as se:
        try:
            p = subprocess.run(["bash", "-c", j["command"]], cwd=ROOT, env=env, stdout=so, stderr=se,
                               timeout=j["timeout_minutes"] * 60)
            code = p.returncode
            status = "pass" if code == 0 else "fail"
        except subprocess.TimeoutExpired:
            status = "timeout"
        except Exception as e:  # noqa: BLE001
            se.write(f"could not start: {e}\n")
    wall = round(time.time() - t0, 1)
    for name in ("stdout.txt", "stderr.txt"):  # keep the tail of very long logs
        f = out / name
        if f.stat().st_size > 2_000_000:
            data = f.read_bytes()[-2_000_000:]
            f.write_bytes(b"[...truncated...]\n" + data)
    kept, total = [], 0
    for pattern in j.get("outputs", []):
        for src in sorted(glob.glob(str(ROOT / pattern), recursive=True)):
            sp = Path(src)
            if not sp.is_file():
                continue
            size = sp.stat().st_size
            if total + size > MAX_FILES_BYTES:
                kept.append(f"SKIPPED (size cap) {sp.relative_to(ROOT)}")
                continue
            dst = out / "files" / sp.relative_to(ROOT)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(sp, dst)
            kept.append(sp.relative_to(ROOT).as_posix())
            total += size
    status_doc = {"id": j["id"], "lane": j.get("lane"), "question": j.get("question", ""), "command": j["command"],
                  "status": status, "exit_code": code, "started": iso(started), "finished": iso(now()),
                  "wall_seconds": wall, "timeout_minutes": j["timeout_minutes"], "files": kept,
                  "sha": os.environ.get("GITHUB_SHA", ""), "run_id": os.environ.get("GITHUB_RUN_ID", "local")}
    (out / "status.json").write_text(json.dumps(status_doc, indent=1) + "\n")
    print(json.dumps(status_doc, indent=1))
    return 0  # the job outcome is data, not a farm failure


def index(state: Path) -> str:
    rows = ["# Claude team compute farm", "", f"Updated {iso(now())}.", "",
            "| Job | Lane | Status | Exit | Wall (s) | Finished | Question |", "|---|---|---|---|---|---|---|"]
    docs = []
    for st in state.glob("compute/*/status.json"):
        try:
            docs.append(json.loads(st.read_text()))
        except Exception:
            continue
    for d in sorted(docs, key=lambda d: d.get("finished", ""), reverse=True):
        q = (d.get("question") or "").replace("|", "/")[:90]
        rows.append(f"| `{d.get('id')}` | {d.get('lane')} | {d.get('status')} | {d.get('exit_code')} | "
                    f"{d.get('wall_seconds')} | {d.get('finished')} | {q} |")
    running = sorted(p.stem for p in state.glob("claims/*.json"))
    if running:
        rows += ["", "Running: " + ", ".join(f"`{r}`" for r in running)]
    return "\n".join(rows) + "\n"


def cmd_record(a) -> int:
    state = Path(a.state_dir)
    results = Path(a.results)
    sel = json.loads(a.selected or "[]")
    done = []
    for jid in sel:
        if not ID.fullmatch(jid):
            continue
        src = results / jid
        dst = state / "compute" / jid
        if dst.exists():
            shutil.rmtree(dst)
        if (src / "status.json").exists():
            shutil.copytree(src, dst)
        else:
            dst.mkdir(parents=True, exist_ok=True)
            (dst / "status.json").write_text(json.dumps({
                "id": jid, "status": "lost", "exit_code": None, "finished": iso(now()), "wall_seconds": None,
                "note": "runner produced no result (cancelled, killed at the job limit or infrastructure error); "
                        "queue a new job id to retry", "run_id": os.environ.get("GITHUB_RUN_ID", "local")}, indent=1) + "\n")
        claim = state / "claims" / f"{jid}.json"
        if claim.exists():
            claim.unlink()
        done.append(jid)
    (state / "compute").mkdir(parents=True, exist_ok=True)
    (state / "compute" / "INDEX.md").write_text(index(state))
    queued = [j["id"] for j in load_jobs() if not (state / "compute" / j["id"] / "status.json").exists()
              and not (state / "claims" / f"{j['id']}.json").exists()]
    print(f"recorded {done}; still queued {queued}")
    gh_output(queued=len(queued))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan"); p.add_argument("--state-dir", required=True); p.add_argument("--cap", type=int, default=8)
    p.add_argument("--selection", default="selection.json"); p.set_defaults(f=cmd_plan)
    p = sub.add_parser("run"); p.add_argument("id"); p.add_argument("--out", default="results"); p.set_defaults(f=cmd_run)
    p = sub.add_parser("record"); p.add_argument("--results", required=True); p.add_argument("--state-dir", required=True)
    p.add_argument("--selected", default="[]"); p.set_defaults(f=cmd_record)
    a = ap.parse_args()
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
