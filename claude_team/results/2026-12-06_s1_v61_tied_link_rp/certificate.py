#!/usr/bin/env python3
"""P1.3e (lane s1): link reflection positivity (one-particle, gamma0 twist) of the C13-surviving tied pieces at p = 0.

Setting (P1.3c Cor. 2, cited, CI-certified there): after C13, at flat links, every tie has on the p = 0 sector
    X = A (x) 1 - b P- (x) T6 - conj(b) P+ (x) T6^-1,   A = a + e0 Om,   P+- = (1 +- g0)/2,
    Om_P = g5 g0,  Om_eps = g5,  Om_T = i g0;   b = r_t (untied, P, eps),  b = r_t + i w (T, holonomy direction).
In the v61 basis every block is (2x2) (x) 1_2 (checked in Part A), so the 2x2 factor is used throughout.

Reflection (stated before computing): the LINK reflection t -> 1 - t on the antiperiodic cover of the 6-slice ring
(planes 0|1 and 3|4; positive half {1, 2, 3}), with the gamma0 twist, antilinear:
    theta psi(t) = psibar(1 - t) g0,   theta psibar(t) = g0 psi(1 - t).
One-particle forms (F linear in psi, resp. psibar, on the positive half), G(t, s) = <psi(t) psibar(s)> = X^-1 on the cover:
    Fbar[t, s] = - g0 G(1 - t, s),        Fpsi[s, t] = G(s, 1 - t) g0.
The overall sign is the factor order <F theta F> for odd F; it is fixed by the archived v61 point (Luscher's r = 1 positive
transfer matrix): there both forms are PSD and the opposite sign fails (Part A), so the convention is not a free choice.
RP of the measure implies both forms are Hermitian PSD (necessary condition). Nothing here proves full RP.

Part A  native anchor and calibration.
Part B  theta-parity of the on-site insertions (symbolic): g0 A^dag g0 = A (P); A - 2 e0 g5 (eps); A - 2 i e0 g0 (T).
Part C  untied and T (commute with g0): closed Hankel forms per g0 sector (symbolic, complex alpha, beta).
        Untied: rank 1 per sector with weight r_t / (a^6 + r_t^6): PSD iff r_t > 0.  T: Hermitian iff e0 = 0 and w = 0.
Part D  P and eps (mix the g0 sectors), symbolic in real a, r, e: P forms Hermitian identically;
        eps forms have anti-Hermitian part = a e0 r_t x (non-zero matrix).
Part E  exact census (python-flint, Gaussian rationals, real 2x2-block form): Hermiticity, PSD (char. poly. signs), rank.

Exits non-zero on any failure. sympy + python-flint + numpy. No fitted or measured inputs; no random matrices.
"""
from __future__ import annotations

import importlib.util
import itertools
import sys
from fractions import Fraction as Fr
from pathlib import Path

import flint
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
SRC = REPO / "research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py"
spec = importlib.util.spec_from_file_location("v61_s1_p13e", SRC)
v61 = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = v61
spec.loader.exec_module(v61)

N_OK = 0


def ok(cond, msg):
    global N_OK
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)
    N_OK += 1
    print("ok  :", msg)


L = 6
M = Fr(v61.M_EXACT)
A0 = 1 - M                                    # archived a = m - 3 r_s = 1 - M at c0 (P1.3a/P1.3d)

# ----------------------------------------------------------------------------- Part A
print("== Part A: native anchor (v61 gammas, v61 D_W - M on p = 0) and the sign calibration ==")
gam, g5n = v61.gamma_matrices()
s1m = np.array([[0, 1], [1, 0]])
s3m = np.array([[1, 0], [0, -1]])
ok(np.array_equal(gam[0], np.kron(s1m, np.eye(2))) and np.array_equal(g5n, np.kron(s3m, np.eye(2))),
   "v61 basis: g0 = sigma1 (x) 1_2 and g5 = sigma3 (x) 1_2 exactly, so Alg = <g0, g5> = M2 (x) 1_spin and the 2x2 factor suffices")

SITES, DIRS = v61.SITES, v61.DIRECTIONS
ns, nd = len(SITES), len(DIRS)
ok((ns, nd, v61.NT) == (48, 11, 6), "archived lattice: 48 sites, 11 directions, 6 antiperiodic time slices")
Dw = v61.wilson_operator_from_links(np.ones((ns, nd), complex)) - float(M) * np.eye(4 * ns)
V = np.zeros((4 * ns, 24))
for x, site in enumerate(SITES):
    for j in range(4):
        V[4 * x + j, 4 * site[0] + j] = 1 / np.sqrt(8)
T6n = np.zeros((L, L))
for t in range(L):
    T6n[t, (t + 1) % L] = -1 if t == L - 1 else 1
Pm4, Pp4 = (np.eye(4) - gam[0]) / 2, (np.eye(4) + gam[0]) / 2
ring0 = np.kron(np.eye(L), float(A0) * np.eye(4)) - np.kron(T6n, Pm4) - np.kron(T6n.T, Pp4)
ok(np.abs(V.T @ Dw @ V - ring0).max() < 1e-12 and np.abs(Dw @ V - V @ (V.T @ Dw @ V)).max() < 1e-12,
   "v61 D_W - M at flat links leaves p = 0 invariant and equals a0 - P- T6 - P+ T6^-1 there (a0 = 1 - M, r_t = 1)")

# exact 2x2-factor ring over Q(i): matrices as (re, im) pairs of Fraction arrays (python lists)
G0 = [[0, 1], [1, 0]]
G5 = [[1, 0], [0, -1]]


def ring_entries(A, b):
    """A: 2x2 complex (pairs), b complex pair; returns 12x12 complex as dict (i,j) -> (re, im)."""
    br, bi = b
    Pm = [[Fr(1, 2), Fr(-1, 2)], [Fr(-1, 2), Fr(1, 2)]]
    Pp = [[Fr(1, 2), Fr(1, 2)], [Fr(1, 2), Fr(1, 2)]]
    X = {}

    def add(i, j, v):
        cur = X.get((i, j), (Fr(0), Fr(0)))
        X[(i, j)] = (cur[0] + v[0], cur[1] + v[1])
    for t in range(L):
        for i in range(2):
            for j in range(2):
                add(2 * t + i, 2 * t + j, A[i][j])
        tf, sf = (t + 1) % L, (-1 if t == L - 1 else 1)
        tb, sb = (t - 1) % L, (-1 if t == 0 else 1)
        for i in range(2):
            for j in range(2):
                add(2 * t + i, 2 * tf + j, (-sf * br * Pm[i][j], -sf * bi * Pm[i][j]))      # - b P- T
                add(2 * t + i, 2 * tb + j, (-sb * br * Pp[i][j], sb * bi * Pp[i][j]))       # - conj(b) P+ T^-1
    return X


def fq(x):
    x = Fr(x)
    return flint.fmpq(x.numerator, x.denominator)


def real_form(Xc, n):
    R = flint.fmpq_mat(2 * n, 2 * n)
    for (i, j), (re, im) in Xc.items():
        re, im = fq(re), fq(im)
        R[i, j] = re
        R[n + i, n + j] = re
        R[i, n + j] = -im
        R[n + i, j] = im
    return R


def complex_of(R, n):
    return [[(Fr(int(R[i, j].p), int(R[i, j].q)), Fr(int(R[n + i, j].p), int(R[n + i, j].q))) for j in range(n)] for i in range(n)]


def cmul2(P, Q):
    return [[(sum(P[i][k][0] * Q[k][j][0] - P[i][k][1] * Q[k][j][1] for k in range(2)),
              sum(P[i][k][0] * Q[k][j][1] + P[i][k][1] * Q[k][j][0] for k in range(2))) for j in range(2)] for i in range(2)]


G0c = [[(Fr(v), Fr(0)) for v in row] for row in G0]


def Gcov(Xi, t, s):
    sign = 1
    while t < 0:
        t += L
        sign = -sign
    while s < 0:
        s += L
        sign = -sign
    return [[(sign * Xi[2 * t + i][2 * s + j][0], sign * Xi[2 * t + i][2 * s + j][1]) for j in range(2)] for i in range(2)]


def forms(A, b, sign=1):
    Xc = ring_entries(A, b)
    Xi = complex_of(real_form(Xc, 12).inv(), 12)
    pos = (1, 2, 3)
    Fb, Fp = {}, {}
    for ii, t in enumerate(pos):
        for jj, s in enumerate(pos):
            blk = cmul2(G0c, Gcov(Xi, 1 - t, s))
            for i in range(2):
                for j in range(2):
                    Fb[(2 * ii + i, 2 * jj + j)] = (-sign * blk[i][j][0], -sign * blk[i][j][1])
    for ii, s in enumerate(pos):
        for jj, t in enumerate(pos):
            blk = cmul2(Gcov(Xi, s, 1 - t), G0c)
            for i in range(2):
                for j in range(2):
                    Fp[(2 * ii + i, 2 * jj + j)] = (sign * blk[i][j][0], sign * blk[i][j][1])
    return Fb, Fp


def hermitian(F):
    return all(F[(i, j)][0] == F[(j, i)][0] and F[(i, j)][1] == -F[(j, i)][1] for i in range(6) for j in range(6))


def psd_rank(F):
    R = real_form(F, 6)                       # symmetric 12x12 iff F Hermitian; eigenvalues of F doubled
    cp = R.charpoly().coeffs()                # ascending: c0 + c1 x + ... + x^12
    n = len(cp) - 1
    psd = all((cp[k] * (-1) ** (n - k)) >= 0 for k in range(n + 1))
    return psd, R.rank() // 2


def onsite(tie, a, e):
    A = [[(Fr(a), Fr(0)), (Fr(0), Fr(0))], [(Fr(0), Fr(0)), (Fr(a), Fr(0))]]
    if tie == "P":     # g5 g0 = sigma3 sigma1 = i sigma2 = [[0, 1], [-1, 0]]
        A[0][1] = (Fr(e), Fr(0))
        A[1][0] = (Fr(-e), Fr(0))
    elif tie == "E":   # g5 = sigma3
        A[0][0] = (Fr(a) + Fr(e), Fr(0))
        A[1][1] = (Fr(a) - Fr(e), Fr(0))
    elif tie == "T":   # i g0 = i sigma1
        A[0][1] = (Fr(0), Fr(e))
        A[1][0] = (Fr(0), Fr(e))
    return A


Fb0, Fp0 = forms(onsite("U", A0, 0), (Fr(1), Fr(0)))
ok(hermitian(Fb0) and hermitian(Fp0) and psd_rank(Fb0) == (True, 2) and psd_rank(Fp0) == (True, 2),
   "archived v61 point (a0 = 1 - M, r_t = 1): both one-particle link forms are Hermitian PSD of rank 2 (exact)")
Fbm, Fpm = forms(onsite("U", A0, 0), (Fr(1), Fr(0)), sign=-1)
ok(not psd_rank(Fbm)[0] and not psd_rank(Fpm)[0],
   "calibration: with the opposite factor order both forms fail at the archived point, so the sign is forced")

# ----------------------------------------------------------------------------- Part B
print("== Part B: theta-parity of the on-site insertions, theta(psibar A psi) = psibar' g0 A^dag g0 psi' ==")
a, r, e, w = sp.symbols("a r e w", real=True)
g0s, g5s, I2 = sp.Matrix(G0), sp.Matrix(G5), sp.eye(2)
Om = {"P": g5s * g0s, "E": g5s, "T": sp.I * g0s}
par = {k: sp.simplify(g0s * (a * I2 + e * v).H * g0s - (a * I2 + e * v)) for k, v in Om.items()}
ok(par["P"] == sp.zeros(2, 2), "P-tie: g0 A^dag g0 = A, the on-site e0 g5 g0 is theta-even (identically in a, e0)")
ok(par["E"] == -2 * e * g5s, "eps-tie: g0 A^dag g0 = A - 2 e0 g5, the on-site e0 g5 is theta-odd")
ok(par["T"] == -2 * sp.I * e * g0s, "T-tie: g0 A^dag g0 = A - 2 i e0 g0, the on-site i e0 g0 is theta-odd")

# ----------------------------------------------------------------------------- Part C
print("== Part C: g0-commuting ties (untied, T): closed Hankel forms per g0 sector ==")
al, be = sp.symbols("alpha beta")                       # complex
T6 = sp.zeros(L, L)
for t in range(L):
    T6[t, (t + 1) % L] = -1 if t == L - 1 else 1
Gp = (al * sp.eye(L) - be * T6.T).inv()                 # g0 = +1 sector: alpha - beta T^-1 (alpha = a + i e0, beta = conj b)
Gm = (al * sp.eye(L) - be * T6).inv()                   # g0 = -1 sector: alpha - beta T   (alpha = a - i e0, beta = b)


def cov(G, t, s):
    sg = 1
    while t < 0:
        t += L
        sg = -sg
    while s < 0:
        s += L
        sg = -sg
    return sg * G[t, s]


D6 = al ** 6 + be ** 6
okp = all(sp.simplify(-cov(Gp, 1 - t, s) - be ** (7 - t - s) * al ** (t + s - 2) / D6) == 0 for t in (1, 2, 3) for s in (1, 2, 3))
okm = all(sp.simplify(cov(Gm, 1 - t, s) - be ** (t + s - 1) * al ** (6 - t - s) / D6) == 0 for t in (1, 2, 3) for s in (1, 2, 3))
ok(okp and okm, "Fbar on g0 = +1: h_k = beta^(7-k) alpha^(k-2)/(alpha^6+beta^6); on g0 = -1: beta^(k-1) alpha^(6-k)/(alpha^6+beta^6), "
                "k = t + s (Hankel in t + s; symbolic, complex alpha, beta)")
okp2 = all(sp.simplify(cov(Gp, s, 1 - t) - be ** (t + s - 1) * al ** (6 - t - s) / D6) == 0 for t in (1, 2, 3) for s in (1, 2, 3))
okm2 = all(sp.simplify(-cov(Gm, s, 1 - t) - be ** (7 - t - s) * al ** (t + s - 2) / D6) == 0 for t in (1, 2, 3) for s in (1, 2, 3))
ok(okp2 and okm2, "Fpsi carries the same two Hankel types with the sectors swapped (g0 = +1: beta^(k-1) alpha^(6-k)/D; "
                  "g0 = -1: beta^(7-k) alpha^(k-2)/D), symbolic")
ok(all(sp.simplify(be ** (7 - k - 1) * al ** (k + 1 - 2) * be - be ** (7 - k) * al ** (k - 2) * al) == 0 for k in range(2, 6)),
   "ratio identity: h_(k+1) / h_k = alpha / beta (g0 = +1) and beta / alpha (g0 = -1)")
ok(sp.simplify(be ** 5 / D6 - 1 / (be * (1 + (al / be) ** 6))) == 0,
   "h_2 = 1 / (beta (1 + (alpha/beta)^6)): if alpha/beta is real, h_2 is real iff beta is real")
# untied: alpha = a, beta = r real -> rank one per sector with weight r/(a^6 + r^6)
vp = sp.Matrix([r ** 2, a * r, a ** 2])
vm = sp.Matrix([a ** 2, a * r, r ** 2])
Hp = sp.Matrix(3, 3, lambda i, j: r ** (7 - (i + j + 2)) * a ** (i + j) / (a ** 6 + r ** 6))
Hm = sp.Matrix(3, 3, lambda i, j: r ** (i + j + 1) * a ** (4 - i - j) / (a ** 6 + r ** 6))
ok(sp.simplify(Hp - r / (a ** 6 + r ** 6) * vp * vp.T) == sp.zeros(3, 3) and sp.simplify(Hm - r / (a ** 6 + r ** 6) * vm * vm.T) == sp.zeros(3, 3),
   "untied after C13: each sector's form is (r_t/(a^6 + r_t^6)) v v^T with v real, so both forms are PSD iff r_t >= 0, rank 1 per sector")

# ----------------------------------------------------------------------------- Part D
print("== Part D: P and eps (mix the g0 sectors), symbolic in real a, r_t, e0 ==")
Pm2, Pp2 = (I2 - g0s) / 2, (I2 + g0s) / 2


def sym_forms(A):
    X = sp.kronecker_product(sp.eye(L), A) - sp.kronecker_product(T6, r * Pm2) - sp.kronecker_product(T6.T, r * Pp2)
    Xi = X.inv()

    def Gc(t, s):
        sg = 1
        while t < 0:
            t += L
            sg = -sg
        while s < 0:
            s += L
            sg = -sg
        return sg * Xi[2 * t:2 * t + 2, 2 * s:2 * s + 2]
    Fb = sp.zeros(6, 6)
    Fp = sp.zeros(6, 6)
    for ii, t in enumerate((1, 2, 3)):
        for jj, s in enumerate((1, 2, 3)):
            Fb[2 * ii:2 * ii + 2, 2 * jj:2 * jj + 2] = -g0s * Gc(1 - t, s)
            Fp[2 * jj:2 * jj + 2, 2 * ii:2 * ii + 2] = Gc(s, 1 - t) * g0s
    return Fb, Fp


FbP, FpP = sym_forms(a * I2 + e * Om["P"])
ok(sp.simplify(FbP - FbP.H) == sp.zeros(6, 6) and sp.simplify(FpP - FpP.H) == sp.zeros(6, 6),
   "P-tie: both one-particle link forms are Hermitian identically in (a, r_t, e0)")
FbE, FpE = sym_forms(a * I2 + e * Om["E"])
antiE = [sp.factor(sp.simplify(F - F.H)) for F in (FbE, FpE)]
okE = True
for Aant in antiE:
    q = (Aant / (a * e * r)).applyfunc(sp.simplify)
    okE &= all(sp.simplify(q[i, j] * a * e * r - Aant[i, j]) == 0 for i in range(6) for j in range(6))
    okE &= any(q[i, j] != 0 for i in range(6) for j in range(6))
ok(okE, "eps-tie: anti-Hermitian part of each form = a e0 r_t x (a matrix that is not identically 0)")
print("   eps-tie, entry (0,1) of Fbar - Fbar^dag:", sp.factor(antiE[0][0, 1]))
ok(sp.simplify(antiE[0][0, 1] * sp.denom(sp.factor(antiE[0][0, 1])) / (a * e * r)).is_number,
   "eps-tie: entry (0,1) of Fbar - Fbar^dag is a constant times a e0 r_t / polynomial, non-zero wherever a e0 r_t != 0 and X is invertible")

# ----------------------------------------------------------------------------- Part E
print("== Part E: exact census (flint, Gaussian rationals) ==")
census = []
for tie, aa, rr, ee, ww in [("P", A0, 1, Fr(1, 3), 0), ("P", A0, 1, 3, 0), ("P", Fr(2), 1, Fr(-1, 7), 0), ("P", Fr(-1, 2), Fr(3, 2), Fr(1, 2), 0),
                            ("E", A0, 1, Fr(1, 3), 0), ("E", A0, 1, Fr(1, 100), 0), ("E", Fr(2), 1, Fr(-1, 7), 0),
                            ("T", A0, 1, Fr(1, 3), 0), ("T", A0, 1, 0, Fr(1, 4)), ("T", A0, 1, Fr(1, 3), Fr(1, 4)), ("T", Fr(2), 1, 0, Fr(-1, 100)),
                            ("T", A0, 1, -A0 * Fr(1, 4), Fr(1, 4)),
                            ("U", A0, Fr(3, 2), 0, 0), ("U", Fr(-1, 2), 1, 0, 0), ("U", A0, -1, 0, 0)]:
    Fb, Fp = forms(onsite(tie, aa, ee), (Fr(rr), Fr(ww)))
    hb, hp = hermitian(Fb), hermitian(Fp)
    pb = psd_rank(Fb) if hb else (False, None)
    pp = psd_rank(Fp) if hp else (False, None)
    census.append((tie, aa, rr, ee, ww, hb, hp, pb, pp))
    print(f"   {tie} a={str(aa)[:12]:12s} r_t={str(rr):4s} e0={str(ee):8s} w={str(ww):6s}: Hermitian {hb}/{hp}; PSD,rank {pb}/{pp}")
ok(all(c[5] and c[6] and c[7] == (True, 2) and c[8] == (True, 2) for c in census if c[0] == "P"),
   "P-tie: Hermitian PSD of rank 2 at every census point (e0 != 0; a = 1 - M, 2, -1/2; r_t = 1, 3/2)")
ok(all(not c[5] and not c[6] for c in census if c[0] == "E"), "eps-tie: both forms non-Hermitian at every census point with e0 != 0")
ok(all(not c[5] and not c[6] for c in census if c[0] == "T"),
   "T-tie: both forms non-Hermitian when e0 != 0 or w != 0, incl. e0 = -a w / r_t (alpha/beta real, beta complex)")
ok(all(c[5] and c[6] and c[7] == (True, 2) and c[8] == (True, 2) for c in census if c[0] == "U" and c[2] > 0)
   and all(not c[7][0] and not c[8][0] for c in census if c[0] == "U" and c[2] < 0),
   "untied: PSD rank 2 for r_t > 0 (a = 1 - M and a = -1/2), not PSD for r_t = -1")

print(f"\nALL {N_OK} CHECKS PASSED. P1.3e: after C13, one-particle link RP (gamma0 twist) at p = 0 keeps the P-tied piece for every e0,")
print("removes the eps-tied piece unless e0 = 0, and removes the T-tied piece (as built, uniform phase) unless e0 = w = 0.")
sys.exit(0)
