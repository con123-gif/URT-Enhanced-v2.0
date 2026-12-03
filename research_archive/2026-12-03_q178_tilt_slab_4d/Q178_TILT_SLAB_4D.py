#!/usr/bin/env python3
r"""Q178 [derive] (Gate E; the beta-slab programme on [-9/10, -1/4]), declared P/8 level-resolved hidden
readout, orbit-invariant starts, FULL 4-D simplex near the barrier face.  Notation of Q167/Q168/Q177:
z = L w, z' = L T w, q = L pi_beta, Dt(w) = KL(z || q), H(w, beta) = Dt(Tw) - Dt(w).  Orbit order
(ground, E1b, E1a, h0, barrier), levels l = (0, 1, 1, 2, 2), g1 = sqrt5 - 1, x = e^{-beta g1}.

This lifts the Q177 tilt-chart mean-value beta-slab test from the face w_4 = 0 to the 4-D chart
s = (s1, s2, s3, s4), s0 = 1 - sum, with w(s, beta)_c = s_c y^{l_c} / sum_k s_k y^{l_k},
y = e^{-(beta - beta0) g1}, G(s, beta) = H(w(s, beta), beta).  The Q177 LEMMA (dG/dbeta formula) holds
on the whole simplex unchanged: its proof uses only that every row of L is level-pure (asserted in Q177)
and that |T v| <= 2 g1 T w, |u(1-u) T1| <= T entrywise (asserted per slab in Q177's slab_setup).

STRIP COVERING LEMMA (exact).  For beta >= beta0 we have y in (0, 1].  If w = tilt(s, beta) then
s = tilt^{-1}(w) has s_4 = w_4 y^{-2} / (w_0 + (w_1 + w_2) y^{-1} + (w_3 + w_4) y^{-2}) <= w_4 y^{-2},
because the denominator is >= sum w = 1.  So every (w, beta) with 0 <= w_4 <= delta and beta in
[beta0, beta0 + h] is tilt(s, beta) for some s with 0 <= s_4 <= delta e^{2 h g1} <= S4MAX (asserted
exactly in Fractions).  Hence G < 0 on {s_4 <= S4MAX} x slab implies H < 0 on {w_4 <= delta} x slab.

What the certificate proves (see Q178_TILT_SLAB_4D.md):
  [1] LEMMA check (float): the Q177 dG/dbeta formula equals a centred difference of G at three
      interior 4-D starts with w_4 > 0 (consistency only; the formula is derived in Q177's .md).
  [2] THEOREM (4-D strip slab): for EVERY real beta in [-9/10, -9/10 + 1/256] and EVERY orbit-invariant
      start with 0 <= w_barrier <= 1/256: Dt(Tw) < Dt(w).  Branch-and-bound over 4-D s-boxes;
      H(s, beta0) by the Q174/Q175 ival and taylor tests (4-D chart z = A + R s), sup dG/dbeta by the
      smaller of a naive interval bound and a centred form in (s, beta) (Q177, lifted to 4 coordinates).
  [3] NEGATIVE CONTROL: the slab [-227/250, -227/250 + 1/256] (Q168 D rise point, w_4 = 0, lies in the
      strip) must NOT certify.
Objects: all original (Q177 is executed first; it executes Q168, hence Q167, Q166, Q165, unmodified).
Nothing new declared, nothing fitted.  Exit non-zero on any failure.
Usage: Q178_TILT_SLAB_4D.py                         (gating: [1], [1b], [3]; ~3 min)
       Q178_TILT_SLAB_4D.py --slab B0 H                ([2] on [B0, B0 + H]; ~40 min in the Claude sandbox
                                                     for -9/10, 1/256: job q178-strip-slab)
       Q178_TILT_SLAB_4D.py --strip A B W           (cover beta in [A, B] by 4-D strip slabs, start width W,
                                                     halved on failure down to 2^-14; A < B <= -1/4)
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
Q177 = HERE.parent / "2026-12-03_q177_tilt_slab" / "Q177_TILT_SLAB.py"
T_START = time.time()
_argv = sys.argv
sys.argv = [_argv[0]]
with contextlib.redirect_stdout(io.StringIO()):
    h7 = runpy.run_path(str(Q177), run_name="q178_import")       # module level runs Q168..Q165 + Q177 asserts
sys.argv = _argv
print(f"[0] Q177 module (runs Q168, Q167, Q166, Q165 unmodified) loaded; all assertions passed "
      f"({time.time() - T_START:.0f} s)", flush=True)

h8 = h7["h8"]
objects, L_IV, ilog, f2iv = h8["objects"], h8["L_IV"], h8["ilog"], h8["f2iv"]
iadd, isub, imul, idiv, dnf, upf = h8["iadd"], h8["isub"], h8["imul"], h8["idiv"], h8["dnf"], h8["upf"]
exp_iv, Iv, S5, LEV, size = h8["exp_iv"], h8["Iv"], h8["S5"], h8["LEV"], h8["size"]
T0, T1, T0F, T1F, LAM, G1 = h7["T0"], h7["T1"], h7["T0F"], h7["T1F"], h7["LAM"], h7["G1"]
slab_setup, f_rng, matvec, tup = h7["slab_setup"], h7["f_rng"], h7["matvec"], h7["tup"]
assert LAM == [0, 1, 1, 2, 2] and LEV == [0, 1, 1, 2, 2]
NS = 4                                                  # chart coordinates s1..s4


# ----------------------------------------------------------------------------------------------
# point tests at beta0 in the 4-D s chart: z = A + R s, z' = A' + R' s (Q174 tests, 4 coordinates)
# ----------------------------------------------------------------------------------------------
def pt_setup(b):
    T, PI, LT, q = objects(Fr(b))
    A = [tup(L_IV[i][0]) for i in range(5)]
    R = [[tup(L_IV[i][k] - L_IV[i][0]) for k in range(1, 5)] for i in range(5)]
    AP = [tup(LT[i][0]) for i in range(5)]
    RP = [[tup(LT[i][k] - LT[i][0]) for k in range(1, 5)] for i in range(5)]
    QF = [tup(v) for v in q]
    return dict(A=A, R=R, AP=AP, RP=RP, QF=QF, LQ=[ilog(v) for v in QF])


def dotn(row, c):
    v = (0.0, 0.0)
    for k in range(NS):
        v = iadd(v, imul(row[k], c[k]))
    return v


def absradn(row, rad):
    s = 0.0
    for k in range(NS):
        s = upf(s + upf(max(abs(row[k][0]), abs(row[k][1])) * rad[k]))
    return s


def pt_taylor(S, box):
    A, R, AP, RP, LQ = S["A"], S["R"], S["AP"], S["RP"], S["LQ"]
    c = [(b[0] + b[1]) / 2 for b in box]
    if sum(c) >= 1.0:
        lo_s = sum(b[0] for b in box)
        if lo_s >= 1.0: return None
        lam = (1.0 - lo_s) / (sum(c) - lo_s) / 2
        c = [b[0] + lam * (c[k] - b[0]) for k, b in enumerate(box)]
    c = [(v, v) for v in c]
    rad = [upf(max(b[1] - c[k][0], c[k][0] - b[0])) for k, b in enumerate(box)]
    Hc = (0.0, 0.0); gr = [(0.0, 0.0)] * NS; quad = 0.0
    for A_, rows, sg in ((AP, RP, 1), (A, R, -1)):
        for i in range(5):
            z = iadd(A_[i], dotn(rows[i], c))
            if z[0] <= 0:
                return None
            ar = absradn(rows[i], rad)
            if sg > 0:
                zlo = dnf(z[0] - ar)
                if zlo <= 0: return None
                quad = upf(quad + upf(upf(ar * ar) / zlo))
            lz = ilog(z)
            v = imul(z, lz)
            Hc = iadd(Hc, v) if sg > 0 else isub(Hc, v)
            l1 = iadd(lz, (1.0, 1.0))
            for k in range(NS):
                u = imul(rows[i][k], l1)
                gr[k] = iadd(gr[k], u) if sg > 0 else isub(gr[k], u)
    for i in range(5):
        dA = isub(AP[i], A[i])
        dR = [isub(RP[i][k], R[i][k]) for k in range(NS)]
        Hc = isub(Hc, imul(iadd(dA, dotn(dR, c)), LQ[i]))
        for k in range(NS):
            gr[k] = isub(gr[k], imul(dR[k], LQ[i]))
    ub = Hc[1]
    for k in range(NS):
        dl, dh = dnf(box[k][0] - c[k][0]), upf(box[k][1] - c[k][0])
        ub = upf(ub + max(upf(gr[k][0] * dh), upf(gr[k][1] * dh), upf(gr[k][0] * dl), upf(gr[k][1] * dl)))
    return upf(ub + upf(quad / 2))


def pt_ival(S, box):
    A, R, AP, RP, QF, LQ = S["A"], S["R"], S["AP"], S["RP"], S["QF"], S["LQ"]
    ub = 0.0
    for i in range(5):
        zp = iadd(AP[i], dotn(RP[i], box)); z = iadd(A[i], dotn(R[i], box))
        ub = upf(ub + f_rng(zp[0], zp[1], QF[i], LQ[i])[1])
        ub = upf(ub - f_rng(z[0], z[1], QF[i], LQ[i])[0])
    return ub


# ----------------------------------------------------------------------------------------------
# sup dG/dbeta over box x slab: naive interval form (Q177 dG_sup with w_4 free)
# ----------------------------------------------------------------------------------------------
G1N = (-G1[1], -G1[0])


def dG_naive(P, box):
    hi_sum = 0.0; lo_sum = 0.0
    for b in box:
        hi_sum = upf(hi_sum + b[1]); lo_sum = dnf(lo_sum + b[0])
    s = [(max(dnf(1.0 - hi_sum), 0.0), upf(1.0 - lo_sum))] + list(box)
    Y = P["Y"]; Y2 = imul(Y, Y)
    num = [s[0], imul(s[1], Y), imul(s[2], Y), imul(s[3], Y2), imul(s[4], Y2)]
    w = []
    for c in range(5):
        oth = (0.0, 0.0)
        for k in range(5):
            if k != c: oth = iadd(oth, num[k])
        lo = num[c][0] / (num[c][0] + oth[1]) if num[c][0] > 0 else 0.0
        hi = num[c][1] / (num[c][1] + oth[0]) if num[c][1] > 0 else 0.0
        w.append((max(dnf(lo), 0.0), min(upf(hi), 1.0)))
    # m = <l>_w = 1 - w0 + w3 + w4 (sum w = 1)
    m = (max(dnf(dnf(dnf(1.0 - w[0][1]) + w[3][0]) + w[4][0]), 0.0),
         min(upf(upf(upf(1.0 - w[0][0]) + w[3][1]) + w[4][1]), 2.0))
    T, LF, QF, LQ, UU = P["T"], P["LF"], P["QF"], P["LQ"], P["UU"]
    Tw = [(max(v[0], 0.0), v[1]) for v in matvec(T, w)]
    mp = (0.0, 0.0)
    for c in range(5):
        mp = iadd(mp, imul((float(LEV[c]),) * 2, Tw[c]))
    z = [(max(v[0], 0.0), v[1]) for v in matvec(LF, w)]
    zp = [(max(v[0], 0.0), v[1]) for v in matvec(LF, Tw)]
    v_ = [imul(imul(G1N, w[c]), isub((float(LEV[c]),) * 2, m)) for c in range(5)]
    T1w = matvec(T1F, w)
    Tv = matvec(T, v_)
    dw = [iadd(Tv[c], imul(imul(G1N, UU), T1w[c])) for c in range(5)]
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
        tot = iadd(tot, imul(rho, f_rng(zp[i][0], zp[i][1], QF[i], LQ[i])))
    return tot[1]


# ----------------------------------------------------------------------------------------------
# centred form: interval forward-mode gradient in (s1..s4, beta) (Q177 D_ad, lifted to 4 coordinates)
# ----------------------------------------------------------------------------------------------
NV = NS + 1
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


def KB(v, dv):
    return AD(v, [(0.0, 0.0)] * NS + [dv])


COLS = [[c for c in range(5) if L_IV[i][c].hi != 0 or L_IV[i][c].lo != 0] for i in range(5)]


def D_ad(P, s_, grad):
    one = K((1.0, 1.0))
    s = [AD(s_[k], [((1.0, 1.0) if (j == k and grad) else (0.0, 0.0)) for j in range(NV)]) for k in range(NS)]
    s0 = one - s[0] - s[1] - s[2] - s[3]
    Y = KB(P["Y"], imul(G1N, P["Y"])) if grad else K(P["Y"])
    Y2 = Y * Y
    num = [s0, s[0] * Y, s[1] * Y, s[2] * Y2, s[3] * Y2]
    den = num[0] + num[1] + num[2] + num[3] + num[4]
    if den.v[0] <= 0: return None
    w = [n / den for n in num]
    m = one - w[0] + w[3] + w[4]
    LF, LQ = P["LF"], P["LQ"]
    U = KB(P["U"], imul(G1N, P["UU"])) if grad else K(P["U"])
    UU = U * (one - U)
    T = [[K(T0F[i][c]) + U * K(T1F[i][c]) for c in range(5)] for i in range(5)]
    Tw = []
    for i in range(5):
        acc = T[i][0] * w[0]
        for c in range(1, 5):
            acc = acc + T[i][c] * w[c]
        Tw.append(acc)
    mp = Tw[1] + Tw[2] + K((2.0, 2.0)) * (Tw[3] + Tw[4])
    g1n = K(G1N)
    v_ = [g1n * w[c] * (K((float(LEV[c]),) * 2) - m) for c in range(5)]
    cU = g1n * UU
    dw = []
    for i in range(5):
        acc = T[i][0] * v_[0] + cU * K(T1F[i][0]) * w[0]
        for c in range(1, 5):
            acc = acc + T[i][c] * v_[c] + cU * K(T1F[i][c]) * w[c]
        dw.append(acc)
    tot = K(G1) * (mp - m)
    for i in range(5):
        cols = COLS[i]
        z = K(LF[i][cols[0]]) * w[cols[0]]; zp = K(LF[i][cols[0]]) * Tw[cols[0]]; Ld = K(LF[i][cols[0]]) * dw[cols[0]]
        for c in cols[1:]:
            z = z + K(LF[i][c]) * w[c]; zp = zp + K(LF[i][c]) * Tw[c]; Ld = Ld + K(LF[i][c]) * dw[c]
        if z.v[0] <= 0 or zp.v[0] <= 0: return None
        lq = KB(LQ[i], imul(G1N, isub((float(LAM[i]),) * 2, P["MPI"]))) if grad else K(LQ[i])
        tot = tot + K(G1) * (K((float(LAM[i]),) * 2) - m) * z * (z.log() - lq)
        tot = tot + Ld * (zp.log() - lq)
    return tot


def dG_centred(P, box):
    """D(s, beta) <= D(c, beta0) + sum_k sup|d_k D| r_k + h sup(d_beta D)^+ (mean value along the segment
    (c, beta0) -> (s, beta) inside box x slab; D is C^1 there because D_ad checks z_i, z'_i > 0 on the
    whole box x slab).  Boxes may touch s_k = 0: w_c = 0 is a smooth point of the tilt."""
    lo_sum = 0.0
    for b in box: lo_sum = upf(lo_sum + b[0])
    if lo_sum >= 1.0: return math.inf
    c = [(b[0] + b[1]) / 2 for b in box]
    if sum(c) >= 1.0: return math.inf
    full = D_ad(P, box, True)
    if full is None: return math.inf
    pt = D_ad(P["P0"], [(v, v) for v in c], False)
    if pt is None: return math.inf
    ub = pt.v[1]
    for k in range(NS):
        r = upf(max(box[k][1] - c[k], c[k] - box[k][0]))
        ub = upf(ub + upf(max(abs(full.g[k][0]), abs(full.g[k][1])) * r))
    ub = upf(ub + upf(upf(float(P["h"])) * max(full.g[NS][1], 0.0)))
    return min(ub, full.v[1])


# ----------------------------------------------------------------------------------------------
# strip slab branch-and-bound
# ----------------------------------------------------------------------------------------------
DELTA = Fr(1, 256)


def s4max(h):
    """exact float >= DELTA * e^{2 h g1} (strip covering lemma)."""
    Ymin = exp_iv(Iv(Fr(h)) * (S5 - 1)).inv()          # encloses e^{-h g1}
    need = DELTA / (Fr(Ymin.lo) ** 2) if Ymin.lo > 0 else None
    assert need is not None
    cand = DELTA + DELTA / 64                            # dyadic, exact float
    while Fr(float(cand)) < need:
        cand += DELTA / 64
    assert Fr(float(cand)) == cand and cand >= need
    return float(cand), need


def strip_bb(b0, h, maxboxes, report=0):
    P = slab_setup(b0, h)                               # Q177: T, u, u(1-u), q, ln q, y-range, a priori asserts
    S0 = pt_setup(Fr(b0))
    hF = upf(float(Fr(h)))
    S4, _ = s4max(h)
    st = {"boxes": 0, "ival": 0, "taylor": 0, "outside": 0, "dneg": 0, "centred": 0}
    stack = [[(0.0, 1.0)] * 3 + [(0.0, S4)]]
    t0 = time.time()
    while stack:
        box = stack.pop()
        st["boxes"] += 1
        assert st["boxes"] < maxboxes, "strip slab branch-and-bound did not finish"
        if report and st["boxes"] % report == 0:
            print(f"    ... {st} {time.time() - t0:.0f} s, stack {len(stack)}", flush=True)
        lo_sum = 0.0
        for b in box: lo_sum = dnf(lo_sum + b[0])
        if lo_sum > 1.0:
            st["outside"] += 1; continue
        a = pt_ival(S0, box); kind = "ival"
        if a >= 0:
            r = pt_taylor(S0, box)
            if r is not None and r < 0:
                a, kind = r, "taylor"
        if a < 0:
            d = dG_naive(P, box)
            if d > 0 and upf(a + upf(hF * d)) >= 0:
                dc = dG_centred(P, box)
                if dc < d: d = dc; st["centred"] += 1
            if d <= 0 or upf(a + upf(hF * d)) < 0:
                st[kind] += 1
                if d <= 0: st["dneg"] += 1
                continue
        k = max(range(NS), key=lambda j: (box[j][1] - box[j][0]) * (1.0 if j < 3 else 64.0))
        assert box[k][1] - box[k][0] > 1e-10, f"stalled at {box}"
        mid = (box[k][0] + box[k][1]) / 2
        b1, b2 = list(box), list(box)
        b1[k], b2[k] = (box[k][0], mid), (mid, box[k][1])
        stack.append(b1); stack.append(b2)
    return st, S4


# ----------------------------------------------------------------------------------------------
# [1] float consistency of the Q177 derivative formula at interior 4-D starts
# ----------------------------------------------------------------------------------------------
def _float_check():
    g1 = 5 ** .5 - 1
    PV = float(h8["PV"].lo)
    Lm = [[1, 0, 0, 0, 0], [0, 1, 1 - PV, 0, 0], [0, 0, PV, 0, 0], [0, 0, 0, .5, .75], [0, 0, 0, .5, .25]]
    for i in range(5):                                  # the float L is the interval L
        for c in range(5):
            assert L_IV[i][c].lo - 1e-12 <= Lm[i][c] <= L_IV[i][c].hi + 1e-12, (i, c)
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

    worst = 0.0
    for s, b0 in (([0.027, 0.243, 0.085, 0.640, 0.003], -0.9), ([0.1, 0.3, 0.2, 0.25, 0.15], -0.6),
                  ([0.3, 0.05, 0.3, 0.05, 0.3], -0.4)):
        tot = sum(s); s = [v / tot for v in s]
        for bb in (b0, b0 + 0.003):
            e = 1e-6
            fd = (H(tilt(s, bb + e, b0), bb + e) - H(tilt(s, bb - e, b0), bb - e)) / (2 * e)
            P = slab_setup(Fr(bb), 0)
            # the formula, in float, via the interval D_ad at a point (P at beta = bb, y = tilt factor)
            P = dict(P); y = math.exp(-(bb - b0) * g1); P["Y"] = (y, y)
            sv = [(v, v) for v in s[1:]]
            d = D_ad(P, sv, False).v
            fo = (d[0] + d[1]) / 2
            worst = max(worst, abs(fd - fo))
    assert worst < 1e-7, worst
    return worst


if __name__ == "__main__":
    wst = _float_check()
    print(f"[1] LEMMA check (float): Q177 dG/dbeta formula (as evaluated by the 4-D D_ad) = centred difference "
          f"of G to {wst:.1e} at 6 interior (s, beta) with w_4 > 0", flush=True)

    if "--strip" in sys.argv:
        i_ = sys.argv.index("--strip")
        A_, B_, W_ = (Fr(v) for v in sys.argv[i_ + 1:i_ + 4])
        assert A_ < B_ <= Fr(-1, 4)
        cur, wcur, wmin, done, bad = A_, W_, Fr(1, 2 ** 14), [], []
        while cur < B_:
            b_ = min(cur + wcur, B_)
            t0 = time.time()
            try:
                st, S4 = strip_bb(cur, b_ - cur, 20_000_000)
                done.append((cur, b_))
                print(f"  slab [{cur}, {b_}] certified (s4 <= {S4}): {st} ({time.time() - t0:.0f} s)", flush=True)
                cur, wcur = b_, (min(2 * wcur, Fr(1, 16)) if st["boxes"] < 400_000 else wcur)
            except AssertionError as e:
                print(f"  slab [{cur}, {b_}] not certified ({str(e)[:50]}); halving", flush=True)
                if b_ - cur <= wmin:
                    bad.append((cur, b_)); cur = b_
                else:
                    wcur = (b_ - cur) / 2
        assert not bad, f"uncovered slabs: {bad}"
        print(f"THEOREM (4-D strip cover): for every real beta in [{A_}, {B_}] and every orbit-invariant start "
              f"with 0 <= w_barrier <= {DELTA}, Dt(Tw) < Dt(w) ({len(done)} slabs, {time.time() - T_START:.0f} s)")
        sys.exit(0)

    if "--slab" in sys.argv:
        i_ = sys.argv.index("--slab")
        B0, HW = Fr(sys.argv[i_ + 1]), Fr(sys.argv[i_ + 2])
        t0 = time.time()
        st, S4 = strip_bb(B0, HW, 60_000_000, report=200_000)
        print(f"[2] THEOREM (4-D strip slab): for every real beta in [{B0}, {B0 + HW}] and every orbit-invariant "
              f"start with 0 <= w_barrier <= {DELTA}, Dt(Tw) < Dt(w) (s-chart covered: s4 <= {S4}). "
              f"Boxes {st} in {time.time() - t0:.0f} s", flush=True)
        print(f"ALL CHECKS PASSED: Q178 slab ({time.time() - T_START:.0f} s)")
        sys.exit(0)

    S4, need = s4max(Fr(1, 256))
    print(f"[1b] STRIP COVERING (exact): delta e^(2 h g1) <= {float(need):.9f} <= s4max = {S4} for h = 1/256")
    t0 = time.time()
    try:
        strip_bb(Fr(-227, 250), Fr(1, 256), 100_000)
        raise SystemExit("NEGATIVE CONTROL FAILED: certified a 4-D strip slab containing the Q168 D rise at -227/250")
    except AssertionError as e:
        print(f"[3] NEGATIVE CONTROL: the 4-D strip slab [-227/250, -227/250 + 1/256] (contains the Q168 D rise, "
              f"w_4 = 0) does not certify ({str(e)[:40]}...), as it must ({time.time() - t0:.0f} s)")
    print(f"ALL CHECKS PASSED: Q178 ({time.time() - T_START:.0f} s)")
