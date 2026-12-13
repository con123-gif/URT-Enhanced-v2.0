#!/usr/bin/env python3
r"""s3.p8_kl_batch_wave2 -- COMPUTATION (P3.3): farm jobs s3-p8kl-a9, b1..b3, c1..c4 of the P/8 KL-law batch, recorded.

Object (archived, nothing new declared): the declared P/8 level-resolved hidden readout on orbit-invariant starts of the
Q124a 5-orbit lumped heat bath (dt = 1/13), Q167 readout L at p0 = 1/2, Dt(w) = KL(Lw || L pi_beta).
The law: Dt(Tw) <= Dt(w) for every orbit-invariant start w, equality only at pi_beta.

The branch-and-bound ran on the team farm (GitHub Actions run 49134426423, commit dea49120, Python 3.12), in the
archived Q183_HYBRID_SLAB.py --cover mode, unmodified.  Three jobs exited 0 (a9, b3, c3); five hit the 330-minute
farm limit (b1, b2, c1, c2, c4).  This certificate re-runs none of the branch-and-bound.  It certifies, exactly and
offline, that the record of those runs is what this result says it is:
  [1] LOG PIN.  The 24 files in logs/ are byte-identical to compute/s3-p8kl-{a9,b1,b2,b3,c1,c2,c3,c4}/
      {status.json,stdout.txt,stderr.txt} on branch claude-team-state at commit 0bdb922c (git blob hashes below).
  [2] CODE PIN and COVER SEMANTICS.  At run commit dea49120 the 13 archived chain files have the blob hashes pinned by
      s3.p8_kl_slab_farm_batch (per-commit hashes read with the GitHub contents API in this session, transcribed here;
      the pins are read from that certificate's source), and the working tree still has them.  From the pinned Q183
      source: a "CERTIFIED" line is printed (flushed) only after both parts (rest, strip) of that slab returned;
      "branch-and-bound did not finish" is the rest part's box cap (rest_cap = 4,000,000); a failed slab is halved
      down to 1/8192.
  [3] RECORDS.  Each status.json: id, lane s3, the stated status (pass with exit 0, or timeout with exit null after
      exactly 60 * timeout_minutes s), that commit and run, empty stderr, and a command identical to the job file.
  [4] LOGS (replay).  Each stdout is replayed against the archived --cover control flow: the chain line, then every
      slab line must be the slab the archived todo stack pops next (CERTIFIED at the command's delta, or "not certified
      (reason)" followed by the archived halving).  A passed job must end with "k slabs certified, 0 uncovered", the
      THEOREM on exactly [A, B] and ALL CHECKS PASSED, its CERTIFIED slabs tiling [A, B].  A timed-out job must end
      right after a slab line; its CERTIFIED slabs then tile [A, X] and the unpopped stack tiles [X, B].
      Negative controls: the replay rejects eight mutated logs.
  [5] LEDGER.  With U' read from s3.p8_kl_batch_wave1 (its source), the new remainder is
      U'' = [-18337/20480, -4561/5120] u [-9097/10240, -2267/2560] u [-2241/2560, -7/8] u [-55/64, -219/256]
            u [-433/512, -27/32] u [-107/128, -3/4],  |U''| = 2039/20480;
      the six jobs still unrecorded (b4..b9) tile [-107/128, -3/4] exactly; the other five pieces (279/20480, the
      timeout gaps) are covered by no queued s3 job.  By executed runs (CI + farm) the law now holds on all of [-3/4, 8].
  [6] OBSERVATIONS (not proof steps).  Rest-cap saturation near -9/10; b1, b2, c4 timeouts are budget, not failure.
Exit non-zero on any failure.
"""
import ast
import hashlib
import json
import re
import sys
import tomllib
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ARC = ROOT / "research_archive"
JOBS = ROOT / "claude_team" / "jobs"
BATCH = ROOT / "claude_team" / "results" / "2026-12-13_s3_p8_kl_slab_farm_batch"
WAVE1 = ROOT / "claude_team" / "results" / "2026-12-13_s3_p8_kl_batch_wave1"
Q183 = ARC / "2026-12-04_q183_hybrid_slab" / "Q183_HYBRID_SLAB.py"
fails = []


def check(cond, msg):
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond:
        fails.append(msg)


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def tiles(slabs, a, b):
    """True iff the closed slabs, sorted, are contiguous from a to b (shared endpoints only)."""
    s = sorted(slabs)
    return bool(s) and s[0][0] == a and s[-1][1] == b and all(x[1] == y[0] for x, y in zip(s, s[1:])) \
        and all(x[0] < x[1] for x in s)


def subtract(base_list, cuts):
    """closure of the union of base_list minus the union of closed cuts, as sorted disjoint closed intervals."""
    out = list(base_list)
    for c0, c1 in sorted(cuts):
        nxt = []
        for a, b in out:
            if c1 <= a or c0 >= b:
                nxt.append((a, b))
                continue
            if a < c0:
                nxt.append((a, c0))
            if c1 < b:
                nxt.append((c1, b))
        out = nxt
    return sorted(out)


def width(ivs):
    return sum(b - a for a, b in ivs)


# --------------------------------------------------------------- constants read from earlier certificates' sources
def module_assigns(path, names):
    """Module-level literal assignments (str/tuple/dict literals, and F(p, q) with optional minus) from a source."""
    tree = ast.parse(path.read_text())

    def ev(node):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "F":
            return F(*(ast.literal_eval(a) for a in node.args))
        if isinstance(node, (ast.List, ast.Tuple)):
            return [ev(e) for e in node.elts]
        return ast.literal_eval(node)

    got = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            if node.targets[0].id in names:
                got[node.targets[0].id] = ev(node.value)
    return got


PINS = module_assigns(BATCH / "certificate.py", {"PINS"})["PINS"]
_w1 = module_assigns(WAVE1 / "certificate.py", {"U2_CLAIM", "LOG_BLOBS"})
U1 = [tuple(p) for p in _w1["U2_CLAIM"]]          # U' of wave 1
WAVE1_JOBS = set(_w1["LOG_BLOBS"])                 # a1..a8

# ------------------------------------------------------------------ [1] LOG PIN
STATE_COMMIT = "0bdb922c018d6a33b48e4b5e585589b346064edc"  # claude-team-state, 2026-12-13T22:33:04Z (CI run 49172971360)
EMPTY = "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391"
LOG_BLOBS = {  # git ls-tree -r 0bdb922c compute/  (status.json, stdout.txt); stderr.txt is the empty blob for all eight
    "s3-p8kl-a9": ("00316e056fdb6c5cba74275be8f9c5f8cd7ece70", "e5ccdb8484d287258d87779da4839e757f59f869"),
    "s3-p8kl-b1": ("cfee630f0adb36575eb7ef638f72212238d03b61", "9e781fd9e97db6e58433b5408a92cd90b4d11325"),
    "s3-p8kl-b2": ("c165d40c1e8b23295ddcd26a8f52763c7a8ccc24", "29d6ff9e71ae40684ad943eddf919d4c79d4f55b"),
    "s3-p8kl-b3": ("76b321fbab27e928f6fba8f604d19a7a07c6ec70", "5ac2681ef409c22dde651a1f1934e7f66de4116e"),
    "s3-p8kl-c1": ("9a6871f2168034015292c4878e2cda8e0dc8e287", "e3cd746551fd561bf470f32cc0fa0ea9c6dc4822"),
    "s3-p8kl-c2": ("960bd316f28d122d346b1c1038fa5bd2f10058c4", "545753dc97145920979f52ccc0c3cee68ccaa97a"),
    "s3-p8kl-c3": ("5af9f901c873ce039bf69ec317df48fc9b5901ee", "cb80d39d8059c988edadcde3f32e621862006437"),
    "s3-p8kl-c4": ("eefd2e3d94eb3719953a0d99fe40fe246ad38a3c", "7d466f96b96cb2ea01fab0a5fd70925f284c34b4"),
}
EXPECT = {"s3-p8kl-a9": "pass", "s3-p8kl-b1": "timeout", "s3-p8kl-b2": "timeout", "s3-p8kl-b3": "pass",
          "s3-p8kl-c1": "timeout", "s3-p8kl-c2": "timeout", "s3-p8kl-c3": "pass", "s3-p8kl-c4": "timeout"}
print(f"[1] LOG PIN: logs/ equals compute/<id>/ on claude-team-state @ {STATE_COMMIT[:10]}")
for jid, (st_blob, out_blob) in LOG_BLOBS.items():
    d = HERE / "logs" / jid
    got = tuple(blob_sha((d / f).read_bytes()) if (d / f).is_file() else None
                for f in ("status.json", "stdout.txt", "stderr.txt"))
    check(got == (st_blob, out_blob, EMPTY), f"{jid}: status.json {st_blob[:8]}, stdout.txt {out_blob[:8]}, stderr empty")
check(not (set(LOG_BLOBS) & WAVE1_JOBS) and len(WAVE1_JOBS) == 8,
      "no job is recorded twice: these eight are disjoint from wave 1's a1..a8 (read from its source)")

# ------------------------------------------------------------------ [2] CODE PIN and COVER SEMANTICS
RUN_SHA = "dea491200654ca403d95a75d8cfb16e91b14bcb1"
RUN_ID = "49134426423"
# gh api repos/con123-gif/URT-Enhanced-v2.0/contents/research_archive/<path>?ref=dea49120 --jq .sha  (2026-12-13 22:38 UTC)
RUN_BLOBS = {
    "2026-12-01_q165_heatbath_hidden_pushforward/Q165_HEATBATH_HIDDEN_PUSHFORWARD.py": "e622b963da7a2b34f5849321bb5587e6a36b9a53",
    "2026-12-01_q166_hidden_second_law/Q166_HIDDEN_SECOND_LAW.py": "f6d655226091faaa41d6ba48339a8469989b1460",
    "2026-12-01_q167_level_resolved_second_law/Q167_LEVEL_RESOLVED_SECOND_LAW.py": "36b237bcbfe5132023d418326ae4f95a015c562e",
    "2026-12-02_q168_p8_second_law_beta3/Q168_P8_SECOND_LAW.py": "a458fdf51976ea9ae655a24d0591b4ec05618a84",
    "2026-12-02_q169_p8_second_law_uniform_beta/Q169_P8_SECOND_LAW_UNIFORM.py": "afcfe8994f9dfbe4d5df70f2bf61f5eb332363ee",
    "2026-12-02_q172_p8_kl_law_phi_quadratic/Q172_P8_KL_LAW_SLABS.py": "1c0d18e6917bf9a7d9119d521fdfd248be1f6474",
    "2026-12-02_q173_p8_negative_beta_chi2/Q173_P8_NEG_BETA.py": "0eeb62b0bfb52fdbd95946f187166210cfce03b6",
    "2026-12-03_q177_tilt_slab/Q177_TILT_SLAB.py": "278914aea4c581bf67abf7ea56dbddde97fa32f7",
    "2026-12-03_q178_tilt_slab_4d/Q178_TILT_SLAB_4D.py": "274dd7cdf1c320c0be6b8d22c7fac16e95372c11",
    "2026-12-03_q179_strip_split/Q179_STRIP_SPLIT.py": "f48eab541638333bb21f0bad8cb0caae90fe68f1",
    "2026-12-04_q181_second_order_cube/Q181_SECOND_ORDER_CUBE.py": "e28512536e46fa3f7f7171ce71202d0bd959ca2d",
    "2026-12-04_q182_cube_whole_simplex_slabs/Q182_CUBE_SLABS.py": "9004a3d404e73fad7d38a6ae5009dd1b4469dfe0",
    "2026-12-04_q183_hybrid_slab/Q183_HYBRID_SLAB.py": "08e65926f6c64352eeea2f5f6fabf73a8fb28fbe",
}
print(f"[2] CODE PIN: the farm ran commit {RUN_SHA[:10]} (run {RUN_ID}); archived chain blobs at that commit")
check(len(PINS) == 13 and RUN_BLOBS == PINS,
      "the 13 blobs at dea49120 (transcribed) equal the pins of s3.p8_kl_slab_farm_batch (read from its source)")
check(all((ARC / p).is_file() and blob_sha((ARC / p).read_bytes()) == h for p, h in PINS.items()),
      "the working tree still has all 13 pinned blobs (a re-run today executes the same code)")
src = Q183.read_text()
cov = src[src.index('if "--cover" in sys.argv:'):src.index("# default (check research.q183_hybrid_control)")]
i_h, i_d, i_p = cov.index("hybrid(b1, b2, DL)"), cov.index("done.append((b1, b2))"), cov.index("CERTIFIED (delta {DL})")
check(i_h < i_d < i_p and "flush=True" in cov[i_p:cov.index("except AssertionError")]
      and "st_r = rest_bb(setup_neg(b1, b2), rest_cap, delta)" in src
      and "st_s, S4 = strip_bb_d(Fr(b1), Fr(b2) - Fr(b1), strip_cap, delta)" in src,
      "Q183 --cover: a slab is printed CERTIFIED (flushed) only after hybrid() ran rest_bb and strip_bb_d on it to the "
      "end; each slab builds its own setup (no state is carried between slabs)")
check(src.count('"branch-and-bound did not finish"') == 1
      and 'assert st["boxes"] < maxboxes, "branch-and-bound did not finish"' in src
      and src.index('"branch-and-bound did not finish"') < src.index("def strip_bb_d")
      and "def hybrid(b1, b2, delta=DELTA, rest_cap=4_000_000, strip_cap=5_000_000):" in src,
      "Q183: the reason \"branch-and-bound did not finish\" is raised only by rest_bb's box cap, rest_cap = 4,000,000 "
      "(the strip cap's message is \"strip slab branch-and-bound did not finish\")")
check("if b2 - b1 > Fr(1, 8192):" in cov and "todo.append((m, b2))\n                    todo.append((b1, m))" in cov,
      "Q183 --cover: a slab that is not certified is halved (upper half pushed first) while wider than 1/8192")

# ------------------------------------------------------------------ [3] RECORDS and [4] LOGS (replay)
CMD = re.compile(r"^env OPENBLAS_NUM_THREADS=1 python -u research_archive/2026-12-04_q183_hybrid_slab/"
                 r"Q183_HYBRID_SLAB\.py --cover (\S+) (\S+) (\S+) (\S+)$")
R0 = re.compile(r"^\[0\] Q179 \(runs Q178, Q177, Q168\.\.Q165\), Q173, Q172 \(runs Q169\) and Q181 executed "
                r"unmodified; all assertions passed \((\d+) s\)$")
RS = re.compile(r"^    slab \[(\S+), (\S+)\] CERTIFIED \(delta (\S+)\): rest (\d+) boxes (\d+) s \(cube (\d+)\); "
                r"strip (\d+) boxes (\d+) s$")
RN = re.compile(r"^    slab \[(\S+), (\S+)\] not certified \((.*)\)$")
RC = re.compile(r"^\[3\] HYBRID COVER of \[(\S+), (\S+)\] \(delta (\S+)\): (\d+) slabs certified, 0 uncovered: ?$")
RT = re.compile(r"^\[3\] THEOREM: for every real beta in \[(\S+), (\S+)\] and every orbit-invariant start, "
                r"Dt\(Tw\) <= Dt\(w\), equality only at pi_beta$")
RE = re.compile(r"^ALL CHECKS PASSED: Q183 cover \((\d+) s\)$")
FLOOR = F(1, 8192)


def replay(text, a, b, w0, delta, finished):
    """Replay the archived --cover loop against a log.  Returns (ok, done, rows, nc, todo, chain_s, reason).
    done: CERTIFIED slabs in log order; rows: (rest, rest_s, cube, strip, strip_s) per CERTIFIED slab;
    nc: (slab, reason) per "not certified" line; todo: the archived stack left unpopped (timeouts)."""
    bad = lambda why: (False, [], [], [], [], 0, why)  # noqa: E731
    lines = text.rstrip("\n").split("\n")
    m0 = R0.match(lines[0]) if lines else None
    if not m0:
        return bad("chain line")
    todo, x = [], a
    while x < b:
        todo.append((x, min(x + w0, b)))
        x = min(x + w0, b)
    todo.reverse()
    done, rows, nc, missed = [], [], [], []
    i = 1
    while i < len(lines) and (RS.match(lines[i]) or RN.match(lines[i])):
        if not todo:
            return bad(f"line {i}: a slab line after the cover is exhausted")
        s = todo.pop()
        ms, mn = RS.match(lines[i]), RN.match(lines[i])
        if ms:
            if (F(ms.group(1)), F(ms.group(2))) != s or F(ms.group(3)) != delta:
                return bad(f"line {i}: CERTIFIED slab is not the slab the archived stack pops ({s}) at delta {delta}")
            done.append(s)
            rows.append(tuple(int(v) for v in ms.group(4, 5, 6, 7, 8)))
        else:
            if (F(mn.group(1)), F(mn.group(2))) != s:
                return bad(f"line {i}: failed slab is not the slab the archived stack pops ({s})")
            nc.append((s, mn.group(3)))
            if s[1] - s[0] > FLOOR:
                mid = (s[0] + s[1]) / 2
                todo.append((mid, s[1]))
                todo.append((s[0], mid))
            else:
                missed.append(s)
        i += 1
    tail = lines[i:]
    if finished:
        if len(tail) != 3 or todo or missed:
            return bad("a passed job must end with exactly the cover, THEOREM and final lines, nothing left")
        mc, mt, me = RC.match(tail[0]), RT.match(tail[1]), RE.match(tail[2])
        if not (mc and mt and me):
            return bad("cover/theorem/final line")
        if (F(mc.group(1)), F(mc.group(2)), F(mc.group(3)), int(mc.group(4))) != (a, b, delta, len(done)):
            return bad("cover line range/delta/count")
        if (F(mt.group(1)), F(mt.group(2))) != (a, b) or not tiles(done, a, b):
            return bad("THEOREM range, or CERTIFIED slabs do not tile [A, B]")
    else:
        if tail or not todo or missed:
            return bad("a timed-out job must stop right after a slab line, with the archived stack not empty")
        if not done or not tiles(done, a, todo[-1][0]) or not tiles(todo, todo[-1][0], b):
            return bad("CERTIFIED slabs must tile [A, X] and the unpopped stack [X, B]")
    return True, done, rows, nc, todo, int(m0.group(1)), ""


print("[3] RECORDS and [4] LOGS (status.json + stdout replayed against the archived --cover loop; job file command)")
REC = {}
for jid in LOG_BLOBS:
    d = HERE / "logs" / jid
    st = json.loads((d / "status.json").read_text())
    job = tomllib.loads((JOBS / f"{jid}.toml").read_text())
    m = CMD.match(st.get("command", ""))
    want = EXPECT[jid]
    status_ok = (st.get("status") == want and
                 ((want == "pass" and st.get("exit_code") == 0) or
                  (want == "timeout" and st.get("exit_code") is None
                   and st.get("wall_seconds") == 60.0 * job.get("timeout_minutes", -1) == 60.0 * st.get("timeout_minutes"))))
    rec_ok = (m is not None and st.get("id") == jid and st.get("lane") == "s3" and status_ok
              and st.get("sha") == RUN_SHA and st.get("run_id") == RUN_ID
              and st.get("command") == job.get("command") and (d / "stderr.txt").read_bytes() == b"")
    tag = "pass, exit 0" if want == "pass" else f"timeout, exit null after {60 * job.get('timeout_minutes', 0)} s"
    check(rec_ok, f"{jid}: {tag}, commit {RUN_SHA[:8]}, run {RUN_ID}, command = jobs/{jid}.toml, stderr empty")
    if not m:
        continue
    a, b, w0, delta = (F(v) for v in m.groups())
    ok, done, rows, nc, todo, chain_s, why = replay((d / "stdout.txt").read_text(), a, b, w0, delta, want == "pass")
    span = (a, b) if want == "pass" else (a, todo[-1][0] if todo else None)
    check(ok, f"{jid}: replay ok on [{a}, {b}] (W0 {w0}, delta {delta}): {len(done)} CERTIFIED, {len(nc)} not certified; "
              + ("THEOREM on [A, B]" if want == "pass" else f"certified [{span[0]}, {span[1]}], open [{span[1]}, {b}]")
              + (f" ({why})" if why else ""))
    if ok and rec_ok:
        REC[jid] = dict(a=a, b=b, w0=w0, delta=delta, done=done, rows=rows, nc=nc, todo=todo, chain=chain_s,
                        status=want, wall=float(st["wall_seconds"]))

print("      negative controls: the replay must reject mutated logs")
T = {j: (HERE / "logs" / j / "stdout.txt").read_text() for j in ("s3-p8kl-b3", "s3-p8kl-c1", "s3-p8kl-c2", "s3-p8kl-c4")}
L = {j: t.split("\n") for j, t in T.items()}
P = {j: tuple(F(v) for v in CMD.match(tomllib.loads((JOBS / f"{j}.toml").read_text())["command"]).groups()) for j in T}
mut = [
    ("b3", True, "a dropped CERTIFIED line in a passed job", "\n".join(L["s3-p8kl-b3"][:2] + L["s3-p8kl-b3"][3:])),
    ("b3", True, "two slab lines swapped", "\n".join(L["s3-p8kl-b3"][:1] + [L["s3-p8kl-b3"][2], L["s3-p8kl-b3"][1]]
                                                    + L["s3-p8kl-b3"][3:])),
    ("b3", True, "a THEOREM on a wider range", T["s3-p8kl-b3"].replace("beta in [-27/32,", "beta in [-7/8,")),
    ("c1", False, "a dropped 'not certified' line (the halving no longer matches)",
     "\n".join(L["s3-p8kl-c1"][:1] + L["s3-p8kl-c1"][2:])),
    ("c1", False, "a failed slab relabelled CERTIFIED",
     T["s3-p8kl-c1"].replace("    slab [-1147/1280, -4583/5120] not certified (branch-and-bound did not finish)",
                             "    slab [-1147/1280, -4583/5120] CERTIFIED (delta 1/8): rest 1 boxes 1 s (cube 1); "
                             "strip 1 boxes 1 s")),
    ("c2", False, "a THEOREM appended to a timed-out log",
     T["s3-p8kl-c2"].rstrip("\n") + "\n[3] THEOREM: for every real beta in [-4561/5120, -2267/2560] and every "
     "orbit-invariant start, Dt(Tw) <= Dt(w), equality only at pi_beta"),
    ("c4", False, "a CERTIFIED slab with a moved endpoint", T["s3-p8kl-c4"].replace("[-1123/1280, -4487/5120]",
                                                                                    "[-1123/1280, -4486/5120]")),
    ("c4", False, "a CERTIFIED slab at another delta", T["s3-p8kl-c4"].replace("CERTIFIED (delta 1/8)",
                                                                              "CERTIFIED (delta 1/256)", 1)),
]
for j in T:
    a, b, w0, dl = P[j]
    check(replay(T[j], a, b, w0, dl, j == "s3-p8kl-b3")[0], f"the unmutated {j[8:]} log is accepted")
for j, fin, name, txt in mut:
    a, b, w0, dl = P["s3-p8kl-" + j]
    check(not replay(txt, a, b, w0, dl, fin)[0], f"rejects {name} ({j})")

# ------------------------------------------------------------------ [5] LEDGER
print("[5] LEDGER: what the eight jobs add, and the exact remainder")
check(len(REC) == 8, "all eight records and logs accepted")
cert = sorted(s for v in REC.values() for s in v["done"])
cert_union =subtract([(F(-9, 10), F(-1, 2))], subtract([(F(-9, 10), F(-1, 2))], cert))
check(U1 == [(F(-1147, 1280), F(-7, 8)), (F(-111, 128), F(-3, 4)), (F(-9, 16), F(-1, 2))]
      and width(U1) == F(257, 1280),
      "U' read from s3.p8_kl_batch_wave1 = [-1147/1280, -7/8] u [-111/128, -3/4] u [-9/16, -1/2], |U'| = 257/1280")
check(all(any(u0 <= s0 and s1 <= u1 for u0, u1 in U1) for s0, s1 in cert),
      f"every one of the {len(cert)} CERTIFIED slabs lies in U' (nothing is counted outside the open set)")
CERT_CLAIM = [(F(-1147, 1280), F(-18337, 20480)), (F(-4561, 5120), F(-9097, 10240)), (F(-2267, 2560), F(-2241, 2560)),
              (F(-111, 128), F(-55, 64)), (F(-219, 256), F(-433, 512)), (F(-27, 32), F(-107, 128)),
              (F(-9, 16), F(-1, 2))]
check(cert_union == CERT_CLAIM and width(cert_union) == F(2073, 20480),
      "the CERTIFIED slabs of wave 2 cover exactly [-1147/1280, -18337/20480] u [-4561/5120, -9097/10240] u "
      "[-2267/2560, -2241/2560] u [-111/128, -55/64] u [-219/256, -433/512] u [-27/32, -107/128] u [-9/16, -1/2] "
      "(2073/20480)")
U3 = subtract(U1, cert)
U3_CLAIM = [(F(-18337, 20480), F(-4561, 5120)), (F(-9097, 10240), F(-2267, 2560)), (F(-2241, 2560), F(-7, 8)),
            (F(-55, 64), F(-219, 256)), (F(-433, 512), F(-27, 32)), (F(-107, 128), F(-3, 4))]
check(U3 == U3_CLAIM and width(U3) == F(2039, 20480) == width(U1) - width(cert_union),
      "U'' = U' minus wave 2 = [-18337/20480, -4561/5120] u [-9097/10240, -2267/2560] u [-2241/2560, -7/8] u "
      "[-55/64, -219/256] u [-433/512, -27/32] u [-107/128, -3/4], |U''| = 2039/20480")
covered = subtract([(F(-9, 10), F(-1, 2))], U3)
check(covered == [(F(-9, 10), F(-18337, 20480)), (F(-4561, 5120), F(-9097, 10240)), (F(-2267, 2560), F(-2241, 2560)),
                  (F(-7, 8), F(-55, 64)), (F(-219, 256), F(-433, 512)), (F(-27, 32), F(-107, 128)),
                  (F(-3, 4), F(-1, 2))],
      "certified part of [-9/10, -1/2] by executed runs (CI ledger + farm waves 1-2): [-9/10, -18337/20480] u "
      "[-4561/5120, -9097/10240] u [-2267/2560, -2241/2560] u [-7/8, -55/64] u [-219/256, -433/512] u "
      "[-27/32, -107/128] u [-3/4, -1/2]")
check(covered[-1] == (F(-3, 4), F(-1, 2)),
      "with [-1/2, 8] on CI (the batch ledger), the law now holds by executed runs on the single interval [-3/4, 8]")
open_by_job = {j: v["todo"] for j, v in REC.items() if v["status"] == "timeout"}
gaps = sorted((v[-1][0], REC[j]["b"]) for j, v in open_by_job.items())
check(gaps == U3_CLAIM[:5] and width(gaps) == F(279, 20480),
      "the five timeout gaps are exactly the unpopped stacks of b1, b2, c1, c2, c4 (279/20480)")
# The batch is exactly these 22 job files (named, not globbed, so that jobs queued later -- a gap-fill must use
# another prefix than s3-p8kl-, see RESULT.md -- cannot change this check).
BATCH_JOBS = [f"s3-p8kl-{x}{k}" for x, n in (("a", 9), ("b", 9), ("c", 4)) for k in range(1, n + 1)]
pending, allj = [], {}
for name in BATCH_JOBS:
    mm = CMD.match(tomllib.loads((JOBS / f"{name}.toml").read_text()).get("command", ""))
    if mm:
        allj[name] = (F(mm.group(1)), F(mm.group(2)))
        if name not in REC and name not in WAVE1_JOBS:
            pending.append((F(mm.group(1)), F(mm.group(2)), name))
check(len(allj) == 22 and set(REC) | WAVE1_JOBS <= set(allj)
      and sorted(r[2] for r in pending) == [f"s3-p8kl-b{k}" for k in range(4, 10)]
      and tiles([r[:2] for r in pending], F(-107, 128), F(-3, 4)),
      "of the 22 batch jobs, the six still unrecorded (b4..b9) tile [-107/128, -3/4] exactly")
covers_gap = sorted(j for j, (s0, s1) in allj.items() if j not in open_by_job
                    and any(not (s1 <= g0 or s0 >= g1) for g0, g1 in gaps))
check(not covers_gap and all(any(allj[j][0] <= g0 and g1 <= allj[j][1] for g0, g1 in gaps) for j in open_by_job),
      "within the batch, each timeout gap lies only in its own timed-out job: the batch leaves the five gaps open")

# ------------------------------------------------------------------ [6] OBSERVATIONS
print("[6] OBSERVATIONS (not proof steps)")
reasons = {r for v in REC.values() for _, r in v["nc"]}
ncw = {j[8:]: sorted({s[1] - s[0] for s, _ in v["nc"]}) for j, v in REC.items() if v["nc"]}
cw = {j[8:]: sorted({s[1] - s[0] for s in v["done"]}) for j, v in REC.items() if j[8] == "c"}
check(reasons == {"branch-and-bound did not finish"}
      and ncw == {"c1": [F(1, 2048), F(1, 1024)], "c2": [F(1, 1024)]}
      and [len(REC[f"s3-p8kl-{j}"]["nc"]) for j in ("c1", "c2")] == [3, 3]
      and cw == {"c1": [F(1, 4096)], "c2": [F(1, 2048)], "c3": [F(1, 2560), F(1, 1024)], "c4": [F(1, 1024)]},
      "rest cap near -9/10: every failure is rest_bb's 4,000,000-box cap; c3, c4 certify at W0 = 1/1024, c2 only at "
      "1/2048 (three 1/1024 failures), c1 only at 1/4096 (one 1/1024 and two 1/2048 failures)")
crest = [r[0] for j in ("c1", "c2", "c3", "c4") for r in REC[f"s3-p8kl-{j}"]["rows"]]
check(min(crest) == 3789423 and max(crest) == 3985559 and F(min(crest), 4000000) > F(947, 1000),
      "every certified c slab used 3,789,423 to 3,985,559 rest boxes, above 94.7% of the cap")
for j in ("b1", "b2", "c4"):
    v = REC[f"s3-p8kl-{j}"]
    used = v["chain"] + sum(r[1] + r[4] for r in v["rows"])
    mean = F(sum(r[1] + r[4] for r in v["rows"]), len(v["rows"]))
    check(not v["nc"] and used <= v["wall"] < used + mean,
          f"{j}: no failed slab; printed time {used} s + one mean slab ({float(mean):.0f} s) exceeds the "
          f"{v['wall']:.0f} s limit, so the timeout is budget, not a failure")
print("      cost per slab on the farm (s; rest / strip), from the logs:")
for jid, v in sorted(REC.items()):
    rs = sum(r[1] for r in v["rows"]) / len(v["rows"])
    ss = sum(r[4] for r in v["rows"]) / len(v["rows"])
    print(f"      {jid} {v['status']:7s} [{v['a']}, {v['b']}] W0 {v['w0']} delta {v['delta']}: {len(v['done'])} certified, "
          f"{len(v['nc'])} not; rest {rs:.0f}, strip {ss:.0f}; chain {v['chain']}; wall {v['wall']:.0f}")

if fails:
    print(f"FAILED: {len(fails)} check(s)")
    sys.exit(1)
print("ALL CHECKS PASSED: s3.p8_kl_batch_wave2 (the farm record of s3-p8kl-a9, b1..b3, c1..c4 is exact; the law holds, "
      "as executed on CI and the farm, for every real beta in [-3/4, 8] and in six disjoint pieces of [-9/10, -3/4]; "
      "remainder U'' = 5 timeout gaps (279/20480) + [-107/128, -3/4] (b4..b9 running))")
