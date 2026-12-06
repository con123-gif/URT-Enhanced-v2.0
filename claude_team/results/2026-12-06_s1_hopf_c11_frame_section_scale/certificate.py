#!/usr/bin/env python3
"""s1 · P1.4c · OBSTRUCTION certificate: what the C11-Q60 frame identity fixes on the Hopf route.

Setting (P1.4a/P1.4b, checks s1.hopf_eigen15_a5_type, s1.hopf_c4_native_lines_j_weights).  H8 = 4_3 + 4_5 on the 20 Hopf
faces; F' = the pullback of face functions to 2I (u -> u o fof); P_n = the charge-n sheet projector; V_n^15 = the L = 15
eigenspace of the 600-cell Laplacian in sheet n (the A5 irrep 4).  Q55 takes F = F'/sqrt6 and T_n = B_n^dag F P_h with the
counting measure on 2I; Q60's frame identity M^dag M = P8 is sum_n T_n^dag T_n = P_h after the partial isometry U_h J^dag.
Metrics: c x counting on 2I, d x counting on the faces (site-diagonal, left-2I invariant).  The two native C_{+4} maps:
    map1_raw(y, y') = E15[(P_2 F'y)(P_2 F'y')]        (section product of two lifts, on 2I)
    map2_raw(y, y') = P_4 F' P_h (y . y')             (lift of the face product)
With lifts T_n = lambda_n P_n F' P_h, map1 = lambda_2^2 map1_raw and map2 = lambda_4 map2_raw.
Parts
  A  anchor: archived hopf_charged_carrier.py -> exact 2I, fibre, faces, P3, P5, X (as in P1.4a/b).
  B  Q(zeta_10) arithmetic, sheets P_n, L = 12 - A_right, E15.
  C  G'_n = F'^T P_n F' for all 10 sheets, exactly: sum = 6 I_20, Hermitian, G'_-n = conj G'_n, P_h G'_n P_h = 0 off
     n = +-2, +-4, and P_h (sum over +-2, +-4) P_h = 6 P_h: the Q55/Q60 frame identity, rebuilt exactly.
  D  classification of per-sheet weights w_n = 6 c |lambda_n|^2 / d solving the frame identity: P_h G'_n P_h =
     alpha_n P3 + alpha'_n P5 + gamma_n X exactly; solution set = segment w = (1 + t phi, 1 - t phi, 1 + t, 1 - t),
     |t| <= 1/phi; charge conjugation (|lambda_n| = |lambda_-n|) picks t = 0.
  E  exact Hilbert-Schmidt norms of map1_raw and map2_raw (counting), cross-checked with P1.4b's (A, B, D) coordinates.
  F  the scales under C11-Q60: HS^2(map1) = HS^2(map1_raw)/(36 c) depends on the 2I metric c; HS^2(map2) =
     HS^2(map2_raw)/(6 d) depends only on the face metric d (native via U_h); three readings of c, and an independent
     recomputation with Haar metrics on both sides.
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


def e15(f):                           # 15 E15 on V_4: (L - 12)(L^2 - 20 L + 80)
    g = Lop(Lop(f)) - 20 * Lop(f) + 80 * f
    return Lop(g) - 12 * g


def in_sheet(f, n):                   # f(q z) = zeta^{-n} f(q)
    return (f[ZT[1]] == f.dot(ZM[(-n) % 10].T)).all()


def is_l15(f):
    return (Lop(f) == 15 * f).all()



def show(v):
    terms = [f"{v[k]}" + ("" if k == 0 else f" z^{k}") for k in range(4) if v[k] != 0]
    return " + ".join(terms) if terms else "0"


# ------------------------------------------------------------------------ C. the frame Gram operators G'_n (exact)
print("C  Q55/Q60 frame identity rebuilt exactly: G'_n = F'^T P_n F' on the 20 faces (counting measures), all 10 sheets")
# 10 G'_n[f, f'] = sum_{q in fof^-1(f)} (10 P_n F' delta_{f'})(q)   (F' = pullback, real; P_n orthogonal for counting)
LIFTD = [lift(np.array([1 if g == f else 0 for g in range(20)], dtype=object)) for f in range(20)]
GP = {}
for n in range(10):
    Gn = np.zeros((20, 20, 4), dtype=object)
    for f2 in range(20):
        pf = proj(LIFTD[f2], n)
        for f in range(20):
            Gn[f, f2] = pf[fof == f].sum(axis=0) * Fraction(1, 10)
    GP[n] = Gn


def zeros_like_G():
    return np.zeros((20, 20, 4), dtype=object)


def rmul(R, Z):                       # rational 20x20 R times Q(zeta)-valued 20x20 Z (and Z times R)
    return np.stack([R.dot(Z[:, :, k]) for k in range(4)], axis=-1)


def mulr(Z, R):
    return np.stack([Z[:, :, k].dot(R) for k in range(4)], axis=-1)


def emb(R):                           # rational matrix -> Q(zeta)-valued
    Z = zeros_like_G()
    Z[:, :, 0] = R
    return Z


def gconj(Z):
    return np.stack([np.stack([conj(Z[i, j]) for j in range(Z.shape[1])]) for i in range(Z.shape[0])])


SUMALL = sum(GP[n] for n in range(10))
check((SUMALL == emb(6 * np.eye(20, dtype=object))).all(),
      "sum over all 10 sheets of G'_n = F'^T F' = 6 I_20 (each face has 6 preimages; sheets resolve the identity)")
check(all((gconj(GP[n]).transpose(1, 0, 2) == GP[n]).all() for n in range(10)),
      "every G'_n is Hermitian (P_n is an orthogonal projector for the counting measure on 2I)")
check(all((gconj(GP[n]) == GP[(-n) % 10]).all() for n in range(10)),
      "G'_{-n} = conj(G'_n): complex conjugation of functions maps sheet n to sheet -n (charge conjugation C)")
HG = {n: mulr(rmul(PH, GP[n]), PH) for n in range(10)}
check(all(not HG[n].any() for n in (0, 1, 3, 5, 7, 9)),
      "P_h G'_n P_h = 0 for n = 0 and every odd n: F'H8 lies in the four sheets n = +-2, +-4 (Q55)")
FRAME = HG[2] + HG[8] + HG[4] + HG[6]
check((FRAME == emb(6 * PH)).all(),
      "P_h (G'_2 + G'_-2 + G'_4 + G'_-4) P_h = 6 P_h exactly: with T_n = P_n F' P_h / sqrt6 (Q55's F = F'/sqrt6, "
      "counting measures) sum_n T_n^dag T_n = P_h, i.e. Q60's M^dag M = P8 after U_h, J (cited)")
# L = 15 on every lifted hidden vector, all four sheets (Q55 Thm 2), for the 8 basis vectors used below
LIFTS = {}
cols3 = []
for f in range(20):
    v = N3[:, f]
    trial = cols3 + [v]
    Mx = [[Fraction(int(x)) for x in col] for col in trial]
    R = [list(r) for r in Mx]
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
      "basis b_1..b_8 of H8: a_i in 4_3 (integer columns of the P3 numerator), X a_i in 4_5")
for i, v in enumerate(BAS):
    for n in (2, 8, 4, 6):
        LIFTS[(i, n)] = proj(lift(v), n)                               # = 10 P_n F' b_i
check(all(in_sheet(LIFTS[k], k[1] if k[1] < 5 else k[1] - 10) and is_l15(LIFTS[k]) for k in LIFTS),
      "all 32 lifts 10 P_n F' b_i (n = +-2, +-4) lie in their sheet and in the L = 15 eigenspace (Q55 Thm 2, exact)")

# ------------------------------------------------- D. classification of the C11-Q60 solutions among per-sheet lifts
print("D  per-sheet lifts T_n = lambda_n P_n F' P_h: which weights w_n = 6c|lambda_n|^2/d satisfy the frame identity?")
SX = X.dot(P3 - P5)                                                    # symmetric off-diagonal A5-commutant
check((SX.T == SX).all() and all((SX[np.ix_(FPERM[g], FPERM[g])] == SX).all() for g in range(N)) and SX.any(),
      "S := X(P3 - P5) is symmetric, A5-equivariant, non-zero: End_A5(H8) = span{P3, P5, X, S} (P4.3)")
CB = {"P3": P3, "P5": P5, "X": X, "S": SX}
NRM = {k: sum(B[i, j] * B[i, j] for i in range(20) for j in range(20)) for k, B in CB.items()}
COEF = {}
for n in (2, 8, 4, 6):
    COEF[n] = {}
    resid = HG[n].copy()
    for k, B in CB.items():
        cf = np.array([sum(B[i, j] * HG[n][i, j][m] for i in range(20) for j in range(20)) for m in range(4)],
                      dtype=object) * Fraction(1, NRM[k])
        COEF[n][k] = cf
        resid = resid - np.einsum("ij,m->ijm", B, cf)
    check(not resid.any(), f"P_h G'_{n if n < 5 else n - 10} P_h = alpha P3 + alpha' P5 + gamma X + sigma S exactly "
                            f"(alpha = {show(COEF[n]['P3'])}, alpha' = {show(COEF[n]['P5'])}, "
                            f"gamma = {show(COEF[n]['X'])}, sigma = {show(COEF[n]['S'])})")
check(all(not COEF[n]["S"].any() for n in COEF), "sigma_n = 0 for all four sheets: no S component")
check(all((conj(COEF[n][k]) == COEF[n][k]).all() for n in COEF for k in ("P3", "P5"))
      and all((conj(COEF[n]["X"]) == -COEF[n]["X"]).all() for n in COEF),
      "alpha_n, alpha'_n are real and gamma_n is purely imaginary (G'_n Hermitian, X real antisymmetric)")
check(all((COEF[n][k] == COEF[(-n) % 10][k]).all() for n in (2, 4) for k in ("P3", "P5"))
      and all((COEF[n]["X"] == -COEF[(-n) % 10]["X"]).all() for n in (2, 4)),
      "alpha_{-n} = alpha_n, alpha'_{-n} = alpha'_n, gamma_{-n} = -gamma_n (charge conjugation)")
al2, al4 = COEF[2]["P3"], COEF[4]["P3"]
be2, be4 = COEF[2]["P5"], COEF[4]["P5"]
ga2, ga4 = COEF[2]["X"], COEF[4]["X"]
detE = zmul(al2, be4) - zmul(al4, be2)
check(detE.any() and ga2.any() and ga4.any(),
      f"even system 2(w_+2 . alpha_2 + w_+4 . alpha_4) = 6 etc. is non-degenerate: alpha_2 alpha'_4 - alpha_4 alpha'_2 = "
      f"{show(detE)} != 0; gamma_2 = {show(ga2)}, gamma_4 = {show(ga4)} are both non-zero")
# w = (w2, w-2, w4, w-4); equations: sum w_n alpha_n = 6, sum w_n alpha'_n = 6, sum w_n gamma_n = 0
# with p = (w2 + w-2)/2, q = (w2 - w-2)/2, r, s likewise: 2 p alpha_2 + 2 r alpha_4 = 6, 2 p alpha'_2 + 2 r alpha'_4 = 6,
# 2 q gamma_2 + 2 s gamma_4 = 0.  Uniform point p = r = 1 solves the even part; kernel direction (q, s) ~ (gamma_4, -gamma_2)
check((2 * al2 + 2 * al4 == 6 * ZC[0]).all() and (2 * be2 + 2 * be4 == 6 * ZC[0]).all(),
      "the uniform weights w_n = 1 satisfy the even equations (2 alpha_2 + 2 alpha_4 = 6 = 2 alpha'_2 + 2 alpha'_4)")
RAT = zmul(ga4, zinv(ga2))                                              # q/s = -gamma_4/gamma_2, real
check((conj(RAT) == RAT).all(), f"gamma_4/gamma_2 = {show(RAT)} is real: the odd kernel is a real line "
                                "q gamma_2 + s gamma_4 = 0, i.e. (q, s) = t (gamma_4/gamma_2, -1)")
PHI_Z = (ZC[0] + SQ5) * Fraction(1, 2)                                  # phi in Q(sqrt5) inside Q(zeta_10)
check((RAT == -PHI_Z).all(), "gamma_4/gamma_2 = -phi exactly, so the odd kernel is (q, s) = t (phi, 1)")
# the C11-Q60 solution set among per-sheet weights:  w = (w2, w-2, w4, w-4) = (1 + t phi, 1 - t phi, 1 + t, 1 - t),
# t real, positivity |t| <= 1/phi.  Exact check at t = 0, t = +1/phi (sheet -2 switched off) and t = -1/phi.
IPHI = PHI_Z - ZC[0]                                                    # 1/phi = phi - 1
check((zmul(PHI_Z, IPHI) == ZC[0]).all(), "1/phi = phi - 1")


def frame_sum(wts):                   # sum_n w_n P_h G'_n P_h with w_n in Q(zeta)
    tot = zeros_like_G()
    for n, wn in wts.items():
        tot = tot + zmul(np.broadcast_to(wn, HG[n].shape), HG[n])
    return tot


FAM_OK = []
for tt, lab in ((ZERO, "t = 0 (uniform, C-symmetric)"), (IPHI, "t = +1/phi"), (-IPHI, "t = -1/phi")):
    wts = {2: ZC[0] + zmul(tt, PHI_Z), 8: ZC[0] - zmul(tt, PHI_Z), 4: ZC[0] + tt, 6: ZC[0] - tt}
    FAM_OK.append((frame_sum(wts) == emb(6 * PH)).all())
    print(f"        {lab}: w = ({show(wts[2])}, {show(wts[8])}, {show(wts[4])}, {show(wts[6])})")
check(all(FAM_OK), "the frame identity sum_n w_n P_h G'_n P_h = 6 P_h holds exactly at t = 0 and at both endpoints "
                   "t = +-1/phi (where w_-2 = 0, resp. w_2 = 0): the per-sheet C11-Q60 solution set is a segment, not a point")
wbad = {2: ZC[0] + PHI_Z, 8: ZC[0] - PHI_Z, 4: ZC[0], 6: ZC[0]}          # q = phi, s = 0: off the kernel
check(not (frame_sum(wbad) == emb(6 * PH)).all(), "control: (q, s) = (phi, 0) violates the frame identity")

# ------------------------------------------------------------------- E. the two native maps and their HS norms
print("E  map1_raw = E15[(P_2F'y)(P_2F'y')], map2_raw = P_4F'P_h(y.y'): exact Hilbert-Schmidt norms (counting measures)")
G8 = np.array([[sum(BAS[i][k] * BAS[j][k] for k in range(20)) for j in range(8)] for i in range(8)], dtype=object)


def qinv(M):
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] + [Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [A[r][k] - f * A[c][k] for k in range(2 * n)]
    return np.array([row[n:] for row in A], dtype=object)


GI = qinv(G8)
check((G8.dot(GI) == np.eye(8, dtype=object)).all() and not G8[:4, 4:].any() and (G8[4:, 4:] == 15 * G8[:4, :4]).all(),
      "Gram of b_1..b_8 (face counting metric) is diag(G3, 15 G3) and is inverted exactly")
OUT1, OUT2 = {}, {}
for i in range(8):
    for j in range(8):
        OUT1[(i, j)] = e15(zmul(LIFTS[(i, 2)], LIFTS[(j, 2)])) * Fraction(1, 1500)
        OUT2[(i, j)] = proj(lift(PH.dot(BAS[i] * BAS[j])), 4) * Fraction(1, 10)
check(all(in_sheet(OUT1[k], 4) and is_l15(OUT1[k]) and in_sheet(OUT2[k], 4) and is_l15(OUT2[k]) for k in OUT1),
      "all 128 outputs lie in sheet 4 and in L = 15 (V_4^15, the A5 irrep 4)")
GAL9T = GAL[9].T


def ip(u, v):                         # <u, v> = sum_q conj(u(q)) v(q), counting measure, value in Q(zeta)
    return zmul(u.dot(GAL9T), v).sum(axis=0)


def hs2(OUT):
    tot = ZERO.copy()
    for i in range(8):
        for k in range(8):
            if GI[i, k] == 0:
                continue
            for j in range(8):
                for l in range(8):
                    if GI[j, l] == 0:
                        continue
                    tot = tot + ip(OUT[(i, j)], OUT[(k, l)]) * (GI[i, k] * GI[j, l])
    return tot


H1, H2 = hs2(OUT1), hs2(OUT2)
check((conj(H1) == H1).all() and (conj(H2) == H2).all() and H1.any() and H2.any(),
      f"HS^2(map1_raw) = {show(H1)} and HS^2(map2_raw) = {show(H2)} are real and non-zero (exact, in Q(sqrt5))")
# cross-check with P1.4b's certified J-coordinates: HS^2 = (|A|^2 + |B|^2/225 + 2|D|^2/15) K for C = kappa (x) q;
# map1_P14b = 1500 map1_raw, map2_P14b = 10 map2_raw, so HS^2(map1_raw)/HS^2(map2_raw) = |q1|^2/(22500 |q2|^2) with
# |q1|^2 = 42000 - 16000 sqrt5 and |q2|^2 = 64/9 - (12/5) sqrt5 (from (A, B, D) = (30 sqrt5, 750(2 - sqrt5), 150 i t)
# and (1, 5, 3 i t), t^2 = 5 - 2 sqrt5)
Q1 = 42000 * ZC[0] - 16000 * SQ5
Q2 = Fraction(64, 9) * ZC[0] - Fraction(12, 5) * SQ5
check((zmul(H1, 22500 * Q2) == zmul(H2, Q1)).all(),
      "cross-check: HS^2(map1_raw)/HS^2(map2_raw) = |q1|^2/(22500 |q2|^2) with P1.4b's exact (A, B, D) coordinates")
K3 = zmul(H2, zinv(Q2)) * 100
check((H1 == Fraction(4, 225) * (23 * ZC[0] - 3 * SQ5)).all() and (H2 == Fraction(4, 225) * (105 * ZC[0] - SQ5)).all()
      and (K3 == 20 * (3 * ZC[0] + SQ5)).all(),
      "closed forms: HS^2(map1_raw) = 4(23 - 3 sqrt5)/225, HS^2(map2_raw) = 4(105 - sqrt5)/225, K = 20(3 + sqrt5)")
print(f"        K = HS^2 of kappa (map2_P1.4b on 4_3 x 4_3) = {show(K3)} (~ {to_c(K3).real:.6f})")
print(f"        HS^2(map1_raw) ~ {to_c(H1).real:.8f},  HS^2(map2_raw) ~ {to_c(H2).real:.8f}")

# ----------------------------------------------------- F. the scale each map inherits from C11-Q60 (the obstruction)
print("F  scales under C11-Q60: site-diagonal invariant metric c.counting on 2I, d = 1 on faces (H64 via U_h, cited)")
# T_n = lambda P_n F' P_h with the C-symmetric frame solution (t = 0): c |lambda|^2 6 = d = 1, so |lambda|^2 = 1/(6c).
# map1_c = lambda^2 map1_raw (product of two lifts on 2I),  map2_c = lambda map2_raw (one lift of a face product);
# output norm^2 = c x counting norm^2.  So HS^2(map1; c) = c lambda^4 H1 = H1/(36 c),  HS^2(map2; c) = c lambda^2 H2 = H2/6.
READ = {"lattice sites orthonormal (Q55/Q60 frame), c = 1": Fraction(1),
        "lift = algebra homomorphism F' (lambda = 1), c = 1/6": Fraction(1, 6),
        "Haar state, |1| = 1, c = 1/120": Fraction(1, 120)}
HS_1, HS_2 = {}, {}
for lab, c in READ.items():
    lam2 = 1 / (6 * c)
    frame = frame_sum({n: ZC[0] * (6 * c * lam2) for n in (2, 8, 4, 6)})
    ok = (frame == emb(6 * PH)).all()                                  # 6 c |lambda|^2 = 1 for every n
    HS_1[lab] = H1 * (c * lam2 * lam2)
    HS_2[lab] = H2 * (c * lam2)
    check(ok, f"{lab}: |lambda|^2 = {lam2} satisfies the frame identity; HS^2(map1) = {show(HS_1[lab])}, "
              f"HS^2(map2) = {show(HS_2[lab])}")
labs = list(READ)
check(all((HS_2[l] == H2 * Fraction(1, 6)).all() for l in labs),
      "map2 (one C11-normalised lift of the face product): HS^2 = HS^2(map2_raw)/6 in EVERY reading (c drops out)")
check((HS_1[labs[1]] == 6 * HS_1[labs[0]]).all() and (HS_1[labs[2]] == 120 * HS_1[labs[0]]).all(),
      "map1 (product of two C11-normalised lifts on 2I): HS^2 = HS^2(map1_raw)/(36 c) is in ratio 1 : 6 : 120 across the "
      "three readings: C11-Q60 does NOT fix its scale")
check((HS_1[labs[0]] == Fraction(1, 2025) * (23 * ZC[0] - 3 * SQ5)).all()
      and (HS_2[labs[0]] == Fraction(2, 675) * (105 * ZC[0] - SQ5)).all(),
      "closed forms under C11-Q60: HS^2(map1; c) = (23 - 3 sqrt5)/(2025 c),  HS^2(map2) = 2(105 - sqrt5)/675")
# independent recomputation in another metric pair: Haar on both (c = 1/120, d = 1/20).  Then |lambda|^2 = d/(6c) = 1,
# the lift is the bare pullback F', and HS^2 is recomputed from scratch with the d-Gram inverse and the c-inner product.
cH, dH = Fraction(1, 120), Fraction(1, 20)
GId = qinv(G8 * dH)


def hs2_metric(OUT, GIm, cw):
    tot = ZERO.copy()
    for i in range(8):
        for k in range(8):
            if GIm[i, k] == 0:
                continue
            for j in range(8):
                for l in range(8):
                    if GIm[j, l] == 0:
                        continue
                    tot = tot + ip(OUT[(i, j)], OUT[(k, l)]) * (GIm[i, k] * GIm[j, l] * cw)
    return tot


lamH2 = dH / (6 * cH)
H1h = hs2_metric({k: v * lamH2 for k, v in OUT1.items()}, GId, cH)
H2h = hs2_metric(OUT2, GId, cH)                                        # lambda = 1 here
check(lamH2 == 1 and (H1h == H1 / (36 * cH)).all() and (H2h == H2 / (6 * dH)).all(),
      "recomputed from scratch with Haar metrics on both sides (c = 1/120, d = 1/20, lambda = 1): HS^2(map1) = "
      "HS^2(map1_raw)/(36 c) and HS^2(map2) = HS^2(map2_raw)/(6 d), as the homogeneity formulas say")
# the algebra-homomorphism reading: lambda F' multiplicative iff lambda^2 = lambda; F' is the pullback (unit to unit)
u1, u2 = a3[0], xa[1]
check((lift(u1 * u2)[:, 0] == lift(u1)[:, 0] * lift(u2)[:, 0]).all()
      and (lift(np.ones(20, dtype=object))[:, 0] == 1).all(),
      "F' is the pullback: F'(u v) = F'(u) F'(v) and F'(1) = 1 (a unital algebra map; lambda F' is one iff lambda = 1)")
# along the per-sheet frame segment (fixed c): map1 ~ w_2^2, map2 ~ w_4  (exact at the endpoint t = 1/phi)
w2e, w4e = ZC[0] + zmul(IPHI, PHI_Z), ZC[0] + IPHI
check((w2e == 2 * ZC[0]).all() and (w4e == PHI_Z).all(),
      "at the segment endpoint t = 1/phi: w_2 = 2, w_4 = phi, so HS^2(map1) x 4 and HS^2(map2) x phi relative to t = 0")

print()
dt = time.time() - T0
if FAILS:
    print(f"CERTIFICATE FAILED: {len(FAILS)} of {NCHK} checks ({dt:.1f} s)")
    sys.exit(1)
print(f"OBSTRUCTION CERTIFIED ({NCHK} checks, {dt:.1f} s), exact over Q(zeta_10) on the archived 2I/Q55 data:")
print("(1) the Q55/Q60 frame identity holds for the pullback lifts: P_h(sum_{+-2,+-4} F'^T P_n F')P_h = 6 P_h;")
print("(2) among per-sheet lifts its solutions are the segment w = (1 + t phi, 1 - t phi, 1 + t, 1 - t), |t| <= 1/phi;")
print("    charge conjugation picks t = 0;")
print("(3) at t = 0: HS^2(map2) = 4(105 - sqrt5)/(1350 d) is fixed by the face metric alone, while")
print("    HS^2(map1) = (23 - 3 sqrt5)/(2025 c) depends on the 2I metric c, which C11-Q60 leaves free.")
