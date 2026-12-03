#!/usr/bin/env python3
r"""Q175 [derive] (Gate E; feeds Q171), declared P/8 level-resolved hidden readout, orbit-invariant
starts, beta = -9/10.  Notation of Q167/Q168: z = L w, z' = L T w, q = L pi_beta, Dt(w) = KL(z || q),
H(w) = Dt(Tw) - Dt(w).  Orbit order (ground, E1b, E1a, h0, barrier); w_4 = w_barrier.

What the certificate proves (see Q175_P8_STRIP.md):
  [1] THEOREM (strip): at beta = -9/10, H(w) < 0 for EVERY orbit-invariant start with
      0 <= w_barrier <= 1/256.  This contains the Q174 face theorem [1] as the slice w_4 = 0, and the
      thickening is certified in the full 4-D chart, so no transversal derivative bound is needed.
  [2] NEGATIVE CONTROL: at beta = -227/250 the same 4-D strip branch-and-bound must NOT certify
      (Q168 D proves a rise there at a start with w_4 = 0, which lies in the strip).
  [3] (--rest A B, compute jobs [1/256, 1/8] and [1/8, 1]) THEOREM if exit 0: at beta = -9/10, H(w) < 0
      for every orbit-invariant start w != pi_beta with A <= w_barrier <= B.  Boxes inside the cube max_k |w_k/pi_k - 1| <= 3/100
      are certified by the Q173 [3] corollary (rate 39/40 chi^2 lemma, valid for every beta in [-1, 0]):
      Dt(Tw) - Dt(w) <= -(6/2425) chi2(Lw || L pi_beta) < 0 off pi_beta.
  [1] + [3] together: the P/8 KL law at beta = -9/10 on every invariant start (Q171).

Objects (all original; nothing new declared): the exact 5-orbit lumped Q124a heat bath (dt = 1/13),
pi_beta, the Q167 readout L at the declared p0 = 1/2, q = L pi_beta, all as interval enclosures from
the Q168 namespace (Q168 is executed unmodified first; it executes Q167, Q166, Q165).  In --rest mode
Q173 is executed unmodified as well (it executes Q169, hence Q167..Q165) and its corollary constants
are asserted.

Chart (Q172): w = pi_beta + B eta, B = [-1; I_4], eta in R^4, so z = q + R eta, z' = q + R' eta with
R = L B, R' = L T B (T pi = pi, L pi = q), and z' - z = (R' - R) eta.  Box tests (outward-rounded
floats, logs from the Q168 Fraction-atanh table; libm never trusted):
  (out)    w_0 = pi_0 - sum eta < 0 on the whole box.
  (ival)   H <= sum_i max_box f(z'_i) - sum_i min_box f(z_i), f(z) = z ln(z/q_i) (Q174).
  (taylor) Q174 test in 4-D: at the box centre c (z(c), z'(c) > 0), -Dt concave => tangent plane;
           Dt(T.) has Hessian sum_i (r'_i.d)^2 / z'_i <= sum_i (|r'_i| rad)^2 / min_box z'_i;
           H(c), grad H(c) evaluated as sum z' ln z' - sum z ln z - sum_i ((R' - R) c)_i ln q_i.
  (local)  --rest only: box inside the Q173 [3] cube (rigorously, with pi lower bounds).
Exit non-zero on any failure.
"""
import contextlib
import io
import runpy
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q168 = HERE.parent / "2026-12-02_q168_p8_second_law_beta3" / "Q168_P8_SECOND_LAW.py"
Q173 = HERE.parent / "2026-12-02_q173_p8_negative_beta_chi2" / "Q173_P8_NEG_BETA.py"
REST = "--rest" in sys.argv
T_START = time.time()
_argv = sys.argv
sys.argv = [_argv[0]]                       # the imported certificates see no flags
with contextlib.redirect_stdout(io.StringIO()):
    h8 = runpy.run_path(str(Q168), run_name="q168_import")      # raises on any Q168..Q165 failure
    h73 = runpy.run_path(str(Q173), run_name="q173_import") if REST else None
sys.argv = _argv
print(f"[0] Q168 (runs Q167, Q166, Q165){' and Q173 (runs Q169..Q165)' if REST else ''} executed "
      f"unmodified; all assertions passed ({time.time() - T_START:.0f} s)")

objects, L_IV, ilog, f2iv = h8["objects"], h8["L_IV"], h8["ilog"], h8["f2iv"]
iadd, isub, imul, dnf, upf = h8["iadd"], h8["isub"], h8["imul"], h8["dnf"], h8["upf"]
DT, LEV, size = h8["DT"], h8["LEV"], h8["size"]
assert DT == Fr(1, 13) and LEV == [0, 1, 1, 2, 2] and list(size) == [60, 120, 120, 24, 120]

BETA = Fr(-9, 10)
DELTA = Fr(1, 256)
R_LOC = Fr(3, 100)
if REST:
    assert h73["R_LOC"] == R_LOC and h73["LAM_NEG"] == Fr(39, 40)
    assert h73["CL"] == Fr(-6, 2425) and h73["CL"] < 0      # Q173 [3]: valid for every beta in [-1, 0]

# 1/e enclosure (Fraction series with alternating tail bound)
_e = sum((Fr((-1) ** n) / Fr(__import__("math").factorial(n)) for n in range(30)), Fr(0))
_t = Fr(1, __import__("math").factorial(30))
EINV = (0.36787944117144228, 0.36787944117144245)
assert Fr(EINV[0]) <= _e - _t and _e + _t <= Fr(EINV[1])


def tup(v):
    return f2iv(v.lo, v.hi)


def setup(beta):
    T, PI, LT, q = objects(Fr(beta))
    for c in range(5):                                   # stationarity T pi = pi (enclosure check)
        s = sum((T[c][k] * PI[k] for k in range(5)), h8["I0"])
        assert s.lo <= PI[c].hi and PI[c].lo <= s.hi
    R = [[tup(L_IV[i][k + 1] - L_IV[i][0]) for k in range(4)] for i in range(5)]
    RP = [[tup(LT[i][k + 1] - LT[i][0]) for k in range(4)] for i in range(5)]
    QF = [tup(v) for v in q]
    return dict(R=R, RP=RP, QF=QF, LQ=[ilog(v) for v in QF], PIF=[tup(v) for v in PI])


def dot(row, c):
    v = (0.0, 0.0)
    for k in range(4):
        v = iadd(v, imul(row[k], c[k]))
    return v


def absrad(row, rad):
    s = 0.0
    for k in range(4):
        s = upf(s + upf(max(abs(row[k][0]), abs(row[k][1])) * rad[k]))
    return s


def taylor(S, box):
    R, RP, QF, LQ = S["R"], S["RP"], S["QF"], S["LQ"]
    c = [(b[0] + b[1]) / 2 for b in box]
    c = [(v, v) for v in c]                             # exact float point; all bounds below are outward
    rad = [upf(max(b[1] - c[k][0], c[k][0] - b[0])) for k, b in enumerate(box)]
    Hc = (0.0, 0.0); gr = [(0.0, 0.0)] * 4; quad = 0.0
    for rows, sg in ((RP, 1), (R, -1)):
        for i in range(5):
            z = iadd(QF[i], dot(rows[i], c))
            if z[0] <= 0:
                return None
            ar = absrad(rows[i], rad)
            if sg > 0:
                zlo = dnf(z[0] - ar)
                if zlo <= 0:
                    return None
                quad = upf(quad + upf(upf(ar * ar) / zlo))
            lz = ilog(z)
            v = imul(z, lz)
            Hc = iadd(Hc, v) if sg > 0 else isub(Hc, v)
            l1 = iadd(lz, (1.0, 1.0))
            for k in range(4):
                u = imul(rows[i][k], l1)
                gr[k] = iadd(gr[k], u) if sg > 0 else isub(gr[k], u)
    for i in range(5):                                  # - sum_i (z'_i - z_i) ln q_i, z' - z = (R' - R) eta
        dR = [isub(RP[i][k], R[i][k]) for k in range(4)]
        Hc = isub(Hc, imul(dot(dR, c), LQ[i]))
        for k in range(4):
            gr[k] = isub(gr[k], imul(dR[k], LQ[i]))
    ub = Hc[1]; sc = []
    for k in range(4):                                  # sup over d_k in [lo_k - c_k, hi_k - c_k] of g_k d_k
        dl, dh = dnf(box[k][0] - c[k][0]), upf(box[k][1] - c[k][0])
        t = max(upf(gr[k][0] * dh), upf(gr[k][1] * dh), upf(gr[k][0] * dl), upf(gr[k][1] * dl))
        sc.append(abs(t))
        ub = upf(ub + t)
    return upf(ub + upf(quad / 2)), sc


def f_enc(zlo, zhi, q, lq, want):
    """want='max': upper bound of f(z) = z ln(z/q) on [zlo, zhi] (convex: max at an end);
       want='min': lower bound (decreasing on [0, q/e], increasing after; f(0) = 0)."""
    def fu(z):
        if z <= 0.0:
            return (0.0, 0.0)
        return imul((z, z), isub(ilog((z, z)), lq))
    if want == 'max':
        return max(fu(zlo)[1], fu(zhi)[1])
    qe = imul(q, EINV)
    if zhi <= qe[0]:
        return fu(zhi)[0]
    if zlo >= qe[1]:
        return fu(zlo)[0]
    return dnf(-qe[1])


def ival(S, box):
    R, RP, QF, LQ = S["R"], S["RP"], S["QF"], S["LQ"]
    ub = 0.0
    for i in range(5):
        zp = iadd(QF[i], dot(RP[i], box)); z = iadd(QF[i], dot(R[i], box))
        ub = upf(ub + f_enc(max(zp[0], 0.0), zp[1], QF[i], LQ[i], 'max'))
        ub = upf(ub - f_enc(max(z[0], 0.0), z[1], QF[i], LQ[i], 'min'))
    return ub


def in_local(S, box):
    """Box inside {max_k |w_k/pi_k - 1| <= 3/100}: |eta_k| <= (3/100) pi_k (k = 1..4) and
    |w_0 - pi_0| = |sum eta| <= sum_k max|eta_k| <= (3/100) pi_0, all with rigorous rounding."""
    PIF = S["PIF"]
    rl = float(R_LOC)                                   # 0.03 as a float; use a float below 3/100
    rl = rl if Fr(rl) <= R_LOC else dnf(rl)
    s = 0.0
    for k in range(4):
        lim = dnf(rl * PIF[k + 1][0])
        if not (-lim <= box[k][0] and box[k][1] <= lim):
            return False
        s = upf(s + max(abs(box[k][0]), abs(box[k][1])))
    return s <= dnf(rl * PIF[0][0])


def run_bb(S, root, maxboxes, local=False, report=0):
    PIF = S["PIF"]
    st = {"boxes": 0, "outside": 0, "ival": 0, "taylor": 0, "local": 0}
    stack = [root]
    t0 = time.time()
    while stack:
        box = stack.pop()
        st["boxes"] += 1
        assert st["boxes"] < maxboxes, "branch-and-bound did not finish"
        if report and st["boxes"] % report == 0:
            print(f"    ... {st} {time.time() - t0:.0f} s, stack {len(stack)}", flush=True)
        lo_sum = 0.0
        for b in box:
            lo_sum = dnf(lo_sum + b[0])
        if lo_sum > PIF[0][1]:                          # w_0 = pi_0 - sum eta < 0 on the whole box
            st["outside"] += 1
            continue
        if local and in_local(S, box):                  # Q173 [3]
            st["local"] += 1
            continue
        if ival(S, box) < 0:
            st["ival"] += 1
            continue
        r = taylor(S, box)
        if r is not None and r[0] < 0:
            st["taylor"] += 1
            continue
        if r is None:
            k = max(range(4), key=lambda j: box[j][1] - box[j][0])
        else:
            k = max(range(4), key=lambda j: r[1][j] + 1e-3 * (box[j][1] - box[j][0]))
        assert box[k][1] - box[k][0] > 1e-9, f"stalled at {box}"
        mid = (box[k][0] + box[k][1]) / 2
        b1, b2 = list(box), list(box)
        b1[k], b2[k] = (box[k][0], mid), (mid, box[k][1])
        stack.append(b1)
        stack.append(b2)
    return st


def strip_root(S, delta):
    """eta-box containing every invariant start with 0 <= w_4 <= delta (w_k in [0, 1])."""
    PIF = S["PIF"]
    dl = float(delta)
    assert Fr(dl) == delta                               # 1/256 is an exact float
    box = [(dnf(-PIF[k + 1][1]), upf(1 - PIF[k + 1][0])) for k in range(3)]
    return box + [(dnf(-PIF[4][1]), upf(dl - PIF[4][0]))]


def rest_root(S, a, b):
    """eta-box containing every invariant start with a <= w_4 <= b (a, b dyadic, exact floats)."""
    PIF = S["PIF"]
    fa, fb = float(a), float(b)
    assert Fr(fa) == a and Fr(fb) == b and 0 <= a < b <= 1
    box = [(dnf(-PIF[k + 1][1]), upf(1 - PIF[k + 1][0])) for k in range(3)]
    return box + [(dnf(fa - PIF[4][1]), upf(fb - PIF[4][0]))]


if not REST:
    # [1] strip theorem
    t0 = time.time()
    S = setup(BETA)
    root = strip_root(S, DELTA)
    st = run_bb(S, root, 1_500_000)
    print(f"[1] THEOREM (beta = {BETA}, every orbit-invariant start with 0 <= w_barrier <= {DELTA}): "
          f"Dt(Tw) < Dt(w). Boxes {st} in {time.time() - t0:.0f} s")
    # [2] negative control
    t0 = time.time()
    S2 = setup(Fr(-227, 250))
    try:
        st = run_bb(S2, strip_root(S2, DELTA), 150_000)
        raise SystemExit("NEGATIVE CONTROL FAILED: the strip B&B certified beta = -227/250, "
                         "where Q168 D proves a rise at a start with w_4 = 0")
    except AssertionError as e:
        print(f"[2] NEGATIVE CONTROL: at beta = -227/250 (Q168 D rise, w_4 = 0) the strip B&B does not "
              f"certify ({str(e)[:40]}...), as it must ({time.time() - t0:.0f} s)")
    print(f"ALL CHECKS PASSED: Q175 strip ({time.time() - T_START:.0f} s)")
else:
    # [3] the rest w_4 in [A, B] (A >= DELTA), with the Q173 [3] local cube
    i = sys.argv.index("--rest")
    A, B = Fr(sys.argv[i + 1]), Fr(sys.argv[i + 2])
    assert DELTA <= A < B <= 1
    t0 = time.time()
    S = setup(BETA)
    st = run_bb(S, rest_root(S, A, B), 400_000_000, local=True, report=1_000_000)
    print(f"[3] THEOREM (beta = {BETA}, every orbit-invariant start w != pi_beta with {A} <= w_barrier <= {B}): "
          f"Dt(Tw) < Dt(w). Boxes {st} in {time.time() - t0:.0f} s")
    print(f"[3] Jobs [1/256, 1/8] and [1/8, 1] both passing, with the gating check [1] (0 <= w_barrier <= {DELTA}), "
          "give: at beta = -9/10 the P/8 KL law Dt(Tw) < Dt(w) on every orbit-invariant start w != pi_beta (Q171)")
    print(f"ALL CHECKS PASSED: Q175 rest ({time.time() - T_START:.0f} s)")
