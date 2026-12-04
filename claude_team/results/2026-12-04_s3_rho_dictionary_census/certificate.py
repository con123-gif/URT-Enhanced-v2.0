#!/usr/bin/env python3
"""s3.rho_dictionary_census -- exact certificate (runs from its own folder, exits non-zero on failure).

The channel ratio rho_D(c) = y5_D(c)/y3_D(c) of the native hidden source on K_c = H + c*Abar_D, for ALL 768 proper-A5
dictionary classes (hence all 46,080 signed dictionaries). Exact integers / Fractions / sympy; no floating point in a check.

  Part 0  provenance: the int64 twirl equals hidden8.abar240 (s3.channel_resolved_susceptibility); Abar_D is a class
          function on all 46,080 dictionaries; the hidden source S3, S5 is D-independent, in Walsh 3 and Walsh 2.
  Part 1  per class (768): Abar_D symmetric, commutes with the Walsh-2/3 projectors; A S5 = a S5; A^2 S3 = p A S3 - q S3;
          S3^T A S3 = m1 S3^T S3 as 20x20 matrices; source never an Abar eigenvector; poles real and >= 0.
  Part 2  closed form (Krylov algebra, symbolic once): U^T K_c^+ U | hidden 8 = y3 P3 + y5 P5 with
          y5 = 1/(16 + a c),  y3 = (18 + (p - m1) c)/(324 + 18 p c + q c^2)   (a, p, q, m1 in Abar units).
          Independent direct exact 35x35 inversions at c = 1 on three non-selected classes reproduce it.
  Part 3  classification: 74 distinct reduced rational functions; multiplicities; I and R preserve rho_D, S does not;
          rho_D(0) = 9/8 for every D; rho'_D(0) = m1/16 - 9a/128 vanishes exactly on the 8 Q64-selected classes
          (equivalently U^T (12 Abar - H) U = 0 on the hidden 8); a = 4/3 exactly there.
  Part 4  order relative to D0 on (0, oo), exactly (Sturm counts): D0 is never extremal for any c > 0.
  Part 5  archive cross-checks: Q82 2c counts (272 equal-split classes, 34 Q24 orbits, 14 pole sets); the archived
          Kbar poles 266/15, 389/20, 391/20 belong to a 32-class tuple; rho_arch = 152099/138320 now from the operator.
  Part 6  scope: for the n-step forms Abar^(n) (Q86), n = 2..6, rho'_D(0) needs first moments only, and NO class is
          stationary: the stationarity characterisation of the selected orbit is specific to the one-step Q.
  Table   census.md (74 rows) is regenerated and compared; `python certificate.py --write` rewrites it.
"""
from __future__ import annotations

import pathlib
import sys
import time
from collections import Counter
from fractions import Fraction as Fr

import numpy as np
import sympy as sp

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
d = B["d"]
S3 = np.array(B["S3"], dtype=np.int64)          # d * M P3   (64 x 20)
S5 = np.array(B["S5"], dtype=np.int64)          # d * M P5
P3f, P5f = B["P3"], B["P5"]
W = np.array(B["W"], dtype=np.int64)
Q2 = histories.Q2().astype(np.int64)
CP = [np.array(p) for p in histories.a5_on_codes()]
classes = histories.a5_classes()
sel = histories.selected_orbit()
SEL = set(sel["classes"])
D0 = h8.D0
BIG = 1 << 62


def A240(D):
    """240 * Abar_D, exact int64 (entries bounded by 60 * max|Y| < 2^20)."""
    idx = np.array(histories.dictionary_index(D))
    X = np.zeros((N, N), dtype=np.int64)
    X[np.ix_(idx, idx)] = Q2
    Y2 = 2 * np.eye(N, dtype=np.int64) - X
    Y = Y2.T @ Y2
    out = np.zeros((N, N), dtype=np.int64)
    for p in CP:
        out += Y[np.ix_(p, p)]
    return out


def mul(Am, Bm):
    """int64 product with an explicit overflow guard (exact when it returns)."""
    assert int(np.abs(Am).max()) * int(np.abs(Bm).max()) * Am.shape[1] < BIG, "int64 overflow guard"
    return Am @ Bm


def prop(X, Y, r):
    """X == r * Y exactly, r a Fraction (integer cross-multiplication on Python ints)."""
    Xo, Yo = X.astype(object), Y.astype(object)
    return bool(np.all(Xo * r.denominator == Yo * r.numerator))


# ------------------------------------------------------------------------------------------------ Part 0
print("Part 0: provenance and well-definedness")
check(len(classes) == 768 and D0 in SEL and len(SEL) == 8 and sel["is_one_q24_orbit"],
      "768 proper-A5 classes; D0 = (0,2,4,6,10,9) in the 8 Q64-selected classes, which form one Q24 orbit")
check(np.array_equal(A240(D0), np.array(h8.abar240(D0), dtype=np.int64)),
      "int64 twirl of this certificate equals hidden8.abar240 (object-exact) on D0")
check(np.array_equal(A240(classes[0]), np.array(h8.abar240(classes[0]), dtype=np.int64)),
      "... and on the first class representative")
cpt = {tuple(p) for p in CP}
check(len(cpt) == 60 and all(tuple(p[q]) in cpt for p in CP for q in CP), "the 60 code rotations form a group")
acts = histories.a5_axis_actions()
hb = (np.arange(N)[:, None] >> np.arange(6)[None, :]) & 1


def idx_vec(D):
    s = np.array([x & 1 for x in D]); ax = np.array([x // 2 for x in D])
    return ((hb ^ s[None, :]) << ax[None, :]).sum(axis=1)


okv = all(np.array_equal(idx_vec(D), np.array(histories.dictionary_index(D))) for D in classes)
ok_t = True
seen = set()
for D in classes:
    iD = idx_vec(D)
    for g, a in enumerate(acts):
        Dp = histories.transport(D, a)
        seen.add(Dp)
        ok_t &= np.array_equal(idx_vec(Dp), CP[g][iD])
check(okv and ok_t and len(seen) == 46080,
      "for all 46,080 signed dictionaries D' = g.D: idx_{D'} = (code rotation g) o idx_D, so A_{D'} is a rotation "
      "conjugate of A_D and Abar_{D'} = Abar_D: rho is a class function")
Pi = {k: sum(np.outer(W[:, m], W[:, m]) for m in range(N) if bin(m).count("1") == k) for k in (2, 3)}   # 64 Pi_k
H = np.array(B["H"], dtype=np.int64)
check(np.array_equal(Pi[2] @ S5, 64 * S5) and np.array_equal(Pi[3] @ S3, 64 * S3),
      "the hidden source is D-independent: P5 source S5 in Walsh 2, P3 source S3 in Walsh 3")
check(np.array_equal(H @ Pi[2], 16 * Pi[2]) and np.array_equal(H @ Pi[3], 18 * Pi[3]), "H = 16 on Walsh 2, 18 on Walsh 3")
G3, G5 = S3.T @ S3, S5.T @ S5
P3i = np.array(B["P3i"], dtype=np.int64); P5i = np.array(B["P5i"], dtype=np.int64)
check(np.array_equal(G3, 2 * d * P3i) and np.array_equal(G5, 2 * d * P5i) and not (S5.T @ S3).any(),
      "U_h isometric on the hidden 8: S_s^T S_s' = 2 d^2 delta_ss' P_s (d = %d)" % d)

# ------------------------------------------------------------------------------------------------ Part 1
print("Part 1: exact per-class Krylov data on all 768 classes")
data = {}
ok_sym = ok_walsh = ok5 = ok3 = okm = ok_nd = ok_pos = True
for D in classes:
    A = A240(D)
    ok_sym &= np.array_equal(A, A.T)
    ok_walsh &= all(np.array_equal(A @ Pi[k], Pi[k] @ A) for k in (2, 3))
    AS5 = mul(A, S5)
    r, j = np.argwhere(S5 != 0)[0]
    a = Fr(int(AS5[r, j]), int(S5[r, j]))
    ok5 &= prop(AS5, S5, a)
    AS3 = mul(A, S3)
    A2S3 = mul(A, AS3)
    u, Au, A2u = (v[:, np.argwhere(S3.any(axis=0))[0][0]].astype(object) for v in (S3, AS3, A2S3))
    gg = lambda x, y: Fr(int(np.dot(x, y)))  # noqa: E731
    m11, m12, m22 = gg(Au, Au), gg(Au, u), gg(u, u)
    b1, b2 = gg(Au, A2u), gg(u, A2u)
    det = -m11 * m22 + m12 * m12
    p = (-b1 * m22 + m12 * b2) / det
    q = (m11 * b2 - b1 * m12) / det
    L = p.denominator * q.denominator // np.gcd(p.denominator, q.denominator)
    lhs = A2S3.astype(object) * L
    rhs = AS3.astype(object) * int(p * L) - S3.astype(object) * int(q * L)
    ok3 &= bool(np.all(lhs == rhs))
    m1 = gg(u, Au) / gg(u, u)
    okm &= prop(mul(S3.T, AS3), G3, m1)
    k = (a / 240, p / 240, q / 57600, m1 / 240)          # Abar units
    ok_nd &= (k[3] ** 2 - k[1] * k[3] + k[2] != 0)       # source not an eigenvector: Krylov dim exactly 2
    ok_pos &= k[0] > 0 and k[1] > 0 and k[2] > 0 and k[1] ** 2 - 4 * k[2] > 0
    data[D] = k
check(ok_sym and ok_walsh, "every Abar_D is symmetric and commutes with the Walsh-2 and Walsh-3 projectors (K_c-invariant blocks)")
check(ok5, "every class: Abar_D S5 = a_D S5 exactly (P5 channel: one pole 16 + a_D c)")
check(ok3, "every class: Abar_D^2 S3 = p_D Abar_D S3 - q_D S3 exactly on all 20 columns")
check(okm, "every class: S3^T Abar_D S3 = m1_D S3^T S3 as 20x20 matrices (Schur form of the first moment)")
check(ok_nd, "no class is degenerate: the P3 source is never an Abar eigenvector (two distinct P3 poles always)")
check(ok_pos, "every class: a > 0, p > 0, q > 0, p^2 > 4q: poles 16 + a c, 18 + mu+- c real, distinct, K_c > 0 on the source for c >= 0")
check(data[D0] == (Fr(4, 3), Fr(3), Fr(891, 400), Fr(3, 2)), "D0: (a, p, q, m1) = (4/3, 3, 891/400, 3/2) as certified before")

# ------------------------------------------------------------------------------------------------ Part 2
print("Part 2: closed form for every class and every c >= 0 (Krylov algebra, symbolic once)")
c, t, a_, p_, q_, m_, h_ = sp.symbols("c t a p q m h")
Delta = h_**2 + h_ * p_ * c + q_ * c**2
alpha, beta = (h_ + c * p_) / Delta, -c / Delta
check(sp.simplify(sp.rem(sp.expand((h_ + c * t) * (alpha + beta * t) * Delta - Delta), t**2 - p_ * t + q_, t)) == 0,
      "(h + c t)^-1 = alpha + beta t modulo t^2 - p t + q, alpha = (h + p c)/Delta, beta = -c/Delta, Delta = h^2 + h p c + q c^2")
check(sp.simplify(alpha + beta * m_ - (h_ + (p_ - m_) * c) / Delta) == 0,
      "with S^T A S = m1 S^T S: S^T (h + c Abar)^-1 S = [(h + (p - m1) c)/Delta] S^T S, so y3 = (18 + (p - m1)c)/(324 + 18pc + qc^2)")


def rho_val(k, cv):
    a, p, q, m1 = k
    return (324 + 18 * p * cv + q * cv * cv) / ((16 + a * cv) * (18 + (p - m1) * cv))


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


V = [m for m in range(N) if bin(m).count("1") in (2, 3)]
Wv = W[:, V]
Z = (Wv.T @ (S3 + S5)).astype(object)
v1 = {D: rho_val(data[D], Fr(1)) for D in classes}
D_hi = max(classes, key=lambda D: (v1[D], D))
D_lo = min(classes, key=lambda D: (v1[D], D))
D_up = next(D for D in classes if data[D][3] / 18 > data[D][0] / 16)
for D in (D_hi, D_lo, D_up):
    A = A240(D)
    Kv = [[Fr(int(x), 480 * 64) for x in row] for row in (Wv.T @ (480 * H + 2 * A) @ Wv)]     # c = 1
    Kinv, pd = frac_inverse_pd(Kv)
    Zf = [[Fr(int(x)) for x in row] for row in Z]
    KZ = [[sum(Kinv[i][kk] * Zf[kk][jj] for kk in range(35)) for jj in range(20)] for i in range(35)]
    Yh = [[sum(Zf[kk][i] * KZ[kk][jj] for kk in range(35)) / (2 * 64 * d * d) for jj in range(20)] for i in range(20)]
    a, p, q, m1 = data[D]
    y5, y3 = 1 / (16 + a), (18 + p - m1) / (324 + 18 * p + q)
    check(pd and Yh == [[y3 * P3f[i][jj] + y5 * P5f[i][jj] for jj in range(20)] for i in range(20)],
          f"class {D}: direct exact inversion of K_1 on Walsh 2+3 gives {y3} P3 + {y5} P5 (rho = {y5 / y3}) = closed form")

# ------------------------------------------------------------------------------------------------ Part 3
print("Part 3: the classification")
tuples = Counter(data.values())
cv = sp.symbols("cv")


def canon(k):
    a, p, q, m1 = (sp.Rational(x.numerator, x.denominator) for x in k)
    e = sp.cancel((324 + 18 * p * cv + q * cv**2) / ((16 + a * cv) * (18 + (p - m1) * cv)))
    n_, d_ = sp.fraction(e)
    lc = sp.Poly(d_, cv).all_coeffs()[-1]
    return tuple(sp.Poly(n_ / lc, cv).all_coeffs()), tuple(sp.Poly(d_ / lc, cv).all_coeffs())


cf = {k: canon(k) for k in tuples}
check(all(len(cf[k][1]) == 3 and cf[k][1][-1] == 1 for k in tuples), "no cancellation: every rho_D is a reduced (2,2) rational function")
check(len(tuples) == 74 and len(set(cf.values())) == 74, "exactly 74 distinct rational functions rho_D(c) over the 768 classes")
mult = Counter(tuples.values())
print("    multiplicity spectrum (classes per function: number of functions):", dict(sorted(mult.items(), reverse=True)))
check(sum(n * m for n, m in mult.items()) == 768 and dict(mult) == {48: 1, 40: 1, 32: 1, 16: 16, 12: 12, 8: 19, 4: 24},
      "multiplicities: 48^1 40^1 32^1 16^16 12^12 8^19 4^24 (74 functions, 768 classes)")
fI = all(data[histories.class_of(histories._Id(D))] == data[D] for D in classes)
fR = all(data[histories.class_of(histories._Rd(D))] == data[D] for D in classes)
fS = all(data[histories.class_of(histories._Sd(D))] == data[D] for D in classes)
nq = sum(len({data[D] for D in o}) == 1 for o in histories.q24_orbits())
check(fI and fR and not fS and nq == 20, "rho_D is invariant under I (complement) and R (reversal), not under S; constant on 20 of 96 Q24 orbits")
check(all(rho_val(k, Fr(0)) == Fr(9, 8) for k in tuples), "rho_D(0) = 9/8 for every class: at c = 0 the dictionary drops out")
check(sp.simplify(sp.diff((324 + 18 * p_ * c + q_ * c**2) / ((16 + a_ * c) * (18 + (p_ - m_) * c)), c).subs(c, 0)
                  - (m_ / 16 - 9 * a_ / 128)) == 0, "rho'_D(0) = m1/16 - 9a/128 = (9/8)(m1/18 - a/16)")
stat = {D for D in classes if data[D][3] / 18 == data[D][0] / 16}
check(stat == SEL, "rho'_D(0) = 0 exactly on the 8 Q64-selected classes (and on no other class)")
check({D for D in classes if data[D][0] == Fr(4, 3)} == SEL, "a_D = 4/3 (P5 pole 16 + 4c/3) exactly on the 8 selected classes")
up = sum(1 for D in classes if data[D][3] / 18 > data[D][0] / 16)
check(up == 60 and 768 - 8 - up == 700, "rho'_D(0) > 0 on 60 classes (7 functions), < 0 on 700 classes (66 functions)")
check(all((12 * data[D][0] == 16 and 12 * data[D][3] == 18) == (D in SEL) for D in classes),
      "equivalently: U^T (12 Abar_D - H) U = 0 on the hidden 8 iff D is selected; for no other class is U^T Abar U "
      "proportional to U^T H U (= 16 P5 + 18 P3)")

# ------------------------------------------------------------------------------------------------ Part 4
print("Part 4: order of every rho_D relative to rho_D0 on (0, oo), exact")
k0 = data[D0]
N0 = sp.Poly(324 + 18 * sp.Rational(3) * cv + sp.Rational(891, 400) * cv**2, cv)
Dn0 = sp.Poly((16 + sp.Rational(4, 3) * cv) * (18 + sp.Rational(3, 2) * cv), cv)
always_above, always_below, crossing = [], [], []
order = {k0: "= D0 (selected orbit)"}
for k in tuples:
    if k == k0:
        continue
    a, p, q, m1 = (sp.Rational(x.numerator, x.denominator) for x in k)
    Nk = sp.Poly(324 + 18 * p * cv + q * cv**2, cv)
    Dk = sp.Poly((16 + a * cv) * (18 + (p - m1) * cv), cv)
    P = Nk * Dn0 - N0 * Dk                      # sign of rho_k - rho_0 on c > 0 (denominators > 0)
    assert P.eval(0) == 0
    Pc = sp.Poly(sp.quo(P.as_expr(), cv), cv)
    n_pos = Pc.count_roots(0, None) - (1 if Pc.eval(0) == 0 else 0)
    s0 = sp.sign(Pc.eval(0))
    if n_pos == 0:
        (always_above if s0 > 0 else always_below).append(k)
        order[k] = "above" if s0 > 0 else "below"
    else:
        crossing.append((k, n_pos, int(s0)))
        order[k] = "crosses once, from above" if s0 > 0 else "crosses once, from below"
na = sum(tuples[k] for k in always_above)
nb = sum(tuples[k] for k in always_below)
nc = sum(tuples[k] for k, _, _ in crossing)
n_ud = sum(tuples[k] for k, _, s in crossing if s > 0)       # above near 0, below at large c
n_du = sum(tuples[k] for k, _, s in crossing if s < 0)       # below near 0, above at large c
print(f"    always above D0: {len(always_above)} functions / {na} classes; always below: {len(always_below)} / {nb}; "
      f"crossing once: {len(crossing)} / {nc} (above-then-below {n_ud}, below-then-above {n_du})")
check(len(always_above) > 0 and len(always_below) > 0,
      "D0 is never extremal for any c > 0: some class lies strictly above rho_D0 and some strictly below on all of (0, oo)")
check((na, nb, nc, n_ud, n_du) == (56, 680, 24, 4, 20) and all(n == 1 for _, n, _ in crossing)
      and (len(always_above), len(always_below), len(crossing)) == (6, 64, 3),
      "exact order on (0, oo): 56 classes (6 functions) above D0 for all c > 0, 680 (64) below for all c > 0, 24 (3) cross "
      "it exactly once (4 from above, 20 from below); with D0's own 8: 768")
lim = {k: k[2] / (k[0] * (k[1] - k[3])) for k in tuples}
check(lim[k0] == Fr(891, 800) and max(lim.values()) == Fr(2613, 2072) and min(lim.values()) == Fr(863, 1752),
      "rho_D(oo) = q/(a(p - m1)): D0 891/800; over all classes from 863/1752 to 2613/2072")
n_crit, ok_band = Counter(), True
LO, HI = sp.Rational(863, 1752), sp.Rational(2613, 2072)
for k in tuples:
    a, p, q, m1 = (sp.Rational(x.numerator, x.denominator) for x in k)
    Nk = sp.Poly(324 + 18 * p * cv + q * cv**2, cv)
    Dk = sp.Poly((16 + a * cv) * (18 + (p - m1) * cv), cv)
    dP = Nk.diff(cv) * Dk - Nk * Dk.diff(cv)
    n_crit[dP.count_roots(0, None) - (1 if dP.eval(0) == 0 else 0)] += 1
    for bound, sgn in ((HI, 1), (LO, -1)):     # sgn * (bound * Dk - Nk) > 0 on [0, oo)
        Pb = sp.Poly(sgn * (bound * Dk - Nk), cv)
        ok_band &= Pb.count_roots(0, None) == 0 and Pb.eval(0) > 0
check(dict(n_crit) == {0: 72, 1: 2}, "72 of the 74 functions are strictly monotone on c > 0; 2 have exactly one interior critical point")
check(ok_band, "for every class and every c >= 0: 863/1752 < rho_D(c) < 2613/2072 (Sturm counts; both bounds are the "
      "c -> oo limits of two classes, so they are sharp and not attained)")

# ------------------------------------------------------------------------------------------------ Part 5
print("Part 5: archive cross-checks (Q82 2c; the 2026-11-10 Kbar poles)")
eq = [D for D in classes if data[D][3] == data[D][1] / 2]
check(len(eq) == 272 and len({data[D][:3] for D in eq}) == 14
      and sum(1 for o in histories.q24_orbits() if set(o) <= set(eq)) == 34,
      "equal 2+2 P3 split ((4,2,2,0) pattern) on exactly 272 classes, 34 Q24 orbits, 14 pole sets: agrees with Q82 2c")
karch = (Fr(26, 15), Fr(3), Fr(899, 400), Fr(3, 2))
check(16 + karch[0] == Fr(266, 15) and sp.Poly(400 * cv**2 - 1200 * cv + 899, cv).all_roots() == [sp.Rational(29, 20), sp.Rational(31, 20)],
      "archived poles at c = 1: 16 + 26/15 = 266/15 and 18 + {29/20, 31/20} = {389/20, 391/20}")
narch = [D for D in classes if data[D] == karch]
check(len(narch) == 32 and not (set(narch) & SEL), "that pole/weight tuple occurs on exactly 32 classes, none selected (Q82: 32 classes)")
check(rho_val(karch, Fr(1)) == Fr(152099, 138320) and rho_val(k0, Fr(1)) == Fr(152091, 135200),
      "rho_arch(1) = 152099/138320 now from the operator; rho_D0(1) = 152091/135200")
# ------------------------------------------------------------------------------------------------ Part 6
print("Part 6: scope -- the n-step chronologies Abar^(n) = Reynolds[(I - Q^n)^T (I - Q^n)] (Q86), n = 2..6")
# rho'_D(0) = m1/16 - 9a/128 needs only the first moments: y_s'(0) = -<s, Abar s>/(h_s^2 <s, s>), h = 16, 18.
tt = sp.symbols("t0:6")
Tg = sp.Matrix([[tt[0], tt[1], tt[2]], [tt[1], tt[3], tt[4]], [tt[2], tt[4], tt[5]]])
check(sp.simplify(sp.diff((h_ * sp.eye(3) + c * Tg).inv()[0, 0], c).subs(c, 0) + tt[0] / h_**2) == 0,
      "d/dc <s, (h + cT)^-1 s> at c = 0 is -<s, T s>/h^2 (generic symmetric T, any Krylov dimension)")
y5p, y3p = -a_ / 256, -m_ / 324                            # first moments a, m1 at h = 16, 18
check(sp.simplify((y5p * sp.Rational(1, 18) - sp.Rational(1, 16) * y3p) / sp.Rational(1, 18)**2 - (m_ / 16 - 9 * a_ / 128)) == 0,
      "hence rho'(0) = m1/16 - 9a/128 for ANY A5-equivariant Walsh-preserving chronology: first moments suffice")
Q2n = Q2.copy()
stat_n, d0n = {}, {}
for n in range(2, 7):
    Q2n = Q2n @ Q2                                         # Q2^n: entries 0/1, Q^n = Q2^n / 2^n
    ok_e = ok_m = ok_w = True
    stat_n[n] = set()
    for D in classes:
        idx = np.array(histories.dictionary_index(D))
        X = np.zeros((N, N), dtype=np.int64)
        X[np.ix_(idx, idx)] = Q2n
        Y2 = (2 ** n) * np.eye(N, dtype=np.int64) - X
        Y = Y2.T @ Y2
        A = np.zeros((N, N), dtype=np.int64)
        for pp in CP:
            A += Y[np.ix_(pp, pp)]                         # 60 * 4^n * Abar^(n)
        ok_w &= all(np.array_equal(A @ Pi[k], Pi[k] @ A) for k in (2, 3))
        AS5 = mul(A, S5)
        r, j = np.argwhere(S5 != 0)[0]
        an = Fr(int(AS5[r, j]), int(S5[r, j]))
        ok_e &= prop(AS5, S5, an)
        M3 = mul(S3.T, mul(A, S3))
        jj = int(np.argwhere(G3.diagonal() != 0)[0][0])
        mn = Fr(int(M3[jj, jj]), int(G3[jj, jj]))
        ok_m &= prop(M3, G3, mn)
        if mn / 18 == an / 16:
            stat_n[n].add(D)
        if D == D0:
            d0n[n] = (an / (60 * 4 ** n), mn / (60 * 4 ** n))
    check(ok_w and ok_e and ok_m, f"n = {n}: Walsh blocks invariant, S5 an eigenvector, first-moment Schur form, on all 768 classes")
check(d0n[2] == (Fr(11, 10), Fr(6, 5)) and d0n[5] == d0n[6] == (Fr(1), Fr(1)),
      "D0 first moments (a, m1) in Abar^(n) units: (11/10, 6/5) at n = 2; (1, 1) at n = 5 and 6")
check(all(stat_n[n] == set() for n in range(2, 7)),
      "for n = 2..6 NO class is stationary (rho'^(n)_D(0) != 0 for all 768 classes, D0 included): the characterisation "
      "of the selected orbit by stationarity holds for the one-step chronology n = 1 only")

# ------------------------------------------------------------------------------------------------ census table
print("Census table (census.md): regenerated from the exact data above and compared with the committed file")
reps = {}
for D in classes:
    reps.setdefault(data[D], []).append(D)


def fs(x):
    return str(x)


rows = sorted(tuples, key=lambda k: (-(k[3] / 16 - 9 * k[0] / 128), -lim[k], min(reps[k])))
lines = [
    "# Census of the channel ratio rho_D(c) over the 768 proper-A5 dictionary classes",
    "",
    "Generated by `python certificate.py --write` from exact data; `python certificate.py` regenerates it and fails on any",
    "difference. Abar units. For every class: rho_D(c) = (324 + 18 p c + q c^2) / ((16 + a c)(18 + (p - m1) c)),",
    "P5 pole 16 + a c, P3 poles 18 + mu c with mu^2 - p mu + q = 0, P3 source mean m1. rho_D(0) = 9/8 for every class.",
    "Rows are sorted by rho'(0) (descending), then rho(oo) (descending). 'vs D0' is the exact sign of rho_D - rho_D0 on",
    "all of c > 0 (Sturm counts). 'split' is the P3 source split over the two P3 poles (2+2 = equal).",
    "",
    "| # | classes | min representative | a | p | q | m1 | split | rho'(0) | rho(oo) | vs D0 on c > 0 |",
    "|---|---|---|---|---|---|---|---|---|---|---|",
]
for i, k in enumerate(rows, 1):
    a, p, q, m1 = k
    lines.append(f"| {i} | {tuples[k]} | {min(reps[k])} | {fs(a)} | {fs(p)} | {fs(q)} | {fs(m1)} | "
                 f"{'2+2' if m1 == p / 2 else 'unequal'} | {fs(m1 / 16 - 9 * a / 128)} | {fs(lim[k])} | {order[k]} |")
table = "\n".join(lines) + "\n"
tpath = HERE / "census.md"
if "--write" in sys.argv:
    tpath.write_text(table)
    print("  wrote", tpath.name)
check(tpath.exists() and tpath.read_text() == table, "census.md (74 rows) equals the table regenerated from this run")
print("Values:")
print("  D0 (selected):  rho(c) = 9/8 - 9c^2/(800(c+12)^2) in (891/800, 9/8] for c >= 0; stationary at c = 0")
print("  all classes:    rho_D(0) = 9/8; rho_D(oo) in [863/1752, 2613/2072]; 74 functions")
print(f"PASS: s3.rho_dictionary_census, {NCHK} exact checks, {time.time() - T0:.1f} s")
