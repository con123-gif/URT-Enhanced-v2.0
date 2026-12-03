#!/usr/bin/env python3
r"""Q177 [derive] (Gate E; the beta-slab programme on [-9/10, -1/4]), declared P/8 level-resolved hidden
readout, orbit-invariant starts, BARRIER FACE w_4 = 0.  Notation of Q167/Q168: z = L w, z' = L T w,
q = L pi_beta, Dt(w) = KL(z || q), H(w, beta) = Dt(Tw) - Dt(w).  Orbit order (ground, E1b, E1a, h0, barrier),
levels l = (0, 1, 1, 2, 2), g1 = sqrt5 - 1, x = e^{-beta g1}, u = x/(1+x).

Tilt chart (Q176 [1b]): for a base beta0 and y = e^{-(beta - beta0) g1},
    w(s, beta)_c = s_c y^{l_c} / sum_k s_k y^{l_k},      G(s, beta) = H(w(s, beta), beta).
For each beta, s -> w(s, beta) is a bijection of the simplex fixing every face (in particular w_4 = 0),
so G < 0 on face x slab  <=>  H < 0 on face x slab.

LEMMA (beta-derivative, exact; derivation in Q177_TILT_SLAB.md).  For every s in the face,
    dG/dbeta = g1 (m' - m) + g1 sum_i (lam_i - m) f_i(z_i) + sum_i rho'_i f_i(z'_i),
with f_i(z) = z ln(z/q_i), lam = (0, 1, 1, 2, 2) the level of readout row i (each row of L mixes only
orbits of one level), m = <l>_w, m' = <l>_{Tw}, and rho'_i = (L dw')_i / z'_i, dw' = T v + T_beta w,
v_c = -g1 w_c (l_c - m), T_beta = -g1 u(1-u) T1 (Q176 [1]).  A priori |rho'_i| <= 3 g1, because
|T v| <= 2 g1 T w and |u(1-u) T1| <= T entrywise (asserted on the slab below).  The support of Tw does
not depend on beta, so G(s, .) is C^1 on the slab for every s and the mean-value theorem applies:
    G(s, beta) <= H(s, beta0) + (beta - beta0) * max(0, sup_{box x slab} dG/dbeta).

What the certificate proves (see Q177_TILT_SLAB.md):
  [1] LEMMA check: the derivative formula agrees with a centred difference of G at three float
      starts (float consistency only; the formula itself is derived in the .md).
  [2] THEOREM (face slab): for EVERY real beta in [-9/10, -9/10 + 1/256] and every orbit-invariant
      start with w_barrier = 0: Dt(Tw) < Dt(w).  Branch-and-bound over s-boxes; H(s, beta0) bounded by
      the Q174 ival / taylor tests (re-implemented verbatim below), sup dG/dbeta by outward interval
      arithmetic over box x slab (beta, u, x, q, y all as intervals).
  [3] NEGATIVE CONTROL: the slab [-227/250, -227/250 + 1/256] (contains the Q168 D rise point) must NOT
      certify.
Objects: all original (Q168 executed unmodified first; it executes Q167, Q166, Q165).  Nothing new
declared, nothing fitted.  Exit non-zero on any failure.
Usage: Q177_TILT_SLAB.py                      (gating: [1], [2], [3])
       Q177_TILT_SLAB.py --face A B W         (cover [A, B] by face slabs of width W, bisected on failure)
"""
import contextlib
import io
import math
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
print(f"[0] Q168 (runs Q167, Q166, Q165) executed unmodified; all assertions passed "
      f"({time.time() - T_START:.0f} s)", flush=True)

Iv, I0, I1, objects, L_IV = h8["Iv"], h8["I0"], h8["I1"], h8["objects"], h8["L_IV"]
ilog, f2iv = h8["ilog"], h8["f2iv"]
iadd, isub, imul, idiv, dnf, upf = h8["iadd"], h8["isub"], h8["imul"], h8["idiv"], h8["dnf"], h8["upf"]
S5, exp_iv, N, LEV, size, DT = h8["S5"], h8["exp_iv"], h8["N"], h8["LEV"], h8["size"], h8["DT"]
assert DT == Fr(1, 13) and LEV == [0, 1, 1, 2, 2] and list(size) == [60, 120, 120, 24, 120]
LAM = [0, 1, 1, 2, 2]                                   # level of readout row i
for i in range(5):                                      # each row of L mixes only one level
    for c in range(5):
        if not (L_IV[i][c].lo == 0 and L_IV[i][c].hi == 0):
            assert LEV[c] == LAM[i], (i, c)
for c in range(5):                                      # L column-stochastic, nonnegative
    s_ = sum((L_IV[i][c] for i in range(5)), I0)
    assert s_.lo <= 1 <= s_.hi and all(L_IV[i][c].lo >= 0 for i in range(5))

EINV = (0.36787944117144228, 0.36787944117144245)       # encloses 1/e (Fraction series check)
_e = sum((Fr((-1) ** n) / Fr(math.factorial(n)) for n in range(30)), Fr(0))
_t = Fr(1, math.factorial(30))
assert Fr(EINV[0]) <= _e - _t and _e + _t <= Fr(EINV[1])


def tup(v):
    return f2iv(v.lo, v.hi)


def hull(a, b):
    return (min(a[0], b[0]), max(a[1], b[1]))


G1 = tup(S5 - 1)

# ----------------------------------------------------------------------------------------------
# T = T0 + u T1 (Q176 [1], rebuilt here from the same N, LEV, DT)
# ----------------------------------------------------------------------------------------------
T0 = [[Fr(0)] * 5 for _ in range(5)]
T1 = [[Fr(0)] * 5 for _ in range(5)]
for c in range(5):
    for c2 in range(5):
        if c2 != c and N[c][c2] and LEV[c2] != LEV[c]:
            r = DT * N[c][c2]
            if LEV[c2] < LEV[c]:
                T0[c2][c] += r; T1[c2][c] -= r
            else:
                T1[c2][c] += r
    T0[c][c] = 1 - sum(T0[k][c] for k in range(5) if k != c)
    T1[c][c] = -sum(T1[k][c] for k in range(5) if k != c)
for c in range(5):
    assert sum(T0[k][c] for k in range(5)) == 1 and sum(T1[k][c] for k in range(5)) == 0
    assert all(T0[k][c] >= 0 and T0[k][c] + T1[k][c] >= 0 for k in range(5))
T0F = [[f2iv(v) for v in row] for row in T0]
T1F = [[f2iv(v) for v in row] for row in T1]


def xval(beta):
    Y = exp_iv(Iv(abs(beta)) * (S5 - 1))
    return Y.inv() if beta > 0 else Y


# ----------------------------------------------------------------------------------------------
# Q174 point tests on the face at the base point (re-implemented verbatim from Q174_P8_BARRIER_FACE.py)
# ----------------------------------------------------------------------------------------------
def face_setup(b):
    T, PI, LT, q = objects(Fr(b))
    A = [tup(L_IV[i][0]) for i in range(5)]
    R = [[tup(L_IV[i][k] - L_IV[i][0]) for k in (1, 2, 3)] for i in range(5)]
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
    A, R, AP, RP, LQ = S["A"], S["R"], S["AP"], S["RP"], S["LQ"]
    c = [(b[0] + b[1]) / 2 for b in box]
    sc_ = c[0] + c[1] + c[2]
    if sc_ >= 1.0:
        lo_s = box[0][0] + box[1][0] + box[2][0]
        if lo_s >= 1.0: return None
        lam = (1.0 - lo_s) / (sc_ - lo_s) / 2
        c = [b[0] + lam * (c[k] - b[0]) for k, b in enumerate(box)]
    c = [(v, v) for v in c]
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
            lz = ilog(z)
            v = imul(z, lz)
            Hc = iadd(Hc, v) if sg > 0 else isub(Hc, v)
            l1 = iadd(lz, (1.0, 1.0))
            for k in range(3):
                u = imul(rows[i][k], l1)
                gr[k] = iadd(gr[k], u) if sg > 0 else isub(gr[k], u)
    for i in range(5):
        dA = isub(AP[i], A[i])
        dR = [isub(RP[i][k], R[i][k]) for k in range(3)]
        Hc = isub(Hc, imul(iadd(dA, dot3(dR, c)), LQ[i]))
        for k in range(3):
            gr[k] = isub(gr[k], imul(dR[k], LQ[i]))
    ub = Hc[1]; sc = []
    for k in range(3):
        dl, dh = dnf(box[k][0] - c[k][0]), upf(box[k][1] - c[k][0])
        t = max(upf(gr[k][0] * dh), upf(gr[k][1] * dh), upf(gr[k][0] * dl), upf(gr[k][1] * dl)); sc.append(abs(t))
        ub = upf(ub + t)
    return upf(ub + upf(quad / 2)), sc


def fu(z, lq):                                          # enclosure of f(z) = z ln(z/q) at a float z >= 0
    if z <= 0.0: return (0.0, 0.0)
    return imul((z, z), isub(ilog((z, z)), lq))


def f_rng(zlo, zhi, q, lq):
    """(lower, upper) bound of f(z) = z ln(z/q) on [zlo, zhi], zlo >= 0: convex, f(0) = 0, decreasing on
    [0, q/e], increasing after (Q174)."""
    zlo = max(zlo, 0.0)
    hi = max(fu(zlo, lq)[1], fu(zhi, lq)[1])
    qe = imul(q, EINV)
    if zhi <= qe[0]: lo = fu(zhi, lq)[0]
    elif zlo >= qe[1]: lo = fu(zlo, lq)[0]
    else: lo = dnf(-qe[1])
    return (lo, hi)


def face_ival(S, box):
    A, R, AP, RP, QF, LQ = S["A"], S["R"], S["AP"], S["RP"], S["QF"], S["LQ"]
    ub = 0.0
    for i in range(5):
        zp = iadd(AP[i], dot3(RP[i], box)); z = iadd(A[i], dot3(R[i], box))
        ub = upf(ub + f_rng(zp[0], zp[1], QF[i], LQ[i])[1])
        ub = upf(ub - f_rng(z[0], z[1], QF[i], LQ[i])[0])
    return ub


# ----------------------------------------------------------------------------------------------
# slab objects (intervals over beta in [b0, b0 + h], b0 < b0 + h <= 0)
# ----------------------------------------------------------------------------------------------
def slab_setup(b0, h):
    b0, h = Fr(b0), Fr(h)
    b1 = b0 + h
    assert h >= 0 and b1 < 0
    xa, xb = xval(b0), xval(b1)                        # x = e^{-beta g1} decreasing in beta
    X = Iv(min(xa.lo, xb.lo), max(xa.hi, xb.hi))
    ua, ub_ = xa / (xa + 1), xb / (xb + 1)              # u increasing in x
    U = Iv(min(ua.lo, ub_.lo), max(ua.hi, ub_.hi))
    UU = U * (1 - U)
    UF, UUF = tup(U), tup(UU)
    assert UUF[0] > 0 and UUF[1] <= 0.25 + 1e-15 and 0 < UF[0] and UF[1] < 1
    T = [[iadd(T0F[i][j], imul(UF, T1F[i][j])) for j in range(5)] for i in range(5)]
    for i in range(5):                                  # |u(1-u) T1| <= T entrywise (a priori rho' bound)
        for j in range(5):
            if T1[i][j] == 0: continue
            a1 = max(abs(T1F[i][j][0]), abs(T1F[i][j][1]))
            assert upf(UUF[1] * a1) <= T[i][j][0], (i, j)
    num = [Iv(size[c]) * (X * X if LEV[c] == 2 else (X if LEV[c] == 1 else I1)) for c in range(5)]
    pi = []
    for c in range(5):
        others = sum((num[k] for k in range(5) if k != c), I0)
        pi.append((1 + others / num[c]).inv())
    QF = []
    for i in range(5):
        v = sum((L_IV[i][c] * pi[c] for c in range(5)), I0)
        QF.append(tup(v))
    Ymin = exp_iv(Iv(h) * (S5 - 1)).inv()               # y = e^{-(beta - b0) g1} in [Ymin, 1]
    LF = [[tup(v) for v in row] for row in L_IV]
    MPI = tup(pi[1] + pi[2] + 2 * (pi[3] + pi[4]))     # <l>_pi over the slab
    P = dict(T=T, U=UF, UU=UUF, QF=QF, LQ=[ilog(v) for v in QF], Y=(dnf(float(Ymin.lo)), 1.0), LF=LF,
             h=h, b0=b0, MPI=MPI)
    if h > 0:
        P["S0"] = face_setup(b0)
        P["P0"] = slab_setup(b0, 0)                     # point parameters at beta0
    return P


def matvec(M, v):
    out = []
    for i in range(5):
        s = (0.0, 0.0)
        for c in range(len(v)):
            s = iadd(s, imul(M[i][c], v[c]))
        out.append(s)
    return out


def dG_sup(P, box):
    """Upper bound of dG/dbeta over (s in box on the face) x (beta in the slab)."""
    s0 = (max(dnf(1.0 - upf(upf(box[0][1] + box[1][1]) + box[2][1])), 0.0),
          dnf(1.0 - dnf(dnf(box[0][0] + box[1][0]) + box[2][0])))
    s = [s0, box[0], box[1], box[2]]
    Y = P["Y"]; Y2 = imul(Y, Y)
    num = [s[0], imul(s[1], Y), imul(s[2], Y), imul(s[3], Y2)]
    den = (0.0, 0.0)
    for v in num: den = iadd(den, v)
    if den[0] <= 0: return math.inf
    w = []
    for c in range(4):
        oth = (0.0, 0.0)                                # w_c = num_c / (num_c + others), monotone form
        for k in range(4):
            if k != c: oth = iadd(oth, num[k])
        lo = num[c][0] / (num[c][0] + oth[1]) if num[c][0] > 0 else 0.0
        hi = num[c][1] / (num[c][1] + oth[0]) if num[c][1] > 0 else 0.0
        w.append((max(dnf(lo), 0.0), min(upf(hi), 1.0)))
    w.append((0.0, 0.0))
    # m = <l>_w = 1 - w0 + w3 on the face (w0 + w1 + w2 + w3 = 1); one interval occurrence each
    m = (max(dnf(dnf(1.0 - w[0][1]) + w[3][0]), 0.0), min(upf(upf(1.0 - w[0][0]) + w[3][1]), 2.0))
    T, LF, QF, LQ, UU = P["T"], P["LF"], P["QF"], P["LQ"], P["UU"]
    Tw = matvec(T, w)
    Tw = [(max(v[0], 0.0), v[1]) for v in Tw]
    mp = (0.0, 0.0)
    for c in range(5):
        mp = iadd(mp, imul((float(LEV[c]),) * 2, Tw[c]))
    z = matvec(LF, w); zp = matvec(LF, Tw)
    z = [(max(v[0], 0.0), v[1]) for v in z]; zp = [(max(v[0], 0.0), v[1]) for v in zp]
    v_ = [imul(imul((-G1[1], -G1[0]), w[c]), isub((float(LEV[c]),) * 2, m)) for c in range(5)]
    T1w = matvec(T1F, w)
    dw = [iadd(matvec(T, v_)[c], imul(imul((-G1[1], -G1[0]), UU), T1w[c])) for c in range(5)]
    Ldw = matvec(LF, dw)
    tot = imul(G1, isub(mp, m))
    R3 = upf(3 * G1[1])
    for i in range(5):
        fz = f_rng(z[i][0], z[i][1], QF[i], LQ[i])
        tot = iadd(tot, imul(imul(G1, isub((float(LAM[i]),) * 2, m)), fz))
        rho = (-R3, R3)
        if zp[i][0] > 0:
            r_ = idiv(Ldw[i], zp[i])
            rho = (max(rho[0], r_[0]), min(rho[1], r_[1]))
        fzp = f_rng(zp[i][0], zp[i][1], QF[i], LQ[i])
        tot = iadd(tot, imul(rho, fzp))
    return tot[1]


# ----------------------------------------------------------------------------------------------
# centred form of dG/dbeta: interval forward-mode gradient in (s1, s2, s3, beta) over box x slab, value at
# (box centre, beta0):  D(s, beta) <= D(c, beta0) + sum_k sup|d_k D| r_k + h sup(d_beta D)^+  (mean value
# along the segment (c, beta0) -> (s, beta), which stays in box x slab).  Closed-form beta-derivatives:
#   dy/dbeta = -g1 y,  du/dbeta = -g1 u(1-u),  dT/dbeta = du/dbeta T1,  d ln q_i/dbeta = -g1 (lam_i - <l>_pi).
# Used only on boxes with every z_i, z'_i bounded away from 0 (then D is C^1 on box x slab).
# ----------------------------------------------------------------------------------------------
NV = 4
ZG = [(0.0, 0.0)] * NV


class AD:
    __slots__ = ("v", "g")

    def __init__(self, v, g=None):
        self.v, self.g = v, (g if g is not None else ZG)

    def __add__(a, b):
        return AD(iadd(a.v, b.v), [iadd(x, y) for x, y in zip(a.g, b.g)])

    def __sub__(a, b):
        return AD(isub(a.v, b.v), [isub(x, y) for x, y in zip(a.g, b.g)])

    def __mul__(a, b):
        return AD(imul(a.v, b.v), [iadd(imul(x, b.v), imul(a.v, y)) for x, y in zip(a.g, b.g)])

    def __truediv__(a, b):
        b2 = imul(b.v, b.v)
        return AD(idiv(a.v, b.v), [idiv(isub(imul(x, b.v), imul(a.v, y)), b2) for x, y in zip(a.g, b.g)])

    def log(a):
        return AD(ilog(a.v), [idiv(x, a.v) for x in a.g])


def K(v):
    return AD(v)


def KB(v, dv):                                          # parameter with a beta-derivative only
    return AD(v, [(0.0, 0.0)] * 3 + [dv])


G1N = (-G1[1], -G1[0])


def D_ad(P, s123, grad):
    """dG/dbeta as an AD value over s123 x slab(P); s123 = three intervals (point or box)."""
    one = K((1.0, 1.0))
    s1, s2, s3 = (AD(s123[k], [((1.0, 1.0) if (j == k and grad) else (0.0, 0.0)) for j in range(NV)])
                  for k in range(3))
    s0 = one - s1 - s2 - s3
    Y = KB(P["Y"], imul(G1N, P["Y"])) if grad else K(P["Y"])
    Y2 = Y * Y
    num = [s0, s1 * Y, s2 * Y, s3 * Y2]
    den = num[0] + num[1] + num[2] + num[3]
    if den.v[0] <= 0: return None
    w = [n / den for n in num] + [K((0.0, 0.0))]
    m = one - w[0] + w[3]
    LF, LQ = P["LF"], P["LQ"]
    U = KB(P["U"], imul(G1N, P["UU"])) if grad else K(P["U"])
    UU = U * (one - U)
    T = [[K(T0F[i][c]) + U * K(T1F[i][c]) for c in range(5)] for i in range(5)]
    Tw = []
    for i in range(5):
        acc = T[i][0] * w[0]
        for c in range(1, 4):
            acc = acc + T[i][c] * w[c]
        Tw.append(acc)                                  # w_4 = 0 on the face
    mp = Tw[1] + Tw[2] + K((2.0, 2.0)) * (Tw[3] + Tw[4])
    g1n = K(G1N)
    v_ = [g1n * w[c] * (K((float(LEV[c]),) * 2) - m) for c in range(4)]
    cU = g1n * UU
    dw = []
    for i in range(5):
        acc = T[i][0] * v_[0] + cU * K(T1F[i][0]) * w[0]
        for c in range(1, 4):
            acc = acc + T[i][c] * v_[c] + cU * K(T1F[i][c]) * w[c]
        dw.append(acc)
    tot = K(G1) * (mp - m)
    for i in range(5):
        cols = [c for c in range(5) if L_IV[i][c].hi != 0 or L_IV[i][c].lo != 0]
        z = K(LF[i][cols[0]]) * w[cols[0]]; zp = K(LF[i][cols[0]]) * Tw[cols[0]]; Ld = K(LF[i][cols[0]]) * dw[cols[0]]
        for c in cols[1:]:
            z = z + K(LF[i][c]) * w[c]; zp = zp + K(LF[i][c]) * Tw[c]; Ld = Ld + K(LF[i][c]) * dw[c]
        if z.v[0] <= 0 or zp.v[0] <= 0: return None
        lq = KB(LQ[i], imul(G1N, isub((float(LAM[i]),) * 2, P["MPI"]))) if grad else K(LQ[i])
        tot = tot + K(G1) * (K((float(LAM[i]),) * 2) - m) * z * (z.log() - lq)
        tot = tot + Ld * (zp.log() - lq)                 # rho'_i f(z'_i) = (L dw')_i ln(z'_i / q_i)
    return tot


def dG_centred(P, box):
    if box[0][0] + box[1][0] + box[2][0] >= 1.0 or min(b[0] for b in box) <= 0.0:
        return math.inf
    c = [(b[0] + b[1]) / 2 for b in box]
    if c[0] + c[1] + c[2] >= 1.0:
        return math.inf
    full = D_ad(P, box, True)
    if full is None: return math.inf
    pt = D_ad(P["P0"], [(v, v) for v in c], False)
    if pt is None: return math.inf
    ub = pt.v[1]
    for k in range(3):
        r = upf(max(box[k][1] - c[k], c[k] - box[k][0]))
        ub = upf(ub + upf(max(abs(full.g[k][0]), abs(full.g[k][1])) * r))
    ub = upf(ub + upf(upf(float(P["h"])) * max(full.g[3][1], 0.0)))
    return min(ub, full.v[1])


def slab_bb(P, maxboxes):
    S0, hF = P["S0"], upf(float(P["h"]))
    st = {"boxes": 0, "ival": 0, "taylor": 0, "outside": 0, "dneg": 0}
    stack = [[(0.0, 1.0)] * 3]
    while stack:
        box = stack.pop()
        st["boxes"] += 1
        assert st["boxes"] < maxboxes, "slab branch-and-bound did not finish"
        if dnf(dnf(box[0][0] + box[1][0]) + box[2][0]) > 1.0:
            st["outside"] += 1; continue
        a = face_ival(S0, box); kind = "ival"; r = None
        if a >= 0:
            r = face_taylor(S0, box)
            if r is not None and r[0] < 0:
                a, kind = r[0], "taylor"
        if a < 0:
            d = dG_sup(P, box)
            if d > 0 and upf(a + upf(hF * d)) >= 0:
                d = min(d, dG_centred(P, box))
            if d <= 0 or upf(a + upf(hF * d)) < 0:
                st[kind] += 1
                if d <= 0: st["dneg"] += 1
                continue
        k = max(range(3), key=lambda j: box[j][1] - box[j][0])
        assert box[k][1] - box[k][0] > 1e-9, f"stalled at {box}"
        mid = (box[k][0] + box[k][1]) / 2
        b1, b2 = list(box), list(box)
        b1[k], b2[k] = (box[k][0], mid), (mid, box[k][1])
        stack.append(b1); stack.append(b2)
    return st


# ----------------------------------------------------------------------------------------------
# [1] float consistency of the derivative formula
# ----------------------------------------------------------------------------------------------
def _float_check():
    g1 = 5 ** .5 - 1
    PV = float(h8["PV"].lo)
    Lm = [[1, 0, 0, 0, 0], [0, 1, 1 - PV, 0, 0], [0, 0, PV, 0, 0], [0, 0, 0, .5, .75], [0, 0, 0, .5, .25]]
    t0 = [[float(v) for v in r] for r in T0]; t1 = [[float(v) for v in r] for r in T1]
    mv = lambda M, v: [sum(M[i][c] * v[c] for c in range(5)) for i in range(5)]

    def parts(beta):
        x = math.exp(-beta * g1); u = x / (1 + x)
        T = [[t0[i][j] + u * t1[i][j] for j in range(5)] for i in range(5)]
        nm = [size[c] * x ** LEV[c] for c in range(5)]; pi = [v / sum(nm) for v in nm]
        return u, T, mv(Lm, pi)

    def H(w, beta):
        u, T, q = parts(beta)
        kl = lambda a: sum(a[i] * math.log(a[i] / q[i]) for i in range(5) if a[i] > 0)
        return kl(mv(Lm, mv(T, w))) - kl(mv(Lm, w))

    def tilt(s, beta, b0):
        y = math.exp(-(beta - b0) * g1); n_ = [s[c] * y ** LEV[c] for c in range(5)]
        return [v / sum(n_) for v in n_]

    def formula(w, beta):
        u, T, q = parts(beta)
        m = sum(LEV[c] * w[c] for c in range(5)); Tw = mv(T, w); mp = sum(LEV[c] * Tw[c] for c in range(5))
        z, zp = mv(Lm, w), mv(Lm, Tw)
        v = [-g1 * w[c] * (LEV[c] - m) for c in range(5)]
        T1w = mv(t1, w)
        dw = [mv(T, v)[c] - g1 * u * (1 - u) * T1w[c] for c in range(5)]
        Ldw = mv(Lm, dw)
        f = lambda a, i: a * math.log(a / q[i]) if a > 0 else 0.0
        return (g1 * (mp - m) + g1 * sum((LAM[i] - m) * f(z[i], i) for i in range(5))
                + sum((Ldw[i] / zp[i]) * f(zp[i], i) for i in range(5) if zp[i] > 0))

    worst = 0.0
    for s, b0 in (([0.2856, 0.23631, 0.08491, 0.65022 - 0.2856, 0.0], -0.9),
                  ([0.1, 0.3, 0.2, 0.25, 0.15], -0.6), ([0.4, 0.0, 0.35, 0.25, 0.0], -0.3)):
        tot = sum(s); s = [v / tot for v in s]
        for bb in (b0, b0 + 0.003):
            e = 1e-6
            fd = (H(tilt(s, bb + e, b0), bb + e) - H(tilt(s, bb - e, b0), bb - e)) / (2 * e)
            fo = formula(tilt(s, bb, b0), bb)
            worst = max(worst, abs(fd - fo))
    assert worst < 1e-7, worst
    return worst


if __name__ == "__main__" or __name__ == "q177_import":
    wst = _float_check()
    print(f"[1] LEMMA check (float): dG/dbeta formula = centred difference of G to {wst:.1e} at 6 (s, beta)")

    FACE = "--face" in sys.argv
    if FACE:
        i_ = sys.argv.index("--face")
        A_, B_, W_ = (Fr(v) for v in sys.argv[i_ + 1:i_ + 4])
        # adaptive: start at W/16; after a certified slab that took < 150k boxes try 2W (capped at the given
        # W); on failure (400k boxes or a stall) halve, down to 2^-14
        cur, wcur, wmin, done, bad = A_, W_ / 16, Fr(1, 2 ** 14), [], []
        while cur < B_:
            b_ = min(cur + wcur, B_)
            t0 = time.time()
            try:
                st = slab_bb(slab_setup(cur, b_ - cur), 400_000)
                done.append((cur, b_))
                print(f"  slab [{cur}, {b_}] certified: {st} ({time.time() - t0:.0f} s)", flush=True)
                cur, wcur = b_, (min(2 * wcur, W_) if st["boxes"] < 150_000 else wcur)
            except AssertionError as e:
                print(f"  slab [{cur}, {b_}] not certified ({str(e)[:50]}); halving", flush=True)
                if b_ - cur <= wmin:
                    bad.append((cur, b_)); cur = b_
                else:
                    wcur = (b_ - cur) / 2
        assert not bad, f"uncovered slabs: {bad}"
        print(f"THEOREM (face cover): for every real beta in [{A_}, {B_}] and every orbit-invariant start with "
              f"w_barrier = 0, Dt(Tw) < Dt(w) ({len(done)} slabs, {time.time() - T_START:.0f} s)")
        sys.exit(0)

    t0 = time.time()
    B0, HW = Fr(-9, 10), Fr(1, 256)
    st = slab_bb(slab_setup(B0, HW), 4_000_000)
    print(f"[2] THEOREM (face slab): for every real beta in [{B0}, {B0 + HW}] and every orbit-invariant start "
          f"with w_barrier = 0, Dt(Tw) < Dt(w). Boxes {st} in {time.time() - t0:.0f} s", flush=True)

    t0 = time.time()
    try:
        st = slab_bb(slab_setup(Fr(-227, 250), HW), 300_000)
        raise SystemExit("NEGATIVE CONTROL FAILED: certified a slab containing the Q168 D rise at -227/250")
    except AssertionError as e:
        print(f"[3] NEGATIVE CONTROL: the slab [-227/250, -227/250 + 1/256] (contains the Q168 D rise) does not "
              f"certify ({str(e)[:40]}...), as it must ({time.time() - t0:.0f} s)")
    print(f"ALL CHECKS PASSED: Q177 ({time.time() - T_START:.0f} s)")
