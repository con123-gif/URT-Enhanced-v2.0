#!/usr/bin/env python3
r"""Q173 [derive] (Gate E), declared P/8 level-resolved hidden readout on orbit-invariant starts,
negative beta (the side of the Q168 D threshold beta_c ~ -0.907, Q171):

  the readout chi^2-divergence contracts by 39/40 per bath step for EVERY real beta in [-1, 0],
  so the local KL second law holds uniformly there, including beta < beta_c where the global KL
  law is false (Q168 D). The beta_c failure is therefore a far-field effect, not a local one.

Objects (all original; nothing new declared): those of Q169 (exact 5-orbit lumped Q124a heat bath,
dt = 1/13, x = e^{-beta g1}, g1 = sqrt5 - 1, Q167 readout L at the declared p0 = 1/2), reused from
the Q169 namespace after executing Q169 unmodified (which executes Q167, Q166, Q165).
Chart and matrices exactly as Q169: Z chi2(Lw || L pi) = y^T M0(x) y, Z chi2(LTw || L pi) = y^T M1(x) y.
beta in [-1, 0] is x in [1, e^{g1}].

What the certificate proves (default run = the registered check; see Q173_P8_NEG_BETA.md):
  [1] COVER: x in [1, X_NEG] contains e^{-beta g1} for every beta in [-1, 0] (exact Fraction check of
      X_NEG > e^{g1} with the Q166 exp enclosure).
  [2] THEOREM: (39/40) M0(x) - M1(x) is positive definite for every x in [1, X_NEG]. Proof per
      x-piece, SECOND order (new; Q169 used first order): M(x) = V + s G + Delta with s = x - xc,
      |s| <= hx, V, G midpoints of interval enclosures of M(xc), M'(xc), and
      |Delta| <= rad V + hx rad G + hx^2/2 sup_piece |M''| entrywise (second-order interval jets).
      The pencil V + s G is affine in s, so if W(V +- hx G)W^T - rho I > 0 (exact Fraction LDL^T)
      at both ends with rho >= || |W| E |W|^T ||_F, then W M(x) W^T > 0 on the whole piece.
      Hence chi2(LTw || L pi_beta) <= (39/40) chi2(Lw || L pi_beta) for every orbit-invariant w and
      every real beta in [-1, 0], equality only at w = pi_beta.
  [3] COROLLARY (local KL second law, uniform on [-1, 0]): with r = 3/100, whenever
      max_k |w_k/pi_k - 1| <= r, Dt(Tw) - Dt(w) <= c chi2(Lw || L pi_beta) with an exact c < 0.
  [4] SHARPNESS (rigorous, outward-rounded quadratic forms at explicit float vectors y):
      the sharp chi^2 ratio exceeds 0.973 at beta = -1 (so 39/40 is within 0.002 of optimal) and
      exceeds 0.9998 at beta = -5 (so no rate below 0.9998 holds uniformly on [-5, 0]).
  [5] CONSISTENCY with Q168 D: the Q168 D rise point (beta = -227/250, global KL law false there)
      has max_k |w_k/pi_k - 1| = 1 > r: the failure lies outside the [3] neighbourhood.
  [6] (--kl A B, compute job; -1 <= A < B <= 0) executes Q172 unmodified (Q168..Q165, Q169) and runs
      the Q172 phi-weighted quadratic box test on beta-slabs of [A, B] with the [2] chi^2 lemma
      (rate 39/40) in its chi2 test. Exit 0 iff every slab is certified: then Dt(Tw) <= Dt(w) for
      every real beta in [A, B] and every invariant start, equality only at pi_beta.
Exit non-zero on any failure.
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
Q169 = HERE.parent / "2026-12-02_q169_p8_second_law_uniform_beta" / "Q169_P8_SECOND_LAW_UNIFORM.py"
Q172 = HERE.parent / "2026-12-02_q172_p8_kl_law_phi_quadratic" / "Q172_P8_KL_LAW_SLABS.py"
T_START = time.time()
KL_MODE = "--kl" in sys.argv
_argv = sys.argv
sys.argv = [_argv[0]]                       # the imported certificates see no flags
with contextlib.redirect_stdout(io.StringIO()):
    if KL_MODE:
        h72 = runpy.run_path(str(Q172), run_name="q172_import")   # raises on any Q172..Q165 failure
        h9 = h72["h9"]
    else:
        h9 = runpy.run_path(str(Q169), run_name="q169_import")    # raises on any Q169..Q165 failure
sys.argv = _argv
assert h9["LAM"] == Fr(19, 20)
print(f"[0] {'Q172 (runs Q168..Q165 and Q169)' if KL_MODE else 'Q169 (runs Q167, Q166, Q165)'} executed "
      f"unmodified; all assertions passed ({time.time() - T_START:.0f} s)")

C, add, sub, mul, div = h9["C"], h9["add"], h9["sub"], h9["mul"], h9["div"]
Iv, S5, exp_iv = h9["Iv"], h9["S5"], h9["exp_iv"]
N, LEV, size, DT, L_EX = h9["N"], h9["LEV"], h9["size"], h9["DT"], h9["L_EX"]
assert DT == Fr(1, 13) and LEV == [0, 1, 1, 2, 2] and list(size) == [60, 120, 120, 24, 120]

LAM_NEG = Fr(39, 40)
R_LOC = Fr(3, 100)


# ---------------------------------------------------------------------------------------------
# second-order interval jets (value, d/dx, d2/dx2); intervals are Q169 outward-rounded array pairs
# ---------------------------------------------------------------------------------------------
def kc(v, sh):
    return (C(v, sh), C(0, sh), C(0, sh))


def kadd(a, b):
    return tuple(add(a[i], b[i]) for i in range(3))


def ksub(a, b):
    return tuple(sub(a[i], b[i]) for i in range(3))


def two(a):
    return mul(C(2, a[0].shape), a)


def kmul(a, b):
    return (mul(a[0], b[0]), add(mul(a[0], b[1]), mul(a[1], b[0])),
            add(add(mul(a[2], b[0]), mul(a[0], b[2])), two(mul(a[1], b[1]))))


def kdiv(a, b):
    h = div(a[0], b[0])
    h1 = div(sub(a[1], mul(h, b[1])), b[0])
    h2 = div(sub(sub(a[2], two(mul(h1, b[1]))), mul(h, b[2])), b[0])
    return (h, h1, h2)


def is_zero(v):
    return (not isinstance(v, Iv)) and v == 0


def coeffs2(xa, xb):
    """Second-order jets of q[i], P[i][k], P'[i][k] over x in [xa, xb]; same formulas as Q169 coeffs."""
    sh = xa.shape
    X = ((xa, xb), C(1, sh), C(0, sh))
    one = kc(1, sh)
    n = [kc(size[0], sh), kmul(kc(size[1], sh), X), kmul(kc(size[2], sh), X),
         kmul(kc(size[3], sh), kmul(X, X)), kmul(kc(size[4], sh), kmul(X, X))]
    den = kadd(one, X)
    rdn, rup = kdiv(one, den), kdiv(X, den)
    T = [[None] * 5 for _ in range(5)]
    for c in range(5):
        out = kc(0, sh)
        for c2 in range(5):
            if c2 != c and N[c][c2] and LEV[c2] != LEV[c]:
                T[c2][c] = kmul(kc(DT * N[c][c2], sh), rdn if LEV[c2] < LEV[c] else rup)
                out = kadd(out, T[c2][c])
        T[c][c] = ksub(one, out)
    LT = [[None] * 5 for _ in range(5)]
    for i in range(5):
        for j in range(5):
            acc = kc(0, sh)
            for k in range(5):
                if not is_zero(L_EX[i][k]) and T[k][j] is not None:
                    acc = kadd(acc, kmul(kc(L_EX[i][k], sh), T[k][j]))
            LT[i][j] = acc
    q = []
    for i in range(5):
        acc = kc(0, sh)
        for k in range(5):
            if not is_zero(L_EX[i][k]):
                acc = kadd(acc, kmul(kc(L_EX[i][k], sh), n[k]))
        q.append(acc)
    P = [[None] * 4 for _ in range(5)]
    Pp = [[None] * 4 for _ in range(5)]
    for i in range(5):
        for k in range(1, 5):
            lik = L_EX[i][k] - (1 if i == 0 else 0)
            P[i][k - 1] = kc(0, sh) if is_zero(lik) else kmul(kc(lik, sh), n[k])
            Pp[i][k - 1] = kmul(n[k], ksub(LT[i][k], LT[i][0]))
    return q, P, Pp


def Mjets2(xa, xb):
    q, P, Pp = coeffs2(xa, xb)
    sh = xa.shape
    M0 = [[None] * 4 for _ in range(4)]
    M1 = [[None] * 4 for _ in range(4)]
    for a in range(4):
        for b in range(a, 4):
            s0, s1 = kc(0, sh), kc(0, sh)
            for i in range(5):
                s0 = kadd(s0, kdiv(kmul(P[i][a], P[i][b]), q[i]))
                s1 = kadd(s1, kdiv(kmul(Pp[i][a], Pp[i][b]), q[i]))
            M0[a][b] = M0[b][a] = s0
            M1[a][b] = M1[b][a] = s1
    return M0, M1


# consistency: the value and first-derivative parts agree with Q169's own jets
_xa, _xb = np.array([1.0, 2.0, 3.0]), np.array([1.0, 2.0, 3.0])
_A0, _A1 = Mjets2(_xa, _xb)
_B0, _B1 = h9["Mjets"](_xa, _xb)
for a in range(4):
    for b in range(4):
        for o in (0, 1):
            for A_, B_ in ((_A0, _B0), (_A1, _B1)):
                lo = np.maximum(A_[a][b][o][0], B_[a][b][o][0])
                hi = np.minimum(A_[a][b][o][1], B_[a][b][o][1])
                assert np.all(lo <= hi), "second-order jets disagree with Q169 jets"


def ldl_pd(A):
    A = [r[:] for r in A]
    for c in range(4):
        piv = A[c][c]
        if piv <= 0:
            return False
        for r_ in range(c + 1, 4):
            f = A[r_][c] / piv
            for s_ in range(c, 4):
                A[r_][s_] -= f * A[c][s_]
    return True


def certify2(xa, xb, LAM):
    """Rigorous: LAM M0(x) - M1(x) > 0 for every x in [xa_j, xb_j]? (boolean array)."""
    xc = (xa + xb) / 2
    C0, C1 = Mjets2(xc, xc)
    D0, D1 = Mjets2(xa, xb)
    ok = np.zeros(xa.shape, dtype=bool)
    for j in range(xa.shape[0]):
        hx = max(Fr(xb[j]) - Fr(xc[j]), Fr(xc[j]) - Fr(xa[j]))
        V = [[None] * 4 for _ in range(4)]
        G = [[None] * 4 for _ in range(4)]
        E = [[None] * 4 for _ in range(4)]
        M0f = np.empty((4, 4))
        for a in range(4):
            for b in range(4):
                v0lo, v0hi = Fr(C0[a][b][0][0][j]), Fr(C0[a][b][0][1][j])
                v1lo, v1hi = Fr(C1[a][b][0][0][j]), Fr(C1[a][b][0][1][j])
                g0lo, g0hi = Fr(C0[a][b][1][0][j]), Fr(C0[a][b][1][1][j])
                g1lo, g1hi = Fr(C1[a][b][1][0][j]), Fr(C1[a][b][1][1][j])
                s0 = max(abs(Fr(D0[a][b][2][0][j])), abs(Fr(D0[a][b][2][1][j])))
                s1 = max(abs(Fr(D1[a][b][2][0][j])), abs(Fr(D1[a][b][2][1][j])))
                V[a][b] = LAM * (v0lo + v0hi) / 2 - (v1lo + v1hi) / 2
                G[a][b] = LAM * (g0lo + g0hi) / 2 - (g1lo + g1hi) / 2
                # |M(x) - V - (x - xc) G| <= rad V + hx rad G + hx^2/2 sup |M''|  (Taylor, x in piece)
                E[a][b] = ((LAM * (v0hi - v0lo) + (v1hi - v1lo)) / 2
                           + hx * (LAM * (g0hi - g0lo) + (g1hi - g1lo)) / 2
                           + hx * hx / 2 * (LAM * s0 + s1))
                M0f[a][b] = (C0[a][b][0][0][j] + C0[a][b][0][1][j]) / 2
        try:
            Wf = np.linalg.inv(np.linalg.cholesky(M0f))
        except np.linalg.LinAlgError:
            continue
        W = [[Fr(float(Wf[a][b])) for b in range(4)] for a in range(4)]
        WA = [[abs(v) for v in r] for r in W]
        WE = [[sum(WA[a][k] * E[k][b] for k in range(4)) for b in range(4)] for a in range(4)]
        F2 = sum(sum(WE[a][k] * WA[b][k] for k in range(4)) ** 2 for a in range(4) for b in range(4))
        rho = Fr(math.sqrt(float(F2)) * (1 + 1e-6) + 1e-300)
        if rho * rho < F2:
            continue
        good = True
        for sg in (1, -1):                  # the affine pencil V + s G at both ends s = +-hx
            Ms = [[V[a][b] + sg * hx * G[a][b] for b in range(4)] for a in range(4)]
            WM = [[sum(W[a][k] * Ms[k][b] for k in range(4)) for b in range(4)] for a in range(4)]
            A = [[sum(WM[a][k] * W[b][k] for k in range(4)) - (rho if a == b else 0) for b in range(4)]
                 for a in range(4)]
            if not ldl_pd(A):
                good = False
                break
        ok[j] = good
    return ok


# ---------------------------------------------------------------------------------------------
# [1] cover of beta in [-1, 0]
# ---------------------------------------------------------------------------------------------
G1 = math.sqrt(5) - 1
X_NEG = math.nextafter(math.nextafter(math.exp(G1), math.inf), math.inf)
E1 = exp_iv(Iv(1) * (S5 - 1))                           # encloses e^{g1}
assert Fr(X_NEG) > E1.hi
print(f"[1] COVER: x in [1, {X_NEG:.12f}] contains e^(-beta(sqrt5-1)) for every beta in [-1, 0] "
      "(exact: X_NEG > e^(g1) with the Q166 exp enclosure)")

# ---------------------------------------------------------------------------------------------
# [2] chi^2 contraction 39/40 on x in [1, X_NEG]
# ---------------------------------------------------------------------------------------------
t0 = time.time()
K0 = 512
edges = np.exp(np.linspace(0.0, math.log(X_NEG), K0 + 1))
edges[0], edges[-1] = 1.0, X_NEG
ta, tb = edges[:-1].copy(), edges[1:].copy()
assert np.all(ta < tb) and ta.min() == 1.0 and tb.max() == X_NEG
npieces, rounds = 0, 0
while ta.size:
    rounds += 1
    assert rounds < 30 and ta.size < 100000, "chi^2 contraction certificate failed to converge"
    ok = certify2(ta, tb, LAM_NEG)
    npieces += int(ok.sum())
    fa, fb = ta[~ok], tb[~ok]
    mid = np.sqrt(fa * fb)
    assert np.all((mid > fa) & (mid < fb))
    ta, tb = np.concatenate([fa, mid]), np.concatenate([mid, fb])
print(f"[2] THEOREM (chi^2 contraction, every real beta in [-1, 0]): (39/40) M0(x) - M1(x) is positive "
      f"definite for every x in [1, X_NEG]: {npieces} x-pieces ({rounds} rounds, {time.time() - t0:.1f} s), each "
      "by a second-order Taylor enclosure, an affine-pencil endpoint test and exact Fraction LDL^T. "
      "Hence chi2(LTw || L pi_beta) <= (39/40) chi2(Lw || L pi_beta), equality only at w = pi_beta")

# ---------------------------------------------------------------------------------------------
# [3] local KL corollary on [-1, 0]
# ---------------------------------------------------------------------------------------------
r = R_LOC
CL = LAM_NEG * (Fr(1, 2) + r / (6 * (1 - r))) - (Fr(1, 2) - r / 6)
assert CL < 0
print(f"[3] COROLLARY (local KL second law, every beta in [-1, 0]): if max_k |w_k/pi_k - 1| <= {r} then "
      f"Dt(Tw) - Dt(w) <= ({CL}) chi2(Lw || L pi_beta) = {float(CL):.6f} chi2 < 0 unless w = pi_beta "
      "(Q169 [3] argument with the [2] rate)")


# ---------------------------------------------------------------------------------------------
# [4] rigorous sharpness at beta = -1 and beta = -5
# ---------------------------------------------------------------------------------------------
def sharp_lower(xv, lam):
    """True iff y^T (lam M0 - M1) y < 0 rigorously at x = xv for the float top eigenvector y."""
    M0p, M1p = h9["Mjets"](np.array([xv]), np.array([xv]))
    fm = lambda M: np.array([[(M[a][b][0][0][0] + M[a][b][0][1][0]) / 2 for b in range(4)] for a in range(4)])
    ev, evec = np.linalg.eig(np.linalg.solve(fm(M0p), fm(M1p)))
    yv = np.real(evec[:, int(np.argmax(ev.real))])
    qf = C(0, (1,))
    for a in range(4):
        for b in range(4):
            ent = sub(mul(C(lam, (1,)), M0p[a][b][0]), M1p[a][b][0])
            qf = add(qf, mul(mul(C(yv[a], (1,)), C(yv[b], (1,))), ent))
    return qf[1][0] < 0


# x must be an exact float with x = e^{-beta g1} enclosed: use the exp enclosure and test both ends
for bneg, lam in ((1, Fr(973, 1000)), (5, Fr(9998, 10000))):
    Ex = exp_iv(Iv(bneg) * (S5 - 1))
    for xv in (float(Ex.lo), float(Ex.hi)):
        assert sharp_lower(xv, lam), f"sharpness failed at beta = -{bneg}"
# the ratio is evaluated at floats within 1 ulp-scale of e^{bneg g1}; state it at those x
prof = [(bb, h9["lam_float"](math.exp(-G1 * bb))) for bb in (0, -0.25, -0.5, -0.75, -0.907, -1, -2, -3, -5)]
print("[4] SHARPNESS (rigorous at x = float enclosure ends of e^{g1}, e^{5 g1}): sharp chi^2 ratio > 0.973 at "
      "beta = -1 and > 0.9998 at beta = -5. Float profile: "
      + ", ".join(f"beta={bb}: {v:.6f}" for bb, v in prof))

# ---------------------------------------------------------------------------------------------
# [5] Q168 D rise point is outside the local neighbourhood
# ---------------------------------------------------------------------------------------------
w_D = [Fr(v, 10 ** 5) for v in (2856, 23631, 8491, 65022, 0)]
assert sum(w_D) == 1 and w_D[4] == 0
print(f"[5] CONSISTENCY: the Q168 D rise point (beta = -227/250) has w_4 = 0, so max_k |w_k/pi_k - 1| = 1 > {r}; "
      "the beta_c failure of the global KL law is a far-field effect, while [2]-[3] hold through beta_c")

# ---------------------------------------------------------------------------------------------
# [6] (--kl A B) KL slab cover on [A, B] within [-1, 0], using the Q172 box test with rate 39/40
# ---------------------------------------------------------------------------------------------
if KL_MODE:
    i = sys.argv.index("--kl")
    A, B = Fr(sys.argv[i + 1]), Fr(sys.argv[i + 2])
    W0 = Fr(sys.argv[i + 3]) if len(sys.argv) > i + 3 else Fr(1, 256)
    assert -1 <= A < B <= 0
    g = h72
    # use Q172's own interval class throughout (h9 and Q172 hold separate imports of the Q166 Iv class)
    Iv, S5, exp_iv = g["Iv"], g["S5"], g["exp_iv"]
    I0, I1, L_IV, tup, make_grid = g["I0"], g["I1"], g["L_IV"], g["tup"], g["make_grid"]
    weights, neg_def, centred, upf, dnf = g["weights"], g["neg_def"], g["centred"], g["upf"], g["dnf"]

    def objects_neg(b1, b2):
        """Interval T, pi, LT, q valid for every real beta in [b1, b2], -1 <= b1 < b2 <= 0."""
        b1, b2 = Fr(b1), Fr(b2)
        assert -1 <= b1 < b2 <= 0
        Ylo = exp_iv(Iv(-b2) * (S5 - 1))
        Yhi = exp_iv(Iv(-b1) * (S5 - 1))
        x = Iv(Ylo.lo, Yhi.hi)                          # x = e^{-beta g1} = e^{|beta| g1}
        dn = (x + 1).inv()
        upr = 1 - dn
        T = [[I0] * 5 for _ in range(5)]
        for c in range(5):
            for c2 in range(5):
                if c2 != c and N[c][c2] and LEV[c2] != LEV[c]:
                    T[c2][c] = Iv(DT * N[c][c2]) * (dn if LEV[c2] < LEV[c] else upr)
            T[c][c] = 1 - sum((T[c2][c] for c2 in range(5) if c2 != c), I0)
            assert T[c][c].lo > 0
        pi = []
        for c in range(5):
            s = I0
            for k in range(5):
                d = LEV[k] - LEV[c]
                xp = I1 if d == 0 else (x if d == 1 else (x * x if d == 2 else (x.inv() if d == -1 else (x * x).inv())))
                s = s + Iv(Fr(size[k], size[c])) * xp
            pi.append(s.inv())
        LT = [[sum((L_IV[i][k] * T[k][j] for k in range(5)), I0) for j in range(5)] for i in range(5)]
        q = [sum((L_IV[i][k] * pi[k] for k in range(5)), I0) for i in range(5)]
        return T, pi, LT, q

    def setup_neg(b1, b2):
        T, PI, LT, q = objects_neg(b1, b2)
        R = [[tup(L_IV[i][k + 1] - L_IV[i][0]) for k in range(4)] for i in range(5)]
        RP = [[tup(LT[i][k + 1] - LT[i][0]) for k in range(4)] for i in range(5)]
        QF = [tup(v) for v in q]
        PIF = [tup(v) for v in PI]
        tmax = max(upf(1 / QF[i][0]) for i in range(5))
        return dict(R=R, RP=RP, QF=QF, PIF=PIF, G=make_grid(tmax))

    def run_bb(S, maxboxes):
        """Q172 run_bb with the chi2 test at the [2] rate 39/40 (valid on [-1, 0])."""
        PIF = S["PIF"]
        root = [(dnf(-PIF[k + 1][1]), upf(1 - PIF[k + 1][0])) for k in range(4)]
        st = {"boxes": 0, "neg": 0, "def": 0, "chi2": 0, "outside": 0}
        stack = [root]
        while stack:
            box = stack.pop()
            st["boxes"] += 1
            assert st["boxes"] < maxboxes, "branch-and-bound did not finish"
            lo_sum = 0.0
            for b in box:
                lo_sum = dnf(lo_sum + b[0])
            if lo_sum > PIF[0][1]:
                st["outside"] += 1
                continue
            ap, am, umax, lmin = weights(S, box)
            if Fr(umax) * LAM_NEG < Fr(lmin):
                st["chi2"] += 1
                continue
            if all(b[0] <= 0.0 <= b[1] for b in box):
                if neg_def(S, ap, am):
                    st["def"] += 1
                    continue
                k = max(range(4), key=lambda j: box[j][1] - box[j][0])
            else:
                ub, sc = centred(S, ap, am, box)
                if ub < 0:
                    st["neg"] += 1
                    continue
                k = max(range(4), key=lambda j: sc[j])
            assert box[k][1] - box[k][0] > 1e-12, f"stalled at {box}"
            mid = (box[k][0] + box[k][1]) / 2
            b1, b2 = list(box), list(box)
            b1[k], b2[k] = (box[k][0], mid), (mid, box[k][1])
            stack.append(b1)
            stack.append(b2)
        return st

    todo, done, missed = [], [], []
    a = A
    while a < B:
        todo.append((a, min(a + W0, B)))
        a = min(a + W0, B)
    todo.reverse()
    while todo:
        b1, b2 = todo.pop()
        t0 = time.time()
        try:
            st = run_bb(setup_neg(b1, b2), 2_500_000)
            done.append((b1, b2))
            print(f"    slab [{b1}, {b2}] CERTIFIED: {st['boxes']} boxes, {time.time() - t0:.0f} s", flush=True)
        except AssertionError as e:
            print(f"    slab [{b1}, {b2}] not certified ({str(e)[:60]}), {time.time() - t0:.0f} s", flush=True)
            if b2 - b1 > Fr(1, 8192):
                m = (b1 + b2) / 2
                todo.append((m, b2))
                todo.append((b1, m))
            else:
                missed.append((b1, b2))
    print(f"[6] KL COVER of [{A}, {B}]: {len(done)} slabs certified, {len(missed)} uncovered: "
          + ", ".join(f"[{a}, {b}]" for a, b in missed))
    assert not missed, "cover incomplete"
    print(f"[6] THEOREM: for every real beta in [{A}, {B}] and every orbit-invariant start, Dt(Tw) <= Dt(w), "
          "equality only at pi_beta")
print(f"ALL CHECKS PASSED: Q173 ({time.time() - T_START:.0f} s)")
