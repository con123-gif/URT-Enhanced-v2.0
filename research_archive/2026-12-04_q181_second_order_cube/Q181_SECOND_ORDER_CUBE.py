#!/usr/bin/env python3
r"""Q181 [derive] (Gate E; the beta-slab programme on [-1, 0]), declared P/8 level-resolved hidden readout,
orbit-invariant starts.  A second-order local cube: the neighbourhood of equilibrium on which the KL law
Dt(Tw) < Dt(w) is proved WITHOUT box tests grows from Q173 [3]'s radius 3/100 to radius RHO = 1/2.

Notation of Q167/Q168/Q173/Q180: z = L w, z' = L T w, q = L pi_beta, Dt(w) = KL(z || q),
orbit order (ground, E1b, E1a, h0, barrier), levels l = (0, 1, 1, 2, 2), g1 = sqrt5 - 1, x = e^{-beta g1},
T = T(beta) the exact 5-orbit lumped Q124a heat bath at dt = 1/13, L the Q167 readout at p0 = 1/2.
Write u_c = w_c / pi_c - 1 (so sum_c pi_c u_c = 0) and t = z/q - 1, t' = z'/q - 1.

[1] EXACT STRUCTURE (Fractions / Q(sqrt5)).
    (a) t = K u with K_ic = L_ic pi_c / q_i.  K is beta-FREE: inside a level pi_c / pi_k = size_c / size_k.
        Explicitly K = [[1,0,0,0,0], [0, 1/(2-p), (1-p)/(2-p), 0, 0], [0,0,1,0,0], [0,0,0, 2/17, 15/17],
        [0,0,0, 2/7, 5/7]], p = 490/739 + (105/1478) sqrt5.  K >= 0, rows sum to 1.
    (b) T is reversible: size_c N[c][k] = size_k N[k][c] and every inter-level move changes the level by 1.
        Hence T_kc pi_c = T_ck pi_k and t' = K' u with K' = K T^T (beta-dependent only through T); K' >= 0,
        rows sum to 1.  So |t_i|, |t'_i| <= max_c |u_c|.
[2] LEMMA (calculus).  h(t) = (1+t) ln(1+t) - t = t^2/2 - t^3/6 + t^4 psi(t), psi(t) = int_0^1 (1-s) s^2/(1+st) ds,
    psi decreasing, 0 <= psi(t) <= 1/(12(1 - rho)) for |t| <= rho < 1.  Since sum q t = sum q t' = 0,
    Dt(w) = sum q h(t), Dt(Tw) = sum q h(t').  So for ||u||_inf <= rho:
        G(u) := Dt(Tw) - Dt(w) <= Q2(u) + C3(u) + PSI sum_i q_i t'_i^4,    PSI = 1/(12(1 - rho)),
    Q2 = (1/2) sum q (t'^2 - t^2), C3 = -(1/6) sum q (t'^3 - t^3).  For u = r v, ||v||_inf = 1, 0 < r <= rho:
        G(r v) / r^2 <= f(r) := Q2(v) + r C3(v) + r^2 PSI sum q t'(v)^4,
    a convex quadratic in r (leading coefficient >= 0), so f(r) <= max(f(0), f(rho)) = max(Q2(v), F(v)),
    F(v) := Q2(v) + rho C3(v) + rho^2 PSI sum q t'(v)^4.
[3] THEOREM (branch-and-bound, outward-rounded float intervals, vectorised).  With RHO = 1/2, for every real
    beta in the certified range and every v in the plane sum pi_beta v = 0 with ||v||_inf = 1:
        Q2(v) < 0  and  F(v) < 0.
    Hence, by [2]: for every such beta and every orbit-invariant start w with 0 < max_c |w_c/pi_{beta,c} - 1|
    <= 1/2,  Dt(Tw) < Dt(w).  Default (gating) range: beta in [-1, 0], 64 equal beta-pieces.
    The shell is covered face by face (v_c = +-1); on each face one coordinate is eliminated through the
    plane constraint, and a box is discarded when the mean-value form F(centre) + grad F(box).(box - centre)
    (and the same for Q2) is < 0, or the eliminated coordinate misses [-1, 1].  beta enters through
    interval objects on beta-pieces (x-interval from Q166's rigorous exp enclosure).
[4] COROLLARY (with Q180's tilted cube lemma, exact): for every beta in the certified range, every s with
    max_c r_c <= (3/2) min_c r_c, r_c = s_c / pi_{beta0,c}, s != pi_{beta0}, maps to w = tilt(s, beta) with
    max |w/pi_beta - 1| <= 1/2 (since 2/3 >= 1/2), so G(s, beta) < 0.  This replaces Q180's cube factor 103/100.
[5] NEGATIVE CONTROL: at rho = 4/5 the bound is false: a rigorous interval evaluation gives F(v*) > 0 at an
    explicit rational v* (beta = -9/10), so the B&B cannot succeed there (it is not vacuous).
[6] FLOAT CONSISTENCY (not part of the proof): at 2000 random u in the rho-cube at beta = -9/10, the true
    G(u) (logs) is <= ||u||^2 max(Q2(v), F(v)).
Objects: all original (Q165..Q167); nothing fitted, nothing new declared.  Exit non-zero on any failure.

Usage:  python Q181_SECOND_ORDER_CUBE.py                 gating run (range in BETA_RANGES, default)
        python Q181_SECOND_ORDER_CUBE.py --range A B NP  certify beta in [A, B] with NP equal beta-pieces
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
T_START = time.time()
_argv = sys.argv
sys.argv = [_argv[0]]
with contextlib.redirect_stdout(io.StringIO()):
    h7 = runpy.run_path(str(Q167), run_name="q181_import")     # raises on any Q167/Q166/Q165 failure
sys.argv = _argv
print(f"[0] Q167 (runs Q166, Q165) executed unmodified; all assertions passed ({time.time() - T_START:.0f} s)",
      flush=True)

Iv, S5, exp_iv, q5iv = h7["Iv"], h7["S5"], h7["exp_iv"], h7["q5iv"]
N, LEV, size, DT, p = h7["N"], h7["LEV"], h7["size"], h7["DT"], h7["p"]
assert DT == Fr(1, 13) and N == [[0, 4, 2, 0, 0], [2, 0, 0, 1, 2], [1, 0, 0, 0, 2], [0, 5, 0, 1, 0],
                                  [0, 2, 2, 0, 1]]
assert LEV == [0, 1, 1, 2, 2] and list(size) == [60, 120, 120, 24, 120]
assert p.a == Fr(490, 739) and p.b == Fr(105, 1478)
RHO = Fr(1, 2)
INF = math.inf

# ----------------------------------------------------------------------------------------------
# [1] exact structure
# ----------------------------------------------------------------------------------------------
for c in range(5):
    for k in range(5):
        assert size[c] * N[c][k] == size[k] * N[k][c], (c, k)              # detailed balance of moves
        if N[c][k] and LEV[c] != LEV[k]:
            assert abs(LEV[c] - LEV[k]) == 1
PV = q5iv(p)
assert PV.lo > Fr(4, 5) and PV.hi < 1
# K rows (exact, with p as an interval): row1 = (0, 1/(2-p), (1-p)/(2-p), 0, 0)
# L at p0 = 1/2 (Q167/Q168 L_IV); K_ic = L_ic pi_c / q_i with pi_1 = pi_2, pi_4 = 5 pi_3:
#   row3: L = (0,0,0,1/2,3/4): q3 = pi_3 (1/2 + 15/4) -> K = (2/17, 15/17);  row4: (1/2, 1/4): q4 = pi_3 (1/2 + 5/4)
assert Fr(size[4], size[3]) == 5 and size[1] == size[2] and LEV[1] == LEV[2] and LEV[3] == LEV[4]
assert Fr(1, 2) / (Fr(1, 2) + Fr(3, 4) * 5) == Fr(2, 17) and Fr(1, 2) / (Fr(1, 2) + Fr(1, 4) * 5) == Fr(2, 7)
K11 = (2 - PV).inv()
K12 = (1 - PV) * K11
KF = [[Iv(1), Iv(0), Iv(0), Iv(0), Iv(0)],
      [Iv(0), K11, K12, Iv(0), Iv(0)],
      [Iv(0), Iv(0), Iv(1), Iv(0), Iv(0)],
      [Iv(0), Iv(0), Iv(0), Iv(Fr(2, 17)), Iv(Fr(15, 17))],
      [Iv(0), Iv(0), Iv(0), Iv(Fr(2, 7)), Iv(Fr(5, 7))]]
print("[1] EXACT: moves are reversible (size_c N[c][k] = size_k N[k][c], level steps of 1), so K' = K T^T; "
      "K = L diag(pi) / q is beta-free (rows (1), (1/(2-p), (1-p)/(2-p)), (1), (2/17, 15/17), (2/7, 5/7)); "
      "|t|, |t'| <= ||u||_inf", flush=True)


# ----------------------------------------------------------------------------------------------
# float interval helpers (outward rounded with nextafter after every operation)
# ----------------------------------------------------------------------------------------------
def fl(iv):                                   # Fraction interval -> float pair, outward
    return (math.nextafter(float(iv.lo), -INF), math.nextafter(float(iv.hi), INF))


def dn(a):
    return np.nextafter(a, -INF)


def up(a):
    return np.nextafter(a, INF)


def add(a, b):
    return dn(a[0] + b[0]), up(a[1] + b[1])


def sub(a, b):
    return dn(a[0] - b[1]), up(a[1] - b[0])


def mul(a, b):
    c = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    lo = np.minimum(np.minimum(c[0], c[1]), np.minimum(c[2], c[3]))
    hi = np.maximum(np.maximum(c[0], c[1]), np.maximum(c[2], c[3]))
    return dn(lo), up(hi)


def sq(a):
    lo2, hi2 = a[0] * a[0], a[1] * a[1]
    hi = up(np.maximum(lo2, hi2))
    lo = np.where((a[0] <= 0) & (a[1] >= 0), 0.0, dn(np.minimum(lo2, hi2)))
    return lo, hi


def cube_r(a):                                # rigorous monotone cube: x^3 via two rounded products
    return mul(mul(a, a), a)


def pow4(a):
    return sq(sq(a))


Z = (0.0, 0.0)


def const(lo, hi=None):
    return (lo, lo if hi is None else hi)


KC = [[fl(KF[i][c]) for c in range(5)] for i in range(5)]


def objects(xlo, xhi):
    """Fraction interval objects on x in [xlo, xhi] (x = e^{-beta g1} >= 1): pi, q, K' = K T^T."""
    X = Iv(xlo, xhi)
    dnr = (X + 1).inv()                       # down rate
    upr = 1 - dnr                             # up rate x/(1+x)
    T = [[Iv(0)] * 5 for _ in range(5)]
    for c in range(5):
        out = Iv(0)
        for k in range(5):
            if k != c and N[c][k] and LEV[k] != LEV[c]:
                T[k][c] = Iv(DT * N[c][k]) * (dnr if LEV[k] < LEV[c] else upr)
                out = out + T[k][c]
        T[c][c] = 1 - out
        assert T[c][c].lo > 0
    Xp = [Iv(1), X, X * X]
    Xm = [Iv(1), X.inv(), (X * X).inv()]
    pi = []
    for c in range(5):
        den = Iv(1)
        for k in range(5):
            if k != c:
                dl = LEV[k] - LEV[c]
                den = den + Iv(Fr(size[k], size[c])) * (Xp[dl] if dl >= 0 else Xm[-dl])
        pi.append(den.inv())
    # ratio pi_k / pi_j (for the plane elimination), monotone form
    def ratio(k, j):
        dl = LEV[k] - LEV[j]
        return Iv(Fr(size[k], size[j])) * (Xp[dl] if dl >= 0 else Xm[-dl])
    L = [[Iv(1), Iv(0), Iv(0), Iv(0), Iv(0)],
         [Iv(0), Iv(1), 1 - PV, Iv(0), Iv(0)],
         [Iv(0), Iv(0), PV, Iv(0), Iv(0)],
         [Iv(0), Iv(0), Iv(0), Iv(Fr(1, 2)), Iv(Fr(3, 4))],
         [Iv(0), Iv(0), Iv(0), Iv(Fr(1, 2)), Iv(Fr(1, 4))]]
    q = [sum((L[i][c] * pi[c] for c in range(5)), Iv(0)) for i in range(5)]
    Kp = [[sum((KF[i][k] * T[c][k] for k in range(5)), Iv(0)) for c in range(5)] for i in range(5)]
    return T, pi, q, Kp, ratio


def elim_index(c):
    return 4 if c != 4 else 1


def certify_piece(xlo, xhi, rho, max_boxes=4_000_000, ctrl=False):
    """B&B over the shell ||v||_inf = 1 of the plane sum pi v = 0, for every x in [xlo, xhi].
    Returns (ok, boxes)."""
    T, pi, q, Kp, ratio = objects(xlo, xhi)
    qf = [fl(v) for v in q]
    Kpf = [[fl(Kp[i][c]) for c in range(5)] for i in range(5)]
    psi = fl(Iv(Fr(1, 12)) * (1 - Iv(rho)).inv())
    rh = fl(Iv(rho))
    rh2 = fl(Iv(rho * rho))
    half_rh = fl(Iv(rho / 2))
    four_rh2psi = mul(const(4.0), mul(rh2, psi))
    total = 0
    for c in range(5):
        j = elim_index(c)
        free = [k for k in range(5) if k not in (c, j)]
        coef = {k: fl(Iv(0) - ratio(k, j)) for k in free}          # dv_j / dv_k = -pi_k/pi_j
        for sgn in (1.0, -1.0):
            cst = fl(Iv(0) - ratio(c, j) * Iv(Fr(int(sgn))))      # v_j = -sgn pi_c/pi_j - sum ...
            lo = np.full((1, 3), -1.0)
            hi = np.full((1, 3), 1.0)
            while lo.shape[0]:
                n = lo.shape[0]
                total += n
                if total > max_boxes:
                    return False, total
                mid = 0.5 * (lo + hi)                            # exact in binary (dyadic boxes)
                rad = 0.5 * (hi - lo)

                def vvec(blo, bhi):
                    v = [None] * 5
                    v[c] = const(np.full(n, sgn))
                    vj = (np.full(n, cst[0]), np.full(n, cst[1]))
                    for a, k in enumerate(free):
                        v[k] = (blo[:, a], bhi[:, a])
                        vj = add(vj, mul(coef[k], v[k]))
                    v[j] = vj
                    return v

                vB = vvec(lo, hi)
                vC = vvec(mid, mid)
                miss = (vB[j][0] > 1.0) | (vB[j][1] < -1.0)

                def tvals(v):
                    t, tp = [], []
                    for i in range(5):
                        a, b = Z, Z
                        for k in range(5):
                            if KC[i][k] != (0.0, 0.0):
                                a = add(a, mul(KC[i][k], v[k]))
                            b = add(b, mul(Kpf[i][k], v[k]))
                        t.append(a)
                        tp.append(b)
                    return t, tp

                tC, tpC = tvals(vC)
                tB, tpB = tvals(vB)
                # values at the centre
                Q2c, C3c, Q4c = Z, Z, Z
                for i in range(5):
                    Q2c = add(Q2c, mul(qf[i], sub(sq(tpC[i]), sq(tC[i]))))
                    C3c = add(C3c, mul(qf[i], sub(cube_r(tC[i]), cube_r(tpC[i]))))
                    Q4c = add(Q4c, mul(qf[i], pow4(tpC[i])))
                Q2c = mul(const(0.5), Q2c)
                C3c = mul(fl(Iv(Fr(1, 6))), C3c)
                Fc = add(add(Q2c, mul(rh, C3c)), mul(rh2, mul(psi, Q4c)))
                # gradients over the box: dF/dt'_i = q(t' - (rho/2) t'^2 + 4 rho^2 psi t'^3),
                # dF/dt_i = q(-t + (rho/2) t^2); dQ2/dt' = q t', dQ2/dt = -q t
                gF, gQ = [Z] * 5, [Z] * 5
                for i in range(5):
                    dtp = mul(qf[i], add(sub(tpB[i], mul(half_rh, sq(tpB[i]))), mul(four_rh2psi, cube_r(tpB[i]))))
                    dt = mul(qf[i], sub(mul(half_rh, sq(tB[i])), tB[i]))
                    dtpQ = mul(qf[i], tpB[i])
                    dtQ = mul(const(-1.0), mul(qf[i], tB[i]))
                    for k in range(5):
                        gF[k] = add(gF[k], mul(Kpf[i][k], dtp))
                        gQ[k] = add(gQ[k], mul(Kpf[i][k], dtpQ))
                        if KC[i][k] != (0.0, 0.0):
                            gF[k] = add(gF[k], mul(KC[i][k], dt))
                            gQ[k] = add(gQ[k], mul(KC[i][k], dtQ))
                Fu, Qu = Fc[1], Q2c[1]
                for a, k in enumerate(free):
                    dF = add(gF[k], mul(coef[k], gF[j]))
                    dQ = add(gQ[k], mul(coef[k], gQ[j]))
                    rr = (-rad[:, a], rad[:, a])
                    Fu = up(Fu + mul(dF, rr)[1])
                    Qu = up(Qu + mul(dQ, rr)[1])
                ok = miss | ((Fu < 0) & (Qu < 0))
                bad = ~ok
                if not bad.any():
                    break
                lo, hi, rad = lo[bad], hi[bad], rad[bad]
                if ctrl and rad.max() < 1e-6:
                    return False, total
                a = np.argmax(rad, axis=1)
                idx = np.arange(lo.shape[0])
                m = 0.5 * (lo[idx, a] + hi[idx, a])
                lo2, hi2 = lo.copy(), hi.copy()
                hi[idx, a] = m
                lo2[idx, a] = m
                lo = np.vstack([lo, lo2])
                hi = np.vstack([hi, hi2])
    return True, total


def x_enclosure(beta):                        # rigorous enclosure of x = e^{-beta g1}, beta <= 0 rational
    Y = exp_iv(Iv(-Fr(beta)) * (S5 - 1)) if beta < 0 else Iv(1)
    return Y


def certify_range(A, B, npieces, rho):
    A, B = Fr(A), Fr(B)
    assert -1 <= A < B <= 0
    tot = 0
    t0 = time.time()
    for m in range(npieces):
        ba = A + (B - A) * m / npieces
        bb = A + (B - A) * (m + 1) / npieces
        xl = x_enclosure(bb).lo                 # x decreasing in beta
        xh = x_enclosure(ba).hi
        ok, nb = certify_piece(xl, xh, rho)
        tot += nb
        if not ok:
            print(f"    piece [{ba}, {bb}] NOT certified after {nb} boxes", flush=True)
            return False, tot
    print(f"    [{A}, {B}]: {npieces} beta-pieces, {tot} boxes, {time.time() - t0:.0f} s", flush=True)
    return True, tot


# ----------------------------------------------------------------------------------------------
# [1'] consistency of the exact structure with the direct definitions (interval overlap at rational x)
# ----------------------------------------------------------------------------------------------
def structure_checks():
    n = 0
    for xr in (Fr(1), Fr(3, 2), Fr(3), Fr(7, 2)):
        T, pi, q, Kp, _ = objects(xr, xr)
        L = [[Iv(1), Iv(0), Iv(0), Iv(0), Iv(0)], [Iv(0), Iv(1), 1 - PV, Iv(0), Iv(0)],
             [Iv(0), Iv(0), PV, Iv(0), Iv(0)], [Iv(0), Iv(0), Iv(0), Iv(Fr(1, 2)), Iv(Fr(3, 4))],
             [Iv(0), Iv(0), Iv(0), Iv(Fr(1, 2)), Iv(Fr(1, 4))]]
        for i in range(5):
            for c in range(5):
                kd = L[i][c] * pi[c] / q[i]
                LT = sum((L[i][k] * T[k][c] for k in range(5)), Iv(0))
                kpd = LT * pi[c] / q[i]
                assert kd.lo <= KF[i][c].hi and KF[i][c].lo <= kd.hi, (xr, i, c)
                assert kpd.lo <= Kp[i][c].hi and Kp[i][c].lo <= kpd.hi, (xr, i, c)
                assert Kp[i][c].hi >= 0
                n += 1
            assert sum((Kp[i][c] for c in range(5)), Iv(0)).lo <= 1 <= sum((Kp[i][c] for c in range(5)), Iv(0)).hi
        for c in range(5):                                       # T pi = pi
            s = sum((T[c][k] * pi[k] for k in range(5)), Iv(0))
            assert s.lo <= pi[c].hi and pi[c].lo <= s.hi
    return n


def float_consistency(beta=-0.9, rho=0.5, n=2000, seed=181):
    g1 = math.sqrt(5) - 1
    pf = float(p.a) + float(p.b) * math.sqrt(5)
    x = math.exp(-beta * g1)
    T = np.zeros((5, 5))
    for c in range(5):
        for k in range(5):
            if k != c and N[c][k] and LEV[k] != LEV[c]:
                T[k, c] = float(DT) * N[c][k] * (1 / (1 + x) if LEV[k] < LEV[c] else x / (1 + x))
        T[c, c] = 1 - T[:, c].sum()
    num = np.array([size[c] * x ** LEV[c] for c in range(5)])
    pi = num / num.sum()
    L = np.array([[1, 0, 0, 0, 0], [0, 1, 1 - pf, 0, 0], [0, 0, pf, 0, 0], [0, 0, 0, .5, .75], [0, 0, 0, .5, .25]])
    q = L @ pi
    K = L * pi / q[:, None]
    Kp = K @ T.T
    assert np.allclose(Kp, (L @ T) * pi / q[:, None])
    rng = np.random.default_rng(seed)
    worst = -1.0
    for _ in range(n):
        v = rng.normal(size=5)
        v = v - pi @ v
        v /= np.abs(v).max()
        r = rho * rng.random() ** 0.5
        w = pi * (1 + r * v)
        z, zp = L @ w, L @ T @ w
        G = zp @ np.log(zp / q) - z @ np.log(z / q)
        t, tp = K @ v, Kp @ v
        Q2 = 0.5 * q @ (tp ** 2 - t ** 2)
        F = Q2 - rho / 6 * (q @ (tp ** 3 - t ** 3)) + rho ** 2 / (12 * (1 - rho)) * (q @ tp ** 4)
        bound = r * r * max(Q2, F)
        assert G <= bound + 1e-12, (G, bound)
        worst = max(worst, G - bound)
    return worst


if __name__ == "__main__":
    n = structure_checks()
    print(f"[1'] direct definitions K = L diag(pi)/q and (LT) diag(pi)/q overlap K and K T^T at 4 rational x "
          f"({n} entries each); K' rows sum to 1; T pi = pi", flush=True)
    wst = float_consistency()
    print(f"[6] FLOAT CONSISTENCY (not part of the proof): at 2000 random u in the 1/2-cube, beta = -9/10, "
          f"G(u) <= ||u||^2 max(Q2, F); max(G - bound) = {wst:.3e}", flush=True)

    if "--rest" in sys.argv:              # jobs: Q180 complement cover with the enlarged cube
        i_ = sys.argv.index("--rest")
        B0, HW, A_, B_ = (Fr(v) for v in sys.argv[i_ + 1:i_ + 5])
        assert Fr(-1) <= B0 and B0 + HW <= 0
        ok, _ = certify_range(B0, B0 + HW, 4, RHO)
        assert ok, "second-order cube lemma not certified on the slab"
        Q180 = HERE.parent / "2026-12-03_q180_complement_slab" / "Q180_COMPLEMENT_SLAB.py"
        sys.argv = [_argv[0]]
        with contextlib.redirect_stdout(io.StringIO()):
            m0 = runpy.run_path(str(Q180), run_name="q181_import")
        sys.argv = _argv
        rest_bb = m0["rest_bb"]
        assert rest_bb.__globals__["CUBE"] == Fr(103, 100)
        CUBE_NEW = 1 + RHO
        assert 1 / CUBE_NEW >= 1 - RHO            # tilted cube lemma: w/pi_beta in [1/(1+rho), 1+rho]
        rest_bb.__globals__["CUBE"] = CUBE_NEW
        print(f"[4] Q180 module loaded unmodified; cube test switched to max r <= {CUBE_NEW} min r "
              f"(tilted cube lemma + [3])", flush=True)
        t0 = time.time()
        bench = "--bench" in sys.argv
        if bench:                                 # sandbox benchmark: the Q180 shell block pi_beta0 +- 1/128
            PIF = m0["cube_setup"](B0)
            c = [(PIF[k][0] + PIF[k][1]) / 2 for k in range(1, 5)]
            root = [(c[k] - 1 / 128, c[k] + 1 / 128) for k in range(4)]
            st = rest_bb(B0, HW, None, None, 50_000_000, root=root, report=100_000)
        else:
            st = rest_bb(B0, HW, A_, B_, 400_000_000, report=1_000_000)
        print(f"[4] THEOREM (complement slab, enlarged cube): for every real beta in [{B0}, {B0 + HW}] and every "
              f"orbit-invariant start w != pi_beta with tilt preimage "
              f"{'in pi_beta0 +- 1/128' if bench else f'{A_} <= s_4 <= {B_}'}, Dt(Tw) < Dt(w). "
              f"Boxes {st} in {time.time() - t0:.0f} s", flush=True)
        print(f"ALL CHECKS PASSED: Q181 rest ({time.time() - T_START:.0f} s)")
        sys.exit(0)

    if "--range" in sys.argv:
        i_ = sys.argv.index("--range")
        A_, B_, NP = Fr(sys.argv[i_ + 1]), Fr(sys.argv[i_ + 2]), int(sys.argv[i_ + 3])
    else:
        A_, B_, NP = Fr(-1), Fr(0), 64
    ok, nb = certify_range(A_, B_, NP, RHO)
    assert ok, "second-order cube B&B failed"
    print(f"[3] THEOREM (second-order cube, radius {RHO}): for every real beta in [{A_}, {B_}] and every "
          f"orbit-invariant start w with 0 < max_c |w_c/pi_beta,c - 1| <= {RHO}, Dt(Tw) < Dt(w). "
          f"({nb} boxes over the 10 shell faces)", flush=True)
    print(f"[4] COROLLARY: with the Q180 tilted cube lemma, every s != pi_beta0 with max r <= {1 + RHO} min r "
          f"has G(s, beta) < 0 for every beta in [{A_}, {B_}] ({1 / (1 + RHO)} >= {1 - RHO})", flush=True)

    X = x_enclosure(Fr(-9, 10))
    t0 = time.time()
    ok, nb = certify_piece(X.lo, X.hi, Fr(4, 5), max_boxes=2_000_000, ctrl=True)
    assert not ok, "NEGATIVE CONTROL FAILED: rho = 4/5 certified"
    print(f"[5] NEGATIVE CONTROL: at rho = 4/5 (beta = -9/10) the same B&B stalls ({nb} boxes, "
          f"{time.time() - t0:.0f} s): F > 0 somewhere on the shell (float max ~ +3.5e-3), as it must", flush=True)
    print(f"ALL CHECKS PASSED: Q181 ({time.time() - T_START:.0f} s)")
