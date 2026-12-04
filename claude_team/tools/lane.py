#!/usr/bin/env python3
"""Claude team session helper: preflight, claim, commit with rebase-retry, CI wait, scaffolds, jobs, status.

Standard library only (Python >= 3.11). Run from anywhere inside the repository clone.
Exit codes: 0 ok / GO, 3 STOP (do not work this session), 4 needs manual attention, 1 error.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import signal
import subprocess
import sys
import time
import tomllib
from pathlib import Path

REPO_SLUG = os.environ.get("CLAUDE_TEAM_REPO", "con123-gif/URT-Enhanced-v2.0")
BRANCH = os.environ.get("CLAUDE_TEAM_BRANCH", "newtons-cathedral")
STATE_BRANCH = "claude-team-state"
CI_WORKFLOW = "claude-team-ci.yml"
TYPES = ("theorem", "obstruction", "lemma", "classification", "computation", "review", "inconclusive", "regression")
LOG_HEADER = re.compile(r"^### (\d{4}-\d{2}-\d{2}) (\d{2}):(\d{2}) UTC")


# ----------------------------------------------------------------------------- basics
def sh(cmd: list[str], cwd: Path | None = None, check: bool = True, quiet: bool = False) -> subprocess.CompletedProcess:
    p = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True)
    if check and p.returncode != 0:
        if not quiet:
            sys.stderr.write(f"$ {' '.join(cmd)}\n{p.stdout}{p.stderr}")
        raise RuntimeError(f"command failed ({p.returncode}): {' '.join(cmd)}")
    return p


def root() -> Path:
    here = Path(__file__).resolve().parent
    return Path(sh(["git", "rev-parse", "--show-toplevel"], cwd=here).stdout.strip())


def git(*args: str, check: bool = True, quiet: bool = False) -> str:
    return sh(["git", *args], cwd=root(), check=check, quiet=quiet).stdout.strip()


def team() -> Path:
    return root() / "claude_team"


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def iso(t: dt.datetime) -> str:
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_iso(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


class Conflict(Exception):
    pass


def base_file() -> Path:
    return Path(git("rev-parse", "--absolute-git-dir")) / "claude_team_base"


def ensure_base() -> Path:
    bf = base_file()
    if not bf.exists():
        mb = git("merge-base", "HEAD", f"refs/remotes/origin/{BRANCH}", check=False, quiet=True)
        bf.write_text((mb or git("rev-parse", "HEAD~1")) + "\n")
    return bf


def gh_api(path: str, jq: str | None = None) -> str:
    cmd = ["gh", "api", path] + (["--jq", jq] if jq else [])
    return sh(cmd, quiet=True).stdout


def control() -> dict:
    return tomllib.loads((team() / "CONTROL.toml").read_text())


def lanes() -> list[str]:
    return list(control().get("lanes", {}))


def stop(reason: str) -> None:
    print(f"STOP: {reason}")
    sys.exit(3)


# ----------------------------------------------------------------------------- sync with origin
def fetch_tip() -> str:
    """Fetch the newest newtons-cathedral tip (shallow) and return its sha."""
    for attempt in range(4):
        p = sh(["git", "fetch", "-q", "--depth=1", "origin", f"+refs/heads/{BRANCH}:refs/remotes/origin/{BRANCH}"],
               cwd=root(), check=False)
        if p.returncode == 0:
            return git("rev-parse", f"refs/remotes/origin/{BRANCH}")
        time.sleep(5 * (attempt + 1))
    raise RuntimeError("could not fetch origin " + BRANCH)


def sync_to_tip() -> str:
    """At session start: move a clean checkout to the newest tip and record it as the rebase base."""
    tip = fetch_tip()
    dirty = git("status", "--porcelain", "--untracked-files=no")
    ahead = ""
    bf = base_file()
    if bf.exists():
        base = bf.read_text().strip()
        ahead = git("rev-list", f"{base}..HEAD", check=False, quiet=True)
    if not dirty and not ahead:
        git("checkout", "-q", "-B", BRANCH, f"refs/remotes/origin/{BRANCH}")
        bf.write_text(tip + "\n")
    elif not bf.exists():
        bf.write_text(git("rev-parse", "HEAD") + "\n")
    return tip


def push_with_retry(attempts: int = 8) -> str:
    """Rebase local commits (base..HEAD) onto the newest origin tip and push; retry on races."""
    bf = ensure_base()
    for i in range(attempts):
        base = bf.read_text().strip()
        tip = fetch_tip()
        if tip != base:
            p = sh(["git", "rebase", "-q", "--autostash", "--onto", tip, base], cwd=root(), check=False)
            if p.returncode != 0:
                conflicted = git("diff", "--name-only", "--diff-filter=U", check=False)
                sh(["git", "rebase", "--abort"], cwd=root(), check=False)
                raise Conflict(f"while rebasing onto {tip[:9]}: {conflicted or p.stderr.strip()}")
            bf.write_text(tip + "\n")
        p = sh(["git", "-c", "push.negotiate=true", "push", "-q", "origin", f"HEAD:refs/heads/{BRANCH}"],
               cwd=root(), check=False)
        if p.returncode == 0:
            sha = git("rev-parse", "HEAD")
            bf.write_text(sha + "\n")
            return sha
        sys.stderr.write(f"push attempt {i + 1} rejected: {p.stderr.strip()[-300:]}\n")
        time.sleep(4 + 6 * i)
    raise RuntimeError("push failed after retries")


def commit_team(message: str, trailers: list[str]) -> str | None:
    git("add", "-A", "claude_team")
    if not git("diff", "--cached", "--name-only"):
        return None
    msg = message.strip()
    if trailers:
        msg += "\n\n" + "\n".join(t.strip() for t in trailers if t.strip())
    sh(["git", "commit", "-q", "-m", msg], cwd=root())
    return git("rev-parse", "HEAD")


# ----------------------------------------------------------------------------- notebooks / locks
def lock_path(lane: str) -> Path:
    return team() / "lanes" / lane / "LOCK"


def read_lock(lane: str) -> dict | None:
    p = lock_path(lane)
    if not p.exists():
        return None
    try:
        return json.loads(p.read_text())
    except Exception:
        return {"since": "1970-01-01T00:00:00Z", "target": "unreadable lock"}


def notebook(lane: str) -> Path:
    return team() / "lanes" / lane / "NOTEBOOK.md"


def last_entry_time(lane: str) -> dt.datetime | None:
    p = notebook(lane)
    if not p.exists():
        return None
    for line in p.read_text().splitlines():
        m = LOG_HEADER.match(line)
        if m:
            return dt.datetime.fromisoformat(f"{m.group(1)}T{m.group(2)}:{m.group(3)}:00+00:00")
    return None


def resume_target(lane: str) -> str:
    p = notebook(lane)
    if not p.exists():
        return "(no notebook)"
    for line in p.read_text().splitlines():
        if line.startswith("- Current target:"):
            return line.split(":", 1)[1].strip()
    return "(no current target)"


def last_entry_title(lane: str) -> str:
    p = notebook(lane)
    if not p.exists():
        return ""
    for line in p.read_text().splitlines():
        if LOG_HEADER.match(line):
            return line[4:]
    return "(no entries yet)"


# ----------------------------------------------------------------------------- state branch
def fetch_state() -> bool:
    p = sh(["git", "fetch", "-q", "--depth=1", "origin", f"+refs/heads/{STATE_BRANCH}:refs/remotes/origin/{STATE_BRANCH}"],
           cwd=root(), check=False)
    return p.returncode == 0


def state_file(path: str) -> str | None:
    p = sh(["git", "show", f"refs/remotes/origin/{STATE_BRANCH}:{path}"], cwd=root(), check=False)
    return p.stdout if p.returncode == 0 else None


def job_states(have_state: bool) -> list[dict]:
    out = []
    for f in sorted((team() / "jobs").glob("*.toml")):
        try:
            j = tomllib.loads(f.read_text())
        except Exception as e:
            out.append({"id": f.stem, "lane": "?", "state": f"bad toml: {e}"})
            continue
        jid = j.get("id", f.stem)
        st = {"id": jid, "lane": j.get("lane", "?"), "state": "queued", "question": j.get("question", "")}
        if have_state:
            s = state_file(f"compute/{jid}/status.json")
            if s:
                try:
                    sj = json.loads(s)
                    st["state"] = f"{sj.get('status')} (exit {sj.get('exit_code')}, {sj.get('wall_seconds')} s)"
                except Exception:
                    st["state"] = "done (unreadable status)"
            elif state_file(f"claims/{jid}.json"):
                st["state"] = "running"
        out.append(st)
    return out


def pending_reviews() -> list[str]:
    out = []
    for r in sorted((team() / "results").glob("*/RESULT.md")):
        m = re.search(r"^- Review:\s*(\S+)", r.read_text(), re.M)
        if m and m.group(1).lower().startswith("pending"):
            out.append(r.parent.name)
    return out


# ----------------------------------------------------------------------------- commands
def cmd_preflight(a) -> None:
    lane = a.lane
    tip = sync_to_tip()
    c = control()
    if c.get("paused"):
        stop("CONTROL.toml paused = true")
    cfg = c.get("lanes", {}).get(lane)
    if cfg is None:
        stop(f"unknown lane '{lane}' (not in CONTROL.toml)")
    if not cfg.get("enabled", True):
        stop(f"lane '{lane}' is parked (enabled = false)")
    limits = c.get("limits", {})
    lk = read_lock(lane)
    if lk:
        age = (now() - parse_iso(lk.get("since", "1970-01-01T00:00:00Z"))).total_seconds() / 60
        if age < float(limits.get("lock_minutes", 70)):
            stop(f"lane '{lane}' is locked by {lk.get('session', '?')} since {lk.get('since')} "
                 f"({age:.0f} min) on: {lk.get('target', '?')}")
        print(f"note: stale lock ({age:.0f} min) from {lk.get('session', '?')} will be taken over")
    gap = int(cfg.get("min_gap_minutes", 0))
    if gap > 0:
        t = last_entry_time(lane)
        if t and (now() - t).total_seconds() < gap * 60:
            stop(f"throttled: last entry {iso(t)}, min_gap_minutes = {gap}")
    have = fetch_state()
    verdict = (state_file("summary.md") or "").splitlines()[:1] if have else []
    print(f"GO: lane {lane} at {tip[:9]} ({iso(now())})")
    print(f"current target: {resume_target(lane)}")
    print(f"team CI: {verdict[0] if verdict else 'no verdict yet'}")
    mine = [j for j in job_states(have) if j["lane"] == lane]
    for j in mine:
        print(f"job {j['id']}: {j['state']}")
    if lane == "redteam":
        print("pending reviews: " + (", ".join(pending_reviews()) or "none"))


def cmd_claim(a) -> None:
    lane = a.lane
    lk = read_lock(lane)
    limits = control().get("limits", {})
    if lk:
        age = (now() - parse_iso(lk.get("since", "1970-01-01T00:00:00Z"))).total_seconds() / 60
        if age < float(limits.get("lock_minutes", 70)):
            stop(f"lane '{lane}' already locked by {lk.get('session', '?')} since {lk.get('since')}")
    session = os.environ.get("CLAUDE_SESSION_ID") or os.environ.get("CLAUDE_CODE_SESSION_ID") or os.uname().nodename
    lock_path(lane).write_text(json.dumps({"lane": lane, "since": iso(now()), "session": session,
                                           "target": a.target}, indent=1) + "\n")
    ensure_base()
    commit_team(f"team({lane}): claim — {a.target}", a.trailer or [])
    try:
        sha = push_with_retry()
    except Conflict as e:
        base = base_file().read_text().strip()
        sh(["git", "reset", "-q", "--hard", base], cwd=root(), check=False)
        stop(f"lost the race for lane '{lane}' ({e})")
    # after the rebase, another session's lock may have landed first
    lk2 = read_lock(lane)
    if lk2 and lk2.get("session") != session:
        stop(f"lost the race for lane '{lane}' to {lk2.get('session')}")
    print(f"CLAIMED {lane}: {a.target} @ {sha[:9] if sha else '?'}")


def cmd_release(a) -> None:
    p = lock_path(a.lane)
    if p.exists():
        p.unlink()
        print(f"lock removed for {a.lane} (include it in your commit)")
    else:
        print(f"no lock for {a.lane}")


def cmd_commit(a) -> None:
    bf = ensure_base()
    sha = commit_team(a.message, a.trailer or [])
    if sha is None and not git("rev-list", f"{bf.read_text().strip()}..HEAD", check=False, quiet=True):
        print("nothing to commit")
        return
    try:
        sha = push_with_retry()
    except Conflict as e:
        print(f"CONFLICT {e}\nResolve it by hand: fetch, rebase onto origin/{BRANCH}, keep both sides' entries, push.")
        sys.exit(4)
    print(f"PUSHED {sha}")
    print(f"https://github.com/{REPO_SLUG}/commit/{sha}")


def run_contains(run_sha: str, sha: str) -> bool:
    if run_sha == sha:
        return True
    try:
        st = gh_api(f"repos/{REPO_SLUG}/compare/{sha}...{run_sha}", ".status").strip()
    except Exception:
        return False
    return st in ("ahead", "identical")


def cmd_ci(a) -> None:
    sha = git("rev-parse", a.sha) if len(a.sha) < 40 else a.sha
    ctime = git("show", "-s", "--format=%cI", sha, check=False, quiet=True)
    since = (parse_iso(ctime) - dt.timedelta(minutes=2)) if ctime else now() - dt.timedelta(hours=3)
    deadline = time.time() + a.wait
    seen = None
    while True:
        try:
            raw = gh_api(f"repos/{REPO_SLUG}/actions/workflows/{CI_WORKFLOW}/runs?branch={BRANCH}&per_page=25")
            runs = json.loads(raw).get("workflow_runs", [])
        except Exception as e:
            runs = []
            sys.stderr.write(f"could not list runs: {e}\n")
        cand = None
        for r in sorted(runs, key=lambda r: r["created_at"]):
            if r.get("conclusion") in ("cancelled", "skipped") or parse_iso(r["created_at"]) < since:
                continue
            if run_contains(r["head_sha"], sha):
                cand = r
                break
        if cand:
            seen = cand
            if cand["status"] == "completed":
                break
        if time.time() > deadline:
            break
        time.sleep(30)
    if not seen:
        print(f"CI: no team CI run containing {sha[:9]} found within {a.wait} s")
        sys.exit(4)
    print(f"CI run {seen['id']} ({seen['head_sha'][:9]}): {seen['status']} / {seen.get('conclusion')}")
    print(seen["html_url"])
    if seen["status"] == "completed" and fetch_state():
        summ = state_file("summary.md") or ""
        lane_prefix = a.lane + "." if a.lane else None
        print(summ.splitlines()[0] if summ else "(no summary)")
        for line in summ.splitlines():
            if line.startswith("|") and (lane_prefix is None or f"`{lane_prefix}" in line):
                print(line)
    if seen.get("conclusion") not in ("success", None):
        sys.exit(4)


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def cmd_new_result(a) -> None:
    lane, slug = a.lane, slugify(a.slug)
    if a.claim not in TYPES:
        sys.exit(f"--claim must be one of {TYPES}")
    d = team() / "results" / f"{now():%Y-%m-%d}_{lane}_{slug}"
    if d.exists():
        sys.exit(f"{d} exists")
    d.mkdir(parents=True)
    cid = f"{lane}.{slug}"
    (d / "RESULT.md").write_text(f"""# <title: the exact statement in one line>

- Problem: {a.problem}
- Lane: {lane}
- Type: {a.claim.upper()}
- Status class: CLOSED INTERNALLY / PHYSICAL IDENTIFICATION PENDING
- Review: pending
- Executed: sandbox {now():%Y-%m-%d} (exit 0, N s); team CI: pending
- Check: `{cid}`

## Statement

## Proof / construction

## Scope (the hypotheses this holds under)

## Prior-work ledger

| Source | Scope | Status | Executed? |
|---|---|---|---|

## What stays open

## Final comparison (measured values, if any; never used upstream)
""")
    (d / "certificate.py").write_text(f'''#!/usr/bin/env python3
"""Certificate for {cid}. Exits non-zero on failure and prints what it proved."""
import sys


def main() -> int:
    # Rebuild the native objects (cathedral_engine or archived originals), then check every claimed
    # property exactly. Use assert or raise SystemExit("reason") on failure.
    raise SystemExit("certificate not written yet")


if __name__ == "__main__":
    sys.exit(main())
''')
    (d / "check.toml").write_text(f'''id = "{cid}"
lane = "{lane}"
problem = "{a.problem}"
claim = "{a.claim}"
run = "python certificate.py"
timeout_seconds = 240
gating = true
''')
    print(d.relative_to(root()))


def cmd_new_job(a) -> None:
    jid = a.id
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}", jid):
        sys.exit("job id must match [a-z0-9][a-z0-9-]{0,62}")
    p = team() / "jobs" / f"{jid}.toml"
    if p.exists():
        sys.exit(f"{p} exists; job ids are never reused (results are keyed by id)")
    if not 1 <= a.timeout <= 330:
        sys.exit("--timeout must be 1..330 minutes")
    outs = ", ".join(json.dumps(o) for o in (a.outputs or []))
    p.write_text(f'''id = "{jid}"
lane = "{a.lane}"
question = {json.dumps(a.question or "")}
command = {json.dumps(a.command)}
timeout_minutes = {a.timeout}
outputs = [{outs}]
priority = {a.priority}
created = "{iso(now())}"
''')
    print(p.relative_to(root()))


def cmd_jobs(a) -> None:
    have = fetch_state()
    for j in job_states(have):
        if a.lane and j["lane"] != a.lane:
            continue
        print(f"{j['id']:<40} {j['lane']:<9} {j['state']}")
    if not have:
        print("(state branch not available yet: states shown as queued)")


def cmd_status(a) -> None:
    if not a.no_fetch:
        sync_to_tip()  # a clean checkout moves to the newest tip, so locks and notebooks are current
    have = fetch_state()
    summ = (state_file("summary.md") or "").splitlines() if have else []
    print("team CI: " + (summ[0] if summ else "no verdict yet"))
    if len(summ) > 2:
        print(summ[2])
    c = control()
    print(f"paused: {c.get('paused')}")
    for lane in lanes():
        cfg = c["lanes"][lane]
        lk = read_lock(lane)
        lock = f"LOCKED since {lk.get('since')} ({lk.get('target', '')[:50]})" if lk else "free"
        flag = "" if cfg.get("enabled", True) else " [parked]"
        print(f"- {lane}{flag}: {lock}\n    target: {resume_target(lane)[:150]}\n    last: {last_entry_title(lane)[:150]}")
    print("pending reviews: " + (", ".join(pending_reviews()) or "none"))
    js = job_states(have)
    if js:
        print("jobs:")
        for j in js:
            print(f"  {j['id']:<40} {j['lane']:<9} {j['state']}")


def main() -> None:
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # piping into head must not turn GO into a traceback
    ap = argparse.ArgumentParser(prog="lane.py", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("preflight"); p.add_argument("lane"); p.set_defaults(f=cmd_preflight)
    p = sub.add_parser("claim"); p.add_argument("lane"); p.add_argument("--target", required=True)
    p.add_argument("--trailer", action="append"); p.set_defaults(f=cmd_claim)
    p = sub.add_parser("release"); p.add_argument("lane"); p.set_defaults(f=cmd_release)
    p = sub.add_parser("commit"); p.add_argument("message"); p.add_argument("--trailer", action="append")
    p.set_defaults(f=cmd_commit)
    p = sub.add_parser("ci"); p.add_argument("sha"); p.add_argument("--wait", type=int, default=900)
    p.add_argument("--lane"); p.set_defaults(f=cmd_ci)
    p = sub.add_parser("new-result"); p.add_argument("lane"); p.add_argument("slug")
    p.add_argument("--problem", required=True); p.add_argument("--claim", required=True); p.set_defaults(f=cmd_new_result)
    p = sub.add_parser("new-job"); p.add_argument("id"); p.add_argument("--lane", required=True)
    p.add_argument("--command", required=True); p.add_argument("--timeout", type=int, default=300)
    p.add_argument("--outputs", action="append"); p.add_argument("--priority", type=int, default=5)
    p.add_argument("--question"); p.set_defaults(f=cmd_new_job)
    p = sub.add_parser("jobs"); p.add_argument("--lane"); p.set_defaults(f=cmd_jobs)
    p = sub.add_parser("status"); p.add_argument("--no-fetch", action="store_true"); p.set_defaults(f=cmd_status)
    a = ap.parse_args()
    try:
        a.f(a)
    except RuntimeError as e:
        print(f"ERROR: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
