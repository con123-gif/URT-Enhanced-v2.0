#!/usr/bin/env python3
r"""s3.p8_kl_batch_wave3 -- COMPUTATION (P3.3): farm jobs s3-p8kl-b4..b9 of the P/8 KL-law batch, recorded; the final
gap-fill (ten s3-p8gap-* jobs, queued this session per LEAD DIRECTIVE 2026-12-14 04:08/08:08) checked against the remainder.

Object (archived, nothing new declared): the declared P/8 level-resolved hidden readout on orbit-invariant starts of the
Q124a 5-orbit lumped heat bath (dt = 1/13), Q167 readout L at p0 = 1/2, Dt(w) = KL(Lw || L pi_beta).
The law: Dt(Tw) <= Dt(w) for every orbit-invariant start w, equality only at pi_beta.

The branch-and-bound ran on the team farm (GitHub Actions run 49169679509, commit 2233671b, Python 3.12), in the
archived Q183_HYBRID_SLAB.py --cover mode, unmodified.  All six jobs exited 0.  This certificate re-runs none of the
branch-and-bound.  It certifies, exactly and offline, that the record of those runs is what this result says it is:
  [1] LOG PIN.  The 18 files in logs/ are byte-identical to compute/s3-p8kl-{b4..b9}/{status.json,stdout.txt,stderr.txt}
      on branch claude-team-state at commit 6728b08c (git blob hashes below).  None of the six was recorded by wave 1
      or wave 2 (read from their sources).
  [2] CODE PIN and COVER SEMANTICS.  At run commit 2233671b the 13 archived chain files have the blob hashes pinned by
      s3.p8_kl_slab_farm_batch (per-commit hashes read with the GitHub contents API in this session, transcribed here;
      the pins are read from that certificate's source), and the working tree still has them.  From the pinned Q183
      source: "CERTIFIED" is printed (flushed) only after both parts of that slab returned; THEOREM and exit 0 come only
      after "assert not missed".
  [3] RECORDS.  Each status.json: id, lane s3, status pass with exit 0, that commit and run, empty stderr, and a
      command identical to the job file.
  [4] LOGS (replay).  Each stdout is replayed against the archived --cover control flow (the replay of
      s3.p8_kl_batch_wave2, unchanged): chain line, every slab line the slab the archived todo stack pops next, then
      "k slabs certified, 0 uncovered", the THEOREM on exactly [A, B], ALL CHECKS PASSED; CERTIFIED slabs tile [A, B].
      Negative controls: the replay rejects eight mutated logs.
  [5] LEDGER.  With U'' read from s3.p8_kl_batch_wave2 (its source): the 24 CERTIFIED slabs tile [-107/128, -3/4]
      exactly, so the remainder is
      U''' = [-18337/20480, -4561/5120] u [-9097/10240, -2267/2560] u [-2241/2560, -7/8] u [-55/64, -219/256]
             u [-433/512, -27/32],  |U'''| = 279/20480 (the five timeout gaps of wave 2);
      by executed runs (CI + farm) the law now holds on the single interval [-27/32, 8], and every one of the 22 batch
      jobs is recorded exactly once (waves 1-3).
  [6] GAP-FILL.  The ten named job files s3-p8gap-{1a..1e,2a,2b,3,4,5} run the archived --cover unmodified at
      delta = 1/8 and timeout 330 min, at the W0 of wave 2's plan per gap; their ranges tile U''' exactly; the archived
      loop's first slicing gives 29 slabs, at most 4 per job.  (A queued job is not a result; see RESULT.md.)
  [7] OBSERVATIONS (not proof steps).  No slab failed; rest boxes fall strictly as beta rises on the 1/256 slabs;
      runner per-box rates; the time forecast for the gap-fill jobs from wave 2's c1 log.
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
RES = ROOT / "claude_team" / "results"
BATCH = RES / "2026-12-13_s3_p8_kl_slab_farm_batch"
WAVE1 = RES / "2026-12-13_s3_p8_kl_batch_wave1"
WAVE2 = RES / "2026-12-13_s3_p8_kl_batch_wave2"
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


def first_slicing(a, b, w0):
    """The archived --cover loop's initial todo list, in pop order (before any halving)."""
    out, x = [], a
    while x < b:
        out.append((x, min(x + w0, b)))
        x = min(x + w0, b)
    return out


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
WAVE1_JOBS = set(module_assigns(WAVE1 / "certificate.py", {"LOG_BLOBS"})["LOG_BLOBS"])     # a1..a8
_w2 = module_assigns(WAVE2 / "certificate.py", {"LOG_BLOBS", "U3_CLAIM"})
WAVE2_JOBS = set(_w2["LOG_BLOBS"])                                                          # a9, b1..b3, c1..c4
U2 = [tuple(p) for p in _w2["U3_CLAIM"]]                                                    # U'' of wave 2

# ------------------------------------------------------------------ [1] LOG PIN
STATE_COMMIT = "6728b08c7e9b7940a58cdd207e867210392d0c6c"  # claude-team-state, 2026-12-14T08:19:23Z
EMPTY = "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391"
LOG_BLOBS = {  # git ls-tree -r 6728b08c compute/  (status.json, stdout.txt); stderr.txt is the empty blob for all six
    "s3-p8kl-b4": ("53b963a54b96b9d840e3bb1c862bbf31f442a736", "1762f601b1d221f0ae5ba68311c239283082dd07"),
    "s3-p8kl-b5": ("7643ce173b753563d9be84d5e4719d484ce8cdde", "3988e612140c73d134809aa828eeeb90b8f9ba58"),
    "s3-p8kl-b6": ("072613df8b25a8a8ce73c5d697695d55a57b26d4", "58264d03051a2d706dd732b80ce1121208acfa22"),
    "s3-p8kl-b7": ("a14efba1656c10d41c2f6e53b76bbe2ea351b939", "1b7ce3ba945306fd77249bf0a7ba82790bd70b35"),
    "s3-p8kl-b8": ("1c2286ab4855150e8a3a110cc2db5a49b50a7742", "91717f9357d286bee74eee51b3e1ed5763bd9850"),
    "s3-p8kl-b9": ("8a14db7214a9940591dbde80317900c04f82768d", "210349885cf3f864b40271e0eab56f2719aa27be"),
}
print(f"[1] LOG PIN: logs/ equals compute/<id>/ on claude-team-state @ {STATE_COMMIT[:10]}")
for jid, (st_blob, out_blob) in LOG_BLOBS.items():
    d = HERE / "logs" / jid
    got = tuple(blob_sha((d / f).read_bytes()) if (d / f).is_file() else None
                for f in ("status.json", "stdout.txt", "stderr.txt"))
    check(got == (st_blob, out_blob, EMPTY), f"{jid}: status.json {st_blob[:8]}, stdout.txt {out_blob[:8]}, stderr empty")
check(len(WAVE1_JOBS) == 8 and len(WAVE2_JOBS) == 8 and not (set(LOG_BLOBS) & (WAVE1_JOBS | WAVE2_JOBS)),
      "no job is recorded twice: b4..b9 are disjoint from wave 1's eight and wave 2's eight (read from their sources)")

# ------------------------------------------------------------------ [2] CODE PIN and COVER SEMANTICS
RUN_SHA = "2233671b1fb9a08b87e5140ce456ae9fcb232ad8"
RUN_ID = "49169679509"
# gh api repos/con123-gif/URT-Enhanced-v2.0/contents/research_archive/<path>?ref=2233671b... --jq .sha (2026-12-14 08:40 UTC)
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
      "the 13 blobs at 2233671b (transcribed) equal the pins of s3.p8_kl_slab_farm_batch (read from its source)")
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
i_m, i_t, i_x = cov.index('assert not missed, "cover incomplete"'), cov.index("[3] THEOREM"), cov.index("sys.exit(0)")
check(i_m < i_t < i_x and "if b2 - b1 > Fr(1, 8192):" in cov
      and "todo.append((m, b2))\n                    todo.append((b1, m))" in cov,
      "Q183 --cover: THEOREM and exit 0 come only after 'assert not missed'; a failed slab is halved (upper half "
      "pushed first) while wider than 1/8192")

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
    """Replay the archived --cover loop against a log (wave 2's replay, unchanged).
    Returns (ok, done, rows, nc, todo, chain_s, reason)."""
    bad = lambda why: (False, [], [], [], [], 0, why)  # noqa: E731
    lines = text.rstrip("\n").split("\n")
    m0 = R0.match(lines[0]) if lines else None
    if not m0:
        return bad("chain line")
    todo = list(reversed(first_slicing(a, b, w0)))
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
    rec_ok = (m is not None and st.get("id") == jid and st.get("lane") == "s3"
              and st.get("status") == "pass" and st.get("exit_code") == 0
              and 0 < st.get("wall_seconds", 0) < 60.0 * job.get("timeout_minutes", 0) == 60.0 * st.get("timeout_minutes")
              and st.get("sha") == RUN_SHA and st.get("run_id") == RUN_ID
              and st.get("command") == job.get("command") and (d / "stderr.txt").read_bytes() == b"")
    check(rec_ok, f"{jid}: pass, exit 0, commit {RUN_SHA[:8]}, run {RUN_ID}, command = jobs/{jid}.toml, stderr empty")
    if not m:
        continue
    a, b, w0, delta = (F(v) for v in m.groups())
    ok, done, rows, nc, todo, chain_s, why = replay((d / "stdout.txt").read_text(), a, b, w0, delta, True)
    check(ok, f"{jid}: replay ok on [{a}, {b}] (W0 {w0}, delta {delta}): {len(done)} CERTIFIED, {len(nc)} not certified; "
              "THEOREM on [A, B]" + (f" ({why})" if why else ""))
    if ok and rec_ok:
        REC[jid] = dict(a=a, b=b, w0=w0, delta=delta, done=done, rows=rows, nc=nc, chain=chain_s,
                        wall=float(st["wall_seconds"]))

print("      negative controls: the replay must reject mutated logs")
T = {j: (HERE / "logs" / j / "stdout.txt").read_text() for j in ("s3-p8kl-b4", "s3-p8kl-b7", "s3-p8kl-b9")}
L = {j: t.split("\n") for j, t in T.items()}
P = {j: tuple(F(v) for v in CMD.match(tomllib.loads((JOBS / f"{j}.toml").read_text())["command"]).groups()) for j in T}
mut = [
    ("b4", "a dropped CERTIFIED line", "\n".join(L["s3-p8kl-b4"][:2] + L["s3-p8kl-b4"][3:])),
    ("b4", "two slab lines swapped", "\n".join(L["s3-p8kl-b4"][:1] + [L["s3-p8kl-b4"][2], L["s3-p8kl-b4"][1]]
                                               + L["s3-p8kl-b4"][3:])),
    ("b4", "a THEOREM on a wider range", T["s3-p8kl-b4"].replace("beta in [-107/128,", "beta in [-27/32,")),
    ("b7", "a CERTIFIED slab with a moved endpoint", T["s3-p8kl-b7"].replace("[-51/64, -203/256]", "[-51/64, -202/256]")),
    ("b7", "a CERTIFIED slab at another delta", T["s3-p8kl-b7"].replace("CERTIFIED (delta 1/8)", "CERTIFIED (delta 1/256)", 1)),
    ("b7", "a slab relabelled 'not certified' with no halving after it",
     T["s3-p8kl-b7"].replace("    slab [-203/256, -101/128] CERTIFIED (delta 1/8): rest 3411397 boxes 417 s (cube 33607); "
                             "strip 1695797 boxes 2331 s",
                             "    slab [-203/256, -101/128] not certified (branch-and-bound did not finish)")),
    ("b9", "a truncated (unfinished) log presented as a pass", "\n".join(L["s3-p8kl-b9"][:4])),
    ("b9", "a wrong certified count in the cover line", T["s3-p8kl-b9"].replace("4 slabs certified", "5 slabs certified")),
]
for j in T:
    a, b, w0, dl = P[j]
    check(replay(T[j], a, b, w0, dl, True)[0], f"the unmutated {j[8:]} log is accepted")
for j, name, txt in mut:
    a, b, w0, dl = P["s3-p8kl-" + j]
    check(not replay(txt, a, b, w0, dl, True)[0], f"rejects {name} ({j})")

# ------------------------------------------------------------------ [5] LEDGER
print("[5] LEDGER: what b4..b9 add, and the exact remainder")
check(len(REC) == 6, "all six records and logs accepted")
cert = sorted(s for v in REC.values() for s in v["done"])
U2_CLAIM = [(F(-18337, 20480), F(-4561, 5120)), (F(-9097, 10240), F(-2267, 2560)), (F(-2241, 2560), F(-7, 8)),
            (F(-55, 64), F(-219, 256)), (F(-433, 512), F(-27, 32)), (F(-107, 128), F(-3, 4))]
check(U2 == U2_CLAIM and width(U2) == F(2039, 20480),
      "U'' read from s3.p8_kl_batch_wave2 = five timeout gaps u [-107/128, -3/4], |U''| = 2039/20480")
check(len(cert) == 24 and all(any(u0 <= s0 and s1 <= u1 for u0, u1 in U2) for s0, s1 in cert),
      "every one of the 24 CERTIFIED slabs lies in U'' (nothing is counted outside the open set)")
check(tiles(cert, F(-107, 128), F(-3, 4)) and width(cert) == F(1760, 20480),
      "the 24 CERTIFIED slabs tile [-107/128, -3/4] exactly (1760/20480): 4 x 1/512 (b4) and 20 x 1/256 (b5..b9)")
U3 = subtract(U2, cert)
U3_CLAIM = U2_CLAIM[:5]
check(U3 == U3_CLAIM and width(U3) == F(279, 20480) == width(U2) - width(cert),
      "U''' = U'' minus b4..b9 = [-18337/20480, -4561/5120] u [-9097/10240, -2267/2560] u [-2241/2560, -7/8] u "
      "[-55/64, -219/256] u [-433/512, -27/32], |U'''| = 279/20480 (exactly wave 2's five timeout gaps)")
covered = subtract([(F(-9, 10), F(-1, 2))], U3)
check(covered == [(F(-9, 10), F(-18337, 20480)), (F(-4561, 5120), F(-9097, 10240)), (F(-2267, 2560), F(-2241, 2560)),
                  (F(-7, 8), F(-55, 64)), (F(-219, 256), F(-433, 512)), (F(-27, 32), F(-1, 2))],
      "certified part of [-9/10, -1/2] by executed runs (CI ledger + farm waves 1-3): [-9/10, -18337/20480] u "
      "[-4561/5120, -9097/10240] u [-2267/2560, -2241/2560] u [-7/8, -55/64] u [-219/256, -433/512] u [-27/32, -1/2]")
check(covered[-1] == (F(-27, 32), F(-1, 2)) and width(covered) == F(2, 5) - F(279, 20480),
      "with [-1/2, 8] on CI (the batch ledger), the law now holds by executed runs on the single interval [-27/32, 8]")
BATCH_JOBS = [f"s3-p8kl-{x}{k}" for x, n in (("a", 9), ("b", 9), ("c", 4)) for k in range(1, n + 1)]
check(len(BATCH_JOBS) == 22 and set(BATCH_JOBS) == set(REC) | WAVE1_JOBS | WAVE2_JOBS
      and len(REC) + len(WAVE1_JOBS) + len(WAVE2_JOBS) == 22
      and all((JOBS / f"{j}.toml").is_file() for j in BATCH_JOBS),
      "every one of the 22 batch jobs is now recorded exactly once: a1..a8 (wave 1), a9, b1..b3, c1..c4 (wave 2), "
      "b4..b9 (this record)")

# ------------------------------------------------------------------ [6] GAP-FILL (queued; not a result)
print("[6] GAP-FILL: the ten s3-p8gap-* job files (named, not globbed) against U'''")
PLAN_W0 = {0: F(1, 4096), 1: F(1, 2048), 2: F(1, 2560), 3: F(1, 512), 4: F(1, 512)}  # wave 2 RESULT, per gap
GAP_JOBS = [f"s3-p8gap-{s}" for s in ("1a", "1b", "1c", "1d", "1e", "2a", "2b", "3", "4", "5")]
gj, nslab, bad_files = {}, {}, []
for name in GAP_JOBS:
    p = JOBS / f"{name}.toml"
    job = tomllib.loads(p.read_text()) if p.is_file() else {}
    mm = CMD.match(job.get("command", ""))
    if not (mm and job.get("id") == name and job.get("lane") == "s3" and job.get("timeout_minutes") == 330
            and F(mm.group(4)) == F(1, 8)):
        bad_files.append(name)
        continue
    a, b, w0 = F(mm.group(1)), F(mm.group(2)), F(mm.group(3))
    k = int(name[9]) - 1
    if not (U3[k][0] <= a < b <= U3[k][1]) or w0 != PLAN_W0[k]:
        bad_files.append(name)
        continue
    gj[name] = (a, b, k)
    nslab[name] = len(first_slicing(a, b, w0))
check(not bad_files and len(gj) == 10,
      "each of the ten files: id = file name, lane s3, timeout 330 min, the archived --cover command unmodified at "
      "delta = 1/8, its range inside its own gap, W0 as wave 2's plan (1/4096, 1/2048, 1/2560, 1/512, 1/512)"
      + (f" (bad: {bad_files})" if bad_files else ""))
check(all(tiles([gj[n][:2] for n in gj if gj[n][2] == k], U3[k][0], U3[k][1]) for k in range(5))
      and tiles([v[:2] for v in gj.values()][:5], U3[0][0], U3[0][1]),
      "the ten job ranges tile U''' exactly: 1a..1e gap 1, 2a..2b gap 2, then gaps 3, 4, 5 one job each")
check(sum(nslab.values()) == 29 and max(nslab.values()) <= 4
      and [nslab[n] for n in GAP_JOBS] == [3, 4, 4, 4, 4, 3, 3, 1, 2, 1],
      "the archived loop's first slicing gives 29 slabs, at most 4 per job (3,4,4,4,4 | 3,3 | 1 | 2 | 1); the lowest-beta "
      "job of gap 1 (the most cap-limited) takes 3")

# ------------------------------------------------------------------ [7] OBSERVATIONS
print("[7] OBSERVATIONS (not proof steps)")
check(all(not v["nc"] for v in REC.values()) and all(F(s[1] - s[0]) == v["w0"] for v in REC.values() for s in v["done"]),
      "no slab of b4..b9 failed: 24 CERTIFIED at their W0, none halved")
r256 = [r[0] for j in ("b5", "b6", "b7", "b8", "b9") for r in REC[f"s3-p8kl-{j}"]["rows"]]
check(all(x > y for x, y in zip(r256, r256[1:])) and r256[0] == 3902895 and r256[-1] == 2924369,
      "on the twenty 1/256 slabs (b5..b9, beta rising from -53/64 to -3/4) the rest box count falls strictly, "
      "3,902,895 -> 2,924,369 (cap 4,000,000)")
rate = {j[8:]: F(sum(r[1] for r in v["rows"]) * 10**6, sum(r[0] for r in v["rows"])) for j, v in REC.items()}
print("      rest-part rate per runner (microseconds per box): "
      + ", ".join(f"{j} {float(x):.0f}" for j, x in sorted(rate.items()))
      + f"; max/min = {float(max(rate.values()) / min(rate.values())):.2f}")
c1 = (WAVE2 / "logs" / "s3-p8kl-c1" / "stdout.txt").read_text().split("\n")
c1rows = [tuple(int(v) for v in RS.match(x).group(4, 5, 6, 7, 8)) for x in c1 if RS.match(x)]
c1chain = int(R0.match(c1[0]).group(1))
c1slab = max(r[1] + r[4] for r in c1rows)
print(f"      gap-fill forecast (not a claim): wave 2's c1 certified 1/4096 slabs at the low end of gap 1 in "
      f"{min(r[1] + r[4] for r in c1rows)}-{c1slab} s each (rest {min(r[0] for r in c1rows)}-{max(r[0] for r in c1rows)} "
      f"boxes; rate {float(F(sum(r[1] for r in c1rows) * 10**6, sum(r[0] for r in c1rows))):.0f} us/box), chain "
      f"{c1chain} s; at that rate a 4-slab gap job needs about {c1chain + 4 * c1slab} s of the 19800 s limit, "
      f"and 1a (3 slabs) about {c1chain + 3 * c1slab} s, leaving room for one halving")
print("      per job (s): " + "; ".join(f"{j[8:]} chain {v['chain']} + rest {sum(r[1] for r in v['rows'])} + strip "
                                       f"{sum(r[4] for r in v['rows'])} = wall {v['wall']:.0f}" for j, v in REC.items()))

if fails:
    print(f"FAILED: {len(fails)} check(s)")
    sys.exit(1)
print("ALL CHECKS PASSED: s3.p8_kl_batch_wave3 (the farm record of s3-p8kl-b4..b9 is exact; all 22 batch jobs are "
      "recorded; the law holds, as executed on CI and the farm, for every real beta in [-27/32, 8] and in five disjoint "
      "pieces of [-9/10, -27/32]; remainder U''' = the five timeout gaps (279/20480), tiled exactly by the ten queued "
      "s3-p8gap-* jobs)")
