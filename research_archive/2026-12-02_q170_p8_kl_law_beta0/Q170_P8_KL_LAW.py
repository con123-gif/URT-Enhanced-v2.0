#!/usr/bin/env python3
r"""Q170 [derive] (Gate E), declared P/8 level-resolved hidden readout on orbit-invariant starts.

Two results (see Q170_P8_KL_LAW.md):

  [1] OBSTRUCTION (rigorous intervals) to the route proposed in the Q169 "Next": at each of
      beta = 0, 3, 8 there are rational invariant starts w, v with
          chi2(L T v || q) <= (17/20) chi2(L w || q)   but   Dt(T v) > Dt(w).
      Hence NO nondecreasing function G can satisfy both  Dt(T u) <= G(chi2(L T u || q))  and
      G((19/20) chi2(L u || q)) <= Dt(u)  for all u (it would give
      G(chi2(LTv)) >= Dt(Tv) > Dt(w) >= G((19/20) chi2(Lw)) >= G(chi2(LTv))). In particular
      the proposed comparison  KL(z'||q) <= log(1 + chi2(z')) <= log(1 + (19/20) chi2(z)) <= KL(z||q)
      (G = log(1 + .)) cannot close the global KL law, and neither can any sharper chi^2 rate
      down to 17/20 (below the sharp ratios 0.9274 at beta = 0 and 0.8527 at beta = 3). Any
      proof must use more of the geometry than the pair (chi2(z), chi2(z')).
  [2] LOCAL LEMMA at beta = 0 (exact Fraction LDL^T of interval centres): (93/100) M0 - M1 > 0
      on sum(delta) = 0, so chi2(z') <= (93/100) chi2(z) for every w, and with the cubic Taylor
      bounds Phi(z') - Phi(z) <= c chi2(z), c < 0, whenever all |z/q - 1|, |z'/q - 1| <= 1/10.
  [3] GLOBAL at beta = 0 (rigorous interval branch-and-bound, same machinery as Q168: floats
      outward rounded with nextafter, logs from the Q168 Fraction-atanh table): every box of the
      simplex chart has H = Phi(z') - Phi(z) < 0 strictly, lies in the local region of [2], or
      misses the simplex.
  [4] THEOREM: at beta = 0 (infinite temperature, x = 1, all objects in Q(sqrt5)), for every
      orbit-invariant start, Dt(Tw) <= Dt(w), with equality only at w = pi_0. This is the beta at
      which the uniform chi^2 ratio of Q169 is worst (0.9274).

Objects (all original; nothing new declared): the Q168 certificate is executed unmodified first
(it executes Q167, Q166 and Q165). Its objects() gives the exact 5-orbit lumped Q124a heat bath
(dt = 1/13), pi_beta, LT and q = L pi_beta as Q(sqrt5)/exp interval enclosures; L_IV is the Q167
readout at the declared p0 = 1/2; the interval and log helpers are Q168's. Exit non-zero on any
failure.
"""
import contextlib
import io
import math
import runpy
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
Q168 = HERE.parent / "2026-12-02_q168_p8_second_law_beta3" / "Q168_P8_SECOND_LAW.py"
t_start = time.time()
with contextlib.redirect_stdout(io.StringIO()):
    h8 = runpy.run_path(str(Q168), run_name="q168_import")      # raises on any Q168..Q165 failure
print(f"[0] Q168 certificate (which executes Q167, Q166, Q165) executed unmodified; all assertions "
      f"passed; objects reused ({time.time() - t_start:.0f} s)")

Iv, I0, I1 = h8["Iv"], h8["I0"], h8["I1"]
objects, L_IV, kl_iv, iv_matvec = h8["objects"], h8["L_IV"], h8["kl_iv"], h8["iv_matvec"]
log_pt, ilog, f2iv = h8["log_pt"], h8["ilog"], h8["f2iv"]
iadd, isub, imul, idiv, dnf, upf = h8["iadd"], h8["isub"], h8["imul"], h8["idiv"], h8["dnf"], h8["upf"]
Bm = h8["Bm"]
assert h8["DT"] == Fr(1, 13)


def chi2_iv(z, q):
    s = I0
    for a, b in zip(z, q):
        d = a - b
        sq = d * d
        if d.lo < 0 < d.hi:                       # the square of an interval through 0 is >= 0
            sq = Iv(0, sq.hi)
        s = s + sq / b
    return s


# ----------------------------------------------------------------------------
# 1. Obstruction to every monotone chi^2 -> KL comparison
# ----------------------------------------------------------------------------
def rational_simplex(vals, den=10 ** 6):
    v = [Fr(round(x * den), den) for x in vals]
    s = sum(v)
    return [x / s for x in v]


def pi_float(beta):
    x = math.exp(-beta * (math.sqrt(5) - 1))
    n = np.array([60, 120 * x, 120 * x, 24 * x * x, 120 * x * x])
    return n / n.sum()


# (beta, w = (1-e) pi + e delta_k, v = pi with orbit j emptied) found by a float search
CASES = [(0, 3 / 10, 3, 2), (3, 1 / 10, 3, 0), (8, 1 / 100, 4, 0)]
for beta, e, k, j in CASES:
    pf = pi_float(beta)
    wf = (1 - e) * pf
    wf[k] += e
    vf = pf.copy()
    vf[j] = 0.0
    w = rational_simplex(wf)
    v = rational_simplex(vf)
    T, PI, LT, q = objects(Fr(beta))
    wi, vi = [Iv(a) for a in w], [Iv(a) for a in v]
    z, zpv = iv_matvec(L_IV, wi), iv_matvec(LT, vi)
    cw, cv = chi2_iv(z, q), chi2_iv(zpv, q)
    Dw, Dv = kl_iv(z, q), kl_iv(zpv, q)
    assert cv.hi <= Fr(17, 20) * cw.lo, "chi^2 ordering not certified"
    assert Dv.lo > Dw.hi, "KL ordering not certified"
    ymax = max(abs(w[i] / PI[i].lo - 1) for i in range(5))
    assert ymax > Fr(7, 100)                     # w is outside the Q169 B local region
    print(f"[1] beta = {beta}: w = (1-{e}) pi + {e} e_{k} (rational), v = pi with orbit {j} emptied "
          f"(rational): chi2(LTv)/chi2(Lw) <= {float(cv.hi / cw.lo):.4f} <= 17/20, but "
          f"Dt(Tv) >= {float(Dv.lo):.6f} > {float(Dw.hi):.6f} >= Dt(w)")
print("[1] OBSTRUCTION: no nondecreasing G has Dt(Tu) <= G(chi2(LTu)) and G((19/20) chi2(Lu)) <= Dt(u) "
      "for all u, at beta = 0, 3 or 8; so the log(1 + chi2) route of the Q169 Next cannot prove the "
      "global KL law, nor can any chi^2 rate >= 17/20")

# ----------------------------------------------------------------------------
# 2. Local lemma at beta = 0
# ----------------------------------------------------------------------------
BETA = Fr(0)
T0, PI0, LT0, Q0 = objects(BETA)
for c in range(5):          # stationarity T pi = pi (enclosure check)
    s = sum((T0[c][k] * PI0[k] for k in range(5)), I0)
    assert s.lo <= PI0[c].hi and PI0[c].lo <= s.hi
# at beta = 0, pi = sizes / 444 exactly
for c, sz in enumerate((60, 120, 120, 24, 120)):
    assert PI0[c].lo <= Fr(sz, 444) <= PI0[c].hi

LAM, KAP, R = Fr(93, 100), Fr(0), Fr(1, 10)
G = [[sum((L_IV[k][i] * L_IV[k][j] / Q0[k] for k in range(5)), I0) for j in range(5)] for i in range(5)]


def quad(A):                # B^T A B for an interval 5x5 A (delta = B eta, sum delta = 0)
    return [[sum((Iv(Bm[i][a] * Bm[j][b]) * A[i][j] for i in range(5) for j in range(5)
                  if Bm[i][a] and Bm[j][b]), I0) for b in range(4)] for a in range(4)]


TGT = [[sum((T0[k][i] * G[k][l] * T0[l][j] for k in range(5) for l in range(5)), I0)
        for j in range(5)] for i in range(5)]
M0, M1 = quad(G), quad(TGT)
M = [[Iv(LAM) * M0[a][b] - M1[a][b] for b in range(4)] for a in range(4)]
Mc = [[((M[a][b].lo + M[a][b].hi) + (M[b][a].lo + M[b][a].hi)) / 4 for b in range(4)] for a in range(4)]
rho = max(max(M[a][b].hi - Mc[a][b], Mc[a][b] - M[a][b].lo) for a in range(4) for b in range(4))
eta = 4 * rho                # ||M - Mc||_2 <= 4 max|entry| for 4x4
A = [[Mc[a][b] - (eta if a == b else 0) for b in range(4)] for a in range(4)]
for c in range(4):           # exact LDL^T: all pivots > 0  <=>  Mc - eta I positive definite
    piv = A[c][c]
    assert piv > 0, "local lemma PSD failed"
    for r_ in range(c + 1, 4):
        f = A[r_][c] / piv
        for s_ in range(c, 4):
            A[r_][s_] -= f * A[c][s_]
assert rho < Fr(1, 10 ** 30)
fl = lambda X: np.array([[float((e.lo + e.hi) / 2) for e in row] for row in X])
lam_float = float(max(np.linalg.eigvals(np.linalg.solve(fl(M0), fl(M1))).real))
up_c = Fr(1, 2) + R / (6 * (1 - R))
CLOC = LAM * up_c - Fr(1, 2) + R / 6 + KAP * up_c
assert CLOC < 0
print(f"[2] LOCAL LEMMA (exact, beta = 0): {LAM} M0 - M1 is positive definite on sum(delta) = 0 "
      f"(exact Fraction LDL^T, interval radius {float(rho):.1e}); sharp ratio (float) {lam_float:.6f}. "
      f"If all |z/q - 1|, |z'/q - 1| <= {R}: Phi(z') - Phi(z) <= {CLOC} chi2(z) = {float(CLOC):.6f} chi2(z)")

if "--global" not in sys.argv:
    print("[3] skipped: the beta = 0 branch-and-bound takes tens of minutes in pure Python; it runs as the "
          "[[job]] q170-p8-kl-law-beta0 (this script with --global)")
    print("ALL CHECKS PASSED (gating part): Q170 [1] no monotone chi^2 -> KL comparison proves the global "
          "KL law (beta = 0, 3, 8); [2] beta = 0 local lemma")
    sys.exit(0)

# ----------------------------------------------------------------------------
# 3. Global interval branch-and-bound at beta = 0 (Q168 machinery, parametrised)
# ----------------------------------------------------------------------------
PIH = [float(PI0[k].lo) for k in range(5)]
SPI = sum(Fr(PIH[k]) for k in range(1, 5))


def affine(Mat):            # z_i = A_i + sum_k B_ik y_k for z = Mat w, w_k = PIH_k (1 + y_k)
    A_, B_ = [], []
    for i in range(5):
        a = Mat[i][0] * Iv(1 - SPI) + sum((Mat[i][k] * Iv(Fr(PIH[k])) for k in range(1, 5)), I0)
        A_.append(f2iv(a.lo, a.hi))
        B_.append([f2iv(*(lambda v: (v.lo, v.hi))((Mat[i][k] - Mat[i][0]) * Iv(Fr(PIH[k]))))
                   for k in range(1, 5)])
    return A_, B_


AZ, BZ = affine(L_IV)
AZP, BZP = affine(LT0)
QF = [f2iv(Q0[i].lo, Q0[i].hi) for i in range(5)]
LOGQ = [ilog(v) for v in QF]
OMK = f2iv(1 - KAP)
RF = float(R)
INV_E_LO, INV_E_HI = 0.36787, 0.36788        # 0.36787 < 1/e < 0.36788


def zrange(A_, B_, box):
    out = []
    for i in range(5):
        v = A_[i]
        for k in range(4):
            v = iadd(v, imul(B_[i][k], box[k]))
        out.append(v)
    return out


def g_enc(z, i):
    """Enclosure of g_i(x) = x ln(x/q_i) on x in z clipped to x >= 0; convex, min -q_i/e at q_i/e."""
    a, b = max(z[0], 0.0), max(z[1], 0.0)

    def gp(x):
        return (0.0, 0.0) if x == 0 else imul((x, x), isub(log_pt(x), LOGQ[i]))
    ga, gb = gp(a), gp(b)
    lo, hi = min(ga[0], gb[0]), max(ga[1], gb[1])
    if a < QF[i][1] * INV_E_HI and b > QF[i][0] * INV_E_LO:
        lo = min(lo, dnf(-upf(QF[i][1] * INV_E_HI)))
    return (lo, hi)


def enclose_H(box):
    """Enclosure of H = sum_i g_i(z'_i) - (1-KAP) g_i(z_i) on the box (mean-value form about the
    centre for terms with positive z-range, naive enclosure for the rest), as in Q168."""
    z, zp = zrange(AZ, BZ, box), zrange(AZP, BZP, box)
    cb = [((b[0] + b[1]) / 2,) * 2 for b in box]
    zc, zpc = zrange(AZ, BZ, cb), zrange(AZP, BZP, cb)
    tot = (0.0, 0.0)
    Gk = [(0.0, 0.0)] * 4
    badw = [0.0] * 4
    for i in range(5):
        for rng_, cen, Bmat, coef, sgn in ((z[i], zc[i], BZ, OMK, -1), (zp[i], zpc[i], BZP, (1.0, 1.0), 1)):
            if rng_[0] > 0:
                val = imul(coef, g_enc(cen, i))
                tot = iadd(tot, val) if sgn > 0 else isub(tot, val)
                dl = iadd(isub(ilog(rng_), LOGQ[i]), (1.0, 1.0))       # g'(x) = ln(x/q) + 1
                for k in range(4):
                    v = imul(coef, imul(Bmat[i][k], dl))
                    Gk[k] = iadd(Gk[k], v) if sgn > 0 else isub(Gk[k], v)
            else:
                val = imul(coef, g_enc(rng_, i))
                tot = iadd(tot, val) if sgn > 0 else isub(tot, val)
                mag = 1 + abs(LOGQ[i][0]) + abs(math.log(max(rng_[1], 1e-300)))
                for k in range(4):
                    badw[k] += max(abs(Bmat[i][k][0]), abs(Bmat[i][k][1])) * mag
    for k in range(4):
        tot = iadd(tot, imul(Gk[k], isub(box[k], cb[k])))
    score = [(max(abs(Gk[k][0]), abs(Gk[k][1])) + badw[k]) * (box[k][1] - box[k][0]) for k in range(4)]
    return tot, z, zp, score


def w0_hi(box):
    v = (1.0, 1.0)
    for k in range(4):
        pk = (PIH[k + 1], PIH[k + 1])
        v = isub(v, imul(pk, iadd((1.0, 1.0), box[k])))
    return v[1]


def in_local(z, zp):
    for zz in (z, zp):
        for i in range(5):
            t = idiv((max(zz[i][0], 0.0), zz[i][1]), QF[i])
            if not (t[0] >= 1 - RF and t[1] <= 1 + RF):
                return False
    return True


t0 = time.time()
root = [(-1.0, upf(1 / PIH[k] - 1)) for k in range(1, 5)]    # covers w_k in [0, 1]
for k in range(4):
    assert Fr(PIH[k + 1]) * (1 + Fr(root[k][1])) >= 1
stats = {"boxes": 0, "negative": 0, "local": 0, "outside": 0, "maxdepth": 0}
stack = [(root, 0)]
while stack:
    box, dep = stack.pop()
    stats["boxes"] += 1
    stats["maxdepth"] = max(stats["maxdepth"], dep)
    assert stats["boxes"] < 60_000_000, "branch-and-bound did not finish"
    if stats["boxes"] % 1_000_000 == 0:
        print(f"    progress: {stats}", flush=True)
    if w0_hi(box) < 0:
        stats["outside"] += 1
        continue
    tot, z, zp, score = enclose_H(box)
    if tot[1] < 0:
        stats["negative"] += 1
        continue
    if in_local(z, zp):
        stats["local"] += 1
        continue
    k = max(range(4), key=lambda jj: score[jj])
    assert box[k][1] - box[k][0] > 1e-13, f"branch-and-bound stalled at {box}"
    mid = (box[k][0] + box[k][1]) / 2
    b1, b2 = list(box), list(box)
    b1[k], b2[k] = (box[k][0], mid), (mid, box[k][1])
    stack.append((b1, dep + 1))
    stack.append((b2, dep + 1))
el = time.time() - t0
print(f"[3] GLOBAL (rigorous interval branch-and-bound, beta = 0, p0 = 1/2): {stats['boxes']} boxes "
      f"({stats['negative']} with Phi(z') - Phi(z) < 0 strictly, {stats['local']} inside the local "
      f"region of [2], {stats['outside']} outside the simplex; max depth {stats['maxdepth']}), {el:.0f} s. "
      "Outward-rounded floats; logs from the Q168 Fraction-atanh table (libm log not used in any bound)")
print("[4] THEOREM (beta = 0, declared P/8 readout, every orbit-invariant start w): Dt(Tw) <= Dt(w), "
      "with equality only at w = pi_0 ([2] gives Phi(z') - Phi(z) <= "
      f"{float(CLOC):.5f} chi2(z) < 0 off pi_0 since L is invertible; [3] gives < 0 elsewhere)")
print("ALL CHECKS PASSED: Q170: (i) no monotone chi^2 -> KL comparison proves the global law (beta = 0, 3, 8); "
      "(ii) the global KL second law holds at beta = 0; beta in (0, 8] \\ {3} remains open")
