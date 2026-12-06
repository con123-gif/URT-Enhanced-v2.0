#!/usr/bin/env python3
"""s1 · P1.4e · CLASSIFICATION certificate: product compatibility (PC) on the GENERAL A5-equivariant Hopf lifts.

Setting (P1.4a-d; checks s1.hopf_eigen15_a5_type ... s1.hopf_c_product_compatibility).  H8 = 4_3 + 4_5 on the 20 Hopf
faces, F' = pullback along fof, P_n = charge-n sheet of the fibre Z10, E15 = the L = 15 projector, X = the rational
antisymmetric A5-commutant on H8 (X^2 = -15 P_h).  General lift: T = sum_{n = +-2, +-4} T_n,
    T_n = lambda_n P_n F' P_h + mu_n P_n F' X P_h      (8 complex unknowns),
PC_k:  E15 P_k[(Ty)(Ty')] = T_k(P_h(y . y'))  for all y, y' in H8 (the face product y . y').
Parts
  A, B  anchor and Q(zeta_10) arithmetic, re-executed exactly as in P1.4c/d (archived hopf_charged_carrier.py).
  C  the 8 maps {P_nF'P_h, P_nF'XP_h} (n = +-2, +-4) are independent and land in V_n^15: they span Hom_A5(H8, C(2I)).
  D  exact coordinates of every sheet-pair product E15[(P_nF'X^p a)(P_mF'X^q a')] and of the face-product lifts
     P_kF'X^pP_h(X^s a . X^t a') on the four charged channels k = +-2, +-4 (every block = scalar x kappa_k).
  E  the PC system as polynomials over Q(zeta_10) in the 8 unknowns; the per-sheet solutions of P1.4d satisfy it.
  F  local structure: Jacobian ranks (exact, over Q(zeta_10)); Krull => every PC_4 component has dim >= 2.
  G  completeness: a Groebner basis of PC_all over K = Q(zeta_10): zero-dimensional, exactly 21 solutions.
No fitted or measured input, no random matrix.  delta* and delta_cl do not enter.  Exits non-zero on any failure.
"""
import cmath
import contextlib
import io
import runpy
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np

T0 = time.time()
ROOT = Path(__file__).resolve().parents[3]
ARCH = ROOT / "research_archive/2026-11-12_hopf_charged_carrier/hopf_charged_carrier.py"
NCHK = 0
FAILS = []


def check(cond, msg):
    global NCHK
    NCHK += 1
    print(("  ok    " if cond else "  FAIL  ") + msg)
    if not cond:
        FAILS.append(msg)


# ---------------------------------------------------------------------------------------------------- A. anchor
print("A  archived original hopf_charged_carrier.py -> exact data (as in P1.4a)")
with contextlib.redirect_stdout(io.StringIO()):
    DAT = runpy.run_path(str(ARCH))
Gf, multA, ziA, P3f, P5f, adjFf, fof = (DAT[k] for k in ("G", "mult", "zi", "P3", "P5", "adjF", "fof"))
multA = np.asarray(multA, dtype=np.int64)
fof = np.asarray(fof, dtype=np.int64)
ziA = [int(t) for t in ziA]
N = 120
S5F = 5 ** 0.5
PHI = (1 + S5F) / 2
CAND = {(0, 0): 0.0, (2, 0): 0.5, (-2, 0): -0.5, (4, 0): 1.0, (-4, 0): -1.0,
        (1, 1): PHI / 2, (-1, -1): -PHI / 2, (-1, 1): 1 / (2 * PHI), (1, -1): -1 / (2 * PHI)}


def exact_coord(x):
    hits = [k for k, v in CAND.items() if abs(v - x) < 1e-9]
    assert len(hits) == 1, x
    return hits[0]


EX = [tuple(exact_coord(float(c)) for c in row) for row in Gf]


def zm5(x, y):
    return (x[0] * y[0] + 5 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def qprod(p, q):
    s = lambda *t: (sum(u[0] for u in t), sum(u[1] for u in t))
    n = lambda u: (-u[0], -u[1])
    a, b = p, q
    raw = (s(zm5(a[0], b[0]), n(zm5(a[1], b[1])), n(zm5(a[2], b[2])), n(zm5(a[3], b[3]))),
           s(zm5(a[0], b[1]), zm5(a[1], b[0]), zm5(a[2], b[3]), n(zm5(a[3], b[2]))),
           s(zm5(a[0], b[2]), zm5(a[2], b[0]), zm5(a[3], b[1]), n(zm5(a[1], b[3]))),
           s(zm5(a[0], b[3]), zm5(a[3], b[0]), zm5(a[1], b[2]), n(zm5(a[2], b[1]))))
    assert all(c[0] % 4 == 0 and c[1] % 4 == 0 for c in raw)
    return tuple((c[0] // 4, c[1] // 4) for c in raw)


IDX = {e: i for i, e in enumerate(EX)}
check(len(IDX) == N, "the 120 archived icosians are distinct exact points of Z[sqrt5]/4")
check(all(IDX.get(qprod(EX[i], EX[j]), -1) == multA[i, j] for i in range(N) for j in range(N)),
      "the archived multiplication table is the exact quaternion product (14400 entries): G = 2I")
ONE = IDX[((4, 0), (0, 0), (0, 0), (0, 0))]
z = ziA[1]
check(EX[z][0] == (1, 1) and ziA[0] == ONE and all(multA[ziA[k], z] == ziA[(k + 1) % 10] for k in range(10))
      and len(set(ziA)) == 10, "archived zi = <z>, Re z = phi/2, z^k in order, order 10")
w = int(np.argmin(np.abs(Gf - np.asarray(DAT["w"])).sum(1)))
W6 = [ONE]
for _ in range(5):
    W6.append(int(multA[W6[-1], w]))
check(EX[w][0] == (2, 0) and multA[W6[-1], w] == ONE and len(set(W6)) == 6
      and all(len({int(fof[multA[q, h]]) for h in W6}) == 1 for q in range(N))
      and sorted(np.bincount(fof).tolist()) == [6] * 20, "fof = the 20 right cosets q<w>, w of order 6 (Re w = 1/2)")
FREP = [int(np.where(fof == f)[0][0]) for f in range(20)]
FPERM = np.array([[int(fof[multA[g, FREP[f]]]) for f in range(20)] for g in range(N)])
ADJ = np.rint(adjFf).astype(np.int64)
check(np.abs(adjFf - ADJ).max() == 0 and all((ADJ[np.ix_(FPERM[g], FPERM[g])] == ADJ).all() for g in range(N)),
      "archived adjF is an exact 0/1 graph invariant under the left 2I action on faces")
I20 = np.eye(20, dtype=object)
AO = ADJ.astype(object)
FAC = {"x-3": AO - 3 * I20, "x2-5": AO.dot(AO) - 5 * I20, "x-1": AO - I20, "x": AO.copy(), "x+2": AO + 2 * I20}


def fprod(skip):
    M = I20.copy()
    for k, F in FAC.items():
        if k != skip:
            M = M.dot(F)
    return M


check(not fprod(None).any(), "face graph minimal polynomial (x-3)(x^2-5)(x-1)x(x+2) = 0 (dodecahedral)")
N3, N5 = fprod("x"), fprod("x+2")
c3 = (-3) * (-5) * (-1) * 2          # product of the other factors at x = 0
c5 = (-5) * (-1) * (-3) * (-2)       # ... at x = -2
P3 = np.vectorize(lambda t: Fraction(int(t), c3), otypes=[object])(N3)
P5 = np.vectorize(lambda t: Fraction(int(t), c5), otypes=[object])(N5)
PH = P3 + P5
check((P3.dot(P3) == P3).all() and (P5.dot(P5) == P5).all() and not P3.dot(P5).any()
      and sum(P3[i, i] for i in range(20)) == 4 and sum(P5[i, i] for i in range(20)) == 4,
      "exact P3, P5 (face-Laplacian 3 and 5 eigenprojectors) are orthogonal idempotents of rank 4")
check(np.abs(np.array(P3, dtype=float) - P3f).max() < 1e-12 and np.abs(np.array(P5, dtype=float) - P5f).max() < 1e-12,
      "exact P3, P5 equal the archived float P3, P5 (max deviation < 1e-12)")
# the antisymmetric A5-commutant on H8 (P1.4a Lemma 3): X = P_h (O - O^T) P_h for the first antisymmetric orbital
orb = -np.ones((20, 20), dtype=np.int64)
norb = 0
for f in range(20):
    for f2 in range(20):
        if orb[f, f2] < 0:
            for g in range(N):
                orb[FPERM[g][f], FPERM[g][f2]] = norb
            norb += 1
X = None
for k in range(norb):
    O = (orb == k).astype(object)
    Xk = PH.dot(O - O.T).dot(PH)
    if Xk.any():
        X = Xk
        break
check(norb == 8 and X is not None and (X.dot(X) == -15 * PH).all() and (X.T == -X).all(),
      "X = P_h(O - O^T)P_h (first antisymmetric face orbital) is rational, antisymmetric, X^2 = -15 P_h: J = X/sqrt15")
check(not P3.dot(X).dot(P3).any() and not P5.dot(X).dot(P5).any(), "X maps 4_3 into 4_5 and 4_5 into 4_3")
check(all((X[np.ix_(FPERM[g], FPERM[g])] == X).all() for g in range(N)), "X commutes with the A5 action on faces")

# --------------------------------------------------------------------------------- B. Q(zeta_10) and the sheets
print("B  Q(zeta_10) arithmetic and the Hopf sheet operators on functions on 2I (exact)")


def zeta_shift(v):                    # multiply a coefficient 4-vector (on 1, z, z^2, z^3) by zeta
    return np.array([-v[3], v[0] + v[3], v[1] - v[3], v[2] + v[3]], dtype=object)


ZC = [np.array([1, 0, 0, 0], dtype=object)]
for _ in range(9):
    ZC.append(zeta_shift(ZC[-1]))
ZM = []                               # 4x4 matrices of multiplication by zeta^m
for m in range(10):
    cols = [np.array([1 if i == j else 0 for i in range(4)], dtype=object) for j in range(4)]
    for _ in range(m):
        cols = [zeta_shift(c) for c in cols]
    ZM.append(np.array(cols, dtype=object).T)


def zmul(f, g):                       # pointwise product of arrays (..., 4) over Q(zeta_10)
    f = np.asarray(f, dtype=object)
    g = np.asarray(g, dtype=object)
    c = [sum(f[..., i] * g[..., k - i] for i in range(max(0, k - 3), min(3, k) + 1)) for k in range(7)]
    return np.stack([c[0] - c[4] - c[5], c[1] + c[4] - c[6], c[2] - c[4], c[3] + c[4]], axis=-1)


check(all((zmul(ZC[a], ZC[b]) == ZC[(a + b) % 10]).all() for a in range(10) for b in range(10))
      and (ZC[5] == np.array([-1, 0, 0, 0], dtype=object)).all(),
      "Q(zeta_10) = Q[x]/(x^4 - x^3 + x^2 - x + 1): zeta^a zeta^b = zeta^(a+b) for all a, b; zeta^5 = -1")
GAL = {k: np.array([ZC[(k * j) % 10] for j in range(4)], dtype=object).T for k in (1, 3, 7, 9)}


def gal(v, k):                        # the automorphism zeta -> zeta^k
    return GAL[k].dot(np.asarray(v, dtype=object))


def conj(v):                          # complex conjugation = zeta -> zeta^9 (zeta = e^{2 pi i/10})
    return gal(v, 9)


def zinv(v):
    num = zmul(zmul(gal(v, 3), gal(v, 7)), gal(v, 9))
    nrm = zmul(v, num)
    assert all(x == 0 for x in nrm[1:]) and nrm[0] != 0
    return np.array([Fraction(x) / nrm[0] for x in num], dtype=object)


ZERO = np.zeros(4, dtype=object)
F15 = Fraction(1, 15)
EVAL_OK = []
SQ5 = ZC[0] + 2 * ZC[2] - 2 * ZC[3]                                   # sqrt5 = 1 + 2 z^2 - 2 z^3
check((zmul(SQ5, SQ5) == 5 * ZC[0]).all() and abs(sum(float(SQ5[k]) * cmath.exp(2j * cmath.pi * k / 10)
                                                       for k in range(4)) - S5F) < 1e-12,
      "sqrt5 = 1 + 2 zeta^2 - 2 zeta^3 is +sqrt5 under zeta = e^{2 pi i/10} (the embedding of the archived phi)")


def to_c(v):
    return sum(float(v[k]) * cmath.exp(2j * cmath.pi * k / 10) for k in range(4))


CPHI = [i for i in range(N) if EX[i][0] == (1, 1)]
check(len(CPHI) == 12 and all(IDX[qprod(qprod(EX[g], EX[c]), EX[int(np.where(multA[g] == ONE)[0][0])])] in CPHI
                              for g in range(N) for c in CPHI),
      "C_phi = the 12 icosians with Re = phi/2 is a conjugacy class (so right A-multiplication preserves every sheet)")
ZT = [multA[:, ziA[t]] for t in range(10)]                             # q -> q z^t
RC = multA[:, CPHI]                                                   # q -> q c


def lift(u):                          # F'u on 2I (u a rational face function), as Q(zeta)-valued 120 x 4
    out = np.zeros((N, 4), dtype=object)
    out[:, 0] = np.asarray(u, dtype=object)[fof]
    return out


def proj(f, n):                       # 10 P_n f,  (P_n f)(q) = (1/10) sum_t zeta^{n t} f(q z^t)
    out = np.zeros((N, 4), dtype=object)
    for t in range(10):
        out = out + f[ZT[t]].dot(ZM[(n * t) % 10].T)
    return out


def Lop(f):                           # L = 12 - A_right on Q(zeta)-valued functions
    return 12 * f - f[RC].sum(axis=1)


def e15(f):                           # 15 E15 on the sheets +-2, +-4: (L - 12)(L^2 - 20 L + 80)
    lf = Lop(f)
    g = Lop(lf) - 20 * lf + 80 * f
    return Lop(g) - 12 * g


def in_sheet(f, n):                   # f(q z) = zeta^{-n} f(q)
    return (f[ZT[1]] == f.dot(ZM[(-n) % 10].T)).all()


def is_l15(f):
    return (Lop(f) == 15 * f).all()



def show(v):
    terms = [f"{v[k]}" + ("" if k == 0 else f" z^{k}") for k in range(4) if v[k] != 0]
    return " + ".join(terms) if terms else "0"


# --------------------------------------------- C. which sheets F'H8 occupies; the leak-free operator identity
print("C  the general lift: {P_nF'P_h, P_nF'XP_h} (n = +-2, +-4) span Hom_A5(H8, C(2I))")
cols3 = []
for f in range(20):
    v = N3[:, f]
    trial = cols3 + [v]
    R = [[Fraction(int(x)) for x in col] for col in trial]
    rank = 0
    for c in range(20):
        piv = next((i for i in range(rank, len(R)) if R[i][c] != 0), None)
        if piv is None:
            continue
        R[rank], R[piv] = R[piv], R[rank]
        for i in range(len(R)):
            if i != rank and R[i][c] != 0:
                fac = R[i][c] / R[rank][c]
                R[i] = [R[i][j] - fac * R[rank][j] for j in range(20)]
        rank += 1
    if rank == len(trial):
        cols3.append(v)
    if len(cols3) == 4:
        break
a3 = [np.array([Fraction(int(x)) for x in v], dtype=object) for v in cols3]
xa = [X.dot(v) for v in a3]
BAS = a3 + xa                                                          # basis of H8 = 4_3 + 4_5 (rational)
check(len(a3) == 4 and all((P3.dot(v) == v).all() for v in a3) and all((P5.dot(v) == v).all() for v in xa),
      "basis b_1..b_8 of H8: a_i in 4_3 (integer columns of the P3 numerator), X a_i in 4_5 (as in P1.4c)")
SH = (2, 8, 4, 6)                                                      # n = 2, -2, 4, -4 (mod 10)
SN = {2: 2, 8: -2, 4: 4, 6: -4}
FL = [lift(v) for v in BAS]                                            # F' b_i (rational, Q(zeta)-valued)
LIFTS = {(i, n): proj(FL[i], n) for i in range(8) for n in range(10)}  # 10 P_n F' b_i, all 10 sheets
check(all(not LIFTS[(i, n)].any() for i in range(8) for n in range(10) if n not in SH)
      and all((sum(LIFTS[(i, n)] for n in SH) == 10 * FL[i]).all() for i in range(8)),
      "F'b_i = sum over n = +-2, +-4 of P_n F'b_i exactly for all 8 basis vectors; the other 6 sheets vanish (Q55)")
check(all(in_sheet(LIFTS[(i, n)], SN[n]) and is_l15(LIFTS[(i, n)]) for i in range(8) for n in SH),
      "P_nF'P_h b_i and P_nF'XP_h a_i = P_nF'P_h(X a_i) lie in sheet n with L = 15 (n = +-2, +-4; 32 functions): "
      "both maps land in V_n^15 = the A5 irrep 4 (P1.4a)")


def tx(i, n):                         # 10 P_n F' X b_i  (X^2 = -15 on H8)
    return LIFTS[(i + 4, n)] if i < 4 else -15 * LIFTS[(i - 4, n)]


INDEP = True
for n in SH:
    M0 = np.concatenate([LIFTS[(i, n)].reshape(-1, 4) for i in range(8)])
    M1 = np.concatenate([tx(i, n).reshape(-1, 4) for i in range(8)])
    e = next(r for r in range(M0.shape[0]) if any(x != 0 for x in M0[r]))
    cf = zmul(M1[e], zinv(M0[e]))                                       # the only possible ratio
    INDEP = INDEP and any((zmul(np.broadcast_to(cf, M0.shape), M0)[r] != M1[r]).any() for r in range(M0.shape[0]))
check(INDEP, "P_nF'XP_h is not a Q(zeta)-multiple of P_nF'P_h on any of the 4 sheets (exact ratio test): with "
             "dim Hom_A5(H8, V_n^15) = 2 (P1.4a) they form a basis; the A5-irrep 4 occurs 4 times in C(2I) "
             "(regular representation), once per sheet +-2, +-4, so the 8 maps span Hom_A5(H8, C(2I)) (dim 8)")

# --------------------------------------------- D. exact coordinates on the charged channels k = +-2, +-4
print("D  coordinates: E15[(P_nF'X^p a_i)(P_mF'X^q a_j)] and P_kF'X^pP_h(X^s a_i . X^t a_j) = scalar x kappa_k")
CHAN = {4: [(2, 2), (8, 6), (6, 8)], 6: [(8, 8), (2, 4), (4, 2)],
        2: [(4, 8), (8, 4), (6, 6)], 8: [(6, 2), (2, 6), (4, 4)]}       # n + m = k (mod 10), n, m in {+-2, +-4}
IJ = [(i, j) for i in range(4) for j in range(i, 4)]
AA = [[a3[i] * a3[j] for j in range(4)] for i in range(4)]
KAP = {k: {(i, j): proj(lift(PH.dot(AA[i][j])), k) * Fraction(1, 10) for (i, j) in IJ} for k in CHAN}


def coeff(block, k):                  # block[(i, j)] = c * kappa_k[(i, j)] for all i <= j; return c (or None)
    ref = next((ij, q) for ij in IJ for q in range(N) if any(x != 0 for x in KAP[k][ij][q]))
    c = zmul(block[ref[0]][ref[1]], zinv(KAP[k][ref[0]][ref[1]]))
    ok = all((block[ij] == zmul(np.broadcast_to(c, (N, 4)), KAP[k][ij])).all() for ij in IJ)
    return c if ok else None


PSI, RHO = {}, {}
BLOCKOK = all(any(KAP[k][ij].any() for ij in IJ) for k in CHAN)
for k, prs in CHAN.items():
    for (n, m) in prs:
        for p in (0, 1):
            for q in (0, 1):
                blk = {(i, j): e15(zmul(LIFTS[(i + 4 * p, n)], LIFTS[(j + 4 * q, m)])) * Fraction(1, 1500) for (i, j) in IJ}
                c = coeff(blk, k)
                BLOCKOK = BLOCKOK and c is not None
                PSI[(n, m, p, q)] = c
    for p in (0, 1):
        for s_ in (0, 1):
            for t_ in (0, 1):
                blk = {}
                for (i, j) in IJ:
                    w = BAS[i + 4 * s_] * BAS[j + 4 * t_]
                    v = PH.dot(w) if p == 0 else X.dot(w)
                    blk[(i, j)] = proj(lift(v), k) * Fraction(1, 10)
                c = coeff(blk, k)
                BLOCKOK = BLOCKOK and c is not None
                RHO[(k, p, s_, t_)] = c
check(BLOCKOK, "every block (4 channels x 3 sheet pairs x 4 (p, q), and 4 channels x 8 face-product lifts; 10 entries each) "
               "is an exact Q(zeta)-multiple of kappa_k = P_kF'P_h(a_i . a_j) != 0 (Hom_A5(4 x 4, 4) = 1)")
check(all((PSI[(n, m, p, q)] == PSI[(m, n, q, p)]).all() for k, prs in CHAN.items() for (n, m) in prs
          for p in (0, 1) for q in (0, 1)), "pair symmetry psi_{n,m}(p, q) = psi_{m,n}(q, p) (commutative product)")
check(all((RHO[(k, p, 0, 1)] == RHO[(k, p, 1, 0)]).all() for k in CHAN for p in (0, 1)),
      "face-product lifts are symmetric: rho_k^p(0, 1) = rho_k^p(1, 0)")
check(all((PSI[(n, m, 0, 0)] + PSI[(n2, m2, 0, 0)] + PSI[(n3, m3, 0, 0)] == RHO[(k, 0, 0, 0)]).all()
          for k, ((n, m), (n2, m2), (n3, m3)) in CHAN.items()),
      "split identity on all four channels (P1.4d item 2, now k = +-2 too): sum over the 3 sheet pairs = the face-product lift")

# --------------------------------------------- E. the PC system over Q(zeta_10); the 20 pullbacks solve it
print("E  PC_k as polynomials in (lambda_n, mu_n) over Q(zeta_10); the 20 pullbacks R_gF'P_h (g in 2I/<w>) solve all k")
import flint
import sympy as sp

zs = sp.Symbol("z")
PHI10 = zs**4 - zs**3 + zs**2 - zs + 1
LAM = {n: sp.Symbol(f"l{SN[n]}") for n in SH}
MU = {n: sp.Symbol(f"m{SN[n]}") for n in SH}
UNK = [LAM[2], MU[2], LAM[8], MU[8], LAM[4], MU[4], LAM[6], MU[6]]


def zexpr(v):
    return sum(sp.Rational(Fraction(x).numerator, Fraction(x).denominator) * zs**k for k, x in enumerate(v))


def red(e):
    return sp.rem(sp.expand(e), PHI10, zs)


def psi_ext(n, m, p, q):              # psi_{n,m}(p, q) for p, q in {0, 1, 2}, X^2 = -15
    f = 1
    if p == 2:
        p, f = 0, -15 * f
    if q == 2:
        q, f = 0, -15 * f
    return f * zexpr(PSI[(n, m, p, q)])


EQ = {}
for k in CHAN:
    for (s_, t_) in ((0, 0), (0, 1), (1, 0), (1, 1)):
        lhs = 0
        for (n, m) in CHAN[k]:
            for al, cn in ((0, LAM[n]), (1, MU[n])):
                for be, cm in ((0, LAM[m]), (1, MU[m])):
                    lhs += cn * cm * psi_ext(n, m, s_ + al, t_ + be)
        rhs = LAM[k] * zexpr(RHO[(k, 0, s_, t_)]) + MU[k] * zexpr(RHO[(k, 1, s_, t_)])
        EQ[(k, s_, t_)] = red(lhs - rhs)
check(all(EQ[(k, 0, 1)] == EQ[(k, 1, 0)] for k in CHAN),
      "the (0,1) and (1,0) block equations coincide: PC_k is 3 quadratic equations per channel (Hom_A5(Sym^2 H8, 4) = 3)")
PC4 = [EQ[(k, s_, t_)] for k in (4, 6) for (s_, t_) in ((0, 0), (0, 1), (1, 1))]
PCALL = PC4 + [EQ[(k, s_, t_)] for k in (2, 8) for (s_, t_) in ((0, 0), (0, 1), (1, 1))]
for k, (s_, t_) in [(4, (0, 0)), (4, (0, 1)), (4, (1, 1))]:
    print(f"        PC_4 ({s_},{t_}): {EQ[(k, s_, t_)]} = 0")
# fibre covariance: (lambda_n, mu_n) -> zeta^n (lambda_n, mu_n) multiplies PC_k by zeta^k
COV = all(red(EQ[(k, s_, t_)].subs({**{LAM[n]: zs**n * LAM[n] for n in SH}, **{MU[n]: zs**n * MU[n] for n in SH}},
                                    simultaneous=True) - zs**k * EQ[(k, s_, t_)]) == 0
          for k in CHAN for (s_, t_) in ((0, 0), (0, 1), (1, 1)))
check(COV, "fibre covariance: (lambda_n, mu_n) -> zeta^{n}(lambda_n, mu_n) maps PC_k to zeta^k PC_k (all 12 equations): "
           "the fibre Z10 (effectively Z5 on even sheets) acts on the solution set")


def zc_to_sym(v):
    return zexpr(v)


def scal(cf, f):                      # multiply a Q(zeta)-valued function by the constant cf
    return zmul(np.broadcast_to(cf, f.shape), f)


SOL = []                                                               # coordinates of R_g F' P_h, g over the 20 cosets
COORDOK = True
for f in range(20):
    g = FREP[f]
    RG = [FL[i][multA[:, g]] for i in range(8)]                        # (R_g F' b_i)(q) = (F'b_i)(q g)
    COORDOK = COORDOK and all(not proj(RG[i], n).any() for i in range(8) for n in range(10) if n not in SH)
    co = {}
    for n in SH:
        A0, V0, V4 = LIFTS[(0, n)], proj(RG[0], n), proj(RG[4], n)
        q0 = next(q for q in range(N) if A0[q].any())
        beta = zmul(LIFTS[(4, n)][q0], zinv(A0[q0]))                       # T0_n X a_0 = beta T0_n a_0 (Schur)
        r0, r4 = zmul(V0[q0], zinv(A0[q0])), zmul(V4[q0], zinv(A0[q0]))  # = lam + beta mu, lam beta - 15 mu
        mu = zmul(zmul(r0, beta) - r4, zinv(zmul(beta, beta) + 15 * ZC[0]))  # beta^2 != -15 in Q(zeta)
        lam = r0 - zmul(beta, mu)
        COORDOK = COORDOK and all((proj(RG[i], n) == scal(lam, LIFTS[(i, n)]) + scal(mu, tx(i, n))).all() for i in range(8))
        co[n] = (lam, mu)
    SOL.append(co)
check(COORDOK, "for each of the 20 cosets g<w> (= the 20 faces), R_gF'b_i lies in the sheets +-2, +-4 and P_nR_gF'P_h = "
               "lambda_n P_nF'P_h + mu_n P_nF'XP_h exactly on all 8 basis vectors: the 20 pullbacks are general lifts")
KEYS = [tuple(tuple(SOL[f][n][0]) + tuple(SOL[f][n][1]) for n in SH) for f in range(20)]
check(len(set(KEYS)) == 20, "the 20 pullback lifts R_gF'P_h are pairwise distinct")
PCOK = True
for f in range(20):
    sub = {}
    for n in SH:
        sub[LAM[n]] = zc_to_sym(SOL[f][n][0])
        sub[MU[n]] = zc_to_sym(SOL[f][n][1])
    PCOK = PCOK and all(red(e.subs(sub)) == 0 for e in PCALL)
check(PCOK, "all 20 pullbacks R_gF'P_h satisfy PC on ALL four charged channels k = +-2, +-4 (12 equations, exact "
            "substitution over Q(zeta_10))")
PERSHEET = [f for f in range(20) if all(not SOL[f][n][1].any() for n in SH)]
check(len(PERSHEET) == 5 and all(any(all((SOL[f][n][0] == ZC[(SN[n] * a) % 10]).all() for n in SH) for a in range(5))
                                 for f in PERSHEET),
      "exactly 5 of the 20 have mu = 0: they are P1.4d's per-sheet solutions lambda_n = zeta^{na} (g in <z><w>); the other "
      "15 have mu != 0 on every sheet pair they occupy (non-per-sheet lifts)")
ORB = set()
for f in range(20):
    ORB.add(frozenset(KEYS[f2] for f2 in range(20)
                      if any(all((SOL[f2][n][0] == zmul(ZC[(SN[n] * a) % 10], SOL[f][n][0])).all()
                                 and (SOL[f2][n][1] == zmul(ZC[(SN[n] * a) % 10], SOL[f][n][1])).all() for n in SH)
                             for a in range(5))))
check(len(ORB) == 4 and all(len(o) == 5 for o in ORB),
      "under the fibre Z5 the 20 pullbacks form exactly 4 free orbits of 5")
COK = all((SOL[f][8][0] == conj(SOL[f][2][0])).all() and (SOL[f][8][1] == conj(SOL[f][2][1])).all()
          and (SOL[f][6][0] == conj(SOL[f][4][0])).all() and (SOL[f][6][1] == conj(SOL[f][4][1])).all() for f in range(20))
check(COK, "charge conjugation C (lambda_-n = conj lambda_n, mu_-n = conj mu_n) holds on all 20 (R_gF' is real)")
for f in range(20):
    if f not in PERSHEET and (SOL[f][2][0] == conj(SOL[f][2][0])).all():
        print(f"        representative (face {f}): " + "; ".join(
            f"lambda_{SN[n]} = {show(SOL[f][n][0])}, mu_{SN[n]} = {show(SOL[f][n][1])}" for n in (2, 4)))

# --------------------------------------------- F. local structure (Jacobian ranks over Q(zeta)); C11-Q60 on the 20
print("F  Jacobian ranks over Q(zeta_10) (realification: Q-rank = 4 x K-rank); C11-Q60 on the 20 pullbacks")


def krank(rows):                      # rank over K = Q(zeta) of a matrix of z-polynomials, via the regular representation
    m, n = len(rows), len(rows[0])
    ent = []
    for i in range(m):
        blk = [[0] * (4 * n) for _ in range(4)]
        for j in range(n):
            e = red(rows[i][j])
            for b in range(4):
                cs = sp.Poly(red(e * zs**b), zs).all_coeffs()[::-1] if e != 0 else []
                cs = list(cs) + [0] * (4 - len(cs))
                for r in range(4):
                    blk[r][4 * j + b] = sp.Rational(cs[r])
        ent.extend(blk)
    M = flint.fmpq_mat(4 * m, 4 * n, [flint.fmpq(int(x.p), int(x.q)) for row in ent for x in row])
    rk = M.rank()
    assert rk % 4 == 0
    return rk // 4


JALL = [[sp.diff(e, u) for u in UNK] for e in PCALL]
REPS = [PERSHEET[0]] + sorted({min(f2 for f2 in range(20) if KEYS[f2] in o) for o in ORB} - {
    min(f2 for f2 in range(20) if KEYS[f2] in o) for o in ORB if any(KEYS[p] in o for p in PERSHEET)})
RK = []
for f in REPS:
    sub = {}
    for n in SH:
        sub[LAM[n]] = zexpr(SOL[f][n][0])
        sub[MU[n]] = zexpr(SOL[f][n][1])
    J = [[x.subs(sub) for x in row] for row in JALL]
    RK.append((krank(J), krank(J[:6])))
sub0 = {u: 0 for u in UNK}
J0 = [[x.subs(sub0) for x in row] for row in JALL]
RK0 = (krank(J0), krank(J0[:6]))
print(f"        ranks (PC_all, PC_4) at the 4 orbit representatives {REPS}: {RK}; at T = 0: {RK0}")
check(len(REPS) == 4 and all(r == (8, 6) for r in RK) and RK0[0] == 8,
      "PC_all (12 equations, 8 unknowns): Jacobian rank 8 at every one of the 20 pullbacks (fibre covariance carries the "
      "rank along each orbit) and at T = 0: all 21 are ISOLATED, simple (multiplicity-1) solutions")
check(all(r[1] == 6 for r in RK),
      "PC_4 (6 equations, 8 unknowns): Jacobian rank 6 at all 20 pullbacks: through each passes a smooth 2-dimensional "
      "family of PC_4 solutions (and by Krull every component of the PC_4 zero set has dimension >= 2)")
G8 = np.array([[sum(BAS[i][k] * BAS[j][k] for k in range(20)) for j in range(8)] for i in range(8)], dtype=object)
GOK = True
for f in range(20):
    RGr = [FL[i][multA[:, FREP[f]]][:, 0] for i in range(8)]            # rational-valued
    GOK = GOK and all(sum(RGr[i][q] * RGr[j][q] for q in range(N)) == 6 * G8[i, j] for i in range(8) for j in range(8))
check(GOK, "<T y, T y'>_count(2I) = 6 <y, y'>_count(faces) for all 20 pullbacks (R_g permutes 2I): in metrics (c, d), "
           "C11-Q60 (sum_n T_n^dag T_n = P_h) holds iff c = d/6, on every PC_all solution found")

# --------------------------------------------- G. completeness: Groebner bases over K = Q(zeta_10)
print("G  Groebner bases over K = Q(zeta_10) (sympy algebraic field, zeta = e^{i pi/5}), grevlex")
import itertools

ZETA = sp.exp(sp.I * sp.pi / 5)
KF = sp.QQ.algebraic_field(ZETA)
FK = [sp.expand(p.subs(zs, ZETA)) for p in PCALL]


def initial(polys):
    gb = sp.groebner(polys, *UNK, order="grevlex", domain=KF)
    return gb, [sp.Poly(p, *UNK, domain=KF).monoms(order="grevlex")[0] for p in gb.exprs]


def krull_dim(lms):                   # dim of K[x]/I = max |S| with no leading monomial supported inside S
    best = -1
    for r in range(9):
        for S in itertools.combinations(range(8), r):
            if not any(all(lm[j] == 0 for j in range(8) if j not in S) for lm in lms):
                best = max(best, r)
    return best


tg = time.time()
GBA, LMA = initial(FK)
PURE = [min((m[i] for m in LMA if all(m[j] == 0 for j in range(8) if j != i)), default=None) for i in range(8)]
STD = None
if all(p is not None for p in PURE):
    STD = sum(1 for mono in itertools.product(*[range(p) for p in PURE])
              if not any(all(mono[j] >= lm[j] for j in range(8)) for lm in LMA))
print(f"        PC_all: reduced Groebner basis of {len(GBA.exprs)} elements ({time.time() - tg:.1f} s); pure powers {PURE}; "
      f"standard monomials {STD}")
check(STD == 21 and krull_dim(LMA) == 0,
      "PC_all is zero-dimensional with dim_K K[l, m]/I = 21: exactly 21 complex solutions counted with multiplicity. The 21 "
      "certified points (T = 0 and the 20 pullbacks) are distinct and simple, so they are ALL the solutions: "
      "PC_all <=> T = 0 or T = R_gF'P_h for one of the 20 cosets g<w> (complete classification)")

if __name__ == "__main__":
    print()
    dt = time.time() - T0
    if FAILS:
        print(f"CERTIFICATE FAILED: {len(FAILS)} of {NCHK} checks ({dt:.1f} s)")
        sys.exit(1)
    print(f"CLASSIFICATION CERTIFIED ({NCHK} checks, {dt:.1f} s), exact over Q(zeta_10) on the archived 2I/Q55 data:")
    print("(1) Hom_A5(H8, C(2I)) has the basis {P_nF'P_h, P_nF'XP_h}, n = +-2, +-4 (dim 8): the general lift;")
    print("(2) PC_k on it is 3 quadratic equations per channel; all coordinates exact (4 channels x 3 sheet pairs);")
    print("(3) the 20 pullbacks R_gF'P_h along q -> fof(qg) (g in 2I/<w>) solve PC on all channels +-2, +-4; 5 are")
    print("    P1.4d's per-sheet T_a, 15 are not (mu != 0); 4 free Z5-orbits; all satisfy C and give c = d/6 under C11-Q60;")
    print("(4) PC_all: these 20 and T = 0 are isolated simple solutions (Jacobian rank 8), and they are ALL of them")
    print("    (Groebner basis over Q(zeta_10): zero-dimensional, 21 standard monomials);")
    print("(5) PC_4 (channels +-4 only, P1.4d's premise): smooth 2-dim families through all 20 (rank 6; Krull dim >= 2).")
