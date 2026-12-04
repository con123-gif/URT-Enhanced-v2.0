#!/usr/bin/env python3
"""s3.channel_resolved_susceptibility -- exact certificate (runs from its own folder, exits non-zero on failure).

Proves, exactly (integers / Fractions / sympy; no floating point anywhere in a check):
  Part 0  provenance: D0 is Q64-selected; P3, P5 are the two copies of the A5 irrep 4; M, H, Abar are A5-equivariant.
  Part 1  the native hidden source on K_c = H + c*Abar (selected D0): U_h isometric on the hidden 8; P5 source in
          Walsh 2 with Abar = 4/3; P3 source in Walsh 3 on the quadratic (Abar-27/20)(Abar-33/20) = 0, equal split;
          the two channels are decoupled (S5^T S3 = S5^T Abar S3 = 0).
  Part 2  for every c >= 0:  U^T K_c^+ U on the hidden 8 = y3(c) P3 + y5(c) P5, with
          y5 = 3/(4(c+12)),  y3 = 10/(360+27c) + 10/(360+33c),
          rho(c) = y5/y3 = 9/8 - 9c^2/(800(c+12)^2) = 27(3c+40)(11c+120)/(800(c+12)^2),
          rho'(c) = -27c/(100(c+12)^3);  rho(0) = 9/8, rho -> 891/800 (c -> oo).
  Part 3  independent direct exact inversion of K_c on Walsh 2+3 at c = 0, 1, 3, 7/2 reproduces Part 2.
  Part 4  general theorem checks: static Schur reduction preserves the pencil (B*B, B*H^-1 B) as matrices; GL and
          unitary reparametrisations preserve its spectrum; traced data (m0, m-1) do not determine rho; per-channel
          normalisation moves the traced h_eff but not rho; the earlier h_eff(c) is reproduced.
"""
from __future__ import annotations

import pathlib
import sys
import time
from fractions import Fraction as Fr

import numpy as np
import sympy as sp

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hidden8 as h8  # noqa: E402
from cathedral_engine import geometry, histories  # noqa: E402

T0 = time.time()
NCHK = 0


def check(cond, msg):
    global NCHK
    if not bool(cond):
        print("FAIL:", msg)
        sys.exit(1)
    NCHK += 1
    print("  ok", msg)


def alleq(X, Y):
    return bool(np.all(X == Y))


def zero(X):
    return bool(np.all(X == 0))


N = 64
D = h8.build()
d, M, S3, S5, H, A, W = D["d"], D["M"], D["S3"], D["S5"], D["H"], D["A240"], D["W"]
P3i, P5i = D["P3i"], D["P5i"]

# ------------------------------------------------------------------------------------------------ Part 0
print("Part 0: provenance and A5 structure")
sel = histories.selected_orbit()
check(h8.D0 in sel["classes"], "D0 = (0,2,4,6,10,9) is one of the 8 Q64-selected classes (engine recomputation)")
check(alleq(P3i.dot(P3i), d * P3i) and alleq(P5i.dot(P5i), d * P5i) and zero(P3i.dot(P5i)),
      "P3, P5 are orthogonal projectors (d = %d)" % d)
check(sum(P3i[i, i] for i in range(20)) == 4 * d and sum(P5i[i, i] for i in range(20)) == 4 * d, "rank P3 = rank P5 = 4")
fperms, cperms = h8.face_permutations()
check(len(set(fperms)) == 60 and len(set(cperms)) == 60, "60 distinct rotations on faces and on codes")
chi4 = {"1": 4, "2": 0, "3": 1, "5A": -1, "5B": -1}
ok_eq, ok_chi = True, True
for (g, R), fp, cp in zip(geometry.a5_rotations(), fperms, cperms):
    fp, cp = np.array(fp), np.array(cp)
    ok_eq &= alleq(P3i[np.ix_(fp, fp)], P3i) and alleq(P5i[np.ix_(fp, fp)], P5i)
    ok_eq &= alleq(M[np.ix_(cp, fp)], M) and alleq(A[np.ix_(cp, cp)], A) and alleq(H[np.ix_(cp, cp)], H)
    cls = geometry.a5_class_of(R)
    t3 = sum(P3i[fp[i], i] for i in range(20))
    t5 = sum(P5i[fp[i], i] for i in range(20))
    ok_chi &= (t3 == chi4[cls] * d) and (t5 == chi4[cls] * d)
check(ok_eq, "P3, P5 (faces), M (codes x faces), H and Abar (codes) commute with all 60 rotations")
check(ok_chi, "character of A5 on im P3 and on im P5 is (4,0,1,-1,-1): hidden 8 = 4 (x) R^2, multiplicity space dim 2")
Pi = {k: sum(np.outer(W[:, m], W[:, m]) for m in range(N) if bin(m).count("1") == k) for k in range(7)}   # 64 Pi_k
check(all(alleq(Pi[k].dot(A), A.dot(Pi[k])) for k in range(7)), "Abar preserves every Walsh weight block")
check(all(alleq(H.dot(Pi[k]), 2 * k * (6 - k) * Pi[k]) for k in range(7)), "H = 2k(6-k) on Walsh block k")
ones = np.ones(N, dtype=np.int64).astype(object)
check(zero(H.dot(ones)) and zero(A.dot(ones)), "K_c kills the constant history for every c (K_c singular; the source avoids it)")

# ------------------------------------------------------------------------------------------------ Part 1
print("Part 1: the native hidden source on the selected dictionary")
check(alleq(S3.T.dot(S3), 2 * d * P3i) and alleq(S5.T.dot(S5), 2 * d * P5i) and zero(S3.T.dot(S5)),
      "U_h = M Ph/sqrt2 is isometric on the hidden 8: (1/2) P_s M^T M P_s' = delta_ss' P_s")
check(alleq(Pi[2].dot(S5), 64 * S5) and alleq(Pi[3].dot(S3), 64 * S3), "P5 source in Walsh 2, P3 source in Walsh 3")
check(alleq(H.dot(S5), 16 * S5) and alleq(H.dot(S3), 18 * S3), "H S5 = 16 S5, H S3 = 18 S3")
check(alleq(A.dot(S5), 320 * S5), "Abar S5 = (4/3) S5   [240 Abar S5 = 320 S5]")
AS3 = A.dot(S3)
check(zero(A.dot(AS3) - 720 * AS3 + 128304 * S3), "(Abar - 27/20)(Abar - 33/20) S3 = 0   [A^2 - 720A + 128304 on 240 Abar]")
check(not alleq(AS3, 360 * S3), "S3 is not an Abar eigenvector: the P3 source meets both Walsh-3 branches")
check(alleq(S3.T.dot(AS3), 360 * S3.T.dot(S3)), "P3 source mean of Abar = 3/2 = (27/20 + 33/20)/2: equal 2+2 split")
check(zero(S5.T.dot(AS3)) and zero(S5.T.dot(S3)), "channels decoupled: S5^T S3 = S5^T Abar S3 = 0")

# ------------------------------------------------------------------------------------------------ Part 2
print("Part 2: closed forms for every c (Krylov algebra on the checked relations)")
c, t, a, b = sp.symbols("c t a b")
quad = t**2 - 3 * t + sp.Rational(891, 400)
check(sp.Poly(quad, t).all_roots() == [sp.Rational(27, 20), sp.Rational(33, 20)], "Walsh-3 Abar branches 27/20, 33/20")
rem = sp.Poly(sp.rem(sp.expand((18 + c * t) * (a + b * t) - 1), quad, t), t)
sol = sp.solve([rem.coeff_monomial(1), rem.coeff_monomial(t)], [a, b], dict=True)[0]
y5 = 1 / (16 + sp.Rational(4, 3) * c)
y3 = sp.simplify(sol[a] + sp.Rational(3, 2) * sol[b])
check(sp.simplify(y5 - 3 / (4 * (c + 12))) == 0, "y5(c) = 3/(4(c+12))")
check(sp.simplify(y3 - (10 / (360 + 27 * c) + 10 / (360 + 33 * c))) == 0, "y3(c) = 10/(360+27c) + 10/(360+33c)")
rho = sp.simplify(y5 / y3)
check(sp.simplify(rho - (sp.Rational(9, 8) - 9 * c**2 / (800 * (c + 12)**2))) == 0, "rho = 9/8 - 9c^2/(800(c+12)^2)")
check(sp.simplify(rho - 27 * (3 * c + 40) * (11 * c + 120) / (800 * (c + 12)**2)) == 0,
      "rho = 27(3c+40)(11c+120)/(800(c+12)^2)")
check(sp.simplify(sp.diff(rho, c) + 27 * c / (100 * (c + 12)**3)) == 0, "rho'(c) = -27c/(100(c+12)^3)")
check(rho.subs(c, 0) == sp.Rational(9, 8) and sp.limit(rho, c, sp.oo) == sp.Rational(891, 800), "rho(0) = 9/8, rho(oo) = 891/800")
check(sp.simplify(rho - sp.Rational(891, 800) - sp.Rational(27, 100) * (c + 6) / (c + 12)**2) == 0,
      "rho - 891/800 = 27(c+6)/(100(c+12)^2) > 0 for c >= 0")
heff_prev = 72 * (c + 12) * (3 * c + 40) * (11 * c + 120) / (1691 * c**2 + 40800 * c + 244800)
check(sp.simplify(2 / (y5 + y3) - heff_prev) == 0, "traced h_eff = m0/m-1 = 2/(y5+y3) reproduces s3.observable_axiom_classification")


# ------------------------------------------------------------------------------------------------ Part 3
def frac_inverse_pd(K):
    """Exact Gauss-Jordan inverse of a symmetric Fraction matrix; also returns whether every pivot of the
    unpivoted elimination is positive (Sylvester / LDL^T test for positive definiteness)."""
    n = len(K)
    Mx = [list(r) + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(K)]
    pd = True
    for col in range(n):
        pv = Mx[col][col]
        pd &= pv > 0
        if pv == 0:
            return None, False
        Mx[col] = [v / pv for v in Mx[col]]
        for r in range(n):
            if r != col and Mx[r][col] != 0:
                f = Mx[r][col]
                Mx[r] = [x - f * y for x, y in zip(Mx[r], Mx[col])]
    return [r[n:] for r in Mx], pd


print("Part 3: independent direct exact inversion of K_c on Walsh 2 (+) 3")
V = [m for m in range(N) if bin(m).count("1") in (2, 3)]
Wv = W[:, V]
S8 = S3 + S5
check(alleq(Wv.dot(Wv.T).dot(S8), 64 * S8), "ran U_h|hidden8 lies in V = Walsh 2 (+) 3 (35-dim, K_c-invariant)")
Z = Wv.T.dot(S8)                                           # 35 x 20 integers
P3f, P5f = D["P3"], D["P5"]
for cv in (Fr(0), Fr(1), Fr(3), Fr(7, 2)):
    assert cv.denominator in (1, 2)
    Kc = H * 480 + A * int(cv * 2)                                                     # 480 K_c = 480 H + 2c (240 Abar)
    Kv = [[Fr(int(x), 480 * 64) for x in row] for row in Wv.T.dot(Kc).dot(Wv)]       # (Wv/8)^T K_c (Wv/8)
    Kinv, pd = frac_inverse_pd(Kv)
    check(Kinv is not None and pd, f"c = {cv}: K_c restricted to V is positive definite (all LDL pivots > 0)")
    Zf = [[Fr(int(x)) for x in row] for row in Z]
    KZ = [[sum(Kinv[i][k] * Zf[k][j] for k in range(35)) for j in range(20)] for i in range(35)]
    Yhat = [[sum(Zf[k][i] * KZ[k][j] for k in range(35)) / (2 * 64 * d * d) for j in range(20)] for i in range(20)]
    y3v, y5v = Fr(str(y3.subs(c, sp.Rational(cv.numerator, cv.denominator)))), Fr(str(y5.subs(c, sp.Rational(cv.numerator, cv.denominator))))
    target = [[y3v * P3f[i][j] + y5v * P5f[i][j] for j in range(20)] for i in range(20)]
    check(Yhat == target, f"c = {cv}: U^T K_c^+ U on hidden 8 = {y3v} P3 + {y5v} P5 exactly; rho = {y5v / y3v}")
    if cv == 1:
        Yhat1 = Yhat

# ------------------------------------------------------------------------------------------------ Part 4
print("Part 4: the general channel-resolved classification (checks of the 'if' direction and of scope)")
h = sp.symbols("h0:6")
Hg = sp.Matrix([[h[0], h[1], h[2]], [h[1], h[3], h[4]], [h[2], h[4], h[5]]])
Hinv = Hg.inv()
for k in (1, 2):
    s_, hh = list(range(k)), list(range(k, 3))
    Sch = Hg.extract(s_, s_) - Hg.extract(s_, hh) * Hg.extract(hh, hh).inv() * Hg.extract(hh, s_)
    check(sp.simplify(Hinv.extract(s_, s_) - Sch.inv()) == sp.zeros(k, k), f"(H^-1)_ss = (H/H_hh)^-1, generic symmetric 3x3, |s| = {k}")
H5 = sp.Matrix(5, 5, lambda i, j: 4 if i == j else (1 if abs(i - j) == 1 else 0))
B5 = sp.Matrix([[1, 0], [0, 1], [1, 1], [0, 0], [0, 0]])
X0, Y0 = B5.T * B5, B5.T * H5.inv() * B5
s_, hh = [0, 1, 2], [3, 4]
Hs = H5.extract(s_, s_) - H5.extract(s_, hh) * H5.extract(hh, hh).inv() * H5.extract(hh, s_)
Bs = B5.extract(s_, [0, 1])
check(Bs.T * Bs == X0 and Bs.T * Hs.inv() * Bs == Y0, "5x5 instance: static Schur reduction preserves X = B*B and Y = B*H^-1 B as matrices")
nu = sp.symbols("nu")
cp0 = sp.Poly((Y0 - nu * X0).det() / X0.det(), nu)
Tm = sp.Matrix([[2, 1], [1, 3]])
cpT = sp.Poly(((Tm.T * Y0 * Tm) - nu * (Tm.T * X0 * Tm)).det() / (Tm.T * X0 * Tm).det(), nu)
Kx = sp.Matrix(5, 5, lambda i, j: (i - j) if abs(i - j) == 1 else 0)
U = (sp.eye(5) - Kx) * (sp.eye(5) + Kx).inv()
check(U.T * U == sp.eye(5), "exact rational Cayley orthogonal U")
XU, YU = (U * B5).T * (U * B5), (U * B5).T * (U * H5 * U.T).inv() * (U * B5)
check(cpT == cp0 and XU == X0 and YU == Y0, "pencil spectrum invariant under B -> BT (GL) and (H,B) -> (UHU^T, UB)")
y3_0, y5_0 = Fr(1, 18), Fr(1, 16)
m0, mm1 = Fr(8), 4 * y3_0 + 4 * y5_0
check(mm1 == Fr(17, 36), "native c = 0: traced (m0, m-1) = (8, 17/36), rho = 9/8")
check(8 * (1 / (Fr(288, 17))) == mm1, "isotropic (H, B) = ((288/17) I_8, I_8): same (m0, m-1) = (8, 17/36) but rho = 1")
t3s, t5s = Fr(2) ** 2, Fr(1, 3) ** 2
y3_1, y5_1 = Fr(str(y3.subs(c, 1))), Fr(str(y5.subs(c, 1)))
heff_t = (4 * t3s + 4 * t5s) / (4 * t3s * y3_1 + 4 * t5s * y5_1)
check(heff_t != 2 / (y3_1 + y5_1), "per-channel rescaling (t3, t5) = (2, 1/3) changes traced h_eff at c = 1")


def fm(X, Y):
    return [[sum(x * y for x, y in zip(r, col)) for col in zip(*Y)] for r in X]


Tch = [[2 * P3f[i][j] + Fr(1, 3) * P5f[i][j] for j in range(20)] for i in range(20)]   # channel rescaling on the source
Xt = fm(fm(Tch, [[P3f[i][j] + P5f[i][j] for j in range(20)] for i in range(20)]), Tch)   # T X T, X = P8
Yt = fm(fm(Tch, Yhat1), Tch)                                                             # T Y T, Y = exact c = 1 operator
Z20 = [[Fr(0)] * 20 for _ in range(20)]
R3 = fm([[Yt[i][j] - y3_1 * Xt[i][j] for j in range(20)] for i in range(20)], P3f)
R5 = fm([[Yt[i][j] - y5_1 * Xt[i][j] for j in range(20)] for i in range(20)], P5f)
check(R3 == Z20 and R5 == Z20, "... but the rescaled pencil (TYT, TXT) still has eigenvalues y3 on im P3 and y5 on im P5: rho unchanged")

# ------------------------------------------------------------------------------------------------ values
rho1 = Fr(str(rho.subs(c, 1)))
rho_arch = Fr(15, 266) / (Fr(1, 2) * (Fr(20, 389) + Fr(20, 391)))
print("Values:")
print("  selected orbit: rho(0) = 9/8, rho(1) =", rho1, "~", "%.9f" % float(rho1), ", inf_c rho = 891/800")
print("  archived unselected-dictionary Kbar (c = 1; poles cited from the 2026-11-10 note):", rho_arch, "~", "%.9f" % float(rho_arch))
check(rho1 == Fr(152091, 135200) and rho_arch == Fr(152099, 138320), "recorded values")
print(f"PASS: s3.channel_resolved_susceptibility, {NCHK} exact checks, {time.time() - T0:.1f} s")
