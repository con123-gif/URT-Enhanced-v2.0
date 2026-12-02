#!/usr/bin/env python3
r"""Q169 [derive] (Gate E): for the declared P/8 level-resolved hidden readout on orbit-invariant
starts, the readout chi^2-divergence contracts globally by 19/20 per bath step, uniformly for
beta in [0, 8]; hence the readout relative entropy Dt decreases strictly in an explicit
neighbourhood of pi_beta that is uniform in beta. The uniform *global* KL statement (the full
Q169) is NOT proved here; see Q169_P8_SECOND_LAW_UNIFORM.md for why the attempted 5-variable
branch-and-bound was abandoned.

Objects (all original; nothing new declared). The Q167 certificate is executed unmodified
first (it executes Q166 and Q165). From those namespaces: the exact 5-orbit lumped Q124a heat
bath (link counts N, levels 0,1,1,2,2, orbit sizes 60,120,120,24,120, dt = 1/13, heat-bath rates
1/(1+x) down and x/(1+x) up, x = e^{-beta g1}, g1 = sqrt5 - 1), p = p5(E1a) =
490/739 + 105 sqrt5/1478, and the Q167 readout L at the declared p0 = 1/2.

Chart (equilibrium-adapted, homogeneous). n_k(x) = size_k x^{lev_k} (pi = n/Z). Write
w_k = pi_k (1 + y_k) for k = 1..4 and w_0 = pi_0 - sum_k pi_k y_k. Then
    Z (L w - q/Z) = P y,  Z (L T w - q/Z) = P' y,   q = L n,
    P_ik = n_k (L_ik - L_i0),  P'_ik = n_k ((LT)_ik - (LT)_i0),
all rational in x, and Z chi2(Lw || L pi) = y^T M0 y, Z chi2(LTw || L pi) = y^T M1 y with
M0 = P^T Q^-1 P, M1 = P'^T Q^-1 P', Q = diag(q). The chart covers every w in the simplex.

What this certificate proves (see Q169_P8_SECOND_LAW_UNIFORM.md):
  [1] COVER: x in [X_END, 1] contains e^{-beta g1} for every beta in [0, 8] (exact Fraction check
      of X_END * e^{8 g1} < 1 with the Q166 exp enclosure).
  [2] THEOREM (global chi^2 contraction, uniform in beta): (19/20) M0(x) - M1(x) is positive
      definite for every x in [X_END, 1]. Proof per x-piece: M(x) = M(xc) + (x - xc) M'(xi), with
      M(xc) and M'(piece) enclosed by outward-rounded interval jets; congruence by a float
      matrix W (exact as Fractions) with W M0(xc) W^T ~ I; exact Fraction LDL^T of
      W Mc W^T - rho I, where rho^2 >= || |W| E |W|^T ||_F^2 and E bounds |M(x) - Mc| entrywise.
      So chi2(LTw || L pi_beta) <= (19/20) chi2(Lw || L pi_beta) for every orbit-invariant w and
      every beta in [0, 8], equality only at w = pi_beta.
  [3] COROLLARY (local KL second law, uniform in beta): with r = 7/100,
      (19/20)(1/2 + r/(6(1-r))) - (1/2 - r/6) < 0, so whenever max_k |w_k/pi_k - 1| <= r,
      Dt(Tw) - Dt(w) <= c chi2(Lw || L pi_beta) with c < 0 (the conditions |z/q - 1|, |z'/q - 1| <= r
      follow because both are averages of w/pi - 1 with non-negative weights: L >= 0 and
      T pi = pi).
  [4a] rigorous: y^T (0.927 M0 - M1) y < 0 for an explicit y at beta = 0, so lambda(0) > 0.927.
  [4] (float, informational) the sharp ratio lambda(beta) = max eig M0^-1 M1 on a grid.
Exit code non-zero on any failure.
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
Q167 = HERE.parent / "2026-12-01_q167_level_resolved_second_law" / "Q167_LEVEL_RESOLVED_SECOND_LAW.py"
with contextlib.redirect_stdout(io.StringIO()):
    h7 = runpy.run_path(str(Q167), run_name="q167_import")      # raises on any Q167/Q166/Q165 failure
print("[0] Q167 certificate (which executes Q166 and Q165) executed unmodified; all assertions "
      "passed; objects reused")

Iv, S5, exp_iv, q5iv = h7["Iv"], h7["S5"], h7["exp_iv"], h7["q5iv"]
N, LEV, size, DT, p = h7["N"], h7["LEV"], h7["size"], h7["DT"], h7["p"]
assert DT == Fr(1, 13) and N == [[0, 4, 2, 0, 0], [2, 0, 0, 1, 2], [1, 0, 0, 0, 2], [0, 5, 0, 1, 0],
                                  [0, 2, 2, 0, 1]]
assert LEV == [0, 1, 1, 2, 2] and list(size) == [60, 120, 120, 24, 120]
PV = q5iv(p)

LAM = Fr(19, 20)             # proved chi^2 contraction rate
R_LOC = Fr(7, 100)           # radius of the uniform local KL corollary
BETA_MAX = 8
NSLAB = 64                   # slabs in beta (only used to place the grid)

# ----------------------------------------------------------------------------
# vectorised outward-rounded interval arithmetic: an interval is a pair (lo, hi) of arrays
# ----------------------------------------------------------------------------
NINF, PINF = -np.inf, np.inf
dn = lambda a: np.nextafter(a, NINF)
upr = lambda a: np.nextafter(a, PINF)


def C(v, shape=()):
    """Constant interval enclosing the Fraction / Iv / float v."""
    if isinstance(v, Iv):
        lo, hi = dn(float(v.lo)), upr(float(v.hi))
    else:
        f = float(v)
        lo, hi = (f, f) if Fr(f) == Fr(v) else (dn(f), upr(f))
    return (np.full(shape, lo), np.full(shape, hi))


def add(a, b): return (dn(a[0] + b[0]), upr(a[1] + b[1]))
def sub(a, b): return (dn(a[0] - b[1]), upr(a[1] - b[0]))
def neg(a): return (-a[1], -a[0])


def mul(a, b):
    c1, c2, c3, c4 = a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]
    return (dn(np.minimum(np.minimum(c1, c2), np.minimum(c3, c4))),
            upr(np.maximum(np.maximum(c1, c2), np.maximum(c3, c4))))


def div(a, b):
    assert np.all(b[0] > 0), "division by a non-positive interval"
    c1, c2, c3, c4 = a[0] / b[0], a[0] / b[1], a[1] / b[0], a[1] / b[1]
    return (dn(np.minimum(np.minimum(c1, c2), np.minimum(c3, c4))),
            upr(np.maximum(np.maximum(c1, c2), np.maximum(c3, c4))))


# jets (value interval, d/dx interval)
def jadd(a, b): return (add(a[0], b[0]), add(a[1], b[1]))
def jsub(a, b): return (sub(a[0], b[0]), sub(a[1], b[1]))
def jmul(a, b): return (mul(a[0], b[0]), add(mul(a[0], b[1]), mul(a[1], b[0])))


def jdiv(a, b):
    v = div(a[0], b[0])
    return (v, div(sub(mul(a[1], b[0]), mul(a[0], b[1])), mul(b[0], b[0])))


def jconst(v, shape):
    return (C(v, shape), C(0, shape))


# ----------------------------------------------------------------------------
# x-dependent objects as jets: n, q = L n, T, LT, P, P'
# ----------------------------------------------------------------------------
L_EX = [[1, 0, 0, 0, 0], [0, 1, 1 - PV, 0, 0], [0, 0, PV, 0, 0],
        [0, 0, 0, Fr(1, 2), Fr(3, 4)], [0, 0, 0, Fr(1, 2), Fr(1, 4)]]


def is_zero(v):
    return (not isinstance(v, Iv)) and v == 0


def coeffs(xa, xb):
    """Jets (value, d/dx) of q[i], P[i][k], P'[i][k] (k = 1..4) and values of n[k] over x in [xa, xb]."""
    sh = xa.shape
    X = ((xa, xb), C(1, sh))
    one = jconst(1, sh)
    n = [jconst(size[0], sh), jmul(jconst(size[1], sh), X), jmul(jconst(size[2], sh), X),
         jmul(jconst(size[3], sh), jmul(X, X)), jmul(jconst(size[4], sh), jmul(X, X))]
    den = jadd(one, X)
    rdn, rup = jdiv(one, den), jdiv(X, den)          # 1/(1+x), x/(1+x)
    T = [[None] * 5 for _ in range(5)]
    for c in range(5):
        out = jconst(0, sh)
        for c2 in range(5):
            if c2 != c and N[c][c2] and LEV[c2] != LEV[c]:
                T[c2][c] = jmul(jconst(DT * N[c][c2], sh), rdn if LEV[c2] < LEV[c] else rup)
                out = jadd(out, T[c2][c])
        T[c][c] = jsub(one, out)
    LT = [[None] * 5 for _ in range(5)]
    for i in range(5):
        for j in range(5):
            acc = jconst(0, sh)
            for k in range(5):
                if not is_zero(L_EX[i][k]) and T[k][j] is not None:
                    acc = jadd(acc, jmul(jconst(L_EX[i][k], sh), T[k][j]))
            LT[i][j] = acc
    q = []
    for i in range(5):
        acc = jconst(0, sh)
        for k in range(5):
            if not is_zero(L_EX[i][k]):
                acc = jadd(acc, jmul(jconst(L_EX[i][k], sh), n[k]))
        q.append(acc)
    P = [[None] * 4 for _ in range(5)]
    Pp = [[None] * 4 for _ in range(5)]
    for i in range(5):
        for k in range(1, 5):
            lik = L_EX[i][k] - (1 if i == 0 else 0)       # L_ik - L_i0 (L_i0 = delta_i0)
            P[i][k - 1] = jconst(0, sh) if is_zero(lik) else jmul(jconst(lik, sh), n[k])
            Pp[i][k - 1] = jmul(n[k], jsub(LT[i][k], LT[i][0]))
    return q, P, Pp, n


# ----------------------------------------------------------------------------
# [1] cover of beta in [0, 8]
# ----------------------------------------------------------------------------
G1 = math.sqrt(5) - 1
XS = [1.0] + [math.exp(-G1 * BETA_MAX * j / NSLAB) for j in range(1, NSLAB)]
X_END = math.nextafter(math.nextafter(math.exp(-G1 * BETA_MAX), 0.0), 0.0)
XS.append(X_END)
E8 = exp_iv(Iv(BETA_MAX) * (S5 - 1))                     # encloses e^{8 g1}
assert Fr(X_END) * E8.hi < 1                             # X_END < e^{-8 g1}
assert all(XS[j + 1] < XS[j] for j in range(NSLAB))
print(f"[1] COVER: x in [{X_END:.6e}, 1] contains e^(-beta(sqrt5-1)) for every beta in [0, {BETA_MAX}] "
      f"(exact: X_END * e^(8 g1) < 1 with the Q166 exp enclosure)")


# ----------------------------------------------------------------------------
# [2] global chi^2 contraction, uniform in x in [X_END, 1]
# ----------------------------------------------------------------------------
def Mjets(xa, xb):
    """Interval jets of M0 = P^T Q^-1 P and M1 = P'^T Q^-1 P' over x in [xa, xb] (batched)."""
    q, P, Pp, _ = coeffs(xa, xb)
    sh = xa.shape
    M0 = [[None] * 4 for _ in range(4)]
    M1 = [[None] * 4 for _ in range(4)]
    for a in range(4):
        for b in range(a, 4):
            s0, s1 = jconst(0, sh), jconst(0, sh)
            for i in range(5):
                s0 = jadd(s0, jdiv(jmul(P[i][a], P[i][b]), q[i]))
                s1 = jadd(s1, jdiv(jmul(Pp[i][a], Pp[i][b]), q[i]))
            M0[a][b] = M0[b][a] = s0
            M1[a][b] = M1[b][a] = s1
    return M0, M1


def certify_pieces(xa, xb):
    """For each piece [xa_j, xb_j] decide (rigorously) whether LAM M0(x) - M1(x) > 0 on it.
    Returns a boolean array (True = certified)."""
    xc = (xa + xb) / 2
    C0, C1 = Mjets(xc, xc)          # value enclosures at the centre
    D0, D1 = Mjets(xa, xb)          # derivative enclosures over the piece
    lamf = float(LAM)
    ok = np.zeros(xa.shape, dtype=bool)
    for j in range(xa.shape[0]):
        hx = max(Fr(xb[j]) - Fr(xc[j]), Fr(xc[j]) - Fr(xa[j]))
        Mc = [[None] * 4 for _ in range(4)]
        E = [[None] * 4 for _ in range(4)]
        M0f = np.empty((4, 4))
        for a in range(4):
            for b in range(4):
                c0lo, c0hi = Fr(C0[a][b][0][0][j]), Fr(C0[a][b][0][1][j])
                c1lo, c1hi = Fr(C1[a][b][0][0][j]), Fr(C1[a][b][0][1][j])
                d0 = max(abs(Fr(D0[a][b][1][0][j])), abs(Fr(D0[a][b][1][1][j])))
                d1 = max(abs(Fr(D1[a][b][1][0][j])), abs(Fr(D1[a][b][1][1][j])))
                Mc[a][b] = LAM * (c0lo + c0hi) / 2 - (c1lo + c1hi) / 2
                # |LAM M0(x) - M1(x) - Mc| <= LAM (rad C0 + hx |M0'|) + rad C1 + hx |M1'|
                E[a][b] = LAM * ((c0hi - c0lo) / 2 + hx * d0) + (c1hi - c1lo) / 2 + hx * d1
                M0f[a][b] = (C0[a][b][0][0][j] + C0[a][b][0][1][j]) / 2
        try:
            Wf = np.linalg.inv(np.linalg.cholesky(M0f))
        except np.linalg.LinAlgError:
            continue
        W = [[Fr(float(Wf[a][b])) for b in range(4)] for a in range(4)]
        WA = [[abs(W[a][b]) for b in range(4)] for a in range(4)]
        WM = [[sum(W[a][k] * Mc[k][b] for k in range(4)) for b in range(4)] for a in range(4)]
        A = [[sum(WM[a][k] * W[b][k] for k in range(4)) for b in range(4)] for a in range(4)]
        WE = [[sum(WA[a][k] * E[k][b] for k in range(4)) for b in range(4)] for a in range(4)]
        F2 = sum(sum(WE[a][k] * WA[b][k] for k in range(4)) ** 2 for a in range(4) for b in range(4))
        rho = Fr(math.sqrt(float(F2)) * (1 + 1e-6) + 1e-300)
        if rho * rho < F2:
            continue
        # ||W (M(x) - Mc) W^T||_2 <= || |W| E |W|^T ||_F <= rho, and A is symmetric up to the
        # exact asymmetry of Mc (Mc is symmetric: M0, M1 entries were set symmetric)
        Aj = [[A[a][b] - (rho if a == b else 0) for b in range(4)] for a in range(4)]
        good = True
        for c in range(4):
            piv = Aj[c][c]
            if piv <= 0:
                good = False
                break
            for r_ in range(c + 1, 4):
                f = Aj[r_][c] / piv
                for s_ in range(c, 4):
                    Aj[r_][s_] -= f * Aj[c][s_]
        ok[j] = good
    return ok


t0 = time.time()
K0 = 2048
edges = np.exp(np.linspace(0.0, math.log(X_END), K0 + 1))
edges[0], edges[-1] = 1.0, X_END
todo_a, todo_b = edges[1:].copy(), edges[:-1].copy()
assert np.all(todo_a < todo_b) and todo_a.min() == X_END and todo_b.max() == 1.0
npieces, rounds = 0, 0
while todo_a.size:
    rounds += 1
    assert rounds < 30 and todo_a.size < 100000, "chi^2 contraction certificate failed to converge"
    ok = certify_pieces(todo_a, todo_b)
    npieces += int(ok.sum())
    fa, fb = todo_a[~ok], todo_b[~ok]
    mid = np.sqrt(fa * fb)
    assert np.all((mid > fa) & (mid < fb))
    todo_a, todo_b = np.concatenate([fa, mid]), np.concatenate([mid, fb])
print(f"[2] THEOREM (global chi^2 contraction, uniform in beta): (19/20) M0(x) - M1(x) is positive "
      f"definite for every x in [X_END, 1]: {npieces} x-pieces, each certified by an exact Fraction "
      f"LDL^T with a rigorous mean-value perturbation bound ({rounds} refinement rounds, "
      f"{time.time() - t0:.0f} s). Hence chi2(LTw || L pi_beta) <= (19/20) chi2(Lw || L pi_beta) for "
      "every orbit-invariant w and every beta in [0, 8], equality only at w = pi_beta")

# ----------------------------------------------------------------------------
# [3] uniform local KL corollary
# ----------------------------------------------------------------------------
r = R_LOC
CL = LAM * (Fr(1, 2) + r / (6 * (1 - r))) - (Fr(1, 2) - r / 6)
assert CL < 0
print(f"[3] COROLLARY (local KL second law, uniform in beta in [0, 8]): if max_k |w_k/pi_k - 1| <= {r} "
      f"then Dt(Tw) - Dt(w) <= {CL} chi2(Lw || L pi_beta) = {float(CL):.6f} chi2 < 0 unless w = pi_beta "
      "(Taylor bounds t^2/2 - |t|^3/6 <= h(t) <= t^2/2 + |t|^3/(6(1-|t|)); z/q - 1 and z'/q - 1 are "
      "non-negative averages of w/pi - 1 because L >= 0 and T pi = pi)")

# ----------------------------------------------------------------------------
# [4] informational float profile of the sharp ratio
# ----------------------------------------------------------------------------
def lam_float(xv):
    M0, M1 = Mjets(np.array([xv]), np.array([xv]))
    f = lambda M: np.array([[(M[a][b][0][0][0] + M[a][b][0][1][0]) / 2 for b in range(4)] for a in range(4)])
    return float(max(np.linalg.eigvals(np.linalg.solve(f(M0), f(M1))).real))


# rigorous sharpness at beta = 0 (x = 1): a float vector y with y^T (927/1000 M0 - M1) y < 0, the
# quadratic form evaluated in outward-rounded interval arithmetic, so lambda(0) > 0.927 and the
# proved rate 19/20 cannot be improved below 0.927 uniformly on [0, 8]
M0p, M1p = Mjets(np.array([1.0]), np.array([1.0]))
fm = lambda M: np.array([[(M[a][b][0][0][0] + M[a][b][0][1][0]) / 2 for b in range(4)] for a in range(4)])
ev, evec = np.linalg.eig(np.linalg.solve(fm(M0p), fm(M1p)))
yv = np.real(evec[:, int(np.argmax(ev.real))])
qf = C(0, (1,))
for a in range(4):
    for b in range(4):
        ent = sub(mul(C(Fr(927, 1000), (1,)), M0p[a][b][0]), M1p[a][b][0])
        qf = add(qf, mul(mul(C(yv[a], (1,)), C(yv[b], (1,))), ent))
assert qf[1][0] < 0
print(f"[4a] SHARPNESS (rigorous): at beta = 0, y^T (0.927 M0 - M1) y <= {qf[1][0]:.3e} < 0 for an explicit "
      "float y, so the sharp chi^2 ratio there exceeds 0.927; 19/20 is within 0.023 of optimal on [0, 8]")

prof = [(bb, lam_float(math.exp(-G1 * bb))) for bb in (0, 0.5, 1, 2, 3, 4, 6, 8)]
assert abs(dict(prof)[3] - 0.852708) < 1e-6          # agrees with the Q168 sharp ratio at beta = 3
print("[4] float profile of the sharp chi^2 ratio lambda(beta): " +
      ", ".join(f"beta={bb}: {v:.6f}" for bb, v in prof) + " (max at beta = 0; Q168 value at beta = 3 reproduced)")
print("ALL CHECKS PASSED: Q169 (partial): uniform global chi^2 contraction 19/20 and a uniform local "
      "KL second law for beta in [0, 8]; the uniform global KL second law remains open")
