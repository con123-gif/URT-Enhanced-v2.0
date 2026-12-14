#!/usr/bin/env python3
r"""s3.order1_graded_rg -- CLASSIFICATION (P3.1, Ideas ii): the order-1 graded RG on the native hidden 8.

Question (LEAD DIRECTIVE 2026-12-14 04:08): does B*K_c^-2 B add a second dimensionless invariant beyond
rho = y5/y3 on the native hidden 8?

  Part A  general theorem checks (order-1 graded RG, RGW_1): the first two Taylor coefficients of the source resolvent,
          Y0 = B*H^-1 B and Y1 = B*H^-2 B, are fixed by the order-1 reduced pair (Sigma0, Sigma1) = (H/H_hh,
          I + H_sh H_hh^-2 H_hs): (H^-2)_ss = Sigma0^-1 Sigma1 Sigma0^-1 (generic symbolic 3x3, both splits); the
          canonical realisation of any (A, Z), Z - I = C C^T, is positive definite and has order-1 pair (A, Z);
          RGW_1 is strictly weaker than static RGW_0 (same (X, Y0), different Y1); congruence B -> BT moves (X, Y0, Y1)
          by congruence; the order-1 excess Y1 - Y0 X^-1 Y0 >= 0 vanishes iff ran B is H-invariant (instances).
  Part B  the native instance (U_h, D0 = (0,2,4,6,10,9), K_c = H + c Abar on V = Walsh 2+3, from
          s3.channel_resolved_susceptibility's hidden8.py): closed forms for all c of the whole source resolvent
          B*(K_c - z)^-1 B = P5/(l5 - z) + (1/2)[1/(l+ - z) + 1/(l- - z)] P3, hence Y1 = y3^(2) P3 + y5^(2) P5;
          independent exact 35x35 inversion at c = 0, 1, 3 reproduces Y1 entry by entry (20x20 rational).
  Part C  invariants: sigma5 = 1, sigma3 = 1 + eps^2, rho = (9/8)(1 - eps^2), eps = c/(10(c+12)); the pole ratios
          l+-/l5 = (9/8)(1 +- eps); rho/(2 - sigma3) = 9/8 for every c; S_s^T (12 Abar - H) S_s = 0 (s = 3, 5);
          sigma3 is not a function of rho over the universe (two configurations, same rho, different sigma3);
          admissible rules realising rho and sigma3; the full resolvent adds nothing beyond (rho, sigma3) here.
Exit non-zero on any failure.  Exact arithmetic only (integers, Fractions, sympy rationals).
"""
from __future__ import annotations

import pathlib
import sys
import time
from fractions import Fraction as Fr

import numpy as np
import sympy as sp

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent / "2026-12-04_s3_channel_resolved_susceptibility"
sys.path.insert(0, str(SRC))
import hidden8 as h8  # noqa: E402
from cathedral_engine import histories  # noqa: E402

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


# ------------------------------------------------------------------------------------------------ Part A
print("Part A: the order-1 graded RG (general checks)")
h = sp.symbols("h0:6")
Hg = sp.Matrix([[h[0], h[1], h[2]], [h[1], h[3], h[4]], [h[2], h[4], h[5]]])
Hinv = Hg.inv()
H2 = sp.simplify(Hinv * Hinv)
for k in (1, 2):
    s_, hh = list(range(k)), list(range(k, 3))
    Hss, Hsh, Hhh = Hg.extract(s_, s_), Hg.extract(s_, hh), Hg.extract(hh, hh)
    Sig0 = Hss - Hsh * Hhh.inv() * Hsh.T
    Sig1 = sp.eye(k) + Hsh * Hhh.inv() * Hhh.inv() * Hsh.T
    check(sp.simplify(Hinv.extract(s_, s_) - Sig0.inv()) == sp.zeros(k, k)
          and sp.simplify(H2.extract(s_, s_) - Sig0.inv() * Sig1 * Sig0.inv()) == sp.zeros(k, k),
          f"generic symmetric 3x3, |s| = {k}: (H^-1)_ss = Sigma0^-1 and (H^-2)_ss = Sigma0^-1 Sigma1 Sigma0^-1")

# canonical realisation of an order-1 pair (A, Z) with Z - I = C C^T, on V_s (+) V_s, H_hh = hI, H_sh = hC
A_ = sp.Matrix([[3, 1], [1, 2]])
C_ = sp.Matrix([[1, 0], [1, 2]])
Z_ = sp.eye(2) + C_ * C_.T
hval = sp.Rational(5, 2)
Hc = sp.BlockMatrix([[A_ + hval * C_ * C_.T, hval * C_], [hval * C_.T, hval * sp.eye(2)]]).as_explicit()
Sig0c = Hc[:2, :2] - Hc[:2, 2:] * Hc[2:, 2:].inv() * Hc[2:, :2]
Sig1c = sp.eye(2) + Hc[:2, 2:] * Hc[2:, 2:].inv() ** 2 * Hc[2:, :2]
check(Hc.is_positive_definite and Sig0c == A_ and Sig1c == Z_,
      "canonical realisation [[A + hCC^T, hC], [hC^T, hI]] is positive definite with order-1 pair (A, Z = I + CC^T)")
B2 = sp.eye(2)
Bc = sp.Matrix.vstack(sp.eye(2), sp.zeros(2, 2))
Y0a, Y1a = B2.T * A_.inv() * B2, B2.T * A_.inv() ** 2 * B2                     # (A, B) alone: Z = I
Y0b, Y1b = Bc.T * Hc.inv() * Bc, Bc.T * Hc.inv() ** 2 * Bc
check(Y0a == Y0b and Y1a != Y1b and Y1b == A_.inv() * Z_ * A_.inv(),
      "RGW_1 is strictly weaker than RGW_0: (A, B) and its realisation with Z != I share (X, Y0) but not Y1")
ex_a, ex_b = Y1a - Y0a * Y0a, Y1b - Y0b * Y0b
check(ex_a == sp.zeros(2, 2) and ex_b.is_positive_definite and ex_b == A_.inv() * (Z_ - sp.eye(2)) * A_.inv(),
      "order-1 excess Y1 - Y0 X^-1 Y0 = Sigma0^-1 (Sigma1 - I) Sigma0^-1: zero iff ran B is H-invariant (here 0 vs > 0)")
Tm = sp.Matrix([[2, 1], [0, 3]])
Bt = Bc * Tm
check(Bt.T * Bt == Tm.T * (Bc.T * Bc) * Tm and Bt.T * Hc.inv() * Bt == Tm.T * Y0b * Tm
      and Bt.T * Hc.inv() ** 2 * Bt == Tm.T * Y1b * Tm,
      "N_GL: B -> BT moves (X, Y0, Y1) by one congruence T^T(.)T (orbit data unchanged)")
s_ = sp.Rational(7, 3)
check((Bc.T * (s_ * Hc).inv() * Bc) == Y0b / s_ and (Bc.T * (s_ * Hc).inv() ** 2 * Bc) == Y1b / s_**2,
      "RGi: H -> sH sends (Y0, Y1) -> (Y0/s, Y1/s^2), so y^(2)/y^2-type ratios are scale-free")

# ------------------------------------------------------------------------------------------------ Part B
print("Part B: the native hidden source (selected D0), Y1 = B* K_c^-2 B for every c")
D = h8.build()
d, M, S3, S5, H, A, W = D["d"], D["M"], D["S3"], D["S5"], D["H"], D["A240"], D["W"]
check(h8.D0 in histories.selected_orbit()["classes"], "D0 = (0,2,4,6,10,9) is a Q64-selected class (engine recomputation)")
AS3 = A.dot(S3)
check(alleq(S3.T.dot(S3), 2 * d * D["P3i"]) and alleq(S5.T.dot(S5), 2 * d * D["P5i"]) and zero(S3.T.dot(S5)),
      "U_h isometric on the hidden 8: (1/2) S_s^T S_s' = delta_ss' d^2 P_s (S_s = d M P_s)")
check(alleq(H.dot(S5), 16 * S5) and alleq(A.dot(S5), 320 * S5),
      "H S5 = 16 S5, Abar S5 = (4/3) S5: the P5 source spans a K_c-invariant space for every c (one pole, l5 = 16 + 4c/3)")
check(alleq(H.dot(S3), 18 * S3) and alleq(H.dot(AS3), 18 * AS3) and zero(A.dot(AS3) - 720 * AS3 + 128304 * S3),
      "H S3 = 18 S3, H Abar S3 = 18 Abar S3, Abar^2 S3 = 3 Abar S3 - (891/400) S3: span{S3, Abar S3} is K_c-invariant")
check(alleq(S3.T.dot(AS3), 360 * S3.T.dot(S3)) and zero(S5.T.dot(AS3)),
      "S3^T Abar S3 = (3/2) S3^T S3 (equal 2+2 split) and S5^T Abar S3 = 0")
c, z = sp.symbols("c z")
Mk = sp.Matrix([[18, -sp.Rational(891, 400) * c], [c, 18 + 3 * c]])      # K_c on (S3, Abar S3), columns = images
ab = (Mk - z * sp.eye(2)).inv() * sp.Matrix([1, 0])                       # (K - z)^-1 S3 = a S3 + b Abar S3
g3 = sp.simplify(ab[0] + sp.Rational(3, 2) * ab[1])                       # (1/2) S3^T (K-z)^-1 S3 = g3 P3
l5 = 16 + sp.Rational(4, 3) * c
lp, lm = 18 + sp.Rational(27, 20) * c, 18 + sp.Rational(33, 20) * c
check(sp.simplify(g3 - (1 / (lp - z) + 1 / (lm - z)) / 2) == 0,
      "whole resolvent, P3 channel: (1/2)S3^T (K_c - z)^-1 S3 = (1/2)[1/(l+ - z) + 1/(l- - z)] P3, "
      "l+ = 18 + 27c/20, l- = 18 + 33c/20 (equal weights)")
y3 = sp.simplify(g3.subs(z, 0))
y32 = sp.simplify(sp.diff(g3, z).subs(z, 0))
y5, y52 = 1 / l5, 1 / l5**2
check(sp.simplify(y3 - (10 / (360 + 27 * c) + 10 / (360 + 33 * c))) == 0 and sp.simplify(y5 - 3 / (4 * (c + 12))) == 0,
      "order 0 (reproduces s3.channel_resolved_susceptibility): y3 = 10/(360+27c) + 10/(360+33c), y5 = 3/(4(c+12))")
check(sp.simplify(y32 - (200 / (360 + 27 * c)**2 + 200 / (360 + 33 * c)**2)) == 0
      and sp.simplify(y52 - 9 / (16 * (c + 12)**2)) == 0,
      "order 1: Y1 = B*K_c^-2 B = y3^(2) P3 + y5^(2) P5, y3^(2) = 200/(360+27c)^2 + 200/(360+33c)^2, "
      "y5^(2) = 9/(16(c+12)^2); cross block 0 (S5 is a K_c eigenvector and S5^T S3 = S5^T Abar S3 = 0)")

V = [m for m in range(64) if bin(m).count("1") in (2, 3)]
Wv = W[:, V]
S8 = S3 + S5
check(alleq(Wv.dot(Wv.T).dot(S8), 64 * S8), "ran U_h|hidden8 lies in V = Walsh 2 (+) 3 (35-dim)")
Zs = Wv.T.dot(S8)
Zf = [[Fr(int(x)) for x in row] for row in Zs]


def frac_inverse_pd(K):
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


P3f, P5f = D["P3"], D["P5"]
for cv in (Fr(0), Fr(1), Fr(3)):
    Kc = H * 480 + A * int(cv * 2)                                                     # 480 K_c
    Kv = [[Fr(int(x), 480 * 64) for x in row] for row in Wv.T.dot(Kc).dot(Wv)]
    Kinv, pd = frac_inverse_pd(Kv)
    check(Kinv is not None and pd, f"c = {cv}: K_c on V positive definite (exact LDL pivots)")
    KZ = [[sum(Kinv[i][k] * Zf[k][j] for k in range(35)) for j in range(20)] for i in range(35)]
    Y1h = [[sum(KZ[k][i] * KZ[k][j] for k in range(35)) / (2 * 64 * d * d) for j in range(20)] for i in range(20)]
    cs = sp.Rational(cv.numerator, cv.denominator)
    a3, a5 = Fr(str(y32.subs(c, cs))), Fr(str(y52.subs(c, cs)))
    tgt = [[a3 * P3f[i][j] + a5 * P5f[i][j] for j in range(20)] for i in range(20)]
    check(Y1h == tgt, f"c = {cv}: direct exact (U^T K_c^-2 U) on hidden 8 = {a3} P3 + {a5} P5 (20x20 rational, entrywise)")

# ------------------------------------------------------------------------------------------------ Part C
print("Part C: the order-1 invariants on the native source")
rho = sp.simplify(y5 / y3)
sig3, sig5 = sp.simplify(y32 / y3**2), sp.simplify(y52 / y5**2)
eps = c / (10 * (c + 12))
check(sig5 == 1, "sigma5 = y5^(2)/y5^2 = 1 for every c (single-pole channel)")
check(sp.simplify(sig3 - (1 + eps**2)) == 0, "sigma3 = y3^(2)/y3^2 = 1 + eps^2, eps = c/(10(c+12)) in [0, 1/10)")
check(sp.simplify(rho - sp.Rational(9, 8) * (1 - eps**2)) == 0, "rho = (9/8)(1 - eps^2)  [= 9/8 - 9c^2/(800(c+12)^2)]")
check(sp.simplify(rho - sp.Rational(9, 8) * (2 - sig3)) == 0 and sp.simplify(rho + sp.Rational(9, 8) * sig3) == sp.Rational(9, 4),
      "c-free sum rule: rho = (9/8)(2 - sigma3), i.e. rho + (9/8) sigma3 = 9/4 for every c")
check(sp.simplify(lp / l5 - sp.Rational(9, 8) * (1 - eps)) == 0 and sp.simplify(lm / l5 - sp.Rational(9, 8) * (1 + eps)) == 0
      and sp.simplify((lp + lm) / (2 * l5)) == sp.Rational(9, 8),
      "pole ratios l-+/l5 = (9/8)(1 +- eps); the mean Walsh-3 pole is exactly 9/8 x l5 for every c")
check(zero(S8.T.dot(A.dot(S8) - 20 * H.dot(S8))) and not zero(A.dot(S3) - 20 * H.dot(S3)),
      "equivalently U_h^T (12 Abar - H) U_h = 0 on the hidden 8 for D0 [S8^T (240 Abar - 20 H) S8 = 0], although "
      "(12 Abar - H) S3 != 0 (the census identity: first moments only)")
check(sp.simplify(sp.diff(sig3, c) - sp.Rational(6, 25) * c / (c + 12)**3) == 0
      and sp.limit(sig3, c, sp.oo) == sp.Rational(101, 100) and sig3.subs(c, 0) == 1,
      "sigma3 strictly increasing for c > 0, sigma3(0) = 1, sigma3 -> 101/100: 1 <= sigma3 < 101/100")
# sigma3 is a new invariant over the universe: same rho, different sigma3 (diagonal two-channel configurations)
def two_channel(l5v, lpv, lmv):
    Hd = sp.diag(l5v, lpv, lmv)
    Bd = sp.Matrix([[1, 0], [0, 1 / sp.sqrt(2)], [0, 1 / sp.sqrt(2)]])
    Y0d, Y1d = Bd.T * Hd.inv() * Bd, Bd.T * Hd.inv() ** 2 * Bd
    return Y0d[0, 0] / Y0d[1, 1], Y1d[1, 1] / Y0d[1, 1] ** 2, Y1d[0, 0] / Y0d[0, 0] ** 2
r1, s31, s51 = two_channel(16, 18, 18)
r2, s32, s52 = two_channel(16, 12, 36)
check(r1 == r2 == sp.Rational(9, 8) and s31 == 1 and s32 == sp.Rational(5, 4) and s51 == s52 == 1,
      "over the universe sigma3 is not a function of rho: poles (16 | 18, 18) and (16 | 12, 36) both give rho = 9/8, "
      "sigma3 = 1 vs 5/4 (so the order-1 RG admits one more number than the static RG on two-channel sources)")
# admissible rules realising rho and sigma3 on the native source (exact c = 1 data, X = I)
c1 = 1
Y0n = sp.diag(*([y5.subs(c, c1)] * 4 + [y3.subs(c, c1)] * 4))
Y1n = sp.diag(*([y52.subs(c, c1)] * 4 + [y32.subs(c, c1)] * 4))
ev = Y0n.eigenvals()
lo, hi_ = min(ev), max(ev)
Pi_min = sp.diag(*[1 if Y0n[i, i] == lo else 0 for i in range(8)])
F_sig = (Y0n.inv() ** 2 * Y1n * Pi_min).trace() / Pi_min.trace()
check(hi_ / lo == rho.subs(c, c1) and F_sig == sig3.subs(c, c1) and Y0n * Y1n == Y1n * Y0n,
      "admissible rules F = max/min spec(X^-1 Y0) and F = tr(Y0~^-2 Y1~ Pi_min)/tr Pi_min (congruence- and scale-"
      f"invariant) return rho(1) = {rho.subs(c, c1)} and sigma3(1) = {sig3.subs(c, c1)}; Y0, Y1 commute (joint spectrum "
      "is the complete orbit invariant)")
check(sp.simplify(sp.solve(sp.Eq(sp.Symbol("e"), eps), c)[0] - 120 * sp.Symbol("e") / (1 - 10 * sp.Symbol("e"))) == 0,
      "eps determines c: c = 120 eps/(1 - 10 eps); so on the native family (rho, sigma3) = ((9/8)(1 - eps^2), 1 + eps^2) "
      "carries exactly 9/8 and eps^2, and the full resolvent (poles (9/8)(1 +- eps) x l5) adds nothing at orders >= 2")

print(f"ALL CHECKS PASSED: s3.order1_graded_rg ({NCHK} checks, {time.time() - T0:.1f} s). On the native hidden 8 the "
      "order-1 graded RG adds exactly one dimensionless invariant beyond rho: sigma3 = 1 + eps^2 (sigma5 = 1); "
      "rho = (9/8)(1 - eps^2), so rho/(2 - sigma3) = 9/8 for every c; the whole resolvent adds nothing further.")
