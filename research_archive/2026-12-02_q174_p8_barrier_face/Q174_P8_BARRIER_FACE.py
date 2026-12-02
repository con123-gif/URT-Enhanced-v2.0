#!/usr/bin/env python3
r"""Q174 [derive] (Gate E), declared P/8 level-resolved hidden readout, orbit-invariant starts, on the
BARRIER FACE w_4 = 0 (w_barrier = 0), where the Q168 D rise point and the float worst start lie:

  for beta = -9/10 and beta = -1/2, Dt(Tw) < Dt(w) for EVERY orbit-invariant start with w_barrier = 0.

Objects (all original; nothing new declared): the exact 5-orbit lumped Q124a heat bath (dt = 1/13),
pi_beta, the Q167 readout L at the declared p0 = 1/2, q = L pi_beta, all as interval enclosures from
the Q168 namespace (Q168 is executed unmodified first; it executes Q167, Q166, Q165).
Notation: z = L w, z' = L T w, Dt(w) = KL(z || q), H(w) = Dt(Tw) - Dt(w).

Face chart: xi = (w1, w2, w3) in [0,1]^3, w0 = 1 - sum xi, w4 = 0. The face misses pi_beta (pi_4 > 0),
so H < 0 is needed with no local region. Box tests (all outward-rounded floats, logs from the Q168
Fraction-atanh table; libm never trusted):
  (ival)   H <= sum_i max_box f(z'_i) - sum_i min_box f(z_i), f(z) = z ln(z/q_i): f convex, f(0) = 0,
           decreasing on [0, q/e], increasing after (1/e enclosed by a Fraction series).
  (taylor) at an expansion point c in the box with z(c), z'(c) > 0:
           -Dt is concave, so -Dt(w) <= -Dt(c) - grad Dt(c).(w - c)   (tangent plane, exact);
           Dt(T.) has Hessian sum_i (r'_i.d)^2 / z'_i <= sum_i (|r'_i| rad)^2 / min_box z'_i.
           Hence H(w) <= H(c) + sup_box grad H(c).(w - c) + (1/2) sum_i (|r'_i| rad)^2 / min_box z'_i.
           H(c) and grad H(c) are evaluated as sum z' ln z' - sum z ln z - sum (z'_i - z_i) ln q_i, so the
           q-interval enters only multiplied by z' - z = L(T - I)w (small): this reduces the q-interval dependency (beta-slabs were tried and failed; see the .md).
  (out)    the box has w0 < 0 everywhere.
What the certificate proves (see Q174_P8_BARRIER_FACE.md):
  [1] THEOREM: beta = -9/10, every invariant start with w_4 = 0: Dt(Tw) < Dt(w).
  [2] THEOREM: beta = -1/2, same statement.
  [3] NEGATIVE CONTROL: at beta = -227/250 (Q168 D: rise point on this face) the same B&B must NOT
      certify (it stalls). So the tests are not vacuous.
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
T_START = time.time()
_argv = sys.argv
sys.argv = [_argv[0]]
with contextlib.redirect_stdout(io.StringIO()):
    h8 = runpy.run_path(str(Q168), run_name="q168_import")      # raises on any Q168..Q165 failure
sys.argv = _argv
print(f"[0] Q168 (runs Q167, Q166, Q165) executed unmodified; all assertions passed ({time.time() - T_START:.0f} s)")

Iv, I0, I1, objects, L_IV = h8["Iv"], h8["I0"], h8["I1"], h8["objects"], h8["L_IV"]
ilog, f2iv = h8["ilog"], h8["f2iv"]
iadd, isub, imul, idiv, dnf, upf = h8["iadd"], h8["isub"], h8["imul"], h8["idiv"], h8["dnf"], h8["upf"]
S5, exp_iv, N, LEV, size, DT = h8["S5"], h8["exp_iv"], h8["N"], h8["LEV"], h8["size"], h8["DT"]
assert DT == Fr(1, 13) and LEV == [0, 1, 1, 2, 2] and list(size) == [60, 120, 120, 24, 120]

# 1/e enclosure check (Fraction series with alternating tail bound)
_e = sum((Fr((-1) ** n) / Fr(__import__("math").factorial(n)) for n in range(30)), Fr(0))
_t = Fr(1, __import__("math").factorial(30))
assert Fr(0.36787944117144228) <= _e - _t and _e + _t <= Fr(0.36787944117144245)


def tup(v):
    return f2iv(v.lo, v.hi)


def face_setup(b1, b2):
    assert b1 == b2                                     # points only (beta-slabs: see the .md, dead ends)
    T, PI, LT, q = objects(Fr(b1))
    A  = [tup(L_IV[i][0]) for i in range(5)]
    R  = [[tup(L_IV[i][k] - L_IV[i][0]) for k in (1, 2, 3)] for i in range(5)]
    AP = [tup(LT[i][0]) for i in range(5)]
    RP = [[tup(LT[i][k] - LT[i][0]) for k in (1, 2, 3)] for i in range(5)]
    QF = [tup(v) for v in q]
    return dict(A=A, R=R, AP=AP, RP=RP, QF=QF, LQ=[ilog(v) for v in QF])


def dot3(row, c):
    v = (0.0, 0.0)
    for k in range(3):
        v = iadd(v, imul(row[k], c[k]))
    return v

def absrad3(row, rad):
    s = 0.0
    for k in range(3):
        s = upf(s + upf(max(abs(row[k][0]), abs(row[k][1])) * rad[k]))
    return s

def face_taylor(S, box):
    """Upper bound of H = Dt(Tw) - Dt(w) on the face box (w4 = 0, xi = (w1, w2, w3), w0 = 1 - sum xi):
    concavity of -Dt (tangent plane at the centre) plus 2nd-order Taylor of Dt(T.) with
    Hessian sum_i (r'_i.d)^2 / z'_i <= sum_i (|r'_i| rad)^2 / min_box z'_i. None if not applicable."""
    A, R, AP, RP, QF, LQ = S["A"], S["R"], S["AP"], S["RP"], S["QF"], S["LQ"]
    c = [(b[0] + b[1]) / 2 for b in box]
    sc_ = c[0] + c[1] + c[2]
    if sc_ >= 1.0:                                      # expansion point: pull the centre into w0 > 0
        lo_s = box[0][0] + box[1][0] + box[2][0]
        if lo_s >= 1.0: return None
        lam = (1.0 - lo_s) / (sc_ - lo_s) / 2
        c = [b[0] + lam * (c[k] - b[0]) for k, b in enumerate(box)]
    c = [(v, v) for v in c]                             # exact float point; all bounds below are outward
    rad = [upf(max(b[1] - c[k][0], c[k][0] - b[0])) for k, b in enumerate(box)]
    Hc = (0.0, 0.0); gr = [(0.0, 0.0)] * 3; quad = 0.0
    for A_, rows, sg in ((AP, RP, 1), (A, R, -1)):
        for i in range(5):
            z = iadd(A_[i], dot3(rows[i], c))
            if z[0] <= 0:
                return None
            ar = absrad3(rows[i], rad)
            if sg > 0:
                zlo = dnf(z[0] - ar)
                if zlo <= 0: return None
                quad = upf(quad + upf(upf(ar * ar) / zlo))
            lz = ilog(z)                                # q enters only through -(z'_i - z_i) ln q_i below
            v = imul(z, lz)
            Hc = iadd(Hc, v) if sg > 0 else isub(Hc, v)
            l1 = iadd(lz, (1.0, 1.0))
            for k in range(3):
                u = imul(rows[i][k], l1)
                gr[k] = iadd(gr[k], u) if sg > 0 else isub(gr[k], u)
    for i in range(5):                                  # - sum_i (z'_i - z_i) ln q_i and its gradient
        dA = isub(AP[i], A[i])
        dR = [isub(RP[i][k], R[i][k]) for k in range(3)]
        Hc = isub(Hc, imul(iadd(dA, dot3(dR, c)), LQ[i]))
        for k in range(3):
            gr[k] = isub(gr[k], imul(dR[k], LQ[i]))
    ub = Hc[1]; sc = []
    for k in range(3):                                  # sup over d_k in [lo_k - c_k, hi_k - c_k] of g_k d_k
        dl, dh = dnf(box[k][0] - c[k][0]), upf(box[k][1] - c[k][0])
        t = max(upf(gr[k][0] * dh), upf(gr[k][1] * dh), upf(gr[k][0] * dl), upf(gr[k][1] * dl)); sc.append(abs(t))
        ub = upf(ub + t)
    return upf(ub + upf(quad / 2)), sc

EINV = (0.36787944117144228, 0.36787944117144245)       # encloses 1/e (checked below against a Fraction series)

def f_enc(zlo, zhi, q, lq, want):
    """want='max': upper bound of f(z) = z ln(z/q) on [zlo, zhi] (convex: max at an end);
       want='min': lower bound (decreasing on [0, q/e], increasing after; f(0) = 0)."""
    def fu(z):                                           # enclosure of f at a float z >= 0
        if z <= 0.0: return (0.0, 0.0)
        return imul((z, z), isub(ilog((z, z)), lq))
    if want == 'max':
        return max(fu(zlo)[1], fu(zhi)[1])
    qe = imul(q, EINV)
    if zhi <= qe[0]: return fu(zhi)[0]
    if zlo >= qe[1]: return fu(zlo)[0]
    return dnf(-qe[1])                                   # global minimum -q/e

def face_ival(S, box):
    A, R, AP, RP, QF, LQ = S["A"], S["R"], S["AP"], S["RP"], S["QF"], S["LQ"]
    ub = 0.0
    for i in range(5):
        zp = iadd(AP[i], dot3(RP[i], box)); z = iadd(A[i], dot3(R[i], box))
        ub = upf(ub + f_enc(max(zp[0], 0.0), zp[1], QF[i], LQ[i], 'max'))
        ub = upf(ub - f_enc(max(z[0], 0.0), z[1], QF[i], LQ[i], 'min'))
    return ub

def face_bb(S, maxboxes, root=None):
    root = root or [(0.0, 1.0)] * 3
    st = {"boxes": 0, "taylor": 0, "ival": 0, "outside": 0}
    stack = [root]
    while stack:
        box = stack.pop()
        st["boxes"] += 1
        assert st["boxes"] < maxboxes, "face branch-and-bound did not finish"
        if dnf(dnf(box[0][0] + box[1][0]) + box[2][0]) > 1.0:   # w0 < 0 on the whole box
            st["outside"] += 1; continue
        if face_ival(S, box) < 0:
            st["ival"] += 1; continue
        r = face_taylor(S, box)
        if r is not None and r[0] < 0:
            st["taylor"] += 1; continue
        k = max(range(3), key=lambda j: box[j][1] - box[j][0]) if r is None else max(range(3), key=lambda j: r[1][j] + 1e-3*(box[j][1]-box[j][0]))
        assert box[k][1] - box[k][0] > 1e-9, f"stalled at {box}"
        mid = (box[k][0] + box[k][1]) / 2
        b1, b2 = list(box), list(box)
        b1[k], b2[k] = (box[k][0], mid), (mid, box[k][1])
        stack.append(b1); stack.append(b2)
    return st


# [1], [2] points
for k_, bt in ((1, Fr(-9, 10)), (2, Fr(-1, 2))):
    t0 = time.time()
    st = face_bb(face_setup(bt, bt), 2_000_000)
    print(f"[{k_}] THEOREM (beta = {bt}, every orbit-invariant start with w_barrier = w_4 = 0): Dt(Tw) < Dt(w). "
          f"Boxes {st} in {time.time() - t0:.0f} s")

# [3] negative control at the Q168 D rise
t0 = time.time()
try:
    st = face_bb(face_setup(Fr(-227, 250), Fr(-227, 250)), 300_000)
    raise SystemExit("NEGATIVE CONTROL FAILED: the face B&B certified beta = -227/250, where Q168 D proves a rise")
except AssertionError as e:
    print(f"[3] NEGATIVE CONTROL: at beta = -227/250 (Q168 D rise on this face) the B&B does not certify "
          f"({str(e)[:40]}...), as it must ({time.time() - t0:.0f} s)")

print(f"ALL CHECKS PASSED: Q174 ({time.time() - T_START:.0f} s)")
