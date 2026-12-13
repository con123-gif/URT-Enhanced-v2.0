#!/usr/bin/env python3
r"""s3.p8_kl_batch_wave1 -- COMPUTATION (P3.3): the finished farm jobs s3-p8kl-a1..a8 of the P/8 KL-law batch, recorded.

Object (archived, nothing new declared): the declared P/8 level-resolved hidden readout on orbit-invariant starts of the
Q124a 5-orbit lumped heat bath (dt = 1/13), Q167 readout L at p0 = 1/2, Dt(w) = KL(Lw || L pi_beta).
The law: Dt(Tw) <= Dt(w) for every orbit-invariant start w, equality only at pi_beta.

The branch-and-bound itself ran on the team farm (GitHub Actions run 49112029712, commit 17f13f7c, Python 3.12), in the
archived Q183_HYBRID_SLAB.py --cover mode, unmodified.  This certificate re-runs none of it.  It certifies, exactly and
offline, that the record of those runs is what this result says it is:
  [1] LOG PIN.  The 24 files in logs/ are byte-identical to compute/s3-p8kl-a{1..8}/{status.json,stdout.txt,stderr.txt}
      on branch claude-team-state at commit 1961123f (git blob hashes, recorded below).
  [2] CODE PIN.  The farm ran commit 17f13f7c.  At that commit the 13 archived files of the Q183 chain have the blob
      hashes pinned by s3.p8_kl_slab_farm_batch (read from that certificate's source; the per-commit hashes were read
      with the GitHub contents API in this session and are transcribed here), and the working tree still has them.
  [3] RECORDS.  Each status.json: id, lane s3, status pass, exit 0, that commit and run, empty stderr, and a command
      identical to the job file claude_team/jobs/<id>.toml (the archived --cover mode with range [A, B] and delta).
  [4] LOGS.  Each stdout is parsed line by line against the archived output format (no other line allowed): the chain
      line, the CERTIFIED slab lines at the command's delta, "k slabs certified, 0 uncovered" with k = the slab count,
      the THEOREM line on exactly [A, B], and the final ALL CHECKS PASSED.  The slabs tile [A, B].  Negative controls:
      the parser rejects five mutated logs.
  [5] LEDGER.  The eight ranges tile [-47/64, -9/16].  With U from s3.p8_kl_slab_farm_batch (read from its source),
      the exact remainder is U' = [-1147/1280, -7/8] u [-111/128, -3/4] u [-9/16, -1/2], |U'| = 257/1280, and the
      14 jobs not yet recorded (a9, b1..b9, c1..c4) tile U' exactly.
  [6] OBSERVATION (not a proof step).  a8's first slab reproduces the sandbox timing probe P2 box count exactly.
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


# --------------------------------------------------------------- read the batch certificate's own constants
def batch_constants():
    """PINS (a str->str dict literal) and U_CLAIM (a list of (F(p, q), F(p, q)) pairs) from the batch certificate."""
    tree = ast.parse((BATCH / "certificate.py").read_text())
    got = {}

    def ev(node):  # F(int, int) with optional unary minus; nothing else is accepted
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "F":
            return F(*(ast.literal_eval(a) for a in node.args))
        if isinstance(node, (ast.List, ast.Tuple)):
            return [ev(e) for e in node.elts]
        raise ValueError(ast.dump(node))

    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name == "PINS":
                got["PINS"] = ast.literal_eval(node.value)
            elif name == "U_CLAIM":
                got["U"] = [tuple(p) for p in ev(node.value)]
    return got["PINS"], got["U"]


PINS, U = batch_constants()

# ------------------------------------------------------------------ [1] LOG PIN
STATE_COMMIT = "1961123fdf43ecb72739e4a86d30e57967ce2aa3"  # claude-team-state, 2026-12-13T18:35:57Z
EMPTY = "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391"
LOG_BLOBS = {  # git ls-tree -r 1961123f compute/  (status.json, stdout.txt); stderr.txt is the empty blob for all eight
    "s3-p8kl-a1": ("5b1fe6d6b5bee8541d54049231bd16069f529d0d", "dc36b873234cd194ebd34f2222fdebe205a40e73"),
    "s3-p8kl-a2": ("cbc7ac81cc64cd22c096786a43f14fc09210e148", "d1f15c50b6cbb39b8b67353b2e0ba27495665d23"),
    "s3-p8kl-a3": ("b99e83ef8d5c9c2cc8e3e4c20ef5333f217893f6", "9ec410174d4dd8c082af4c87f18344f740ba9712"),
    "s3-p8kl-a4": ("adf57b8ea1680b6798a43ba5f5e029e1097a9381", "a55b500355e1615eb7909f7b0ed600bdd00cdb01"),
    "s3-p8kl-a5": ("6a98e2876f35cad6fe4aa58dfb14a2fc1f1f0134", "73d212460465671de88248b5a93c8e86ac74fef8"),
    "s3-p8kl-a6": ("93b830dffdeeb58bada866f5c6bb540c3edccd09", "26febafb3978adcd0c7cf849df50e032df9ed8c3"),
    "s3-p8kl-a7": ("df46a873be215dec87211696f27bd45e31f2a24a", "aff83889fd116c1ed3e97dd9f47a4ab2badc1200"),
    "s3-p8kl-a8": ("9f071c1e3d5b867c811014bd2d1b86c8a5e90bce", "7ea1c8c98a8c8f0602454dadc69f01af99d5dc51"),
}
print(f"[1] LOG PIN: logs/ equals compute/<id>/ on claude-team-state @ {STATE_COMMIT[:10]}")
for jid, (st_blob, out_blob) in LOG_BLOBS.items():
    d = HERE / "logs" / jid
    got = tuple(blob_sha((d / f).read_bytes()) if (d / f).is_file() else None
                for f in ("status.json", "stdout.txt", "stderr.txt"))
    check(got == (st_blob, out_blob, EMPTY), f"{jid}: status.json {st_blob[:8]}, stdout.txt {out_blob[:8]}, stderr empty")

# ------------------------------------------------------------------ [2] CODE PIN
RUN_SHA = "17f13f7cdf6a1218d7c6d6ac5845e8fb799ce0ff"
RUN_ID = "49112029712"
# gh api repos/con123-gif/URT-Enhanced-v2.0/contents/research_archive/<path>?ref=17f13f7c --jq .sha  (2026-12-13)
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
      "the 13 blobs at 17f13f7c (transcribed) equal the pins of s3.p8_kl_slab_farm_batch (read from its source)")
check(all((ARC / p).is_file() and blob_sha((ARC / p).read_bytes()) == h for p, h in PINS.items()),
      "the working tree still has all 13 pinned blobs (a re-run today executes the same code)")

# ------------------------------------------------------------------ [3] RECORDS and [4] LOGS
CMD = re.compile(r"^env OPENBLAS_NUM_THREADS=1 python -u research_archive/2026-12-04_q183_hybrid_slab/"
                 r"Q183_HYBRID_SLAB\.py --cover (\S+) (\S+) (\S+) (\S+)$")
R0 = re.compile(r"^\[0\] Q179 \(runs Q178, Q177, Q168\.\.Q165\), Q173, Q172 \(runs Q169\) and Q181 executed "
                r"unmodified; all assertions passed \((\d+) s\)$")
RS = re.compile(r"^    slab \[(\S+), (\S+)\] CERTIFIED \(delta (\S+)\): rest (\d+) boxes (\d+) s \(cube (\d+)\); "
                r"strip (\d+) boxes (\d+) s$")
RC = re.compile(r"^\[3\] HYBRID COVER of \[(\S+), (\S+)\] \(delta (\S+)\): (\d+) slabs certified, 0 uncovered: ?$")
RT = re.compile(r"^\[3\] THEOREM: for every real beta in \[(\S+), (\S+)\] and every orbit-invariant start, "
                r"Dt\(Tw\) <= Dt\(w\), equality only at pi_beta$")
RE = re.compile(r"^ALL CHECKS PASSED: Q183 cover \((\d+) s\)$")


def parse_log(text, a, b, delta):
    """Return (ok, slabs, rows, reason).  Every line must match the archived format, in order."""
    lines = text.rstrip("\n").split("\n")
    if len(lines) < 5 or not R0.match(lines[0]):
        return False, [], [], "chain line"
    slabs, rows = [], []
    i = 1
    while i < len(lines) and RS.match(lines[i]):
        m = RS.match(lines[i])
        if F(m.group(3)) != delta:
            return False, [], [], f"slab delta {m.group(3)}"
        slabs.append((F(m.group(1)), F(m.group(2))))
        rows.append(tuple(int(x) for x in m.group(4, 5, 6, 7, 8)))
        i += 1
    if len(lines) != i + 3:
        return False, [], [], "line count"
    mc, mt, me = RC.match(lines[i]), RT.match(lines[i + 1]), RE.match(lines[i + 2])
    if not (mc and mt and me):
        return False, [], [], "cover/theorem/final line"
    if (F(mc.group(1)), F(mc.group(2)), F(mc.group(3)), int(mc.group(4))) != (a, b, delta, len(slabs)):
        return False, [], [], "cover line range/delta/count"
    if (F(mt.group(1)), F(mt.group(2))) != (a, b):
        return False, [], [], "theorem range"
    if not tiles(slabs, a, b):
        return False, [], [], "slabs do not tile [A, B]"
    return True, slabs, rows, ""


print("[3] RECORDS and [4] LOGS (status.json + stdout of each finished job; job file command)")
FINISHED = {}
for jid in LOG_BLOBS:
    d = HERE / "logs" / jid
    st = json.loads((d / "status.json").read_text())
    job = tomllib.loads((JOBS / f"{jid}.toml").read_text())
    m = CMD.match(st.get("command", ""))
    rec_ok = (m is not None and st.get("id") == jid and st.get("lane") == "s3" and st.get("status") == "pass"
              and st.get("exit_code") == 0 and st.get("sha") == RUN_SHA and st.get("run_id") == RUN_ID
              and st.get("command") == job.get("command") and (d / "stderr.txt").read_bytes() == b"")
    check(rec_ok, f"{jid}: pass, exit 0, commit {RUN_SHA[:8]}, run {RUN_ID}, command = jobs/{jid}.toml, stderr empty")
    if not m:
        continue
    a, b, w0, delta = (F(x) for x in m.groups())
    ok, slabs, rows, why = parse_log((d / "stdout.txt").read_text(), a, b, delta)
    check(ok, f"{jid}: log well formed; {len(slabs)} CERTIFIED slabs at delta {delta} tile [{a}, {b}]; "
              f"THEOREM on [{a}, {b}]; 0 uncovered" + (f" ({why})" if why else ""))
    if ok and rec_ok:
        FINISHED[jid] = (a, b, delta, slabs, rows, float(st["wall_seconds"]))

print("      negative controls: the parser must reject mutated logs")
t1 = (HERE / "logs" / "s3-p8kl-a1" / "stdout.txt").read_text()
a1, b1 = F(-47, 64), F(-23, 32)
lines1 = t1.split("\n")
bad = {
    "a dropped slab line": "\n".join(lines1[:2] + lines1[3:]),
    "one uncovered slab": t1.replace("0 uncovered", "1 uncovered"),
    "a slab at another delta": t1.replace("CERTIFIED (delta 1/8)", "CERTIFIED (delta 1/16)", 1),
    "a THEOREM on a wider range": t1.replace("THEOREM: for every real beta in [-47/64, -23/32]",
                                             "THEOREM: for every real beta in [-3/4, -23/32]"),
    "a failed final line": t1.replace("ALL CHECKS PASSED", "FAILED"),
}
check(parse_log(t1, a1, b1, F(1, 8))[0], "the unmutated a1 log is accepted")
for name, txt in bad.items():
    check(not parse_log(txt, a1, b1, F(1, 8))[0], f"rejects {name}")

# ------------------------------------------------------------------ [5] LEDGER
print("[5] LEDGER: what the eight jobs add, and the exact remainder")
farm = [(v[0], v[1]) for v in FINISHED.values()]
check(len(FINISHED) == 8 and tiles(farm, F(-47, 64), F(-9, 16)), "the eight job ranges tile [-47/64, -9/16]")
n13 = sum(len(v[3]) for v in FINISHED.values() if v[2] == F(1, 8))
n256 = sum(len(v[3]) for v in FINISHED.values() if v[2] == F(1, 256))
check((n13, n256) == (28, 16) and all(t - s == F(1, 256) for v in FINISHED.values() for s, t in v[3]),
      "44 certified slabs, all of width 1/256: 28 at delta 1/8 (a1..a7), 16 at delta 1/256 (a8)")
check(U == [(F(-1147, 1280), F(-7, 8)), (F(-111, 128), F(-3, 4)), (F(-47, 64), F(-1, 2))],
      "U read from s3.p8_kl_slab_farm_batch = [-1147/1280, -7/8] u [-111/128, -3/4] u [-47/64, -1/2]")
U2 = subtract(U, farm)
U2_CLAIM = [(F(-1147, 1280), F(-7, 8)), (F(-111, 128), F(-3, 4)), (F(-9, 16), F(-1, 2))]
w2 = sum(b - a for a, b in U2)
check(U2 == U2_CLAIM and w2 == F(257, 1280),
      f"U' = U minus [-47/64, -9/16] = [-1147/1280, -7/8] u [-111/128, -3/4] u [-9/16, -1/2], |U'| = {w2}")
covered = subtract([(F(-9, 10), F(-1, 2))], U2)
check(covered == [(F(-9, 10), F(-1147, 1280)), (F(-7, 8), F(-111, 128)), (F(-3, 4), F(-9, 16))],
      "certified part of [-9/10, -1/2] by executed runs (CI ledger + farm): "
      "[-9/10, -1147/1280] u [-7/8, -111/128] u [-3/4, -9/16]")
pending = []
for p in sorted(JOBS.glob("s3-p8kl-*.toml")):
    if p.stem in FINISHED:
        continue
    m = CMD.match(tomllib.loads(p.read_text()).get("command", ""))
    if m:
        pending.append((F(m.group(1)), F(m.group(2)), p.stem))
check(len(pending) == 14 and all(tiles([r[:2] for r in pending if a <= r[0] and r[1] <= b], a, b) for a, b in U2)
      and sum(r[1] - r[0] for r in pending) == w2,
      f"the {len(pending)} jobs not yet recorded tile U' exactly: " + ", ".join(sorted(r[2][8:] for r in pending)))

# ------------------------------------------------------------------ [6] OBSERVATION
print("[6] OBSERVATION (not a proof step): farm (Python 3.12) vs sandbox probe P2 (Python 3.13)")
a8 = FINISHED.get("s3-p8kl-a8")
first = a8[3][0] if a8 else None
check(a8 is not None and first == (F(-5, 8), F(-159, 256)) and a8[4][0][0] == 2706467
      and "2,706,467" in (BATCH / "RESULT.md").read_text(),
      "a8 slab [-5/8, -159/256] rest part: 2706467 boxes, the same count as sandbox probe P2 (deterministic cover)")
by_beta = {d: [r for v in sorted(FINISHED.values()) if v[2] == d for r in v[4]] for d in (F(1, 8), F(1, 256))}
dec = lambda xs: all(x > y for x, y in zip(xs, xs[1:]))  # noqa: E731  (slabs sorted by increasing beta)
check(len(by_beta[F(1, 8)]) == 28 and dec([r[0] for r in by_beta[F(1, 8)]]) and dec([r[3] for r in by_beta[F(1, 8)]])
      and dec([r[0] for r in by_beta[F(1, 256)]]),
      "box counts fall strictly as beta rises: rest and strip over the 28 delta-1/8 slabs (rest 2732409 -> 1848021, "
      "strip 1446015 -> 1049109), rest over the 16 delta-1/256 slabs")
rate = {j: (F(sum(r[0] for r in v[4]), sum(r[1] for r in v[4])), F(sum(r[3] for r in v[4]), sum(r[4] for r in v[4])))
        for j, v in FINISHED.items() if v[2] == F(1, 8)}
order_rest = sorted(rate, key=lambda j: rate[j][0])
order_strip = sorted(rate, key=lambda j: rate[j][1])
lo_r, hi_r = rate[order_rest[0]][0], rate[order_rest[-1]][0]
lo_s, hi_s = rate[order_strip[0]][1], rate[order_strip[-1]][1]
check(order_rest == order_strip and (round(lo_r), round(hi_r), round(lo_s), round(hi_s)) == (4226, 8418, 433, 801),
      "per-box rates (boxes/s) rank the seven delta-1/8 jobs identically for rest (4226..8418) and strip (433..801): "
      f"{' < '.join(j[8:] for j in order_rest)}; the rate is the runner's, the box count the slab's")
print("      cost per 1/256 slab on the farm (s; rest / strip):")
for jid, (a, b, delta, slabs, rows, wall) in sorted(FINISHED.items()):
    rest = sum(r[1] for r in rows) / len(rows)
    strip = sum(r[4] for r in rows) / len(rows)
    print(f"      {jid}: [{a}, {b}] delta {delta}: {len(slabs)} slabs, rest {rest:.0f}, strip {strip:.0f}, "
          f"wall {wall:.0f}")

if fails:
    print(f"FAILED: {len(fails)} check(s)")
    sys.exit(1)
print("ALL CHECKS PASSED: s3.p8_kl_batch_wave1 (the farm record of s3-p8kl-a1..a8 is exact; the law holds, as executed on"
      " the farm, for every real beta in [-47/64, -9/16]; remainder U' = [-1147/1280, -7/8] u [-111/128, -3/4] u"
      " [-9/16, -1/2])")
