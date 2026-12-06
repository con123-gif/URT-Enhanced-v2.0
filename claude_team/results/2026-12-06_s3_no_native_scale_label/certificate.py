#!/usr/bin/env python3
"""s3.no_native_scale_label -- exact certificate (runs from its own folder, exits non-zero on failure).

P3.2: does any native observable carry a scale label?  A *scale label* is read as dilation weight: the native
dilation acts by (K, B) -> (sK, B), s > 0, and F has weight w if F(sK, B) = s^w F(K, B).

  Part A  weights over the channel-resolved universe U_ch (G_V, RGW, N_GL of s3.channel_resolved_susceptibility):
          the pencil spectrum obeys nu(sK, B) = nu(K, B)/s exactly (symbolic s, generic exact instance), so weight-w
          rules are exactly f_r homogeneous of degree -w; normal form F = Lambda^(-w) * (weight-0 rule) with
          Lambda = geometric mean of nu.  On the native source (spectrum {y5^4, y3^4}) every weight -1 rule tested is
          y5 * g(rho): its quotient by y5 is a function of rho alone.
  Part B  the native static constraint set is a cone: each of 8 constraints holds for H and for Abar separately, and
          each is linear or a cone condition, so it holds on all a*H + b*Abar (a > 0, b >= 0), in particular on every
          dilate s*K_c.  The only weight-carrying numbers are the eigenvalues 16, 18, 4/3, 27/20, 33/20 (and c).
  Part C  the unit of H is not fixed by integrality or by the graph: H = sum_{i<j}(I - X_i X_j) = 15 I - A_pair.
          Three standard normalisations of the same pair-flip generator: H (integer entries, gcd 1), H/2 (sum of the
          15 pair-odd projectors; primitive integer spectrum {0,5,8,9}), H/15 (random-walk Laplacian I - A_pair/15).
          {s: sH integral entries} = Z_{>0}, {s: spec(sH) integral} = (1/2)Z_{>0}: two integrality rules, two answers.
          Native weight -1 values move (y5(0) = 1/16, 1/8, 15/16); rho does not (9/8 in all three).
  Part D  the static configuration has no input slot for the URT modulus pi/e or the 24-clock: Q2 is the 6-bit window
          shift of the doubling map (Q2^6 = J), every matrix is integer up to the factor 1/240 and the free c.
  Part E  the archived clock-dressed extension G = H (x) I24 + r^2 I64 (x) L24(theta), r = pi/e, theta = 2 pi/phi^2:
          R_m = (18 s_H + r^2 l_m)/(16 s_H + r^2 l_m) depends on r^2 and s_H only through kappa = r^2/s_H; 2/phi^2 =
          3 - sqrt5 is irrational so l_m > 0 at all 24 modes (interval-certified); dR/ds_H > 0, so the three H
          normalisations give three disjoint 24-mode profiles (interval-certified); the archive range
          1.0937532486830157 (m = 6) .. 1.124920139139535 (m = 18) is reproduced; R_m < 9/8 = R(l = 0) = rho(0) for
          every m, so the only convention-free value of the clock family is the zero-momentum endpoint, which no clock
          mode attains.
Exact integers / Fractions / sympy throughout; transcendental clock values only through mpmath.iv (rigorous intervals).
"""
from __future__ import annotations

import pathlib
import sys
import time
from fractions import Fraction as Fr
from functools import reduce
from itertools import combinations
from math import gcd

import numpy as np
import sympy as sp
from mpmath import iv

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-04_s3_channel_resolved_susceptibility"))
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


N = 64
B = h8.build()
H = np.array(B["H"], dtype=np.int64)
A240 = np.array(B["A240"], dtype=object)        # 240 * Abar (D0), exact integers
S3 = np.array(B["S3"], dtype=object)            # d * M P3
S5 = np.array(B["S5"], dtype=object)            # d * M P5
W = np.array(B["W"], dtype=np.int64)
ONE = np.ones((N, 1), dtype=object)


def iszero(M):
    return all(x == 0 for x in np.asarray(M).flat)


# ---------------------------------------------------------------------------------------------------------- Part A
print("Part A: dilation weights over U_ch")
s = sp.symbols("s", positive=True)
Hg = sp.Matrix([[5, 1, 0, 1], [1, 4, 1, 0], [0, 1, 3, 1], [1, 0, 1, 6]])          # exact SPD instance
Bg = sp.Matrix([[1, 0], [2, 1], [0, 1], [1, 1]])                                 # rank-2 source
check(all(m > 0 for m in [Hg[:k, :k].det() for k in range(1, 5)]), "generic instance H is positive definite (minors)")
X = Bg.T * Bg
P1 = X.inv() * (Bg.T * Hg.inv() * Bg)
Ps = X.inv() * (Bg.T * (s * Hg).inv() * Bg)
check(sp.simplify(Ps - P1 / s) == sp.zeros(2, 2), "X^-1 Y(sK) = X^-1 Y(K)/s exactly, so nu(sK,B) = nu(K,B)/s")
nu = sp.symbols("nu1:5", positive=True)
Lam = sp.prod(nu) ** sp.Rational(1, 4)
check(sp.simplify(Lam.subs({v: v / s for v in nu}, simultaneous=True) - Lam / s) == 0,
      "Lambda = geometric mean of nu has weight -1; any weight-w F = Lambda^(-w) * F*Lambda^w with the 2nd factor weight 0")
y5, rho = sp.symbols("y5 rho", positive=True)
y3 = y5 / rho
spec8 = [y5] * 4 + [y3] * 4
wm1 = {"arithmetic mean": sum(spec8) / 8, "harmonic mean": 8 / sum(1 / v for v in spec8),
       "geometric mean": sp.sqrt(y5 * y3), "max (rho > 1)": y5, "min (rho > 1)": y3,
       "power mean p=2": sp.sqrt(sum(v ** 2 for v in spec8) / 8)}
for name, F in wm1.items():
    q = sp.simplify(F / y5)
    check(sp.diff(q, y5) == 0, f"native weight -1 rule '{name}' = y5 * g(rho), g = {sp.simplify(q)}")

# ---------------------------------------------------------------------------------------------------------- Part B
print("Part B: the native static constraint set is a cone (holds for H and Abar separately)")
rots = [np.array(p) for p in histories.a5_on_codes()]
wt = np.array([bin(m).count("1") for m in range(N)])
Pw = {k: W[:, wt == k].dot(W[:, wt == k].T) for k in (2, 3)}                # 64 * Walsh-k projector
Gs = {"H": np.array(H, dtype=object), "240 Abar": A240}
for name, G in Gs.items():
    check(iszero(G - G.T), f"(k1) {name} symmetric")
    check(all(iszero(G[np.ix_(p, p)] - G) for p in rots), f"(k2) {name} commutes with all 60 code rotations")
    check(all(iszero(G.dot(Pw[k]) - Pw[k].dot(G)) for k in (2, 3)), f"(k3) {name} preserves Walsh 2 and Walsh 3 (V)")
    check(iszero(G.dot(ONE)), f"(k4) {name} annihilates the constant history")
    check(iszero(S5.T.dot(G).dot(S3)), f"(k8) S5^T {name} S3 = 0 (zero intertwiner block)")
check(iszero(Gs["H"].dot(S5) - 16 * S5) and iszero(Gs["H"].dot(S3) - 18 * S3), "(k6,k7) H S5 = 16 S5, H S3 = 18 S3")
check(iszero(A240.dot(S5) - 320 * S5), "(k6) Abar S5 = (4/3) S5")
AS3 = A240.dot(S3)
check(iszero(A240.dot(AS3) - 720 * AS3 + 128304 * S3), "(k7) (Abar - 27/20)(Abar - 33/20) S3 = 0: span{S3, Abar S3} invariant")
check(iszero(S3.T.dot(AS3) - 360 * S3.T.dot(S3)), "(k7) S3^T Abar S3 = (3/2) S3^T S3 (equal 2+2 split)")
check((W.dot(W) == 64 * np.eye(N, dtype=np.int64)).all(), "W W = 64 I (Walsh basis orthogonal up to scale)")
DW = W.dot(H).dot(W)
check(iszero(DW - np.diag(np.diag(DW))) and all(DW[m, m] == 64 * 2 * wt[m] * (6 - wt[m]) >= 0 for m in range(N))
      and min(2 * k * (6 - k) for k in (2, 3)) == 16, "(k5) H = W diag(2k(6-k)) W/64 >= 0 and H|V >= 16 > 0 (exact)")
Y2 = 2 * np.eye(N, dtype=np.int64) - h8.code_kernel(histories.Q2(), h8.D0)      # 2(I - Q) in code coordinates
gram = sum(Y2[:, p].T.dot(Y2[:, p]) for p in rots)                              # sum_g (Y2 P_g^T)^T (Y2 P_g^T)
check(iszero(np.array(gram, dtype=object) - A240),
      "(k5) 240 Abar = sum_g G_g^T G_g (60 Gram terms, exact): Abar >= 0, so aH + bAbar >= 16a > 0 on V for a > 0, b >= 0")
a_, b_, c_ = sp.symbols("a b c", nonnegative=True)
y5c = 1 / (16 * a_ + sp.Rational(4, 3) * b_)
y3c = sp.Rational(1, 2) * (1 / (18 * a_ + sp.Rational(27, 20) * b_) + 1 / (18 * a_ + sp.Rational(33, 20) * b_))
check(sp.simplify(y5c.subs({a_: 1, b_: c_}) - sp.Rational(3, 4) / (c_ + 12)) == 0
      and sp.simplify(y3c.subs({a_: 1, b_: c_}) - (10 / (360 + 27 * c_) + 10 / (360 + 33 * c_))) == 0,
      "on the cone K = aH + bAbar: y5, y3 reduce to the certified y5(c), y3(c) at (a, b) = (1, c)")
check(sp.simplify(y5c.subs({a_: s * a_, b_: s * b_}, simultaneous=True) - y5c / s) == 0
      and sp.simplify((y5c / y3c).subs({a_: s * a_, b_: s * b_}, simultaneous=True) - y5c / y3c) == 0,
      "dilation (a, b) -> (sa, sb): y5 -> y5/s (weight -1), rho = y5/y3 unchanged (weight 0)")

# ---------------------------------------------------------------------------------------------------------- Part C
print("Part C: the unit of the pair-flip generator is not fixed")
I64 = np.eye(N, dtype=np.int64)
flips = []
for i, j in combinations(range(6), 2):
    P = np.zeros((N, N), dtype=np.int64)
    for x in range(N):
        P[x, x ^ (1 << i) ^ (1 << j)] = 1
    flips.append(P)
check(all((P == P.T).all() and (P.dot(P) == I64).all() for P in flips), "each pair flip X_iX_j is a symmetric involution")
check((sum(I64 - P for P in flips) == H).all(), "H = sum_{i<j} (I - X_i X_j) exactly (15 terms)")
check(all(((I64 - P).dot(I64 - P) == 2 * (I64 - P)).all() for P in flips),
      "Pi_ij = (I - X_iX_j)/2 are orthogonal projectors, so H/2 = sum of the 15 pair-odd projectors")
Apair = 15 * I64 - H
check(set(np.unique(Apair)) <= {0, 1} and (Apair == Apair.T).all() and (Apair.sum(axis=1) == 15).all(),
      "A_pair = 15I - H is the 0/1 adjacency of a 15-regular graph: H = D - A (combinatorial Laplacian), "
      "H/15 = I - A_pair/15 (random-walk Laplacian, A_pair/15 row-stochastic)")
D64 = W.dot(H).dot(W)
check(iszero(D64 - np.diag(np.diag(D64))) and all(D64[m, m] == 64 * 2 * wt[m] * (6 - wt[m]) for m in range(N)),
      "Walsh basis: W H W = 64 diag(2k(6-k)); spec H = {0^2, 10^12, 16^30, 18^20}")
specH = sorted({int(2 * k * (6 - k)) for k in range(7)})
entries = sorted({abs(int(x)) for x in np.unique(H)} - {0})
g_spec, g_ent = reduce(gcd, specH), reduce(gcd, entries)
check(specH == [0, 10, 16, 18] and g_spec == 2, "gcd of spec H = 2 (so spec(H/2) = {0,5,8,9}, primitive)")
check(entries == [1, 15] and g_ent == 1, "entries of H are {15, -1, 0}, gcd 1 (so H/2 has the entry 15/2)")
# s > 0 with s*spec integral: s = p/q (lowest terms) needs q | 10, 16, 18, i.e. q | 2; with s*entries integral: q | 1.
ok_spec = [q for q in range(1, 50) if all((Fr(1, q) * e).denominator == 1 for e in specH)]
ok_ent = [q for q in range(1, 50) if all((Fr(1, q) * e).denominator == 1 for e in entries)]
check(ok_spec == [1, 2] and ok_ent == [1],
      "{s: spec(sH) integral} = (1/2)Z>0 (primitive s = 1/2), {s: sH integral} = Z>0 (primitive s = 1): rules disagree")
conv = {"H (integer entries)": Fr(1), "H/2 (projector sum)": Fr(1, 2), "H/15 (random walk)": Fr(1, 15)}
vals = {}
for name, sc in conv.items():
    y5_0, y3_0 = Fr(1, 16) / sc, Fr(1, 18) / sc              # c = 0: y_s = 1/(sc * E_s), E5 = 16, E3 = 18
    vals[name] = (y5_0, y5_0 / y3_0)
check(len({v[0] for v in vals.values()}) == 3 and {v[1] for v in vals.values()} == {Fr(9, 8)},
      "c = 0: y5 = 1/16, 1/8, 15/16 under the three conventions; rho = 9/8 in all three")

# ---------------------------------------------------------------------------------------------------------- Part D
print("Part D: no modulus and no clock in the static configuration")
Q2 = histories.Q2().astype(np.int64)
check(all(Q2[h, t] == (1 if t in ((2 * h) % N, (2 * h + 1) % N) else 0) for h in range(N) for t in range(N)),
      "Q2[h, h'] = 1 iff h' = 2h + b mod 64, b in {0,1}: the 6-bit window shift (symbolic doubling map)")
Q6 = np.linalg.matrix_power(Q2.astype(object), 6)
check(iszero(Q6 - np.ones((N, N), dtype=object)), "Q2^6 = J (so Q^6 = J/64): no real parameter enters Q")
check(H.dtype.kind == "i" and all(isinstance(x, int) for x in A240.flat) and H.shape == (N, N) == A240.shape,
      "H and 240*Abar are 64x64 integer matrices: K_c is in (1/240)Z^(64x64)[c]; no slot for pi/e or a clock factor")

# ---------------------------------------------------------------------------------------------------------- Part E
print("Part E: the clock-dressed extension runs only through kappa = r^2/s_H")
sH, r2, ell, t = sp.symbols("s_H r2 ell t", positive=True)
R = (18 * sH + r2 * ell) / (16 * sH + r2 * ell)
check(sp.simplify(R.subs({sH: t * sH, r2: t * r2}, simultaneous=True) - R) == 0,
      "R(t s_H, t r^2) = R(s_H, r^2): R depends on (s_H, r^2) only through kappa = r^2/s_H")
check(sp.simplify(sp.diff(R, sH) - 2 * r2 * ell / (16 * sH + r2 * ell) ** 2) == 0,
      "dR/ds_H = 2 r^2 l/(16 s_H + r^2 l)^2 > 0 for l > 0")
phi = (1 + sp.sqrt(5)) / 2
twophi = sp.radsimp(sp.nsimplify(2 / phi ** 2))
check(sp.simplify(twophi - (3 - sp.sqrt(5))) == 0 and (3 - sp.sqrt(5)).is_rational is False,
      "2/phi^2 = 3 - sqrt5 is irrational, so 2 theta - 2 pi m/24 is never in 2 pi Z: l_m > 0 for every m")
iv.dps = 40
r2i = (iv.pi / iv.e) ** 2
frac = 3 - iv.sqrt(5)


def ell_m(m):
    return 2 - 2 * iv.cos(2 * iv.pi * (frac - iv.mpf(m) / 24))


L = [ell_m(m) for m in range(24)]
check(all(x.a > 0 for x in L), f"interval lower bound: min_m l_m > {min(float(x.a) for x in L):.6e} > 0 (all 24 modes)")


def prof(sc):
    sc = iv.mpf(sc.numerator) / sc.denominator
    return [(18 * sc + r2i * x) / (16 * sc + r2i * x) for x in L]


Pr = {name: prof(sc) for name, sc in conv.items()}
p1, p2, p15 = Pr["H (integer entries)"], Pr["H/2 (projector sum)"], Pr["H/15 (random walk)"]
check(all(p15[m].b < p2[m].a and p2[m].b < p1[m].a for m in range(24)),
      "all 24 modes: R_m(H/15) < R_m(H/2) < R_m(H) with disjoint intervals (r = pi/e held fixed)")
lo, hi = min(range(24), key=lambda m: p1[m].a), max(range(24), key=lambda m: p1[m].b)
check(lo == 6 and hi == 18 and all(p1[6].b < p1[m].a for m in range(24) if m != 6)
      and all(p1[m].b < p1[18].a for m in range(24) if m != 18), "archive convention s_H = 1: min at m = 6, max at m = 18")
check(abs(p1[6] - iv.mpf("1.0937532486830157")).b < 1e-15 and abs(p1[18] - iv.mpf("1.124920139139535")).b < 1e-14,
      f"archive range reproduced: R_6 = {iv.nstr(p1[6], 18)}, R_18 = {iv.nstr(p1[18], 18)}")
check(all(x.b < iv.mpf(9) / 8 for x in p1 + p2 + p15),
      "R_m < 9/8 = R(l = 0) = rho(0) at every clock mode, in every convention: the convention-free endpoint is not a mode")
print("  (kappa values, archive r = pi/e: s_H = 1 -> kappa = r^2 =", iv.nstr(r2i, 12), "; s_H = 1/2 -> 2 r^2; s_H = 1/15 -> 15 r^2)")

print(f"PASS s3.no_native_scale_label: {NCHK} checks, {time.time() - T0:.1f} s")
print("Proved (sandbox): admissible weight-w observables are Lambda^(-w) x (ratios); the native static constraint set is a\n"
      "cone, H's unit is not fixed by integrality (H vs H/2) or by the graph (H, H/2, H/15); pi/e and the 24-clock do not\n"
      "enter the static configuration; the clock-dressed running depends only on kappa = r^2/s_H and moves at all 24 modes\n"
      "with the H convention. => No native observable of the static channel-resolved universe carries a scale label.")
