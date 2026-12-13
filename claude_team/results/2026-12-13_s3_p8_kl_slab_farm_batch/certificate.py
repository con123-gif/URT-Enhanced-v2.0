#!/usr/bin/env python3
r"""s3.p8_kl_slab_farm_batch -- COMPUTATION (P3.3): the P/8 KL-law beta-slab farm batch, posed exactly.

Object (archived, nothing new declared): the declared P/8 level-resolved hidden readout on orbit-invariant starts of the
Q124a 5-orbit lumped heat bath (dt = 1/13), x = e^{-beta g1}, g1 = sqrt5 - 1, Q167 readout L at p0 = 1/2,
Dt(w) = KL(Lw || L pi_beta).  The law: Dt(Tw) <= Dt(w) for every invariant start, equality only at pi_beta.

This certificate proves nothing about the law itself.  It certifies, exactly and in under a second, that the team's
farm batch is well posed:
  [1] PIN.  The 13 archived files the batch executes (Q183_HYBRID_SLAB.py and the chain it runs unmodified:
      Q179, Q178, Q177, Q168..Q165, Q182, Q181, Q173, Q172, Q169) have exactly the git blob hashes they had at the
      commits where the shared CI jobs q183-hybrid-a (4d459f5) and q183-hybrid-b (897851e) ran them.
  [2] LEDGER.  The whole-simplex certifications executed on CI (shared compute jobs; logs on branch
      cathedral-research-state, compute/<id>/) are transcribed below as exact intervals; each job's certified slabs
      tile the interval claimed for it, and the s4 blocks of the [-9/10, -1147/1280] complement tile [1/256, 1].
  [3] REMAINDER.  U := closure([-9/10, -1/2] minus the CI-certified intervals) is exactly
      [-1147/1280, -7/8] u [-111/128, -3/4] u [-47/64, -1/2]  (95.4 slabs of width 1/256).
  [4] BATCH.  The job files claude_team/jobs/s3-p8kl-*.toml run the archived --cover mode unmodified, with
      -1 <= A < B <= -1/4, W0 in {1/256, 1/512, 1/1024}, 0 < DELTA < 1, timeout <= 330 min; their ranges tile U
      exactly (sorted, contiguous, no overlap), and every question states the outcomes.
Exit non-zero on any failure.
"""
import hashlib
import re
import sys
import tomllib
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ARC = ROOT / "research_archive"
JOBS = ROOT / "claude_team" / "jobs"
F = Fr
fails = []


def check(cond, msg):
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond:
        fails.append(msg)


def blob_sha(p: Path) -> str:
    data = p.read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


# ------------------------------------------------------------------ [1] PIN
# blob hashes read with `gh api repos/.../contents/<path>?ref=<sha>` at 4d459f5c (q183-hybrid-a) and 897851ed
# (q183-hybrid-b) on 2026-12-13; identical at both commits and in the working tree.
PINS = {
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
print("[1] PIN: archived certificate chain unchanged since the shared CI runs q183-hybrid-a/b")
for rel, want in PINS.items():
    p = ARC / rel
    check(p.is_file() and blob_sha(p) == want, f"{rel} blob {want[:10]}")


# ------------------------------------------------------------------ [2] LEDGER
def tiles(slabs, a, b):
    """True iff the closed slabs, sorted, are contiguous from a to b (shared endpoints only)."""
    s = sorted(slabs)
    return bool(s) and s[0][0] == a and s[-1][1] == b and all(x[1] == y[0] for x, y in zip(s, s[1:])) \
        and all(x[0] < x[1] for x in s)


def grid(a, b, w):
    out, x = [], a
    while x < b:
        out.append((x, min(x + w, b)))
        x = min(x + w, b)
    return out


print("[0] SELF-TEST of the tiling predicate (it must reject a gap, an overlap, a short end and an empty list)")
check(tiles([(F(0), F(1, 2)), (F(1, 2), F(1))], F(0), F(1)), "accepts [0,1/2] u [1/2,1] as a tiling of [0,1]")
check(not tiles([(F(0), F(1, 3)), (F(1, 2), F(1))], F(0), F(1)), "rejects a gap")
check(not tiles([(F(0), F(2, 3)), (F(1, 2), F(1))], F(0), F(1)), "rejects an overlap")
check(not tiles([(F(0), F(1, 2))], F(0), F(1)) and not tiles([], F(0), F(1)), "rejects a short end and an empty list")

print("[2] LEDGER: whole-simplex certifications executed on CI (shared compute jobs, transcribed from compute/<id>/)")
LEDGER = []  # (interval, evidence)
# q182-cover-a..d: status pass, exit 0, 16 slabs of 1/256 each, "[3] THEOREM: for every real beta in [A, B]"
for jid, a, b in (("q182-cover-a", F(-1, 2), F(-7, 16)), ("q182-cover-b", F(-7, 16), F(-3, 8)),
                  ("q182-cover-c", F(-3, 8), F(-5, 16)), ("q182-cover-d", F(-5, 16), F(-1, 4))):
    sl = grid(a, b, F(1, 256))
    check(len(sl) == 16 and tiles(sl, a, b), f"{jid} (pass, exit 0): 16 slabs of 1/256 tile [{a}, {b}]")
    LEDGER.append(((a, b), jid))
# q183-hybrid-a: status pass, exit 0, delta 1/8, 4 slabs of 1/256
sl = [(F(-3, 4), F(-191, 256)), (F(-191, 256), F(-95, 128)), (F(-95, 128), F(-189, 256)), (F(-189, 256), F(-47, 64))]
check(tiles(sl, F(-3, 4), F(-47, 64)), "q183-hybrid-a (pass, exit 0, delta 1/8): 4 slabs tile [-3/4, -47/64]")
LEDGER.append(((F(-3, 4), F(-47, 64)), "q183-hybrid-a"))
# q183-hybrid-b: status timeout at 19,200 s; the CERTIFIED lines of its log (delta 1/8)
sl = [(F(-7, 8), F(-895, 1024)), (F(-895, 1024), F(-447, 512)), (F(-447, 512), F(-893, 1024)),
      (F(-893, 1024), F(-223, 256)), (F(-223, 256), F(-891, 1024)), (F(-891, 1024), F(-445, 512)),
      (F(-445, 512), F(-111, 128))]
check(tiles(sl, F(-7, 8), F(-111, 128)),
      "q183-hybrid-b (timeout; 7 CERTIFIED slabs, widths 1/1024 and 1/512) tile [-7/8, -111/128]")
LEDGER.append(((F(-7, 8), F(-111, 128)), "q183-hybrid-b (certified slabs)"))
# [-9/10, -1147/1280]: q179-strip-cover strip slab (w_barrier <= 1/256) + tilt-chart complement blocks in s4
blocks = [(F(1, 256), F(1, 8), "q180-rest-a"), (F(1, 8), F(1, 2), "q181-rest-b"),
          (F(1, 2), F(9, 16), "q181-rest-c"), (F(9, 16), F(1), "q181-rest-d")]
check(tiles([(x, y) for x, y, _ in blocks], F(1, 256), F(1)),
      "[-9/10, -1147/1280]: complement blocks q180-rest-a, q181-rest-b/c/d (all pass) tile s4 in [1/256, 1]")
check(F(-9, 10) + F(1, 256) == F(-1147, 1280), "the q179/q180/q181 slab is [-9/10, -9/10 + 1/256] = [-9/10, -1147/1280]")
LEDGER.append(((F(-9, 10), F(-1147, 1280)), "q179-strip-cover strip slab + q180-rest-a + q181-rest-b/c/d"))
print("      (strip w_barrier <= 1/256 from q179-strip-cover's first CERTIFIED slab; the union is the whole simplex by the"
      " Q180 [1b] inverse strip lemma s4(tilt^-1 w) >= w4, executed in q180-rest-a)")


# ------------------------------------------------------------------ [3] REMAINDER
def subtract(base, cuts):
    """closure of base minus the union of closed cuts, as sorted disjoint closed intervals."""
    out = [base]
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


U = subtract((F(-9, 10), F(-1, 2)), [iv for iv, _ in LEDGER])
U_CLAIM = [(F(-1147, 1280), F(-7, 8)), (F(-111, 128), F(-3, 4)), (F(-47, 64), F(-1, 2))]
print("[3] REMAINDER on [-9/10, -1/2]:")
check(U == U_CLAIM, "U = [-1147/1280, -7/8] u [-111/128, -3/4] u [-47/64, -1/2]")
width = sum(b - a for a, b in U)
check(width * 256 == F(477, 5), f"|U| = {width} = 95.4 slabs of width 1/256")

# ------------------------------------------------------------------ [4] BATCH
print("[4] BATCH: claude_team/jobs/s3-p8kl-*.toml")
CMD = re.compile(r"^env OPENBLAS_NUM_THREADS=1 python -u research_archive/2026-12-04_q183_hybrid_slab/"
                 r"Q183_HYBRID_SLAB\.py --cover (\S+) (\S+) (\S+) (\S+)$")
jobs = sorted(JOBS.glob("s3-p8kl-*.toml"))
check(len(jobs) > 0, f"{len(jobs)} job files found")
ranges = []
for p in jobs:
    j = tomllib.loads(p.read_text())
    m = CMD.match(j.get("command", ""))
    ok = m is not None
    if ok:
        a, b, w0, dl = (F(x) for x in m.groups())
        ok = (F(-1) <= a < b <= F(-1, 4) and w0 in (F(1, 256), F(1, 512), F(1, 1024)) and 0 < dl < 1
              and j.get("id") == p.stem and j.get("lane") == "s3" and 1 <= int(j.get("timeout_minutes", 0)) <= 330)
        q = j.get("question", "")
        ok = ok and all(k in q for k in ("Exit 0", "Timeout", "uncovered")) and f"[{a}, {b}]" in q
        if ok:
            ranges.append((a, b, p.stem, w0, dl))
    check(ok, f"{p.stem}: archived --cover unmodified, range/W0/delta/timeout/question well formed")
tiling_ok = [r[:2] for r in sorted(ranges)]
pieces = []  # the batch ranges must tile each component of U exactly
for a, b in U:
    pieces.append(tiles([r for r in tiling_ok if a <= r[0] and r[1] <= b], a, b))
check(all(pieces) and len(tiling_ok) == len(set(tiling_ok)) and
      sum(b - a for a, b in tiling_ok) == width, "the batch ranges tile U exactly (no gap, no overlap, nothing outside U)")
for a, b, jid, w0, dl in sorted(ranges):
    print(f"      {jid}: [{a}, {b}] W0 {w0} delta {dl}")

if fails:
    print(f"FAILED: {len(fails)} check(s)")
    sys.exit(1)
print("ALL CHECKS PASSED: s3.p8_kl_slab_farm_batch (the batch is posed exactly; nothing about the law is claimed here)")
