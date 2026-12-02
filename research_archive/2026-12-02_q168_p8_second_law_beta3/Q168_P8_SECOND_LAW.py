#!/usr/bin/env python3
r"""Q168 [derive] (Gate E): the declared P/8 level-resolved hidden readout obeys a second law
at the declared beta = 3 on orbit-invariant starts. The proof is rigorous: an exact local
lemma plus an interval branch-and-bound.

Objects (all original; nothing new declared). The Q167 certificate is executed unmodified
first, and it executes Q166 and Q165. Every object comes from those namespaces:
  - the exact 5-orbit lumped Q124a heat bath (link counts N, levels, sizes, dt = 1/13);
  - p = p5(E1a) = 490/739 + 105 sqrt5/1478;
  - the Q167 readout matrix L at the declared p0 = 1/2 (h = 0 -> P/8);
  - the Q166 interval class Iv (Fractions, outward rounded) and its e^t and sqrt5 enclosures.
Notation: w is an orbit-weight vector in the simplex, z = L w, z' = L T w, q = L pi_beta,
Phi(z) = KL(z || q) = Dt, and Phi(z') = Dt after one bath step.

What this certificate proves (see Q168_P8_SECOND_LAW.md):
  [1] LOCAL LEMMA (exact Fraction LDL^T): chi2(z') <= (87/100) chi2(z) for every w, at
      beta = 3. With the cubic Taylor bounds of h(t) = (1+t)ln(1+t) - t, this gives
      Phi(z') - (19/20) Phi(z) <= c chi2(z), with c < 0, whenever every |z_i/q_i - 1| and
      every |z'_i/q_i - 1| is at most 1/10.
  [2] GLOBAL (interval branch-and-bound):
      - Floats are outward rounded after every operation with math.nextafter.
      - Logs come from a 4097-entry table of Fraction atanh enclosures plus alternating-series
        bounds, so libm is never trusted.
      - Every box of the simplex has H = Phi(z') - (19/20) Phi(z) < 0 strictly, lies in the
        local region of [1], or misses the simplex.
  [3] THEOREM: at beta = 3, for every orbit-invariant start, Dt_(n+1) <= (19/20) Dt_n, with
      strict decrease unless w = pi_3. Hence Dt_n <= (19/20)^n Dt_0.
  [4] OBSTRUCTION (exact intervals, no logs): at beta = 3 the step is not relative
      majorisation. A rational w and a rational t have E_t(z') > E_t(z), where
      E_t(z) = sum_i (z_i - t q_i)_+. So no stochastic M has M z = z' and M q = q: the
      monotonicity in [3] is specific to KL and is not data processing, even pointwise.
  [5] OBSTRUCTION (rigorous, logs enclosed by the Q167 atanh routine): at
      beta = -227/250 = -0.908 and w = (2856, 23631, 8491, 65022, 0)/10^5, Dt_1 > Dt_0.
      So the invariant-start rise of Q167 [4] (beta = -1) persists up to beta = -0.908.
Exit code non-zero on any failure.
"""
import contextlib
import io
import math
import runpy
import time
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
Q167 = HERE.parent / "2026-12-01_q167_level_resolved_second_law" / "Q167_LEVEL_RESOLVED_SECOND_LAW.py"
with contextlib.redirect_stdout(io.StringIO()):
    h7 = runpy.run_path(str(Q167), run_name="q167_import")      # raises on any Q167/Q166/Q165 failure
print("[0] Q167 certificate (which executes Q166 and Q165) executed unmodified; all assertions "
      "passed; objects reused")

Iv, S5, exp_iv, q5iv = h7["Iv"], h7["S5"], h7["exp_iv"], h7["q5iv"]
N, LEV, size, DT = h7["N"], h7["LEV"], h7["size"], h7["DT"]
kl_iv, iv_matvec = h7["kl_iv"], h7["iv_matvec"]
p = h7["p"]
assert DT == Fr(1, 13) and N == [[0, 4, 2, 0, 0], [2, 0, 0, 1, 2], [1, 0, 0, 0, 2], [0, 5, 0, 1, 0],
                                  [0, 2, 2, 0, 1]]
assert LEV == [0, 1, 1, 2, 2] and list(size) == [60, 120, 120, 24, 120]
PV = q5iv(p)
I0, I1 = Iv(0), Iv(1)
L_IV = [[I1, I0, I0, I0, I0],
        [I0, I1, 1 - PV, I0, I0],
        [I0, I0, PV, I0, I0],
        [I0, I0, I0, Iv(Fr(1, 2)), Iv(Fr(3, 4))],
        [I0, I0, I0, Iv(Fr(1, 2)), Iv(Fr(1, 4))]]          # Q167 L at the declared p0 = 1/2


def objects(beta):
    """Interval T (lumped chain, dt = 1/13), pi_beta, LT and q = L pi_beta at rational beta != 0."""
    Y = exp_iv(Iv(abs(Fr(beta))) * (S5 - 1))               # e^{|beta| g1}, g1 = sqrt5 - 1
    x = Y.inv() if beta > 0 else Y                          # x = e^{-beta g1}
    dn = (x + 1).inv()                                      # rate for dH = -g1
    upr = x / (x + 1)                                       # rate for dH = +g1
    T = [[I0] * 5 for _ in range(5)]
    for c in range(5):
        out = I0
        for c2 in range(5):
            if c2 != c and N[c][c2] and LEV[c2] != LEV[c]:
                T[c2][c] = Iv(DT * N[c][c2]) * (dn if LEV[c2] < LEV[c] else upr)
                out = out + T[c2][c]
        T[c][c] = 1 - out
        assert T[c][c].lo > 0
    num = [Iv(size[c]) * (x * x if LEV[c] == 2 else (x if LEV[c] == 1 else I1)) for c in range(5)]
    pi = []
    for c in range(5):
        others = sum((num[k] for k in range(5) if k != c), I0)
        pi.append((1 + others / num[c]).inv())
    LT = [[sum((L_IV[i][k] * T[k][j] for k in range(5)), I0) for j in range(5)] for i in range(5)]
    q = iv_matvec(L_IV, pi)
    return T, pi, LT, q


BETA = Fr(3)
T3, PI3, LT3, Q3 = objects(BETA)
for c in range(5):          # stationarity T pi = pi (enclosure check)
    s = sum((T3[c][k] * PI3[k] for k in range(5)), I0)
    assert s.lo <= PI3[c].hi and PI3[c].lo <= s.hi

# ----------------------------------------------------------------------------
# 1. Local lemma: exact PSD of lambda* M0 - M1 on the tangent space sum(delta) = 0
# ----------------------------------------------------------------------------
LAM, KAP, R = Fr(87, 100), Fr(1, 20), Fr(1, 10)
G = [[sum((L_IV[k][i] * L_IV[k][j] / Q3[k] for k in range(5)), I0) for j in range(5)] for i in range(5)]
Bm = [[-1, -1, -1, -1]] + [[1 if a == b else 0 for b in range(4)] for a in range(4)]   # delta = B eta


def quad(A):                # B^T A B for an interval 5x5 A
    return [[sum((Iv(Bm[i][a] * Bm[j][b]) * A[i][j] for i in range(5) for j in range(5)
                  if Bm[i][a] and Bm[j][b]), I0) for b in range(4)] for a in range(4)]


TGT = [[sum((T3[k][i] * G[k][l] * T3[l][j] for k in range(5) for l in range(5)), I0)
        for j in range(5)] for i in range(5)]
M0, M1 = quad(G), quad(TGT)
M = [[Iv(LAM) * M0[a][b] - M1[a][b] for b in range(4)] for a in range(4)]
Mc = [[((M[a][b].lo + M[a][b].hi) + (M[b][a].lo + M[b][a].hi)) / 4 for b in range(4)] for a in range(4)]
rho = max(max(M[a][b].hi - Mc[a][b], Mc[a][b] - M[a][b].lo) for a in range(4) for b in range(4))
eta = 4 * rho                # ||M - Mc||_2 <= 4 max|entry| for 4x4
A = [[Mc[a][b] - (eta if a == b else 0) for b in range(4)] for a in range(4)]
pivots = []
for c in range(4):           # exact LDL^T: all pivots > 0  <=>  Mc - eta I positive definite
    piv = A[c][c]
    assert piv > 0, "local lemma PSD failed"
    pivots.append(piv)
    for r_ in range(c + 1, 4):
        f = A[r_][c] / piv
        for s_ in range(c, 4):
            A[r_][s_] -= f * A[c][s_]
assert rho < Fr(1, 10 ** 40)
# float info: the actual worst ratio
fl = lambda X: np.array([[float((e.lo + e.hi) / 2) for e in row] for row in X])
lam_float = float(max(np.linalg.eigvals(np.linalg.solve(fl(M0), fl(M1))).real))
# Taylor bounds for |t| <= R < 1 (h(t) = (1+t)ln(1+t) - t, Phi = sum q h(t), sum q t = 0):
#   t^2/2 - |t|^3/6 <= h(t) <= t^2/2 + |t|^3/(6(1-|t|)); hence, with chi2' <= LAM chi2,
#   Phi(z') - (1-KAP) Phi(z) <= chi2 * [LAM(1/2 + R/(6(1-R))) - 1/2 + R/6 + KAP(1/2 + R/(6(1-R)))]
up_c = Fr(1, 2) + R / (6 * (1 - R))
CLOC = LAM * up_c - Fr(1, 2) + R / 6 + KAP * up_c
assert CLOC < 0
print(f"[1] LOCAL LEMMA (exact): {LAM} M0 - M1 is positive definite on sum(delta) = 0 (exact "
      f"Fraction LDL^T of the centre minus 4x the interval radius {float(rho):.1e}; pivots > 0). "
      f"So chi2(z') <= {LAM} chi2(z) for every w; float value of the sharp ratio {lam_float:.6f}. "
      f"If all |z/q - 1|, |z'/q - 1| <= {R}: Phi(z') - {1 - KAP} Phi(z) <= {CLOC} chi2(z) "
      f"= {float(CLOC):.6f} chi2(z)")

# ----------------------------------------------------------------------------
# 2. Global interval branch-and-bound (outward-rounded floats, table logs)
# ----------------------------------------------------------------------------
INF = math.inf
dnf = lambda v: math.nextafter(v, -INF)
upf = lambda v: math.nextafter(v, INF)


def f2iv(lo, hi=None):
    hi = lo if hi is None else hi
    return (dnf(float(lo)), upf(float(hi)))


def iadd(a, b): return (dnf(a[0] + b[0]), upf(a[1] + b[1]))
def isub(a, b): return (dnf(a[0] - b[1]), upf(a[1] - b[0]))


def imul(a, b):
    c = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (dnf(min(c)), upf(max(c)))


def idiv(a, b):
    assert b[0] > 0
    c = (a[0] / b[0], a[0] / b[1], a[1] / b[0], a[1] / b[1])
    return (dnf(min(c)), upf(max(c)))


def atanh_fr(t, n):          # Fraction enclosure of atanh t, 0 <= t <= 1/3
    s, pw, t2 = Fr(0), t, t * t
    for k in range(n):
        s += pw / (2 * k + 1)
        pw *= t2
    return s, s + pw / ((2 * n + 1) * (1 - t2))


LN2 = f2iv(*(2 * v for v in atanh_fr(Fr(1, 3), 60)))
TB = 4096
LNTAB = []
for i in range(TB + 1):
    c_ = 1 + Fr(i, TB)
    a_, b_ = atanh_fr((c_ - 1) / (c_ + 1), 12)
    LNTAB.append(f2iv(2 * a_, 2 * b_))
H_ = (0.5, 0.5); TH = (3.0, 3.0); QU = (0.25, 0.25)


def log_pt(x):
    """Rigorous (lo, hi) enclosure of ln x for a float x > 0. Write x = 2^e2 * c * (1+u), with
    c = 1 + i/4096 (table enclosure) and 0 <= u < 1/4096. Then
    u - u^2/2 + u^3/3 - u^4/4 <= ln(1+u) <= u - u^2/2 + u^3/3,
    both increasing in u, and both evaluated in outward interval arithmetic."""
    m, e = math.frexp(x)
    m2, e2 = 2 * m, e - 1
    i = int((m2 - 1) * TB)
    c = 1 + i / TB
    num = m2 - c                                    # exact (Sterbenz)
    if num == 0:
        llo = lhi = 0.0
    else:
        ulo, uhi = max(dnf(num / c), 0.0), upf(num / c)
        v = (ulo, ulo)
        v2 = imul(v, v); v3 = imul(v2, v); v4 = imul(v2, v2)
        llo = isub(iadd(isub(v, imul(v2, H_)), idiv(v3, TH)), imul(v4, QU))[0]
        w = (uhi, uhi)
        w2 = imul(w, w); w3 = imul(w2, w)
        lhi = iadd(isub(w, imul(w2, H_)), idiv(w3, TH))[1]
    k = imul((float(e2), float(e2)), LN2)
    return (dnf(dnf(k[0] + LNTAB[i][0]) + llo), upf(upf(k[1] + LNTAB[i][1]) + lhi))


def ilog(a):
    return (log_pt(a[0])[0], log_pt(a[1])[1])


for xv, lo_s, hi_s in ((2.0, Fr(69314718055994530941, 10 ** 20), Fr(69314718055994530942, 10 ** 20)),
                       (3.0, Fr(109861228866810969, 10 ** 17), Fr(109861228866810970, 10 ** 17))):
    e_ = log_pt(xv)
    assert Fr(e_[0]) <= hi_s and lo_s <= Fr(e_[1]) and e_[1] - e_[0] < 1e-14
for xv in (1e-30, 0.0372, 0.5, 0.99999, 1.0, 1.7, 1234.5):
    e_ = log_pt(xv)
    assert e_[0] <= math.log(xv) <= e_[1] and e_[1] - e_[0] < 1e-12

# float enclosures of the beta = 3 objects; coordinates y_k (k = 1..4): w_k = pih_k (1 + y_k),
# w_0 = 1 - sum_k pih_k (1 + y_k). pih are exact floats near pi_3 (any affine chart works).
PIH = [float(PI3[k].lo) for k in range(5)]
SPI = sum(Fr(PIH[k]) for k in range(1, 5))


def affine(Mat):            # z_i = A_i + sum_k B_ik y_k for z = Mat w
    A, B = [], []
    for i in range(5):
        a = Mat[i][0] * Iv(1 - SPI) + sum((Mat[i][k] * Iv(Fr(PIH[k])) for k in range(1, 5)), I0)
        A.append(f2iv(a.lo, a.hi))
        B.append([f2iv(*(lambda v: (v.lo, v.hi))((Mat[i][k] - Mat[i][0]) * Iv(Fr(PIH[k]))))
                  for k in range(1, 5)])
    return A, B


AZ, BZ = affine(L_IV)
AZP, BZP = affine(LT3)
QF = [f2iv(Q3[i].lo, Q3[i].hi) for i in range(5)]
LOGQ = [ilog(v) for v in QF]
OMK = f2iv(1 - KAP)
RF = float(R)
INV_E_LO, INV_E_HI = 0.36787, 0.36788        # 0.36787 < 1/e < 0.36788


def zrange(A, B, box):
    out = []
    for i in range(5):
        v = A[i]
        for k in range(4):
            v = iadd(v, imul(B[i][k], box[k]))
        out.append(v)
    return out


def g_enc(z, i):
    """Enclosure of g_i(x) = x ln(x/q_i) for x in z, clipped to x >= 0 (valid on the simplex).
    g_i is convex with minimum -q_i/e at x = q_i/e."""
    a, b = max(z[0], 0.0), max(z[1], 0.0)

    def gp(x):
        return (0.0, 0.0) if x == 0 else imul((x, x), isub(log_pt(x), LOGQ[i]))
    ga, gb = gp(a), gp(b)
    lo, hi = min(ga[0], gb[0]), max(ga[1], gb[1])
    if a < QF[i][1] * INV_E_HI and b > QF[i][0] * INV_E_LO:
        lo = min(lo, dnf(-upf(QF[i][1] * INV_E_HI)))
    return (lo, hi)


def enclose_H(box):
    """Enclosure of H = sum_i g_i(z'_i) - (1-KAP) g_i(z_i) on the box. Terms whose z-range is
    positive share one mean-value form about the box centre; the others are bounded naively."""
    z, zp = zrange(AZ, BZ, box), zrange(AZP, BZP, box)
    cb = [((b[0] + b[1]) / 2,) * 2 for b in box]
    zc, zpc = zrange(AZ, BZ, cb), zrange(AZP, BZP, cb)
    tot = (0.0, 0.0)
    Gk = [(0.0, 0.0)] * 4
    badw = [0.0] * 4
    for i in range(5):
        for rng_, cen, Bmat, coef, sgn in ((z[i], zc[i], BZ, OMK, -1), (zp[i], zpc[i], BZP, (1.0, 1.0), 1)):
            if rng_[0] > 0:                 # mean-value part
                val = imul(coef, g_enc(cen, i))
                tot = iadd(tot, val) if sgn > 0 else isub(tot, val)
                dl = iadd(isub(ilog(rng_), LOGQ[i]), (1.0, 1.0))       # g'(x) = ln(x/q) + 1
                for k in range(4):
                    v = imul(coef, imul(Bmat[i][k], dl))
                    Gk[k] = iadd(Gk[k], v) if sgn > 0 else isub(Gk[k], v)
            else:                           # naive part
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
    k = max(range(4), key=lambda j: score[j])
    assert box[k][1] - box[k][0] > 1e-13, f"branch-and-bound stalled at {box}"
    mid = (box[k][0] + box[k][1]) / 2
    b1, b2 = list(box), list(box)
    b1[k], b2[k] = (box[k][0], mid), (mid, box[k][1])
    stack.append((b1, dep + 1))
    stack.append((b2, dep + 1))
el = time.time() - t0
print(f"[2] GLOBAL (rigorous interval branch-and-bound, beta = 3, p0 = 1/2): {stats['boxes']} boxes "
      f"({stats['negative']} with H < 0 strictly, {stats['local']} inside the local region of [1], "
      f"{stats['outside']} outside the simplex; max depth {stats['maxdepth']}), {el:.0f} s. "
      "Floats are outward rounded with nextafter after every operation. Logs come from a "
      "4097-entry Fraction-atanh table plus alternating-series bounds; libm log is not used "
      "in any bound")
print(f"[3] THEOREM (beta = 3, declared P/8 readout, every orbit-invariant start w): "
      f"Dt(Tw) <= (19/20) Dt(w), with equality only at w = pi_3 ([1] gives H <= {float(CLOC):.4f} chi2 "
      "< 0 off pi_3, since L is invertible; [2] gives H < 0 strictly elsewhere). Hence Dt_n <= "
      "(19/20)^n Dt_0: the hidden level-resolved relative entropy decays at least geometrically")

# ----------------------------------------------------------------------------
# 4. Not relative majorisation at beta = 3 (exact intervals, no logs)
# ----------------------------------------------------------------------------
w_hs = [Iv(Fr(k, 10 ** 5)) for k in (46725, 47876, 2291, 3108, 0)]
z_hs = iv_matvec(L_IV, w_hs)
zp_hs = iv_matvec(LT3, w_hs)
r15 = z_hs[2] / Q3[2]                     # z_(1,5)/q_(1,5)
r0 = z_hs[0] / Q3[0]
assert r15.hi < r0.lo
t_hs = (r15.hi + r0.lo) / 2               # rational threshold between the two ratios
TI = Iv(t_hs)


def hockey(zv):
    s = I0
    for i in range(5):
        d = zv[i] - TI * Q3[i]
        assert d.lo > 0 or d.hi < 0, "sign of a hockey-stick term not certified"
        if d.lo > 0:
            s = s + d
    return s


E0, E1 = hockey(z_hs), hockey(zp_hs)
assert E1.lo > E0.hi
print(f"[4] OBSTRUCTION (exact intervals): beta = 3, w = (46725, 47876, 2291, 3108, 0)/10^5, "
      f"t = {float(t_hs):.9f}: E_t(z) in [{float(E0.lo):.9f}, {float(E0.hi):.9f}], E_t(z') in "
      f"[{float(E1.lo):.9f}, {float(E1.hi):.9f}]: E_t(z') > E_t(z) (gain {float(E1.lo - E0.hi):.2e}). "
      "So (z, q) does not relatively majorise (z', q): no stochastic M has M z = z' and M q = q. "
      "The KL second law [3] is specific to KL; it is not data processing, even pointwise")

# ----------------------------------------------------------------------------
# 5. Rise persists to beta = -0.908 (rigorous, logs enclosed by Q167's atanh routine)
# ----------------------------------------------------------------------------
BN = Fr(-227, 250)
Tn, PIn, LTn, Qn = objects(BN)
w_r = [Iv(Fr(k, 10 ** 5)) for k in (2856, 23631, 8491, 65022, 0)]
D0 = kl_iv(iv_matvec(L_IV, w_r), Qn)
D1 = kl_iv(iv_matvec(LTn, w_r), Qn)
assert D1.lo > D0.hi
print(f"[5] OBSTRUCTION (rigorous): beta = -227/250 = -0.908, w = (2856, 23631, 8491, 65022, 0)/10^5: "
      f"Dt_0 in [{float(D0.lo):.10f}, {float(D0.hi):.10f}], Dt_1 in [{float(D1.lo):.10f}, "
      f"{float(D1.hi):.10f}]: Dt_1 - Dt_0 >= {float(D1.lo - D0.hi):.3e} > 0")
print("ALL CHECKS PASSED: Q168: at the declared beta = 3 the declared P/8 level-resolved readout "
      "obeys Dt_(n+1) <= (19/20) Dt_n on every orbit-invariant start (rigorous), although the step "
      "is not relative majorisation (exact); the invariant-start rise persists up to beta = -0.908 "
      "(rigorous)")
