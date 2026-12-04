#!/usr/bin/env python3
"""Certificate infra.team_structure: the Claude team files are well formed. Exits non-zero on any violation.

Checks CONTROL.toml, every lane notebook, every check.toml, every job file and every RESULT.md review line,
so a malformed file written by a session turns team CI red at once instead of silently breaking a bot.
"""
import re
import sys
import tomllib
from pathlib import Path

TEAM = Path(__file__).resolve().parents[2]
REVIEW = re.compile(r"^- Review:\s*(pending|agreed|disputed|partial|established|n/a)\b", re.I | re.M)
JOB_ID = re.compile(r"[a-z0-9][a-z0-9-]{0,62}")


def main() -> int:
    errors = []
    c = tomllib.loads((TEAM / "CONTROL.toml").read_text())
    if not isinstance(c.get("paused"), bool):
        errors.append("CONTROL.toml: paused must be true/false")
    lanes = c.get("lanes", {})
    for lane in ("lead", "s1", "s2", "s3", "s4", "redteam", "scout", "explorer"):
        cfg = lanes.get(lane)
        if not isinstance(cfg, dict) or not isinstance(cfg.get("enabled"), bool) \
                or not isinstance(cfg.get("min_gap_minutes"), int) or cfg["min_gap_minutes"] < 0:
            errors.append(f"CONTROL.toml: lane {lane} needs enabled (bool) and min_gap_minutes (int >= 0)")
        nb = TEAM / "lanes" / lane / "NOTEBOOK.md"
        if not nb.exists():
            errors.append(f"lanes/{lane}/NOTEBOOK.md missing")
            continue
        text = nb.read_text()
        for marker in ("## RESUME HERE", "- Current target:", "## Log"):
            if marker not in text:
                errors.append(f"lanes/{lane}/NOTEBOOK.md: missing '{marker}'")
    ids = {}
    for f in sorted(TEAM.glob("results/*/check.toml")):
        rel = f.relative_to(TEAM)
        try:
            ck = tomllib.loads(f.read_text())
        except Exception as e:
            errors.append(f"{rel}: unparsable ({e})")
            continue
        for k, t in (("id", str), ("lane", str), ("problem", str), ("claim", str), ("run", str),
                     ("timeout_seconds", int), ("gating", bool)):
            if not isinstance(ck.get(k), t):
                errors.append(f"{rel}: {k} missing or not {t.__name__}")
        cid = ck.get("id", "")
        if cid in ids:
            errors.append(f"{rel}: duplicate id {cid}")
        ids[cid] = rel
        if ck.get("lane") not in set(lanes) | {"infra"}:
            errors.append(f"{rel}: unknown lane {ck.get('lane')}")
        if ck.get("gating") and ck.get("timeout_seconds", 0) > 300:
            errors.append(f"{rel}: gating checks must have timeout_seconds <= 300")
        res = f.parent / "RESULT.md"
        if not res.exists():
            errors.append(f"{rel.parent}: RESULT.md missing")
        elif not REVIEW.search(res.read_text()):
            errors.append(f"{rel.parent}/RESULT.md: needs a '- Review: <pending|agreed|disputed|partial|established|n/a>' line")
    for f in sorted(TEAM.glob("jobs/*.toml")):
        try:
            j = tomllib.loads(f.read_text())
        except Exception as e:
            errors.append(f"jobs/{f.name}: unparsable ({e})")
            continue
        if j.get("id") != f.stem or not JOB_ID.fullmatch(j.get("id", "")):
            errors.append(f"jobs/{f.name}: id must equal the file name and match {JOB_ID.pattern}")
        if not isinstance(j.get("command"), str) or not j["command"].strip():
            errors.append(f"jobs/{f.name}: command missing")
        if not isinstance(j.get("timeout_minutes"), int) or not 1 <= j["timeout_minutes"] <= 330:
            errors.append(f"jobs/{f.name}: timeout_minutes must be an int in 1..330")
        if j.get("lane") not in set(lanes) | {"infra"}:
            errors.append(f"jobs/{f.name}: unknown lane {j.get('lane')}")
    if "## Board" not in (TEAM / "PROGRAMME.md").read_text():
        errors.append("PROGRAMME.md: missing '## Board'")
    for e in errors:
        print("VIOLATION:", e)
    print(f"team structure: {len(lanes)} lanes, {len(ids)} checks, "
          f"{len(list(TEAM.glob('jobs/*.toml')))} jobs, {len(errors)} violations")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
