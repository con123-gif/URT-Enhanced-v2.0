#!/usr/bin/env python3
"""P1.3, W18 open item 4 (lane s1): the transfer matrix of the P-tie at p = 0, its spectrum, and the twisted mass.

Setting (P1.3c Cor. 2, P1.3e and W18, cited, CI-certified there; the v61 anchor is re-executed in Part A): after C13,
at flat links, the P-tie on the p = 0 sector of the archived 6 x 2^3 lattice is
    X = A (x) 1 - r_t P- (x) T - r_t P+ (x) T^-1,   A = a + e0 g5 g0,   P+- = (1 +- g0)/2,
on the antiperiodic 6-ring. In the v61 basis it is two identical copies of a 2 x 2 ring ("one copy").

Part A  native anchor (W18's Part A, re-executed): v61 gammas, v61 D_W - M on p = 0, g5 g0 = (s3 s1) (x) 1_2.
Part B  Fock space F = Lambda C^2 of one copy: modes u (g0 = +1) and chi = particle-hole conjugate of d (g0 = -1).
        T := B^T D B with D = diag(a^(2-n) r_t^n) (the hop) and B = 1 - (e0/a) c_chi c_u (the pair operator).
        T is a polynomial matrix: odd block a r_t 1_2, even block [[a^2, -a e0], [-a e0, r_t^2 + e0^2]].
        It is real symmetric and conserves the U(1) charge n_u - n_chi; e0 enters only through B.
Part C  ring identities: det X_N(antiperiodic) = Tr T^N and det X_N(periodic) = Tr (-1)^F T^N, for N = 1..8
        (the archived ring is N = 6), as polynomial identities in Z[a, e0, r_t] (exact integer grid of size
        (2N+1)^3, every per-variable degree <= 2N). The spectrum of T is then fixed by Newton's identities.
Part D  spectrum = pole: charpoly_even(a r_t z) = -a r_t z det X(z) identically; det X(e^{ip}) = E(p)^2 + e0^2
        (P1.3c's archived branch E(p)^2 = a^2 + r_t^2 - 2 a r_t cos p). T > 0 iff a r_t > 0. Gap, H = -ln(T/tau+),
        quasi-particle spectrum {0, E1, E1, 2 E1}; 2 a r_t (cosh E1 - 1) = (a - r_t)^2 + e0^2. mpmath at census points.
Part E  twisted mass: U = (1 + i g0)/sqrt2 commutes with P+-, U^-1 g5 g0 U = i g5, so U^-1 X U is the Wilson
        twisted-mass operator at p = 0 with mu = e0 (exact, whole 24-dim sector). Teeth: the eps-tie's e0 g5 gives a
        NON-symmetric transfer matrix (same ring identities), with P1.3c's eps pole equation.
Part F  the p = 0 sector (two copies): det X_sector = Tr (T (x) T)^6 exactly at census points; dim F (x) F = 16,
        End = 256 = W18's OS rank.

Exits non-zero on any failure. sympy + numpy (+ python-flint if present; a Bareiss fallback otherwise) + mpmath.
No fitted or measured inputs; no random matrices; v61's frozen M_EXACT enters only as the archived census point.
"""
from __future__ import annotations

import importlib.util
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp

try:
    import flint
    HAVE_FLINT = True
except Exception:  # pragma: no cover - fallback path
    HAVE_FLINT = False

T_START = time.time()
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
SRC = REPO / "research_archive/2026-10-17_original_oct08_source/canonical_sources/Cathedral/Newton_Cathedral_Full_v61.py"
spec = importlib.util.spec_from_file_location("v61_s1_w18_item4", SRC)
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
M_V61 = Fr(v61.M_EXACT)
A0 = 1 - M_V61                                   # archived a = m - 3 r_s = 1 - M (P1.3a/P1.3d/P1.3e/W18)

# ----------------------------------------------------------------------------- Part A (W18's anchor, re-executed)
print("== Part A: native anchor ==")
gam, g5n = v61.gamma_matrices()
s1m = np.array([[0, 1], [1, 0]])
s3m = np.array([[1, 0], [0, -1]])
ok(np.array_equal(gam[0], np.kron(s1m, np.eye(2))) and np.array_equal(g5n, np.kron(s3m, np.eye(2))),
   "v61 basis: g0 = sigma1 (x) 1_2, g5 = sigma3 (x) 1_2 exactly")
ok(np.array_equal(g5n @ gam[0], np.kron(s3m @ s1m, np.eye(2))),
   "P-tie insertion g5 g0 = (sigma3 sigma1) (x) 1_2: the p = 0 ring is (2x2 ring) (x) 1_2, two identical copies")
SITES, DIRS = v61.SITES, v61.DIRECTIONS
ns, nd = len(SITES), len(DIRS)
ok((ns, nd, v61.NT) == (48, 11, 6), "archived lattice: 48 sites, 11 directions, 6 antiperiodic time slices")
Dw = v61.wilson_operator_from_links(np.ones((ns, nd), complex)) - float(M_V61) * np.eye(4 * ns)
V = np.zeros((4 * ns, 24))
for x, site in enumerate(SITES):
    for j in range(4):
        V[4 * x + j, 4 * site[0] + j] = 1 / np.sqrt(8)
T6n = np.zeros((L, L))
for t in range(L):
    T6n[t, (t + 1) % L] = -1 if t == L - 1 else 1
Pm4n, Pp4n = (np.eye(4) - gam[0]) / 2, (np.eye(4) + gam[0]) / 2
ring0 = np.kron(np.eye(L), float(A0) * np.eye(4)) - np.kron(T6n, Pm4n) - np.kron(T6n.T, Pp4n)
ok(np.abs(V.T @ Dw @ V - ring0).max() < 1e-12 and np.abs(Dw @ V - V @ (V.T @ Dw @ V)).max() < 1e-12,
   "v61 D_W - M at flat links leaves p = 0 invariant and equals a0 - P- T6 - P+ T6^-1 there (a0 = 1 - M, r_t = 1)")
ok(0 < A0 < 1, "archived a0 = 1 - M lies in (0, 1), so a0 * r_t > 0 at the archived r_t = 1")

# ----------------------------------------------------------------------------- Part B: Fock space, transfer matrix
print("== Part B: the transfer matrix on F = Lambda C^2 (one copy) ==")
a, e, r = sp.symbols("a e0 r_t", real=True)
z = sp.symbols("z", nonzero=True)
p = sp.symbols("p", real=True)
sm = sp.Matrix([[0, 1], [0, 0]])                  # one-mode annihilator on (|0>, |1>)
sz = sp.diag(1, -1)
I2 = sp.eye(2)
cu = sp.kronecker_product(sm, I2)                 # basis index 2 n_u + n_chi: |00>, |01>, |10>, |11>
cc = sp.kronecker_product(sz, sm)                 # Jordan-Wigner string on u
I4 = sp.eye(4)
Z4 = sp.zeros(4, 4)
ok(cu * cc + cc * cu == Z4 and cu * cu == Z4 and cc * cc == Z4
   and cu * cu.T + cu.T * cu == I4 and cc * cc.T + cc.T * cc == I4 and cu * cc.T + cc.T * cu == Z4,
   "c_u, c_chi satisfy the canonical anticommutation relations on F (dim 4)")
NU, NCH = cu.T * cu, cc.T * cc
NTOT = NU + NCH
PAR = sp.diag(*[(-1) ** int(NTOT[i, i]) for i in range(4)])
QCH = NU - NCH                                    # the U(1) charge: n_u + n_d - 1 = n_u - n_chi
ok(NTOT == sp.diag(0, 1, 1, 2) and PAR == sp.diag(1, -1, -1, 1), "occupation N = diag(0, 1, 1, 2), parity diag(1, -1, -1, 1)")
D = sp.diag(*[a ** (2 - int(NTOT[i, i])) * r ** int(NTOT[i, i]) for i in range(4)])     # a^2 (r/a)^N: the hop
B = I4 - (e / a) * cc * cu                        # the pair operator exp(-(e0/a) c_chi c_u)
TM = sp.simplify(B.T * D * B)
TCLOSED = sp.Matrix([[a ** 2, 0, 0, -a * e], [0, a * r, 0, 0], [0, 0, a * r, 0], [-a * e, 0, 0, r ** 2 + e ** 2]])
ok(sp.simplify(TM - TCLOSED) == Z4,
   "T = B^T D B is the polynomial matrix: odd block a r_t 1_2, even block [[a^2, -a e0], [-a e0, r_t^2 + e0^2]]")
TM = TCLOSED
ok(TM == TM.T, "T is real symmetric (Hermitian) identically in (a, e0, r_t)")
ok(TM * PAR == PAR * TM and TM * QCH == QCH * TM,
   "T commutes with the fermion parity and with the U(1) charge n_u - n_chi (the pair term conserves charge)")
ok(TM.subs(e, 0) == D and sp.simplify(B.T * TM.subs(e, 0) * B - TM) == Z4,
   "e0 enters T only through the pair operator: T(e0) = B(e0)^T T(0) B(e0), T(0) = a^2 (r_t/a)^N")
ok(sp.expand(TM[1, 1] - a * r) == 0 and TM[1, 2] == 0 and TM[2, 2] == TM[1, 1],
   "the one-particle (odd) block is a r_t 1_2, independent of e0")

# ----------------------------------------------------------------------------- Part C: ring identities
print("== Part C: det X_N = Tr T^N (antiperiodic) and Tr (-1)^F T^N (periodic), N = 1..8, exact ==")


def int_det(M):
    if HAVE_FLINT:
        return int(flint.fmpz_mat(M).det())
    M = [row[:] for row in M]
    n, sign, prev = len(M), 1, 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def bareiss(M):
    global HAVE_FLINT
    keep, HAVE_FLINT = HAVE_FLINT, False
    try:
        return int_det(M)
    finally:
        HAVE_FLINT = keep


def two_x_ring(N, bc, av, ev, rv, eps=False):
    """2 X_N for one copy in the v61 basis (integer for integer a, e0, r_t). eps=True: on-site e0 g5 instead."""
    A2 = [[2 * av, 0], [0, 2 * av]]
    if eps:                                       # g5 = sigma3
        A2[0][0] += 2 * ev
        A2[1][1] -= 2 * ev
    else:                                         # g5 g0 = sigma3 sigma1 = [[0, 1], [-1, 0]]
        A2[0][1] += 2 * ev
        A2[1][0] -= 2 * ev
    PM2 = [[1, -1], [-1, 1]]                      # 2 P- with g0 = sigma1
    PP2 = [[1, 1], [1, 1]]                        # 2 P+
    M = [[0] * (2 * N) for _ in range(2 * N)]
    for t in range(N):
        for i in range(2):
            for j in range(2):
                M[2 * t + i][2 * t + j] += A2[i][j]
        tf, sf = (t + 1) % N, (bc if t == N - 1 else 1)       # (T psi)(t) = psi(t+1), wrap sign bc
        for i in range(2):
            for j in range(2):
                M[2 * t + i][2 * tf + j] -= rv * sf * PM2[i][j]          # -r_t P- (x) T
                M[2 * tf + i][2 * t + j] -= rv * sf * PP2[i][j]          # -r_t P+ (x) T^-1 = T^T
    return M


def tmat(av, ev, rv, eps=False):
    if eps:
        return [[av * av, 0, 0, -av * ev], [0, av * rv, 0, 0], [0, 0, av * rv, 0], [av * ev, 0, 0, rv * rv - ev * ev]]
    return [[av * av, 0, 0, -av * ev], [0, av * rv, 0, 0], [0, 0, av * rv, 0], [-av * ev, 0, 0, rv * rv + ev * ev]]


def mat_mul(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))] for i in range(len(X))]


def traces(Tm, N):
    P = [[int(i == j) for j in range(4)] for i in range(4)]
    for _ in range(N):
        P = mat_mul(P, Tm)
    par = [1, -1, -1, 1]
    return sum(P[i][i] for i in range(4)), sum(par[i] * P[i][i] for i in range(4))


if HAVE_FLINT:
    Mx = two_x_ring(6, -1, 3, -2, 5)
    ok(int_det(Mx) == bareiss(Mx), "flint determinant agrees with the Bareiss fallback (one 12 x 12 check)")
NPTS = 0
for N in range(1, 9):
    rng = range(-N, N + 1)
    bad = []
    for av in rng:
        for ev in rng:
            for rv in rng:
                tr_ap, tr_p = traces(tmat(av, ev, rv), N)
                if int_det(two_x_ring(N, -1, av, ev, rv)) != 4 ** N * tr_ap:
                    bad.append(("AP", av, ev, rv))
                if int_det(two_x_ring(N, 1, av, ev, rv)) != 4 ** N * tr_p:
                    bad.append(("P", av, ev, rv))
                NPTS += 1
    ok(not bad, f"N = {N}: det X_N(AP) = Tr T^N and det X_N(P) = Tr (-1)^F T^N on the {(2 * N + 1) ** 3} points of "
       f"{{-{N}..{N}}}^3 (per-variable degree <= {2 * N}): polynomial identities in Z[a, e0, r_t]")
print(f"      ({NPTS} grid points, both boundary conditions)")

# ----------------------------------------------------------------------------- Part D: spectrum = pole
print("== Part D: the spectrum of T is P1.3c's pole ==")
g0s = sp.Matrix([[0, 1], [1, 0]])
g5s = sp.Matrix([[1, 0], [0, -1]])
g50s = g5s * g0s
Pms, Pps = (I2 - g0s) / 2, (I2 + g0s) / 2
XZ = (a * I2 + e * g50s) - r * Pms * z - r * Pps / z          # one-copy p = 0 symbol, T -> z
detz = sp.simplify(XZ.det())
ok(sp.simplify(detz - (a ** 2 + r ** 2 + e ** 2 - a * r * (z + 1 / z))) == 0,
   "det X(z) = a^2 + r_t^2 + e0^2 - a r_t (z + 1/z): its zeros are P1.3c's P-tie pole equation")
ok(sp.simplify(sp.expand_complex(detz.subs(z, sp.exp(sp.I * p))).rewrite(sp.cos)
               - (a ** 2 + r ** 2 - 2 * a * r * sp.cos(p) + e ** 2)) == 0,
   "det X(e^{ip}) = E(p)^2 + e0^2 with P1.3c's archived branch E(p)^2 = a^2 + r_t^2 - 2 a r_t cos p")
tau = sp.symbols("tau")
EVEN = sp.Matrix([[TM[0, 0], TM[0, 3]], [TM[3, 0], TM[3, 3]]])
chi_even = sp.expand(EVEN.charpoly(tau).as_expr())
ok(sp.expand(chi_even - (tau ** 2 - (a ** 2 + r ** 2 + e ** 2) * tau + a ** 2 * r ** 2)) == 0,
   "even block: tau+ + tau- = a^2 + r_t^2 + e0^2 and tau+ tau- = (a r_t)^2")
ok(sp.expand(chi_even.subs(tau, a * r * z) + sp.expand(a * r * z * detz)) == 0,
   "charpoly_even(a r_t z) = -a r_t z det X(z) identically: the even eigenvalues are tau+- = a r_t z0^{+-1}, z0^{+-1} the poles")
ok(sp.expand(EVEN.det() - a ** 2 * r ** 2) == 0 and sp.expand(EVEN.trace() - (a ** 2 + r ** 2 + e ** 2)) == 0,
   "even block det = (a r_t)^2 and trace = a^2 + r_t^2 + e0^2 (identities); with the odd block a r_t 1_2, Sylvester "
   "gives T > 0 iff a r_t > 0, for every real e0")
# exact inertia census of the actual 4 x 4 matrix: T is real symmetric, so all roots of its charpoly are real and
# Descartes' rule of signs counts the positive and negative eigenvalues exactly.
def sign_changes(cs):
    s = [c for c in cs if c != 0]
    return sum(1 for x, y in zip(s, s[1:]) if (x > 0) != (y > 0))


def inertia_exact(Mq):
    cs = Mq.charpoly(tau).all_coeffs()                       # degree 4 .. 0, exact rationals
    nzero = 0
    while cs and cs[-1] == 0:
        cs, nzero = cs[:-1], nzero + 1
    npos = sign_changes(cs)
    deg = len(cs) - 1
    nneg = sign_changes([c * (-1) ** (deg - k) for k, c in enumerate(cs)])
    return npos, nneg, nzero


def Q(x):
    return sp.Rational(x.numerator, x.denominator)


for (av, ev, rv), want in [((A0, Fr(0), Fr(1)), (4, 0, 0)), ((A0, Fr(1, 3), Fr(1)), (4, 0, 0)),
                           ((A0, Fr(5), Fr(1)), (4, 0, 0)), ((Fr(2), Fr(-1, 7), Fr(3, 2)), (4, 0, 0)),
                           ((Fr(-1, 2), Fr(3), Fr(1)), (2, 2, 0)), ((A0, Fr(1, 2), Fr(-1)), (2, 2, 0)),
                           ((Fr(0), Fr(1, 2), Fr(1)), (1, 0, 3)), ((Fr(-1, 2), Fr(1, 3), Fr(-1)), (4, 0, 0))]:
    Tq = TCLOSED.subs({a: Q(av), e: Q(ev), r: Q(rv)})
    got = inertia_exact(Tq)
    odd_neg = all(Tq[i, i] < 0 for i in (1, 2))
    ok(got == want and (got[1] == 0 or odd_neg),
       f"census (a, e0, r_t) = ({av}, {ev}, {rv}): inertia of T (pos, neg, zero) = {got} (exact, Descartes)"
       f"{'' if got[1] == 0 else '; the negative pair is the one-particle block: a r_t < 0, pole z0 < 0'}")
ok(TCLOSED.subs({a: -a, e: -e, r: -r}, simultaneous=True) == TCLOSED,
   "T (so every ring partition function) is invariant under (a, e0, r_t) -> -(a, e0, r_t); W18's link RP is not "
   "(it needs r_t >= 0): T > 0 (a r_t > 0) and link RP are incomparable conditions")
mp.mp.dps = 60
for ev in [Fr(0), Fr(1, 3), Fr(1), Fr(5)]:
    A, R, E0 = mp.mpf(A0.numerator) / A0.denominator, mp.mpf(1), mp.mpf(ev.numerator) / ev.denominator
    Tn = mp.matrix([[A * A, 0, 0, -A * E0], [0, A * R, 0, 0], [0, 0, A * R, 0], [-A * E0, 0, 0, R * R + E0 * E0]])
    w = sorted([mp.re(x) for x in mp.eig(Tn)[0]], reverse=True)
    E1 = mp.log(w[0] / (A * R))
    Hs = [-mp.log(x / w[0]) for x in w]
    ok(all(x > 0 for x in w) and abs(Hs[1] - E1) < mp.mpf(10) ** -50 and abs(Hs[2] - E1) < mp.mpf(10) ** -50
       and abs(Hs[3] - 2 * E1) < mp.mpf(10) ** -50,
       f"archived point a0 = 1 - M, r_t = 1, e0 = {ev}: T > 0 and H = -ln(T/tau+) has spectrum {{0, E1, E1, 2 E1}}, "
       f"E1 = {mp.nstr(E1, 15)}")
    ok(abs(mp.cosh(E1) - (A * A + R * R + E0 * E0) / (2 * A * R)) < mp.mpf(10) ** -50
       and abs(2 * A * R * (mp.cosh(E1) - 1) - ((A - R) ** 2 + E0 ** 2)) < mp.mpf(10) ** -50,
       f"  e0 = {ev}: cosh E1 = (a^2 + r_t^2 + e0^2)/(2 a r_t), i.e. 2 a r_t (cosh E1 - 1) = (a - r_t)^2 + e0^2")
    z0 = mp.exp(E1)
    ok(abs(A * A + R * R + E0 * E0 - A * R * (z0 + 1 / z0)) < mp.mpf(10) ** -50,
       f"  e0 = {ev}: z0 = e^E1 solves P1.3c's pole equation (transfer gap = pole energy)")
    if ev == 0:
        ok(abs(E1 - mp.log(R / A)) < mp.mpf(10) ** -50, "  e0 = 0: E1 = ln(r_t / a0) (the consolidation's E*)")

# ----------------------------------------------------------------------------- Part E: twisted mass
print("== Part E: e0 g5 g0 is the Wilson twisted mass at p = 0; the eps-tie is not ==")
U2 = (I2 + sp.I * g0s) / sp.sqrt(2)
ok(sp.simplify(U2 * U2.H - I2) == sp.zeros(2, 2) and sp.simplify(U2 * Pms - Pms * U2) == sp.zeros(2, 2)
   and sp.simplify(U2 * Pps - Pps * U2) == sp.zeros(2, 2),
   "U = (1 + i g0)/sqrt2 = exp(i pi g0 / 4) is unitary and commutes with P+- (so with both temporal hops)")
ok(sp.simplify(U2.inv() * g50s * U2 - sp.I * g5s) == sp.zeros(2, 2), "U^-1 (g5 g0) U = i g5 exactly")
# the whole 24-dim p = 0 sector at the archived ring, symbolic in (a, e0, r_t)
g0f, g5f = sp.kronecker_product(g0s, I2), sp.kronecker_product(g5s, I2)
I4f = sp.eye(4)
Uf = sp.kronecker_product(sp.eye(L), sp.kronecker_product(U2, I2))
T6s = sp.zeros(L, L)
for t in range(L):
    T6s[t, (t + 1) % L] = -1 if t == L - 1 else 1
Pmf, Ppf = (I4f - g0f) / 2, (I4f + g0f) / 2


def ring24(Aon):
    return sp.kronecker_product(sp.eye(L), Aon) - r * sp.kronecker_product(T6s, Pmf) - r * sp.kronecker_product(T6s.T, Ppf)


Xp = ring24(a * I4f + e * g5f * g0f)
Xtm = ring24(a * I4f + sp.I * e * g5f)
ok(sp.simplify(Uf.inv() * Xp * Uf - Xtm) == sp.zeros(24, 24),
   "whole p = 0 sector (24 x 24, archived ring): U^-1 X_P U = (a + i e0 g5) - r_t P- T6 - r_t P+ T6^-1, the Wilson "
   "twisted-mass operator with mu = e0 (both copies twisted alike), identically in (a, e0, r_t)")
# teeth: the eps-tie (on-site e0 g5) under the same construction
XZe = (a * I2 + e * g5s) - r * Pms * z - r * Pps / z
ok(sp.simplify(XZe.det() - (a ** 2 + r ** 2 - e ** 2 - a * r * (z + 1 / z))) == 0,
   "eps-tie: det X_eps(z) = a^2 + r_t^2 - e0^2 - a r_t (z + 1/z), P1.3c's eps pole equation (a level SHIFT)")
bad = []
for N in range(1, 7):
    rng = range(-N, N + 1)
    for av in rng:
        for ev in rng:
            for rv in rng:
                tr_ap, tr_p = traces(tmat(av, ev, rv, eps=True), N)
                if int_det(two_x_ring(N, -1, av, ev, rv, eps=True)) != 4 ** N * tr_ap:
                    bad.append(("AP", N, av, ev, rv))
                if int_det(two_x_ring(N, 1, av, ev, rv, eps=True)) != 4 ** N * tr_p:
                    bad.append(("P", N, av, ev, rv))
ok(not bad, "eps-tie: the same construction gives T_eps (even block [[a^2, -a e0], [a e0, r_t^2 - e0^2]]) with "
   "det X_N = Tr T_eps^N (AP) and Tr (-1)^F T_eps^N (P), N = 1..6, exact grids")
TE = sp.Matrix(tmat(a, e, r, eps=True))
ok(sp.simplify(TE - TE.T) != Z4 and sp.expand((TE - TE.T)[0, 3]) == -2 * a * e,
   "teeth: T_eps is NOT symmetric for a e0 != 0 (anti-Hermitian pair term; P1.3e: the eps-tie fails link RP)")
ok(sp.expand(sp.Matrix([[TE[0, 0], TE[0, 3]], [TE[3, 0], TE[3, 3]]]).charpoly(tau).as_expr()
             - (tau ** 2 - (a ** 2 + r ** 2 - e ** 2) * tau + a ** 2 * r ** 2)) == 0,
   "eps-tie even block: tau+ + tau- = a^2 + r_t^2 - e0^2: e0 lowers the gap (closes at |e0| = |a - r_t|), unlike the P-tie")

# ----------------------------------------------------------------------------- Part F: the p = 0 sector, two copies
print("== Part F: the p = 0 sector (two copies) ==")
for (av, ev, rv) in [(A0, Fr(1, 3), Fr(1)), (Fr(2), Fr(-1, 7), Fr(3, 2)), (Fr(-1, 2), Fr(3), Fr(1))]:
    Xs = sp.Matrix(ring24(a * I4f + e * g5f * g0f)).subs({a: sp.Rational(av.numerator, av.denominator),
                                                          e: sp.Rational(ev.numerator, ev.denominator),
                                                          r: sp.Rational(rv.numerator, rv.denominator)})
    T1 = TCLOSED.subs({a: sp.Rational(av.numerator, av.denominator), e: sp.Rational(ev.numerator, ev.denominator),
                       r: sp.Rational(rv.numerator, rv.denominator)})
    T2 = sp.kronecker_product(T1, T1)
    ok(Xs.det() == (T2 ** L).trace() and Xs.det() == ((T1 ** L).trace()) ** 2,
       f"(a, e0, r_t) = ({av}, {ev}, {rv}): det X_sector (24 x 24) = Tr (T (x) T)^6 = (Tr T^6)^2 exactly")
print("note: dim F = 4, dim F (x) F = 16, so End(F) = 16 and End(F (x) F) = 256, the OS ranks W18 (iii), (v) executed;")
print("      that identification is the standard OS-Fock correspondence and is not executed here (RESULT, scope).")

print()
print(f"PROVED (executed, exact): {N_OK} checks; {time.time() - T_START:.1f} s.")
print("On the archived v61 p = 0 sector at flat links, after C13, the P-tie has the transfer matrix T (Part B) on the")
print("4-dim Fock space of each copy: det X_N = Tr T^N (AP) for N = 1..8 as polynomial identities. Its spectrum is")
print("{tau+, a r_t, a r_t, tau-} with tau+- = a r_t z0^{+-1}, z0 P1.3c's pole; T > 0 iff a r_t > 0; e0 g5 g0 is the")
print("Wilson twisted mass at p = 0 (U = exp(i pi g0/4)), entering T only through a Bogoliubov pair operator.")
